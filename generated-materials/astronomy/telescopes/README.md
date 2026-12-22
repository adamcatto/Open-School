# Catching Light: How Telescopes Work

From a single lens to an instrument the size of the Earth.

- **PDF**: [`telescopes.pdf`](telescopes.pdf)
- **Web edition**: open [`web/index.html`](web/index.html) in a browser
- **Anki deck**: [`cards-anki.tsv`](cards-anki.tsv)
- **Programs**: [`src/code`](src/code). They need `numpy`, some also `scipy`. For example, `python src/code/eht_image.py` rebuilds the picture of the black hole in M87 from the public data in about ten seconds.

| Part | Chapters |
|---|---|
| Seeing | What a telescope is for · Bending light to a point · Lenses, mirrors and designs |
| Waves | Diffraction · Aberrations · The atmosphere · Adaptive optics |
| Measuring | Detectors · Signal and noise · Spectroscopy |
| The frontier | Radio to gamma rays · Interferometry · Imaging M87* · Exoplanets · Limits and design |

Real data: M51 (Chandra, GALEX, Pan-STARRS, WISE), a star seen by JWST, and the Event Horizon Telescope's 2017 visibilities. Origins are in [`src/data/sources.toml`](src/data/sources.toml), credits in the last chapter. Everything else is computed.

**How it was made**: an AI assistant wrote the text, figures and programs at the direction of Adam Catto. The programs were run and their real output is in the text. No specialist has reviewed the whole text yet.
