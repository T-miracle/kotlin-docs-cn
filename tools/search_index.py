"""Generate Algolia records from the exact WebHelp ZIPs used for deployment."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from html import escape
import json
import os
from pathlib import Path
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from zipfile import ZipFile

from lxml import html

APP = "HKCKA4W6XK"
BOOKS = {"KR": ("kotlin_docs_cn", "协程"), "MPD": ("kotlin_multiplatform_cn", "共享代码")}
SETTINGS = {
    "attributesForFaceting": ["searchable(product)", "searchable(version)", "parent"],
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
    # Algolia uses POST for searches and object reads. Never replay a write
    # after a timeout, since the server may already have accepted the batch.
    readonly = req.get_method() == "GET" or path.endswith("/query") or path == "*/objects"
    for attempt in range(4):
        try:
            with urlopen(req, timeout=60) as response:
                return json.load(response)
        except (TimeoutError, ConnectionError, URLError) as error:
            reason = getattr(error, "reason", error)
            if not readonly or attempt == 3 or not isinstance(reason, (TimeoutError, ConnectionError)):
                raise
            print(f"Algolia read interrupted, retry {attempt + 1}/3", flush=True)
            time.sleep(2 ** attempt)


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


def snapshot(key, index):
    """Enumerate all records with the existing search ACL, without a browse key."""
    # One query shouldn't paginate past Algolia's first 1000 hits. Partition
    # by topic, including topics no longer present in the local build.
    def query(**params):
        return api(key, index + "/query", dict(query="", distinct=False, analytics=False,
                                               attributesToHighlight=[], **params))

    totals = query(facets=["parent"], maxValuesPerFacet=1000, hitsPerPage=0)
    counts = totals.get("facets", {}).get("parent", {})
    groups = []
    group, size = [], 0
    for parent, count in sorted(counts.items()):
        if count > 1000:
            raise ValueError(f"{index}: too many records in {parent}")
        # Prefer smaller responses but keep each topic in a single query.
        if group and size + count > 400:
            groups.append(group)
            group, size = [], 0
        group.append("parent:" + parent)
        size += count
    if group:
        groups.append(group)

    def read(filters):
        return query(facetFilters=[filters], hitsPerPage=1000)["hits"]

    with ThreadPoolExecutor(max_workers=3) as pool:
        remote = {row["objectID"]: row for hits in pool.map(read, groups) for row in hits}
    if len(remote) != totals["nbHits"]:
        raise ValueError(f"{index}: incomplete snapshot ({len(remote)}/{totals['nbHits']})")
    return remote


def changes(remote, desired):
    upserts = [{"action": "addObject", "body": row} for oid, row in desired.items()
               if remote.get(oid) != row]
    deletes = [{"action": "deleteObject", "body": {"objectID": oid}}
               for oid in sorted(remote.keys() - desired.keys())]
    return upserts, deletes


def read_ids(key, index, ids):
    # Group searches can temporarily return pre-update hits. Check candidate
    # changes directly by objectID before writing and when confirming a batch.
    result = {}
    for start in range(0, len(ids), 500):
        chunk = ids[start:start + 500]
        requests = [{"indexName": index, "objectID": oid} for oid in chunk]
        rows = api(key, "*/objects", {"requests": requests})["results"]
        for oid, row in zip(chunk, rows, strict=True):
            if row is not None:
                if row["objectID"] != oid:
                    raise ValueError("Unexpected objectID in Algolia response")
                result[oid] = row
    return result


def publish(index, rows, cfg, query):
    key = os.environ["ALGOLIA_WRITE_KEY"]
    try:
        current = api(key, index + "/settings")
    except HTTPError as error:
        if error.code != 404:
            raise
        current = {}
    changed = {k: v for k, v in SETTINGS.items() if current.get(k) != v}
    if changed:
        wait(key, index, api(key, index + "/settings", changed, "PUT"))

    desired = {r["objectID"]: r for r in rows}
    remote = snapshot(key, index)
    candidates = sorted(oid for oid in desired.keys() | remote.keys()
                        if desired.get(oid) != remote.get(oid))
    if candidates:
        actual = read_ids(key, index, candidates)
        for oid in candidates:
            remote.pop(oid, None)
        remote.update(actual)
    upserts, deletes = changes(remote, desired)
    added = len(desired.keys() - remote.keys())
    print(f"{index}: added={added} updated={len(upserts)-added} deleted={len(deletes)} "
          f"unchanged={len(desired)-len(upserts)} settings={len(changed)}", flush=True)
    # Do not remove obsolete URLs until all replacements have been accepted.
    for requests in (upserts, deletes):
        for start in range(0, len(requests), 500):
            batch = {"requests": requests[start:start + 500]}
            wait(key, index, api(key, index + "/batch", batch))
    if upserts or deletes:
        expected = {oid: desired[oid] for oid in candidates if oid in desired}
        for attempt in range(6):
            if read_ids(key, index, candidates) == expected:
                break
            time.sleep(2 ** attempt)
        else:
            raise ValueError(f"{index}: remote records differ from deployment")
    public = cfg["searchAlgoliaApiKey"]
    for attempt in range(6):
        count = api(public, index + "/query", {"query": "", "distinct": False,
                                                "analytics": False, "hitsPerPage": 0})["nbHits"]
        if count == len(desired):
            break
        time.sleep(2 ** attempt)
    else:
        raise ValueError(f"{index}: expected {len(desired)} records, got {count}")
    verify(public, index, cfg, query)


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
