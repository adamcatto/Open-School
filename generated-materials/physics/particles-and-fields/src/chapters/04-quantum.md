---
id: quantum
n: 4
part: The rules
title: All paths at once
lede: A quantum particle has an arrow for every path it could take. The arrows add, and the length of the sum tells you what is likely.
---

{@ch:action} left us with a puzzle. A thrown ball follows the one path whose action is stationary. But a path has to be complete before you can work out its action, and the ball sets off without knowing how its journey will end. How does it find the right path?

The answer of quantum mechanics is that nothing has to be found. **Every path counts.** Each one contributes a small arrow, and the arrows are added up. For something as heavy as a ball, the arrows of nearly all paths cancel one another, and what survives is the path of stationary action. For something as light as an electron they do not cancel so thoroughly, and it behaves in ways that no ball ever does.

This chapter builds that rule from an experiment and then puts it to work. The same rule explains why matter behaves like waves, why atoms have a size, and why energy often comes in steps. The steps matter most for this booklet, because in the next chapter they turn into particles.

## One electron, two slits

We need an experiment in which more than one path matters. The simplest has just two. Take a wall with two narrow slits side by side, fire electrons at it, and put a screen behind it that records where each one lands.

This is not only a thought experiment. In 2012 a group at the University of Nebraska reported it with two slits of 50 nm width, 280 nm apart. (A human hair is more than a thousand times as wide as one of these slits.) They turned the beam down until about one electron per second reached the screen. By their estimate the electrons were then more than two thousand kilometres apart, in an apparatus one metre long. So each electron was alone on its way, with no other nearby to push it.

What do you expect to see? If electrons were tiny pellets, some would go through the left slit and some through the right, and they would pile up in a broad heap behind the slits. Make your guess, and then look at a simulation of what they do.

{{widget onebyone | Electrons through two slits, simulated one by one. Fire them until you see a pattern. The two marked strips lie in the first gaps. Then close one slit and fire as many again. | slit | Electrons through two slits, simulated one by one. Each arrives as a single dot at an unpredictable place. Together they draw stripes. Close one slit, and the stripes go, though every electron was alone.}}

Three things happen, and each needs explaining.

First, **every electron makes one dot**. It arrives whole, at one place. Nobody has ever caught half an electron on such a screen.

Second, **the dots build up stripes**. After ten electrons you see only scatter. After ten thousand you see bands where many land, with gaps between them where almost none do. Nobody can say where the next electron will go, but the pattern of the crowd is the same every time. You know this from {@ch:spacetime}: one muon's decay cannot be predicted, and the share of a crowd that is left can.

Third, and strangest: look at the first gaps on either side of the middle. With one slit closed, electrons land there all the time. Open the second slit, and they almost stop. You have given each electron *more* ways to get there, and it has become *less* likely to arrive.

Think about how odd that is. If a town has one road into it, and you build a second one, the number of cars that arrive cannot drop to zero for that reason alone. Ordinary chances are never negative, so adding a second way can only add to the first. To explain the gaps, we need something that can be added and give *less*.

You have seen such a thing on water. Where the crest of one wave meets the trough of another, the water stays level. Waves that pass through two openings and overlap make exactly this kind of stripes. But a wave on water is made of a great many molecules moving together, and here there was one electron at a time, landing as one dot. So whatever does the cancelling, each single electron must bring it along.

::: cards
Q: Electrons go through two slits one at a time. What does each one leave on the screen, and what do thousands leave?
A: Each leaves one dot, at an unpredictable place. Thousands together draw stripes.
Q: Why can ordinary probabilities not explain the dark stripes?
A: They are never negative, so a second way to arrive could only make arrival more likely. At a dark stripe it makes it less likely.
:::

## Arrows

What we need is a little arrow. It has a length and a direction, and you add two arrows by putting the tail of the second on the tip of the first. The sum is the arrow from the start to the end. If the two point the same way, the sum is twice as long. If they point opposite ways, you are back where you started, and the sum is nothing. So arrows can cancel.

These arrows do not point anywhere in the room. An arrow here is a number with a direction attached, like the hand of a clock. All that matters is how long it is and how far round it has turned. That angle is called its **phase**.

With arrows in hand, quantum mechanics needs three rules.

::: key
1. Every way in which something can happen has an arrow, its **amplitude**.
2. If it can happen in several ways that nothing could tell apart, **add the arrows**.
3. The probability is the **square of the length** of the total.
:::

Try the rules on the two slits. "The electron lands *here*" can happen in two ways, through the left slit or through the right. Each way has an arrow. As the electron travels, its arrow turns, and it makes one full turn in a certain distance called the **wavelength**. We will soon find out what sets that distance. For now, take it as given. If both ways to a point are equally long, both arrows have turned equally often and point the same way. If one way is longer, its arrow has turned further.

| One way is longer by | The arrows are | Length of the sum | Squared |
|---|---|---|---|
| nothing | in step | 2 | 4 |
| a quarter of a wavelength | a quarter-turn apart | 1.41 | 2 |
| half a wavelength | opposite | 0 | 0 |
| a whole wavelength | in step again | 2 | 4 |

With a single slit open, there is one arrow of length 1, and the square is 1. So in the middle of a bright stripe you get 4 times as many electrons as from one slit, not twice as many. In a dark stripe you get none. Averaged over the screen, the squares come to 2, exactly what two slits should let through. No electrons have been lost. They have only been moved from the gaps to the stripes.

In the next figure you can follow the two arrows for any point of the screen. It uses light, because the same three rules hold for photons, and with light the stripes are wide enough to see with the naked eye. Move the point to the first place where the red arrow vanishes. Then predict what will happen to the stripes if you move the slits closer together, and try it.

{{widget doubleslit | Two slits and their arrows, for light. Move the point on the screen, the distance between the slits and the wavelength. Then switch on a detector that tells which slit was used. | doubleslit-p | At four points on the screen, the arrow from each slit (blue) and their sum (red). The brightness is the square of the red length. A detector at the slits ends the adding of arrows, and with it the stripes.}}

Closer slits give *wider* stripes. When the slits are close together, the two ways differ little in length, so you have to go further along the screen before the difference reaches half a wavelength.

::: math Arrows are complex numbers
An arrow of length $a$ pointing at angle $\phi$ is written $a\,\e^{\i\phi}$. To multiply two arrows, multiply the lengths and *add the angles*, which is why the notation looks like a power. The number $\i = \e^{\i\pi/2}$ is an arrow of length 1 turned by a quarter-turn. Doing it twice gives half a turn: $\i^2=-1$. Any arrow can also be written by its two shadows, $a\,\e^{\i\phi} = a\cos\phi + \i\,a\sin\phi$. Flipping the sign of $\phi$ gives its mirror image, the **conjugate**, marked with a star, and $z^*z$ is the length squared.

For two arrows of length 1 with an angle $\phi$ between them, the square of the sum is

$$\left|1+\e^{\i\phi}\right|^2 = 2 + 2\cos\phi .$$

The 2 is what you get by adding probabilities. The term $2\cos\phi$ is the **interference**. It is positive in the bright stripes, negative in the dark ones, and zero on average.
:::

### When something could tell

Rule 2 has a condition: *that nothing could tell apart*. You will surely want to know which slit an electron really went through. So put a detector at the slits, and look. (The figure has a button for this.) The detector works: each electron is found at one slit or the other. But now the stripes are gone.

Follow the rules, and you see why. With the detector, "landed here, and the detector says left" and "landed here, and the detector says right" are two *different* outcomes. They leave the world in two different states. Rule 2 adds only the arrows of ways that lead to the same outcome. So each arrow is squared by itself, and then the two probabilities are added, $1+1=2$, everywhere on the screen.

It does not matter whether anyone reads the detector, or whether it is a machine at all. A single photon that bounces off the electron and flies away carries the same information. What counts is that a trace exists somewhere. And without a trace, the question "which slit did it go through?" has no answer in this theory. It is not an answer that we have failed to find: if every electron had gone through one definite slit, untouched by the other, there would be no dark stripes.

This is also one reason why you never see such stripes from tennis balls. Air molecules and light hit a ball all the time, and each of them carries away a trace of where the ball is. Large things can show stripes if they are kept isolated well enough. In 2019 a group in Vienna reported it for molecules of up to about 2,000 atoms.

::: cards
Q: What are the three rules of quantum mechanics?
A: Each way something can happen has an arrow (amplitude). Add the arrows of ways that nothing can tell apart. The probability is the squared length of the sum.
Q: Two arrows of length 1 meet at a bright stripe. How many more electrons land there than with one slit open?
A: Four times as many, since the sum has length 2 and 2² = 4.
Q: Why does detecting which slit an electron used destroy the stripes?
A: The two ways now leave different records, so their probabilities add, not their arrows, and nothing can cancel.
:::

## Which way does the arrow point?

We said that an arrow turns on its way, but not how fast. We need a rule for the angle, and it should work for any journey, including that of the ball.

To find it, look harder at the wall. Two slits gave two ways. Cut a third slit, and there are three arrows to add. Put up a second wall with slits of its own, and each way now goes through one slit in the first wall and one in the second. The number of ways multiplies.

{{fig walls wide | From two paths to all paths. Every way from start to end that passes through the slits has an arrow. With more walls and more slits there are more ways. When the walls are nothing but slits, there is no wall left, and every path counts.}}

Now go on cutting until the walls are all slits. Then there is nothing left of them. The electron crosses empty space, and it has an arrow for *every path*, however crooked. Richard Feynman told this story to explain his way of doing quantum mechanics.

What sets the angle for one of these paths? There are not many candidates. A path is a chain of short steps, one after the other. Its arrow should turn a little with each step, so the angle must be a sum over the steps. And observers who move past each other must agree on where the stripes are, so they must agree on the angles. You know a number that has both properties. It adds up along the path, moment by moment, and it is built to be the same for everyone: the **action** $S$ of {@ch:action}.

An angle is a pure number, while the action has units of energy times time. So we have to divide by a constant with those units, and nature has one: $\hbar$. This suggests that the angle is $S/\hbar$, measured in radians. (One radian is about 57 degrees, and a full turn is $2\pi$, or 6.28 radians.) That is the rule Feynman found, following a hint of Paul Dirac's:

$$\text{amplitude} = \sum_{\text{all paths}} \e^{\i S[\text{path}]/\hbar}.$$ {#eq:pathintegral}

In words: take every path from start to end. Give each an arrow. All arrows have the same length, and each points at the angle $S/\hbar$. Add them all. This is the **path integral**. The argument above makes the rule plausible and does not prove it. What speaks for it is that it works: in the box further down it yields the equation on which the physics of atoms rests.

## How a ball finds its path

Now we can answer the question from the start of the chapter. Throw a ball of 1 kg straight up and catch it two seconds later. Its action is 32 joule seconds, as in {@ch:action}, and that is $3\times10^{35}$ times $\hbar$. So the arrow for its path has turned an absurd number of times. But the number of turns is not what matters. What matters is how the arrow of one path compares with the arrows of *neighbouring* paths.

Take a path that strays from the best one by a millimetre at the top. Its action is a tiny bit larger, about $10^{-6}$ joule seconds. Divide by $\hbar$, and its arrow has turned some $10^{28}$ radians further. Move by another hair's breadth, and the arrow points somewhere else again. In any bundle of such paths there are arrows in every direction, and they add up to nothing.

There is one exception. At the best path the action is *stationary*: a small change of the path leaves it the same. So paths very close to the best one all have nearly the same angle. Their arrows line up, and their sum is long.

{{widget allpaths | Choose a bundle of paths and add up its arrows. Slide it from the wild paths to the best one (dashed), and watch the sum grow. Then turn down the extra action to 1 ħ, as for something very light, and try the wild paths again. | pathsum | Arrows for a family of paths. Left: the angle of each arrow, against how far the path strays from the best one. Right: laid head to tail. Paths near the best one march in step and make up nearly the whole sum. The others go round in circles.}}

So the ball needs no foresight. Every path contributes, and all but those around the path of stationary action cancel. **Newton's laws are what is left when the arrows spin fast.** The strange principle of the last chapter, one number that picks out the path that happens, is a consequence of adding arrows.

How close to the best path is "close"? A path counts as in step if its arrow is less than about one radian off. We can work out how far it may stray.

::: math How far may a path stray?
Let the path differ from the best one by $\eta(t) = A\sin(\pi t/T)$, which is zero at both ends and $A$ in the middle. In steady gravity the potential energy changes by an amount proportional to $\eta$, and so does part of the kinetic energy. Together these cancel, because the best path is stationary. What remains is the kinetic energy of the wiggle itself:

$$\Delta S = \int_0^T \tfrac12 m\,\dot\eta^2\,\dd t = \frac{\pi^2 m A^2}{4T}.$$

Set $\Delta S = \hbar$, and solve for $A$:

$$A = \frac{2}{\pi}\sqrt{\frac{\hbar T}{m}}.$$

The heavier the thing and the shorter the trip, the narrower the bundle of paths that stay in step.
:::

| What travels | For how long | Paths stay in step up to |
|---|---|---|
| A ball of 1 kg | 2 s | $9\times10^{-18}$ m, a hundredth of a proton |
| An electron of the experiment, over 1 m | 0.07 µs | 1.8 µm, over six times the distance between the slits |
| An electron across an atom | $5\times10^{-17}$ s | $0.5\times10^{-10}$ m, half the atom |

Here is the difference between a ball and an electron. For the ball, the bundle is so thin that nobody could ever tell it from a line. For the electron in the experiment, it is wide enough to take in both slits. And inside an atom the bundle is about as wide as the atom. There, speaking of "the path of the electron" makes no sense at all. The picture of electrons circling a nucleus like planets is wrong for that reason.

::: cards
Q: In the path integral, what is the direction (phase) of a path's arrow?
A: The action of the path divided by ħ.
Q: Why do large objects follow the path of stationary action?
A: Their action is enormous compared with ħ, so arrows of neighbouring paths spin and cancel, except where the action is flat.
Q: Why can you speak of the path of a ball but not of the path of an electron in an atom?
A: For the ball only an extremely thin bundle of paths stays in step. In the atom the bundle is about as wide as the atom.
:::

## Why matter makes waves

One thing is still open. We took the wavelength of an electron as given. The rule for the arrows now tells us what it is.

Take a free particle that covers a distance $x$ in a time $t$ at a steady speed $v = x/t$. Its action is its kinetic energy times the time, $S = \tfrac12 m v^2 t$, which is the same as $\tfrac12 m x^2/t$. How does it change if the particle goes a tiny bit further, by $\delta$, in the same time? The square $x^2$ grows by $2x\delta$, so $S$ grows by $m(x/t)\,\delta = mv\,\delta$. And $mv$ is the momentum $p$. So with every metre the arrow turns by $p/\hbar$ radians further.

{{fig turns wide | An arrow that turns as you go along a path, and below it the arrow's horizontal shadow. The shadow is a wave. A faster particle has more momentum, so its arrow turns more often in the same distance, and the wave is shorter.}}

If you plot the shadow of the turning arrow along the way, you get a wave. That is all that is meant by saying that an electron "is a wave". One wavelength $\lambda$ is the distance for a full turn, $2\pi$ radians, so $\lambda = 2\pi\hbar/p$.

Time works in the same way. Let the particle arrive at the same place a moment $\delta$ later. A larger $t$ makes $\tfrac12mx^2/t$ smaller, and the change is $-\tfrac12mv^2\,\delta$. That is minus the energy, times $\delta$. So the arrow at a fixed place turns by $E/\hbar$ radians in each second, in the opposite sense. Write $k$ for the turning per metre, the **wave number**, and $\omega$ for the turning per second, the **frequency**. Then

$$E = \hbar\omega,\qquad p = \hbar k .$$ {#eq:waves}

**Energy is how fast the arrow turns in time, and momentum is how fast it turns along space.** These two short formulas are used in every chapter from here on. They hold for light as well, and for everything else we know.^[Usually $\omega$ is called the *angular* frequency, because it counts radians and not whole turns. For $f$ turns per second, $\omega=2\pi f$. And what about the rest energy $mc^2$, which we left out? Including it makes all arrows turn faster by the same amount. That changes no angle between two of them, so it changes no stripes.]

Check it against the experiment. The electrons in Nebraska had an energy of 600 eV. That gives them a momentum of $1.3\times10^{-23}$ kg m/s, and so a wavelength of $5\times10^{-11}$ m, or 0.05 nm. It is smaller than an atom. The stripes repeat each time the two ways differ by one more wavelength, which happens at an angle of $\lambda$ divided by the distance between the slits: $0.05/280 = 0.00018$ radians. On a screen one metre away the stripes would be 0.18 mm apart. This is why the experiment needs such narrow slits so close together, and lenses to enlarge the picture.

It also settles a promise from {@ch:scale}. To see something small you need a short wave, and by {@eq:waves} a short wave means high momentum. That is why it takes a huge machine to look at the smallest things.

### One arrow for each place

There is a handy way to keep the books. You do not have to remember every path separately. For each place $x$ and each time $t$, take all the paths that end there and add their arrows into one. This gives one arrow at every place, and it is called the **wave function**, $\psi(x,t)$. (The Greek letter is "psi".) The square of its length says how likely you are to find the particle at $x$ if you look at the time $t$.

If you know $\psi$ everywhere at one moment, you can work out what it is a moment later. The rule for that is Schrödinger's equation, and it follows from the path integral.

::: math From the path integral to Schrödinger's equation
Start from the arrows $\psi(x,t)$. A short time $\epsilon$ later, the arrow at $x$ is the sum over all places $x+y$ that the particle may have come from, each with the action of a short straight step:

$$\psi(x,t+\epsilon) = \frac1N\int \exp\!\left[\frac{\i}{\hbar}\left(\frac{m\,y^2}{2\epsilon} - \epsilon V(x)\right)\right]\psi(x+y,t)\,\dd y .$$

The number $N$ keeps the total probability at 1. Only small $y$ matters, since the first term spins fast. Expand $\psi(x+y) \approx \psi + y\,\partial_x\psi + \tfrac12y^2\,\partial_x^2\psi$. The average of $y$ with this weight is 0, and that of $y^2$ is $\i\hbar\epsilon/m$. To first order in $\epsilon$,

$$\i\hbar\,\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\frac{\partial^2\psi}{\partial x^2} + V\psi .$$

For a plane wave $\psi = \e^{\i(kx-\omega t)}$ with $V=0$, this gives $\hbar\omega = \hbar^2k^2/2m$. With {@eq:waves} that is $E=p^2/2m$, the kinetic energy, as it should be.

In general, momentum acts on $\psi$ as $\hat p = -\i\hbar\,\partial_x$ and energy as $\i\hbar\,\partial_t$. Since differentiating and multiplying by $x$ do not commute, $\hat x\hat p - \hat p\hat x = \i\hbar$.
:::

::: cards
Q: What are energy and momentum, in terms of a wave?
A: E = ħω and p = ħk: how fast the phase turns in time and along space.
Q: An electron gets twice the momentum. What happens to its wavelength?
A: It is halved, since λ = 2πħ/p.
Q: What is the wave function ψ at a place, and what does the square of its length mean?
A: The sum of the arrows of all paths that end there. Its squared length says how likely you are to find the particle there.
:::

## Nothing sits still

A wave with one exact momentum has an arrow that turns at one exact rate, everywhere. All its arrows are equally long. So the particle is equally likely to be anywhere, and you know nothing about its place.

How do you describe an electron that is more or less *here*? You have to add waves of different momentum. Choose them so that their arrows all agree at one point. There they add up to a long arrow. As you walk away from that point, each arrow turns at its own rate, so they soon disagree, and the sum dies out. The more the momenta differ, the sooner that happens.

{{widget squeeze | Many waves, each with its own momentum, are in step at the dashed line. Raise the spread of momentum and watch the sum at the bottom. Can you make it narrow without spreading the momentum? | packet | Three waves (top) and the momenta they contain (bottom). Squeezing the wave in space spreads it in momentum. The product of the two widths never falls below one half.}}

So a narrow place needs many momenta, and a sharp momentum needs a wide place. You cannot have both narrow. In numbers, with $\Delta x$ for the spread in place and $\Delta p$ for the spread in momentum,

$$\Delta x\,\Delta p \ \ge\ \frac{\hbar}{2}.$$ {#eq:uncertainty}

This is the **uncertainty principle**. It is often told as a story about clumsy measuring: you bump into the electron when you look at it. That is not what it says. Suppose you prepare a million electrons in exactly the same way. You measure the place of half of them and the momentum of the other half, each as precisely as you like. The two lists of results will be spread out, and the spreads obey {@eq:uncertainty}, although no electron was measured twice. A wave that is narrow and also has one definite momentum does not exist, just as there is no short click with a definite pitch.

How large is this in practice?

| What | Known to within | Its speed is uncertain by at least |
|---|---|---|
| An electron | $10^{-10}$ m, the size of an atom | 580 km/s |
| A speck of dust of $10^{-15}$ kg | $10^{-6}$ m, about its own size | $5\times10^{-14}$ m/s, or 1 mm in 600 years |

For dust, and for anything larger, the principle makes no difference that you could notice. For an electron in an atom it decides everything.

## Why atoms have a size

{@ch:scale} found that an atom is nearly empty: a tiny nucleus, with electrons far outside. But opposite charges attract. The electron could lower its energy by moving closer to the nucleus, and closer still. Why does it not fall in? And why are all hydrogen atoms the same size?

Let the electron's wave have a size $r$, and count what it costs and what it gains.

**The cost.** By {@eq:uncertainty}, an electron squeezed into a size $r$ has a momentum of about $\hbar/r$. Kinetic energy is $p^2/2m$, so this costs about $\hbar^2/2mr^2$. Halve the size, and the cost goes up four times.

**The gain.** The electric energy of the electron at a distance $r$ from the proton is $-\alpha\hbar c/r$. Here $\alpha$ is the **fine-structure constant**, a pure number that says how strong electricity is. Halve the size, and the gain only doubles.

$$\begin{gathered}E(r) \approx \frac{\hbar^2}{2mr^2} - \frac{\alpha\hbar c}{r}\\[3pt] \alpha = \frac{1}{137.036}.\end{gathered}$$ {#eq:atom}

When $r$ is large, the gain wins and the electron is drawn in. When $r$ is small, the cost wins and it is pushed out. In between there is a best size.

{{fig atom wide | The energy of a hydrogen atom against the size of the electron's wave. Coming closer gains electric energy, but being squeezed costs more and more. The total is lowest at a size of 0.53 × 10⁻¹⁰ m.}}

You can find the lowest point by trying a few sizes:

| Size $r$, in $10^{-10}$ m | Cost, in eV | Gain, in eV | Total, in eV |
|---|---|---|---|
| 0.2 | 95.2 | −72.0 | 23.3 |
| 0.3 | 42.3 | −48.0 | −5.7 |
| 0.53 | 13.6 | −27.2 | −13.6 |
| 1 | 3.8 | −14.4 | −10.6 |
| 2 | 1.0 | −7.2 | −6.2 |

The exact minimum is at $r = \hbar/(mc\,\alpha) = 0.53\times10^{-10}$ m, with $E = -\tfrac12\alpha^2mc^2 = -13.6$ eV. Those are the size of a hydrogen atom and the energy needed to break it apart, as measured. We were a little lucky: "a momentum of about $\hbar/r$" is only an estimate, and it happens to hit the exact answer. But the reason for the size is the right one.

Look at what goes into it: $\hbar$, the electron's mass and charge, and the speed of light. These are the same everywhere, so hydrogen atoms are alike everywhere. And you do not fall through the floor because the electrons in the floor and in your feet resist being squeezed.^[For large numbers of electrons a second effect helps, the exclusion principle of {@ch:dirac}.]

::: cards
Q: Why does a wave that is narrow in space have a wide spread of momentum?
A: To be in step at one place and out of step everywhere else, it must be a sum of waves that turn at many different rates.
Q: Is the uncertainty principle about disturbing a particle by measuring it?
A: No. It limits the spreads in any state, even if place and momentum are measured on different, equally prepared particles.
Q: Why does the electron in hydrogen not fall onto the proton?
A: Squeezing it into a smaller space raises its momentum, and so its energy, by the uncertainty principle.
:::

## Steps on a ladder

A free electron can have any energy. A trapped one cannot, and the reason is the same as for a guitar string. The string is held at both ends, so only certain waves fit: one half-wave, two halves, three, and never one and a bit. That is why a string has a definite note.

Shut an electron between two hard walls, and its wave has to fit in the same way.

{{fig box wide | Left: only waves that are zero at both walls fit between them. Right: the first three, each drawn at its energy, in units of the lowest. Two halves instead of one means half the wavelength, twice the momentum and four times the energy.}}

With $n$ half-waves the wavelength is $1/n$ of the longest one, so the momentum is $n$ times and the energy $n^2$ times as large. The steps are 1, 4, 9, and nothing in between is allowed. **Trapping a wave makes its energy come in steps.** This is why atoms of one kind give off light of only a few exact colours. An electron that drops from one step to a lower one sends off a photon with exactly the difference.

### The spring

The trap that matters most for us is not a box. It is a spring. Pull a mass on a spring to one side, and the force back is proportional to how far you pulled. A great many things behave like that when you disturb them only a little: a pendulum, an atom in a crystal, the air in a flute. In the next chapter, we will meet it at every point of empty space.

Let the spring swing with the frequency $\omega$. If it is a quantum spring, which energies are allowed? The walls of this trap are not hard. The more energy the mass has, the further out it can swing, so the higher waves have more room than in a box. That brings their energies down. The effect is just large enough to turn the growing steps 1, 4, 9 into *equal* ones:

$$E_n = \hbar\omega\left(n+\tfrac12\right),\ \ n = 0, 1, 2 \dots$$ {#eq:ladder}

{{fig levels wide | A quantum mass on a spring. The curve is the spring's energy, and each line is an allowed energy with the shape of its wave. The steps are all equal, and even the lowest is not zero.}}

Two features of this ladder carry the rest of the booklet.

**The steps are equal.** You can only add energy to the spring in identical lumps of $\hbar\omega$. The number $n$ counts the lumps. Why does nobody notice this on a playground swing? Because the lumps are so small. Let a mass of 100 g swing by 5 cm once a second. It holds about 0.005 joules, and one lump is $7\times10^{-34}$ joules. So there are nearly $10^{31}$ lumps in it, and one more or less makes no visible difference.

**The lowest energy is not zero.** It is $\tfrac12\hbar\omega$. You can see why from the uncertainty principle. A mass that sat still at the bottom of the spring would have an exact place and an exact momentum, both zero. That is forbidden. If its wave has a spread $\Delta x$, the jitter in momentum costs at least $\hbar^2/(8m\,\Delta x^2)$, and the stretch of the spring costs $\tfrac12m\omega^2\Delta x^2$. As with the atom, there is a best compromise. It lies where both costs are equal, at $\tfrac14\hbar\omega$ each, and together they make $\tfrac12\hbar\omega$.

::: math The ladder, by a trick
In units with $m=\omega=\hbar=1$ the energy is $H = \tfrac12(\hat p^2+\hat x^2)$, with $\hat x\hat p-\hat p\hat x = \i$. Define

$$a = \frac{\hat x+\i\hat p}{\sqrt2},\qquad a^\dagger = \frac{\hat x-\i\hat p}{\sqrt2}.$$

It follows that

$$aa^\dagger - a^\dagger a = 1,\quad H = a^\dagger a+\tfrac12 .$$

Then $Ha^\dagger = a^\dagger(H+1)$. So if a state has energy $E$, applying $a^\dagger$ gives one with energy $E+1$, and $a$ gives one with $E-1$. The ladder must stop going down somewhere, at a state with $a\,\psi_0=0$, whose energy is $\tfrac12$. It solves $(x+\partial_x)\psi_0=0$, so $\psi_0\propto\e^{-x^2/2}$. Every rung is at $n+\tfrac12$. The operators $a^\dagger$ and $a$, "add one lump" and "remove one lump", are the main characters of the next chapter.
:::

::: cards
Q: Why does a trapped particle have only certain energies?
A: Its wave has to fit into the trap, and only certain wavelengths do.
Q: What are the allowed energies of a quantum spring of frequency ω?
A: ħω(n + ½): equal steps, and a lowest energy that is not zero.
Q: Why can a quantum spring not have zero energy?
A: The mass would have to be exactly at the bottom and exactly at rest, which the uncertainty principle forbids.
:::

## Adding paths with a computer

We started with a sum over all paths, and then found the ladder in another way. Does the sum give the same answer? Let us have a computer add the paths of a mass on a spring.

Done directly, this goes badly. The arrows point every which way and cancel almost completely, and a computer that adds a few million of them gets mostly noise. But there is a way round. An arrow with the energy $E$ turns in time as $\e^{-\i Et/\hbar}$. Put an *imaginary* time $t = -\i\tau$ into this formula, and it becomes $\e^{-E\tau/\hbar}$. This is no longer an arrow that turns. It is an ordinary positive number that shrinks. And it shrinks fastest for the highest energies, so if you wait long enough, only the lowest rung of the ladder is left.

Nobody claims that a clock could show an imaginary time. It is a step in a calculation, and we take it because it turns a hard sum into an easy one. For the paths, it changes $\e^{\i S/\hbar}$ into the positive weight $\e^{-S_E/\hbar}$. In $S_E$, kinetic and potential energy are added and not subtracted. So calm paths near the bottom of the spring get a large weight, and wild ones a small weight.

Positive weights can be treated as chances. The program starts with any path, moves one point of it at random, and works out how much $S_E$ changes. If it drops, the program keeps the new path. If it rises, it keeps it only sometimes, with the chance $\e^{-\Delta S_E/\hbar}$. After many rounds, each path turns up as often as its weight says. Then we ask how far from the middle the paths are. (On a spring, the average kinetic and potential energies are equal. In the units of the program, the potential energy is $\tfrac12x^2$, so the total is the average of $x^2$.)

{{code path_integral.py | Quantum mechanics from random paths}}

{{fig pimc wide | Left: three of the random paths through imaginary time, from the program. Right: how often the paths visit each place (bars), against the exact ground state (line). The jitter of the paths is the uncertainty principle.}}

The program knows nothing about waves that have to fit, or about uncertainty. It gets one rule, the weight of a path, and finds the energy ½ and the shape of the lowest wave. The paths never settle at the bottom of the spring. Their jitter is the half-step of energy that a quantum spring cannot lose.

Keep this program in mind. In {@ch:colour} the same method, with a different action, explains why nobody has ever seen a quark alone.

::: cards
Q: What does going to imaginary time do to the path integral?
A: The spinning arrow exp(iS/ħ) becomes a positive weight exp(−S_E/ħ), so paths can be sampled at random by computer.
Q: Why does a long imaginary time single out the lowest energy?
A: Each state shrinks as exp(−Eτ/ħ), so higher energies die out faster and the lowest one is left.
:::

## What the rules leave open

Physicists agree on the three rules and on how to use them. They do not agree on what the arrows *are*. Does the electron in some sense really take every path, or are the arrows only our way of working out chances? And what happens at the moment when a wave spread over the whole screen gives one dot? There are several answers, and as of December 2026 no experiment has decided between them. Everything in this booklet rests on the rules alone.

A second gap is one that we can close. In this whole chapter there was one electron, and it was always there. Its paths had a start and an end, and they never stopped halfway. But in {@ch:spacetime} we saw particles made out of motion, and others turning into light. A sum over the paths of *one* particle has no room for that.

The ladder offers a way out. Its lumps are all exactly alike, they can be counted, and you can add one or take one away. That sounds like what we want particles to do. So what if a particle *is* such a lump? Then there must be something that swings, and it must be everywhere, since particles can appear anywhere. {@ch:fields} finds out what it is.

::: problems
P: In {@fig:doubleslit}, the slits are 60 µm apart, the light has a wavelength of 530 nm, and the screen is 1 m away. How far from the middle is the first dark stripe? Check your answer with the sliders.
S: At a dark stripe, one way is longer by half a wavelength, 265 nm. At a small distance $x$ from the middle, the ways differ by $d\,x/L$, where $d$ is the distance between the slits and $L$ that to the screen. So $x = 265\times10^{-9}\times1/(60\times10^{-6}) = 4.4$ mm.
P: Two slits are 1 µm apart. Electrons have a wavelength of 0.05 nm, and the screen is 1 m away. How far apart are the stripes?
S: Stripes repeat when the difference between the two paths grows by one wavelength: an angle of $\lambda/d = 5\times10^{-5}$ rad, so 0.05 mm on the screen. Real experiments magnify the pattern with electron lenses.
P: A photon has three equally long routes to a detector, with arrows of equal length $a$. What is the probability with all three open, relative to one? One mirror is now moved so that its arrow turns by half a turn. What now?
S: In step: $(3a)^2 = 9$ times one route. With one arrow reversed: $(2a-a)^2 = 1$. So blocking the bad route *raises* the result to 4.
P: An electron is shut between two walls 1 nm apart. Its lowest energy is 0.38 eV. What are the next two? Which colour of light can lift it from the lowest step to the second? What happens to all this if the walls are moved to 0.5 nm?
S: The energies go as $n^2$: $4\times0.376 = 1.50$ eV and $9\times0.376 = 3.38$ eV. The first step is $1.13$ eV. Green light of 500 nm carries 2.48 eV, so the wavelength needed is $500\times2.48/1.13\approx1{,}100$ nm, in the infrared. Between walls half as far apart, every wavelength is halved, so every energy is four times as large, and the light needs a quarter of the wavelength, about 275 nm, in the ultraviolet.
P: Hydrogen can be made with a muon in place of the electron. The muon is 207 times as heavy. Treat the proton as fixed. What are the size and the energy of this atom?
S: In {@eq:atom} the best size is $\hbar/(mc\,\alpha)$, so it is 207 times smaller: $2.6\times10^{-13}$ m, or about 260 fm. The energy goes as $m$, so it is $207\times13.6 = 2{,}800$ eV. A heavier particle is cheaper to squeeze, so it sits closer. (The proton is only 9 times as heavy as the muon, so in truth it moves too, which changes both numbers by about a tenth.)
P: Use the uncertainty principle to estimate the kinetic energy of an electron confined to a nucleus of radius 5 fm. Can electrons live inside nuclei?
S: $p\sim\hbar/r$, so $pc\sim197/5 = 39$ MeV, far above the electron's mass, and $E\approx39$ MeV. Its electric energy near even a uranium nucleus is about $92\times1.44/5 = 26$ MeV, not enough to hold it, and typical nuclei have less. Electrons that come out of nuclei in radioactivity were not there before. They were made on the spot.
P: What does $a^\dagger a$ measure? Show it with $H$.
S: $H=a^\dagger a+\tfrac12$ has values $n+\tfrac12$, so $a^\dagger a$ has the values $n$: it counts the lumps. In the next chapter it will count particles.
:::
