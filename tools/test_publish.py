"""Offline regression tests for deterministic publishing and incremental indexing."""
from datetime import date
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import search_index as search
from stabilize_site import metadata, page, stabilize


class OutputTest(unittest.TestCase):
    def test_page_references(self):
        dates = {"a.md": date(2025, 6, 12)}
        def render(prefix):
            text = ('<meta name="built-on" content="today"><body data-edit-url="/a.md">'
                    '<h2 id="intro">Intro</h2><p id="P_1"></p><h2 id="P_2" data-toc="P_2">'
                    'Test</h2><a href="#P_2"></a><div class="last-modified">today</div></body>')
            return page(text.replace('P_', prefix + '_'), "a.html", dates, {})
        text = render("-ax73g1")
        self.assertEqual(text, render("1qwt4z"))
        self.assertIn('id="intro"', text)
        self.assertIn('href="#ws-a_2"', text)
        self.assertIn("12 June 2025", text)
        self.assertNotIn("today", text)

    def test_toc_and_map(self):
        data = dict(entities=dict(pages={"abc123_4": dict(id="abc123_4", pages=["topic"]),
                                         "topic": dict(id="topic", url="topic.html", parentId="abc123_4")}),
                    topLevelIds=["abc123_4"])
        toc = json.loads(metadata("HelpTOC.json", json.dumps(data), {}))
        self.assertEqual(toc["topLevelIds"], ["ws-group-4"])
        self.assertEqual(toc["entities"]["pages"]["topic"]["parentId"], "ws-group-4")
        entries = ['<mapID target="xyz123_2_json" url="home.json"/>',
                   '<mapID target="List&lt;T>" url="a.html"/>']
        def convert(items):
            return metadata("Map.jhm", "<map>" + "".join(items) + "</map>", {})
        self.assertEqual(convert(entries), convert(reversed(entries)))

    def test_archive_order_and_line_endings(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "images.zip"
            def build(order, newline):
                with ZipFile(path, "w") as z:
                    for name in order:
                        z.writestr(name, b"test" + newline)
                stabilize(path, None)
                return path.read_bytes()
            self.assertEqual(build(["a.svg", "b.svg"], b"\n"), build(["b.svg", "a.svg"], b"\r\n"))


class IndexTest(unittest.TestCase):
    def test_read_retries_network_timeouts(self):
        failures = [TimeoutError(), search.URLError(TimeoutError()), BytesIO(b'{"hits":[]}')]
        with patch.object(search, "urlopen", side_effect=failures), patch.object(search.time, "sleep"):
            self.assertEqual(search.api("test", "idx/query", {}), {"hits": []})

    def test_bounded_retries_and_no_write_replay(self):
        for path, calls in [("idx/query", 4), ("idx/batch", 1)]:
            with patch.object(search, "urlopen", side_effect=TimeoutError) as send, patch.object(search.time, "sleep"):
                with self.assertRaises(TimeoutError):
                    search.api("test", path, {})
                self.assertEqual(send.call_count, calls)

    def test_diff(self):
        old = {"a": 1, "b": 2, "c": 3}
        self.assertEqual(search.changes(old, old), ([], []))
        writes, deletes = search.changes(old, {"a": 1, "c": 4, "d": 5})
        self.assertEqual([w["body"] for w in writes], [4, 5])
        self.assertEqual(deletes, [{"action": "deleteObject", "body": {"objectID": "b"}}])

    @patch("search_index.api")
    def test_incomplete_snapshot_fails_closed(self, api):
        api.side_effect = [{"nbHits": 2, "facets": {"parent": {"a": 1}}}, {"hits": []}]
        with self.assertRaises(ValueError):
            search.snapshot("key", "index")

    @patch.dict("os.environ", ALGOLIA_WRITE_KEY="test")
    @patch("search_index.api")
    def test_unchanged_index_is_read_only(self, api):
        row = {"objectID": "a", "url": "a.html", "parent": "a"}
        api.side_effect = [search.SETTINGS, {"nbHits": 1, "facets": {"parent": {"a": 1}}},
                           {"hits": [row]}, {"nbHits": 1}, {"hits": [row], "nbHits": 1}]
        search.publish("index", [row], dict(searchAlgoliaApiKey="public", productId="x",
                                            productVersion="v1"), "query")
        self.assertEqual([call.args[1] for call in api.call_args_list],
                         ["index/settings"] + ["index/query"] * 4)
        self.assertEqual(len(api.call_args_list[0].args), 2)

    @patch.dict("os.environ", ALGOLIA_WRITE_KEY="test")
    @patch("search_index.snapshot", return_value={"old": {"objectID": "old"}})
    @patch("search_index.api")
    def test_stale_search_does_not_trigger_rewrites(self, api, snapshot):
        row = {"objectID": "new", "url": "new.html"}
        api.side_effect = [search.SETTINGS, {"results": [row, None]}, {"nbHits": 1},
                           {"hits": [row], "nbHits": 1}]
        search.publish("index", [row], dict(searchAlgoliaApiKey="public", productId="x",
                                            productVersion="v1"), "query")
        self.assertEqual([call.args[1] for call in api.call_args_list],
                         ["index/settings", "*/objects", "index/query", "index/query"])
