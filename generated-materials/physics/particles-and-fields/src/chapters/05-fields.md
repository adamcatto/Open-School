---
id: fields
n: 5
part: Fields
title: Fields and their ripples
lede: Fill space with springs, and let quantum mechanics act on them. The energy comes in lumps that move, carry momentum and have mass. Those lumps are the particles.
---

Every electron in the universe has the same mass and the same charge, to every digit we can measure. If electrons were made one by one, like coins, that would be a miracle. Coins from one mint differ a little.

But two waves on the same lake are not "copies" of each other that happen to be the same kind of water. They are both just the lake, moving.

## A field is a number at every point

You know some fields already. The temperature in a room is a number at each point. The wind is an arrow at each point. A field that obeys relativity must pass influence from point to point ({@ch:spacetime}), so let us build one that does: a long row of masses, each joined to its neighbours by a spring.

{{fig chain wide | From springs to a field. Top: each mass moves up and down, pulled by its neighbours. Middle: more and lighter masses. Bottom: in the limit, a smooth field. A second spring ties each mass to the ground line, and will turn out to be the mass of the particle.}}

Lift one mass, and it pulls on the next. A ripple runs along the row. Write $\phi(x,t)$ for the height of the row at $x$. Each mass feels two forces: its neighbours pull it level with them, and a weak spring ties it to zero. The result is

$$\frac{\partial^2\phi}{\partial t^2} = \frac{\partial^2\phi}{\partial x^2} - m^2\phi .$$ {#eq:kg}

This is the **Klein–Gordon equation**, the simplest field equation there is. The first term on the right carries waves at the speed of light. The second, with $m$ for the strength of the tie, is what we look at next.

::: math The action of a field
Kinetic energy is $\tfrac12\dot\phi^2$ at each point. Stretching between neighbours and the tie to zero are potential energy. So the action adds up over space as well as time:

$$S = \int \mathcal L\ \dd^3x\,\dd t,$$

$$\mathcal L = \tfrac12\dot\phi^2 - \tfrac12(\nabla\phi)^2 - \tfrac12m^2\phi^2 = \tfrac12\,\partial_\mu\phi\,\partial^\mu\phi - \tfrac12m^2\phi^2 .$$

The first two terms combine with the minus sign of {@eq:interval}, so all observers agree on $\mathcal L$. This is almost the only choice: symmetry has written the law for us. $\mathcal L$ is called the **Lagrangian density**, or just the Lagrangian. The Euler–Lagrange equation for a field is $\partial_\mu\frac{\partial\mathcal L}{\partial(\partial_\mu\phi)} = \frac{\partial\mathcal L}{\partial\phi}$, and gives {@eq:kg}.
:::

## The tie to zero is mass

Put a wave $\phi = \cos(kx-\omega t)$ into {@eq:kg}. It works if

$$\omega^2 = k^2 + m^2.$$ {#eq:dispersion}

You have seen this before. With $E=\hbar\omega$ and $p=\hbar k$ from {@ch:quantum} it says $E^2 = p^2+m^2$. **The energy of a relativistic particle and the frequency of a tied row of springs are the same formula.** We put in a spring, and out came mass.

{{widget ripple | A live field. Pluck it, and change the mass. With no mass a pulse keeps its shape. With mass, the field rings, and long waves lag behind short ones. | ripple-p | A pluck in the middle of a field, followed in time (upwards), for three masses. Everything stays inside the light cone (dashed). Without mass, the pulse runs along its edge. With mass the field keeps ringing inside it.}}

So why does something heavy need energy just to exist? Because the lowest note of a tied field, with $k=0$, has the whole row bobbing together at $\omega=m$. No wave can be lower. Without the tie, long waves cost almost nothing.

{{fig dispersion wide | Frequency against wave number for three masses. The gap at the bottom is the mass. The slope of the curve is the speed of a packet of waves, never more than the speed of light (dashed).}}

{{code field_chain.py | Timing ripples}}

::: cards
Q: What is a field?
A: A quantity with a value at every point of space, which changes in time and passes influence from point to neighbouring point.
Q: In the row of springs, what is the mass of the particle?
A: The strength of the spring that ties the field to zero. It sets the lowest frequency, ω = m.
Q: Which equation links frequency and wave number of a free field, and what does it become with E = ħω, p = ħk?
A: ω² = k² + m², which is E² = p² + m².
:::

## Now make it quantum

A wave of one wave number $k$ on this field swings up and down at the frequency $\omega_k$. It swings exactly like a mass on a spring. In {@ch:quantum} we solved the quantum spring, and found equal steps:

$$E = \hbar\omega_k\left(n_k + \tfrac12\right).$$

Read that again as a statement about a field. The energy in the wave $k$ cannot take any value. It comes in lumps. Each lump has the energy $\hbar\omega_k$ and the momentum $\hbar k$, and so by {@eq:dispersion} the mass $m$. You can have none, one, two or seventeen lumps, but not one and a half.

::: key
A **particle** is one step of energy in one wave of a quantum field. The number of particles is how far up the ladder the wave has been pushed.
:::

{{fig quanta wide | A field is a spring for each wavelength. Each spring has its ladder, and the number of steps climbed is the number of particles with that momentum. The state drawn here has three particles: one slow one and two alike, faster.}}

Much falls out at once.

- **All electrons are identical** because they are steps on the ladders of one field. "Which one is it?" has no more meaning than asking which of two euros in your bank account is the older.
- **Particles can be made and destroyed.** Climb a step, and there is one more. In {@ch:quantum} electrons were eternal. Here $E=mc^2$ gets to work: put in enough energy, and particles appear.
- **There is one field for each kind of particle**: an electron field, an up-quark field, a photon field. A photon is one step in the electromagnetic field.

::: math A field from ladder operators
In a box of volume $\mathcal V$, each allowed $\mathbf k$ gets its own pair of operators from {@ch:quantum}, with $a_{\mathbf k}a^\dagger_{\mathbf q}-a^\dagger_{\mathbf q}a_{\mathbf k} = \delta_{\mathbf{kq}}$. Then

$$\phi(\mathbf x,t) = \sum_{\mathbf k}\frac{1}{\sqrt{2\omega_k\mathcal V}}\left(a_{\mathbf k}\,\e^{\i(\mathbf k\cdot\mathbf x-\omega_kt)} + a^\dagger_{\mathbf k}\,\e^{-\i(\mathbf k\cdot\mathbf x-\omega_kt)}\right),$$

$$H=\sum_{\mathbf k}\omega_k\left(a^\dagger_{\mathbf k}a_{\mathbf k}+\tfrac12\right).$$

The empty state $|0\rangle$ has $a_{\mathbf k}|0\rangle=0$ for all $\mathbf k$. One particle of momentum $\mathbf k$ is $a^\dagger_{\mathbf k}|0\rangle$. Two are $a^\dagger_{\mathbf k}a^\dagger_{\mathbf q}|0\rangle$, which equals $a^\dagger_{\mathbf q}a^\dagger_{\mathbf k}|0\rangle$. Swapping the two makes *no difference to the state*. That is what "identical" means, and particles like this are called **bosons**.
:::

## Emptiness is busy

The lowest rung is not zero. Even with no particles at all, each wave of the field has $\tfrac12\hbar\omega_k$, and its height jitters, like the paths in {@fig:pimc}. Empty space, the **vacuum**, is the lowest state of all the fields together. It is not the same as nothing.

{{fig vacuum wide | A slice through the vacuum of a field, simulated by drawing each wave at random with the spread of its lowest rung. No particle is present. Left and right use the same random numbers and differ only in how fine the smallest waves are.}}

The two pictures of {@fig:vacuum} warn of trouble. The finer you look, the wilder it gets. Add up $\tfrac12\hbar\omega_k$ over ever shorter waves, and the total grows without limit. For most purposes this does not matter, since only *differences* of energy can be felt. But two questions remain, and we will meet both again: what happens when particles interact with this jitter ({@ch:loops}), and why the jitter does not make space curl up under gravity ({@ch:open}).

::: cards
Q: What is a particle, in quantum field theory?
A: One step of energy ħω in one wave of a field, carrying momentum ħk.
Q: Why are all electrons exactly alike?
A: They are excitations of one and the same field.
Q: What is the vacuum?
A: The lowest energy state of all fields. No particles, but every wave of the field still has its zero-point jitter.
:::

## What we have not put in

This field does nothing interesting. Its ripples pass through each other, since {@eq:kg} is linear: the sum of two solutions is a solution. A world of free fields is a world without events. To make particles bounce, stick and turn into each other, the Lagrangian needs terms with *three or more* fields multiplied together. Such a term is called an **interaction**. The next chapter adds one, and forces appear.

::: problems
P: A string of light bulbs radiates 10 W of yellow light (590 nm). How many steps per second does it add to the electromagnetic field?
S: One photon has $E=2\pi\hbar c/\lambda = 1240/590 = 2.10$ eV $=3.4\times10^{-19}$ J. So $10/3.4\times10^{-19} = 3\times10^{19}$ per second. With so many steps, you never notice the ladder.
P: Show that a packet of waves in a field with mass $m$ moves at the speed $k/\omega$, and that this equals the speed $p/E$ from {@ch:spacetime}.
S: A packet moves at the slope of the curve, $\dd\omega/\dd k$. From $\omega^2=k^2+m^2$, $2\omega\,\dd\omega = 2k\,\dd k$, so the slope is $k/\omega$. With $p=\hbar k$ and $E=\hbar\omega$ this is $p/E$.
P: In the listing, the massless ripple with $k=2$ was a little slower than light, 0.996. Why?
S: The computer's row has a real spacing, $dx=0.1$. Waves only a few dozen steps long feel that the row is made of pieces, and lag. On a lattice $\omega = \frac{2}{dx}\sin\frac{k\,dx}{2}$ (for small time steps), whose slope at $k=2$ is $\cos(0.1)=0.995$, a little less than 1. If space itself were grainy, very energetic light would lag in the same way. Astronomers have looked for this in flashes from distant explosions.
P: What would a field with a *negative* $m^2$ do?
S: Then $\omega^2=k^2-|m^2|$ is negative for long waves, so $\omega$ is imaginary and the wave grows like $\e^{|m|t}$ instead of swinging. The tie *pushes* the field away from zero. Zero is then not the vacuum, but the top of a hill, and the field rolls off to somewhere else. That is how the Higgs field works ({@ch:higgs}).
:::
