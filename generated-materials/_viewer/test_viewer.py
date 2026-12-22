"""Tests for the viewer, on two small made-up courses: python3 generated-materials/_viewer/test_viewer.py"""
import contextlib, importlib.util, io, json, tempfile, unittest
from pathlib import Path
import library

spec = importlib.util.spec_from_file_location("viewer_main", Path(__file__).with_name("__main__.py"))
app = importlib.util.module_from_spec(spec); spec.loader.exec_module(app)

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{t}</title><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="page.css"></head>
<body class=""><header class="bar">OLD BAR</header>
<nav class="toc" id="toc">OLD MENU</nav>
<main data-ch="x">{b}</main>
<script src="book.js"></script><script src="page.js"></script></body></html>
"""
CONTENTS = ('<div class="contents"><section><h2>Part A</h2><ol><li><a href="one.html" data-ch="one"><i>1</i><b>First</b><span>x</span></a></li>'
            '<li><a href="two.html" data-ch="two"><i>2</i><b>Second</b><span>x</span></a></li></ol></section></div>')


class Viewer(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory(); self.addCleanup(d.cleanup); self.root = Path(d.name).resolve()
        old = library.ROOT; library.ROOT = self.root; self.addCleanup(setattr, library, "ROOT", old)
        self.course("art/drawing", "Drawing & Seeing"); self.course("maths/knots", "Knots")

    def course(self, path, title, built=True):
        f = self.root / path; (f / "src").mkdir(parents=True); (f / "src/book.json").write_text(json.dumps({"title": title, "subtitle": "s"}))
        if not built: return
        (f / "web").mkdir(); (f / "web/style.css").write_text("p{}"); (f / "web/index.html").write_text(PAGE.format(t=title, b=CONTENTS))
        for c in ("one", "two"): (f / f"web/{c}.html").write_text(PAGE.format(t=c, b=f'<h2 id="{c}-s1">Idea of <a class="x" href="#q">{c}</a></h2>'))

    def get(self, path):
        status, kind, body, to = app.answer(path); return status, body.decode()

    def test_front_page_lists_every_course(self):
        s, b = self.get("/"); self.assertEqual(s, 200); self.assertIn("/art/drawing/", b); self.assertIn("/maths/knots/", b); self.assertIn("Drawing &amp; Seeing", b)

    def test_page_keeps_its_text_and_scripts_but_not_its_old_layout(self):
        s, b = self.get("/maths/knots/one.html"); self.assertEqual(s, 200)
        for x in ('<h2 id="one-s1">', "book.js", "style.css", "viewer.css"): self.assertIn(x, b)
        for x in ("OLD BAR", "OLD MENU", "page.css", "page.js"): self.assertNotIn(x, b)
        self.assertEqual(b.count('id="v-side"'), 1)

    def test_menu_reaches_chapters_sections_and_other_courses(self):
        b = self.get("/maths/knots/one.html")[1]
        for x in ('href="two.html"', 'href="#one-s1">Idea of one</a>', 'href="two.html#two-s1"', 'href="/art/drawing/"'): self.assertIn(x, b)

    def test_rebuilt_course_shows_without_a_restart(self):
        self.get("/maths/knots/"); f = self.root / "maths/knots/web/one.html"
        f.write_text(f.read_text().replace("Idea of", "A new idea about")); self.assertIn("A new idea about one</a>", self.get("/maths/knots/two.html")[1])

    def test_new_unbuilt_and_broken_courses(self):
        self.course("maths/sets", "Sets", built=False); self.assertIn("build.py maths/sets", self.get("/")[1]); self.assertEqual(self.get("/maths/sets/")[0], 404)
        (self.root / "maths/sets/src/book.json").write_text("{ half")
        with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(self.get("/")[0], 200)

    def test_only_built_files_are_served(self):
        self.assertEqual(self.get("/maths/knots/style.css")[0], 200)
        for p in ("/maths/knots/../src/book.json", "/maths/knots//etc/passwd", "/maths/knots/nope.html", "/_viewer/library.py", "/nope"): self.assertEqual(self.get(p)[0], 404, p)


if __name__ == "__main__": unittest.main()
