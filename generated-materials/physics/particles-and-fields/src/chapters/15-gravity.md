---
id: gravity
n: 15
part: The frontier
title: Gravity and the young universe
lede: Gravity is the same idea once more, with spacetime itself as the thing whose axes you may choose. It resists being made quantum. But it lets us use the Big Bang as a particle accelerator.
---

Fall off a roof, and for a moment you have no weight. A cup dropped beside you floats next to your hand. Albert Einstein called this the happiest thought of his life. **Falling freely, you cannot tell that there is gravity.**

By now that should remind you of something. At each point you can choose a frame of reference in which gravity vanishes. A free choice at each point... and the need to compare the choices next door.

## The third gauge theory

| | Electricity | Colour | Gravity |
|---|---|---|---|
| Free choice at each point | a phase | three colour axes | axes of space and time |
| Comparing neighbours | $A_\mu$ | $A^a_\mu$ | the connection $\Gamma$ |
| Going round a loop gives | a turned arrow | turned colours | a turned *direction* |
| That is the field | $F_{\mu\nu}$ | $F^a_{\mu\nu}$ | **curvature** of spacetime |
| It is made by | charge | colour | energy and momentum |

You can see the third column on a ball. Carry a spear from the equator to the pole, then down another line to the equator, and back, always keeping it as straight as you can. It comes home turned.

{{fig holonomy wide | An arrow carried round a triangle on a ball, always kept straight, computed. It returns turned by exactly the angle by which the triangle's corners exceed 180 degrees. On a flat sheet it would return unchanged. This is how to detect curvature from within.}}

On the ball no force ever twisted the spear. The *surface* is curved. In the same way, a planet is not pulled off its line by a force. It goes as straight as it can through a spacetime that the Sun has curved. The mass of the Sun bends mostly *time*: clocks near it run a little slower. And a free object, as we saw in {@ch:action}, takes the path on which its own clock shows the longest time.

$$R_{\mu\nu}-\tfrac12R\,g_{\mu\nu} = 8\pi G\,T_{\mu\nu}.$$ {#eq:einstein}

On the left is curvature, on the right energy and momentum. **Matter tells spacetime how to curve, and spacetime tells matter how to move**, in the well-known summary of John Wheeler. This is **general relativity**, of 1915.

{{code mercury.py | Mercury's orbit in curved spacetime}}

Newton's ellipse closes. Einstein's turns a little each time. Astronomers had known since 1859 that 43 arcseconds per century of Mercury's motion could not be explained. The equation gives 42.98, with nothing to adjust.

{{widget orbit | Throw something past a black hole. Change its speed and direction. Far out you get Kepler's ellipse. Closer, it turns into a rosette, and too close there is no way back. | orbit-p | Orbits computed around a black hole: far away an ellipse that turns slowly, close by a rosette that whirls, and a plunge. The dashed circle, at three times the radius of the hole, is the last stable orbit.}}

::: math The action of gravity
What all observers agree on is $\dd\tau^2=g_{\mu\nu}\dd x^\mu\dd x^\nu$, where $g_{\mu\nu}(x)$ now varies from place to place. The simplest action built from its curvature is due to David Hilbert:

$$S=\int\left(\frac{R}{16\pi G}+\mathcal L_{\text{matter}}\right)\sqrt{-g}\ \dd^4x .$$

Varying $g_{\mu\nu}$ gives {@eq:einstein}. Freedom to choose coordinates makes the left side obey $\nabla_\mu(\dots)^{\mu\nu}=0$, so energy and momentum must be conserved locally, just as {@ch:gauge} forced charge to be. One more term is allowed, a constant: $-\rho_\Lambda\sqrt{-g}$. It acts as an energy of empty space. Keep it in mind.

The likeness to gauge theory is not complete. For gravity the action has *one* power of curvature, for the others two. That difference is the source of the trouble below.
:::

::: cards
Q: What is freely chosen at each point in general relativity, and what is the "field strength"?
A: The local (freely falling) frame of reference. The field strength is the curvature of spacetime.
Q: How can you detect curvature from within a space?
A: Carry an arrow round a closed loop, keeping it straight. If it returns turned, the space is curved.
Q: What does Einstein's equation say in words?
A: The curvature of spacetime is set by the energy and momentum in it.
:::

## Why it resists

Compare forces between two protons. Electricity wins over gravity by a factor of $10^{36}$. Gravity rules the sky only because it always attracts and never cancels.

But its source is *energy*. So it grows as you go to higher energies. The pure number that plays the part of $\alpha$ is

$$\alpha_G = \frac{G E^2}{\hbar c^5} = \left(\frac{E}{M_Pc^2}\right)^2,$$ {#eq:planck}

where $M_Pc^2=1.22\times10^{19}$ GeV.

{{fig strength wide | The strength of each force as a pure number, against energy. Three run gently, as logarithms. Gravity rises as the square of the energy and overtakes the others just below the Planck energy, 10¹⁶ times beyond what the LHC reaches in a collision of quarks.}}

At the **Planck energy** $\alpha_G$ reaches 1. The matching length is $1.6\times10^{-35}$ m. Below it, the theory of {@ch:loops} no longer helps. In {@eq:planck} the coupling has units of 1/energy², so each further loop needs new measured numbers, without end. As an effective theory gravity works perfectly well at low energies. But it announces its own end.

And there is a deeper clue. In 1974 Stephen Hawking computed quantum fields around a black hole, and found that it glows, at a temperature $T=\hbar c^3/8\pi GMk$. Things with a temperature have an **entropy**, a count of their hidden states. For a black hole it is

$$S = \frac{\text{area}}{4\,\ell_P^2},$$ {#eq:entropy}

where $\ell_P$ is the Planck length. Not the volume: the *area*. For any field theory, the number of states in a region grows with its volume. So gravity seems to allow far fewer. One reading, called **holography**, is that a world with gravity is fully described by a theory *without* gravity living on its boundary. In a certain kind of curved space, Juan Maldacena found an exact example in 1997. It is not our space, and what holds for ours is an open question.

::: cards
Q: Why is gravity hard to turn into a complete quantum theory?
A: Its strength grows as energy squared, reaching 1 at the Planck energy (about 10¹⁹ GeV), and each order of loops needs new unknown numbers.
Q: What is surprising about the entropy of a black hole?
A: It is proportional to the area of its surface, not to its volume.
:::

## The Big Bang as an accelerator

Space is expanding. Run it backwards, and everything gets denser and hotter. In the first second, the universe was hotter than any collision that made nuclear physics. So the history of the universe is the contents list of this booklet, read from the back.

{{fig history wide | The temperature of the universe against its age, in the hot early phase, and what happened on the way down. Computed from the expansion law and the number of kinds of light particle.}}

::: math How hot, and when?
In an expanding universe that is flat, {@eq:einstein} gives the rate of expansion $H$ from the energy density $\rho$: $H^2=\tfrac{8\pi G}{3}\rho$. For hot radiation $\rho=\tfrac{\pi^2}{30}g_*T^4$, where $g_*$ counts the kinds of light particles, with $\tfrac78$ for fermions. As space grows by $a$, wavelengths stretch, so $T\propto1/a$ and $\rho\propto a^{-4}$, which gives $a\propto\sqrt t$ and $H=1/2t$. Together:

$$t=\frac{0.301}{\sqrt{g_*}}\,\frac{M_P}{T^2}\ \approx\ 1\ \text{s}\times\left(\frac{1\ \text{MeV}}{T}\right)^2$$

for $g_*$ between 5 and 11.

At $T=160$ GeV, $t\approx10^{-11}$ s.
:::

- **At $10^{-11}$ s** the Higgs field falls off its hill ({@ch:higgs}). At the measured mass of the Higgs boson this happens smoothly, near 160 GeV.
- **At about $10^{-5}$ s** quarks are caught into protons and neutrons ({@ch:colour}).
- **At 1 s** the weak force becomes too slow to keep turning neutrons into protons. The number of neutrons per proton freezes at about 1/6, and falls to 1/7 as neutrons decay over the next minutes. Nearly all of those end up in helium. That gives $2/(1+7) = 25\%$ of the mass, and that is what the oldest gas in the universe contains.
- **At 370,000 years** atoms form, and light can travel freely. We still see it, stretched to microwaves of 2.7 K.

That helium share is a result of quantum field theory, computed from laboratory numbers and tested on the whole universe.

## What is left over

When a kind of particle becomes too thinly spread to find partners to annihilate with, its number stays. It is called **freeze-out**. Suppose there was once a heavy, stable particle that we have not discovered. How many are left?

{{code freeze_out.py | Leftovers of the Big Bang}}

{{fig freeze wide | The number of heavy particles as the universe cools, for three annihilation rates. While they can, they follow the falling dashed line. Then they lose touch, and their number stays. The *stronger* they annihilate, the fewer are left.}}

The result hardly depends on the mass. To leave a density of 0.12, a particle must annihilate at a rate of about $2\times10^{-26}$ cm³/s, and that is about what a particle with weak-force couplings would have.

Why 0.12? Because that is measured. From the rotation of galaxies, the bending of light, and the pattern in the microwave sky, we know that there is about five times more matter than atoms can account for. We call it **dark matter**. It has mass, does not shine, and is nothing in {@fig:cast}. The coincidence above, called the WIMP miracle (for "weakly interacting massive particle"), has driven searches for forty years. The largest detectors hold tonnes of liquid xenon a mile underground. By December 2026, none had seen a convincing signal. {@ch:open} continues.

::: key
Curvature is what you find by going round a loop, for gravity as for the other forces. But gravity couples to energy, so it becomes strong at the Planck scale, and there our theories end.
:::

::: cards
Q: Why is about a quarter of the universe's ordinary matter helium?
A: When the weak force froze out, and after some decays, one neutron per seven protons was left. Nearly all neutrons were bound into helium: 2/(1+7) = 25%.
Q: What is freeze-out?
A: A particle species stops annihilating when expansion has thinned it so much that partners no longer meet. Its number then stays.
Q: Does a stronger annihilation rate leave more or fewer relics?
A: Fewer, roughly in inverse proportion.
Q: What do we know about dark matter?
A: It has mass and does not shine; there is about five times as much as ordinary matter; no known particle fits.
:::

::: problems
P: Compare electric and gravitational forces between two protons.
S: Electric: $\alpha=1/137$. Gravity: $(m_p/M_P)^2=(0.938/1.22\times10^{19})^2=5.9\times10^{-39}$. The ratio is $1.2\times10^{36}$, at any distance, since both fall as $1/r^2$.
P: A triangle on the Earth goes from the pole down to the equator, a quarter of the way round, and back. By how much does a carried arrow turn? What is the general rule?
S: All corners are 90°, so the sum is 270°, 90° more than on a flat sheet: the arrow turns by 90°. The triangle covers one eighth of the ball, $\tfrac{4\pi R^2}8=\tfrac\pi2R^2$. In general the angle is area × curvature, with curvature $1/R^2$. Compare {@eq:F}: angle = charge × field × area.
P: What is the Hawking temperature of a black hole with the mass of the Sun ($2\times10^{30}$ kg)? Will it shrink today?
S: $T=\hbar c^3/8\pi GMk = 6.2\times10^{-8}$ K. The microwave sky is at 2.7 K, so the hole takes in more than it gives off, and grows. It will shrink only when the universe has become colder than the hole.
P: Suppose the neutron lived only 60 s. What would the helium share be? (Freeze-out at 1/6; nuclei form after about 200 s.)
S: The neutrons fall by $\e^{-200/60}=0.036$. Out of 7 particles with 1 neutron, 0.036 neutrons are left per 6.96 protons, so 0.0051 per proton, and helium makes up about $2\times0.036/7=1\%$. Stars would start from nearly pure hydrogen. The actual lifetime, 878 s, comes from the weak coupling and the small mass difference between $u$ and $d$.
:::
