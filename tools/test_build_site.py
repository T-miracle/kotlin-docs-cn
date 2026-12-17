"""Regression checks for the two Writerside instances, without Docker or network access."""
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

import build_site as site


class SiteTest(unittest.TestCase):
    def test_cross_book_links(self):
        pages = {"kr": {"releases.html"}, "mpd": {"quickstart.html"}}
        url = "https://kotlinlang.org/docs/multiplatform/quickstart.html"
        text = f'<a href="{url}#setup">快速入门</a><code>{url}</code>'
        self.assertEqual(site.local_links(text, "kr", pages),
                         f'<a href="multiplatform/quickstart.html#setup">快速入门</a><code>{url}</code>')
        self.assertEqual(site.local_links(text, "mpd", pages), text)
        card = '{"url":"https://kotlinlang.org/docs/releases.html?version=2#history"}'
        self.assertEqual(site.local_links(card, "mpd", pages), '{"url":"../releases.html?version=2#history"}')
        other = '<a href="https://kotlinlang.org/docs/multiplatform/new.html">新主题</a>'
        self.assertEqual(site.local_links(other, "kr", pages), other)

    def test_automatic_summaries(self):
        a = '<a href="#test" data-tooltip="链接摘要">测试</a>'
        self.assertEqual(site.filter_summaries(a, "channels.html", {"channels"}), a)
        self.assertNotIn("data-tooltip", site.filter_summaries(a, "classes.html", {"channels"}))

    def test_only_known_panels_are_converted(self):
        block = '<deflist><def title="初级" id="kotlin-tour-starting-page"><p><a href="a.md">开始</a></p></def></deflist>'
        normal = '<deflist><def title="运算符" id="op">说明</def></deflist>'
        result = site.native_panels(normal + block)
        self.assertIn(normal, result)
        self.assertIn('<panels columns="2" id="kotlin-tour-starting-page">', result)
        self.assertIn('progress-aware="true"', result)
        self.assertIn('as="button"', result)

    def test_separate_archives(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            for book, home in (("kr", "home.html"), ("mpd", "get-started.html")):
                folder = dest / book
                folder.mkdir()
                name = f"webHelp{book.upper()}2.zip"
                with ZipFile(folder / name, "w") as z:
                    z.writestr(home, '<html><head></head><body><script src="app.js"></script></body></html>')
                    z.writestr("HelpTOC.json", book)
                    z.writestr("static/components.js", "IDE only")
                with ZipFile(folder / "webHelpImages.zip", "w") as z:
                    z.writestr("test.svg", book)
                site.write_site(book, folder, dest, {"kr": set(), "mpd": set()})
                with ZipFile(dest / name) as z:
                    for entry in z.infolist():
                        self.assertEqual(entry.create_system, 3)
                        self.assertEqual(entry.external_attr >> 16, 0o100644, entry.filename)
                    self.assertEqual(z.read("HelpTOC.json").decode(), book)
                    html = z.read(home).decode()
                    self.assertEqual(html.count('src="static/sections.js"'), 1)
                    self.assertIn(f'data-section="{book}"', html)
                    self.assertIn("static/sections.css", z.namelist())
                    self.assertNotIn("static/components.js", z.namelist())
                    if book == "mpd":
                        self.assertEqual(z.read("images/test.svg"), b"mpd")
                    else:
                        self.assertNotIn("images/test.svg", z.namelist())
            with ZipFile(dest / "webHelpImages.zip") as images:
                self.assertEqual(images.read("test.svg"), b"kr")


if __name__ == "__main__":
    unittest.main()
