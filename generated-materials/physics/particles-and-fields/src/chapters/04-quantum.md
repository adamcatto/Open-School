---
id: quantum
n: 4
part: The rules
title: All paths at once
lede: A quantum particle has an arrow for every path it could take. The arrows add, and the length of the sum tells you what is likely.
---

Fire electrons one at a time at a wall with two narrow slits, and mark where each lands on a screen behind it. Every electron makes one dot. It arrives whole, in one place. After ten, you see nothing but scatter. After ten thousand, you see stripes.

{{fig slit wide | Electrons through two slits, simulated one by one. Each arrives as a single dot at an unpredictable place. Together they draw stripes. Close one slit, and the stripes go, though every electron was alone.}}

Stripes are what *waves* make when they pass through two openings and overlap. Yet each electron was alone in the apparatus. And there are places on the screen that electrons reach with one slit open, and avoid with both open. Giving an electron a second way to get there made it *less* likely to arrive.

Ordinary probabilities cannot do that. They are positive and only add up. We need something that can cancel.

## Arrows

The thing that cancels is a little arrow. It has a length and a direction. To add two arrows, put the tail of one on the tip of the other.

::: math Arrows are complex numbers
An arrow of length $a$ pointing at angle $\phi$ is written $a\,\e^{\i\phi}$. The angle is called its **phase**. To multiply two arrows, multiply the lengths and *add the angles*, which is why the notation looks like a power. The number $\i = \e^{\i\pi/2}$ is an arrow of length 1 turned by a quarter-turn. Doing it twice gives half a turn: $\i^2=-1$. Any arrow can also be written by its two shadows, $a\,\e^{\i\phi} = a\cos\phi + \i\,a\sin\phi$. Flipping the sign of $\phi$ gives its mirror image, the **conjugate**, marked with a star, and $z^*z$ is the length squared.
:::

Quantum mechanics has three rules, and that is all of it.

::: key
1. Every way in which something can happen has an arrow, its **amplitude**.
2. If it can happen in several ways that nothing could tell apart, **add the arrows**.
3. The probability is the **square of the length** of the total.
:::

At a bright stripe, the arrows for "through the left slit" and "through the right slit" point the same way. At a dark stripe, they point opposite ways and sum to nothing.

{{widget doubleslit | Two slits and their arrows. Move the point on the screen, the distance between the slits and the wavelength. Then switch on a detector that tells which slit was used. | doubleslit-p | At four points on the screen, the arrow from each slit (blue) and their sum (red). The brightness is the square of the red length. A detector at the slits ends the adding of arrows, and with it the stripes.}}

Rule 2 has a condition: *that nothing could tell apart*. Put a detector at the slits, and the two ways differ by what the detector holds. Then you add probabilities, not arrows, and the stripes vanish. It does not matter if anyone reads the detector.

::: cards
Q: What are the three rules of quantum mechanics?
A: Each way something can happen has an arrow (amplitude). Add the arrows of ways that nothing can tell apart. The probability is the squared length of the sum.
Q: Why does detecting which slit an electron used destroy the stripes?
A: The two ways now leave different records, so their probabilities add, not their arrows, and nothing can cancel.
:::

## Which way does the arrow point?

Add more slits, then more walls, until the walls are all slits and there is no wall left. The particle has an arrow for *every path*, however crooked. Richard Feynman found the rule for its direction, following a hint of Paul Dirac's. All arrows have the same length, and the angle is the action of {@ch:action}, measured in units of $\hbar$:

$$\text{amplitude} = \sum_{\text{all paths}} \e^{\i S[\text{path}]/\hbar}.$$ {#eq:pathintegral}

This is the **path integral**, and it answers the question the last chapter ended with. Take a ball. Its $S/\hbar$ is around $10^{35}$. Change the path by a hair, and the arrow spins round countless times. Neighbouring paths point every which way and cancel. The only exception is where the action is *flat*. There, neighbours agree, and their arrows line up. That is the path of stationary action.

{{fig pathsum wide | Arrows for a family of paths. Left: the angle of each arrow, against how far the path strays from the best one. Right: laid head to tail. Paths near the best one march in step and make up nearly the whole sum. The others go round in circles.}}

**The ball does try every path. All but the classical one cancel.** Newton's laws are what is left when the arrows spin fast.

::: math From the path integral to Schrödinger's equation
Collect the arrows of all paths that end at $x$ at time $t$ into one arrow, the **wave function** $\psi(x,t)$. A short time $\epsilon$ later,

$$\psi(x,t+\epsilon) = \frac1N\int \exp\!\left[\frac{\i}{\hbar}\left(\frac{m\,y^2}{2\epsilon} - \epsilon V(x)\right)\right]\psi(x+y,t)\,\dd y .$$

Only small $y$ matters, since the first term spins fast. Expand $\psi(x+y) \approx \psi + y\,\partial_x\psi + \tfrac12y^2\,\partial_x^2\psi$. The average of $y$ with this weight is 0, and that of $y^2$ is $\i\hbar\epsilon/m$. To first order in $\epsilon$,

$$\i\hbar\,\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\frac{\partial^2\psi}{\partial x^2} + V\psi .$$

For a plane wave $\psi = \e^{\i(kx-\omega t)}$ with $V=0$, this gives $\hbar\omega = \hbar^2k^2/2m$. Compare $E=p^2/2m$ and read off

$$E = \hbar\omega,\qquad p = \hbar k .$$

Energy is how fast the arrow turns in time, momentum how fast it turns along space. That is why small things need high momentum to be seen. In general, momentum acts as $\hat p = -\i\hbar\,\partial_x$ and energy as $\i\hbar\,\partial_t$. Since differentiating and multiplying by $x$ do not commute, $\hat x\hat p - \hat p\hat x = \i\hbar$.
:::

## Nothing sits still

Momentum is the number of turns of the arrow per metre. To be sure of that number you need many turns, and so a long wave, spread over much space. A wave squeezed into a small place has few turns to count.

{{fig packet wide | Three waves (top) and the momenta they contain (bottom). Squeezing the wave in space spreads it in momentum. The product of the two widths never falls below one half.}}

$$\Delta x\,\Delta p \ \ge\ \frac{\hbar}{2}.$$ {#eq:uncertainty}

This **uncertainty principle** is not about clumsy measuring. A narrow wave with one definite momentum does not exist, just as there is no short click with a definite pitch.

It holds up the world. An electron pulled onto a nucleus would gain by sitting right on top of it. But to squeeze it into a radius $r$ gives it a momentum of about $\hbar/r$, and that costs energy.

$$\begin{gathered}E(r) \approx \frac{\hbar^2}{2mr^2} - \frac{\alpha\hbar c}{r}\\[3pt] \alpha = \frac{1}{137.036}.\end{gathered}$$ {#eq:atom}

Here $\alpha$, the **fine-structure constant**, is the strength of electricity as a pure number. The best deal is at $r = \hbar/(mc\,\alpha) = 0.53\times10^{-10}$ m, with $E = -\tfrac12\alpha^2mc^2 = -13.6$ eV. Those are the size of a hydrogen atom and the energy needed to break it. You cannot fall through the floor because electrons refuse to be squeezed.^[For large numbers of electrons a second effect helps, the exclusion principle of {@ch:dirac}.]

::: cards
Q: In the path integral, what is the direction (phase) of a path's arrow?
A: The action of the path divided by ħ.
Q: Why do large objects follow the path of stationary action?
A: Their action is enormous compared with ħ, so arrows of neighbouring paths spin and cancel, except where the action is flat.
Q: What are energy and momentum, in terms of a wave?
A: E = ħω and p = ħk: how fast the phase turns in time and along space.
Q: Why does the electron in hydrogen not fall onto the proton?
A: Squeezing it into a smaller space raises its momentum, and so its energy, by the uncertainty principle.
:::

## Steps on a ladder

A wave trapped in a small space can only have certain shapes, like a guitar string with its notes. So a trapped particle has only certain energies. The most important case is a mass on a spring, whose frequency is $\omega$. Its allowed energies form an even ladder:

$$E_n = \hbar\omega\left(n+\tfrac12\right),\ \ n = 0, 1, 2 \dots$$ {#eq:ladder}

{{fig levels wide | A quantum mass on a spring. The curve is the spring's energy, and each line is an allowed energy with the shape of its wave. The steps are all equal, and even the lowest is not zero.}}

Remember two features. **The steps are equal**, so you add energy in identical lumps. And the lowest energy is **not zero**, but $\tfrac12\hbar\omega$. In the next chapter, those lumps will turn out to be particles.

::: math The ladder, by a trick
In units with $m=\omega=\hbar=1$ the energy is $H = \tfrac12(\hat p^2+\hat x^2)$, with $\hat x\hat p-\hat p\hat x = \i$. Define

$$a = \frac{\hat x+\i\hat p}{\sqrt2},\qquad a^\dagger = \frac{\hat x-\i\hat p}{\sqrt2}.$$

It follows that

$$aa^\dagger - a^\dagger a = 1,\quad H = a^\dagger a+\tfrac12 .$$

Then $Ha^\dagger = a^\dagger(H+1)$. So if a state has energy $E$, applying $a^\dagger$ gives one with energy $E+1$, and $a$ gives one with $E-1$. The ladder must stop going down somewhere, at a state with $a\,\psi_0=0$, whose energy is $\tfrac12$. It solves $(x+\partial_x)\psi_0=0$, so $\psi_0\propto\e^{-x^2/2}$. Every rung is at $n+\tfrac12$. The operators $a^\dagger$ and $a$, "add one lump" and "remove one lump", are the main characters of the next chapter.
:::

You can get the lowest rung by *drawing random paths*. There is a trick: replace time by imaginary time, and the spinning arrow $\e^{\i S/\hbar}$ becomes an ordinary positive weight $\e^{-S_E/\hbar}$, where in $S_E$ kinetic and potential energy are added instead of subtracted. A computer can then pick paths by chance, with that weight.

{{code path_integral.py | Quantum mechanics from random paths}}

{{fig pimc wide | Left: three of the random paths through imaginary time, from the program. Right: how often the paths visit each place (bars), against the exact ground state (line). The jitter of the paths is the uncertainty principle.}}

The paths never settle at the bottom of the spring. Their jitter is the half-step of energy that a quantum spring cannot lose. Keep this program in mind. In {@ch:colour} the same method, with a different action, explains why nobody has ever seen a quark alone.

::: cards
Q: What are the allowed energies of a quantum spring of frequency ω?
A: ħω(n + ½): equal steps, and a lowest energy that is not zero.
Q: What does going to imaginary time do to the path integral?
A: The spinning arrow exp(iS/ħ) becomes a positive weight exp(−S_E/ħ), so paths can be sampled at random by computer.
:::

::: problems
P: Two slits are 1 µm apart. Electrons have a wavelength of 0.05 nm, and the screen is 1 m away. How far apart are the stripes?
S: Stripes repeat when the difference between the two paths grows by one wavelength: an angle of $\lambda/d = 5\times10^{-5}$ rad, so 0.05 mm on the screen. Real experiments magnify the pattern with electron lenses.
P: A photon has three equally long routes to a detector, with arrows of equal length $a$. What is the probability with all three open, relative to one? One mirror is now moved so that its arrow turns by half a turn. What now?
S: In step: $(3a)^2 = 9$ times one route. With one arrow reversed: $(2a-a)^2 = 1$. So blocking the bad route *raises* the result to 4.
P: Use the uncertainty principle to estimate the kinetic energy of an electron confined to a nucleus of radius 5 fm. Can electrons live inside nuclei?
S: $p\sim\hbar/r$, so $pc\sim197/5 = 39$ MeV, far above the electron's mass, and $E\approx39$ MeV. Its electric energy near even a uranium nucleus is about $92\times1.44/5 = 26$ MeV, not enough to hold it, and typical nuclei have less. Electrons that come out of nuclei in radioactivity were not there before. They were made on the spot.
P: What does $a^\dagger a$ measure? Show it with $H$.
S: $H=a^\dagger a+\tfrac12$ has values $n+\tfrac12$, so $a^\dagger a$ has the values $n$: it counts the lumps. In the next chapter it will count particles.
:::
