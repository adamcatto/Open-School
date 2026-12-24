---
id: fields
n: 5
part: Fields
title: Fields and their ripples
lede: Fill space with springs, and let quantum mechanics act on them. The energy comes in lumps that move, carry momentum and have mass. Those lumps are the particles.
---

In {@ch:quantum}, the energy of a quantum spring came in equal lumps. They are all exactly alike, you can count them, and you can add one or take one away. We would like to say the same of particles. Every electron has the same mass and the same charge as every other, and in {@ch:spacetime} particles appeared out of motion and vanished into light. So here is a bold guess: **a particle is such a lump of energy.**

If that is right, there must be something that swings. It must be everywhere, because particles can turn up anywhere. And there must be a reason why its lumps move about and have a mass.

This chapter builds that something. It is called a *field*, and we make one out of masses and springs. First we let it swing as an ordinary thing would, and find a mass hidden in one of its springs. Then we let quantum mechanics act on it, and count the lumps.

## A field is a number at every point

You know some fields already. The temperature in a room is a field: at every point there is a number, and it can differ from point to point and change with time. The wind is a field too, with an arrow at every point instead of a number.

Those two are fields *of* something. Temperature and wind describe air, and without air there is neither. The fields in this booklet are different. The electromagnetic field has a value at every point of empty space, between the stars as well. If you push electrons up and down an antenna, a ripple runs outwards through this field. It crosses empty space, and it can push the electrons in another antenna, long after the first one was switched off. So for that time the ripple held energy, and there was no matter for the energy to be in. That is the reason to take a field seriously as a thing, and not only as a way of keeping a list of numbers.

The electromagnetic field has arrows at every point, which makes it harder to picture. We start with the simplest case, one number at each point. We call the number $\phi$ (the Greek letter "phi") and draw it as a height. But nothing is really high or low. As with a graph of temperature, the height only shows how large the number is.

What should $\phi$ do as time goes on? {@ch:spacetime} gives one strong hint. No influence may jump across a distance, since that would need a "now" that all observers share. Each point may only be affected by the points right next to it. So we need something in which neighbours pull on neighbours.

## A row of springs

Take a long row of equal masses that can only move up and down. Join each to its two neighbours with a spring.

{{fig chain wide | From springs to a field. Top: each mass moves up and down, pulled by its neighbours. Middle: more and lighter masses. Bottom: in the limit, a smooth field. A second spring ties each mass to the ground line, and will turn out to be the mass of the particle.}}

Lift one mass, and it pulls on the next, which pulls on the one after it. A ripple runs along the row, though no mass goes anywhere except up and down. Now look at the pull on a single mass.

{{fig pulls wide | The pull on the middle mass, when a neighbour spring pulls by 1 for each unit of difference in height. Left: on a straight line between its neighbours it feels nothing. Middle: below that line, it is pulled up. Right: a tie to the ground, half as stiff here, pulls it down by half its height.}}

Let its neighbours be at heights 3 and 5. If the mass itself is at 4, one spring pulls it down by 1 and the other pulls it up by 1, and nothing happens. If it is at 2, both pull it up, by 1 and by 3, which makes 4. So the neighbours do not care how high a mass is. They only pull when it is out of line with them, **towards the average of the two**. If the row is straight, even if it slopes, there is no pull. If it is bent, there is.

There is also a second spring, which ties each mass to the ground. It does care about height. The higher the mass, the harder it is pulled back to zero, whatever the neighbours do. For now, treat the tie as an extra that a row of springs may have or not have. We will see what it is good for.

Now make the masses smaller and closer together, until you no longer see separate masses but a smooth line $\phi(x,t)$: the height at the place $x$ at the time $t$. The two pulls remain. In words,

> how fast the motion at a point changes = how much the line is bent there − the pull of the tie.

As a formula, with the stiffness of the tie written as $m^2$, for a reason that will soon appear:

$$\frac{\partial^2\phi}{\partial t^2} = \frac{\partial^2\phi}{\partial x^2} - m^2\phi .$$ {#eq:kg}

The curly $\partial$ means a rate of change when only one thing varies. On the left, we stay at one place and let time run: this is the acceleration of the line at that place. The first term on the right freezes time and goes along the line. It says how much the line is bent, and it is positive in a dip and negative on a hump, so dips are pulled up and humps are pulled down. The last term is the tie. There is no other constant in the equation because we measure as in {@ch:spacetime}, with $c=1$. The springs between neighbours are chosen so that ripples on a row without a tie run at speed 1, the speed of light.

This is the **Klein–Gordon equation**, the simplest field equation that obeys relativity. We will use it for the rest of this chapter.

::: math From masses to a smooth line
Let the masses stand a distance $a$ apart, at heights $\phi_j$. The pull of the two neighbour springs on mass $j$ is proportional to

$$(\phi_{j+1}-\phi_j)+(\phi_{j-1}-\phi_j) = \phi_{j+1}-2\phi_j+\phi_{j-1}.$$

If the heights follow a smooth curve, then $\phi(x\pm a) \approx \phi \pm a\,\partial_x\phi + \tfrac12a^2\,\partial_x^2\phi$. In the sum, the slopes cancel, and what is left is $a^2\,\partial_x^2\phi$. So the pull measures the bend. Let the pull of a spring, divided by the mass, be $1/a^2$ for each unit of stretch. Then the acceleration is $\partial_x^2\phi$ however small $a$ is, and with the tie you have {@eq:kg}.
:::

::: math The action of a field
{@ch:action} promised that every law in this booklet can be written as an action, kinetic minus potential energy. For the field, kinetic energy is $\tfrac12\dot\phi^2$ at each point. Stretching between neighbours and the tie to zero are potential energy. So the action adds up over space as well as time, here in all three directions of space:

$$S = \int \mathcal L\ \dd^3x\,\dd t,$$

$$\begin{aligned}\mathcal L &= \tfrac12\dot\phi^2 - \tfrac12(\nabla\phi)^2 - \tfrac12m^2\phi^2\\[3pt] &= \tfrac12\,\partial_\mu\phi\,\partial^\mu\phi - \tfrac12m^2\phi^2 .\end{aligned}$$

Here $\nabla\phi$ is the slope of the field in space. The notation $\partial_\mu\phi\,\partial^\mu\phi$ is short for $\dot\phi^2-(\nabla\phi)^2$: the square in time minus the square in space, with the minus sign of {@eq:interval}. So all observers agree on $\mathcal L$. Relativity leaves very little choice: if the field enters only squared, and with at most one rate of change per factor, then this is the form it must have, up to the value of $m$.

$\mathcal L$ is called the **Lagrangian density**, or just the Lagrangian. The Euler–Lagrange equation for a field is $\partial_\mu\frac{\partial\mathcal L}{\partial(\partial_\mu\phi)} = \frac{\partial\mathcal L}{\partial\phi}$. It gives $\ddot\phi-\nabla^2\phi = -m^2\phi$, which is {@eq:kg} in three directions.
:::

::: cards
Q: What is a field?
A: A quantity with a value at every point of space, which changes in time and passes influence from point to neighbouring point.
Q: In a row of springs, when do the neighbours pull on a mass?
A: When it is out of line with them, that is, where the row is bent. They pull it towards their average height.
Q: How do we know that the electromagnetic field is more than a list of numbers?
A: A radio wave carries energy across empty space, after it has left one antenna and before it reaches the next.
:::

## What the tie does

What difference does the tie make? Try the calmest motion there is: lift the *whole* row by the same height and let go. The row stays straight, so the neighbours do not pull at all. What happens now depends only on the tie.

**Without a tie**, nothing pulls the row back. It stays where you put it, and lifting it cost no energy at all.

**With a tie**, every mass is pulled towards zero. The whole row bobs up and down in step, as one big spring.

How fast does it bob? For any spring, the acceleration is minus the stiffness times the height. And something that swings as $\cos\omega t$ has an acceleration of $-\omega^2$ times its height. So **the square of the frequency is the stiffness**. The tie has the stiffness $m^2$, so the row bobs with the frequency $\omega=m$. That is why we wrote the stiffness as a square.

Now let the row have the shape of a wave with the wave number $k$, $\phi=\cos(kx-\omega t)$. (From {@ch:quantum}: $k$ says how many radians the wave turns per unit of length, so a large $k$ is a short wave.) Now the row is bent, and the neighbours pull too. How hard? A crest is bent downwards and a trough upwards, and halfway between them the wave is straight. So the bend is proportional to the height, with a minus sign, just like the pull of a spring. For a wave twice as short, the slopes are twice as steep *and* change over half the distance, so the bend is four times as strong. The neighbours act like a spring of stiffness $k^2$.

Both springs pull the same way, so their stiffnesses add:

$$\omega^2 = k^2 + m^2.$$ {#eq:dispersion}

Try it with $k=3$ and $m=4$. The neighbours give 9, the tie gives 16, together 25, so the wave swings with the frequency 5.

You have seen this formula before. In {@ch:quantum}, energy was the frequency, $E=\hbar\omega$, and momentum was the wave number, $p=\hbar k$. In {@ch:spacetime} they were linked by {@eq:mass}, $E^2 = p^2+m^2$. **The energy of a relativistic particle and the frequency of a tied row of springs obey the same formula.** The place of the mass is taken by the tie. We put in a spring, and out came mass.

{{fig dispersion wide | Frequency against wave number for three masses. The gap at the bottom is the mass. The slope of the curve is the speed of a packet of waves, never more than the speed of light (dashed).}}

This tells us something about mass that {@ch:spacetime} could not. There we found that a particle at rest still has the energy $mc^2$, but not why. At rest means no momentum, so $k=0$: the whole row bobbing together. With a tie, that takes a frequency $m$, and no wave on the row can be slower. **Rest energy is the frequency of a field that swings without going anywhere.** And with no tie, long enough waves swing as slowly as you like, so there is no least energy. That is a particle without mass, like the photon.

For the electron we can say how fast this is. Its rest energy is 511,000 eV, and dividing by $\hbar$ gives $\omega=7.8\times10^{20}$ radians per second, or about $10^{20}$ full swings in a second. The same mass can also be read as a length, $\hbar/mc$, which is 386 fm for the electron. Waves much shorter than this hardly notice the tie, and move almost like light. For much longer waves the tie is nearly everything.

### Ripples in motion

A wave that goes on for ever is not like a particle, since it is nowhere in particular. For something that is *here* and moves *there*, add up waves with nearly the same $k$, as in {@ch:quantum}. They agree at one place and cancel elsewhere. This is a **packet**.

Where the waves agree moves along with time, and its speed is not the speed of the crests. Take two waves, $k=3$ and $k=3.1$, on the row with $m=4$. Their frequencies are 5 and 5.061. After a time $t$ the second has turned $0.061\,t$ further in time, and it makes up for that at a distance $x$ where $0.1\,x = 0.061\,t$. So the place where they agree moves at the speed $0.061/0.1$, about 0.6. In general this speed is the slope of the curve in {@fig:dispersion}, and works out as $k/\omega$, here $3/5$. For the particle, that is momentum divided by energy, which {@ch:spacetime} found to be its speed. The packet moves just as a particle with that mass and momentum should.

| Wave number, for a row with $m=1$ | Frequency | Speed of the packet |
|---|---|---|
| 0.25 | 1.03 | 24% of light speed |
| 1 | 1.41 | 71% |
| 4 | 4.12 | 97% |
| any, if $m=0$ | the same as the wave number | 100% |

The crests inside the packet are another matter. They move at $\omega/k$, in our example at 5/3 of the speed of light. That breaks no rule. An endless row of crests is the same everywhere, so it carries no news. News travels with the packet.

Before you touch the next figure, make a guess. You pluck a row without a tie at one place, so that it has a sharp hump. What will become of the hump? And what will change if there is a tie?

{{widget ripple | A live field. Pluck it with the mass at zero, then with the mass at 0.1. Then set both the mass and the wave number to 0.1, send a packet, and compare its speed with the dashed lines, which move like light. | ripple-p | A pluck in the middle of a field, followed in time (upwards), for three masses. Everything stays inside the light cone (dashed). Without mass, the pulse runs along its edge. With mass the field keeps ringing inside it.}}

Without mass, the hump splits into two halves that run off at the speed of light and keep their shape, because waves of every length travel equally fast. With mass, short waves run ahead and long ones lag behind. The hump spreads into a long train of ripples, and the place that you plucked goes on ringing after the front has left. Nothing ever gets past the dashed lines.

The next program checks {@eq:dispersion} without using it in the motion. It only knows the two pulls, that of the neighbours and that of the tie. It starts a packet, waits, and measures how far the middle has moved. The last column is what the formula says.

{{code field_chain.py | Timing ripples}}

Compare the lines with $k=0.5$. A stronger tie makes the packet slower: 1.000, 0.700, 0.444. Then compare the last three lines: with the same tie, a shorter wave is faster. The small differences from the formula come from the finite pieces of the computer's row, and from the packet, which contains a range of waves. One of the problems below looks at that.

### Is space really full of springs?

No one has found any, and there is a good reason not to take the row literally. A real row of masses stands still for one observer and moves past another, so the two could tell which of them is at rest with respect to the row. {@ch:spacetime} says that nothing can tell them that. But the smooth {@eq:kg} does not have this fault. It is the same for all observers, because $\omega^2-k^2=m^2$ is a statement on which they all agree. What we keep is the equation, and the masses and springs were scaffolding.

The scaffolding would show if it were there. Waves only a few masses long would be slowed by the gaps between them. So if space were grainy in this way, very energetic light should arrive a little late. In 2009 the Fermi space telescope caught a photon of 31 GeV from a distant explosion that lasted about a second. Its timing showed no such lag, even though the light had been on its way for billions of years.

::: cards
Q: In the row of springs, what is the mass of the particle?
A: The effect of the tie to zero. A tie of stiffness m² makes the whole row bob at the frequency m, the lowest there is.
Q: Which equation links frequency and wave number of a free field, and what does it become with E = ħω, p = ħk?
A: ω² = k² + m², which is E² = p² + m².
Q: What is rest energy, in the picture of a field?
A: The frequency of a wave with k = 0, where the whole field swings without going anywhere, times ħ.
Q: Why does a pluck keep its shape in a massless field but not in one with mass?
A: Without mass all waves travel at the speed of light. With mass, long waves are slower than short ones.
:::

## Every wave is a spring of its own

Everything so far would hold for real springs in a workshop. The next step is to bring in quantum mechanics. {@ch:quantum} told us what a single quantum spring does. But here we have countless masses, all pulling on each other. Where is the single spring?

Take the smallest row, with two masses. Tie each to the ground with a spring of stiffness 1, and join them with a spring of stiffness 1.5. Lift the left one by 2 and let go. The motion that follows looks messy. The left mass swings, slows down and starts again, as energy goes over to the right one and comes back.

But there are two motions that are not messy at all:

- **Both move in step.** The spring between them is never stretched, so only the ties pull. The stiffness is 1, and the frequency is 1.
- **They move opposite to each other.** When each is a distance 1 from zero, the spring between them is stretched by 2 and pulls with $1.5\times2=3$. The tie adds 1. The stiffness is 4, and the frequency is 2.

Each of these is a plain swing with one frequency, like a single mass on a single spring. And the messy motion is both of them at once:

{{fig pair wide | Lifting the left mass by 2 is the same as lifting both by 1, and adding a motion with one up and the other down by 1. Each part swings with its own frequency. Their sum is the uneven motion of the left mass.}}

At the start, 1 and 1 make 2 for the left mass, and 1 and −1 make 0 for the right one. After that, each part goes on as if the other were not there. This works because the pulls are proportional to the heights. The pull on a sum of two motions is the sum of the two pulls.

The same holds for three masses, for nine, or for a million, and only the patterns change. In a long row, the patterns that swing with one frequency are exactly the waves that we have just studied, one for each wave number. **Any motion of the row is a sum of waves, and each wave swings by itself, like one mass on one spring.** Its frequency is given by {@eq:dispersion}.

{{widget rowwaves | Nine masses, and the same motion told as nine waves. Pluck one mass. Does anything stay the same while the row wriggles? Then start with a single wave, and change its number. | rowwaves-p | One row at three moments after a pluck. Left: the masses, in a different tangle each time. Right: the energy in each of its nine waves, which does not change at all.}}

Look at the bars. The row never looks the same twice, but the energy in each wave stays exactly where it was. No wave ever gives anything to another. That is what "by itself" means.

::: math Why the waves do not disturb each other
Take a row of length $\ell$ that is held at zero at both ends. Write its shape as a sum of the waves that fit, each with a height $q_k(t)$ that changes with time:

$$\phi(x,t) = \sum_k q_k(t)\,\sqrt{\tfrac2\ell}\,\sin kx .$$

Put this into the energy, $\int(\tfrac12\dot\phi^2+\tfrac12(\partial_x\phi)^2+\tfrac12m^2\phi^2)\,\dd x$. Products of two different waves add up to zero over the length of the row, for the slopes as well as for the heights. Only the squares are left:

$$H = \sum_k\left(\tfrac12\dot q_k^2 + \tfrac12\omega_k^2q_k^2\right),\qquad \omega_k^2=k^2+m^2 .$$

This is a sum of separate springs, with no term that joins two of them. The "position" of the spring $k$ is not a place in space. It is the height $q_k$ of that wave.
:::

## Now make it quantum

Now we can use what we know. Each wave of the field is a spring. A quantum spring of frequency $\omega$ can only have the energies of {@eq:ladder}. So the wave with the wave number $k$ can only have the energies

$$E = \hbar\omega_k\left(n_k + \tfrac12\right),\ \ n_k = 0, 1, 2 \dots$$

Leave the ½ aside for the moment. The rest says that the energy in a wave comes in equal lumps of $\hbar\omega_k$, and that $n_k$ counts them. You can have none, one, two or seventeen lumps, but not one and a half.

What is one lump like? It has the energy $\hbar\omega_k$. The wave has the wave number $k$, so by {@ch:quantum} the lump has the momentum $\hbar k$. Energy and momentum give a mass, by {@eq:mass}, and {@eq:dispersion} says which one: it is $m$, whatever $k$ is.

Go back to the wave with $k=3$ on the row with $m=4$, and count in units with $\hbar=1$:

| Lumps in the wave | Energy | Momentum | Mass from $E^2-p^2$ |
|---|---|---|---|
| 1 | 5 | 3 | $\sqrt{25-9}=4$ |
| 2 | 10 | 6 | $\sqrt{100-36}=8$ |
| 3 | 15 | 9 | $\sqrt{225-81}=12$ |

One lump has the energy, the momentum and the mass of one particle of mass 4. Two lumps have those of two such particles that move side by side. So climbing the ladder does not give you one particle that gets faster or heavier. It gives you more of them. This is the answer that we were after:

::: key
A **particle** is one step of energy in one wave of a quantum field. The number of particles is how far up the ladder the wave has been pushed.
:::

{{fig quanta wide | A field is a spring for each wavelength. Each spring has its ladder, and the number of steps climbed is the number of particles with that momentum. The state drawn here has three particles: one slow one and two alike, faster.}}

To describe what is going on in the field, say how many lumps there are in each wave. In {@fig:quanta}, that list reads 0, 1, 0, 2, 0. The steps are larger for shorter waves, because fast particles have more energy than slow ones.

### How do we know?

The step from springs to lumps can be tested on a thing you could hold in your hand. A crystal really is a set of masses joined by springs: atoms, held in place by their neighbours. Its waves are sound. In 2018 a group at Yale reported an experiment with a small chip of sapphire, in which they used one sound wave that swings 6.3 billion times a second. One lump of it is only 26 millionths of an electronvolt. They fed lumps into this one wave, one at a time, up to seven, and then measured how many were there. The wave held one lump, or two, or three, and so on up the ladder.^[It did not always work, because lumps get lost on the way. They found the intended number in 86% of the tries for one lump, and in 26% for seven.] A lump of sound is called a **phonon**.

For light, the lump is the **photon**, and there is a simple test. Send light onto a half-silvered mirror, which lets half through and reflects half, and put a detector on each side. An ordinary wave splits in two and reaches both, so the two detectors should often click together. A lump cannot be divided, so only one of them should click. In 2004 a group at Whitman College did this with a source that gives single photons, as an experiment for students. The two detectors clicked together only about 2% as often as the least that any ordinary wave would allow, and nearly all of those were accidents that they had expected.

::: math A field from ladder operators
In {@ch:quantum}, the operator $a^\dagger$ added a lump to a spring, and $a$ removed one. In a box of volume $\mathcal V$, each allowed $\mathbf k$ gets its own pair, with $a_{\mathbf k}a^\dagger_{\mathbf q}-a^\dagger_{\mathbf q}a_{\mathbf k} = \delta_{\mathbf{kq}}$. (The symbol on the right is 1 if the two waves are the same, and 0 if not: different waves do not disturb each other.) In units with $\hbar=1$,

$$\phi(\mathbf x,t) = \sum_{\mathbf k}\frac{1}{\sqrt{2\omega_k\mathcal V}}\left(a_{\mathbf k}\,\e^{\i(\mathbf k\cdot\mathbf x-\omega_kt)} + a^\dagger_{\mathbf k}\,\e^{-\i(\mathbf k\cdot\mathbf x-\omega_kt)}\right),$$

$$H=\sum_{\mathbf k}\omega_k\left(a^\dagger_{\mathbf k}a_{\mathbf k}+\tfrac12\right).$$

The empty state $|0\rangle$ has $a_{\mathbf k}|0\rangle=0$ for all $\mathbf k$. One particle of momentum $\mathbf k$ is $a^\dagger_{\mathbf k}|0\rangle$. Two are $a^\dagger_{\mathbf k}a^\dagger_{\mathbf q}|0\rangle$, which equals $a^\dagger_{\mathbf q}a^\dagger_{\mathbf k}|0\rangle$. Swapping the two makes *no difference to the state*. That is what "identical" means, and particles like this are called **bosons**.
:::

::: cards
Q: Why can the motion of a whole row of masses be treated as separate springs?
A: Any motion is a sum of waves, and each wave swings at its own frequency without giving energy to the others.
Q: What is a particle, in quantum field theory?
A: One step of energy ħω in one wave of a field, carrying momentum ħk.
Q: A wave holds two lumps instead of one. Why is that two particles, and not one heavier or faster one?
A: Energy and momentum both double, which is what two particles of the same mass, moving side by side, have.
:::

## What a particle is not

It is tempting to picture a particle as a small hump that runs along the row, like the one you sent off in {@fig:ripple}. That picture is wrong in two ways.

**The hump holds many lumps, not one.** A ripple whose height you could follow is made of a great many lumps, just as the motion of a playground swing is. In fact the number is not even definite. A quantum spring with an exact number of lumps has no definite height, only chances for one, spread evenly above and below zero. This is the uncertainty principle again. So a row with exactly one lump in it has no shape that you could draw.

**One lump is not spread out like butter.** Its wave may be metres long, but the lump is never found as a bit of energy here and a bit there. A detector takes the whole lump or nothing.

So how do we describe one particle that is more or less *here*? In the way of {@ch:quantum}, with arrows. There is one lump, and it could be in this wave or in that one, or in any of many. Give each possibility an arrow. If the arrows are chosen so that they agree at one place and cancel elsewhere, that is where you are likely to find the lump. The place moves at the speed $k/\omega$, as our packets did. Nothing of the last chapter is lost: the electron with an arrow at every place was one lump of a field all along. When it meets two slits, the waves of the field go through both, and the one lump turns up at one point on the screen.

## What comes with it

We set out to explain why particles of one kind are alike, and how they can appear and vanish. The field answers both, and more.

**All particles of one kind are identical**, because they are steps on the ladders of one field. This goes deeper than "very similar". Two coins from one mint may look the same, but there are still two of them, this one and that one. Two lumps are more like two euros in a bank account. You can ask how many there are, but not which is which.

That can be checked by counting. Put two things into two boxes, each into either box with equal chance:

| | Both in the left | One in each | Both in the right |
|---|---|---|---|
| Two coins | 1 way | 2 ways, since either coin may be the one on the left | 1 way |
| Two lumps, in two waves | 1 way | 1 way, "one here, one there" | 1 way |

If all ways are equally likely, coins end up together in 2 cases out of 4, but lumps in 2 out of 3. Lumps gather in the same wave more often than chance allows for separate things. The light of a glowing body only comes out right if you count its photons in the second way.

**Particles can be made and destroyed.** Push a wave up by one step, and there is one more particle. This is how motion can turn into matter in {@ch:spacetime}. The energy of a collision goes into a field and lifts it by a step. The price of a step is $\hbar\omega$, and since no wave swings more slowly than $m$, it is at least $mc^2$:

| One step in | costs at least |
|---|---|
| a radio wave of 100 MHz | 0.0000004 eV |
| green light of 500 nm | 2.5 eV |
| the electron field | 511,000 eV |
| the Higgs field | 125,000,000,000 eV |

The photon has no mass, so a step can be as cheap as you like. That is why every warm thing makes photons all the time, and why nobody has ever seen a Higgs particle fly out of a candle.^[In truth an electron costs twice as much as the table says. It has charge, and charge is conserved, so it has to be made together with a positron. Later chapters explain both.]

It also shows why {@ch:quantum} was not the whole story. Squeeze an electron into a space much smaller than its length $\hbar/mc$, 386 fm. By {@eq:uncertainty} its momentum is then so uncertain that the energy is enough to make more electrons. At that point "where is *the* electron?" is no longer a good question. A theory that holds the number of particles fixed cannot work at small distances, and a field can.

**There is one field for each kind of particle**: an electron field, an up-quark field, a photon field, all of them everywhere. Each has its own tie, and so its own mass. This raises a new question, which we will have to leave for now. What sets the stiffness of the tie? {@ch:higgs} finds that for many fields the tie is the work of another field.

One warning. The ladder of this chapter has no top, so any number of lumps can share one wave. That holds for photons and other bosons. The electron field has a twist: each of its ladders has only two rungs, none and one. {@ch:dirac} shows where that comes from. The rest of what we have found holds for electrons as well: they are lumps of one field, with energy $\hbar\omega$ and momentum $\hbar k$, and all exactly alike.

::: cards
Q: Why are all electrons exactly alike?
A: They are excitations of one and the same field.
Q: What is the least energy that makes a new particle, and why?
A: mc², because no wave of a field with mass m swings more slowly than at k = 0.
Q: Why is a visible ripple on a row of springs not a picture of one particle?
A: It contains a great many lumps, and no definite number of them. A state with exactly one lump has no definite height.
:::

## Emptiness is busy

We put the ½ aside. Now take it back. A quantum spring cannot sit still at the bottom, so its lowest energy is $\tfrac12\hbar\omega$, and its position is spread out even then. Each wave of the field is such a spring. So even with no particles at all, each wave has the energy $\tfrac12\hbar\omega_k$, and its height is uncertain, like the paths in {@fig:pimc}. Empty space, the **vacuum**, is the lowest state of all the fields together. It is not the same as nothing.

{{fig vacuum wide | The vacuum of a field on a flat sheet, simulated by drawing each wave at random with the spread of its lowest rung. No particle is present. Left and right use the same random numbers and differ only in how fine the smallest waves are.}}

Read this figure with care. It shows what you might find if you could measure the field at every point at one moment. Measure again on a fresh copy, and you would find another pattern of the same kind. It is not a film of things that pop up and vanish. The vacuum is the lowest state, and like the lowest state of an atom it does not change with time. What is uncertain is the result of a measurement.

The two halves of the figure warn of trouble. The right one includes waves eight times as short, and its jitter is three times as strong. The finer you look, the wilder it gets, and there is no sign of an end. Now add up the energy. If you count waves up to twice the wave number, then in three directions of space you have $2\times2\times2=8$ times as many of them, and the shortest ones have twice the frequency. So each time you halve the shortest wavelength, the energy in every litre of empty space grows 16 times. If there is no shortest wave, the sum is infinite.

Can that be true? For most purposes it does not matter, because only *differences* of energy can be felt, and the vacuum is the same everywhere. But you can make a difference. Put two metal plates very close together in empty space. The electromagnetic waves between them have to fit between the metal, as the waves on a guitar string have to fit between its ends, while outside any wave is allowed. Work out how the total of all the $\tfrac12\hbar\omega$ changes with the distance, and it stays finite. The plates should attract each other. Hendrik Casimir predicted this in 1948. At a distance of 1 µm, the pull is some 600 times weaker than the weight of a sheet of paper of the same size. In 2002 an Italian group measured it between two parallel surfaces, 0.5 to 3 µm apart, and found the predicted strength within their error of 15%.

It is a fine success, but be careful what you take it to prove. The same force can also be worked out as one between the charges in the two plates, without ever speaking of the energy of the vacuum. So whether the vacuum by itself holds energy is still open. We will meet the busy vacuum twice more: when particles interact with it ({@ch:loops}), and when we ask why its energy does not make space curl up under gravity ({@ch:open}).

::: cards
Q: What is the vacuum?
A: The lowest energy state of all fields. No particles, but every wave of the field still has its zero-point jitter.
Q: Does the jitter of the vacuum mean that things flicker in and out as time goes by?
A: No. The vacuum does not change with time. Only the result of measuring the field is uncertain.
Q: What happens to the vacuum energy if you include waves half as long?
A: It grows 16 times: 8 times as many waves, with twice the frequency. Without a shortest wave it has no limit.
:::

## What is still missing

We have particles now, but nothing ever happens to them. The bars in {@fig:rowwaves} never change, so the number of lumps in each wave never changes either. Ripples pass right through one another. A world like this has light and electrons, but no light ever comes from an electron. No particle is made, no atom holds together, and nobody could see anything.

The fault lies in the springs. All pulls were proportional to the heights, and that is why the waves ignored each other. So let us spoil it. Go back to the live figure, start with wave 3 alone, and switch to a tie that gets stiffer the further it is stretched.

{{fig mix wide | The row starts with wave 3 alone. Left: with plain springs it keeps all its energy for ever. Right: with a tie that stiffens, other waves gain energy at its expense. (Each line is averaged over about one swing. Some of the energy is in the extra stretch of the tie, and is not shown.)}}

Give it a quarter of a minute. Waves 1 and 5 begin to move too, although nobody set them off. Energy goes from wave to wave. And in a quantum field, energy that leaves one wave and enters another means that particles vanish here and appear there. This is how things happen in the world.

In the language of the action, plain springs have terms with the field squared, that is, two fields multiplied together. To let waves disturb each other, you need a term with *three or more* fields multiplied together. Such a term is called an **interaction**. The fields may be of different kinds. A term with two electron fields and one photon field, for example, lets an electron give off light.

But if ripples can only be made and swallowed, how does one particle *push* another that is some distance away? {@ch:forces} adds an interaction and finds out.

::: problems
P: A string of light bulbs radiates 10 W of yellow light (590 nm). How many steps per second does it add to the electromagnetic field?
S: One photon has $E=2\pi\hbar c/\lambda = 1240/590 = 2.10$ eV $=3.4\times10^{-19}$ J. So $10/3.4\times10^{-19} = 3\times10^{19}$ per second. With so many steps, you never notice the ladder.
P: Three neighbouring masses are at heights 1, 5 and 3. The neighbour springs pull by 1 per unit of difference, and the tie by ½ per unit of height. What is the pull on the middle mass? At which height would it feel none?
S: From the neighbours: $(1-5)+(3-5) = -6$. From the tie: $-2.5$. Together $-8.5$, downwards. At the height $h$ the pull is $(1-h)+(3-h)-\tfrac12h = 4-2.5h$, which is zero at $h=1.6$. Without the tie it would be zero at the average of the neighbours, 2.
P: On a row with $m=5$, a wave has $k=12$. What are its frequency and the speed of a packet? The wave holds four lumps. What are their total energy and momentum (with $\hbar=1$), and what mass do they give?
S: $\omega=\sqrt{144+25}=13$, and the speed is $12/13$, or 92% of light speed. Four lumps have the energy 52 (above the vacuum) and the momentum 48. $\sqrt{52^2-48^2}=\sqrt{400}=20$, which is four times 5: four particles, moving together.
P: In the row of two masses, make the spring between them stiffer: 4 instead of 1.5, with ties of stiffness 1. Which frequencies does it have now? Which motion does not notice the change?
S: In step, the spring between them is not stretched, so the frequency is still 1. Opposite, the stiffness is $1+2\times4=9$ and the frequency is 3.
P: Three lumps are spread over two waves. In how many different ways can this be done, and in what share of them are all three together? Compare with three coins in two boxes.
S: Lumps: only the numbers count, so 3–0, 2–1, 1–2 and 0–3 are 4 ways, and in 2 of them, a half, all are together. Coins: $2\times2\times2=8$ ways, with all together in 2 of them, a quarter. With more lumps the difference grows. This crowding into one wave is what makes a laser possible.
P: Show that a packet of waves in a field with mass $m$ moves at the speed $k/\omega$, and that this equals the speed $p/E$ from {@ch:spacetime}.
S: A packet moves at the slope of the curve, $\dd\omega/\dd k$. From $\omega^2=k^2+m^2$, $2\omega\,\dd\omega = 2k\,\dd k$, so the slope is $k/\omega$. With $p=\hbar k$ and $E=\hbar\omega$ this is $p/E$.
P: In the listing, the massless ripple with $k=2$ was a little slower than light, 0.996. Why?
S: The computer's row has a real spacing, $dx=0.1$. Waves only a few dozen steps long feel that the row is made of pieces, and lag. On a lattice $\omega = \frac{2}{dx}\sin\frac{k\,dx}{2}$ (for small time steps), whose slope at $k=2$ is $\cos(0.1)=0.995$, a little less than 1. If space itself were grainy, very energetic light would lag in the same way.
P: What would a field with a *negative* $m^2$ do?
S: Then $\omega^2=k^2-|m^2|$ is negative for long waves, so $\omega$ is imaginary and the wave grows like $\e^{|m|t}$ instead of swinging. The tie *pushes* the field away from zero. Zero is then not the vacuum, but the top of a hill, and the field rolls off to somewhere else. That is how the Higgs field works ({@ch:higgs}).
:::
