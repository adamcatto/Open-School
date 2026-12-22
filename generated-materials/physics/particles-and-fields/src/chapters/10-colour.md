---
id: colour
n: 10
part: Gauge theory
title: Colour
lede: Replace the electron's one arrow by three, and let every point choose its own axes. The carriers now carry charge themselves, and quarks can never be alone.
---

In {@ch:gauge} the free choice at each point was an angle. In 1954 Chen Ning Yang and Robert Mills asked: what if the choice is *richer*? What if what you may reset at each point is not the zero of a dial, but the directions of a whole set of axes?

They had the wrong application in mind, and a carrier without mass that nobody had seen. It took twenty years to find out that they had written down both nuclear forces.

## Three arrows

A quark has three amplitudes at each point, one each for **red**, **green** and **blue**. The names are only names. Nothing is tinted. The three form one arrow with three complex components, and which direction is called "red" is up to you, separately at each point:

$$\begin{gathered}\psi(x) = \begin{pmatrix}\psi_r\\\psi_g\\\psi_b\end{pmatrix}\ \to\ U(x)\,\psi(x)\\[3pt] U^\dagger U=1,\ \det U=1.\end{gathered}$$ {#eq:su3}

Such $3\times3$ matrices form the set **SU(3)**. As for the electron, comparing neighbours needs a link, but now the link is itself a matrix that says how the axes here are turned relative to those next door. A small turn is a sum of eight basic ones, so there are **eight carriers, the gluons**. The theory is called **quantum chromodynamics**, or QCD.

One thing is new, and everything follows from it.

{{fig order wide | Turn a book about one axis and then another. In the other order, it ends up differently. Turns of a dial never do this. Turns of three axes do, and so do turns of colour.}}

**The order matters.** When you go round a small square, the turns along the sides do not cancel even if all links are alike. So the field strength has an extra piece:

$$\begin{gathered}F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu - \i g\,[A_\mu, A_\nu]\\[3pt] [A,B] = AB-BA.\end{gathered}$$ {#eq:ym}

The Lagrangian is $F^2$, as before. But now $F^2$ contains three and four powers of $A$. By the rules of {@ch:forces} those are corners where *gluons meet gluons*. **The carriers of the force carry its charge.** Light passes through light. Gluons do not pass through gluons.

{{fig vertices wide | The corners of QCD. Left: a quark changes colour by giving off a gluon. A gluon carries a colour and an anticolour. Middle and right: gluons meet each other directly. Electricity has nothing like it.}}

::: math Yang–Mills theory in one box
Write $A_\mu = A^a_\mu T^a$, with matrices $T^a$ that obey $[T^a,T^b] = \i f^{abc}T^c$ and are scaled so that $\operatorname{tr}T^aT^b=\tfrac12\delta^{ab}$. The numbers $f^{abc}$ define the group. For SU(2), $T^a=\sigma_a/2$ and $f^{abc}=\epsilon^{abc}$, the rule of rotations from {@ch:dirac}. Then

$$D_\mu = \partial_\mu-\i gA_\mu,$$

$$A_\mu\to UA_\mu U^\dagger+\frac{\i}{g}\,U\,\partial_\mu U^\dagger,$$

$$F_{\mu\nu}=\frac{\i}{g}[D_\mu,D_\nu]\to UF_{\mu\nu}U^\dagger .$$

Since $F$ now turns with $U$, only the trace is the same for everyone:

$$\mathcal L = -\tfrac12\operatorname{tr}F_{\mu\nu}F^{\mu\nu}+\sum_{\text{quarks}}\bar\psi(\i\gamma^\mu D_\mu-m)\psi,$$

$$F^a_{\mu\nu}=\partial_\mu A^a_\nu-\partial_\nu A^a_\mu+gf^{abc}A^b_\mu A^c_\nu .$$

There is one coupling $g$ for all corners. The strength of the gluons' own corners is not free: symmetry ties it to that of the quarks.
:::

{{code su3.py | Eight gluons and the pull between colours}}

The last lines answer a practical question: which combinations of quarks attract? A quark and an antiquark in the balanced state "red–antired plus green–antigreen plus blue–antiblue" attract most strongly. That state has no colour at all. It is called **white**. Three quarks, one of each colour, are white too. **All particles ever seen by themselves are white**: a quark with an antiquark (**mesons**, like the pion), three quarks (**baryons**, like the proton), and a few rarer combinations.

::: cards
Q: What is new in a gauge theory where the order of turns matters?
A: The carriers carry the charge themselves, so they interact with each other.
Q: How many gluons are there, and why?
A: Eight: the number of independent small turns in SU(3), the 3×3 matrices with U†U = 1 and determinant 1.
Q: What combinations of quarks are found as free particles?
A: Only white (colourless) ones: quark–antiquark, three quarks, and rarer combinations.
:::

## Weak when close

In {@ch:loops}, the vacuum hid the electron's charge, and in {@code:running} the strong force did the opposite. Here is why. Quark loops hide colour, just as electron loops hide charge. But gluon loops exist too, and because gluons have spin 1 and colour, they act like little magnets that *line up with* the field, and strengthen it at a distance. The gluons win:

$$\begin{gathered}\frac{1}{\alpha_s(Q)} = \frac{1}{\alpha_s(\mu)} + \frac{b_0}{2\pi}\ln\frac{Q}{\mu}\\[3pt] b_0 = 11-\tfrac23n_f,\end{gathered}$$ {#eq:asym}

where $n_f\le6$ is the number of kinds of quarks light enough to take part, so $b_0>0$. As $Q$ grows, $\alpha_s$ shrinks. This is **asymptotic freedom**, found in 1973 by David Gross and Frank Wilczek, and by David Politzer.

{{fig asym wide | The strong coupling against energy, from the two-loop equation, fixed at the Z boson's mass. At high energy quarks are nearly free. Towards 0.3 GeV, the curve shoots up and the calculation can no longer be trusted. This is where protons live.}}

::: math Where 11 comes from
A particle of helicity $h$ (its spin along its flight) affects the running in two ways. It *orbits* in the field, which hides charge, as in any material that opposes a field. And its spin is a *magnet*, which lines up and strengthens it. For each state, the sum is proportional to

$$(-1)^F\left(\tfrac1{12}-h^2\right),$$

where $(-1)^F=-1$ for fermions, whose zero-point energy counts with the opposite sign. With the group factors (3 for gluons, $\tfrac12$ for each kind of quark), and $b_0 = -2\sum(-1)^F\,T\,(\tfrac1{12}-h^2)$:

- Gluon, two helicities with $h=\pm1$: $-2\cdot3\cdot2\cdot(\tfrac1{12}-1) = +11$.
- Quark, four states (particle and antiparticle, each $h=\pm\tfrac12$): $+2\cdot\tfrac12\cdot4\cdot(\tfrac1{12}-\tfrac14) = -\tfrac23$.

So $b_0=11-\tfrac23n_f$. The famous sign is a contest between spin 1 and everything else.
:::

{@eq:asym} also hides a surprise. The coupling is not really a number that one can choose, since it is different at every energy. What nature has chosen is the *energy at which it gets strong*:

$$\Lambda_{\text{QCD}} = Q\,\exp\!\left(-\frac{2\pi}{b_0\,\alpha_s(Q)}\right),$$ {#eq:lambda}

a few hundred MeV.

A theory whose only input was a pure number has produced a scale. And that scale, not the Higgs field, sets the size and mass of protons.

## Never alone

At distances of about 1 fm, $\alpha_s$ is no longer small. A diagram with ten gluons counts as much as one with two, and perturbation theory is useless. We need another way.

Kenneth Wilson found it in 1974, and you already have all the pieces. Cut spacetime into a grid. Put a matrix on every link. The action is the sum over all small squares of "how much does colour turn round it?". Then make time imaginary and draw random fields by computer, as you drew random paths in {@code:path_integral}. Michael Creutz did it in 1980. The next listing does the same, for the two-colour group SU(2), which behaves alike and is faster.

{{code lattice_su2.py | Confinement on your own computer}}

The parameter $\beta=4/g^2$ is large when the coupling is weak. The last column is the pull between a quark and an antiquark, in units set by the grid. It is not zero. And it falls as $\beta$ rises, because the grid gets finer. On a somewhat larger grid you can measure the energy at each distance:

{{fig potential wide | Computed here with SU(2) on a grid of 12 points in each direction: the energy of a quark and an antiquark at rest, against their distance. Close by, it looks like electricity. Further out, it climbs in a straight line, and does not level off.}}

The energy rises in a straight line, so the pull does not weaken with distance. **It takes the same force to separate two quarks at 1 metre as at 1 femtometre.** The field lines, since gluons attract each other, bunch into a tube instead of spreading.

{{fig tube wide | Field lines of electric charges (left) spread through all space. Between a quark and an antiquark (right), they are squeezed into a tube of constant width (a sketch). Longer tube, more energy, in proportion.}}

This is **confinement**. In the real world the pull is about 0.9 GeV per fm, the weight of some fifteen tonnes. And you can read it off from particle masses, with no computer.

{{fig regge wide | Mesons made of the same quarks, spinning faster and faster. Spin against mass squared gives a straight line, as for a spinning tube whose energy is proportional to its length. The slope gives the pull: 0.9 GeV per fm. Masses from the Particle Data Group, 2026.}}

So what if you pull anyway? The energy in the tube grows until it is enough to make a new quark and antiquark. The tube snaps, and each new end sits on a new particle. In a collision, a quark that is knocked out at high speed drags a tube that snaps again and again, and arrives as a spray of mesons and baryons along its direction: a **jet**.

{{fig jets wide | A quark and an antiquark fly apart (time runs upwards). The tube between them snaps into shorter pieces, which come out as ordinary particles in two narrow sprays. You can see the quarks' directions, but never a quark. A sketch, with random breaks.}}

::: key
Close together, quarks are nearly free. Pulled apart, they are tied by a tube that does not weaken. Both come from one fact: gluons carry colour.
:::

::: cards
Q: What is asymptotic freedom?
A: The strong coupling shrinks as the energy rises (or the distance falls), because gluon loops strengthen colour at a distance more than quark loops hide it.
Q: What does "confinement" mean, and what is the evidence from lattice calculations?
A: Quarks and gluons are never seen alone. The energy of a quark–antiquark pair rises in proportion to their distance.
Q: What is a jet?
A: A spray of particles along the direction of an energetic quark or gluon, made as its colour tube snaps again and again.
:::

{{widget lattice | A live gauge field, in two dimensions with one phase per link. Each square shows how far an arrow turns round it. Set the coupling, and watch how a loop's average falls with its area: the sign of confinement. | lattice-p | A simulated two-dimensional gauge field at weak and strong coupling (left, middle) and the average of loops of different sizes (right). At any coupling the average falls as the exponential of the loop's area. In two dimensions even electricity confines.}}

## Where your weight comes from

Squeeze three light quarks into a ball of 1 fm. By {@eq:uncertainty}, each has a momentum of a few hundred MeV. Add the energy of the gluon field. The total, divided by $c^2$, is the mass of the proton.

{{fig masspie | The mass of the proton. The masses of its three quarks, which come from the Higgs field, are only 1% of it. The rest is energy of motion and of the gluon field.}}

The quarks' own masses, $2\times2.16+4.70 = 9.0$ MeV, are 1% of 938. If they were zero, protons would weigh nearly as much as now. **About 99% of the mass of everything you can touch is energy**, $m=E/c^2$ in its purest form.

This is not only a story. Large lattice calculations with real quarks reproduce the masses of the proton and a dozen other particles to within a few percent, from a handful of inputs.

::: cards
Q: Where does most of the proton's mass come from?
A: The energy of moving quarks and of the gluon field. The quark masses give about 1%.
Q: What sets the scale of the proton's mass, if QCD's coupling is a pure number?
A: The energy at which the running coupling becomes strong, Λ_QCD, a few hundred MeV.
:::

::: problems
P: Use {@eq:asym} with $b_0=11-\tfrac23\cdot5$ to get $\alpha_s$ at 1 TeV from 0.118 at 91.2 GeV. Compare with the listing in {@ch:loops}.
S: $b_0=7.67$, $\ln(1000/91.2) = 2.395$. $1/\alpha_s = 8.47+\tfrac{7.67}{6.283}\times2.395 = 11.40$, so $\alpha_s=0.0877$. The listing, with two loops and the top quark, gives 0.088.
P: How many kinds of quarks would it take to destroy asymptotic freedom?
S: $11-\tfrac23n_f<0$ needs $n_f>16.5$, so 17. We know of six.
P: The tube holds 0.9 GeV per fm. How far can you stretch a quark pair before it can pay for two new light quarks inside mesons, say 0.6 GeV?
S: About 0.7 fm of extra length. So a tube never gets much longer than a proton is wide.
P: Express the pull of 0.9 GeV/fm in newtons and in tonnes.
S: $0.9\times1.602\times10^{-10}\ \text{J}/10^{-15}\ \text{m} = 1.4\times10^5$ N, the weight of about 15 tonnes, on one particle.
P: In the listing, at strong coupling, $W(1,1)\approx\beta/4$. Argue that larger loops then fall as $(\beta/4)^{\text{area}}$, and what this means.
S: For small $\beta$ the links are nearly random, and any product of random matrices averages to zero. To get something, each link of the loop must be paired with squares from the action, and these must tile the whole area. Each tile costs a factor $\beta/4$. So $W = \e^{-\sigma\cdot\text{area}}$ with $\sigma=-\ln(\beta/4)$. A loop of $R\times T$ measures $\e^{-V(R)T}$, so $V(R)=\sigma R$: a straight line. Confinement is *obvious* at strong coupling. The hard question, answered by computer and not yet by proof, is that it survives as the grid gets fine.
:::
