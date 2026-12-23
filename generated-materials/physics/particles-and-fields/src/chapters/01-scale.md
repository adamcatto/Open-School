---
id: scale
n: 1
part: The rules
title: What is everything made of?
lede: To see something small you must hit it with something smaller, and that takes energy. A century of hitting things harder has left a short list of pieces.
---

In 1909 Hans Geiger and Ernest Marsden, working in Ernest Rutherford's laboratory, fired **alpha particles**, small, fast, heavy scraps of radioactive atoms, at thin metal leaf. Nearly all went straight through. Now and then, one came *back*.

Atoms were then thought to be soft balls of positive charge with electrons stuck in them like fruit in a pudding. A pudding cannot throw back a bullet. Something in the atom had to be small, hard and heavy.

{{fig rutherford wide | Computed paths of alpha particles past a gold atom. Left: if the charge filled the whole atom, nothing would be turned back. Right: with the same charge in a nucleus, close shots turn sharply. The left picture is 3,000 times wider than the right one.}}

{@fig:rutherford} shows both possibilities, and you can compute them yourself. The program knows only that like charges repel.

{{code rutherford.py | Pudding or nucleus?}}

The pudding atom never turns an alpha by more than about a hundredth of a degree. The nucleus throws back every alpha aimed within 15 fm. Those are rare, one in 62,000 for this foil, because the nucleus is so small. If the atom were a stadium 100 m in radius, its nucleus would be a pea of radius 5 mm in the middle, and everything in between would be nearly empty.

This one experiment is the pattern for all of particle physics. **Throw something at the unknown, watch the angles / what changes, and work out / reverse engineer what must be inside.**

{{widget scatter | Shoot at a hidden charge. Change its size and the energy of the beam, and watch the angles. When does a hard centre start to look like a soft one? | scatter-p | The same beam and charge, for three sizes of the ball of charge. A small target throws some particles back. A large one only nudges them. The angles tell you the size without ever seeing the target.}}

## Why small needs energy

Why not just use a better microscope? Because light is a wave, and a wave ignores things much smaller than its wavelength.

{{fig probe wide | A wave meeting a hard disc, computed. Left: the wavelength is much longer than the disc, and the wave closes up behind it almost as if nothing were there. Right: a short wavelength casts a shadow, so it can report the disc's shape.}}

Green light has a wavelength of 500 nm, thousands of times wider than an atom. In {@ch:quantum} we will see that *everything* travels as a wave, and that its wavelength shrinks as its momentum $p$ grows. The finest detail a probe can show is about

$$d \approx \frac{\hbar}{p} \approx \frac{\hbar c}{E} = \frac{197\ \text{MeV fm}}{E},$$ {#eq:probe}

where the second step holds when the probe moves at nearly the speed of light.

::: key
Small distances mean high energies. To see details of size $d$ you need a probe of energy about $\hbar c/d$. An accelerator is a microscope.
:::

To see an atom ($10^{-10}$ m) takes 2 keV. To see inside a proton takes hundreds of MeV or more. The Large Hadron Collider reaches collisions of several TeV between the pieces of protons, and so distances near $10^{-19}$ m.

{{fig zoom wide | From people to the smallest distance ever probed, one factor of ten per tick, with the energy needed to see each size from the equation above. Below the dashed line, everything we know of has stopped having parts.}}

::: cards
Q: What did alpha particles bouncing back from metal foil show?
A: The atom's positive charge and nearly all its mass sit in a tiny nucleus, not spread through the atom.
Q: What energy do you need to see details of size d?
A: About ħc/d, with ħc = 197 MeV fm. Smaller details need more energy.
Q: Roughly how large is a nucleus compared with its atom?
A: A few fm against about 100,000 fm: a pea in a stadium.
:::

## The list of pieces

Follow {@fig:zoom} to its end. Atoms are nuclei with electrons round them. Nuclei are **protons** and **neutrons**. Those are bags of **quarks**, held together by **gluons**. And there, for now, it stops. Electrons and quarks have been probed down to about $10^{-19}$ m, and no size and no parts have shown up. We call such things **elementary**.

{{fig cast wide | Every elementary particle known. Matter comes in three columns that differ only in mass. The area of each disc is proportional to the mass. Dots mark particles too light to draw: the top quark weighs 340,000 times as much as the electron, and neutrinos at most a millionth of it.}}

Everything around you uses only the first column, and not all of that:

- The **up quark** has charge $+\tfrac23$ and the **down quark** $-\tfrac13$, in units where the proton has $+1$. A proton is up-up-down: $\tfrac23+\tfrac23-\tfrac13 = 1$. A neutron is up-down-down: $\tfrac23-\tfrac13-\tfrac13=0$.
- The **electron** has charge $-1$.
- The **electron neutrino** has none, and hardly touches anything. About $6\times10^{10}$ from the Sun cross your thumbnail each second.

The second and third columns are heavier copies. When they are made in collisions, they fall apart in a fraction of a second into the first. Nobody knows why there are three. When the **muon**, the heavy copy of the electron, was identified, the physicist Isidor Rabi is said to have asked who had ordered it.

Then there are the carriers of forces: the **photon** for electricity, magnetism and light; eight **gluons** for the strong force; **W** and **Z** for the weak force, which lets one kind of matter turn into another. Finally, the **Higgs boson**, found in 2012, is a ripple in the field that gives the others their masses. Gravity is not on the chart. We come to that in {@ch:gravity}.

{{fig masses wide | The masses on a scale where each step is a factor of ten. They cover at least eleven factors of ten, with a wide gap between neutrinos and everything else. The theory in this booklet accepts these numbers but does not explain them.}}

{@fig:masses} gives masses in electronvolts, a unit of energy. In a hard enough collision, energy of motion becomes the mass of new particles. That is how the heavy ones are made. But how can motion turn into matter, and how much energy does a given mass cost? Such collisions happen at nearly the speed of light, where space, time and energy do not behave as in daily life. {@ch:spacetime} finds the answer.

## Three questions

A list is not an explanation. This booklet is about three questions behind {@fig:cast}.

1. **What is a particle?** Why are all electrons *exactly* alike? The answer is in {@ch:fields}: they are ripples of one field.
2. **Where do forces come from?** The answer, in {@ch:gauge}, is the strangest idea in physics. They come from a freedom to choose conventions.
3. **Why do things have mass?** Most of yours does not come from the Higgs field at all. The masses of the three quarks in a proton add up to about 9 MeV. The proton has 938. {@ch:colour} explains the rest.

::: cards
Q: What are a proton and a neutron made of?
A: Quarks: up-up-down and up-down-down, held together by gluons.
Q: What distinguishes the three families of matter particles?
A: Only their masses (and how they mix). Charges and forces are the same.
Q: How much of the proton's mass is the mass of its quarks?
A: About 1%: 9 of 938 MeV.
:::

::: problems
P: The proton has a radius of about 0.84 fm. What energy must an electron have to see structure one tenth that size?
S: From {@eq:probe}, $E\approx 197/0.084 \approx 2{,}300$ MeV, or 2.3 GeV. Experiments that found the quarks in the late 1960s used electrons of up to about 20 GeV.
P: How close does an alpha of 7.7 MeV get to the centre of a gold nucleus ($Z=79$) when aimed straight at it? Compare with the nucleus's radius of 7 fm. What if it had 30 MeV?
S: It stops where all its energy has gone into pushing against the charge: $r = 2\times79\times1.44/7.7 = 29.5$ fm, four times the nuclear radius. So Rutherford's alphas never touched gold's nucleus, and could only say that it was smaller than about 30 fm. At 30 MeV, $r=7.6$ fm: they begin to touch, and the angles start to depart from those of a point.
P: A mosquito of 2.5 mg flies at 0.4 m/s. What is its kinetic energy in TeV? Why does it not make Higgs bosons when it hits a wall?
S: $\tfrac12(2.5\times10^{-6})(0.4)^2 = 2\times10^{-7}$ J $= 1.25$ TeV. The mosquito shares this among some $10^{20}$ atoms, so each collision has a tiny fraction of an eV. What counts is energy *per particle*, in one spot.
:::
