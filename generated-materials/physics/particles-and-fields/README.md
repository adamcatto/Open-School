# Everything Ripples: Fundamental Particle Physics

The particles and forces the world is made of, from throwing a ball to the edge of what is known.

- **PDF**: [`particles-and-fields.pdf`](particles-and-fields.pdf)
- **Web edition**: open [`web/index.html`](web/index.html) in a browser
- **Anki deck**: [`cards-anki.tsv`](cards-anki.tsv)
- **Programs**: [`src/code`](src/code). They need `numpy`, some also `scipy`. For example, `python src/code/dimuon.py` finds the J/ψ, the Υ and the Z boson in 100,000 real collisions in about a second.

| Part | Chapters |
|---|---|
| The rules | What is everything made of? · Space, time and energy · The laws in one line · All paths at once |
| Fields | Fields and their ripples · Forces are exchanges · Spin and antimatter · Loops, and why strengths change |
| Gauge theory | The freedom to choose · Colour · A vacuum with a direction · The Standard Model |
| The frontier | Seeing the invisible · Flavours and neutrinos · Gravity and the young universe · Open questions |

Real data: 100,000 pairs of muons recorded by the CMS experiment at CERN in 2010. The origin is in [`src/data/sources.toml`](src/data/sources.toml), credits in the last chapter. Everything else is computed.

**How it was made**: an AI assistant wrote the text, figures and programs at the direction of Adam Catto. The programs were run and their real output is in the text. No specialist has reviewed the text yet.
