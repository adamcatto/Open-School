---
id: dirac
n: 7
part: Fields
title: Spin and antimatter
lede: Matter needs two full turns to come back to where it began. Taking that seriously, together with relativity, forces antimatter to exist.
---

Hold a cup on your flat palm and turn your hand a full circle, keeping the cup level. Your arm is now twisted, though the cup is back. Turn it *once more the same way*, over your head this time, and the twist is gone. Two turns, and everything is as before.

This is no trick of the elbow. It is a fact about rotations in three dimensions. And every particle of matter knows it.

## Half-spin

The field of {@ch:fields} was one number at each point. Turn your head, and a number stays the same. The electromagnetic field is an arrow at each point, and turns with you. Is there anything in between?

There is, and it is subtle. Because probabilities come from *squares* of amplitudes, a full turn may bring an amplitude back with a minus sign, and no single measurement would notice.

{{widget spin | Turn a particle. Left: where its spin points. Right: its amplitude, on a strip with one twist. After one full turn, the arrow is back and the amplitude is not. | spin-p | The spin of an electron as it is turned about. After 360° the arrow points as before, but the amplitude has changed sign. Only after 720° is everything back, as on a strip of paper with one twist.}}

Objects that do this are called **spinors**. They have two complex components, usually "up" and "down" along some axis. Turned by an angle $\theta$, they change by $\theta/2$, and hence the name **spin ½**. All matter particles have it. Force carriers have spin 1, and the Higgs boson 0.

The minus sign is real. If you split a beam of neutrons, turn one half by 360° with a magnet, and bring the halves together, bright stripes become dark. It was done in 1975.

::: math Rotations by matrices
A rotation about the unit axis $\mathbf n$ acts on a two-component spinor $\chi$ as

$$U = \e^{-\i\theta\,\mathbf n\cdot\boldsymbol\sigma/2} = \cos\tfrac\theta2 - \i\,\mathbf n\cdot\boldsymbol\sigma\,\sin\tfrac\theta2,$$

with the **Pauli matrices**

$$\sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad\sigma_2=\begin{pmatrix}0&-\i\\\i&0\end{pmatrix},\quad\sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.$$

At $\theta=2\pi$, $U=-1$. These $2\times2$ matrices, with $U^\dagger U=1$ and determinant 1, form a set called **SU(2)**. Every rotation in space belongs to two of them, $U$ and $-U$. What defines rotations is how the small ones fail to commute: $\left[\tfrac{\sigma_1}2,\tfrac{\sigma_2}2\right] = \i\,\tfrac{\sigma_3}2$, and so on round the circle, where $[A,B]=AB-BA$. Any set of three matrices with this rule describes something that can be rotated. The smallest ones are $2\times2$. SU(2) will return in {@ch:colour} in a completely different role.
:::

::: cards
Q: What happens to the amplitude of a spin-½ particle after a turn of 360°?
A: It changes sign. It takes 720° to come back.
Q: What spins do matter particles, force carriers and the Higgs boson have?
A: ½, 1 and 0.
:::

## Matter takes up room

Swap two identical particles. Nothing you can measure may change, so the joint amplitude either stays the same or changes sign.

- **Bosons**: it stays the same. They like to share a state, which is why a laser works.
- **Fermions**: it changes sign. If both are in the *same* state, swapping them does nothing, so the amplitude equals minus itself. It must be zero. **Two fermions are never in the same state.**

{{fig exchange wide | The joint wave of two particles on a line. The dashed line is where both are at the same place. Bosons crowd along it. For fermions the wave vanishes there: they keep apart, though no force acts.}}

Wolfgang Pauli found that spin decides: whole spins are bosons, half spins are fermions. Swapping two things and turning one of them round by 360° are the same operation, as you can check with a belt, so the same minus sign appears in both. The proof needs relativity as well. This **exclusion principle** fills atoms shell by shell, and so makes chemistry. It is why your hand does not pass through the table.

## The square root that found antimatter

In 1928 Paul Dirac wanted an equation for the electron that obeyed relativity and had only a *first* derivative in time, as Schrödinger's does. So he needed the square root of $E^2 = p^2+m^2$, but without the root sign: something *linear* in $E$ and $\mathbf p$ whose square is right. No ordinary numbers can do it. Four matrices can.

$$\begin{gathered}(\i\gamma^\mu\partial_\mu - m)\,\psi = 0\\[3pt] \gamma^\mu\gamma^\nu+\gamma^\nu\gamma^\mu = 2g^{\mu\nu}.\end{gathered}$$ {#eq:dirac}

This is the **Dirac equation**. Here $g^{\mu\nu}$ holds the signs $(+,-,-,-)$ of {@eq:interval}. Apply the operator $\i\gamma^\mu\partial_\mu$ twice, the mixed terms cancel in pairs, and $E^2-p^2=m^2$ is left.

{{code dirac.py | Dirac's matrices at work}}

The smallest matrices that work are $4\times4$, so $\psi$ has four components. Two are the electron's spin, up and down. Dirac had not put spin in. It came out. And the other two?

They describe solutions that turn the other way in time, with $\e^{+\i Et}$ instead of $\e^{-\i Et}$. Dirac struggled with them for three years. In quantum field theory, their meaning is plain: just as a real field contains $a$ and $a^\dagger$, the electron field contains "remove an electron" and "add *something else*", with the same mass and spin and the opposite charge.

{{fig antimatter wide | One line through spacetime, in which an electron is scattered twice. Observer 1 sees one electron throughout. For observer 2, moving fast, the order of the two events is reversed: in between there are three particles, and one of them has the opposite charge.}}

{@fig:antimatter} shows why it had to be. Quantum particles leak a little outside the light cone. For events that far apart, the order depends on who looks ({@fig:boost}). What one observer calls "a particle went from A to B", another must call "something went from B to A", carrying the opposite charge. **Relativity and quantum mechanics together demand an antiparticle for every particle.** Carl Anderson saw the first, the **positron**, in a cloud chamber in 1932.

::: math Why the electron is a magnet of strength 2
Add an electromagnetic field, by the rule that {@ch:gauge} will derive, $\mathbf p\to\boldsymbol\pi=\mathbf p-q\mathbf A$. At low speed, the Dirac equation gives a kinetic energy of $(\boldsymbol\sigma\cdot\boldsymbol\pi)^2/2m$. Now $\sigma_i\sigma_j = \delta_{ij}+\i\epsilon_{ijk}\sigma_k$, and the components of $\boldsymbol\pi$ do not commute, because $\mathbf p$ differentiates $\mathbf A$:

$$\frac{(\boldsymbol\sigma\cdot\boldsymbol\pi)^2}{2m} = \frac{\boldsymbol\pi^2}{2m} - \frac{q}{2m}\,\boldsymbol\sigma\cdot\mathbf B = \frac{\boldsymbol\pi^2}{2m} - g\,\frac{q}{2m}\,\mathbf s\cdot\mathbf B,\qquad \mathbf s=\frac{\boldsymbol\sigma}2,\quad g=2 .$$

A spinning ball of charge would have $g=1$. Experiments had found 2, and nobody knew why. The next chapter computes the small departure from 2.
:::

::: cards
Q: Why can two fermions not be in the same state?
A: Swapping them changes the sign of the amplitude; for equal states it would equal minus itself, so it is zero.
Q: What was Dirac looking for, and what did he find besides?
A: An equation linear in energy and momentum whose square gives E² = p² + m². It came with spin ½ and antimatter.
Q: Why must every particle have an antiparticle?
A: Quantum particles leak outside the light cone, where the time order depends on the observer. A particle going from A to B for one is an opposite charge going from B to A for another.
:::

## Left and right

A massless particle of spin ½ can spin in two ways as it flies: like a right-handed screw, or a left-handed one.

{{fig handed wide | Spin along the direction of flight (right-handed) or against it (left-handed). Left: a massless particle's hand is the same for everyone. Right: a heavy particle can be overtaken. It then seems to fly backwards, with the same spin, so its hand has changed.}}

For a massless particle, everyone agrees on which it is, since nobody can overtake it. So the left-handed and right-handed electron would be two *different* particles, with two separate fields $\psi_L$ and $\psi_R$. **Mass is what joins them.** In the Lagrangian the mass term is

$$m\left(\bar\psi_L\psi_R+\bar\psi_R\psi_L\right),$$ {#eq:massterm}

which turns left into right and back. An electron at rest is, in a sense, a left-handed and a right-handed massless particle flipping into each other, at a rate set by $m$.

This looks like a detail. It is not. The weak force acts *only on the left-handed ones*, and that will make {@eq:massterm} illegal. To rescue the masses, we shall need the Higgs field.

## A first real prediction

Everything is now in place for a real calculation. An electron and a positron annihilate into a photon, which turns into a muon and an antimuon: the middle drawing of {@fig:feyn}. Two corners, one propagator, spinors at the ends. The result, at energies well above the muon's mass, is

$$\begin{gathered}\frac{\dd\sigma}{\dd\Omega} = \frac{\alpha^2}{4s}\left(1+\cos^2\theta\right)\\[3pt] \sigma = \frac{4\pi\alpha^2}{3s},\end{gathered}$$ {#eq:mumu}

where $\sqrt s$ is the total energy, $\theta$ the angle between muon and beam, and $\dd\Omega$ a small patch of directions. The end of the listing above computes it by brute force, with matrices. It finds the $1+\cos^2\theta$ shape, and 0.869 nanobarn at 10 GeV.

{{fig angular wide | Simulated: 4,000 muon pairs drawn from the computed probability. Left: where the muons go. Right: the count against the angle, with the prediction. The shape is a fingerprint of spin: for particles of spin 0 it would be the dashed curve.}}

Now replace the muons by quarks. The same formula holds, times the square of the quark's charge. Quarks turn into sprays of other particles, but the *total* rate knows nothing of that. So the ratio

$$\begin{aligned}R &= \frac{\sigma(e^+e^-\to\text{quarks})}{\sigma(e^+e^-\to\mu^+\mu^-)}\\[3pt] &= N\sum_{\text{quarks}}Q^2\end{aligned}$$ {#eq:R}

simply counts them. At 30 GeV, five quarks are light enough to be made: $\sum Q^2 = 3\cdot\tfrac19+2\cdot\tfrac49 = \tfrac{11}{9}$. Measurements give a little more than $\tfrac{11}3$, not $\tfrac{11}9$. So each quark must be counted $N=3$ times. Quarks have a hidden property with three values. It is called **colour**, and {@ch:colour} is about it.

::: cards
Q: What does "left-handed" mean for a particle, and when do all observers agree on it?
A: Its spin points against its direction of flight. All agree only if it is massless, because then it cannot be overtaken.
Q: What does a mass term do to the left- and right-handed parts of a matter field?
A: It joins them: it turns left-handed into right-handed and back.
Q: How do we know that quarks come in three colours, from e⁺e⁻ collisions?
A: The rate into quarks, compared with muons, is three times the sum of the squared quark charges.
:::

::: problems
P: Below the threshold for charm quarks (about 3.7 GeV) only u, d and s can be made. What is $R$? And above it, below bottom?
S: $3(\tfrac49+\tfrac19+\tfrac19) = 2$. With charm: $2+3\cdot\tfrac49 = \tfrac{10}3$. The step in the data near 4 GeV is the arrival of a new quark.
P: A photon of 5 MeV flies through empty space. Can it turn into an electron and a positron? What about near a nucleus?
S: Not in empty space: $q^2=0$ for the photon, but any pair has an invariant mass of at least $2m_e = 1.02$ MeV. Near a nucleus, a second photon from the nucleus can take up momentum, and pairs appear. Most gamma rays above a few MeV end that way in heavy matter.
P: Check by hand that $(\boldsymbol\sigma\cdot\mathbf p)^2=\mathbf p^2$, and explain why this makes $\boldsymbol\sigma\cdot\mathbf p$ a square root of $E^2$ for massless particles.
S: $\sum_{ij}p_ip_j\sigma_i\sigma_j$. Terms with $i\ne j$ cancel in pairs, since $\sigma_i\sigma_j=-\sigma_j\sigma_i$. Those with $i=j$ give $p_i^2$, as $\sigma_i^2=1$. So $\mathbf p^2$. With $m=0$, $E^2=\mathbf p^2$, and $E=\pm\boldsymbol\sigma\cdot\mathbf p$: two separate equations of two components, one for each hand. These are the Weyl equations.
P: Your body holds about 25 kg of protons, neutrons and electrons with "up" spins and as many "down". Why does the exclusion principle allow so many in one body?
S: They are not in the same *state*: they differ in place, momentum or spin. The principle says that you must find a new state for each, and new states cost momentum. That cost is what makes matter resist being squeezed.
:::
