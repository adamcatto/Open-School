---
id: flavour
n: 14
part: The frontier
title: Flavours and neutrinos
lede: The particles that are made are not the particles that travel. That small mismatch makes neutrinos change on their way, and lets matter differ from antimatter.
---

In the late 1960s Raymond Davis put 380,000 litres of cleaning fluid in a gold mine and waited for neutrinos from the Sun. He found about a third of what the theory of the Sun predicted. For thirty years, most people thought that either Davis or the Sun must be wrong.

Both were right. The neutrinos had changed on the way.

## Two sets of names

Matter comes in three copies. What tells the copies apart? There are two ways to answer, and they do not agree.

- **By mass.** This decides how a particle *travels*: its arrow turns at a rate set by its energy and mass.
- **By partner.** The weak force pairs each charged lepton with "its" neutrino. An *electron neutrino* is by definition what comes out together with a positron. This decides how a particle is *made* and *caught*.

Nothing in {@eq:sm} says that the two lists must match. The numbers $y$ in its last line are whole $3\times3$ tables, and there is no reason why they should line up with the W. So each neutrino *flavour* ($e,\mu,\tau$) is a mixture of the three neutrino *masses* (1, 2, 3).

{{fig numix wide | What each neutrino of definite mass is made of. Bars show the shares of electron, muon and tau flavour, from a 2024 fit to all data. The vertical positions show the masses squared. Only the two gaps are known, not the distance to zero, nor for certain which is the heaviest.}}

Now make an electron neutrino. It is a certain mixture of waves 1, 2 and 3. They travel with slightly different masses, so their arrows turn at slightly different rates. After some distance, they are out of step. The mixture has changed, and it is no longer purely "electron". This is **neutrino oscillation**.

For two kinds, the chance of finding the other one is

$$P = \sin^2 2\theta\,\sin^2\!\left(1.267\frac{\Delta m^2L}{E}\right),$$ {#eq:osc}

where $\theta$ says how strongly they are mixed, $\Delta m^2=m_2^2-m_1^2$ is in eV², the distance $L$ in km and the energy $E$ in GeV.

::: math Where 1.267 comes from
A wave of mass $m$ and energy $E\gg m$ has momentum $p=\sqrt{E^2-m^2}\approx E-m^2/2E$. After a distance $L$ its phase is behind by $m^2L/2E$. Start with $|\nu_e\rangle=\cos\theta|1\rangle+\sin\theta|2\rangle$ and $|\nu_\mu\rangle=-\sin\theta|1\rangle+\cos\theta|2\rangle$. The amplitude to be found as $\nu_\mu$ is

$$\sin\theta\cos\theta\left(\e^{-\i m_2^2L/2E}-\e^{-\i m_1^2L/2E}\right),$$

whose squared length is $\sin^22\theta\,\sin^2\frac{\Delta m^2L}{4E}$. Now restore the units: $\frac{1\,\text{eV}^2\cdot1\,\text{km}}{4\cdot1\,\text{GeV}\cdot\hbar c} = \frac{10^{12}\ \text{eV nm}}{4\times10^{9}\ \times197.3\ \text{eV nm}}=1.267$, using 1 km = $10^{12}$ nm and 1 GeV = $10^9$ eV.
:::

If neutrinos had no mass, or all the same, nothing would happen. So **oscillation proves that neutrinos have mass**. The Super-Kamiokande detector in Japan saw it in 1998, in neutrinos made by cosmic rays: those from above had flown 15 km, those from below 13,000 km through the Earth, and half of the muon neutrinos from below were missing. In 2002 the SNO detector in Canada counted all kinds of neutrinos from the Sun, and the total was right.

{{widget nu | Send a neutrino on its way. Change its energy and the mixing, and see what a detector at each distance would find. | nu-p | What a beam of muon neutrinos turns into along its way, at 0.6 and 2 GeV, computed with three flavours. The long wave is set by the larger mass gap, and slow changes over thousands of kilometres by the smaller one.}}

::: cards
Q: Why do neutrinos change flavour as they travel?
A: Flavours are mixtures of states with definite mass. Those have slightly different masses, so their phases drift apart.
Q: What does neutrino oscillation prove?
A: That neutrinos have (different) masses.
Q: How does the oscillation phase depend on distance L and energy E?
A: It is proportional to Δm² L/E.
:::

## Why so light?

Neutrinos are at least a million times lighter than electrons. Oscillations give only differences of squares: $7.5\times10^{-5}$ and $2.5\times10^{-3}$ eV². So the heaviest has at least $\sqrt{2.5\times10^{-3}}=0.05$ eV. In April 2025 the KATRIN experiment, which weighs neutrinos through the decay of tritium, reported that none has more than 0.45 eV.

One idea explains the smallness. {@ch:loops} said that the first sign of unknown physics at a high energy $\Lambda$ should be a term with $1/\Lambda$ that gives neutrinos a mass:

$$\begin{gathered}m_\nu \approx \frac{v^2/2}{\Lambda}\quad\Rightarrow\\[3pt] \Lambda\approx\frac{(174\ \text{GeV})^2}{0.05\ \text{eV}}\approx 6\times10^{14}\ \text{GeV}.\end{gathered}$$ {#eq:seesaw}

A heavy partner pushes the light one down, like a **seesaw**. If that is right, neutrinos would be their own antiparticles, called **Majorana** particles. It would then be possible for two neutrons in a nucleus to decay together without giving off neutrinos at all. Several experiments are looking for it, deep underground. None had seen it by December 2026.

## Quarks mix too

The same mismatch exists for quarks. The W does not turn a down quark only into an up quark, but now and then into a charm or a top quark. The table of amplitudes is called the **CKM matrix**, after Nicola Cabibbo, Makoto Kobayashi and Toshihide Maskawa.

{{fig ckm wide | How strongly the W joins each pair, as areas. Left: quarks. The W nearly always stays within a family. Right: neutrinos. Everything mixes with everything. Nobody knows why the two are so different. Values from the Particle Data Group, 2026, and from NuFIT 6.0.}}

For quarks, the small off-diagonal numbers are why heavy quarks live comparatively long. A bottom quark can only decay by leaving its family, with an amplitude of 0.042, and so a particle with a bottom quark flies about half a millimetre before it decays. Detectors use that to spot it.

## Matter against antimatter

If you exchange all particles for antiparticles *and* look in a mirror, is the world the same? This double swap is called **CP**. After Wu's experiment, most hoped that it was a true symmetry. In 1964 James Cronin and Val Fitch found that it is not, by about two parts in a thousand, in particles called kaons.

Kobayashi and Maskawa saw in 1973 what it takes. For antiparticles, the table of amplitudes is replaced by its mirror image, with all phases reversed. With two families all phases can be removed by redefining the quarks. With **three**, one is left. They said this when only three quarks were known. Six are needed.

{{fig unitarity wide | Three products of CKM amplitudes, laid head to tail, must close into a triangle. Its height is the difference between matter and antimatter. If all phases were trivial the triangle would be flat. Drawn from the 2026 world averages.}}

::: math Counting phases
A unitary $n\times n$ matrix has $n^2$ real parameters. Of these, $2n-1$ are phases that can be absorbed into the $2n$ quark fields (one common phase does nothing). That leaves $(n-1)^2$: for $n=2$ a single angle; for $n=3$ three angles and *one phase* $\delta$. All CP violation from quarks is in proportion to one number that does not depend on conventions, the Jarlskog invariant

$$J=\operatorname{Im}\left(V_{us}V_{cb}V_{ub}^*V_{cs}^*\right) = 3.16\times10^{-5},$$

twice the area of the triangle. The largest it could be for any unitary matrix is $1/6\sqrt3\approx0.1$. So quarks violate CP only a little. For neutrinos, the angles are large, and $J$ could be a thousand times greater. Experiments are measuring it now.
:::

Why does it matter? Because we exist. In the hot early universe there was as much matter as antimatter, and nearly all of it annihilated. For every $1.7$ thousand million photons in the sky today, one proton or neutron is left over. In 1967 Andrei Sakharov showed that such a leftover needs three things: a process that changes the number of baryons, a difference between matter and antimatter, and a time out of balance. The Standard Model has a bit of all three. It is far too little, by a factor of many thousand million. **We do not know why there is something and not nothing but light.**

{{fig cpnu wide | How to look for it with neutrinos. The chance for a muon neutrino to turn into an electron neutrino after 295 km, against the same for antineutrinos, as the unknown phase goes round. Without CP violation the result lies near the diagonal. Computed with the listing below.}}

{{code neutrinos.py | Three flavours on their way}}

At $\delta=270°$ neutrinos would change more than twice as often as antineutrinos. Present results do not settle it. Two large detectors are being built to do so: Hyper-Kamiokande in Japan, and DUNE in the United States.

::: key
Making and travelling use different lists of particles. For neutrinos this makes flavours oscillate. With three families it leaves one phase that no choice can remove, and that phase tells matter from antimatter.
:::

::: cards
Q: What does the CKM matrix describe?
A: How strongly the W connects each up-type quark to each down-type quark.
Q: Why are at least three families needed for CP violation from quark mixing?
A: With two families every phase in the mixing matrix can be removed by redefining the quarks. With three, one remains.
Q: What are Sakharov's three conditions for a universe with more matter than antimatter?
A: Processes that change baryon number, a difference between matter and antimatter (C and CP violation), and a departure from thermal balance.
:::

::: problems
P: A beam of muon neutrinos has an energy of 0.6 GeV. With $\Delta m^2=2.5\times10^{-3}$ eV², at what distance are the most missing?
S: $1.267\times2.5\times10^{-3}L/0.6=\pi/2$ gives $L=298$ km. That is why the Super-Kamiokande detector sits 295 km from the accelerator at Tokai.
P: The JUNO detector in China measures antineutrinos of about 4 MeV from reactors 53 km away. Which mass gap makes the largest effect there?
S: With $\Delta m^2=7.5\times10^{-5}$: $1.267\times7.5\times10^{-5}\times53/0.004=1.26$, close to $\pi/2$: nearly at the maximum of the slow oscillation. The larger gap gives a phase of 42, some 13 quick wiggles on top. The exact pattern of those wiggles depends on which mass is the heaviest, and that is what JUNO was built to find.
P: If the seesaw idea is right and the coupling is that of the muon ($y=6\times10^{-4}$) and not 1, what is $\Lambda$?
S: $m_\nu=y^2v^2/2\Lambda$, so $\Lambda$ falls by $y^2=3.7\times10^{-7}$, to about $2\times10^8$ GeV. The estimate depends strongly on a number that we do not know.
P: Show that $P(\nu_\mu\to\nu_e)$ and $P(\bar\nu_\mu\to\bar\nu_e)$ are equal for two flavours, whatever the phases.
S: The antineutrino amplitude has all mixing phases reversed. For two flavours the amplitude is $\sin\theta\cos\theta$ times an overall phase, times the bracket in the box. The overall phase drops out in the square. With three flavours there are two brackets with *different* phases. They interfere, and reversing the mixing phases, but not the travelling ones, changes the result.
:::
