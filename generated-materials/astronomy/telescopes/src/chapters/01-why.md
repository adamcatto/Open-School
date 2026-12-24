---
id: why
n: 1
part: Seeing
title: What a telescope is for
lede: Not magnifying. A telescope collects more light than an eye can, and separates directions an eye would blur together.
---

What can a telescope do that your eye cannot? Most people answer that it magnifies. It does, but magnifying alone would show you nothing new. A telescope does two things that matter. It **catches more light**, so that you can see things that are too faint for the eye. And it **tells finer directions apart**, so that you can see detail where the eye sees one blurred dot. Both come from the same place: the opening that lets the light in is wider than the one in your eye.

This chapter shows why width gives you both, and how to put numbers on them. At the end we can say exactly what is wrong with the toy telescope that promises "600×".

## A star's light, spread thin

Start with a star that you can see without any help. Vega is the bright star high overhead on northern summer nights. Its light left it 25 years ago and has been spreading ever since, in all directions at once. By now that light fills the surface of an enormous sphere, with Vega at the centre and you on the rim, 25 light years away. The only part of it that you see is the part that falls into your **pupil**, the dark hole in the middle of your eye. In the dark it opens to about 7 mm.

So your eye gets the share of the starlight that a 7 mm hole takes from a sphere 50 light years across: about one part in $2\times10^{40}$. Yet Vega looks bright, because it sends out so much. Light comes in tiny portions that cannot be divided, called **photons**. Even after all that spreading, about 340,000 photons of Vega's green light enter your pupil every second.^[We compute this number later in the chapter. "Green light" here means the light that passes a standard green filter. The other colours come on top.]

What happens if the star is further away? At twice the distance the same light covers a sphere twice as wide, which has four times the surface. Your pupil has not grown, so it gets a quarter of the light.

{{fig spread wide | Why distant stars are faint. The light that passes through one square at distance 1 covers four such squares at distance 2, and nine at distance 3. No light is lost on the way. It is spread more thinly, and your pupil (blue) gets a smaller share.}}

Now take a star a million times fainter than Vega. It could be a star just like Vega, a thousand times as far away. Your pupil receives one of its photons every three seconds. The eye adds up light for only about a tenth of a second before it starts again, so nearly every time it adds up, it finds nothing from this star. The star is there, and its light is falling on you. You are not catching enough of it.

Could you make the eye more sensitive? Not by much, because there is hardly anything to be sensitive to. **What you need is more of the light, and it is landing all around you**: on your forehead, on your shoulders, on the ground.

## The first job: catch more light

Rain helps to see what to do. If a cup in the garden catches too little water, you put out a wide tub. The rain is the same everywhere, and the wider opening catches more of it. A telescope is a tub for light. The width of the opening through which it takes in light is called its **aperture**.

{{fig buckets wide | The same patch of sky through four apertures, ten seconds each, simulated photon by photon and printed as a negative. The numbers are the photons collected from one 18th-magnitude star, a very faint one. The stars were always there.}}

In {@fig:buckets} nothing changes from left to right except the width of the opening. Follow the one star whose photons are counted above each picture. The 5 cm telescope caught 4 of them in ten seconds, and the 8 m telescope 111,506. How much more should a wider opening catch? What counts is its area. A round opening of diameter $D$ has the area $\pi D^2/4$, so twice the diameter catches **four** times the light, and ten times the diameter a hundred times. From 5 cm to 8 m the diameter grows 160 times, and the light $160^2 = 25{,}600$ times. That is the ratio of the two counts.

The same comparison works for your eye. An 8 m mirror is 1,143 times as wide as your pupil, so it catches 1.3 million times as much light. The star that sent you one photon every three seconds sends the mirror more than 400,000 a second. That is more than your eye gets from Vega.

There is a second way to read the same numbers. Light thins out with the square of the distance, and an opening gathers it with the square of its diameter. The two squares cancel. **An opening ten times as wide sees the same kind of star ten times as far away.** The diameter of a telescope tells you how far it reaches:

| Opening | Light, compared with your eye | How far away the Sun could be and still be just visible |
|---|---|---|
| Your pupil, 7 mm | 1 | 55 light years |
| 5 cm | 51 | 390 light years |
| 1 m | 20,000 | 7,800 light years |
| 8 m | 1.3 million | 63,000 light years |
| 39 m | 31 million | 310,000 light years |

The first line may surprise you.^[It assumes a dark sky and empty space. From 55 light years away the Sun would be of the sixth magnitude, the limit of a good eye. A problem at the end of the chapter asks you to check it. Between the stars there is also dust, which dims distant ones further.] The Sun is an ordinary star, and from 55 light years away you would only just find it on a dark night.

### Could a small telescope just wait?

Photons keep coming, so why not leave a small bucket out for longer? A camera, unlike the eye, can add up light for hours, and astronomers use this all the time. The number of photons is the rate times the time, so a 5 cm telescope can catch what the 8 m telescope catches in ten seconds. It needs 25,600 times as long: 71 hours of darkness, more than a week of nights. And it must do that for every patch of sky. Some things do not wait either, such as an exploding star that changes from hour to hour. Time can stand in for area, at a high price.

It cannot stand in for the second thing that width gives you.

::: cards
Q: Why does a star look fainter from further away, although no light is lost on the way?
A: The light spreads over a larger sphere. At twice the distance it covers four times the area, so an opening of the same size gets a quarter of it.
Q: A telescope has three times the diameter of another. How much more light does it catch?
A: Nine times as much. Light goes with the area of the opening, which is proportional to D².
Q: How much further away can you see the same kind of star with an opening ten times as wide?
A: Ten times as far. Light received goes as D² divided by distance², so the two squares cancel.
:::

## The second job: tell directions apart

Watch a car come towards you at night on a long straight road. Far away its headlamps are one point of light. As the car comes closer, the point turns into two. The lamps were 1.5 m apart the whole time. What grew was the **angle** between them, as seen from where you stand.

The sky offers us nothing else. We cannot see how far away a star is or how wide. We see the direction from which its light arrives. So every size in the sky is an angle: the angle between light from the left edge and light from the right edge. By {@eq:small-angle}, the same thing spans half the angle at twice the distance.

An instrument that cannot tell two directions apart blurs them into one. The smallest angle that it can still show is its **resolution**. For a good eye this is about one arcminute, 1/60 of a degree. For the headlamps, that means a distance of about 5 km. Beyond it, two lamps look like one.

Now look up at Jupiter. When it is near us, its disc is about 45 arcseconds wide, three quarters of an arcminute. That is just too small for your eye, so the largest planet looks like a bright dot. It also has four large moons. They would be bright enough to see if they stood alone in the sky. But they stay within about 10 arcminutes of the planet, close beside something far brighter, and your eye spreads that glare over them. They were recognised as moons only in 1610, when Galileo pointed a lens 38 mm wide at Jupiter and saw them as separate points of light.

{{fig angles wide | Angles in the sky, from one degree on the left to ten microarcseconds on the right. Thin ticks are a factor of ten apart; thick ones mark the units. Blue circles are things to look at; red diamonds are the finest detail an instrument can show. A circle can be seen as more than a dot only by instruments to its right.}}

{@fig:angles} shows how far instruments have come since. To read it, pick a blue circle and look for red diamonds to its right. The Moon lies to the left of the human eye, so you see it as a disc with markings. Jupiter lies just to the right of the eye, but far to the left of a 10 cm telescope, which shows its cloud belts. For Betelgeuse, the bright red star in Orion, Hubble is only barely fine enough. For most other stars it is not.

Two things in the picture should bother you. First, a 10 cm telescope is listed together with "any size through bad air". The air above us blurs starlight so much that a giant telescope on the ground may show no more detail than a small one. {@ch:air} explains why, and {@ch:ao} how to repair it. Second, the two instruments furthest right are not single telescopes. They are groups of telescopes that work together, and {@ch:arrays} shows how.

## Why a wider opening is sharper

That a wide opening catches more light is no surprise. That it also tells directions apart better is less obvious. A wide window does not give you a sharper view than a narrow one. So why should size help?

The reason is that light is a wave. From a star, it arrives as a long train of flat crests, one behind the other, like swell from a distant storm. For green light the crests are only 0.55 thousandths of a millimetre apart. This spacing is the **wavelength**, written $\lambda$ (the Greek letter lambda).

Take a star straight ahead. Each crest reaches all parts of the opening at the same moment. Now take a second star slightly to one side. Its crests come in slightly tilted, so each one touches one edge of the opening first and the other edge a little later. **That small gap is all that distinguishes the two directions.**

{{fig tilt wide | Crests from two stars, one straight ahead (blue) and one at an angle θ (red). The angle is the same in both pictures and much exaggerated. Across the narrow opening the two sets of crests hardly differ. Across the wide one, the tilted crest has fallen a whole wavelength behind at the far edge.}}

How large is the gap? The tilted crest is off by the angle $\theta$, so across an opening of diameter $D$ it falls behind by $D\,\theta$, with the angle in radians. A gap of a small fraction of a wavelength hardly changes the wave, and the two stars look alike. When the gap reaches about one full wavelength, the difference is plain. Try it for two stars one arcsecond apart, in green light:

| Opening | Gap at the far edge | In wavelengths | Angle that gives a gap of one wavelength |
|---|---|---|---|
| Your pupil in the dark, 7 mm | 0.034 µm | 0.06 | 16″ |
| Galileo's lens, 38 mm | 0.18 µm | 0.33 | 3.0″ |
| 10 cm | 0.48 µm | 0.88 | 1.1″ |
| Hubble, 2.4 m | 11.6 µm | 21 | 0.047″ |
| 8 m | 39 µm | 71 | 0.014″ |

For your pupil the two directions are almost the same wave. For Hubble they are 21 wavelengths apart, which leaves no doubt. The last column turns this round and asks which angle gives a gap of one wavelength: $D\,\theta = \lambda$, so

$$\theta \approx \frac{\lambda}{D}.$$

Twice the diameter, half the angle. This is why the finest detail goes as $1/D$. It is an argument about size and not yet a full proof: {@ch:diffraction} works out what the image of a star looks like, and finds the same rule. The table gives the best that each opening could do. Your eye does worse, about 60″, because its lens and the light-sensitive cells behind it are not perfect. And the last row holds only above the air, or if something is done about the blur of the air.

## Two gains, and neither replaces the other

Both gains come from the diameter, but they are different, and it is easy to mix them up. {@fig:twogains} separates them.

{{fig twogains wide | What aperture buys, shown on a real image of the galaxy M51. The blur and the grain are simulated. Left to middle: collecting more photons removes the grain but adds no detail. Middle to right: better resolution adds detail that no number of photons could.}}

Look first at the grain on the left. Where does it come from? Photons arrive at random, like raindrops on paving stones. In a short shower one stone gets three drops and the next gets six, although it rained equally on both. After a long shower all stones are about equally wet. For a count of $N$, the usual scatter is about $\sqrt N$. A star that should give 4 photons may well give 2 or 6, so its brightness is a guess. With 100 photons the scatter is 10, or 10%. With 10,000 it is 100, or 1%. **More photons mean a surer measurement.** {@ch:noise} builds on this rule.

The middle picture has plenty of photons, and the grain is gone. The spiral arms are still smooth smears, because light from neighbouring directions was mixed before anyone counted it. A longer exposure would give you a more exact picture of the same smear. Only finer resolution, on the right, separates the arms into knots and lanes of dust.

::: key
A telescope does two things that matter. It **collects** light, in proportion to $D^2$. It **resolves** directions, down to an angle proportional to $1/D$. A longer exposure can make up for missing light. It cannot make up for missing resolution.
:::

::: cards
Q: What two things does a larger aperture improve, and how does each scale with diameter D?
A: Light collected, as D². Resolution, with the smallest resolvable angle scaling as 1/D.
Q: Light from two stars crosses an opening. What tells the two directions apart, and why does a wide opening help?
A: Crests from one star are tilted against those from the other, which leaves a gap of Dθ at the far edge. The wider the opening, the larger the gap for the same angle.
Q: You expose for ten times as long. What improves, and what does not?
A: The grain gets weaker, because more photons are counted. The finest detail stays the same.
Q: How many arcseconds are in one radian?
A: 206,265.
:::

## How bright is bright?

We have called stars "a million times fainter" and "just visible". To work out what a given telescope can see, we need a scale for brightness. Astronomers have one, and it is strange, because it is more than two thousand years old. Greek astronomers sorted the stars by eye. The brightest were "of the first magnitude", which meant the biggest, and the faintest that they could see were of the sixth. So **smaller numbers are brighter**, as with a first and a second prize.

Measurements later showed that a star of the first magnitude sends us about 100 times as much light as one of the sixth. In 1856 Norman Pogson proposed to make that exact. Five steps on the scale are a factor of 100, always. Each single step is then the same *factor*, the number that gives 100 when you multiply it by itself five times: about 2.512.

You can do a lot with this in your head:

- 5 magnitudes: a factor of 100
- 10 magnitudes: $100\times100 = 10{,}000$
- 15 magnitudes: $100\times100\times100$, a million

Vega has a magnitude of about 0. So the star a million times fainter than Vega is of magnitude 15. In general, for two stars with magnitudes $m_1$ and $m_2$:

$$\begin{gathered}\frac{F_1}{F_2} = 10^{-0.4\,(m_1 - m_2)} \\[4pt] m_1 - m_2 = -2.5 \log_{10}\frac{F_1}{F_2}\end{gathered}$$ {#eq:mag}

The two lines say the same thing, solved for the light and for the magnitudes.

$F$ is the **flux**: the energy that arrives per second on each square metre. The 0.4 is there because 5 magnitudes must give a factor of 100, and $10^{0.4\times5} = 10^2$. The minus sign makes the brighter star the one with the smaller number. A useful accident: for small differences, 0.01 magnitude is about 1% in brightness.

{{fig mags wide | The magnitude scale, with the photons that each brightness brings. The range from the Sun to the faintest galaxies Hubble has recorded is 58 magnitudes, a factor of 10²³ in light.}}

Why keep such an old scale? {@fig:mags} shows one good reason. The things in the sky differ in brightness by a factor of 10²³, and a scale that counts *factors* fits them all between −27 and 31.

Now use it on a telescope. A 20 cm mirror catches $(200/7)^2 \approx 820$ times as much light as your pupil. By {@eq:mag} that is $2.5\log_{10}820 = 7.3$ magnitudes. If your eye alone reaches magnitude 6, then your eye at this telescope reaches about 13. A camera that adds up light for an hour goes much further.

## Counting photons

A magnitude compares one star with another. It does not yet say how much light there is. For that we need one star whose photons have been counted. For a star of magnitude 0, about **8.8 thousand million photons per second** land on each square metre, counting only light that passes a standard green filter called V, for "visual".

Every other star follows by {@eq:mag}. With $m$ for the magnitude, the number per second on each square metre is

$$n \approx 8.8\times10^{9}\times10^{-0.4m}.$$ {#eq:photons}

Multiply by the area of your opening, and you have what it catches. Check it on Vega and your eye. The magnitude is 0, so $n = 8.8\times10^9$. A pupil 7 mm wide has an area of $3.85\times10^{-5}$ m². The product is 340,000 a second, the number from the start of the chapter.

::: math Where the 8.8 thousand million comes from
Astronomers have measured how much energy a star of magnitude zero delivers. In green light it is $F_0 = 3.64\times10^{-23}$ watts per square metre, for each hertz of frequency.^[In radio astronomers' units, 3,640 janskys. One jansky is $10^{-26}$ W/m²/Hz. This number defines the zero of the V magnitude scale.] "For each hertz" is needed because starlight is a mixture of frequencies, and a wider filter lets more of the mixture through.

A filter that is $\Delta\nu$ hertz wide passes the energy $F_0\,\Delta\nu$. One photon carries the energy $E = h\nu$, where $h$ is Planck's constant and $\nu$ (the Greek letter nu) the frequency. Divide the energy that arrives by the energy of one photon, and you have the number of photons:

$$n_0 = \frac{F_0\,\Delta\nu}{h\nu} = \frac{F_0}{h}\,\frac{\Delta\lambda}{\lambda}.$$

In the last step the frequency cancelled. Only the *fractional* width of the filter matters, and that is the same in frequency as in wavelength. For V it is 0.16: the filter is 88 nm wide, around 550 nm. So

$$n_0 = \frac{3.64\times10^{-23}}{6.626\times10^{-34}}\times0.16 = 8.8\times10^{9}.$$
:::

The program does this for four objects and three openings: your eye, a mirror as large as Hubble's, and one of 39 m, the size of the Extremely Large Telescope that is being built in Chile. A quasar, in the third line, is the brilliant centre of a distant galaxy.

{{code photons.py | Photons per second from a star}}

Go along the last line of the output, a galaxy of magnitude 29. The 39 m telescope receives 26 of its photons a second. Hubble's mirror receives one every ten seconds. Your eye gets $8.5\times10^{-7}$ a second, which is one photon every two weeks. The ratio between the first number and the last, 31 million, is a large part of the reason for building the 39 m telescope.

Notice also that faint light does not consist of weaker photons. A green photon from that galaxy carries as much energy as a green photon from Vega. There are fewer of them, and so each one counts.

::: cards
Q: Star A is magnitude 10 and star B is magnitude 15. Which is brighter and by what factor?
A: A, by a factor of 100. Smaller magnitudes are brighter, and 5 magnitudes is a factor of 100.
Q: Roughly how many visible-band photons per second per square metre arrive from a magnitude-0 star?
A: About 9 × 10⁹.
Q: What is different about the green light of a faint star: weaker photons, or fewer?
A: Fewer. Every photon of the same colour carries the same energy.
:::

## Then why not just magnify?

We have hardly mentioned magnification, and it has a real use. A 10 cm telescope can separate details one arcsecond apart. Your eye needs 60 arcseconds. So somebody has to enlarge the picture, by 60 times or so, until the finest detail that the telescope delivers is wide enough for your eye. That is the job of the **eyepiece**, the small lens that you look into.

What if you go further? You know the answer from your phone. Zoom into a photo, and at first you discover things. Zoom on, and the same blurry patches fill more of the screen. The picture never held more detail than the camera caught.

A telescope pays an extra price for this. Enlarging spreads the same light over a larger area. Ten times the magnification spreads it over a hundred times the area, and the picture gets dimmer.

Now we can judge the toy telescope with a 60 mm lens and "600×" on its box. Its opening lets through detail down to $\lambda/D$, about 1.9″. Enlarged 600 times, the smallest detail becomes a smudge 19 arcminutes wide, almost two thirds of the width of the full Moon. And each patch of Jupiter appears with 1/4,900 of the light that it has for the bare eye. About 30× would have been enough to show nearly everything that this lens can give, and 100× shows it in comfort.

{{widget magnify | A model of Jupiter as you would see it in an eyepiece. You start with the toy at 600×. On the right is the same planet at the same size, as if no light and no detail were lost. Lower the magnification until the left picture is crisp. Then widen the opening, and see how much more magnification is now worth having. The screen shows differences in brightness weaker than they are; the reading is exact. | magnify-p | A model of Jupiter as you would see it in an eyepiece. Bare eye: a dot. At 600× the toy shows a planet that is large, dim and blurred. At 100× the same toy shows less size and as much detail. Only the wider opening shows more. Differences in brightness are drawn weaker than they are.}}

So the first question about any telescope is its diameter. Magnification comes with the eyepiece, which you can change in a few seconds. {@ch:rays} shows how, and gives the useful range.

::: cards
Q: Why does extra magnification not reveal extra detail?
A: It spreads the same light and the same blur over a larger area. Detail is fixed by the resolution, which is set by aperture (and the air).
Q: What is magnification good for?
A: It enlarges the finest detail that the telescope delivers until it is wide enough for your eye, about one arcminute.
:::

## An opening is not yet a telescope

One thing is still missing. If all that matters is the width of the opening, why not cut an 8 m hole in a roof? It lets in as much starlight as an 8 m telescope. Lay a white card under it, and you see no stars on the card.

The light is there, but it is mixed. Every spot on the card receives light from every star above the hole. For a picture, all the light from one direction must go to one spot, wherever in the opening it came in, and the light from the next direction must go to the spot beside it.

{{fig sort wide | Light from two stars, blue and red. On a bare card every spot receives light from both, so there is no picture. A telescope sends all the blue light to one spot and all the red light to another.}}

The wide opening catches the light and holds the information about direction. Something behind it has to do the sorting, and do it well: light that came in at opposite edges, metres apart, must meet at the same point. What shape must a piece of glass or a mirror have to do that? {@ch:rays} finds the answer from a single principle.

::: problems
P: The full Moon has magnitude −12.7 and the Sun −26.7. How many full Moons would light a scene like the Sun does?
S: The difference is 14.0 magnitudes, so the ratio is $10^{0.4\times14.0} = 10^{5.6} \approx 400{,}000$.
P: From which distance would the Sun be a star of magnitude 6, just visible to the bare eye? It has magnitude −26.7 at its real distance of $1.50\times10^{11}$ m. One light year is $9.46\times10^{15}$ m.
S: The Sun must become $6 + 26.7 = 32.7$ magnitudes fainter, a factor of $10^{0.4\times32.7} = 1.2\times10^{13}$ in light. Light falls with the square of the distance, so the distance must grow by the square root, $3.5\times10^{6}$. That gives $3.5\times10^{6}\times1.50\times10^{11} = 5.2\times10^{17}$ m, or 55 light years.
P: A friend has a 5 cm telescope and says: "With enough patience I can photograph anything that a 1 m telescope can." How many times longer must the friend expose to collect the same light? What will still be missing?
S: The 1 m mirror has $20^2 = 400$ times the area, so the friend needs 400 times as long. A one-minute exposure becomes 6.7 hours. The picture then has as little grain, but the finest detail that a 5 cm opening lets through is still 20 times coarser. No exposure time changes that. (On the ground, the air takes away much of the larger telescope's lead in detail.)
P: Betelgeuse is about 760 times the Sun's diameter ($1.39\times10^{9}$ m) and 550 light years away (one light year is $9.46\times10^{15}$ m). What angle does it span?
S: $w = 760\times1.39\times10^{9} = 1.06\times10^{12}$ m and $d = 550\times9.46\times10^{15} = 5.2\times10^{18}$ m. Then $\theta = 206{,}265\,w/d = 0.042''$, or 42 mas. It is among the largest star discs in the sky, and still as small as a coin 100 km away.
P: How wide must an opening be to have $\lambda/D$ equal to that angle, 0.042″, in green light of 550 nm?
S: In radians, 0.042″ is $0.042/206{,}265 = 2.0\times10^{-7}$. Then $D = \lambda/\theta = 550\times10^{-9}/2.0\times10^{-7} = 2.7$ m. Hubble, with 2.4 m, comes close. That is why Betelgeuse sits next to Hubble in {@fig:angles}.
P: How long must a 2.4 m telescope with 35% overall efficiency stare to collect 100 photons from a magnitude-29 galaxy in the V band?
S: The listing gives 0.1 photons per second at perfect efficiency (0.100 to three figures), so 0.035 per second in practice. That is $100/0.035 \approx 2{,}900$ s, about 48 minutes, just to *receive* them. {@ch:noise} shows that the sky's own glow makes the real time far longer.
:::

