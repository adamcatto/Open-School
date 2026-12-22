---
id: start
n: -
part: Before you begin
title: How to read this booklet
lede: Sixteen chapters, four parts, one idea at a time. Read them in order the first time.
---

Take anything apart, a leaf, a coin, your own hand, and keep going. After a few steps you stop finding *things* and start finding *ripples*, spread through fields that fill all of space. This booklet explains what that sentence means, how we know, and why the ripples obey the laws they do.

The path has four parts. **The rules** covers four ideas that everything else is written in: relativity, least action, and quantum amplitudes, after a first look at what there is. **Fields** puts them together, and particles, forces and antimatter fall out. **Gauge theory** asks one odd question, "what if every point in space could choose its own conventions?", and gets electricity, the nuclear forces and the Higgs boson in reply. **The frontier** is how we test all this, and where it stops working.

## What you need

School algebra, sines and cosines, and some patience with symbols. Where calculus appears, read $\int$ as "add up all the little pieces" and $\partial_x f$ as "how fast $f$ changes as you step along $x$". You will need nothing else from outside. Two pieces of mathematics are built from scratch because so much depends on them: complex numbers, as little arrows, in {@ch:quantum}, and groups of rotations in {@ch:dirac} and {@ch:colour}.

## How the pages work

- The main column tells the whole story. If you read nothing else, read that.
- Notes in the margin add numbers, warnings and history.^[Like this one. On a phone they appear in the text, indented.]
- Grey boxes hold derivations. Skip them on a first pass, and come back when you want to know *why*. Together they form a graduate-level course.
- Pink boxes state an idea worth memorising.
- Listings are complete Python programs. The output under each one is what the program really printed when the booklet was built. They need `numpy`, and a few need `scipy`. The files are in the `src/code` folder next to this booklet.
- In the web edition many figures are live: move the sliders. In the printed edition the same figure shows several settings side by side.
- **Recall cards** interrupt the text soon after each idea, and **problems** end each chapter. In print, the cards wait at the end of the chapter. They look trivial. They are not: trying to recall an answer, failing, and trying again a few days later is among the most reliable ways known to remember something. The web edition schedules them for you.

When forces have a colour in a figure, it is always the same one, and always labelled as well: gold for electromagnetism, green for the weak force, red for the strong force, violet for the Higgs field. Matter is blue.

## Units you will meet

Particle physicists measure almost everything in one unit, the **electronvolt** (eV): the energy an electron gains from a one-volt battery, $1.6\times10^{-19}$ joules.

| Quantity | Unit | Feel for it |
|---|---|---|
| Energy | eV | one particle of visible light carries about 2 |
| | keV = 10³ eV | medical X-rays |
| | MeV = 10⁶ eV | radioactivity; the electron's mass is 0.511 |
| | GeV = 10⁹ eV | the proton's mass is 0.938 |
| | TeV = 10¹² eV | a mosquito in slow flight, but held by one particle |
| Length | femtometre (fm) = 10⁻¹⁵ m | the proton is a bit under 1 fm in radius |
| Area | barn = 10⁻²⁸ m² | the target area of a heavy nucleus |
| Time | 1 fm at the speed of light | $3.3\times10^{-24}$ s |

Two constants of nature turn one kind of quantity into another, so well that professionals set both to 1 and forget them. The speed of light $c$ turns times into lengths, and masses into energies. Planck's constant $\hbar$ (say "h-bar") turns energies into rates. Together they give the one conversion you will use on nearly every page:

$$\hbar c = 197.3\ \text{MeV fm}.$$ {#eq:hbarc}

So "1/(200 MeV)" is a length, about 1 fm. From {@ch:action} on we use such **natural units**, with $\hbar = c = 1$, and put the constants back when we want metres or seconds.
