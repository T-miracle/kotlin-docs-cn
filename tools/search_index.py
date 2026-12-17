"""Generate Algolia records from the exact WebHelp ZIPs used for deployment."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from html import escape
import json
import os
from pathlib import Path
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from zipfile import ZipFile

from lxml import html

APP = "HKCKA4W6XK"
BOOKS = {"KR": ("kotlin_docs_cn", "协程"), "MPD": ("kotlin_multiplatform_cn", "共享代码")}
SETTINGS = {
    "attributesForFaceting": ["searchable(product)", "searchable(version)"],
    "searchableAttributes": ["pageTitle", "content"],
    "indexLanguages": ["zh", "en"],
    "queryLanguages": ["zh", "en"],
    "attributeForDistinct": "url",
    "distinct": True,
}


def card_text(value):
    if isinstance(value, list):
        for item in value:
            yield from card_text(item)
    elif isinstance(value, dict):
        for key, item in value.items():
            if key in ("title", "subtitle", "description") and isinstance(item, str):
                yield item
            else:
                yield from card_text(item)


def sections(web, body):
    if body.get("data-template") == "section-page":
        yield "", "", " ".join(card_text(json.loads(web.read(body.attrib["data-topic"]))))
        return
    article, = body.xpath(".//article")
    for item in article.xpath('.//script|.//style|.//noscript|.//div[@class="last-modified" or contains(@class,"navigation-links")]'):
        item.drop_tree()
    anchor, heading, parts = "", "", []
    # A heading can start with an inline code element and have no direct text.
    headings = "self::h2 or self::h3 or self::h4 or self::h5 or self::h6"
    for node in article.xpath(f".//text()[not(ancestor::h1 or ancestor::*[({headings}) and @id])] | .//*[{headings}][@id]"):
        if isinstance(node, str):
            parts.append(str(node))
        else:
            yield anchor, heading, " ".join(parts)
            anchor, heading, parts = "#" + node.get("id"), node.text_content().strip(), []
    yield anchor, heading, " ".join(parts)


def records(web, config):
    for name in sorted(web.namelist()):
        if "/" in name or not name.endswith(".html"):
            continue
        body = html.fromstring(web.read(name).decode()).body
        if not body.get("data-template"):
            continue
        title = body.attrib["data-main-title"]
        for anchor, heading, text in sections(web, body):
            url = name + anchor
            content = " ".join(text.split()) or title
            for offset in range(0, len(content), 1400):
                yield dict(objectID=f"{url}@{offset}", url=url, parent=body.attrib["data-id"],
                           product=config["productId"], version=config["productVersion"],
                           breadcrumbs=body.get("data-breadcrumbs", ""), mainTitle=escape(title),
                           pageTitle=escape(heading or title),
                           content=escape(content[offset:offset+1400], quote=False))


def api(key, path, data=None, method=None):
    headers = {"X-Algolia-Application-Id": APP, "X-Algolia-API-Key": key, "Content-Type": "application/json"}
    payload = None if data is None else json.dumps(data, ensure_ascii=False).encode()
    req = Request(f"https://{APP}.algolia.net/1/indexes/{path}", payload, headers, method=method)
    with urlopen(req, timeout=60) as response:
        return json.load(response)


def wait(key, index, result):
    for _ in range(90):
        if api(key, f"{index}/task/{result['taskID']}")["status"] == "published":
            return
        time.sleep(1)
    raise TimeoutError(index)


def verify(key, index, cfg, query):
    result = api(key, index + "/query", dict(query=query, hitsPerPage=3,
                 facetFilters=["product:" + cfg["productId"], "version:" + cfg["productVersion"]],
                 attributesToSnippet=["content:25"]))
    if not result["hits"]:
        raise ValueError(f"{index} 没有命中 {query}")
    print(index, query, result["nbHits"], result["hits"][0]["url"], flush=True)


def publish(index, rows, cfg, query):
    key = os.environ["ALGOLIA_WRITE_KEY"]
    # Only replace the live index after a filtered search succeeds on the new data.
    temp = index + "_staging"
    try:
        current = api(key, temp + "/settings")
    except HTTPError as error:
        if error.code != 404:
            raise
        current = {}
    if any(current.get(k) != v for k, v in SETTINGS.items()):
        wait(key, temp, api(key, temp + "/settings", SETTINGS, "PUT"))
    count_query = {"query": "", "hitsPerPage": 0, "distinct": False}
    if api(key, temp + "/query", count_query)["nbHits"]:
        wait(key, temp, api(key, temp + "/clear", {}))

    def upload(start):
        batch = [{"action": "addObject", "body": row} for row in rows[start:start+500]]
        wait(key, temp, api(key, temp + "/batch", {"requests": batch}))
        print(temp, "uploaded batch", start // 500 + 1, flush=True)

    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(upload, range(0, len(rows), 500)))
    activate(key, index, cfg, query, len(rows))


def wait_count(key, index, expected):
    # A search replica can lag behind a completed indexing task.
    for _ in range(15):
        count = api(key, index + "/query", {"query": "", "hitsPerPage": 0, "distinct": False})["nbHits"]
        if count == expected:
            break
        time.sleep(2)
    else:
        raise ValueError(f"{index} 记录数与部署包不符 ({count}/{expected})")


def activate(key, index, cfg, query, expected):
    temp = index + "_staging"
    wait_count(cfg["searchAlgoliaApiKey"], temp, expected)
    verify(cfg["searchAlgoliaApiKey"], temp, cfg, query)
    wait(key, index, api(key, temp + "/operation", {"operation": "move", "destination": index}))
    wait_count(cfg["searchAlgoliaApiKey"], index, expected)
    verify(cfg["searchAlgoliaApiKey"], index, cfg, query)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=Path("build"))
    parser.add_argument("--book", choices=BOOKS)
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    for book, (index, query) in BOOKS.items():
        if args.book and args.book != book:
            continue
        with ZipFile(args.directory / f"webHelp{book}2.zip") as web:
            cfg = json.loads(web.read("config.json"))
            if cfg.get("searchAlgoliaId") != APP or cfg.get("searchAlgoliaIndexName") != index:
                raise ValueError(f"检查 {book} 的 Algolia 配置")
            rows = list(records(web, cfg))
        pages = {r["url"].split("#")[0] for r in rows}
        if len(pages) < 100 or len({r["objectID"] for r in rows}) != len(rows):
            raise ValueError(f"{book} 缺少页面或记录 ID 重复")
        size = max(len(json.dumps(r, ensure_ascii=False).encode()) for r in rows)
        print(book, len(pages), "pages", len(rows), "records", size, "bytes max", flush=True)
        if size > 10000:
            raise ValueError("记录过大")
        if args.publish:
            publish(index, rows, cfg, query)


if __name__ == "__main__":
    main()
