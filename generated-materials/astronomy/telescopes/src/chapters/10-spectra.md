---
id: spectra
n: 10
part: Measuring
title: Splitting light
lede: An image tells you where a star is. Its spectrum tells you what it is made of, how hot it is and how it moves, down to the speed of a walk.
---

By now we can say that a star is there, and how bright it is. But we have counted every photon the same way, whatever its colour. That threw away most of the message. A star is a mere dot in almost any telescope, and yet its light can tell you which elements it contains, how hot its surface is, and whether a planet is circling it. **All of that is written in the colours.**

This chapter reads them. First we need to know what the message looks like, and why atoms write it. Then we build the instrument that spreads light into its colours, and find out what sets its sharpness. At the end we use it to measure the speed of a star to about one metre per second, from a shift a thousand times smaller than a pixel.

For a long time nobody expected this. In 1835 the philosopher Auguste Comte wrote about the stars that "we shall never be able by any means to study their chemical composition". It took 24 years to prove him wrong.

## The missing colours

Spread sunlight into a rainbow, very finely, and something is wrong with it. In 1814 Joseph von Fraunhofer mapped more than 500 thin dark lines across it. At these exact colours, light is missing. Who took it?

Gustav Kirchhoff and Robert Bunsen, a physicist and a chemist in Heidelberg, found the answer in 1859 with a flame. Put table salt into a flame, and the sodium in it shines at two close wavelengths in the yellow, 589.0 and 589.6 nm. The Sun has two dark lines at the same place. So Kirchhoff sent sunlight through the salted flame. You might expect the yellow light of the flame to fill the gaps. What happened was the opposite: the dark lines got *darker*. Sodium takes out of a stronger light the same colours that it gives off by itself. There had to be sodium vapour in front of the Sun's bright surface.

So a dark line is a fingerprint. But why should an atom care about the exact colour?

### An atom is a ladder

In {@ch:detectors} a photon freed an electron from silicon. Any photon with more than the necessary energy would do. In a single atom the rules are stricter. Its electron can have only certain energies, like someone on a ladder who can stand on the rungs and nowhere between them. To climb, the electron must get exactly the difference between two rungs. A photon that brings a little too much or too little is not absorbed at all.

{{fig ladder wide | Left: the ladder of hydrogen. Four climbs that start on the second rung are drawn in the colour of the photon that pays for them. Right: what these climbs do to light. The wavelengths under the strips are those of the four climbs.}}

Hydrogen has the simplest ladder. Read the energies in {@fig:ladder}. From the second rung to the third it is $12.1 - 10.2 = 1.9$ eV, or 1.89 eV with more digits. Which colour is that? By {@eq:energy}, $1.24/1.89 = 0.656$ µm, a red. The next climbs work the same way:

| Climb | Energy | Wavelength |
|---|---|---|
| rung 2 to 3 | 1.89 eV | 656 nm, red |
| rung 2 to 4 | 2.55 eV | 486 nm, blue-green |
| rung 2 to 5 | 2.86 eV | 434 nm, violet |
| rung 2 to 6 | 3.02 eV | 410 nm, violet |

All four are among Fraunhofer's dark lines. Note that a line does not belong to one rung. It belongs to a *pair* of rungs, and its colour is the difference between them. Other atoms have other ladders, so each element has its own set of lines. No two sets are alike.

Now follow the light through the right side of {@fig:ladder}. The hot, dense body of a star shines in every colour. Around it lies a thinner and cooler layer of gas. An atom there takes a photon of the right colour out of the beam and climbs. Soon it falls back and gives off a photon of the same colour. Then why is anything missing? Because the new photon goes off in a *random* direction, and hardly ever in ours. Seen against the star, the gas makes dark lines. Look at a cloud of hot gas with dark sky behind it, and you see only what the atoms give off: bright lines on black. Glowing nebulae look like this.

::: history An element from the sky
During an eclipse in 1868, Jules Janssen saw a bright yellow line in the gas at the edge of the Sun. It was close to the two lines of sodium, but not on them. Norman Lockyer found it too, two months later. No known element had a line there. He concluded that it came from a new one and named it after the Greek word for the Sun: helium. In 1895 William Ramsay isolated the gas on Earth, from a mineral that contains uranium.
:::

### What a line does not tell you

It is tempting to read the strongest lines as the most common elements. For a long time astronomers did. In the Sun's spectrum, two violet lines of calcium are much stronger than any line of hydrogen. So is there more calcium?

Look at the ladder once more. The visible lines of hydrogen all start on the *second* rung. An electron at rest sits on the first, and to reach the second takes 10.2 eV. Only the heat of the gas can put it there. At the Sun's surface, 5,800 degrees above absolute zero, a typical share of heat energy is 0.5 eV, twenty times too little. Only about 5 hydrogen atoms in a billion stand on the second rung. The lines of all the others lie in the ultraviolet.^[The share on rung 2 is $4\,\e^{-10.2\,\text{eV}/kT}$ of that on rung 1, where $kT$ is the typical heat energy: 0.50 eV at 5,800 degrees and 0.83 eV at 9,600.] Calcium needs no such help, because its two violet lines start at the bottom of its ladder.

In 1925 Cecilia Payne worked this out for many elements. Her result was that stars are made mostly of hydrogen and helium. The leading expert called it "clearly impossible", and she added to her thesis that it was "almost certainly not real". It was right. In the Sun there are 500,000 hydrogen atoms for each atom of calcium.

The same argument turns lines into a thermometer. In a star of 9,600 degrees, some 3,600 times more hydrogen atoms stand on the second rung, and the hydrogen lines are huge. In much hotter stars the lines fade again, because heat tears most of the electrons off altogether. **So the pattern of lines tells you which elements are there, and their relative strengths tell you how hot the gas is.** Only when you know the temperature can you say how much there is of each element.

::: cards
Q: Why does an atom absorb only certain exact colours?
A: Its electron can have only certain energies. A photon is absorbed only if its energy equals the difference between two of them.
Q: Gas in front of a star absorbs light and soon gives it off again. Why is there still a dark line?
A: The light is given off in random directions, so hardly any of it continues towards us.
Q: When does a gas show bright lines, and when dark ones?
A: Bright when it is hot and seen against a dark sky. Dark when it is seen in front of a hotter source that shines in all colours.
Q: Calcium lines in the Sun are stronger than hydrogen lines, though hydrogen is 500,000 times more common. Why?
A: Hydrogen's visible lines start on its second rung, which only about 5 atoms in a billion have reached at the Sun's temperature.
:::

## Making a rainbow

To read the lines, we must send each colour in its own direction. A glass prism does that, but weakly: {@ch:designs} found that glass bends blue and red by slightly different amounts. There is a stronger way. It uses the fact that light is a wave, and colours are different lengths of that wave.

Take a mirror and scratch fine parallel grooves into it, all at the same distance from their neighbours. This is a **grating**.^[Many gratings are transparent, with the grooves in glass. The argument is the same. A CD is a grating too, and shows you rainbows.] Each groove is only a few wavelengths wide. Light from such a narrow strip spreads out widely ({@ch:diffraction}), so every groove sends light in many directions at once. In which directions do they work together?

{{fig grooves wide | Left: light falls straight onto two grooves a distance d apart. Towards the angle β, the light from the left groove has the red piece further to go. Right: the brightness in each direction for two colours, with 2, 8 and 80 grooves. Computed for 600 grooves per millimetre.}}

On the left of {@fig:grooves}, the light from one groove has further to go than that from the next. The extra path is $d\sin\beta$. If it is one whole wavelength, crest falls on crest and the two add up. With 600 grooves on each millimetre, $d$ is 1,667 nm. Light of 500 nm is then in step where $\sin\beta = 500/1667 = 0.30$, at 17.5°. For 520 nm it is $0.312$, at 18.2°. So the two colours leave in different directions.

But look at the top right. With two grooves, the bright regions are so wide that the two colours cannot be told apart. These are the fringes of two holes from {@ch:diffraction}. So why do more grooves help? Think of the chain of arrows, one arrow for each groove. Exactly at 17.5° they all point the same way. Go a little to the side, and each arrow is turned slightly against the one before. With 2 grooves, a slight turn changes hardly anything. With 80 grooves, the slight turns add up over the whole chain. It curls into a circle, and the light is gone. **Many grooves are strict.** They agree in one direction and cancel right beside it.

If the light comes in at an angle too, the ways in are also unequal. With $\alpha$ for the angle in and $\beta$ for the angle out, both measured from the perpendicular, the condition becomes

$$m\lambda = d\,(\sin\alpha + \sin\beta).$$ {#eq:grating}

In words: the extra path between neighbours is a whole number $m$ of wavelengths. This number is called the **order**. We used $m=1$. In order 2, neighbours are two wavelengths out of step, which also means crest on crest, and 500 nm leaves at 37°. In order 0 there is no difference in path for any colour, so all leave together. It is just a reflection, and useless here.

### How many grooves do you need?

The two yellow lines of sodium are 0.6 nm apart, about a thousandth of their wavelength. How many grooves does it take to separate them?

Look in the direction where 589.0 nm is in step. In first order, each groove is one wavelength later than the one before. For 589.6 nm, each step misses by a thousandth of a turn. After 1,000 grooves these misses add up to a full turn, and the chain closes. The second colour is dark just where the first one is brightest. So about 1,000 grooves do it. In second order each step contains two wavelengths and misses by twice as much, and 500 are enough.

In general, colours that differ by the share $1/(mN)$ can be separated by $N$ grooves in order $m$. A grating 10 cm wide with 600 grooves per millimetre has 60,000 of them. It could separate colours that differ by one part in 60,000. As we will see, the star does not let it.

::: cards
Q: State the grating equation.
A: mλ = d (sin α + sin β). Neighbouring grooves differ in path by a whole number m of wavelengths, the order.
Q: Why does a grating need many grooves and not just two?
A: Each arrow is turned slightly against the one before. Over many grooves the turns add up, so the light cancels very close to the bright direction, and nearby colours separate.
Q: How finely can N grooves separate colours in order m?
A: Down to a difference of one part in mN.
:::

## The whole instrument

A grating sends each colour in its own direction only if all the light arrives from *one* direction. The light at a telescope's focus does not. It comes in as a cone. So more parts are needed, and together they make a **spectrograph**.

{{fig spectrograph wide | A spectrograph, drawn with a transparent grating. The slit selects a thin strip of sky. The collimator makes its light parallel, the grating sends each colour in its own direction, and the camera brings each direction to its own spot.}}

Follow the light in {@fig:spectrograph} from left to right.

1. The telescope makes its image of the star on a plate with a narrow **slit**, and only the light in the slit goes on.
2. Behind it the light spreads out again. A lens or mirror at the right distance makes the rays parallel. It is called the **collimator**, and does what the eyepiece does in {@ch:rays}.
3. The grating turns each colour by its own angle. All rays of one colour stay parallel.
4. The camera brings parallel rays to one point ({@ch:rays}). So each colour gets its own place on the detector.

The detector is still colour-blind. Now it does not matter: the *position* of an electron tells you the colour of its photon.

Why the slit? A camera makes an image of whatever sits at the entrance, one image in each colour, and puts these images side by side.

{{fig slitlines wide | What a lamp with five exact colours looks like through three entrances. The third and fourth colours are close together. A drawing, not a simulation.}}

With a round hole as the entrance, {@fig:slitlines} shows five round spots, and two of them overlap. With a narrow slit, there are five thin lines. **A spectral line is a line because the slit is one.** It is a picture of the slit. That is why the slit must be narrow, whatever the grating can do.

It is a common mistake to think that the slit or the grating makes the dark and bright lines. They only sort what arrives. Light a white-hot wire in front of the same instrument, and you get a rainbow without a single line.

## Resolving power

How sharp is a spectrum? Take the smallest difference in wavelength $\Delta\lambda$ that you can still separate, and compare it with the wavelength itself. This is the **resolving power**

$$R = \frac{\lambda}{\Delta\lambda}.$$ {#eq:R}

To separate the two sodium lines you need $R = 589/0.6$, about 1,000. A large $R$ means a fine spectrum.

In the live version of {@fig:slit} you can build a spectrograph. The star has three strong lines, which come from magnesium, and many weak ones.

{{widget slit | A spectrograph on a telescope. Above, the strip of light on the detector. Below, its brightness along the strip. The readings show the resolving power, and what limits it. | slit-p | The same made-up star at three resolving powers. At R = 500 the three strongest lines merge into a dip. At 100,000 every line has a depth and a shape.}}

1. **Open the slit from 0.8″ to 1.6″.** Now 98% of the starlight gets through, not 76%. But the resolving power falls from 5,581 to 5,074, and "Set by" changes from the slit to the star's image. Once the slit is wider than the star, the star itself is the entrance.
2. **Close it to 0.2″.** The resolving power is four times what it was at the start, and weak lines come out. You pay with light: only 23% is left.
3. **Now make the star sharper**, 0.2″ in place of 0.8″. The lines stay sharp, and the light comes back. Adaptive optics can do this.
4. **Go back to 0.8″ for both, and make the telescope 39 m wide.** The resolving power drops to about 1,100. A larger telescope makes the spectrum *worse*. We will see why.

### What each step costs

How much resolving power should you ask for? It depends on what you want to know:

| $R$ | Good for |
|---|---|
| 100 | faint galaxies: distance and rough type |
| 2,000–5,000 | galaxies: composition, rotation, age |
| 20,000–50,000 | stars: chemistry element by element |
| 100,000 and more | planets: tiny motions of their stars, and their own air |

Why not always take the largest? Say that a faint galaxy gives you 56,000 photons between 400 and 700 nm. At $R=100$ this range has 56 separate pieces. Each piece gets 1,000 photons, with a scatter of $\sqrt{1000} = 32$, or 3%. That is a decent spectrum. At $R=100{,}000$ the range has 56,000 pieces, with one photon in each. Every pixel also adds its read noise of a few electrons ({@ch:detectors}). The spectrum is buried. **Finer spectra need brighter objects**, larger telescopes or longer nights.

### Why spectrographs grow with telescopes

Now to the puzzle in the last task. The culprit is the trade from {@ch:rays}: whatever makes a beam $M$ times narrower makes all angles in it $M$ times larger.

A telescope of 8 m collects a beam 8 m wide. No grating is that large. Say that the collimator makes a beam of 20 cm, 40 times narrower. Then all angles are 40 times larger. A slit that is 0.4″ wide on the sky looks 16″ wide to the grating. Light therefore reaches the grating from directions that differ by 16″, and each colour leaves smeared over about 16″. To be seen as separate, two colours must leave in directions further apart than that.

How far apart does a grating send them? For two colours that differ by one part in 100,000, a grating tilted by 45° manages only 4″. If it is tilted steeply, by 76°, it manages 16″. Just enough. That is why sharp spectrographs use steep gratings.

And now replace the 8 m telescope by one of 39 m. For the same beam, all angles are magnified 195 times, and the slit looks 78″ wide. To get the sharpness back, the beam must be as much wider as the telescope is: 1 m in place of 20 cm. **The spectrograph has to grow with the telescope.**

There are two ways out. One is to cut the light of the star into narrow strips and lay them end to end, so that a wide star passes a narrow slit without loss. The spectrograph ESPRESSO, on the 8 m telescopes in Chile, cuts the beam in a similar way. Without this trick, its builders say, the grating would have to be 60 cm by 240 cm. The other way is to make the star smaller, with the adaptive optics of {@ch:ao}. At the limit of diffraction, a wider telescope gives a smaller star in the same proportion. The two effects cancel, and the size of the telescope no longer matters.

::: math How far a grating spreads colours
Tilt the grating by an angle $\theta$ and let the light return nearly the way it came, so that $\alpha=\beta=\theta$. {@eq:grating} becomes $m\lambda = 2d\sin\theta$. Now keep $\alpha$ and the order fixed. A change $\Delta\lambda$ turns the outgoing beam by

$$\Delta\beta = \frac{m\,\Delta\lambda}{d\cos\theta} = 2\tan\theta\,\frac{\Delta\lambda}{\lambda}.$$

For $\Delta\lambda/\lambda = 10^{-5}$ this is 4.1″ at 45°, where $\tan\theta = 1$, and 16.5″ at 76°, where $\tan\theta = 4$.

Let the slit have the angle $\theta_s$ on the sky. By {@eq:magnification}, in a beam squeezed from the telescope's $D$ to the collimator's $d_c$ it looks $D/d_c$ times larger. Two colours separate when $\Delta\beta$ equals that:

$$R = \frac{2\tan\theta\;d_c}{\theta_s\,D}.$$ {#eq:Rslit}

For fixed seeing, $d_c$ must grow in proportion to $D$. A 39 m telescope at $R=100{,}000$ with a 0.5″ slit and $\tan\theta=4$ needs a beam 1.2 m wide. At the diffraction limit $\theta_s = \lambda/D$, and $D$ drops out: $R = 2\tan\theta\,d_c/\lambda$. This is the $mN$ of the last section, for a grating that the beam just fills.
:::

::: cards
Q: Why is a spectral line a line, and not a dot?
A: It is an image of the entrance slit in the light of one colour.
Q: Define resolving power.
A: R = λ/Δλ, where Δλ is the smallest difference in wavelength that can be separated.
Q: What does a higher resolving power cost?
A: The photons are shared among more pixels, so each has a larger relative scatter, and each adds its read noise.
Q: Why does a seeing-limited spectrograph have to grow with its telescope?
A: Squeezing the beam from D to d_c magnifies the angle of the star's image by D/d_c. To keep R, the beam d_c must grow with D.
:::

## Many colours at once

Steep gratings have a price. At 76° the extra path between neighbouring grooves is many wavelengths long. Suppose it is exactly 50,000 nm. Which colours are in step? All those that fit a whole number of times:

| Order $m$ | Wavelength in step |
|---|---|
| 99 | 505.05 nm |
| 100 | 500.00 nm |
| 101 | 495.05 nm |

These and many others all leave in the *same* direction and land on the same pixel. Each order carries only about 5 nm of spectrum before the next one covers it. The remedy is a second, weaker grating or a prism, which spreads the light at right angles to the first. It moves the orders apart, and they form a stack. A grating used in this way is called an **echelle**, from the French word for ladder.

{{fig echelle wide | Left: a simulated echelle spectrum. Each of the 38 stripes is one order, from 6 nm long in the violet to 17 nm in the red. The dark notches are the star's lines. False colours follow wavelength. Right: one colour, sent by a grating of six grooves into its orders (blue), and what a single tilted groove sends in each direction (red).}}

Read the left side of {@fig:echelle} like a page of text. Each line of text continues where the one below it ends. The ends even overlap a little, so a notch near the end of one stripe appears again near the start of the next. On a chip 6 cm wide, the 38 stripes make more than 2 m of spectrum.

The right side answers a question that may have bothered you. If a grating sends each colour into many orders, is most of the light not wasted? It would be, with flat grooves. So each groove is cut with a tilt, like a tiny mirror that points towards the order you want. This is the **blaze**. The red curve is the light from one groove. Here it favours order 2, and the orders far from it get almost nothing.

### Many objects at once

A slit takes the spectrum of one star at a time. But the sky is full of galaxies, and telescope time is short. Two inventions help.

**Optical fibres.** A fibre is a thread of glass that carries light around corners. Put one end on a galaxy in the telescope's image, and the other end at the slit of a spectrograph. The instrument **DESI** in Arizona has 5,000 of them, each moved by its own small robot. A new field of 5,000 targets takes about two minutes to set up. By April 2026, after five years, it had measured the spectra of more than 47 million galaxies and quasars. Their lines give the distances, as we will see in a moment.

**Slicing the picture.** For a single nebula or galaxy you want a spectrum of every spot. An **integral field unit** cuts the picture into thin strips and lays them end to end along slits. The instrument MUSE in Chile cuts a field of one arcminute into 1,152 strips, which feed 24 spectrographs. A computer puts it together again. The result is a picture in which every pixel has a spectrum.

::: cards
Q: Why does an echelle spectrograph need a second grating or a prism?
A: At steep angles many orders overlap: different colours leave in the same direction. The second element spreads them at right angles, into a stack.
Q: What is the blaze of a grating?
A: A tilt of each groove, so that it reflects most of the light into the order you want.
Q: What does an integral field unit give you?
A: A spectrum for every spot of a picture.
:::

## The Doppler shift

So far the lines told us what a star is made of. They also tell how it moves, because motion shifts them.

{{fig crests wide | Crests of light from a source, one leaving in each cycle. Each crest is a circle around the point where the source was when it left. Right: the source moves, so crests are closer together in front of it (blue) and further apart behind it (red).}}

A star sends out one crest in each cycle. If it moves away from you at a tenth of the speed of light, then between two crests it moves back by a tenth of a wavelength. The second crest starts from further away, and arrives with a gap that is a tenth larger. In general the wavelength changes by the same share that the speed is of the speed of light:

$$\frac{\Delta\lambda}{\lambda} = \frac{v}{c}.$$ {#eq:doppler}

This holds as long as $v$ is much smaller than $c$.^[Close to the speed of light, time itself runs differently for the source, and the formula gets an extra factor.] Moving away makes waves longer, or redder. Coming closer makes them shorter, or bluer. Motion *across* our line of sight does not count here.

For stars the shift is small. The Earth goes around the Sun at 30 km/s, a ten-thousandth of $c$. A star that moves away at this speed has its red hydrogen line at 656.35 nm in place of 656.28. No eye would notice such a change of colour. And if you could only see the overall colour of the star, you could not know that anything had been shifted. The lines are what makes it work, because we know from the laboratory where they belong.

Could a shifted line be mistaken for that of another element? One line could. But the shift stretches the whole pattern by the same factor. Hundreds of iron lines, all displaced by the same share of their wavelength, cannot be anything else.

Compare {@eq:doppler} with {@eq:R}. Both contain $\Delta\lambda/\lambda$. So a spectrum of resolving power $R$ separates speeds that differ by $c/R$. For $R = 100{,}000$ that is 3 km/s.

What can you do with this?

- **See a star spin.** One edge comes towards us and the other goes away. The light of both is mixed, so every line is broadened.
- **Weigh a galaxy.** From how fast its stars circle, you get the mass that holds them.
- **Find how far a galaxy is.** The universe expands, and light that travels for a long time is stretched along with it. We write $1+z = \lambda_{\text{observed}}/\lambda_{\text{emitted}}$ and call $z$ the **redshift**. Say that a hydrogen line arrives at twice its wavelength, so $z=1$. Then distances between galaxies have doubled since the light left. The larger the redshift, the longer the way. This is what DESI measured 47 million times.

::: cards
Q: Why does a receding source have longer waves?
A: Between two crests it has moved away a little, so the second crest starts from further off. The gap grows by the share v/c.
Q: Which velocity resolution belongs to R = 100,000?
A: c/R = 3 km/s.
Q: How do you know that a line is shifted, and does not belong to another element?
A: The whole pattern of lines is stretched by the same factor.
Q: A galaxy has redshift z = 1. What does that say about the universe?
A: Distances between galaxies have doubled since the light left.
:::

## Weighing a planet that nobody sees

A planet next to a star is lost in its glare. But it betrays itself. It does not circle the star. Both circle their common centre of mass, like two people of unequal weight who hold hands and spin. The heavy one makes a small circle, and that makes the star's lines shift to and fro.

How fast does the star move? The balance demands that mass times speed is the same for both. Jupiter moves at 13,070 m/s and the Sun has 1,047 times its mass, so the Sun moves at $13{,}070/1{,}047 = 12.5$ m/s, as fast as a sprinter runs. The Earth moves at 29,800 m/s, but the Sun has 333,000 times its mass. That leaves 9 centimetres per second.

In 1995 Michel Mayor and Didier Queloz measured the star 51 Pegasi, which is much like the Sun, and found that it swings by 56 m/s to either side, every 4.2 days. What pulls it?

1. **The period gives the planet's speed.** The faster a planet goes around, the closer it must be, and the faster it must move. For 4.23 days around this star, that is 135,000 m/s.
2. **The balance gives its mass.** The planet is $135{,}000/56 = 2{,}400$ times faster than its star, so the star has 2,400 times its mass. That makes the planet about half as heavy as Jupiter.
3. **Its distance is the surprise.** At this speed, a circle that takes 4.23 days is 19 times smaller than the Earth's. Nobody had expected a giant planet so close to its star.

It was the first planet found around a star like the Sun, and earned the two a Nobel Prize in 2019. One caution: we see only the part of the motion along our line of sight. If the orbit is tilted, the true speed is larger. So **this method gives the smallest mass that the planet can have**.

::: math From the wobble to the mass
Let a planet of mass $m$ circle a star of mass $M\gg m$ at the distance $a$ with the speed $v_p$. Gravity bends its way into a circle, $v_p^2/a = GM/a^2$, and $a = v_p P/2\pi$ for the period $P$. Together:

$$v_p = \left(\frac{2\pi GM}{P}\right)^{1/3}.$$

The star's speed is $v_p\,m/M$. If the axis of the orbit makes an angle $i$ with our line of sight, we see the share $\sin i$ of it:

$$K = \left(\frac{2\pi G}{P}\right)^{1/3}\frac{m\sin i}{M^{2/3}}.$$ {#eq:wobble}

For Jupiter's mass, the Sun's mass and a period of one year, $K = 28.4$ m/s. For 51 Pegasi, $M$ is 1.07 times the Sun's mass and $K=55.8$ m/s, which gives $m\sin i = 0.47$ Jupiters.
:::

### Finding the period

A telescope does not give you a smooth curve. It gives one velocity per clear night, each with an error. How do you find the period in such a scatter of points?

{{widget wobble | Three stars, each with one hidden planet. Each point is one night's velocity with its error. The gold curve is the best wave with your trial period. The star is assumed to have the Sun's mass, and the planet's orbit to be a circle. | wobble-p | Simulated velocities of a star with one planet, in metres per second. The same points are folded with a wrong period and with the right one.}}

Guess one. Then cut the record into pieces of that length and lay them on top of each other. If the guess is wrong, points from different rounds disagree, and you see a cloud. If it is right, they all fall on one wave. This is called **folding**, and {@fig:wobble} shows it.

In the live version you can search yourself:

1. **Star A.** Move the trial period until the points line up. The reading "left over" drops from about 40 m/s to 3, the size of the errors. It happens at 4.23 days: this is a twin of 51 Pegasi.
2. **Star B** wobbles less and more slowly. Look between 14 and 17 days.
3. **Star C.** With errors of 3 m/s you will find nothing you can trust. Set the error to 0.3 m/s and look near 10 days. The planet has only four times the mass of the Earth. **A better spectrograph finds smaller planets.**

## A thousandth of a pixel

A spectrograph with $R = 100{,}000$ separates 3 km/s. If three pixels cover that, each pixel is 1 km/s wide. The shift by Jupiter is then an eightieth of a pixel, and a planet with four Earth masses makes one of about a thousandth. On the chip, a thousandth of a pixel is some 15 nanometres. How can anybody measure that?

{@ch:noise} has the answer. The *centre* of something can be found far better than its width, if there are enough photons. Let us see how good it gets, step by step.

{{fig nudge wide | Left: a line that swallows half of the light at its centre, and the same line moved by one pixel. Right: what happens in each pixel when the line moves by only a thousandth of a pixel, or 1 m/s. Here 40,000 electrons per pixel arrive outside the line.}}

**One pixel.** When the line moves to the right, the pixels on its left side get brighter and those on its right side get darker. In {@fig:nudge} the steepest pixels hold about 28,000 electrons, and a shift of 1 m/s changes that by 4.7. But photon noise makes the number uncertain by $\sqrt{28{,}000} = 167$. So a single pixel can only tell the speed to $167/4.7 = 36$ m/s. That is useless for our purpose, and already much finer than the pixel.

**One line.** All the pixels on both slopes say the same thing, and each is wrong in its own random way. Combined, they give 14 m/s.

**All lines.** A star like the Sun has thousands of lines, and all shift together. With 400 of them the error shrinks by $\sqrt{400} = 20$, to **0.7 m/s**.

So no pixel sees the shift. It appears only in the sum over thousands of pixels, each of which leans the right way by a hair. Note what helps: many lines, deep lines and steep slopes. At the flat bottom of a line, or between lines, a shift changes nothing. A star that spins fast has broad, shallow lines, and its velocity can be measured only badly.

::: math The best possible velocity
Let the star at rest give flux $F_i$ in pixel $i$, in electrons. A small velocity $v$ changes it by $v\,F_i'$, where $F_i' = \partial F_i/\partial v$ is large on the steep sides of lines and zero in between. The variance of pixel $i$ is $F_i$. Least squares, exactly as in {@eq:optimal}, gives the best estimate from the measured values $x_i$, and its error:

$$\hat v = \frac{\sum_i F'_i\,(x_i - F_i)/F_i}{\sum_i F_i'^2/F_i}, \qquad \sigma_v = \left[\sum_i \frac{F_i'^2}{F_i}\right]^{-1/2}.$$ {#eq:fisherv}

The sum in brackets is the **Fisher information** about $v$. It says how much the data can tell you, before you take them. For a single pixel, $\sigma_v = \sqrt{F_i}/|F'_i|$, which is the 36 m/s from above.
:::

The next program does the whole job. It makes a star with 400 lines, moves it to and fro like 51 Pegasi, adds photon noise and measures each velocity. The function `velocity` is the formula from the box: multiply each pixel's change by its slope, and add up.

{{code radial_velocity.py | Find a planet from a spectrum's wobble}}

Go through the output. One pixel is 999 m/s wide. The floor of 0.91 m/s is the best that any method could do with this many photons. It is a little worse than our 0.7, because many of the program's lines are weaker than the one in {@fig:nudge}. The 40 measured velocities scatter around the truth by 1.02 m/s, close to the floor. The last line tries 4,000 periods and keeps the one with the smallest rest, as you did by hand.

{{fig rv wide | Left: part of the simulated star's spectrum at rest (blue) and moving at 3 km/s (red). Right: 40 measured velocities. The curve is the true motion. The errors are smaller than the dots.}}

## When photons are no longer the limit

So collect more photons, and the error goes to zero? In the program it would. In a real instrument something else takes over: the spectrum also moves when the star does not.

**Air.** {@ch:air} found that warming air by one degree changes the number of waves in a metre by about two, out of two million. That is one part in a million. It sounds harmless, but it shifts every line like a speed of a millionth of $c$, which is 300 m/s. A hundredth of a degree already fakes 3 m/s. So the best spectrographs stand in vacuum tanks. The spectrograph HARPS in Chile, for example, is held steady to 0.01 degrees, and drifts by less than 1 m/s in a night.

**The entrance.** A line is a picture of the slit. If the star sits a little to the left in the slit, every line moves a little to the left. So the light is sent through a fibre first. After many reflections inside it, the far end glows evenly, wherever the star stood.

**The ruler.** Somebody has to say which pixel belongs to which wavelength. Lamps with known lines do this, and a second fibre can send their light through the instrument together with the star's. Some instruments use a **laser comb**, a laser that shines at thousands of evenly spaced colours, all tied to an atomic clock.

**The Earth.** Our own planet moves around the Sun at 30 km/s and turns on its axis. The telescope moves with it, and this must be subtracted to the centimetre per second.

With all this, ESPRESSO measures a velocity to 0.25 m/s within a night, and 0.5 m/s over months. The Earth's pull on the Sun is 0.09 m/s, so a twin of our planet is just out of reach.

And now the star itself is in the way. The surface of the Sun boils. Hot gas rises and cool gas sinks, over areas that come and go. Even when there are no sunspots, this moves the Sun's lines by about 1 m/s, ten times as much as the Earth does. To tell a boiling surface from a small planet is an open problem.

::: cards
Q: How large is the wobble that Jupiter and the Earth cause in the Sun?
A: 12.5 m/s and 9 cm/s.
Q: Why does the wobble of a star give only the smallest possible mass of its planet?
A: We see only the motion along our line of sight. If the orbit is tilted, the true motion is larger.
Q: How can a shift of a thousandth of a pixel be measured?
A: By adding up the tiny changes in thousands of pixels on the steep sides of many lines, which all shift together.
Q: Why do the best spectrographs stand in vacuum tanks?
A: Warming air by one degree changes the wavelength by a millionth, which looks like a speed of 300 m/s.
Q: What is the main obstacle to finding a twin of the Earth by this method?
A: The boiling surface of the star shifts its lines by about 1 m/s, ten times more than such a planet.
:::

## The colours we have not looked at

All the lines in this chapter lay in visible light, from 400 to 700 nm. But nothing in an atom knows what our eyes can see. A ladder can have rungs that are very close together, and others that are very far apart. The lowest rung of hydrogen is in truth a pair, only 6 *millionths* of an electronvolt apart. By {@eq:energy} that step gives waves of 21 cm, which cold gas between the stars sends out. And iron in gas of many million degrees has a step of 6.7 *thousand* electronvolts, with waves of 0.19 nm.

No mirror and chip of the kind we have built can catch either of them. The first is a radio wave, and the second goes straight into the mirror. Yet most of the sky's story is told out there. What would a telescope for such waves look like? That is the subject of {@ch:spectrum}.

::: problems
P: A grating has 1,200 grooves per mm. Light arrives along the perpendicular ($\alpha=0$). At what angle does 600 nm light leave in first order? And in second?
S: $d = 833$ nm. $\sin\beta = 600/833 = 0.72$, so $\beta = 46°$. Second order needs $\sin\beta = 1.44$, which is impossible, so there is none.
P: Hydrogen can also climb from the second rung to the seventh. The energy of rung $n$ is $13.6\,(1-1/n^2)$ eV. At what wavelength is this line? Would you see it?
S: $13.6\,(1/4 - 1/49) = 3.12$ eV, so $\lambda = 1.24/3.12 = 0.397$ µm, or 397 nm. That is at the very edge of what the eye can see, where violet ends.
P: A galaxy's hydrogen line, 656.3 nm in the lab, appears at 787.6 nm. What is its redshift, and how much has the universe grown since?
S: $1+z = 787.6/656.3 = 1.200$, so $z = 0.2$. Distances between galaxies have grown by 20%.
P: A star with the mass of the Sun wobbles by 28.4 m/s with a period of 8 years. What is the smallest mass of its planet? Use {@eq:wobble}, and the number below it.
S: One Jupiter mass at a period of one year gives 28.4 m/s. At 8 years it gives $28.4/8^{1/3} = 14.2$ m/s. The star shows twice that, so the planet has at least two Jupiter masses.
P: You use an 8 m telescope and a beam of 20 cm on a grating with $\tan\theta=4$. The seeing gets worse, and you open the slit from 0.4″ to 0.8″ to keep the light. What happens to $R$? How wide a beam would restore it?
S: By {@eq:Rslit}, $R$ is proportional to $d_c/\theta_s$. It halves, from about 103,000 to 52,000. A beam of 40 cm would restore it, on a grating twice as large each way.
P: Two spectra have equal total photons. One star has 400 sharp lines, the other has 100 lines twice as wide and equally deep. Compare the velocity errors.
S: In each line, $\sum F'^2/F$ goes as (slope)² × width, that is $1/\text{width}$. So the information is $400/1$ against $100/2$, a ratio of 8, and the errors differ by $\sqrt8 = 2.8$.
:::
