---
id: scale
n: 1
part: The rules
title: What is everything made of?
lede: To find out what is inside something too small to see, throw things at it and watch where they go. The smaller the detail, the more energy it takes. A century of throwing harder has left a short list of pieces.
---

What is everything made of? Take apart a coin, a leaf or your own hand, and you find atoms. Take apart an atom, and you find smaller pieces inside. This chapter follows that road as far as anyone has got. It ends at a list of 17 kinds of particle, short enough to draw on one page. Everything you have ever touched uses only a few of them.

But how can anybody know? No one has seen the inside of an atom the way you see the inside of a watch. The list rests on one method, and that method matters as much as the list: **throw something at the thing you want to know about, and work out what is inside from what comes back.** So we begin with the experiment that showed how well this works. Then we ask why it takes ever larger machines to see ever smaller things, and only then do we meet the pieces.

## Throwing things at an atom

Suppose something hangs behind a curtain, and you want to know what it is without looking. You could throw tennis balls through the curtain. If they all sail on, there is nothing much there, or something as soft as mist. If a few come straight back at you, there is something hard. Count how many come back, and you know roughly how large it is.

Around 1909 this was the state of the atom. Physicists knew that atoms exist and how large they are: a few ten-millionths of a millimetre across. They knew that every atom contains **electrons**, light particles with negative electric charge. An atom as a whole has no charge, so there had to be positive charge as well, just enough to balance. How it was arranged, nobody knew. A popular guess was that it filled the whole atom like a soft dough, with the electrons stuck in it like fruit in a pudding.

Hans Geiger and Ernest Marsden, working in Ernest Rutherford's laboratory, had something to throw. Some radioactive atoms shoot out **alpha particles**: small, positively charged scraps, about 7,300 times as heavy as an electron, flying at some 19,000 km per second. Geiger and Marsden aimed them at thin sheets of metal. Around the metal they moved a small screen that gives off a faint flash wherever an alpha strikes it, and they counted the flashes through a microscope.

Nearly all the alphas went through the metal almost as if it were not there. But a few came *back*. With a piece of platinum it was about 1 in 8,000.

One in 8,000 may not sound like much. To see why it finished off the pudding, we have to ask what it takes to turn an alpha round.

## Why a pudding cannot throw anything back

What in an atom could turn an alpha round? Not the electrons. An alpha that meets an electron is like a 7 kg bowling ball that meets a paper clip. The clip flies off and the ball rolls on. Only the positive charge can do it. The alpha is positive too, and charges of the same sign push each other apart. The question is whether they push hard enough.

Think of the push as a hill. An alpha that flies towards positive charge is like a ball rolling uphill: it slows down as it climbs. If its energy of motion runs out before it reaches the top, it rolls back. If the hill is too low, it goes over and carries on.

How high is the hill? That depends on how close you can get to the charge. The energy needed to approach a lump of charge grows as the distance shrinks: half the distance, twice the energy. Now compare two gold atoms with the *same* total charge.

- **In the pudding**, the charge is spread over the whole atom. The alpha can never get close to all of it at once. Inside the dough, part of the charge lies behind the alpha and pushes it onwards. The hill is wide and low.
- **If all the charge sits in one tiny lump**, the alpha can come close to the whole of it. The hill keeps rising, and rising, until the alpha has nothing left to climb with.

{{fig hill wide | The hill that an alpha has to climb in a gold atom, computed. Each step on either scale is a factor. Dashed: with the charge spread through the atom, the top is 3,000 times too low to stop the alpha. Solid: with the same charge in a tiny nucleus, the alpha runs out of energy about 30 fm from the centre, and turns back.}}

{@fig:hill} gives the heights in MeV, the unit of energy from {@ch:start}: one MeV is what an electron gains from a million volts. The distances are in **femtometres** (fm), a millionth of a millionth of a millimetre. A gold atom is about 140,000 fm in radius. The alphas have an energy of 7.7 MeV. The pudding's hill is only 0.0024 MeV high at the very top. For the alpha that is a bump in the road.

::: math How high is the hill?
Two charges of $Z_1$ and $Z_2$ units, at a distance $r$, have the electric energy

$$U(r) = \frac{Z_1Z_2\times 1.44\ \text{MeV fm}}{r}.$$

The number 1.44 MeV fm is the strength of the electric force between two single charges, in the units of this booklet. The alpha has $Z_1=2$ and the gold nucleus $Z_2=79$, so $U = 227.5\ \text{MeV fm}/r$.

**Lump.** The alpha stops where $U$ equals its energy: $r = 227.5/7.7 = 29.5$ fm.

**Pudding.** Outside a ball of charge of radius $R$, the energy is the same as if all the charge were in the middle. Inside, the push fades in step with the distance from the centre, because only the charge further in counts. Adding up the push all the way to the centre gives $U(0) = \tfrac32 \cdot 227.5/R$. With $R = 140{,}000$ fm this is 0.0024 MeV.
:::

Could many small pushes add up to a large one? The gold sheets were about 1,500 atoms thick, so an alpha passes many atoms. But a single pudding turns it by a hundredth of a degree at most, now to one side and now to the other. Such steps mostly undo one another. After 1,500 of them you expect to be off by less than half a degree. Nothing adds up to a full turn.

So the alphas that came back must each have met one thing, in one place, that held enough charge to stop them. It must also be heavy. If you throw a tennis ball at another tennis ball, it is the target that flies off. For the alpha to come back, the target has to be much heavier than the alpha. In 1911 Rutherford drew the conclusion: an atom has a tiny, heavy, charged centre, now called the **nucleus**.^[Rutherford's paper of 1911 leaves open whether the centre is positive or negative. A strong pull can swing an alpha round and send it back too, and the angles come out the same.]

{{fig rutherford wide | Computed paths of alpha particles past a gold atom. Left: if the charge filled the whole atom, nothing would be turned back. Right: with the same charge in a nucleus, close shots turn sharply. The left picture is 3,000 times wider than the right one.}}

## From flashes to a size

The experiment also tells how *small* the nucleus must be. For that we need the link between two things: how well an alpha is aimed, and how far it is turned.

{{fig aim | What "aim off by" means. It is how far the alpha would pass from the centre if nothing pushed it. This one, computed for gold, is off by 30 fm, and by the time it is far away it has turned by 52 degrees.}}

The program below follows single alphas past both kinds of atom. It knows only that like charges repel, with a force that becomes four times as strong at half the distance. The first column is the aim.

{{code rutherford.py | Pudding or nucleus?}}

Read the table from the top. An alpha that misses the centre by 1,000 fm hardly notices either atom. Now look at the last column. As the aim gets better, the nucleus turns the alpha further: 17 degrees at 100 fm, 52 at 30 fm, and more than 90 degrees once the aim is within 14.8 fm. That last group is what we call thrown back.

Nobody can aim an alpha at one nucleus. The beam is a random rain, spread evenly over the sheet. So the chance of coming back is just a matter of area. Around each nucleus, draw a disc of radius 14.8 fm across the beam. An alpha that hits a disc comes back, and one that hits no disc does not. Add up the discs of all the atoms, one layer behind another, and they cover 1/62,000 of the sheet. That is the last line of the program. Turn the argument round, and you see what Geiger and Marsden had in their hands: **counting the alphas that come back measures the size of something nobody can see.**

How does this compare with the real count? For gold of this thickness, Rutherford's paper gives about 1 in 20,000 turned through an average of 90 degrees. The paper does not say where it draws the line, so the two numbers do not mean quite the same thing. In our model, 1 in 21,000 is turned by more than 60 degrees, and the average angle of those is 86. The nucleus passes the test. The pudding, which predicts none at all, fails it.

It helps to put the sizes on a human scale. Let the atom be a stadium 100 m in radius. Then its nucleus is a pea, 5 mm in radius, in the middle of the field. All the positive charge and nearly all the mass of the stadium are in the pea. The rest holds only a few electrons.

::: key
Throw something at the unknown, watch what changes, and reverse engineer what must be inside. This is the pattern for all of particle physics.
:::

Now try it. In {@fig:scatter} you control the hidden charge and the beam. Start with the small ball, and find the few paths that come back. Then make the ball larger while the energy stays at 8 MeV. Somewhere above 40 fm the last returning alpha disappears: the hill has become too low. Now raise the energy to 30 MeV, and you can tell a much smaller ball from a point.

{{widget scatter | Shoot at a hidden charge. Change its size and the energy of the beam, and watch the angles. When does a hard centre start to look like a soft one? | scatter-p | The same beam and charge, for three sizes of the ball of charge. A small target throws some particles back. A large one only nudges them. The angles tell you the size without ever seeing the target.}}

That last step holds a lesson. Rutherford's alphas stopped 30 fm from the centre of a gold nucleus, which we now know to have a radius of 7 fm. They never touched it. All they could say was "smaller than about 30 fm". **To learn more about the small thing, you need more energy.**

::: cards
Q: What did alpha particles bouncing back from metal foil show?
A: The atom's positive charge and nearly all its mass sit in a tiny nucleus, not spread through the atom.
Q: Two atoms hold the same charge, one spread out and one in a tiny lump. Why can only the lump turn an alpha back?
A: The alpha can come close to all of the charge at once, so the energy hill gets high enough to stop it.
Q: Alphas are aimed at random. How does the share that bounces back give a size?
A: It is the share of the sheet's area covered by the discs, one around each nucleus, inside which an alpha is thrown back.
Q: Roughly how large is a nucleus compared with its atom?
A: A few fm against about 100,000 fm: a pea in a stadium.
:::

## Why small needs energy

There is a second reason why small things need energy, and it is deeper, because no trick gets round it. Why did Rutherford not just use a better microscope?

A microscope uses light, and light is a wave. Watch waves at a pier. A long, slow swell rolls past a thin wooden post as if the post were not there. Behind the post, the water shows no trace of it. Short ripples do notice the post. They bounce off it and leave a calm patch behind. So a wave tells you about the things that are about as large as its wavelength, the distance from one crest to the next, or larger. **What is much smaller than the wavelength leaves no mark on the wave.**

{{widget probe | A wave meeting a hard disc, computed. The right side shows how strong the wave is along the gold edge, where a screen would stand. Make the wavelength longer and find where the disc stops leaving a mark. Then take the disc away, and see whether the screen can tell. | probe | A wave meeting a hard disc, computed. Left: the wavelength is much longer than the disc, and the wave closes up behind it almost as if nothing were there. Right: a short wavelength casts a shadow, so it can report the disc's shape.}}

Green light has a wavelength of 500 nm (millionths of a millimetre). That is almost 2,000 times the width of a gold atom. To green light an atom is a very thin post in a very long swell. No lens can help, because the information about the atom's shape is not in the light.

So we need shorter waves. Here two facts come in that this booklet has to borrow from {@ch:quantum}. First, *everything* travels as a wave, not only light: electrons and alphas do too. Second, the wavelength shrinks as the **momentum** $p$ grows. Momentum is what makes a moving thing hard to stop. It is larger for heavier and for faster things. So a hard throw is a short wave. The finest detail that a probe can show is about

$$d \approx \frac{\hbar}{p} \approx \frac{\hbar c}{E} = \frac{197\ \text{MeV fm}}{E}.$$ {#eq:probe}

Read it from left to right. $\hbar$ is Planck's constant, the fixed number that links momentum to wavelength.^[The wavelength itself is $2\pi\hbar/p$, about six times $d$. Where exactly you say that a detail is lost is a matter of taste, so take $d$ as a guide and not as a sharp limit.] It is divided by the momentum, so more momentum means finer detail. The second step replaces momentum by energy $E$. It holds for light, and for anything that moves at nearly the speed of light, as the particles in large accelerators do. The last step puts in the value of $\hbar c$.

Try it on Rutherford's alphas. They are slow enough that we have to use $\hbar/p$, and that gives 0.8 fm. So their waves were short enough to notice a nucleus of 7 fm. What kept them from its surface was only the push of the charge. Now see what other probes can do:

| Probe | Energy of each particle | Finest detail | Enough to see |
|---|---|---|---|
| Green light | 2.5 eV | 80 nm | a virus, roughly |
| X-rays | 10 keV | 0.02 nm | how atoms are arranged |
| Electrons at Stanford, 1968 | 20 GeV | 0.01 fm | the inside of a proton |
| Pieces of protons at the Large Hadron Collider | 2 TeV | 0.0001 fm | the smallest scale so far |

::: key
Small distances mean high energies. To see details of size $d$ you need a probe of energy about $\hbar c/d$. An accelerator is a microscope.
:::

That is why the machines are so large. It takes a long track to give a particle that much energy. And "microscope" has to be taken with care, because no picture of the particle comes out. What comes out is what Geiger and Marsden had: counts, angles and energies, from which people work out what was there.

{{fig zoom wide | From people to the smallest distance ever probed. Each tick is a factor of a hundred, and gold marks the energy needed to see that size, from the equation above. Left of the dashed line there may be something, but no experiment has reached it yet.}}

::: cards
Q: Why can no lens show an atom in green light?
A: The wavelength is almost 2,000 times the atom's width, so the atom leaves no mark on the wave.
Q: What energy do you need to see details of size d?
A: About ħc/d, with ħc = 197 MeV fm. Smaller details need more energy.
Q: What comes out of an accelerator instead of a picture?
A: Counts, angles and energies of what flies out, from which the inside is worked out.
:::

## Hitting the proton

With more energy, people went on taking things apart. The nucleus turned out to be made of two kinds of particle of nearly the same mass: **protons**, each with a charge of $+1$, and **neutrons**, with none.^[Charges in this booklet are counted in units of the proton's. The electron has $-1$.] Gold has 79 protons, and that is the 79 in the hill of {@fig:hill}. For a while protons and neutrons looked like the end of the road.

Then the experiment of 1909 was done again, one level further down. In 1967 and 1968, physicists at Stanford in California fired electrons at protons, from an accelerator two miles long. Most of them expected a proton to be a soft thing with its charge smeared out, a pudding once more. A soft proton can hardly ever knock an electron hard. But hard knocks came 10 to 100 times as often as the pudding allowed. There were small, hard things inside the proton.

They are called **quarks**. A proton contains three of them, held together by particles called **gluons**. Nobody has ever pulled a single quark out. {@ch:colour} explains why, and also shows that the inside of a proton is busier than "three" suggests.

And there, for now, it stops. Electrons and quarks have been probed down to about $10^{-19}$ m, the dashed line in {@fig:zoom}. No size and no parts have shown up. We call such things **elementary**. The word means "no parts found so far". Atoms were once thought to have no parts either.

## The pieces you are made of

Which elementary particles does it take to build the world you know? Three for matter, and you can check the bookkeeping yourself.

- The **up quark** has the charge $+\tfrac23$.
- The **down quark** has the charge $-\tfrac13$.
- The **electron** has the charge $-1$.

Quarks come in threes. Two ups and a down make $\tfrac23+\tfrac23-\tfrac13 = 1$, a proton. Two downs and an up make $\tfrac23-\tfrac13-\tfrac13=0$, a neutron. Protons and neutrons make nuclei. Put electrons round a nucleus, as many as it has protons, and you have an atom with no charge left over. That covers every atom there is, in you, in the air and in the stars.

There is a fourth member of the family, and you find it when a neutron falls apart. A neutron on its own lasts about 15 minutes on average. Then one of its down quarks turns into an up quark, and the neutron has become a proton. The charge has gone up by one, so something must carry $-1$ away. That is an electron. But careful measurements showed that some energy was missing every time. A second particle takes it, with no charge and almost no mass, and it leaves without a trace. It belongs to the **neutrinos**.^[To be exact, it is an *antineutrino*. Every kind of matter particle has a twin with opposite charges, its antiparticle. {@ch:dirac} shows why they must exist.]

{{fig build wide | Left: how quarks add up to a proton. Right: a neutron on its own turns into a proton. One down quark becomes an up quark, and an electron and an antineutrino fly off. Count the charges on each side of the arrow: 0 before, and 1 − 1 + 0 = 0 after.}}

Neutrinos are hard to notice because they hardly touch anything. About $6\times10^{10}$ of them, made in the Sun, pass through your thumbnail each second, and go on through the Earth.

Up, down, electron, neutrino: with these four, ordinary matter is complete.

## Two heavier copies

Nature did not stop at four. For each of them there are two more, with the same charge and the same forces, and only a larger mass. The three sets are called **families**.

The first of these copies to turn up was the **muon**, a heavy electron with 207 times the mass. It was found among particles that rain down from the sky, and nothing in the theory of the time had any use for it. The physicist Isidor Rabi is said to have asked: "Who ordered that?"

The heavy copies are not found in ordinary matter, because they do not last. Made in a collision, they fall apart in a fraction of a second. Apart from some neutrinos, what is left in the end belongs to the first family. Nobody knows why there are three families. We come back to it in {@ch:flavour}.

{{fig cast wide | Every elementary particle known, as of December 2026. Matter comes in three columns that differ only in mass. The area of each disc is proportional to the mass. Dots mark particles too light to draw: the top quark weighs 340,000 times as much as the electron, and neutrinos at most a millionth of it. Antiparticles are not drawn.}}

## What holds it together

Pieces alone make no world. Something has to hold them together, and Rutherford's nucleus shows that electricity is not enough. A gold nucleus packs 79 protons into a ball of 7 fm. They all repel one another. By the hill of {@fig:hill} it should fly apart at once. So there must be another force, stronger than electricity at this distance. And it must fade quickly further out, or Rutherford's alphas would have felt it at 30 fm.

Four forces are known, and three of them are on the chart:

- **Electromagnetism** holds electrons to nuclei, and atoms to one another. It is behind light, chemistry, and the floor that keeps you from falling. Its particle is the **photon**, the particle of light.
- The **strong force** holds quarks together in protons and neutrons, and what leaks out of them holds the nucleus together. Its particles are the eight **gluons**.
- The **weak force** can do what the others cannot: turn one kind of matter into another. It turned the down quark into an up quark a moment ago. Its particles are the **W** and the **Z**.
- **Gravity** is not on the chart. It is so weak between single particles that no experiment has seen it at work there, and it does not fit the pattern of the others. We come to it in {@ch:gravity}.

What does it mean for a force to have a particle? A charge does not push another one directly across empty space. It disturbs something that fills the space between them, a **field**, and the field pushes the other charge. A field can also ripple by itself, without any charge nearby, and such a ripple is what we call the force's particle. {@ch:forces} builds this up from the start.

One disc on the chart is neither matter nor the particle of a force in this list. The **Higgs boson**, found in 2012, is a ripple in the field that gives the other elementary particles their masses. {@ch:higgs} is about that field.

::: cards
Q: What are a proton and a neutron made of?
A: Quarks: up-up-down and up-down-down, held together by gluons.
Q: A neutron turns into a proton. Which two particles fly off, and what is each needed for?
A: An electron, which balances the charge, and an antineutrino, which carries the missing energy.
Q: What distinguishes the three families of matter particles?
A: Only their masses (and how they mix). Charges and forces are the same.
Q: How do we know that there is a strong force?
A: The protons in a nucleus repel one another, so something stronger must hold them together.
:::

## Masses without a pattern

The charges on the list are tidy: $+\tfrac23$, $-\tfrac13$, $-1$ and 0, the same in every family. The masses are not.

{{fig masses wide | The masses on a scale where each step is a factor of ten. They cover at least eleven factors of ten, with a wide gap between neutrinos and everything else. The theory in this booklet accepts these numbers but does not explain them.}}

Compare the lightest and the heaviest in {@fig:masses}. If a neutrino at the upper limit weighed as much as a grain of sand of one milligram, a top quark would weigh nearly 400 tonnes, as much as ten 40-tonne lorries. Yet both are elementary, and neither has a size that anyone has found. Whatever mass is, it is not a matter of how much stuff is packed inside.

## Three questions

A list is not an explanation. This booklet is about three questions behind {@fig:cast}. You will not be able to make full sense of the answers yet. They are here so that you know where the road goes.

1. **What is a particle?** Two coins from the same mint differ in a thousand scratches. Two electrons do not differ at all, wherever they come from. Why are they *exactly* alike? Because, as {@ch:fields} shows, they are ripples of one and the same field.
2. **Where do forces come from?** Why these forces, with these particles? {@ch:gauge} finds them in an unlikely place: in the freedom to choose your conventions differently at each point of space.
3. **Why do things have mass?** The Higgs field is only part of the answer, and for you a small one. The masses of the three quarks in a proton add up to about 9 MeV. The proton has 938. The other 99% must come from somewhere else, and {@ch:colour} finds it.

The third question has a clue in it that we can follow right away. These masses are given in electronvolts, a unit of *energy*. And the heavy particles on the chart are not found lying about. They are made: in a hard enough collision, energy of motion becomes the mass of new particles. But how can motion turn into matter, and how much energy does a given mass cost? Such collisions happen at nearly the speed of light, where space, time and energy do not behave as in daily life. {@ch:spacetime} finds the answer.

::: cards
Q: How much of the proton's mass is the mass of its quarks?
A: About 1%: 9 of 938 MeV.
Q: Where do the particles of the second and third family come from, if ordinary matter has none?
A: They are made in collisions, where energy of motion becomes mass.
:::

::: problems
P: You make the gold foil twice as thick. What happens to the share of alphas thrown back? Why does this rule fail for a sheet as thick as a coin?
S: Twice as many nuclei lie in the way, so the discs cover twice the area: about 2 in 62,000, or 1 in 31,000. In a thick sheet, discs begin to hide behind one another. Well before that, the alphas lose their energy to the many electrons they brush aside, and stop inside the metal.
P: Which charges can you make from three quarks, if each is an up or a down?
S: Three ups: $+2$. Two ups and a down: $+1$, the proton. One up and two downs: $0$, the neutron. Three downs: $-1$. The steps are always whole numbers, because swapping an up for a down changes the charge by exactly 1. The first and the last exist too. They are short-lived particles named $\Delta^{++}$ and $\Delta^-$.
P: Replace the gold ($Z=79$) by aluminium ($Z=13$). How close must the aim be now to throw back an alpha of 7.7 MeV, and how much rarer is that for each atom? The program finds that the distance is $\tfrac12\times2Z\times1.44/7.7$ fm. Treat the nucleus as fixed.
S: $13\times1.44/7.7 = 2.4$ fm instead of 14.8 fm. The area of the disc goes with the square, so it is $(79/13)^2\approx37$ times smaller. This is why heavy metals make the best targets for this experiment. (An aluminium nucleus is only about seven times as heavy as an alpha, so in truth it recoils, which changes the angles a little.)
P: The proton has a radius of about 0.84 fm. What energy must an electron have to see structure one tenth that size?
S: From {@eq:probe}, $E\approx 197/0.084 \approx 2{,}300$ MeV, or 2.3 GeV. Experiments that found the quarks in the late 1960s used electrons of up to about 20 GeV.
P: How close does an alpha of 7.7 MeV get to the centre of a gold nucleus ($Z=79$) when aimed straight at it? Compare with the nucleus's radius of 7 fm. What if it had 30 MeV?
S: It stops where all its energy has gone into pushing against the charge: $r = 2\times79\times1.44/7.7 = 29.5$ fm, four times the nuclear radius. So Rutherford's alphas never touched gold's nucleus, and could only say that it was smaller than about 30 fm. At 30 MeV, $r=7.6$ fm: they begin to touch, and the angles start to depart from those of a point.
P: A mosquito of 2.5 mg flies at 0.4 m/s. What is its kinetic energy in TeV? Why does it not make Higgs bosons when it hits a wall?
S: $\tfrac12(2.5\times10^{-6})(0.4)^2 = 2\times10^{-7}$ J $= 1.25$ TeV. The mosquito shares this among some $10^{20}$ atoms, so each collision has a tiny fraction of an eV. What counts is energy *per particle*, in one spot.
:::

