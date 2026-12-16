"""从本地文档生成标准 Writerside 预览未保留的组件参数。仅依赖 Python 3 标准库。"""
import argparse
import html
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path


DOCS = Path(__file__).resolve().parents[1] / "docs"
OUTPUT = DOCS / "cfg/static/components-data.js"


def attributes(text):
    return dict(re.findall(r'([\w-]+)="([^"]*)"', text))


def summary_topics():
    """官网仅对这四个子站中的主题显示自动链接摘要。"""
    return {Path(entry.attrib["topic"]).stem
            for name in ("api-guidelines", "dokka", "kc", "kl")
            for entry in ET.parse(DOCS / f"{name}.tree").iterfind(".//toc-element[@topic]")}


def build():
    variables = {v.get("name"): v.get("value") for v in ET.parse(DOCS / "v.list").iter("var")}
    tracks = []
    summaries = summary_topics()
    for tree in sorted(DOCS.glob("*.tree")):
        toc = ET.parse(tree)
        for group in toc.iterfind('.//toc-element[@progress-tracking="true"]'):
            tracks.append([Path(p.attrib["topic"]).stem for p in group.findall("toc-element")])
    tracked = {topic for track in tracks for topic in track}
    pages = {}
    files = {}
    for path in sorted((DOCS / "topics").rglob("*.md"), key=lambda p: p.as_posix()):
        text = path.read_text(encoding="utf-8")
        page = {}
        for tag, label in re.findall(r'<a\s+([^>]+)>([^<]*)</a>', text):
            attrs = attributes(tag)
            if attrs.get("as") != "button":
                continue
            label = re.sub(r'%([\w.-]+)%', lambda m: variables[m[1]], label)
            page.setdefault("buttons", []).append({
                "href": html.unescape(re.sub(r'\.md(?=#|$)', '.html', attrs["href"])),
                "label": html.unescape(label),
                "mode": attrs["mode"],
                "icon": attrs["icon"],
            })

        if path.stem in tracked:
            point = re.search(r'\{id=([^ }]+) completion-point="true"', text)
            if point:
                page["point"] = point[1]
            for tag, first in re.findall(r'<deflist ([^>]*)>\s*<def ([^>]+)>', text):
                if attributes(tag).get("appearance") == "clear":
                    page.setdefault("lists", {})[attributes(first)["id"]] = (
                        attributes(tag).get("numbered") == "true"
                    )

        for line in text.splitlines():
            if 'kotlin-target-platform="exercise"' not in line:
                continue
            attrs = attributes(line)
            names = [s.strip() for s in attrs["kotlin-hidden-files"].split(",")]
            for name in names:
                if name not in files:
                    snippet = (DOCS / "snippets" / name).resolve()
                    snippet.relative_to((DOCS / "snippets").resolve())
                    if snippet.suffix != ".kt":
                        raise ValueError(name)
                    files[name] = snippet.read_text(encoding="utf-8")
            page.setdefault("exercises", {})[attrs["id"]] = names
        if page:
            pages[path.stem] = page
    return {"summaries": sorted(summaries), "tracks": tracks, "pages": pages, "files": files}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只检查生成文件是否最新")
    args = parser.parse_args()
    data = build()
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    content = ("// 由 tools/writerside_components.py 生成，请修改原始文档或测试文件。\n"
               "window.kotlinDocComponents = " + payload + ";\n").encode("utf-8")
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_bytes() != content:
            raise SystemExit("请运行 python tools/writerside_components.py 更新组件数据")
    else:
        OUTPUT.write_bytes(content)
    print(f"{len(data['pages'])} pages, {len(data['files'])} Kotlin files")
