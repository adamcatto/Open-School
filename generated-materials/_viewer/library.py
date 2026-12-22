"""Read the built courses. This is the only file that knows how a course is laid out on disk.

Nothing here writes, and nothing is cached for longer than the file it came from stays unchanged,
so a course that is rebuilt while the viewer runs shows up on the next page load.
"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_memo = {}


def read(path):
    """The text of a file, read again only when the file changes."""
    s = path.stat(); key = (s.st_mtime_ns, s.st_size)
    if _memo.get(path, (None,))[0] != key: _memo[path] = (key, path.read_text(encoding="utf-8"))
    return _memo[path][1]


def plain(fragment):
    """Drop links and notes from a heading, so that it can sit inside a link. Keep formulas."""
    fragment = re.sub(r'<span class="s[rn]">.*?</span>', "", fragment, flags=re.S)
    return re.sub(r"</?a\b[^>]*>", "", fragment).strip()


class Chapter:
    def __init__(self, web, file, id, number, title):
        self.web, self.file, self.id, self.number, self.title = web, file, id, number, title

    @property
    def sections(self):
        """[(anchor, title)] from the headings of the built page."""
        try: page = read(self.web / self.file)
        except OSError: return []
        return [(a, plain(t)) for a, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', page, re.S)]


class Course:
    def __init__(self, folder):
        self.folder, self.web = folder, folder / "web"
        self.subject, self.topic = folder.parent.name, folder.name
        self.url = f"/{self.subject}/{self.topic}/"
        self.about = json.loads(read(folder / "src/book.json"))
        self.title = html.escape(self.about["title"])
        self.subtitle = html.escape(self.about.get("subtitle", ""))
        self.built = (self.web / "index.html").is_file()
        self.pdf = folder / f"{self.topic}.pdf"

    @property
    def parts(self):
        """[(part title, [Chapter])] from the contents list on the course's cover page."""
        page = read(self.web / "index.html"); start = page.find('<div class="contents">'); out = []
        for title, body in re.findall(r"<section><h2>(.*?)</h2><ol>(.*?)</ol></section>", page[max(start, 0):], re.S):
            rows = re.findall(r'<a href="([^"]+)" data-ch="([^"]+)"><i>(.*?)</i><b>(.*?)</b>', body, re.S)
            out.append((plain(title), [Chapter(self.web, f, i, n, plain(t)) for f, i, n, t in rows]))
        return out


def courses():
    """Every course on disk, by subject and then title. A course that cannot be read is left out with a message."""
    found = []
    for f in sorted(ROOT.glob("*/*/src/book.json")):
        folder = f.parent.parent
        if folder.parent.name.startswith(("_", ".")): continue
        try: found.append(Course(folder))
        except (OSError, ValueError, KeyError) as e: print(f"skipped {folder.relative_to(ROOT)}: {e!r}")
    return sorted(found, key=lambda c: (c.subject, c.title.lower()))


def subject_name(slug): return slug.replace("-", " ").capitalize()
