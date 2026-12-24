---
id: colour
n: 10
part: Gauge theory
title: Colour
lede: Give the freedom of the last chapter to quarks, which have three arrows and not one. The carriers of the force then carry its charge themselves. From that follow quarks that can never be alone, and most of your weight.
---

The last chapter ended with a question: what if each point may choose not only one angle, but how to mix three arrows? Quarks need an answer, because they have left us with three puzzles. {@ch:dirac} counted them, and found that each kind comes in three versions, called **colours**. What are colours good for? {@ch:loops} followed the strength of the force between quarks, and it goes the wrong way: seen from further away, the strength of electricity shrinks a little, and the strength of this force grows. And in {@ch:scale}, the three quarks in a proton had only 1% of its mass. Where is the rest?

All three have one answer, and it is the answer to that question. In {@ch:gauge}, out of the freedom to choose came electricity and light. If you give the same freedom to colour, most of the last chapter can be repeated word for word. One thing is different: **the order in which you do things now matters, and because of it the carriers of the force carry its charge themselves.** We first find out why that is so. Then we follow what it does: the force grows with distance, no quark is ever seen alone, and the energy of the trapped quarks makes up nearly all of a proton's mass.

## Which way is red?

An electron has one amplitude at each point. A quark has three, one for each colour. They are called **red**, **green** and **blue**. The names are only names, and nothing is tinted. The chance to find the quark with some colour is the square of the amplitude for that colour, and the three chances add up to the total.

Think of the three amplitudes as the three sides of one arrow, as if the axes of a room were labelled "red", "green" and "blue". A red quark is an arrow along the first axis. An arrow halfway between two axes is a quark that would give either answer.

But who fixed the axes? The three versions of a quark have the same mass and the same electric charge, and nothing that you can measure tells you which one is red. So you may turn the axes. Say that a quark is red, with the amplitudes 1, 0 and 0. A colleague whose first two axes are turned against yours finds 0.8 for red and 0.6 for green. The chances are $0.8^2=0.64$ and $0.6^2=0.36$, which again add up to 1. You two disagree about the colour and agree about the quark.

Now ask for the same thing as in {@ch:gauge}. **Let everyone choose their own axes, at each point and each moment.** Then a quark that goes from here to the next point may be red here and 0.8 red with 0.6 green there, only because the axes are turned. To compare the two, you need an exchange rate between the places, on every link. For the electron, the exchange rate was an angle. Here it has to say how three axes are turned against three others, and that takes a table of 3 by 3 numbers: a matrix. If the freedom is $U(x)$, the quark changes as

$$\begin{gathered}\psi(x) = \begin{pmatrix}\psi_r\\\psi_g\\\psi_b\end{pmatrix}\ \to\ U(x)\,\psi(x)\\[3pt] U^\dagger U=1,\ \det U=1.\end{gathered}$$ {#eq:su3}

The first condition says that the total chance stays 1. ($U^\dagger$ is $U$ with rows and columns swapped and all phases reversed.) The second leaves out a turn of all three phases by the same angle, since that is the kind of freedom that electricity has already. The set of all such matrices is called **SU(3)**. The field on the links is the **gluon field**, and the theory is **quantum chromodynamics**, or QCD.

How many kinds of gluon are there? A quark that is red can come out green. The gluon at this corner has to keep the books: it takes away the red, and it must also make up for the green that has appeared. So it carries a colour and an *anticolour*, here red and antigreen. Three colours times three anticolours make nine combinations. One of them, red–antired plus green–antigreen plus blue–antiblue in equal parts, treats all colours alike. It would only turn all three phases together, and we have just left that out. **Eight gluons** remain.

There is an experiment behind this too. If the ninth gluon existed with the same strength, it would act between any two protons and reach as far as light does. No such force is seen.

{{fig vertices wide | The corners of QCD. Left: a quark changes colour by giving off a gluon. A gluon carries a colour and an anticolour. Middle and right: gluons meet each other directly. Electricity has nothing like it.}}

The left drawing is the corner we have just described. Follow the colours through it: red goes in, and out come green on the quark and red–antigreen on the gluon. Green and antigreen cancel, and red is left. The other two drawings show gluons that meet gluons. We have not found a reason for those yet.

::: cards
Q: What do the three colours of a quark correspond to in the theory?
A: Three amplitudes at each point. They are the sides of one arrow, and which direction is called "red" is a free choice.
Q: A red quark turns green by giving off a gluon. What does the gluon carry?
A: Red and antigreen. Colour is conserved at the corner.
Q: How many gluons are there, and why?
A: Eight. Three colours times three anticolours make nine, less the one combination that treats all colours alike. It would only turn the common phase.
:::

## When the order matters

Take a book and turn it about two axes, one after the other. Then start again and do the same two turns in the other order.

{{fig order wide | Turn a book about one axis and then another. In the other order, it ends up differently. Turns of a dial never do this. Turns of three axes do, and so do turns of colour.}}

The book ends up differently. The turns of {@ch:gauge} did not do this. An electron's arrow turns like the hand of a dial, and turning it by 20° and then by 50° is the same as by 50° and then by 20°. Colour has three axes, so its turns behave like those of the book.

That sounds like a detail. To see what it does, repeat the test for a field from the last chapter: carry something round a small square, and see whether it comes back as it left. Take the simplest links you can think of. All the links that point to the right are the same, and so are all the links that point up.

**With one arrow**, let each link to the right turn it by 20° and each link up by 50°. Going round, you walk right, up, left and down. The arrow turns by $+20$, $+50$, $-20$ and $-50$ degrees. The sum is zero. It comes back as it left, so there is no field.

**With colour**, let each link to the right be a quarter turn that takes red to green, and each link up a quarter turn that takes green to blue. Now carry a red quark round.

| Side of the square | What the link does | The quark is now |
|---|---|---|
| start | | red |
| right | red to green | green |
| up | green to blue | blue |
| left | the first turn backwards: it mixes red and green, and leaves blue alone | blue |
| down | the second turn backwards: blue to green | **green** |

It left red and came back green. Nobody can explain that away by a choice of axes, since it is back at the same point. **There is a field in the square, although all links to the right are alike and all links up are alike.** The turns failed to cancel only because they were done in an order.

{{widget colourloop | Carry a red quark round a square. The bars show its three amplitudes at each corner. Links to the right turn red into green, links up turn green into blue. | colourloop-p | A red quark is carried round a square, starting at the lower left. The bars are its amplitudes for red, green and blue. Left: quarter turns, and it comes back green. Right: turns of 20°, and it comes back almost red, but not quite.}}

Try smaller turns. Set both links to 20 degrees, and look at how far the quark's axes are turned after the round. Then set both to 40 degrees. What do you expect?

With 10 degrees on each link, the round trip turns the axes by 1.7 degrees. With 20 it is 6.9, and with 40 it is 27. **Twice the links give four times the turn.** So this part of the field is a product: the link to the right times the link up.

That gives the formula for the field. In {@ch:gauge} it was $\partial_\mu A_\nu-\partial_\nu A_\mu$, which says how the links *change* from one side of the square to the other. That part is still there. The product of the two links comes in addition:

$$\begin{gathered}F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu - \i g\,[A_\mu, A_\nu]\\[3pt] [A,B] = AB-BA.\end{gathered}$$ {#eq:ym}

The bracket is "one order minus the other order". For plain numbers it is zero, since $3\times5=5\times3$, and we are back at electricity. The number $g$ is the strength of the force, as $q$ was for the electron.

### A force that feels itself

What does an extra product do? The Lagrangian of the field is $F^2$, as before. For electricity, $F$ contains the potential once, so $F^2$ contains it twice. By the rules of {@ch:forces} that describes a photon on its way, and nothing else.

Now $F$ has a part with one $A$ and a part with two. Call them $a$ and $b$. Then $F^2=a^2+2ab+b^2$. The first term holds two powers of $A$, a gluon on its way. The second holds three, and the third holds four. A term with three fields multiplied together is a corner where three lines meet. Those are the middle and right drawings of {@fig:vertices}.

So gluons meet gluons, and you can see it from the colours as well. A red–antigreen gluon has colour, and colour is what gluons act on. **The carriers of this force carry its charge.** Two beams of light pass through each other. Two gluons do not.

Notice how little freedom there was. Nobody added these corners to the theory. They came with the demand that everyone may choose their own axes, and their strength is the same $g$ that stands at the quark's corner.

::: math Yang–Mills theory in one box
Write $A_\mu = A^a_\mu T^a$, with matrices $T^a$ that obey $[T^a,T^b] = \i f^{abc}T^c$ and are scaled so that $\operatorname{tr}T^aT^b=\tfrac12\delta^{ab}$. The numbers $f^{abc}$ define the group. For SU(2), $T^a=\sigma_a/2$ and $f^{abc}=\epsilon^{abc}$, the rule of rotations from {@ch:dirac}. Then

$$D_\mu = \partial_\mu-\i gA_\mu,$$

$$A_\mu\to UA_\mu U^\dagger+\frac{\i}{g}\,U\,\partial_\mu U^\dagger,$$

$$F_{\mu\nu}=\frac{\i}{g}[D_\mu,D_\nu]\to UF_{\mu\nu}U^\dagger .$$

Since $F$ now turns with $U$, only the trace is the same for everyone:

$$\mathcal L = -\tfrac12\operatorname{tr}F_{\mu\nu}F^{\mu\nu}+\sum_{\text{quarks}}\bar\psi(\i\gamma^\mu D_\mu-m)\psi,$$

$$F^a_{\mu\nu}=\partial_\mu A^a_\nu-\partial_\nu A^a_\mu+gf^{abc}A^b_\mu A^c_\nu .$$

There is one coupling $g$ for all corners. The strength of the gluons' own corners is not free: symmetry ties it to that of the quarks.

**Counting to eight.** A $3\times3$ matrix of complex numbers has 18 real ones. $U^\dagger U=1$ is 9 conditions and $\det U=1$ is one more, so 8 are left. Each is one basic small turn $T^a$, and one gluon.
:::

Chen Ning Yang and Robert Mills wrote this theory down in 1954, long before anyone spoke of quarks. They had another use in mind: they wanted to let everyone choose what to call a proton and what a neutron. That turned out to be the wrong use. Twenty years later it was understood that their equations describe both nuclear forces.

### Has anyone seen a gluon?

If a quark can give off a gluon, then it should happen in the collisions of {@ch:dirac}, in which an electron and a positron turn into a quark and an antiquark. Usually the two fly apart back to back, and each arrives as a narrow spray of particles, called a **jet**. (Why a spray? We come to that.) If one of them gives off a hard gluon on the way, there should be *three* jets, all in one plane. In June 1979 the first such event was found at the PETRA collider in Hamburg. By August, all four experiments there had evidence for the gluon.

Do gluons also act on gluons? At the LEP collider, physicists studied events with four jets. The angles between them depend on whether a gluon can split into two. The next program works out from the matrices alone how strongly a gluon should couple to a quark and to another gluon.

{{code su3.py | Eight gluons and the pull between colours}}

The lines with $C_F$ and $C_A$ are the squares of the colour charge: 4/3 for a quark and 3 for a gluon. If gluons carried no colour, as photons carry no charge, the second would be 0. The experiments give $1.30\pm0.09$ and $2.89\pm0.21$. So gluons do carry colour, and more of it than quarks.

::: cards
Q: Carry an electron's arrow and a quark's colour round a square whose opposite links are alike. What is the difference?
A: The arrow comes back unchanged. The colour may not, because the order of the turns matters.
Q: What is new in a gauge theory where the order of turns matters?
A: The carriers carry the charge themselves, so they interact with each other.
Q: Why does F² contain corners with three and four gluons?
A: F has an extra part with two powers of A. Squaring gives terms with two, three and four powers.
Q: What was the first direct evidence for gluons?
A: Events with three jets in one plane, at PETRA in 1979.
:::

## White

Which quarks attract each other? For electric charges the rule is short: opposite ones attract, like ones repel. With colours there are more cases, and the last three lines of the program sort them. Each number stands where electricity has $-1$ for an electron and a positron, and $+1$ for two electrons.

- **A quark and an antiquark in equal parts of red–antired, green–antigreen and blue–antiblue: −4/3.** This is the strongest pull of all.
- **A quark and an antiquark of unlike colours, for example red–antigreen: +1/6.** They repel weakly.
- **Two quarks of different colours, in the combination that changes sign when you swap them: −2/3.** They attract half as strongly as the first pair. So a third quark can join them.

What is special about the first combination? It does not depend on anybody's axes. Compare it with arrows in a room. The three sides of an arrow change when you turn the axes, but the sum of their squares, its length, does not. The sum "red with antired, plus green with antigreen, plus blue with antiblue" is built in the same way. Such a state has no colour at all, and is called **white**.

There is a second way to be independent of the axes. Take *three* arrows. They span a box, and the volume of the box is the same whichever way the axes point. The matching combination of three quarks holds one of each colour, and it changes sign when you swap any two of them. This is white as well. It also settles the case of the Δ⁺⁺, which has three up quarks in the same wave with the same spin. The exclusion principle demands a change of sign for every swap, and the colours supply it.

Lengths and volumes: these are the two basic ways, and nature uses both. **Every particle that has been seen by itself is white.**

- **Mesons** are a quark with an antiquark, like the pion.
- **Baryons** are three quarks, like the proton and the neutron.
- A few rarer particles hold four or five, also white as a whole.

An atom is similar. Its charges add up to zero, and from outside you hardly notice that there are any. But an atom can be taken apart, and you can hold a bare electron. A bare quark has never been seen. That neutral things are favoured does not explain why nothing else is *possible*. For this we have to ask how the force depends on distance.

::: cards
Q: What combinations of quarks are found as free particles?
A: Only white (colourless) ones: quark–antiquark, three quarks, and rarer combinations.
Q: What makes a combination of colours white?
A: It is the same for every choice of the colour axes, as the length of an arrow or the volume of a box is.
Q: How do three quarks in the same wave with the same spin obey the exclusion principle?
A: They have one of each colour, in the combination that changes sign when any two are swapped.
:::

## Weak when close

{@ch:loops} explained why electricity gets weaker with distance. Pairs of electrons and positrons in the vacuum turn towards a charge and hide part of it. Quarks and antiquarks come in pairs too, so they hide colour in the same way. But now there are also loops of gluons, since gluons act on gluons. They do the opposite of hiding. Why?

The reason is magnetism. Put some material into the field of a magnet, and two things can happen.

- Charges in the material start to move in circles, and their own magnetism works *against* the field. This weakens it.
- If the particles are small magnets themselves, because they have spin, they line up *with* the field. This strengthens it.

The vacuum does both, because loops of particles act like a material. What has this to do with the force between two charges at rest? The two are tied together by the speed of light. In a material, light travels at $c/\sqrt{\varepsilon\mu}$. Here $\mu$ says how much the material strengthens a magnetic field, and $\varepsilon$ how much it weakens an electric one. For the vacuum this speed has to be $c$ itself, or observers in motion would disagree about it. So $\varepsilon\mu=1$. **If the vacuum strengthens magnetism, then it must also strengthen the pull between charges at a distance.**

Now it is a question of numbers: is the moving in circles or the lining up more important? That depends on the spin. In the same units for all, the two effects give

| Loop of | Moving in circles | Lining up | Total |
|---|---|---|---|
| gluons, spin 1 | −1 | +12 | **+11** |
| each kind of quark, spin ½ | +⅓ | −1 | **−⅔** |

Plus means that the force gets stronger with distance, minus that it gets weaker. Gluons are strong magnets, and lining up wins by far. For quarks both signs are reversed, as always for loops of fermions, and so quarks hide. There are six kinds of quark, so the total is at least $11-6\times\tfrac23=7$. It is positive. The gluons win.

This number goes into the formula for the strength where electricity had its $\tfrac{2}{3\pi}$, and with the opposite sign:

$$\begin{gathered}\frac{1}{\alpha_s(Q)} = \frac{1}{\alpha_s(\mu)} + \frac{b_0}{2\pi}\ln\frac{Q}{\mu}\\[3pt] b_0 = 11-\tfrac23n_f.\end{gathered}$$ {#eq:asym}

Here $\alpha_s=g^2/4\pi$ is the strength of the strong force, $Q$ is the energy at which you look, $\mu$ any other energy at which you know the strength, and $n_f$ the number of kinds of quark that are light enough to take part.

Try it. At the mass of the Z, 91 GeV, the measured strength is 0.118, so $1/\alpha_s=8.47$. Five kinds of quark take part there, so $b_0=7.67$. Each doubling of the energy adds $\tfrac{7.67}{2\pi}\times0.693=0.85$. For electricity, the loop of the electron took away 0.147 for each doubling. So the strong force changes about six times as fast, the other way. From 91 GeV to 1 TeV there are 3.5 doublings, which gives $8.47+2.92=11.4$ and $\alpha_s=0.088$.

High energy means small distance. So **quarks that are very close together hardly feel each other.** This is **asymptotic freedom**, found in 1973 by David Gross and Frank Wilczek, and by David Politzer. It solved a riddle. Electrons that were shot into protons had bounced off the quarks in there as if these were free. How could they be free and at the same time bound so tightly that none ever comes out? Because the electron had looked at them from very close, and only for an instant.

{{fig asym wide | The strong coupling against energy. Points: measured, from decays of the tau, from jets at the PETRA collider, from the average at the mass of the Z, and from jets at the LHC. Line: the two-loop equation, fixed at the Z only. Towards 0.3 GeV, the line shoots up and the calculation can no longer be trusted. This is where protons live.}}

The line in {@fig:asym} was fixed at one point, the Z. Everything else about it is calculated. Between the tau and the highest jets, the energy grows by a factor of 800, the strength falls to a quarter, and the points follow. It also explains something that {@ch:dirac} left open. The number of quarks made by electrons and positrons lies a little above the simple count, because a quark can give off a gluon. This adds a share of about $\alpha_s/\pi$. That is 8% at 3 GeV and 4.5% at 30 GeV.

::: math Where 11 comes from
A particle of helicity $h$ (its spin along its flight) affects the running in two ways. It *orbits* in the field, which hides charge, as in any material that opposes a field. And its spin is a *magnet*, which lines up and strengthens it. For each state, the sum is proportional to

$$(-1)^F\left(\tfrac1{12}-h^2\right),$$

where $(-1)^F=-1$ for fermions, whose zero-point energy counts with the opposite sign. With the group factors (3 for gluons, $\tfrac12$ for each kind of quark), and $b_0 = -2\sum(-1)^F\,T\,(\tfrac1{12}-h^2)$:

- Gluon, two helicities with $h=\pm1$: $-2\cdot3\cdot2\cdot(\tfrac1{12}-1) = -1+12 = +11$.
- Quark, four states (particle and antiparticle, each $h=\pm\tfrac12$): $+2\cdot\tfrac12\cdot4\cdot(\tfrac1{12}-\tfrac14) = \tfrac13-1 = -\tfrac23$.

So $b_0=11-\tfrac23n_f$. The famous sign is a contest between spin 1 and everything else.
:::

### An energy out of nowhere

Now follow the strength in the other direction, towards low energy. Each halving takes 0.85 away from $1/\alpha_s$, and there is only 8.47 to take. So after ten halvings nothing is left. $1/\alpha_s$ reaches zero, and the strength has no limit. Ten halvings of 91 GeV make 0.09 GeV. At low energy fewer quarks take part, the steps get larger, and zero comes sooner, at 0.14 GeV. With further loops it is a few hundred MeV.

Of course, {@eq:asym} is not to be trusted when $\alpha_s$ is large. But it tells us *where* the force becomes strong. This energy has a name:

$$\Lambda_{\text{QCD}} = Q\,\exp\!\left(-\frac{2\pi}{b_0\,\alpha_s(Q)}\right).$$ {#eq:lambda}

It says in one line what we have just done: start at $Q$, and go down by as many steps as $1/\alpha_s$ allows. You get the same $\Lambda_{\text{QCD}}$ from any $Q$, as long as the same quarks take part.

Look at what has happened. The theory of gluons and light quarks was built with a strength $g$, which is a pure number, and with hardly any masses. Nothing in it says how large anything should be. And yet out comes an energy, and with it a length: $\hbar c/(300\text{ MeV})=0.7$ fm. The measured radius of a proton is 0.84 fm. **The size of a proton is the distance at which the force between quarks becomes strong.**

{{fig zero wide | One over the strength of the strong force, against energy, in the simplest version of the formula. The line falls by nearly the same amount for every factor of ten and has to reach zero somewhere. If it starts a little lower or higher at the far right (dashed), it gets there much earlier or later.}}

{@fig:zero} also shows why protons are so light. At $10^{19}$ GeV, where gravity becomes as strong as the other forces, $1/\alpha_s$ is about 52, if no unknown particles take part on the way. Each doubling changes it by less than 1, so it takes more than 60 halvings to use it up. More than 60 halvings are a factor of about $10^{20}$. That is why a proton is so much lighter than the energy at which gravity takes over. Nobody had to put in a tiny number. A number like 52 was enough. And small changes in it matter a lot: with 48 at the far right, the line would reach zero at 2.4 GeV, 17 times as high.

::: cards
Q: What is asymptotic freedom?
A: The strong coupling shrinks as the energy rises (or the distance falls), because gluon loops strengthen colour at a distance more than quark loops hide it.
Q: Why do gluon loops strengthen the force at a distance?
A: Gluons have spin 1 and colour, so they are strong magnets that line up with a field. A vacuum that strengthens magnetism must also strengthen the pull between charges, since εμ = 1.
Q: By how much does 1/αₛ change when the energy doubles, near the mass of the Z?
A: It grows by about 0.85.
Q: What is Λ_QCD?
A: The energy at which the running strong coupling becomes large, a few hundred MeV. It sets the size of the proton.
:::

## Never alone

We know now that the force is strong at 1 fm. We do not know what it does there. In {@ch:forces} each further photon cost a factor of 1/137, so a few drawings were enough. With a strength near 1, a drawing with ten gluons counts as much as one with two, and the drawings are useless.

Kenneth Wilson found another way in 1974, and you already have all the pieces. {@code:path_integral} did without any drawings. It made time imaginary, so that the arrows became positive weights, and let a computer collect typical paths. Do the same with the gluon field. Cut space and time into a grid, and put a matrix on every link. The action is a sum over all the small squares, and counts for each how much colour turns when you go round it. Then let the computer collect typical fields.

What should it measure? We want the energy of a quark and an antiquark that sit still at a distance $R$. Let them sit there for a time $T$. On the grid, their histories are two long lines, and if you close them at both ends you get a rectangle with the sides $R$ and $T$. So carry a colour round this rectangle, compare it with how it started, and take the average over all the fields. Call this average $W$: 1 means that it always comes back as it left, and 0 that it comes back at random. In imaginary time, a state with the energy $V$ fades as $\e^{-VT}$. So

$$W(R,T) \approx \e^{-V(R)\,T} .$$

If you know how $W$ shrinks as the rectangle gets longer, you know the energy of the pair.

### Counting tiles

When the coupling is strong you can work out $W$ without a computer. The links are then nearly random, and a colour that is carried along random links comes back with nothing left on average. Only one thing helps. The weight of each field prefers squares round which the colour turns little. So each square ties its four links together a bit. One square alone gives $W=\beta/4$, for the simplest case with two colours. The number $\beta=4/g^2$ is small when the coupling is strong.

A larger loop survives only if its *whole inside* is covered with such squares, like a floor with tiles, because then each link inside is used by two neighbours, as in {@fig:tiles}, and only the rim is left. Each tile costs a factor of $\beta/4$. Take $\beta=1$. A loop of one square gives $\tfrac14=0.25$. A loop of 2 by 2 needs four tiles, and gives $\left(\tfrac14\right)^4=0.0039$.

{{fig looptiles wide | A quark and an antiquark at rest (left and right edge) for eight steps of time. The loop only survives if it is covered with tiles, and each tile costs the same factor. One step further apart always needs eight more tiles, whatever the distance was before.}}

Now read off the energy. Move the quarks one step further apart. This adds a column of $T$ tiles, so $W$ gets another factor of $\left(\tfrac14\right)^T$. Compare it with $\e^{-VT}$: the energy has grown by $\ln4=1.39$. Move them one more step, and it grows by 1.39 again. It does not matter how far apart they are already. **The energy grows in proportion to the distance, so the pull never gets weaker.**

Try this first in the simplest world where it can be watched: a flat one, with one direction of space and one of time, and with one phase on each link as in electricity.

{{widget lattice | A live gauge field, in two dimensions with one phase per link. Each square shows how far an arrow turns round it. Set the coupling, and watch how a loop's average falls with its area: the sign of confinement. | lattice-p | A simulated two-dimensional gauge field at weak and strong coupling (left, middle) and the average of loops of different sizes (right). At any coupling the average falls as the exponential of the loop's area. In two dimensions even electricity confines.}}

Set $g^2$ to 1. One square then gives 0.446, so four tiles should give $0.446^4=0.040$. Check that the point at the area 4 sits there, a little above the middle between 1/10 and 1/100. In this flat world the tile rule is exact at *every* coupling, since the field lines have only one direction to go and cannot spread. Even electric charges would be confined there.

In our world, field lines can spread, and electric charges are not confined. So whether quarks are is a real question. At strong coupling the tiles say yes. But the grid is something that we made up, and in the end its steps must become very small. By asymptotic freedom, the strength at small distance is *weak*, and there the rule of tiles is no longer valid. Is the pull still there?

Michael Creutz answered it in 1980 with a computer. The next listing does the same, for the group SU(2) with two colours, which behaves alike and is faster.

{{code lattice_su2.py | Confinement on your own computer}}

Start with the first row, $\beta=1$. A single square gives 0.2425, where the tiles say 0.25. The loop of 2 by 2 gives 0.0039, as the tiles say. In the last row, at $\beta=2.5$, the tiles would give $0.625^4=0.15$, and the program finds 0.26. The rule of tiles has failed.

The last column does not use it. It compares loops of different sizes, so that everything which belongs to their rims cancels, and what is left is the energy for one more step of distance. In the first row it is 1.31, close to our 1.39. It gets smaller as $\beta$ grows, but it is not zero. It has to get smaller, because the steps of the grid get shorter. A steady pull of 0.9 GeV per fm costs less energy over a shorter step.

### The energy of a pair

On a somewhat larger grid you can measure the energy at each distance:

{{fig potential wide | Computed here with SU(2) on a grid of 12 points in each direction: the energy of a quark and an antiquark at rest, against their distance. Close by, it looks like electricity. Further out, it climbs in a straight line, and does not level off.}}

From point to point, the energy rises by 0.18, 0.11, 0.07, 0.08 and 0.07. At first the steps get smaller, as they do for electricity. Then they stop getting smaller. For electricity the last step would be a fifteenth of the first. This is **confinement**.

To turn steps into metres, one measured number is needed. The pull between real quarks is about 0.9 GeV per fm, as we shall see in a moment. If you put that in, one step of this grid is 0.12 fm, and the last point is at 0.7 fm.

Why does the pull not fade? Look at the field lines. Those of electric charges spread out. At twice the distance from a charge they cover four times the area, so the field is four times weaker. The lines of colour do not spread. Since the gluon field carries colour, it pulls on itself, and between a quark and an antiquark it gathers into a tube.

{{fig tube wide | Field lines of electric charges (left) spread through all space. Between a quark and an antiquark (right), they are squeezed into a tube of constant width (a sketch). Longer tube, more energy, in proportion.}}

Every fm of tube looks like every other and holds the same energy. If you pull the ends one fm further apart, you must pay for one more fm of tube, and the price is always the same. (That is a picture and not a proof. Nobody has yet derived the tube from {@eq:ym} with pen and paper. The computer finds it.)

In the next figure, the two parts of the energy are put together: one that goes as $1/r$, as for electricity, and one that grows with the length of the tube. Start very close, at 0.1 fm, and increase the distance. Where does the pull stop changing?

{{widget pull | A quark and an antiquark. Choose their distance. Right: the energy of the pair, and for comparison a force that goes as 1/r² only. Let the tube snap, and pull again. | pull-p | A model of the energy of a quark and an antiquark: −(4/3)αₛħc/r with a fixed strength of 0.3, plus 0.9 GeV for each fm. Above: the pair at 0.3 and at 1 fm, and what is left after the tube has snapped. Below: the energy against the distance.}}

At 0.1 fm the pull is 8.8 GeV per fm, and nearly all of it is of the electric kind. At 0.3 fm it is 1.8. From about 1 fm it stays close to 0.9, however far you go. That is the weight of some fifteen tonnes, on a single quark.

::: cards
Q: How do you read the energy of a quark pair from a loop on the grid?
A: A loop with sides R (space) and T (time) has the average e^(−V(R)T).
Q: At strong coupling, why does the average of a loop fall with its area?
A: The whole inside must be covered with squares, and each costs the same factor.
Q: What does "confinement" mean, and what is the evidence from lattice calculations?
A: Quarks and gluons are never seen alone. The energy of a quark–antiquark pair rises in proportion to their distance.
Q: How strongly do a quark and an antiquark pull on each other at 1 fm?
A: With about 0.9 GeV per fm, the weight of some fifteen tonnes. The pull does not get weaker with distance.
:::

### The tube in the table of masses

You do not need a computer to find the 0.9. It can be read off from particles that have been known for decades.

Imagine a meson as a tube with a light quark at each end, whirling round so fast that the ends move at almost the speed of light. Now take one that is twice as long. It has twice the energy. How much spin does it have? Spin is momentum times distance from the middle. Twice the energy means twice the momentum, and all distances are doubled too, so the spin is *four* times as large. **The spin should grow as the square of the mass.**

Test it on a family of mesons made of the same quarks:

| Meson | Mass (GeV) | Mass squared | Spin |
|---|---|---|---|
| ρ(770) | 0.775 | 0.60 | 1 |
| a₂(1320) | 1.318 | 1.74 | 2 |
| ρ₃(1690) | 1.689 | 2.85 | 3 |
| a₄(1970) | 1.967 | 3.87 | 4 |

Each unit of spin costs about the same: 1.14, 1.11 and 1.02 GeV². The masses themselves show no such pattern.

{{fig regge wide | Mesons made of the same quarks, spinning faster and faster. Spin against mass squared gives a straight line, as for a spinning tube whose energy is proportional to its length. The slope gives the pull: 0.9 GeV per fm. Masses from the Particle Data Group, 2026.}}

The slope of the line depends only on the energy that the tube holds per length. It gives 0.9 GeV per fm.

::: math A whirling tube
Let the tube have the energy $\sigma$ per length at rest, and the half-length $\ell$, with its ends at the speed of light. A piece at the distance $r$ from the middle moves with $v=r/\ell$, so its energy is stretched by $1/\sqrt{1-r^2/\ell^2}$. With $c=1$,

$$E = 2\int_0^\ell\frac{\sigma\,\dd r}{\sqrt{1-r^2/\ell^2}} = \pi\sigma\ell,$$

$$J = 2\int_0^\ell\frac{\sigma\,r\,(r/\ell)\,\dd r}{\sqrt{1-r^2/\ell^2}} = \tfrac{\pi}{2}\,\sigma\ell^2 .$$

Eliminate $\ell$:

$$J = \frac{E^2}{2\pi\sigma}.$$

The slope in the figure is 0.92 per GeV², so $\sigma=1/(2\pi\times0.92)=0.17$ GeV², and division by $\hbar c=0.197$ GeV fm gives 0.9 GeV per fm. The line does not pass through zero, because the ends of a real tube are quarks with a spin of their own, and the whole thing obeys quantum rules.
:::

### When the tube snaps

If you pull hard enough, can you not get a quark out after all? The energy in the tube grows as you pull. At some length it is enough to make a new quark and a new antiquark. Then the tube snaps. The new antiquark sits on the end that belongs to your quark, and the new quark on the other end. You wanted a quark, and you have two mesons. It is like cutting a magnet in half to get a north pole by itself.

Press the button in {@fig:pull} to allow this, and pull again. The energy now levels off at 1.25 fm, the value found by a calculation that had quarks on its grid, somewhat heavier than the real ones. So the straight line that climbs for ever belongs to a world without light quarks. In ours no tube gets much longer than a proton is wide. But a lone quark does not appear in either.

In a collision the same thing happens many times over. A quark that is knocked out at high speed drags a tube behind it, which snaps again and again. What arrives is a spray of mesons and baryons, all flying in roughly the direction of the quark. This is the **jet** that we met above.

{{fig jets wide | A quark and an antiquark fly apart (time runs upwards). The tube between them snaps into shorter pieces, which come out as ordinary particles in two narrow sprays. You can see the quarks' directions, but never a quark. A sketch, with random breaks.}}

### What leaks out

Two debts from {@ch:forces} can be paid now. A force whose carrier has no mass should reach for ever. Gluons have no mass, so why do we not feel the strong force across a room? Because the rule was about carriers that can travel freely. A gluon has colour, so it is as trapped as a quark is. Only white things can go far.

And what holds the protons and neutrons in a nucleus together, if they are all white? When two of them touch, a quark can cross from one to the other, provided that another one crosses back. A quark that goes back looks like an antiquark that comes along. So what passes between them is a quark with an antiquark, which is a white meson. The lightest meson reaches furthest. It is the pion, with 140 MeV and a reach of 1.4 fm. The force between protons is what leaks out of the strong force, much as the weak attraction between two neutral atoms is what leaks out of electricity.

::: key
Close together, quarks are nearly free. Pulled apart, they are tied by a tube that does not weaken. Both come from one fact: gluons carry colour.
:::

::: cards
Q: In a family of mesons made of the same quarks, how does the spin depend on the mass?
A: It grows in proportion to the mass squared, as for a whirling tube with a fixed energy per length.
Q: Why can you not pull a quark out by brute force?
A: The energy in the tube makes a new quark and antiquark. The tube snaps, and you get two mesons.
Q: What is a jet?
A: A spray of particles along the direction of an energetic quark or gluon, made as its colour tube snaps again and again.
Q: Gluons have no mass. Why does the strong force not reach across a room?
A: Gluons have colour and are confined. Only white particles travel far, and the lightest of those is the pion, with a reach of 1.4 fm.
:::

## Where your weight comes from

The last of the three puzzles is the mass. A proton has 938 MeV. It contains two up quarks and one down quark, whose masses are 2.16 and 4.70 MeV. Together that is $2\times2.16+4.70=9.0$ MeV, or 1%.

The rest must be energy, and we can estimate it as we did for the hydrogen atom in {@ch:quantum}. There are two costs, and they pull in opposite directions.

- **Being squeezed.** By {@eq:uncertainty}, a quark that is kept inside a size $R$ has a momentum of about $\hbar/R$. The quarks are so light that they move at almost the speed of light, and then the energy is the momentum times $c$. For three quarks that is about $3\hbar c/R$.
- **Being held.** The tubes between the quarks cost 0.9 GeV per fm. Let their length be about $R$.

A large proton costs too much tube, and a small one too much motion:

| Size $R$ | Motion | Tubes | Total |
|---|---|---|---|
| 0.4 fm | 1,480 MeV | 360 MeV | 1,840 MeV |
| 0.8 fm | 740 MeV | 720 MeV | 1,460 MeV |
| 1.6 fm | 370 MeV | 1,440 MeV | 1,810 MeV |

The best compromise is near 0.8 fm, which is the measured size. The energy there is half as much again as the real 938 MeV. That is no surprise for so rough an estimate, which also leaves out the attraction at short distance. But it has the right order, and *the masses of the quarks do not appear in it at all*.

{{fig masspie | The mass of the proton. The masses of its three quarks, which come from the Higgs field, are only 1% of it. The rest is energy of motion and of the gluon field.}}

If the masses of these three quarks were zero, a proton would weigh nearly as much as now. **About 99% of the mass of everything you can touch is energy**, $m=E/c^2$ in its purest form.^[Pairs of quarks and antiquarks also come and go in a proton. If you count what the masses of all of them contribute, strange ones included, a calculation of 2018 gives 9%.] In {@ch:spacetime}, two lumps collided and stuck, and the new lump was heavier than the two, because their motion was now inside it. A proton is the extreme case. Nearly all of it is motion and field, locked up.

Is this more than a story? The computer method of the last section can do it properly. In 2008 a group published a calculation with light quarks on fine grids. They put in three measured masses: those of the pion and of two particles with strange quarks, the kaon and the Ξ. Out came the masses of the proton and eight others. For the proton they found 936 MeV, with an uncertainty of about 33.

::: cards
Q: Where does most of the proton's mass come from?
A: The energy of moving quarks and of the gluon field. The masses of its three quarks give about 1%.
Q: What decides the size of a proton?
A: A compromise: squeezed quarks have more energy of motion, and a larger proton needs more tube.
Q: What sets the scale of the proton's mass, if QCD's coupling is a pure number?
A: The energy at which the running coupling becomes strong, Λ_QCD, a few hundred MeV.
:::

## What is the mass of this field?

It looks as if the freedom to choose could explain every force. Take one arrow, and you get electricity. Take three, and you get the strong force. The weak force turns an electron into a neutrino and an up quark into a down quark. So there seem to be *two* names that you should be free to choose, and the theory of Yang and Mills for two is SU(2).

But there is an objection, and it is as old as the theory. In February 1954 Yang gave a talk about it in Princeton. Wolfgang Pauli was in the audience, and had tried the same idea before. Yang had just written the new field on the blackboard when Pauli asked: "What is the mass of this field?" Yang said that they did not know. Pauli asked again, and was not satisfied.

It was the right question. The freedom to choose forbids a mass for the carriers, as it did for the photon. For gluons this turned out to do no harm, since they are locked up and nobody expects to feel them from far away. But the carriers of the weak force are not locked up. The W has been seen, and its mass is 80 GeV, 86 times that of a proton. The rule says that it must have none. Either the idea is wrong for the weak force, or something hides the rule from us. {@ch:higgs} finds out which.

::: problems
P: Use {@eq:asym} with $b_0=11-\tfrac23\cdot5$ to get $\alpha_s$ at 1 TeV from 0.118 at 91.2 GeV. Compare with the listing in {@ch:loops}.
S: $b_0=7.67$, $\ln(1000/91.2) = 2.395$. $1/\alpha_s = 8.47+\tfrac{7.67}{6.283}\times2.395 = 11.40$, so $\alpha_s=0.0877$. The listing, with two loops and the top quark, gives 0.088.
P: How many kinds of quarks would it take to destroy asymptotic freedom?
S: $11-\tfrac23n_f<0$ needs $n_f>16.5$, so 17. We know of six.
P: Carry a *blue* quark round the square of the table, with quarter turns. The turn to the right takes red to green and green to minus red. The turn up takes green to blue and blue to minus green. What comes back?
S: Right: blue is left alone. Up: blue becomes minus green. Left, the first turn backwards, takes green to red, so minus green becomes minus red. Down leaves red alone. The quark comes back as minus red. Its length is still 1, as it must be.
P: Suppose the strong coupling at the mass of the Z were 0.112 and not 0.118. Roughly how would the mass of the proton change? (Use steps of 0.85 for each doubling.)
S: $1/\alpha_s$ would be 8.93, which is 0.45 more. That is $0.45/0.85=0.54$ of a doubling more until zero, so $\Lambda_{\text{QCD}}$ would be lower by a factor of $2^{0.54}=1.45$. The proton gets nearly all its mass from this scale, so it would be about 30% lighter. A change of 5% in the strength has done this.
P: In the listing, take the row with $\beta=1.6$. What does the rule of tiles predict for $W(2,2)$ and for the energy of one more step? Compare.
S: Each tile costs $1.6/4=0.4$. Four tiles give $0.4^4=0.0256$, and the program finds 0.0239. One more step costs $-\ln0.4=0.92$, and the program finds 0.90. The rule still works well here. At $\beta=2.5$ it would give $-\ln0.625=0.47$, against 0.21.
P: The tube holds 0.9 GeV per fm. How far can you stretch a quark pair before it can pay for two new light quarks inside mesons, say 0.6 GeV?
S: About 0.7 fm of extra length. So a tube never gets much longer than a proton is wide.
P: Express the pull of 0.9 GeV/fm in newtons and in tonnes.
S: $0.9\times1.602\times10^{-10}\ \text{J}/10^{-15}\ \text{m} = 1.4\times10^5$ N, the weight of about 15 tonnes, on one particle.
P: Use the rough estimate of the text, $E(R)=3\hbar c/R+\sigma R$ with $\sigma=0.9$ GeV per fm, to find the best size and the energy exactly.
S: The slope is zero where $3\hbar c/R^2=\sigma$, so $R=\sqrt{3\hbar c/\sigma}=\sqrt{0.592/0.9}=0.81$ fm. Both costs are then equal, and $E=2\sigma R=1.46$ GeV. If $\sigma$ were four times larger, the proton would be half as large and twice as heavy.
:::
