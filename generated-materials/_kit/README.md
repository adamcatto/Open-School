# The kit

Turns a folder of Markdown, figure scripts and code into a website, a PDF and an Anki deck.

```bash
python _kit/build.py astronomy/telescopes
```

Add one word to build a part: `figs`, `code`, `web` or `pdf`. Add `--force` to ignore the cache. Only changed figures and programs are run again.

## Requirements

- Python 3.11+ with `numpy scipy matplotlib pygments pypdf`
- [pandoc](https://pandoc.org) 3
- Node with `playwright` and its Chromium (for the PDF)

Fonts (SIL Open Font License) and KaTeX (MIT) are included, with their licences beside them. Keep those files when you copy the fonts.

## A topic folder

```
src/book.json        title, subtitle, blurb, search text, authors, made_with, reviewed_by
src/cover.jpg        cover picture
src/chapters/*.md    one file per chapter, in file-name order
src/figures/*.py     each script saves figures with plots.save(fig, "id")
src/code/*.py        programs shown in the text, with the output they really print
src/widgets/*.js     interactive figures: Lab.W.name = U => { ... }
src/data/            data used by code and figures, with its origin in sources.toml
web/  *.pdf  cards-anki.tsv     built files, do not edit
build.lock.json      hashes of sources and built files, written by the build
```

## Looks and layout

| File | Decides | Used by |
|---|---|---|
| `style.css`, `book.js` | how text, figures, formulas, boxes and cards look and behave | files, viewer and PDF (`style.css`) |
| `page.css`, `page.js` | where things sit when a page is opened as a file | files only |
| `print.css` | the same for paper | PDF only |

The layout of the web app is in [`_viewer/`](../_viewer/README.md) and needs no rebuild. Keep columns, positions, bars and menus out of `style.css`.

## Markup

Pandoc Markdown, with a few additions. A chapter starts with `id`, `n` (its number, or `-`), `part`, `title` and `lede` between `---` lines.

| Write | To get |
|---|---|
| `{{fig ID wide \| caption}}` | a figure; `wide` uses the margin too. On a phone it fits the screen, and a tap enlarges it |
| `{{widget NAME \| web caption \| FIGID \| print caption}}` | a live figure on the web, a static one in print, with one number |
| `{{code file.py \| title}}` | a listing followed by its output |
| `$$ ... $$ {#eq:ID}` | a numbered equation |
| `{@fig:ID}` `{@eq:ID}` `{@ch:ID}` `{@code:NAME}` | a cross-reference; unknown ones stop the build |
| `^[text]` | a side note |
| `::: math Title` … `:::` | a derivation box; also `key`, `history`, `algo` |
| `::: cards` with `Q:` and `A:` lines | recall cards; put several small blocks in a chapter, each after the idea it tests. The PDF gathers them at the chapter's end |
| `::: problems` with `P:` and `S:` lines | problems with solutions |

On a phone a live figure is laid out to fit on the screen: the first `U.canvas` is large, the others are small beside it until tapped, and the controls sit below, or at the side when the phone is turned. `widgetlib.js` does this by itself. Keep labels of sliders, buttons and readings short, and put the picture that matters most first.

Inside captions write `\lvert` or `\mid` for a vertical bar.

## Rules

How to write, draw and check a topic is in [`policies/`](../../policies/README.md). A change to the kit makes every topic out of date, so rebuild them all in the same pull request.
