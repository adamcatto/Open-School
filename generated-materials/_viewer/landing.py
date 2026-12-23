"""The landing page: what Open School is, shown with real pieces of its courses."""
import re
from html.parser import HTMLParser
import pages
from library import read
from pages import CSS, OWN_LAYOUT, shell, you

REPO = "https://github.com/adamcatto/open-school"
STYLE = '<link rel="stylesheet" href="/_viewer/landing.css">'
SCRIPT = '<script src="/_viewer/landing.js"></script>'
# The pieces on show: course, chapter page, attribute that marks the piece. One that no longer exists is left out.
FIGURE = ("astronomy/telescopes", "diffraction.html", 'id="fig-aperture"')
PROGRAM = ("physics/particles-and-fields", "gravity.html", 'id="code-mercury"')
CARD = ("astronomy/telescopes", "why.html", 'data-id="why-5"')
ABOUT = {"GitHub": "To send your changes", "Agent": "To help you write"}
COVERS = 3      # how many covers fit beside the headline


class Element(HTMLParser):
    """Finds where the element with one attribute starts and ends in a page."""
    def __init__(self, page, attribute):
        super().__init__(); self.want = attribute; self.tag = self.start = self.end = None; self.depth = 0
        self.lines = [0]
        for line in page.split("\n"): self.lines.append(self.lines[-1] + len(line) + 1)
        self.feed(page)

    def here(self): line, column = self.getpos(); return self.lines[line - 1] + column

    def handle_starttag(self, tag, attrs):
        if self.start is None and self.want in self.get_starttag_text(): self.tag, self.start = tag, self.here()
        if self.start is not None and self.end is None and tag == self.tag: self.depth += 1

    def handle_endtag(self, tag):
        if self.start is None or self.end is not None or tag != self.tag: return
        self.depth -= 1
        if not self.depth: self.end = self.here() + len(f"</{tag}>")


def piece(course, file, attribute):
    """The HTML of one element of a course's page, or None if it is not there."""
    if not (course.web / file).is_file(): return None
    page = read(course.web / file); found = Element(page, attribute)
    if found.end is None: return None
    return re.sub(r'href="#', f'href="{file}#', page[found.start:found.end])


def excerpt(course, file, attribute):
    """A page with nothing but one element of a course's page, with the course's own styles and scripts."""
    body = piece(course, file, attribute)
    if body is None: return None
    page = read(course.web / file); head = re.search(r"<head>(.*?)</head>", page, re.S)[1]; scripts = page[page.rindex("</main>") + 7:page.rindex("</body>")]
    head, scripts = (re.sub(OWN_LAYOUT, "", x) for x in (head, scripts))
    return (f'<!DOCTYPE html>\n<html lang="en"><head><base href="{course.url}" target="_top">{head}{STYLE}</head>\n'
            f'<body class="v-excerpt"><main>{body}</main>{scripts}{SCRIPT}</body></html>\n')


def shown(courses, place):
    """(course, chapter, address of the excerpt) for one of the pieces above, or None."""
    path, file, attribute = place
    course = next((c for c in courses if c.built and f"{c.subject}/{c.topic}" == path), None)
    if not course or piece(course, file, attribute) is None: return None
    chapter = next((c for _, chapters in course.parts for c in chapters if c.file == file), None)
    return (course, chapter, f"/_viewer/piece/{path}/{file}") if chapter else None


def excerpt_at(path, courses):
    """The excerpt for an address made by shown(), or None."""
    for place in (FIGURE, PROGRAM, CARD):
        found = shown(courses, place)
        if found and found[2] == path: return excerpt(found[0], *place[1:])


def example(courses, place, heading, text, label, name):
    found = shown(courses, place)
    if not found: return ""
    course, chapter, address = found
    return (f'<section class="l-{name}"><div><h2>{heading}</h2><p>{text}</p>'
            f'<p class="l-from">From <a href="{course.url}{chapter.file}">{chapter.title}</a> in {course.title}</p></div>'
            f'<iframe src="{address}" title="{label}" loading="lazy"></iframe></section>')


def route(course):
    """One course as a line of its parts, each as wide as its number of chapters."""
    parts = [(t, [c for c in chapters if c.number]) for t, chapters in course.parts]
    rows = "".join(f'<li style="flex-grow:{len(chapters)}"><a href="{course.url}{chapters[0].file}"><b>{title}</b><span>{chapters[0].title}</span></a></li>'
                   for title, chapters in parts if chapters)
    return f'<h3><a href="{course.url}">{course.title}</a></h3><ol>{rows}</ol>' if rows else ""


def connect():
    """Buttons that lead to each part of the profile, with what is connected already."""
    label = {"GitHub": "Connect GitHub", "Agent": "Connect an agent", "Folder": "Choose a folder"}
    return "".join(f'<a href="{to}"><b>{name if done else label[name]}</b><span>{state if done else ABOUT[name]}</span></a>' for to, name, state, done in you()[1])


def landing(courses):
    built = [c for c in courses if c.built]
    covers = "".join(f'<li><a href="{c.url}">' + (f'<img src="{c.url}cover.jpg" alt="">' if (c.web / "cover.jpg").is_file() else "")
                     + f'<span><b>{c.title}</b>{c.subtitle}</span></a></li>' for c in built[:COVERS])
    figure = example(courses, FIGURE, "Interactive figures", "Change the settings and see the result. In this one you draw the mirror of a telescope and see the image of a star that it makes.", "A live figure to try", "figure")
    program = example(courses, PROGRAM, "Programs you can run", "Short Python programs, each with the output it printed.", "A short program with its output", "program")
    card = example(courses, CARD, "Recall cards", "Questions on what you just read. They come back for review after longer and longer gaps.", "A recall card to try", "card")
    routes = "".join(route(c) for c in built)
    setup = edit = ""
    if pages.EDITING:
        setup = '<a href="/profile/">Set up editing</a>'
        edit = ('<p>You can edit a course where you read it. Open a chapter and press Edit. Your changes are saved as files in your own folder, where git tracks them, until you send them.</p>\n'
                f'<div class="l-connect">{connect()}</div>\n')
    if pages.SITE: edit = '<p>You can edit a course where you read it, also on a phone. Open a chapter and press Edit. Your changes stay in your browser until you send them with your GitHub account.</p>\n'
    return shell("Open School", f'''{STYLE}
<section class="l-hero"><div><h1>Open courses that anyone can contribute to</h1>
<p>Open School is a free, crowdsourced curriculum. Each course covers one topic from the basics up, with interactive figures, short programs and practice questions.</p>
<p class="l-go"><a href="/courses/">See all courses</a>{setup}</p></div><ul>{covers}</ul></section>
{figure}<div class="l-pair">{program}{card}</div>
{f'<section class="l-routes"><h2>What each course covers</h2>{routes}</section>' if routes else ""}
<section class="l-open"><h2>Contribute</h2><p>Report or fix a mistake, add a figure or a problem, review a topic you know, or write a new course. Text and figures are licensed under CC BY 4.0: you can use, change and share them if you give credit.</p>
{edit}<p><a href="{REPO}/blob/main/CONTRIBUTING.md">How to contribute</a><a href="{REPO}/issues">Report a mistake</a><a href="{REPO}">Source on GitHub</a></p></section>''', courses).replace('class="v-library"', 'class="l-page"').replace("</body>", SCRIPT + "</body>")
