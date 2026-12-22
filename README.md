# Open School

Open, crowdsourced curriculum and learning materials. Contributions are welcome, from people and from people working with AI agents.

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

## Licence

Use, change and share this material, also commercially, as long as you give credit.

| What | Licence |
|---|---|
| Text, figures, flashcards, built pages and PDFs, and everything not listed below | [CC BY 4.0](LICENSE) |
| Code: programs in the text and in `src/`, the build kit, the policy checker, scripts and styles in built pages | [MIT](LICENSE-CODE) |
| Data and images from others | their own terms, listed in each topic's `src/data/sources.toml` |
| Fonts and KaTeX in the kit and in built pages | SIL Open Font License and MIT, with their texts beside the files |

To give credit, name the topic, its authors and Open School, link to this repository and the licence, and say if you changed anything. For example: "Catching Light: How Telescopes Work" by Adam Catto, Open School, CC BY 4.0.
