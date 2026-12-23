"""Read and change the source of a chapter, passage by passage. This is the only file that knows how src/ is written.

A chapter is a header between --- lines and then blocks: paragraphs, headings, lists, figures, boxes and so on.
_kit/build.py turns each block into one element of <article>, in the same order, so block 7 of the source is
element 7 of the page. test_viewer.py checks this for every chapter in the repository.
"""
import difflib, hashlib, json, os, re, subprocess, tempfile
from pathlib import Path
import library

FENCE = re.compile(r"^::: (math|key|history|algo|cards|problems)\b")
ITEM = re.compile(r"^(?:([-*+])|(\d+)[.)])\s")
MADE = re.compile(r"\{\{(fig|widget|code) ([\w.-]+)|\{#eq:([\w-]+)\}")
CODE = re.compile(r"^\{\{code ([\w.-]+)")
NAME = re.compile(r"[a-z0-9][a-z0-9-]{0,39}")
WORD = {"fig": "Figure", "eq": "Equation", "ch": "Chapter", "code": "Listing"}
_past = {}


class Refused(Exception):
    """A change that cannot be made. The text is shown to the person."""


# ---------------------------------------------------------------- blocks
def kind(text):
    """What a block is. The names are used by edit.js and kitmark.js."""
    m = FENCE.match(text)
    if m: return m[1] if m[1] in ("cards", "problems") else "box"
    m = re.match(r"\{\{(fig|widget|code)\b", text)
    if m: return {"fig": "figure"}.get(m[1], m[1])
    if re.match(r"#{1,4} ", text): return "heading"
    if ITEM.match(text): return "list"
    if text.startswith("|") and re.search(r"^\|[ :|-]+\|\s*$", text, re.M): return "table"
    return "text"


def split(body):
    """[(space before, block)] and the space after the last one. Joined again they give the same text."""
    spans, start, end, close, at = [], None, 0, None, 0
    def finish():
        nonlocal start
        if start is not None: spans.append([start, end]); start = None
    for line in body.splitlines(True):
        text = line.rstrip()
        if close:                                                   # inside a box, a tag, a formula or a listing
            end = at + len(text)
            if close(text): close = None; finish()
        elif not text: finish()
        else:
            opening = (lambda s: s == ":::") if FENCE.match(text) else (lambda s: s.endswith("}}")) if re.match(r"\{\{\w", text) else (lambda s: s.startswith("```")) if text.startswith("```") else None
            if opening or re.match(r"#{1,4} ", text): finish()
            if start is None: start = at
            end = at + len(text)
            if opening and not (text.startswith("{{") and opening(text)): close = opening
            elif opening or re.match(r"#{1,4} ", text): finish()
        at += len(line)
    finish(); joined = []
    for s in spans:                                                 # a list with empty lines between its items is one list
        before = body[joined[-1][0]:joined[-1][1]] if joined else ""
        a, b = ITEM.match(before), ITEM.match(body[s[0]:s[1]])
        lead = body[body.rfind("\n", 0, s[0]) + 1:s[0] + 1]
        if a and ((b and bool(a[1]) == bool(b[1])) or lead[:2].isspace()): joined[-1][1] = s[1]
        else: joined.append(s)
    out, last = [], 0
    for a, b in joined: out.append((body[last:a], body[a:b])); last = b
    return out, body[last:]


class Text:
    """A chapter's Markdown, taken apart."""
    def __init__(self, raw):
        m = re.match(r"---\n(.*?)\n---\n", raw, re.S)
        if not m: raise Refused("This chapter has no header between --- lines.")
        self.head = [l.split(": ", 1) for l in m[1].splitlines() if ": " in l]
        self.parts, self.tail = split(raw[m.end():])

    meta = property(lambda self: dict(self.head))
    blocks = property(lambda self: [b for _, b in self.parts])

    def splice(self, at, remove, add):
        if not (0 <= at <= len(self.parts) and 0 <= remove <= len(self.parts) - at): raise Refused("That passage is not there any more. Reload the page.")
        add = [t for t in (re.sub(r"[ \t]+$", "", str(t).replace("\r\n", "\n"), flags=re.M).strip("\n") for t in add) if t.strip()]
        first = self.parts[0][0] if self.parts else "\n"
        self.parts[at:at + remove] = [("\n\n", t) for t in add]
        for i in {0, at + len(add)} & set(range(len(self.parts))):   # the space around what was put in or taken out
            space, text = self.parts[i]; self.parts[i] = (first if i == 0 else space if space.count("\n") > 1 else "\n\n", text)

    def __str__(self):
        return "---\n" + "\n".join(f"{k}: {v}" for k, v in self.head) + "\n---\n" + "".join(s + b for s, b in self.parts) + (self.tail or "\n")


# ---------------------------------------------------------------- chapters and files
def digest(data): return hashlib.sha256(data).hexdigest()[:16]


class Files:
    """A course's src/ with changes laid over it that are not on disk: {path in src/: text, or None for a picture}."""
    def __init__(self, course, over=None): self.src = course.folder / "src"; self.over = over or {}
    def name(self, f): return f.relative_to(self.src).as_posix()
    def has(self, f): return self.name(f) in self.over or f.is_file()
    def read(self, f): name = self.name(f); return self.over[name] if name in self.over else library.read(f)


def chapter_file(course, chapter):
    """The Markdown file of a chapter, found by its id."""
    for f in sorted((course.folder / "src/chapters").glob("*.md")):
        if re.search(r"^id: (.*)$", library.read(f)[:600], re.M)[1].strip() == chapter: return f
    raise Refused("There is no such chapter.")


def git(*a, cwd=None, ok=False, data=None):
    r = subprocess.run(["git", "-C", str(cwd or library.ROOT.parent), *a], capture_output=True, input=data, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    if r.returncode and not ok: raise Refused((r.stderr or r.stdout).decode("utf-8", "replace").strip() or f"git {a[0]} failed")
    return b"" if r.returncode else r.stdout


def lock(course):
    try: return json.loads(library.read(course.folder / "build.lock.json"))["web"]["inputs"]
    except (OSError, ValueError, KeyError): return {}


def built_from(course, file):
    """The text of a source file when the pages were built, or None if it was not there or cannot be found."""
    name = file.relative_to(library.ROOT).as_posix(); want = lock(course).get(name)
    if not want: return None
    if want in _past: return _past[want]
    if file.is_file() and digest(file.read_bytes()) == want: return library.read(file)
    path = file.relative_to(library.ROOT.parent).as_posix()
    for commit in ["HEAD", *git("rev-list", "-40", "HEAD", "--", path, ok=True).decode().split()]:
        data = git("show", f"{commit}:{path}", ok=True)
        if data and digest(data) == want: _past[want] = data.decode("utf-8"); return _past[want]
    return None


def changed_files(course):
    """Source files that differ from the ones the pages were built from."""
    known = lock(course)
    return {f for d in ("chapters", "code") for f in (course.folder / "src" / d).glob("*.*") if f.is_file()
            and known.get(f.relative_to(library.ROOT).as_posix()) != digest(f.read_bytes())}


def is_changed(course, chapter):
    """True if a chapter's page is behind its source."""
    try: file = chapter_file(course, chapter)
    except Refused: return False
    changed = changed_files(course)
    return file in changed or any(f.name in library.read(file) for f in changed if f.suffix == ".py")


def texts(course, files=None): return {f: Text((files or Files(course)).read(f)) for f in sorted((course.folder / "src/chapters").glob("*.md"))}


def references(chapters):
    """{key: (label, address, title)} for everything that {@...} can point to, numbered as the build does."""
    out = {}
    for t in chapters.values():
        n = {"fig": 0, "eq": 0, "code": 0}; m = t.meta; page = f"{m['id']}.html"; number = m["n"]
        out[f"ch:{m['id']}"] = (f"Chapter {number}" if number.isdigit() else m["title"], page, m["title"])
        for x in MADE.finditer("\n\n".join(t.blocks)):
            k = "fig" if x[1] in ("fig", "widget") else x[1] or "eq"; n[k] += 1; i = Path(x[2]).stem if x[1] else x[3]
            full = f"{number if number.isdigit() else 0}.{n[k]}"
            out[f"{k}:{i}"] = (f"({full})" if k == "eq" else f"{WORD[k]} {full}", f"{page}#{k}-{i}", m["title"])
    return out


def pair(old, new, ops):
    """Take changes apart until each is one passage edited, added or deleted, so that each can be shown and undone alone."""
    out = []
    for op, a, b, c, d in ops:
        if op != "replace": out += [(op, a, b, c, d)] if op == "equal" else [(op, i, i + 1, c, c) for i in range(a, b)] or [(op, a, a, j, j + 1) for j in range(c, d)]; continue
        if (b - a) * (d - c) > 2500: out += [("delete", i, i + 1, c, c) for i in range(a, b)] + [("insert", b, b, j, j + 1) for j in range(c, d)]; continue
        alike = {(i, j): r if (r := difflib.SequenceMatcher(None, old[i].split(), new[j].split(), autojunk=False).ratio()) > .3 and kind(old[i]) == kind(new[j]) else 0 for i in range(a, b) for j in range(c, d)}
        best = {}
        for i in range(b, a - 1, -1):
            for j in range(d, c - 1, -1): best[i, j] = 0 if i == b or j == d else max(best[i + 1, j], best[i, j + 1], best[i + 1, j + 1] + alike[i, j])
        i, j = a, c
        while i < b or j < d:
            if i < b and j < d and alike[i, j] and best[i, j] == best[i + 1, j + 1] + alike[i, j]: out.append(("replace", i, i + 1, j, j + 1)); i += 1; j += 1
            elif i < b and (j == d or best[i, j] == best[i + 1, j]): out.append(("delete", i, i + 1, j, j)); i += 1
            else: out.append(("insert", i, i, j, j + 1)); j += 1
    return out


def state(course, chapter, files=None):
    """Everything the editor needs to know about one chapter.

    Changes are counted from the text that the pages were built from. With `files`, which holds a reader's own changes,
    they are counted from the text on disk, so that a reader is not shown other people's changes as their own.
    """
    own = files is not None; files = files or Files(course)
    file = chapter_file(course, chapter); raw = files.read(file); now = Text(raw); past = library.read(file) if own else built_from(course, file); base = Text(past) if past else None
    def programs(t, read):
        names = [m[1] for m in map(CODE.match, t.blocks) if m]
        return {n: read(course.folder / "src/code" / n) for n in names}
    on_disk = lambda f: library.read(f) if f.is_file() else None
    current = programs(now, on_disk); before = programs(base, on_disk if own else lambda f: built_from(course, f)) if base else {}
    key = lambda code: lambda b: b + "\0" + (code.get(CODE.match(b)[1]) or "") if CODE.match(b) else b
    ops = difflib.SequenceMatcher(None, list(map(key(before), base.blocks)), list(map(key(current), now.blocks)), autojunk=False).get_opcodes() if base else []
    ops = pair(base.blocks, now.blocks, ops) if base else []
    show = lambda t: [{"kind": kind(b), "text": b} for b in t.blocks]
    pictures = {}                                                   # new pictures that the build has not put in web/ yet
    for m in (re.match(r"\{\{fig ([\w.-]+)", b) for b in now.blocks):
        if m and not (course.web / f"fig/{m[1]}.svg").is_file():
            file = next((course.folder / f"src/data/{m[1]}.{e}" for e in ("png", "jpg") if (course.folder / f"src/data/{m[1]}.{e}").is_file()), None)
            if file: pictures[m[1]] = f"/_viewer/picture{course.url}{file.name}"
    return {"version": digest(raw.encode()), "head": now.meta, "blocks": show(now), "programs": current,
            "base": show(base) if base else None, "base_head": base.meta if base else None, "base_programs": before,
            "ops": ops, "pictures": pictures, "refs": references(texts(course, files)), "behind": own and is_changed(course, chapter)}


# ---------------------------------------------------------------- what would stop the build
def problems(course, chapters, new=()):
    """Mistakes that would stop the build, in plain words. `new` names files that are about to be written."""
    out, seen, src = [], set(), course.folder / "src"; refs = references(chapters)
    there = lambda path: path in new or (src / path).is_file()
    for t in chapters.values():
        where = t.meta.get("title", "")
        for b in t.blocks:
            k = kind(b); say = lambda s: out.append(f"{where}: {s}")
            if FENCE.match(b) and (not b.endswith("\n:::") or re.search(r"\n::: \w", b)): say("a box, a set of recall questions or a set of problems is not closed with a line of three colons."); continue
            if k in ("cards", "problems"):
                q, a = ("Q", "A") if k == "cards" else ("P", "S"); order = "".join(re.findall(rf"^({q}|{a}): ", b, re.M))
                if not order or order != (q + a) * (len(order) // 2): say(f"every question needs an answer ({q}: and {a}: lines, in turn).")
            if b.startswith("{{"):
                p = [x.strip() for x in b.strip("{}").split("|")]; head = p[0].split()
                if len(head) < 2 or not b.endswith("}}") or len(p) != (4 if k == "widget" else 2): say(f"`{b[:40]}` needs a name and a caption, with one | between them. Inside a caption write \\mid for a bar."); continue
                if k == "figure" and not (there(f"figures/{head[1]}.py") or (course.web / f"fig/{head[1]}.svg").is_file()): say(f"there is no figure `{head[1]}`.")
                if k == "code" and not there(f"code/{head[1]}"): say(f"there is no program `{head[1]}`.")
            elif re.search(r"\{\{(fig|widget|code) ", b): say("a figure or program must stand alone, with an empty line before and after it.")
            for m in re.finditer(r"\{@([\w:.-]+)\}", b):
                if m[1] not in refs: say(f"`{m[1]}` is referred to, but it is not in this course.")
            for m in MADE.finditer(b):
                i = f"{'fig' if m[1] in ('fig', 'widget') else m[1] or 'eq'}:{Path(m[2]).stem if m[1] else m[3]}"
                if i in seen: say(f"the name `{i}` is used twice.")
                seen.add(i)
            i = 0
            while (i := b.find("^[", i)) >= 0:
                depth, j = 1, i + 2
                while depth and j < len(b): depth += {"[": 1, "]": -1}.get(b[j], 0); j += 1
                if depth: say("a side note is not closed with ]."); break
                i = j
    return out


# ---------------------------------------------------------------- writing
def write(path, data):
    """Replace a file in one step, so that a crash never leaves half of it."""
    path.parent.mkdir(parents=True, exist_ok=True)
    data = data.encode("utf-8") if isinstance(data, str) else data
    fd, temp = tempfile.mkstemp(dir=path.parent, prefix=".saving-")
    try:
        with os.fdopen(fd, "wb") as f: f.write(data)
        os.chmod(temp, path.stat().st_mode & 0o777 if path.exists() else 0o644); os.replace(temp, path)
    except BaseException:
        if os.path.exists(temp): os.unlink(temp)
        raise


PICTURE = '''"""The picture {id}, as it is, in light and in dark mode. Its origin is in data/sources.toml."""
import base64, os
data = base64.b64encode(open("data/{file}", "rb").read()).decode()
svg = f\'\'\'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<image width="{w}" height="{h}" href="data:image/{type};base64,{{data}}"/></svg>
\'\'\'
for end in ("", "-dark"): open(f"{{os.environ['FIGDIR']}}/{id}{{end}}.svg", "w").write(svg)
'''
SIGNS = {"png": b"\x89PNG", "jpeg": b"\xff\xd8\xff"}
LICENCES = ["CC-BY-4.0", "CC0-1.0", "CC-BY-3.0", "PDDL-1.0", "public-domain", "public-archive", "MIT", "BSD-3-Clause", "Apache-2.0"]    # policies/rules.toml, DATA-1


def picture_files(course, p, data, files):
    """{path in src/: content} for a new picture: the picture, the script that puts it in the build, and its origin."""
    name, form = str(p.get("id", "")), p.get("type")
    if not NAME.fullmatch(name): raise Refused("The picture needs a short name of small letters, digits and hyphens.")
    if form not in SIGNS or not data.startswith(SIGNS[form]): raise Refused("The picture must be a PNG or JPEG file.")
    try: w, h = int(p["w"]), int(p["h"])
    except (KeyError, TypeError, ValueError): raise Refused("The size of the picture is missing.")
    if not (0 < w <= 4000 and 0 < h <= 4000): raise Refused("The picture is too large.")
    file = f"{name}.{'jpg' if form == 'jpeg' else form}"; src = course.folder / "src"
    if files.has(src / f"data/{file}") or files.has(src / f"figures/{name}.py") or (course.web / f"fig/{name}.svg").exists(): raise Refused(f"There is already a picture or figure called {name}. Choose another name.")
    origin = {k: " ".join(str(p.get(k, "")).split()) for k in ("origin", "url", "licence", "credit", "changes")}
    for k, label in (("origin", "where the picture is from"), ("url", "its web address"), ("credit", "who made it")):
        if not origin[k]: raise Refused(f"Please say {label}.")
    if origin["licence"] not in LICENCES: raise Refused("Choose a licence that lets others reuse the picture.")
    origin["changes"] = origin["changes"] or "None."
    sources = src / "data/sources.toml"; old = files.read(sources).rstrip("\n") + "\n\n" if files.has(sources) else "# Where every file in this folder comes from. Rule DATA-1 checks that it is complete.\n\n"
    entry = "\n".join(["[[file]]", *(f"{k} = {json.dumps(v, ensure_ascii=False)}" for k, v in {"name": file, **origin}.items())]) + "\n"
    return {f"data/{file}": data, f"figures/{name}.py": PICTURE.format(id=name, file=file, type=form, w=w, h=h), "data/sources.toml": old + entry}


def plan(course, chapter, version, splices, head=None, programs=None, picture=None, picture_data=b"", files=None):
    """{path in src/: new content} for a change to a chapter and the files that belong to it. Refuses if anything is wrong."""
    over = files or Files(course); file = chapter_file(course, chapter); raw = over.read(file)
    if digest(raw.encode()) != version: raise Refused("This chapter was changed by something else since you opened it, such as an editor or an agent. Your text is kept here. Reload the page, then save it again.")
    chapters = texts(course, over); before = problems(course, chapters, over.over); t = chapters[file]
    for s in splices: t.splice(int(s["at"]), int(s.get("remove", 0)), list(s.get("add", [])))
    for k in ("title", "lede"):
        if head and k in head:
            value = " ".join(str(head[k]).split())
            if not value: raise Refused("A chapter needs a title and a summary.")
            t.head = [[a, value if a == k else b] for a, b in t.head]
    files = {}
    for name, code in (programs or {}).items():
        if not re.fullmatch(r"[a-z][a-z0-9_]{0,39}\.py", name): raise Refused("A program needs a name of small letters, digits and _, ending in .py.")
        files[f"code/{name}"] = str(code).replace("\r\n", "\n").rstrip() + "\n"
    if picture: files.update(picture_files(course, picture, picture_data, over))
    chapters[file] = Text(str(t)); wrong = [p for p in problems(course, chapters, {*over.over, *files}) if p not in before]
    if wrong: raise Refused("Not saved. " + " ".join(dict.fromkeys(wrong)))
    return {**files, over.name(file): str(t)}


def edit(course, chapter, *a, **more):
    """Make such a change on disk. Nothing is written if anything is wrong."""
    for name, data in plan(course, chapter, *a, **more).items():
        file = course.folder / "src" / name; write(file, data); library._memo.pop(file, None)
    return state(course, chapter)
