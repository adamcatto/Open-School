---
id: higgs
n: 11
part: Gauge theory
title: A vacuum with a direction
lede: The weak force needs heavy carriers, and gauge freedom forbids them. The way out is a field that is not zero, even in empty space.
---

By now we are in trouble twice.

The carriers of the weak force, W and Z, are heavy. But {@ch:gauge} showed that a mass for a gauge carrier is forbidden. And {@ch:dirac} noted that the weak force acts only on left-handed matter. Then left- and right-handed electrons have different charges, and the term that ties them together, {@eq:massterm}, changes under a gauge change. So the masses of electrons and quarks are forbidden as well.

The equations insist that everything is massless. The world disagrees.

The way out was found in 1964 by several people at once.^[Robert Brout and François Englert; Peter Higgs; and Gerald Guralnik, Carl Hagen and Tom Kibble.] **Leave the law alone, and change the vacuum.**

## A pencil on its tip

Stand a pencil on its tip. The situation has perfect symmetry: no direction is special. But it cannot last. The pencil falls, and lies in *some* direction. The laws have not changed. The state has picked a side.

Now do it with a field. Give the field $\phi$, an arrow of one complex number, this energy at each point:

$$V(\phi) = -\mu^2|\phi|^2+\lambda|\phi|^4 .$$ {#eq:hat}

{{fig hat wide | The energy of the Higgs field. Left: at the high temperatures of the early universe, the lowest point is in the middle, where the field is zero. Right: today the middle is a hill, and the lowest points form a ring. The field has to sit somewhere on it.}}

Zero is the top of a hill. The lowest energy is on a circle of radius $v/\sqrt2$, with $v=\mu/\sqrt\lambda$. So **empty space is filled with a field that is not zero.** You do not notice, just as a fish does not notice water: it is the same everywhere, in all directions, and at any speed.

{{widget quench | A universe cools. The field falls off its hill, in a different direction at each place. Colour and arrows show the direction. Watch for the points where all directions meet: they cannot heal except in pairs. | quench-p | Simulated cooling of a field with one phase, at four times. Patches choose different directions and merge. The dots mark vortices, points around which the direction goes through a full turn. Such knots, in three dimensions strings, may have formed in the early universe.}}

There are now two kinds of ripple. *Up the wall* of the hat costs energy: that is a particle with mass. *Around the ring* costs none: a massless particle. Any continuous symmetry that the vacuum breaks brings such a massless ripple. This is Goldstone's theorem.

{{fig modes wide | Ripples about the vacuum. Along the ring, the energy is flat, so that ripple has no mass. Up the wall, it is curved, and the curvature is the mass squared. In the Standard Model, that second ripple is the Higgs boson.}}

Nobody had seen such massless particles. For a while the idea looked dead.

::: cards
Q: What does "spontaneously broken symmetry" mean?
A: The laws have a symmetry, but the lowest-energy state does not: it has picked one of many equal options.
Q: What two kinds of ripple does the field in a hat-shaped energy have?
A: Around the ring: massless (Goldstone). Up the wall: massive (the Higgs boson).
:::

## The carrier swallows the ripple

Now add gauge freedom. The kinetic energy of the Higgs field uses the covariant derivative, $|D_\mu\phi|^2$, with $D_\mu = \partial_\mu-\i gA_\mu$. Put in the vacuum value $\phi=v/\sqrt2$, constant everywhere:

$$|D_\mu\phi|^2\ \to\ \tfrac12g^2v^2A_\mu A^\mu .$$ {#eq:eaten}

**That is a mass term for the carrier**, with $m=gv$. Nobody put it in by hand. The law still has full gauge freedom. The carrier drags through a field that fills space, and moves as if it were heavy.

And the massless ripple? Going round the ring means changing the phase of $\phi$ from place to place. But the phase is a free choice! Choose it to be zero everywhere, and the ripple is gone. It has not vanished: a massive carrier has three polarisations and a massless one two ({@ch:gauge}). The third one *is* the old ripple. Physicists say that the carrier has eaten it.

Something like it goes on in every superconductor. The electron pairs in it form a field with a fixed phase. Inside, photons act as if they had mass, and that is why a superconductor pushes out magnetic fields.

::: key
The Higgs field is not zero in empty space. Carriers that it touches become heavy. The laws keep their gauge freedom, and the vacuum hides it.
:::

## Weak and electric are one

In the real world the Higgs field has *two* complex components, and the gauge freedom is SU(2) × U(1). SU(2) turns the two components into each other. It has three carriers, $W^1,W^2,W^3$, with strength $g$. U(1) turns both by a common phase, and has one, $B$, with strength $g'$. This is the **electroweak** theory of Sheldon Glashow, Abdus Salam and Steven Weinberg.

The vacuum picks a direction, by convention $\phi = (0, v/\sqrt2)$. Which of the four carriers feel it? Compute how each tries to turn the vacuum.

{{code higgs.py | Masses from a direction}}

Three get a mass. One mixture of $W^3$ and $B$ leaves the vacuum untouched: its generator gives exactly zero. It stays massless. **It is the photon.** Electric charge is whatever does not disturb the vacuum.

{{fig mixing wide | The photon and the Z boson are the W³ and B fields, seen along turned axes. The angle of 28.8° is set by the ratio of two couplings. One measured angle gives both the strength of electricity and the ratio of the W and Z masses.}}

$$\begin{gathered}m_W = \tfrac12gv,\qquad m_Z = \frac{m_W}{\cos\theta_W},\\[3pt] e = g\sin\theta_W,\qquad \tan\theta_W = \frac{g'}{g}.\end{gathered}$$ {#eq:wz}

These are predictions. The value $v=246.22$ GeV follows from the lifetime of the muon, through $G_F = 1/\sqrt2v^2$. The angle comes from the way neutrinos scatter. Then the masses are fixed. Our simple calculation gives 80.2 and 91.5 GeV. In 1983 both particles were found at CERN. Measured: 80.36 and 91.19 GeV. The small differences are the loops of {@ch:loops}, and when these are added, theory and experiment agree.

::: math Counting to twelve
Before: a Higgs field with $2\times2=4$ real components, and four massless carriers with two polarisations each: $4+8=12$. After: three heavy carriers with three polarisations each, one photon with two, and one Higgs boson: $9+2+1=12$. Three of the four components of the Higgs field have become the third polarisations of W⁺, W⁻ and Z. The fourth is the particle found in 2012.

Write $\phi=(0,(v+h)/\sqrt2)$. The potential becomes $V=\lambda v^2h^2+\lambda vh^3+\tfrac\lambda4h^4$, so $m_h^2=2\lambda v^2$. The measured $m_h=125.13$ GeV gives $\lambda=0.129$. The $h^3$ and $h^4$ terms say that Higgs bosons act on each other, with strengths now fixed. That is still to be tested.
:::

::: cards
Q: How does a gauge carrier get a mass from the Higgs field?
A: The kinetic term |Dφ|² with a constant φ = v/√2 contains ½g²v²A², a mass term, with m = gv. (For the W it is ½gv.)
Q: What happens to the massless ripple around the ring in a gauge theory?
A: It becomes the third polarisation of the now massive carrier.
Q: Why does the photon stay massless?
A: Its generator, electric charge, leaves the vacuum's direction unchanged.
Q: How are the masses of W and Z related?
A: m_W = m_Z cos θ_W.
:::

## Masses for matter

The Higgs field has just the right charges to join a left-handed and a right-handed particle of matter into a combination that is allowed: $-y\,\bar\psi_L\phi\,\psi_R+\dots$ Put in the vacuum, and it becomes {@eq:massterm} with

$$m = \frac{y\,v}{\sqrt2}.$$ {#eq:yukawamass}

The number $y$ is how strongly that kind of particle feels the Higgs field. For the top quark it is 0.99, for the electron 0.000003. The theory does not say why.

But it makes a sharp prediction. Replace $v$ by $v+h$, and each particle's coupling to the Higgs *boson* is proportional to its mass.

{{fig couplings wide | The predicted strength with which each particle couples to the Higgs boson, against its mass. One straight line, over a factor of 340,000 in mass. As of 2026, experiments at the LHC have tested it for W, Z, t, b, τ and, less precisely, µ, and found no departure.}}

So a Higgs boson is most often made through top quarks, and falls apart into the heaviest things it can afford. The Standard Model gives 58% to a pair of bottom quarks, 21% to W pairs, 6% to taus. Only 0.23% goes to two photons, through a loop, but photons are so easy to measure that this is how it was found.

## What it is not

Popular accounts say that the Higgs field is like honey that slows things down. Honey takes away energy. The Higgs field does not: an electron moving through empty space at constant speed keeps it for ever. A better picture is the one of {@ch:dirac}. A massless electron is left- or right-handed for ever. The Higgs field lets it flip. The more it flips, the more it behaves like something that can sit still, and *that* is mass.

And remember {@ch:colour}. The Higgs field gives mass to elementary particles. It gives you about 1% of your weight. Yet without it, electrons would be massless, atoms would have no size, and there would be nobody to weigh.

::: cards
Q: How is the mass of a matter particle related to the Higgs field?
A: m = yv/√2, where y is the strength with which it couples to the Higgs field.
Q: What does the theory predict about the Higgs boson's coupling to different particles?
A: It is proportional to their mass (mass squared for W and Z in the usual convention).
:::

::: problems
P: Find the minimum of {@eq:hat} and the depth of the valley. With $v=246$ GeV and $\lambda=0.129$, how much energy per volume is that, compared with nuclear matter (about 0.15 GeV per fm³)?
S: $\dd V/\dd|\phi|^2 = -\mu^2+2\lambda|\phi|^2=0$, so $|\phi|^2=\mu^2/2\lambda=v^2/2$. The depth is $\mu^4/4\lambda=\lambda v^4/4 = 1.2\times10^8$ GeV⁴. With $1\ \text{GeV}^3=1/(0.1973\ \text{fm})^3=130\ \text{fm}^{-3}$, it is $1.5\times10^{10}$ GeV/fm³, a hundred thousand million times nuclear matter. That such a number does not show up as gravity is one of the puzzles of {@ch:open}.
P: From $G_F=1.16638\times10^{-5}$ GeV⁻², compute $v$.
S: $v=(\sqrt2\,G_F)^{-1/2} = (1.6495\times10^{-5})^{-1/2} = 246.2$ GeV.
P: The top quark's $y$ is close to 1. How heavy would an electron with $y=1$ be, and how large the hydrogen atom?
S: $m=246.2/\sqrt2=174$ GeV, 340,000 times as heavy as now. The size of an atom goes as $1/m$ ({@eq:atom}), so it would be $1.6\times10^{-16}$ m, smaller than the proton. There would be no chemistry.
P: A superconductor expels magnetic fields except in a thin layer about 50 nm deep. What mass does the photon have inside?
S: $m=\hbar c/\ell=197\ \text{eV nm}/50\ \text{nm}=4$ eV. The same mechanism as for the W, at 1/20,000,000,000 of the energy.
:::
