---
id: loops
n: 8
part: Fields
title: Loops, and why strengths change
lede: Particles stir the vacuum, and the vacuum answers. Sums over the smallest ripples come out infinite, until you ask only what can be measured. Then every "constant" depends on how closely you look.
---

Drop a charged ball into salt water. Ions of the opposite sign crowd round it. From afar, its charge looks smaller than it is. Go closer, inside the crowd, and it looks bigger.

The vacuum does the same.

## Loops

In {@fig:orders}, some drawings contain closed loops. In a loop, the momentum going round is not fixed by the particles outside, so by the rules of {@ch:forces} we add up arrows for *all* of its values.

{{fig loops wide | The three basic loops of electricity. Left: a photon briefly becomes an electron and a positron. Middle: an electron meets its own photon. Right: the corner itself is changed. The momentum k round each loop can take any value.}}

And that sum is infinite. Every fluctuation, however small and quick, takes part, and there is no smallest one. In the 1930s this looked like the end of quantum field theory.

The way out begins with an honest question. We *do not know* what happens at distances of $10^{-30}$ m. So let us stop the sum at some large energy $\Lambda$, the **cutoff**, admit our ignorance, and see how much depends on it.

For the left loop, the effect on the charge is

$$\frac{1}{\alpha_{\text{seen}}} = \frac{1}{\alpha_{\text{bare}}} + \frac{2}{3\pi}\ln\frac{\Lambda}{m}.$$

The cutoff appears only in a logarithm, which hardly grows at all. And neither $\alpha_{\text{bare}}$ nor $\Lambda$ can be measured. What can be measured is $\alpha$ at two different distances. Subtract, and the cutoff is gone:

$$\frac{1}{\alpha(Q)} = \frac{1}{\alpha(m)} - \frac{2}{3\pi}\ln\frac{Q}{m}.$$ {#eq:runem}

Here $Q$ is the energy at which you look, well above $m$. This is **renormalisation**: write predictions in terms of measured things, and what you do not know drops out.

::: key
Physics at one scale does not need to know the details at much smaller scales. What the details do is change a few numbers, and those we measure.
:::

## The charge that grows

{@eq:runem} says that $1/\alpha$ falls as $Q$ rises. The closer you look, the stronger the electron's charge. The reason is the salt water: electron–positron pairs in the vacuum turn their positive ends to the electron and hide part of it.

{{fig screen wide | Left: pairs in the vacuum line up round a charge and hide some of it (a sketch). Right: the strength of electricity against the energy at which it is probed, from the loops of electron, muon and tau alone. Each particle joins in only above its own mass.}}

It has been measured. At rest $\alpha=1/137.04$. At the energy of the Z boson it is about 1/128. The loops of electron, muon and tau account for half of the change, and quarks for the other half.

{{code running.py | Strengths at different energies}}

Look at the strong force: **it goes the other way.** From 0.31 at the mass of the tau, it falls to 0.07 at 10 TeV. Quarks feel each other *less* when they are close. Something in the strong force does the opposite of hiding. That is for {@ch:colour}.

::: cards
Q: What is renormalisation?
A: Writing predictions in terms of measured quantities, so that the unknown physics at very small distances drops out.
Q: How does the strength of electricity change with energy, and why?
A: It grows (1/137 at rest, about 1/128 at the Z mass). Virtual pairs screen the charge, and at high energy you probe inside the screen.
Q: How does the strong coupling change with energy?
A: It falls: about 0.31 at 1.8 GeV, 0.118 at the Z mass, 0.09 at 1 TeV.
:::

## The best number in physics

The right-hand loop of {@fig:loops} changes how an electron answers a magnetic field. Dirac's equation gave $g=2$. In 1948 Julian Schwinger worked out the loop. The infinities all cancel, and leave a clean number:

$$a = \frac{g-2}{2} = \frac{\alpha}{2\pi} = 0.00116.$$ {#eq:schwinger}

::: math How the loop gives α/2π
The full calculation takes pages, but its end is short. The loop has three propagators. Feynman's trick combines them into one, at the price of a sum over weights $x+y+z=1$ that say how much each counts. After doing the sum over loop momentum, the part that changes the magnetic moment is finite:

$$a = \frac{\alpha}{2\pi}\int_0^1\!\dd z\int_0^{1-z}\!\dd y\ \frac{2m^2\,z(1-z)}{m^2(1-z)^2},$$

where $z$ belongs to the photon. The mass cancels. The $y$ sum gives a factor $(1-z)$, which cancels as well, and

$$a = \frac{\alpha}{2\pi}\int_0^1 2z\,\dd z = \frac{\alpha}{2\pi} .$$

So the answer is the same for electron and muon. They differ only in later terms, where heavier particles go round the loops.
:::

Experiment has gone far beyond this. For the electron, $a = 0.001\,159\,652\,180\,59(13)$, the number in brackets being the uncertainty of the last digits, and theory, with diagrams of up to five loops, agrees to about one part in a million million of $g$. For the muon, heavier and so more sensitive to unknown particles, the final result of the experiment at Fermilab came in June 2025.

{{fig gminus wide | The muon's magnetism. Bars from the bottom: what each kind of loop adds, on a scale of factors of ten. At the foot: the measured value and the 2025 prediction, on a magnified scale. They agree, within the uncertainty of the prediction.}}

For years the measurement seemed to disagree with theory, and many hoped for new particles. The trouble is that quarks and gluons go round the loops too, and those are hard to calculate. In 2025 the theory was updated with large computer simulations of the kind in {@ch:colour}. As of December 2026, the difference is $(38\pm63)\times10^{-11}$: none. But two ways to find the quark part still disagree with each other, and that is not understood.

## Zooming out

Kenneth Wilson turned this chapter's idea into a way to think about everything. Take a system with detail at all scales. Blur it a little, by averaging small blocks. Then shrink the picture and compare with the original. The laws that govern the blurred picture have the same form, with slightly different numbers. Repeat. The numbers *flow*.

{{fig blocks wide | Simulated: tiny magnets, each pointing up or down (the two shades), at three temperatures. Each step to the right replaces blocks of 3 by 3 by their majority. Below a special temperature the picture flows to one colour. Above it, to noise. Exactly at it, every step looks the same.}}

Under this flow, almost everything about the small-scale laws is forgotten. A few numbers grow or stay: they are called **relevant** and **marginal**. The rest shrink away, and are **irrelevant**. That is why water and magnets, near their special temperatures, follow the same curves. And it is why we can do physics at all: chemists need not know about quarks.

::: math Which terms survive? Count the units
With $\hbar=c=1$ the action is a pure number, and $\dd^4x$ has units of energy$^{-4}$, so each term of $\mathcal L$ must have units of energy$^4$. From $\tfrac12(\partial\phi)^2$, a boson field has units of energy$^1$. From $\bar\psi\gamma\partial\psi$, a fermion field has energy$^{3/2}$. A term made of fields and derivatives with total units $d$ therefore needs a coefficient

$$\frac{c}{\Lambda^{\,d-4}},$$

where $\Lambda$ is the scale of the physics behind it, and $c$ is a pure number. At an energy $E$, its effect is of order $(E/\Lambda)^{d-4}$.

- $d<4$: *relevant*, grows at low energy. Example: a mass, $\phi^2$.
- $d=4$: *marginal*, runs as a logarithm. Examples: $\phi^4$, and all gauge couplings.
- $d>4$: *irrelevant*, fades. Example: four fermions, $d=6$, with $1/\Lambda^2 = G_F$. That is Fermi's theory, {@eq:fermi}, fading at low energy just as it should.

So at low energies *any* theory looks like one with only terms of $d\le4$. Physicists once demanded that a good theory have only such terms ("renormalisable"). Wilson's view explains why the world looks that way: the other terms are there, but too small to see. The Standard Model is what is left after zooming out.
:::

A theory used in this spirit, valid up to a scale $\Lambda$ and honest about it, is an **effective field theory**. All our theories are of this kind.

{{widget unify | The strengths of the three forces, drawn as 1/α against energy. Straight lines, because that is what logarithms do. Add new particles at a mass of your choice. Can you make the three lines meet? | unify-p | The three forces extrapolated far beyond any experiment. Left: with only the known particles, the lines nearly meet, but miss. Right: with a partner for each known particle at about 1 TeV, they meet at 10¹⁶ GeV. No such partner had been found by December 2026.}}

The three strengths drift towards each other at enormous energies. That may be a coincidence, or the best hint we have that the three forces are one. {@ch:open} returns to it.

::: cards
Q: What did Schwinger's one-loop calculation give for (g − 2)/2?
A: α/2π = 0.00116, the same for electron and muon.
Q: What does the renormalisation group do?
A: It blurs out small-scale detail step by step and follows how the numbers in the laws change.
Q: How strongly does a term with units of energy^d in the Lagrangian act at energy E, far below its scale Λ?
A: As (E/Λ)^(d−4). For d > 4 it fades at low energy.
Q: What is an effective field theory?
A: A theory that is valid up to some energy and absorbs what lies beyond in a few measured numbers.
:::

::: problems
P: Use {@eq:runem} with only the electron's loop. At what energy would $1/\alpha$ reach zero? Should we worry?
S: $\ln(Q/m) = 137\times3\pi/2 = 646$, so $Q = m\,\e^{646}\approx10^{277}$ GeV. That is far beyond the energy at which gravity becomes strong, $10^{19}$ GeV, and other particles change the running long before. The formula tells you that electricity alone is not a complete theory. It is an effective one.
P: Neutrino masses can come from a term with two lepton fields and two Higgs fields. What are its units, and how does its effect scale?
S: $2\times\tfrac32+2\times1 = 5$, so the coefficient is $c/\Lambda$. It is the *only* possible term with $d=5$ in the Standard Model, so the first sign of new physics would be tiny neutrino masses. Those were found in 1998. {@ch:flavour} estimates $\Lambda$.
P: How large is $\alpha/2\pi$ compared with the measured $a$ of the electron? What size do you expect for the next correction?
S: $\alpha/2\pi = 0.00116141$ against $0.00115965$: they differ by $1.8\times10^{-6}$. The next term should be about $(\alpha/\pi)^2 = 5.4\times10^{-6}$ times a number of order 1. The true coefficient is $-0.33$.
P: In {@fig:blocks} you start a little above the special temperature. Describe what you see as you zoom out.
S: At first, it looks like the critical picture, with patches of all sizes. After some steps, patches larger than a certain size are missing, and it turns to noise. The closer you start to the special temperature, the more steps this takes. The number of steps measures the size of the largest patches.
:::
