"""GitHub for the public site: sign-in, and a pull request from the contributor's own account.

GitHub's key for a person is kept in that person's browser, in a cookie that scripts cannot read, and is used here
only while a request of theirs is answered. Nothing is stored on the server.
"""
import base64, binascii, hashlib, json, os, re, secrets, time, urllib.error, urllib.request
from urllib.parse import urlencode
import drafts, source, work
from source import Refused

WEB, API = "https://github.com", "https://api.github.com"
ID, SECRET = (os.environ.get(f"GITHUB_CLIENT_{x}", "").strip() for x in ("ID", "SECRET"))      # from registering the site with GitHub
HOME = os.environ.get("OPEN_SCHOOL_REPO") or os.environ.get("RENDER_GIT_REPO_SLUG") or work.UPSTREAM   # the repository to contribute to
SCOPE, GISTS = "public_repo", "gist"     # to open pull requests, and to keep unsent changes on the person's account (follow.py)
SHOTS = 6                       # screenshots in one pull request


class SignedOut(Refused):
    """GitHub does not accept the key any more."""


def published():
    """The commit that this server shows. Contributions start from it."""
    return os.environ.get("RENDER_GIT_COMMIT") or source.git("rev-parse", "HEAD").decode().strip()


# ---------------------------------------------------------------- asking GitHub
def ask(method, url, data=None, token=None, basic=None):
    """GitHub's answer. Raises urllib's HTTPError if it is not a success."""
    head = {"Accept": "application/json", "User-Agent": "open-school-viewer", "Content-Type": "application/json"}
    if token: head["Authorization"] = f"Bearer {token}"
    if basic: head["Authorization"] = "Basic " + base64.b64encode(basic.encode()).decode()
    r = urllib.request.Request(url, None if data is None else json.dumps(data).encode(), head, method=method)
    with urllib.request.urlopen(r, timeout=30) as a: text = a.read()
    return json.loads(text) if text else {}


def explain(e):
    """A refusal in words for an error from GitHub."""
    if not isinstance(e, urllib.error.HTTPError): return Refused("GitHub could not be reached. Your changes are still in this browser. Try again in a minute.")
    if e.code == 401: return SignedOut("GitHub has ended your sign-in. Sign in again.")
    try: a = json.loads(e.read()); said = "; ".join([str(a.get("message", "")), *(str(x.get("message") or x.get("code") or "") for x in a.get("errors", []) if isinstance(x, dict))]).strip("; ")
    except (OSError, ValueError, AttributeError): said = f"error {e.code}"
    return Refused(f"GitHub said: {said}. Your changes are still in this browser.")


# ---------------------------------------------------------------- sign-in
def begin(back):
    """(GitHub's address to send the reader to, state, verifier). The last two wait in the reader's browser."""
    state, verifier = secrets.token_urlsafe(24), secrets.token_urlsafe(48)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    return f"{WEB}/login/oauth/authorize?" + urlencode({"client_id": ID, "redirect_uri": back, "scope": f"{SCOPE} {GISTS}", "state": state, "code_challenge": challenge, "code_challenge_method": "S256"}), state, verifier


def finish(code, verifier, back):
    """The signed-in person: {token, login, name, gists: whether changes can be kept on their account}."""
    try:
        a = ask("POST", f"{WEB}/login/oauth/access_token", {"client_id": ID, "client_secret": SECRET, "code": code, "redirect_uri": back, "code_verifier": verifier})
        if not a.get("access_token"): raise Refused("GitHub did not confirm the sign-in.")
        given = re.split(r"[ ,]+", a.get("scope", ""))
        if SCOPE not in given: raise Refused("GitHub did not give the permission to send changes.")
        u = ask("GET", f"{API}/user", token=a["access_token"])
    except (OSError, ValueError) as e: raise explain(e)
    return {"token": a["access_token"], "login": u["login"], "name": u.get("name") or u["login"], "gists": GISTS in given}


def forget(token):
    """Make the key useless, so that signing out holds everywhere."""
    try: ask("DELETE", f"{API}/applications/{ID}/token", {"access_token": token}, basic=f"{ID}:{SECRET}")
    except (OSError, ValueError): pass


# ---------------------------------------------------------------- a pull request
class Repo:
    """One repository, used with one person's key."""
    def __init__(self, name, token): self.name, self.token = name, token
    def __call__(self, method, path, data=None): return ask(method, f"{API}/repos/{self.name}{path}", data, self.token)

    def find(self, path):
        """The same as GET, or None if it is not there."""
        try: return self("GET", path)
        except urllib.error.HTTPError as e:
            if e.code in (404, 409): return None                    # 409: a copy that is still empty
            raise

    def tree(self, files, base=None):
        """The id of a folder tree with these files: {path: text or bytes}."""
        rows = [{"path": p, "mode": "100644", "type": "blob", **({"content": x} if isinstance(x, str) else
                 {"sha": self("POST", "/git/blobs", {"content": base64.b64encode(x).decode(), "encoding": "base64"})["sha"]})} for p, x in files.items()]
        return self("POST", "/git/trees", {"tree": rows, **({"base_tree": base} if base else {})})["sha"]

    def commit(self, message, tree, parents, who): return self("POST", "/git/commits", {"message": message, "tree": tree, "parents": parents, "author": who})["sha"]


def workplace(home, info, user):
    """The repository to put the branch in: the original if the person may write there, else a copy on their account."""
    if info["permissions"]["push"]: return home
    mine = Repo(home("POST", "/forks", {})["full_name"], home.token)
    for _ in range(20):
        if mine.find(f"/git/ref/heads/{info['default_branch']}"): return mine
        time.sleep(1)                                               # GitHub makes the copy in the background
    raise Refused(f"GitHub is still making your copy, {mine.name}. Press Contribute again in a minute.")


def show(repo, subject, name, shots, who):
    """Put screenshots on a branch of their own, which is never merged (GIT-5), and give the Markdown that shows them."""
    if not shots: return "None. They are optional for edits to existing text made without AI (GIT-4)."
    branch = f"{subject}/screenshots"; ref = repo.find(f"/git/ref/heads/{branch}"); old = ref and ref["object"]["sha"]
    files = {f"{name}/{i}.{kind}": data for i, (kind, data) in enumerate(shots, 1)}
    sha = repo.commit(f"Screenshots for {name}", repo.tree(files, old and repo("GET", f"/git/commits/{old}")["tree"]["sha"]), [old] if old else [], who)
    if old: repo("PATCH", f"/git/refs/heads/{branch}", {"sha": sha})
    else: repo("POST", "/git/refs", {"ref": f"refs/heads/{branch}", "sha": sha})
    return "\n".join(f"![The changed page, picture {i} of {len(files)}](https://raw.githubusercontent.com/{repo.name}/{sha}/{p})" for i, p in enumerate(files, 1))


def picture(p):
    """(png or jpg, bytes) of a picture that came from a browser."""
    try: data = base64.b64decode(p["data"], validate=True)
    except (binascii.Error, ValueError, KeyError, TypeError): raise Refused("A picture did not arrive in one piece.")
    kind = next((k for k, sign in source.SIGNS.items() if data.startswith(sign)), None)
    if not kind: raise Refused("The picture must be a PNG or JPEG file.")
    return {"jpeg": "jpg"}.get(kind, kind), data


def contribute(q, token):
    """Send a draft as a pull request, or add it to one that this person sent before and that is still open."""
    c = drafts.course(q); title = work.headline(q.get("title", "")); what, known, unsure = (str(q.get(k, ""))[:6000] for k in ("what", "known", "unsure"))
    if not what.strip(): raise Refused("Say what changes, and why.")
    files = drafts.ready(c, q.get("draft") or {}); sent = q.get("pictures") or {}; here = f"generated-materials/{c.subject}/{c.topic}/src/"
    for path, text in files.items():
        if text is not None: continue
        kind, files[path] = picture(sent.get(path.removeprefix(here)))
        if not path.endswith("." + kind): raise Refused("A picture did not arrive in one piece.")
    shots = [picture(p) for p in (q.get("shots") or [])[:SHOTS]]
    try:
        user = ask("GET", f"{API}/user", token=token); home = Repo(HOME, token); info = home("GET", ""); home.name = info["full_name"]
        # the address GitHub gives to people who keep theirs private
        who = {"name": user.get("name") or user["login"], "email": f"{user['id']}+{user['login']}@users.noreply.github.com"}
        start = home("GET", f"/git/commits/{published()}"); mine = workplace(home, info, user); base = start["tree"]["sha"]
        try: tree = mine.tree(files, base)
        except urllib.error.HTTPError as e:                         # an old copy may not know the newest commit yet
            if mine is home or e.code not in (404, 422): raise
            mine("POST", "/merge-upstream", {"branch": info["default_branch"]}); tree = mine.tree(files, base)
        branch = f"{c.subject}/{work.slug(title) or c.topic}"; owner = mine.name.split("/")[0]; again = q.get("number")
        pull = home.find(f"/pulls/{int(again)}") if again else None
        if pull and pull["state"] == "open" and (pull["head"].get("repo") or {}).get("full_name") == mine.name:
            # the branch gets exactly this draft, also if the course was published anew in between
            ref, head = pull["head"]["ref"], pull["head"]["sha"]; behind = mine("GET", f"/compare/{start['sha']}...{head}")["behind_by"]
            mine("PATCH", f"/git/refs/heads/{ref}", {"sha": mine.commit(title, tree, [head, start["sha"]] if behind else [head], who)})
            if shots: home("PATCH", f"/pulls/{pull['number']}", {"body": f"{pull['body'] or ''}\n\n## Screenshots of the newest version\n\n{show(mine, c.subject, ref.split('/')[-1], shots, who)}\n"})
            return {"url": pull["html_url"], "number": pull["number"], "title": pull["title"], "added": True}
        for n in range(1, 10):
            name = branch if n == 1 else f"{branch}-{n}"; ref = mine.find(f"/git/ref/heads/{name}")
            if not ref: mine("POST", "/git/refs", {"ref": f"refs/heads/{name}", "sha": mine.commit(title, tree, [start["sha"]], who)}); break
            if mine("GET", f"/git/commits/{ref['object']['sha']}")["tree"]["sha"] == tree:   # sent before, but the answer got lost
                old = home("GET", "/pulls?" + urlencode({"state": "open", "head": f"{owner}:{name}"}))
                if old: return {"url": old[0]["html_url"], "number": old[0]["number"], "title": old[0]["title"]}
                break
        else: raise Refused("You have many branches with this title already. Choose another title.")
        unsure = (unsure.strip() + "\n\nMade on the website, without rebuilding the course. The pages, the PDF and the flashcards still have to be built from this text.").strip()
        pull = home("POST", "/pulls", {"title": title, "head": f"{owner}:{name}", "base": info["default_branch"], "body": work.description(what, known, unsure, bool(q.get("helped")), show(mine, c.subject, name.split("/")[-1], shots, who))})
        return {"url": pull["html_url"], "number": pull["number"], "title": pull["title"]}
    except (OSError, ValueError) as e: raise explain(e)
