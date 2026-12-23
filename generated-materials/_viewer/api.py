"""What the page can ask the viewer to do: /_viewer/api/<name>. Each function takes the request's fields and returns JSON.

This can write files, run programs and use a GitHub login, so allowed() decides first who may ask. Only pages of the
viewer itself may: other websites are refused, although a browser would let them send requests to this computer.
"""
import base64, binascii
from urllib.parse import urlsplit
import agents, library, source, work
from source import Refused

LIMIT = 24_000_000      # bytes in one request


def allowed(headers, use):
    """Whether a request may go on. use is "page" (anyone may link to a page), "read" or "change" (only the viewer's own pages)."""
    host = headers.get("Host", "")
    try: name = urlsplit(f"//{host}").hostname
    except ValueError: return False
    if name not in ("localhost", "127.0.0.1"): return False
    if use == "page": return True
    if headers.get("Sec-Fetch-Site", "same-origin") not in ("same-origin", "none"): return False
    if use == "read": return True
    return headers.get("Origin") == f"http://{host}" and headers.get("Content-Type", "").split(";")[0] == "application/json"


def course(q):
    c = next((c for c in library.courses() if c.built and f"{c.subject}/{c.topic}" == q.get("course")), None)
    if not c: raise Refused("There is no such course.")
    return c


def job(q):
    j = work.Job.all.get(q.get("id"))
    if not j: raise Refused("That is not running any more.")
    return j


def me(q):
    p = work.profile(); folder = work.folder_state()
    return {"name": p["name"], "github": p["github"], "agent": p["agent"], "agents": agents.available(), "folder": folder, "changes": len([1 for _, f in work.changed() if not work.BUILT.match(f)]),
            "gh": bool(work.shutil.which("gh")), "saved_in": str(work.DATA / "profile.json")}


def edit(q):
    if not work.folder_state()["git"]: raise Refused("This copy of Open School has no git, so changes could not be tracked. Choose another folder in your profile.")
    data = b""
    if q.get("picture"):
        try: data = base64.b64decode(q["picture"].pop("data", ""), validate=True)
        except (binascii.Error, ValueError): raise Refused("The picture did not arrive in one piece.")
    c = course(q)
    with work.guard:
        out = source.edit(c, q.get("chapter"), q.get("version"), q.get("splices") or [], q.get("head"), q.get("programs"), q.get("picture"), data)
        if q.get("agent"):
            f = source.chapter_file(c, q["chapter"]).relative_to(library.ROOT.parent).as_posix(); have = work.profile()["agent_files"]
            if f not in have: work.save_profile(agent_files=[*have, f])
    return out


READ = {
    "me": me,
    "chapter": lambda q: source.state(course(q), q.get("chapter")),
    "folders": lambda q: work.folders(q.get("path", "")),
    "changes": lambda q: work.changes(),
    "job": lambda q: job(q).show(),
}
CHANGE = {
    "name": lambda q: work.set_name(q.get("name", "")) or me(q),
    "github": lambda q: work.connect_github(),
    "github-forget": lambda q: work.save_profile(github=None) and me(q),
    "folder": lambda q: work.choose_folder(q.get("path", ""), bool(q.get("copy"))),
    "agent": lambda q: agents.connect(q.get("agent")) or me(q),
    "edit": edit,
    "ask": lambda q: {"job": agents.ask(course(q), q.get("chapter"), q.get("kind"), q.get("passage", ""), q.get("wish", ""), q.get("focus", ""), q.get("after", "")).id},
    "run": lambda q: {"job": work.run_program(course(q), q.get("code", "")).id},
    "stop": lambda q: job(q).stop() or job(q).show(),
    "undo": lambda q: work.undo(q.get("path")),
    "check": lambda q: {"job": work.check().id},
    "build": lambda q: {"job": work.build(q.get("course")).id},
    "commit": lambda q: work.commit(q.get("title", ""), q.get("branch", ""), bool(q.get("anyway"))) and work.changes(),
    "contribute": lambda q: work.contribute(*(str(q.get(k, "")) for k in ("title", "what", "known", "unsure")), bool(q.get("helped"))),
    "new": lambda q: work.start_new(),
}


def call(name, q, change):
    """(status, answer)"""
    f = (CHANGE if change else READ).get(name)
    if not f: return 404, {"error": "The viewer cannot do that."}
    try: return 200, f(q)
    except Refused as e: return 400, {"error": str(e)}
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e: return 500, {"error": f"The viewer could not do that: {e!r}"}
