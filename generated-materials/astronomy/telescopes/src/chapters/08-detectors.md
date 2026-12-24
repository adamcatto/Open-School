---
id: detectors
n: 8
part: Measuring
title: Catching every photon
lede: A chip of silicon turns nine photons in ten into electrons. To turn its numbers back into photons, you have to know the chip better than its maker does, and the photons themselves help you to do it.
---

The last six chapters brought the light of a star together in one sharp spot. So far we have only assumed that something sits in that spot and sees it. What should that be? A faint galaxy may send a few photons a second. Whatever waits for them must miss as few as possible, keep them for hours, and tell you afterwards how many there were.

This chapter follows a photon until it is a number in a file. The first half is about catching it. **A photon frees an electron, and electrons can be collected, moved and counted.** The second half is about honesty. The number in the file is not the number of photons. It contains the chip's own warmth, its dust and its errors, and you will learn to find each of these and take it out.

## Three ways to catch a photon

For more than 250 years after Galileo, the detector on every telescope was a human eye. Careful tests in the dark show that only about 3 to 6 of 100 photons that reach the eye count towards seeing. The eye also starts afresh about every tenth of a second ({@ch:why}), and all it leaves behind is a memory or a drawing.

In the 19th century the photographic plate took over, a sheet of glass with a layer of silver salts. A plate can stare for hours, and anyone can look at it again a hundred years later. But it wastes light even more than the eye does. Rarely does it use more than 1 photon in 100.

Today the light falls on a chip of silicon. The share of photons that a detector records is called its **quantum efficiency**. For good chips it is about 90% in visible light.

| Detector | Records, of 100 photons | Adds up light for |
|---|---|---|
| Eye | 3 to 6 | a tenth of a second |
| Photographic plate | about 1 | hours |
| Silicon chip | about 90 | hours |

Compare the last two lines. A chip records in one minute what a plate records in an hour and a half. To make up for a loss of 90 times with a wider mirror, you would need one that is $\sqrt{90}$, or about 9 times, as wide. Putting a chip in place of the plate did that for every telescope that already stood.

And nothing much is left to gain here. A detector cannot record more than 100 of 100 photons. From now on, more light has to come from more mirror or more time.

## A photon frees an electron

Why does light leave a trace in silicon at all? In a crystal of silicon, the outer electrons hold neighbouring atoms together. They are bound, and cannot travel. To tear one loose, so that it can wander through the crystal, costs a fixed amount of energy, called the **band gap**. For silicon it is 1.12 electronvolts.^[One electronvolt, eV, is the energy that an electron gains from a voltage of one volt. It is a handy unit for single electrons.]

Can a photon pay that? Its energy depends only on its colour:

$$E = \frac{hc}{\lambda} = \frac{1.24\ \text{eV}}{\lambda/1\,\text{µm}}.$$ {#eq:energy}

Here $h$ is Planck's constant and $c$ the speed of light. In words: divide 1.24 by the wavelength in micrometres. The shorter the wave, the more energy each photon has. A green photon of 0.55 µm carries $1.24/0.55 = 2.25$ eV, twice what is needed. What do you expect of an infrared photon of 1.2 µm?

{{fig freeing wide | Three photons meet silicon. Height is the energy of an electron. A green photon lifts one across the gap with energy to spare. One of 1.0 µm is just strong enough. One of 1.2 µm is too weak, and silicon is transparent to it.}}

It carries only 1.03 eV, so it frees nothing. It passes through as if the silicon were glass. The limit is where the photon's energy equals the gap: $1.24/1.12 = 1.1$ µm. Beyond it, silicon is blind.

Could a brighter light help? Two weak photons together have more than enough energy. But each photon is absorbed whole and by itself, or not at all, and two almost never act on one electron at the same time. **What counts is the energy of each photon, not their number.** An infrared source of 1.2 µm may be as bright as you like, and the chip stays dark.

Look again at the green photon in {@fig:freeing}. It has twice the energy that is needed, and still frees only one electron. The rest becomes heat. So one electron stands for one photon, whatever its colour. That makes counting easy, and it has a price: **a chip is colour-blind**. Colour pictures are made by taking several exposures, each through a different filter.^[X-ray photons are different. They carry so much energy that each one frees one electron for every 3.65 eV. A photon of 3,650 eV frees about 1,000. So an X-ray camera counts the electrons to learn the *energy* of each photon, and every X-ray image is also a crude spectrum.]

### Seeing further into the infrared

If silicon is blind beyond 1.1 µm, take a crystal in which electrons are held more loosely. The bars in {@fig:bandgap} show some of them.

{{fig bandgap wide | The longest wavelength that each detector material can see. JWST's detectors are in green. The smaller the gap, the longer the waves that still free an electron.}}

The last one, silicon with a little arsenic mixed in, is used in JWST's instrument MIRI. A gap of only 0.044 eV lets it see out to 28 µm. Why not use it for everything?

Because light is not the only thing that can pay for an electron. Heat can too. The atoms of a warm crystal jostle each other. At room temperature an atom's share of this energy is about 0.025 eV, much less than silicon's gap. But the shares are unequal and change all the time, and there are very many atoms. Now and then enough energy comes together in one place to set an electron free. Such an electron looks exactly like one that a photon has freed. The flow of them is called **dark current**, because it goes on when no light falls.

How bad is it? For one chip used in astronomy, the maker gives 3 electrons per pixel per hour at −100 °C. By the maker's formula for how this changes with temperature, the same pixel at room temperature would collect 15,000 electrons every *second*. A pixel of that chip holds 350,000, so heat alone would fill it in 23 seconds. That is why cameras on telescopes sit in vacuum flasks and are cooled.

What matters is heat compared with the gap. In silicon with arsenic the gap is 25 times smaller than in pure silicon. If pure silicon is quiet at −100 °C, which is 173 degrees above absolute zero, the smaller gap needs a temperature about 25 times lower: 7 degrees above absolute zero. This rough argument comes out close. MIRI's detectors work at 6.4.

::: cards
Q: Why can silicon not detect light beyond 1.1 µm?
A: Such photons carry less than silicon's band gap of 1.12 eV, so they cannot free an electron and pass through.
Q: Why does a very bright infrared lamp of 1.2 µm still leave a silicon chip dark?
A: Each photon has to pay for an electron alone. More photons do not help if each one is too weak.
Q: Why must infrared detectors be cold?
A: Their band gap is small, so heat frees electrons more easily. The camera's own warmth would also shine on them.
Q: What is quantum efficiency?
A: The share of the arriving photons that a detector records. About 90% for a good silicon chip in visible light.
:::

## Buckets in a row

Now there are free electrons in the crystal. For a picture you have to know *where* each of them was freed. So the chip is divided into **pixels**. Small voltages on its surface make a grid of wells in which electrons collect, like rain in a field of buckets. A pixel is typically 15 µm wide, a fifth of a hair, and a large chip has tens of millions.

At the end of the exposure somebody has to measure what is in each bucket. In a **charge-coupled device**, or CCD, all buckets are carried to one place.

{{fig ccd wide | A CCD in three acts. The charge moves. The amplifier does not.}}

Follow the four full wells in {@fig:ccd}. During the exposure they collect 3, 8, 5 and 1 electrons. Then the voltages change so that each well empties into its neighbour on the right, all at the same time. The packet of 1 electron falls into the last well, where an amplifier measures it. Another step, and the 5 arrive. The order in which the packets come tells the computer where on the chip each one was. In a real CCD, all rows move down by one step, and the lowest row is then read out sideways, pixel by pixel.

You may doubt that this can work. If a little water is spilled at each step, what is left after thousands of steps? Suppose 99% survive each time, which sounds good. Try a chip with 4,000 rows:

| Share kept at each step | Left after 4,000 steps |
|---|---|
| 99% | nothing: 1 part in $3\times10^{17}$ |
| 99.99% | 67% |
| 99.9995% | 98% |

So the transfer must be almost perfect, and it is. The last line is typical of real chips. The lost electrons do not vanish. They fall behind and form a faint tail on one side of each star.

The CCD was invented at Bell Laboratories in 1969, by two physicists who were looking for a cheap memory for computers. Telescopes began to use it within a few years.

There are other ways to read a chip. In a **CMOS** chip, the kind in your phone, each pixel has an amplifier of its own, and nothing has to be moved. It is much faster, and more and more telescopes use it. Infrared chips also have an amplifier under each pixel, and they can be read *without being emptied*. That gives you a film of the charge as it builds up. Suppose that a pixel reads 100, 200, 300, 1,500 and 1,600 electrons, at equal intervals. What happened? Light adds 100 each time. Between the third and the fourth reading, a fast particle hit the pixel. You can leave that one step out and keep the rest.

::: cards
Q: Why must a CCD keep almost every electron in each transfer?
A: A charge is moved thousands of times and the losses multiply. With 99% per step nothing would be left after 4,000 steps.
Q: What does it help that infrared chips can be read without being emptied?
A: You see the charge build up. A sudden jump betrays a particle hit, and several readings average out some of the read noise.
:::

## What the number says, and how sure it is

The amplifier turns each packet into a voltage, and a converter turns the voltage into a whole number. These numbers are called **counts**. One count is not one electron. How many electrons make one count is a choice of the designer, called the **gain** $g$. With a gain of 1.6, a packet of 1,600 electrons gives 1,000 counts.

How far can you trust such a number? There are four reasons why it may be off.

- **Photon noise.** Photons arrive at random, like drops on paving stones ({@ch:why}). A pixel that should collect $S$ electrons gets that number give or take $\sqrt S$. No detector can avoid this, because it is in the light.
- **Read noise.** The amplifier is not perfectly steady. Each reading is off by 2 to 5 electrons, whether the well is full or empty.
- **Dark current.** The *average* number of electrons freed by heat can be measured and subtracted. But they too come at random, so $N$ of them leave a scatter of $\sqrt N$. Cooling makes this negligible in silicon.
- **Pixel differences.** No two pixels are exactly equal. One records 1% more light than average, another 1% less. This error grows in step with the signal.

They are independent, so they add as squares, like the flaws of a mirror in {@ch:flaws}. Here is a pixel with 4 electrons of read noise, in a chip whose pixels differ by 1.2%:

| Signal (electrons) | Read noise | Photon noise | Pixel differences | Together | Share of the signal |
|---|---|---|---|---|---|
| 10 | **4** | 3.2 | 0.1 | 5.1 | 51% |
| 100 | 4 | **10** | 1.2 | 10.8 | 11% |
| 10,000 | 4 | 100 | **120** | 156 | 1.6% |
| 100,000 | 4 | 316 | **1,200** | 1,241 | 1.2% |

Go down the table. In each line one error, in bold, is the largest, and since squares add, it nearly decides the total alone. In the dark it is the amplifier. In the middle it is the light. At the top it is the unevenness of the chip, and there **more light makes the measurement hardly any better**.

{{fig ptc wide | The noise of a pixel against its signal. Both scales go up in factors of ten. The black curve follows whichever of the three errors is the largest.}}

{@fig:ptc} shows all signals at once. Read noise rules below 16 electrons, where $\sqrt S = 4$. Pixel differences rule above 7,000. In between, the only error is the randomness of light itself. This is where you want to work, because no better detector could do more. You can push both limits outwards. Expose for longer, and the signal climbs out of the read noise. Measure the pixel differences and correct them, and the red line drops. The last part of this chapter does that.

::: cards
Q: Name the four noise sources in a detector pixel, and how each scales with signal S.
A: Read noise (constant), dark current (the root of the dark electrons, independent of S), photon noise (√S), pixel differences (∝ S).
Q: Read noise is 4 electrons. Above what signal does photon noise become larger?
A: Above 16 electrons, because √16 = 4.
:::

## Weighing electrons with their own randomness

All the numbers in that table are in electrons. But the chip gives you counts. To translate, you need the gain, and you cannot open the chip and look. How do you count electrons that you cannot see?

Here are two chips. Both look at the same kind of steady light, again and again, and we plot what one pixel says. In both, the average is 1,000 counts. Which of them has caught more electrons?

{{fig gainnoise wide | One pixel in each of two chips, 60 exposures of a steady light. The average is about 1,000 counts in both. The bands show the scatter that photon noise predicts for 1,000 electrons (A) and 10,000 electrons (B). Simulated, without read noise.}}

Chip B is steadier, and that gives it away. Photons come at random, and a count of $N$ scatters by $\sqrt N$, which is the share $1/\sqrt N$ of the whole. Large numbers scatter by a smaller share. Chip A should scatter by 32 counts, or 3.2% of the average. Which $N$ gives 3.2%? $N = (1000/32)^2 = 1{,}000$. So in chip A one count is one electron. Chip B should scatter by 10 counts, or 1%, so $N = (1000/10)^2 = 10{,}000$. Its counts are worth 10 electrons each. **The size of the scatter tells you the number of electrons, although nobody has seen one.**

A real chip also has read noise. It adds to the scatter, but by the same amount at every light level. So use several levels. Here is what the simulated chip in the next program gives. The **variance** is the square of the scatter:

| Average (counts) | Variance (counts²) |
|---|---|
| 120 | 80 |
| 599 | 378 |
| 2,394 | 1,502 |
| 5,985 | 3,719 |

From the first line to the last, the average grows by 5,865 and the variance by 3,639. The ratio is $5{,}865/3{,}639 = 1.61$ electrons per count. The gain that went into the simulation was 1.60. What is left at zero light is the read noise. This plot is the **photon transfer curve**, and it is among the first things measured on any new detector.

::: math Why the slope is one over the gain
Let the light free $N$ electrons on average. The average count is $\bar S = N/g$. For photons the variance of $N$ is $N$ itself. Counts are electrons divided by $g$, so a variance in counts is divided by $g^2$:

$$V = \frac{N}{g^2} + \frac{\sigma_{\text{read}}^2}{g^2} = \frac{\bar S}{g} + \frac{\sigma^2_{\text{read}}}{g^2}.$$

Plotted against $\bar S$, this is a straight line with slope $1/g$. Where it meets the axis at $\bar S=0$, you read off the read noise.

There is a trap. If you take the scatter from pixel to pixel in *one* frame, pixel differences add to it. So take two frames at each level and subtract one from the other. What is the same in both drops out. The variance of the difference is $2V$, since two independent errors add. The table above was made in this way.
:::

::: cards
Q: How do you measure the gain of a detector without seeing any electrons?
A: Plot variance against mean for steady light at several levels. Photon statistics make the slope 1/gain.
Q: Two chips both show an average of 1,000 counts. One scatters by 32 counts, the other by 10. Which has collected more electrons?
A: The one that scatters by 10. It has (1000/10)² = 10,000 electrons, the other about 1,000.
:::

## How large a pixel?

You choose the camera for a telescope. Should a pixel cover a large piece of sky or a small one? Small pixels sound better. But each pixel is read separately, and each reading adds noise. So make them as large as you can without losing detail. How large is that?

{@ch:diffraction} said that a picture is a sum of ripples, and that a telescope passes none with stripes closer than $\lambda/D$. So the question becomes: how many pixels does it take to record a ripple?

{{fig sampling wide | Left: a ripple (grey) and what a row of pixels records of it (blue). With 4 pixels per stripe the shape is plain. With 2 you can still see each stripe. With 1¼ the pixels show a coarse ripple (red) that does not exist. Right: one star recorded with small, right-sized and large pixels.}}

By a stripe we mean one full cycle, a bright band and the dark one beside it. With four pixels per stripe, {@fig:sampling} leaves no doubt. With two, the pixels go up and down, up and down, one for each band. With fewer, something worse than blur happens. The pixels show a slow ripple, five pixels long. It is false. You may know the effect from films, in which the wheels of a coach turn slowly backwards.

So you need **at least two pixels per stripe of the finest ripple**. This is the **Nyquist** rule. The finest stripes are $\lambda/D$ apart, so a pixel should cover no more than $\lambda/2D$. A star is about one $\lambda/D$ wide, so this means two pixels across a star. Exactly two is the bare minimum. If the edges of the pixels happen to fall on the middle of each band, every pixel gets half bright and half dark, and the stripes are gone. In practice one takes two to three.

For Hubble in green light, $\lambda/2D$ is 0.024″. For an 8 m telescope it would be 0.007″. But if the air blurs every star to 0.7″, there are no such fine details to record, and pixels of 0.25″ are enough. What would happen if you used the small ones all the same? The measuring circle around a star would cover 14,000 pixels in place of 11. The read noises add as squares, so their sum grows with the square root of the number of pixels: from 13 electrons to 470. A faint star would drown in it. **Pixels should fit the blur, and not the mirror.**

::: cards
Q: How many pixels should cover the width of a star?
A: At least two (Nyquist), typically two to three.
Q: What happens to a ripple that has fewer than two pixels per stripe?
A: It appears as a coarser ripple that does not exist.
Q: What is wrong with pixels that are much smaller than needed?
A: The light of a star is spread over more pixels, and each one adds its read noise.
:::

## From raw frame to honest picture

You have taken your first picture, and it looks bad. It is brighter in the middle, though the sky is not. There is a dark spot where a speck of dust lies on the window. More than a hundred pixels shine like stars in every picture. And where no light fell at all, the file still says about 1,000.

Each of these has a cause, and the causes act one after the other. Follow the light. First, dust and unequal pixels take away a *share* of it. Then heat *adds* electrons. Last, the electronics add a constant.^[The constant is there on purpose. Read noise can be negative, and many converters cannot output a number below zero. A constant of 1,000 keeps the errors visible.] So the raw number is

$$\text{raw} = \text{bias} + \text{dark}\times t + \text{flat}\times\text{sky}\times t .$$ {#eq:raw}

Here $t$ is the exposure time. The **bias** is the constant. The **dark** is what heat adds each second. The **flat** is the sensitivity of a pixel compared with the average, for example 0.87 behind the dust. You want the sky. To get it, undo the steps in the opposite order, as you take off your shoes before your socks: subtract the bias, subtract the dark, divide by the flat.

Here are three groups of pixels from the simulated chip below. All of them look at the same empty sky. The numbers are averages over each group, in counts:

| Pixels | raw | − bias | − dark | ÷ flat | sky |
|---|---|---|---|---|---|
| Ordinary, near the middle | 1,187 | 1,000 | 1 | 1.04 | **179** |
| Behind the dust | 1,158 | 1,000 | 1 | 0.87 | **181** |
| "Hot", leaking electrons | 1,477 | 1,000 | 300 | 1.00 | **177** |

Take the second line: $1{,}158 - 1{,}000 - 1 = 157$, and $157/0.87 = 180$, or 181 without rounding. Three very different raw numbers give the same sky, within their errors.

Why divide by the flat, and not add back what is missing? The dust does not take a fixed number of photons. It takes 13% of whatever comes, from a faint sky as from a bright star.

### Where the corrections come from

You measure them, with the same camera, by making exposures in which all but one of the causes is absent or known:

::: algo Calibrating an image
1. **Bias**: many exposures of zero seconds. No light, no time for heat. Take the median of each pixel.
2. **Dark**: many exposures as long as the real one, with the shutter closed. Subtract the bias, take the median.
3. **Flat**: many exposures of an evenly lit screen or the twilight sky. Subtract bias and dark, take the median, divide by the average of all pixels.
4. **Science**: $(\text{raw} - \text{bias} - \text{dark}) / \text{flat}$.
:::

Why many? Every calibration frame has read noise of its own, and you are about to put it into your picture. With a single dark you would add the noise of a second reading, as large as that of the picture itself. In the average of 15, the noise is almost four times weaker.

And why the median, the middle value, in place of the average? Because of uninvited guests. Fast particles from space, most of them **muons**, rain down on every camera. Together with natural radioactivity they make more than one hit per square centimetre each minute. A chip of 3 cm by 6 cm collects over a thousand of them in an hour. Each leaves a thousand electrons or so in a few pixels. Suppose five darks give 500, 512, 490, 4,200 and 505 in one pixel. The average is 1,241, which is nonsense. The median is 505. **One wild value moves an average as far as it likes, and a median hardly at all.** The same trick cleans the real pictures, if you take several and not one long one.

{{widget calibrate | A simulated camera. The left picture shows what you have after the chosen step, the right one shows what that step has removed. The darks have been hit by particles. | calibrate-p | The simulated picture of the listing after each step: without the bias, without the dark, and divided by the flat. The hot pixels go first, then the dust and the dark corners. On the far right, the same with only one calibration frame of each kind. The number is the scatter of the blank sky.}}

In the live version of {@fig:calibrate}, start with the raw frame. The printed one shows the steps for a brighter sky.

1. **Go through the steps** and watch the scatter of the blank sky fall. Which step removes the bright pixels, and which one the dust?
2. **Stay at "÷ flat" and use only one calibration frame.** The scatter leaps up, and a few black holes and streaks appear: the particle hits of the one dark, subtracted from a sky that did not have them.
3. **Go back to 15 frames and combine them by average.** Each of the 15 darks brings its own hits, so there are more streaks now, only weaker. Then switch to the median, and they are gone.
4. **Set the sky to zero.** What is left is the read noise. Now raise the sky to 1,000. The scatter grows, and yet the picture gets better, because more light has been counted.

### The whole job in a program

The next listing builds such a camera, measures its gain and calibrates a picture. The function `expose` is {@eq:raw} with noise added. The one line that starts with `sci` is the whole recipe.

{{code calibrate.py | Simulate a detector, measure its gain, calibrate a frame}}

The first two lines of the output compare the truth with what the camera could find out about itself. The gain comes from the slope of variance against mean, and the read noise from the difference of two bias frames. Both are right to better than 1%.

The last line is the test of the whole job. In a blank sky, all pixels should be equal. In the raw frame they scatter by 30.0 electrons, and after calibration by 17.6. How low could it go? The sky gives 300 photons per pixel, and the root of that, with the read noise, is 17.8. The calibrated frame seems to beat the limit. It does not. The average pixel of this chip, with its dim corners, records only 96% of the 300, or 287. That makes a limit of 17.4, and the frame is just above it. What is left is almost only the randomness of light.

{{fig calib wide | The frames made by the listing. The dust speck, the dark corners and the offsets of the hot pixels in the raw frame are gone in the result.}}

### What calibration cannot do

It takes away what is the same in every picture. It cannot take away what is random. A hot pixel is a good example. Its 480 electrons of heat can be subtracted, but their scatter stays. In our result, hot pixels scatter by 29 electrons and ordinary ones by 17. That is why astronomers keep a list of the worst pixels and ignore them. A pixel that was full is lost as well, since any further light left no mark. And a flat taken on a screen in the dome is only as good as the screen is even.

::: cards
Q: Write the calibration recipe in one line.
A: (raw − bias − dark) / flat.
Q: Why is the bias subtracted, but the flat divided?
A: The electronics add a constant, whatever the light. Dust and unequal pixels take a fixed share of the light.
Q: Why combine calibration frames by median?
A: A particle hit in one frame shifts an average a lot, and a median hardly at all.
Q: Why does a hot pixel stay worse than others after the dark is subtracted?
A: The average number of heat electrons is removed, but not their random scatter.
:::

## Beyond counting charge

For most work a cooled silicon chip is close to perfect. Three needs are left, and each has its own kind of detector.

**When there is hardly any light.** Take a picture every hundredth of a second, or spread a faint star into a spectrum, and most pixels hold one electron or none. A read noise of 3 electrons buries that. An **electron-multiplying** CCD makes the signal larger *before* the noisy amplifier: on the way there, each electron knocks loose others, until there are a thousand or more. Then a read noise of even 40 electrons does not matter. But the multiplication is itself random. It doubles the variance, which is as bad as losing half of the photons. If at most one photon is expected per pixel, there is a way out: ask only "was there one or not?"

**When you want to know the colour of each photon.** Silicon wastes the extra energy of a green photon as heat. In a **superconductor**, electrons are bound in pairs, and to break a pair costs only about a thousandth of an electronvolt. So one photon breaks a great many pairs, and more of them the bluer it is. Such a detector tells you the arrival time and the rough colour of every single photon. It has no read noise and no dark current. But it must be kept at about a tenth of a degree above absolute zero.

**When photons are too weak.** At a wavelength of 0.2 mm a photon carries 0.006 eV. Beyond that, hardly any material has electrons bound loosely enough to be freed. Then there are two ways. A **bolometer** absorbs the light and measures how much warmer it gets. Or you give up counting photons, treat light as a wave, and amplify it, as a radio does ({@ch:spectrum}).

::: cards
Q: How does an electron-multiplying CCD beat read noise, and what does it cost?
A: It turns each electron into a thousand or more before the amplifier. The random multiplication doubles the variance, like losing half of the photons, unless you only ask "photon or no photon".
Q: Why can a superconducting detector tell the colour of a single photon?
A: Breaking an electron pair costs so little that one photon breaks very many. Their number shows its energy.
:::

## An honest number is not yet a discovery

Look at what you have now. Each pixel holds an honest number of electrons, and you know how far it may be wrong. In the simulated picture, a blank pixel holds 287 electrons of sky, give or take 17.

Now suppose that a faint star adds 20 electrons to one of these pixels. That is hardly more than the scatter. Among the 59,400 blank pixels of our picture, 7,600 are that bright by chance alone. Is the star there or not? More light would tell, but how much more: ten minutes, an hour, a year? {@ch:noise} finds one formula that answers this for every telescope.

::: problems
P: Can a silicon chip see the light of a laser with a wavelength of 1.55 µm, as used in optical fibres? Which materials in {@fig:bandgap} can?
S: Its photons carry $1.24/1.55 = 0.80$ eV, less than silicon's 1.12 eV, so silicon cannot. The gap must be below 0.80 eV. Germanium (0.67) and InGaAs (0.75) can, and so can all the materials below them.
P: A pixel holds up to 100,000 electrons and the converter outputs 16 bits (0–65,535). What gain just uses the full range? Is the rounding error important if read noise is 4 e⁻?
S: $g = 100{,}000/65{,}535 = 1.5$ e⁻ per count. Rounding to whole counts adds $g/\sqrt{12} = 0.44$ e⁻. (A number that may lie anywhere in an interval of width 1 scatters by $1/\sqrt{12}$.) In quadrature with 4 e⁻ that is negligible.
P: In steady light a pixel gives 5,000 counts on average, and pairs of frames show that it scatters by 50 counts. Read noise is negligible. What is the gain, and how many electrons were there?
S: $N = (5000/50)^2 = 10{,}000$ electrons, so $g = 10{,}000/5{,}000 = 2$ electrons per count. The formula in the box agrees: $\bar S/V = 5000/2500 = 2$.
P: A pixel reads 1,430 counts. Its bias is 1,000, its dark 30 and its flat 0.80. A second pixel reads 1,505, with bias 1,000, dark 5 and flat 1.00. Which one received more light? What would you have got for the first one by dividing the raw number by the flat first?
S: First: $(1430-1000-30)/0.80 = 500$. Second: $(1505-1000-5)/1.00 = 500$. They received the same. In the wrong order, $1430/0.80 - 1000 - 30 = 757$, because the bias was divided too, although the dust never touched it.
P: You need 1,000 electrons per pixel to beat read noise, and your sky gives 0.5 per second. You could take one 2,000 s exposure or 200 of 10 s. Compare the read noise if it is 4 e⁻ per reading.
S: One exposure: 4 e⁻, against a photon noise of $\sqrt{1000} = 32$. Two hundred exposures: $4\sqrt{200} = 57$ e⁻, worse than the photon noise. But one long exposure collects many particle hits and cannot be cleaned by a median. A handful of exposures, about 5 of 400 s (9 e⁻), is the usual compromise.
P: How good must the flat field be to measure a star to 0.1%? How many electrons per pixel must the flats contain, if the star covers 20 pixels?
S: Errors in 20 pixels average to $\epsilon/\sqrt{20}$, so each pixel may be wrong by 0.45%. That needs $1/0.0045^2 \approx 50{,}000$ electrons per pixel: one well-exposed flat in principle, ten or more in practice.
:::
