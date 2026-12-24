---
id: forces
n: 6
part: Fields
title: Forces are exchanges
lede: Two particles disturb the same field and feel each other through it. Diagrams keep track of the exchange, and the mass of what is exchanged sets the reach.
---

The last chapter turned particles into ripples of a field, and left them with nothing to do. Free ripples pass through each other as if the other were not there. But real particles push and pull. Electrons repel one another, and the protons in a nucleus hold together although their charges drive them apart. How can one particle push another that it never touches?

The answer is that **each particle changes the field around itself, and the other one feels the change**. The energy stored in the field then depends on how far apart the two are, and that is all a force needs. This chapter works the idea out first with springs, where you can do every sum on paper. Then it finds what decides how far a force reaches. And then it brings in the quantum rules, which turn a force into something that can be drawn, counted and compared with an experiment.

## Two dents in one mattress

Set two heavy balls on a soft mattress, not too far apart. Each makes a dent, and they roll towards each other. The balls do not touch. What each one feels is the slope of the mattress under it, and part of that slope was made by the other ball.

This picture has the right parts: two **sources** (the balls), a **field** (the height of the mattress), and an effect of one source on the other that passes through the field. But it does not explain anything yet, because the balls roll downhill only since the Earth pulls them. We need to see where the pull comes from without any help from outside. For that we go back to a field that we know completely, the row of springs from {@ch:fields}.

Each mass in the row is joined to its two neighbours by springs, and a weaker spring ties it to the ground line. Now push one mass down with a steady force, and wait until everything is still. The pushed mass sinks, and it drags its neighbours down with it. They drag theirs, but each a little less, because the ties pull everything back towards the ground line.

How deep is the dent? Let a spring between neighbours pull with a force of 1 for each unit that it is stretched, and a tie with a force of ½. Push with a force of 12. Then the depths are

$$\dots\ 1,\ 2,\ 4,\ \mathbf{8},\ 4,\ 2,\ 1\ \dots$$

You can check this at any place. The pushed mass is at 8. Its tie pulls it up with $\tfrac12\times8=4$, and each neighbour, 4 units higher, pulls it up with 4. Together that is 12, the same as the push. The next mass is at 4. One neighbour pulls it down by $8-4=4$. The other pulls it up by $4-2=2$, and so does the tie, with $\tfrac12\times4=2$. Again it balances.

{{fig dents wide | Left: one mass of the row is pushed down with a force of 12. The dent halves with every step away from it. Right: two such pushes, three steps apart. Each source sits deeper than it would alone, 9 instead of 8, because it lies in the edge of the other's dent.}}

**With every step, the dent shrinks by the same factor.** Here the factor is ½. A weaker tie gives a factor closer to 1, and a wider dent. With no tie at all, nothing would pull the row back, and the push would be felt all the way along. Remember that the tie was the *mass* of the field. We have just seen, in a small case, the main result of this chapter: a field with mass can only make a short dent.

## Why closer is cheaper

Now push down a second mass, also with a force of 12. In this field two dents simply add, because the forces are all in proportion to the depths. What does that do to the energy?

Count for one source first. A push of 12 that sinks by 8 units gives away $12\times8=96$ units of energy, as a falling weight does. Half of this is now stored in the stretched springs.^[For a steady push on springs it is always half. The springs resist little at first and with the full 12 only at the end, so on average with 6. That takes $6\times8=48$ units.] So the energy of the whole system, source and springs, has gone down by 48. Two sources far apart lower it by 96.

If they are close, there is a bonus. The second source stands where the first has already made a dent, so it sinks further, and gives away 12 more units for each unit of extra depth. At a distance of $d$ steps that extra depth is 8 halved $d$ times.

| Distance between the sources | Extra depth | Total energy |
|---|---|---|
| very far | 0 | −96 |
| 4 steps | ½ | −102 |
| 3 steps | 1 | −108 |
| 2 steps | 2 | −120 |
| 1 step | 4 | −144 |

Read the table from top to bottom. The closer the sources, the lower the energy. Going from 3 steps to 2 sets 12 units free, and nature offers energy like that as a pull: a ball rolls downhill because the energy is lower there, and in {@ch:action} the force was the slope of the potential energy. So the two sources attract, with a force of about 12 units per step at that distance. Neither has touched the other, and nothing outside pulls on them. **A force is the slope of an energy that is stored in a field between two sources.**

What if one source pushes down and the other pulls *up*? Then each sits in the other's dent the wrong way round. The extra terms change sign, the energy is higher when they are close, and they repel. So with this field, like sources attract and opposite ones repel.

That should bother you, because electric charges do the reverse. The reason is that the electric field is not built from one number at each point. It belongs to a set of four numbers, which mix like time and space do when you change your point of view. The part that makes the force between resting charges is the time-like one, and it enters the action with the opposite sign, just as time and space have opposite signs in {@eq:interval}. All the energies in the table change sign with it. Like charges repel, and opposite ones attract. {@ch:gauge} shows where these four numbers come from. The argument about the energy of a shared field is the same in both cases.

::: cards
Q: Two sources sit in the same field. What makes the force between them?
A: The energy of the field depends on their distance. The force is the slope of that energy.
Q: In the row of springs, how does the dent change from step to step, away from the source?
A: It shrinks by the same factor at each step. The stronger the tie (the mass), the faster it shrinks.
Q: Like sources of a one-number field attract. Why do like electric charges repel?
A: The part of the electromagnetic field that makes the force between resting charges enters the action with the opposite sign.
:::

## From a row to space

A row has only two directions. Around a source in space, the influence has to spread over a sphere, and that weakens it further. Paint is a good comparison: the same litre of it covers a small ball thickly and a large one thinly. A sphere of twice the radius has four times the area. So without a tie the *slope* of the field falls to a quarter at twice the distance, and the field itself, whose slope that is, falls to a half. This is the $1/r$ of gravity and electricity.

With a tie, the dent has to do both: thin out over the sphere, and shrink by a fixed factor for each step. The field around a point source is the product of the two:

$$\phi(r) = \frac{g}{4\pi}\,\frac{\e^{-mr}}{r}.$$ {#eq:yukawa}

Here $g$ is the strength of the source, $r$ the distance from it, and $4\pi$ comes from the area of a sphere. The factor $\e^{-mr}$ is the steady shrinking. Each time $r$ grows by $1/m$, it falls to 37% of what it was. After two such lengths 14% is left, and after five less than 1%. So $1/m$ is the distance at which the force fades out. It is called the **reach**, or range.

The energy of two sources follows as in the table: it is the strength of one times the field that the other makes there, $V(r) = -g_1g_2\,\e^{-mr}/4\pi r$. The minus sign says that they attract.

::: math The field and its energy
Take {@eq:kg} in three directions, with a source $J$ and nothing moving. The derivatives in time vanish, and

$$\nabla^2\phi - m^2\phi = -J .$$

$\nabla^2$ is the "pull towards the neighbours", added up over three directions. For a field that depends only on the distance $r$, $\nabla^2\phi = \tfrac1r\,\partial_r^2(r\phi)$. So away from the source the product $u=r\phi$ obeys $u''=m^2u$, just as in the row. The solution that fades out is $u\propto\e^{-mr}$. Close to the source the tie does not matter, and all of the slope must pass through a small sphere: $-4\pi r^2\,\partial_r\phi\to g$. This fixes the constant, and gives {@eq:yukawa}.

The energy is

$$E = \int\left[\tfrac12(\nabla\phi)^2+\tfrac12m^2\phi^2 - J\phi\right]\dd^3x .$$

Integrate the first term by parts and use the equation: the first two terms together make $\tfrac12\int J\phi$, so $E=-\tfrac12\int J\phi$. This is the "half" of the main text. For two point sources, leave out what each has by itself. Two equal cross terms remain, and

$$V = -g_1\,\phi_2(r) = -\frac{g_1g_2}{4\pi}\,\frac{\e^{-mr}}{r}.$$
:::

The next program does not know this formula. It places a small round source on a grid of points, solves the equation for the field, and prints its strength at five distances. The last column is {@eq:yukawa} with $g=1$, for comparison. The mass is that of the *pion*, a particle that we are about to meet.

{{code yukawa.py | The field around a source}}

The two columns agree to within two percent. The small difference is largest close in, because the program's source is a blob and not a point. The last two lines give the reach for two different masses, and those need a closer look.

## The mass sets the reach

To get a reach in metres we have to translate, since a mass is given in MeV and $1/m$ is a length only in our units. The exchange rate between energy and length is $\hbar c = 197$ MeV fm, which {@ch:scale} used for wavelengths.

::: key
The reach of a force is $\hbar c/(mc^2)$, where $m$ is the mass of the particle of its field, the **carrier**. A massless carrier gives a force with endless reach.
:::

Try it on three forces.

| Force | Carrier | Its mass | Reach |
|---|---|---|---|
| electricity | photon | 0 | no limit |
| between protons and neutrons | pion | 140 MeV | $197/140=1.4$ fm |
| weak | W boson | 80,400 MeV | $197/80{,}400=0.0025$ fm |

{{fig yukawa wide | The strength of a field against distance, for a massless carrier and two heavy ones, all with the same source. Close in, the curves run together. Beyond its reach, each heavy one drops steeply. (Each step on the upright axis is a factor of ten.)}}

The middle row settles something that {@ch:scale} left open. The 79 protons in a gold nucleus repel one another, so a stronger force must hold them. But Rutherford's alpha particles came to within 30 fm and felt nothing except electricity. A reach of 1.4 fm explains both. Two neighbours in a nucleus are about 2 fm apart, and there $\e^{-r/1.4}$ is still 24%. At 30 fm it is less than a billionth.

Hideki Yukawa went through this argument in the other direction. In 1935 it was known that the nuclear force reaches about 2 fm. If every force has a field, Yukawa reasoned, and the mass of its particle sets the reach, then this reach demands a particle of $197/2\approx100$ MeV, about 200 times as heavy as the electron. Nobody had seen one. The paper explains why: in ordinary nuclear reactions there is not enough energy to make it.

Two years later a particle of about that mass turned up among the rays from the sky. It seemed a triumph, but the particle flew through matter almost without noticing the nuclei. A carrier of the nuclear force could not do that. It was the *muon*, which has nothing to do with this force. The real one was found in 1947 by a group in Bristol, who looked for tracks in photographic plates left on high mountains. It is the **pion**. It has 140 MeV and it decays into a muon, which is why muons rain down on us.^[Several things are simplified here. The pion is itself made of a quark and an antiquark, and the force between protons is what leaks out of the strong force inside them. It also depends on how the protons' spins point, and at short distance it turns into a repulsion. {@ch:colour} explains the leak. It also explains why the *gluons*, which have no mass, do not give a force of endless reach: they pull on each other.]

In the next figure you can choose the mass yourself. Set the distance to 1.5 fm, slightly more than the reach of the pion, and raise the mass until less than 5% of the massless strength is left. Then predict where that happens for a distance of 3 fm, and check.

{{widget force | Choose the mass of the carrier. Left: the field around two sources. Right: the energy of the pair against distance. | force-p | The field around two sources, for a light and a heavy carrier. With a light carrier the two dents merge, and the sources feel each other. With a heavy carrier each sits in its own hole, and hardly feels the other.}}

It takes close to 400 MeV at 1.5 fm, and half of that at 3 fm. Only the product of mass and distance counts.

::: cards
Q: What sets the reach of a force?
A: The mass of its carrier: reach = ħ/(mc). Massless carriers give unlimited reach, with a 1/r potential.
Q: Where does the 1/r in the field of a massless carrier come from?
A: From geometry. The influence spreads over spheres whose area grows as r², so the slope of the field falls as 1/r² and the field as 1/r.
Q: How did Yukawa predict a new particle from the size of the nuclear force's reach?
A: A reach of about 2 fm needs a carrier of about ħc/(2 fm) ≈ 100 MeV. The pion, found in 1947, has 140 MeV.
:::

## Shaking the field

So far the sources sat still. But electrons fly about, and then the field has to follow. We need to know how a field answers when it is *shaken*. The answer turns out to be the most useful formula in this chapter.

Think of a child on a swing. Left alone, it goes back and forth with a rate of its own. Now push it in a steady rhythm, again and again, whether it suits the swing or not. If you push very slowly, the swing just leans with your hand. If your rhythm is close to the swing's own, small pushes build up to a great swing. If you push much faster than that, the swing hardly has time to move, and it moves against your hand. For a swing with the rate $\omega_0$, pushed at the rate $\omega$, the size of the answer is proportional to

$$\frac{1}{\omega_0^2-\omega^2}.$$ {#eq:swing}

This is Newton's law in one line. Left alone, a swing at the place $x$ is accelerated by $-\omega_0^2x$, and your push adds $F$ (for each kilogram). If the swing follows the push, going back and forth at the rate $\omega$, then its acceleration is $-\omega^2x$. So $-\omega^2x=-\omega_0^2x+F$, which gives $x=F/(\omega_0^2-\omega^2)$. Try some numbers:

| Rate of pushing, as a share of the swing's own | Answer, compared with a steady push |
|---|---|
| 0 | 1 |
| 0.5 | 1.33 |
| 0.9 | 5.3 |
| 0.99 | 50 |
| 1.1 | −4.8 (against your hand) |
| 2 | −0.33 |

{@ch:fields} showed that a field *is* a collection of swings, one for each wave number $k$, and that the swing $k$ has the rate $\omega_0^2 = k^2+m^2$. Put that into {@eq:swing}. A source that shakes the field at the rate $\omega$ and with the wave number $k$ gets the answer $1/(k^2+m^2-\omega^2)$. In the language of particles, $\omega$ is an energy $E$ and $k$ is a momentum $p$, so this is

$$\begin{gathered}\frac{1}{p^2+m^2-E^2} = \frac{-1}{q^2-m^2}\\[3pt] q^2 = E^2-p^2 .\end{gathered}$$ {#eq:propagator}

This is called the **propagator**. In words: the field answers strongly when the energy and momentum that you feed into it are close to those of a real particle, for which $E^2-p^2=m^2$, and weakly when they are not. The number $q^2$ measures what you feed in, and all observers agree on it. A source at rest is the case $E=0$. Then the answer is $1/(p^2+m^2)$, and if you add up the waves of all momenta with these sizes, you get back the dent of {@eq:yukawa}.

What does the field look like when it is shaken? In the figure, a source in the middle shakes a field whose particle has a mass of 140 MeV, like the pion. Begin with an energy of zero, and raise it slowly. Before you do, decide: at which energy will waves start to run away from the source?

{{widget shake | A source in the middle shakes the field. Raise the energy of the shaking past the mass of the field's particle. The height of the wave is not to scale. | shake-p | A field with a mass of 140 MeV, shaken in the middle (dashed) with three energies. Each line is a snapshot at a different moment. At rest and at 100 MeV the field only moves near the source. At 200 MeV, waves run off to both sides.}}

Below 140 MeV the dent moves up and down, but it stays with the source. It reaches further as you get closer to the mass, and still nothing leaves. Above 140 MeV, waves run off and do not come back. Those are real particles, on their way to a detector. To make a particle, you have to shake its field at least as hard as its mass demands. This is $E=mc^2$ once more, seen from the field.

And below that? The field between two sources is really there. It carries energy and momentum from one to the other. But it does not have the $E$ and $p$ of a particle, and it cannot leave. Physicists call it a **virtual particle**. The name is unfortunate, because it suggests a small ball that is somehow not quite real. A disturbance of the field that is tied to its source describes it better.

::: cards
Q: When does a field give a strong answer to a source that shakes it?
A: When the energy and momentum fed in are close to those of a real particle: q² = E² − p² near m².
Q: You shake a field at a point. What is the least energy that sends off particles?
A: The mass of the field's particle (mc²). Below that, the disturbance stays near the source.
Q: What is a virtual particle?
A: A disturbance of a field between two sources, with q² ≠ m². It never appears in a detector.
:::

## Pictures that calculate

Now for the quantum rules. {@ch:quantum} said: find every way in which something can happen, and add the arrows. Let two electrons fly towards each other and fly apart again in new directions. In how many ways can that happen?

For anything to happen at all, the electron field and the photon field must be linked. The last chapter called such a link an *interaction*: a term in the Lagrangian in which several fields are multiplied together. The one for electricity contains the electron field twice and the photon field once. In terms of steps on ladders, it takes one electron out of its wave, puts one into another wave, and shakes the photon field by one step.

So the simplest story is this. One electron changes its direction and disturbs the photon field. The other electron takes up the disturbance and changes its direction too. But the photon field could also have been disturbed twice, or the disturbance might have turned into other particles on its way. Each story has an arrow. Richard Feynman gave each one a drawing.

{{fig feyn wide | Feynman diagrams, with time running to the right. Straight lines are matter, the wavy line is a photon. Left: two electrons exchange a photon. Middle: an electron and a positron meet, vanish into a photon, and a muon pair appears. Right: the one building block both are made of, tilted two ways.}}

Look at the right of {@fig:feyn} first. A corner, where one wavy line meets two straight ones, is the interaction. It is the only building block there is for electricity. Turn it one way, and an electron gives off a photon. Turn it another way, and an electron and a **positron**, its twin of opposite charge, vanish into one. In the middle drawing the photon field is disturbed by a pair that vanishes, and the disturbance ends in a new pair. It may be a pair of muons, if there is enough energy for their mass.

Three wrong ideas are easy to pick up from such drawings.

**"It shows the paths of the particles."** It does not. The lines have no places, and the angles mean nothing. The drawing says what is joined to what. And no single drawing is "what really happened": the arrows of all of them are added, as for the two slits.

**"Forces work like throwing a ball."** Two people on ice who throw a heavy ball to and fro do drift apart. But then two opposite charges could never attract, and they do, with the same drawing. What decides is the product of the charges at the two corners. For two electrons it is $(-e)\times(-e)$, for an electron and a positron it is $(-e)\times(+e)$, and the arrow is reversed.

**"The photon borrows energy for a moment."** Nothing is borrowed. At every corner, energy and momentum are the same before and after. What is unusual about the line in the middle is only that its $E$ and $p$ do not fit together as they would for a free photon.

## What a drawing is worth

A drawing stands for an arrow, and strict rules say which one:

| In the drawing | Factor in the arrow |
|---|---|
| a corner where lines meet (**vertex**) | the strength of the interaction, for electricity $e$, with $\alpha = e^2/4\pi = 1/137$ |
| a line between two corners | the propagator, $\dfrac{1}{q^2-m^2}$ |
| momentum and energy at each corner | conserved |
| momentum not fixed by the ends | add up over all values |

You have met the first two: how strongly a source shakes the field, and how strongly the field answers. The number $e$ here is a pure number, about 0.30.

Use the rules on the left drawing. It has two corners and one line, so the arrow is $e\times e\times1/q^2$, since the photon has no mass. Let an electron of high energy bounce off something heavy, so that it keeps its energy and only turns. Then the photon line carries no energy, $E=0$, and a momentum of, say, 10 MeV. That gives $q^2 = 0-10^2 = -100$ MeV². A free photon always has $q^2=0$, so this is not one. The arrow is proportional to $-1/100$. Had the line been a W, with its mass of 80,400 MeV, it would have been $1/(-100-80{,}400^2)$, which is 65 million times smaller. We come back to that.

### Rutherford's law from one drawing

Does this have anything to do with real experiments? Take the oldest one in this booklet. In {@ch:scale}, alpha particles bounced off gold nuclei. That is the left drawing, with an alpha for one electron and a nucleus for the other.

The arrow goes as $1/q^2$. The chance is its square, $1/q^4$. The nucleus is heavy, so the alpha keeps its speed and only its direction changes. If it turns by the angle $\theta$, then the change in its momentum is $2p\sin\tfrac\theta2$. (Draw the momentum before and after as two arrows of the same length $p$. The change is the third side of the triangle.) So the number of alphas that arrive at an angle $\theta$ should go as

$$\frac{1}{q^4}\ \propto\ \frac{1}{\sin^4(\theta/2)}.$$

Compare 60 degrees with 120. The sines of half the angles are 0.500 and 0.866. Their ratio is 1.73, and its fourth power is 9. So nine times as many alphas should turn by 60 degrees as by 120.

In 1913 Hans Geiger and Ernest Marsden published the counts. They had watched for flashes on a small screen, at one angle after another. At 60 degrees they give 477, and at 120 degrees 51.9. The ratio is 9.2.

{{fig gm wide | Counts of alpha particles scattered by gold foil, from the table that Geiger and Marsden published in 1913 (points), and the law 1/sin⁴(θ/2) from a single exchanged photon (line). Only the overall height of the line was adjusted. Each step on the upright axis is a factor of ten.}}

Over their whole range the counts change by a factor of 4,000, and the points stay close to the line. At the smallest angles they lie up to a quarter above it. The authors put such deviations down to errors of the experiment.

Rutherford had found this law in 1911 with Newton's mechanics and the electric force, long before anyone spoke of photons as exchanged. The drawing gives the same answer in two lines. The two are bound to agree, because the electric force *is* what one exchanged photon does.^[There is a gap in this argument. The charge of the nucleus is 79, so further photons are not a small correction here. For a $1/r$ force between slow particles they turn the arrow without changing its length, so the chance stays the same. For other forces one could not stop after a single exchange.]

::: math Where the rules come from
Take a scalar field coupled to a source, $\mathcal L = \tfrac12\partial_\mu\phi\,\partial^\mu\phi-\tfrac12m^2\phi^2+J\phi$. Its equation is $(\partial^2+m^2)\phi=J$. A wave $\e^{-\i q\cdot x}$ turns $\partial^2$ into $-q^2$, so

$$\phi(q) = \frac{-1}{q^2-m^2}\,J(q),$$

$$S[J] = -\frac12\int\frac{\dd^4q}{(2\pi)^4}\,J(q)^*\,\frac{1}{q^2-m^2}\,J(q).$$

The path integral over $\phi$ is a Gaussian, and gives exactly $\e^{\i S[J]}$. When $J$ is itself made of a matter field, for example $J=g\,\bar\psi\psi$, expand the exponential in powers of $g$. The $n$-th term has $n$ corners joined in all possible ways by the factor $\i/(q^2-m^2+\i\epsilon)$. Those are the diagrams. The tiny $\i\epsilon$ says which way round the pole to go, and makes causes come before effects.

For two static sources $q^0=0$, so the exchange gives $1/(\mathbf q^2+m^2)$, and its Fourier transform is {@eq:yukawa}. **The force law and the diagram are one formula in two languages.**
:::

::: cards
Q: In a Feynman diagram, what factors do a corner and an internal line stand for?
A: A corner: the coupling strength. An internal line: 1/(q² − m²), the propagator.
Q: Why can one kind of drawing describe both attraction and repulsion?
A: The sign comes from the product of the charges at the two corners.
Q: Alphas scatter off a heavy nucleus by exchanging a photon. Why does the count fall as 1/sin⁴(θ/2)?
A: The arrow goes as 1/q², with q = 2p sin(θ/2), and the chance is the square of the arrow.
:::

## More photons

We have used one drawing. The rule says to add *all* of them, and there is no end to the drawings with two photons, three, and more. Why is that not hopeless?

Count corners. A second photon needs two more of them, and each brings a factor $e$. Together with the sums over the momenta that are not fixed, the price of a further photon is about $e^2/4\pi=\alpha$, or 1/137. So the simplest drawing gives the answer to about a percent, the next ones bring it to about one part in ten thousand, and so on. You draw as many as your experiment is precise. This way of calculating is called **perturbation theory**.

{{fig orders wide | The same event to higher order. Each photon added multiplies the arrow by about 1/137, so later rows matter less. There are more and more drawings per row, and the last row still improves the answer.}}

It works only because 1/137 is small. If a corner had a strength close to 1, a drawing with ten photons would count as much as one with a single photon, and the method would fail. For quarks bound in a proton this is the case, and {@ch:colour} has to find another way.

Some drawings in {@fig:orders} contain a closed loop. There the last line of the table applies: the momentum going round the loop is not fixed, and you have to add up all its values. That causes trouble, and {@ch:loops} is about it.

::: cards
Q: Why does perturbation theory work so well for electricity?
A: Each further photon costs a factor of about α = 1/137.
Q: When does it fail?
A: When the coupling is close to 1, as for quarks bound in a proton. Then complicated drawings count as much as simple ones.
:::

## From arrows to counts

We compared two angles, where everything but the angle cancels. In general an experiment asks: how *often* does this happen? The answer depends on two things, how many particles you send in, and how likely each one is to react. We want to separate the two, so that laboratories with different beams can compare results.

You have already seen how, in {@ch:scale}. To be thrown back by a gold nucleus, an alpha has to be aimed within 14.8 fm of its centre. So for this reaction each nucleus acts like a disc with an area of $\pi\times14.8^2 = 690$ fm², and you can count how many alphas hit the discs. This area is called the **cross-section** $\sigma$. It belongs to the *reaction*, not to the size of the nucleus, which is far smaller here. Another reaction of the same two particles has another cross-section. If the beam brings $\mathcal L$ particles per area per second, then

$$\begin{gathered}\text{events per second} = \mathcal L\,\sigma\\[3pt] \sigma\propto|\text{sum of arrows}|^2.\end{gathered}$$ {#eq:rate}

The first line is what the experiment measures, and the second is what the theory predicts. This is where the two meet.

Areas in particle physics are small, and they have a unit with a joke in it. A **barn** is 100 fm², or $10^{-28}$ m². For a particle that small, a target of that size is as easy to hit as a barn. Our gold nucleus offers 6.9 barns.

## Why the weak force is weak

Now to the W, and its arrow that was 65 million times too small. Take a neutron that decays, or an antineutrino from a nuclear reactor that hits a proton. The energies are a few MeV, and the mass in the propagator is 80,400 MeV. So $q^2$ makes no difference at all, and $1/(q^2-m_W^2)$ is just the constant $-1/m_W^2$. In space, this is a force with a reach of 0.0025 fm, a few thousandths of the size of a proton. Seen from any distance, the two corners and the line between them look like a single point where four particles meet.

That is how Enrico Fermi described it in the 1930s, with one constant for the strength of the point. Nobody knew of a W then. Today we can say what the constant is made of:

$$\begin{gathered}\frac{G_F}{\sqrt2} = \frac{g^2}{8m_W^2}\\[3pt] G_F = 1.16\times10^{-5}\ \text{GeV}^{-2}.\end{gathered}$$ {#eq:fermi}

Here $g=0.65$ is the strength of a corner of the weak force, and the 8 and the root are conventions. (For one of them, count $g/\sqrt2$ for each corner of a W.) Compare $g$ with the $e=0.30$ of electricity. The weak force has the *stronger* corners. It is weak only because its carrier is so heavy.

If that is right, it has to show. Raise $q$ until it is as large as the mass, and the W's handicap should disappear.

| Momentum $Q$ in the line | Arrow of the photon, compared with that of the W |
|---|---|
| 10 MeV | 28 million times as long |
| 1 GeV | 2,800 times |
| 10 GeV | 28 times |
| 100 GeV | 0.7 times |

{{fig meet wide | The arrows of a photon and of a W, against the momentum Q that they carry. (Q² stands for −q².) Below the mass of the W its arrow stays at one small value, while that of the photon grows as 1/Q² towards low Q. Beyond the mass the two run side by side.}}

This has been measured. The HERA machine in Hamburg shot electrons and positrons at protons. Sometimes the electron came out again, mostly after exchanging a photon. Sometimes it turned into a neutrino, which only a W can do. At $Q=10$ GeV the first happened about a thousand times as often. At $Q=100$ GeV the two were about equally frequent. (Our table gives $28^2\approx800$ for the first ratio and about a half for the second. It leaves out the Z and the details of the proton.) At high energy the weak force is no weaker than electricity, and {@ch:higgs} shows that the two belong together.

At low energy the difference is enormous. Estimate the cross-section of a proton for an antineutrino with an energy of 3 MeV. It is an area, and the only things that it can be made from are $G_F^2$ and the energy. So it must be about $G_F^2E^2$, and with $\hbar c$ to turn it into metres this is $5\times10^{-47}$ m². A cubic centimetre of water holds $6.7\times10^{22}$ protons that are the nuclei of hydrogen. Those discs are so tiny that an antineutrino would cross some 30 light years of water before it hit one. This is a rough estimate that leaves out factors of a few, but it tells you why nearly all neutrinos that reach the Earth pass straight through it.

::: cards
Q: What is a cross-section?
A: The effective target area of a particle for a given reaction. Rate = beam intensity × cross-section.
Q: Why is the weak force weak at low energy?
A: Its carriers are heavy (80 and 91 GeV), so the propagator is only 1/m² and the reach only about 0.002 fm. Its coupling is larger than that of electricity.
Q: What happens to the weak force at energies near 100 GeV?
A: q² is as large as the mass squared of the W, the handicap is gone, and it is about as strong as electricity.
:::

## Particles as bumps

There is one more thing to read off {@eq:propagator}. We looked at $q^2$ far below $m^2$ and far beyond it. What happens when they are equal?

Then you push the swing at its own rate, and the answer becomes huge. In the middle drawing of {@fig:feyn} the electron and the positron vanish into *one* line, which takes up all their energy $E$. Tune the energy of the two beams slowly, and count the events. When $E$ passes the mass of a particle that the pair can turn into, the count shoots up and falls again. **A new particle shows up as a bump in a graph**, and the place of the bump is its mass. Physicists call it a **resonance**, the same word as for the swing.

By the formula the answer would be infinite at $E=m$. A real swing does not go that far, because it also loses energy. Here the loss is that the particle *decays*. And a wave that dies out does not have one exact frequency. Think of a note on a flute. If you hear it for a second, you can tell it from its neighbour. If you hear a click of a hundredth of a second, you cannot, because there were too few vibrations to count. In the same way a particle that lives for a short time $\tau$ has an energy that is spread over a range $\Gamma$, called its **width**:

$$\begin{gathered}\Gamma = \frac{\hbar}{\tau}\\[3pt] \sigma(E)\ \propto\ \frac{1}{(E-m)^2+\Gamma^2/4}.\end{gathered}$$ {#eq:breit}

The second line is the shape of the bump. At $E=m$ it is at its highest. Go to one side by half a width, $E = m\pm\Gamma/2$, and the bottom of the fraction doubles, so the count drops to one half. So you can measure $\Gamma$ with a ruler: it is the full width of the bump at half its height.

{{widget ring | Left: a wave that dies out as its particle decays. Right: the bump that it makes in a graph of counts against energy. Halve the lifetime, and see what happens to the bump. | ring-p | Left: a wave that lasts long and one that dies soon. Right: the bump that each makes. The wave that dies four times as fast has a bump four times as wide.}}

::: math The shape of the bump
A particle at rest has a wave that turns at the rate $m$. Let the chance that it is still there fall as $\e^{-\Gamma t}$, with $\Gamma=1/\tau$. The chance is the square of the arrow, so the arrow shrinks half as fast, as $\e^{-\Gamma t/2}$. How much of the energy $E$ does this wave contain?

$$\int_0^\infty \e^{\i Et}\,\e^{-\i mt-\Gamma t/2}\,\dd t = \frac{\i}{E-m+\i\Gamma/2}.$$

The square of its length is $1/[(E-m)^2+\Gamma^2/4]$. This agrees with the propagator: a decaying particle has $m-\i\Gamma/2$ in place of $m$, and near the peak $q^2-m^2 = E^2-m^2 \approx 2m(E-m)$.
:::

{{fig resonance wide | Three resonance curves with the measured widths of the Z boson, the rho meson and the J/psi. A wide bump is a short life. The J/psi is so narrow that at this scale it is a needle.}}

The Z boson has $\Gamma = 2.50$ GeV. Divide $\hbar$ by it, and you find that it lives $2.6\times10^{-25}$ s. Light does not even cross a proton in that time. No clock could measure it, and no detector could see the Z itself. But a graph 2.5 GeV wide is easy to measure. The J/ψ in the same figure is a particle made of a charm quark and its antiquark. Its width is 0.09 MeV, so it lives nearly 30,000 times as long as the Z, and that is still only $7\times10^{-21}$ s.

::: cards
Q: Why does the rate of a reaction shoot up at a certain energy?
A: The energy matches the mass of a particle that can be made, so the propagator is largest there. The bump is called a resonance.
Q: How is the lifetime of a very short-lived particle measured?
A: From the width of its peak: τ = ħ/Γ.
:::

## What the straight lines hide

We have looked closely at the wavy lines, and taken the straight ones for granted. They hold two puzzles.

The first is the positron. In the middle drawing of {@fig:feyn} its arrowheads point *backwards* in time. This was not a slip. It is the same line as the electron's, tilted, and we said that tilting a corner is allowed. If so, then as soon as there are electrons, there have to be positrons. Why should a world with matter need its opposite?

The second is the electron field itself. We treated every field as one number at each point, and its ladder can be climbed as high as you like. For photons that is right: a laser puts huge numbers of them into the same wave. If electrons did the same, all the electrons of an atom would sit in its lowest state, and there would be no chemistry. So the electron field must be a different kind of thing. Both puzzles have one answer. It begins with a strange fact about turning round, and {@ch:dirac} tells it.

::: problems
P: In the row of springs, let the ties be weaker, with a force of 1/6 for each unit instead of ½. Show that the dent now shrinks to ⅔ with every step. After how many steps is it less than a tenth of its greatest depth? Compare with the ties of ½.
S: Take three neighbours with depths $1$, $\tfrac23$ and $\tfrac49$. The middle one is pulled down by $1-\tfrac23=\tfrac13$. It is pulled up by its other neighbour with $\tfrac23-\tfrac49=\tfrac29$ and by its tie with $\tfrac16\times\tfrac23=\tfrac19$, together $\tfrac13$. So it balances, and by the same sum so does every other place. $(\tfrac23)^5=0.13$ and $(\tfrac23)^6=0.088$, so it takes 6 steps. With ties of ½ the dent halves, and $(\tfrac12)^4=0.06$: 4 steps.
P: Use the law $1/\sin^4(\theta/2)$ to predict how many times as many alphas should turn by 45 degrees as by 135. Geiger and Marsden give 1435 and 43.0. How well does it fit?
S: $\sin22.5°=0.383$ and $\sin67.5°=0.924$. The ratio is 2.414, and its fourth power is 34.0. The counts give $1435/43.0=33.4$, which is 2% lower.
P: A new force is found that acts only within 0.1 mm. What is the mass of its carrier?
S: $m = \hbar c/r = 197\ \text{MeV fm}/10^{11}\ \text{fm} = 2\times10^{-9}$ MeV, or 0.002 eV. Tabletop experiments with tiny pendulums look for such forces as deviations from Newton's law of gravity.
P: The rho meson has a width of 147 MeV. How long does it live, and how far does light go in that time?
S: $c\tau = \hbar c/\Gamma = 197.3/147.4 = 1.34$ fm, so $\tau = 4.5\times10^{-24}$ s. It falls apart about as soon as it has formed.
P: Which of these can happen by a single photon exchange or annihilation: (a) $e^-e^-\to e^-e^-$, (b) $e^-e^+\to\gamma$ alone, (c) $e^-\mu^-\to e^-\mu^-$, (d) $\nu\nu\to\nu\nu$?
S: Yes for (a) and (c). Not (b): in the frame where the pair has no total momentum, a photon at rest would be needed, and there is none, since $q^2=4m^2$ or more cannot be zero. Not (d): neutrinos have no charge, so there is no corner. They can exchange a Z.
P: Low-energy cross-sections of neutrinos grow in proportion to the energy, $\sigma\sim G_F^2\,s$, where $s$ is the invariant mass squared of the collision. Show that this cannot go on for ever, and estimate where it breaks.
S: $G_F$ has units of 1/energy², so the arrow grows as $G_Fs$, a pure number. A probability cannot pass 1, so trouble starts near $s\sim1/G_F$, or $\sqrt s\sim 300$ GeV. Before that, at 80 GeV, the propagator $1/(q^2-m_W^2)$ stops being constant and tames the growth. A theory that predicts its own failure is telling you where to look for something new.
:::
