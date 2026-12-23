"""The reader's own set-up and changes: profile, folder, GitHub, long-running programs, and what git knows.

The profile is a file in .open-school/ at the top of this repository, which git ignores. No password or token is
ever stored there or read here: GitHub's own program `gh` signs in and keeps the login.
"""
import importlib.util, json, os, re, shutil, signal, subprocess, sys, threading, time
from pathlib import Path
from urllib.parse import urlencode
import library, source
from source import Refused, git

DATA = library.ROOT.parent / ".open-school"
UPSTREAM = "adamcatto/open-school"
EMPTY = {"version": 1, "name": "", "github": None, "folder": None, "agent": None, "agent_files": []}
guard = threading.RLock()       # one change at a time: two tabs may save at once


# ---------------------------------------------------------------- profile
def profile():
    try: saved = json.loads((DATA / "profile.json").read_text(encoding="utf-8"))
    except FileNotFoundError: saved = {}
    except (OSError, ValueError) as e: raise Refused(f"Your profile, {DATA / 'profile.json'}, cannot be read ({e}). Repair or remove that file.")
    return {**EMPTY, **saved}


def save_profile(**changes):
    with guard:
        p = {**profile(), **changes}; DATA.mkdir(exist_ok=True)
        if not (DATA / ".gitignore").exists(): source.write(DATA / ".gitignore", "*\n")
        source.write(DATA / "profile.json", json.dumps(p, indent=1, ensure_ascii=False) + "\n"); os.chmod(DATA / "profile.json", 0o600)
    return p


def set_name(name):
    name = " ".join(str(name).split())
    if len(name) > 80: raise Refused("That name is too long.")
    save_profile(name=name)


# ---------------------------------------------------------------- folder
def is_school(folder): return (folder / "generated-materials/_kit/build.py").is_file()


def use_folder(path):
    """Read courses from, and save changes to, this copy of Open School."""
    library.ROOT = Path(path) / "generated-materials"


def start():
    """Go back to the folder chosen earlier, if it is still there."""
    folder = profile()["folder"]
    if folder and is_school(Path(folder)): use_folder(folder)
    elif folder: print(f"Your folder {folder} is not there any more. Using {library.ROOT.parent}")


def folder_state():
    f = library.ROOT.parent; branch = git("symbolic-ref", "-q", "--short", "HEAD", cwd=f, ok=True).decode().strip()
    return {"path": str(f), "git": bool(git("rev-parse", "--show-toplevel", cwd=f, ok=True)), "branch": branch, "own": f == DATA.parent}


def full(path):
    path = str(path).strip()
    if not path: raise Refused("Type the folder's full path, such as ~/open-school.")
    p = Path(path).expanduser()
    if not p.is_absolute(): raise Refused("Type the full path, starting with / or ~ (or a drive letter on Windows).")
    return p


def folders(path):
    """Folders that continue what was typed, for the list under the field."""
    try:
        p = full(path); parent, start = (p, "") if str(path).endswith(("/", "\\")) else (p.parent, p.name.lower())
        found = sorted(f for f in parent.iterdir() if f.name.lower().startswith(start) and not f.name.startswith(".") and f.is_dir())
    except (Refused, OSError): return []
    return [{"path": str(f), "school": is_school(f)} for f in found[:40]]


def choose_folder(path, copy=False):
    """Connect a copy of Open School, or make one in a new or empty folder."""
    p = full(path)
    if p.is_dir() and not is_school(p):
        top = git("rev-parse", "--show-toplevel", cwd=p, ok=True).decode().strip()
        if top and is_school(Path(top)): p = Path(top)
    if not is_school(p):
        if p.exists() and (not p.is_dir() or any(p.iterdir())): raise Refused(f"{p} has other things in it and is not a copy of Open School. Choose a copy, or a new or empty folder.")
        if not copy: return {"offer": str(p)}
        here = library.ROOT.parent; origin = git("config", "--get", "remote.origin.url", cwd=here, ok=True).decode().strip()
        r = subprocess.run(["git", "clone", "-q", str(here), str(p)], capture_output=True, text=True)
        if r.returncode: raise Refused(f"The copy could not be made. {r.stderr.strip()}")
        if origin: git("remote", "set-url", "origin", origin, cwd=p)
    if not git("rev-parse", "--show-toplevel", cwd=p, ok=True): raise Refused(f"{p} is a copy of Open School without git, so changes could not be tracked. Choose a folder made with git clone.")
    p = p.resolve(); save_profile(folder=None if p == DATA.parent else str(p)); use_folder(p)
    return {"path": str(p)}


# ---------------------------------------------------------------- long-running programs
class Job:
    """Programs that run one after another while the page waits. Their output is kept in memory only."""
    all = {}

    def __init__(self, kind, commands, cwd, data=None, env=None, limit=1800, then=None):
        self.id, self.kind, self.out, self.err, self.state, self.result = f"{len(Job.all) + 1}-{os.urandom(4).hex()}", kind, "", "", "running", None
        self.commands, self.cwd, self.data, self.env, self.limit, self.then, self.p = commands, cwd, data, env, limit, then, None
        Job.all[self.id] = self; threading.Thread(target=self.run, daemon=True).start()

    def run(self):
        try:
            for c in self.commands:
                if self.state != "running": return
                self.p = subprocess.Popen(c, cwd=self.cwd, env=self.env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                          text=True, encoding="utf-8", errors="replace", start_new_session=os.name != "nt")
                clock = threading.Timer(self.limit, self.stop, ["It took too long and was stopped."]); clock.start()
                errors = threading.Thread(target=self.read, args=("err", self.p.stderr)); errors.start()
                try:
                    if self.data: self.p.stdin.write(self.data)
                    self.p.stdin.close()
                except OSError: pass                                # the program ended without reading its input
                self.read("out", self.p.stdout); code = self.p.wait(); errors.join(); clock.cancel()
                if self.state == "running" and code: self.state = "failed"; return
            if self.state != "running": return
            if self.then: self.result = self.then(self)
            self.state = "done"
        except (Refused, OSError, ValueError) as e: self.state = "failed"; self.err += f"\n{e}"

    def read(self, name, pipe):
        with pipe:
            for line in pipe:
                if len(getattr(self, name)) < 400_000: setattr(self, name, getattr(self, name) + line)

    def stop(self, why="Stopped."):
        if self.state != "running": return
        self.state = "stopped"; self.err += "\n" + why
        if self.p and self.p.poll() is None:
            try: os.killpg(self.p.pid, signal.SIGTERM) if os.name != "nt" else self.p.terminate()
            except OSError: pass

    def show(self): return {"id": self.id, "kind": self.kind, "state": self.state, "out": self.out, "err": self.err[-6000:].strip(), "result": self.result}


def run_program(course, code):
    """Run a program as the build would: from src/, with the course's other programs to import."""
    folder = DATA / "run" / os.urandom(4).hex(); source.write(folder / "program.py", str(code)); src = course.folder / "src"
    if not (DATA / ".gitignore").exists(): source.write(DATA / ".gitignore", "*\n")
    env = {**os.environ, "PYTHONPATH": os.pathsep.join([str(library.ROOT / "_kit"), str(src / "code")]), "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8", "OPENBLAS_NUM_THREADS": "1", "PYTHONWARNINGS": "ignore"}
    job = Job("program", [[sys.executable, str(folder / "program.py")]], src, env=env, limit=300)
    def tidy():
        while job.state == "running": time.sleep(.2)
        shutil.rmtree(folder, ignore_errors=True)
    threading.Thread(target=tidy, daemon=True).start()
    return job


# ---------------------------------------------------------------- GitHub
GH = {**os.environ, "GH_PROMPT_DISABLED": "1", "NO_COLOR": "1", "GH_NO_UPDATE_NOTIFIER": "1"}


def gh(*a, ok=False):
    if not shutil.which("gh"): raise Refused("GitHub's program gh is not installed. Get it at https://cli.github.com, then try again.")
    r = subprocess.run(["gh", *a], capture_output=True, text=True, env=GH, timeout=60)
    if r.returncode and not ok: raise Refused(f"GitHub said: {(r.stderr or r.stdout).strip()}")
    return "" if r.returncode else r.stdout.strip()


def who(): return json.loads(gh("api", "user", "--jq", "{login, name, id}", ok=True) or "null")


def remember(user):
    save_profile(github=user, name=profile()["name"] or user.get("name") or user["login"]); return user


def connect_github():
    """Use the login that gh already has, or start GitHub's sign-in, where a code is typed on github.com."""
    user = who()
    if user: return {"user": remember(user)}
    def then(job):
        user = who()
        if not user: raise Refused("GitHub did not confirm the sign-in.")
        return remember(user)
    return {"job": Job("github", [["gh", "auth", "login", "--hostname", "github.com", "--git-protocol", "https", "--skip-ssh-key", "--web"]], DATA.parent, env=GH, limit=900, then=then).id}


# ---------------------------------------------------------------- changes
BUILT = re.compile(r"^generated-materials/[^/]+/[^/]+/(web/|build\.lock\.json$|cards-anki\.tsv$|[^/]+\.pdf$)")


def changed():
    """[(state, path)] of files in courses that differ from the last commit."""
    out = git("status", "--porcelain=v1", "-z", "-uall", "--no-renames", "--", "generated-materials", ok=True).decode("utf-8", "replace")
    rows = [(r[:2].strip(), r[3:]) for r in out.split("\0") if len(r) > 3]
    return [(s, p) for s, p in rows if p.count("/") > 2 and not p.split("/")[1].startswith("_")]


def diff(state, path):
    if state != "??": return git("diff", "HEAD", "--", path, ok=True).decode("utf-8", "replace")
    try: text = (library.ROOT.parent / path).read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError): return ""
    return "@@ new file @@\n" + "".join(f"+{l}\n" for l in text.splitlines())


def main_branch():
    ref = git("symbolic-ref", "-q", "--short", "refs/remotes/origin/HEAD", ok=True).decode().strip()
    return ref.split("/", 1)[1] if "/" in ref else "main"


def chapter_of(path):
    """The address of the page that a source file belongs to, if it is a chapter."""
    m = re.match(r"generated-materials/([^/]+/[^/]+)/src/chapters/", path)
    if not m or not (library.ROOT.parent / path).is_file(): return None
    i = re.search(r"^id: (.*)$", library.read(library.ROOT.parent / path)[:600], re.M); return f"/{m[1]}/{i[1].strip()}.html" if i else None


def unused(path):
    """True for a program or picture script that no chapter shows, such as one whose passage was deleted again."""
    m = re.match(r"generated-materials/([^/]+/[^/]+)/src/(?:code/([\w.-]+)|figures/([\w-]+)\.py|data/([\w-]+)\.(?:png|jpg))$", path)
    if not m: return False
    tag = f"{{{{code {m[2]} " if m[2] else f"{{{{fig {m[3] or m[4]} "
    return not any(tag in library.read(f) for f in (library.ROOT / m[1] / "src/chapters").glob("*.md"))


def changes():
    rows = changed(); mine = [(s, p) for s, p in rows if not BUILT.match(p)]; main = main_branch(); state = folder_state()
    ahead = git("log", "--format=%h%x09%s", f"origin/{main}..HEAD", ok=True).decode("utf-8", "replace").splitlines()
    behind = {"/".join(p.split("/")[1:3]) for _, p in mine if "/src/" in p}
    return {**state, "main": main, "built": len(rows) - len(mine), "commits": [c.split("\t", 1) for c in ahead], "files":
            [{"path": p, "state": {"??": "new", "A": "new", "D": "deleted"}.get(s, "changed"), "diff": diff(s, p), "page": chapter_of(p), "unused": s == "??" and unused(p)} for s, p in mine],
            "stale": sorted(c.url.strip("/") for c in library.courses() if c.url.strip("/") in behind and source.changed_files(c)), "agent": profile()["agent_files"]}


def undo(path):
    """Put a file back as it was at the last commit. The undone version is kept in .open-school/undone/."""
    with guard:
        row = next(((s, p) for s, p in changed() if p == path), None)
        if not row: raise Refused("That file has no changes any more.")
        f = library.ROOT.parent / path
        if f.is_file(): source.write(DATA / "undone" / f"{time.strftime('%Y%m%d-%H%M%S')}-{f.name}", f.read_bytes())
        if git("ls-tree", "HEAD", "--", path, ok=True): git("checkout", "-q", "HEAD", "--", path)
        else: git("rm", "-q", "--cached", "--ignore-unmatch", "--", path); f.unlink()
        if path in profile()["agent_files"]: save_profile(agent_files=[p for p in profile()["agent_files"] if p != path])
    return changes()


def patch():
    """Everything that differs from the published version, as one file that `git apply` understands."""
    since = f"origin/{main_branch()}"
    if not git("rev-parse", "-q", "--verify", since, ok=True): since = "HEAD"
    out = git("diff", "--binary", git("merge-base", since, "HEAD").decode().strip(), "--", "generated-materials")
    for s, p in changed():                                          # git leaves new files out until they are added
        if s == "??": out += subprocess.run(["git", "-C", str(library.ROOT.parent), "diff", "--binary", "--no-index", "--", "/dev/null", p], capture_output=True).stdout
    return out


# ---------------------------------------------------------------- checks and build
def checker(*a): return [sys.executable, str(library.ROOT.parent / "policies/check.py"), "--json", *a]


def can_check():
    if sys.version_info < (3, 11): raise Refused("The checks need Python 3.11 or later. Start the viewer with a newer Python to run them here.")


def check():
    can_check()
    return Job("check", [checker()], library.ROOT.parent, limit=300)


def missing_tools():
    """What the build needs and this computer does not have."""
    out = [p for p in ("pandoc", "node") if not shutil.which(p)] + [m for m in ("numpy", "scipy", "matplotlib", "pygments", "pypdf") if not importlib.util.find_spec(m)]
    return out + (["Python 3.11"] if sys.version_info < (3, 11) else [])


def build(topic):
    course = next((c for c in library.courses() if c.url.strip("/") == topic), None)
    if not course: raise Refused("There is no such course.")
    lacking = missing_tools()
    if lacking: raise Refused(f"To rebuild a course, first install: {', '.join(lacking)}. You can also contribute without rebuilding, and say so. Someone will rebuild it for you.")
    if any(j.kind == "build" and j.state == "running" for j in Job.all.values()): raise Refused("A course is being rebuilt already.")
    return Job("build", [[sys.executable, str(library.ROOT / "_kit/build.py"), topic]], library.ROOT.parent)


def catalogue():
    """Correct the counts in the list of courses, which change with every figure or question that is added."""
    if sys.version_info < (3, 11): return
    r = subprocess.run(checker("--only", "REPO-7"), cwd=library.ROOT.parent, capture_output=True, text=True)
    try: found = json.loads(r.stdout)["findings"]
    except (ValueError, KeyError): return
    f = library.ROOT / "README.md"; text = f.read_text(encoding="utf-8")
    for x in found:
        m = re.match(r"the row for `generated-materials/(.*?)` should say: (.*)", x["message"])
        if m: text = "\n".join(re.sub(r"\d+ chapters?, [^|]*?(?= \|)", lambda _: m[2], l) if f"]({m[1]}/)" in l else l for l in text.split("\n"))
    if found: source.write(f, text)


# ---------------------------------------------------------------- commit and contribute
def slug(text): return "-".join(re.findall(r"[a-z0-9]+", text.lower())[:6])


def identity():
    """Who the commit is by. Git's own settings come first."""
    if git("config", "user.name", ok=True).strip() and git("config", "user.email", ok=True).strip(): return []
    p = profile(); g = p["github"]
    if not g: raise Refused("Git does not know who you are. Connect GitHub in your profile, or run: git config --global user.name \"Your Name\" and git config --global user.email you@example.com")
    return ["-c", f"user.name={p['name'] or g['login']}", "-c", f"user.email={g['id']}+{g['login']}@users.noreply.github.com"]


def headline(title):
    title = " ".join(str(title).split()).rstrip(".")
    if not 1 <= len(title) <= 72: raise Refused("Say what you changed in 1 to 72 characters.")
    return title


def commit(title, branch="", anyway=False):
    """Commit the changed course files, and nothing else, on a branch of their own."""
    title = headline(title)
    with guard:
        rows = changed()
        if not rows: raise Refused("There is nothing to commit.")
        who = identity(); now = folder_state()["branch"]; main = main_branch()
        if now in ("", "main", "master", main):
            subject = rows[0][1].split("/")[1]; branch = str(branch).strip() or f"{subject}/{slug(title)}"
            if not re.fullmatch(r"[a-z0-9]+([-/][a-z0-9]+)+", branch): raise Refused("A branch name is two or more small words that say what changes, such as astronomy/fix-mirror-sizes.")
            if git("rev-parse", "-q", "--verify", f"refs/heads/{branch}", ok=True): raise Refused(f"There is already a branch called {branch}. Choose another name.")
            git("switch", "-q", "-c", branch)
        catalogue(); paths = [p for _, p in changed()]
        if git("status", "--porcelain", "--", "generated-materials/README.md", ok=True): paths.append("generated-materials/README.md")
        git("add", "--", *paths)
        git(*who, "commit", "-q", *(["--no-verify"] if anyway else []), "-m", title, "--", *paths)
    return folder_state()


def home():
    """(owner/name of the repository to contribute to, owner/name of origin)."""
    url = git("config", "--get", "remote.origin.url", ok=True).decode().strip(); m = re.search(r"github\.com[:/]([\w.-]+/[\w.-]+?)(?:\.git)?/?$", url)
    if not m: return UPSTREAM, None
    info = json.loads(gh("api", f"repos/{m[1]}", "--jq", "{up: (.parent.full_name // .full_name), push: .permissions.push}")); return info["up"], m[1] if info["push"] else None


NO_PICTURES = "<!-- Drag pictures of the changed page in here (GIT-4), one on a narrow screen and one in dark mode. -->"


def description(what, known, unsure, helped, pictures=NO_PICTURES):
    """The text of a pull request, with the headings of .github/pull_request_template.md."""
    return (f"## What changes, and why\n\n{what.strip()}\n\n## Screenshots\n\n{pictures}\n\n"
            f"## How you know it is right\n\n{known.strip()}\n\n## Not checked, or unsure\n\n{unsure.strip()}\n" + ("\nAn AI agent wrote part of this text.\n" if helped else "") + "\n## Before review\n\n"
            "- [ ] I have read the whole change, can explain it and answer for it (AGENT-1)\n- [ ] New numbers come from a program, a derivation or a source I opened (FACT-1)\n"
            "- [ ] I looked at the pages on a narrow screen, in dark mode and in the PDF, or no page changed (LEARN-5)\n- [ ] `made_with` in `book.json` is still true, including any use of AI (TOPIC-1)\n")


def contribute(title, what="", known="", unsure="", helped=False):
    """Send the branch to GitHub and give the address of a filled-in pull request form. The person sends the form."""
    state = folder_state(); main = main_branch(); branch = state["branch"]
    if branch in ("", "main", "master", main): raise Refused("Commit your changes first.")
    if changed(): raise Refused("Some changes are not committed yet.")
    user = who()
    if not user: raise Refused("Connect GitHub in your profile first.")
    up, mine = home(); url = "origin"
    if not mine:                                                    # no right to push there: use a copy on the person's account
        mine = json.loads(gh("api", "-X", "POST", f"repos/{up}/forks", "--jq", "{full_name}"))["full_name"]; url = f"https://github.com/{mine}.git"
        for _ in range(15):
            if gh("api", f"repos/{mine}/branches", "--jq", "length", ok=True) not in ("", "0"): break
            time.sleep(1)                                           # GitHub makes the copy in the background
    login = ["-c", "credential.https://github.com.helper=", "-c", "credential.https://github.com.helper=!gh auth git-credential"]
    git(*login, "push", "-q", url, f"HEAD:refs/heads/{branch}")
    body = description(what, known, unsure, helped)
    return {"url": f"https://github.com/{up}/compare/{main}...{mine.split('/')[0]}:{branch}?" + urlencode({"expand": 1, "title": title, "body": body[:5500]}), "branch": branch}


def start_new():
    """Leave the finished branch and go back to the newest published version."""
    if changed(): raise Refused("Commit or undo your changes first.")
    main = main_branch(); git("fetch", "-q", "origin", main); git("switch", "-q", main); git("merge", "-q", "--ff-only", f"origin/{main}"); save_profile(agent_files=[])
    return changes()
