---
id: sm
n: 12
part: Gauge theory
title: The Standard Model
lede: Three gauge freedoms, one Higgs field, and three copies of five kinds of matter. That is the whole of it, and it cannot be changed much without falling apart.
---

We have all the parts. This chapter bolts them together, and checks that the machine does not contradict itself. It nearly does.

## The parts list

**Freedoms.** At each point of spacetime you may choose three things independently: the axes of colour, the axes of weak "up" and "down", and one phase. In symbols, SU(3) × SU(2) × U(1). They come with $8+3+1=12$ carriers.

**Matter.** Each kind of matter is told apart by how it answers these choices. The label of the phase is called **hypercharge** $Y$. What nobody expected: left-handed and right-handed matter answer *differently*.

{{fig smtable wide | One family of matter, sorted by its charges. Height: weak charge. Across: hypercharge. Left-handed particles come in pairs that the weak force swaps, and right-handed ones are single. The slanted lines join points of equal electric charge, Q = T₃ + Y. Quarks come in three colours. Two more families repeat the pattern.}}

| Name | Colours | Weak partners | $Y$ | Contains |
|---|---|---|---|---|
| $Q_L$ | 3 | 2 | $+\tfrac16$ | left-handed up and down quarks |
| $u_R$ | 3 | 1 | $+\tfrac23$ | right-handed up |
| $d_R$ | 3 | 1 | $-\tfrac13$ | right-handed down |
| $L_L$ | 1 | 2 | $-\tfrac12$ | left-handed neutrino and electron |
| $e_R$ | 1 | 1 | $-1$ | right-handed electron |
| $\phi$ | 1 | 2 | $+\tfrac12$ | the Higgs field |

Electric charge is $Q=T_3+Y$, where $T_3=\pm\tfrac12$ for the upper and lower partner, and 0 for singles. That is the mixture which the vacuum leaves alone.

**The law.** Everything we know about matter and forces, except gravity, is in these four lines:

$$\begin{aligned}\mathcal L =\ &-\tfrac14F_{\mu\nu}F^{\mu\nu}\\ &+\i\,\bar\psi\gamma^\mu D_\mu\psi\\ &+|D_\mu\phi|^2-V(\phi)\\ &-\left(\bar\psi_L\,y\,\phi\,\psi_R+\text{conjugate}\right)\end{aligned}$$ {#eq:sm}

1. The carriers, and how they act on each other.
2. Matter, and how it feels the carriers.
3. The Higgs field, and the masses of W and Z.
4. The masses and the mixing of matter.

Given the parts list, this is the *most general* expression with terms of units up to energy⁴. Nothing was left out for convenience, except one term that we discuss in {@ch:open}. The rest was dictated by symmetry.

::: cards
Q: What are the gauge freedoms of the Standard Model and their carriers?
A: SU(3) colour with 8 gluons, SU(2) weak with 3 carriers, U(1) hypercharge with 1. After the Higgs field acts: W⁺, W⁻, Z and the photon.
Q: How is electric charge built from weak charge and hypercharge?
A: Q = T₃ + Y.
Q: How do left- and right-handed matter differ in the Standard Model?
A: Left-handed particles come in weak pairs; right-handed ones do not feel the W at all.
:::

## The force that changes things

The strong force and electricity hold things together. The weak force *changes* them. Giving off a W turns a down quark into an up quark, and an electron neutrino into an electron. No other force can do it.

{{fig weakdecay wide | Three processes, one corner. Left: a neutron becomes a proton, an electron and an antineutrino: radioactivity. Middle: a muon decays. Right: the first step of sunlight, two protons that make heavy hydrogen. Every one goes through a W.}}

The Sun burns because of it, and burns slowly because the W is heavy. If the weak force were as strong at low energies as electricity, the Sun would have been gone long ago.

It also breaks a rule that everyone had taken for granted. Look at a process in a mirror. Could the mirror image also happen? For gravity, electricity and the strong force, always. In 1956 Tsung-Dao Lee and Chen Ning Yang noticed that nobody had checked this for the weak force. Within months, Chien-Shiung Wu did.

{{fig parity wide | Wu's experiment. Cobalt nuclei, all spinning the same way, give off electrons mostly against their spin axis. In a mirror the spin turns round but the electrons' direction does not, so the mirror image shows electrons coming out *along* the spin. That never happens.}}

Nature knows left from right. In the table above, that fact is built in at the deepest level: only left-handed matter has weak partners.

::: math From four lines to radioactivity
Take the W part of $\i\bar\psi\gamma^\mu D_\mu\psi$. With $W^\pm=(W^1\mp\i W^2)/\sqrt2$ it reads

$$\mathcal L_W=\frac{g}{\sqrt2}\,W^+_\mu\left(\bar u_L\gamma^\mu d_L+\bar\nu_L\gamma^\mu e_L\right)+\text{conjugate}.$$

At energies far below $m_W$ the propagator is $-1/m_W^2$, and the exchange of a W becomes a contact term, $-\tfrac{4G_F}{\sqrt2}(\bar u_L\gamma^\mu d_L)(\bar e_L\gamma_\mu\nu_L)$, with $G_F$ as in {@eq:fermi}. For the muon the rate can be worked out in closed form:

$$\Gamma_\mu=\frac{G_F^2m_\mu^5}{192\pi^3} .$$

With $m_\mu=0.10566$ GeV this is $3.01\times10^{-19}$ GeV, a lifetime of 2.19 µs. The measured one is 2.197 µs. The fifth power of the mass comes from counting units: $G_F^2$ has energy$^{-4}$, and a rate has energy$^1$. It explains why lifetimes vary so wildly: the tau is 17 times heavier than the muon, and lives $17^5\approx1.3$ million times shorter, and shorter still by a factor of about five, since it has five ways to decay.
:::

{{widget reaction | Is it allowed? Build a reaction, and the bookkeeping tells you which rules it breaks and which force could do it. | reaction-p | Bookkeeping for six reactions. A tick means that the total is the same before and after. If all rows balance and energy allows, the reaction happens somewhere. If any row fails, it has never been seen.}}

This bookkeeping rests on a principle that has never failed: **everything that is not forbidden happens.** If a reaction is never seen, look for the rule. (The last rule, that each lepton family is conserved, is only nearly true: neutrinos break it on long journeys, as {@ch:flavour} tells.)

::: cards
Q: What can the weak force do that no other force can?
A: Change one kind of quark or lepton into another, by giving off or absorbing a W.
Q: What did Wu's experiment show?
A: The weak force is not mirror-symmetric: cobalt nuclei emit electrons mostly against their spin.
Q: How does the lifetime of a particle that decays weakly depend on its mass?
A: Roughly as 1/m⁵, for energies far below the W mass.
:::

## Four sums that must vanish

Here is the near-contradiction. A symmetry of the classical action can fail in the quantum theory, because the path integral must also choose how to *count* paths, and there may be no way of counting that respects the symmetry. This is an **anomaly**. If it hits a gauge freedom, the theory is finished: charge is no longer conserved, and Maxwell's equations contradict themselves.

The danger comes from triangles: a loop of matter with three carriers at its corners. Left- and right-handed matter contribute with opposite signs. In electricity they cancel. In the Standard Model they are different, and there is no reason why the sums should come out to zero.

{{code anomalies.py | The sums that must be zero}}

They do. The quarks cancel the electrons, exactly, with fractions like $\tfrac16$ and colours counted three times. **Leave out the quarks, and the electron's world is inconsistent.** The program then tries 390,625 sets of hypercharges. Only one works, apart from swapping the names of $u$ and $d$.

{{fig anomaly wide | What each kind of matter adds to the sum of the cubes of hypercharge, over all its colours and partners. Quarks and leptons cancel exactly, and only if there are three colours. All counted as left-handed fields.}}

So here is an answer to an old question: why are the charges of proton and electron equal and opposite, to better than one part in $10^{20}$? If they were not, atoms would be charged, and the sums would not vanish.^[Strictly, this follows if there is no right-handed neutrino, or if neutrinos are their own antiparticles. Otherwise one more solution is possible. See {@ch:flavour}.]

::: key
The quarks and leptons of a family are not a random collection. Each needs the others for the theory to make sense.
:::

::: math Why triangles are dangerous
Under a phase turn $\psi_L\to\e^{\i\alpha}\psi_L$ the action does not change, but the *measure* of the path integral over $\psi_L$ does (Kazuo Fujikawa's argument). The current then obeys, for a field of charge $q$ in a U(1) background,

$$\partial_\mu j^\mu_L = -\frac{q^2}{32\pi^2}\,\epsilon^{\mu\nu\rho\sigma}F_{\mu\nu}F_{\rho\sigma},$$

up to sign conventions, and the opposite for $\psi_R$. The coefficient comes from one loop and has no corrections, since it counts something whole: the number of left-handed minus right-handed solutions in a given background. For a theory with generators $T^a$, all gauge anomalies vanish if $\operatorname{tr}\,T^a\{T^b,T^c\}=0$, summed over left-handed fields. For SU(3) × SU(2) × U(1), together with gravity, that is the four sums in the listing. The others vanish by themselves.

For *global* symmetries an anomaly is harmless, and useful. It makes the neutral pion decay into two photons, at a rate proportional to the square of the number of colours. Measured: three.
:::

## How good is it?

The Standard Model has 19 numbers that must be measured: three couplings, two for the Higgs field, nine masses, four for the mixing of quarks ({@ch:flavour}), and one that seems to be zero ({@ch:open}). Neutrino masses add seven or nine. After that, there is no freedom left. It has been compared with thousands of measurements, from atoms to the LHC, over a factor of a million million in energy. The electron's magnetism agrees to twelve digits.

And we know that it is not the whole story. It has no gravity ({@ch:gravity}), no dark matter, and no reason for its own numbers. The next chapters are about how we test it, and where it ends.

::: cards
Q: What is a gauge anomaly, and why must it cancel?
A: A gauge symmetry of the action that the quantum theory cannot keep. Charge would not be conserved and the theory would contradict itself.
Q: What cancels the anomalies of the leptons?
A: Those of the quarks, with exactly three colours.
Q: Roughly how many numbers must be measured to fix the Standard Model?
A: 19, plus seven or more for neutrino masses and mixing.
:::

::: problems
P: Check $Q=T_3+Y$ for the left-handed down quark, the right-handed electron, and the lower component of the Higgs field.
S: Down: $-\tfrac12+\tfrac16=-\tfrac13$. Electron: $0-1=-1$. Higgs: $-\tfrac12+\tfrac12=0$. The lower component is neutral, so it can be non-zero in the vacuum without charging space.
P: Show that $\bar L_L\,\phi\,e_R$ has no net hypercharge, but that $\bar L_L\,e_R$ alone has.
S: A bar flips the sign: $+\tfrac12+\tfrac12-1=0$, allowed. Without $\phi$: $\tfrac12-1=-\tfrac12$, forbidden. Also $\bar L_L$ and $\phi$ both have two weak partners and combine to a single. This is why masses need the Higgs field.
P: Compute the muon's lifetime from $G_F=1.1664\times10^{-5}$ GeV⁻² and its mass, using the formula in the box.
S: $G_F^2=1.3605\times10^{-10}$, $m^5=1.3169\times10^{-5}$, $192\pi^3=5953$. $\Gamma=3.010\times10^{-19}$ GeV, $\tau=6.582\times10^{-25}/3.010\times10^{-19}=2.187\times10^{-6}$ s. In practice the logic runs the other way: the muon's lifetime is how $G_F$ is measured.
P: Suppose there were four colours. Would the anomalies cancel with the same quark charges? What charges would work?
S: The sum "weak, weak, hypercharge" is $N\,Y_Q+Y_L=4\cdot\tfrac16-\tfrac12\ne0$. It needs $Y_Q=\tfrac1{2N}=\tfrac18$, so quark charges $\tfrac12+\tfrac18=\tfrac58$ and $-\tfrac38$. The charge of quarks is tied to the number of colours.
:::
