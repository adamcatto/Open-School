"""Turn a course into web pages: a bar and a menu around whatever the course's own page contains."""
import html, re
from itertools import groupby
from library import read, subject_name

CSS = '<link rel="stylesheet" href="/_viewer/viewer.css">'
# page.css and page.js lay out a course that is opened as files. The viewer does that itself.
OWN_LAYOUT = r'<link rel="stylesheet" href="page\.css">|<script src="page\.js"></script>'
JS = '<script src="/_viewer/viewer.js"></script>'


def bar(courses, current=None, menu=False):
    """The top bar."""
    rows = ""
    for subject, group in groupby((c for c in courses if c.built), key=lambda c: c.subject):
        links = "".join(f'<li><a href="{c.url}"{" aria-current=true" if current and c.url == current.url else ""}>'
                        f'<b>{c.title}</b><span>{c.subtitle}</span></a></li>' for c in group)
        rows += f"<h2>{subject_name(subject)}</h2><ul>{links}</ul>"
    button = '<button class="v-menu" type="button" aria-expanded="false" aria-controls="v-side">Contents</button>' if menu else ""
    return (f'<header class="v-bar">{button}<a class="v-brand" href="/">Open School</a>'
            f'<details class="v-courses"><summary>{current.title if current else "Courses"}</summary>'
            f'<nav aria-label="Courses">{rows}<a class="v-all" href="/courses/">All courses</a></nav></details>'
            f'<span class="v-progress"></span></header>')


def menu(course, file):
    """The side menu: parts, chapters and sections, open at the page being read."""
    here = lambda f: ' aria-current="page"' if f == file else ""
    out = f'<a class="v-row"{here("index.html")} href="index.html">Overview</a>'
    for title, chapters in course.parts:
        rows = ""
        for c in chapters:
            now = c.file == file; subs = c.sections; toggle = lst = ""
            if subs:
                toggle = (f'<button type="button" class="v-toggle" aria-expanded="{"true" if now else "false"}" '
                          f'aria-controls="v-{c.id}" aria-label="Sections of {html.escape(re.sub("<[^>]+>", "", c.title), quote=True)}"></button>')
                items = "".join(f'<li><a href="{"" if now else c.file}#{a}">{t}</a></li>' for a, t in subs)
                lst = f'<ul id="v-{c.id}"{"" if now else " hidden"}>{items}</ul>'
            number = f"<i>{c.number}</i>" if c.number else ""
            rows += f'<li>{toggle}<a class="v-row"{here(c.file)} href="{c.file}" data-ch="{c.id}"><span>{number}<span>{c.title}</span></span></a>{lst}</li>'
        opened = " open" if any(c.file == file for c in chapters) else ""
        out += f"<details{opened}><summary>{title}</summary><ul>{rows}</ul></details>"
    if (course.web / "review.html").is_file(): out += f'<a class="v-row"{here("review.html")} href="review.html">Review cards</a>'
    return f'<nav class="v-side" id="v-side" aria-label="Contents">{out}</nav>'


def frame(course, file, courses):
    """The course's page with its own head, text and scripts, inside the viewer's layout."""
    page = read(course.web / file)
    m = re.search(r"<head>(.*?)</head>.*?(<main\b.*</main>)(.*)</body>", page, re.S)
    if not m: return page
    head, main, scripts = (re.sub(OWN_LAYOUT, "", x) for x in m.groups())
    return (f'<!DOCTYPE html>\n<html lang="en"><head>{head}{CSS}</head>\n<body class="v">{bar(courses, course, True)}\n'
            f'<div class="v-shell">{menu(course, file)}\n<div class="v-page">{main}</div></div>{scripts}{JS}</body></html>\n')


def shell(title, body, courses):
    return (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>{title}</title>'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="/_viewer/favicon.svg">{CSS}</head>\n'
            f'<body class="v">{bar(courses)}\n<main class="v-library">{body}</main>{JS}</body></html>\n')


def library(courses):
    """The front page: every course on this computer."""
    out = "<h1>Courses</h1>"
    for subject, group in groupby(courses, key=lambda c: c.subject):
        cards = ""
        for c in group:
            if not c.built:
                cards += (f'<li class="v-unbuilt"><h3>{c.title}</h3><p>{c.subtitle}</p><p>Not built yet. Run '
                          f"<code>python generated-materials/_kit/build.py {c.subject}/{c.topic}</code></p></li>")
                continue
            n = sum(bool(x.number) for _, chapters in c.parts for x in chapters)
            cover = f'<img src="{c.url}cover.jpg" alt="">' if (c.web / "cover.jpg").is_file() else ""
            pdf = f' · <a href="{c.url}{c.pdf.name}">PDF</a>' if c.pdf.is_file() else ""
            cards += f'<li><a class="v-card" href="{c.url}">{cover}<h3>{c.title}</h3><p>{c.subtitle}</p></a><p class="v-meta">{n} chapters{pdf}</p></li>'
        out += f'<section><h2>{subject_name(subject)}</h2><ul class="v-grid">{cards}</ul></section>'
    if not courses: out += "<p>No courses found. Each one is a folder generated-materials/&lt;subject&gt;/&lt;topic&gt;/.</p>"
    return shell("Open School", out, courses)


def missing(path, courses):
    return shell("Not found, Open School", f'<h1>Not found</h1><p>There is no page at <code>{html.escape(path)}</code>. <a href="/courses/">See all courses</a>.</p>', courses)
