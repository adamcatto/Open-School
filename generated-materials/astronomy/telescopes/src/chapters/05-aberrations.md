---
id: flaws
n: 5
part: Waves
title: Flawed mirrors, and how to measure them
lede: Every optical error is a dent in the wavefront. Learn to describe dents, to say how much they cost, and to find them from pictures of a star.
---

A perfect mirror brings all the light of a star to the focus in step, and even then the star is a small disc and not a point ({@ch:diffraction}). No real mirror is perfect. So how good must it be before its faults no longer matter? And if a telescope makes blurred stars, how do you find out what is wrong with it?

The second question became urgent in 1990. The Hubble Space Telescope reached orbit in April, and its first pictures were blurred. Nobody could go up with a ruler. All that came down was pictures. This chapter follows the answer: **each fault leaves a dent in the wave, the depth of the dent sets the damage, and pictures of a star contain enough to work out the dent.** At the end a short program does that for a simulated telescope.

## Dents in the wave

A perfect telescope turns the flat crests of starlight into curved ones, parts of spheres that shrink to the focus. Now suppose that one part of the mirror stands a little too high. Light meets it early and turns back early. The crest that leaves the mirror is still a sphere, except that this part of it is ahead.

{{fig wavefront wide | Rays travel at right angles to the crests. A perfect sphere sends them all to one point. A dented one sends them past it. The dents are hugely exaggerated.}}

How far ahead? Light travels to the mirror *and back*. So a bump of height $h$ saves it the distance $h$ twice, and **a bump of height $h$ makes a dent of $2h$ in the wave**. The depth of the dent at each point $\mathbf x$ of the opening is called the **wavefront error**, $W(\mathbf x)$. A lens or a pocket of warm air can cause one too. Whatever the cause, only $W$ matters for the picture.

The rays in {@fig:wavefront} show that light goes astray. To find out how much, use the arrows of {@ch:diffraction}. Each part of the mirror sends one arrow to the centre of the star's image. If its light is early by a whole wavelength, the arrow makes a full turn. Early by $W$, it makes $W/\lambda$ of a turn.

Take the simplest flaw there is. One half of the mirror is too high by an eighth of a wavelength, 69 nm in green light. The dent is twice that, a quarter of a wavelength, so half of the arrows are turned by a quarter turn. The chain runs straight for half of its length and then turns a corner. From its start to its end is now $\sqrt{0.5^2 + 0.5^2} = 0.71$ of the full length. Brightness is the square, so the centre of the image has half its light left. **A step 1,000 times thinner than a hair has taken half of the peak.** What will happen if the step is twice as high?

{{widget dents | A mirror with one part raised (left), the arrows that its strips send to the centre of the image (middle), and the star it makes (right). The height is that of the glass, so the wave is ahead by twice as much. | dents-p | Four mirrors, seen from the side, with the arrows that ten strips of each send to the centre of the image, and the star each one makes. Red is the sum of the arrows. A step of a quarter of a wavelength across half of the mirror leaves the centre dark, and the star splits in two.}}

In the live version of {@fig:dents}, try these. The printed one shows the first and the last.

1. **Raise the step to 138 nm**, a quarter of a wavelength. Now one half of the arrows points against the other, and the centre is dark. The light is still there. It has moved to two spots beside the centre.
2. **Go on to 275 nm.** The star is perfect again, because the dent is now one whole wavelength, and crests meet crests. Then change the wavelength, and it is not.
3. **Raise the whole mirror**: set the raised part to 100%. No height does any harm now. If all the light is early by the same amount, all of it is still in step.
4. **Raise a fifth of it by 138 nm.** Four fifths of the arrows point one way and one fifth the other. The sum is $0.8-0.2=0.6$, and the brightness is $0.36$.

The third point is worth keeping. What counts is how the parts of the wave differ *from each other*. So from here on, $W$ is measured from its own average.

For the picture of the whole star, take the recipe of {@ch:diffraction} and turn each arrow by its angle $\phi = 2\pi W/\lambda$ before you add. In the formula, the aperture $A$ gets a factor $\e^{\i\phi}$, the arrow of length 1 at the angle $\phi$:

$$\text{PSF} = \left|\FT\!\left(A\,\e^{\i\phi}\right)\right|^2.$$ {#eq:psfphase}

Every picture of a flawed star in this chapter comes from this line.

::: cards
Q: A bump of height h on a mirror causes what wavefront error?
A: 2h, since light crosses it twice.
Q: Half of a mirror stands too high by λ/8. How bright is the centre of a star's image?
A: Half as bright as with a perfect mirror. The dent is λ/4, so half of the arrows turn by a right angle.
Q: Why does it do no harm if the whole wavefront is early by the same amount?
A: All parts of the light are still in step with each other. Only differences across the opening matter.
:::

## How much does a flaw cost?

A real mirror does not have one step. It has gentle hills and hollows all over. We need one number for how bad they are, and one for what they do to the star.

For the star, use the peak. The **Strehl ratio** $S$ is the brightness at the peak, divided by what it would be with no flaw. A perfect telescope has $S = 1$. The mirror with the λ/8 step had $S = 0.5$.

For the dents, an average of the depths would not do, because hills and hollows cancel. So square the depths first, average the squares, and take the root. This is the **rms** (root mean square) wavefront error, a typical distance from the average.

How are the two connected? Take a mirror in which half of the arrows are turned by 30° one way, and the other half by 30° the other way. Split each arrow into a part that points forward and a part that points sideways. The sideways parts cancel in pairs. The forward parts add up, and each is a little shorter than the arrow, by the factor $\cos30^\circ = 0.87$. The whole chain is shorter by the same factor, so $S = 0.87^2 = 0.75$.

The same works for any set of small turns. An arrow turned by a small angle $\phi$, in radians, points forward with about $1 - \phi^2/2$ of its length. So the loss does not depend on whether a point is too high or too low, or on where in the mirror it lies. It depends only on the square of its error. Average over the mirror, and write $\sigma$ for the rms error as an angle in radians. The chain has the length $1-\sigma^2/2$, and its square is about $1 - \sigma^2$. A slightly better version, which the box below explains, is

$$S \approx \e^{-\sigma^2}, \qquad \sigma = 2\pi\,\frac{W_{\text{rms}}}{\lambda}.$$ {#eq:strehl}

Check it on the example. An angle of 30° is 0.52 radians, and $\e^{-0.52^2} = 0.76$. The exact answer was 0.75.

{{fig wiggle wide | The chains of 24 strips of a mirror with random errors. The four lower chains have the same pattern of errors, each time stronger. As the arrows scatter, the chain gets shorter. The number on the right is its squared length, from the first tail to the last head.}}

In {@fig:wiggle} you can see why the start is so gentle. With λ/28 the chain wiggles, but it is almost as long as before. Twice the error costs four times as much.

::: math From small errors to large ones
The sum of all the arrows, divided by the length it would have if perfect, is the average of $\e^{\i\phi}$ over the aperture. Angle brackets stand for that average. For small errors with zero mean, expand:

$$\left\langle \e^{\i\phi}\right\rangle \approx 1 + \i\langle\phi\rangle - \tfrac12\langle\phi^2\rangle = 1 - \tfrac12\sigma^2.$$

Square it: $S\approx 1-\sigma^2$. For small $\sigma$ this is the same as $\e^{-\sigma^2}$.

Why prefer the exponential? Suppose the errors follow a bell curve of width $\sigma$, as they do when many independent causes add up. Then the average can be done exactly:

$$\left\langle \e^{\i\phi}\right\rangle = \int \frac{\e^{-\phi^2/2\sigma^2}}{\sigma\sqrt{2\pi}}\,\e^{\i\phi}\,\dd\phi = \e^{-\sigma^2/2},$$

and $S=\e^{-\sigma^2}$ holds for errors of any size. Real mirrors are not exactly like that, so for large errors it is a guide and not a law.
:::

{{fig strehl wide | Left: the estimate against exact calculations for 130 random mirrors. Right: a star as the flaw grows, given as rms fractions of a wave. The scale is the same in each.}}

{@fig:strehl} tests the estimate on 130 mirrors with random mixtures of flaws. Up to about 0.1 waves the dots lie on the curve: **the shape of a small flaw hardly matters, only its rms.** Further on they scatter, and most of them lie above it.

Look also at the four stars. At λ/7 more than half of the peak is gone, and yet the core is as narrow as before. The missing light has gone into a wide, blotchy halo. A telescope with small flaws does not lose its finest detail. The detail gets fainter, and a haze lies over it.

### How good is good enough?

By a common convention, **Maréchal's criterion**, a telescope counts as "diffraction-limited" when $S$ is at least 0.8. That allows an rms wavefront error of $\lambda/14$. For green light this is 39 nm in the wave, so 20 nm on the glass, about 100 atoms.

The error is always compared with the wavelength. So one and the same mirror can be poor for one kind of light and nearly perfect for another. Take a surface that is good to 25 nm rms, which puts 50 nm into the wave:

| Light | Wavelength | Error in waves | Strehl ratio |
|---|---|---|---|
| violet | 400 nm | 1/8 | 0.54 |
| green | 550 nm | 1/11 | 0.72 |
| infrared | 1 µm | 1/20 | 0.91 |
| infrared | 2.2 µm | 1/44 | 0.98 |

Going to longer waves makes everything easier. A radio dish that works at 21 cm meets the criterion with a surface that is wrong by 7.5 mm rms. That is why some radio dishes are made of wire mesh.

::: cards
Q: What is the Strehl ratio, and how do you estimate it?
A: Peak brightness relative to a perfect telescope. S ≈ exp(−σ²), with σ the rms wavefront phase in radians.
Q: What rms wavefront error counts as diffraction-limited (Maréchal)?
A: λ/14, which gives a Strehl ratio of 0.8.
Q: A mirror has a Strehl ratio of 0.7 in green light. What happens to it in the infrared?
A: It rises towards 1. The same dent is a smaller fraction of a longer wavelength.
Q: Where does the light go that a slightly flawed mirror takes from the peak?
A: Into a wide, faint halo. The core stays about as narrow as before.
:::

## An alphabet of flaws

The size of a small flaw tells you the damage. To repair a telescope you need to know more: what is bent, or loose, or out of line? For that, look at the *shape* of the dent.

A few causes are so common that their shapes have names. Any pattern of dents can be written as a sum of standard shapes, just as a picture is a sum of ripples. For round mirrors the usual set is the **Zernike polynomials**. Here are the first ones, simplest first:

- **Tip and tilt.** The whole wave leans to one side. The star moves and stays sharp.
- **Defocus.** The wave is curved too much or too little. The camera sits at the wrong distance.
- **Astigmatism.** The wave is bent like a saddle, up along one line and down along the other. Usually a mirror is being bent.
- **Coma.** One side is ahead and the other behind, most of all at the rim. {@ch:designs} met it in a perfect paraboloid, for stars off the axis. If *every* star has the same tail, even in the centre, a mirror is out of line.
- **Trefoil.** Three high and three low places around the rim. Look for three supports that pinch the mirror.
- **Spherical aberration.** The rim does not fit the middle. The mirror was polished to the wrong curve, like the sphere of {@ch:rays}.

{{widget zernike | Mix flaws with the sliders. The left panel is the wavefront, the middle one is the star it makes. The right one shows how much contrast is left, from coarse detail to fine (red), compared with a perfect mirror (grey). | zernike-p | The first Zernike shapes, 1 rad rms each (blue lags, red leads), and the star each one makes. Tip and tilt only move the star. Each shape with a direction comes in two versions.}}

The live version of {@fig:zernike} starts with 0.12 waves of coma. Try this:

1. **Add 0.05 waves of astigmatism.** The total becomes 0.13, not 0.17. Independent flaws add like the sides of a right triangle: $\sqrt{0.12^2+0.05^2} = 0.13$. So the largest flaw dominates, and it pays to repair that one first.
2. **Press "Perfect", then set the astigmatism to 0.12** and move the defocus from −0.2 to 0.2. The star is a line, then a cross, then a line in the *other* direction.
3. **Press "Hubble, 1990"** and compare the last two readings. The estimate says 0.00. The star says 0.09. We will come back to that.

### The star test

The second task shows a trick that astronomers use at the telescope. In focus, several flaws look like much the same small smudge. So put the camera out of focus on purpose, first on one side and then on the other. The light spreads out, and the flaw shows itself.

{{fig startest wide | The star test. Each flaw has 0.12 waves rms. In focus, the differences are small. Out of focus they are plain. Each picture has its own brightness scale. Computed.}}

Go through {@fig:startest} by column. With no flaw, the star looks the same on both sides of the focus. Astigmatism makes it long, in one direction before focus and in the other past it. Coma is lopsided on both sides, and trefoil has three arms. With spherical aberration, the two sides differ in another way: on one side a core with rings around it, on the other a compact spot in a faint haze.

Keep two things in mind for the end of the chapter. Pictures out of focus contain information that a picture in focus hides. And for a mirror without flaws, *the picture before focus and the picture past focus are the same*. From one such picture alone you could not say which side you were on.

::: math What makes Zernikes special
In polar coordinates with the edge at $r=1$, the low orders are

| Name | Shape |
|---|---|
| Tip, tilt | $2r\cos\theta,\quad 2r\sin\theta$ |
| Defocus | $\sqrt3\,(2r^2-1)$ |
| Astigmatism | $\sqrt6\,r^2\cos2\theta,\quad \sqrt6\,r^2\sin2\theta$ |
| Coma | $\sqrt8\,(3r^3-2r)\cos\theta,\quad \sqrt8\,(3r^3-2r)\sin\theta$ |
| Spherical | $\sqrt5\,(6r^4-6r^2+1)$ |

They are **orthogonal**: the average over the disc of the product of two different ones is zero, and of each one squared is one. So if $\phi = \sum_j a_j Z_j$, each $a_j$ is the rms size of that flaw alone. In the average of $\phi^2$ all mixed terms drop out, and the total is a Pythagorean sum,

$$\sigma^2 = a_2^2 + a_3^2 + a_4^2 + \dots$$

They are also *balanced*. Look at spherical aberration: the $r^4$ is the flaw, and the $-6r^2$ is a dose of defocus that makes the best of it. In the same way coma, the $r^3$, contains a tilt. So you cannot improve a small Zernike flaw by moving the camera. Try it in {@fig:zernike}: with 0.12 waves of spherical aberration, any defocus makes the Strehl ratio worse.
:::

::: cards
Q: A star looks like a small comet everywhere in the field. What flaw is it, and what is the likely cause?
A: Coma, from misaligned mirrors.
Q: A star is a line. As you move through the focus, the line turns by a right angle. What flaw is it?
A: Astigmatism. Something is bent like a saddle.
Q: Two independent flaws have rms errors of 30 nm and 40 nm. What is the total?
A: 50 nm. Independent errors add as squares.
Q: Why look at a star out of focus to judge a telescope?
A: The light spreads out, and flaws that look alike in focus become easy to tell apart.
:::

## The Hubble affair

Hubble's main mirror matched the instrument that tested it to within 9 nm rms, as measured in the wave. By {@eq:strehl} such an error costs less than 1% of the peak. Yet the finished telescope made blurred stars. Both are true, because **the instrument was wrong**.

How do you test a mirror? A sphere is easy. Put a lamp at its centre. All the light meets the mirror head on, returns to the centre, and arrives in step. If it does not, polish where it is early or late. But Hubble's mirror had to be a hyperboloid, with a rim that differs from a sphere ({@ch:designs}). Its light does not come back in step even if it is perfect. So the makers put a small set of optics in the way, called a **null corrector**. It dents the wave in advance, in exactly the way that the right mirror will undo. When the light comes back in step, the mirror is finished. The null corrector is a template, made of light.

Hubble's null corrector had two small mirrors and a lens, and the lens was 1.3 mm out of place. To set the distance, a light beam was bounced off the end of a metal rod of known length. A cap with a small hole sat over the end of the rod. It should not have reflected anything, but a bit of its dark coating had broken away. The inquiry concluded that the beam had bounced off the cap and not off the rod.

The makers then polished the mirror, with great care, until it fitted this template.

### How large was the error?

{@ch:designs} described such a mirror by its conic constant $K$, which says how the rim differs from the middle. Hubble's should have been $-1.0023$ and came out as $-1.0139$. The difference, $\Delta K = 0.0116$, looks harmless. To turn it into a height, use {@eq:conic}. A small change of $K$ lowers the surface at the distance $r$ from the middle by^[For $r$ much smaller than $R$, {@eq:conic} is $z \approx r^2/2R + (1+K)\,r^4/8R^3$. Only the second term contains $K$.]

$$\Delta z = \Delta K\,\frac{r^4}{8R^3}.$$

With $r = 1.2$ m at the rim and a radius of curvature $R = 11.04$ m, this is $0.0116\times2.07/(8\times1346) = 2.2\times10^{-6}$ m. **The rim was 2.2 µm too low.** Light crosses that twice, so the wave was wrong by 4.5 µm: eight wavelengths of green light.

Not all of this does harm. Since the rim sent its light to a slightly different focus from the middle, one could move the focus to a place that suits both as well as possible.

{{fig hubbleshape wide | Left: how far Hubble's wave is out of step, across the mirror, before and after moving to the best focus. Right: how much of a star's light falls within a given angle of the centre. Computed for green light, 550 nm, from the two conic constants.}}

On the left of {@fig:hubbleshape}, the best focus takes away most of the error. What stays is spherical aberration of 264 nm rms, about half a wavelength. The inquiry gives almost the same, 0.4 waves of red light at 633 nm, or 253 nm. That is almost seven times what Maréchal's criterion allows.

The right side shows what this does to a star. The design would bring 87% of the light to within 0.1″ of the centre. The flawed mirror brings 11%. Most of the rest is spread over a halo more than an arcsecond wide. The Strehl ratio is 0.08.

By {@eq:strehl} it should be far worse, $\e^{-9}$, or about 0.0001. The estimate fails here because it is made for small or random dents, and this one is large and smooth. Look at the bottom of the blue curve, around 0.9 m from the middle. There the curve is flat, so a broad ring of the mirror has nearly the same error and stays in step with itself. This ring makes a small sharp core in the middle of the haze. It saved Hubble's early science, because a sharp core on a haze can still be used if you know the haze.

### Two warnings

Could it have been noticed on the ground? It was. Two other instruments had been used on the mirror or on the null corrector, and both showed spherical aberration. Both results were put aside, because these instruments were believed to be less precise.

One of them was a second null corrector, made with lenses. The inquiry found that it was good to 0.02 waves. The mirror's error was 0.4 waves. So the doubt about its precision was beside the point: a kitchen scale is too crude to weigh a letter, but it can tell a letter from a brick.

::: history The value of a crude test
The mirror was compared with one instrument, over and over, and the agreement got better and better. That showed how well the two matched. It could not show whether the instrument was right. Only a check that does not share its parts can do that, and such a check need not be precise to find a large mistake. When a crude, independent test disagrees violently with a precise one, find out why before you go on.
:::

::: cards
Q: What does a null corrector do?
A: It dents the test light in advance so that a mirror of the right shape sends it back in step. It is a template made of light.
Q: What was wrong with Hubble's mirror?
A: It was polished to a faulty null corrector, with a lens 1.3 mm out of place. The rim was 2.2 µm too low, which is spherical aberration.
Q: A mirror agrees with its test instrument to a few nanometres. What does that not tell you?
A: Whether the instrument is right. That needs an independent test.
:::

## Undoing blur by computer

New optics did not reach Hubble before the end of 1993. What could be done with the pictures until then?

The flaw was known and did not change, so in every picture each star was spread in the same known way. {@eq:convolution} says that such a blur multiplies the contrast of each ripple by a known number. Then why not divide by the number, and have the sharp picture back?

Because of noise. Suppose the telescope leaves 1% of the contrast of some fine ripple. Dividing by 0.01 restores the ripple. But the picture also contains the random scatter of the photons, which did not pass through the blur, and that scatter is now 100 times too strong. Near the finest ripples the number goes to zero, and the noise grows without limit. The picture drowns.

A better way is to ask another question: *which sky, blurred by this telescope, would most likely have given the photons that we counted?* The **Richardson–Lucy** algorithm finds it step by step.

Follow it on a sky that is a single row of pixels, with one star of 100 photons. The telescope leaves half of a star's light in its own pixel and puts a quarter in each neighbour. The computer does not know that there is one star. It starts with a flat guess and blurs it. The result is still flat, 14.3 in each pixel if there are seven. The data say 50 in the middle, so the guess is too low there by a factor of 3.5. Next to it the factor is 1.75, and further out it is 0. Multiply the guess by these factors, after smearing them with the same blur, because each pixel of the sky feeds several pixels of the image. Then do it again:

| | | | | | |
|---|---|---|---|---|---|
| Data | 0 | 25 | 50 | 25 | 0 |
| Guess after 1 step | 6 | 25 | 38 | 25 | 6 |
| After 3 steps | 0 | 20 | 60 | 20 | 0 |
| After 10 steps | 0 | 4 | 93 | 4 | 0 |
| The true sky | 0 | 0 | 100 | 0 | 0 |

After ten steps nearly all the light is back in one pixel.

::: algo Richardson–Lucy deconvolution
1. Start with a flat guess $s$ for the sky.
2. Blur the guess: $m = s * \text{PSF}$, where $*$ stands for convolution.
3. Compare with the data by *ratio*: $q = \text{data}/m$.
4. Blur the ratio with the flipped PSF, and multiply the guess by it.
5. Repeat from 2. Stop early, before noise starts to clump into false stars.

In code, with `conv` an FFT convolution: `s *= conv(data / conv(s, psf), psf[::-1, ::-1])`.
:::

How can it do better than division? It uses a piece of knowledge from outside the picture. The guess starts positive and is only ever multiplied by positive numbers, so it can never become negative. A real sky cannot either. That rules out most of the wild pictures that division produces.

{{fig hubble wide | A simulation of Hubble's flaw applied to an image of M51. Left: as launched. Middle: the same blurred data after the Richardson–Lucy algorithm. Right: with corrected optics.}}

In {@fig:hubble} the middle picture has the spiral arms back, from the same data as the left one. But compare it with the right one, and look for the faint stars. Many are missing. Their light was spread so thin that it sank into the noise around it, and no algorithm can tell it from noise any more. A computer can move the light back, but not the certainty that was lost. For that Hubble needed new optics. The algorithm outlived the flaw: microscopes, for example, still use it to sharpen pictures of cells.

::: cards
Q: Why can you not undo blur by simply dividing by the transfer function?
A: It is near zero for fine detail, so division amplifies noise without limit.
Q: What outside knowledge does the Richardson–Lucy algorithm use?
A: The sky cannot be darker than black: the guess never becomes negative.
:::

## Finding the flaw from pictures of a star

To design new optics, the engineers had to know the dent precisely. The faulty null corrector still stood in its test tower, untouched, so its lens could be measured. That gave one answer. But after this affair, who would trust a single measurement? A second answer had to come from the telescope itself, which could send nothing but pictures of stars.

Why is that hard? We know how to go from the mirror to the star: turn the arrows by the dents, add them up, and square, as in {@eq:psfphase}. To go back, we would need the arrows in the image. But a camera records only brightness, the square of their *lengths*. Their *directions* are lost, and most of the information about the dents is in them.

One picture in focus is not enough, as {@fig:startest} has already shown for a simple case. Suppose your star is a little out of focus. Is the camera too near or too far? The picture is the same, so it cannot tell you.^[The general rule: a dent pattern $W(\mathbf x)$ and its twin $-W(-\mathbf x)$, turned upside down and seen in reverse, give the same picture in a round telescope.] Now move the camera by a *known* amount, say 3 units further out, and take another picture. If you were 1 unit too far, you are now at 4. If you were 1 too near, you are at 2. The two pictures differ greatly, and the tie is broken.

So take several pictures of one star, each with a known extra defocus. Somewhere there is a dent pattern that explains all of them at once. To find it, use what is known in each place:

- **In the image** you know the *lengths* of the arrows, from the brightness.
- **At the mirror** you also know the lengths: all equal where there is glass, and zero outside.

In neither place do you know the directions. But the Fourier transform links the two places, so directions in one follow from arrows in the other. Start with a guess, for example no dents at all. Go to the image and work out the arrows. Their directions are a first guess, and their lengths are wrong, so replace the lengths by the measured ones and keep the directions. Go back to the mirror. There the lengths are wrong too: replace them by what you know, and keep the directions. Go round again. Each round makes the guess fit both places better. This is **phase retrieval**.

{{code phase_retrieval.py | Recovering a mirror's error from three pictures}}

The program first makes its own test. It invents a mirror, mostly with spherical aberration and with a little astigmatism, and takes three noisy pictures with it. Then `retrieve` gets the pictures and the outline of the mirror, and nothing else. In its loop you can find the steps: to the image, impose the measured lengths (`amp`), and back. The three pictures give three guesses for the mirror, and it takes their average.

{{fig retrieval wide | The listing at work. Left: three simulated photographs, 10 million photons each. Right: the wavefront recovered from them, and the true one.}}

The invented wave was wrong by 0.91 radians rms. The recovered one differs from it by 0.015 radians, about $\lambda/400$. In green light that is 1.3 nm, a few atoms. From three blurred pictures of a star, the program has measured a mirror that it never saw.

For Hubble, several teams did this with real pictures. That is harder than our test, because the exact focus setting and the small errors of the camera's own optics have to be worked out as well. James Fienup and his colleagues found $K = -1.0144$. The records from the factory, together with pictures, gave the $-1.0139$ used above. The error was meant to be zero and is 0.0116 by one way and 0.0121 by the other. These agree to 4%, and they rest on quite different evidence.

::: cards
Q: Why can you not simply calculate backwards from a star's image to the mirror?
A: A camera records brightness only. The directions (phases) of the arrows are lost.
Q: How does phase retrieval find a wavefront when cameras record only brightness?
A: It uses several images at known defocus, iterating between image and aperture, and imposes the known amplitudes in each while keeping the phase.
Q: Why does phase retrieval use pictures out of focus?
A: One picture in focus fits a dent pattern and its reversed twin equally well. A known defocus breaks the tie.
:::

## Glasses for Hubble

A flaw that is known can be cancelled. Dents add, so if light picks up the error $W$ on one mirror and $-W$ on another, nothing is left. In December 1993 astronauts installed a new camera with such mirrors inside, and a second device that put small corrected mirrors in front of the older instruments. In that second device, an extra mirror throws an image of the whole 2.4 m main mirror onto each corrected one. The image is less than 2 cm wide, and in it every part of the dent meets its opposite.

The main mirror was never touched. It is still wrong today, and every instrument installed since then carries its own correction.

Phase retrieval went on from finding faults to daily use. JWST unfolded in space in 2022 with 18 separate segments, which had to be lined up to a small fraction of a wavelength. The last steps used pictures of a star, put out of focus by known amounts with weak lenses in the camera. The telescope still repeats the measurement about every two days. In its first year of science, 12 corrections kept the error of its wave mostly below 70 nm rms. By {@eq:strehl}, that is a Strehl ratio of 0.95 at 2 µm.

## A dent that will not hold still

All of this worked because the dents stood still. Hubble's flaw was the same every day, so there was time to photograph it, argue about it, build the cure and fly it up.

Now go back down to the ground. An 8 m mirror should make stars 0.015″ wide in green light. Polish it as well as you like, and on a good night they are still about 0.7″ wide, nearly 50 times as much. Something else is denting the wave, by many wavelengths, and the mirror is not to blame. Point a short exposure at a star and the image is a cloud of specks. Take another a moment later, and the specks have moved. This dent is made of air, and it is gone before you can measure it with the methods of this chapter. {@ch:air} finds out what it looks like.

::: problems
P: A tenth of a mirror's area is raised by 50 nm. What is the Strehl ratio at 550 nm? Add the arrows exactly, then compare with {@eq:strehl}.
S: The wave is ahead by 100 nm there, so these arrows are turned by $360^\circ\times100/550 = 65^\circ$. Forward, the sum is $0.9 + 0.1\cos65^\circ = 0.942$, and sideways it is $0.1\sin65^\circ = 0.091$. So $S = 0.942^2 + 0.091^2 = 0.895$. For the estimate, a tenth of the area with the angle $\phi = 1.14$ rad has $\sigma^2 = 0.1\times0.9\times\phi^2 = 0.117$ around the average, and $\e^{-0.117} = 0.89$, nearly the same.
P: The Hubble flaw had 264 nm rms of wavefront error. Use {@eq:strehl} to predict the Strehl ratio at 550 nm. Why does it disagree with the true 0.08? Would the estimate do better at 5 µm?
S: $\sigma = 2\pi\times264/550 = 3.0$ rad, so $\e^{-9.1} = 1.1\times10^{-4}$. The estimate needs small or random phases. Here a broad zone of the mirror still agrees with itself in phase, and that zone makes the sharp core. At 5 µm, $\sigma = 0.33$ rad is small, so the estimate works: $S = 0.90$. At that wavelength Hubble's mirror would have been diffraction-limited.
P: Three independent sources of error have rms 30, 40 and 50 nm. What is the total, and the Strehl ratio at 1 µm? Which one would you work on first?
S: Add squares: $\sqrt{900+1600+2500} = 71$ nm. $\sigma = 2\pi\times71/1000 = 0.44$ rad and $S = 0.82$. Removing the 50 nm leaves 50 nm in total. Removing the 30 nm still leaves 64 nm. So start with the largest. Tables like this, called **error budgets**, are how telescopes are designed.
P: Why does the listing use images out of focus? Change `shifts` in `phase_retrieval.py` to `[0.0]`, so that it gets only the picture in focus. What does it recover?
S: Almost nothing. It prints an error of 1.30 rad, which is worse than the 0.91 rad of a guess without any dents, and a spherical term of −0.09 in place of 1.00. A flawed mirror and its twin, $W$ and $-W(-\mathbf x)$, give identical pictures in focus, so one such picture cannot tell them apart. Known defocus breaks the tie: it adds to one and partly cancels the other.
:::
