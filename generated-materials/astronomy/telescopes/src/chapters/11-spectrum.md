---
id: spectrum
n: 11
part: The frontier
title: The other telescopes
lede: Most of the light in the sky is invisible to us. To catch it, a telescope may have to listen like a radio, freeze itself, skip X-rays like stones, or do without any mirror at all.
---

At the end of {@ch:spectra} we left two kinds of light uncaught. Cold hydrogen gas gives off waves 21 cm long. Iron in very hot gas gives off waves of 0.19 nm. The first is a radio wave, and the second goes straight into any mirror that we have built so far. Both carry news that no star's visible light contains. So what does a telescope for them look like?

The answer comes from one fact. **The shorter the wave, the more energy each photon carries, and this decides how light meets matter.** A radio photon is so feeble that you never notice a single one. A gamma ray goes through a mirror as if it were not there. In this chapter we go from the feeblest photons to the strongest. Each time one part of the telescope that we know stops working, and we see what people have put in its place.

## Why look at light that we cannot see?

In 1800 William Herschel spread sunlight into a rainbow with a prism and put thermometers into the colours. He wanted to know which colour warms the most. Red warmed more than violet. Then he put a thermometer just *beyond* the red, where he saw nothing at all. It showed more warming than any of the others. Sunlight does not end where our eyes do.

Look at what we would miss in a galaxy:

{{fig m51bands wide | The galaxy M51 in six kinds of light, from public archives, in false colours. In X-rays most of its bright dots are dead stars that swallow gas from a companion. Ultraviolet shows young, hot stars. Green and near infrared show ordinary stars, with dark lanes of dust. Infrared at 3.4 µm shows the old stars that hold most of the mass. At 12 µm warm dust and large molecules shine.}}

Compare the green picture of {@fig:m51bands} with the last one. The dark lanes along the spiral arms in green are where dust blocks the starlight. At 12 µm the arms are bright, because there the dust itself is shining. And in the X-ray picture the spiral is almost gone. None of the six is the true picture. Each shows a different part of the galaxy.

Why does dust shine at 12 µm, and not in green? Everything that is warm gives off light, because its atoms jostle each other, and jostled charges send out waves. The hotter a thing is, the more energy the jostling has to give to each photon. {@ch:spectra} gave the typical energy of heat on the Sun's surface, 0.50 eV at 5,800 degrees above absolute zero. The Sun shines most strongly in photons of about five times that, 2.5 eV, which is green light. Half the temperature gives half the photon energy, and so twice the wavelength. As a formula, a warm body shines most strongly at

$$\lambda_{\text{peak}} \approx \frac{2.9\ \text{mm}}{T}.$$ {#eq:wien}

Here $T$ is the temperature counted from absolute zero, in **kelvin** (K). One kelvin is as large a step as one degree Celsius, and 0 °C is 273 K. Try it on yourself. Your body is at about 310 K, so you shine at $2.9/310 = 0.0094$ mm, or 9.4 µm. You glow in the infrared, day and night.

{{fig warmth wide | The glow of five things, from hot to cold. Each step to a longer wavelength shows a colder world. The grey strip is all that our eyes can see. Each curve is scaled to the same height, so they do not show how much light there is.}}

In {@fig:warmth} the visible strip fits one kind of object: things about as hot as the surface of a star. Our eyes have adapted to the Sun. Most dust between the stars is at about 20 K and shines at 0.14 mm. What we saw at 12 µm is the small part of it that starlight has made much warmer. Gas at 10 million K shines at 0.3 nm, in X-rays. To see the cold and the hot parts of the universe, you have to leave the visible.

Not all light comes from warmth. The 21 cm line of hydrogen is a step on an atom's ladder ({@ch:spectra}). And in the jets that some black holes shoot out, electrons spiral around magnetic fields and give off light from radio waves to gamma rays.

::: math Where the 2.9 mm comes from
A warm black body gives off light at the wavelength $\lambda$ in proportion to

$$\frac{1}{\lambda^5}\,\frac{1}{\e^{x}-1},\qquad x = \frac{hc}{\lambda kT}.$$

This is Planck's law. The number $x$ is the photon's energy divided by the typical energy of heat, $kT$, where $k$ is Boltzmann's constant. At long wavelengths the first factor makes the curve fall. At short ones, photons cost too much, and the exponential makes it fall. In terms of $x$ the curve is $x^5/(\e^x-1)$. Setting its slope to zero gives $x = 5\,(1-\e^{-x})$. Start with $x=5$ on the right, and you get 4.97 after one or two rounds. So

$$\lambda_{\text{peak}}T = \frac{hc}{4.97\,k} = 2.9\times10^{-3}\ \text{m K}.$$

This is **Wien's law**. The photons at the peak carry five times $kT$, as we said of the Sun.
:::

::: cards
Q: A body becomes ten times colder. What happens to the wavelength at which it shines most strongly?
A: It becomes ten times longer, because λ_peak ≈ 2.9 mm / T.
Q: At what wavelength do you shine most strongly yourself?
A: At about 9.4 µm, in the infrared.
Q: Why do dust lanes that are dark in green light shine at 12 µm?
A: Dust blocks visible starlight and is warmed by it. It is far too cool to glow in green, but it does glow in the infrared.
:::

## What stays, and what changes

Two rules carry over from earlier chapters to every wavelength. An image is about $\lambda/D$ wide ({@ch:diffraction}). And for a sharp image the wave may be dented by no more than about $\lambda/14$, which allows an error of $\lambda/28$ on the mirror ({@ch:flaws}). Both contain $\lambda$. So what do they ask for, if you want images 1″ wide?

| Wavelength | Kind of light | Diameter for 1″ | Error allowed on the mirror | Energy of a photon |
|---|---|---|---|---|
| 21 cm | radio | 43 km | 7.5 mm | 0.000006 eV |
| 1 mm | sub-millimetre | 206 m | 36 µm | 0.0012 eV |
| 10 µm | infrared | 2 m | 0.36 µm | 0.12 eV |
| 0.5 µm | visible | 10 cm | 18 nm | 2.5 eV |
| 1 nm | X-ray | 0.2 mm | 0.04 nm | 1,240 eV |

Read the third column downwards. For radio waves you need a mirror as wide as a city, and for X-rays a pinhead would do. Now read the fourth. The radio mirror may have bumps as thick as a pencil. The X-ray mirror must be true to less than the width of an atom, which is 0.1 nm or more. **Long waves make a smooth mirror easy and a sharp image hard. Short waves do the opposite.**

The last column brings the surprises. Visible light sits in a comfortable middle. Its photons have enough energy to free an electron in a chip, so that you can count them, and not so much that they tear into a mirror. Leave the middle on either side, and one or the other fails.

## Radio: recording the wave itself

A radio photon of 21 cm carries 380,000 times less energy than a green one. It cannot free an electron in any detector. How can you detect it at all?

You do not try to catch photons one by one. A radio source of ordinary strength sends them in enormous numbers, and together they act as a smooth wave, as countless molecules of water do in the sea. An electric field that swings to and fro pushes the electrons in a piece of metal to and fro. That is an antenna, and the swinging current in it can be amplified and written down.

Could we do the same with starlight? A wave of 21 cm swings 1.4 thousand million times a second, and electronics can follow that. Green light swings 545 million million times a second. No amplifier keeps up. A camera adds up the energy over millions of millions of swings and tells you how strong the light was. It loses the *phase*, the direction of the arrow in {@ch:diffraction}. **A radio telescope keeps it.** It writes down the wave itself, how large the swing is and where in its cycle. Remember this: the next chapter is built on it.

::: math How many photons make a smooth wave?
Radio waves of different frequencies overlap, so the wave keeps changing its pattern. If you receive a band of frequencies of width $\Delta\nu$, you get about $\Delta\nu$ independent readings of the wave per second. A body of temperature $T$ delivers, for each reading, an energy of about $kT$. Divide by the energy $h\nu$ of one photon.

For a receiver whose noise corresponds to 25 K, at 21 cm, that is $kT/h\nu = 365$ photons in every reading. So the grains do not show. For light of 0.5 µm from the surface of the Sun, Planck's law gives $1/(\e^{x}-1)$ with $x=4.97$, which is 0.007. Most readings contain no photon at all, and light arrives as single clicks.
:::

### A blurred view

A radio telescope usually has no camera with millions of pixels. A single receiver sits at the focus and takes in the light from one spot of the sky, called the **beam**. To make a picture, you move the telescope and measure spot after spot.

How small is the spot? The Green Bank Telescope in West Virginia is 100 m wide, one of the largest dishes that can be steered. At 21 cm its beam is 9′, nearly a third of the Moon's width.^[That is about $1.2\,\lambda/D$. The receiver is made to look less at the rim of the dish, so that it does not pick up the warm ground beyond it. This makes the dish work like a slightly smaller one.] Your bare eye sees nine times finer.

{{fig beams wide | What single dishes would show of a galaxy like M51 at 21 cm. The first picture is the real galaxy in green light, which stands in for the radio sky. The others are blurred on a computer to the beam (dashed circle) of a dish 10 km, 1 km and 100 m wide. Only the last one exists.}}

{@fig:beams} shows what that means. M51 fills 11′ of the sky. For the 100 m dish all its arms and its companion are a single blob. To see the arms you would need a dish many hundreds of metres wide.

### A surface that is easy

At least the dish need not be a fine piece of optics. How good must it be? Radio engineers describe a dish by its **gain**: how many times stronger the signal from the favoured direction is than with an antenna that listens equally in all directions. For a dish of diameter $D$ whose surface has an rms error $\varepsilon$, it is

$$G = \left(\frac{\pi D}{\lambda}\right)^2 \e^{-(4\pi\varepsilon/\lambda)^2}.$$ {#eq:ruze}

This is **Ruze's formula**, and you have met both parts. The first says that a wide dish has a narrow beam. For Green Bank at 21 cm it is $(\pi\times100/0.21)^2$, more than two million. The second is the Strehl ratio of {@eq:strehl}. A bump of height $\varepsilon$ dents the wave by $2\varepsilon$, so the error of the phase is $2\pi\times2\varepsilon/\lambda$.

{{fig radio wide | Gain against wavelength for three dishes, calculated. Both scales go up in factors of ten. Each dish gets better towards shorter waves, until its own bumps become too large for them. Then it fails within a factor of three or so in wavelength.}}

Follow the blue curve in {@fig:radio} from right to left. The waves get shorter, the beam gets narrower, and the gain climbs. At about 3 mm it turns over, and at 1 mm the dish is useless. Its surface is true to 0.23 mm, and for waves of 1 mm this is a quarter of a wavelength. The dishes of ALMA in Chile are eight times smaller but nine times smoother, and they take over there.

### Finding a whisper in the hiss

Point the dish at an empty piece of sky, and the receiver still hisses. Every warm thing gives off radio waves, and that includes the amplifier, the ground and the air. The power of such a hiss is proportional to temperature. So radio astronomers state every power as a temperature. The hiss of a good receiver system may be 25 K. It is called the **system temperature**, $T_{\text{sys}}$. A galaxy may add only 0.025 K, a thousandth of that. How do you notice?

By averaging, as in {@ch:noise}. The hiss is a random wave, now stronger and now weaker. A single reading of its power is off by about as much as the power itself, here 25 K. But a receiver that takes in a band of 1 MHz gives about a million independent readings each second. After one second, the average is $\sqrt{1{,}000{,}000} = 1{,}000$ times better: 0.025 K. That is as large as the galaxy's signal, so S/N is 1. After 100 seconds the error is ten times smaller, and S/N is 10.

In general, a bandwidth $\Delta\nu$ and a time $\tau$ give $\Delta\nu\,\tau$ readings, so the error is

$$\Delta T = \frac{T_{\text{sys}}}{\sqrt{\Delta\nu\,\tau}} .$$ {#eq:radiometer}

This **radiometer equation** is the $\sqrt N$ of photon counting, with readings of a wave in place of photons. It also says what helps: a quiet receiver, a wide band and patience. {@fig:hiss} shows our galaxy coming out of the hiss.

{{fig hiss wide | A telescope moves across a weak source, simulated. The hiss is 25 K, a thousand times stronger than the source, and the band is 1 MHz wide. The numbers are what is left after the average hiss is subtracted. The first picture has a coarser scale.}}

::: history A hiss from the sky
In 1964 Arno Penzias and Robert Wilson measured the hiss of a horn antenna at Bell Laboratories, at a wavelength of 7.3 cm. They added up what the air, the ground and the antenna itself should give. About 3.5 K were left over. The extra hiss came from every direction, by day and by night, in summer and in winter. They removed a pair of pigeons and their droppings from the horn. It was still there.

It was the afterglow of the hot early universe. By {@eq:wien}, light from glowing gas at 3,000 K peaks at 1 µm. Since then space has stretched every wave about 1,100 times, and what arrives today looks like the glow of a body at 2.7 K. It was found because two people knew what their instrument *should* read, and did not wave away the difference.
:::

::: cards
Q: Why can a radio telescope record the wave itself, with its phase, when a camera cannot?
A: Radio waves swing slowly enough for electronics to follow, and they bring so many photons that the wave is smooth.
Q: Which is easier for a radio dish than for a visible-light telescope, and which is harder: a good surface or a sharp image?
A: The surface is easier, because errors only have to be small compared with λ. The sharp image is harder, because λ/D is large.
Q: State the radiometer equation.
A: ΔT = T_sys / √(Δν τ).
Q: What happens to the gain of a dish if you use it at ever shorter wavelengths?
A: It rises as 1/λ², until the surface errors become a noticeable part of a wavelength. Then it collapses.
:::

## Infrared: a telescope that glows

Go to shorter waves, and past a millimetre or so mirrors and cameras work much as we know them. But something else goes wrong. You shine at 9.4 µm. So does your telescope.

Imagine doing astronomy in visible light with a telescope whose mirrors are made of glowing lamps, in a dome of glowing lamps. That is what observing at 10 µm from the ground is like. How bad is it?

{{fig thermal wide | The glow of a telescope's own mirrors, calculated for mirrors that emit 5 to 10% of what a black body would, and the natural glow of the sky in space. That is sunlight scattered by dust between the planets, and beyond 4 µm the dust's own warmth. The left scale goes up in factors of 100.}}

In visible light, the mirrors of a warm telescope give off nothing worth mentioning. But the red curve in {@fig:thermal} climbs steeply. At 1.7 µm it crosses the natural glow of the sky. At 10 µm it stands 1.5 million times above it.

You can subtract the average of this glow, but not its noise ({@ch:noise}). When the background dominates, the time that you need is proportional to it. Suppose that a cold telescope in space needs one second for a faint galaxy at 10 µm. A warm one of the same size and sharpness needs 1.5 million seconds, 17 days and nights without a break.

The cure is cold. The same mirrors at 45 K glow far more weakly, since by {@eq:wien} such a body shines at 64 µm and has hardly any energy to spare for a photon of 10 µm. In {@fig:thermal} their curve crosses the sky's glow only at 20 µm.

### How to keep a telescope at 45 K

This explains the odd shape of the James Webb Space Telescope. It has no tube. It sits behind a sunshield of five thin sheets, as large as a tennis court. The side that faces the Sun is at about 85 °C, and the far side at about −233 °C. No refrigerator cools the mirrors. They radiate their heat into dark space, and because the shield lets almost none in, they have settled at 35 to 55 K.

A shield protects from one side only. Near the Earth that would not do, since the warm Earth fills half of the sky. So JWST is 1.5 million km away, on the side of the Earth that is turned away from the Sun. From there Sun, Earth and Moon always lie in roughly the same direction, behind the one shield.

It works almost as well as the curve promises. Measured in flight, the telescope is limited by the glow of the sky up to 12.5 µm. Beyond that its own warmth takes over. The calculated 20 µm is for the mirrors alone, and the shield and the frame glow too.

### Meanwhile, on the ground

Some infrared light gets through the air, and a telescope on the ground can be larger. But it has to find its galaxy in a glare that also flickers, because the air moves. So the small second mirror tilts about three times a second between the target and a piece of empty sky beside it, and the two are subtracted. This is called **chopping**. As the two positions send the light along slightly different ways through the warm telescope, a small difference remains. To cancel that, the whole telescope moves a little every half minute or so. That removes the glare. Its noise stays, so faint things at 10 µm are left to space.

::: cards
Q: Why must infrared telescopes be cold?
A: Their own mirrors glow in the infrared. At room temperature this outshines the natural sky glow beyond about 1.7 µm, and it brings its noise with it.
Q: Why is JWST 1.5 million km away, and not in a low orbit like Hubble?
A: From there Sun, Earth and Moon lie in roughly the same direction, so that one shield can block the heat of all three.
Q: What does chopping between target and empty sky not remove?
A: The random noise of the background. Only its average is subtracted.
:::

## X-rays: skipping stones

Beyond the visible, in the ultraviolet, the air is in the way ({@ch:air}), but in space mirrors still work. Shorten the wave to 1 nm, and they fail. A photon of 1,240 eV is not turned back by a silvered surface that it meets head on. It goes in and is swallowed. A lens does not help either, because glass swallows it too.

What saves us is a strange property of matter. Glass slows visible light down: its refractive index is above 1 ({@ch:rays}). X-rays swing so fast that electrons cannot keep up, and answer out of step. The result is an index slightly *below* 1. In gold, for X-rays of 1 keV (1,000 eV), it is 0.998.^[The crests then move faster than light does in empty space. No signal does. A crest in an endless, even wave carries no news. The start of a pulse does, and it never gets ahead of $c$.]

So a ray that enters gold bends the other way than in glass, towards the surface and not away from it. What happens if it comes in at a shallower and shallower angle?

{{fig skip wide | Left: rays that meet gold at three angles. The steep one enters. At the critical angle a ray would run along the surface. A shallower one cannot enter and bounces off. Right: the share of X-rays that gold reflects, calculated. Dashed lines mark the critical angles, 3.7° and 0.75°.}}

Inside, the ray runs at an even shallower angle than outside. At a certain **critical angle** it would run exactly along the surface. Below that there is no direction left for it inside the gold, and it is reflected, much as a flat stone skips off a pond. For 1 keV the critical angle is 3.7°. The more energy the X-ray has, the closer the index is to 1, and at 6 keV only 0.75° is left. The right side of {@fig:skip} shows that in real gold the change is not sharp, because the metal swallows part of the light at every bounce.

::: math The critical angle
Write the index as $n = 1-\delta$, and let $\alpha$ be the angle between the ray and the *surface*. Snell's law {@eq:snell} uses the angle from the perpendicular, so sines become cosines:

$$\cos\alpha_1 = (1-\delta)\cos\alpha_2 .$$

At the critical angle the ray inside runs along the surface, so $\cos\alpha_2 = 1$ and $\cos\alpha_c = 1-\delta$. For small angles $\cos\alpha\approx1-\alpha^2/2$, and so

$$\alpha_c = \sqrt{2\delta}.$$

For gold at 1 keV, $\delta = 0.0021$. Then $\alpha_c = 0.065$ radians, or 3.7°. The square root is what makes X-ray telescopes possible: an index that differs from 1 by only two parts in a thousand still gives an angle of several degrees.
:::

### A mirror seen edge-on

How do you make a telescope from mirrors that work only at a glancing angle? Take a paraboloid, but use a part far from its bottom, where the walls are steep. It looks like a slightly tapered barrel, open at both ends. X-rays from a star come down along the axis, graze the inside of the wall and are turned a little towards the focus.

By itself this gives sharp images only on the axis. Stars beside it get a strong coma, the comet tail of {@ch:designs}. In 1952 Hans Wolter found the remedy, a second bounce off a hyperboloid. He had an X-ray microscope in mind. It was never built, but his design became the standard for telescopes.

{{fig wolter wide | Left: Wolter's design. Rays graze a paraboloid and then a hyperboloid, and meet at a focus. Several pairs sit inside each other. Right: the mirrors of the Chandra observatory as a star's X-rays see them, to scale: four thin rings.}}

The price is area. In the Chandra observatory the largest mirror is a barrel 1.2 m across. Its first part is 84 cm long, but light meets it at only 0.85°. Seen from the star, those 84 cm look $84\times\sin0.85^\circ = 1.2$ cm wide. That is a thin ring. To catch more, Chandra has four such pairs, one inside the other. Together they catch what falls on 1,145 cm². A normal mirror of that width would catch ten times as much.

Is that enough? X-ray astronomers do with few photons. The sky is dark in X-rays, and each photon is caught singly, with its time, its place and its energy ({@ch:detectors}).

### Why grazing also saves the surface

Our table asked for an X-ray mirror that is true to a third of an atom. No one can make that. But the table assumed that light comes in head on. At a glancing angle $\alpha$, a bump of height $h$ shortens the path not by $2h$ but only by $2h\sin\alpha$. At 0.85° that is 67 times less. So the bumps may be 67 times higher, about 2.4 nm. This can be done, by polishing down to a few atoms. If the Earth were as smooth as Chandra's mirrors, its highest mountain would be less than 2 m tall.

Chandra's images are 0.5″ wide. A visible-light telescope of 23 cm above the air would be as sharp. By $\lambda/D$, a 1.2 m telescope at 1 nm could reach 0.0002″. In X-rays the making of the mirror sets the limit, and not its size.

::: cards
Q: How can a mirror reflect X-rays, which go straight into it at normal angles?
A: In matter their refractive index is slightly below 1. A ray that arrives at a very shallow angle cannot enter and is reflected completely.
Q: Why are X-ray mirrors nested inside each other?
A: Each is seen almost edge-on and catches only a thin ring of light.
Q: Why does an X-ray telescope bounce the light twice?
A: A single paraboloid at grazing angles has strong coma. A second bounce, off a hyperboloid, removes most of it.
Q: Why may an X-ray mirror have higher bumps than λ/28?
A: At a grazing angle α a bump of height h changes the path by only 2h sin α.
:::

## Gamma rays: no mirror at all

The critical angle shrinks as the energy grows. Somewhere around 100 keV it becomes so small that mirrors are hardly practical, and at much higher energies nothing turns a photon round. All the telescopes so far brought light together. Now we have to make pictures without doing that. There are three ways, for three ranges of energy.

### Cast a shadow

A sheet of lead a few millimetres thick or less still stops gamma rays of about 100 keV. So make a pinhole camera: a sheet with one small hole, and a detector behind it. Light from each direction lands in its own spot. That is a picture, and no ray was bent.

But a pinhole wastes nearly everything. Take a star that sends 5 photons through the hole during an exposure. The detector also gets hits from all sides, from particles and from the glow of the sky. Say there are 40 in each cell. Their scatter is more than 6, and 5 photons drown in it. A larger hole would let more light in, and blur the picture.

What about *many* small holes? With 1,000 holes you catch 1,000 times as many photons from the star. But then each star makes 1,000 spots, and the spots of all the stars lie on top of each other. It looks hopeless. Can such a mess be sorted out?

Try it with a single row. Here is a mask of seven cells, four open and three closed: `1 1 1 0 1 0 0`. The detector has seven cells too. Star A stands straight above. Each open hole lets 10 of its photons through, and background adds 5 to every cell.

{{fig sevencells wide | The same mask seen by two stars. Yellow cells are closed. The pattern of holes repeats at the ends. Star A stands straight above and lights cells 1, 2, 3 and 5. Star B is further to the left, so its shadow falls two cells further to the right. Cells that slide out on one side come in on the other.}}

Star B stands in another direction, so its shadow is the *same pattern*, moved by two cells. Suppose you know the mask and see only the bottom row of numbers for star B: 5, 5, 15, 15, 15, 5, 15. Where is the star? Test every direction in turn. For each one, work out which four cells such a star would light. **Add up those four and subtract the other three.**

- Suppose the star were straight above. It would light cells 1, 2, 3 and 5. The sum is $5+5+15+15 = 40$. The others hold $15+5+15 = 35$. The difference is 5.
- Suppose it were two cells over. It would light cells 3, 4, 5 and 7. The sum is 60 and the others hold 15. The difference is 45.

Do it for all seven directions, and you get 5, 5, **45**, 5, 5, 5, 5. One direction stands out, and it is the right one. The 45 is all 40 photons of the star, plus 5. The six wrong directions all give the same 5, which comes from the background.

Why are the wrong ones so perfectly even? Because of how the holes are placed. Slide the pattern `1110100` against itself by any number of cells, and exactly two open holes always fall on open holes, and the other two on closed ones. So the star's light cancels, in every wrong direction. Few patterns do that. With a careless choice, each star leaves faint ghosts of itself all over the picture.

With several stars, the detector holds the sum of their shadows. But adding and subtracting works on a sum just as on its parts, so each star makes its own peak. This is a **coded mask**. Comparing data with a pattern at every possible shift is called a **correlation**. It is related to the matched filter of {@ch:noise}, where we also looked for a known shape.

{{widget codedmask | Two stars (circled in the sky on the right) and a strong background, seen through different masks. | codedmask-p | The same simulated exposure through one hole and through 1,404 holes. In the middle is what the detector records, on the right the sky worked out from it. Through one hole there is nothing to see. The mask finds both stars, although its detector picture looks just as empty.}}

{@fig:codedmask} does this with a square mask of 53 by 53 cells. The live version starts with one hole. The printed one shows the first two settings.

1. **Look at the sky through one hole.** You will not find the stars, whatever the circles tell you. Now press "The special pattern". The bright star jumps to S/N 20 or so, and the faint one to about 10. The detector picture still looks like nothing.
2. **Set the background to zero** and both stars to 100 photons per hole. Now one hole works well too. A mask is worth its trouble only when there is background.
3. **Stay there and press "Random holes".** The sky is full of ghosts, and S/N falls to about 37. More light does not help, because the ghosts grow with the star. The special pattern gives over 200.
4. **Go back to the special pattern, still without background.** Set the faint star to 5 and the bright one to 0. S/N of the faint one is above 80. Now raise the bright one to 100, and it falls below 20. The light of the bright star is subtracted correctly on average, but its photon noise lies over the whole picture.

The last point is the price. With a mirror, a star's noise stays where the star is. With a coded mask, **every source adds noise everywhere**.

The next program is the whole method. The mask is built from a rule about square numbers that guarantees the even cancelling, in two dimensions. `corr` does the adding and subtracting for all 2,809 directions at once.

{{code coded_mask.py | See gamma rays with a sheet of lead and an FFT}}

The first two lines of output check the mask. Half of it is open, and a single star gives a peak of 1,404, one for each hole, with nothing beside it but rounding errors. Behind a hole, the brightest source adds only 0.59 of the average count, and the others add less. After decoding, it stands 154 times above the noise, and the weakest one 32 times.

{{fig coded wide | The listing's mask, the shadows of four sources on top of a strong background, and the decoded sky.}}

The Swift satellite uses this to catch gamma-ray bursts, flashes that may last only seconds and can come from anywhere. Its mask is made of about 52,000 small lead tiles. It has no perfect pattern but a random one, since with so many tiles the ghosts are weak. It sees a large part of the sky at once, and finds a burst to within 1 to 4 arcminutes.

### Watch the photon break up

At a thousand times higher energies, the lead becomes transparent. But a new process helps. When such a photon passes close to the nucleus of a heavy atom, it can turn into two particles, an electron and its opposite, a **positron**. They fly on in almost the direction of the photon. So the Fermi satellite has no optics at all. It is a stack of thin tungsten foils, in which photons turn into pairs, and of silicon strips, which record the tracks. Follow the tracks back, and you know where the photon came from.

This works for photons from about 20 million eV to a few hundred thousand million eV. Then it fails for a simple reason: there are too few of them. Fermi's instrument catches what falls on 0.8 m². The Crab Nebula is among the brightest sources in the sky at a million million electronvolts, 1 TeV. Above this energy it sends $2.3\times10^{-7}$ photons per second to a square metre. Even if Fermi never looked elsewhere, it would get 6 of them in a year.

### Use the sky as the detector

You cannot launch a detector the size of a football field. But you do not need to, because there is one above your head. A gamma ray that hits the upper air makes a pair, like in Fermi's foils. The electron and the positron pass other atoms and give off new gamma rays, which make new pairs. About 10 km up there is a **shower** of thousands of particles, all moving down in nearly the same direction.

They do not reach the ground. But they are so fast that they outrun light. How can that be? Nothing is faster than light in *empty space*. In air, light is slower by 0.03%, and these particles are not slowed by the same amount. A plane that is faster than its own sound drags a cone of sound behind it, the sonic boom. These particles drag a cone of light, faint and blue. It is called **Cherenkov light**.

The flash lasts a few thousand-millionths of a second. It lights up a pool on the ground about 250 m wide, with about 100 photons per square metre for a gamma ray of 1 TeV. That is little. But a mirror of 107 m², like those of the H.E.S.S. telescopes in Namibia, collects some 10,000 of them, and a fast camera sees them well above the glow of the night sky.

{{fig shower wide | Left: a gamma ray makes a shower, whose light covers a pool on the ground. Each telescope in the pool sees the shower as a streak that points back to where the gamma ray came from. Right: lay the pictures on top of each other. The source is where the streaks cross. Simulated, not to scale.}}

Here is the gain. *Wherever* in the pool your telescope stands, it sees the flash. So it catches every gamma ray that comes down within a circle 250 m wide. That is an area of 49,000 m², not the 107 m² of its mirror. From the Crab Nebula that makes about 40 an hour, in place of 6 a year.

Two problems remain. One streak tells you the line on which the source lies, but not where on it. With two or more telescopes in the pool, you see the shower from different sides, and the lines cross at the source ({@fig:shower}). And for every gamma ray, about a thousand atomic nuclei from space hit the air and make showers of their own. Those are ragged, while the shower of a gamma ray is a slim, smooth ellipse. The shape of the picture sorts out nearly all of them.

::: cards
Q: How does a coded mask make an image without optics?
A: Each source casts a shifted shadow of a known pattern of holes. For each direction, add the cells that a source there would light and subtract the others. True sources stand out.
Q: What must be special about the pattern of holes?
A: Shifted against itself by any amount, as many open holes must fall on closed ones as on open ones. Otherwise each source leaves ghosts.
Q: What is the price of a coded mask, compared with a mirror?
A: The photon noise of every source and of the background is spread over the whole image.
Q: Why can a modest Cherenkov telescope have a collecting area of 50,000 m²?
A: It detects a shower's light pool, about 250 m wide, wherever in the pool it stands. The atmosphere is the detector.
:::

## Not only light

The last trick, to let nature provide the detector and to watch it from outside, works for more than light.

**Neutrinos** are particles that pass through nearly everything, the Earth included. That lets them escape from places where light is trapped. It also means that a detector must be huge to stop one now and then. IceCube is a cubic kilometre of clear ice deep under the South Pole, with 5,160 light sensors frozen into it. When a neutrino does hit an atom, the fragments outrun light in ice and give off Cherenkov light. The order in which the sensors see it tells the direction.

**Gravitational waves** are ripples of space itself. When one passes, distances grow and shrink a tiny bit. LIGO splits a laser beam, sends the halves along two arms 4 km long at right angles, and brings them together again. If one arm becomes longer than the other, the two arrows of {@ch:diffraction} turn against each other and the brightness changes. LIGO can notice a change of a ten-thousandth of the width of a proton.

On 17 August 2017 both worlds met. LIGO and its European partner Virgo recorded the ripples of two neutron stars, very dense dead stars, that spiralled into each other. Fermi saw a flash of gamma rays 1.7 seconds later. The ripples told roughly where to look. In less than 11 hours a telescope found a new point of light in a galaxy there. Within about 13 to 16 hours came the first infrared and ultraviolet detections, after 9 days X-rays, and after 16 days radio waves. Each kind of telescope in this chapter saw a different part of one event.

## A clear signal and a blurred view

Look back at what each kind of light needed. In the infrared it was cold, for X-rays a glancing angle, for gamma rays a shadow or a sky full of air. In each case somebody found a way round what fails.

One problem we have left unsolved. Radio waves should be the easy ones. They come through the air by day and by night, any decent metal surface reflects them, and a receiver records the very wave, with its phase. Yet the 100 m dish of Green Bank shows a galaxy as a blob, and to see as sharply as a small telescope in your garden it would have to be tens of kilometres wide. Nobody can build that. But we have not yet used our one advantage. If you have the wave itself on record, do its parts have to meet in one mirror? {@ch:arrays} finds out.

::: problems
P: A cloud of gas and dust, in which stars are about to form, has a temperature of 15 K. At what wavelength does it shine most strongly? What kind of telescope do you need, and what temperature should its mirrors have?
S: $2.9\ \text{mm}/15 = 0.19$ mm, in the far infrared. The air blocks most of that, so the telescope belongs in space. Its mirrors should be as cold as possible: at 45 K they would shine most strongly at 0.064 mm, and still very brightly at 0.19 mm.
P: The FAST telescope in China uses 300 m of its dish at a time. What is its beam at 21 cm, if it is $1.2\,\lambda/D$ as at Green Bank? How does that compare with your eye's resolution of 1′?
S: $1.2\times0.21/300 = 8.4\times10^{-4}$ rad $= 2.9'$. One of the largest dishes on Earth sees about three times less sharply than your eye.
P: Find the wavelength at which a dish with surface error $\varepsilon$ has its highest gain.
S: Maximise $\ln G = -2\ln\lambda - (4\pi\varepsilon)^2/\lambda^2 + \text{const}$. The derivative is $-2/\lambda + 2(4\pi\varepsilon)^2/\lambda^3 = 0$, so $\lambda = 4\pi\varepsilon$. For Green Bank's 0.23 mm it is 2.9 mm, as in {@fig:radio}.
P: A source gives 0.5 mK in a receiver with $T_{\text{sys}} = 25$ K and a 100 kHz channel, for a spectral line. How long for S/N 5?
S: $\Delta T = 0.1$ mK is needed, so $\Delta\nu\,\tau = (25/10^{-4})^2 = 6.25\times10^{10}$ and $\tau = 6.25\times10^5$ s, about a week. Lines are expensive, because their bandwidth is small.
P: You want to focus X-rays of 6 keV with gold mirrors. Chandra's mirrors meet the light at angles from 0.45° to 0.85°. Its coating is iridium, but suppose it were gold. Which of its four pairs would do most of the work?
S: The critical angle of gold at 6 keV is 0.75°. The outermost pair, at 0.85°, lies above it and reflects little. The inner ones, at 0.45° and 0.61°, lie below it. This is why X-ray telescopes lose area towards high energies, and why those for the highest energies have long focal lengths, so that angles can be small.
P: Take the row of seven cells from the text, with both stars shining at once, A with 10 photons per hole and B with 20, and no background. What does the detector show, and what do you get for the directions "straight above" and "two cells over"?
S: A lights cells 1, 2, 3, 5 and B lights 3, 4, 5, 7. The cells hold 10, 10, 30, 20, 30, 0, 20. Straight above: $(10+10+30+30) - (20+0+20) = 40$, which is all of A's light. Two cells over: $(30+20+30+20) - (10+10+0) = 80$, all of B's. Neither star disturbs the other, apart from its noise.
P: In the coded-mask listing the detector is swamped by a uniform background, yet the decoded background is flat. Why?
S: The decoding array has almost as many −1 as +1 entries, so uniform light cancels. What does not cancel is its photon noise, spread evenly over the image.
:::
