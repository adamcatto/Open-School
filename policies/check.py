#!/usr/bin/env python3
"""Decide whether this repository follows its own rules (policies/rules.toml).

    python3 policies/check.py                  all fast checks
    python3 policies/check.py --slow           also run every program in the text
    python3 policies/check.py --only BUILD-1   one or more rules
    python3 policies/check.py --commits A..B   commits to check (default: those not on origin/main)
    python3 policies/check.py --message FILE   check one commit message (used by the git hook)
    python3 policies/check.py --branch NAME    branch to check (default: the current one)
    python3 policies/check.py --pull-request FILE   also check the title and description in FILE
    python3 policies/check.py --json           findings as JSON, for tools
    python3 policies/check.py --strict         warnings count as failures too
    python3 policies/check.py --write-rules    rebuild RULES.md from rules.toml
    python3 policies/check.py --write-catalogue   correct the counts in the catalogue

Needs Python 3.11 and git, nothing else (--slow also needs numpy and scipy).
The verdict of the fast checks depends only on the files and commits: no clock,
no network, no random numbers. Exit code 1 means a "must" rule failed, 2 means
the checker itself could not run.
"""
import argparse, ast, fnmatch, hashlib, html, json, os, re, subprocess, sys, tomllib
from collections import Counter
from functools import cached_property
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
GEN = "generated-materials"
CHECKS = {}


def check(rule_id):
    """Register the function that yields (path, line, message) for one rule. A fourth item replaces the level of the rule."""
    def add(f): CHECKS[rule_id] = f; return f
    return add


class Repo:
    """The files git would commit, read once."""
    def __init__(self, root, commits=None, branch=None, pull_request=""):
        self.root, self.commits, self.span, self._text, self.pull_request = Path(root), commits, commits, {}, pull_request
        self.register = tomllib.loads(self.text("policies/rules.toml"))["rule"]
        self.rules = {r["id"]: r for r in self.register}
        self.branch = branch or self.git("symbolic-ref", "-q", "--short", "HEAD", ok=True).strip()   # empty if detached

    def git(self, *a, ok=False):
        r = subprocess.run(["git", "-C", str(self.root), *a], capture_output=True, text=True)
        if r.returncode and not ok: raise RuntimeError(f"git {' '.join(a)}: {r.stderr.strip()}")
        return "" if r.returncode else r.stdout

    @cached_property
    def files(self):
        out = self.git("ls-files", "-z", "--cached", "--others", "--exclude-standard")
        return sorted(f for f in set(out.split("\0")) if f and (self.root / f).is_file())

    @cached_property
    def fileset(self): return set(self.files)

    def text(self, f):
        if f not in self._text: self._text[f] = (self.root / f).read_text(encoding="utf-8", errors="replace")
        return self._text[f]

    def match(self, *globs): return [f for f in self.files if any(fnmatch.fnmatch(f, g) for g in globs)]

    @cached_property
    def topics(self):
        """generated-materials/<subject>/<topic>, leaving out folders that start with _."""
        parts = (PurePosixPath(f).parts for f in self.files)
        return sorted({"/".join(p[:3]) for p in parts if len(p) > 3 and p[0] == GEN and not p[1].startswith("_")})

    @cached_property
    def pages(self):
        r = {}
        for f in self.match(f"{GEN}/*/web/*.html"):
            p = r[f] = Page(); p.feed(self.text(f))
        return r

    @cached_property
    def chapters(self): return {t: [Chapter(self, f) for f in self.match(f"{t}/src/chapters/*.md")] for t in self.topics}


class Page(HTMLParser):
    """The few facts about an HTML page that the rules need."""
    def __init__(self):
        super().__init__(); self.tags, self.ids, self.links, self.no_alt = Counter(), [], [], []; self.lang = self.viewport = ""
    def handle_starttag(self, tag, attrs):
        a, line = dict(attrs), self.getpos()[0]; self.tags[tag] += 1
        if "id" in a: self.ids.append(a["id"])
        if tag == "html": self.lang = a.get("lang") or ""
        if tag == "meta" and a.get("name") == "viewport": self.viewport = a.get("content") or ""
        if tag == "img" and "alt" not in a: self.no_alt.append(line)
        for k in ("href", "src"):
            if a.get(k): self.links.append((tag, a[k], line))


class Chapter:
    def __init__(self, repo, f):
        self.file, raw = f, repo.text(f); m = re.match(r"---\n(.*?)\n---\n", raw, re.S)
        self.head = dict(x.split(": ", 1) for x in m[1].splitlines() if ": " in x) if m else {}
        self.start = raw[:m.end()].count("\n") if m else 0; self.body = raw[m.end():] if m else raw
        self.numbered = self.head.get("n", "-").isdigit()
        self.cards = self.blocks("cards"); self.problems = self.blocks("problems")
        self.figures = [(self.line(m.start()), m[1], [x.strip() for x in m[2].split("|")])
                        for m in re.finditer(r"\{\{(fig|widget) (.*?)\}\}", self.body, re.S)]
        self.code = re.findall(r"\{\{code ([\w.-]+)", self.body)
    def line(self, i): return self.start + self.body[:i].count("\n") + 1
    def blocks(self, kind):
        return [(self.line(m.start(1)), m[1]) for m in re.finditer(rf"\n::: {kind}\n(.*?)\n:::(?=\n|$)", self.body, re.S)]


count = lambda blocks, mark: sum(len(re.findall(rf"(?m)^{mark}: ", b)) for _, b in blocks)
line_of = lambda text, i: text[:i].count("\n") + 1

# ---------------------------------------------------------------- repository

@check("REPO-1")
def known_places(r, p):
    for f in r.files:
        parts = f.split("/")
        if parts[0] not in p["top_level"]: yield f, 0, f"`{parts[0]}` is not a known top-level entry"
        elif parts[0] == GEN and len(parts) < 4 and not (len(parts) == 2 or parts[1].startswith("_")):
            yield f, 0, "files belong in <subject>/<topic>/, not beside the topics"

@check("REPO-2")
def names(r, p):
    low = Counter(f.lower() for f in r.files)
    for f in r.files:
        if not re.fullmatch(r"[A-Za-z0-9._/-]+", f): yield f, 0, "the path has a space or special character"
        if low[f.lower()] > 1: yield f, 0, "another path differs only by upper and lower case"
    for t in r.topics:
        if not all(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", x) for x in t.split("/")[1:]): yield t, 0, "subject and topic must be lower-case-with-hyphens"

@check("REPO-3")
def clutter(r, p):
    for f in r.match(*p["patterns"]): yield f, 0, "this kind of file does not belong in the repository"

@check("REPO-4")
def sizes(r, p):
    size = {f: (r.root / f).stat().st_size / 1e6 for f in r.files}
    for f, s in size.items():
        if s > p["file_mb"]: yield f, 0, f"{s:.1f} MB, the limit is {p['file_mb']} MB"
    for t in r.topics:
        s = sum(v for f, v in size.items() if f.startswith(t + "/"))
        if s > p["topic_mb"]: yield t, 0, f"the topic is {s:.0f} MB, the limit is {p['topic_mb']} MB"

SECRETS = {
    "a private key": r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----",
    "an AWS key": r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",
    "a GitHub token": r"\b(?:gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{50,})",
    "an API key": r"\b(?:sk-[A-Za-z0-9_-]{32,}|AIza[0-9A-Za-z_-]{35}|xox[abprs]-[0-9A-Za-z-]{10,})",
    "a password": r"(?i)\b(?:password|passwd|secret|api_?key|access_?token)\b[\"']?\s*[:=]\s*[\"'][^\"'\s]{8,}[\"']",
}

@check("REPO-5")
def secrets(r, p):
    for f in r.files:
        if PurePosixPath(f).suffix in {".pdf", ".npz", ".gz", ".jpg", ".png", ".woff2", ".ttf"}: continue
        t = r.text(f)
        for what, rx in SECRETS.items():
            if m := re.search(rx, t): yield f, line_of(t, m.start()), f"this looks like {what}"

def slug(heading):
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading).strip().lower()
    return re.sub(r"[^\w\- ]", "", h).replace(" ", "-")

@check("REPO-6")
def markdown_links(r, p):
    def prose(t):                                   # blank out code, keep line numbers
        t = re.sub(r"(?ms)^```.*?^```", lambda m: "\n" * m[0].count("\n"), t)
        return re.sub(r"`[^`\n]*`", "", t)
    for f in r.match("*.md"):
        t = prose(r.text(f))
        for m in re.finditer(r"\]\(([^)\s]+)\)", t):
            u = m[1].strip("<>"); path, _, anchor = u.partition("#")
            if re.match(r"[a-z]+:", u): continue
            q = os.path.normpath(os.path.join(os.path.dirname(f), unquote(path))) if path else f
            if q not in r.fileset and not (r.root / q).is_dir(): yield f, line_of(t, m.start()), f"`{u}` does not exist"
            elif anchor and q.endswith(".md"):
                heads = {slug(h) for h in re.findall(r"(?m)^#+ (.+)$", re.sub(r"(?ms)^```.*?^```", "", r.text(q)))}
                if anchor not in heads: yield f, line_of(t, m.start()), f"`{q}` has no heading `#{anchor}`"

def summary(r, t):
    ch = r.chapters[t]; kinds = [k for c in ch for _, k, _ in c.figures]
    return (f"{sum(c.numbered for c in ch)} chapters, {len(kinds)} figures ({kinds.count('widget')} interactive), "
            f"{sum(len(c.code) for c in ch)} Python programs, {sum(count(c.cards, 'Q') for c in ch)} recall cards, "
            f"{sum(count(c.problems, 'P') for c in ch)} problems")

COUNTS = r"\d+ chapters, \d+ figures \(\d+ interactive\), \d+ Python programs, \d+ recall cards, \d+ problems"

@check("REPO-7")
def catalogue(r, p):
    f = f"{GEN}/README.md"
    if f not in r.fileset: yield f, 0, "the catalogue is missing"; return
    rows = {}
    for i, l in enumerate(r.text(f).splitlines(), 1):
        if l.startswith("|") and (m := re.search(r"\]\(([a-z0-9-]+/[a-z0-9-]+)/?\)", l)): rows[f"{GEN}/{m[1]}"] = (i, l)
    for t in r.topics:
        if t not in rows: yield f, 0, f"no row for `{t}`"; continue
        i, l = rows[t]; s = summary(r, t)
        if s not in l: yield f, i, f"the row for `{t}` should say: {s}", "should" if re.search(COUNTS, l) else "must"   # the action corrects counts
        who = (book(r, t) or {}).get("reviewed_by") or ["not yet reviewed"]
        for w in who:
            if w not in l: yield f, i, f"the row for `{t}` should give its review state: {w}"
    for t in rows.keys() - set(r.topics): yield f, rows[t][0], f"`{t}` has no folder"

def write_catalogue(r):
    """Put the counts of each topic in its row."""
    f = f"{GEN}/README.md"; l = r.text(f).split("\n")
    for path, line, message, *_ in catalogue(r, r.rules["REPO-7"]):
        if " should say: " in message: l[line - 1] = re.sub(COUNTS, message.split(" should say: ")[1], l[line - 1])
    (r.root / f).write_text("\n".join(l), encoding="utf-8")

# ---------------------------------------------------------------- topics

def book(r, t):
    try: return json.loads(r.text(f"{t}/src/book.json"))
    except (OSError, ValueError): return None

@check("TOPIC-1")
def complete(r, p):
    for t in r.topics:
        for f in ("README.md", "build.lock.json", "src/book.json"):
            if f"{t}/{f}" not in r.fileset: yield f"{t}/{f}", 0, "missing"
        if not r.chapters[t]: yield f"{t}/src/chapters", 0, "no chapters"
        b = book(r, t); f = f"{t}/src/book.json"
        if b is None: yield f, 0, "not valid JSON"; continue
        if not (isinstance(b.get("authors"), list) and b["authors"]): yield f, 0, "`authors` must list at least one person"
        if not (isinstance(b.get("made_with"), str) and b["made_with"].strip()): yield f, 0, "`made_with` must say how the text was made"
        if not isinstance(b.get("reviewed_by"), list): yield f, 0, "`reviewed_by` must be a list, empty if nobody has"

@check("TOPIC-2")
def headers(r, p):
    for t, ch in r.chapters.items():
        ids = Counter(c.head.get("id") for c in ch); n = 0
        for c in ch:
            for k in ("id", "n", "part", "title", "lede"):
                if not c.head.get(k, "").strip(): yield c.file, 1, f"the header has no `{k}`"
            if ids[c.head.get("id")] > 1: yield c.file, 1, "another chapter has the same id"
            if c.numbered:
                n += 1
                if int(c.head["n"]) != n: yield c.file, 1, f"chapter number {c.head['n']}, expected {n}"

@check("TOPIC-3")
def practice(r, p):
    for c in (c for ch in r.chapters.values() for c in ch):
        for name, blocks, q, a, least in (("recall cards", c.cards, "Q", "A", p["cards"]), ("problems", c.problems, "P", "S", p["problems"])):
            for line, b in blocks:
                marks = "".join(re.findall(rf"(?m)^([{q}{a}]): \S", b))
                if marks != (q + a) * (len(marks) // 2) or not marks: yield c.file, line, f"{name}: each `{q}:` needs one `{a}:` after it"
            if c.numbered and (k := count(blocks, q)) < least: yield c.file, 0, f"{k} {name}, at least {least} needed"

@check("TOPIC-4")
def spacing(r, p):
    for c in (c for ch in r.chapters.values() for c in ch):
        if c.numbered and len(c.cards) < p["blocks"]: yield c.file, 0, f"{len(c.cards)} card block(s), at least {p['blocks']} needed"

@check("TOPIC-5")
def captions(r, p):
    for c in (c for ch in r.chapters.values() for c in ch):
        for line, kind, x in c.figures:
            want = [1] if kind == "fig" else [1, 3]; name = x[0].split()[0]
            if len(x) != (2 if kind == "fig" else 4): yield c.file, line, f"`{name}` needs {'a caption' if kind == 'fig' else 'a web caption, a printed figure and a print caption'}"; continue
            for i in want:
                if len(x[i]) < p["caption"]: yield c.file, line, f"the caption of `{name}` has {len(x[i])} characters, at least {p['caption']} needed"

# ---------------------------------------------------------------- data, code, web, build

@check("DATA-1")
def provenance(r, p):
    for t in r.topics:
        d = f"{t}/src/data"; f = f"{d}/sources.toml"
        have = {x[len(d)+1:] for x in r.match(f"{d}/*")} - {"sources.toml"}
        if not have: continue
        if f not in r.fileset: yield f, 0, "missing"; continue
        try: entries = {e.get("name"): e for e in tomllib.loads(r.text(f)).get("file", [])}
        except tomllib.TOMLDecodeError as e: yield f, 0, f"not valid TOML: {e}"; continue
        for n in sorted(have - entries.keys()): yield f"{d}/{n}", 0, "no entry in sources.toml"
        for n, e in entries.items():
            if n not in have: yield f, 0, f"`{n}` is listed but is not there"
            if "made_by" in e:
                if f"{t}/src/{e['made_by']}" not in r.fileset: yield f, 0, f"`{n}`: made_by names a missing program"
                continue
            for k in ("origin", "url", "licence", "credit", "changes"):
                if not str(e.get(k, "")).strip(): yield f, 0, f"`{n}` has no `{k}`"
            if e.get("licence") and e["licence"] not in p["licences"]: yield f, 0, f"`{n}`: licence `{e['licence']}` is not on the accepted list"

@check("CODE-1")
def programs(r, p):
    for f in r.match(f"{GEN}/*/src/code/*.py"):
        t = r.text(f); near = {PurePosixPath(x).stem for x in r.match(f"{os.path.dirname(f)}/*.py")}
        for i, l in enumerate(t.splitlines(), 1):
            if len(l) > p["line"]: yield f, i, f"{len(l)} characters, the limit is {p['line']}"
        try: tree = ast.parse(t)
        except SyntaxError as e: yield f, e.lineno or 0, f"does not parse: {e.msg}"; continue
        if not (ast.get_docstring(tree) or "").strip(): yield f, 1, "no one-line description at the top"
        for n in ast.walk(tree):
            mods = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module or ""] if isinstance(n, ast.ImportFrom) else []
            for m in (x.split(".")[0] for x in mods):
                if m in p["forbidden"]: yield f, n.lineno, f"imports `{m}`"
                elif m not in sys.stdlib_module_names and m not in near and m not in p["packages"]: yield f, n.lineno, f"imports `{m}`, which readers may not have"
            if isinstance(n, ast.Call) and (c := getattr(n.func, "id", getattr(n.func, "attr", ""))) in p["forbidden_calls"]:
                if c != "compile" or isinstance(n.func, ast.Name): yield f, n.lineno, f"calls `{c}`"

@check("CODE-2")
def programs_run(r, p):
    from concurrent.futures import ThreadPoolExecutor
    env = {**os.environ, "OPENBLAS_NUM_THREADS": "1", "PYTHONDONTWRITEBYTECODE": "1"}
    def run(f):
        try: x = subprocess.run([sys.executable, str(r.root / f)], capture_output=True, text=True, env=env, timeout=p["seconds"])
        except subprocess.TimeoutExpired: return f, 0, f"did not finish in {p['seconds']} s"
        return (f, 0, "failed: " + (x.stderr.strip().splitlines() or ["no message"])[-1]) if x.returncode else None
    with ThreadPoolExecutor(os.cpu_count() or 1) as ex: yield from filter(None, ex.map(run, r.match(f"{GEN}/*/src/code/*.py")))

OUTSIDE = r"(?:https?:)?//"

@check("WEB-1")
def offline(r, p):
    for f, page in r.pages.items():
        for tag, u, line in page.links:
            if tag != "a" and re.match(OUTSIDE, u): yield f, line, f"<{tag}> loads {u[:80]}"
    for f in r.match(f"{GEN}/*/web/*.css", f"{GEN}/*/web/*.js", f"{GEN}/*/web/*.html"):
        t = r.text(f)
        for m in re.finditer(rf"""(?:url\(\s*["']?|@import\s+["']|\b(?:fetch|import|importScripts|WebSocket|Worker)\(\s*["'`])(?:{OUTSIDE}|wss?://)""", t):
            yield f, line_of(t, m.start()), f"loads {t[m.start():m.start()+60]!r}"

@check("WEB-2")
def structure(r, p):
    for f, g in r.pages.items():
        if not g.lang: yield f, 1, "<html> has no lang"
        if g.tags["title"] != 1: yield f, 1, "the page needs one <title>"
        if "width=device-width" not in g.viewport: yield f, 1, "no viewport for phones"
        if g.tags["h1"] != 1: yield f, 1, f"{g.tags['h1']} h1 headings, exactly 1 needed"
        for l in g.no_alt: yield f, l, "image without alt"
        for i, k in Counter(g.ids).items():
            if k > 1: yield f, 0, f"id `{i}` is used {k} times"

@check("WEB-3")
def page_links(r, p):
    for f, g in r.pages.items():
        for tag, u, line in g.links:
            if re.match(r"[a-z]+:|//", u): continue
            path, _, a = u.partition("#"); q = os.path.normpath(os.path.join(os.path.dirname(f), unquote(path))) if path else f
            if q not in r.fileset: yield f, line, f"`{u}` does not exist"
            elif a and q in r.pages and unquote(a) not in r.pages[q].ids: yield f, line, f"`{u}`: no such anchor"

def luminance(h):
    h = h.lstrip("#"); h = "".join(c * 2 for c in h) if len(h) == 3 else h
    c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]; c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]

@check("WEB-4")
def contrast(r, p):
    f = f"{GEN}/_kit/style.css"
    if f not in r.fileset: return
    v = {m[1]: (m[2], m[3]) for m in re.finditer(r"--([\w-]+):\s*light-dark\((#[0-9a-fA-F]{3,6}),\s*(#[0-9a-fA-F]{3,6})\)", r.text(f))}
    for a, b in p["pairs"]:
        if a not in v or b not in v: yield f, 0, f"colour --{a if a not in v else b} is not defined"; continue
        for i, mode in enumerate(("light", "dark")):
            x, y = sorted((luminance(v[a][i]), luminance(v[b][i]))); c = (y + .05) / (x + .05)
            if c < p["ratio"]: yield f, 0, f"--{a} on --{b} in {mode} mode has contrast {c:.2f}, at least {p['ratio']} needed"

@check("BUILD-1")
def fresh(r, p):
    digest = lambda f: hashlib.sha256((r.root / GEN / f).read_bytes()).hexdigest()[:16]
    for t in r.topics:
        f = f"{t}/build.lock.json"; rel = t[len(GEN)+1:]
        if f not in r.fileset: continue             # TOPIC-1 reports it
        try: lock = json.loads(r.text(f))
        except ValueError: yield f, 0, "not valid JSON"; continue
        now = {x[len(GEN)+1:] for x in r.match(f"{GEN}/_kit/*", f"{t}/src/*")
               if not x.endswith("/README.md") and x != f"{t}/src/data/sources.toml"}
        made = {x[len(GEN)+1:] for x in r.match(f"{t}/web/*", f"{t}/*.pdf", f"{t}/cards-anki.tsv")}
        locked = set()
        for target in ("web", "pdf"):
            if target not in lock: yield f, 0, f"the {target} edition was never built"; continue
            a, b = lock[target]["inputs"], lock[target]["outputs"]; locked |= b.keys()
            changed = [x for x in sorted(now | a.keys()) if x not in now or x not in a or digest(x) != a[x]]
            if changed: yield f, 0, f"the {target} edition of {rel} is out of date: {', '.join(changed[:3])}{' ...' if len(changed) > 3 else ''}", "should"   # the action rebuilds it
            for x, h in b.items():
                if f"{GEN}/{x}" not in r.fileset: yield f"{GEN}/{x}", 0, "a built file is missing"
                elif digest(x) != h: yield f"{GEN}/{x}", 0, "a built file was changed by hand"
        for x in sorted(made - locked): yield f"{GEN}/{x}", 0, "this file was not made by the build"

# ---------------------------------------------------------------- git and policy

def commits(r):
    if isinstance(r.commits, list): return r.commits
    span = r.commits or ("origin/main..HEAD" if r.git("rev-parse", "-q", "--verify", "origin/main", ok=True) else "HEAD")
    if not r.commits and not r.git("rev-parse", "-q", "--verify", "HEAD", ok=True): return []
    out = r.git("log", "--no-merges", "--format=%h%x1f%an%x1f%ae%x1f%cn%x1f%ce%x1f%B%x1e", span)
    r.commits = [tuple(x.strip("\n").split("\x1f")) for x in out.split("\x1e") if x.strip()]
    return r.commits

@check("GIT-1")
def people(r, p):
    hit = lambda rxs, s: any(re.search(x, s.strip(), re.I) for x in rxs)
    for h, an, ae, cn, ce, body in commits(r):
        who = [("author", an, ae), ("committer", cn, ce)]
        who += [("co-author", m[1], m[2]) for m in re.finditer(r"(?im)^co-authored-by:\s*(.*?)\s*<(.*?)>", body)]
        for role, n, e in who:
            if hit(p["names"], n) or hit(p["emails"], e): yield f"commit {h}", 0, f"the {role} is a tool: {n} <{e}>"
        for l in body.splitlines():
            if hit(p["lines"], l): yield f"commit {h}", 0, f"credits a tool: {l.strip()[:80]}"
    for l in r.pull_request.splitlines():
        m = re.match(r"(?i)\s*co-authored-by:\s*(.*?)\s*<(.*?)>", l)
        if m and (hit(p["names"], m[1]) or hit(p["emails"], m[2])): yield "pull request text", 0, f"credits a tool: {l.strip()[:80]}"

@check("GIT-2")
def subjects(r, p):
    for h, *_, body in commits(r):
        l = body.rstrip().split("\n"); s = l[0]
        if not 1 <= len(s) <= p["length"]: yield f"commit {h}", 0, f"the subject has {len(s)} characters, 1 to {p['length']} allowed"
        if s.endswith("."): yield f"commit {h}", 0, "the subject ends with a full stop"
        if len(l) > 1 and l[1].strip(): yield f"commit {h}", 0, "the second line must be empty"

@check("GIT-3")
def branch_name(r, p):
    b = r.branch
    if not b or b in p["exempt"]: return
    if not re.fullmatch(p["shape"], b): yield f"branch {b}", 0, "use two or more lower-case words, joined by - or /"
    if m := next((m for x in p["tools"] if (m := re.search(x, b, re.I))), None): yield f"branch {b}", 0, f"names a tool: {m[0].strip('/._-')}"
    if m := next((m for x in p["random"] if (m := re.search(x, b))), None): yield f"branch {b}", 0, f"has a random code near `{m[0]}`"

def changed_files(r):
    """Where the change starts and ends, and the status and path of each file in it. Empty if there is nothing to compare with."""
    base, dots, head = (r.span or "origin/main..HEAD").partition("..")
    fork = r.git("merge-base", base, head, ok=True).strip() if dots else ""
    if not fork: return fork, head, []
    x = r.git("diff", "--name-status", "--no-renames", "-z", fork, head).split("\0")
    return fork, head, list(zip(x[::2], x[1::2]))

def only_automation(r, folders):
    """Whether the change is only to what GitHub runs, which no reader sees."""
    files = changed_files(r)[2]
    return bool(files) and all(f.startswith(tuple(folders)) for _, f in files)

def only_text(r):
    """Whether the change edits Markdown files that are already there, and nothing else but what is built from them."""
    fork, head, files = changed_files(r)
    built = rf"{GEN}/[^/_][^/]*/[^/]+/(web/.*|[^/]+\.pdf|cards-anki\.tsv|build\.lock\.json)"
    edits = [(s, f) for s, f in files if not re.fullmatch(built, f)]
    if not edits or any(s != "M" or not f.endswith(".md") for s, f in edits): return False
    shown = lambda c, f: Counter(re.findall(r"\{\{(?:fig|widget|code) [\w.-]+|!\[[^\]]*\]\([^)]*\)", r.git("show", f"{c}:{f}")))
    return all(shown(fork, f) == shown(head, f) for _, f in edits)      # a new figure or program is more than text

@check("GIT-4")
def screenshots(r, p):
    text = re.sub(r"<!--.*?-->|^(```|~~~).*?^\1|`[^`\n]*`", "", r.pull_request, flags=re.S | re.M)
    if not r.pull_request.strip(): return           # no pull request to look at
    images = [m[1] for m in re.finditer(r"!\[([^\]]*)\](?:\([^)\s]+[^)]*\)|\[[^\]]+\])", text)]
    for m in re.finditer(r"<img\b[^>]*>", text, re.I):
        a = re.search(r"""\balt\s*=\s*(?:"([^"]*)"|'([^']*)')""", m[0], re.I); images.append((a[1] or a[2] or "") if a else "")
    ai = any(re.search(x, text, re.I | re.M) for x in p["ai"])
    if not images and not only_automation(r, p["unseen"]) and (ai or not only_text(r)):
        yield "pull request text", 0, "has no screenshot of what it changes" + (", needed because an AI tool wrote part of it" if ai else "")
    for a in images:
        if a.strip().lower() in ("", "image", "screenshot"): yield "pull request text", 0, "an image has no text that says what it shows"

@check("GIT-5")
def picture_branches(r, p):
    if r.pull_request.strip() and re.search(p["names"], r.branch): yield f"branch {r.branch}", 0, "this branch only holds pictures for pull requests and is never merged"
    if r.git("rev-parse", "--is-shallow-repository").strip() == "true": return   # a cut history has false beginnings
    roots = lambda *a: r.git("log", "--max-parents=0", "--format=%h %s", *a, "HEAD", ok=True).splitlines()
    for c in sorted(set(roots()) - set(roots("--first-parent"))): yield f"commit {c.split()[0]}", 0, f"a history that began outside main was merged in: {c}"

def rules_page(register):
    out = ["# Rules", "", "Made from [`rules.toml`](rules.toml) by `python3 policies/check.py --write-rules`. Do not edit.", "",
           "**Must** rules block a merge. **Should** rules warn, and need a reason in the pull request if you do not follow them."]
    for kind, title, note in (("check", "Decided by the checker", "Same files, same verdict. Run `python3 policies/check.py`."),
                              ("review", "Decided by a reviewer", "These need judgement. Reviewers quote the id.")):
        out += ["", f"## {title}", "", note, "", "| Id | Rule | Why |", "|---|---|---|"]
        for x in register:
            if x["kind"] == kind:
                cell = lambda s: s.replace("|", "\\|").replace("<", "&lt;")
                out.append(f"| **{x['id']}**<br>{x['level']} | **{cell(x['title'])}.** {cell(x['text'])} | {cell(x['why'])} |")
    return "\n".join(out) + "\n"

@check("POL-1")
def register(r, p):
    f = "policies/rules.toml"; seen = Counter(x.get("id") for x in r.register)
    tests = r.text("policies/test_check.py") if "policies/test_check.py" in r.fileset else ""
    for x in r.register:
        i = x.get("id", "?")
        if seen[i] > 1: yield f, 0, f"{i} is defined twice"
        for k in ("title", "kind", "level", "text", "why") + (("fix",) if x.get("kind") == "check" else ()):
            if not x.get(k): yield f, 0, f"{i} has no `{k}`"
        if x.get("kind") not in ("check", "review") or x.get("level") not in ("must", "should"): yield f, 0, f"{i} has an unknown kind or level"
        if x.get("kind") == "check":
            if i not in CHECKS: yield "policies/check.py", 0, f"no code for {i}"
            if f'"{i}":' not in tests: yield "policies/test_check.py", 0, f"no failing example for {i}"
    for i in CHECKS.keys() - seen.keys(): yield f, 0, f"check.py enforces {i}, which is not in the register"
    families = {i.split("-")[0] for i in seen if i}
    for d in r.match("*.md", "policies/*.toml", ".github/*"):
        if "/src/chapters/" in d or d == f: continue
        t = r.text(d)
        for m in re.finditer(rf"\b(?:{'|'.join(sorted(families))})-\d+\b", t):
            if m[0] not in seen: yield d, line_of(t, m.start()), f"{m[0]} is not a rule"
    page = r.text("policies/RULES.md") if "policies/RULES.md" in r.fileset else ""
    if page != rules_page(r.register): yield "policies/RULES.md", 0, "out of date"

def waivers(r):
    return tomllib.loads(r.text("policies/waivers.toml")).get("waiver", []) if "policies/waivers.toml" in r.fileset else []

@check("POL-2")
def waivers_ok(r, p):                               # unused waivers are reported by run()
    for i, w in enumerate(waivers(r), 1):
        for k in ("rule", "path", "reason", "approved_by"):
            if not str(w.get(k, "")).strip(): yield "policies/waivers.toml", 0, f"waiver {i} has no `{k}`"
        if w.get("rule") not in r.rules: yield "policies/waivers.toml", 0, f"waiver {i} names an unknown rule"
        elif w["rule"] in ("REPO-5", "POL-1", "POL-2"): yield "policies/waivers.toml", 0, f"{w['rule']} cannot be waived"

# ---------------------------------------------------------------- running

def run(r, only=None, slow=False):
    """All findings after waivers, as a list of dicts."""
    out, ws, used = [], waivers(r), set(); ran = set()
    for i, f in CHECKS.items():
        if i not in r.rules: continue               # POL-1 reports it
        rule = r.rules[i]
        if (only and i not in only) or (rule.get("slow") and not slow and not (only and i in only)): continue
        ran.add(i)
        for path, line, msg, *level in f(r, rule):
            w = next((k for k, w in enumerate(ws) if w.get("rule") == i and i not in ("REPO-5", "POL-1", "POL-2")
                      and fnmatch.fnmatch(path, str(w.get("path", "")))), None)
            if w is not None: used.add(w); continue
            out.append(dict(rule=i, level=level[0] if level else rule["level"], path=path, line=line, message=msg, fix=rule.get("fix", "")))
    if "POL-2" in ran:
        for k, w in enumerate(ws):
            if k not in used and w.get("rule") in ran - {"POL-2"}:
                out.append(dict(rule="POL-2", level="must", path="policies/waivers.toml", line=0, message=f"waiver {k+1} ({w['rule']}) suppresses nothing", fix=r.rules["POL-2"]["fix"]))
    return out, ran


def main():
    a = argparse.ArgumentParser(description="Check this repository against policies/rules.toml.")
    a.add_argument("--root", default=HERE.parent); a.add_argument("--only", nargs="+", metavar="ID"); a.add_argument("--slow", action="store_true")
    a.add_argument("--commits", metavar="A..B"); a.add_argument("--message", metavar="FILE"); a.add_argument("--branch", metavar="NAME"); a.add_argument("--pull-request", metavar="FILE")
    a.add_argument("--json", action="store_true"); a.add_argument("--strict", action="store_true")
    a.add_argument("--write-rules", action="store_true"); a.add_argument("--write-catalogue", action="store_true")
    o = a.parse_args(); r = Repo(o.root, o.commits, o.branch, Path(o.pull_request).read_text(encoding="utf-8") if o.pull_request else "")
    if o.write_rules: (r.root / "policies/RULES.md").write_text(rules_page(r.register), encoding="utf-8"); print("wrote policies/RULES.md"); return 0
    if o.write_catalogue: write_catalogue(r); print(f"wrote {GEN}/README.md"); return 0
    if o.only and (bad := set(o.only) - CHECKS.keys()): raise RuntimeError(f"no check for {', '.join(sorted(bad))}")
    if o.message:
        who = lambda k: re.match(r"(.*?) <(.*?)>", r.git("var", k)).groups()
        text = "\n".join(l for l in Path(o.message).read_text(encoding="utf-8").split("\n# ---", 1)[0].split("\n") if not l.startswith("#"))
        r.commits = [("(new)", *who("GIT_AUTHOR_IDENT"), *who("GIT_COMMITTER_IDENT"), text)]; o.only = ["GIT-1", "GIT-2", "GIT-3"]
    found, ran = run(r, o.only, o.slow); bad = [f for f in found if o.strict or f["level"] == "must"]
    if o.json: print(json.dumps(dict(ok=not bad, checked=sorted(ran), findings=found), indent=1)); return bool(bad)
    fixes = {}
    for f in found:
        where = f["path"] + (f":{f['line']}" if f["line"] else "")
        print(f"{'FAIL' if f in bad else 'warn'}  {f['rule']:<8} {where}\n      {f['message']}"); fixes[f["rule"]] = f["fix"]
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::{'error' if f in bad else 'warning'} file={f['path']},line={f['line'] or 1},title={f['rule']}::{f['message']}")
    if fixes: print("\nHow to fix"); [print(f"  {k:<8} {v}") for k, v in fixes.items()]; print()
    print(f"{len(ran)} rules checked on {len(r.files)} files: {len(bad)} failures, {len(found) - len(bad)} warnings")
    return bool(bad)


if __name__ == "__main__":
    try: sys.exit(main())
    except (RuntimeError, OSError, tomllib.TOMLDecodeError) as e: print(f"check.py could not run: {e}", file=sys.stderr); sys.exit(2)
