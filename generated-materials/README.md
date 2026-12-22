# Generated learning materials

Self-contained courses, one folder per topic, grouped by subject. Each takes a reader from no background to working expertise without sending them elsewhere. "Generated" means built from source by the [kit](_kit/README.md). Each topic says who and what wrote it.

| Subject | Topic | Read | What is inside | Expert review |
|---|---|---|---|---|
| Astronomy | [Catching Light: how telescopes work](astronomy/telescopes/) | [PDF](astronomy/telescopes/telescopes.pdf) · [web](astronomy/telescopes/web/index.html) | 15 chapters, 65 figures (11 interactive), 14 Python programs, 88 recall cards, 48 problems | not yet reviewed |
| Physics | [Everything Ripples: the particles and forces the world is made of](physics/particles-and-fields/) | [PDF](physics/particles-and-fields/particles-and-fields.pdf) · [web](physics/particles-and-fields/web/index.html) | 16 chapters, 82 figures (15 interactive), 18 Python programs, 112 recall cards, 65 problems | not yet reviewed |

GitHub shows the source of web pages, so clone the repository and run `python3 generated-materials/_viewer` to read every course in [one web app](_viewer/README.md). You can also open a topic's `web/index.html` as a file. Neither needs an internet connection.

## Types of material

Every topic is written once, in Markdown, and built into several forms:

- **Web edition** (`web/`): live simulations with sliders, and recall cards with spaced repetition kept in your browser.
- **PDF booklet**: the same text, with each live figure shown at several settings.
- **Code** (`src/code/`): the programs from the text, which run on their own.
- **Flashcards** (`cards-anki.tsv`): import into Anki.

The same system can carry other forms for topics that suit them: a one-page cheat sheet, a worked case study with real data, a problem set, or a single stand-alone simulation.

## Adding a topic

Create `<subject>/<topic>/src/`, follow [`_kit/README.md`](_kit/README.md) for the markup and [`policies/`](../policies/README.md) for the rules, and add a row above. `python3 policies/check.py` prints the counts for it.
