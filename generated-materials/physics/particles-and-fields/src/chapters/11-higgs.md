---
id: higgs
n: 11
part: Gauge theory
title: A vacuum with a direction
lede: The weak force needs heavy carriers, and gauge freedom forbids them. The way out is a field that is not zero, even in empty space.
---

{@ch:gauge} ended its account of the photon with a rule: the carrier of a gauge force can have no mass. For the photon that is a success. For the weak force it looks like a disaster. Its carriers, the W and the Z, are among the heaviest particles we know. And {@ch:dirac} left a second debt of the same kind: the weak force treats left-handed and right-handed electrons differently, and then the electron can have no mass either.

So our equations say that nearly everything should be massless, and the world disagrees. This chapter finds out how both can be right. The laws do forbid these masses. But particles do not live in the laws alone. They live in empty space, and **empty space is not empty: a field fills it, with the same value everywhere.** Carriers and matter that touch this field behave as if they were heavy.

The field is called the **Higgs field**. The idea was published in 1964 by several people at once.^[Robert Brout and François Englert; Peter Higgs; and Gerald Guralnik, Carl Hagen and Tom Kibble.] We shall build it from two things that you know: the tie of {@ch:fields}, which pulls a field to zero, and the links of {@ch:gauge}, which compare arrows.

## The masses that are not allowed

Why should the weak force be a gauge force at all? Look at what it does. When a neutron decays, a W turns a down quark into an up quark, and makes an electron together with an antineutrino. It always works on pairs: down and up, electron and neutrino. That looks like the colour of {@ch:colour}, with two instead of three. Put the neutrino and the electron into one arrow with two components, and let each point choose its own axes for them. The links between the points must then be able to mix the two components, and a link that turns a neutrino into an electron is just what a W does. The recipe also explains why the W acts on quarks with the same strength as on electrons: there is one coupling for everything that has the two components.

But the recipe has no room for a mass. Recall why the photon has none. A mass would be a tie that pulls the angle on each link towards zero. Yet somebody can reset the zero at one end of the link, and the angle changes while nothing real does. So "the angle zero" means nothing, and nothing can be tied to it. The same holds for the links of the weak force. And still the W weighs 80.4 GeV, as much as a whole atom of rubidium or strontium. {@ch:forces} showed what this does: the force reaches only 0.0025 fm, and this is why it is weak.

Could we write the mass in by hand, and accept that the freedom is lost? People tried. But the freedom is what keeps the theory from contradicting itself. With masses put in by hand, the chance that two W bosons bounce off each other grows with the square of their energy. At about 1,200 GeV it would pass what a probability can be. A theory that gives a chance of more than 1 has stopped making sense.

So we want to keep the law as it is, and still have heavy carriers. Is there anything else that can be changed? There is: the state that the world is in.

## A law without a direction, a state with one

Stand a pencil on its tip. Nothing in the laws of nature prefers one direction of the table over another. While the pencil stands, the situation has no preferred direction either. But it cannot last. The pencil falls, and then it lies in *some* direction. Nobody changed the law. The state has picked a side.

Physicists call this a **spontaneously broken symmetry**. The name is a little unlucky, because the symmetry of the law is not broken at all. It has only become hard to see for somebody who lives next to the fallen pencil, and who finds that one direction of the table is special.

### A tie that pushes

Can a field do the same? In {@ch:fields}, the tie pulled the field back to zero, and the stiffness of the tie was the square of the mass. So the lowest state was the field at zero. Now turn the tie round, and let it *push* the field away from zero, harder and harder the further it gets. That alone would never end. So add a second pull that takes over at large values and holds the field back.

Take easy numbers. Let $R$ be the value of the field. The tie pushes outwards with $4R$, and the second pull draws inwards with $R^3$. The energy that belongs to these pulls is $-2R^2+\tfrac14R^4$.

| Value $R$ | Pull of the tie | Second pull | Together | Energy |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 4 outwards | 1 inwards | 3 outwards | −1.75 |
| **2** | 8 outwards | 8 inwards | **0** | **−4** |
| 3 | 12 outwards | 27 inwards | 15 inwards | 2.25 |

At $R=0$ there is no pull, but the field stands there like the pencil on its tip. The smallest nudge sends it outwards. It comes to rest at $R=2$, where the two pulls balance and the energy is lowest. **The state of lowest energy, which is what we call the vacuum, is one in which the field is not zero.**

Now give the field a direction as well. Let it be an arrow like that of the electron, with a length $R$ and an angle, and let the energy depend only on the length. This is the law without a preferred direction. The curve becomes a surface: turn it round its middle, and you get the shape of a hat with a dent in the top.

{{fig hat wide | The energy of a Higgs field with two components. Left: at the high temperatures of the early universe, the lowest point is in the middle, where the field is zero. Right: today the middle is a hill, and the lowest points form a ring. The field has to sit somewhere on it.}}

All points of the ring have the same energy. The field must sit at one of them, and which one is an accident. In letters, with $|\phi|=R/\sqrt2$ for the length of the arrow,^[The $\sqrt2$ is a convention. It makes each of the two components of $\phi$ count like an ordinary field with the usual ½ in front of its kinetic energy.] the energy at each point is

$$V(\phi) = -\mu^2|\phi|^2+\lambda|\phi|^4 .$$ {#eq:hat}

The first term is the tie that pushes, and the second is the pull that wins in the end. Our numbers were $\mu^2=4$ and $\lambda=1$. In general the balance is at $R=v$, with

$$v=\frac{\mu}{\sqrt\lambda},$$

so $v=2$ in our case. For the Higgs field of the real world, $v$ is 246 GeV. (The value of a field is measured in units of energy here. We shall see below how this number is known.)

Why just these two terms? By the counting in {@ch:loops}, terms with higher powers fade away at the energies that we can reach, and terms that are not the same in all directions are forbidden by the symmetry. So these two are all that is left. But why does the tie push for this field, when it pulls for others? Nobody knows. The sign is put in because the world looks that way.

Now try it yourself. The figure starts with the numbers of the table. Read off the pull at 1, 2 and 3. Then move the tie from −4 up to +4, and press "Let it roll" at each step. What happens to the lowest point?

{{widget roll | The energy of a field with two components, as a slice through the middle (left) and from above (right). Move the field along the slice and read the pull. Then change the tie from pushing to pulling, and let the field roll. | roll-p | The energy along a slice through the middle, for a tie that pulls in, for none, and for one that pushes out. Only in the last case is the lowest point away from zero. The curve has the same form on both sides, but the field has to choose one.}}

As long as the tie pushes, the lowest point is away from zero, and it comes closer as the push gets weaker. From 0 upwards it sits at zero. This is roughly what happened when the universe cooled. In a hot universe, all the other particles keep jostling the field, and this acts like an extra tie that pulls in. Above a temperature of about 160 GeV it won, and the field was zero. Below, the field moved out ({@ch:gravity}).

### The same direction everywhere?

Neighbouring points are joined by the springs of {@ch:fields}, and these cost energy wherever the field changes from place to place. So the cheapest state has the same arrow at all points, with the same length and the same direction. But when a universe cools, far-away places cannot agree on a direction in advance. Each begins to roll by itself.

{{widget quench | A universe cools. The field falls off its hill, in a different direction at each place. Colour and arrows show the direction. Watch for the points where all directions meet: they cannot heal except in pairs. | quench-p | Simulated cooling of a field with one phase, at four times. Patches choose different directions and merge. The dots mark knots, points around which the direction goes through a full turn. They vanish only in pairs.}}

Patches with one direction form, and then they grow and merge, as the springs pull neighbours into line. In a few places this fails. Walk round one of the marked points, and the arrow makes one full turn. No small change can undo that, just as you cannot take a rubber band off a closed ring. In the middle of such a **knot** the field is stuck on top of the hill. A knot can only vanish by meeting another one that turns the opposite way. In the printed run, 42 knots are left at time 40, eight at time 140 and four at time 480. So in the end, one direction wins over ever larger regions.

Knots of this kind are seen in superconductors. The real Higgs field has more than two components, as we shall see, and then a loop of directions can always slip off, like a rubber band from a ball. So it leaves no lasting knots.

### Why do we not notice?

A field with a value of 246 GeV at every point sounds like something that you would feel. There are two reasons why you do not. First, it is the same everywhere, and you notice only differences. Second, it does not tell you whether you are moving. Air does: run, and you feel a wind. But the value of this field is a plain number like a mass, and not something that streams in some direction. By {@ch:spacetime}, observers in motion disagree on lengths, times and momenta. They do not disagree on such a number, so for all of them it is 246 GeV, and nobody can use it to find out who is at rest.

The way to notice the field is through what it does to the particles in it. That is the rest of this chapter.

::: cards
Q: What does "spontaneously broken symmetry" mean?
A: The laws have a symmetry, but the lowest-energy state does not: it has picked one of many equal options.
Q: What has to happen to the tie of a field for the vacuum value to be different from zero?
A: It must push the field away from zero. A second pull, stronger at large values, then stops it at some distance.
Q: The tie pushes with 9R and the second pull is R³. At which value does the field rest?
A: At R = 3, where 9R = R³.
Q: Why does the filled vacuum not show who is moving?
A: The value of the Higgs field is a plain number, and all observers find the same one. It does not stream past anybody like air.
:::

## Two kinds of ripple

Particles are ripples of fields. What are the ripples of a field that rests on the ring? There are two directions in which it can be moved, and they are very different.

**Up the wall.** Make the arrow a little longer or shorter. In our numbers, at $R=1.9$ the pull is $4\times1.9-1.9^3=0.74$ outwards, and at $R=2.1$ it is 0.86 inwards. Both drive the field back to 2, with a strength of about 8 for each unit of distance. That is a tie, though not to zero but to the vacuum value. And we know what a tie of stiffness 8 means: a particle whose mass squared is 8. In letters the stiffness is $2\mu^2$, or $2\lambda v^2$.

**Round the ring.** Now turn the arrow a little and keep its length. All points of the ring have the same energy, so nothing pulls it back. The stiffness is zero, and so is the mass.

{{fig modes wide | Ripples about the vacuum. Up the wall, the energy is curved, and the curvature is the mass squared. In the Standard Model, that ripple is the Higgs boson. Round the ring, the energy is flat, so that ripple has no mass.}}

The live figure above shows both numbers, as the stiffness for a change of length and for a change of direction. For a tie of +4 the two stiffnesses are equal, 4 and 4. Around zero all directions are alike, and there are two particles of the same mass. For −4 they are 8 and 0.

The massless ripple does not depend on the details. If a law has a symmetry that can be changed by a small amount, such as a turn by a small angle, and the vacuum picks one direction, then a small turn leads from one vacuum to another with the same energy. So there must be a ripple that costs nothing when it is long enough. This is **Goldstone's theorem**, after Jeffrey Goldstone. A magnet shows it at work. In a piece of iron, countless tiny magnets have lined up in some direction, although the laws prefer none. Long, slow waves in that direction run through the iron, and the longer the wave, the less energy it takes.

But particles without mass are easy to make, and no particle of this kind had been seen. So the idea looked useless for particle physics. We gained a vacuum with a direction, and got a massless particle that does not exist. Together with the massless carriers, that made two kinds of unwanted particles.

The discovery of 1964 was that the two problems solve each other.

::: cards
Q: What two kinds of ripple does the field in a hat-shaped energy have?
A: Around the ring: massless (Goldstone). Up the wall: massive (the Higgs boson).
Q: How do you read the mass of a ripple off the shape of the energy?
A: The curvature of the energy in that direction is the stiffness of the tie, and that is the mass squared.
Q: What does Goldstone's theorem say?
A: If the vacuum picks one of many directions that a symmetry connects continuously, there is a ripple without mass.
:::

## The vacuum tells a link what zero means

So far the arrow $\phi$ was a field like any other. Now let it have a charge, so that each point may choose its own zero for the arrow's angle. Then we need links, and the energy of neighbours that disagree is not the difference of their arrows but the *difference minus the link*, as in {@ch:gauge}.

Take three points in a row. The vacuum has the same arrow at each, and we choose the zeros so that it reads 0° everywhere. Let there be a carrier on the links, with angles of 30° and 10°. Then let the second point reset its zero by 90° and the third by −30°.

| | Arrows | Links | Difference minus link |
|---|---|---|---|
| At first | 0°, 0°, 0° | 30°, 10° | **−30°, −10°** |
| After the resets | 0°, 90°, −30° | 120°, −110° | **−30°, −10°** |

Look at the links alone. A tie that pulled them towards 0° would cost little in the first line and a great deal in the second, although both describe the same situation. That was the reason why it is forbidden. Now look at the last column. It is the same in both lines, so a cost that depends on it is allowed. And there *is* such a cost, since it is what the springs between neighbouring arrows charge for a mismatch.

So the links have a tie after all. It does not pull each link towards the angle zero, which would mean nothing. **It pulls each link towards the angle that fits the arrows of the vacuum at its two ends.** An empty vacuum offers nothing to compare a link with. A vacuum full of arrows does. The rule of {@ch:gauge} is not broken anywhere, since every point is still free to choose its zero.

How stiff is this tie? Two arrows of length $v$ that differ by a small angle have their tips apart by $v$ times that angle. The link for a step of 1 metre is $gA$, where $g$ is the strength with which the carrier acts on the arrow. So the tips are $gvA$ apart, and a spring that is stretched by $gvA$ has the energy $\tfrac12(gvA)^2$. In formulas: the kinetic energy of the Higgs field has the covariant derivative in it, $|D_\mu\phi|^2$ with $D_\mu=\partial_\mu-\i gA_\mu$. Put in the vacuum, $\phi=v/\sqrt2$ everywhere, and what is left is

$$|D_\mu\phi|^2\ \to\ \tfrac12g^2v^2A_\mu A^\mu .$$ {#eq:eaten}

Compare it with the tie of an ordinary field, $\tfrac12m^2\phi^2$. **It is a mass term for the carrier**, with

$$m=gv .$$

Try the extremes. With $v=0$ the arrows have no length, there is nothing to compare with, and the carrier is massless. With $g=0$ the carrier does not touch the field, and is massless too. The larger the value of the field, and the more strongly a carrier acts on it, the heavier the carrier is.

### Where the massless ripple went

And the unwanted particle? It was a ripple in the *direction* of the arrow, from point to point. But now each point may choose its own zero.

{{fig eaten wide | Seven neighbouring points. Upper row: a ripple round the ring, with all links at zero. Lower row: the same state, after each point has reset its zero so that its arrow reads 0°. The arrows are calm, and the ripple has moved to the links. The mismatch from point to point, which is what costs energy, is the same in both rows.}}

In the upper row the arrow turns, by 10° on the first step, 20° on the second, and so on. Let each point reset its zero so that its own arrow reads 0°. Now all arrows are alike, and the links are not zero any more. What we called a ripple of the Higgs field in one description is a ripple of the carrier in the other. There are not two things here but one.

It is a new kind of ripple for the carrier. The two polarisations of light swing across the direction of flight. A massless carrier has only these two. In the figure, the angles sit on links that point *along* the row, in the direction in which the ripple changes. This is a third polarisation, and it is just what a heavy carrier needs. A heavy particle can be at rest, and then no direction is the "direction of flight", so it must be able to swing in all three.

So the count comes out: two polarisations of a massless carrier and one massless ripple before, three polarisations of a heavy carrier after. Physicists say that the carrier has *eaten* the ripple. Both unwanted massless particles are gone.

### The same thing in a piece of metal

You can hold such a vacuum in your hand, if it is cold enough. In a **superconductor**, electrons join in pairs, and the pairs form a field with an arrow that has the same direction throughout the metal. This arrow has a charge, twice that of the electron. By the argument above, the photon must then be heavy *inside the metal*.

What would you see? {@ch:forces} gives the answer. A field with mass makes only a short dent, whose depth is $\hbar/mc$. So a magnetic field should not get into a superconductor, except for a thin layer at the surface in which it dies away. That is what happens. Such a metal pushes magnetic fields out, and a small magnet floats above it. In niobium the layer is measured to be 30 to 40 nanometres thick. {@ch:gauge} has used it already: a cover of niobium kept the field of the ring magnet away from the electrons.

The comparison is close, but not complete. In the metal, the field is made of electrons, and it is gone when the metal warms up or ends. The Higgs field fills all of space, and as far as we know it is not made of anything else.

::: key
The Higgs field is not zero in empty space. Carriers that act on it become heavy, with a mass equal to their strength times the value of the field. The laws keep their gauge freedom, and the vacuum hides it.
:::

::: cards
Q: Why may a link be tied to the arrows of the vacuum, although it may not be tied to the angle zero?
A: Difference of the arrows minus link does not change when somebody resets a zero. The angle of the link alone does.
Q: How does a gauge carrier get a mass from the Higgs field?
A: The kinetic term |Dφ|² with a constant φ = v/√2 contains ½g²v²A², a mass term, with m = gv. (For the W it is ½gv.)
Q: What happens to the massless ripple around the ring in a gauge theory?
A: It becomes the third polarisation of the now massive carrier.
Q: What does a photon inside a superconductor have in common with a W in empty space?
A: Both move through a field with a constant arrow that they act on. This gives them a mass and a short reach.
:::

## Weak and electric are one

The example with one arrow and one carrier made *everything* massive that touched the field. The real world is more subtle. The W and the Z are heavy, but the photon is not. How can the vacuum treat them so differently?

In the real world the Higgs field is itself a pair, like neutrino and electron. It has *two* arrows at each point, an upper one and a lower one. There are two kinds of freedom:

- **Mixing the two arrows**, called SU(2). It is the freedom of colour with two in place of three, and it needs three carriers, $W^1$, $W^2$ and $W^3$. The first two carry upper into lower and back. $W^3$ turns the two arrows in opposite directions. The strength is $g$.
- **Turning both arrows together**, called U(1), like the electron's arrow. It needs one carrier, $B$, which turns both the same way, with the strength $g'$. The charge that $B$ acts on is the **hypercharge** that you met in {@ch:loops}.

This is the **electroweak** theory of Sheldon Glashow, Abdus Salam and Steven Weinberg. There is no photon on the list yet, and that is on purpose.

### Which carriers disturb the vacuum?

The vacuum fills space with a fixed value of the field. We *call* the direction in which it lies "lower", so in the vacuum the upper arrow is zero and the lower one has the length $v/\sqrt2$. A carrier gets a mass if it changes this state, and stays massless if it does not. So test each of them. Take easy strengths first, $g=4$ and $g'=3$. By convention each carrier turns an arrow by half its strength.

| Carrier | Turns the upper arrow by | Turns the lower arrow by | What the vacuum notices |
|---|---|---|---|
| $W^1$, $W^2$ | (swap the two arrows, with strength 2) | | the field gets an upper part: **2** |
| $W^3$ | $+2$ | $-2$ | **2** |
| $B$ | $+1.5$ | $+1.5$ | **1.5** |

All four disturb the vacuum. But $W^3$ and $B$ turn the lower arrow in *opposite* directions. So let both act at once, in amounts such that the two turns cancel. That takes more of $B$, since it is the weaker one: 0.6 of $W^3$ and 0.8 of $B$. (The squares add up to 1, as they must for a mixture of one unit in all.)

- **Lower arrow:** $0.6\times(-2)+0.8\times1.5=0$. The vacuum notices nothing. **This mixture stays massless. It is the photon.**
- **Upper arrow:** $0.6\times2+0.8\times1.5=2.4$. The photon does act on particles, only not on the vacuum.

The other mixture, at right angles to it, is 0.8 of $W^3$ and $-0.6$ of $B$. Here the two turns of the lower arrow add up: $0.8\times(-2)-0.6\times1.5=-2.5$. **It gets the largest mass of all, and it is the Z.** So the masses of photon, W and Z are in the ratio 0 to 2 to 2.5.

With the real strengths, $g=0.65$ and $g'=0.36$, no such round numbers come out, but you can find the mixtures by hand. Start with pure $W^3$, at 90°. Turn the mixture until the vacuum no longer notices it. Then look for the place where it notices most.

{{widget compass | Choose a mixture of the carriers B and W³, with the measured strengths. The curve shows the mass that the vacuum would give it. Find the mixture that has none, and the one that has the most. | compass-p | The mass that the vacuum gives to each mixture of the carriers B and W³, with the measured strengths. At 28.8° the two turns of the vacuum's arrow cancel. A quarter turn further they add up. These two mixtures are the photon and the Z.}}

You should end at 28.8° and, a quarter turn further, at 118.8°. (The slider moves in steps of 0.2°, so a rest of 0.1 GeV may be left.) At 28.8° the mixture turns the vacuum's arrow by nothing, and the other arrow by 0.31. This last number is familiar: it is the strength $e$ of electricity, at the energy of the Z.

**So electric charge is whatever the vacuum does not notice.** Before the field fell off its hill, nothing set the photon apart from the other carriers. There was no difference between a left-handed electron and a neutrino either, because "upper" and "lower" had no meaning. Now the vacuum defines the difference: the electron is the partner that lies along the vacuum's direction. Electricity is the part of a larger symmetry that the vacuum has left in plain sight.

The next program does the same test for all four carriers at once, without knowing the answer. It writes down how each carrier pushes the vacuum, and lets the computer find the mixtures that have a definite mass.

{{code higgs.py | Masses from a direction}}

The first line has one zero, two equal masses for $W^1$ and $W^2$, and a larger one. The second line is the massless mixture: 0.481 of $W^3$ and 0.877 of $B$, where our easy numbers gave 0.6 and 0.8. The last line applies the photon to the vacuum, and gives exactly zero.

{{fig mixing wide | The photon and the Z boson are the W³ and B fields, seen along turned axes. The angle of 28.8° is set by the ratio of two couplings. One measured angle gives both the strength of electricity and the ratio of the W and Z masses.}}

In letters, with $\theta_W$ for the angle of the mixture, the results are

$$\begin{gathered}m_W = \tfrac12gv,\qquad m_Z = \frac{m_W}{\cos\theta_W},\\[3pt] e = g\sin\theta_W,\qquad \tan\theta_W = \frac{g'}{g}.\end{gathered}$$ {#eq:wz}

Check them with the easy numbers: $\tan\theta_W=\tfrac34$, so $\sin\theta_W=0.6$ and $\cos\theta_W=0.8$. Then $e=4\times0.6=2.4$, and $m_Z/m_W=1/0.8=2.5/2$. They fit. (The angle is called the weak mixing angle, or Weinberg angle.)

### How do we know?

The theory says two things that nobody had asked for, and both could be tested.

**There must be a new kind of weak event.** The W always changes what it touches. A neutrino that gives off a W comes out as an electron or a muon. But the Z is a mixture like the photon, and it changes nothing. So a neutrino should sometimes hit something, and fly on as a neutrino. In such an event nothing is seen to come in, nothing is seen to go out, and in between something is kicked. In 1973 it was found at CERN, in the bubble chamber Gargamelle, a tank with 12 cubic metres of liquid in which charged particles leave a trail of bubbles. In a search through about 360,000 pictures taken with antineutrinos, one showed a single electron that had been knocked forward out of nowhere. Another 166 events showed the same kind of kick on protons and neutrons.

**The masses can be worked out before the particles are found.** It takes three measured numbers.

1. *The lifetime of the muon* gives Fermi's constant $G_F$, and by {@eq:fermi}, $G_F/\sqrt2=g^2/8m_W^2$. Put in $m_W=\tfrac12gv$. The unknown $g$ drops out, and $G_F=1/(\sqrt2\,v^2)$. So $v=246.22$ GeV. This is how we know the value of the field that fills space.
2. *The strength of electricity*, $\alpha=1/137$, gives $e=0.303$.
3. *How often neutrinos bounce off*, compared with how often they turn into electrons and muons, gives the mixing angle, $\sin^2\theta_W\approx0.23$.

Then $g=e/\sin\theta_W=0.63$, the W should weigh $\tfrac12\times0.63\times246=78$ GeV, and the Z should weigh $78/\cos\theta_W=89$ GeV. {@ch:loops} tells us what is still missing. The strength of a charge depends on the energy at which you look, and at the energy of the Z electricity is stronger than at rest. The program uses the strengths that belong to this energy, and gives 80.2 and 91.5 GeV.

In 1983, two experiments at CERN found both particles. Their first W bosons gave a mass of $81\pm5$ GeV in one experiment and $80$ with an uncertainty of 6 to 10 GeV in the other. Today's values are 80.36 and 91.19 GeV. The differences that remain are the work of further loops, and when these are added, theory and experiment agree.

::: math Counting to twelve
Before: a Higgs field with $2\times2=4$ real components, and four massless carriers with two polarisations each: $4+8=12$. After: three heavy carriers with three polarisations each, one photon with two, and one Higgs boson: $9+2+1=12$. Three of the four components of the Higgs field have become the third polarisations of W⁺, W⁻ and Z. (W⁺ and W⁻ are mixtures of $W^1$ and $W^2$ that have a definite electric charge.) The fourth is the particle found in 2012.

Write $\phi=(0,(v+h)/\sqrt2)$. The potential becomes $V=\lambda v^2h^2+\lambda vh^3+\tfrac\lambda4h^4$, up to a constant, so $m_h^2=2\lambda v^2$. This is the stiffness up the wall. The measured $m_h=125.13$ GeV gives $\lambda=0.129$. The $h^3$ and $h^4$ terms say that Higgs bosons act on each other, with strengths now fixed. As of December 2026, experiments have only set limits on this.
:::

::: cards
Q: Why does the photon stay massless?
A: It is the mixture of W³ and B whose two turns cancel on the vacuum's arrow. Its generator, electric charge, leaves the vacuum unchanged.
Q: How are the masses of W and Z related?
A: m_W = m_Z cos θ_W.
Q: What did Gargamelle see in 1973 that a W cannot cause?
A: Neutrinos that kicked an electron or a nucleon without turning into a charged particle. This takes a Z.
Q: Which measurement tells us that the Higgs field has the value 246 GeV?
A: The lifetime of the muon. It gives G_F = 1/(√2v²).
Q: With g = 4 and g′ = 3, how do the masses of W and Z compare?
A: As 2 to 2.5. The angle has tan θ_W = 3/4, so cos θ_W = 0.8.
:::

## Masses for matter

Now for the second debt. A mass term for the electron takes out the left-handed field and puts in the right-handed one, or the other way round. That is what {@eq:massterm} says. But the two do not carry the same charges. The left-handed electron is the lower one of a pair, and the right-handed electron has no partner. Here are their numbers. The *weak charge* says how an arrow answers to $W^3$: $+\tfrac12$ for an upper partner, $-\tfrac12$ for a lower one and 0 for a single. The hypercharge says how it answers to $B$.

| | Weak charge | Hypercharge | Sum: electric charge |
|---|---|---|---|
| Left-handed electron | $-\tfrac12$ | $-\tfrac12$ | $-1$ |
| Right-handed electron | $0$ | $-1$ | $-1$ |
| Left minus right | $-\tfrac12$ | $+\tfrac12$ | $0$ |
| **Lower part of the Higgs field** | $-\tfrac12$ | $+\tfrac12$ | $0$ |

The third line is what goes missing when a left-handed electron turns into a right-handed one. The electric charge is fine, but half a unit of weak charge and half a unit of hypercharge are left over, and so the step is forbidden. Now look at the last line. The Higgs field has *just* the numbers that are left over. So a corner at which all three meet is allowed: a left-handed electron comes in, a right-handed one goes out, and the Higgs field takes the difference.

In a vacuum without a Higgs field, this would need a Higgs particle each time. But our vacuum is full of the field. It can take up the difference, or supply it, at every point and at any time.

{{fig handswap wide | An electron at rest, drawn with the rules of {@ch:forces}. Again and again it meets the field that fills space, and changes its hand. The weak charge that it lacks after one step comes back with the next. This is what the mass term does.}}

As a formula, the corner is $-y\left(\bar\psi_L\phi\,\psi_R+\bar\psi_R\phi^\dagger\psi_L\right)$, where the number $y$ gives its strength. Put in the vacuum, $\phi=v/\sqrt2$, and it becomes {@eq:massterm}, with

$$m = \frac{y\,v}{\sqrt2}.$$ {#eq:yukawamass}

So a particle of matter is heavy if it feels the field strongly. For the electron, $y$ is $0.511\ \text{MeV}\times\sqrt2/246\ \text{GeV}=0.000003$, and for the top quark it is 0.99. **The theory does not say why.** It explains how there can be masses at all, but not their sizes. Nine masses that we had to measure have become nine strengths that we have to measure.

### What the leftover ripple must do

Did we explain anything then, or only rename the masses? We did, because the field can also ripple up the wall. In the formulas, $v$ becomes $v+h$, where $h$ is the ripple whose particle is the **Higgs boson**. Everything that gets its mass from $v$ must then also act on $h$, and with a strength that is no longer free. For matter it is $m/v$: **each particle acts on the Higgs boson in proportion to its mass.**

{{fig couplings wide | The predicted strength with which each particle couples to the Higgs boson, against its mass. One straight line, over a factor of 340,000 in mass. As of 2026, experiments at the LHC have tested it for W, Z, t, b, τ and, less precisely, µ, and found no departure.}}

Test it on two particles that differ in nothing but their mass, the tau and the muon. The tau is 16.8 times as heavy, so a Higgs boson should decay into taus $16.8^2=283$ times as often as into muons. The full calculation of the Standard Model gives 6.3% and 0.022%, a ratio of 288. Photons do nothing of the kind: they act on a muon and on a tau with the same strength, since both have the same charge.

For the taus, and for the bottom and top quarks, the prediction has been confirmed to 5 to 10 percent. For the muon, both large experiments at the LHC have found first evidence. For the electron, the light quarks and charm it is still open.

So a Higgs boson falls apart mostly into the heaviest things that it can afford. A pair of top quarks is far too heavy for its 125 GeV. The Standard Model gives 58% to a pair of bottom quarks and 21% to a pair of W bosons, one of which has to be far from its usual mass (see "Particles as bumps" in {@ch:forces}). Photons and gluons have no mass, so they do not act on it directly. But they can do so through a loop of heavy particles. This is how most Higgs bosons are made at the LHC: two gluons join in a loop of top quarks. In the same way, 0.23% of them turn into two photons. That is rare, but photons are so easy to measure that it was one of the two signs by which the particle was found ({@ch:evidence}).

The Higgs boson also settles a debt from the start of this chapter. We said that with masses put in by hand, W bosons that collide at 1,200 GeV would do so with a chance of more than 1. When two W bosons can also exchange a Higgs boson, this adds an arrow that cancels the growth. It works only if the Higgs boson acts on the W with exactly the strength that the W's mass requires. That is why physicists were confident, before the LHC was switched on, that it would find the Higgs boson or something else in its place.

::: cards
Q: Why does the electron need the Higgs field to turn from left-handed to right-handed?
A: The two carry different weak charge and hypercharge. The lower part of the Higgs field carries just the difference, and the vacuum is full of it.
Q: How is the mass of a matter particle related to the Higgs field?
A: m = yv/√2, where y is the strength with which it couples to the Higgs field.
Q: What does the theory predict about the Higgs boson's coupling to different particles?
A: It is proportional to their mass (mass squared for W and Z in the usual convention).
Q: A Higgs boson decays into taus far more often than into muons. By about what factor, and why?
A: By the square of the ratio of their masses, about 280.
Q: Light has no mass. How can a Higgs boson decay into two photons?
A: Through a loop of heavy charged particles, such as W bosons and top quarks.
:::

## What it is not

You may have heard that the Higgs field is like honey, which slows down whatever moves through it. This is tempting, because it is hard to push a spoon through honey. But honey takes away energy, and a spoon that you let go comes to rest. An electron that moves through empty space at a steady speed keeps it for ever. Honey also tells you who is moving, and we saw that this field does not. **Mass does not resist motion. It resists a *change* of motion, and it is the energy that a thing has at rest.**

A better picture is that of {@fig:handswap}. Without the field, a left-handed electron would stay left-handed, and it would move at the speed of light, like everything without mass. The field makes it change its hand, over and over. The more strongly it does so, the higher the frequency at which the electron's field swings when it goes nowhere, and by {@ch:fields} that frequency *is* the rest energy.

Nor is the Higgs field the source of all mass. {@ch:colour} found that 99% of the mass of a proton is the energy of moving quarks and of gluons, which would be there without any Higgs field. It gives you about 1% of your weight. Yet you could not do without it. The size of an atom goes as one over the mass of the electron, by {@eq:atom}. So massless electrons would not form atoms at all.

And one more thing is not explained. Nobody knows why the field has the value 246 GeV, or why the strengths $y$ are what they are. {@ch:open} comes back to this.

## Numbers that fit too well

We have two forces, their carriers, and masses for all of them. But look once more at the table of charges. The step from left to right was only allowed because $-\tfrac12-(-1)$ happened to be exactly the hypercharge of the Higgs field. For quarks the hypercharges are odder still, with sixths and thirds, and it works out for them too. Did somebody choose these numbers to fit, or could they not have been otherwise? {@ch:sm} puts all the parts on one page. It then finds that hardly any other set of numbers would give a theory that makes sense.

::: problems
P: A field has the energy $-\tfrac92R^2+\tfrac14R^4$. Where does it rest? What is the mass squared of the ripple up the wall? Check it with the pulls at 2.9 and 3.1.
S: The pull is $9R-R^3$, outwards. It vanishes at $R=3$. With $\mu^2=9$, the stiffness is $2\mu^2=18$. At 2.9 the pull is $26.1-24.39=1.71$ outwards, and at 3.1 it is $29.79-27.9=1.89$ inwards. The change is 3.60 over a distance of 0.2, which is 18 for each unit.
P: Three neighbouring points have the vacuum arrows 0°, 50° and 20°. The links read 40° and −30°. What is the mismatch on each step? Reset the zeros so that all arrows read 0°, and find the new links.
S: $50-0-40=10°$, and $20-50+30=0°$. The resets are 0°, −50° and −20°. A link changes by the far reset minus the near one: $40-50=-10°$, and $-30+(-20+50)=0°$. With all arrows at 0°, the mismatch is minus the link, so it is again 10° and 0°. The second link does not cost anything.
P: Suppose $g'$ were equal to $g=0.65$, with the same $v$. What would the mixing angle, the masses of W and Z, and $e$ be?
S: $\tan\theta_W=1$, so the angle is 45°. $m_W=\tfrac12\times0.65\times246.2=80.0$ GeV, as now. $m_Z=80.0/0.707=113$ GeV, and $e=0.65\times0.707=0.46$. Since $\alpha=e^2/4\pi$, electricity would be about twice as strong as it is: $1/\alpha=59$ instead of 128 at that energy.
P: Find the minimum of {@eq:hat} and the depth of the valley. With $v=246$ GeV and $\lambda=0.129$, how much energy per volume is that, compared with nuclear matter (about 0.15 GeV per fm³)?
S: $\dd V/\dd|\phi|^2 = -\mu^2+2\lambda|\phi|^2=0$, so $|\phi|^2=\mu^2/2\lambda=v^2/2$. The depth is $\mu^4/4\lambda=\lambda v^4/4 = 1.2\times10^8$ GeV⁴. With $1\ \text{GeV}^3=1/(0.1973\ \text{fm})^3=130\ \text{fm}^{-3}$, it is $1.5\times10^{10}$ GeV/fm³, a hundred thousand million times nuclear matter. That such a number does not show up as gravity is one of the puzzles of {@ch:open}.
P: From $G_F=1.16638\times10^{-5}$ GeV⁻², compute $v$.
S: $v=(\sqrt2\,G_F)^{-1/2} = (1.6495\times10^{-5})^{-1/2} = 246.2$ GeV.
P: The top quark's $y$ is close to 1. How heavy would an electron with $y=1$ be, and how large the hydrogen atom? (Mind that the proton weighs only 0.938 GeV.)
S: $m=246.2/\sqrt2=174$ GeV, 340,000 times as heavy as now, and 186 times as heavy as the proton. So the proton would circle the electron. In {@eq:atom}, $m$ is then the mass of the lighter partner, the proton, which is 1,836 times that of today's electron. The atom would be about 1,830 times smaller, $2.9\times10^{-14}$ m. That is some 17 times the width of a proton. (It would not last. Such an electron could turn into a neutrino and a W.)
P: In niobium, a magnetic field dies away over about 39 nm. What mass does the photon have inside?
S: $m=\hbar c/\ell=197\ \text{eV nm}/39\ \text{nm}=5$ eV. The same mechanism as for the W, at 1/16,000,000,000 of the energy.
:::
