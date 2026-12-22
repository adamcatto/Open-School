# The viewer

Shows every course in one web app, on your own computer:

```bash
python3 generated-materials/_viewer
```

It opens your browser at `http://localhost:8765/`. Stop it with Ctrl+C. It needs Python 3.9 or later and nothing else: no build, no packages, no internet. If 8765 is taken by something else, it tries the next ports, up to 20, and prints the address it got. If this viewer is already running, it opens that copy instead of starting another. Add `--port 9000` to use that port only, or `--no-open` to leave the browser alone.

- **Side menu**: parts, chapters and sections, with the one you are reading marked. The button with three bars opens it over the page. Until then the course has the full width.
- **Landing page** with live pieces of the courses, at `/`.
- **Course switcher** in the top bar, and a page with all courses, at `/courses/`.
- **No list to maintain**: a new course appears as soon as its folder exists, and a rebuilt page on the next reload.

Reading progress and recall cards are kept by your browser for this address, so they are separate from those of a page opened as a file, or on another port.

## Who changes what

Content, formatting and layout are in different folders, so that people and agents can work on them at the same time.

| To change | Edit | Then rebuild |
|---|---|---|
| What a course says | `<subject>/<topic>/src/` | that topic |
| How text, figures, formulas and cards look | `_kit/` | every topic |
| Bar, menus, columns, cover, landing page, courses page, launch command | `_viewer/` | nothing |

The viewer only reads courses. It never writes to them, and `build.lock.json` does not cover it, so a change here cannot make a course out of date.

A course's `web/index.html` can also be opened as a file, without the viewer. That plain layout is in `_kit/page.css` and `_kit/page.js`. The viewer leaves both out, so a change to one layout never affects the other.

## What the viewer expects from a course

This is the whole contract. Change either side of it only together with the other.

| From | It uses |
|---|---|
| `src/book.json` | `title`, `subtitle` |
| `web/index.html` | the parts and chapters in `<div class="contents">` |
| `web/<chapter>.html` | `<head>`, `<main>` and the scripts after it, and each `<h2 id="...">` as a section |
| `web/cover.jpg`, `<topic>.pdf`, `web/review.html` | if they exist |
| `web/book.js` | it gives links with `data-ch` the class `done` when the chapter was read |
| `web/style.css` | the looks of the text. It sets no columns and no positions |
| the pieces named at the top of `landing.py` | one figure, program and recall card for the landing page. A piece that is gone is left out |
| names in `<main>` | `ch`, `lede`, `secs`, `article`, `wide`, `sn`, `box`, `pn`, `nx`, and on the cover `hero`, `intro`, `contents`, `go`: `viewer.css` places these |
| `_kit/` | the icon and the Archivo font |

## Files

| File | Job |
|---|---|
| `__main__.py` | the command and the server |
| `library.py` | finds and reads courses |
| `pages.py` | HTML of the bar, menu and courses page |
| `landing.py`, `landing.css`, `landing.js` | the landing page |
| `viewer.css`, `viewer.js` | layout and behaviour |
| `test_viewer.py` | tests: `python3 generated-materials/_viewer/test_viewer.py` |
