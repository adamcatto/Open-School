---
id: forces
n: 6
part: Fields
title: Forces are exchanges
lede: Two particles disturb the same field and feel each other through it. Diagrams keep track of the exchange, and the mass of what is exchanged sets the reach.
---

Set two heavy balls on a mattress. Each makes a dent, and they roll together. Neither ball touches the other. The mattress does the work.

A force between particles works the same way. Each particle is a **source** for a field. The field bends around it, and where two bends overlap, the energy depends on how far apart the sources are. Energy that changes with distance is a force.

## The shape of a dent

Put a point source into the field of {@ch:fields} and wait until all is still. Nothing moves in time, so {@eq:kg} becomes $\nabla^2\phi - m^2\phi = -\text{source}$, where $\nabla^2$ is the same "pull towards the neighbours" in three directions. The answer is

$$\phi(r) = \frac{g}{4\pi}\,\frac{\e^{-mr}}{r},$$ {#eq:yukawa}

where $g$ is the strength of the source. Two such sources have the energy $V(r) = -g_1g_2\,\e^{-mr}/4\pi r$: they attract.

{{code yukawa.py | The field around a source}}

Look at the two factors. The $1/r$ is geometry, the same as in gravity and electricity: the influence thins out as it spreads over larger spheres. The $\e^{-mr}$ is new. **It cuts the force off at a distance $1/m$.**

{{fig yukawa wide | The strength of a force against distance, for a massless carrier and two heavy ones, all with the same source strength. Within the reach 1/m, all three look alike. Beyond it, the heavy ones fall off a cliff.}}

::: key
The reach of a force is $\hbar c/(mc^2)$, where $m$ is the mass of its carrier. A massless carrier gives a force with endless reach.
:::

- The photon has no mass, so electricity reaches across galaxies.
- The force that holds nuclei together reaches 1.4 fm. In 1935 Hideki Yukawa turned this round and predicted a carrier of 140 or so MeV. The **pion** was found in 1947, at 140 MeV.^[Yukawa's first estimate was nearer 100 MeV. The pion is itself made of a quark and an antiquark, so this force is a leftover of the strong force between quarks, as {@ch:colour} explains.]
- The W boson has 80 GeV. Its force reaches 0.0025 fm. That is why the weak force is weak: at low energy the particles must almost sit on top of each other to feel it.

{{widget force | Choose the mass of the carrier. Left: the field around two sources. Right: the energy, and the size of the dent. Find the mass at which two protons 1.5 fm apart stop noticing each other. | force-p | The field around two sources, for a light and a heavy carrier. With a light carrier the two dents merge, and the sources feel each other. With a heavy carrier each sits in its own hole, unaware of the other.}}

::: cards
Q: What sets the reach of a force?
A: The mass of its carrier: reach = ħ/(mc). Massless carriers give unlimited reach, with a 1/r potential.
Q: Why is the weak force weak at low energy?
A: Its carriers are heavy (80 and 91 GeV), so its reach is only about 0.002 fm.
:::

## Pictures that calculate

Now use rule 2 of {@ch:quantum}: add the arrows for *every way it can happen*. Two electrons fly in, and two fly out. In between, a ripple of the photon field may have passed from one to the other. Or two ripples. Or one may have split on the way. Each story has an arrow, and Richard Feynman gave each a drawing.

{{fig feyn wide | Feynman diagrams, with time running to the right. Straight lines are matter, the wavy line is a photon. Left: two electrons exchange a photon. Middle: an electron and a positron meet, vanish into a photon, and a muon pair appears. Right: the one building block both are made of, tilted two ways.}}

Such a drawing is not a photograph. Nothing says that the photon went this way or that. The drawing stands for a number, by strict rules:

| In the drawing | Factor in the arrow |
|---|---|
| a corner where lines meet (**vertex**) | the strength of the interaction, for electricity $e$ with $\alpha = e^2/4\pi = 1/137$ |
| a line between two corners (**propagator**) | $\dfrac{1}{q^2-m^2}$ |
| momentum at each corner | conserved |
| momentum not fixed by the ends | add up over all values |

Here $q$ is the four-momentum along the line, and $q^2 = E^2-\mathbf p^2$. For a real particle $q^2=m^2$, and the propagator would be infinite. A line in the middle of a drawing never has quite that value, and it need not. It is called **virtual**: not a particle that you could catch, but a disturbance in the field, on its way between two sources.

::: math Where the rules come from
Take a scalar field coupled to a source, $\mathcal L = \tfrac12\partial_\mu\phi\,\partial^\mu\phi-\tfrac12m^2\phi^2+J\phi$. Its equation is $(\partial^2+m^2)\phi=J$. A wave $\e^{-\i q\cdot x}$ turns $\partial^2$ into $-q^2$, so

$$\phi(q) = \frac{-1}{q^2-m^2}\,J(q),$$

$$S[J] = -\frac12\int\frac{\dd^4q}{(2\pi)^4}\,J(q)^*\,\frac{1}{q^2-m^2}\,J(q).$$

The path integral over $\phi$ is a Gaussian, and gives exactly $\e^{\i S[J]}$. When $J$ is itself made of a matter field, for example $J=g\,\bar\psi\psi$, expand the exponential in powers of $g$. The $n$-th term has $n$ corners joined in all possible ways by the factor $\i/(q^2-m^2+\i\epsilon)$. Those are the diagrams. The tiny $\i\epsilon$ says which way round the pole to go, and makes causes come before effects.

For two static sources $q^0=0$, so the exchange gives $1/(\mathbf q^2+m^2)$, and its Fourier transform is {@eq:yukawa}. **The force law and the diagram are one formula in two languages.**
:::

Each extra photon brings two more corners, and so another factor of $\alpha$, about 1/137. So the simplest drawing gives the answer to about a percent, the next ones to about a part in ten thousand, and so on. This is **perturbation theory**. It works when the coupling is small, and fails when it is not, as we shall see with quarks.

{{fig orders wide | The same event to higher order. Each photon added multiplies the arrow by about 1/137, so later rows matter less. There are more and more drawings per row, and the last row still improves the answer.}}

::: cards
Q: In a Feynman diagram, what factors do a corner and an internal line stand for?
A: A corner: the coupling strength. An internal line: 1/(q² − m²), the propagator.
Q: What is a virtual particle?
A: A disturbance of a field between two corners of a diagram, with q² ≠ m². It never appears in a detector.
Q: Why does perturbation theory work so well for electricity?
A: Each further photon costs a factor of about α = 1/137.
:::

## From arrows to counts

An experiment counts events. What you compare with is the **cross-section** $\sigma$, an area: the size of the target that a particle seems to present for a given reaction. For a beam that delivers $\mathcal L$ particles per area per second,

$$\begin{gathered}\text{events per second} = \mathcal L\,\sigma\\[3pt] \sigma\propto|\text{sum of arrows}|^2.\end{gathered}$$ {#eq:rate}

For the weak force at low energy, the propagator $1/(q^2-m_W^2)$ is just $-1/m_W^2$. Two corners and one propagator look like a single corner of strength

$$\begin{gathered}\frac{G_F}{\sqrt2} = \frac{g^2}{8m_W^2}\\[3pt] G_F = 1.16\times10^{-5}\ \text{GeV}^{-2},\end{gathered}$$ {#eq:fermi}

with $g=0.65$. Enrico Fermi introduced this constant in the 1930s without knowing about the W. The coupling $g$ of the weak force is *larger* than that of electricity, $e=0.31$. Only the mass makes it weak.

## Particles as bumps

The propagator has a peak where $q^2$ gets near $m^2$. So if you tune the energy of a collision past the mass of a particle that can be made, the rate shoots up. The peak has a width, $\Gamma$, because the particle does not live for ever. A wave that lasts for a time $\tau$ has a frequency known only to about $1/\tau$:

$$\begin{gathered}\Gamma = \frac{\hbar}{\tau}\\[3pt] \sigma(E)\ \propto\ \frac{1}{(E-m)^2+\Gamma^2/4}.\end{gathered}$$ {#eq:breit}

{{fig resonance wide | Three resonance curves with the measured widths of the Z boson, the rho meson and the J/psi. A wide bump is a short life. The J/psi is so narrow that at this scale it is a needle.}}

The Z has $\Gamma = 2.50$ GeV, so it lives $2.6\times10^{-25}$ s. No clock can time that. A ruler laid across a graph can.

::: cards
Q: What is a cross-section?
A: The effective target area of a particle for a given reaction. Rate = beam intensity × cross-section.
Q: How is the lifetime of a very short-lived particle measured?
A: From the width of its peak: τ = ħ/Γ.
:::

::: problems
P: A new force is found that acts only within 0.1 mm. What is the mass of its carrier?
S: $m = \hbar c/r = 197\ \text{MeV fm}/10^{11}\ \text{fm} = 2\times10^{-9}$ MeV, or 0.002 eV. Tabletop experiments with tiny pendulums look for such forces as deviations from Newton's law of gravity.
P: The rho meson has a width of 147 MeV. How long does it live, and how far does light go in that time?
S: $c\tau = \hbar c/\Gamma = 197.3/147.4 = 1.34$ fm, so $\tau = 4.5\times10^{-24}$ s. It falls apart about as soon as it has formed.
P: Which of these can happen by a single photon exchange or annihilation: (a) $e^-e^-\to e^-e^-$, (b) $e^-e^+\to\gamma$ alone, (c) $e^-\mu^-\to e^-\mu^-$, (d) $\nu\nu\to\nu\nu$?
S: Yes for (a) and (c). Not (b): in the frame where the pair has no total momentum, a photon at rest would be needed, and there is none, since $q^2=4m^2$ or more cannot be zero. Not (d): neutrinos have no charge, so there is no corner. They can exchange a Z.
P: Low-energy cross-sections of neutrinos grow in proportion to the energy, $\sigma\sim G_F^2\,s$, where $s$ is the invariant mass squared of the collision. Show that this cannot go on for ever, and estimate where it breaks.
S: $G_F$ has units of 1/energy², so the arrow grows as $G_Fs$, a pure number. A probability cannot pass 1, so trouble starts near $s\sim1/G_F$, or $\sqrt s\sim 300$ GeV. Before that, at 80 GeV, the propagator $1/(q^2-m_W^2)$ stops being constant and tames the growth. A theory that predicts its own failure is telling you where to look for something new.
:::
