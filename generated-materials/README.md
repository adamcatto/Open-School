# Generated learning materials

Self-contained courses, one folder per topic, grouped by subject. Each takes a reader from no background to working expertise without sending them elsewhere. "Generated" means built from source by the [kit](_kit/README.md). Each topic says who and what wrote it.

| Subject | Topic | Read | What is inside | Expert review |
|---|---|---|---|---|
| Astronomy | [Catching Light: How Telescopes Work](astronomy/telescopes/) | [PDF](astronomy/telescopes/telescopes.pdf) · [web](astronomy/telescopes/web/index.html) | 15 chapters, 137 figures (26 interactive), 16 Python programs, 253 recall cards, 85 problems | not yet reviewed |
| Physics | [Everything Ripples: Fundamental Particle Physics](physics/particles-and-fields/) | [PDF](physics/particles-and-fields/particles-and-fields.pdf) · [web](physics/particles-and-fields/web/index.html) | 16 chapters, 150 figures (43 interactive), 20 Python programs, 341 recall cards, 119 problems | not yet reviewed |

GitHub shows the source of web pages, so clone the repository and run `python3 generated-materials/_viewer` to read every course in [one web app](_viewer/README.md). You can also open a topic's `web/index.html` as a file. Neither needs an internet connection.

## Types of material

Every topic is written once, in Markdown, and built into several forms:

- **Web edition** (`web/`): live simulations with sliders, and recall cards with spaced repetition kept in your browser.
- **PDF booklet**: the same text, with each live figure shown at several settings.
- **Code** (`src/code/`): the programs from the text, which run on their own.
- **Flashcards** (`cards-anki.tsv`): import into Anki.

The same system can carry other forms for topics that suit them: a one-page cheat sheet, a worked case study with real data, a problem set, or a single stand-alone simulation.

## Adding a topic

Create `<subject>/<topic>/src/`, follow [`_kit/README.md`](_kit/README.md) for the markup and [`policies/`](../policies/README.md) for the rules, and add a row above. Its counts may be zeros at first: `python3 policies/check.py --write-catalogue` fills them in.
