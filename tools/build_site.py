"""Build and preview both Chinese WebHelp instances. Run from the checkout."""
import argparse
import http.server
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile

from writerside_components import summary_topics
from stabilize_site import stabilize

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_IMAGE = "registry.jetbrains.team/p/writerside/builder/writerside-builder:ked-websites-stable"
DEFAULT_FRONTEND = "https://kotlinlang.org/docs/custom-frontend-app/"
INSTANCES = {"kr": ("docs", "kotlin-docs-cn"), "mpd": ("multiplatform", "kotlin-multiplatform-docs")}
SECTION_FILES = ("static/sections.js", "static/sections.css")
IDE_FILES = ("static/components-data.js", "static/components.js", "static/custom.css")


def native_panels(text):
    """Turn the IDE-compatible card lists back into Kotlin panels for KED."""
    def convert(match):
        group, cards = match.groups()
        attrs = ' as="button" icon="arrow-right" icon-position="right"'
        if group == "kotlin-tour-starting-page":
            attrs += ' progress-aware="true"'
        cards = re.sub(r'<def title="([^"]+)"[^>]*>', r'<panel><title>\1</title>', cards)
        cards = cards.replace("</def>", "</panel>")
        cards = re.sub(r'<p>(<a [^>]+)>([^<]+</a>)</p>', r'\1' + attrs + r'>\2', cards)
        cards = re.sub(r'<p>(<img [^>]+/>)</p>', r'\1<br/><br/>', cards)
        return f'<p></p>\n<panels columns="2" id="{group}">{cards}</panels>'
    groups = "kotlin-tour-starting-page|kotlin-tour-whats-next|kotlin-ai-skills|api-references-cards|native-swift-export-cards"
    return re.sub(r'<deflist>(?=\s*<def title="[^"]+" id="(' + groups + r')">)(.*?)</deflist>',
                  convert, text, flags=re.S)


def prepare(source, book):
    folder, _ = INSTANCES[book]
    module = source / folder
    shutil.copytree(ROOT / folder, module)
    if book != "kr":
        return
    # The IDE shims remove native button attributes. Keep them out of KED builds.
    cfg = module / "cfg"
    settings = cfg / "thirdparty/custom-settings.html"
    settings.write_text("".join(line for line in settings.read_text(encoding="utf-8").splitlines(True)
                                if not any(name in line for name in SECTION_FILES + IDE_FILES)), encoding="utf-8")
    profiles = cfg / "buildprofiles.xml"
    xml = profiles.read_text(encoding="utf-8").replace("<custom-css>custom.css</custom-css>", "")
    xml = re.sub(r"<product-web-url>[^<]+</product-web-url>",
                 "<product-web-url>%kotlinLatestUrl%</product-web-url>", xml, count=1)
    profiles.write_text(xml, encoding="utf-8")
    for file in (module / "topics").rglob("*.md"):
        text = file.read_text(encoding="utf-8")
        if "<deflist>" in text:
            file.write_bytes(native_panels(text).encode())


def compile_book(book, source, out, args):
    product = INSTANCES[book][1] + "/" + book
    out.mkdir(parents=True)
    frontend = args.frontend
    local = None
    if not frontend.startswith("https://"):
        local = Path(frontend).resolve()
        for item in ("app.js", "app.css"):
            if not (local / item).is_file():
                raise SystemExit(f"前端目录缺少 {item}，请提供完整的 Kotlin WebHelp 前端目录")
        frontend = local.as_uri() if args.builder else "file:///opt/static"
    frontend = frontend.rstrip("/") + "/"
    env = os.environ.copy()
    if args.builder:
        # Separate IntelliJ indexes for the two command-line builds.
        home = out.parent / ("home-" + book)
        home.mkdir()
        env["HOME"] = str(home)
        env["JAVA_TOOL_OPTIONS"] = " ".join(
            [env.get("JAVA_TOOL_OPTIONS", ""), f"-Duser.home={home}"] +
            [f"-Didea.{key}.path={home / key}" for key in ("config", "system", "log", "plugins")])
        cmd = [str(args.builder.resolve()), "helpbuilderinspect", "--source-dir", str(source),
               "--product", product, "-frontend", frontend, "--output-dir", str(out), "--runner", "other"]
    else:
        # KED recreates OUTPUT_DIR and writes .idea into SOURCE_DIR. Neither
        # directory may be a bind mount. Only export the flat build artifacts.
        cmd = ["docker", "run", "--rm", "-v", f"{source}:/input:ro", "-v", f"{out}:/export",
               "-e", "SOURCE_DIR=/tmp/sources", "-e", "OUTPUT_DIR=/tmp/webhelp", "-e", "RUNNER=other",
               "-e", f"MODULE_INSTANCE={product}", "-e", f"FRONTEND={frontend}"]
        if local:
            cmd.extend(["-v", f"{local}:/opt/static:ro"])
        script = """
            cp -R /input "$SOURCE_DIR"
            status=0
            bash /usr/local/bin/script.sh || status=$?
            for file in "$OUTPUT_DIR"/{report.json,report.html,webHelp*.zip}; do
                if [[ -f "$file" ]]; then install -m 0644 "$file" /export/; fi
            done
            exit "$status"
        """
        cmd.extend(["--entrypoint", "/bin/bash", args.image, "-euo", "pipefail", "-c", script])
    print(f"构建 {product}", flush=True)
    result = subprocess.run(cmd, env=env)
    if (out / "report.json").exists():
        check_report(book, out, args.output.resolve())
    elif not result.returncode:
        raise SystemExit(f"{product} 未生成 report.json，请检查构建器日志")
    result.check_returncode()


def check_report(book, src, dest):
    for ext in ("json", "html"):
        shutil.copyfile(src / f"report.{ext}", dest / f"{book}-report.{ext}")
    data = json.loads((src / "report.json").read_bytes())
    warnings = sum(map(len, data["testsWarnings"].values()))
    print(f'{book} 有 {data["testsErrorsCount"]} 个错误，{warnings} 条警告')
    if data["testsErrorsCount"]:
        raise SystemExit(f"未生成新部署包，请查看 {dest / (book + '-report.html')}")


def local_links(text, book, pages):
    """Only route links whose destination really exists in the other archive."""
    def rewrite(match):
        key, folder, slug = match.groups()
        target = "mpd" if folder else "kr"
        if target == book or slug not in pages[target]:
            return match[0]
        return key + ("multiplatform/" if target == "mpd" else "../") + slug
    return re.sub(r'(<a\b[^>]*?\bhref="|"(?:url|href)"\s*:\s*")https://kotlinlang\.org/docs/'
                  r'(multiplatform/)?([\w.-]+\.html)(?=[?#"])', rewrite, text)


def write_site(book, src, dest, pages):
    archive = f"webHelp{book.upper()}2.zip"
    summaries = summary_topics()
    with ZipFile(src / archive) as web, ZipFile(dest / archive, "w", ZIP_DEFLATED) as output:
        for item in web.infolist():
            name = item.filename
            if item.is_dir() or name in SECTION_FILES + IDE_FILES or name == "custom-frontend-app/index.html":
                continue
            data = web.read(item)
            if name.endswith((".html", ".json")) and "/" not in name:
                text = local_links(data.decode(), book, pages)
                if name.endswith(".html") and "</head>" in text and "app.js" in text:
                    if book == "kr":
                        text = filter_summaries(text, name, summaries)
                    assets = ('<link rel="stylesheet" href="static/sections.css">'
                              f'<script src="static/sections.js" data-section="{book}"></script>')
                    text = text.replace("</head>", assets + "</head>", 1)
                data = text.encode()
            output.writestr(name, data)
        for name in SECTION_FILES:
            output.write(ROOT / "docs/cfg" / name, name)
        if book == "mpd":
            with ZipFile(src / "webHelpImages.zip") as images:
                for item in images.infolist():
                    if not item.is_dir():
                        output.writestr("images/" + item.filename, images.read(item))
        # writestr defaults to 0600 and write inherits host permissions. Nginx
        # reads these public files as a different user after Linux extraction.
        for entry in output.infolist():
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
    if book == "kr":
        shutil.copyfile(src / "webHelpImages.zip", dest / "webHelpImages.zip")


def filter_summaries(text, name, summaries):
    # KED 的 automaticLinkSummaries 开关对整个实例生效，包括同一页内的章节链接。
    def filter_link(match):
        target = urlsplit(match[1]).path or name
        if Path(target).stem in summaries:
            return match[0]
        return re.sub(r' data-tooltip="[^"]*"', "", match[0])
    return re.sub(r'<a [^>]*?href="([^"]*)"[^>]*?data-tooltip="[^"]*"', filter_link, text)


def build(args):
    dest = args.output.resolve()
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="kotlin-cn-") as tmp:
        work = Path(tmp)
        pages = {}
        for book in INSTANCES:
            source = work / ("src-" + book)
            out = work / book
            prepare(source, book)
            compile_book(book, source, out, args)
            with ZipFile(out / f"webHelp{book.upper()}2.zip") as web:
                pages[book] = set(web.namelist())
        if not {"home.html", "translator-says.html"} <= pages["kr"] or "get-started.html" not in pages["mpd"]:
            raise SystemExit("缺少切换目标或译者说，请检查目录树")
        for book in INSTANCES:
            write_site(book, work / book, work, pages)
        manifest = {}
        for book, (folder, _) in INSTANCES.items():
            name = f"webHelp{book.upper()}2.zip"
            manifest[name] = stabilize(work / name, folder)
        manifest["webHelpImages.zip"] = stabilize(work / "webHelpImages.zip", None)
        (dest / "sha256.json").write_bytes(json.dumps(manifest, sort_keys=True, indent=2).encode())
        for archive in work.glob("webHelp*.zip"):
            shutil.copyfile(archive, dest / archive.name)
    print(f"已生成双站部署包，输出目录为 {dest}")


def serve(args):
    # Serve only the three archives, never the checkout, reports or a directory listing.
    with ZipFile(args.output / "webHelpKR2.zip") as kr, \
         ZipFile(args.output / "webHelpImages.zip") as images, \
         ZipFile(args.output / "webHelpMPD2.zip") as mpd:
        class Handler(http.server.SimpleHTTPRequestHandler):
            def send_head(self):
                path = urlsplit(self.path).path
                if path in ("/", "/kotlin", "/kotlin/", "/kotlin/multiplatform/"):
                    self.send_response(302)
                    self.send_header("Location", "/kotlin/multiplatform/get-started.html"
                                     if "multiplatform" in path else "/kotlin/home.html")
                    self.end_headers()
                    return
                for prefix, archive in (("/kotlin/multiplatform/", mpd),
                                        ("/kotlin/images/", images), ("/kotlin/", kr)):
                    if path.startswith(prefix):
                        key = unquote(path[len(prefix):])
                        try:
                            info = archive.getinfo(key)
                        except KeyError:
                            break
                        if not info.is_dir():
                            self.send_response(200)
                            self.send_header("Content-Type", self.guess_type(key))
                            self.send_header("Content-Length", str(info.file_size))
                            self.send_header("Referrer-Policy", "no-referrer")
                            self.send_header("Cache-Control", "no-cache")
                            self.end_headers()
                            return archive.open(key)
                        break
                self.send_error(404)

        with http.server.ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
            print(f"http://127.0.0.1:{args.port}/kotlin/home.html", flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    make = commands.add_parser("build", help="使用 Kotlin 官网构建器构建双站")
    make.add_argument("--builder", type=Path, help="本地 KED 的 idea.sh，默认使用 Docker")
    make.add_argument("--image", default=DEFAULT_IMAGE)
    make.add_argument("--frontend", default=DEFAULT_FRONTEND, help="HTTPS 前端地址或本地前端目录")
    make.set_defaults(func=build)
    preview = commands.add_parser("serve", help="本机预览双站构建包")
    preview.add_argument("--port", type=int, default=18798)
    preview.set_defaults(func=serve)
    for cmd in (make, preview):
        cmd.add_argument("--output", type=Path, default=ROOT / "build")
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
