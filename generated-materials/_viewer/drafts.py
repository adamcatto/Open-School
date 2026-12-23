"""Changes that a reader of the public site makes to a course. They are kept in the reader's browser, never here.

A draft is {"files": {path in src/: text, or None for a picture}, "base": {path in src/: the published text it was made from}}.
The browser sends it with each request and gets it back, brought up to date with the published course. This file writes nothing.
"""
import difflib, re
import library, source, work
from source import Files, Refused, Text

SOURCES = "data/sources.toml"
MADE = re.compile(r"(?:figures/([a-z0-9][a-z0-9-]{0,39})\.py|data/([a-z0-9][a-z0-9-]{0,39})\.(?:png|jpg))")
MOST, LONGEST = 80, 200_000     # files in a draft, characters in one text


def course(q):
    c = next((c for c in library.courses() if c.built and f"{c.subject}/{c.topic}" == q.get("course")), None)
    if not c: raise Refused("There is no such course.")
    return c


# ---------------------------------------------------------------- a draft and a course that changed since
def merge(base, mine, theirs):
    """(list, number of places where both changed the same thing). In those places mine is kept."""
    hunks = sorted([(a, b, who, new[c:d]) for who, new in enumerate((mine, theirs))
                    for op, a, b, c, d in difflib.SequenceMatcher(None, base, new, autojunk=False).get_opcodes() if op != "equal"], key=lambda h: h[:3])
    out, at, clashes = [], 0, 0
    while hunks:
        group = [hunks.pop(0)]; low, high = group[0][:2]
        while hunks and (hunks[0][0] < high or hunks[0][0] == low): group.append(hunks.pop(0)); high = max(high, group[-1][1])
        def side(who):
            text, i = [], low
            for a, b, w, new in group:
                if w == who: text += base[i:a] + new; i = b
            return text + base[i:high]
        out += base[at:low]; at = high; sides = {h[2] for h in group}
        if len(sides) == 1: out += side(*sides)
        elif side(0) == side(1): out += side(0)
        elif low == high: out += side(1) + side(0)                  # both only added something here
        else: out += side(0); clashes += 1
    return out + base[at:], clashes


def merge_chapter(base, mine, theirs):
    b, m, t = map(Text, (base, mine, theirs)); clashes = 0; head = []
    for k, now in t.head:
        was, own = b.meta.get(k), m.meta.get(k, now)
        clashes += len({was, own, now}) == 3; head.append([k, now if own == was else own])
    t.head = head; blocks, n = merge(b.blocks, m.blocks, t.blocks)
    space = {text: s for s, text in [*m.parts, *t.parts]}; first = t.parts[0][0] if t.parts else "\n"
    t.parts = [(first if i == 0 else space[x] if space[x].count("\n") > 1 else "\n\n", x) for i, x in enumerate(blocks)]
    return str(t), clashes + n


def entries(text): return re.split(r"(?m)^(?=\[\[file\]\])", text.rstrip("\n") + "\n\n") if text.strip() else []


def merge_sources(base, mine, theirs):
    return "".join(merge(*map(entries, (base, mine, theirs)))[0]).rstrip("\n") + "\n", 0


def settle(c, draft):
    """The draft on top of the course as it is published now: (files, base, titles of chapters where both changed the same passage)."""
    sent, old, src = draft.get("files") or {}, draft.get("base") or {}, c.folder / "src"; files, base, clashes = {}, {}, []
    if not isinstance(sent, dict) or not isinstance(old, dict) or len(sent) > MOST: raise Refused("This draft cannot be read.")
    chapters = {f"chapters/{f.name}" for f in (src / "chapters").glob("*.md")}
    for name, text in sent.items():
        made = MADE.fullmatch(name)
        if made:                                                    # new pictures. One that is published by now needs no draft
            if (src / f"figures/{made[1] or made[2]}.py").is_file(): continue
            if (text is None) != bool(made[2]) or (text and (not isinstance(text, str) or len(text) > LONGEST)): raise Refused("This draft cannot be read.")
            files[name] = text; continue
        if name.startswith("chapters/") and name not in chapters: raise Refused(f"The chapter in {name} is not in this course any more. Your text is still in this browser, under Your changes.")
        if name not in chapters and name != SOURCES: raise Refused("A draft can hold chapters and pictures only.")
        now = library.read(src / name) if (src / name).is_file() else ""; was = old.get(name, now)
        if not all(isinstance(x, str) and len(x) <= LONGEST for x in (text, was)): raise Refused("This chapter is too long to edit here.")
        if now not in (text, was):
            text, n = (merge_chapter if name in chapters else merge_sources)(was, text, now)
            if n: clashes.append(Text(text).meta.get("title", name))
        if name in chapters and Text(text).meta.get("id") != Text(now).meta.get("id"): raise Refused("This draft cannot be read.")
        if text != now: files[name], base[name] = text, now
    return files, base, clashes


def tidy(c, files):
    """The same files without pictures that no chapter shows, such as one whose passage was deleted again."""
    over = Files(c, files); text = "\n".join(over.read(f) for f in (c.folder / "src/chapters").glob("*.md")); out = dict(files)
    for name in files:
        m = MADE.fullmatch(name)
        if not m or re.search(rf"\{{\{{fig {re.escape(m[1] or m[2])}[ |]", text): continue
        del out[name]; file = name.split("/")[1]
        if m[2] and SOURCES in out: out[SOURCES] = "".join(e for e in entries(out[SOURCES]) if f'name = "{file}"\n' not in e).rstrip("\n") + "\n"
    if SOURCES in out and not any(n.startswith("data/") and n != SOURCES for n in out): del out[SOURCES]
    return out


# ---------------------------------------------------------------- what a page can ask for
def answer(c, chapter, files, base, clashes=()):
    return {**source.state(c, chapter, Files(c, files)), "draft": {"files": files, "base": base}, "clashes": list(clashes)}


def chapter(q):
    c = course(q); return answer(c, q.get("chapter"), *settle(c, q.get("draft") or {}))


def edit(q):
    """Change a passage. The picture itself stays in the browser: only its first bytes come here, which say what kind it is."""
    c = course(q); files, base, clashes = settle(c, q.get("draft") or {})
    if q.get("programs"): raise Refused("Programs can be changed only in the viewer on your own computer, where they can be run.")
    p = q.get("picture"); start = source.SIGNS.get(p.get("type"), b"") if isinstance(p, dict) and p.get("data") else b""
    new = source.plan(c, q.get("chapter"), q.get("version"), q.get("splices") or [], q.get("head"), None, p, start, Files(c, files))
    for name, content in new.items():
        files[name] = None if isinstance(content, bytes) else content
        if isinstance(content, str) and not MADE.fullmatch(name): f = c.folder / "src" / name; base.setdefault(name, library.read(f) if f.is_file() else "")
    files, base, _ = settle(c, {"files": files, "base": base})
    return answer(c, q.get("chapter"), files, base, clashes)


def changes(q):
    """What a draft changes, for the page that lists it."""
    c = course(q); files, base, clashes = settle(c, q.get("draft") or {}); rows = []
    for name, text in sorted(tidy(c, files).items()):
        lines = list(difflib.unified_diff(base.get(name, "").splitlines(), (text or "").splitlines(), lineterm="", n=1))[2:]
        head = Text(text).meta if name.startswith("chapters/") else {}
        rows.append({"path": name, "title": head.get("title"), "page": f"{c.url}{head['id']}.html" if head else None, "state": "changed" if base.get(name) else "new", "diff": "\n".join(lines)})
    return {"title": c.about["title"], "files": rows, "draft": {"files": files, "base": base}, "clashes": clashes}


def counts(chapters):
    """The part of a course's row in generated-materials/README.md that changes with its text, as rule REPO-7 wants it."""
    n = {}
    for t in chapters.values():
        n["chapter"] = n.get("chapter", 0) + t.meta["n"].isdigit()
        for b in t.blocks:
            k = source.kind(b); n[k] = n.get(k, 0) + (len(re.findall(r"^[QP]: ", b, re.M)) if k in ("cards", "problems") else 1)
    n = {k: n.get(k, 0) for k in ("chapter", "figure", "widget", "code", "cards", "problems")}
    return f"{n['chapter']} chapters, {n['figure'] + n['widget']} figures ({n['widget']} interactive), {n['code']} Python programs, {n['cards']} recall cards, {n['problems']} problems"


def ready(c, draft):
    """{path in the repository: text, or None for a picture} to send, or a refusal that says what is missing."""
    files = tidy(c, settle(c, draft)[0]); over = Files(c, files)
    if not files: raise Refused("There is nothing to contribute: the published course says the same as your draft.")
    published = source.texts(c); mine = source.texts(c, over); wrong = [p for p in source.problems(c, mine, files) if p not in source.problems(c, published)]
    if wrong: raise Refused("This would stop the course from being built. " + " ".join(dict.fromkeys(wrong)))
    out = {f"generated-materials/{c.subject}/{c.topic}/src/{name}": text for name, text in files.items()}
    readme = library.read(library.ROOT / "README.md") if (library.ROOT / "README.md").is_file() else ""; was, now = counts(published), counts(mine)
    rows = readme.split("\n"); new = [r.replace(was, now) if f"]({c.subject}/{c.topic}" in r else r for r in rows]
    if new != rows: out["generated-materials/README.md"] = "\n".join(new)
    return out
