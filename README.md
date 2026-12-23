# Open School

Open, crowdsourced curriculum and learning materials. Contributions are welcome, from people and from people working with AI agents.

AI can generate a lot of beautiful content, structure content well, and give intuitive explanations of concepts. Even still, using it to one-shot generate entire courses is bound to produce slop. A chief aim of this project -- and a reason to crowdsource contributions -- is to combat slop. We will treat these courses as a garden to which we must consistently tend, in order to produce excellent content, with or without the aid of AI, especially for production of content in the format and
style used in this interface. Tending to the garden is especially important in education, and also especially rewarding.

## Learn

| Subject | Start here |
|---|---|
| Astronomy | [Catching Light: How Telescopes Work](generated-materials/astronomy/telescopes/) as a [PDF](generated-materials/astronomy/telescopes/telescopes.pdf), or as a website with live simulations |
| Physics | [Everything Ripples: Fundamental Particle Physics](generated-materials/physics/particles-and-fields/) as a [PDF](generated-materials/physics/particles-and-fields/particles-and-fields.pdf), or as a website with live simulations |

The full list is in the [catalogue](generated-materials/README.md). GitHub shows the source of web pages, so to read the web editions, clone this repository and run this in its folder:

```bash
python3 generated-materials/_viewer
```

It opens every course in one place in your browser, with a menu for chapters and sections. It needs only Python and no internet connection.

## Contribute

1. Read [CONTRIBUTING.md](CONTRIBUTING.md). It takes five minutes.
2. Working with an AI agent? It should read [AGENTS.md](AGENTS.md), and you should read [the agent guidelines](policies/agents.md).
3. Before you push, run `python3 policies/check.py`.

All rules, the reasons for them and the code that enforces them are in [`policies/`](policies/README.md).

## Why branches are named "de-slop"

Some branches here have names like `de-slop/muon-clocks`. A de-slop branch repairs a passage that readers find hard to follow.

AI can produce great content, and it can still be slop. The facts may be right and the sentences smooth, but the text does not consider what its reader knows. It gives a number without saying what to compare it with, uses a term before explaining it, or starts an example without saying what it is for. People who know their subject well write this way too.

For example, a chapter of the physics course used to open with muons made "about 15 km up". That was true, but it did not say above what, what a muon is, or why a chapter on space and time starts there. The [repair](https://github.com/adamcatto/Open-School/pull/48) opens with the question the chapter answers, then introduces the muons and says what they show.

To de-slop a passage is to add the missing context, reorder or reword what is unclear, and cut what does not help. The claims stay the same. The name tells a reviewer what to check: can a newcomer follow the text now?

To repair a passage yourself, read [the de-slopping guide](policies/de-slop.md) and name your branch `de-slop/<passage>`.

## Licence

Use, change and share this material, also commercially, as long as you give credit.

| What | Licence |
|---|---|
| Text, figures, flashcards, built pages and PDFs, and everything not listed below | [CC BY 4.0](LICENSE) |
| Code: programs in the text and in `src/`, the build kit, the policy checker, scripts and styles in built pages | [MIT](LICENSE-CODE) |
| Data and images from others | their own terms, listed in each topic's `src/data/sources.toml` |
| Fonts and KaTeX in the kit and in built pages | SIL Open Font License and MIT, with their texts beside the files |

To give credit, name the topic, its authors and Open School, link to this repository and the licence, and say if you changed anything. For example: "Catching Light: How Telescopes Work" by Adam Catto, Open School, CC BY 4.0.
