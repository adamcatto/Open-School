"""Tests for the viewer, on two small made-up courses: python3 generated-materials/_viewer/test_viewer.py"""
import contextlib, importlib.util, io, json, socket, tempfile, threading, unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import landing, library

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

    def test_courses_page_lists_every_course(self):
        s, b = self.get("/courses/"); self.assertEqual(s, 200); self.assertIn("/art/drawing/", b); self.assertIn("/maths/knots/", b); self.assertIn("Drawing &amp; Seeing", b)

    def test_page_keeps_its_text_and_scripts_but_not_its_old_layout(self):
        s, b = self.get("/maths/knots/one.html"); self.assertEqual(s, 200)
        for x in ('<h2 id="one-s1">', "book.js", "style.css", "viewer.css"): self.assertIn(x, b)
        for x in ("OLD BAR", "OLD MENU", "page.css", "page.js"): self.assertNotIn(x, b)
        self.assertEqual(b.count('id="v-side"'), 1)
        self.assertIn('class="v-menu" type="button" aria-expanded="false" aria-controls="v-side" aria-label="Contents"', b)

    def test_menu_reaches_chapters_sections_and_other_courses(self):
        b = self.get("/maths/knots/one.html")[1]
        for x in ('href="two.html"', 'href="#one-s1">Idea of one</a>', 'href="two.html#two-s1"', 'href="/art/drawing/"'): self.assertIn(x, b)

    def test_courses_page_lists_the_chapters_of_a_course(self):
        b = app.pages.library(library.courses())
        for x in ("2 chapters", '<h4>Part A</h4>', '<a href="/maths/knots/one.html">First</a>'): self.assertIn(x, b)

    def test_rebuilt_course_shows_without_a_restart(self):
        self.get("/maths/knots/"); f = self.root / "maths/knots/web/one.html"
        f.write_text(f.read_text().replace("Idea of", "A new idea about")); self.assertIn("A new idea about one</a>", self.get("/maths/knots/two.html")[1])

    def test_new_unbuilt_and_broken_courses(self):
        self.course("maths/sets", "Sets", built=False); self.assertIn("build.py maths/sets", self.get("/courses/")[1]); self.assertEqual(self.get("/maths/sets/")[0], 404)
        (self.root / "maths/sets/src/book.json").write_text("{ half")
        with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(self.get("/")[0], 200)

    def test_landing_page_leads_to_the_courses(self):
        s, b = self.get("/"); self.assertEqual(s, 200)
        for x in ('href="/courses/"', 'href="/art/drawing/"', 'href="/maths/knots/one.html"'): self.assertIn(x, b)
        self.assertNotIn("<iframe", b); self.course("maths/sets", "Sets", built=False); self.assertNotIn("Sets", self.get("/")[1])

    def test_landing_page_shows_a_piece_of_a_course(self):
        f = self.root / "maths/knots/web/one.html"
        f.write_text(f.read_text().replace("</main>", '<div>before</div>\n<div id="it">a<div>b</div><a href="#q">c</a></div><div>after</div></main>'))
        old = landing.FIGURE; landing.FIGURE = ("maths/knots", "one.html", 'id="it"'); self.addCleanup(setattr, landing, "FIGURE", old)
        self.assertIn('<iframe src="/_viewer/piece/maths/knots/one.html"', self.get("/")[1]); s, b = self.get("/_viewer/piece/maths/knots/one.html")
        self.assertEqual(s, 200); self.assertIn('<main><div id="it">a<div>b</div><a href="one.html#q">c</a></div></main>', b); self.assertIn("book.js", b)
        self.assertEqual(self.get("/_viewer/piece/maths/knots/two.html")[0], 404)

    def test_only_built_files_are_served(self):
        self.assertEqual(self.get("/maths/knots/style.css")[0], 200)
        for p in ("/maths/knots/../src/book.json", "/maths/knots//etc/passwd", "/maths/knots/nope.html", "/_viewer/library.py", "/nope"): self.assertEqual(self.get(p)[0], 404, p)


class Ports(unittest.TestCase):
    def consecutive_free(self, n=3):
        for start in range(20000, 40000):
            held = []
            try:
                for p in range(start, start + n):
                    s = socket.socket(); s.bind(("127.0.0.1", p)); held.append(s)
                return start
            except OSError: pass
            finally:
                for s in held: s.close()
        self.fail("no free ports")

    def occupy(self, port, handler):
        server = ThreadingHTTPServer(("127.0.0.1", port), handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.shutdown); self.addCleanup(server.server_close)
        return server

    def other(self):
        class Other(BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(200); self.send_header("Content-Type", "text/plain"); self.end_headers(); self.wfile.write(b"no")
            def log_message(self, *a): pass
        return Other

    def test_free_port_is_used(self):
        start = self.consecutive_free(1); port, server = app.open_server(start)
        self.addCleanup(server.server_close); self.assertEqual(port, start); self.assertIsNotNone(server)

    def test_busy_default_moves_to_the_next_port(self):
        start = self.consecutive_free(); self.occupy(start, self.other())
        port, server = app.open_server(start, 3)
        self.addCleanup(server.server_close); self.assertEqual(port, start + 1)

    def test_asked_port_stays_put(self):
        start = self.consecutive_free(); self.occupy(start, self.other())
        with self.assertRaises(OSError): app.open_server(start, 1)

    def test_running_viewer_is_reused(self):
        start = self.consecutive_free(); self.occupy(start, app.Handler)
        self.assertEqual(app.open_server(start, 3), (start, None))

    def test_running_viewer_on_a_later_port_is_reused(self):
        start = self.consecutive_free(); self.occupy(start, self.other()); self.occupy(start + 1, app.Handler)
        self.assertEqual(app.open_server(start, 3), (start + 1, None))


if __name__ == "__main__": unittest.main()
