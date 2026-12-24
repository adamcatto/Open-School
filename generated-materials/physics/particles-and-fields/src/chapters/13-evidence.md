---
id: evidence
n: 13
part: The frontier
title: Seeing the invisible
lede: The W, the Z and the Higgs boson live for less time than light needs to cross an atom. Here is how we know that they exist. You will find six short-lived particles yourself, in real data.
---

The last chapter put the whole theory on one page. Three of its parts, the W, the Z and the Higgs boson, are so short-lived that no instrument has ever recorded one, and none ever will. Yet we speak of them as if somebody had looked, and claim to know the mass of the W to one part in ten thousand. Why should anyone believe that? A theory is a story until somebody checks it, and this chapter is about how that is done.

It comes down to two questions. If a particle is gone before it gets anywhere, **how can you tell that it was there?** You collect the pieces, measure them, and work back to the parent. And if you find something, **how can you tell that it was not luck?** Physicists have fooled themselves more than once, and the rules that they use now come from that. We will take both questions in turn, and work with real collisions from CERN.

## What is left when the dust settles

The Large Hadron Collider, or LHC, is a ring of magnets 27 km round, under the fields near Geneva. Until it stopped for a rebuild in 2026, it sped up two beams of protons to 6.8 TeV each and let them meet head on. Out of the energy come new particles, as {@ch:spacetime} explained. How far do they get?

A particle that lives for a time $\tau$ covers a distance of about $c\tau$, if we leave out the stretching of time for now.

| Particle | Lives for | $c\tau$ |
|---|---|---|
| Z boson | $2.6\times10^{-25}$ s | 0.08 fm, a tenth of a proton's radius |
| Higgs boson (calculated) | $1.6\times10^{-22}$ s | 48 fm |
| J/ψ | $7\times10^{-21}$ s | 2 pm, a fiftieth of an atom |
| tau | $2.9\times10^{-13}$ s | 0.09 mm |
| charged pion | $2.6\times10^{-8}$ s | 7.8 m |
| muon | $2.2\times10^{-6}$ s | 660 m |

The beam runs in a pipe, and the closest instruments sit about 4 cm away. So the upper four never reach them. (A fast tau gets further than 0.09 mm, because its clock runs slow, but seldom as far as 4 cm.) The lower two do, and with a stretched clock they nearly always get through metres of equipment before they decay.

Hundreds of kinds of particle are known. Almost all belong to the upper part of the table, and only a few live long enough to be caught: electrons, photons, muons, neutrinos, protons, neutrons, and the lighter mesons such as pions and kaons. Quarks and gluons are not on the list, because each arrives as a jet of such particles ({@ch:colour}). **Whatever happened in the collision has to be read from these few.**

## An onion of instruments

For each particle that comes out we want to know three things: which kind it is, which way it went, and how much energy or momentum it carries. No single instrument tells all three. So a detector is a set of shells around the collision point, and each shell asks one question.

Follow the particles outwards.

1. **The tracker: is it charged?** Thin sheets of silicon surround the beam. A charged particle knocks electrons loose in each sheet, which gives a small electric signal at that spot. The spots line up into a track. Neutral particles leave none. The sheets are thin because the tracker should disturb the particles as little as it can.
2. **The first calorimeter: is it an electron or a photon?** Here the opposite is wanted. A thick layer of heavy crystals stops these two kinds and measures their energy.
3. **The second calorimeter: is it made of quarks?** Protons, neutrons, pions and kaons get through most of the crystals. A much thicker wall of metal stops them.
4. **The muon chambers.** They are outermost, behind metres of iron. Almost nothing but a muon gets that far.

{{fig detector wide | A slice through a detector like CMS at the LHC, seen along the beam. The whole is 15 m across, and the depths of the two calorimeters are drawn roughly. Six kinds of particle, six different signs. Each layer asks one question.}}

Try to read it like a detective. A track that ends in the first calorimeter is an electron. The same shower without a track is a photon. A track that goes on to the second calorimeter is a proton, a pion or a kaon. All six signs differ, and that is what the order of the layers is for.

### Why the order works

Why do crystals stop an electron, but not a proton? They stop in different ways.

An electron that flies close to a heavy nucleus is jerked aside, and it gives off a photon. A photon that passes close to a nucleus can turn into an electron and a positron. Each of these does the same again. In a crystal of lead tungstate, the material that CMS uses, one such step takes about 0.9 cm. So the number of particles roughly doubles with each step, and each has half the energy. This is a **shower**.

{{fig shower wide | Left: the start of a shower, simplified. An electron (solid) gives off a photon (dashed), a photon turns into a pair, and the energy is shared at every step. Right: the same crystal for two kinds of particle. Marks stand one typical step apart.}}

Take an electron of 50 GeV. The doubling stops when the pieces are down to about 10 MeV, because below that they lose their energy to the electrons of the crystal before they can give off another photon. From 50 GeV to 10 MeV is a factor of 5,000, or 12 doublings. A crystal 22 cm deep has room for 25 steps, so almost nothing gets out at the back. The particles in the shower make the crystal glow. An electron of 100 GeV makes twice as many of them, so it gives twice the light. **The brightness is the energy.**

A proton is too heavy to be jerked aside like that. It has to hit a nucleus, by way of the strong force, and nuclei are small targets. In the same crystal this takes about 20 cm on average, and the crystal is only 22 cm deep. So a third of the protons get through without hitting anything, and most of the others have hardly started when they reach the far side. This is why the second calorimeter has to be so much thicker.

A muon does neither. It does not feel the strong force. And it is 207 times as heavy as an electron, so it is jerked aside far less: it gives off photons $207^2\approx43{,}000$ times more rarely. What is left is a steady small loss, of 1 to 2 GeV for each metre of iron. A muon of 45 GeV has crossed the whole detector long before it runs out.

### How to see a neutrino

A neutrino feels only the weak force, and leaves no sign in any layer. Still, you can tell that one was there, because momentum is conserved. Before the collision the two protons moved along the beam. They had no momentum *across* it. So across the beam, the arrows of everything that comes out must add up to zero.

{{fig balance wide | Momentum across the beam, seen along the beam. Left: a real event from the data of this chapter. The two muons balance. Right: a made-up event in which the visible arrows do not balance. Something with 45 GeV went the other way, unseen. Numbers in GeV.}}

Look at the right side. An electron carries 36 GeV upwards, and a jet carries 27 GeV to the right. Together that is an arrow of $\sqrt{36^2+27^2}=45$ GeV. If nothing else had come out, momentum would not be conserved. So there must have been 45 GeV in the opposite direction, down and to the left.

You may object that the detector could have missed something ordinary, in a crack for example. It could, and this has to be checked with care. That is also why a detector should be closed all the way round.

In January 1983, this was how the W boson was found: a handful of events, each with one energetic electron and a gap on the other side.^[The trick works only across the beam. Along it, a large and unknown share of the momentum disappears down the beam pipe with the remains of the protons.]

::: cards
Q: Why can no detector see a Z boson itself?
A: It lives about 3 × 10⁻²⁵ s and moves less than the width of a proton. Only its pieces reach the instruments.
Q: Which layers does a muon cross in a collider detector, and what does a photon leave?
A: A muon crosses all layers and is seen in the outermost chambers. A photon leaves no track, only a shower in the first calorimeter.
Q: Why does a heavy crystal stop an electron, but not a proton?
A: An electron starts a shower, which doubles about every centimetre. A proton must hit a nucleus, which takes about 20 cm.
Q: Why does a muon not start a shower like an electron?
A: It is 207 times as heavy, so it gives off photons about 43,000 times more rarely.
Q: How does a detector "see" a neutrino?
A: As momentum missing across the beam.
:::

## Weighing with a magnet

The crystals measure the energy of electrons and photons. A muon passes through them. So how do we get its momentum?

{@ch:dirac} already used the method. A magnetic field bends the path of a charge, and a slow particle is bent more than a fast one. In CMS a large coil fills the whole tracker with a field of 3.8 tesla, along the direction of the beam. Seen along the beam, every track is a part of a circle. With the momentum $p$ in GeV, the field $B$ in tesla and the radius $R$ of the circle in metres,

$$p = 0.3\,B\,R .$$ {#eq:bend}

More momentum means a wider circle. Here $p$ is the momentum across the beam. The part along it is not changed by the field, and follows from the slant of the track. A positive and a negative particle curve in opposite directions, so the track gives the sign of the charge as well.

Put in numbers for $B=3.8$, so that $p=1.14\,R$. A particle of 1 GeV runs on a circle with a radius of 0.88 m. The tracker of CMS reaches out to 1.1 m, so this track curls strongly, as you can see in the figure. But what about a muon of 45.6 GeV, half the mass of a Z? Its radius is $45.6/1.14=40$ m, and we see only the first 1.1 m of that circle. It looks straight.

How far from straight is it? Draw a line from the first point of the track to the last. The largest distance between the track and this line is called the **sagitta**, Latin for "arrow", because the track and the line look like a bow and its string. For the muon of 45.6 GeV it is 3.8 mm. For 100 GeV it is 1.7 mm. This small distance is all we have to measure the momentum with.

Suppose the sagitta can be measured to 0.05 mm. At 100 GeV, that is 3% of 1.7 mm, so the momentum is known to 3%. At 1,000 GeV, the sagitta is only 0.17 mm, and the same 0.05 mm is 30% of it. **The faster the particle, the worse we know its momentum.**

{{widget track | A charged particle crosses the tracker. Each dot is off by about 0.05 mm (simulated), and the momentum is worked out from the dots alone. Raise the momentum step by step. Where does the detector begin to get the charge wrong? | bend | Tracks of five momenta in a field of 3.8 tesla, from the beam to the edge of a tracker 1.1 m in radius. The scale is stretched sideways. At 100 GeV the track leaves a straight line between its ends by less than 2 mm, and this has to be measured to a few hundredths of a millimetre.}}

At 10 GeV the dots give the momentum to a quarter of a percent. At 100 GeV it is 2.5%, close to the 2.8% that CMS states for its tracker. At several thousand GeV the bend is as small as the error of the dots. Then a new particle with the same momentum may come out with the wrong charge. On the web page, halve the field to 1.9 tesla at 100 GeV: the error doubles.

::: math Where the 0.3 comes from, and why detectors are so large
The force $qvB$ turns the momentum at the rate $pv/R$, so $p=qBR$, also when relativity matters. In SI units with $q=e$, $pc=eBRc$ joules, which is $BRc$ electronvolts, and $c=0.3\times10^9$ m/s.

For a track of length $L$, much shorter than $R$, the sagitta is $s=L^2/8R=0.3BL^2/8p$. For $p=100$ GeV, $B=3.8$ T and $L=1.1$ m, that is 1.7 mm. An error $\delta s$ gives

$$\frac{\delta p}{p}=\frac{\delta s}{s}=\frac{8\,p\,\delta s}{0.3\,BL^2}.$$

It grows with $p$. A stronger field helps, but length counts twice. This is one reason why detectors are as big as houses.

A calorimeter is the opposite. It counts the particles in a shower. Their number $N$ grows with the energy, and as we will see below, a count is uncertain by about $\sqrt N$. So the relative error is $1/\sqrt N$, and it gets *smaller* as the energy grows.
:::

::: cards
Q: How is the momentum of a charged particle measured?
A: From the bend of its track in a magnetic field: p [GeV] = 0.3 B [T] R [m].
Q: What is the sagitta of a track?
A: The largest distance between the track and the straight line from its first point to its last.
Q: Why is the momentum of a very fast particle hard to measure?
A: Its track is almost straight. Twice the momentum gives half the sagitta, and so twice the relative error.
:::

## Six particles in one plot

Now to work. In 2010 the CMS detector recorded collisions in which two muons came out. CERN publishes 100,000 such pairs, free for anyone. For each muon we get the momentum in three directions and the charge.

Start with a single pair, the one on the left of {@fig:balance}. One muon has the momentum $(2.6, -45.6, 3.8)$ GeV, where the third number is along the beam. The other has $(-2.6, 45.6, -3.8)$. A muon of this speed has almost no energy from its mass, so the energy of each is the length of its arrow, 45.8 GeV.

Were they made by one parent? {@ch:spacetime} gave the tool, the invariant mass {@eq:invmass}. Add the energies: $45.8+45.8=91.6$ GeV. Add the momenta: they cancel. So $M=\sqrt{91.6^2-0^2}=91.6$ GeV. If these two had one parent, it was at rest and weighed 91.6 GeV.

Here is a second pair from the same file, in which nothing cancels. The energies are 5.40 and 4.87 GeV. The momenta are $(-3.80,-2.96,2.46)$ and $(-1.15,-4.44,1.65)$, and they add up to $(-4.95,-7.40,4.11)$, an arrow of length 9.80. So $M=\sqrt{10.27^2-9.80^2}=3.1$ GeV. If these two had one parent, it was light and moved fast.

That "if" is the weak point. *Any* two muons have an invariant mass. A pion or a kaon can decay into a muon, and so can a particle with a charm or bottom quark. Two muons from two different parents are strangers, and their mass means nothing. For one pair, there is no way to be sure.

But with 100,000 pairs there is. Strangers give any mass at all, so they spread out smoothly. Pairs from one kind of parent all give *the same* mass. So sort the pairs by their mass, and look for places where they pile up.

{{fig dimuon wide | Real data: 100,000 pairs of muons seen by CMS in 2010, sorted by invariant mass. Both axes go in factors. Every spike among the pairs of opposite charge is a particle. Pairs of equal charge cannot come from a neutral parent, and show no spikes.}}

The upper line stands for pairs with opposite charges, one plus and one minus. The spikes are hard to miss. The lower line is a test. A neutral particle cannot decay into two *positive* muons, since charge is conserved. So pairs with equal charges must be strangers, and if the spikes really come from parents, this line should have none. It has none. Count near our second pair, between 3.0 and 3.2 GeV: there are 9,223 pairs with opposite charges and 885 with equal ones. Near the first, between 88 and 94 GeV, it is 237 against 1. So hardly any pair in that window is a pair of strangers.

Between the spikes, the upper line still lies above the lower one. Not every pair without a spike is a pair of strangers. A quark and an antiquark can turn into a photon, and the photon into two muons of opposite charge, with any mass. That is the reaction of {@eq:mumu}, run the other way.

(The heights of the smooth part say little, because the detector does not record everything. There are far too many collisions, so fast electronics choose which ones to keep, and slow muons are often left out.)

### What the spikes are

**The J/ψ, at 3.1 GeV**, is a charm quark bound to its own antiquark. It was found twice in the autumn of 1974. At Brookhaven, a group led by Samuel Ting shot protons at beryllium and measured pairs of electrons and positrons, much as we do here with muons. They saw a pile near 3.1 GeV. At Stanford, a group led by Burton Richter did it the other way round: they let electrons and positrons collide and tuned the energy of the beams. At 3.1 GeV the count shot up. Both announced it on 11 November 1974.

What surprised everybody was how *narrow* it is. {@fig:resonance} showed it as a needle. A meson that heavy should fall apart at once through the strong force, like the ρ, yet the J/ψ lives about 1,600 times as long. The reason is that its charm quarks have nowhere to go. To separate, each would need a light partner, and the lightest pair of such mesons weighs $2\times1.865=3.73$ GeV. That is more than the J/ψ has. So the two quarks must first find and destroy each other, which takes a long time. All this makes sense if mesons are made of quarks, and it convinced most of those who had still doubted that quarks are real.

**The ψ(2S), at 3.7 GeV**, is the same pair of quarks in an excited state, just as an atom has excited states.

**The Υ family**, spoken "upsilon", does the same with bottom quarks. It was found at Fermilab near Chicago in 1977, with pairs of muons. From far away it looks like one spike at 9.5 GeV. Closer up there are three.

**The Z boson, at 91 GeV**, is the heavy carrier of {@ch:higgs}. CERN found it in 1983, with a handful of events in each of two experiments. In our file there are more than 200.

{{code dimuon.py | Particles from pairs of muons}}

The program has three parts. The first computes the mass of every pair, as we did by hand. The second takes a short stretch of the plot and fits a curve to it: a bell for the spike, on a sloping line for the strangers. The third prints one row for each particle: where the bell stands, how uncertain that is, the accepted value, and how many pairs lie in the bell above the line.

{{fig peaks wide | The same data, closer. Left: three states of a bottom quark and its antiquark. As in an atom, there is a ground state and there are excited ones. The gaps between them are data on the force between quarks. Right: the Z boson. Points are counts with their statistical errors, and curves are fits.}}

That makes six particles: the J/ψ, the ψ(2S), three Υ states and the Z. None of them ever reached an instrument.

::: key
A short-lived particle shows up as a spike in the invariant mass of its children. The place of the spike is its mass. The number of events in it tells how often it is made.
:::

::: cards
Q: Two muons have energies of 45.8 GeV each, and opposite momenta. What is the invariant mass of the pair?
A: 91.6 GeV. The momenta cancel, so the mass is the sum of the energies.
Q: Why can one pair of muons not prove that a particle was there?
A: Any two muons have an invariant mass, even if they come from different parents. Only a pile of pairs at the same mass shows a common parent.
Q: Why is it useful to plot pairs of equal charge as well?
A: They cannot come from a neutral parent, so they show what strangers alone look like.
Q: What is the J/ψ, and why did it matter?
A: A charm quark bound to its antiquark, found in November 1974. Its long life made sense only with a new, heavy quark.
:::

## Two ways to be wrong

Look hard at the output of the program. The J/ψ comes out at 3.093 GeV with an error of 0.001, yet the accepted value is 3.097. That is four times the error! Is the textbook wrong? To answer, we have to know what "error" means here. There are two kinds.

**The first kind comes from chance.** Split the file into 100 equal parts, and count the pairs of opposite charge between 3.0 and 3.2 GeV in each. The first ten parts give

$$79,\ 91,\ 84,\ 80,\ 88,\ 77,\ 96,\ 93,\ 94,\ 71 .$$

Same detector, same kind of collision, and still the counts jump about. They have to, because each collision decides by chance what it makes. The average of these ten is 85, and most lie within about 9 of it. That is no accident: $\sqrt{85}=9.2$. **If you expect $b$ events, you will typically see $b$ give or take $\sqrt b$.** This holds whenever many independent events each have a small chance to happen, like raindrops that fall on a tile.

So a count of 100 is uncertain by 10, which is 10%. A count of 10,000 is uncertain by 100, which is 1%. With 100 times the data you know the answer 10 times better. The same goes for the place of a spike, since it is an average over the pairs in it. Such an error is called **statistical**, and it is what the program prints.

**The second kind comes from the ruler.** Measure a table a thousand times with a ruler that has shrunk a little. The average becomes very precise, and it stays wrong. Such an error is called **systematic**. More data does not help. More data only makes it easier to see:

{{fig ruler wide | Left: the mass of the J/ψ from the first 1,563 pairs of opposite charge, then from more and more, up to all 63,946. The error bars shrink, and the result settles below the known mass. Right: all four fitted masses, compared with the known ones. Shaded: the 0.2% to which CMS had checked its scale of momentum in 2010.}}

With 1,563 pairs, everything looks fine. The known mass lies within the error bar. With all the data the bar is a third as long, and the known mass is far outside. The result did not get worse. Before, the error was hidden by chance, and now it is not.

The right side gives a clue to the cause. The J/ψ, the ψ(2S), the Υ and the Z come out too *low*, all four, by 0.13%, 0.18%, 0.18% and 0.09%. Within their errors, these could be the same number. That is what one bad ruler would do, and here the ruler is momentum. If each momentum is read 0.15% too small, every mass comes out 0.15% too small. When CMS studied its muons from 2010, it had checked this scale to 0.2%, so an error of this size is no surprise. One likely reason is that muons lose a little energy on their way through the tracker, and that this simple data set is not fully corrected for it. From this file alone we cannot be sure.

So the textbook is right, and our result should read: 3.093 GeV, uncertain by 0.001 from chance and by about 0.006 from the scale. Much of the work in a real experiment goes into the second number. One good way is to use a particle whose mass is well known, as we just did, and to correct the ruler with it.

::: cards
Q: If you expect b events, by how much will the count typically differ from b?
A: By about √b.
Q: What is the difference between a statistical and a systematic error?
A: A statistical error comes from the limited amount of data and shrinks with more. A systematic error comes from the method or instrument and does not.
Q: Four different particles all come out about 0.15% too light. What do you suspect?
A: The scale of the momentum measurement, since one wrong ruler shifts all masses by the same share.
:::

## When is a bump a discovery?

The spikes above need no argument. The Higgs boson did. It is made in one collision out of about two thousand million. And most of the time it falls apart into things that other processes make in huge numbers: more than half go into bottom quarks, and the LHC makes those all the time. So one looks for the rare cases that stand out.

{{fig ladder wide | From collisions to clues, for the data CMS took from 2016 to 2018. Of about 8 million Higgs bosons made, some 17,000 turned into two photons and about 900 into four electrons or muons, the two cleanest signs. Not all of these are recorded. The scale goes in factors of ten thousand.}}

Even these have company. In the data with which CMS found the Higgs boson in 2012, it expected about 180 Higgs bosons among its pairs of photons, spread over a few GeV. But around 125 GeV there were about 750 ordinary pairs *for each GeV*. The Higgs boson is a slight swelling on a high, smooth slope.

So the question is always: is this bump real, or luck? We have just found the measure of luck. Suppose that without a new particle you expect $b=400$ events in a stretch of the plot. Then counts between 380 and 420 are ordinary, since $\sqrt{400}=20$. One such step is called one **sigma** (σ). If you see 440, the excess is 40, or 2 sigmas. In general, an excess of $s$ events is

$$Z \approx \frac{s}{\sqrt b}$$ {#eq:signif}

sigmas. (This $Z$ is a number and has nothing to do with the Z boson.)

How do you get from a hint to an answer? Take more data. With ten times the data, $s$ and $b$ both grow by ten. But $\sqrt b$ grows only by $\sqrt{10}$, so $Z$ grows by $\sqrt{10}$ as well, from 2 sigmas to 6. If the excess was only luck, there is no $s$ that could grow. **A true bump grows with data. A false one fades.**

In the next figure, 3,000 ordinary events come in each year, and 40 from a new particle. It looks at five bins at a time. Around 125 GeV, five bins hold 253 ordinary events per year, uncertain by 16, and 34 of the new ones. So expect about $34/16=2.2$ sigmas after one year, twice that after four years, and 7.5 after twelve. Chance adds or takes away about one sigma each time.

{{widget bump | Simulated collisions pour in, with a new particle hidden among them. Collect 12 years and watch the bump grow. Then set its strength to zero, press "Start again" a few times, and see what bumps pure luck can make. | bump-p | Simulated searches. Above: counts against mass, with the curve expected without a new particle. Below: how surprising each stretch of five bins is, in sigmas. After one year the particle at 125 is one bump among several. After twelve it stands alone.}}

With the strength at zero there is no particle at all, and the violet line still has peaks. Bumps of 2 sigmas are common. Now and then there is one of 3.

### Why five sigmas

How often does luck give an excess of a certain size?

| Excess of at least | By luck, once in |
|---|---|
| 1σ | 6 |
| 2σ | 44 |
| 3σ | 741 |
| 5σ | 3.5 million |

By habit, 3σ is called evidence and 5σ a discovery. Once in 741 already sounds rare. Why be so strict?

**First, because you look in many places.** The table is right for *one* place, chosen before you look. But who searches for a particle of unknown mass looks everywhere. If you throw a die once, a six is a mild surprise. If you throw twenty dice, it would be odd to see none. In the same way, a 3σ bump *somewhere* is not rare. This is the **look-elsewhere effect**.

{{fig elsewhere wide | 20,000 simulated experiments with no new particle at all. At one mass chosen beforehand, a 3σ bump is rare. The largest bump *anywhere* between 100 and 160 GeV passes 3σ once in 19 times.}}

The grey bars count what each experiment found at 125 GeV, and they are centred on zero. The violet ones show its largest bump, wherever it was. A typical experiment has one of 2σ. And 3σ turns up in one experiment out of 19, not in one out of 741.

**Second, because $b$ may be wrong.** The formula takes it as known, but somebody had to estimate it. In 1975, the group at Fermilab that later found the Υ saw a bump near 6 GeV, in pairs of electrons and positrons. They had 12 events where they expected 4. For counts this small, {@eq:signif} needs a correction (see the box), and gives 3.2σ. Allowing for the places they had looked, they put the chance of luck at 2%, and published a new particle. It did not exist. Later the ordinary events were estimated again, and it was about 8 instead of 4. Then 12 is only 1.3σ. A systematic error had made a common thing look rare. You can check this yourself in {@fig:dimuon}: at 6 GeV there is nothing.

When the same group saw a bump at 9.5 GeV in November 1976, they were careful. They waited, improved the experiment, and took far more data. The new bump grew. It was the Υ.

### A bump that faded, and one that grew

In December 2015 the two large experiments at the LHC, ATLAS and CMS, both reported extra pairs of photons with a mass near 750 GeV. In their papers, the excess was 3.9σ for ATLAS and 3.4σ for CMS. At a fixed place, luck would do that once in 21,000 and once in 3,000 times. But when they counted all the places in which they had looked, 2.1σ and 1.6σ were left. That is once in 56 and once in 18.

Still, two experiments saw it at the same place, and theorists wrote about 500 papers to explain it. By August 2016 nearly four times as much new data had been studied, and the bump was gone. Nobody had made a mistake. It was luck, and the rules for a discovery had done their job: nobody had claimed one.

Now compare the summer of 2012. On 4 July, both experiments showed a bump near 125 GeV. The numbers here are from the papers that followed within weeks. In CMS, the bump appeared in two very different places.

- **Pairs of photons.** A small swelling on a high slope, as described above. It was worth 4.1σ. The Standard Model had led them to expect only 2.8σ, so they had some luck as well.
- **Four electrons or muons.** A Higgs boson can turn into two Z bosons, one of them far from its usual mass, and each of these into two electrons or two muons. This is very rare, but hardly anything else looks like it. Between 121.5 and 130.5 GeV, CMS expected 3.8 ordinary events and saw 9. A count alone gives 2.3σ. With the directions of the particles, which also differ, it was 3.2σ.

The two have nothing to do with each other, so luck would have to strike twice. Independent sigmas combine like the sides of a right triangle: $\sqrt{4.1^2+3.2^2}=5.2$. With three further kinds of decay, in which less was seen than expected, the paper gives 5.0σ. ATLAS, with other instruments and other people, found 5.9σ. And the two masses agreed, 125.3 and 126.0 GeV, each uncertain by about 0.6.

Is it the *Higgs* boson? A bump shows that there is a particle, and not which one. That it turns into two photons says that it cannot have spin 1, as a box below shows. Since then the bump has only grown, and the strengths with which it acts on other particles follow the line in {@fig:couplings}.

::: math The number of sigmas, done properly
For small counts {@eq:signif} is too generous. Compare how likely the observed $n$ is with and without a signal. For counts, the chance of $n$ when $\mu$ are expected is $\mu^n\e^{-\mu}/n!$. The best guess with a signal is $\mu=n$, and without it $\mu=b$. Twice the logarithm of the ratio is
$$Z^2 = 2\left[n\ln\frac nb-(n-b)\right],$$
which becomes $s^2/b$ when $s=n-b\ll b$: expand the logarithm to second order. The figures use this formula, and so do the numbers of sigmas for small counts in the text. A real analysis replaces $b$ by a model with many uncertain numbers, and refits all of them in both cases.
:::

::: math Why a particle that turns into two photons cannot have spin 1
Let the particle be at rest. The photons leave with momenta $\mathbf k$ and $-\mathbf k$, and polarisations $\boldsymbol\epsilon_1$ and $\boldsymbol\epsilon_2$, both at right angles to $\mathbf k$. The state of a spin-1 particle at rest is an arrow $\mathbf S$. So the amplitude is $\mathbf S\cdot\mathbf V$, where the arrow $\mathbf V$ has to be built from $\mathbf k$, with one factor each of $\boldsymbol\epsilon_1$ and $\boldsymbol\epsilon_2$. There are only three ways:

$$\begin{gathered}\boldsymbol\epsilon_1\times\boldsymbol\epsilon_2,\qquad (\boldsymbol\epsilon_1\cdot\boldsymbol\epsilon_2)\,\mathbf k,\\[3pt] \big[\mathbf k\cdot(\boldsymbol\epsilon_1\times\boldsymbol\epsilon_2)\big]\,\mathbf k .\end{gathered}$$

(A fourth, $\mathbf k\times(\boldsymbol\epsilon_1\times\boldsymbol\epsilon_2)$, is zero, because $\mathbf k\cdot\boldsymbol\epsilon_{1,2}=0$.) Photons are bosons, so nothing may change if we swap them. A swap exchanges $\boldsymbol\epsilon_1$ with $\boldsymbol\epsilon_2$ and turns $\mathbf k$ into $-\mathbf k$. Each of the three then changes its sign: the first through the cross product, the second through $\mathbf k$, and the third through two factors of $\mathbf k$ and one cross product. So none is allowed, and the amplitude is zero. This is the theorem of Landau and Yang. With spin 0 there is no $\mathbf S$, and $\boldsymbol\epsilon_1\cdot\boldsymbol\epsilon_2$ passes the test.
:::

::: cards
Q: You expect 400 events and see 440. How many sigmas is that?
A: 40/√400 = 2.
Q: How does the significance of a real signal grow with the amount of data?
A: Like the square root: four times the data doubles it.
Q: What is the look-elsewhere effect?
A: If you search in many places, a rare fluctuation somewhere is likely. So the bar for a discovery (5σ) must be high.
Q: Twelve events where four were expected looked like a particle at 6 GeV. What was wrong?
A: The number expected without a particle was too low. It was more like eight, and then twelve is no surprise.
Q: In which two decays was the Higgs boson seen most clearly in 2012?
A: Into two photons, and by way of two Z bosons into four electrons or muons.
:::

## The one that got away

We have a way to see almost every particle. The short-lived ones leave their children, and the others leave a track or a shower. Only the neutrino left nothing but a gap in a sum. We took it on trust that the gap is a neutrino, and we cannot say which of the three kinds it was.

Can a neutrino be caught? It can, if you have enough patience and enough material. In the late 1960s somebody began to catch neutrinos from the Sun and to count them, and found only about a third of the number that was expected. You now know what to ask. Was it luck? No, the shortage stayed, year after year. So was the experiment wrong? Was the theory of the Sun wrong, and with it the number expected? Or did something happen to the neutrinos on the way? {@ch:flavour} finds the answer.

::: problems
P: In a field of 3.8 T, a muon's track has a radius of 40 m. What is its momentum? In which layer would you measure it best?
S: $p=0.3\times3.8\times40=46$ GeV, half the mass of a Z. In the tracker, where the precision is best. The outer chambers mainly prove that it is a muon.
P: A muon has a momentum of 500 GeV. How large is its sagitta in the tracker of CMS ($L=1.1$ m, $B=3.8$ T)? If the sagitta is known to 0.05 mm, how well is the momentum known?
S: At 100 GeV it is 1.72 mm, and it goes as $1/p$, so $1.72/5=0.34$ mm. The error is $0.05/0.34=15\%$. (CMS adds the muon chambers, which are much further out, and so does better at such momenta.)
P: Across the beam, a detector sees a muon with 40 GeV to the right, and nothing else. What do you conclude? What would you conclude from two muons, with 40 GeV to the right and 40 GeV to the left?
S: The single muon needs a partner with 40 GeV to the left. If nothing was lost in a crack, that is a neutrino, and a W boson is a good guess. The two muons balance, so nothing is missing. They could come from a Z, and their invariant mass would tell.
P: Two muons fly apart back to back, each with 45.6 GeV. What is the mass of the pair? And if they fly side by side?
S: Back to back the momenta cancel, so $M=2\times45.6=91.2$ GeV: a Z at rest. Side by side, momenta add and $M$ is only twice the mass of a muon, 0.21 GeV. The angle matters as much as the energy.
P: In a window you expect 400 events and see 440. How many sigmas is that? How much more data do you need for 5σ, if the signal is real?
S: $40/\sqrt{400}=2$. Sigmas grow as the square root of the data, so $(5/2)^2=6.25$ times as much in all.
P: You search 100 separate windows for a new particle. There is none. What is the chance of at least one bump of 3σ or more?
S: The chance for one window is $1/741$. For none in 100 it is $(1-1/741)^{100}=0.874$. So at least one shows up with a chance of 13%.
P: The peak of the Z in {@fig:peaks} has a width of 2.2 GeV (the sigma of the bell curve). A true Z has a width of 2.5 GeV from its short life, measured across at half height. How well does the detector measure a mass near 91 GeV?
S: For a bell curve, full width at half height is $2.35\sigma=5.2$ GeV. Width from life and from the instrument add up in between a plain sum and a sum of squares, so the instrument contributes between 2.7 and 4.5 GeV at half height, or 1.1 to 1.9 GeV in sigma. That is 1 to 2% of the mass, in line with the errors on the momenta.
P: Use the formula in the box to check the numbers in the text: 12 events where 4 were expected, 12 where 8 were expected, and 9 where 3.8 were expected. Compare the last with {@eq:signif}.
S: $2\,[12\ln3-8]=10.4$, so $Z=3.2$. $2\,[12\ln1.5-4]=1.73$, so $Z=1.3$. $2\,[9\ln2.37-5.2]=5.1$, so $Z=2.3$. The short formula gives $5.2/\sqrt{3.8}=2.7$, which is too generous.
:::
