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

This serves the built courses to anyone who can reach the computer. Readers can also edit and contribute there once the site is [registered with GitHub](#let-readers-contribute). Until then it is for reading only. It listens on all network addresses, on the port in the variable `PORT` (which web hosts set), or in `--port`, or else 8765. It opens no browser and never tries another port.

A public server has no profile and no agents, and no route to `api.py`, so a visitor cannot write a file, run a program or see the profile or git. If it is not registered with GitHub, it also has no editor and answers only requests to read a page (GET and HEAD). Progress and recall cards stay in each visitor's browser. Never put the viewer online without `--public`.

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

### Let readers contribute

With two more settings, readers can press **Edit** on the site itself, also on a phone, and send their changes as a pull request from their own GitHub account.

1. Open <https://github.com/settings/applications/new> and register an OAuth app. If the repository belongs to an organization, do it in that organization's settings. Homepage URL: the site's address. Authorization callback URL: the same address followed by `/_viewer/signed-in`. Leave Device Flow off.
2. Copy the **Client ID**. Press **Generate a new client secret** and copy that too. GitHub shows it only once.
3. On the web host, set the variables `GITHUB_CLIENT_ID` and `GITHUB_CLIENT_SECRET` to those values, and deploy again. On Render they are under Environment. Never put the secret in a file of this repository.

To turn it off, remove the variables. If the address of the site changes, change both URLs in the OAuth app.

| What | Where it is |
|---|---|
| A reader's changes, until they are sent | in their browser (IndexedDB). Each request carries them to the server, which answers and forgets them |
| The same changes, for the reader's other devices | once they sign in: in a secret gist on their GitHub account. The site passes them on and keeps nothing |
| A reader's key for GitHub | in a cookie in their browser, for 30 days, which no script can read. Signing out also makes it useless at GitHub |
| Accounts | nowhere. The server stores nothing |

- **Changes can be made to** text, headings, lists, tables, formulas, boxes, captions, pictures, recall questions and problems. Programs are changed in the viewer on your own computer, where they can be run.
- **When the course is published anew** while someone has unsent changes, theirs are put on top of the new text. Where both changed the same passage, the reader's version is kept and they are told.
- **Contribute** makes a copy of the repository on the reader's account if they may not write to the original, puts the change on a branch there, starting from the commit that the site shows, and opens the pull request. Screenshots go on that account's `<subject>/screenshots` branch.
- **The course is not rebuilt.** The pull request says so, and its check warns about it (BUILD-1). The action [Rebuild courses](../../.github/workflows/rebuild.yml) builds the course in the pull request, to prove that it works. After the merge it builds it again and commits the result, and the site shows the new text once the web host has deployed that commit.
- **Every device of the same GitHub account shows the same changes.** The page brings them together when it opens, after each Save, and when the reader comes back to it. If two devices changed different passages, both changes are kept. If they changed the same passage, the version of the device that comes second is kept, the page says so, and the other one is in the gist's history. The viewer on your own computer does not take part: it saves to your folder, and git carries that.
- **Sent** lists what was sent from the site on any device, and the account's other open pull requests that change a course's text.
- **The permissions are wide.** GitHub's sign-in for such apps can only ask for all of a person's public repositories (`public_repo`) and all their gists (`gist`). The site uses the first only when they press Contribute, and the second only for its own gist. A secret gist is not listed, but anyone who has its link can read it. Someone who signed in before the site asked for gists has to sign in once more.
- **After a refresh** saved changes are still there, and so is text that was typed but not saved, except a new picture. In a private window both are gone when it closes.
- **A browser can clear what it keeps.** Safari does so after seven days of use without a visit to the site. Sign in, or send changes soon.

The server takes the repository to contribute to from `OPEN_SCHOOL_REPO` (such as `owner/name`), or else from Render's `RENDER_GIT_REPO_SLUG`, or else from `UPSTREAM` in `work.py`. The commit comes from `RENDER_GIT_COMMIT`, or else from git.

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
| `drafts.py` | on a public site: a reader's changes, laid over the published course without writing anything |
| `send.py` | on a public site: GitHub sign-in, and the pull request |
| `follow.py` | on a public site: the same changes on all devices of one GitHub account |
| `site.js`, `contribute.js` | on a public site: keep changes in the browser and in step with the account, and the page Your changes |
| `edit.js`, `kitmark.js` | the editor, and previews of the course's Markdown |
| `setup.js`, `edit.css` | the pages Profile and Your changes, and the looks of editing |
| `deploy.py` | asks Render to deploy, from a shell or the GitHub action |
| `viewer.css`, `viewer.js` | layout and behaviour |
| `test_viewer.py` | tests: `python3 generated-materials/_viewer/test_viewer.py` |
