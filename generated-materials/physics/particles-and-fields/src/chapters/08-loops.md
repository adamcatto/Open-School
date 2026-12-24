---
id: loops
n: 8
part: Fields
title: Loops, and why strengths change
lede: Drawings with closed loops give infinite sums, until you ask only what can be measured. Then they predict that the strength of a force depends on how closely you look, and give the most precise number in physics.
---

Dirac's equation says how strong a magnet an electron is. The number is called $g$, and it comes out as exactly 2. Experiment says 2.00232. The gap is about one part in a thousand, and it is real. So something is missing, and we know where to look. {@ch:dirac} calculated with the simplest drawings only. {@ch:forces} said that there are others, with more photons, that each count for a little, and that some of them contain a closed **loop**.

This chapter works out what the loops do. The first result is alarming: the sum for a loop is infinite. When physicists met this in the 1930s, many took it as a sign that the whole theory was wrong. It was not. The infinity shows that we asked for something that nobody can measure. If you ask only for what can be measured, the loops give the missing 0.00232. They also say that the strength of electricity is not a constant. And they explain something that we have been relying on all along: why you can do physics without knowing what goes on at the smallest distances.

## A sum without an end

Why is a loop different from other drawings? Look at the left one.

{{fig loops wide | The three basic loops of electricity. Left: a photon turns into an electron and a positron, which turn back into a photon. Middle: an electron gives off a photon and takes it back. Right: a photon crosses from one side of a corner to the other. The momentum k round each loop can take any value.}}

A photon comes in from the left, with a momentum of 10, say. At the first corner it turns into an electron and a positron. Momentum is conserved there, so the two must have 10 together. They could have 4 and 6. They could also have 1,000 and −990, since at the second corner they join again and give back the 10. Nothing outside the loop tells you which it was. The same goes for the energy. So by the rules for drawings you have to add the arrows for *all* values of the momentum and energy $k$ that runs round the loop.

Does such a sum have a limit? That depends on how fast the arrows shrink as $k$ grows. Take the right-hand drawing, and compare all the values of $k$ near some size with all those near twice that size.

- **There are 16 times as many.** Momentum has three directions, and energy is a fourth. If you double the size of a box in four directions, it holds $2\times2\times2\times2=16$ times as much.
- **Each counts for 16 times less.** The loop has three lines. A photon's line is worth $1/k^2$ when $k$ is large, so doubling $k$ makes it 4 times smaller. An electron's line is worth only $1/k$, because Dirac's equation is a kind of square root, so each of the two gets 2 times smaller. Together that is $4\times2\times2=16$.

The two cancel. So the values of $k$ from 1 to 2 add a certain amount. Those from 2 to 4 add the same amount again, those from 4 to 8 the same again, and so on. The steps never get smaller. If there is no largest $k$, there is no end to the sum, and it is infinite.^[The middle loop has a line less, and by this count its sum should grow even faster. So should the left one, with only two electron lines. In both, most of the sum cancels, and what is left again grows by equal steps.]

This has to do with small distances. A wave with a large $k$ has a short wavelength. The sum has no end because waves of every length take part, down to the very shortest, and we have assumed that there is no shortest one.

But notice how *gently* it grows. Start at the mass of the electron and go up to $10^{19}$ GeV, the energy at which gravity can no longer be ignored and nobody knows what the laws are. That is a factor of $2\times10^{22}$, but it takes only 74 doublings. So there are 74 equal steps, and each is small, because the drawing has two extra corners and so carries a factor $\alpha=1/137$. The sum is infinite only if you go on for ever. If you stop anywhere at all, it is quite small.

The function that counts doublings is the logarithm: $\ln x$ grows by $0.69$ each time that $x$ doubles. Whenever you see a logarithm in this chapter, read it as "the number of doublings".

::: cards
Q: Why does a loop in a drawing call for a sum over all momenta?
A: The momentum running round the loop is not fixed by the particles outside.
Q: Why does the sum for a loop have no limit?
A: Each doubling of the momentum k brings 16 times as many values, each worth 16 times less. So every doubling adds the same amount.
Q: How does a sum grow if every doubling of the cutoff adds the same amount?
A: Like a logarithm.
:::

## Admit what you do not know

We added up waves far shorter than any that has ever been tested. That was careless. We *do not know* what happens at a distance of $10^{-30}$ m. There may be new particles there, or space itself may be different.

So let us be honest, and stop the sum at some large energy $\Lambda$, called the **cutoff**. Everything beyond it is left out, and we say so. Now the sum is finite, but it depends on $\Lambda$, a number that we made up. How much does that matter?

Take the left loop. It changes how strongly two charges feel each other, because the photon between them can make this detour on its way. Let $\alpha_{\text{bare}}$ be the strength that you put into the theory, the number that stands at each corner. Then the strength that comes out, between electrons that hardly disturb each other, is

$$\frac{1}{\alpha_{\text{seen}}} = \frac{1}{\alpha_{\text{bare}}} + \frac{2}{3\pi}\ln\frac{\Lambda}{m}.$$ {#eq:bare}

Here $m$ is the mass of the electron. The formula is written for $1/\alpha$, which is 137 for the strength that we know, so a *larger* number means a *weaker* force. The factor $2/3\pi=0.21$ comes out of the sum, and a box below shows how. Each doubling of the cutoff adds $0.21\times0.69=0.147$ to $1/\alpha$.

Now try to use it. Suppose you put in 126 at the cutoff $10^6$ GeV. There are 31 doublings from $m$ to there, so at rest you get $126+31\times0.147=130.5$. Somebody else puts in the same 126, but at the cutoff $10^{16}$ GeV. There are 64 doublings, and they get 135.4. The two disagree, and neither has the measured value, 137.04.

But where did the 126 come from? Nobody has measured it. It is the strength at the energy where you stopped, and no experiment has ever been there. The only thing that has been measured is what comes *out*. So each of the two should choose the number to put in so that 137.04 comes out. The first then needs 132.50, and the second 127.61.

Is anything left to predict? Yes: the strength at any *other* energy. Try it in the figure. Set a cutoff, and move the lower slider until the line passes through the measured point. Note the value at 10 GeV. Then choose a very different cutoff and tune it again. Before you do: will the value at 10 GeV be the same?

{{widget cutoff | Choose where the sum stops, and the strength that you put in there. The line shows what comes out at lower energies. | cutoff-p | Two cutoffs. Left: with the same number put in, they give different strengths, and both are wrong. Right: each is tuned so that the measured strength comes out at rest. Now the lines agree at every energy that both cover. (Only the electron's loop is included.)}}

It is the same, 134.94, whatever cutoff you take. The number that you put in has to change with the cutoff, and what comes out does not.

Imagine a pole that stands in a muddy lake. You cannot see the bottom, and you do not know how deep it is. But the marks on the pole that stick out of the water can be compared with one another, and for that the depth does not matter. Here the bottom is the smallest distance, and the marks are experiments.

To see it in a formula, we need the strength at an energy $Q$ well above $m$. For a probe with the energy $Q$, only the part of the sum from $Q$ to $\Lambda$ counts. (The next section shows why.) So put $Q$ in place of $m$ in {@eq:bare}. Then subtract the two equations. The bare strength and the cutoff both drop out:

$$\frac{1}{\alpha(Q)} = \frac{1}{\alpha(m)} - \frac{2}{3\pi}\ln\frac{Q}{m}.$$ {#eq:runem}

Everything in this equation can be measured. Check it at 10 GeV, which is 14.3 doublings above the mass of the electron: $137.04-14.3\times0.147=134.94$.

This is called **renormalisation**: write your predictions in terms of things that you have measured, and what you do not know drops out.

Is that cheating? It is fair to ask, and people did. We have given something up. The theory cannot tell us why $\alpha$ is 1/137 at rest. That number has to be measured. What makes the method worth having is that the list of such numbers is short. In the theory of electrons and photons it holds two: the strength, and the mass of the electron, which the middle loop changes in the same way. Every other infinity, in every drawing with any number of loops, goes away once these two are measured. So two measurements buy an endless number of predictions. Why the list is so short is a question for the end of this chapter.

::: math Where 2/3π comes from
Feynman's trick joins the two electron lines of the left loop into one. A number $x$ between 0 and 1 says what share each line gets. After that, the sum over $k$ is the same for every $x$, and all that depends on $Q$ is the energy below which the steps fade out. It is $\sqrt D$, with

$$D = m^2 + x(1-x)\,Q^2 .$$

With the factors from the spins, which give the weight $x(1-x)$, the result is

$$\frac1{\alpha(Q)} = \frac1{\alpha_{\text{bare}}} + \frac2\pi\int_0^1\! x(1-x)\,\ln\frac{\Lambda^2}{D}\,\dd x .$$

At $Q=0$ we have $D=m^2$. Since $\int_0^1 x(1-x)\,\dd x=\tfrac16$, the last term is $\tfrac{1}{3\pi}\ln(\Lambda^2/m^2)$, which is {@eq:bare}. (Different ways to stop the sum change $\alpha_{\text{bare}}$ a little, and nothing else.) Now subtract:

$$\frac1{\alpha(Q)} = \frac1{\alpha(0)} - \frac2\pi\int_0^1\! x(1-x)\,\ln\frac{D}{m^2}\,\dd x .$$

For $Q\gg m$ the integral can be done, and gives

$$\frac1{\alpha(Q)} = \frac1{\alpha(0)} - \frac2{3\pi}\left(\ln\frac Qm-\frac56\right).$$

{@eq:runem} leaves out the $\tfrac56$. It says that the effect sets in slowly, a little above the mass. It adds only 0.18 to $1/\alpha$, and the program below includes it.
:::

::: key
What happens at very small distances does not have to be known. Seen from further away, it only changes a few numbers, and those can be measured.
:::

::: cards
Q: What is a cutoff?
A: The energy at which you stop the sum over a loop, because you do not know the laws beyond it.
Q: What is renormalisation?
A: Writing predictions in terms of measured quantities, so that the unknown physics at very small distances drops out.
Q: Two people use different cutoffs in the theory of electrons and photons. What must differ between them, and what must agree?
A: The bare strength (and bare mass) that they put in differs. All predictions for measurable things agree.
:::

## The charge that grows

By {@eq:runem}, $1/\alpha$ falls as $Q$ rises. So the closer you look at an electron, the stronger its charge. That is strange. Where should extra charge come from?

Water does something similar. Drop a charged grain into it. A water molecule has no charge as a whole, but one end is a little positive and the other a little negative. If the grain is negative, the molecules around it turn their positive ends towards it. From outside, those positive ends hide much of the grain's charge. In water, the force between two charges is about 80 times weaker than in empty space, which is one reason why salt dissolves. But if you could get closer to the grain than the size of a molecule, there would be nothing in between, and you would feel the full charge.

The vacuum does the same, and the left loop is how. The photon field near a charge disturbs the electron field. That field can answer by moving a little negative charge away and a little positive charge closer, as if there were pairs of electrons and positrons that turn towards the charge. (They are not particles that you could catch. Like the photon between two electrons, they are a disturbance that never reaches a detector.)

{{fig screen wide | Left: pairs in the vacuum turn towards a charge and hide part of it (a sketch, hugely exaggerated). The ring marks how much you see from a certain distance. Right: the strength of electricity against the energy at which it is probed, from the loops of electron, muon and tau alone. Each particle joins in only above its own mass.}}

Count the charges inside the dashed ring. What you feel from outside depends on the total charge within your distance. A pair that lies wholly inside the ring adds nothing, since its plus and its minus cancel. But the ring cuts through some pairs, and because they have turned, it is always the plus that is inside. In the sketch there are 13 plus and 7 minus inside, if you go by their centres. So the ring holds 6 more plus than minus, and they hide part of the charge in the middle.

In the real vacuum, there are pairs of every size. That is the sum over $k$ again: large $k$ means small pairs. From a distance $r$, all pairs much smaller than $r$ hide the charge from you. Pairs much larger than $r$ do not, because you are inside them. A probe with the energy $Q$ sees details of the size $\hbar c/Q$. So it feels the hiding from pairs with a $k$ larger than $Q$, up to the cutoff, and that is the rule we used to find {@eq:runem}. Double $Q$, and you get inside one more layer. The charge you see is a little less hidden.

Now you can also see why nobody noticed for so long. An electron cannot make pairs larger than about $\hbar/mc=386$ fm. If you are further away than that, you are outside all of them, and coming a little closer changes nothing. An atom is more than a hundred times larger. So in chemistry, and in all of daily life, the strength is 1/137, and it is a constant.

### Has it been seen?

At high energy it is not only electrons that go round the loop. *Every* charged particle does, as soon as $Q$ is above its mass. Add up the leptons from their masses to the mass of the Z boson, 91 GeV:

| Loop of | Doublings from its mass to 91 GeV | Lowers $1/\alpha$ by |
|---|---|---|
| electron | 17.4 | 2.4 |
| muon | 9.8 | 1.3 |
| tau | 5.7 | 0.7 |

(The last column is 0.147 for each doubling, less the 0.18 from the box.) That brings $1/\alpha$ from 137.0 to 132.7. The loops of quarks take away nearly as much again. They cannot be calculated from the drawings, because quarks at low energy pull on each other too strongly, but they can be worked out from how often electrons and positrons turn into quarks. With them, $1/\alpha$ at the mass of the Z is about 129.^[You will also see 1/128. It uses another convention for how to split a measured number into a strength and a correction.]

This has been checked. At the LEP collider at CERN, electrons and positrons were shot at each other, and most of them bounced off by a small angle. {@ch:scale} described how the number of bounces falls with the angle. A larger angle means more momentum $Q$ in the photon. If the strength grows with $Q$, there should be slightly more bounces at the larger angles than a constant strength would give. The OPAL group counted them between $Q=1.3$ and 2.5 GeV, which is less than one doubling. They found that $1/\alpha$ had dropped by 0.6. A constant strength was excluded. So was a strength that changes through leptons alone, though with less certainty: quarks have to take part as well. In Japan, the TOPAZ group had measured the strength itself at 58 GeV, and found $1/\alpha=128.5$, with an uncertainty of 2.

The next program calculates the strengths of the forces at different energies.

{{code running.py | Strengths at different energies}}

The line for electricity repeats our table. (Ignore the last two lines for now. We come back to them at the end of the chapter.) The upper part is for the strong force, whose strength is called $\alpha_s$, and it holds a surprise: **it goes the other way.** At the mass of the tau, 1.8 GeV, it is 0.31. At 10 TeV it is 0.07. Quarks feel each other *less* when they are close. Something in the strong force must do the opposite of hiding. {@ch:colour} finds out what.

::: cards
Q: How does the strength of electricity change with energy, and why?
A: It grows (1/137 at rest, about 1/129 at the Z mass). Virtual pairs hide the charge, and at high energy you probe inside them.
Q: Why does the strength of electricity look constant in atoms?
A: Atoms are much larger than ħ/mc = 386 fm, the size of the largest electron–positron pairs. So all the pairs already hide the charge, and distance makes no difference.
Q: How does the strong coupling change with energy?
A: It falls: about 0.31 at 1.8 GeV, 0.118 at the Z mass, 0.09 at 1 TeV.
:::

## The best number in physics

Now for the 0.00232. It comes from the right-hand loop of {@fig:loops}, in which a photon crosses over the corner where the electron meets a magnetic field.

First, what does $g$ do? Send a slow electron into a magnetic field, across the field. It flies in a circle. The electron is also a small magnet that spins, and in the field the direction of its spin turns round too. How fast the spin turns depends on $g$. If $g$ is exactly 2, then the spin turns at the same rate as the electron's flight. If the spin points forwards at the start, it points forwards for ever.

{{widget spinrace | An electron circles in a magnetic field. The spin (gold) starts out along the direction of flight (grey). How many laps does it take until the two agree again? | spinrace-p | An electron on its circle, seen at eight places. Left: with g = 2 the spin always points along the flight. Right: with g = 2.2 it turns faster, and after one lap it is ahead by 36 degrees. The real electron has g = 2.00232, and gains 0.4 degrees in a lap.}}

If $g$ is a little more than 2, the spin gains a little on each lap. With $g=2.1$ it gains a whole turn in 20 laps. In general it gains the share $a=(g-2)/2$ of a turn in each lap. For a real electron, $a=0.00116$, and a whole turn takes 862 laps. This is why the number can be measured so well. You do not have to measure 2.00232 and subtract 2. You keep the electron circling, and measure directly how fast the spin gets ahead.

### Why this loop is finite

In 1947 Polykarp Kusch and Henry Foley showed with beams of atoms that $g$ is not 2. Within months Julian Schwinger worked out the loop, and found

$$a = \frac{g-2}{2} = \frac{\alpha}{2\pi} = 0.00116.$$ {#eq:schwinger}

There is no cutoff in this formula. Did we not say that the sum for a loop has no end? We did, for the part of the loop that acts like a change of the *charge*. The part that changes the *magnetism* is smaller. It takes two extra factors of $m/k$, so that when $k$ doubles, each arrow shrinks by another factor of 4. There are 16 times as many values, and each now counts for 64 times less. So each step is a quarter of the one before:

$$1+\tfrac14+\tfrac1{16}+\tfrac1{64}+\dots = \tfrac43 .$$

This sum has an end, although it has infinitely many terms.

{{fig doublings wide | How much each doubling of the momentum adds to a loop. Left: for the charge, the steps level off, and every further doubling adds the same. Right: for the magnetism, most comes from momenta near the mass of the electron, and the steps soon die out.}}

{@fig:doublings} shows the two sums side by side. On the right, nine tenths of the sum come from momenta between 1/16 and 4 electron masses. What happens at $10^{19}$ GeV does not matter for the magnetism of an electron, and you do not even need a measurement to get rid of it. So the theory has to give this number with nothing to adjust except $\alpha$, and that makes it such a good test.

::: math How the loop gives α/2π
The full calculation takes pages, but its end is short. The loop has three propagators. Feynman's trick combines them into one, at the price of a sum over weights $x+y+z=1$ that say how much each counts. After doing the sum over the momentum in the loop, the part that changes the magnetic moment is finite:

$$a = \frac{\alpha}{2\pi}\int_0^1\!\dd z\int_0^{1-z}\!\dd y\ \frac{2m^2\,z(1-z)}{m^2(1-z)^2},$$

where $z$ belongs to the photon. The mass cancels. The $y$ sum gives a factor $(1-z)$, which cancels as well, and

$$a = \frac{\alpha}{2\pi}\int_0^1 2z\,\dd z = \frac{\alpha}{2\pi} .$$

So the answer is the same for electron and muon. They differ only in later terms, where heavier particles go round the loops.
:::

The size of the result makes sense too. An extra photon costs two corners, so a factor $\alpha$. The sum over directions and momenta divides this by a few times $\pi$. The muon has the same drawing. Its mass is different, but the mass cancels, since it only decides *where* on the axis of {@fig:doublings} the hill sits. So electron and muon both get $\alpha/2\pi$.

### Up to the eleventh decimal

You can go on. Drawings with two extra photons bring $\alpha^2$, and so on. Toichiro Kinoshita and others spent decades on it. The fifth round alone has more than 12,000 drawings. This is what comes out, compared with the measurement:

| Extra photons, up to | $a$ of the electron |
|---|---|
| 1 | 0.00116140973 |
| 2 | 0.00115963743 |
| 3 | 0.00115965223 |
| 4 | 0.00115965218 |
| **measured** | **0.00115965218** |

Each round changes the result at least a hundred times less than the round before, as you would expect with $\alpha/\pi=0.0023$. The best measurement, published in 2023, used a single electron held in a trap. It gives $a = 0.001\,159\,652\,180\,59(13)$, where the brackets hold the uncertainty of the last two digits. For $g$ itself that is a precision of about one part in $10^{13}$. If you knew the distance to the Moon that well, you would know it to a twentieth of a millimetre. Theory and experiment agree to one part in $10^{12}$ of $g$. What limits the comparison now is $\alpha$. The theory needs it as an input, and the two best measurements of it with atoms do not agree with each other.^[The table uses the recommended value 1/137.035999177. That value leans partly on this very measurement of $a$, so for a fair test one takes $\alpha$ from the experiments with atoms. The choice only changes digits after the eleventh.]

### The muon

Why measure the muon as well, if it lives for only 2 millionths of a second? Because it is more sensitive to particles that we do not know. If a heavy particle of mass $M$ goes round the loop, then its share is suppressed by about $(m/M)^2$. The muon is 207 times as heavy as the electron, so for the muon this share is $207^2\approx43{,}000$ times larger. The experiment at Fermilab kept muons on a ring, the one whose slow clocks you met in {@ch:spacetime}, and watched their spins get ahead. Its final result came in June 2025. Together with older measurements it gives $a = 0.001\,165\,920\,715(145)$.

{{fig gminus wide | The muon's magnetism. Upper part: what each kind of loop adds to a, on a scale where each mark is a factor of 100. Lower part: the measured value and the 2025 prediction, magnified. They agree within the uncertainty of the prediction.}}

Read the bars from the top. Schwinger's photon gives almost everything. More photons, and loops of leptons, add a few thousandths of that. Quarks and gluons add less still, and the W, the Z and the Higgs least of all. But even that smallest share is ten times larger than the uncertainty of the experiment. So the muon feels all the known particles, even the heaviest, and it would feel others that are not too heavy.

For years the measurement seemed to lie above the prediction, and many hoped that this was a new particle. The weak spot was the bar for quarks and gluons, because their loops cannot be worked out drawing by drawing. In 2025 the group of theorists who make the common prediction switched to large computer simulations of the kind in {@ch:colour} for the main part of it. The prediction moved up. The difference is now $(38\pm63)\times10^{-11}$, so there is no sign of anything new. But the matter is not settled. The older method took the quark part from measured collisions of electrons and positrons, and those measurements contradict one another. As of December 2026, the reason was still being looked for.

::: cards
Q: An electron with g = 2 circles in a magnetic field, its spin along its flight. What happens to the spin?
A: It keeps pointing along the flight. If g is larger, the spin gains the share (g − 2)/2 of a turn in each lap.
Q: What did Schwinger's one-loop calculation give for (g − 2)/2?
A: α/2π = 0.00116, the same for electron and muon.
Q: Why does the loop for the electron's magnetism need no cutoff?
A: Beyond the electron's mass, each doubling of the momentum adds only a quarter of what the one before added. So the sum has a limit.
Q: Why is the muon's magnetism a better place than the electron's to look for heavy new particles?
A: The effect of a particle of mass M goes as (m/M)², and the muon is 207 times as heavy as the electron.
:::

## Zooming out

One question is still open. We do not know what happens beyond the cutoff. Why does all that ignorance fit into only two numbers? It could have needed a thousand.

Kenneth Wilson found the reason around 1970, and it goes far beyond particles. It is about what happens to *any* system when you look at it from further and further away. It is best seen in a toy.

Take a long row of tiny magnets. Each points up or down, and each prefers to point the same way as its neighbours. Heat shakes them, so they do not always manage. Let the chance that two neighbours agree be 0.9. Now look from further away, so that you can no longer see every magnet. Make this simple: throw away every second one. What is the chance that two neighbours in the *new* row agree?

They were two links apart in the old row. They agree if both links agreed, or if neither did, since two flips cancel. The chance is

$$0.9\times0.9+0.1\times0.1=0.82 .$$

So the new row is again a row of magnets with one number that describes it. The law has the same form, and only the number has changed. Do it again: $0.82^2+0.18^2=0.70$. And again:

| Every ... magnet kept | Chance that neighbours agree |
|---|---|
| 1st | 0.90 |
| 2nd | 0.82 |
| 4th | 0.70 |
| 8th | 0.58 |
| 16th | 0.51 |
| 32nd | 0.50 |

The number **flows**. It ends at 0.50, which means that neighbours know nothing of each other. From far enough away, the row is pure noise. If you had started with 0.95 or with 0.8, you would have ended there as well, only later or sooner. The details of the start are forgotten.

A flat sheet of magnets is more interesting. There each magnet has four neighbours, and at low temperature they can hold each other in line across the whole sheet. In the next figure, zooming out means that each block of 3 by 3 magnets is replaced by one, which points the way most of the nine did.

{{fig blocks wide | Simulated: a sheet of tiny magnets, each pointing up or down (the two shades), at three temperatures. With each step to the right, blocks of 3 by 3 are replaced by their majority. Below a special temperature the picture flows to one shade. Above it, to noise. Exactly at it, every step looks much the same.}}

Follow the three rows. Their temperatures differ by only a few percent, and zooming out drives them apart. The top row ends almost in one shade, and the bottom row in noise. Only at the special temperature between them does the picture keep its character, with patches of all sizes at every step.

So there is one number that *grows* as you zoom out: the distance from the special temperature. For this sheet it is known to grow about three times with each step of 3. If you start 3% too hot, you are at 9%, then 27%, then 81%. Such a number is called **relevant**. Nearly everything else shrinks. Do the magnets sit on squares or on triangles? Do they also feel the neighbours of their neighbours a little? From far away it makes no difference to the pattern. Such details are called **irrelevant**. This explains a fact that had puzzled people. Close to their special temperatures, very different materials follow the same laws, for example water about to boil under high pressure, and certain magnets. What they have in common survives the zoom, and what is different about them does not.

This way of following the laws from scale to scale is called the **renormalisation group**.

### The same for forces

The numbers in the laws of particles can be sorted in the same way, and here a third kind turns up. For particles, zooming out means going to lower energy $E$. Look at what happens when you go down by a factor of 10.

| Number | When $E$ falls by a factor of 10 | Kind |
|---|---|---|
| mass of a particle, against the energy: $m^2/E^2$ | grows 100 times | relevant |
| strength of electricity, from the electron's loop | $1/\alpha$ changes by 0.5 out of 137 | in between, called **marginal** |
| Fermi's weak force: $G_FE^2$ | shrinks 100 times | irrelevant |

The first row says that a mass hardly matters in a very fast collision, and matters very much when things are slow. The second row is what we have studied in this chapter. The third is the weak force from {@ch:forces}. If you look at a W boson from far away, you do not see it. You see four particles that meet at a point, with an effect that is about $(E/m_W)^2$. At 8 GeV, that is 1%. In the decay of a neutron it is a billionth.

The W is an example of something that sits beyond a cutoff. If you had never heard of it, and had stopped your sums at 10 GeV, what would you have missed? A slightly different strength, slightly different masses, and a feeble extra force that gets feebler as the energy goes down. The same holds for *anything* that may be hiding at high energy. All it can do to us is to change the few numbers that are relevant or marginal, and to add effects that fade. For electrons and photons those few numbers are the mass and the strength. **That is why two measurements are enough.** And it is why a chemist does not need to know about quarks.

::: math Which terms survive? Count the units
With $\hbar=c=1$ the action is a pure number, and $\dd^4x$ has units of energy$^{-4}$, so each term of $\mathcal L$ must have units of energy$^4$. From $\tfrac12(\partial\phi)^2$, a boson field has units of energy$^1$. From $\bar\psi\gamma\partial\psi$, a fermion field has energy$^{3/2}$. A term made of fields and derivatives with total units $d$ therefore needs a coefficient

$$\frac{c}{\Lambda^{\,d-4}},$$

where $\Lambda$ is the scale of the physics behind it, and $c$ is a pure number. At an energy $E$, its effect is of order $(E/\Lambda)^{d-4}$.

- $d<4$: *relevant*, grows at low energy. Example: a mass, $\phi^2$.
- $d=4$: *marginal*, runs as a logarithm. Examples: $\phi^4$, and all gauge couplings.
- $d>4$: *irrelevant*, fades. Example: four fermions, $d=6$, with $1/\Lambda^2 = G_F$. That is Fermi's theory, {@eq:fermi}, fading at low energy just as it should.

So at low energies *any* theory looks like one with only terms of $d\le4$. Such a theory is called **renormalisable**, and physicists once demanded that a good theory be so. Wilson's view explains why the world looks that way: the other terms are there, but too small to see. The Standard Model is what is left after zooming out.
:::

A theory that is used in this spirit, up to some energy $\Lambda$ and not beyond, is called an **effective field theory**. All our theories are of this kind. It also tells you how it will fail: look for the small effects that grow with the energy. The weak force was found as such an effect, long before anyone could make a W.

::: cards
Q: In a row of magnets, neighbours agree with the chance 0.9. You keep every second magnet. What is the new chance?
A: 0.9² + 0.1² = 0.82. The law has the same form, with another number.
Q: What does the renormalisation group do?
A: It blurs out small-scale detail step by step and follows how the numbers in the laws change.
Q: What do "relevant" and "irrelevant" mean for a number in the laws?
A: Relevant: its effect grows as you zoom out to larger distances (lower energies). Irrelevant: it fades.
Q: How strongly does a term with units of energy^d in the Lagrangian act at energy E, far below its scale Λ?
A: As (E/Λ)^(d−4). For d > 4 it fades at low energy.
Q: What is an effective field theory?
A: A theory that is valid up to some energy and absorbs what lies beyond in a few measured numbers.
:::

## Three lines

If the strengths of the forces change with energy, where do they lead? Nothing stops you from following {@eq:runem} far beyond any experiment, as long as no unknown particle joins in. That is a big "if", but the result is worth seeing.

Draw $1/\alpha$ against the number of doublings. Each doubling changes it by the same amount, so you get a straight line. Its slope depends only on which particles go round the loops. There are three such lines: one for the strong force, one for the weak force, and one for **hypercharge**. Electricity turns out to be a mixture of the last two, and {@ch:higgs} takes it apart.^[The strength of hypercharge is multiplied by 5/3 here. Theories in which the three forces are one ask for this factor.]

{{widget unify | The strengths of the three forces, drawn as 1/α against energy. Add new particles at a mass of your choice. Can you make the three lines meet? | unify-p | The three forces extrapolated far beyond any experiment. Left: with only the known particles, the lines nearly meet, but miss. Right: with a partner for each known particle at about 1 TeV, they meet at 10¹⁶ GeV. No such partner had been found by December 2026.}}

Two lines that are not parallel always cross somewhere, so that would mean nothing. But a third line has no reason to pass through the same point. Start with the known particles only. The lines cross two by two, at $10^{13}$, $10^{14.4}$ and $10^{17}$ GeV: the last lines of {@code:running} say the same. They come close to each other, and they miss. Now give each known particle a heavier partner at 1 TeV. The slopes change there, and all three crossings move to between $10^{16.0}$ and $10^{16.4}$ GeV. (The program lets the partners join in already at the mass of the Z, so its last line is slightly different.)

It may be a coincidence. Or it may be the best hint we have that the three forces are one, seen from far away. The partners have been looked for, and by December 2026 none had been found. {@ch:open} returns to this.

## What is allowed?

We can now say what a theory of particles looks like from far away: a short list of terms, those that are relevant or marginal, each with a number in front. Everything else has faded. That is a great simplification, but it leaves a question. *Which* terms are on the list?

Take the photon. A mass would be a relevant term, the kind that grows as you zoom out. If the photon had even a tiny mass at small distances, or if the loops gave it one, it should dominate by now, and electricity would have a short reach. But light from distant galaxies gets here, and magnetic fields stretch across them. That term is not small. It seems to be missing altogether. Something must forbid it.

Whatever forbids it also seems to fix the one term that is there, the corner where an electron meets a photon. {@ch:gauge} starts from a freedom that you already have. Only the angles between the electron's arrows can be measured, so you may choose which direction counts as zero. Out of that freedom comes the photon, its corner, and the reason why it has no mass.

::: problems
P: A particle with the electron's charge and a mass of 10 GeV is discovered. By how much would its loop lower $1/\alpha$ at 10 TeV? Use {@eq:runem}, and count in doublings.
S: From 10 GeV to 10,000 GeV is a factor of 1,000, which is 10 doublings. So $1/\alpha$ falls by $10\times0.147=1.5$. (With the $\tfrac56$ of the box, 1.3.) Precise measurements at high energy can feel a particle in this way without ever making it.
P: Use {@eq:runem} with only the electron's loop. At what energy would $1/\alpha$ reach zero? Should we worry?
S: $\ln(Q/m) = 137\times3\pi/2 = 646$, so $Q = m\,\e^{646}\approx10^{277}$ GeV. That is far beyond the energy at which gravity becomes strong, $10^{19}$ GeV, and other particles change the running long before. The formula tells you that electricity alone is not a complete theory. It is an effective one.
P: Neutrino masses can come from a term with two lepton fields and two Higgs fields. What are its units, and how does its effect scale?
S: $2\times\tfrac32+2\times1 = 5$, so the coefficient is $c/\Lambda$. It is the *only* possible term with $d=5$ in the Standard Model, so the first sign of new physics would be tiny neutrino masses. Those were found in 1998. {@ch:flavour} estimates $\Lambda$.
P: How large is $\alpha/2\pi$ compared with the measured $a$ of the electron? What size do you expect for the next correction?
S: $\alpha/2\pi = 0.00116141$ against $0.00115965$: they differ by $1.8\times10^{-6}$. The next term should be about $(\alpha/\pi)^2 = 5.4\times10^{-6}$ times a number of order 1. The true coefficient is $-0.33$.
P: In {@fig:blocks} you start a little above the special temperature. Describe what you see as you zoom out.
S: At first, it looks like the critical picture, with patches of all sizes. After some steps, patches larger than a certain size are missing, and it turns to noise. The closer you start to the special temperature, the more steps this takes. The number of steps measures the size of the largest patches.
P: Neighbours in a row of magnets agree with the chance 0.9. You keep only every *third* magnet. What is the chance that neighbours in the new row agree? What do you get if you start from a chance of exactly 1, and what does that correspond to?
S: There are three links between the new neighbours. They agree if none of the links flips, or exactly two do: $0.9^3+3\times0.9\times0.1^2 = 0.729+0.027=0.756$. It lies between the values for every second (0.82) and every fourth (0.70). With 1 you stay at 1 for ever. All magnets point the same way, and nothing shakes them: that is a temperature of zero. In a row, any warmth at all leads to noise in the end.
P: Suppose a new particle has a mass of 1 TeV, and gives $a$ a share of about $(\alpha/\pi)(m/M)^2$. How large is this for the muon and for the electron? Compare with the uncertainties of the measurements, $1.5\times10^{-10}$ and $1.3\times10^{-13}$.
S: $\alpha/\pi=0.0023$. For the muon, $(0.106/1000)^2=1.1\times10^{-8}$, so the share is $2.6\times10^{-11}$, about a sixth of the uncertainty. For the electron, $(0.000511/1000)^2=2.6\times10^{-13}$, so $6\times10^{-16}$, about 1/200 of the uncertainty. The electron is measured a thousand times more precisely, but the muon still has the better chance. Neither would notice this particle yet. One of 300 GeV, with the same couplings, would be about twice the muon's uncertainty.
:::
