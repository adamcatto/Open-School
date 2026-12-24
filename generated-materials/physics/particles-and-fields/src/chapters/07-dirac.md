---
id: dirac
n: 7
part: Fields
title: Spin and antimatter
lede: Matter needs two full turns to come back to where it began. Taking that seriously, together with relativity, forces antimatter to exist.
---

The last chapter ended with two puzzles about the straight lines in its drawings. A line of matter can be tilted until it runs backwards in time, and then it stands for a positron, the electron's twin of opposite charge. Why should a world with matter need its opposite? And photons pile into one wave by the billion, while the electrons of an atom refuse to share theirs. Why?

The way to both answers begins with one strange fact. **Turn an electron through a full circle, and it is not back where it began.** The arrow of its amplitude points the other way, and only a second full turn brings it back. In this chapter we first find out how anyone could know that. Then we follow the minus sign. It keeps electrons apart, and so gives matter its size. And when Paul Dirac looked for an equation that obeys relativity, half-turning electrons came out of it by themselves, with antimatter as an unwanted extra. At the end we use all of it to predict a real experiment, and find that quarks have a hidden property.

## An arrow with only two answers

An electron is a small magnet. Besides its charge, it has a north and a south pole, like a compass needle. How is such a tiny needle pointing? You can ask with a larger magnet, one that is stronger near one of its poles than near the other. It pulls a needle that points one way up, a needle that points the other way down, and a needle that lies sideways not at all.

Otto Stern and Walther Gerlach did this in 1922 with a thin beam of silver atoms. A silver atom is as magnetic as its one outermost electron. The atoms came out of an oven, so their needles should point in all directions, and the beam should have been smeared into a broad band. It split in two. The two parts were 0.2 mm apart, and every atom had gone either up or down. Turn the magnet on its side, and the beam splits into left and right in the same way. **Whatever direction you ask about, there are only two answers.**

What makes the electron a magnet is its **spin**. A current that goes round in a circle makes a magnet, so it is tempting to think of a small charged ball that turns on its axis. That does not work. The spin has a known size: measured along any direction it is $+\tfrac12\hbar$ or $-\tfrac12\hbar$, never anything else. By everyday mechanics, a ball with the electron's mass and a radius of $10^{-19}$ m, which is about as large as experiments still allow, would have to turn so fast that its equator moves at nearly five million times the speed of light. So nothing is known to go round inside an electron. But its spin is real rotation in one sense: it adds to the turning of ordinary things, and the total is conserved. The number ½ gives the property its name, **spin ½**. "Up" and "down" mean the two answers along some direction that you have chosen.

### The second magnet

Now ask twice. Take only the atoms that went up in the first magnet, and send them through a second one. If the second stands like the first, all of them go up again. So the first magnet really did prepare them. If the second is upside down, none of them go towards its "up" side.

What if it is tilted halfway between, by 90 degrees? Each atom must still give one of two answers, and nothing favours either. Half go one way and half the other. At other tilts the share falls smoothly from all to none:

| Tilt $\theta$ of the second magnet | Share that goes "up" along it |
|---|---|
| 0° | 100% |
| 60° | 75% |
| 90° | 50% |
| 120° | 25% |
| 180° | 0% |

{@ch:quantum} said that a chance is the square of an amplitude. So look for the amplitudes behind this table. An atom that was prepared "up" has two amplitudes, one for each answer of the second magnet, and their squares add to 1. Two numbers whose squares add to 1 are the sides of a right-angled triangle whose long side is 1. That is an arrow of length 1, drawn on a sheet where one axis means "up along the second magnet" and the other means "down along it".

At a tilt of 0° the arrow lies along the first axis: up for certain. At 180° it lies along the second axis: down for certain. Now look at the angle between these two axes. It is 90 degrees, although the magnet was turned by 180. **The arrow on the sheet turns half as far as the magnet does.** At a tilt of $\theta$ its two sides are

$$\begin{gathered}\text{amplitude for up} = \cos\tfrac\theta2\\[3pt] \text{amplitude for down} = \sin\tfrac\theta2.\end{gathered}$$ {#eq:half}

Check it with the table. At 60 degrees, $\cos30°=0.866$, and its square is 0.75. At 90 degrees, $\cos45°=0.707$, and its square is 0.5.

{{widget tilt | Left: the first magnet's "up" (dashed) and the tilted second magnet. Right: the two amplitudes, as the sides of an arrow that turns half as far. Send atoms, and compare the counts with the squares. | tilt-p | Top: the second magnet, tilted against the first (dashed). Below: the arrow whose sides are the amplitudes for "up" and "down" along the second magnet. It turns half as far. Opposite magnets give arrows at right angles.}}

The half was forced on us. "Up" and "down" are opposite directions in space, but as answers they exclude each other completely, and in the sheet of amplitudes that means a right angle. This is the whole secret of spin ½.

Now do what no one has a reason to do with a magnet: keep turning. At 360 degrees the magnet stands as it did at the start, and the atoms all go up again. But the arrow on the sheet has turned by 180 degrees. The amplitude is not $+1$. It is $-1$.

::: cards
Q: What did Stern and Gerlach see when they sent silver atoms past an uneven magnet?
A: Two separate spots instead of a smear. Along any direction, spin ½ has only two answers.
Q: An atom is prepared "up". What is its amplitude for "up" along an axis tilted by θ?
A: cos(θ/2). The chance is its square.
Q: Why does the amplitude turn by half the angle?
A: Up and down are 180° apart in space, but as answers they exclude each other, so their amplitudes are only 90° apart.
:::

## Can a minus sign be seen?

You may object that the sign means nothing, since the square of $-1$ is 1. For one atom and one magnet, that is right. No experiment on a single beam can tell it from $+1$.

But the arrows of {@ch:quantum} had the same problem, and they showed themselves when there were *two* ways to the same place. So give a particle two ways, and turn it on one of them only. If the amplitudes of the two ways are equal, they add up, and the particle arrives. If one of them has got a minus sign, they cancel.

Neutrons are good for this. They have spin ½ too, they are small magnets, and they have no charge that would disturb the experiment. A magnetic field makes the spin of a neutron turn steadily about the direction of the field, so you can choose the angle by choosing the strength. In 1975 a group working at the reactor in Grenoble split a beam of neutrons in a perfect crystal, let one half pass a magnet, and brought the halves together again. Then they raised the field slowly and watched the brightness of the beam.

{{fig flip wide | Left: one beam of neutrons takes two ways, and is turned by a magnet on one of them (a sketch). Right: the computed brightness behind the crystal. After a turn of 360° the two halves cancel, and only after 720° is the beam as bright as at the start. If a full turn changed nothing, the dashed curve would be seen.}}

If a full turn brought everything back, the brightness would repeat every 360 degrees. It repeated about every 704 degrees, with an uncertainty of some 40, mostly because the field was hard to measure. That fits 720 and rules out 360. The turned neutrons were back in direction, and their amplitude was reversed.

### Two turns in your own hand

Does it make sense that something can tell one turn from two? You can feel it. Hold a cup on your flat palm and turn it a full circle under your arm, keeping it level. The cup is back, but your arm is twisted. Turn it *once more the same way*, over your head this time, and the twist is gone.

The cup alone cannot tell one turn from none. The cup *together with its connection to the rest of the world* can, and for it two turns are the same as none. This is a fact about turning in three dimensions, and it has nothing to do with elbows. A belt with one end held fast shows the same. So space leaves room for things that need two turns. The electron does not have an arm. Its amplitude keeps the count.

{{widget spin | Turn a particle. Left: where its spin points. Right: its amplitude, on a strip with one twist. After one full turn, the arrow is back and the amplitude is not. | spin-p | The spin of an electron as it is turned about. After 360° the arrow points as before, but the amplitude has changed sign. Only after 720° is everything back, as on a strip of paper with one twist.}}

Turn the particle once in the live figure, and stop at 360 degrees. Follow the small arrow on the strip: it has gone all the way round and points out of the other edge.

We can now sort fields by what a turn does to them.

| What the field has at each point | Back after a turn of | Spin | Examples |
|---|---|---|---|
| one number | any angle: it never changes | 0 | the Higgs field |
| an arrow in space | 360° | 1 | photon, gluons, W and Z |
| a pair of amplitudes, as in {@eq:half} | 720° | ½ | electron, neutrino, quarks |

The pair in the last row is called a **spinor**. In general both of its amplitudes are complex numbers, the arrows of {@ch:quantum}. The electron field is a field of spinors. All particles of matter have spin ½, and that is the difference between them and the carriers of forces.

::: math Rotations by matrices
A rotation about the unit axis $\mathbf n$ acts on a two-component spinor $\chi$ as

$$U = \e^{-\i\theta\,\mathbf n\cdot\boldsymbol\sigma/2} = \cos\tfrac\theta2 - \i\,\mathbf n\cdot\boldsymbol\sigma\,\sin\tfrac\theta2,$$

with the **Pauli matrices**

$$\sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad\sigma_2=\begin{pmatrix}0&-\i\\\i&0\end{pmatrix},\quad\sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.$$

For a turn about the second axis, $U$ takes $(1,0)$ to $(\cos\tfrac\theta2,\sin\tfrac\theta2)$, which is {@eq:half}. At $\theta=2\pi$, $U=-1$. These $2\times2$ matrices, with $U^\dagger U=1$ and determinant 1, form a set called **SU(2)**. Every rotation in space belongs to two of them, $U$ and $-U$. What defines rotations is how the small ones fail to commute: $\left[\tfrac{\sigma_1}2,\tfrac{\sigma_2}2\right] = \i\,\tfrac{\sigma_3}2$, and so on round the circle, where $[A,B]=AB-BA$. Any set of three matrices with this rule describes something that can be rotated. The smallest ones, apart from zeros, are $2\times2$. SU(2) will return in {@ch:colour} in a completely different role.
:::

::: cards
Q: What happens to the amplitude of a spin-½ particle after a turn of 360°?
A: It changes sign. It takes 720° to come back.
Q: How can the minus sign from a full turn be seen, if chances are squares?
A: Let the particle take two ways and turn it on one of them only. The two amplitudes then cancel. It was done with neutrons in 1975.
Q: What spins do matter particles, force carriers and the Higgs boson have?
A: ½, 1 and 0.
:::

## Two that are alike

Now to the electrons that will not share. {@ch:fields} found that all electrons are steps in one field, so they are alike in every way. Take two of them, one here and one there, and swap them. Nothing that you can measure may change. What does that say about their joint amplitude?

It may be multiplied by some factor, as long as the square stays the same. Swap them again, and everything is back in its old place, so the factor used twice must give 1. There are two numbers that do this: $+1$ and $-1$. Nature uses both.

- **Bosons** have the factor $+1$. The amplitude is the same after the swap.
- **Fermions** have the factor $-1$. The amplitude changes sign.

This looks as harmless as the sign after a full turn. See what it does when two particles meet. Let one be in a wave with the amplitude $a$ at some spot, and the other in a wave with the amplitude $b$ there. What is the chance to find both at this spot? Take $a=0.6$ and $b=0.5$.

If the two are of different kinds, the amplitude is $a\times b=0.3$, and the chance is 0.09. If they are alike, there are two ways: the first particle is in wave $a$ and the second in $b$, or the reverse. For bosons the two ways add, for fermions they are subtracted, and dividing by $\sqrt2$ keeps the total chance at 1:

| Kind | Joint amplitude at the same spot | Chance |
|---|---|---|
| different | $0.3$ | 0.09 |
| bosons | $(0.3+0.3)/\sqrt2=0.42$ | 0.18 |
| fermions | $(0.3-0.3)/\sqrt2=0$ | 0 |

Bosons are found together *twice* as often as strangers would be. Fermions are never found together.

{{fig exchange wide | The joint wave of two particles on a line. The dashed line is where both are at the same place. Bosons crowd along it. For fermions the wave vanishes there: they keep apart, though no force acts.}}

Every point of a square in {@fig:exchange} is a pair of places, one for each particle. For fermions, the chance is not only zero on the dashed line but small on both sides of it. No force pushes them apart. The arrows of the two ways cancel, as at a dark stripe behind two slits.

The same holds for waves as for spots. Try to put two fermions into the *same* wave. Swapping them then does nothing at all, and yet it must change the sign. So the amplitude is equal to minus itself, and the only number that does that is zero. **Two identical fermions are never in the same state.** This is the **exclusion principle**, found by Wolfgang Pauli in 1925. Bosons do the opposite. The factor of 2 in the table grows with the crowd: if $n$ bosons are in a wave already, the next one is $n+1$ times as likely to join it. That is how a laser gets so many photons into one.

### What a swap has to do with a turn

Electrons, neutrinos and quarks are fermions, and photons and gluons are bosons. That is no accident. **Half spin always goes with the factor $-1$, and whole spin with $+1$.**

Try to see why with a belt. Hold one end in each hand, and let the two ends stand for the two particles. Swap your hands, keeping each end facing the way it did. The belt now has a twist, and it is the same twist that you get by turning one end through 360 degrees. So as far as connections go, swapping two things *is* turning one of them round once. If one full turn gives a minus sign, so does the swap.

This picture is due to Richard Feynman among others, and it is a good reason but not a proof. It takes for granted that nature counts twists in that way. The real proof, which Pauli gave in 1940, needs relativity and quantum fields together, and no one has managed to make it short.

::: cards
Q: Why must swapping two identical particles multiply the amplitude by +1 or −1?
A: Swapping twice brings everything back, so the factor times itself is 1.
Q: Why can two fermions not be in the same state?
A: Swapping them changes the sign of the amplitude; for equal states it would equal minus itself, so it is zero.
Q: What decides whether a particle is a boson or a fermion?
A: Its spin. Whole spin: boson. Half spin: fermion.
:::

## Matter takes up room

What does this rule do to a crowd of electrons? Take the simplest trap from {@ch:quantum}, two hard walls. The waves that fit have the energies 1, 4, 9, 16, in units of the lowest. Put in six electrons, let them lose as much energy as they can, and ignore the forces between them.

If they were bosons, all six would go into the lowest wave, with a total energy of 6. Electrons cannot. A state is a wave *and* a direction of spin, so each wave has two places, one for up and one for down. Two electrons go into the first wave, two into the second, and the last pair has to go into the third. The total is $2\times1+2\times4+2\times9=28$.

{{widget fill | Particles in a box, in their lowest state. Compare bosons with electrons, add particles, and squeeze the box. | fill-p | Six particles between two walls, in their lowest state. Bosons all share the lowest wave. Electrons fill the waves from below, two in each, one for each direction of spin.}}

Take ten particles, which you can set in the live figure. As bosons they have an energy of 10, as electrons 110. Now make the box narrower. All steps grow, so squeezing costs energy in both cases, but the electrons have eleven times as much to pay. With a thousand electrons the ratio is over 80,000. **The more electrons you squeeze together, the harder each one resists**, because every newcomer must take a faster wave than those already there.

### How we know: the third electron

Atoms show it directly. You can measure the energy it takes to pull one electron out of an atom.

| Atom | Protons | Energy to remove one electron |
|---|---|---|
| hydrogen | 1 | 13.6 eV |
| helium | 2 | 24.6 eV |
| lithium | 3 | 5.4 eV |

Helium holds its electrons more tightly than hydrogen, since it has twice the charge in its nucleus. Lithium has three times the charge. If its third electron could join the other two in the lowest wave, it should be harder still to remove: the same estimate that gives 23 eV for helium gives 34 eV for such a lithium. The measured value is six times smaller. The third electron is not in the lowest wave. That one is full, so it sits further out, loosely held.

All of chemistry follows this pattern. Lithium gives its outer electron away easily, and so do sodium and potassium, which also have a single electron outside full shells. Helium has a full shell and gives nothing away. If electrons were bosons, all atoms would be small, tight and nearly alike.

It also completes an answer that {@ch:quantum} began. One electron resists being squeezed because of the uncertainty principle. Many of them resist far more, because they must also stay out of each other's states. Together these two effects keep the atoms of your hand from sinking into those of the table.

::: cards
Q: Six electrons sit in a box whose waves have the energies 1, 4 and 9. What is the lowest total energy?
A: Two in each wave: 2 × (1 + 4 + 9) = 28. Bosons would have 6.
Q: Why is it so easy to pull one electron off a lithium atom?
A: The lowest wave is full with two electrons, so the third sits further out.
:::

## The square root that found antimatter

We know what an electron does when it is turned. We still have no equation for how its field moves. In 1928 Paul Dirac went to look for one.

The field equation of {@ch:fields} came from $E^2=p^2+m^2$. It treats time in a different way from Schrödinger's equation, where $E$ stands alone and not squared, and where the amplitude now decides everything that comes later. Dirac wanted both: relativity, and an $E$ that stands alone. So he needed the square root of $p^2+m^2$. Writing $\sqrt{p^2+m^2}$ does not help, since nobody can say what the root of "how fast does it change along space" is. He looked for something plainer, a sum of $p$ and $m$, each with a factor in front:

$$E = \alpha\,p + \beta\,m .$$

Let us see what $\alpha$ and $\beta$ have to be. Square the right side, being careful about the order:

$$\alpha^2\,p^2 + \beta^2\,m^2 + (\alpha\beta+\beta\alpha)\,pm .$$

For this to be $p^2+m^2$, we need $\alpha^2=1$ and $\beta^2=1$. And the last bracket has to vanish. With ordinary numbers it cannot. If $\alpha$ and $\beta$ are 1 or $-1$, the bracket is 2 or $-2$.

Dirac asked whether they have to be numbers at all. There are things that you can multiply for which the order matters, so that $\alpha\beta$ could be *minus* $\beta\alpha$. The simplest are small square tables of numbers, called **matrices**. To multiply two of them, go along a row of the first and down a column of the second, multiply the numbers that meet, and add. Here are two that work:

$$\alpha=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\qquad \beta=\begin{pmatrix}0&1\\1&0\end{pmatrix}.$$

Try them on easy numbers. Let $p=3$ and $m=4$, so that $E^2$ should be $9+16=25$. The sum $\alpha p+\beta m$ is one table, and we multiply it by itself:

$$\begin{pmatrix}3&4\\4&-3\end{pmatrix}\begin{pmatrix}3&4\\4&-3\end{pmatrix} = \begin{pmatrix}25&0\\0&25\end{pmatrix}.$$ {#eq:root}

For the upper left corner, $3\times3+4\times4=25$. For the upper right one, $3\times4+4\times(-3)=0$. The mixed terms are gone, and what is left is 25 times the table that changes nothing. **We have a square root of $p^2+m^2$ with no root sign in it.** The price is that it does not act on one number. It acts on a list of two.

Space has three directions, so three factors $\alpha$ are needed, and $\beta$ besides: four tables, each with the square 1, and each pair with $\alpha\beta=-\beta\alpha$. Among $2\times2$ tables there are three of this kind and never a fourth. The smallest that offer four are $4\times4$. So **the electron field must have four components**. In the usual notation the four tables are called $\gamma^\mu$, one for time and three for space, and the equation reads

$$\begin{gathered}(\i\gamma^\mu\partial_\mu - m)\,\psi = 0\\[3pt] \gamma^\mu\gamma^\nu+\gamma^\nu\gamma^\mu = 2g^{\mu\nu}.\end{gathered}$$ {#eq:dirac}

This is the **Dirac equation**. In words: change in time, change along space and mass, each with its own table in front, add up to nothing. The second line is the rule that makes the mixed terms cancel, and $g^{\mu\nu}$ holds the signs $(+,-,-,-)$ of {@eq:interval}. It is the same rule as for $\alpha$ and $\beta$, written so that time and space are treated alike.

::: math From α and β to γ
In three directions, $E=\boldsymbol\alpha\cdot\mathbf p+\beta m$ with $\alpha_i\alpha_j+\alpha_j\alpha_i=2\delta_{ij}$, $\alpha_i\beta+\beta\alpha_i=0$ and $\beta^2=1$. One choice, in blocks of $2\times2$, is

$$\alpha_i=\begin{pmatrix}-\sigma_i&0\\0&\sigma_i\end{pmatrix},\qquad \beta=\begin{pmatrix}0&1\\1&0\end{pmatrix}.$$

For a wave $\psi$, energy and momentum are $\i\partial_t$ and $-\i\nabla$ ({@ch:quantum}), so $\i\partial_t\psi = (-\i\boldsymbol\alpha\cdot\nabla+\beta m)\psi$. Multiply by $\beta$ from the left and call $\gamma^0=\beta$, $\gamma^i=\beta\alpha_i$. This is {@eq:dirac}, with the matrices of the listing below. Applying $\i\gamma^\mu\partial_\mu$ twice gives $-\partial^2\psi=m^2\psi$, so each component obeys {@eq:kg}.

No $2\times2$ matrix can be the fourth: any one of them is a sum $a+\mathbf b\cdot\boldsymbol\sigma$, and requiring $M\sigma_i=-\sigma_iM$ for all three $i$ forces $a=0$ and $\mathbf b=0$.
:::

The next program checks the rule and then uses the tables. The first two lines of its output test it on a particle with $E=5$ and the momentum $(1,2,3)$, for which $E^2-p^2=25-14=11$. The next two turn a spinor by one and by two full turns. We come to the rest at the end of the chapter.

{{code dirac.py | Dirac's matrices at work}}

### Spin comes out by itself

Why four components? Look at the three tables that the $2\times2$ case offers. They are the Pauli matrices, the ones that describe spin ½ in the box above. When you turn your axes and ask that {@eq:dirac} keeps its form, the components of $\psi$ have to turn too, by *half* the angle. Two of the four are the electron's spin, up and down. Dirac had not put spin in. He had asked for relativity and an $E$ that stands alone, and the electron's half turn came out.

With it came the strength of the electron as a magnet. It is given as a number $g$, which compares the magnet with the amount of spin. A turning ball whose charge is spread out like its mass would have $g=1$. Experiments had found about 2, and nobody knew why. Dirac's equation gives 2.

::: math Why the electron is a magnet of strength 2
Add an electromagnetic field, by the rule that {@ch:gauge} will derive, $\mathbf p\to\boldsymbol\pi=\mathbf p-q\mathbf A$. At low speed, the Dirac equation gives a kinetic energy of $(\boldsymbol\sigma\cdot\boldsymbol\pi)^2/2m$. Now $\sigma_i\sigma_j = \delta_{ij}+\i\epsilon_{ijk}\sigma_k$, and the components of $\boldsymbol\pi$ do not commute, because $\mathbf p$ differentiates $\mathbf A$:

$$\begin{aligned}\frac{(\boldsymbol\sigma\cdot\boldsymbol\pi)^2}{2m} &= \frac{\boldsymbol\pi^2}{2m} - \frac{q}{2m}\,\boldsymbol\sigma\cdot\mathbf B\\[3pt] &= \frac{\boldsymbol\pi^2}{2m} - g\,\frac{q}{2m}\,\mathbf s\cdot\mathbf B,\end{aligned}$$

with $\mathbf s=\boldsymbol\sigma/2$ and $g=2$. The next chapter computes the small departure from 2.
:::

::: cards
Q: What was Dirac looking for, and what did he find besides?
A: An equation linear in energy and momentum whose square gives E² = p² + m². It came with spin ½ and antimatter.
Q: Why can the factors α and β in E = αp + βm not be ordinary numbers?
A: The mixed terms must cancel, αβ = −βα, while α² = β² = 1. Only things whose order matters, such as matrices, can do that.
Q: How many components does the electron field have, and why?
A: Four. Three directions and the mass need four matrices that cancel in pairs, and the smallest are 4 × 4.
:::

## The other two components

Spin explains two of the four components. What are the other two?

Go back to the easy numbers. The table in {@eq:root} has the square 25. But 25 has two roots, and the table has room for both. For one list of two numbers it acts like $+5$, and for another like $-5$. (Try it: the list $(2,1)$ becomes $(3\times2+4\times1,\ 4\times2-3\times1)=(10,5)$, five times itself. The list $(1,-2)$ becomes $(-5,10)$, minus five times itself.) So for every solution with the energy $E$, the equation has one with $-E$.

{{fig branches wide | The energies that Dirac's equation allows, against momentum. The upper curve is the ordinary electron. The lower one is its mirror image. Between them lies a gap of twice the electron's rest energy.}}

This is a disaster. Things fall to where the energy is lower. An electron on the upper curve could give off light and drop to the lower one, and then further down, without end. Atoms would not last. The equation got the spin and the magnet right, so Dirac did not want to give it up, and he struggled with the lower curve for three years.

In 1930 he tried this: all the states of the lower curve are full already, and the exclusion principle keeps anyone else from falling in. If one electron were missing down there, the hole would act like a particle with a positive charge. At first he hoped that the hole was the proton. But others, among them Hermann Weyl and Robert Oppenheimer, showed that a hole must have the *same* mass as the electron, and the proton is 1,836 times as heavy. In 1931 Dirac gave in and wrote that a hole would be a new kind of particle, unknown to experiment.

Today no one needs the full sea. {@ch:fields} had already met waves that turn both ways. A field contains one part that turns like $\e^{-\i Et}$ and *takes out* a particle, so the energy falls by $E$. The other part turns like $\e^{+\i Et}$ and *puts one in*, so the energy rises by $E$. The lower curve is this second part. Its energy is not negative. We had read "put in $+E$" as "take out $-E$".

But what is put in? The field equation is only consistent with a conserved charge if both parts of the electron field change the charge by the same amount. Taking out an electron, with its charge of $-1$, changes the total by $+1$. So the thing that is put in must have the charge $+1$. **The electron field takes out electrons and puts in something with the same mass, the same spin and the opposite charge.** That is the **positron**, and such a twin is called an **antiparticle**.

### Why relativity insists

You might suspect that this is only a trick to save one equation. It is not. The reason lies in two facts that you know from earlier chapters, and it holds for every charged particle, whatever its spin.

The first is from {@ch:spacetime}. If two events are so far apart that light cannot get from one to the other in time, then observers disagree about which came first. The second is from {@ch:quantum}. A particle with a well-known energy cannot also have an exact place, so its amplitude does not stop sharply at the edge of the light cone. A little of it leaks out, to a distance of about $\hbar/mc$, which is 386 fm for an electron.

Put the two together. In the left half of {@fig:antimatter} an electron is scattered at A and then again at B. The two events are 1.3 units apart in space and 0.4 in time, with units in which light covers one of space in one of time. Light could not have made it from A to B, so this path lies in the part that leaks. It still has an arrow, and that arrow has to be added with the rest.

{{fig antimatter wide | One line through spacetime, in which an electron is scattered twice. Observer 1 sees one electron throughout. For observer 2, moving fast, the order of the two events is reversed: in between there are three particles, and one of them has the opposite charge.}}

Now let an observer fly past at 62% of the speed of light. By {@eq:boost} the time between the two events is for them proportional to $0.4-0.62\times1.3=-0.41$. It is negative. B happens *first*. What do they see? At first there is one electron on its way to A. Then, at B, something happens although this electron has not arrived anywhere yet: another electron flies off from B. Charge is conserved, so a charge of $+1$ must have appeared at B with it. It flies to A, meets the first electron there, and both vanish. For a while there are three particles, with charges $-1$, $-1$ and $+1$, and the total is $-1$ all along.

Both observers are right, and both must find the same chances. So if the first one's world has electrons, the second one's world must have positrons, and there is only one world. **Relativity and quantum mechanics together demand an antiparticle for every particle.** A particle with no charge of any kind, like the photon, can be its own.

This also answers the first puzzle. The line in a drawing may be tilted because the same line *is* an electron for one observer and a positron for another.

### The track that bent the wrong way

In August 1932 Carl Anderson was photographing the tracks of particles from the sky. His cloud chamber was a glass vessel of damp air in which a fast charged particle leaves a line of droplets. It stood in a strong magnet, which bends the tracks of positive and negative particles in opposite directions. One track had the curve of a positive particle.

There was a simple way out: it could be an ordinary electron flying the other way. But Anderson had put a plate of lead across the middle. A particle loses energy in lead, and a slower one is bent more strongly. The track was bent more above the plate than below it, so the particle had come from below, and it was positive.

Could it be a proton? From the bend, a proton would have had an energy of 300,000 electronvolts. Such a slow proton stops after about 5 mm of air. This track went on for more than 5 cm. So the particle was far lighter than a proton. Of 1,300 photographs, 15 showed positive particles of this kind going through the lead. In {@ch:spacetime} you have already met the positron at work: hospitals use the two photons that appear when it meets an electron.

::: cards
Q: What did Dirac's equation contain that he did not want?
A: For every solution with energy E, one with −E.
Q: How does quantum field theory read the solutions with negative energy?
A: As the part of the field that puts in an antiparticle with positive energy, instead of taking out a particle.
Q: Why must every particle have an antiparticle?
A: Quantum particles leak outside the light cone, where the time order depends on the observer. A particle going from A to B for one is an opposite charge going from B to A for another.
Q: How did Anderson know that his track was not an electron flying the other way?
A: The track was bent more strongly on one side of a lead plate. The particle loses energy in the lead, so that side came later, and this gave the direction.
:::

## Left and right

There is one more thing in Dirac's equation, and the rest of this booklet depends on it. Look at the table in {@eq:root} once more:

$$\begin{pmatrix}p&m\\m&-p\end{pmatrix}.$$

Set the mass to zero. The table then has nothing off its diagonal, so the upper number of the list never touches the lower one. The field falls apart into two pieces that know nothing of each other. What are they?

In three dimensions each piece is a spinor of its own, and the difference is how the spin points as the particle flies. If it points along the flight, the particle is **right-handed**: let the fingers of your right hand curl the way it turns, and your thumb shows where it goes. If the spin points against the flight, the particle is **left-handed**. We write $\psi_R$ and $\psi_L$ for the two fields.

{{fig handed wide | Spin along the direction of flight (right-handed) or against it (left-handed). Left: a massless particle's hand is the same for everyone. Right: a heavy particle can be overtaken. It then seems to fly backwards, with the same spin, so its hand has changed.}}

For a massless particle, everyone agrees on which it is. It moves at the speed of light, so nobody can overtake it and see it fly the other way. A massless left-handed electron and a massless right-handed one would be two *different* particles.

A particle with mass can be overtaken, and then its hand is a matter of who looks. So there cannot be two separate particles, and the equation agrees: with a mass, the numbers $m$ off the diagonal join the two pieces. In the Lagrangian this is the term

$$m\left(\bar\psi_L\psi_R+\bar\psi_R\psi_L\right),$$ {#eq:massterm}

which takes out one hand and puts in the other. **Mass is what joins left and right.** For an electron at rest, $p=0$, there is nothing in the table *but* the swapping. In that sense it is a left-handed and a right-handed massless particle that keep turning into each other.

How much of each is in a moving electron? The easy numbers tell. For $p=3$ and $m=4$ we found the list $(2,1)$ for $E=5$. Its squares are 4 and 1, so an electron whose spin points along its flight is 80% right-handed field and 20% left-handed field. Its speed is $p/E=0.6$ of light. In general the shares are $\tfrac12(1+v)$ and $\tfrac12(1-v)$:

| Electron, spin along its flight | Speed | Share of $\psi_L$ |
|---|---|---|
| at rest | 0 | 50% |
| | 0.6 | 20% |
| with 1 MeV of energy of motion | 0.941 | 3% |
| with 1 GeV | 0.99999987 | 7 in 100 million |

The faster it goes, the less the mass matters, and the closer it comes to being purely of one hand.^[Two things are called "hand" here. How the spin points along the flight is *helicity*. Which of the fields $\psi_L$ and $\psi_R$ it is made of is *chirality*. Without mass they are the same. With mass they differ, and the table shows by how much.]

Why does this matter? The weak force acts *only on the left-handed field*. (It was a shock in 1957 that nature can tell left from right.) For the weak force, $\psi_L$ and $\psi_R$ have different charges. A term that takes out one and puts in the other then does not conserve charge, and {@eq:massterm} is forbidden. But electrons do have mass. To rescue it we shall need the Higgs field, in {@ch:higgs}.

::: cards
Q: What does "left-handed" mean for a particle, and when do all observers agree on it?
A: Its spin points against its direction of flight. All agree only if it is massless, because then it cannot be overtaken.
Q: What does a mass term do to the left- and right-handed parts of a matter field?
A: It joins them: it turns left-handed into right-handed and back.
Q: Why does the weak force make the electron's mass a problem?
A: It acts only on the left-handed field, so left and right have different weak charges, and a term that turns one into the other is forbidden.
:::

## A first real prediction

Everything is now in place for a real calculation. Let an electron and a positron meet head-on with equal energies. They vanish into a photon, and the photon turns into a muon and an antimuon: the middle drawing of {@fig:feyn}. In which directions do the muons fly?

You can work it out with {@eq:half} alone. At high energy the masses hardly matter, so each particle has a definite hand. Then we need two facts about the corner where they meet a photon. It joins fields of the same hand, since only the mass term swaps hands. And an antiparticle spins the opposite way round to the particle of the same field. So a right-handed electron meets a positron whose spin points *against* its own flight. The two fly in opposite directions, so their spins point the same way in space, along the electron's direction.

The muon and the antimuon come out along a new line, tilted by an angle $\theta$ from the beam. For them the same holds: their two spins point the same way along that line, either both along the muon's flight or both against it. So the question is one that you know: two spins that are "up" along the beam are asked by a magnet tilted by $\theta$.

- Both up along the new line: the amplitude is $\cos\tfrac\theta2$ for each, so $\cos^2\tfrac\theta2$ for both.
- Both down along it: $\sin\tfrac\theta2$ for each, so $\sin^2\tfrac\theta2$ for both.

These are two different outcomes, so square first and then add. At $\theta=0$ that is $1+0=1$. At 90 degrees both amplitudes are ½, and the sum is $\tfrac14+\tfrac14=\tfrac12$. So **twice as many muons should fly along the beam as straight out to the side**. For any angle,

$$\cos^4\tfrac\theta2+\sin^4\tfrac\theta2 = \tfrac12\left(1+\cos^2\theta\right).$$

{{fig angular wide | Simulated: 4,000 muon pairs drawn from the computed probability. Left: where the muons go. Right: the count against the angle, with the prediction. The shape is a fingerprint of spin: for particles of spin 0 it would be the dashed curve.}}

If muons had no spin, the picture would be upside down. The electron and positron bring one unit of spin along the beam. Two particles without spin that fly off *along* the beam have nothing to carry it with, so none would go that way, and most would go to the side. So a plot like this one tells you the spin of the particles that come out.

The number of pairs follows from what {@ch:forces} said about drawings. Two corners give a factor $\alpha$ in the amplitude and $\alpha^2$ in the rate. A cross-section is an area, and the only length there is comes from the total energy, which is called $\sqrt s$. So $\sigma$ must be $\alpha^2/s$ times a number. The full sum over spins and directions gives

$$\begin{gathered}\frac{\dd\sigma}{\dd\Omega} = \frac{\alpha^2}{4s}\left(1+\cos^2\theta\right)\\[3pt] \sigma = \frac{4\pi\alpha^2}{3s},\end{gathered}$$ {#eq:mumu}

where $\dd\Omega$ is a small patch of directions. At $\sqrt s=10$ GeV this is 0.869 nanobarn. The program above does not know these formulas. In its last part it builds the amplitude from Dirac's $4\times4$ tables and adds up all spins by brute force. The table in its output shows the count at three angles, compared with the count at 90 degrees, next to $1+\cos^2\theta$. The two agree to about 1 part in 2,000, and the rest comes from the muon's mass. Its last line is the total: 0.869 nanobarn.

::: cards
Q: At high energy, an electron and a positron make a muon pair. How does the count depend on the angle to the beam?
A: As 1 + cos²θ: twice as many along the beam as at right angles.
Q: What would the same plot look like for a pair of particles with spin 0?
A: Like sin²θ: none along the beam, most at right angles.
Q: How does the cross-section for making a muon pair change when the total energy is doubled?
A: It falls to a quarter, as 1/s. The corners give α², and an area can only come from 1/energy².
:::

## Counting quarks

Now replace the muons by quarks. Quarks have spin ½ and charge, so the photon can turn into a quark and an antiquark by the same drawing. Only one thing changes: the corner is weaker, because a quark has only $\tfrac23$ or $\tfrac13$ of the electron's charge. The amplitude is multiplied by the charge $Q$, and the rate by $Q^2$.

Nobody sees the quarks themselves. Each turns into a spray of ordinary particles on its way out. But something has to come out in every case, so the *total* rate knows nothing of these details. Take the ratio of the two rates, and the energy, $\alpha$ and $\pi$ all cancel:

$$\begin{aligned}R &= \frac{\sigma(e^+e^-\to\text{quarks})}{\sigma(e^+e^-\to\mu^+\mu^-)}\\[3pt] &= N\sum_{\text{quarks}}Q^2\end{aligned}$$ {#eq:R}

The sum goes over all kinds of quarks that are light enough to be made at this energy. For now $N$ is 1, and stands for a question: is each kind of quark one particle, or several? Work it out for three ranges of energy.

| Total energy | Quarks that can be made | $\sum Q^2$ | $3\sum Q^2$ | Measured $R$ |
|---|---|---|---|---|
| 2 to 3.7 GeV | u, d, s | $\tfrac49+\tfrac19+\tfrac19=0.67$ | 2.00 | about 2.2 |
| 5 to 10 GeV | and c | $+\tfrac49$, so 1.11 | 3.33 | about 3.5 |
| 12 to 35 GeV | and b | $+\tfrac19$, so 1.22 | 3.67 | about 3.9 |

{{fig rcount wide | The ratio R of quarks to muons, measured at many machines over four decades (points: averages of the published values collected by the Particle Data Group; bars: the typical uncertainty of one measurement). The steps are the sums of squared charges, counted once and counted three times. Between 3.7 and 4.5 GeV, where charm sets in, the ratio jumps up and down and is left out.}}

The steps come where they should. But every value is about three times too large for $N=1$. With $N=3$ it fits, except that all the points lie some 3 to 14 percent above the line. Most of that is understood: a quark can also give off a gluon, which adds to the rate, and {@ch:colour} explains why this happens more at low energy.

So **each kind of quark comes in three versions**, alike in mass and charge. The property that tells them apart is called **colour**.

There had been a hint before these experiments, and you have the means to find it. One short-lived particle, the Δ⁺⁺, has a charge of $+2$ and is made of three up quarks. All three sit in the lowest wave, and all three spins point the same way. Three identical fermions in one state is just what the exclusion principle forbids. Unless they are *not* in the same state, because each of them has a different colour.

::: cards
Q: How do we know that quarks come in three colours, from e⁺e⁻ collisions?
A: The rate into quarks, compared with muons, is three times the sum of the squared quark charges.
Q: How does the Δ⁺⁺ hint at colour?
A: It has three up quarks in the same wave with the same spin. The exclusion principle forbids that unless they differ in something else.
:::

## What we left out

The two puzzles are solved. Matter has half spin, and half spin brings the minus sign that keeps electrons apart. The equation for such a particle brought the positron to light, and the reason behind it, relativity together with the quantum rules, gives every particle its twin.

But the twins cause a new problem. We used the simplest drawing and stopped there. {@ch:fields} showed that empty space is not still. If a field can make pairs of electrons and positrons, then any charge sits in a space that can answer it, and the line of a photon can open into a pair and close again. Such a drawing has a loop, and {@ch:forces} warned that the momentum in a loop can take any value. Add up all of them, and the answer is infinite. Yet the electron's magnet, which Dirac's equation puts at exactly 2, is measured to be about 2.0023, so the loops do something real and finite. {@ch:loops} finds out what.

::: problems
P: Atoms prepared "up" go through a magnet tilted by 90°, and those that go to its "up" side then go through a third magnet, turned by 180° against the first. What share of the original atoms comes out "up" along the third? What if the middle magnet is taken away?
S: The first step passes $\cos^245°=\tfrac12$. The tilt between the second and the third is again 90°, so another half passes: $\tfrac14$ in all. Without the middle magnet, $\cos^290°=0$. An extra question in between lets atoms through that were blocked before. The middle magnet does not only read the spin, it prepares it anew.
P: Seven electrons are in the box of this chapter, with waves of energy $1, 4, 9, 16\dots$ What is their lowest total energy? How much does the seventh add, and how much would it add if they were bosons?
S: Six electrons have 28. The seventh must take the fourth wave, which adds 16, so 44. A seventh boson would add 1.
P: Your body holds about 25 kg of protons, neutrons and electrons with "up" spins and as many "down". Why does the exclusion principle allow so many in one body?
S: They are not in the same *state*: they differ in place, momentum or spin. The principle says that you must find a new state for each, and new states cost momentum. That cost is what makes matter resist being squeezed.
P: Multiply $\alpha\beta$ and $\beta\alpha$ for the two tables of this chapter, and show that they cancel. Then find the two energies for $p=5$, $m=12$ and the share of $\psi_L$ in the solution with positive energy.
S: $\alpha\beta=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ and $\beta\alpha=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, whose sum is zero. $E=\pm\sqrt{25+144}=\pm13$. The speed is $\tfrac5{13}=0.385$, so the share is $\tfrac12(1-0.385)=31\%$. (The list is $(3,2)$: $5\times3+12\times2=39=13\times3$, and $4/(9+4)=31\%$.)
P: In {@fig:antimatter} the two events are 1.3 apart in space and 0.4 in time. How fast must an observer move to see them at the same moment? What does that observer say about the line between them?
S: {@eq:boost} gives $0.4-1.3v=0$, so $v=0.31$ of the speed of light. For that observer the line is level: something is at A and at B at once, and it cannot be said which way it went. Slower observers see an electron go from A to B, faster ones a positron from B to A.
P: Below the threshold for charm quarks (about 3.7 GeV) only u, d and s can be made. Suppose a sixth quark with charge $\tfrac23$ existed at 15 GeV, so that pairs appear above 30 GeV. What would $R$ do there, and what do the data of {@fig:rcount} say?
S: It would rise by $3\cdot\tfrac49=\tfrac43$, from 3.67 to 5.0. The measured values beyond 30 GeV stay near 4, so there is no such quark. The real sixth quark, the top, has a mass of 173 GeV.
P: A photon of 5 MeV flies through empty space. Can it turn into an electron and a positron? What about near a nucleus?
S: Not in empty space: $q^2=0$ for the photon, but any pair has an invariant mass of at least $2m_e = 1.02$ MeV. Near a nucleus, a second photon from the nucleus can take up momentum, and pairs appear. Most gamma rays with far more energy than this end that way in heavy matter.
P: Check by hand that $(\boldsymbol\sigma\cdot\mathbf p)^2=\mathbf p^2$, and explain why this makes $\boldsymbol\sigma\cdot\mathbf p$ a square root of $E^2$ for massless particles.
S: $\sum_{ij}p_ip_j\sigma_i\sigma_j$. Terms with $i\ne j$ cancel in pairs, since $\sigma_i\sigma_j=-\sigma_j\sigma_i$. Those with $i=j$ give $p_i^2$, as $\sigma_i^2=1$. So $\mathbf p^2$. With $m=0$, $E^2=\mathbf p^2$, and $E=\pm\boldsymbol\sigma\cdot\mathbf p$: two separate equations of two components, one for each hand. These are the Weyl equations.
:::
