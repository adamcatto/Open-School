# Content

What we write must be true, traceable, legal to share and complete enough to stand alone.

## True

**Every number has a source** (FACT-1). There are three good ones, best first:

1. A program in `src/code` or `src/figures` that prints it.
2. A derivation on the page.
3. A published source that you have opened yourself. A search result, a memory or an AI's answer is a lead, not a source.

Do a rough check of each number by a second route. If a telescope's cost, a cell's size and a year's rainfall all look plausible, that is how wrong numbers look too.

**Say what is a model** (FACT-2). "Simulated" in the caption is enough. A test image that is a real galaxy with added blur is not an observation.

**Date what ages** (FACT-3). Write "as of December 2026, first light is planned for 2029", not "will open soon".

**Say what is not known.** If experts disagree, tell the reader that they do, and about what.

## Complete

A reader with the stated background can go from the first page to the last without looking anything up (LEARN-1). Explain each term where it first appears. Then ask someone who does not know the subject to read a chapter, and watch where they stop.

## Legal

Our text and figures are shared under [CC BY 4.0](../LICENSE) and our code under [MIT](../LICENSE-CODE). Contribute only what you wrote, made or may share on those terms (FACT-4). Material under a share-alike, non-commercial or no-derivatives licence does not fit, because our readers could not reuse it freely.

| You want to use | You may |
|---|---|
| Facts, formulas, methods | use them, in your own words, with credit |
| A short quotation | quote it, marked and credited |
| A figure from a paper or website | redraw it from the data; copy it only if its licence allows |
| Data | add it if [`rules.toml`](rules.toml) lists its licence under DATA-1 |
| Text or pictures from an AI tool | use them if you can vouch for them, and say so in `made_with` |

Every data file has an entry in `src/data/sources.toml` (DATA-1):

```toml
[[file]]
name = "star.npz"
origin = "Which instrument, programme and date"
url = "https://where.it/came/from"
licence = "CC-BY-4.0"
credit = "Who must be named"
changes = "Cropped around the star."

[[file]]
name = "result.npz"
made_by = "code/analysis.py"
```

## Honest about its making

`src/book.json` tells readers who is responsible and how the text came to be (TOPIC-1).

- `authors`: the people who answer for it. Never a tool.
- `made_with`: one or two plain sentences, including any use of AI beyond spelling.
- `reviewed_by`: experts who read all of it and agreed to be named (REVIEW-2). Empty is a respectable state, and the catalogue shows it.

## Programs

Programs in `src/code` are part of the text (CODE-1, CODE-2).

- One idea per file, short enough to read in one sitting. Start with a sentence saying what it does.
- Use the names and symbols of the text around it.
- Fix the random seed, so that the reader gets the same numbers.
- Prefer ten clear lines to three clever ones, and a formula from the text to a library call that hides it.
