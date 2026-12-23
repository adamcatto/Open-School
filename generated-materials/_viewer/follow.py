"""A reader's changes on every device where they sign in, through a secret gist on their own GitHub account.

Each draft and each pull request sent from the site is one file of the gist. A device says which version of the gist it saw
last and what it changed since. It gets back everything, with changes from other devices worked in. Nothing is stored here.
"""
import json, re, urllib.error, urllib.request
import drafts, library, send
from source import Refused

ABOUT = "Open School: my unsent changes. The site keeps this up to date. Anyone who has the link can read it."
INDEX, NAME = "open-school.json", re.compile(r"draft:[a-z0-9-]+/[a-z0-9-]+|sent:[0-9]+")
RAW = "https://gist.githubusercontent.com/"


def file(name): return name.replace(":", ".").replace("/", ".") + ".json"


def fits(name, x):
    """True if x can be what a browser keeps under this name."""
    if not isinstance(x, dict): return False
    if name.startswith("sent:"): return str(x.get("url", "")).startswith("https://github.com/") and str(x.get("number")) == name[5:] and isinstance(x.get("draft"), dict)
    return x.get("course") == name[6:] and isinstance(x.get("files"), dict) and isinstance(x.get("base"), dict)


def read(gist):
    """{name: what is kept under it} from one version of the gist."""
    out = {}
    for f in gist["files"].values():
        text = f.get("content") or ""
        if f.get("truncated"):                                      # GitHub leaves out what is over one megabyte
            if not f["raw_url"].startswith(RAW): continue
            with urllib.request.urlopen(f["raw_url"], timeout=30) as a: text = a.read().decode()
        try: x = json.loads(text); name = x["name"]; kept = x["kept"]
        except (ValueError, KeyError, TypeError): continue
        if isinstance(name, str) and NAME.fullmatch(name) and fits(name, kept): out[name] = kept
    return out


def find(token):
    """The gist, or None. The oldest one, so that all devices choose the same if there are two."""
    found = []
    for page in range(1, 11):
        rows = send.ask("GET", f"{send.API}/gists?per_page=100&page={page}", token=token); found += [g for g in rows if INDEX in g["files"]]
        if len(rows) < 100: break
    return send.ask("GET", f"{send.API}/gists/{min(found, key=lambda g: (g['created_at'], g['id']))['id']}", token=token) if found else None


def unite(name, was, mine, theirs):
    """(draft or None, titles of chapters where two devices changed the same passage). `was` is what both began from."""
    if theirs == was or mine == theirs: return mine, []
    if mine == was: return theirs, []
    course = {"course": name[6:]}; empty = {"files": {}, "base": {}}; clashes = []
    try:
        c = drafts.course(course)
        def now(d): return drafts.settle(c, {"base": d["base"], "files": {k: v if isinstance(v, str) else None for k, v in d["files"].items()}})
        old, own, other = (now(d or empty) for d in (was, mine, theirs))
    except Refused: return mine or theirs, []                       # the course changed so much that the drafts do not fit it any more
    files, base = {}, {**other[1], **own[1]}; pictures = {k: v for d in (theirs, mine) if d for k, v in d["files"].items() if not isinstance(v, str)}
    for f in {*own[0], *other[0], *old[0]}:
        text = f.startswith("chapters/") or f == drafts.SOURCES
        if text: published = library.read(c.folder / "src" / f) if (c.folder / "src" / f).is_file() else ""
        a, m, t = (x[0].get(f, published) if text else (f in x[0], x[0].get(f)) for x in (old, own, other))
        if m == t or t == a: new = m
        elif m == a: new = t
        elif text: new, n = (drafts.merge_chapter if f != drafts.SOURCES else drafts.merge_sources)(a, m, t); clashes += [drafts.Text(new).meta.get("title", f)] if n else []
        else: new = m if m[0] else t
        if text and new != published: files[f] = new; base[f] = published
        if not text and new[0]: files[f] = pictures[f] if new[1] is None else new[1]
    if not files: return None, clashes
    more = {k: v for d in (theirs, mine) if d for k, v in d.items() if k not in ("files", "base")} if mine else course
    return {**more, "files": files, "base": {f: base[f] for f in files if f in base}}, clashes


def follow(q, token):
    """Bring one device and the gist to the same state."""
    seen, changed = q.get("seen"), q.get("changed") or {}
    if not all(NAME.fullmatch(n) and (x is None or fits(n, x)) for n, x in changed.items()): raise Refused("This draft cannot be read.")
    try:
        gist = find(token)
        if seen and (not gist or gist["id"] != seen["id"]): return {"all": True}        # the gist was deleted: the device has to send everything
        if not gist and not any(changed.values()): return {"items": {}, "clashes": []}
        if seen and not changed and gist["history"][0]["version"] == seen["version"]: return {"same": True, "id": gist["id"], "version": seen["version"], "url": gist["html_url"]}
        head = theirs = read(gist) if gist else {}; was = {}; clashes = []
        if seen and changed:
            try: was = theirs if gist["history"][0]["version"] == seen["version"] else read(send.ask("GET", f"{send.API}/gists/{gist['id']}/{seen['version']}", token=token))
            except urllib.error.HTTPError as e:
                if e.code not in (404, 422): raise
        for _ in range(4):
            items = dict(theirs)
            for name, mine in changed.items():
                items[name], both = unite(name, was.get(name), mine, theirs.get(name)) if name.startswith("draft:") else (mine, []); clashes += both
            items = {n: x for n, x in items.items() if x}; new = {n: items.get(n) for n in {*items, *head} if items.get(n) != head.get(n)}
            if not new: break
            files = {file(n): {"content": json.dumps({"name": n, "kept": x}, ensure_ascii=False)} if x else None for n, x in new.items()}
            if not gist: gist = send.ask("POST", f"{send.API}/gists", {"description": ABOUT, "public": False, "files": {INDEX: {"content": json.dumps({"about": ABOUT})}, **files}}, token); break
            before = gist["history"][0]["version"]; gist = send.ask("PATCH", f"{send.API}/gists/{gist['id']}", {"files": files}, token); versions = [h["version"] for h in gist["history"]]
            if before in versions[:2]: break
            # another device wrote in between, and its version of these files was replaced: work it in
            was, changed = theirs, new; theirs = read(send.ask("GET", f"{send.API}/gists/{gist['id']}/{versions[1]}", token=token)); head = {n: x for n, x in {**theirs, **new}.items() if x}
        return {"items": items, "clashes": sorted(set(clashes)), "id": gist["id"], "version": gist["history"][0]["version"], "url": gist["html_url"]}
    except (OSError, ValueError) as e: raise send.explain(e)


def pulls(login, token):
    """This person's newest pull requests, also those that were not made on the site: [{number, title, url, at, state, text}]. `text` says that an open one changes a course's text."""
    out = []; home = send.Repo(send.HOME, token)
    try:
        for p in home("GET", "/pulls?state=all&sort=created&direction=desc&per_page=100"):
            if (p.get("user") or {}).get("login") != login: continue
            state = "accepted" if p.get("merged_at") else "waits for review" if p["state"] == "open" else "closed"; text = False
            if p["state"] == "open" and sum(x["state"] == "waits for review" for x in out) < 20:
                text = any(re.match(r"generated-materials/[a-z0-9-]+/[a-z0-9-]+/src/", f["filename"]) for f in home("GET", f"/pulls/{p['number']}/files?per_page=100"))
            out.append({"number": p["number"], "title": p["title"], "url": p["html_url"], "at": p["created_at"], "state": state, "text": text})
    except (OSError, ValueError) as e: raise send.explain(e)
    return {"pulls": out}
