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

- **Edit where you read**: see below.

Reading progress and recall cards are kept by your browser for this address, so they are separate from those of a page opened as a file, or on another port.

## Edit a course

Open a chapter and press **Edit**. Click a passage to change, move or delete it, or to add something below it: text, a heading, a list, a table, a formula, a box, a picture, a program, recall questions or a problem. The page shows the result while you type. **Save** writes it to the course's `src/`, so `git diff` shows it like any other change. **Before**, **Changes** and **After**, at the foot of the page, show what you changed in the page itself.

The preview comes from the browser. The finished page, the PDF and the flashcards change when the course is rebuilt. Drawings and live figures are programs, so only their captions can be changed here.

**Your changes**, in the profile menu, lists every changed file. There you can undo, check the rules, rebuild, commit, and send your branch to GitHub. You send the pull request yourself, on GitHub.

**Profile** has four parts. All of them are optional.

| Part | What it does | What it needs |
|---|---|---|
| Name | credit for your pictures, and the author of a commit if git has no name for you | |
| GitHub | sends your branch, to a copy on your account if you may not push here | GitHub's program [`gh`](https://cli.github.com), which does the sign-in and keeps the login |
| Agent | writes or changes a passage when you ask it to in the editor | Claude Code, Codex or Gemini CLI, installed and signed in |
| Folder | the copy of Open School to read from and save to, at first the one you started the viewer from | git |

The profile is the file `.open-school/profile.json` at the top of the copy you started the viewer from. Git ignores that folder. It holds no password or token. Files that you undo are kept in `.open-school/undone/`.

### Who can do what

Without `--public`, the server listens on your computer only. It refuses requests from other websites and changes that do not come from its own pages. Another person or program that can use your computer can still reach it. Programs that you run in the editor have the same rights as you, so read a program before you run it.

An agent is started so that it can read the folder but is not allowed to change files. Its answer goes into the editor and is saved only when you press Save. It uses your own account with that agent.

## Put it online

```bash
python3 generated-materials/_viewer --public
```

This serves the built courses to anyone who can reach the computer, for reading only. It listens on all network addresses, on the port in the variable `PORT` (which web hosts set), or in `--port`, or else 8765. It opens no browser and never tries another port.

A public server has no editor, profile, changes page or agents. It answers only requests to read a page (GET and HEAD) and has no route to `api.py`, so a visitor cannot write a file, run a program or see the sources, the profile or git. Progress and recall cards stay in each visitor's browser. Never put the viewer online without `--public`.

On [Render](https://render.com/docs/web-services), make a web service from this repository with the language Python 3 and:

| Field | Value |
|---|---|
| Branch | `main` |
| Build Command | `echo "nothing to build"` |
| Start Command | `python3 generated-materials/_viewer --public` |

Render then publishes each change to `main` by itself. To deploy at any other time, use either of these:

- **Shell**: `python3 generated-materials/_viewer/deploy.py`. It uses the deploy hook in the variable `RENDER_DEPLOY_HOOK_URL` if there is one, and otherwise starts the action below through GitHub's program `gh`.
- **GitHub**: the action [Deploy to Render](https://github.com/adamcatto/open-school/actions/workflows/deploy.yml), with **Run workflow**. It starts only by hand, so that a merge is not deployed twice.

Both deploy the newest `main`. The action needs the hook once: copy it from the service's **Settings**, **Deploy Hook** on Render, and save it in the repository's [Actions secrets](https://github.com/adamcatto/open-school/settings/secrets/actions/new) as `RENDER_DEPLOY_HOOK_URL`. Anyone who has the hook can start a deploy, so do not put it in a file or a message. **Regenerate hook** on Render makes the old one useless.

## Who changes what

Content, formatting and layout are in different folders, so that people and agents can work on them at the same time.

| To change | Edit | Then rebuild |
|---|---|---|
| What a course says | `<subject>/<topic>/src/` | that topic |
| How text, figures, formulas and cards look | `_kit/` | every topic |
| Bar, menus, columns, cover, landing page, courses page, launch command | `_viewer/` | nothing |

The viewer writes to a course only when you press Save, Undo, Rebuild or Commit, and never to `web/` except by running the build. `build.lock.json` does not cover it, so a change here cannot make a course out of date.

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
| `src/chapters/*.md` | each block becomes one element of `<article>`, in the same order. `test_viewer.py` checks it for every chapter |
| `build.lock.json` | the hashes of the sources that the pages were built from, to find what changed since |
| `_kit/` | the icon, the Archivo font, the formula writer and its shorthands, and the markup, which `kitmark.js` imitates for previews |

## Files

| File | Job |
|---|---|
| `__main__.py` | the command and the server |
| `library.py` | finds and reads courses |
| `pages.py` | HTML of the bar, menu and courses page |
| `landing.py`, `landing.css`, `landing.js` | the landing page |
| `source.py` | takes a chapter's Markdown apart, changes it, and refuses what would stop the build |
| `work.py` | profile, folder, git, GitHub, and programs that run for a while |
| `agents.py` | the agents that can be connected, and what they are asked |
| `api.py` | what a page may ask the server to do, and who may ask |
| `edit.js`, `kitmark.js` | the editor, and previews of the course's Markdown |
| `setup.js`, `edit.css` | the pages Profile and Your changes, and the looks of editing |
| `deploy.py` | asks Render to deploy, from a shell or the GitHub action |
| `viewer.css`, `viewer.js` | layout and behaviour |
| `test_viewer.py` | tests: `python3 generated-materials/_viewer/test_viewer.py` |
