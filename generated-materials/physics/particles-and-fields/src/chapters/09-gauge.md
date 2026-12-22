---
id: gauge
n: 9
part: Gauge theory
title: The freedom to choose
lede: Let every point of space set its own zero for the electron's arrow. To compare arrows at different places you then need a new field, and that field is electromagnetism.
---

Imagine a chain of countries, each with its own currency. A government may cut two zeros off its banknotes overnight. Nobody gets richer or poorer, as long as the exchange rates at the borders are changed to match. The *names* of the prices are a free choice in each country. The exchange rates are the price of that freedom.

Now suppose you carry money round a loop of countries, changing it at each border, and come home with more than you had. No renaming can explain that away. It is real, and everyone agrees on it.

This is electromagnetism. The currency is the electron's arrow, the exchange rates are the electromagnetic potential, and the gain round a loop is the magnetic field.^[The comparison is due to the physicist Juan Maldacena, who has worked it out in detail. See the reading list in {@ch:credits}.]

## An arrow you cannot see

By {@ch:quantum}, an electron has an arrow at each point, $\psi = |\psi|\,\e^{\i\phi}$, and only lengths of sums can be measured. So turn all arrows in the universe by the same angle, $\psi\to\e^{\i\alpha}\psi$, and nothing changes. That is a symmetry, and by Noether's theorem ({@ch:action}) something is conserved. It is electric charge.

But it is a strange symmetry. It says that an observer here, and one in another galaxy, must turn their arrows *together*. Relativity has taught us to dislike "together". Why should the choice of zero here have anything to do with the choice there?

So demand more. **Let everyone choose, at each point and each moment.** This is called **local** or **gauge** freedom:

$$\psi(x)\ \to\ \e^{\i\alpha(x)}\,\psi(x),$$ {#eq:local}

where $\alpha(x)$ may be any function you like.

{{fig dial wide | The electron's arrow along a line. Top: the original. Middle: all arrows turned together. The pattern is the same, and nothing can be noticed. Bottom: each turned by its own amount. The pattern is destroyed, unless something records how the zeros differ.}}

At once there is trouble. The energy of a wave depends on how fast its arrow turns from one place to the next, that is on comparing neighbours. If each place has its own zero, comparing neighbours directly means nothing. In {@fig:dial}, a calm wave has become a wild one.

## A field that compares

What is missing is an exchange rate: a number on the link between neighbouring points that says how the zero here relates to the zero there. Call it $A$. To compare the arrows at $x$ and $x+\dd x$, first carry the second back along the link, which turns it by $-qA\,\dd x$. Then subtract. The result is the **covariant derivative**:

$$D_\mu\psi = \left(\partial_\mu - \i qA_\mu\right)\psi .$$ {#eq:covariant}

If the zeros are reset by $\alpha(x)$, the exchange rates change to match:

$$A_\mu\ \to\ A_\mu + \frac1q\,\partial_\mu\alpha .$$ {#eq:gaugeA}

Then $D_\mu\psi$ turns exactly as $\psi$ does, by $\e^{\i\alpha(x)}$, and its length is the same for everyone. Replace each $\partial$ in the Lagrangian of matter by $D$, and the whole law has gauge freedom.

Look at what happened. We asked for a freedom to choose conventions. We had to invent a field $A_\mu$, with one component for each direction of spacetime. And $D_\mu$ contains the product $qA_\mu\psi$: the new field *acts on matter*, in a fixed way, with a strength $q$.

::: key
Demanding the freedom to choose the phase at every point forces a field into existence that couples to charge. That field is the photon's. Its form is not a guess, but a consequence.
:::

{{code gauge_u1.py | Re-aiming every arrow}}

The program resets the zero at random at each of a thousand points. The naive energy changes. The energy computed with the links does not, to the last digit.

{{widget gauge | A field of arrows, with a connection on the links. Press "scramble" to choose new zeros everywhere. The arrows go wild, but the energy and the field in each square stay the same. Then add a real field, and see that no choice of zeros removes it. | gauge-p | Left: calm arrows. Middle: the same state after a random choice of zeros, with links that record it. The field, shaded in each square, is still zero everywhere. Right: a true field through the middle, which no choice of zeros can remove.}}

::: cards
Q: What is the difference between a global and a local (gauge) phase symmetry?
A: Global: all arrows turn by the same angle. Local: by a different angle at each point and time.
Q: What does the field A do in gauge theory?
A: It records how the zeros of phase at neighbouring points relate, so that arrows at different places can be compared.
Q: Write the covariant derivative of a field with charge q.
A: D_μψ = (∂_μ − iqA_μ)ψ.
:::

## What is real: the loop

The potential $A$ depends on conventions, so it cannot be "real" by itself. What survives? The gain round a loop. Carry an arrow round a small square and compare it with where it began. For a square in the $\mu\nu$ plane it has turned by $q$ times the area times

$$F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu .$$ {#eq:F}

{{fig loopfield wide | Carrying an arrow round a square. Left: no field, and it comes back as it left. Right: with a field through the square, it comes back turned. The angle is the charge times the field times the area, and does not depend on anybody's zeros.}}

$F$ does not change under {@eq:gaugeA}, because $\partial_\mu\partial_\nu\alpha = \partial_\nu\partial_\mu\alpha$. Its six components are three of the electric field $\mathbf E$ (loops with one side in time) and three of the magnetic field $\mathbf B$ (loops in space). **A field is a failure to come back unchanged.** Mathematicians had studied this under the name **curvature**, and we shall see in {@ch:gravity} that gravity is the same thing again.

The simplest Lagrangian made from $F$ alone that all observers agree on is $F_{\mu\nu}F^{\mu\nu}$. So symmetry leaves us with

$$\begin{aligned}\mathcal L_{\text{QED}} =\ &-\tfrac14F_{\mu\nu}F^{\mu\nu}\\ &+ \bar\psi\left(\i\gamma^\mu D_\mu - m\right)\psi .\end{aligned}$$ {#eq:qed}

That is **quantum electrodynamics**: all of electricity, magnetism, light, and through them chemistry. One formula, two inputs, $m$ and $q$.

::: math Maxwell's equations from one line
Vary {@eq:qed} with respect to $A_\nu$. The first term gives $\partial_\mu F^{\mu\nu}$, the second the current $j^\nu = q\,\bar\psi\gamma^\nu\psi$:

$$\partial_\mu F^{\mu\nu} = j^\nu .$$

For $\nu=0$ this is Gauss's law, $\nabla\cdot\mathbf E=\rho$. For $\nu=1,2,3$ it is Ampère's law with Maxwell's addition, $\nabla\times\mathbf B-\partial_t\mathbf E=\mathbf j$. The other two, $\nabla\cdot\mathbf B=0$ and $\nabla\times\mathbf E+\partial_t\mathbf B=0$, hold without any action, because of the way $F$ is built from $A$: they say that the total curvature over a closed surface is zero. And as $F^{\mu\nu}=-F^{\nu\mu}$, applying $\partial_\nu$ to both sides gives $\partial_\nu j^\nu=0$. **Charge must be conserved, or the equations contradict themselves.**
:::

## Two predictions

**The photon has no mass.** A mass would need a term $\tfrac12m^2A_\mu A^\mu$ in the Lagrangian. Under {@eq:gaugeA} that term changes. It is forbidden. Hence light travels at the speed of light, and electricity reaches for ever.

**The potential matters where the field is zero.** In 1959 Yakir Aharonov and David Bohm considered a long thin coil. Outside it, $\mathbf B=0$ everywhere. But a loop *around* the coil encloses field, so an arrow carried round it turns. Send electrons past the coil on both sides, never through it, and the stripes behind should shift. They do.

{{fig ab wide | The Aharonov–Bohm effect, computed. Electrons pass on both sides of a coil whose magnetic field is entirely inside. As the field inside rises, the stripes move, although no electron ever meets the field. After one full turn of phase the pattern is back.}}

Akira Tonomura's group in Japan showed it beyond doubt in 1986 with a tiny ring magnet wrapped in a superconductor. The force on the electron is zero all along its path. Only the *loop* knows.

So neither the force nor the potential is the best description. The best one is the set of all angles picked up around all closed loops. Remember it: in the next chapter we shall compute with those.

::: math Counting: a photon has two states, not four
$A_\mu$ has four components. One, $A_0$, has no $\partial_tA_0$ in the Lagrangian, so it is not free: it is fixed by the charges, through Gauss's law. Another can be set to anything by choosing $\alpha(x)$. Two are left, both at right angles to the direction of flight: the two polarisations of light. A *massive* carrier has three, because one can go to its rest frame, where all directions are equal. Going from two to three will matter in {@ch:higgs}.

In the path integral, this freedom means that every physical state is counted infinitely often, once for each choice of $\alpha$. One must fix a choice, a **gauge**, and correct for it. Ludvig Faddeev and Victor Popov found how. For electricity the correction is trivial. For the theories of the next chapter it brings in extra fields that appear only inside loops, called ghosts.
:::

::: cards
Q: How is the field strength F related to the potential A, geometrically?
A: F is the turn an arrow gets when carried round a small loop, per charge and area. It does not depend on the choice of zeros.
Q: Why must the photon be massless?
A: A mass term A_μA^μ changes under a gauge change, so it is forbidden.
Q: What does the Aharonov–Bohm effect show?
A: Electrons are affected by a magnetic field that they never touch, through the phase around a loop that encloses it.
:::

## What did we really assume?

A caution, because this argument is often oversold. Gauge "symmetry" is not a symmetry like turning a sphere. Turned spheres are different states that look alike. Two settings of the zeros are *the same state*, described twice. Gauge freedom is redundancy.

Why then is it so powerful? Because we wanted a massless particle of spin 1, with two polarisations, in a theory that obeys relativity and quantum mechanics. The only known way to write that with local fields is to use four components and declare two of them to be mere description. Read this way, gauge freedom is the price of describing forces *locally*, point by point. Whichever way you read it, the outcome is the same, and very rigid: the carriers must couple as in {@eq:covariant}, and to a conserved charge.

::: problems
P: Show that $D_\mu\psi\to\e^{\i\alpha}D_\mu\psi$ under {@eq:local} and {@eq:gaugeA}.
S: $\partial_\mu(\e^{\i\alpha}\psi) = \e^{\i\alpha}(\partial_\mu\psi+\i(\partial_\mu\alpha)\psi)$. The new potential gives $-\i q(A_\mu+\tfrac1q\partial_\mu\alpha)\e^{\i\alpha}\psi$, whose second part is $-\i(\partial_\mu\alpha)\e^{\i\alpha}\psi$. The two terms with $\partial_\mu\alpha$ cancel.
P: How much magnetic flux through the coil shifts the stripes of an electron by exactly one period? ($\hbar=1.055\times10^{-34}$ J s, $e=1.602\times10^{-19}$ C.)
S: The phase is $e\Phi/\hbar = 2\pi$, so $\Phi = 2\pi\hbar/e = 4.14\times10^{-15}$ T m². In a superconductor the carriers are pairs with charge $2e$, and flux comes in lumps of half of this.
P: Suppose somewhere there were a single magnetic pole, with flux $\Phi$ streaming out of it in all directions. Use a loop round the equator to show that charge must come in multiples of a unit.
S: The angle picked up round the equator can be computed from the flux through the northern half, $q\Phi/2\hbar$, or through the southern half, $-q\Phi/2\hbar$. Both describe the same loop, so they may differ only by whole turns: $q\Phi/\hbar=2\pi n$. If one pole exists anywhere, every charge must be a multiple of $2\pi\hbar/\Phi$. That is Dirac's argument of 1931. No pole has been found.
P: If the photon had a tiny mass $\mu$, what would happen to the magnetic field of a planet?
S: It would fall off as $\e^{-\mu r}$ beyond $r\sim1/\mu$, as in {@eq:yukawa}. Spacecraft find Jupiter's field to follow the massless form out to hundreds of thousands of kilometres. So $1/\mu$ is larger, and $\mu$ less than about $\hbar c/(5\times10^8\ \text{m}) = 4\times10^{-16}$ eV.
:::
