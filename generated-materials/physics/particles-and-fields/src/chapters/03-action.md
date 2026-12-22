---
id: action
n: 3
part: The rules
title: The laws in one line
lede: Give every possible history a number, the action. Nature follows the history where that number does not change. Every law in this booklet will be written this way.
---

Throw a ball to a friend. You can explain its path in two ways.

The first is Newton's. At each instant a force acts, so the ball's motion changes a little, and then a little more. The path is built up step by step.

The second looks at the whole journey at once. Of all the ways to get from your hand to your friend's in two seconds, compare a number called the **action**. The real path is the one where the action is smallest. It gives the same answer, and it is the version that survived. Relativity, quantum theory and every force in this booklet are written in it.

## Scoring a path

Kinetic energy is the energy of moving, $T = \tfrac12mv^2$. Potential energy is the energy of being in a place, for a ball at height $x$, $V = mgx$. Their *difference*, $L = T - V$, is called the **Lagrangian**. Add it up over the journey and you have the action:

$$S = \int (T - V)\,\dd t = \int L\,\dd t.$$ {#eq:action}

The minus sign sets up a bargain. High up, $V$ is large, which lowers the score, so the ball gains by going high. But going high and returning in time needs speed, and that costs. The real path is the best deal.

{{fig paths wide | Left: five ways to throw a ball up and catch it two seconds later. Right: the action of each, against the greatest height. The curve is flat at the bottom, and that is where the real ball goes.}}

Nothing in the next program mentions a force or an acceleration. It begins with random nonsense and keeps changing the path to lower the action.

{{code least_action.py | Finding a path without forces}}

It arrives at Newton's parabola to about a millimetre. (The action itself is off by 0.02 because the program cuts time into 40 steps.) You can try to beat it by hand.

{{widget action | Drag the points of the path. The score is the action. Can you get below Newton? Then change gravity. | action-p | The bargain along the way. For three paths, the running total of kinetic minus potential energy, whose end value is the action. Going too high costs speed early on. Staying low gains nothing.}}

::: math From least action to the laws of motion
"The action does not change for small changes of the path" is a precise condition. Let the path be $x(t)$ and shift it by a tiny $\eta(t)$, zero at both ends. For any Lagrangian $L(x,\dot x)$, where $\dot x$ is the rate of change of $x$,

$$\delta S = \int\left(\frac{\partial L}{\partial x}\,\eta + \frac{\partial L}{\partial \dot x}\,\dot\eta\right)\dd t = \int\left(\frac{\partial L}{\partial x} - \frac{\dd}{\dd t}\frac{\partial L}{\partial\dot x}\right)\eta\,\dd t .$$

The second step moves the dot from $\eta$ to the other factor (integration by parts), which costs a minus sign and leaves nothing at the ends. This must vanish for *every* $\eta$, so the bracket must vanish at every moment:

$$\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot x} = \frac{\partial L}{\partial x}.$$

These are the **Euler–Lagrange equations**. For $L = \tfrac12m\dot x^2 - V(x)$ they say $m\ddot x = -\dd V/\dd x$: Newton's law. Strictly the action is *stationary*, flat, and not always smallest.
:::

::: cards
Q: What is the action of a path?
A: The sum over time of the Lagrangian, kinetic minus potential energy.
Q: Which path does a classical object take?
A: The one for which the action is stationary: small changes of the path do not change it.
Q: What do the Euler–Lagrange equations give for L = ½mẋ² − V(x)?
A: Newton's law, mass times acceleration equals −dV/dx.
:::

## Why this form won

**It is short.** One expression holds all the equations of motion, for any number of particles and fields. The whole Standard Model fits on a mug.

**It respects symmetry at sight.** The action is a single number. If you want laws that are the same for all observers, build the Lagrangian out of things that all observers agree on, and you are done. For a free relativistic particle, there is just one candidate: the proper time of {@ch:spacetime}, $S = -m\int\dd\tau$. A free particle moves so that its own clock shows the *longest* possible time.

**It turns symmetry into conservation.** That is the next section, and the deepest thing in classical physics.

## Symmetry makes things last

A **symmetry** is a change that makes no difference. Turn a perfect sphere, and nobody can tell. Do an experiment here or a metre to the left, today or tomorrow, facing north or east: the same laws hold. These are symmetries of the action.

In 1918 Emmy Noether proved that each one comes with a quantity that never changes.

{{fig noether wide | Three symmetries, and what each one keeps fixed, in computed motion. Left: two bodies whose force depends only on their distance: total momentum stays level while the two parts trade. Middle: a planet round a fixed sun: spin about the centre stays level. Right: laws that do not change with time: energy stays level.}}

| If the laws do not care about... | ...then this is conserved |
|---|---|
| where you are | momentum |
| when you are | energy |
| which way you face | angular momentum |
| the phase of a quantum wave ({@ch:gauge}) | electric charge |

The last line may puzzle you now. It is the seed of the second half of this booklet.

::: math Noether's theorem in five lines
Suppose the change $x \to x + \epsilon\,\xi$, with a small constant $\epsilon$, leaves $L$ the same. For instance, $\xi=1$ is a shift of everything. Then

$$0 = \frac{\delta L}{\epsilon} = \frac{\partial L}{\partial x}\,\xi + \frac{\partial L}{\partial\dot x}\,\dot\xi .$$

On a real path the Euler–Lagrange equation replaces $\partial L/\partial x$ by $\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot x}$, so the right side is the rate of change of a product:

$$\frac{\dd}{\dd t}\left(\frac{\partial L}{\partial\dot x}\,\xi\right) = 0 .$$

What is in brackets never changes. For a shift, it is $\partial L/\partial\dot x = m\dot x$, the momentum. For a rotation it is the angular momentum. For fields the same steps give a density and a flow, a **current** $j^\mu$ with $\partial_\mu j^\mu = 0$: what leaves one place arrives next door.
:::

::: key
Every law can be written as "the action is stationary". Every continuous symmetry of the action gives a conserved quantity.
:::

This changes how physics is done. Before Noether you guessed forces and then looked for things that are conserved. After her you guess *symmetries*, and write down the actions that have them. There are often very few.

## A question to carry forward

There is something uncanny in all this. How does the ball know, when it leaves your hand, which path will turn out best? It cannot have tried them all.

Or can it? The action has units of energy times time, and nature has a constant with just those units: $\hbar = 1.05\times10^{-34}$ joule seconds. The ball's action is about 32 of those joule seconds, some $10^{35}$ times $\hbar$. For an electron in an atom the ratio is about 1, and there, as the next chapter shows, the electron really does try them all.

::: cards
Q: What does Noether's theorem say?
A: Each continuous symmetry of the action gives a quantity that is conserved.
Q: Which symmetries give momentum, energy and angular momentum?
A: Sameness of the laws under shifts in space, shifts in time, and rotations.
Q: How do you make sure that a law is the same for all observers?
A: Build its Lagrangian only from quantities on which all observers agree.
:::

::: problems
P: A free ball ($V=0$) must go from 0 to $X$ in time $T$. Show that steady speed has a lower action than going at $1.5\times$ that speed for the first half and $0.5\times$ for the second.
S: With $v=X/T$, steady motion has $S=\tfrac12mv^2T$. The uneven trip has $\tfrac12m\cdot\tfrac T2(1.5^2+0.5^2)v^2 = \tfrac12mv^2T\times1.25$. In general the average of $v^2$ is least when $v$ is constant. That is Newton's first law, from least action.
P: A bead slides on a tilted, frictionless wire. Is its momentum conserved? Is its energy?
S: Moving the bead along the wire changes its height, so the laws *do* care where it is: momentum along the wire is not conserved. Nothing depends on the time, so energy is conserved.
P: A Lagrangian for two particles is $L=\tfrac12m_1\dot x_1^2+\tfrac12m_2\dot x_2^2-V(x_1-x_2)$. Find the symmetry and the conserved quantity.
S: Shifting both by the same amount leaves $x_1-x_2$ alone, so $\xi_1=\xi_2=1$. Noether gives $\partial L/\partial\dot x_1+\partial L/\partial\dot x_2 = m_1\dot x_1+m_2\dot x_2$, the total momentum. Newton's third law was a symmetry all along.
P: If the strength of gravity grew slowly with time, how could you build a machine that makes energy from nothing?
S: Lift a weight today and store it. Next year gravity is stronger, so lowering it returns more energy than you put in. Repeat. The laws would depend on *when*, and Noether's link between time and energy would be broken.
:::
