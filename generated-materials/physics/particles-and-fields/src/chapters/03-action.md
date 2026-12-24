---
id: action
n: 3
part: The rules
title: The laws in one line
lede: Give every possible history a number, the action. Nature follows the history where a small change makes no difference to that number. Every law in this booklet will be written this way.
---

Of all the ways from one meeting to the next, the twin who was left alone took the one with the longest time on their own clock. So {@ch:spacetime} ended with a question: could every law of nature work like that, with one number for each possible history that picks out the one that happens? It can. The number is called the **action**, and this chapter shows how to work it out and how it decides what a ball does.

You may wonder why anybody wants a second way to find the path of a ball, when Newton's laws already give it. There are two reasons. The laws for particles and fields in the rest of this booklet are written as actions, because that is the easiest way to make them the same for every observer. And the action explains something that we took on trust in the last chapter: *why* energy and momentum are conserved.

We start with a ball because you know what it does. That lets you check every step.

## Two ways to ask about a throw

Throw a ball straight up, and catch it at the same height two seconds later. What did it do in between?

Newton answers one instant at a time. Tell him where the ball is and how fast it moves, and he tells you the same for a moment later: gravity has taken a little off its upward speed. Repeat this many times, and the whole flight appears, built from the start forwards.

The other way looks at the whole flight at once. We fix the two ends: the ball leaves your hand at one moment, and is back in your hand two seconds later. Now imagine *every* way in which it could have spent those two seconds. It could shoot up 10 metres and rush back. It could creep up by half a metre and hover. It could jitter. We call each of these a **history** or a **path**: the height of the ball at every moment from start to end. Most of them never happen. We want a rule that gives each history a score, so that the real one stands out.

A history in this sense is a line on a graph of height against time. The ball itself only goes straight up and down.

{{fig paths wide | Left: five ways to throw a ball up and catch it two seconds later. Right: the action of each, against the greatest height. The curve is flat at the bottom, and that is where the real ball goes.}}

{@fig:paths} shows where we are heading. On the left are five histories, and on the right is the score of each. The real one sits at the bottom of the curve. To see where those numbers come from, we need the rule for the score.

## Scoring a history

The score is made from two kinds of energy. You met the first in the last chapter: **kinetic energy**, the energy of moving, $T = \tfrac12mv^2$. The second is **potential energy**, the energy that a thing has because of where it is. It takes effort to lift a ball, and the ball gives that energy back when it falls. At height $x$ it is $V = mgx$, where $g = 9.81\ \text{m/s}^2$ is the strength of gravity. For a ball of 1 kg, each metre of height is worth 9.81 joules.

Now the rule. At each moment take the *difference*, kinetic minus potential. This difference is called the **Lagrangian**, $L = T - V$. Multiply it by the time it lasts, and add up over the whole flight:

$$S = \int (T - V)\,\dd t = \int L\,\dd t.$$ {#eq:action}

The sign $\int$ means "add up all the little pieces". The result $S$ is the action. Its unit is energy times time, the joule second (J s). **The real ball takes the history with the lowest action.** (Later we will have to be a little more careful with the word "lowest".)

The minus sign may surprise you. The energy that is conserved is the *sum* $T+V$, and here we subtract. We come back to the reason. First see what it does. Height *lowers* the score, and speed *raises* it. So the ball does well by being high up. But it has only two seconds, and to get high and back in time it has to be fast, which costs. The best history is the best bargain between the two.

You can do the sum on paper for simple histories. Let a 1 kg ball rise at a steady speed to a height $H$ in the first second, and come down at the same speed in the second one. On the graph this looks like a tent. For $H = 5$ m:

- **Speed.** It moves at 5 m/s all the time, so $T = \tfrac12\times5^2 = 12.5$ J. Over 2 seconds that makes 25 J s.
- **Height.** On average it is 2.5 m up, so $V$ is $9.81\times2.5 = 24.5$ J on average. Over 2 seconds that makes 49 J s.
- **Action.** $25 - 49 = -24$ J s.

The same sum for other heights:

| Greatest height | Cost of the speed | Gain from the height | Action |
|---|---|---|---|
| 0 m (stays in your hand) | 0 | 0 | 0 |
| 2 m | 4 | 19.6 | −15.6 J s |
| 5 m | 25 | 49.1 | −24.1 J s |
| 10 m | 100 | 98.1 | +1.9 J s |

A negative action is nothing special. Only the comparison counts, and lower is better. Going too low wastes the chance to gain, and going too high costs too much. Among the tents, 5 m is close to the best.

But no ball flies like a tent, and the action knows it. A tent is as fast at the top as at the bottom. A better plan is to be fast at first, to get up early, and then to slow down and stay a while near the top, where the gain is largest. That is a smooth arch. The best arch reaches 4.9 m, about as high as the best tent, and scores $-32.1$. No other history does better, and it is the parabola that Newton finds.

::: cards
Q: What is the action of a path?
A: The sum over time of the Lagrangian, kinetic minus potential energy.
Q: In the action of a thrown ball, what raises the score and what lowers it?
A: Speed raises it and height lowers it. The real path is the best bargain between the two.
Q: Which two things are held fixed when you compare histories?
A: The start and the end: the same two places at the same two moments.
:::

## Letting the ball find its way

So far we have compared a few shapes that we picked by hand. The next program does not pick. It cuts the two seconds into 40 steps, and scatters the ball's heights at random. Then it moves each point a little, in whichever direction lowers the action, and does so again and again. Nothing in it mentions a force or an acceleration.

{{code least_action.py | Finding a path without forces}}

The first line of the output is the random start, with an enormous action, because a jittering ball is a very fast ball. The jitter goes first. Then the whole path slowly rises into an arch, and it ends on Newton's parabola to about a millimetre. (The action itself is off by 0.02, because the program cuts time into steps.)

Now try to beat it by hand. Here are two things to look for in {@fig:action}. First press "Let it find its way", and then pull one point up by a metre: the action rises by 5. Pull it down by a metre instead: the action rises by 5 again. Then move it by only 10 cm, and the action hardly changes at all.

{{widget action | Drag the points of the path. The score is the action. Can you get below Newton? Then change gravity. | action-p | The bargain along the way. For three paths, the running total of kinetic minus potential energy, whose end value is the action. Going too high costs speed early on. Staying low gains nothing.}}

## Flat, and not always lowest

The last thing you tried holds the key to the exact rule. At the best path, a small change makes almost no difference. Compare arches of different heights:

| Change the height by 10 cm, starting from | The action changes by |
|---|---|
| the real path, 4.9 m | 0.013 J s |
| an arch of 7.5 m | 0.7 J s |

The same step matters 50 times less at the real path. This is what the bottom of a valley is like. On a slope, one step takes you up or down. At the bottom the ground is level, and a small step to either side leaves your height as it was, nearly. Make the step ten times smaller, and the change becomes a *hundred* times smaller.

The top of a hill is level too, and so is a mountain pass. For some motions the real path is like the pass: some changes raise the action and others lower it. This happens, for instance, when a weight swings on a spring for longer than half a swing. What holds in every case is that the action is *level* at the real path. Physicists say that it is **stationary**. So the careful rule is:

::: key
The path that happens is the one where the action is stationary: a small change of the path makes no difference to the action, apart from a far smaller remainder.
:::

People still speak of "least action", and so shall we. For short enough stretches of a path it is even true.

::: cards
Q: Which path does a classical object take?
A: The one for which the action is stationary: small changes of the path do not change it.
Q: Why say "stationary" and not "least"?
A: The action has to be level at the real path. That happens at the bottom of a valley, but also on a mountain pass.
:::

## Where did the force go?

We now have two rules that look nothing alike. Newton's works from one instant to the next and never looks ahead. The action needs the whole flight, start and end. How can they agree?

Take the best path, and look at just three neighbouring points on it. Hold the outer two still, and move the middle one. If that could lower the action, the whole path would not have been the best. So every small piece of a best path must be the best way between *its* ends. This turns the rule for the whole flight into a rule for each moment.

What is the best place for the middle point? The two halves of the score disagree about it.

- **Speed** wants it halfway between its neighbours, on the straight line that joins them. Anywhere else, one of the two steps is faster and the other is slower, and that costs more than two equal steps.
- **Height** wants it as high as possible.

{{fig nudge wide | Three points of the path, 0.2 seconds apart. Left: the outer two are held and the middle one may move. Right: the action of this piece, for a ball of 1 kg, against how far the middle point is above the straight line. Speed costs more and more, height gains steadily, and the best bargain is 20 cm above the line.}}

They settle a little above the line. For points 0.2 seconds apart, it is 20 cm above, wherever the ball is and however fast it moves. So the path must bend downwards by the same amount everywhere. A path that bends on a graph of height against time is a speed that changes. Work it out, and the upward speed drops by 9.81 m/s in each second. That is Newton's law for a falling ball, and nobody put it in.

So the ball does not need to know how its flight will end. If each small piece is right, the whole is right. **The potential energy plays the part of the force.** Where $V$ changes with the place, it pulls the path away from a straight line. Where it does not change, only the speed counts, and the best path is straight, at a steady speed. That is Newton's first law.

You can check the 20 cm in {@fig:action}. After "Let it find its way", every point sits that far above the middle of its two neighbours.

::: math The bargain for three points
Let the points be a time $h$ apart, and let the middle one be $\delta$ above the straight line. If the straight line rises by $d$ in each step, the real steps rise by $d+\delta$ and $d-\delta$. The kinetic part of the action is

$$\frac m2\,\frac{(d+\delta)^2+(d-\delta)^2}{h^2}\,h = \frac{md^2}{h}+\frac{m\delta^2}{h}.$$

The middle point carries the potential energy for a time $h$, so raising it by $\delta$ changes the action by $-mg\delta h$. Only two terms depend on $\delta$:

$$\frac{m\delta^2}{h}-mgh\,\delta .$$

This parabola is lowest halfway between its zeros, $\delta=0$ and $\delta=gh^2$, so at $\delta=\tfrac12gh^2$. With $h=0.2$ s that is 0.196 m. The velocity goes from $(d+\delta)/h$ to $(d-\delta)/h$. It drops by $2\delta/h = gh$ in a time $h$, so the acceleration is $-g$. The mass has dropped out: all balls fall alike.
:::

The next box does the same for any Lagrangian. The result is the most used equation in this subject, because it turns an action into a law of motion.

::: math From stationary action to the laws of motion
Let the path be $x(t)$, and write $\dot x$ for its rate of change, the velocity. Shift the path by a tiny $\eta(t)$ that is zero at both ends. The Lagrangian $L(x,\dot x)$ depends on the place and on the velocity, and the shift changes both. Write $\frac{\partial L}{\partial x}$ for how fast $L$ changes if you change only $x$, and $\frac{\partial L}{\partial\dot x}$ if you change only $\dot x$. The action changes by

$$\delta S = \int\left(\frac{\partial L}{\partial x}\,\eta + \frac{\partial L}{\partial \dot x}\,\dot\eta\right)\dd t = \int\left(\frac{\partial L}{\partial x} - \frac{\dd}{\dd t}\frac{\partial L}{\partial\dot x}\right)\eta\,\dd t .$$

The second step moves the dot from $\eta$ to the other factor (integration by parts). This costs a minus sign and leaves nothing at the ends, where $\eta=0$. Stationary means that $\delta S$ vanishes for *every* $\eta$. Choose an $\eta$ that is zero except near one moment, like moving one point only, and you see that the bracket must vanish at that moment. So it vanishes at every moment:

$$\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot x} = \frac{\partial L}{\partial x}.$$

These are the **Euler–Lagrange equations**, one for each quantity that can vary. Try the ball, $L = \tfrac12m\dot x^2 - mgx$. Then $\partial L/\partial\dot x = m\dot x$, the momentum, and $\partial L/\partial x = -mg$, the force. The equation says that the momentum changes at the rate given by the force. For any $V(x)$ it gives $m\ddot x = -\dd V/\dd x$, Newton's law.
:::

::: cards
Q: A whole path has stationary action. What does that say about each small piece of it?
A: Each piece is stationary between its own ends. This turns the rule for the whole flight into a rule for each moment.
Q: What takes the place of the force in the action?
A: The way the potential energy changes from place to place. It bends the path away from a straight line.
Q: What do the Euler–Lagrange equations give for L = ½mẋ² − V(x)?
A: Newton's law, mass times acceleration equals −dV/dx.
:::

## Why minus? Ask the ball's own clock

Why should nature care about kinetic *minus* potential energy? For the thrown ball, the last chapter holds an answer. Tie a clock to the ball, and ask how much time it shows.

Two things happen to that clock. You know the first: a moving clock runs slow. The other we borrow from {@ch:gravity}: a clock that is higher up runs a little *fast*. Both effects are tiny in daily life, but both have been measured. In 2010, physicists at NIST, the American institute for standards, raised one of two very precise clocks by 33 cm, and saw it run faster. Over a human lifetime that head start would grow to 90 billionths of a second. They also saw a clock slow down at the speed of a car in town.

So the ball's clock gains by being high up and loses by being fast. That is the same bargain as before, turned round: what lowers the action adds time to the clock. The numbers match exactly. Here is what the clock on the ball shows after its flight, compared with the clock in your hand. The unit is a femtosecond (fs), a millionth of a billionth of a second, and the numbers are rounded:

| Greatest height of the arch | Gained by height | Lost by speed | The ball's clock is ahead by |
|---|---|---|---|
| 2.3 m | 0.33 | 0.08 | 0.26 fs |
| 4.9 m, the real path | 0.71 | 0.36 | 0.36 fs |
| 8.6 m | 1.25 | 1.10 | 0.15 fs |

**The ball takes the path on which its own clock shows the most time**, just like the twin who stayed at home. The minus sign in $T-V$ is there because speed slows a clock and height speeds it up.

::: math The action is time on the ball's clock
Set $c=1$. In a time $\dd t$ a clock moving at a small speed $v$ advances by $\sqrt{1-v^2}\,\dd t\approx(1-\tfrac12v^2)\,\dd t$. A clock at a height $x$ gets ahead by the fraction $gx$. Together

$$\tau \approx \int\left(1-\tfrac12v^2+gx\right)\dd t .$$

Multiply by $-m$:

$$-m\tau \approx -m\int\dd t+\int\left(\tfrac12mv^2-mgx\right)\dd t .$$

The first term is the same for every history with the same ends, so it plays no part in the comparison. The second is the action of the ball. In relativity the action of a free particle, with no approximation, is

$$S=-m\int\dd\tau .$$ {#eq:free}

Longest time on the clock means least action, because of the minus sign. With $c$ put back, the ball's clock is ahead by $-S/mc^2 = 32.1/(9\times10^{16})$ seconds, or 0.36 fs.
:::

For electric and other forces the potential energy is not a matter of clocks. The rule "kinetic minus potential" still holds, and the sign is fixed by the argument with three points: it is what makes a thing accelerate *down* the slope of its potential energy.

## Why physics is written this way

For one ball, Newton's way is quicker. The action pays off when things get harder, and three of its strengths carry the rest of this booklet.

**One line holds all the equations.** Join a hundred balls with springs. Newton needs a hundred equations, each with the forces on one ball. The action needs one: add up all the kinetic energies, and subtract all the potential energies. The equation for each ball follows by moving only that ball. The same works for a field. There the history is not the path of one thing, but what the field does at every point of space and at all times, and a history again gets one number. The complete list of what we know about particles and forces, the Standard Model of {@ch:sm}, is a single action. In its short form it fits on a mug.

**It is easy to make a law that all observers agree on.** The action is a single number. Build it only from quantities on which all observers agree, and they will all pick the same history as the real one. For a free particle we know just one such quantity, the proper time, and it gives the right action. This is how a new law is found: ask what the ingredients could be, and very little is left to choose. In {@ch:fields} we find the law for a field that way.

**It shows why some things never change.** That is our next step.

## Why anything is conserved

In the last chapter we used the conservation of energy and of momentum to weigh a particle that nobody can see. We never asked why they are conserved. The answer has to do with what does *not* matter in the laws of nature.

Do an experiment here, and then a metre to the left. Do it today, or tomorrow. Do it facing north, or facing east. If you take along everything that plays a part, you get the same result. A change that makes no difference is called a **symmetry**. A perfect ball has one: turn it, and nobody can tell. The laws of nature have them too, and it is these that count here: a change that leaves the *action* of every history as it was.

In 1918 the mathematician Emmy Noether proved that each such symmetry comes with a quantity that never changes.^[David Hilbert had asked her to help with a puzzle about energy in Einstein's new theory of gravity. At that time the University of Göttingen would not let her teach under her own name. Her lectures were announced under Hilbert's.] Here is her argument for the simplest case, a shift in space.

Take two bodies that push and pull each other with a force that depends only on the distance between them. Shift both by the same small amount, say a millimetre. The distance stays the same, and so do all speeds. So a shifted history has the same action as the real one. That is the symmetry.

Now shift the history only for a while. It follows the real one, moves a millimetre to the right at some first moment, stays shifted, and moves back at a later moment.

{{fig shove wide | Why momentum is conserved. Pale: the real history of two bodies. Strong: the same history, shifted for a while. In the middle the shift costs nothing, because the distance and the speeds are the same. Moving over costs the momentum times the shift, and moving back returns it. As the real action is level, the two must cancel.}}

What does that do to the action?

- **In the middle** it costs nothing, because of the symmetry.
- **When moving over**, both bodies need a little extra speed for a short time. That raises the kinetic energy and so the action. The price, as we are about to see, is the total momentum at that moment, times the shift.
- **When moving back**, the same happens with the opposite sign. The action falls by the total momentum at *that* moment, times the shift.

Check the price with numbers. A body of 2 kg moves at 3 m/s, so its momentum is 6 kg m/s and its kinetic energy is 9 J. To move over by an extra millimetre within a hundredth of a second, it needs 0.1 m/s more. At 3.1 m/s its kinetic energy is 9.61 J. That is 0.61 J more, for 0.01 s, so the action grows by 0.0061 J s. Momentum times shift is $6\times0.001 = 0.006$ J s. The small rest comes from the square of the extra speed, and it fades away as the shift gets smaller.

But this is a small change of a real history, and for those the action is level. The price and the refund must cancel. So the total momentum was the same at both moments. We chose the moments freely, so **the total momentum is the same at all times.**

The argument used only two things: the action is level, and a shift costs nothing. It works for any other symmetry in the same way. Turning everything by a small angle gives **angular momentum**, the amount of spin about a centre. Doing everything a little later gives energy.

| If the laws do not care about... | ...then this is conserved | For example |
|---|---|---|
| where you are | momentum | A gun kicks back when the bullet flies off. |
| when you are | energy | A ball comes back to your hand as fast as it left. |
| which way you face | angular momentum | A skater spins faster with the arms pulled in. |
| the phase of a quantum wave ({@ch:gauge}) | electric charge | A lone electron never just disappears. |

{@fig:noether} shows the first three at work. The last line may puzzle you now. "Phase" will get its meaning in {@ch:quantum}, and the whole second half of this booklet grows out of that line.

{{fig noether wide | Three symmetries, and what each one keeps fixed, in computed motion. Left: two bodies whose force depends only on their distance. The two momenta (blue) trade, and their total (red) stays level. Middle: a planet round a fixed sun. Its distance and speed go up and down, and its spin about the centre stays level. Right: a weight on a spring. Kinetic and potential energy trade, and their total stays level.}}

::: math Noether's theorem
**The price of moving over, for any numbers.** A body of mass $m$ and velocity $v$ has to move over by $\epsilon$ within a short time $s$. Its velocity becomes $v+\epsilon/s$, and its kinetic energy grows by $mv\,\epsilon/s$, plus a term with $\epsilon^2$ that we can make as small as we like. This lasts for the time $s$, so the action grows by $mv\,\epsilon$: momentum times shift.

**The general rule.** Suppose the change $x \to x + \epsilon\,\xi$, with a small constant $\epsilon$, leaves $L$ the same. For a shift of everything, $\xi=1$. Then

$$0 = \frac{\delta L}{\epsilon} = \frac{\partial L}{\partial x}\,\xi + \frac{\partial L}{\partial\dot x}\,\dot\xi .$$

On a real path the Euler–Lagrange equation replaces $\partial L/\partial x$ by $\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot x}$, so the right side is the rate of change of a product:

$$\frac{\dd}{\dd t}\left(\frac{\partial L}{\partial\dot x}\,\xi\right) = 0 .$$

What is in brackets never changes. For a shift it is $\partial L/\partial\dot x = m\dot x$, the momentum. For a rotation it is the angular momentum. If several things move, add up one such term for each.

**Energy.** Write $p=\partial L/\partial\dot x$ and look at $E = p\,\dot x - L$. If $L$ does not contain the time $t$ itself, its rate of change along a path is $\frac{\partial L}{\partial x}\dot x + p\,\ddot x$, so

$$\frac{\dd E}{\dd t} = \dot p\,\dot x + p\,\ddot x-\frac{\partial L}{\partial x}\dot x-p\,\ddot x = \left(\dot p-\frac{\partial L}{\partial x}\right)\dot x = 0 .$$

For $L=\tfrac12m\dot x^2-V$ this is $E = m\dot x^2-\tfrac12m\dot x^2+V = T+V$. The action uses the difference, and the sum is what it conserves.

**Fields.** The same steps give a density and a flow, a **current** $j^\mu$ with $\partial_\mu j^\mu = 0$: what leaves one place arrives next door.
:::

## Break the symmetry, lose the law

A good way to test an explanation is to take away the cause and see whether the effect goes too. A thrown ball does not keep its momentum. It slows down, stops, and comes back. Is something wrong? No: for the ball alone, the place *does* matter, because higher up is not the same as lower down. The symmetry is missing, and so is the conserved quantity. Include the Earth, and shift both together, and the symmetry is back. What the ball loses in momentum, the Earth gains.

In {@fig:symmetry} two balls are joined by a spring. Watch which line stays level. Tying one ball to a wall makes one place special. Letting the spring grow stiffer makes one *time* special. Before you press a button, say which of the two totals will be lost.

{{widget symmetry | Two balls joined by a spring, seen from above. Below: their total momentum and total energy as time goes on. Break one symmetry at a time and see which total stops being level. | symmetry-p | Two balls joined by a spring: total momentum (top) and total energy (bottom). Left: the laws are the same everywhere and always, and both totals are level. Middle: one ball is tied to a wall, so the place matters and momentum is lost. Right: the spring grows stiffer, so the time matters and energy is lost.}}

Each broken symmetry costs exactly its own law, and leaves the other alone.

This has turned the work of physicists round. You can discover forces first, and then look for what they conserve. Or you can start from a *symmetry* and ask which actions have it. There are often very few. In {@ch:gauge} a single symmetry will be enough to give us electricity, magnetism and light.

::: key
Every law in this booklet can be written as "the action is stationary". Every continuous symmetry of the action, one that you can do a little at a time, gives a conserved quantity.
:::

::: cards
Q: What does Noether's theorem say?
A: Each continuous symmetry of the action gives a quantity that is conserved.
Q: Which symmetries give momentum, energy and angular momentum?
A: Sameness of the laws under shifts in space, shifts in time, and rotations.
Q: A ball in the air slows down on its way up. Why is its momentum not conserved?
A: For the ball alone, the place matters: potential energy depends on height. Shift the Earth along with it, and the total momentum is conserved.
Q: How do you make sure that a law is the same for all observers?
A: Build its action only from quantities on which all observers agree.
:::

## How does the ball know?

We have a rule that works, and we have seen that the ball can follow it one small piece at a time. But we have not said why nature should keep such a score at all. How can a ball take the path where the action is level, if it never tries the paths next to it?

The unit of the action holds a clue. Nature has a constant with the same unit, energy times time: Planck's constant, $\hbar = 1.05\times10^{-34}$ J s. We met it in {@ch:scale}, where it linked momentum to wavelength. So we can count any action in units of $\hbar$. For our ball the action is 32 J s, about $3\times10^{35}$ times $\hbar$. For an electron that goes once round a hydrogen atom, it is only about 10 times $\hbar$.^[In the simplest picture of the atom the potential energy is minus twice the kinetic energy, so $T-V = 3T$, with $T=13.6$ eV. One trip round takes $1.5\times10^{-16}$ s. The product is $6.2\times10^{-15}$ eV s, or $3\pi\hbar$.]

A ball and an electron obey the same laws. But for the electron, two quite different paths may differ in action by no more than a few $\hbar$. So how does the ball know which path has the stationary action? {@ch:quantum} finds the answer by watching electrons, for which the other paths *do* count.

::: problems
P: On the Moon, $g = 1.62\ \text{m/s}^2$. Throw a 1 kg ball up so that it is back after 2 seconds. Compare the action of three tents, with heights of 0.4 m, 0.8 m and 1.6 m. Which is best?
S: The speed is $H$ metres per second, so the kinetic part is $\tfrac12H^2\times2 = H^2$. The average height is $H/2$, so the potential part is $1.62\times\tfrac H2\times2 = 1.62H$. The action $H^2-1.62H$ is $-0.49$, $-0.66$ and $-0.03$ J s. The middle one is best. Weaker gravity gives a smaller gain from height, so less speed is worth paying for.
P: Three points of a ball's path are 0.1 s apart. How far above the straight line between its neighbours is the middle one? By how much does the upward speed change from the first step to the second?
S: $\tfrac12gh^2 = \tfrac12\times9.81\times0.01 = 0.049$ m, about 5 cm. That is a quarter of the value for 0.2 s. The first step rises 4.9 cm more than the average and the second 4.9 cm less. So the speeds differ by $2\times0.049/0.1 = 0.98$ m/s, which is 9.81 m/s each second.
P: A free ball ($V=0$) must go from 0 to $X$ in time $T$. Show that steady speed has a lower action than going at $1.5\times$ that speed for the first half and $0.5\times$ for the second.
S: With $v=X/T$, steady motion has $S=\tfrac12mv^2T$. The uneven trip has $\tfrac12m\cdot\tfrac T2(1.5^2+0.5^2)v^2 = \tfrac12mv^2T\times1.25$. In general the average of $v^2$ is least when $v$ is constant. That is Newton's first law, from least action.
P: A bead slides on a tilted, frictionless wire. Is its momentum conserved? Is its energy?
S: Moving the bead along the wire changes its height, so the laws *do* care where it is: momentum along the wire is not conserved. Nothing depends on the time, so energy is conserved.
P: A Lagrangian for two particles is $L=\tfrac12m_1\dot x_1^2+\tfrac12m_2\dot x_2^2-V(x_1-x_2)$. Find the symmetry and the conserved quantity.
S: Shifting both by the same amount leaves $x_1-x_2$ alone, so $\xi_1=\xi_2=1$. Noether gives $\partial L/\partial\dot x_1+\partial L/\partial\dot x_2 = m_1\dot x_1+m_2\dot x_2$, the total momentum. Newton's third law was a symmetry all along.
P: A planet moves round a star that is so heavy that we may treat it as fixed. Which of these does the planet keep: its momentum, its angular momentum about the star, its energy?
S: The star marks a special place, so the planet's momentum is not conserved: its direction changes all the time. Around the star all directions are alike, so angular momentum is conserved. The star's pull does not change with time, so energy is conserved too. In {@fig:noether}, the middle panel shows such a planet.
P: A clock at a height $x$ gets ahead by the fraction $gx/c^2$. You keep one clock on the floor and one on a shelf, 2 m higher. By how much do they differ after a year ($3.16\times10^7$ s)?
S: $9.81\times2/(9\times10^{16}) = 2.2\times10^{-16}$. Over a year that makes $6.9\times10^{-9}$ s, about 7 billionths of a second. The shelf wins.
P: If the strength of gravity grew slowly with time, how could you build a machine that makes energy from nothing?
S: Lift a weight today and store it. Next year gravity is stronger, so lowering it returns more energy than you put in. Repeat. The laws would depend on *when*, and Noether's link between time and energy would be broken.
:::
