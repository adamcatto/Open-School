# The viewer

Shows every course in one web app, on your own computer:

```bash
python3 generated-materials/_viewer
```

It opens your browser at `http://localhost:8765/`. Stop it with Ctrl+C. It needs Python 3.9 or later and nothing else: no build, no packages, no internet. If 8765 is taken by something else, it tries the next ports, up to 20, and prints the address it got. If this viewer is already running, it opens that copy instead of starting another. Add `--port 9000` to use that port only, or `--no-open` to leave the browser alone.

- **Side menu**: parts, chapters and sections, with the one you are reading marked. On a phone it is behind "Contents".
- **Course switcher** in the top bar, and a front page with all courses.
- **No list to maintain**: a new course appears as soon as its folder exists, and a rebuilt page on the next reload.

Reading progress and recall cards are kept by your browser for this address, so they are separate from those of a page opened as a file, or on another port.

## Who changes what

Content, formatting and layout are in different folders, so that people and agents can work on them at the same time.

| To change | Edit | Then rebuild |
|---|---|---|
| What a course says | `<subject>/<topic>/src/` | that topic |
| How text, figures, formulas and cards look | `_kit/` | every topic |
| Bar, menu, course switcher, front page, launch command | `_viewer/` | nothing |

The viewer only reads courses. It never writes to them, and `build.lock.json` does not cover it, so a change here cannot make a course out of date.

`_kit/` still draws a simple bar and contents list of its own, for reading a course's `web/index.html` as a file without the viewer. The viewer leaves those out.

## What the viewer expects from a course

This is the whole contract. Change either side of it only together with the other.

| From | It uses |
|---|---|
| `src/book.json` | `title`, `subtitle` |
| `web/index.html` | the parts and chapters in `<div class="contents">` |
| `web/<chapter>.html` | `<head>`, `<main>` and the scripts after it, and each `<h2 id="...">` as a section |
| `web/cover.jpg`, `<topic>.pdf`, `web/review.html` | if they exist |
| `web/book.js` | it opens the menu and shows progress through `#menu`, `#toc` and `.pg`, and marks links with `data-ch` as read |
| `_kit/` | the icon and the Archivo font; the page grid in `style.css`, which `viewer.css` adjusts at the end for the narrower column |

## Files

| File | Job |
|---|---|
| `__main__.py` | the command and the server |
| `library.py` | finds and reads courses |
| `pages.py` | HTML of the bar, menu and front page |
| `viewer.css`, `viewer.js` | layout and behaviour |
| `test_viewer.py` | tests: `python3 generated-materials/_viewer/test_viewer.py` |
