#!/usr/bin/env python3
"""Prove the checker works: a tiny valid repository passes, and one break per rule fails.

    python3 policies/test_check.py
"""
import fnmatch, hashlib, json, re, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import check                                                                    # noqa: E402

G = "generated-materials"
T = f"{G}/maths/counting"
CARDS = "\n::: cards\nQ: One?\nA: 1\nQ: Two?\nA: 2\n:::\n"
CAPTION = "Three dots in a row, which is what the number three means."
CHAPTER = f"---\nid: one\nn: 1\npart: Start\ntitle: One\nlede: Count.\n---\n\nText.\n{CARDS}\nMore.\n\n{{{{fig dots | {CAPTION}}}}}\n{CARDS}\n::: problems\nP: Count.\nS: 1\nP: Again.\nS: 2\n:::\n"
PAGE = '<!DOCTYPE html>\n<html lang="en"><head><title>One</title><meta name="viewport" content="width=device-width"></head><body><h1 id="a">One</h1><a href="#a">up</a><img src="dots.svg" alt="dots"></body></html>\n'
CSS = ":root{" + "".join(f"--{k}:light-dark({a},{b});" for k, a, b in [("bg", "#fff", "#111"), ("ink", "#111", "#eee"), ("mute", "#555", "#bbb"), ("red", "#a00", "#f99"), ("blue", "#009", "#aaf"), ("fill", "#eee", "#222"), ("wash", "#fee", "#322")]) + "}\n"


class Sandbox:
    """A throwaway repository that obeys every rule."""
    def __init__(self, root):
        self.root = Path(root); self.git("init", "-q", "-b", "main")
        for f in ("rules.toml", "check.py", "test_check.py"): self.write(f"policies/{f}", (HERE / f).read_text(encoding="utf-8"))
        self.write("policies/waivers.toml", "")
        self.write(f"{T}/README.md", "# Counting\n"); self.write(f"{T}/src/chapters/01-one.md", CHAPTER)
        self.write(f"{T}/src/book.json", json.dumps(dict(authors=["Ann"], made_with="By hand.", reviewed_by=[])))
        self.write(f"{T}/src/code/count.py", '"""Count to three."""\nprint(sum([1, 1, 1]))\n')
        self.write(f"{T}/src/data/n.csv", "1\n"); self.write(f"{T}/src/data/sources.toml", '[[file]]\nname = "n.csv"\nmade_by = "code/count.py"\n')
        self.write(f"{T}/web/index.html", PAGE); self.write(f"{T}/web/dots.svg", "<svg/>"); self.write(f"{T}/counting.pdf", "pdf")
        self.write(f"{G}/_kit/style.css", CSS)
        self.write(f"{G}/README.md", f"| Maths | [Counting](maths/counting/) | 1 chapters, 1 figures (0 interactive), 0 Python programs, 4 recall cards, 2 problems | not yet reviewed |\n")
        self.build(); self.write("policies/RULES.md", check.rules_page(check.Repo(root).register)); self.commit("Add counting")

    def write(self, f, text): p = self.root / f; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8")
    def edit(self, f, a, b):
        t = (self.root / f).read_text(encoding="utf-8"); assert a in t, (f, a); self.write(f, t.replace(a, b, 1))
    def git(self, *a, **env):
        subprocess.run(["git", "-C", str(self.root), "-c", "user.name=Ann", "-c", "user.email=ann@example.org", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *a], check=True, capture_output=True)
    def commit(self, message, *a): self.git("add", "-A"); self.git("commit", "-q", "--allow-empty", "-m", message, *a)
    def build(self):
        h = lambda fs: {f.relative_to(self.root / G).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()[:16] for f in fs if f.is_file()}
        t = self.root / T; src = [f for d in (self.root / G / "_kit", t / "src") for f in d.rglob("*") if f.name != "sources.toml"]
        self.write(f"{T}/build.lock.json", json.dumps(dict(web=dict(inputs=h(src), outputs=h((t / "web").rglob("*"))), pdf=dict(inputs=h(src), outputs=h(t.glob("*.pdf"))))))
    pull_request = ""
    def failures(self, **k): return check.run(check.Repo(self.root, pull_request=self.pull_request), **k)[0]


CH, WEB, CODE = f"{T}/src/chapters/01-one.md", f"{T}/web/index.html", f"{T}/src/code/count.py"
TOKEN = "gh" + "p_" + "a" * 36                       # split, so that this file passes REPO-5

def reword(s, text="Reword\n\nWhy: it was unclear.", also=lambda s: None):
    """A pull request that changes a sentence and rebuilds, and whatever `also` does."""
    s.git("update-ref", "refs/remotes/origin/main", "main"); s.git("checkout", "-qb", "maths/reword"); s.edit(CH, "Text.", "Clearer text."); also(s); s.build(); s.commit("Reword"); s.pull_request = text

def from_branch(s, name): s.git("checkout", "-qb", name); s.pull_request = "Add cells\n\n![A cell](x.png)"

def merge_pictures(s):
    """Merge a picture branch under a harmless name, then delete the picture, so that only the history shows it."""
    s.git("checkout", "-q", "--orphan", "add-cells"); s.git("rm", "-rqf", "."); s.write("cell.png", "x"); s.commit("Add pictures")
    s.git("checkout", "-q", "main"); s.git("merge", "-q", "--allow-unrelated-histories", "-m", "Merge pictures", "add-cells"); s.git("rm", "-q", "cell.png"); s.commit("Remove picture")

# One or more ways to break each rule. POL-1 insists that every check appears here.
BREAK = {
    "REPO-1": [lambda s: s.write("notes/x.txt", "x"), lambda s: s.write(f"{G}/maths/x.txt", "x")],
    "REPO-2": [lambda s: s.write(f"{T}/src/my file.txt", "x"), lambda s: s.write(f"{G}/Maths/Sets/README.md", "x")],
    "REPO-3": [lambda s: s.write(f"{T}/src/notes.aux", "x")],
    "REPO-4": [lambda s: s.write(f"{T}/src/big.txt", "x" * 100_000_001)],
    "REPO-5": [lambda s: s.write(f"{T}/src/key.txt", TOKEN), lambda s: s.write(f"{T}/src/c.py", "pass" + "word = 'correct-horse'")],
    "REPO-6": [lambda s: s.write(f"{T}/README.md", "[x](gone.md)"), lambda s: s.write(f"{T}/README.md", "# A\n[x](#b)")],
    "REPO-7": [lambda s: s.edit(f"{G}/README.md", "4 recall", "5 recall"), lambda s: s.edit(f"{G}/README.md", "not yet reviewed", "reviewed"),
               lambda s: s.write(f"{G}/README.md", "")],
    "TOPIC-1": [lambda s: (s.root / T / "README.md").unlink(), lambda s: s.edit(f"{T}/src/book.json", '["Ann"]', "[]")],
    "TOPIC-2": [lambda s: s.edit(CH, "lede: Count.\n", ""), lambda s: s.edit(CH, "n: 1", "n: 2")],
    "TOPIC-3": [lambda s: s.edit(CH, "P: Again.\nS: 2\n", ""), lambda s: s.edit(CH, "A: 2\n", "")],
    "TOPIC-4": [lambda s: s.edit(CH, CARDS, "")],
    "TOPIC-5": [lambda s: s.edit(CH, CAPTION, "Dots.")],
    "DATA-1": [lambda s: s.write(f"{T}/src/data/m.csv", "2\n"), lambda s: s.edit(f"{T}/src/data/sources.toml", "made_by", "origin")],
    "CODE-1": [lambda s: s.write(CODE, "print(1)\n"), lambda s: s.write(CODE, '"""X."""\nimport subprocess\n'),
               lambda s: s.write(CODE, '"""X."""\nimport pandas\n'), lambda s: s.write(CODE, '"""X."""\neval("1")\n'), lambda s: s.write(CODE, '"""X."""\n(')],
    "CODE-2": [lambda s: s.write(CODE, '"""X."""\n1 / 0\n')],
    "WEB-1": [lambda s: s.edit(WEB, "dots.svg", "https://example.org/dots.svg"), lambda s: s.write(f"{T}/web/a.js", 'fetch("https://example.org")')],
    "WEB-2": [lambda s: s.edit(WEB, ' alt="dots"', ""), lambda s: s.edit(WEB, ' lang="en"', ""), lambda s: s.edit(WEB, "<img ", '<img id="a" ')],
    "WEB-3": [lambda s: s.edit(WEB, "#a", "#b"), lambda s: s.edit(WEB, "dots.svg", "gone.svg")],
    "WEB-4": [lambda s: s.edit(f"{G}/_kit/style.css", "#555", "#999")],
    "BUILD-1": [lambda s: s.edit(CH, "Text.", "New text."), lambda s: s.edit(WEB, "up", "down"), lambda s: s.write(f"{T}/web/extra.html", PAGE)],
    "GIT-1": [lambda s: s.commit("Add\n\nCo-authored-by: Claude <noreply@" + "anthropic.com>"), lambda s: s.commit("Add", "--author=Copilot <c@example.org>"),
              lambda s: s.commit("Add\n\nGenerated with [Claude Code](x)")],
    "GIT-2": [lambda s: s.commit("x" * 73), lambda s: s.commit("Add this.")],
    "GIT-3": [lambda s: s.git("checkout", "-qb", b) for b in ("claude/add-cells", "Add-Cells", "cells", "stoic-hopper-9a8j2t", "fix-1766426593", "codex/add-cells")],
    "GIT-4": [lambda s, t=t: setattr(s, "pull_request", t) for t in ("Add cells\n\nWhy: they were missing.", "Add cells\n\n<!-- ![A cell](x.png) -->",
              "Add cells\n\n```\n![A cell](x.png)\n```", "Add cells\n\n![](x.png)", "Add cells\n\n![image](x.png)", 'Add cells\n\n<img src="x.png">')]
             + [lambda s: reword(s, "Reword\n\nAn AI agent wrote part of this text."), lambda s: reword(s, "Reword\n\n- [x] An AI tool wrote part of this change"), lambda s: reword(s, "Reword\n\n![](x.png)"),
                lambda s: reword(s, also=lambda s: s.edit(CODE, "three", "3")), lambda s: reword(s, also=lambda s: s.write(f"{T}/notes.md", "New.")),
                lambda s: reword(s, also=lambda s: s.edit(CH, "\nMore.\n", f"\nMore.\n\n{{{{fig cells | {CAPTION}}}}}\n"))],
    "GIT-5": [lambda s: from_branch(s, "maths/screenshots"), lambda s: from_branch(s, "maths/new-cells-shots"), lambda s: merge_pictures(s)],
    "POL-1": [lambda s: s.edit("policies/rules.toml", 'id = "REPO-1"', 'id = "REPO-99"'), lambda s: s.write("policies/RULES.md", ""), lambda s: s.write("AGENTS.md", "See REPO-" + "77.")],
    "POL-2": [lambda s: s.write("policies/waivers.toml", '[[waiver]]\nrule = "REPO-4"\npath = "x"\nreason = "r"\napproved_by = "ann"\n'),
              lambda s: s.write("policies/waivers.toml", '[[waiver]]\nrule = "REPO-4"\npath = "x"\n')],
}


class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(c): c.tmp = tempfile.TemporaryDirectory(); c.clean = Path(c.tmp.name) / "clean"; c.clean.mkdir(); Sandbox(c.clean)
    @classmethod
    def tearDownClass(c): c.tmp.cleanup()

    def copy(self, name):
        s = Sandbox.__new__(Sandbox); s.root = Path(self.tmp.name) / name; shutil.copytree(self.clean, s.root); return s

    def test_valid_repository_passes(self): self.assertEqual(self.copy("valid").failures(slow=True), [])

    def test_each_break_is_caught(self):
        for rule, ways in BREAK.items():
            for i, way in enumerate(ways):
                with self.subTest(rule=rule, way=i):
                    s = self.copy(f"{rule}-{i}"); way(s)
                    self.assertIn(rule, {f["rule"] for f in s.failures(slow=rule == "CODE-2")})

    def test_same_files_same_verdict(self):
        s = self.copy("twice"); s.edit(CH, "Text.", "New."); self.assertEqual(s.failures(), s.failures())

    def test_waiver_suppresses_only_its_path(self):
        s = self.copy("waiver"); s.write(f"{T}/src/a.aux", "x"); s.write(f"{T}/src/b.aux", "x")
        s.write("policies/waivers.toml", f'[[waiver]]\nrule = "REPO-3"\npath = "{T}/src/a.aux"\nreason = "r"\napproved_by = "ann"\n')
        got = [f["path"] for f in s.failures() if f["rule"] in ("REPO-3", "POL-2")]; self.assertEqual(got, [f"{T}/src/b.aux"])

    def test_what_the_action_brings_up_to_date_is_only_a_warning(self):
        s = self.copy("behind"); s.edit(CH, "P: Again.", "P: And again.\nS: 3\nP: Again."); levels = lambda: {(f["rule"], f["level"]) for f in s.failures()}
        self.assertEqual(levels(), {("BUILD-1", "should"), ("REPO-7", "should")})
        run = lambda *a: subprocess.run([sys.executable, str(s.root / "policies/check.py"), *a], capture_output=True).returncode
        self.assertEqual((run(), run("--strict")), (0, 1))
        self.assertEqual(run("--write-catalogue"), 0); self.assertEqual(levels(), {("BUILD-1", "should")}); self.assertIn("3 problems | not yet", (s.root / G / "README.md").read_text(encoding="utf-8"))
        s.edit(WEB, "up", "down"); self.assertIn(("BUILD-1", "must"), levels())         # a page edited by hand still fails, also when the text is newer
        s.build(); self.assertEqual(levels(), set())
        s.edit(f"{G}/README.md", "1 chapters, ", ""); self.assertEqual(levels(), {("REPO-7", "must")})   # no counts to correct

    def test_people_called_claude_or_devin_may_commit(self):
        s = self.copy("people"); s.commit("Add", "--author=Claude Monet <claude@example.org>"); s.commit("Add", "--author=Devin Booker <d@example.org>")
        self.assertNotIn("GIT-1", {f["rule"] for f in s.failures()})


    def test_pull_request_may_have_a_footer_but_no_tool_as_co_author(self):
        s = self.copy("text"); got = lambda t: [f["rule"] for f in check.run(check.Repo(s.root, pull_request=t), only=["GIT-1"])[0]]
        self.assertEqual(got("Add cells\n\nCo-authored-by: Claude <noreply@" + "anthropic.com>"), ["GIT-1"]); self.assertEqual(got("Add cells\n\nGenerated with [Claude " + "Code](x)"), [])

    def test_pull_requests_with_a_described_screenshot_pass(self):
        s = self.copy("shots")
        for t in ("", "\n\n\n", "Add cells\n\n![A cell under the microscope](x.png)", 'Add cells\n\n<img width="300" alt="A cell" src="x.png">', "Add cells\n\n![A cell][1]\n\n[1]: x.png"):
            with self.subTest(text=t): self.assertEqual(check.run(check.Repo(s.root, pull_request=t))[0], [])

    def test_edits_to_text_without_ai_need_no_screenshot(self):
        s = self.copy("reword"); reword(s, "Reword\n\n- [ ] An AI tool wrote part of this change", lambda s: s.edit(CH, CAPTION, CAPTION + " Count them.")); self.assertEqual(s.failures(), [])
        s.git("checkout", "-q", "main"); s.write("policies/note.txt", "x"); s.commit("Move main on")       # the change starts where it left main
        s.git("update-ref", "refs/remotes/origin/main", "main"); s.git("checkout", "-q", "maths/reword"); self.assertEqual(s.failures(), [])

    def test_changes_to_automation_alone_need_no_screenshot(self):
        s = self.copy("automation"); s.git("update-ref", "refs/remotes/origin/main", "main"); s.git("checkout", "-qb", "ci/quicker-build")
        s.write(".github/workflows/build.yml", "on: push\n"); s.commit("Build"); s.pull_request = "Build\n\n- [x] An AI tool wrote part of this change"
        self.assertEqual(s.failures(), [])
        s.write("policies/note.txt", "x"); s.commit("Note"); self.assertEqual([f["rule"] for f in s.failures()], ["GIT-4"])    # anything else changed too

    def test_descriptive_branches_pass(self):
        s = self.copy("branches")
        for b in ("main", "astronomy/add-pulsar-chapter", "fix-figure-4.3", "ann-patch-1", "astronomy/gemini-telescope", "video/h264-encoder"):
            with self.subTest(branch=b): self.assertEqual(check.run(check.Repo(s.root, branch=b))[0], [])

    def test_ordinary_merges_and_branches_about_screenshots_pass(self):
        s = self.copy("merge"); s.git("checkout", "-qb", "add-cells"); s.commit("Add cells"); s.git("checkout", "-q", "main"); s.commit("Add rows"); s.git("merge", "-q", "--no-ff", "-m", "Merge cells", "add-cells")
        for b in ("policy/require-screenshots", "policy/protect-screenshot-branches", "maths/add-snapshots"):
            with self.subTest(branch=b): self.assertEqual(check.run(check.Repo(s.root, branch=b, pull_request="Add\n\n![A cell](x.png)"))[0], [])

    def test_github_protects_the_same_branches_as_the_rule(self):
        rule = check.Repo(self.clean).rules["GIT-5"]["names"]
        refs = json.loads((HERE.parent / ".github/rulesets/screenshot-branches.json").read_text(encoding="utf-8"))["conditions"]["ref_name"]["include"]
        for b in ("maths/screenshots", "a/b/screenshots", "maths/new-cells-shots", "main", "policy/require-screenshots", "maths/add-snapshots"):
            with self.subTest(branch=b): self.assertEqual(bool(re.search(rule, b)), any(fnmatch.fnmatch(f"refs/heads/{b}", x) for x in refs))


if __name__ == "__main__": unittest.main()
