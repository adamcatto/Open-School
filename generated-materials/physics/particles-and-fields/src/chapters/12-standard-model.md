---
id: sm
n: 12
part: Gauge theory
title: The Standard Model
lede: Three gauge freedoms, one Higgs field, and three copies of five kinds of matter. That is the whole list. The law follows from it, and quarks and leptons turn out to need each other.
---

We have built three forces, and each came from a freedom to choose. One phase gave electricity. Three colours gave the strong force. Two weak partners gave a force whose carriers the Higgs field makes heavy. But we built them one at a time, each with only the matter that it needed. A real quark feels all of them at once. And the last chapter ended with a suspicion. The numbers called hypercharge, sixths and thirds among them, fit together so well that the Higgs field can give mass to everything. **Did somebody choose these numbers to fit, or could they not have been otherwise?**

To find out, we put all the pieces on one page. Together they are called the **Standard Model**. You need to give it only a list: which freedoms there are, and how each kind of matter answers to them. The law then follows, and it fills four lines. But the list itself is hardly free. The weak force treats left and right differently, and because of that, charge could appear out of nothing, which would ruin the theory. It does not happen, because quarks and leptons cancel each other exactly. Hardly any other set of numbers would do.

We begin with the weak force, because the list depends on a claim that you have had to take on trust since {@ch:dirac}: that it acts only on left-handed matter. How does anybody know?

## The force that changes things

The strong force and electricity hold things together. They push and pull, and a quark that feels them is still the same kind of quark afterwards. The weak force can *change* one kind of matter into another. When a down quark gives off a W, it becomes an up quark. When an electron absorbs a W⁺, it becomes a neutrino. No other force can do this.

{{fig weakdecay wide | Three processes, and in each a W turns one kind of matter into another at both of its ends. Left: a neutron becomes a proton, an electron and an antineutrino. This is one kind of radioactivity. Middle: a muon decays. Right: the first step of sunlight, in which one of two protons becomes a neutron, and the two stay together as heavy hydrogen.}}

Follow the electric charge through the left drawing. The down quark has $-\tfrac13$ and becomes an up quark with $+\tfrac23$. Its charge has gone up by 1, so the W must have taken $-1$ away. At its other end, the W⁻ becomes an electron and an antineutrino, with $-1$ and $0$. In every corner of a W, **the two kinds of matter differ by exactly one unit of charge**. So the W sorts matter into pairs: up with down, neutrino with electron. We shall need these pairs for the list.

### How long does it take?

{@ch:forces} explained why the weak force is weak at low energy. The W is so heavy that its line shrinks to a point, with the small strength $G_F=1.17\times10^{-5}$ GeV⁻² from {@eq:fermi}. That is enough to work out how long a muon lives, up to one number.

A rate is the square of an amplitude, so the muon's rate of decay contains $G_F^2$. In the units of this booklet, $G_F^2$ has the unit energy⁻⁴. A rate is one over a time, and that is an energy. To repair the units we need energy⁵, and the only energy around is the mass of the muon. (The electron's is 200 times smaller, and hardly matters.) So

$$\text{rate} = \text{a number}\times G_F^2\,m^5 .$$ {#eq:fifth}

The fifth power is steep. Twice the mass means a life 32 times shorter. We can test it, because the muon has a heavier copy, the tau, which can decay in the same way.

- A muon lives 2.197 millionths of a second, and it has 105.66 MeV.
- A tau has 1,777 MeV, which is 16.82 times as much. The fifth power of 16.82 is 1.35 million. So a tau that decayed like a muon would live $1.63\times10^{-12}$ s.
- But the tau has more ways to go. A muon's W can only become an electron with an antineutrino, since everything else is too heavy. A tau's W can also become a muon with an antineutrino, or a down quark with an anti-up quark. The quarks come in three colours, and each counts as a way of its own. That makes $1+1+3=5$ ways, and so a life five times shorter: $3.3\times10^{-13}$ s.

The measured life of the tau is $2.90\times10^{-13}$ s. The rule has bridged a factor of more than seven million and misses by an eighth. The rest has a known reason. Gluons make the quark ways a little more frequent, so the electron's way is taken in 17.85% of the decays and not in 20%. With this measured share, the rule gives $2.91\times10^{-13}$ s, which is right to half a percent. Without colour there would be three ways and not five, and the electron would have a third of the decays.

The Sun shows the same weakness on a large scale. It burns by turning protons into helium, and the first step is the right-hand drawing of {@fig:weakdecay}. Divide the Sun's power by its volume, and you get about a quarter of a watt for each cubic metre. A torch bulb gives off more. There are two reasons for such a slow fire. Protons repel each other and rarely touch. And when two of them do touch, one has to turn into a neutron in that very moment, which is a job for a W. So the Sun has burned for more than four thousand million years, and it is not finished.

::: math From the corner of a W to the life of a muon
Take the term $\i\bar\psi\gamma^\mu D_\mu\psi$ of matter, as in {@eq:qed}, and pick out the part with a W. With $W^\pm=(W^1\mp\i W^2)/\sqrt2$ it reads

$$\mathcal L_W=\frac{g}{\sqrt2}\,W^+_\mu\left(\bar u_L\gamma^\mu d_L+\bar\nu_L\gamma^\mu e_L\right)+\text{conjugate}.$$

At energies far below $m_W$ the propagator is $-1/m_W^2$, and the exchange of a W becomes a contact term, $-\tfrac{4G_F}{\sqrt2}(\bar u_L\gamma^\mu d_L)(\bar e_L\gamma_\mu\nu_L)$, with $G_F$ as in {@eq:fermi}. For the muon the rate can be worked out in closed form:

$$\Gamma_\mu=\frac{G_F^2m_\mu^5}{192\pi^3} .$$

With $m_\mu=0.10566$ GeV this is $3.01\times10^{-19}$ GeV, a lifetime of 2.19 µs. The measured one is 2.197 µs.
:::


::: cards
Q: What can the weak force do that no other force can?
A: Change one kind of quark or lepton into another, by giving off or absorbing a W.
Q: How do the charges of two kinds of matter that a W joins differ?
A: By exactly one unit, the charge of the W. Up and down: +2/3 and −1/3. Neutrino and electron: 0 and −1.
Q: How does the lifetime of a particle that decays weakly depend on its mass?
A: Roughly as 1/m⁵, for energies far below the W mass.
Q: Why does a tau have five ways to decay where a muon has one?
A: Its W can become an electron or a muon with an antineutrino, or a quark pair in any of three colours.
:::

## Nature in a mirror

Film a game of billiards and show the film mirrored. Nobody can tell from the balls alone. The mirrored balls obey the same laws. You might recognise a mirrored street by its writing, or a mirrored person by the side of the heart, but those are accidents of history. The question for physics is deeper: **is there any process whose mirror image cannot happen at all?**

For gravity, electricity and the strong force, none was ever found. Everyone took it for granted that there is none. In 1956 Tsung-Dao Lee and Chen Ning Yang noticed that nobody had checked it for the weak force. Before the year was over, Chien-Shiung Wu and a team at the National Bureau of Standards in Washington had done so.

What do you need for such a test? Something that turns. Stand beside a wall mirror and look at a clock in it: the hands go round the other way. But "up" is still up. So a mirror reverses a spin that points up, and leaves a flight upwards as it is. A process that ties a flight to a spin will show a difference.

Wu's team used cobalt-60, whose nuclei spin and give off electrons in weak decays. Normally the nuclei point in all directions, because warmth keeps jostling them. So the team cooled the cobalt to 0.003 degrees above absolute zero, in a magnetic field, and most of the spins lined up. Then they counted the electrons that came out on one side. They reversed the field, so that the spins pointed the other way, and counted again.

If nature did not care about mirrors, the two counts would have been equal. They were not. Most electrons came out *against* the spin.

{{fig parity wide | Wu's experiment, simulated for very fast electrons, for which the effect is largest. Left: cobalt nuclei that all spin the same way give off electrons mostly against their spin axis. Right: in a mirror the spin turns round, but the electrons fly as before. So the mirror image shows electrons that mostly come out *along* the spin. Nature never does that.}}

So nature can tell left from right. If you had to explain the word "left" to someone in a distant galaxy, over the radio and without pointing at anything, you could tell them to repeat this experiment.^[They must use the same kind of matter as we do. In anticobalt the positrons would come out mostly along the spin, or very nearly so. {@ch:flavour} has more on this.]

### What it says about the electron

Why against the spin? When cobalt-60 decays, its spin drops from 5 units to 4. The missing unit has to go to the two particles that fly off. The electron and the antineutrino have half a unit each, so both must spin the same way as the nucleus did. Let that be up. An electron that flies down with its spin up spins *against its flight*. In the words of {@ch:dirac}, it is left-handed.

That fits the claim that the W makes electrons only through the left-handed field. If it used both fields equally, as many electrons would go up as down. If it used mostly one, there would be some preference. The preference that was found is as large as it can be. **The W acts on the left-handed field, and on nothing else.**

::: cards
Q: What does a wall mirror do to a spin that points up, and to a flight upwards?
A: It reverses the spin and leaves the flight as it is.
Q: What did Wu's experiment show?
A: The weak force is not mirror-symmetric: cobalt nuclei emit electrons mostly against their spin.
Q: How did Wu's team make sure that a difference in the counts came from the spin?
A: They cooled the nuclei so that a magnetic field lined them up, then reversed the field and counted again.
:::

## The decay that should be common

If the claim is right, it should predict something new. Here is the best case.

A pion with charge $-1$ holds a down quark and an anti-up quark. They can meet and vanish into a W⁻, which then becomes either a muon or an electron, each with its antineutrino. Which would you expect more often?

The electron, surely. It is lighter, so more energy is left for flying apart, and more ways to do so. The box below puts a number on this: 3.5 times as many. But in fact only one pion in 8,100 goes to an electron. Nearly all the others give a muon.

The reason is spin. A pion has none, so the two spins that come out must cancel. The two particles fly off back to back. If the spins are opposite and the flights are opposite, then both particles have the *same* hand.

{{fig pionhand wide | A pion at rest decays. Thin arrows show the flight, thick arrows the spin. The antineutrino from a W always spins along its flight. The spins must cancel, so the electron has to spin along its flight too. That is the hand which the W does not make, except through the electron's mass.}}

The antineutrino is the twin of a left-handed neutrino, and a twin has the opposite hand, so it is right-handed. Then the electron has to be right-handed as well. But the W makes electrons only through the *left-handed* field. For an electron without mass, that would be the end of it: the decay could not happen.

Mass rescues it, a little. {@ch:dirac} found that an electron which spins along its flight is not purely right-handed field. A share $\tfrac12(1-v)$ is left-handed. The electron from a pion is very fast and the muon is slow, so their shares are very different:

| | Speed | Share of left-handed field | Room to fly apart |
|---|---|---|---|
| electron | 0.99997 | 0.0000134 | 3.49 |
| muon | 0.271 | 0.364 | 1 |

The ratio of the shares is $0.0000134/0.364=3.68\times10^{-5}$. Times the 3.49 in favour of the electron, that is $1.28\times10^{-4}$. The measured ratio is $1.233\times10^{-4}$, with an uncertainty of 2 in the last digit. The 4% between them come from photons that are given off or run in loops. With those included, theory gives $1.235\times10^{-4}$.

What if the W took only *right*-handed matter? All hands would be swapped, and the pion would give the same ratio. So the pion alone cannot tell which hand it is. What it tests is that the W joins fields of one definite hand and that mass is what mixes the hands. Wu's cobalt says which hand it is.

::: math The room to fly apart
Let the pion have mass $M$ and the charged lepton mass $m$. The antineutrino's mass is negligible. Energy and momentum conservation give

$$p=\frac{M^2-m^2}{2M},\qquad E=\frac{M^2+m^2}{2M},\qquad v=\frac pE .$$

The rate is the squared amplitude times the number of states per energy. The first contains the share $\tfrac12(1-v)$. The second is $p^2\,\dd p/\dd(E+p)=p^2/(1+v)$. For the electron $p=69.8$ MeV and $p^2/(1+v)=2435$ MeV², for the muon $p=29.8$ MeV and 698 MeV². The ratio is 3.49. Put together,

$$\frac{\Gamma(\pi\to e\nu)}{\Gamma(\pi\to\mu\nu)} = \frac{m_e^2}{m_\mu^2}\left(\frac{M^2-m_e^2}{M^2-m_\mu^2}\right)^2 = 1.28\times10^{-4}.$$
:::

::: cards
Q: A pion can decay to an electron or to a muon. Which is common, and why?
A: The muon. Spin forces the charged lepton to have the hand that the W does not make, and only its mass allows that. The electron has far too little.
Q: Why must both particles from a decaying pion have the same hand?
A: The pion has no spin, so their spins are opposite. Their flights are opposite too.
:::

## The parts list

Now we can write the list. At each point of space and time, you may make three choices, independently of each other:

- the three axes of **colour**, with 8 gluons as carriers,
- the two axes of **weak partners**, "upper" and "lower", with 3 carriers,
- one **phase**, with 1 carrier.

In symbols, SU(3) × SU(2) × U(1), with $8+3+1=12$ carriers. For each kind of matter, we have to say how it answers to each choice.

**Colour** is easy. Quarks have three versions, and leptons have one. **Weak partners** we have just worked out. The left-handed fields come in pairs, and the right-handed ones are single. So the left-handed up quark and the right-handed up quark, which we used to call one particle, are two different entries. Only the Higgs field joins them.

The answer to the **phase** is a number that says how far a field's arrow turns when you turn the dial. For electricity, that number was the charge. Here it is called the **hypercharge** $Y$. {@ch:higgs} found that the photon is the mixture of carriers that leaves the vacuum alone, and that the electric charge is the sum of weak charge and hypercharge:

$$Q = T_3+Y ,$$ {#eq:charge}

where $T_3$ stands for the weak charge. It is $+\tfrac12$ for the upper partner of a pair, $-\tfrac12$ for the lower one, and 0 for a single field. We know the electric charges, so we can work backwards and find $Y=Q-T_3$.

Take the left-handed quarks. For the up quark, $\tfrac23-\tfrac12=\tfrac16$. For the down quark, $-\tfrac13+\tfrac12=\tfrac16$. The two agree, and they have to. The axes of the pair can be turned, so that "up" for you is a mixture of up and down for me, and a mixture can have only one hypercharge. For the leptons, $0-\tfrac12=-\tfrac12$ and $-1+\tfrac12=-\tfrac12$. They agree too. It works because partners differ by exactly one unit of charge.

For a single field, $T_3=0$, and the hypercharge is the electric charge. And for the Higgs field, the lower component must have no electric charge, since it fills all of space. So $Y=0+\tfrac12=\tfrac12$. That completes the list:

| Name | Colours | Weak partners | $Y$ | Contains |
|---|---|---|---|---|
| $Q_L$ | 3 | 2 | $+\tfrac16$ | left-handed up and down quarks |
| $u_R$ | 3 | 1 | $+\tfrac23$ | right-handed up |
| $d_R$ | 3 | 1 | $-\tfrac13$ | right-handed down |
| $L_L$ | 1 | 2 | $-\tfrac12$ | left-handed neutrino and electron |
| $e_R$ | 1 | 1 | $-1$ | right-handed electron |
| $\phi$ | 1 | 2 | $+\tfrac12$ | the Higgs field |

{{fig smtable wide | One family of matter, sorted by its charges. Height: weak charge. Across: hypercharge. Left-handed particles come in pairs that the W swaps, and right-handed ones are single. The slanted lines join points of equal electric charge, Q = T₃ + Y. Find the up quark twice on one line, and the electron twice on another.}}

Is something missing? There is no right-handed neutrino. It would have no colour and no weak partner, and its hypercharge would be 0. So it would feel none of the three forces, and nobody could have noticed it. Whether it exists is an open question, and {@ch:flavour} returns to it.

These five kinds of matter make one **family**. The muon with its neutrino and the strange and charm quarks fill the same five rows, and the tau, bottom and top fill them once more. The three families differ only in how strongly they feel the Higgs field.

::: cards
Q: What are the gauge freedoms of the Standard Model and their carriers?
A: SU(3) colour with 8 gluons, SU(2) weak with 3 carriers, U(1) hypercharge with 1. After the Higgs field acts: W⁺, W⁻, Z and the photon.
Q: How is electric charge built from weak charge and hypercharge?
A: Q = T₃ + Y.
Q: How do left- and right-handed matter differ in the Standard Model?
A: Left-handed particles come in weak pairs; right-handed ones do not feel the W at all.
Q: Why must two weak partners have the same hypercharge?
A: The weak axes are a free choice, so what one person calls "upper" is a mixture for another. A mixture can have only one hypercharge.
Q: Why would a right-handed neutrino be so hard to notice?
A: It has no colour, no weak partner and no hypercharge, so it feels none of the three forces.
:::

## Four lines

What law do these fields obey? We follow the same recipe as for electricity in {@ch:gauge}. Write down every term that passes three tests:

1. It respects the three freedoms. Nobody's choice of axes or phases may matter.
2. It is the same for all observers.
3. It does not fade away at low energy. By the counting of {@ch:loops}, that leaves terms with units up to energy⁴.

This is everything that passes:

$$\begin{aligned}\mathcal L =\ &-\tfrac14F_{\mu\nu}F^{\mu\nu}\\ &+\i\,\bar\psi\gamma^\mu D_\mu\psi\\ &+|D_\mu\phi|^2-V(\phi)\\ &-\left(\bar\psi_L\,y\,\phi\,\psi_R+\text{conjugate}\right)\end{aligned}$$ {#eq:sm}

You have met each line before.

1. **The carriers.** One such term for each of the three freedoms. For colour and for the weak force, it includes the corners where carriers meet carriers ({@ch:colour}).
2. **Matter, and how it feels the carriers.** The sum runs over all rows of the table. The $D_\mu$ of a field contains the carriers that its row names, and no others. For $Q_L$ that is all twelve. For $e_R$ it is only the carrier of hypercharge.
3. **The Higgs field.** Its $D_\mu$ gives W and Z their masses, and its energy $V$ is the hat of {@eq:hat}.
4. **The Higgs field and matter.** This gives matter its masses, as in {@eq:yukawamass}, and lets the families mix ({@ch:flavour}).

The fourth line looks as if someone had arranged it. It passes the first test only because the hypercharges fit, so let us check. A bar over a field flips the sign of its charges, since it puts in what the field takes out.

| Term | Weak partners | Sum of $Y$ | Allowed? |
|---|---|---|---|
| $\bar L_L\,e_R$, a plain mass for the electron | one is left over | $+\tfrac12-1=-\tfrac12$ | no |
| $\bar L_L\,\phi\,e_R$ | cancel | $+\tfrac12+\tfrac12-1=0$ | yes |
| $\bar Q_L\,\phi\,d_R$ | cancel | $-\tfrac16+\tfrac12-\tfrac13=0$ | yes |
| $\bar Q_L\,\phi\,u_R$ | cancel | $-\tfrac16+\tfrac12+\tfrac23=1$ | no |
| $\bar Q_L\,\tilde\phi\,u_R$, with the conjugate Higgs field | cancel | $-\tfrac16-\tfrac12+\tfrac23=0$ | yes |

The first row is the problem that {@ch:dirac} left us with: a plain mass is forbidden. One Higgs field repairs it for the electron and the down quark, and the same field with its charges flipped does it for the up quark.

So the whole law follows from the list. Nothing was left out for convenience, except one term that seems to be zero, which we discuss in {@ch:open}. What you still have to measure is the numbers in front of the terms.

### What is not forbidden, happens

The list also decides what can never happen. In quantum physics, every way that is open has an amplitude, however small. So **if a reaction is never seen, look for the rule that forbids it.**

The rules are sums that have to be the same before and after. Electric charge is one. The number of baryons, such as protons and neutrons, is another, with $-1$ for an antiproton. The number of leptons is the third. The next figure does the sums.

{{widget reaction | Is it allowed? Build a reaction, and the bookkeeping tells you which rules it breaks and which force could do it. | reaction-p | Bookkeeping for six reactions. A tick means that the total is the same before and after. If all rows balance and energy allows, the reaction happens somewhere. If any row fails, it has never been seen.}}

It starts with the decay of a neutron. Press "Undo" to take away the antineutrino, and see which rule breaks. (In history it was missing energy that first gave the neutrino away, as {@ch:scale} told.) Then press "Empty" and build $p\to n+e^++\nu_e$. All sums balance, and still it cannot happen, because a neutron is heavier than a proton. In the Sun it does happen, since the new neutron is bound to a second proton, and that releases enough energy to pay for it.

Where do these rules come from? Charge is conserved because of a gauge freedom. But nobody put in a rule for baryons. In {@eq:sm} each term with a quark field also has an antiquark field, simply because no other combination passes the three tests. There is a term that would let a proton decay, with three quark fields and one lepton field. All its charges cancel. But four fields of matter have the units of energy⁶, so it fails the third test. A proton could still decay by it, if something at very high energy makes such a term, and then very slowly. {@ch:open} tells of the search.

The last row in the figure, which counts each family of leptons for itself, is only nearly true. Neutrinos break it on long journeys, as we shall see in {@ch:flavour}.

::: cards
Q: Which three tests must a term pass to be in the Lagrangian of the Standard Model?
A: It respects the gauge freedoms, it is the same for all observers, and its units are at most energy⁴.
Q: Why is a plain mass term for the electron forbidden, and a term with the Higgs field allowed?
A: Left- and right-handed electrons differ in hypercharge by ½ and in weak partners. The Higgs field makes up for both.
Q: A reaction is never seen, although there is enough energy. What do you conclude?
A: Some rule forbids it. What is not forbidden happens, if rarely.
Q: Why is the number of baryons conserved in the Standard Model?
A: Nobody put it in. No term that would change it passes all the tests, because it would have units of energy⁶.
:::

## A leak in the books

{@ch:gauge} ended its box on Maxwell's equations with a warning: charge must be conserved, or the equations contradict themselves. In our four lines every corner conserves every charge. So we seem to be safe.

We are not. **Charge can appear although no corner breaks a rule.** This is called an **anomaly**, and to see it, we need only the simplest matter there is.

Take particles without mass that can move along a line. They fly at the speed of light, so there are just two kinds: those that fly to the right and those that fly to the left. Dirac's equation gives each kind one straight line of energies. For those flying right, $E=p$. For those flying left, $E=-p$. Let the line be a large ring, so that waves have to fit ({@ch:quantum}). Then the allowed momenta are evenly spaced, like the rungs of a ladder.

As in {@ch:dirac}, the empty world is the state in which all levels below zero are full. (We found there that you do not have to believe in a sea of electrons. It is still the easiest way to count.)

Now switch on an electric field that pushes to the right, for just long enough to raise each momentum by three steps. What happens?

- **Flying right.** More momentum is more energy, so every particle climbs three steps. The top three come out above zero. There are three new particles, and their charge is $+3$.
- **Flying left.** For them, more momentum to the right means *less* energy, so everyone sinks by three steps. Three levels just below zero are now empty. These are three holes, which are antiparticles, and their charge is $-3$.

{{widget sea | Particles without mass on a ring. Filled dots are occupied levels. Push with an electric field, and count what appears above zero and what is missing below. Then give a charge only to those that fly right. | sea-p | Levels of particles without mass, after a field has pushed every charge up by three steps of momentum. Top: both kinds are charged. Three particles and three holes appear, and the total charge stays zero. Bottom: only those that fly right are charged. A charge of 3 has appeared from nowhere.}}

Together that is zero. The field has made three pairs, and the books balance. Now choose "Only those flying right" and push again. The right-hand kind climbs as before. The other does not feel the field and stays where it is. **A charge of $+3$ has appeared, and nothing makes up for it.**

No rule was broken along the way. Each particle only went up its own ladder. So where did the three come from? From the bottom, you might say, where three levels should now be empty. But the ladder has no bottom. It is like a hotel with infinitely many rooms, where everybody can move up by three.

Could we not give it a bottom, with a highest momentum, as we did for loops in {@ch:loops}? Here that does not help. A momentum is how fast the arrows turn from place to place, and by the freedom of {@ch:gauge} everyone may choose their zeros so that all momenta shift. A bottom would have to know which momentum is really zero. So either the charge is not conserved, or the freedom is lost.

### Why cubes

In one dimension, count again for particles with charge $q$. They climb by $3q$ steps, and each new one carries $q$. The leak is proportional to $q^2$. The world has three dimensions, but a magnetic field turns it back into the simple case. Charges circle round the direction of the field, so they can only move freely along it. In the lowest energy they form lanes, and in every lane the spins point one way. So right-handed particles fly along the lane one way, and left-handed ones the other way. An electric field along the lanes does the rest. Now three things count:

- the push of the electric field, proportional to $q$,
- the number of lanes that fit side by side, proportional to $q$ and to the magnetic field,
- the charge that each new particle carries, which is $q$.

**The leak is proportional to $q^3$, with opposite signs for left and right.** For electricity this is harmless. The left- and right-handed electron have the same charge, so their leaks cancel. But for hypercharge the two hands differ. There is no reason in sight why the sum should be zero. Let us work it out for one family, with a plus for left-handed fields and a minus for right-handed ones.

| Kind | How many | $Y$ | Adds |
|---|---|---|---|
| $Q_L$ | $3\times2=6$ | $+\tfrac16$ | $+6\times\tfrac1{216}=+\tfrac1{36}$ |
| $u_R$ | 3 | $+\tfrac23$ | $-3\times\tfrac8{27}=-\tfrac{32}{36}$ |
| $d_R$ | 3 | $-\tfrac13$ | $+3\times\tfrac1{27}=+\tfrac4{36}$ |
| $L_L$ | 2 | $-\tfrac12$ | $-2\times\tfrac18=-\tfrac9{36}$ |
| $e_R$ | 1 | $-1$ | $+1=+\tfrac{36}{36}$ |

The quarks add up to $-\tfrac{27}{36}$, and the leptons to $+\tfrac{27}{36}$. **The sum is exactly zero.** The odd fractions in the list, with colours counted three times, cancel to the last digit.

That is one sum. The push and the lanes can also come from other fields, and each case gives a sum of its own.

- **From the weak force.** It acts only on left-handed pairs, all with the same strength. So the leak of hypercharge is the sum of $Y$ over the pairs: $3\times\tfrac16-\tfrac12=0$.
- **From the strong force.** Only coloured fields count: $2\times\tfrac16-\tfrac23+\tfrac13=0$.
- **From gravity.** It pulls on everything alike, so all fields count: $1-2+1-1+1=0$.

The next program does the four sums. Then it asks how special the list is. It tries every set of four hypercharges from $-2$ to $2$ in steps of $\tfrac16$, with the electron's $-1$ held fixed.

{{code anomalies.py | The sums that must be zero}}

The first four lines are the sums that we have just done. The fifth shows the leptons alone: $\tfrac34$, a theory that leaks. Then come 390,625 sets of hypercharges, and two of them pass. The second is the list of nature. The first is the same list with $u$ and $d$ swapped, which is only another choice of names.

{{widget sums | The four sums for one family. Gold: leptons. Blue: quarks. The mark shows the total, which must be at zero. Change the number of colours, and then try to repair the sums. | anomaly | What each kind of matter adds to the sum of the cubes of hypercharge, over all its colours and partners. Left: with three colours, quarks and leptons cancel exactly. Right: with four colours and the same hypercharges, they do not.}}

Set the number of colours to 4. Two of the four sums move away from zero. Can you repair them with other hypercharges? Start with $Q_L$, which alone decides the weak sum. (It takes $\tfrac18$. Then $u_R$ has to be $\tfrac58$ and $d_R$ has to be $-\tfrac38$.) So a world with four colours is possible, but its quarks would have other charges.

::: key
The quarks and leptons of a family are not a random collection. The leak of one is stopped by the other, and without that the theory would contradict itself.
:::

### Is the leak real?

You may wonder whether this is only a quarrel about counting. It has been measured, in a case where it does no harm.

If quarks had no mass, you could turn the phases of left-handed and right-handed quarks in opposite directions, and the strong force would not change. No carrier is tied to this freedom, so a leak in its books ruins nothing. The neutral pion belongs to this freedom, and without a leak it would hardly ever decay into two photons. With the leak, you can calculate the rate, and it contains the square of the number of colours. For the charges that quarks have, three colours give 7.8 eV for the width, which is the rate written as an energy. With one colour, it would be nine times less. The measured width is $7.82\pm0.11$ eV.

::: math Why triangles are dangerous
In terms of drawings, the leak comes from a loop of matter with three carriers at its corners: one for each factor of $q$. Under a phase turn $\psi_L\to\e^{\i\alpha}\psi_L$ the action does not change, but the *measure* of the path integral over $\psi_L$ does (Kazuo Fujikawa's argument). The current then obeys, for a field of charge $q$ in a U(1) background,

$$\partial_\mu j^\mu_L = -\frac{q^2}{32\pi^2}\,\epsilon^{\mu\nu\rho\sigma}F_{\mu\nu}F_{\rho\sigma},$$

up to sign conventions, and the opposite for $\psi_R$. The right side is proportional to $\mathbf E\cdot\mathbf B$, as in the lanes of the text. This is the current of particles, and the current of charge has one more $q$. The coefficient comes from one loop and has no corrections, since it counts something whole: how many levels cross zero.

For a theory with generators $T^a$, all gauge anomalies vanish if $\operatorname{tr}\,T^a\{T^b,T^c\}=0$, summed over left-handed fields minus right-handed ones. For SU(3) × SU(2) × U(1), together with gravity, that is the four sums in the listing. The others vanish by themselves.

For the pion, the same loop gives the width

$$\Gamma(\pi^0\to\gamma\gamma)=\left(\frac{N_c}{3}\right)^2\frac{\alpha^2m_\pi^3}{64\pi^3f_\pi^2},$$

for quark charges of $\tfrac23$ and $-\tfrac13$. With $f_\pi=92.2$ MeV and $N_c=3$ it is 7.76 eV.
:::

::: cards
Q: What is a gauge anomaly, and why must it cancel?
A: A gauge symmetry of the action that the quantum theory cannot keep. Charge would not be conserved and the theory would contradict itself.
Q: Particles without mass fly right and left on a ring, all with charge 1. A field pushes every momentum up by three steps. What appears?
A: Three particles that fly right and three holes among those that fly left. The total charge is zero.
Q: Why is the leak of charge proportional to the cube of the charge?
A: One factor for the push of the electric field, one for the number of lanes in the magnetic field, one for the charge that each new particle carries.
Q: Why is there no such leak in electricity alone?
A: Left- and right-handed particles have the same electric charge and leak with opposite signs.
Q: What cancels the anomalies of the leptons?
A: Those of the quarks, with the charges they have and three colours.
:::

## What the cancellation explains

### Why atoms have no charge

A hydrogen atom is a proton and an electron. Experiments on the neutrality of matter find that their charges are equal and opposite to one part in $10^{21}$. If you know only about electricity, that is a mystery. A proton is three quarks bound by the strong force, and the electron knows nothing of quarks. Why should their charges match at all?

The sums give an answer. Forget the list, and call the hypercharge of the left-handed quarks $y$, whatever it may be. The weak sum says that the lepton pair has $-3y$. The strong sum and gravity then give $-6y$ for the right-handed electron. The sum of the cubes leaves $4y$ and $-2y$ for the two right-handed quarks. (The box shows the steps.) For the right-handed fields the hypercharge is the electric charge. So

- the proton, two ups and one down, has $4y+4y-2y=+6y$,
- the electron has $-6y$.

**Whatever $y$ is, hydrogen has no charge.** The books of quantum theory balance only if atoms are neutral.^[Strictly, this follows if there is no right-handed neutrino, or if neutrinos are their own antiparticles. Otherwise one more solution is possible. See {@ch:flavour}.]

Even $y$ is not free. The two hands of the up quark must have the same electric charge, or the Higgs field could not join them. The left-handed one has $\tfrac12+y$ and the right-handed one $4y$. They are equal only if $y=\tfrac16$.

::: math Solving the four sums
Call the unknown hypercharges $q,u,d,l,e$. The sums are

$$\begin{aligned}\text{weak:}\quad&3q+l=0\\ \text{strong:}\quad&2q-u-d=0\\ \text{gravity:}\quad&6q-3u-3d+2l-e=0\\ \text{cubes:}\quad&6q^3-3u^3-3d^3+2l^3-e^3=0.\end{aligned}$$

The first gives $l=-3q$. With the second, the third becomes $e=2l=-6q$. Write $u=q+x$ and $d=q-x$, which solves the second. Then $u^3+d^3=2q^3+6qx^2$, and the cubes become

$$-18\,q\,x^2-54q^3+216q^3=0 .$$

So $x^2=9q^2$, or $q=0$. The first gives $u=4q$, $d=-2q$, or the two swapped. The other solution, $q=0$, has no charge for the electron.
:::

### Why the top quark was expected

In 1975 a third charged lepton was found, the tau, and in 1977 a fifth quark, the bottom. The sums have to vanish for each family by itself, or for all of them together. With a tau, its neutrino and a bottom quark but nothing more, they do not. So physicists expected a sixth quark with charge $+\tfrac23$, a partner for the bottom. They did not know its mass. It took until 1995 to find the top quark, because it is as heavy as 184 protons.

Could there be a fourth family? The sums would allow it, as they balance family by family. Experiments speak against it. The Z boson decays into every kind of neutrino that is light enough, and each kind makes its life shorter. From the measured width of the Z, the number of kinds is $2.996\pm0.007$. So there are three, unless a fourth neutrino is very heavy. **Nobody knows why there are three.**

::: cards
Q: Why do proton and electron have exactly opposite charges, in the Standard Model?
A: The anomaly sums fix the ratios of the charges. For any hypercharge y of the quark pair, the proton gets 6y and the electron −6y.
Q: Why did physicists expect a top quark after the bottom quark was found?
A: The bottom needed a weak partner, and without it the anomalies of the third family would not cancel.
Q: How do we know that there are three kinds of light neutrino?
A: Each kind is a way for the Z to decay and adds to its width. The measured width fits 2.996 ± 0.007 kinds.
:::

## How good is it?

The list and the four lines leave some numbers open, which only experiment can give:

| What | How many numbers |
|---|---|
| strengths of the three forces | 3 |
| the Higgs field: its value in the vacuum and its mass | 2 |
| masses of six quarks and three charged leptons | 9 |
| mixing of the quarks ({@ch:flavour}) | 4 |
| the term that seems to be zero ({@ch:open}) | 1 |
| **together** | **19** |

Neutrino masses and their mixing add seven or nine more. That may look like a lot. But once they are measured, nothing can be adjusted any more, and every further measurement is a test. Here are some:

| | Predicted | Measured |
|---|---|---|
| mass of the W | $80.357\pm0.006$ GeV | $80.363\pm0.008$ GeV |
| mass of the Higgs boson, from loops alone | $111^{+19}_{-17}$ GeV | $125.1\pm0.1$ GeV |
| pion to electron, against muon | $1.2352\times10^{-4}$ | $(1.2327\pm0.0023)\times10^{-4}$ |
| kinds of light neutrino | 3 | $2.996\pm0.007$ |

In the first two rows, "predicted" means calculated from all the *other* measurements. The mass of the Higgs boson is a good example of what loops can do. The Higgs boson changes the mass of the W a little when it goes round in a loop. So you can tell roughly how heavy it is without ever making one. The electron's magnetism in {@ch:loops} is a still sharper test. And all of this comes from one theory, which works for the light of atoms, at a few electronvolts, and for collisions at the LHC with a million million times more energy.

Not every measurement agrees. In 2022 the CDF experiment near Chicago published a mass of the W that is about 0.07 GeV larger than the others, far outside its stated error. The value in the table leaves it out. As of December 2026, nobody has found out why it differs.

We also know that the Standard Model is not the whole story. It has no gravity ({@ch:gravity}). It has nothing that could be the dark matter, and no reason for its 19 numbers ({@ch:open}).

But there is something to settle first. This chapter has spoken of W and Z bosons as if someone had looked at them. A W lives for $3\times10^{-25}$ s. In that time light gets a twentieth of the way across a proton. No instrument has ever recorded a W, a Z or a Higgs boson, and none ever will. How can anyone claim to know the mass of the W to one part in ten thousand? {@ch:evidence} shows how it is done, and lets you do it yourself.

::: cards
Q: Roughly how many numbers must be measured to fix the Standard Model?
A: 19, plus seven or more for neutrino masses and mixing.
Q: How could the mass of the Higgs boson be estimated before it was found?
A: It goes round in loops and shifts other quantities a little, such as the mass of the W.
:::

::: problems
P: Check $Q=T_3+Y$ for the left-handed down quark, the right-handed electron, and the upper component of the Higgs field.
S: Down: $-\tfrac12+\tfrac16=-\tfrac13$. Electron: $0-1=-1$. Higgs: $+\tfrac12+\tfrac12=+1$. If the upper component were not zero in the vacuum, empty space would have electric charge.
P: Could a term $\bar Q_L\,\phi\,e_R$ turn an electron into a quark? Check its hypercharge and its colour.
S: The hypercharges give $-\tfrac16+\tfrac12-1=-\tfrac23$, not zero. And one colour is left over with nothing to cancel it. It is forbidden twice.
P: Compute the muon's lifetime from $G_F=1.1664\times10^{-5}$ GeV⁻² and its mass, using the formula in the box.
S: $G_F^2=1.3605\times10^{-10}$, $m^5=1.3169\times10^{-5}$, $192\pi^3=5953$. $\Gamma=3.010\times10^{-19}$ GeV, $\tau=6.582\times10^{-25}/3.010\times10^{-19}=2.187\times10^{-6}$ s. In practice the logic runs the other way: the muon's lifetime is how $G_F$ is measured.
P: A charged kaon has 493.7 MeV and no spin, and it can decay like the pion. Predict how often it gives an electron compared with a muon. ($m_e=0.511$ MeV, $m_\mu=105.66$ MeV.)
S: Use the formula in the box. $m_e^2/m_\mu^2=2.339\times10^{-5}$. The bracket is $493.7^2/(493.7^2-105.66^2)=1.048$, and its square is 1.098. The ratio is $2.57\times10^{-5}$. It is smaller than for the pion, mostly because the muon is now almost as fast as the electron. So the electron has only 1.05 times as much room, and not 3.49.
P: In one dimension, particles that fly right have the charges 3 and 4, and a single kind that flies left has the charge 5. An electric field is switched on. Does charge leak?
S: The leak is proportional to $q^2$, with opposite signs: $3^2+4^2-5^2=0$. It does not, although the charges themselves do not match. The cancellation in the Standard Model is of this kind, with cubes.
P: Suppose there were four colours. Would the anomalies cancel with the same quark charges? What charges would work?
S: The sum "weak, weak, hypercharge" is $N\,Y_Q+Y_L=4\cdot\tfrac16-\tfrac12\ne0$. It needs $Y_Q=\tfrac1{2N}=\tfrac18$, so quark charges $\tfrac12+\tfrac18=\tfrac58$ and $-\tfrac38$. The charge of quarks is tied to the number of colours.
P: The top quark was missing for 18 years. Work out the sum "weak, weak, hypercharge" and the sum of cubes for a third family without the top: the bottom's two hands, the tau's two hands and the neutrino, with the left-handed bottom as a single field with $Y=-\tfrac13$.
S: The only weak pair is that of the leptons, so the weak sum is $-\tfrac12$. For the cubes, the two hands of the bottom now have the same $Y$ and cancel, and the leptons leave $2\cdot(-\tfrac18)+1=\tfrac34$. Neither is zero. The family needs its sixth quark.
:::
