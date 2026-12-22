---
id: evidence
n: 13
part: The frontier
title: Seeing the invisible
lede: The W, the Z and the Higgs boson live for less time than light needs to cross an atom. Here is how we know that they exist. You will find six short-lived particles yourself, in real data.
---

A theory is a story until somebody checks it. The Large Hadron Collider at CERN, near Geneva, speeds up protons to 6.8 TeV and lets them meet head on. Out of the energy come new particles. The interesting ones fall apart at once, and what reaches the instruments is debris. The art is to work back from the debris.

## An onion of instruments

A detector is a set of shells around the collision point. Each shell is good at one thing.

1. **The tracker** is made of thin sheets of silicon. A charged particle leaves a dot in each sheet, and the dots make a track. Neutral particles leave nothing.
2. **The first calorimeter** is made of heavy crystals. Electrons and photons crash into it and turn into a shower of light. The brightness is the energy.
3. **The second calorimeter** is a thick wall of metal. It stops everything made of quarks.
4. **The muon chambers** are outermost, behind metres of iron. Only muons get that far. They are too heavy to shower like electrons, and they do not feel the strong force.

{{fig detector wide | A slice through a detector like CMS at the LHC, seen along the beam. The whole is 15 m across, and the depths of the two calorimeters are drawn roughly. Six kinds of particle, six different signs. Each layer asks one question.}}

Neutrinos pass through everything. But momentum is conserved. If the visible particles carry more momentum to the left than to the right, something unseen went right.^[This works only across the beam. Along it, an unknown share of the momentum is lost in the beam pipe. The W boson was found in this way, from one electron or muon and a gap.]

## Weighing with a magnet

The tracker sits in a strong magnetic field, and a field bends the path of a charge into a circle. The faster it goes, the wider the circle. With $p$ in GeV, the field $B$ in tesla and the radius $R$ in metres,

$$p = 0.3\,B\,R .$$ {#eq:bend}

Which way it curves tells the sign of the charge.

{{fig bend wide | Tracks of five momenta in a field of 3.8 tesla, from the beam to the edge of a tracker 1.1 m in radius. The scale is stretched sideways. At 100 GeV the track leaves a straight line by less than a centimetre, and it has to be measured to a hundredth of a millimetre.}}

::: math Where the 0.3 comes from, and why fast is hard
The force $qvB$ turns the momentum at the rate $pv/R$, so $p=qBR$, also when relativity matters. In SI units with $q=e$, $pc=eBRc$ joules, which is $BRc$ electronvolts, and $c=0.3\times10^9$ m/s.

What is measured is how far the middle of the track lies from the straight line between its ends, the **sagitta** $s=L^2/8R=0.3BL^2/8p$. For $p=100$ GeV, $B=3.8$ T and $L=1.1$ m, that is 1.7 mm. A fixed error in $s$ gives a relative error in $p$ which grows with $p$: twice the momentum, half the sagitta, twice the error. Larger magnets are better, and stronger ones, but length counts twice. This is why detectors are as big as houses. A calorimeter is the opposite. It counts particles in a shower, and gets relatively *better* with energy.
:::

::: cards
Q: Which layers does a muon cross in a collider detector, and what does a photon leave?
A: A muon crosses all layers and is seen in the outermost chambers. A photon leaves no track, only a shower in the first calorimeter.
Q: How is the momentum of a charged particle measured?
A: From the bend of its track in a magnetic field: p [GeV] = 0.3 B [T] R [m].
Q: How does a detector "see" a neutrino?
A: As momentum missing across the beam.
:::

## Six particles in one plot

Now to work. In 2010 the CMS detector recorded collisions in which two muons came out. CERN publishes 100,000 of them, free for anyone. For each muon we know the momentum and the charge. For each pair, compute the invariant mass, {@eq:invmass}. If both come from one parent, all such pairs give the *same* mass, that of the parent. If they are strangers, the masses are spread out smoothly.

{{fig dimuon wide | Real data: 100,000 pairs of muons seen by CMS in 2010, sorted by invariant mass. Both axes go in factors. Every spike among the pairs of opposite charge is a particle. Pairs of equal charge cannot come from a neutral parent, and show no spikes.}}

Each spike is a page of history. The **J/ψ** is a charm quark bound to its own antiquark. Its discovery in November 1974 convinced physicists that quarks are real. The **Υ** (upsilon), found in 1977, does the same with bottom quarks. The bump at 91 GeV is the **Z boson** of {@ch:higgs}. CERN found it in 1983 with a handful of events. Here a program of forty lines finds it before lunch.

{{code dimuon.py | Particles from pairs of muons}}

{{fig peaks wide | The same data, closer. Left: three states of a bottom quark and its antiquark. As in an atom, there is a ground state and there are excited ones. The gaps between them are data on the force between quarks. Right: the Z boson. Points are counts with their statistical errors, and curves are fits.}}

Look hard at the numbers. The J/ψ comes out at 3.093 GeV with an error of 0.001, yet the accepted value is 3.097. Four standard errors off! Is the textbook wrong? No. The error in the listing says only how much the result would jump if we took new data of the same amount, the **statistical** error. It says nothing of a ruler that is slightly too short. Here the likely ruler is the momentum: muons lose a little energy on the way, and this simple data set is not fully corrected for it. Such a **systematic** error does not shrink with more data. Much of the work in a real experiment goes into finding them.

::: key
A short-lived particle shows up as a spike in the invariant mass of its children. The place of the spike is its mass. The number of events in it tells how often it is made.
:::

## When is a bump a discovery?

The spikes above need no argument. The Higgs boson did. It is made in one collision out of about two thousand million, and most of the time it falls apart into things that other processes make in huge numbers.

{{fig ladder wide | From collisions to clues, for the data CMS took from 2016 to 2018. Of about 8 million Higgs bosons made, some 17,000 turned into two photons and about 900 into four electrons or muons, the two cleanest signs. Not all of these are recorded. The scale goes in factors of ten thousand.}}

So the question is always: is this bump real, or luck? Counts jump about. If you expect $b$ events, you will typically see $b$ give or take $\sqrt b$. One such step is called one **sigma** (σ). An excess of $s$ events is

$$Z \approx \frac{s}{\sqrt b}$$ {#eq:signif}

sigmas. With ten times the data, $s$ and $b$ both grow by ten, and $Z$ grows by $\sqrt{10}$. **A true bump grows with data. A false one fades.**

{{widget bump | Simulated collisions pour in, with a new particle hidden among them. Watch the bump grow. Then set its strength to zero, and see what bumps pure luck can make. | bump-p | Simulated searches. Above: counts against mass, with the curve expected without a new particle. Below: how surprising each stretch of five bins is, in sigmas. After one year the particle at 125 is one bump among several. After twelve it stands alone.}}

By habit, 3σ is called evidence and 5σ a discovery. Luck gives 3σ in one case out of 741, and 5σ in one out of 3.5 million. Why so strict? Because you look in many places. If you search a hundred masses, a 3σ bump somewhere is no surprise. This is the **look-elsewhere effect**.

{{fig elsewhere wide | 20,000 simulated experiments with no new particle at all. At one mass chosen beforehand, a 3σ bump is rare. The largest bump *anywhere* between 100 and 160 GeV passes 3σ once in 19 times.}}

It has fooled good people. In December 2015 the two large LHC experiments both saw extra pairs of photons at a mass near 750 GeV, at 3.9σ and 3.4σ. Theorists wrote about 500 papers to explain it. In 2016 more data came in, and the bump was gone. Nobody had made a mistake. It was luck, and the rules for a discovery had done their job.

On 4 July 2012 it was not luck. Both experiments showed a bump at 125 GeV, in pairs of photons and in groups of four electrons and muons, at 5.0σ in CMS alone. That it turns into two photons says that it cannot have spin 1. Since then the bump has only grown, and its couplings follow the line in {@fig:couplings}.

::: math The number of sigmas, done properly
For small counts {@eq:signif} is too generous. Compare how likely the observed $n$ is with and without a signal. For counts, the chance of $n$ when $\mu$ are expected is $\mu^n\e^{-\mu}/n!$. The best guess with a signal is $\mu=n$, and without it $\mu=b$. Twice the logarithm of the ratio is
$$Z^2 = 2\left[n\ln\frac nb-(n-b)\right],$$
which becomes $s^2/b$ when $s=n-b\ll b$: expand the logarithm to second order. The figures and the widget use this formula. A real analysis replaces $b$ by a model with many uncertain numbers, and refits all of them in both cases.
:::

::: cards
Q: What is the difference between a statistical and a systematic error?
A: A statistical error comes from the limited amount of data and shrinks with more. A systematic error comes from the method or instrument and does not.
Q: How does the significance of a real signal grow with the amount of data?
A: Like the square root: four times the data doubles it.
Q: What is the look-elsewhere effect?
A: If you search in many places, a rare fluctuation somewhere is likely. So the bar for a discovery (5σ) must be high.
:::

::: problems
P: In a field of 3.8 T, a muon's track has a radius of 40 m. What is its momentum? In which layer would you measure it best?
S: $p=0.3\times3.8\times40=46$ GeV, half the mass of a Z. In the tracker, where the precision is best. The outer chambers mainly prove that it is a muon.
P: Two muons fly apart back to back, each with 45.6 GeV. What is the mass of the pair? And if they fly side by side?
S: Back to back the momenta cancel, so $M=2\times45.6=91.2$ GeV: a Z at rest. Side by side, momenta add and $M$ is only twice the mass of a muon, 0.21 GeV. The angle matters as much as the energy.
P: In a window you expect 400 events and see 440. How many sigmas is that? How much more data do you need for 5σ, if the signal is real?
S: $40/\sqrt{400}=2$. Sigmas grow as the square root of the data, so $(5/2)^2=6.25$ times as much in all.
P: You search 100 separate windows for a new particle. There is none. What is the chance of at least one bump of 3σ or more?
S: The chance for one window is $1/741$. For none in 100 it is $(1-1/741)^{100}=0.874$. So at least one shows up with a chance of 13%.
P: The peak of the Z in {@fig:peaks} has a width of 2.2 GeV (the sigma of the bell curve). A true Z has a width of 2.5 GeV from its short life, measured across at half height. How well does the detector measure a mass near 91 GeV?
S: For a bell curve, full width at half height is $2.35\sigma=5.2$ GeV. Width from life and from the instrument add up in between a plain sum and a sum of squares, so the instrument contributes between 2.7 and 4.5 GeV at half height, or 1.1 to 1.9 GeV in sigma. That is 1 to 2% of the mass, in line with the errors on the momenta.
:::
