"""Open every course in one web app, on this computer only.

    python3 generated-materials/_viewer [--port 8765] [--no-open]
    python3 generated-materials/_viewer --public      # for a web host: anyone may read, nobody may change anything on it

Needs Python 3.9 or later and nothing else. Stop it with Ctrl+C.
If 8765 is taken, the next free port is used, unless --port asked for one.
"""
import argparse, base64, hashlib, hmac, json, mimetypes, os, re, sys, threading, urllib.request, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlsplit
import api, drafts, follow, landing, library, pages, send, source, work

HERE = Path(__file__).resolve().parent
OWN = {"landing.css": HERE / "landing.css", "landing.js": HERE / "landing.js",
       "viewer.css": HERE / "viewer.css", "viewer.js": HERE / "viewer.js",
       "favicon.svg": library.ROOT / "_kit/favicon.svg", "font.woff2": library.ROOT / "_kit/fonts/archivo-latin-wght-normal.woff2"}
EDITOR = {name: HERE / name for name in ("edit.css", "edit.js", "kitmark.js", "setup.js")}
SITE = {name: HERE / name for name in ("edit.css", "edit.js", "kitmark.js", "site.js", "contribute.js")}
TYPES = {".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".html": "text/html"}
PRIVATE = ("/_viewer/api/", "/_viewer/sign")      # answers that are for one person and must not be kept
REFUSAL = b"Only pages of this viewer may ask."
HOST, FIRST, TRIES = "127.0.0.1", 8765, 20


def page(text, status=200): return status, "text/html; charset=utf-8", text.encode(), None


def answer(path):
    """(status, content type, body, new address or None) for a URL path, on the reader's own computer."""
    return own_answer(path) or public_answer(path)


def own_answer(path):
    """The same for what only the person at this computer may see: profile, changes, editor and sources. None for anything else."""
    parts = path.lstrip("/").split("/")
    if path == "/profile/": return page(pages.profile(library.courses()))
    if path == "/changes/": return page(pages.changes(library.courses()))
    if path == "/_viewer/changes.patch": return 200, "text/x-diff; charset=utf-8", work.patch(), None
    if parts[0] == "_viewer" and len(parts) == 2 and parts[1] in EDITOR: return send_file(EDITOR[parts[1]])
    return preview_answer(path)


def site_answer(path):
    """The same for a public site where readers can contribute: the editor and the page with the reader's own changes."""
    name = path.removeprefix("/_viewer/")
    if path == "/changes/": return page(pages.contribute(library.courses()))
    if path != name and name in SITE: return send_file(SITE[name])
    return preview_answer(path)


def preview_answer(path):
    """What the editor needs to show a passage as it will look: formulas, and pictures that are not built yet."""
    parts = path.lstrip("/").split("/")
    if path == "/_viewer/formulas.js": return 200, "text/javascript; charset=utf-8", formulas(), None
    if parts[:2] == ["_viewer", "picture"] and len(parts) == 5 and re.fullmatch(r"[a-z0-9-]+\.(png|jpg)", parts[4]):
        course = next((c for c in library.courses() if [c.subject, c.topic] == parts[2:4]), None)
        if course and (course.folder / "src/data" / parts[4]).is_file(): return send_file(course.folder / "src/data" / parts[4])


def public_answer(path):
    """The same for what anyone may see: the built courses and the pages that lead to them."""
    parts = path.lstrip("/").split("/"); all_courses = [c for c in library.courses() if c.built or pages.EDITING]
    if path == "/": return page(landing.landing(all_courses))
    if path == "/courses": return 301, "text/plain", b"", "/courses/"
    if path == "/courses/": return page(pages.library(all_courses))
    if path.startswith("/_viewer/piece/"):
        excerpt = landing.excerpt_at(path, all_courses)
        if excerpt: return page(excerpt)
    if parts[0] == "_viewer" and len(parts) == 2 and parts[1] in OWN: return send_file(OWN[parts[1]])
    course = next((c for c in all_courses if c.built and [c.subject, c.topic] == parts[:2]), None)
    if course:
        name = "/".join(parts[2:])
        if len(parts) == 2: return 301, "text/plain", b"", course.url
        if not name: name = "index.html"
        if name == course.pdf.name and course.pdf.is_file(): return send_file(course.pdf)
        file = (course.web / name).resolve()
        if course.web.resolve() in file.parents and file.is_file():
            return page(pages.frame(course, name, all_courses)) if "/" not in name and name.endswith(".html") else send_file(file)
    return page(pages.missing(path, all_courses), 404)


def send_file(file):
    kind = TYPES.get(file.suffix) or mimetypes.guess_type(file.name)[0] or "application/octet-stream"
    return 200, kind + ("; charset=utf-8" if kind.startswith("text/") else ""), file.read_bytes(), None


def formulas():
    """The formula writer that the build uses, with the same shorthands, for previews."""
    kit = library.ROOT / "_kit"; short = re.search(r"const macros = (\{.*?\});", library.read(kit / "katex.js"), re.S)
    return (library.read(kit / "vendor/katex/katex.min.js") + f"\nwindow.SHORTHANDS = {short[1] if short else '{}'};\n").encode()


class PublicHandler(BaseHTTPRequestHandler):
    """Answers GET and HEAD with public pages. It has no way to reach api.py, so a visitor cannot change or run anything."""
    server_version = "OpenSchoolViewer"
    timeout = 30        # seconds: a visitor who sends nothing does not hold a thread

    def do_GET(self):
        try: found = self.find(unquote(urlsplit(self.path).path))
        except (OSError, ValueError): found = 400, "text/plain", b"There is no such address.", None
        # a browser that already has this version is told so, instead of getting it again
        tag = f'"{hashlib.sha256(found[2]).hexdigest()[:32]}"'; have = [t.strip().removeprefix("W/") for t in self.headers.get("If-None-Match", "").split(",")]
        if found[0] == 200 and tag in have: found = 304, found[1], b"", None
        self.reply(*found, tag=tag if found[0] in (200, 304) else None)

    def find(self, path): return public_answer(path)

    def do_HEAD(self): self.do_GET()

    def reply(self, status, kind, body, to=None, tag=None, cookies=()):
        self.send_response(status)
        if to: self.send_header("Location", to)
        if tag: self.send_header("ETag", tag)
        for c in cookies: self.send_header("Set-Cookie", c)
        if status != 304: self.send_header("Content-Type", kind); self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store" if self.path.startswith(PRIVATE) else "no-cache")
        self.send_header("X-Frame-Options", "SAMEORIGIN"); self.send_header("X-Content-Type-Options", "nosniff"); self.end_headers()
        if self.command != "HEAD":
            try: self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError, TimeoutError): pass     # the reader moved on before the page arrived

    def log_message(self, *a): pass


class SiteHandler(PublicHandler):
    """The public site where readers can also contribute, once it is registered with GitHub.

    It has no way to reach api.py either. A reader's draft comes with each request and goes back with the answer, and
    their key for GitHub stays in a cookie of theirs. So nothing a visitor sends is written or run here.
    """
    KEY, TRY = "__Host-github", "__Host-github-try"     # a browser takes such cookies only from this very site, over https
    CALLS = {"chapter": drafts.chapter, "edit": drafts.edit, "changes": drafts.changes}
    ACCOUNT = {"contribute": lambda q, who: send.contribute(q, who["token"]), "follow": lambda q, who: follow.follow(q, who["token"]), "pulls": lambda q, who: follow.pulls(who.get("login"), who["token"])}
    SMALL, LARGE = 2_000_000, {"contribute": 24_000_000, "follow": 8_000_000}       # bytes in a request
    busy, sending = (threading.BoundedSemaphore(4) for _ in range(2))       # how many are worked on at the same time; sending waits for GitHub

    def find(self, path): return site_answer(path) or public_answer(path)

    def do_GET(self):
        url = urlsplit(self.path); q = dict(parse_qsl(url.query))
        if url.path == "/_viewer/sign-in": return self.sign_in(q)
        if url.path == "/_viewer/signed-in": return self.signed_in(q)
        if url.path == "/_viewer/api/me": who = self.who(); return self.json(200, {"login": who.get("login"), "name": who.get("name", ""), "follows": bool(who.get("gists"))})
        super().do_GET()

    def do_POST(self):
        name = urlsplit(self.path).path.removeprefix("/_viewer/api/"); self.close_connection = True
        try: size = int(self.headers.get("Content-Length") or 0)
        except ValueError: size = -1
        if self.headers.get("Origin") != self.origin() or self.headers.get("Content-Type", "").split(";")[0] != "application/json": return self.reply(403, "text/plain", REFUSAL)
        who = self.who(); token = who.get("token")
        if name in self.ACCOUNT and not token: return self.json(401, {"error": "Sign in with GitHub first."})
        if not 0 <= size <= self.LARGE.get(name, self.SMALL): return self.json(413, {"error": "That is too large. Use fewer or smaller pictures."})
        try: q = json.loads(self.rfile.read(size))
        except (ValueError, RecursionError): q = None
        if not isinstance(q, dict): return self.json(400, {"error": "The request could not be read."})
        if name == "sign-out":
            if token: send.forget(token)
            return self.json(200, {}, [self.cookie(self.KEY, "", 0)])
        if name not in self.ACCOUNT and name not in self.CALLS: return self.json(404, {"error": "This site cannot do that."})
        turn = self.sending if name in self.ACCOUNT else self.busy
        if not turn.acquire(timeout=20): return self.json(503, {"error": "The site is busy. Try again in a moment."})
        try: self.json(200, self.ACCOUNT[name](q, who) if name in self.ACCOUNT else self.CALLS[name](q))
        except send.SignedOut as e: self.json(401, {"error": str(e)}, [self.cookie(self.KEY, "", 0)])
        except source.Refused as e: self.json(400, {"error": str(e)})
        except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as e:
            print(f"{name}: {e!r}", flush=True); self.json(500, {"error": "The site could not do that. Your changes are still in this browser."})
        finally: turn.release()

    def json(self, status, value, cookies=()): self.reply(status, "application/json; charset=utf-8", json.dumps(value, ensure_ascii=False).encode(), cookies=cookies)

    def origin(self):
        """This site's own address. Web hosts pass requests on without https, so the name decides."""
        host = self.headers.get("Host", ""); return f"{'http' if re.fullmatch(r'(localhost|127[.]0[.]0[.]1)(:[0-9]+)?', host) else 'https'}://{host}"

    def cookie(self, name, value, seconds): return f"{name}={value}; Path=/; Max-Age={seconds}; HttpOnly; Secure; SameSite=Lax"

    def cookies(self): return dict(c.strip().split("=", 1) for c in self.headers.get("Cookie", "").split(";") if "=" in c)

    def who(self):
        """{token, login, name} of the person signed in here, or {}."""
        try: who = json.loads(base64.urlsafe_b64decode(self.cookies()[self.KEY])); return who if isinstance(who, dict) and isinstance(who.get("token"), str) and re.fullmatch(r"[\w.-]+", who["token"]) else {}
        except (KeyError, ValueError): return {}

    def sign_in(self, q):
        """Go to GitHub, and remember in the browser where to come back to."""
        to = q.get("to", ""); to = to if re.fullmatch(r"/([\w.-]+/)*[\w.-]*", to) else "/changes/"
        url, state, verifier = send.begin(self.origin() + "/_viewer/signed-in")
        self.reply(302, "text/plain", b"", url, cookies=[self.cookie(self.TRY, f"{state}|{verifier}|{to}", 600)])

    def signed_in(self, q):
        """GitHub sends the reader back here. The state proves that the sign-in began in this browser."""
        state, verifier, to = (self.cookies().get(self.TRY, "").split("|") + ["", "", ""])[:3]; done = [self.cookie(self.TRY, "", 0)]
        if not state or not hmac.compare_digest(state.encode(), q.get("state", "").encode()) or not q.get("code"): return self.reply(302, "text/plain", b"", "/changes/?sign-in=stopped", cookies=done)
        try: who = send.finish(q["code"], verifier, self.origin() + "/_viewer/signed-in")
        except source.Refused as e: print(f"sign-in: {e}", flush=True); return self.reply(302, "text/plain", b"", "/changes/?sign-in=failed", cookies=done)
        self.reply(302, "text/plain", b"", to, cookies=[*done, self.cookie(self.KEY, base64.urlsafe_b64encode(json.dumps(who).encode()).decode(), 30 * 86400)])


class Handler(PublicHandler):
    """The viewer on the reader's own computer, which can also edit."""
    timeout = None

    def do_GET(self):
        url = urlsplit(self.path); path = unquote(url.path)
        ask = path.startswith("/_viewer/api/")
        if not api.allowed(self.headers, "read" if ask else "page"): return self.reply(403, "text/plain", REFUSAL)
        if ask: return self.json(*api.call(path[13:], dict(parse_qsl(url.query)), False))
        try: self.reply(*answer(path))
        except work.Refused as e: self.reply(400, "text/plain; charset=utf-8", str(e).encode())

    def do_POST(self):
        path = urlsplit(self.path).path; size = int(self.headers.get("Content-Length") or 0)
        if not api.allowed(self.headers, "change") or not path.startswith("/_viewer/api/"): self.close_connection = True; return self.reply(403, "text/plain", REFUSAL)
        if size > api.LIMIT: self.close_connection = True; return self.json(413, {"error": "That is too large."})
        try: q = json.loads(self.rfile.read(size))
        except ValueError: q = None
        self.json(*(api.call(path[13:], q, True) if isinstance(q, dict) else (400, {"error": "The request could not be read."})))

    def json(self, status, value): self.reply(status, "application/json; charset=utf-8", json.dumps(value, ensure_ascii=False).encode())


class Server(ThreadingHTTPServer):
    daemon_threads = True


def already_running(url):
    """True if the port is taken by another copy of this viewer."""
    try: return urllib.request.urlopen(url, timeout=2).headers.get("Server", "").startswith(Handler.server_version)
    except OSError: return False


def open_server(start, tries=1):
    """(port, server) on the first free port from start, looking at `tries` ports.

    The server is None when this viewer is already listening on that port.
    Raises OSError if none of those ports can be used.
    """
    last = None
    for port in range(start, min(start + tries, 65536)):
        try: return port, Server((HOST, port), Handler)
        except OSError as e:
            last = e
            if already_running(f"http://{HOST}:{port}/"): return port, None
    raise last or OSError("no port in range")


def serve_public(port):
    """Serve the courses to anyone. Readers can contribute if the site is registered with GitHub. A web host names the port in PORT."""
    pages.EDITING = False; pages.SITE = bool(send.ID and send.SECRET)
    try: server = Server(("0.0.0.0", port), SiteHandler if pages.SITE else PublicHandler)
    except OSError as e: sys.exit(f"Port {port} is not available ({e.strerror})")
    print(f"Open School is open to everyone, {'to read and to contribute with GitHub' if pages.SITE else 'for reading only'}, on port {port}  (Ctrl+C stops it)", flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: print()


def main():
    a = argparse.ArgumentParser(prog="python3 generated-materials/_viewer", description=__doc__.split("\n")[0])
    a.add_argument("--port", type=int, help="use this port only (default: 8765, or the next free port)")
    a.add_argument("--no-open", action="store_true", help="do not open a browser")
    a.add_argument("--public", action="store_true", help="for a web host: let anyone read, and contribute with GitHub if GITHUB_CLIENT_ID and GITHUB_CLIENT_SECRET are set (port: --port, or the variable PORT)")
    a = a.parse_args(); start = FIRST if a.port is None else a.port
    if a.public and a.port is None and os.environ.get("PORT"):
        try: start = int(os.environ["PORT"])
        except ValueError: sys.exit(f"PORT is {os.environ['PORT']!r}, which is not a number")
    if not 1 <= start <= 65535: sys.exit(f"Port {start} is not a valid port number")
    if a.public: return serve_public(start)
    try: port, server = open_server(start, 1 if a.port is not None else TRIES)
    except OSError as e:
        if a.port is not None: sys.exit(f"Port {start} is not available ({e.strerror}). Try --port {start + 1}")
        sys.exit(f"No free port from {start} to {min(start + TRIES, 65536) - 1} ({e.strerror})")
    url = f"http://localhost:{port}/"
    if server is not None:
        try: work.start()
        except work.Refused as e: print(e)
    if server is None:
        print(f"The viewer is already running at {url}")
        if not a.no_open: webbrowser.open(url)
        return
    if port != start: print(f"Port {start} is in use. Open School is at {url}  (Ctrl+C stops it)", flush=True)
    else: print(f"Open School is at {url}  (Ctrl+C stops it)", flush=True)
    for c in library.courses(): print(f"  {c.title}: " + (url.rstrip("/") + c.url if c.built else "not built yet"), flush=True)
    if not a.no_open: threading.Timer(.3, webbrowser.open, [url]).start()
    try: server.serve_forever()
    except KeyboardInterrupt: print()


if __name__ == "__main__": main()
