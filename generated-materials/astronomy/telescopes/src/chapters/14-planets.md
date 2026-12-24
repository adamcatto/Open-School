---
id: planets
n: 14
part: The frontier
title: A firefly beside a lighthouse
lede: To photograph another Earth you must remove ten billion photons of starlight for every one you want to keep.
---

The ring around M87's black hole is 42 millionths of an arcsecond wide, and it has been photographed ({@ch:m87}). Now take a planet like ours, circling a star like the Sun, 33 light years (10 parsecs) away. It stands 0.1″ from its star. That is 2,400 times wider than the ring. A single mirror of 8 m separates such an angle with ease. Yet nobody has a photograph of another Earth. **What is missing is not sharpness. The planet is lost in the light of its star, which is about ten billion times brighter.**

This chapter is about removing that light. It takes three steps: block the star, cancel what leaks past the block, and tell what still remains from a planet.

Is it worth the trouble? As of December 2026 we know of almost 6,500 planets around other stars. Nearly all were found by their effect on the star, as in {@ch:spectra}, and have never been seen themselves. A strict count in 2022 found only 22 planets that had been *seen*. But only light from the planet itself can be spread into a spectrum that shows what its air is made of. In that spectrum we could look for water, for oxygen, and perhaps for signs of life.

## How faint is an Earth?

A planet like ours makes no visible light. It shines because it is lit. So count what it catches. From the Sun, the Earth is a disc with a radius of 6,370 km. The sunlight that arrives here is spread over a sphere with a radius of 150 million km. The Earth's share is the area of the disc divided by the area of the sphere. With $R_p$ for the radius of the planet and $a$ for its distance,

$$\frac{\pi R_p^2}{4\pi a^2} = \left(\frac{R_p}{2a}\right)^2 = 4.5\times10^{-10}.$$ {#eq:planetshare}

Clouds, sea and land send about 30% of it back into space, in all directions. That leaves about $1.4\times10^{-10}$ of the Sun's light. This is the **contrast**: the brightness of the planet divided by that of its star. A more careful calculation (in the box) gives $1.2\times10^{-10}$ when we see half of the lit side, as with a half Moon.

So there is one photon from the Earth for every eight billion from the Sun. Compare it with people: there are about eight billion of us, and you are looking for one.

::: math The same, with the phase
How much light comes our way depends on how much of the lit side we see. Astronomers compare a planet with a flat white disc of the same size, lit and seen face on. Such a disc would send us $(R_p/a)^2$ of the star's light. A planet seen fully lit sends a share $A_g$ of that, called its **geometric albedo**. A half-lit matt ball sends $1/\pi$ of what it sends when full. So at half phase

$$C \approx \frac{A_g}{\pi}\left(\frac{R_p}{a}\right)^2.$$

For the Earth $R_p/a = 4.3\times10^{-5}$ and $A_g\approx0.2$, so $C = 1.2\times10^{-10}$. For Jupiter, eleven times larger and five times further out, with $A_g\approx0.5$, it is $1.3\times10^{-9}$. Published values differ by a factor of about two, because of clouds and because each author chooses a phase.
:::

### Why not take a larger telescope?

Suppose the sky holds only these two points of light, and the telescope is perfect. You know from {@ch:diffraction} what happens to the star. Its image has rings, and they reach far out. The rings get fainter with distance, but not nearly fast enough.

{{fig contrast wide | How bright a planet is beside its star, and at what angle. Blue: planets of our own system in visible light, half lit, seen from 33 light years. Gold: the average glare that a star spreads around itself in a perfect 8 m telescope at 600 nm. Red: three real planets of the star HR 8799, in the infrared, at their measured angles. The broken line shows what a survey with an 8 m telescope on the ground reached in the infrared. The dotted lines are goals, not results.}}

Find the Earth in {@fig:contrast}, and go straight up to the gold line. At 0.1″ the glare is $1.5\times10^{-4}$ of the star. That is a million times brighter than the planet. A longer exposure does not help, because it makes both brighter by the same factor.

A larger mirror does help, but too slowly. It pulls the rings closer to the star, and at a fixed angle the glare falls as $1/D^3$. To bring it down by a factor of a million, the mirror must be a hundred times wider: more than 800 m. So we have to find something cleverer. The light of the star has to be *taken out*.

::: cards
Q: What is the contrast between the Earth and the Sun in visible light, and their separation seen from 10 parsecs?
A: About 10⁻¹⁰, at 0.1 arcseconds.
Q: An 8 m telescope can easily separate 0.1″. Why can it not photograph an Earth beside a star 10 parsecs away?
A: The rings of the star's image are about a million times brighter there than the planet.
:::

## A trick with two focuses

The Sun's corona is a faint glow around a glaring disc. For centuries it could be seen only when the Moon covered the Sun in a total eclipse. Bernard Lyot wanted to see it on an ordinary day. He put a dark disc into the telescope, at the focus, where the image of the Sun falls. It was not enough. A halo of light was left, and he traced it to diffraction at the edge of the lens. So he removed that too, with a second barrier further along. On 12 July 1931, on the Pic du Midi in the Pyrenees, he took the first photograph of the corona without an eclipse. The instrument is called a **coronagraph**, and it works for any star.

The first barrier is easy to understand. The second is the trick. Why should the light that gets past the first barrier gather in one place, where a second one can catch it?

### What the dark spot leaves

The answer needs one rule, and the rest of the chapter uses it again and again. Think of the wave as it crosses the mirror, and take it apart into ripples, as we did with pictures in {@ch:diffraction}. Coarse ripples have a few waves across the mirror, and fine ones have many. A ripple acts like a grating ({@ch:spectra}). If it has $m$ waves across a mirror of width $D$, their spacing is $D/m$, and light leaves such a pattern at the angle

$$\theta = \frac{\lambda}{D/m} = m\,\frac{\lambda}{D}.$$ {#eq:place}

::: key
Each place in the image belongs to one ripple of the wave across the mirror. The centre of the image collects the coarse ripples. The further out, the finer the ripple.
:::

Now put a dark spot on the centre of the image. By this rule it takes the *coarse ripples* out of the wave, and leaves the fine ones. What does a wave look like without its coarse ripples?

{{fig rim wide | Top: light of a star along one line across the mirror. The dark spot takes the coarse ripples away, and what is left sits at the two edges. Bottom: light of a planet 7 λ/D from the star. Its wave arrives tilted, so along the mirror it swings up and down. The spot takes little of it, and what is left fills the whole width.}}

Look at the top row of {@fig:rim}. The star's wave is flat across the mirror and stops sharply at the edges. The coarse ripples make up the flat middle. The fine ones are there for one purpose only, to make the edges sharp, just as they did for the hard stripes in {@fig:edge}. So when the coarse ripples are gone, **the middle is dark and the remaining light sits at the edges**.

That is Lyot's halo, and now it is in a place where we can get at it. Let the light spread out again behind the spot, until a lens or mirror forms a new image of the *telescope mirror*. (Such an image of the opening is called a **pupil**.) The leftover starlight is a bright rim around a dark middle. Put a screen there with a hole a little smaller than the mirror's image, the **Lyot stop**. It cuts the rim off. Then form the final picture with what goes through.

And the planet? Its light comes from a slightly different direction, so its image misses the dark spot. In the bottom row of {@fig:rim} its wave gets past almost unharmed. It fills the whole width, and the stop takes only the part at the edges.

{{widget corona | A star with a planet, without and with a coronagraph. The middle picture is the second pupil, and the circle on it is the stop. | lyot | Light passing through a coronagraph: the pupil, the first focus, the soft mask, the next pupil with the leftover starlight around its rim (the stop is the red circle), and the final image. Pictures 2 and 5 are drawn in steps of brightness. The brightest shade of 5 is as faint as the faintest shade of 2.}}

In the live version of {@fig:corona}, do three experiments.

1. **Set the mirror error to its smallest value and the mask to 4.** In the right-hand picture the planet outshines what is left of the star 490 times. On the left it is lost.
2. **Widen the stop to 100%.** The rim gets through, and the rings are back.
3. **Bring the stop back to 74%, and move the planet towards the star.** At 7 λ/D it keeps 78% of its light. At 3 λ/D it keeps only 10%, because now it stands behind the mask.

On paper, follow the five pictures from left to right: the pupil, the star's image, the mask, the bright rim, and the final image.

{{code coronagraph.py | A coronagraph in four Fourier transforms}}

The four numbered lines of the program are the four steps: pupil, focus with its mask, pupil with its stop, final image. The first two lines of the output compare the light that is left between 5 and 9 λ/D. Without a coronagraph it is $1.2\times10^{-4}$ of the star's peak. With one it is $2.4\times10^{-10}$. That is only twice as bright as an Earth. The rest of the output shows what happens when the mirror is not perfect, and we will come to it.

### What it costs

The last line of the output says that a planet at 7 λ/D keeps 77% of its light. That is what the soft edge of the mask leaves. The stop costs more. It lets only the inner 72% of the width through, which is 52% of the area, so half of the light is gone before the mask is counted. The picture is less sharp too, as if the mirror were 72% as wide.

The harder limit is how *close* to the star you can look. The mask covers the planets that stand near the star. The program gives:

| Half-width of the mask | Starlight left at 5 to 9 λ/D | Planet at 4 λ/D keeps | Planet at 7 λ/D keeps |
|---|---|---|---|
| 3 λ/D | $3.6\times10^{-8}$ | 50% | 95% |
| 4 λ/D | $2.4\times10^{-10}$ | 25% | 77% |

A smaller mask shows closer planets. But it takes away only the very coarsest ripples, so the bright rim gets wider and reaches further into the second pupil, where the stop lets it through. Modern coronagraphs use cleverer masks and do better. Designs for Earth-like planets aim to work from about $3\,\lambda/D$ outwards.

This decides the size of the telescope. In visible light at 600 nm, 0.1″ is $4.8\times10^{-7}$ radians, so $3\,\lambda/D$ is smaller than that only for $D > 3.7$ m. Sharpness matters after all, though for another reason than we thought at first.

::: cards
Q: Why does the light that a central mask leaves behind gather at the rim of the next pupil?
A: The mask removes the coarse ripples of the wave, which make up its flat middle. The fine ones that remain only serve to make the edges.
Q: Describe the steps of a Lyot coronagraph.
A: A mask at the focus blocks the star's core. The leftover starlight gathers at the rim of the next pupil image. A slightly undersized stop there removes it. Then the final image is formed.
Q: A ripple in the starlight has m waves across the mirror. Where in the image does its light go?
A: To m λ/D from the star, on both sides.
:::

## False planets

In the program the mirror was perfect. Now read the next lines of its output. With an error of 10 nm rms in the wave, the leftover light is $2.3\times10^{-5}$. By the standards of {@ch:flaws} that is a superb telescope. For an Earth it is 200,000 times too bright. What went wrong?

Suppose the mirror has a slight ripple in its surface, seven waves from edge to edge. By {@eq:place} it sends a little of the starlight to 7 λ/D on both sides of the star. There it forms two small, sharp points, just like the image of a star. The mask does not stop them, because they do not fall on it. The Lyot stop does not either, because the ripple covers the whole mirror. In the picture they look like two planets.

A real mirror has ripples of every fineness and direction, so it fills the picture with such points. They are **speckles**, like those that the air makes ({@ch:air}).

::: key
A flaw of the telescope can look exactly like a planet: a small round point, near the star, in the same place in every exposure.
:::

(Could you not reject every point that has a twin on the other side? Sadly not. Dust and an uneven coating make ripples in the *brightness* of the wave as well. Together the two kinds can strengthen one of the twins and cancel the other.)

### How flat is flat enough?

How bright is such a false planet? Say that the crests of the wave are ahead by a small angle $a$, and the hollows behind by the same angle. Each patch of the wave is an arrow ({@ch:diffraction}), and the ripple turns it by at most $a$ to one side or the other. At the place where the false planet appears, half of this effect adds up to one side of the star and half to the other. So the sum there has the length $a/2$, if the star itself has 1. Brightness is the square:

$$C_{\text{speckle}} = \left(\frac a2\right)^2.$$ {#eq:speckle}

Try it on a wave with crests of 2 picometres, two millionths of a millionth of a metre. As a share of a wavelength of 600 nm, times $2\pi$, that is $a = 2.1\times10^{-5}$. Then $C = 1.1\times10^{-10}$: one false Earth on each side of the star.

A hydrogen atom is about 100 picometres wide. And since light meets a bump on a mirror twice, the glass may be wrong by only 1 picometre. If you blew up a 6 m mirror to the size of the Earth, that would be a bump of 2 thousandths of a millimetre.

The square in {@eq:speckle} is also what the program shows. Each time the error gets 10 times smaller, the leftover light falls by 100: $2.3\times10^{-5}$, $2.4\times10^{-7}$, $2.6\times10^{-9}$. The last step stops at $2.6\times10^{-10}$, because there the leak of the mask itself takes over.

::: math One ripple, two false planets
Give the wave a ripple of small height $a$ radians, $\phi = a\cos(2\pi m x/D)$. Then

$$\e^{\i\phi}\approx 1 + \i\phi = 1 + \frac{\i a}{2}\,\e^{2\pi\i mx/D} + \frac{\i a}{2}\,\e^{-2\pi\i mx/D}.$$

The 1 is the star. Each exponential is a tilted flat wave, so each makes a copy of the star, at $\pm m\lambda/D$, with the relative brightness $(a/2)^2$. The next term of the series, $-\phi^2/2$, is smaller by another factor of $a$, and can be ignored.
:::

### Cancel it

No one can polish glass to a picometre. Fortunately no one has to. {@ch:ao} used a flexible mirror to undo the dents of the air. Here it has an easier task, because the flaws of a telescope in space hardly change. Push the flexible mirror into the same ripple, with its hollows where the flaw has its crests, and the two cancel. Both false planets vanish together.

{{widget nuller | A star behind its mask, with a ripple of 10 picometres in its light and a real Earth nearby. Move the blue ripple of the flexible mirror until only one planet is left. | nuller-p | Top: a ripple of 10 picometres in the starlight (red), and the ripple that the flexible mirror adds (blue, broken). Bottom: what the camera sees, with a real Earth in the picture. A ripple in the wrong place makes the false planets brighter. The right one removes them, and the Earth stays.}}

In the live version of {@fig:nuller}:

1. **Raise the height of the mirror's ripple to 10 pm.** The false planets change, and the Earth stays as it is. So you know already which of the three points is real.
2. **Now turn the shift until the false planets are gone.** You need 310°, half a wave away from the flaw.
3. **Let the flaw grow by 2 pm.** Two false planets are back, each about as bright as the Earth.

The first task shows something important. Why does the mirror not change the Earth? Light from the planet and light from the star have nothing to do with each other. Their waves keep no step, so they cannot cancel. A speckle is starlight, and so more starlight can cancel it. The mirror's ripple also sends a little of the *planet's* light aside, but that is a tiny share of something already faint.

### Find the arrow in the dark

You had it easy, because you could see the arrows on the right. The camera cannot. It measures brightness, which is the square of the arrow's length, and says nothing about the direction. So how does the telescope know which way to push?

It tries something and watches what happens. Suppose that the speckle's arrow points 3 to the right and 4 up. We do not know that. The camera only says $3^2+4^2 = 25$.

1. Push the mirror so that it adds 1 to the right. The camera now says 32. If the unknown part to the right is $x$, the change is $(x+1)^2 - x^2 = 2x+1$. That is 7, so $x = 3$.
2. Take this push back, and add 1 upwards in its place. The camera says 34. So $2y+1 = 9$, and $y = 4$.
3. Now we know the arrow, and the mirror adds 3 to the left and 4 down. The speckle is gone.

Three pictures were enough to find an arrow that no camera can see. A real instrument does this for all speckles at once, and repeats it, since no push is quite exact. The result is a **dark hole**: a region beside the star where the speckles have been cancelled. How large can it be? The finest ripple that a flexible mirror can make has one actuator up and the next one down. With 40 actuators across, that is 20 waves, so by {@eq:place} the hole can reach out to 20 λ/D.

### Then hold still

In a laboratory, in a vacuum tank, this has worked down to less than $4\times10^{-10}$. In space the difficulty is time. To measure the arrows you need photons, and after cancelling there are few of them left. The mirror can only be reset now and then, and between two settings nothing may move by more than a few picometres. A change of temperature bends the mirror, and a spinning wheel shakes it. **The mirror does not have to be perfect. It has to stay the same.**

::: cards
Q: A ripple in the wavefront has an amplitude of a radians. What does it add to the image?
A: Two speckles, one on each side of the star, each with (a/2)² of its brightness.
Q: Why must a telescope that images Earths be stable to picometres?
A: A ripple of 2 pm in the wave makes a false planet at 10⁻¹⁰, as bright as an Earth.
Q: A flexible mirror can cancel a speckle. Why does it not cancel the planet?
A: The speckle is starlight, so other starlight can cancel it. The planet's light does not keep step with the star's.
Q: A camera sees only the brightness of a speckle. How can one find the direction of its arrow?
A: Add small known arrows with the flexible mirror and see how much the brightness changes.
:::

## Telling planets from flaws

Some speckles always stay. A telescope on the ground has it worst, since the air leaves new ones all the time. So there comes a moment when you look at a point of light and have to decide: planet or flaw? {@ch:m87} had the same problem with its ring, and the same way out. Change something, and see what survives. **A planet belongs to the sky. A speckle belongs to the telescope.** Anything that separates the two will do.

### Turn the telescope

{@ch:designs} described a nuisance. On an alt-azimuth mount the picture slowly turns while the telescope follows a star, by {@eq:fieldrot}, and the camera must turn with it. Now switch that motor off on purpose. The planet goes round the star from one picture to the next. The speckles come from the telescope's own optics, and stay where they are.

Here are two pixels in five pictures. The planet has a brightness of 10. It crosses pixel A in the third picture and pixel B in the fourth.

| | 1 | 2 | 3 | 4 | 5 | Median |
|---|---|---|---|---|---|---|
| Pixel A | 50 | 50 | **60** | 50 | 50 | 50 |
| Pixel B | 20 | 20 | 20 | **30** | 20 | 20 |

No single picture shows a planet. Pixel A is always brighter than B, planet or not. But take the median of each row, the middle value, as with the muon hits in {@ch:detectors}. It is a picture of the speckles alone, since the planet is never in one pixel for long. Subtract it, and only the two 10s are left. Then turn each picture back, so that the planet always falls on the same place, and add them all. {@fig:adi} does this with whole pictures.

{{fig adi wide | Twelve simulated pictures, taken while the sky turns. In frame 1 the planet lies on a speckle, and in frame 12 it has moved on. The median shows the speckles. After subtracting it, turning each frame back and adding, only the planet (circled) is left.}}

This is **angular differential imaging**. In an hour it makes the speckles 20 to 50 times weaker. It has a weak spot, and the table shows where: the planet must *leave* the pixel. If the picture turns by 60°, which is about one radian, a planet 0.63″ from its star moves by 0.66″. For an 8 m telescope at 1.65 µm that is 15 times the width of its image. A planet at 0.1″ moves by only 2.5 widths, and you begin to subtract the planet from itself. Close to the star, where the interesting planets are, the method is weakest.

In space nothing turns by itself, so the whole spacecraft is rolled between two pictures. Or it is pointed at another star, one without a planet, to get a picture of the speckles alone.

### Change the colour

By {@eq:place} a speckle sits at $m\,\lambda/D$, so it moves outwards when you look at a longer wavelength. A planet stays. From 1.5 to 1.8 µm, a speckle at 7 widths from the star moves to 8.4. Again this works best far from the star. At 2 widths it moves by less than half a width.

### Read the spectrum

A speckle is starlight, and carries the dark lines of the star. A planet has lines of its own, and they are shifted, because it moves along its orbit ({@ch:spectra}). In 2014 astronomers reported what a spectrograph with $R = 100{,}000$ had recorded at the place of the planet β Pictoris b, 0.4″ from its star. The planet is 3,800 times fainter than the star at 2.3 µm, and even at its own place it was buried in 100 to 500 times more starlight. But the light there held the many lines of carbon monoxide, which the star does not have, shifted by 15 km/s. The lines were also widened. The planet spins, and its equator moves at 25 km/s, faster than that of any planet of our Sun.

This works even where a picture shows nothing. You do not have to see a point. You only need a pattern of lines that the star cannot have made.

### Wait

One impostor passes all three tests: a faint star far behind, which only happens to stand next to ours. It does belong to the sky. But the nearer star moves across the sky over the years, and takes its planets with it. The background star stays behind. So before anyone announces a planet, they look again a year or more later.

Even so, mistakes happen. A point of light beside the star Fomalhaut was presented as a planet in 2008. Later its light turned out to be nothing but starlight, scattered back to us by dust.

::: cards
Q: How does angular differential imaging separate planets from speckles?
A: With the camera fixed to the telescope, the sky (and planet) rotates while the speckles stay. Subtract the median, turn the frames back and add.
Q: Why does angular differential imaging fail close to the star?
A: There a planet moves by less than about the width of its own image, so it is still in the median and is subtracted from itself.
Q: How does a speckle move when you go to a longer wavelength, and how does a planet?
A: The speckle moves outwards in proportion to the wavelength. The planet stays.
Q: Which test unmasks a background star?
A: Wait. The target star moves across the sky with its planets, and the background star does not go along.
:::

## Two ways round the problem

**Look at the planet's own warmth.** Everything warm glows, most strongly at a wavelength of about 2.9 mm divided by its temperature in kelvin ({@ch:spectrum}). For the Earth, at 288 K, that is 10 µm. There the star is well past its peak. The contrast improves to about $10^{-7}$, a thousand times easier. The price is sharpness. To put 0.1″ at $3\,\lambda/D$ at 10 µm takes a mirror 62 m wide, and it has to be cold ({@ch:spectrum}), so it must be in space. Several telescopes flying as an array ({@ch:arrays}) could do it, and there are proposals for that.

::: math Where does the factor of a thousand come from?
At 10 µm the glow of a black body is proportional to $1/(\e^{hc/\lambda kT}-1)$, times its area. The exponent $hc/\lambda kT$ is $1439/T$, with $T$ in kelvin: 0.25 for the Sun and 5.6 for the Earth, whose glow to space corresponds to about 255 K. So

$$C = \left(\frac{R_p}{R_\star}\right)^2\frac{\e^{0.25}-1}{\e^{5.6}-1} = \left(\frac1{109}\right)^2\times\frac{0.28}{270} \approx 9\times10^{-8}.$$
:::

The planets of the star HR 8799 can be seen for the same reason, only more so. They are young, some 60 million years old, and still hot from their formation, at around 1,000 K. In the near infrared they reach $10^{-5}$ of the star's light. That is ten thousand times better than Jupiter manages with reflected sunlight. They are also far from their star. That is why the red points in {@fig:contrast} stand where the instruments can reach them.

**Keep the starlight out of the telescope.** If the light never enters, no mirror can scatter it. A **starshade** is a screen that flies far in front of a space telescope and puts it into the star's shadow. One study chose a screen 52 m wide at a distance of 76,600 km. From the telescope it looks 0.14″ wide, or 0.07″ from its middle to its edge, so a planet at 0.1″ can just be seen past it. A round screen would not do, because light bends around its edge and meets again in the middle. So the edge is cut into petals, which let the shadow set in gradually. This is the soft mask again, outside the telescope. The price is patience. To point at another star the screen has to fly there, which takes up to two weeks. No starshade has flown yet.

## Where we stand

**From the ground**, telescopes of 8 m have photographed young giant planets. A survey with the instrument SPHERE typically reached $6\times10^{-6}$ at 0.8″ in the infrared. The first three planets of HR 8799 were announced in 2008 and a fourth followed. Then astronomers searched old data again, and found the first three in Hubble pictures from 1998. Since then they have been followed as they move along their orbits.

**In space**, NASA's Roman telescope was launched on 30 August 2026. It carries the first coronagraph in space that cancels speckles with flexible mirrors, two of them, each with about 1,600 actuators. In the first days of December, after many hours of adjusting, it reduced the light of the star 11 Ursae Minoris by a factor of more than 10 million. That met its goal of $10^{-7}$. The team hopes for $10^{-8}$. Jupiter needs $10^{-9}$, the Earth $10^{-10}$.

**Next** could come the Habitable Worlds Observatory, which is being studied for the 2040s: a space telescope of 6 to 8 m, designed from the start for $10^{-10}$, with a wave that keeps still to a few picometres.

And when all the starlight has gone, what is left of the planet? With a 6 m mirror, an Earth at 33 light years brings one photon every three seconds. To find oxygen in its air, these few photons must be divided among the colours, and each colour needs enough of them for the test in {@ch:noise}. Now the demands pull against each other. The planet must stand clear of the mask, which asks for a wide mirror. So does the shortage of photons. But a wide mirror must be folded to fit into a rocket, and a mirror made of pieces is harder to keep still. How do you choose? And is $\lambda/D$, on which all of this rests, really the last word? {@ch:limits} takes up both questions.

::: cards
Q: Why were young giant planets the first to be photographed?
A: They still glow from their formation, so in the infrared they reach about 10⁻⁵ of their star's light. They are also far from their star.
Q: Why is an Earth easier to see at 10 µm, and what does it cost?
A: It glows there itself, so the contrast is about 10⁻⁷. But the resolution λ/D is some 15 times worse than in visible light.
:::

::: problems
P: The Sun would have magnitude 4.8 at 10 parsecs. How bright is an Earth there? How many photons per second does a 6 m telescope catch from it in the V band?
S: $C=1.2\times10^{-10}$ is 24.8 magnitudes, so $V = 29.6$. From {@eq:photons}: $8.8\times10^9\times10^{-11.84}\times28.3 = 0.36$ per second, before losses.
P: To see oxygen's band at 760 nm you need $R\approx70$ and about 100 photons per element of the spectrum. If the total efficiency is 10%, how long does it take? Take the photon rate of the V band. What changes if the leftover starlight at the planet's place is twice as bright as the planet?
S: The V band, of fractional width 0.16, holds $0.16\times70 = 11$ elements, so each gets $0.36\times0.1/11 = 0.0033$ photons per second. One hundred take about 30,000 s, or 8.5 hours, and give a signal-to-noise ratio of 10. The leftover light adds noise. By {@eq:ccd} the ratio is $St/\sqrt{St+Bt}$ with $B = 2S$, so the same ratio takes three times as long: about 26 hours for one planet.
P: The camera shows a speckle of brightness 13. When the mirror adds an arrow of 1 to the right it shows 8. When the mirror adds 1 upwards instead it shows 18. Which arrow must the mirror add to cancel the speckle?
S: To the right: $2x+1 = 8-13 = -5$, so $x=-3$. Upwards: $2y+1 = 18-13 = 5$, so $y = 2$. Check: $(-3)^2+2^2 = 13$. The mirror must add 3 to the right and 2 down.
P: You want to see a Jupiter ($1.3\times10^{-9}$). How large may a single ripple in the wave be, at 600 nm, before it makes a false planet as bright? And how large on the glass?
S: $a = 2\sqrt{1.3\times10^{-9}} = 7.2\times10^{-5}$ radians. Times $600\text{ nm}/2\pi$ that is 6.9 pm in the wave, and half of it, 3.4 pm, on the glass. The planet is 11 times brighter than the Earth, but the tolerance is only $\sqrt{11} = 3.3$ times larger.
P: Why does the listing fade the mask softly instead of using a hard disc?
S: A mask with a hard edge cuts through the rings of the star's image abruptly. By the rule of {@eq:place}, turned round, a sharp edge at the focus spreads light far across the next pupil, so some leftover starlight lands in the *middle* and not just at the rim. The stop cannot remove that. Multiply by `sep > mask` instead and the leftover light rises from $2.4\times10^{-10}$ to $7.5\times10^{-6}$.
:::
