"""Before a course is built again, keep the results of programs and figures that did not change: python3 .github/keep_results.py <subject>/<topic>

Some programs simulate chance, and give slightly different numbers on another computer. If only the text of a course
changed, running them again would change numbers and figures that someone has already reviewed. So this fills the build's cache
(src/.cache, see job() in _kit/build.py) from the pages as they are. If a program, its data or the kit changed, it does
nothing, and the build runs everything.
"""
import hashlib, html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "generated-materials"


def changed(topic, lock):
    """Sources that were changed or removed since the last build, and new ones that could affect others."""
    now = {f.relative_to(ROOT).as_posix(): f for r in (ROOT / "_kit", topic / "src") for f in r.rglob("*") if f.is_file() and f.name != "README.md" and not {"__pycache__", ".cache"} & set(f.parts)}
    old = lock["web"]["inputs"]; src = topic.relative_to(ROOT).as_posix() + "/src/"
    alone = lambda n: n.startswith((src + "figures/", src + "data/", src + "code/")) and n not in old       # nothing that is there already can use a new file
    return sorted(n for n in now.keys() | old.keys() if not alone(n) and (n not in now or hashlib.sha256(now[n].read_bytes()).hexdigest()[:16] != old.get(n)))


def keep(topic):
    """Number of results kept."""
    lock = json.loads((topic / "build.lock.json").read_text(encoding="utf-8")); src = topic / "src"
    if any("/src/chapters/" not in n for n in changed(topic, lock)): return 0
    printed = {}
    for page in (topic / "web").glob("*.html"):
        for name, rest in re.findall(r'<div class="code" id="code-[\w-]+">.*?<span class="fn">([\w.-]+)</span>(.*?</code></pre>(?:<div class="out"><span>Output</span><pre>.*?</pre>)?)', page.read_text(encoding="utf-8"), re.S):
            out = re.search(r'<div class="out"><span>Output</span><pre>(.*?)</pre>', rest, re.S); printed[name] = html.unescape(out[1]) if out else ""
    n = 0; old = lock["web"]["inputs"]; (src / ".cache").mkdir(exist_ok=True)
    for kind, folder, more in (("code", "code", b""), ("figs", "figures", (ROOT / "_kit/plots.py").read_bytes())):
        for f in sorted((src / folder).glob("*.py")):
            if f.relative_to(ROOT).as_posix() not in old or (kind == "code" and f.name not in printed): continue
            key = hashlib.sha1(f.read_bytes() + more).hexdigest()
            (src / ".cache" / f"{kind}-{f.stem}").write_text(key + "\n" + printed.get(f.name, "") * (kind == "code"), encoding="utf-8"); n += 1
    return n


if __name__ == "__main__": print(f"{sys.argv[1]}: {keep(ROOT / sys.argv[1])} results kept")
