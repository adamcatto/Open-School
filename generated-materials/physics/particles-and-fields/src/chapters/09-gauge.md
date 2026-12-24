---
id: gauge
n: 9
part: Gauge theory
title: The freedom to choose
lede: Let every point of space set its own zero for the electron's arrow. To compare arrows at different places you then need a new field, and that field is electromagnetism.
---

So far we have taken electricity as we found it. In {@ch:forces} there was a photon field, and there was one kind of corner where it meets an electron. We put both in by hand, because experiments say that they are there. But why should there be such a field at all? Why does it act on charge, and in just that way? And why has the photon no mass, although {@ch:loops} gave us every reason to expect one?

This chapter answers all three questions with one idea. An electron's arrow has a direction, but nobody can say which direction is zero. Suppose that this choice may be made separately at every point of space. Then arrows at two different places can no longer be compared, unless something between them keeps track of the choices. **That something is a field, and it behaves exactly like electricity and magnetism.**

The idea has the forbidding name **gauge theory**, and all the forces of the Standard Model are built on it. It is easier to grasp with money than with electrons, so that is where we start.

## Money that crosses borders

Three countries lie round a lake. One uses crowns, one stars and one shells. At each border there is a booth that changes money at a fixed rate:

- 1 crown buys 2 stars,
- 1 star buys 3 shells,
- 6 shells buy 1 crown.

Go round the lake with 100 crowns. They become 200 stars, then 600 shells, then 100 crowns again. You come home with what you had.

One night the second country cuts two zeros off its banknotes. A new star is worth 100 old ones. Every price in that country changes, and yet nobody there is richer or poorer. The booths at its two borders have to follow: 1 crown now buys 0.02 stars, and 1 star buys 300 shells. Go round again. Your 100 crowns become 2 stars, then 600 shells, then 100 crowns. One rate was divided by 100 and the other multiplied by 100, so the round trip does not notice.

{{fig money wide | A trip round the lake with 100 crowns. Left: you come home with 100. Middle: one country has renamed its money. Two rates have changed, and you still come home with 100. Right: one rate is different, with no renaming to balance it. Now you gain 20 crowns on each trip.}}

Now let the last booth give 1 crown for 5 shells instead of 6. Your 600 shells become 120 crowns. You have gained 20 crowns, and you can go round again. Could a country undo this by renaming its money? No. Whatever it does, it multiplies one of its rates and divides the other, and the gain of the round trip stays 20%. So there are two kinds of statement here:

- **A single rate** says little. "0.02 stars to the crown" depends on what somebody chose to call a star.
- **The gain of a round trip** is a fact. Everyone agrees on it, whatever they call their money. And it can move people: traders will start to walk round the lake.

Keep three things from this story. Each place may choose its own unit. That freedom is only possible because there are rates at the borders which change along with the choice. And what is real is the gain round a loop. In the rest of this chapter the countries become points of space, the unit becomes the zero of the electron's arrow, and the rates become the electromagnetic field. The traders are the electrons.^[The comparison is that of the physicist Juan Maldacena, who has worked it out in detail. See the reading list in {@ch:credits}.]

The comparison has one limit. Money is multiplied by a rate, while an arrow is *turned* by an angle. So where the traders multiply, we shall add angles.

## An arrow with no zero

In {@ch:quantum}, an electron got an arrow at each place, $\psi$, with a length and an angle. The square of the length says how likely you are to find the electron there. What does the angle say?

By itself, nothing. Take two ways to a point on a screen, with arrows of length 1 at the angles 0° and 60°. Their sum has length 1.73, and its square is 3. Now turn both arrows by a further 40°, to 40° and 100°. The sum turns by 40° as well, but its length is still 1.73. The brightness on the screen depends on the 60° between the arrows, and never on where you started to count.

This holds for every experiment. Turn all the electron's arrows, everywhere and at all times, by the same angle $\alpha$:

$$\psi\ \to\ \e^{\i\alpha}\,\psi .$$

(The factor $\e^{\i\alpha}$ is the way to write "turn by the angle $\alpha$", from {@ch:quantum}.) Lengths stay the same, and so do the angles between arrows. Nothing that anyone can measure has changed.

### What that symmetry keeps

A change that makes no difference is a symmetry, and by Noether's theorem ({@ch:action}) each such symmetry comes with something that is conserved. The table in that chapter had a last line that we could not explain then. It said that the symmetry of the phase conserves electric charge. Now we can see why.

Use the same trick as for momentum: make the change only for a while. At some first moment, turn all the electrons' arrows by a small angle $\alpha$. Leave them turned, and turn them back at a later moment.

An arrow's angle is its action divided by $\hbar$ ({@eq:pathintegral}). So turning the arrow of one electron by $\alpha$ costs an action of $\hbar\alpha$, and with $N$ electrons it costs $N\hbar\alpha$. A positron counts as minus one. The field that takes out an electron can also put in a positron ({@ch:dirac}), so a positron's arrow turns the other way. In between, the turned arrows cost nothing, because of the symmetry. Turning back returns the price, as it stands at *that* moment. For the real history, the action is level, so the price and the refund must cancel. Then the number of electrons minus the number of positrons was the same at both moments, and we were free to choose the moments.

Other fields have charges of other sizes. For them, the rule is that the arrow of a field with charge $q$ turns by $q$ times the common angle. In the decay of a neutron, for example, a W with charge $-1$ becomes an electron with charge $-1$ and an antineutrino with charge 0. The turns on the two sides are equal, so the corner does not notice the change. In a corner where the charges did not add up, the turns would be left over, and the symmetry would be gone. **Charge is conserved because the arrow has no zero.**

## Let every place choose

There is something odd about this symmetry. All arrows must be turned *together*. If you turn yours by 40°, then so must everybody else, in the next room and in the next galaxy, or the angles between arrows change. But the zero is only a convention. Why should a convention that you choose here bind anybody there? And {@ch:spacetime} has made us wary of "together". Two far-away places do not even agree on what "now" means.

So let us demand more. **Every point may choose its own zero, at every moment.** Instead of one angle $\alpha$ for the whole universe, there is an angle $\alpha(x)$ that may be different at each point $x$ of space and time:

$$\psi(x)\ \to\ \e^{\i\alpha(x)}\,\psi(x).$$ {#eq:local}

This is called a **local** change, or a **gauge** change. The one before, with the same angle everywhere, is called **global**. Notice that the demand is not something we have measured. It is a guess about how laws ought to be, and we shall have to see whether what follows from it is true.

At first sight, it is false. Look at what a local change does to a calm wave.

{{fig dial wide | The electron's arrow along a line. Top: a calm wave, in which each arrow is turned 19° further than the last. Middle: all arrows turned together. Each is still 19° further than the last. Bottom: each arrow turned by its own amount. The steady wave is gone, unless something records how the zeros differ.}}

In the top row, the arrow turns by the same 19° at each step. By {@eq:waves}, turning per metre is momentum, so this is an electron with one definite, moderate momentum. In the bottom row the arrow jumps back and forth. Read in the same way, it shows an electron with a wild mixture of huge momenta, and a great deal of energy. Yet all we did was to rename the zeros. A choice of convention cannot give an electron energy.

What went wrong? Momentum is a comparison of *neighbouring* arrows. If the neighbours count from different zeros, then the difference of their angles is as meaningless as subtracting a price in stars from a price in crowns. You have to change the money first.

::: cards
Q: Two arrows meet at an angle of 60°. Both are then turned by a further 40°. What happens to the length of their sum?
A: Nothing. The length depends only on the angle between them.
Q: Which conserved quantity belongs to the freedom to turn all arrows by the same angle?
A: Electric charge.
Q: What is the difference between a global and a local (gauge) change of phase?
A: Global: all arrows turn by the same angle. Local: each point and moment has an angle of its own.
Q: Why does a local change of the zeros seem to give an electron momentum?
A: Momentum is how fast the arrow turns from point to point. If neighbours count from different zeros, the difference of their angles is changed.
:::

## A number on every link

What we need is an exchange rate between neighbouring points. So put a number on every **link** between two neighbours. It is an angle, and it says how the zero at the far end is turned against the zero at the near end. Before you compare two arrows, take off the angle on the link.

Try it on four arrows in a row, each 20° further than the last. At first, all points use the same zero, so all links are 0°. Then the second point resets its zero, so that its arrow reads 90° more than before. The third resets by −30°, and the fourth by 50°.

| | Point 1 | Point 2 | Point 3 | Point 4 |
|---|---|---|---|---|
| Arrow at first | 0° | 20° | 40° | 60° |
| Zero reset by | 0° | 90° | −30° | 50° |
| Arrow now | 0° | 110° | 10° | 110° |

| | From 1 to 2 | From 2 to 3 | From 3 to 4 |
|---|---|---|---|
| Difference of the arrows | 110° | −100° | 100° |
| Link: far reset minus near reset | 90° | −120° | 80° |
| **Difference minus link** | **20°** | **20°** | **20°** |

The arrows look wild, and so do the links. But the last line is calm, and it is the same as before the change. That is the electron's true turning from step to step, which everyone can agree on.

Now let the points move closer and closer together. The angle on a link becomes tiny, in proportion to the length of the link, and we write it as $qA\,\dd x$. Here $\dd x$ is the length, $A$ is the angle per metre for a unit of charge, and $q$ is the charge of the field whose arrows we compare. (The charge has to be there because, as we saw, a field with charge $q$ turns by $q$ times as much.) The true turning per metre is then the apparent one minus $qA$. Written for the arrow $\psi$ itself:

$$D_\mu\psi = \left(\partial_\mu - \i qA_\mu\right)\psi .$$ {#eq:covariant}

Read it as the last line of the table. $\partial_\mu\psi$ is the difference of neighbouring arrows. The term with $A_\mu$ takes off the link. The little $\mu$ stands for a direction, and there are four of them: time and the three directions of space. A link can point in any of them, so $A$ has four parts. $D_\mu$ is called the **covariant derivative**.

If the zeros are reset by $\alpha(x)$, each link changes by the far reset minus the near one, as in the table. Per metre, that is the rate at which $\alpha$ changes:

$$A_\mu\ \to\ A_\mu + \frac1q\,\partial_\mu\alpha .$$ {#eq:gaugeA}

With both changes together, $D_\mu\psi$ only turns by the angle $\alpha(x)$ at its own point. Its length is the same for everyone. (One of the problems at the end asks you to check it.) So here is the recipe. Take any law for a field of matter, and write $D$ wherever it has $\partial$. The new law allows each point to choose its own zero.

{{code gauge_u1.py | Re-aiming every arrow}}

The program does to a whole sheet of 32 by 32 points what we did to four. It starts from a calm wave, in which the arrow turns by 22.5° at each step in one direction. The "energy" adds up the squared differences between neighbours. Then it resets the zero at each of the 1,024 points at random.

In the first line, neighbours are compared directly. The energy jumps from 156 to 4,104, which is what you get for arrows that point anywhere at all. In the second line, the angle on the link is taken off first. The energy stays at 172.417. (It is not 156, because the program also puts a small field on the links from the start.) The last two lines are about something that we come to below, the turn round a small square.

::: key
If every point may choose the zero of the electron's arrow, there must be a field $A_\mu$ on the links between points that keeps track of the choices. It enters the laws of matter in one fixed way, and with a strength $q$.
:::

It may look as if nothing has been gained. We renamed the zeros, and then wrote down how we had renamed them. If all links come from resets, that is all there is to it. But once there is a number on each link, nothing forces the numbers to come from resets. The rates at the borders of the three countries could also be such that a round trip makes you richer. **The field is there to keep the books, and it can do more than that.** The next two sections ask what it does then.

::: cards
Q: What does the field A do in a gauge theory?
A: It records how the zeros of phase at neighbouring points are turned against each other, so that arrows at different places can be compared.
Q: Two neighbouring arrows read 30° and 100°, and the link between them says 50°. How far does the arrow truly turn on this step?
A: 100° − 30° − 50° = 20°.
Q: Write the covariant derivative of a field with charge q, and say what each term does.
A: D_μψ = (∂_μ − iqA_μ)ψ. The first compares neighbouring arrows, the second takes off the angle on the link.
Q: The zeros are reset by α(x). What happens to the links?
A: Each changes by the difference of the resets at its two ends: A_μ → A_μ + ∂_μα/q.
:::

## How an angle can push

We called $A$ the electromagnetic field. That claim needs support. How can angles on links pull an electron towards a battery, or bend its path near a magnet?

### Links in time: the electric force

A link can join a point to the *same* point a moment later. What does an angle on such a link mean? By {@eq:waves}, the turning per second is energy, divided by $\hbar$. So an angle on the links in time shifts the energy of a charge at that place. You know this quantity from every battery: it is the **voltage** $\Phi$. A charge $q$ at a voltage $\Phi$ has the extra energy $q\Phi$. (In formulas, $\Phi$ is $-A_t$, the part of $A$ along time with a minus sign.) The size of the effect is startling. For an electron, one volt is one electronvolt, and that turns the arrow once round every $4\times10^{-15}$ seconds.

If the voltage is the same everywhere, all arrows turn faster by the same amount, and nobody can tell. But let it change steadily from left to right, as it does between the two poles of a battery. Then each arrow turns a little faster than its neighbour on the left. Start with an electron at rest, with all arrows parallel. What will the row look like after a while?

{{widget push | The arrows of an electron that starts at rest, along a line on which the voltage changes steadily. Let time run, and watch the turn from one arrow to the next. Then set the time back to 4, and double the slope instead. (The turning that all arrows share is left out.) | push-p | The arrows of an electron that starts at rest, along a line on which the voltage changes steadily, at three times. Each arrow turns a little faster than its left neighbour, so the row winds up. Below each row is its shadow, a wave that gets shorter. A shorter wave means more momentum. (The turning that all arrows share is left out.)}}

The row winds up. After twice the time, or with twice the slope, neighbouring arrows differ by twice the angle. And the turn from one point to the next is momentum. **So the momentum grows steadily with time, in proportion to the slope of the voltage. That is a force.** The slope of the voltage is what we call the electric field $\mathbf E$, and the rate at which the momentum grows is $qE$, the force that you find in every school book.

For a feeling of the size, let the voltage change by 1 volt over 1 cm. After a billionth of a second, the electron's wave has gone from endless to a wavelength of 41 nm. That is a speed of 18 km/s.

### Links in space: the magnetic force

Now take the links in space, across the path of an electron. A steady wave comes in from the left. Follow it along two ways, side by side, an upper one and a lower one. Suppose that the links add a slightly larger angle on the upper way than on the lower one. Then the arrow turns more often there in the same distance, so the crests lie a little closer together. After a while, the upper end of each crest has fallen behind the lower end.

{{fig crests wide | A wave crosses a region in which the links along the upper way add more to its angle than those along the lower way (a sketch, much exaggerated). The crests tilt, more and more the further they go. A wave moves at right angles to its crests, so the electron's path bends.}}

A wave moves at right angles to its crests. If the crests tilt, the path bends, and the electron is pushed *sideways*. That is what a magnet does to a moving charge. You saw it at work in {@ch:dirac}, where it told Anderson's positron from an electron.

What decides about the bend is the *difference* between the two ways. Go out along the lower way and come back along the upper one, and this difference is the angle that you collect on a round trip. It is the trader's gain. If the difference is zero for every pair of ways, nothing bends.

::: math The magnetic force from a tilted wave
Let the two ways be a distance $d$ apart and of length $L$, and let the angle collected round the strip between them be $qBLd/\hbar$. (This is what defines the field $B$: the angle for each unit of charge and area.) The wave turns by $p/\hbar$ radians per metre. So the crest on one side is ahead by the distance $(qBLd/\hbar)/(p/\hbar) = qBLd/p$. Over the width $d$ this tilts the crests by the angle

$$\theta = \frac{qBL}{p}.$$

The distance $d$ has gone, as it must. A small tilt $\theta$ means a sideways momentum $p\,\theta = qBL$. It was gained in the time $L/v$, so the sideways force is

$$F = \frac{qBL}{L/v} = qvB .$$

Together with the electric part, this is the **Lorentz force**. For the electrons of 600 eV in {@ch:quantum}, with $p=1.3\times10^{-23}$ kg m/s, a field of a thousandth of a tesla over 1 cm gives $\theta = 0.12$ radians, or 7 degrees.
:::

So both forces come out as they should, and nothing was put in except the rule for comparing arrows. Charges are pushed because their arrows turn at different rates in different places, or because two ways to the same place collect different angles.

::: cards
Q: What is a voltage, in terms of the electron's arrow?
A: An angle on the links in time. It makes the arrow at that place turn faster or slower, by qΦ/ħ.
Q: How does a voltage that changes from place to place make a force?
A: The arrows turn at different rates, so the turn from point to point grows steadily. That is momentum, growing with time.
Q: Why does a magnetic field bend the path of a charge?
A: Neighbouring ways collect different angles. This tilts the crests of the wave, and a wave moves at right angles to its crests.
:::

## What is real: the loop

The potential $A$ changes whenever somebody resets a zero. The forces do not. So there must be a way to read off from the links what is real and what is only convention. The countries showed it: go round a loop.

Take a small square with four links. Walk round it, and add the angles on the links, counting an angle as negative if you walk against the direction of the link.

| | Bottom | Right | Top (backwards) | Left (backwards) | Round trip |
|---|---|---|---|---|---|
| At first | 20° | 35° | −10° | −5° | **40°** |
| The corner between bottom and right resets its zero by 90° | 110° | −55° | −10° | −5° | **40°** |

The corner is at the end of one link and at the start of the next. So its choice is added once and subtracted once, and it drops out. That is true for every corner. **The angle round a closed loop does not depend on anybody's choice of zeros.** If it is not zero, no choice of zeros can make all links zero.

{{fig loopfield wide | Carrying an arrow round a square. Left: no field, and it comes back as it left. Right: with a field through the square, it comes back turned. The angle is the charge times the field times the area, and does not depend on anybody's zeros.}}

For a small square, the angle is proportional to the area. So it can be written as the charge, times the area, times a number that belongs to the place. That number is called the **field strength** $F$. For a square with sides along the directions $\mu$ and $\nu$ it is

$$F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu .$$ {#eq:F}

The formula says the same as the table. The first term is the difference between the right link and the left one. The second is the difference between the top and the bottom.

How many kinds of small squares are there? With four directions, you can choose two of them in six ways. Three of these squares lie in space, and their angles are the three components of the magnetic field $\mathbf B$. The other three have one side in time. They compare the voltage at two neighbouring places, which is the slope that wound up the arrows in {@fig:push}. They are the three components of the electric field $\mathbf E$. Electricity and magnetism are one thing, the turn round a square, and only the direction of the square differs. That also explains why observers who move past each other do not agree on how much of a field is electric and how much magnetic. What is time for one is partly space for the other ({@ch:spacetime}).

**A field is a failure to come back unchanged.** Mathematicians had studied this under the name **curvature**. Walk on a globe from the equator to the pole, holding a stick that you never turn, and come back to your starting point along another line. The stick will point in a new direction. {@ch:gravity} explains gravity in this way.

In the next figure, you can play with a whole sheet of links. First scramble the zeros. The arrows go wild, and the energy without the links shoots up to about 200. But the energy with the links stays at zero, and no square is shaded, so only the description has changed. Now press "Start again" and set the field to 6. The squares in the middle light up, and the energy with the links rises to 3.60, although all arrows are parallel. "Let the arrows settle" then turns the arrows themselves, to bring this energy as low as it will go. It only gets to 3.54. **When there is a field, no arrangement of the arrows is calm on every link**, just as no choice of money can stop the gain round the lake. Scramble once more, and neither the energy with the links nor the field will change.

{{widget gauge | A field of arrows, with a connection on the links. Scramble the zeros, and see what changes and what does not. Then add a real field. Can any choice of zeros remove it? | gauge-p | Left: calm arrows. Middle: the same state after a random choice of zeros, with links that record it. The field, shaded in each square, is still zero everywhere. Right: a true field through the middle, which no choice of zeros can remove.}}

### Large loops

What about a loop that is not small? Cut its inside into small squares and walk round each of them. Every inner side is walked twice, once in each direction, so its angles cancel. Only the outer sides are left.

{{fig tiles wide | Left: nine small squares, with the angle collected round each. Every inner side is walked once in each direction, and cancels. Right: what is left is the walk round the outside. It collects 40°, although the field is only in the middle square and the walk never touches it.}}

**So the angle round any loop is the sum of the fields through its inside.** For the magnetic field, this sum is called the **flux** through the loop. Look at the right half of the figure once more. The walk collects 40°, and there is no field anywhere along the way. Remember this, because it will lead to the strangest prediction of the chapter.

::: cards
Q: Why does the angle round a closed loop not depend on the choice of zeros?
A: The zero of each corner enters twice, at the end of one link and at the start of the next, with opposite signs.
Q: How is the field strength F related to the potential A, geometrically?
A: F is the angle that an arrow collects round a small square, for each unit of charge and area.
Q: How many components has the electromagnetic field, and why?
A: Six, one for each pair of the four directions: three squares in space (magnetic) and three with a side in time (electric).
Q: What is the angle collected round a large loop?
A: The sum of the angles round all small squares inside it, which is the charge times the flux.
:::

## All of electricity in one line

We know how the links act on matter. What do the links do by themselves? A field needs an action of its own, or nothing would tell it how to move.

{@ch:action} said that there are often very few actions with a given symmetry. Here is the best example. We need a quantity that is built from the links. It must not change when somebody resets a zero, so it can only contain $F$. All observers must agree on it, so the six components have to be combined into one number, as time and space are in {@eq:interval}. And we want the simplest, which turns out to be the square of $F$. Written out, it is the square of the electric field minus the square of the magnetic field. With the usual factors in front,

$$\begin{aligned}\mathcal L_{\text{QED}} =\ &-\tfrac14F_{\mu\nu}F^{\mu\nu}\\ &+ \bar\psi\left(\i\gamma^\mu D_\mu - m\right)\psi .\end{aligned}$$ {#eq:qed}

The first line belongs to the photon field alone. It equals $\tfrac12(E^2-B^2)$ and has the shape that every action in this booklet has, something like kinetic energy minus something like potential energy. The second line is Dirac's equation for the electron, {@eq:dirac}, with $D$ in place of $\partial$. This is **quantum electrodynamics**, QED for short. With one such second line for each kind of charged particle, it covers all of electricity, magnetism and light, and through them chemistry. For the electron it needs two numbers from experiment, $m$ and $q$.

Look for the corner. $D_\mu$ contains the product $qA_\mu\psi$, so the second line has a term with $\bar\psi$, $A$ and $\psi$. By the rules of {@ch:forces}, that is a place where an electron comes in, an electron goes out, and a photon is made or absorbed, with the strength $q$. **It is the corner that we once put in by hand.** Now it comes from the rule for comparing arrows, and we could not have left it out.^[Are there really no other possible terms? There are, such as a direct link between $F$ and the electron's spin. But their units have more powers of energy, and by the counting in {@ch:loops} they fade away at the energies we can reach. What {@eq:qed} contains is all that is left.]

### Half of the laws come for free

In school books, electricity and magnetism are ruled by four laws, which James Clerk Maxwell put together in the 1860s. Two of them come from varying {@eq:qed}. They say how charges and currents make fields. The other two do not even need an action. They follow from the fact that fields are turns round squares.

Take a small cube and walk round each of its six faces, always in the same sense as seen from outside. Each edge belongs to two faces, and is walked once in each direction. So all the angles cancel, and the turns round the six faces add up to zero. If the cube lies in space, those turns are the magnetic field through its faces. As much field goes in as comes out, so **there is no magnetic charge**, no north pole without a south pole. If one side of the cube is time, the same sum says that a magnetic field that changes with time must have an electric field curling round it. That is how a generator works.

::: math Maxwell's equations from one line
In this booklet's convention, $A_x$, $A_y$, $A_z$ are the components of the usual vector potential $\mathbf A$, and $A_t=-\Phi$. Then $\mathbf E=-\nabla\Phi-\partial_t\mathbf A$ and $\mathbf B=\nabla\times\mathbf A$.

Vary {@eq:qed} with respect to $A_\nu$. The second line gives the current $j^\nu = q\,\bar\psi\gamma^\nu\psi$, and the first line gives

$$\partial_\mu F^{\nu\mu} = j^\nu .$$

For $\nu=0$ this is Gauss's law, $\nabla\cdot\mathbf E=\rho$. For $\nu=1,2,3$ it is Ampère's law with Maxwell's addition, $\nabla\times\mathbf B-\partial_t\mathbf E=\mathbf j$. The other two laws, $\nabla\cdot\mathbf B=0$ and $\nabla\times\mathbf E+\partial_t\mathbf B=0$, are the statement about the cube. They hold because of the way $F$ is built from $A$.

As $F^{\nu\mu}=-F^{\mu\nu}$, applying $\partial_\nu$ to both sides gives $\partial_\nu j^\nu=0$. **Charge must be conserved, or the equations contradict themselves.**

Without charges, and with the choice of zeros that makes $\partial_\mu A^\mu=0$, the first equation becomes $\partial_\mu\partial^\mu A^\nu=0$. That is {@eq:kg} with $m=0$, for each part of $A$: ripples that move at the speed of light.
:::

## Why the photon has no mass

In {@ch:fields}, mass was a tie. It pulled the field back towards zero, and in the action it was a term with $m^2\phi^2$. Could the links have a tie, a term with $A^2$ that pulls each of them towards the angle zero?

Take a link with the angle 0°. A tie costs nothing there. Now let the point at its far end reset its zero by 90°. The link says 90°, and the tie would cost a lot. But the two are the *same* situation, described with different zeros, and one situation cannot have two energies. So the tie is forbidden. **The photon has no mass, because nobody can say which angle on a link is zero.**

From {@ch:forces} we know what follows. Light in empty space moves at the speed of light, whatever its colour. And electric and magnetic forces reach for ever, fading only as they spread out.

It also answers the question that was open after {@ch:loops}. The vacuum is full of pairs that keep stirring the photon field, and they change the strength of the charge. Why do they not give the photon a mass as well? Because the pairs obey the same rule for comparing arrows. Whatever they do, they cannot make a term that the symmetry forbids.

How well is it tested? A photon with mass would make magnetic fields die off beyond the reach $\hbar/mc$, so you need the largest magnetic fields you can find. In 1975 the field of Jupiter, measured by the spacecraft Pioneer 10, showed that the mass is below $5\times10^{-16}$ eV. The solar wind carries a field through the whole solar system, and from it follows the limit that the Particle Data Group quotes today: less than $10^{-18}$ eV. The reach is then at least 200 million kilometres or so, which is further than from here to the Sun.

::: cards
Q: Why must the photon be massless?
A: A mass would be a tie that pulls each link towards the angle zero, a term with A². But a reset of the zeros changes that angle without changing anything real.
Q: Where does the corner between electron and photon come from, in gauge theory?
A: From the covariant derivative: D contains qAψ, so the electron's Lagrangian has a term with ψ̄, A and ψ.
Q: Why are there no magnetic charges in this theory?
A: The magnetic field is a turn round a square. Over the six faces of a cube the turns cancel, since each edge is walked once in each direction.
:::

## Where the field is zero

Up to now we have found again what was known in the nineteenth century, for better reasons. But the arrows make a prediction that nobody could have made before quantum mechanics.

Look back at {@fig:tiles}. A walk can collect an angle although there is no field anywhere along it. All it takes is some field *inside* the loop. In 1959 Yakir Aharonov and David Bohm asked what this means for electrons.

They thought of a long, thin coil of wire. When a current flows, there is a magnetic field inside the coil and practically none outside. Put the coil between the two ways of an experiment with two slits, so that the electrons pass it on both sides but never enter it. On their way they meet no field, so there is no force on them. By everything that was known before, switching on the current should make no difference.

But the two ways together form a loop, with the coil inside. By the rule for large loops, the arrow of one way is turned against that of the other by $q/\hbar$ times the flux in the coil. This moves the places where the two arrows agree. **The stripes on the screen should shift, although the electrons never meet the field.** Try it, and then move the coil to one side.

{{widget coil | Electrons pass on both sides of a coil whose field is entirely inside. Raise the field to 0.5 and then to 1, and watch the bright stripe in the middle. Then put the coil beside the two ways. | ab | The Aharonov–Bohm effect, computed. Electrons pass on both sides of a coil whose magnetic field is entirely inside. As the field inside rises, the stripes move, although no electron ever meets the field. After one full turn of phase the pattern is back.}}

At half a turn, the middle of the screen is dark, where it was brightest before. At a full turn, the stripes look as they did at the start, because an arrow that has gone once round points the same way again. The broad hump, under which the stripes move, stays where it is: on average the electrons are not pushed to either side. And with the coil beside the two ways, nothing happens at all. The field must be *inside* the loop.

For electrons, one full turn takes a flux of $2\pi\hbar/e = 4.1\times10^{-15}$ T m². In a coil with a radius of a thousandth of a millimetre, this is a field of 1.3 thousandths of a tesla. So the effect is not small. What is hard is to make sure that no field leaks out, since a small leak on the way could push the electrons after all.

Akira Tonomura and his group in Japan settled this in 1986. They made a ring magnet only 6 thousandths of a millimetre across. In a ring, the field runs round and round and has no ends from which it could get out. To be safe, they covered the ring with niobium, and cooled it to 5 degrees above absolute zero. Niobium is then a superconductor, which lets no magnetic field through. Part of an electron beam went through the hole of the ring, and part went past the outside. The stripes of the two were shifted against each other by half a stripe.^[Why exactly half? In a superconductor flux comes in lumps, and one lump is just enough to turn an electron's arrow by half a turn. One of the problems below shows where the lumps come from. An odd number of lumps gives half a turn, and an even number gives none.]

What should we make of this? It is tempting to say that the potential $A$ is real after all, since it is not zero along the way. But anyone can change $A$ there by resetting zeros. The other temptation is to say that only the fields $\mathbf E$ and $\mathbf B$ are real. But they are zero where the electrons are. What is left is what every observer agrees on and what the stripes show: **the angles collected round closed loops, large ones as well as small ones.** In {@ch:colour} we shall compute with those.

::: math Counting: a photon has two states, not four
$A_\mu$ has four components. One, $A_t$, has no $\partial_tA_t$ in the Lagrangian, so it is not free: it is fixed by the charges, through Gauss's law. Another can be set to anything by choosing $\alpha(x)$. Two are left, both at right angles to the direction of flight: the two polarisations of light. A *massive* carrier has three, because one can go to its rest frame, where all directions are equal. Going from two to three will matter in {@ch:higgs}.

In the path integral, this freedom means that every physical state is counted infinitely often, once for each choice of $\alpha$. One must fix a choice, a **gauge**, and correct for it. Ludvig Faddeev and Victor Popov found how. For electricity the correction is trivial. For the theories of the next chapter it brings in extra fields that appear only inside loops, called ghosts.
:::

::: cards
Q: What does the Aharonov–Bohm effect show?
A: Electrons are affected by a magnetic field that they never touch, through the angle round a loop that encloses it.
Q: The flux in the coil is raised until the stripes have moved by exactly one stripe. How does the pattern differ from the one without flux?
A: Not at all. An arrow that has turned once round points the same way again.
Q: Why did Tonomura's group use a ring magnet covered with a superconductor?
A: So that no field could leak out and push the electrons on their way.
:::

## What did we really assume?

This argument is often told as "symmetry demands that light exists". That is too much, and it is worth seeing where it stops.

First, the demand for local choice cannot be proved by thinking. You could insist that all zeros are tied together across the universe, and write down a theory of electrons with no photon at all. It would contradict nothing except experiment. What the demand does is to fix the *form* of the theory once there is such a field.

Second, gauge "symmetry" is not a symmetry like turning a ball. A turned ball is a ball in a different position, which happens to look the same. Two settings of the zeros are *one and the same state*, described twice, just as the price of a loaf in old stars and in new stars is one price. Gauge freedom is a freedom in our description.

Then how can a mere freedom of description have consequences? The real content is hidden in the kind of particle we want to describe. A photon has spin 1 and no mass, and it has only two independent states, the two polarisations of light. A field that obeys relativity and acts from point to point needs four components. The way we know to fit two states into four components is to declare the other two to be mere description. Read in this way, gauge freedom is the price of describing forces *locally*, from each point to the next.

Whichever way you read it, the outcome is the same, and it is rigid. The carriers of the force must act on matter as in {@eq:covariant}, they must act on a charge that is conserved, and they must have no mass.

::: history Why it is called gauge
A gauge is a measuring standard. In 1919 Hermann Weyl tried to explain electricity by letting every place choose its own standard of *length*. That did not agree with nature. After quantum mechanics had arrived, it became clear what the freedom really applies to: in 1926 Vladimir Fock found that the laws allow the *phase* to be changed from point to point, and in 1929 Weyl made this a principle, and kept the old name.
:::

The rigidity is also a problem. The weak force has carriers, the W and the Z, that are very heavy, and {@ch:higgs} will have to explain how that can be. And the strong force offers a chance. Our arrow could only be turned like the hand of a clock, so the choice at each point was a single angle. But {@ch:dirac} found that a quark comes in three colours, which means three arrows at each point. What if each point may also choose how to *mix* the three? The recipe is the same: links between the points, and turns round loops. What comes out is a force that behaves in nearly every way unlike electricity, and it holds the atomic nucleus together. That is {@ch:colour}.

::: problems
P: Four countries lie in a ring. The rates along the ring are 2, 5, $\tfrac14$ and $\tfrac12$. What is the gain of a round trip? The second country then makes its unit ten times as large. Which rates change, and what is the gain now?
S: $2\times5\times\tfrac14\times\tfrac12 = 1.25$, a gain of 25%. The rate into the second country is divided by 10, giving 0.2, and the rate out of it is multiplied by 10, giving 50. The gain is $0.2\times50\times\tfrac14\times\tfrac12 = 1.25$, as before.
P: Three neighbouring arrows read 10°, 75° and 200°. The links between them say 45° and 105°. How far does the arrow truly turn on each step? Now the middle point resets its zero by $-75°$. Work out the new readings and check that nothing real has changed.
S: The true turns are $75-10-45=20°$ and $200-75-105=20°$. After the reset the arrows read 10°, 0° and 200°, and the links say $45-75=-30°$ and $105+75=180°$. The true turns are $0-10+30=20°$ and $200-0-180=20°$.
P: Show that $D_\mu\psi\to\e^{\i\alpha}D_\mu\psi$ under {@eq:local} and {@eq:gaugeA}.
S: $\partial_\mu(\e^{\i\alpha}\psi) = \e^{\i\alpha}(\partial_\mu\psi+\i(\partial_\mu\alpha)\psi)$. The new potential gives $-\i q(A_\mu+\tfrac1q\partial_\mu\alpha)\e^{\i\alpha}\psi$, whose second part is $-\i(\partial_\mu\alpha)\e^{\i\alpha}\psi$. The two terms with $\partial_\mu\alpha$ cancel.
P: Between two plates, 2 cm apart, the voltage changes by 100 V. Find the force on an electron, and its momentum after a nanosecond if it starts at rest. By how many radians per metre is its arrow then turning? ($\hbar=1.055\times10^{-34}$ J s, $e=1.602\times10^{-19}$ C.)
S: The slope is $100/0.02 = 5000$ V/m, so the force is $eE = 8.0\times10^{-16}$ N. After $10^{-9}$ s the momentum is $8.0\times10^{-25}$ kg m/s, and $p/\hbar = 7.6\times10^9$ radians per metre. Neighbouring arrows wind up at a steady rate, as in {@fig:push}.
P: How much magnetic flux through the coil shifts the stripes of an electron by exactly one period?
S: The phase is $e\Phi/\hbar = 2\pi$, so $\Phi = 2\pi\hbar/e = 4.14\times10^{-15}$ T m². In a superconductor the carriers are pairs with charge $2e$, and their arrow must come back to itself round a ring. So the flux through a superconducting ring comes in lumps of half of this.
P: Suppose somewhere there were a single magnetic pole, with flux $\Phi$ streaming out of it in all directions. Use a loop round the equator to show that charge must come in multiples of a unit.
S: The angle picked up round the equator can be computed from the flux through the northern half, $q\Phi/2\hbar$, or through the southern half, $-q\Phi/2\hbar$. Both describe the same loop, so they may differ only by whole turns: $q\Phi/\hbar=2\pi n$. If one pole exists anywhere, every charge must be a multiple of $2\pi\hbar/\Phi$. That is Dirac's argument of 1931. No pole has been found. (The argument with the cube does not forbid it, since the angles there cancel only up to whole turns.)
P: If the photon had a tiny mass $\mu$, what would happen to the magnetic field of a planet?
S: It would fall off as $\e^{-\mu r}$ beyond $r\sim1/\mu$, as in {@eq:yukawa}. Spacecraft find Jupiter's field to follow the massless form out to hundreds of thousands of kilometres. So $1/\mu$ is larger, and $\mu$ less than about $\hbar c/(5\times10^8\ \text{m}) = 4\times10^{-16}$ eV.
:::
