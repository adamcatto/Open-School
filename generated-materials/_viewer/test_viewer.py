"""Tests for the viewer, on small made-up courses and, for reading only, on the real ones: python3 generated-materials/_viewer/test_viewer.py"""
import base64, contextlib, hashlib, http.client, importlib.util, io, json, os, re, socket, subprocess, tempfile, threading, time, unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit
import agents, api, deploy, drafts, landing, library, send, source, work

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


CHAPTER = """---
id: one
n: 1
part: Part A
title: First
lede: What it is about.
---

First words, see {@eq:sum} and {@ch:two}.

## A section

{{code add.py | Adding}}

$$a+b=c$$ {#eq:sum}

- one

- two

::: cards
Q: One?
A: Yes.
:::

Last words.
"""


class Elements(HTMLParser):
    """The elements directly inside <article>."""
    def __init__(self, page): super().__init__(); self.depth = None; self.out = []; self.feed(page)
    def handle_starttag(self, tag, attrs):
        if self.depth is None: self.depth = 0 if tag == "article" else None; return
        if self.depth == 0: self.out.append((tag, dict(attrs).get("class") or ""))
        if tag not in ("img", "br", "input", "hr"): self.depth += 1
    def handle_startendtag(self, tag, attrs): pass
    def handle_endtag(self, tag):
        if self.depth is not None: self.depth = self.depth - 1 if self.depth else None


class RealCourses(unittest.TestCase):
    SHOWN = {"cards": ("section", "cards"), "problems": ("section", "probs"), "box": ("section|div", "box"), "figure": ("figure", ""), "widget": ("figure", "widget"),
             "code": ("div", "code"), "table": ("div", "scroll"), "text": ("p|pre", ""), "heading": ("h[1-4]", ""), "list": ("ul|ol", "")}

    def test_each_block_of_the_source_is_one_element_of_the_page(self):
        for c in library.courses():
            if not c.built or source.changed_files(c): continue
            chapters = source.texts(c); self.assertEqual(source.problems(c, chapters), [])
            for f, t in chapters.items():
                self.assertEqual(str(t), f.read_text(encoding="utf-8")); page = Elements(library.read(c.web / f"{t.meta['id']}.html")).out
                self.assertEqual(len(page), len(t.blocks), f)
                for (tag, cls), b in zip(page, t.blocks):
                    want = self.SHOWN[source.kind(b)]; self.assertTrue(re.fullmatch(want[0], tag) and want[1] in cls, (f, tag, cls, b[:60]))


class SmallCourse(unittest.TestCase):
    """A small course in a git repository of its own."""
    def setUp(self):
        d = tempfile.TemporaryDirectory(); self.addCleanup(d.cleanup); self.repo = Path(d.name).resolve() / "school"; root = self.repo / "generated-materials"; self.src = root / "maths/sums/src"
        for f, text in {"_kit/build.py": "", "README.md": "", "maths/sums/src/book.json": '{"title": "Sums"}', "maths/sums/src/chapters/01-one.md": CHAPTER, "maths/sums/src/code/add.py": '"""Add."""\nprint(1 + 1)\n',
                        "maths/sums/src/chapters/02-two.md": CHAPTER.replace("id: one", "id: two").replace("n: 1", "n: 2").replace("eq:sum", "eq:other").replace("{{code add.py | Adding}}", "Words.")}.items(): source.write(root / f, text)
        locked = {p.relative_to(root).as_posix(): source.digest(p.read_bytes()) for p in self.src.rglob("*.*") if p.is_file()}
        source.write(root / "maths/sums/build.lock.json", json.dumps({"web": {"inputs": locked}}))
        for f in ("index", "one", "two"): source.write(root / f"maths/sums/web/{f}.html", PAGE.format(t=f, b="").replace('data-ch="x"', f'data-ch="{f}"'))
        self.git("init", "-q", "-b", "main"); self.git("config", "user.name", "Ann"); self.git("config", "user.email", "ann@example.org"); self.git("config", "commit.gpgsign", "false"); self.git("add", "-A"); self.git("commit", "-qm", "Start")
        for where, name, value in ((library, "ROOT", root), (work, "DATA", self.repo / ".open-school")): old = getattr(where, name); setattr(where, name, value); self.addCleanup(setattr, where, name, old)
        self.id = {"course": "maths/sums", "chapter": "one"}; self.file = self.src / "chapters/01-one.md"

    def git(self, *a): return subprocess.run(["git", "-C", str(self.repo), *a], check=True, capture_output=True, text=True).stdout


class Editing(SmallCourse):
    def state(self): return self.ok("chapter", self.id, False)
    def ok(self, name, q, change=True): status, a = api.call(name, q, change); self.assertEqual(status, 200, a); return a
    def no(self, name, q, says): status, a = api.call(name, q, True); self.assertEqual(status, 400, a); self.assertIn(says, a["error"])
    def edit(self, *splices, **more): return {**self.id, "version": self.state()["version"], "splices": [dict(zip(("at", "remove", "add"), s)) for s in splices], **more}

    def test_blocks(self): self.assertEqual([b["kind"] for b in self.state()["blocks"]], ["text", "heading", "code", "text", "list", "cards", "text"])

    def test_edit_touches_only_that_passage(self):
        a = self.ok("edit", self.edit((0, 1, ["Other words, see {@eq:sum}."]))); self.assertEqual([o for o in a["ops"] if o[0] != "equal"], [("replace", 0, 1, 0, 1)])
        self.assertEqual(self.file.read_text(), CHAPTER.replace("First words, see {@eq:sum} and {@ch:two}.", "Other words, see {@eq:sum}."))
        self.assertEqual(self.git("diff", "--numstat").split()[:2], ["1", "1"]); self.assertIn(" data-changed", app.answer("/maths/sums/one.html")[2].decode()); self.assertNotIn(" data-changed", app.answer("/maths/sums/two.html")[2].decode())
        self.ok("edit", self.edit((0, 1, [a["base"][0]["text"]]))); self.assertEqual(self.file.read_text(), CHAPTER)

    def test_add_delete_and_move(self):
        self.ok("edit", self.edit((7, 0, ["At the end.\n\nTwice."]))); self.assertEqual(len(self.state()["blocks"]), 9); self.assertTrue(self.file.read_text().endswith("Last words.\n\nAt the end.\n\nTwice.\n"))
        self.ok("edit", self.edit((7, 2, []))); self.assertEqual(self.file.read_text(), CHAPTER)
        self.ok("edit", self.edit((0, 0, ["Before all."]))); self.ok("edit", self.edit((0, 1, []))); self.assertEqual(self.file.read_text(), CHAPTER)
        self.ok("edit", self.edit((6, 1, []), (0, 0, ["Last words."]))); self.assertEqual(self.state()["blocks"][0]["text"], "Last words.")

    def test_each_change_is_told_apart(self):
        a = self.ok("edit", self.edit((0, 1, ["New one.", "First words, see {@eq:sum} and also {@ch:two}."]))); self.assertEqual([o[0] for o in a["ops"]], ["insert", "replace", "equal"])

    def test_what_would_stop_the_build_is_refused_and_nothing_is_written(self):
        for text, says in (("See {@fig:none}.", "referred to"), ("::: key Box\nno end", "not closed"), ("::: cards\nQ: One?\n:::", "needs an answer"), ("{{code none.py | x}}", "no program"), ("{{fig none | x}}", "no figure"),
                           ("a^[note", "side note"), ("$$x$$ {#eq:sum}", "used twice"), ("{{code add.py}}", "caption")): self.no("edit", self.edit((1, 0, [text])), says)
        self.no("edit", self.edit((3, 1, [])), "eq:sum"); self.assertEqual(self.file.read_text(), CHAPTER)

    def test_a_file_changed_by_something_else_is_not_overwritten(self):
        q = self.edit((0, 1, ["Mine."])); self.file.write_text(CHAPTER + "\nTheirs.\n"); self.no("edit", q, "changed by something else"); self.assertIn("Theirs.", self.file.read_text())

    def test_two_saves_at_once_do_not_lose_one(self):
        q = [self.edit((0, 1, [f"Text {i}."])) for i in range(6)]; got = []; t = [threading.Thread(target=lambda x=x: got.append(api.call("edit", x, True)[0])) for x in q]
        for x in t: x.start()
        for x in t: x.join()
        self.assertEqual(sorted(got), [200] + [400] * 5)

    def test_program_title_and_summary(self):
        a = self.ok("edit", self.edit((3, 0, ["{{code twice.py | Twice}}"]), programs={"twice.py": "print(2)"}, head={"title": "Newer\nname"})); self.assertEqual((self.src / "code/twice.py").read_text(), "print(2)\n"); self.assertEqual(a["head"]["title"], "Newer name")
        for name in ("../x.py", "a/b.py", "x.sh", "X.py"): self.no("edit", self.edit(programs={name: "1"}), "A program needs a name")

    def test_picture(self):
        png = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="); tag = "{{fig dot | One dot.}}"
        p = {"id": "dot", "type": "png", "w": 1, "h": 1, "data": base64.b64encode(png).decode(), "origin": 'A "dot" \\ é', "url": "https://example.org", "licence": "CC0-1.0", "credit": "Ann"}
        self.no("edit", self.edit((1, 0, [tag]), picture={**p, "licence": "CC-BY-NC-4.0"}), "licence"); self.no("edit", self.edit((1, 0, [tag]), picture={**p, "id": "../dot"}), "short name"); self.no("edit", self.edit((1, 0, [tag]), picture={**p, "data": base64.b64encode(b"<svg>").decode()}), "PNG or JPEG")
        self.assertFalse((self.src / "data").exists()); a = self.ok("edit", self.edit((1, 0, [tag]), picture=dict(p))); self.assertEqual(app.answer(a["pictures"]["dot"])[2], png)
        fig = self.repo / "fig"; fig.mkdir(); subprocess.run([app.sys.executable, str(self.src / "figures/dot.py")], cwd=self.src, env={**os.environ, "FIGDIR": str(fig)}, check=True); self.assertIn("data:image/png;base64,iVBOR", (fig / "dot-dark.svg").read_text())
        if app.sys.version_info >= (3, 11): import tomllib; self.assertEqual(tomllib.loads((self.src / "data/sources.toml").read_text(encoding="utf-8"))["file"][0]["origin"], 'A "dot" \\ é')

    def wait(self, job):
        for _ in range(100):
            a = self.ok("job", {"id": job}, False)
            if a["state"] != "running": return a
            time.sleep(.05)
        self.fail("still running")

    def test_run_and_stop_a_program(self):
        self.assertEqual(self.wait(self.ok("run", {**self.id, "code": "import add\nprint('é')"})["job"])["out"], "2\né\n"); self.assertIn("ZeroDivisionError", self.wait(self.ok("run", {**self.id, "code": "1/0"})["job"])["err"])
        j = self.ok("run", {**self.id, "code": "import time; time.sleep(60)"})["job"]; time.sleep(.3); self.ok("stop", {"id": j}); self.assertEqual(self.wait(j)["state"], "stopped")

    def test_undo_commit_and_new_change(self):
        self.ok("edit", self.edit((0, 1, ["Mine, {@eq:sum}."]), programs={"extra.py": "1"})); (self.repo / "other.txt").write_text("not a course")
        a = self.ok("changes", {}, False); self.assertEqual([(f["state"], f["unused"]) for f in a["files"]], [("changed", False), ("new", True)]); self.assertIn("+Mine", a["files"][0]["diff"]); self.assertEqual(a["files"][0]["page"], "/maths/sums/one.html")
        self.assertIn(b"+Mine", work.patch()); self.no("undo", {"path": "other.txt"}, "no changes"); self.ok("undo", {"path": a["files"][1]["path"]}); self.assertFalse((self.src / "code/extra.py").exists()); self.assertEqual(len(list((work.DATA / "undone").iterdir())), 1)
        self.no("commit", {"title": "x" * 73}, "72"); self.no("commit", {"title": "Say it", "branch": "-bad"}, "branch name"); a = self.ok("commit", {"title": "Say it better."}); self.assertEqual(a["branch"], "maths/say-it-better")
        self.assertEqual(self.git("log", "-1", "--format=%an|%s", "--name-only").split("\n")[0], "Ann|Say it better"); self.assertIn("?? other.txt", self.git("status", "--short")); self.assertEqual(self.git("diff", "main", "--name-only").split(), ["generated-materials/maths/sums/src/chapters/01-one.md"])

    def test_profile_and_folder(self):
        self.ok("name", {"name": "Zoë <b>"}); self.assertEqual(work.profile()["name"], "Zoë <b>"); self.assertIn("Zoë &lt;b&gt;", app.answer("/courses/")[2].decode()); self.assertEqual(self.git("status", "--short"), "")
        copy = self.repo.parent / "copy"; self.assertEqual(self.ok("folder", {"path": str(copy)}), {"offer": str(copy)}); self.ok("folder", {"path": str(copy), "copy": True}); self.assertEqual(library.ROOT, copy / "generated-materials")
        self.ok("edit", self.edit((0, 1, ["There, {@eq:sum}."]))); self.assertEqual(self.file.read_text(), CHAPTER); library.ROOT = self.repo / "generated-materials"; work.start(); self.assertEqual(library.ROOT, copy / "generated-materials")
        self.no("folder", {"path": "relative"}, "full path"); full = self.repo.parent / "full"; full.mkdir(); (full / "x").write_text("x"); self.no("folder", {"path": str(full)}, "other things in it")
        (work.DATA / "profile.json").write_text("{ half"); self.assertEqual(app.answer("/")[0], 200); self.no("name", {"name": "x"}, "cannot be read"); self.assertEqual((work.DATA / "profile.json").read_text(), "{ half")

    def tool(self, name, script):
        bin = self.repo.parent / "bin"; bin.mkdir(exist_ok=True); (bin / name).write_text("#!/bin/sh\n" + script); (bin / name).chmod(0o755)
        old = os.environ["PATH"]; os.environ["PATH"] = work.GH["PATH"] = f"{bin}{os.pathsep}{old}"; self.addCleanup(os.environ.__setitem__, "PATH", old); self.addCleanup(work.GH.__setitem__, "PATH", old)

    @unittest.skipIf(os.name == "nt", "the stand-in for the program is a shell script")
    def test_agent_answers_with_text_and_changes_nothing(self):
        self.no("ask", {**self.id, "wish": "x"}, "Connect an agent"); self.no("agent", {"agent": "sh"}, "not known")
        self.tool("claude", "cat > \"$0.in\"; printf '<<<PASSAGE\nNew words.\nPASSAGE>>>\nNOTES\nShorter.\n'"); self.ok("agent", {"agent": "claude"})
        a = self.wait(self.ok("ask", {**self.id, "kind": "text", "passage": "Old words.", "wish": "Shorter; $(touch x)"})["job"]); self.assertEqual(a["result"], {"text": "New words.", "notes": "Shorter."}); self.assertEqual(self.git("status", "--short"), "")
        self.assertIn("Old words.", (self.repo.parent / "bin/claude.in").read_text()); self.tool("claude", "echo no idea"); self.assertIn("no idea", self.wait(self.ok("ask", {**self.id, "kind": "text", "wish": "x"})["job"])["err"])

    @unittest.skipIf(os.name == "nt", "the stand-in for the program is a shell script")
    def test_contribute_sends_the_branch_to_a_fork_and_gives_the_form(self):
        up = self.repo.parent / "fork.git"; subprocess.run(["git", "init", "-q", "--bare", str(up)], check=True); self.git("config", f"url.{up}.insteadOf", "https://github.com/ann/open-school.git"); self.git("remote", "add", "origin", "git@github.com:adamcatto/open-school.git")
        self.tool("gh", """case "$*" in "api user"*) echo '{"login":"ann","name":"Ann","id":7}';; *POST*forks*) echo '{"full_name":"ann/open-school"}';; *branches*) echo 1;; *) echo '{"up":"adamcatto/open-school","push":false}';; esac\n""")
        self.assertEqual(self.ok("github", {})["user"]["login"], "ann"); self.no("contribute", {"title": "x"}, "Commit"); self.ok("edit", self.edit((0, 1, ["Mine, {@eq:sum}."]))); self.ok("commit", {"title": "Say it & more"})
        a = self.ok("contribute", {"title": "Say it & more", "what": "Why."}); self.assertTrue(a["url"].startswith("https://github.com/adamcatto/open-school/compare/main...ann:maths/say-it-more?expand=1&title=Say+it+%26+more&body="))
        self.assertIn("maths/say-it-more", subprocess.run(["git", "-C", str(up), "branch"], capture_output=True, text=True).stdout); self.assertNotIn("token", (work.DATA / "profile.json").read_text())


class Safety(unittest.TestCase):
    def setUp(self):
        self.server = app.Server(("127.0.0.1", 0), app.Handler); self.port = self.server.server_address[1]; threading.Thread(target=self.server.serve_forever, daemon=True).start(); self.addCleanup(self.server.server_close); self.addCleanup(self.server.shutdown)

    def ask(self, method, path, body=None, **headers):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5); self.addCleanup(c.close); h = {"Host": f"localhost:{self.port}", **{k.replace("_", "-"): v for k, v in headers.items()}}
        c.request(method, path, body, h); r = c.getresponse(); return r.status, r.read(), r.headers

    def test_other_websites_are_refused(self):
        own = {"Origin": f"http://localhost:{self.port}", "Content_Type": "application/json"}; post = lambda **h: self.ask("POST", "/_viewer/api/job", "{}", **{**own, **h})[0]
        self.assertEqual(post(), 404); self.assertEqual(post(Origin="https://evil.example"), 403); self.assertEqual(post(Origin="null"), 403); self.assertEqual(post(Content_Type="text/plain"), 403); self.assertEqual(post(Host="evil.example"), 403); self.assertEqual(post(Sec_Fetch_Site="cross-site"), 403)
        self.assertEqual(self.ask("POST", "/_viewer/api/job", "{}", Content_Type="application/json")[0], 403); self.assertEqual(self.ask("GET", "/", Host=f"evil.example:{self.port}")[0], 403); self.assertEqual(self.ask("GET", "/_viewer/api/me", Sec_Fetch_Site="cross-site")[0], 403)
        s, _, h = self.ask("GET", "/", Sec_Fetch_Site="cross-site"); self.assertEqual(s, 200); self.assertEqual(h["X-Frame-Options"], "SAMEORIGIN"); self.assertIsNone(h["Access-Control-Allow-Origin"])

    def test_changes_cannot_be_asked_for_with_a_link(self): self.assertEqual(self.ask("GET", "/_viewer/api/name?name=x")[0], 404)


class GitHub(BaseHTTPRequestHandler):
    """A stand-in for GitHub: a sign-in, and repositories with trees, commits, branches and pull requests, kept in memory."""
    @classmethod
    def start(cls, home, push=False):
        cls.home, cls.push, cls.trees, cls.commits, cls.blobs, cls.refs, cls.pulls, cls.tried, cls.challenge, cls.revoked, cls.gists, cls.scope, cls.between = home, push, {"T0": {}}, {}, {}, {}, [], [], None, [], [], "public_repo,gist", None
        s = ThreadingHTTPServer(("127.0.0.1", 0), cls); threading.Thread(target=s.serve_forever, args=(.05,), daemon=True).start(); return s, f"http://127.0.0.1:{s.server_address[1]}"

    def log_message(self, *a): pass

    def handle_any(self):
        n = int(self.headers.get("Content-Length") or 0); q = json.loads(self.rfile.read(n)) if n else {}; url = urlsplit(self.path); GitHub.tried.append((self.command, url.path))
        try: status, a = self.reply(self.command, url.path, q, dict(parse_qsl(url.query)))
        except KeyError as e: status, a = 404, {"message": f"Not Found {e}"}
        body = json.dumps(a).encode(); self.send_response(status)
        if status == 302: self.send_header("Location", a["to"])
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    do_GET = do_POST = do_PATCH = do_DELETE = handle_any

    def reply(self, how, path, q, args):
        G = GitHub; new = lambda store, letter, x: store.setdefault(f"{letter}{len(store) + 1}", x) is x and list(store)[-1]
        if path == "/login/oauth/authorize": G.challenge = args["code_challenge"]; return 302, {"to": args["redirect_uri"] + "?code=c0de&state=" + args["state"]}
        if path == "/login/oauth/access_token":
            made = base64.urlsafe_b64encode(hashlib.sha256(q["code_verifier"].encode()).digest()).rstrip(b"=").decode()
            return 200, {"access_token": "gho_key", "scope": G.scope} if (q["code"], q["client_secret"], made) == ("c0de", "secret", G.challenge) else {"error": "bad_verification_code"}
        if path.startswith("/applications/"): G.revoked.append(q["access_token"]); return 204, {}
        if self.headers.get("Authorization") != "Bearer gho_key": return 401, {"message": "Bad credentials"}
        if path == "/user": return 200, {"login": "ann", "id": 7, "name": "Ann A"}
        if path.startswith("/gists"): return self.gist(how, path.split("/")[2:], q)
        m = re.fullmatch(r"/repos/([^/]+/[^/]+)(/.*)?", path); repo, rest = m[1], m[2] or ""; refs = G.refs.setdefault(repo, {})
        if not rest: return 200, {"full_name": repo, "default_branch": "main", "permissions": {"push": G.push}}
        if rest == "/forks": G.refs["ann/open-school"] = {"main": "old", **G.refs.get("ann/open-school", {})}; return 202, {"full_name": "ann/open-school"}
        if repo == G.home and not G.push and how != "GET" and rest != "/pulls" and not rest.startswith("/pulls/"): return 403, {"message": "Must have push access"}
        if rest == "/git/blobs": return 201, {"sha": new(G.blobs, "B", base64.b64decode(q["content"]))}
        if rest == "/git/trees": return 201, {"sha": next((k for k, t in G.trees.items() if t == made), None) or new(G.trees, "T", made)} if (made := {**G.trees[q.get("base_tree", "T0")], **{x["path"]: x.get("content", G.blobs.get(x.get("sha"))) for x in q["tree"]}}) is not None else None
        if rest == "/git/commits": return 201, {"sha": new(G.commits, "C", q)}
        if rest.startswith("/git/commits/"): c = G.commits.get(rest[13:], {"tree": "T0"}); return 200, {"sha": rest[13:], "tree": {"sha": c["tree"]}}
        if rest == "/git/refs": refs[q["ref"][11:]] = q["sha"]; return 201, {}
        if rest.startswith("/git/ref/heads/"): return 200, {"object": {"sha": refs[rest[15:]]}}
        if rest.startswith("/git/refs/heads/"): refs[rest[16:]]; refs[rest[16:]] = q["sha"]; return 200, {}
        if rest.startswith("/compare/"): return 200, {"behind_by": 0}
        if rest == "/pulls" and how == "GET": return 200, [p for p in G.pulls if (args["state"] == "all" or p["state"] == "open") and args.get("head", p["asked"]["head"]) == p["asked"]["head"]]
        if rest.endswith("/files"): return 200, [{"filename": f} for f in G.pulls[int(rest.split("/")[2]) - 1]["files"]]
        if rest == "/pulls":
            owner, branch = q["head"].split(":"); G.pulls.append({"number": len(G.pulls) + 1, "state": "open", "title": q["title"], "body": q["body"], "html_url": f"https://github.com/{repo}/pull/{len(G.pulls) + 1}", "asked": q, "user": {"login": "ann"}, "created_at": "2026-12-23T10:00:00Z", "merged_at": None, "files": ["generated-materials/maths/sums/src/chapters/01-one.md"], "head": {"ref": branch, "repo": {"full_name": f"{owner}/open-school"}}}); return 201, G.pulls[-1]
        if rest.startswith("/pulls/"):
            p = G.pulls[int(rest[7:]) - 1]; p["head"]["sha"] = G.refs[p["head"]["repo"]["full_name"]][p["head"]["ref"]]; p.update(q); return 200, p
        raise KeyError(path)


    def gist(self, how, at, q):
        """Gists with all their versions. What GitHub.between holds is written by another device just before the next change."""
        G = GitHub; show = lambda g, n=-1: {"id": g["id"], "created_at": g["id"], "html_url": f"https://gist.github.com/ann/{g['id']}", "files": {k: {"content": v} for k, v in g["versions"][n].items()}, "history": [{"version": f"v{i}"} for i in reversed(range(len(g["versions"])))]}
        if not at and how == "GET": return 200, [show(g) for g in G.gists]
        if not at: G.gists.append({"id": f"g{len(G.gists)}", "public": q["public"], "versions": [{k: v["content"] for k, v in q["files"].items()}]}); return 201, show(G.gists[-1])
        g = next((g for g in G.gists if g["id"] == at[0]), None)
        if not g: return 404, {"message": "Not Found"}
        if how == "PATCH":
            for files in filter(None, (G.between, q["files"])): new = {**g["versions"][-1], **{k: v and v["content"] for k, v in files.items()}}; g["versions"].append({k: v for k, v in new.items() if v})
            G.between = None
        return 200, show(g, int(at[1][1:]) if len(at) > 1 else -1)


class Site(SmallCourse):
    """The public site where readers contribute, with a stand-in for GitHub."""
    def setUp(self):
        super().setUp(); source.write(self.repo / "generated-materials/README.md", "| [Sums](maths/sums/) | 2 chapters, 0 figures (0 interactive), 1 Python programs, 2 recall cards, 0 problems |\n")
        github, at = GitHub.start("school/open-school"); self.addCleanup(github.server_close); self.addCleanup(github.shutdown)
        for where, name, value in ((send, "WEB", at), (send, "API", at), (send, "ID", "id"), (send, "SECRET", "secret"), (send, "HOME", "school/open-school"), (app.pages, "EDITING", False), (app.pages, "SITE", True)):
            old = getattr(where, name); setattr(where, name, value); self.addCleanup(setattr, where, name, old)
        self.server = app.Server(("127.0.0.1", 0), app.SiteHandler); self.port = self.server.server_address[1]; threading.Thread(target=self.server.serve_forever, args=(.05,), daemon=True).start(); self.addCleanup(self.server.server_close); self.addCleanup(self.server.shutdown)
        self.draft, self.cookie = {}, ""; self.before = self.disk()

    def tearDown(self): self.assertEqual(self.disk(), self.before, "the site wrote something")
    def disk(self): return {p: p.read_bytes() for p in self.repo.rglob("*") if p.is_file()}

    def ask(self, method, path, body=None, **headers):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10); self.addCleanup(c.close); h = {"Host": f"localhost:{self.port}", "Cookie": self.cookie, **{k.replace("_", "-"): v for k, v in headers.items()}}
        c.request(method, path, body, h); r = c.getresponse(); return r.status, r.read(), r.headers

    def call(self, name, q, says=None, **headers):
        s, b, h = self.ask("POST", f"/_viewer/api/{name}", json.dumps({"course": "maths/sums", "draft": self.draft, **q}), **{"Origin": f"http://localhost:{self.port}", "Content_Type": "application/json", **headers}); a = json.loads(b)
        if says is not None: self.assertIn(says, a["error"]); self.assertGreaterEqual(s, 400); return
        self.assertEqual(s, 200, a); self.draft = a.pop("draft", self.draft); return a

    def change(self, *splices, says=None, **more):
        v = self.call("chapter", {"chapter": "one"})["version"]; return self.call("edit", {"chapter": "one", "version": v, "splices": [dict(zip(("at", "remove", "add"), s)) for s in splices], **more}, says)

    def sign_in(self):
        s, _, h = self.ask("GET", "/_viewer/sign-in?to=/maths/sums/one.html"); self.assertEqual(s, 302); self.assertIn("scope=public_repo", h["Location"]); self.cookie = h["Set-Cookie"].split(";")[0]
        for x in ("HttpOnly", "Secure", "SameSite=Lax"): self.assertIn(x, h["Set-Cookie"])
        c = http.client.HTTPConnection(urlsplit(h["Location"]).netloc); c.request("GET", h["Location"][len(send.WEB):]); back = c.getresponse().headers["Location"]; c.close(); return urlsplit(back)

    def signed_in(self):
        b = self.sign_in(); s, _, h = self.ask("GET", f"{b.path}?{b.query}"); self.assertEqual((s, h["Location"]), (302, "/maths/sums/one.html")); self.cookie = next(c for c in h.get_all("Set-Cookie") if "Max-Age=0" not in c).split(";")[0]

    def test_a_draft_goes_with_the_reader_and_nothing_is_written(self):
        a = self.change((0, 1, ["Mine, {@eq:sum}."])); self.assertEqual([o for o in a["ops"] if o[0] == "equal"], [["equal", 1, 7, 1, 7]]); self.assertEqual(list(self.draft["files"]), ["chapters/01-one.md"]); self.assertFalse(a["behind"])
        self.assertEqual(self.call("chapter", {"chapter": "one"})["blocks"][0]["text"], "Mine, {@eq:sum}."); c = self.call("changes", {}); self.assertEqual((c["files"][0]["page"], c["files"][0]["state"]), ("/maths/sums/one.html", "changed")); self.assertIn("+Mine", c["files"][0]["diff"])
        self.change((0, 1, [a["base"][0]["text"]])); self.assertEqual(self.draft, {"files": {}, "base": {}})
        self.change((0, 1, ["See {@fig:none}."]), says="referred to"); self.change(programs={"add.py": "1"}, says="own computer")

    def test_drafts_that_reach_for_other_files_are_refused(self):
        for f in ("../../../policies/check.py", "code/add.py", "chapters/../book.json", "chapters/09-new.md", "book.json", "/etc/passwd"): self.draft = {"files": {f: "x"}, "base": {}}; self.call("changes", {}, says="")
        self.draft = {"files": {"chapters/01-one.md": CHAPTER.replace("id: one", "id: other")}, "base": {}}; self.call("changes", {}, says="cannot be read")
        for bad in ({"files": [1]}, {"files": {"chapters/01-one.md": 7}}, {"files": {"chapters/01-one.md": "x" * 300_000}}, {"files": {"data/x.png": "text"}}): self.draft = bad; self.call("changes", {}, says="")

    def test_a_draft_follows_the_published_course(self):
        self.change((0, 1, ["Mine, {@eq:sum}."]), (7, 0, ["At the end."])); keep = self.draft
        self.file.write_text(CHAPTER.replace("Last words.", "Their last words.").replace("title: First", "title: Newer")); a = self.call("chapter", {"chapter": "one"})
        self.assertEqual(([b["text"] for b in a["blocks"]][0], [b["text"] for b in a["blocks"]][-2:], a["head"]["title"], a["clashes"], a["behind"]), ("Mine, {@eq:sum}.", ["Their last words.", "At the end."], "Newer", [], True))
        self.draft = keep; self.file.write_text(CHAPTER.replace("First words", "Their words")); a = self.call("chapter", {"chapter": "one"}); self.assertEqual((a["blocks"][0]["text"], a["clashes"]), ("Mine, {@eq:sum}.", ["First"]))
        self.file.write_text(keep["files"]["chapters/01-one.md"]); self.call("chapter", {"chapter": "one"}); self.assertEqual(self.draft["files"], {}); self.file.write_text(CHAPTER)

    def test_sign_in_must_have_begun_in_this_browser(self):
        b = self.sign_in(); mine, self.cookie = self.cookie, ""; self.assertEqual(self.ask("GET", f"{b.path}?{b.query}")[2]["Location"], "/changes/?sign-in=stopped"); self.cookie = mine
        self.assertEqual(self.ask("GET", b.path + "?code=c0de&state=other")[2]["Location"], "/changes/?sign-in=stopped"); self.assertEqual(self.ask("GET", b.path + "?error=access_denied")[2]["Location"], "/changes/?sign-in=stopped")
        with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(self.ask("GET", f"{b.path}?{b.query.replace('c0de', 'wrong')}")[2]["Location"], "/changes/?sign-in=failed")
        for to in ("//evil.example", "https://evil.example", "/\\evil.example", "/a%0d%0aSet-Cookie:x"): self.assertIn("|/changes/;", self.ask("GET", f"/_viewer/sign-in?to={to}")[2]["Set-Cookie"], to)

    def test_who_is_signed_in_and_signing_out(self):
        me = lambda: json.loads(self.ask("GET", "/_viewer/api/me")[1]); self.assertIsNone(me()["login"]); self.signed_in(); self.assertEqual(me(), {"login": "ann", "name": "Ann A", "follows": True}); s, b, h = self.ask("GET", "/_viewer/api/me"); self.assertNotIn(b"gho_", b); self.assertEqual(h["Cache-Control"], "no-store")
        self.call("sign-out", {}); self.assertEqual(GitHub.revoked, ["gho_key"])

    def test_other_websites_cannot_ask(self):
        self.signed_in()
        for h in ({"Origin": "https://evil.example"}, {"Origin": "null"}, {"Origin": ""}, {"Content_Type": "text/plain"}): self.assertEqual(self.ask("POST", "/_viewer/api/contribute", "{}", **{"Origin": f"http://localhost:{self.port}", "Content_Type": "application/json", **h})[0], 403, h)
        self.assertEqual(self.ask("POST", "/_viewer/api/changes", "{}", Host="school.example", Origin="http://school.example", Content_Type="application/json")[0], 403); self.assertEqual(self.ask("POST", "/_viewer/api/changes", '{"course": "maths/sums"}', Host="school.example", Origin="https://school.example", Content_Type="application/json")[0], 200)

    def test_nothing_of_the_local_viewer_can_be_reached(self):
        for name in {*api.READ, *api.CHANGE} - {"chapter", "edit", "changes", "me", "contribute"}: self.call(name, {}, says="cannot do that"); self.assertEqual(self.ask("GET", f"/_viewer/api/{name}")[0], 404, name)
        for p in ("/profile/", "/_viewer/changes.patch", "/_viewer/setup.js", "/maths/sums/src/book.json", "/.git/config"): self.assertEqual(self.ask("GET", p)[0], 404, p)
        text = self.ask("GET", "/maths/sums/one.html")[1].decode()
        for x in ("site.js", "edit.js", "v-edit", "/changes/"): self.assertIn(x, text)
        self.assertNotIn("/profile/", text); self.assertNotIn(str(self.repo), text + self.ask("GET", "/changes/")[1].decode())

    CARDS = "::: cards\nQ: Two?\nA: Yes.\n:::"
    PNG = base64.b64encode(base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")).decode()

    def test_contribute_opens_a_pull_request_from_the_persons_own_account(self):
        p = {"id": "dot", "type": "png", "w": 1, "h": 1, "data": self.PNG[:16], "origin": "Made for this course.", "url": "https://example.org", "licence": "CC-BY-4.0", "credit": "Ann"}
        self.change((0, 1, ["Mine, {@eq:sum}."]), (7, 0, [self.CARDS, "{{fig dot | One dot.}}"]), picture=p); self.assertIsNone(self.draft["files"]["data/dot.png"])
        q = {"title": "Say it better.", "what": "Why.", "pictures": {"data/dot.png": {"data": self.PNG}}, "shots": [{"data": self.PNG}]}
        self.call("contribute", q, says="Sign in"); self.signed_in(); self.call("contribute", {**q, "what": ""}, says="Say what changes"); self.call("contribute", {**q, "pictures": {}}, says="one piece"); self.assertEqual(GitHub.pulls, [])
        a = self.call("contribute", q); self.assertEqual((a["number"], a["title"]), (1, "Say it better")); pull, refs = GitHub.pulls[0], GitHub.refs["ann/open-school"]; self.assertEqual((pull["asked"]["head"], pull["asked"]["base"]), ("ann:maths/say-it-better", "main"))
        c = GitHub.commits[refs["maths/say-it-better"]]; self.assertEqual((c["message"], c["author"], c["parents"]), ("Say it better", {"name": "Ann A", "email": "7+ann@users.noreply.github.com"}, [self.git("rev-parse", "HEAD").strip()]))
        files = GitHub.trees[c["tree"]]; here = "generated-materials/maths/sums/src/"; self.assertEqual(sorted(files), ["generated-materials/README.md", *(here + f for f in ("chapters/01-one.md", "data/dot.png", "data/sources.toml", "figures/dot.py"))])
        self.assertEqual(files[here + "data/dot.png"], base64.b64decode(self.PNG)); self.assertIn("Mine, ", files[here + "chapters/01-one.md"]); self.assertIn("2 chapters, 1 figures (0 interactive), 1 Python programs, 3 recall cards, 0 problems", files["generated-materials/README.md"])
        shots = refs["maths/screenshots"]; self.assertEqual(GitHub.commits[shots]["parents"], []); self.assertIn(f"![The changed page, picture 1 of 1](https://raw.githubusercontent.com/ann/open-school/{shots}/say-it-better/1.png)", pull["body"]); self.assertIn("- [ ] I have read", pull["body"])
        self.assertEqual(self.call("contribute", {**q, "shots": []})["number"], 1); self.assertEqual(len(GitHub.pulls), 1)     # the answer got lost and the person pressed again
        self.change((0, 1, ["Even better, {@eq:sum}."])); a = self.call("contribute", {**q, "title": "Say it best", "number": 1}); self.assertTrue(a["added"]); self.assertEqual(len(GitHub.pulls), 1); self.assertEqual(GitHub.commits[GitHub.refs["ann/open-school"]["maths/say-it-better"]]["message"], "Say it best")

    def test_unused_pictures_are_not_sent(self):
        p = {"id": "dot", "type": "png", "w": 1, "h": 1, "data": self.PNG[:16], "origin": "x", "url": "https://example.org", "licence": "CC-BY-4.0", "credit": "Ann"}
        self.change((0, 1, ["Mine, {@eq:sum}."]), (7, 0, ["{{fig dot | One dot.}}"]), picture=p); self.change((7, 1, [])); self.assertIn("data/dot.png", self.draft["files"]); self.assertEqual([f["path"] for f in self.call("changes", {})["files"]], ["chapters/01-one.md"])

    def test_someone_who_may_write_to_the_original_gets_no_copy(self):
        GitHub.push = True; self.signed_in(); self.change((0, 1, ["Mine, {@eq:sum}."])); self.call("contribute", {"title": "Say it", "what": "Why."}); self.assertIn("maths/say-it", GitHub.refs["school/open-school"]); self.assertNotIn(("POST", "/repos/school/open-school/forks"), GitHub.tried)

    def device(self):
        """A browser that is signed in: change(*splices) edits chapter one, and follow() brings it and the account together."""
        class Device:
            def __init__(d): d.draft, d.seen, d.touched = {}, None, False
            def change(d, *splices): self.draft = d.draft; self.change(*splices); d.draft, d.touched = self.draft, True
            def follow(d):
                mine = {"course": "maths/sums", **d.draft} if d.draft.get("files") else None; a = self.call("follow", {"seen": d.seen, "changed": {"draft:maths/sums": mine} if d.touched else {}})
                if "items" in a: d.draft = a["items"].get("draft:maths/sums", {})
                if a.get("id"): d.seen = {"id": a["id"], "version": a["version"]}
                d.touched = False; return a
            def text(d): return d.draft.get("files", {}).get("chapters/01-one.md", "")
        return Device()

    def test_changes_reach_every_device_of_the_account(self):
        self.call("follow", {}, says="Sign in"); self.signed_in(); phone, desk = self.device(), self.device(); self.assertEqual(desk.follow()["items"], {}); self.assertEqual(GitHub.gists, [])
        phone.change((0, 1, ["From the phone, {@eq:sum}."])); phone.follow(); self.assertFalse(GitHub.gists[0]["public"]); desk.follow(); self.assertIn("From the phone", desk.text()); self.assertTrue(desk.follow()["same"])
        desk.change((7, 0, ["From the desk."])); phone.change((0, 1, ["Again from the phone, {@eq:sum}."])); self.assertEqual(desk.follow()["clashes"], []); self.assertEqual(phone.follow()["clashes"], []); desk.follow()
        for d in (phone, desk): self.assertIn("Again from the phone", d.text()); self.assertIn("From the desk", d.text())
        phone.draft, phone.touched = {}, True; phone.follow(); desk.follow(); self.assertEqual(desk.draft, {})                  # sent or thrown away on one device: gone on the other

    def test_two_devices_that_changed_the_same_passage(self):
        self.signed_in(); phone, desk = self.device(), self.device(); phone.change((0, 1, ["Phone, {@eq:sum}."])); desk.change((0, 1, ["Desk, {@eq:sum}."]), (7, 0, ["More."])); phone.follow()
        self.assertEqual(desk.follow()["clashes"], ["First"]); self.assertIn("Desk, ", desk.text()); self.assertIn("Phone, ", str(GitHub.gists[0]["versions"][-2])); phone.follow(); self.assertEqual(phone.text(), desk.text())

    def test_two_devices_that_write_at_the_same_moment(self):
        self.signed_in(); phone, desk = self.device(), self.device(); phone.change((0, 1, ["Phone, {@eq:sum}."])); phone.follow(); desk.follow()
        phone.change((7, 0, ["Late words."])); name = "draft.maths.sums.json"; GitHub.between = {name: {"content": json.dumps({"name": "draft:maths/sums", "kept": {"course": "maths/sums", **phone.draft}})}}
        desk.change((0, 1, ["Desk, {@eq:sum}."])); desk.follow(); self.assertIn("Desk, ", desk.text()); self.assertIn("Late words.", desk.text()); self.assertIn("Late words.", GitHub.gists[0]["versions"][-1][name])

    def test_a_deleted_gist_is_made_again_from_what_the_device_has(self):
        self.signed_in(); d = self.device(); d.change((0, 1, ["Mine, {@eq:sum}."])); d.follow(); GitHub.gists.clear(); self.assertEqual(d.follow(), {"all": True}); self.assertIn("Mine, ", d.text())
        d.seen, d.touched = None, True; d.follow(); self.assertEqual(len(GitHub.gists), 1); self.assertIn("Mine, ", d.text())

    def test_only_drafts_and_sent_changes_are_kept_on_the_account(self):
        self.signed_in(); sent = {"url": "https://github.com/school/open-school/pull/1", "number": 1, "title": "x", "at": 1, "draft": {}}
        for name, x in (("other", {}), ("draft:maths/sums", {"course": "maths/other", "files": {}, "base": {}}), ("sent:1", {**sent, "url": "javascript:alert(1)"}), ("sent:2", sent)): self.call("follow", {"changed": {name: x}}, says="cannot be read")
        self.assertEqual(GitHub.gists, []); self.assertEqual(self.call("follow", {"changed": {"sent:1": sent}})["items"], {"sent:1": sent})

    def test_without_the_second_permission_changes_stay_in_the_browser(self):
        GitHub.scope = "public_repo"; self.signed_in(); self.assertEqual(json.loads(self.ask("GET", "/_viewer/api/me")[1]), {"login": "ann", "name": "Ann A", "follows": False})

    def test_own_pull_requests_are_listed(self):
        self.signed_in(); self.change((0, 1, ["Mine, {@eq:sum}."])); self.call("contribute", {"title": "Say it", "what": "Why."}); GitHub.pulls += [{**GitHub.pulls[0], "number": 2, "user": {"login": "bob"}}, {**GitHub.pulls[0], "number": 3, "state": "closed", "merged_at": "2026-12-23"}, {**GitHub.pulls[0], "number": 4, "files": ["README.md"]}]
        self.assertEqual([(p["number"], p["state"], p["text"]) for p in self.call("pulls", {})["pulls"]], [(1, "waits for review", True), (3, "accepted", False), (4, "waits for review", False)])

    def test_a_key_that_ended_signs_the_person_out(self):
        self.signed_in(); self.change((0, 1, ["Mine, {@eq:sum}."])); self.cookie = f"{app.SiteHandler.KEY}=" + base64.urlsafe_b64encode(b'{"token": "gone"}').decode(); self.call("contribute", {"title": "Say it", "what": "Why."}, says="Sign in again")


class Counts(unittest.TestCase):
    def test_the_catalogue_is_counted_as_the_checker_counts_it(self):
        text = library.read(library.ROOT / "README.md")
        for c in library.courses(): self.assertIn(drafts.counts(source.texts(c)), text)


class Public(unittest.TestCase):
    """The server with --public and not registered with GitHub, started as a web host starts it, on the real courses."""
    @classmethod
    def setUpClass(cls):
        with socket.socket() as s: s.bind(("127.0.0.1", 0)); cls.port = s.getsockname()[1]
        cls.program = subprocess.Popen([app.sys.executable, str(app.HERE), "--public"], env={**{k: v for k, v in os.environ.items() if not k.startswith("GITHUB_CLIENT_")}, "PORT": str(cls.port)}, stdout=subprocess.PIPE, text=True)
        cls.addClassCleanup(cls.program.stdout.close); cls.addClassCleanup(cls.program.wait); cls.addClassCleanup(cls.program.kill); cls.said = cls.program.stdout.readline()
        cls.course = next(c for c in library.courses() if c.built); cls.chapter = cls.course.url + cls.course.parts[0][1][0].file

    def ask(self, method, path, body=None, **headers):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10); self.addCleanup(c.close)
        c.request(method, path, body, {"Host": "open-school.example", **{k.replace("_", "-"): v for k, v in headers.items()}}); r = c.getresponse(); return r.status, r.read(), r.headers

    def test_anyone_can_read(self):
        self.assertIn(str(self.port), self.said)
        for p in ("/", "/courses/", self.course.url, self.chapter, self.course.url + "book.js", "/_viewer/viewer.js"): self.assertEqual(self.ask("GET", p)[0], 200, p)
        s, body, h = self.ask("HEAD", "/"); self.assertEqual((s, body), (200, b"")); self.assertGreater(int(h["Content-Length"]), 0)

    def test_pages_offer_nothing_to_edit_or_set_up(self):
        for p in ("/", "/courses/", self.course.url, self.chapter, "/nope"):
            text = self.ask("GET", p)[1].decode()
            for x in ("/profile/", "/changes/", "edit.js", "edit.css", "kitmark.js", "setup.js", "site.js", "contribute.js", "v-edit", "v-you", "data-course", str(library.ROOT.parent)): self.assertNotIn(x, text, p)

    def test_nothing_of_the_editor_can_be_reached(self):
        for name in [*api.READ, *api.CHANGE]:
            self.assertEqual(self.ask("GET", f"/_viewer/api/{name}")[0], 404, name)
            for method in ("POST", "PUT", "DELETE", "PATCH", "OPTIONS"): self.assertEqual(self.ask(method, f"/_viewer/api/{name}", "{}", Origin="http://open-school.example", Content_Type="application/json")[0], 501, name)
        for p in ("/profile/", "/changes/", "/_viewer/changes.patch", "/_viewer/formulas.js", "/_viewer/sign-in", "/_viewer/signed-in", *(f"/_viewer/{f}" for f in {**app.EDITOR, **app.SITE}), f"/_viewer/picture{self.course.url}a.png", self.course.url + "src/book.json",
                  self.course.url + "..%2fsrc/book.json", self.course.url + "%2fetc/passwd", "/.open-school/profile.json", "/.git/config"): self.assertEqual(self.ask("GET", p)[0], 404, p)
        self.assertIn(self.ask("GET", self.course.url + "%00")[0], (400, 404)); self.assertIn(self.ask("GET", self.course.url + "x" * 5000)[0], (400, 404))

    def test_a_file_is_sent_again_only_when_it_changed(self):
        s, body, h = self.ask("GET", self.chapter); self.assertEqual(s, 200)
        for tag in (h["ETag"], "W/" + h["ETag"]): self.assertEqual(self.ask("GET", self.chapter, If_None_Match=tag)[:2], (304, b""))
        self.assertEqual(self.ask("GET", self.chapter, If_None_Match='"other"')[1], body)

    def test_a_wrong_port_is_explained(self):
        r = subprocess.run([app.sys.executable, str(app.HERE), "--public"], env={**os.environ, "PORT": "x"}, capture_output=True, text=True); self.assertEqual(r.returncode, 1); self.assertIn("not a number", r.stderr)


class Deploy(unittest.TestCase):
    """deploy.py, with a stand-in for Render."""
    def render(self, status):
        asked = []
        class Render(BaseHTTPRequestHandler):
            def do_POST(self): asked.append(self.path); self.send_response(status); self.send_header("Content-Length", "0"); self.end_headers()
            def log_message(self, *a): pass
        server = ThreadingHTTPServer(("127.0.0.1", 0), Render); threading.Thread(target=server.serve_forever, daemon=True).start(); self.addCleanup(server.server_close); self.addCleanup(server.shutdown)
        old = deploy.HOOKS; deploy.HOOKS = f"http://127.0.0.1:{server.server_address[1]}/deploy/"; self.addCleanup(setattr, deploy, "HOOKS", old); return deploy.HOOKS + "srv-1?key=hidden", asked

    def test_a_deploy_is_asked_for_once(self):
        for status, says in ((200, "has started"), (202, "after it")): hook, asked = self.render(status); self.assertIn(says, deploy.by_hook(hook)); self.assertEqual(asked, ["/deploy/srv-1?key=hidden"])

    def test_a_refusal_is_explained_without_showing_the_hook(self):
        for status, says in ((401, "no key"), (404, "does not know"), (409, "suspended"), (500, "refused")):
            hook, _ = self.render(status)
            with self.assertRaises(SystemExit) as e: deploy.by_hook(hook)
            self.assertIn(says, str(e.exception)); self.assertNotIn("hidden", str(e.exception))
        with self.assertRaises(SystemExit) as e: deploy.by_hook("https://evil.example/?key=hidden")
        self.assertIn("not a Render deploy hook", str(e.exception)); self.assertNotIn("hidden", str(e.exception))

    def test_an_action_without_the_secret_says_so(self):
        r = subprocess.run([app.sys.executable, str(app.HERE / "deploy.py")], env={**os.environ, "GITHUB_ACTIONS": "true", deploy.VARIABLE: ""}, capture_output=True, text=True)
        self.assertEqual(r.returncode, 1); self.assertIn("no secret named RENDER_DEPLOY_HOOK_URL", r.stderr)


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
