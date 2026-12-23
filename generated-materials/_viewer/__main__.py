"""Open every course in one web app, on this computer only.

    python3 generated-materials/_viewer [--port 8765] [--no-open]
    python3 generated-materials/_viewer --public      # for a web host: anyone may read, nobody may change anything

Needs Python 3.9 or later and nothing else. Stop it with Ctrl+C.
If 8765 is taken, the next free port is used, unless --port asked for one.
"""
import argparse, hashlib, json, mimetypes, os, re, sys, threading, urllib.request, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlsplit
import api, landing, library, pages, work

HERE = Path(__file__).resolve().parent
OWN = {"landing.css": HERE / "landing.css", "landing.js": HERE / "landing.js",
       "viewer.css": HERE / "viewer.css", "viewer.js": HERE / "viewer.js",
       "favicon.svg": library.ROOT / "_kit/favicon.svg", "font.woff2": library.ROOT / "_kit/fonts/archivo-latin-wght-normal.woff2"}
EDITOR = {name: HERE / name for name in ("edit.css", "edit.js", "kitmark.js", "setup.js")}
TYPES = {".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".html": "text/html"}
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
    if path == "/_viewer/formulas.js": return 200, "text/javascript; charset=utf-8", formulas(), None
    if path == "/_viewer/changes.patch": return 200, "text/x-diff; charset=utf-8", work.patch(), None
    if parts[:2] == ["_viewer", "picture"] and len(parts) == 5 and re.fullmatch(r"[a-z0-9-]+\.(png|jpg)", parts[4]):
        course = next((c for c in library.courses() if [c.subject, c.topic] == parts[2:4]), None)
        if course and (course.folder / "src/data" / parts[4]).is_file(): return send(course.folder / "src/data" / parts[4])
    if parts[0] == "_viewer" and len(parts) == 2 and parts[1] in EDITOR: return send(EDITOR[parts[1]])


def public_answer(path):
    """The same for what anyone may see: the built courses and the pages that lead to them."""
    parts = path.lstrip("/").split("/"); all_courses = [c for c in library.courses() if c.built or pages.EDITING]
    if path == "/": return page(landing.landing(all_courses))
    if path == "/courses": return 301, "text/plain", b"", "/courses/"
    if path == "/courses/": return page(pages.library(all_courses))
    if path.startswith("/_viewer/piece/"):
        excerpt = landing.excerpt_at(path, all_courses)
        if excerpt: return page(excerpt)
    if parts[0] == "_viewer" and len(parts) == 2 and parts[1] in OWN: return send(OWN[parts[1]])
    course = next((c for c in all_courses if c.built and [c.subject, c.topic] == parts[:2]), None)
    if course:
        name = "/".join(parts[2:])
        if len(parts) == 2: return 301, "text/plain", b"", course.url
        if not name: name = "index.html"
        if name == course.pdf.name and course.pdf.is_file(): return send(course.pdf)
        file = (course.web / name).resolve()
        if course.web.resolve() in file.parents and file.is_file():
            return page(pages.frame(course, name, all_courses)) if "/" not in name and name.endswith(".html") else send(file)
    return page(pages.missing(path, all_courses), 404)


def send(file):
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
        try: found = public_answer(unquote(urlsplit(self.path).path))
        except (OSError, ValueError): found = 400, "text/plain", b"There is no such address.", None
        # a browser that already has this version is told so, instead of getting it again
        tag = f'"{hashlib.sha256(found[2]).hexdigest()[:32]}"'; have = [t.strip().removeprefix("W/") for t in self.headers.get("If-None-Match", "").split(",")]
        if found[0] == 200 and tag in have: found = 304, found[1], b"", None
        self.reply(*found, tag=tag if found[0] in (200, 304) else None)

    def do_HEAD(self): self.do_GET()

    def reply(self, status, kind, body, to=None, tag=None):
        self.send_response(status)
        if to: self.send_header("Location", to)
        if tag: self.send_header("ETag", tag)
        if status != 304: self.send_header("Content-Type", kind); self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Frame-Options", "SAMEORIGIN"); self.send_header("X-Content-Type-Options", "nosniff"); self.end_headers()
        if self.command != "HEAD":
            try: self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError, TimeoutError): pass     # the reader moved on before the page arrived

    def log_message(self, *a): pass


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
    """Serve the courses to anyone, for reading only. A web host names the port in PORT."""
    pages.EDITING = False
    try: server = Server(("0.0.0.0", port), PublicHandler)
    except OSError as e: sys.exit(f"Port {port} is not available ({e.strerror})")
    print(f"Open School is open to everyone, for reading only, on port {port}  (Ctrl+C stops it)", flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: print()


def main():
    a = argparse.ArgumentParser(prog="python3 generated-materials/_viewer", description=__doc__.split("\n")[0])
    a.add_argument("--port", type=int, help="use this port only (default: 8765, or the next free port)")
    a.add_argument("--no-open", action="store_true", help="do not open a browser")
    a.add_argument("--public", action="store_true", help="for a web host: let anyone read, without editing, profile or agents (port: --port, or the variable PORT)")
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
