---
id: diffraction
n: 4
part: Waves
title: Why size sets sharpness
lede: Light is a wave, so even a flawless telescope smears a star into a small disc. Its image is the Fourier transform of its aperture, squared.
---

Suppose you have a telescope with nothing wrong with it. The mirror is a perfect paraboloid, no colour goes astray, and there is no air in the way. Follow the rays, as in {@ch:designs}, and those of a star straight ahead all meet in one point, whatever the size of the mirror. Yet {@ch:why} said that the finest detail a telescope can show depends on its width. Which is right? Is the picture of the star a point?

It is not. The rays leave something out: light is a wave. The picture is a small round disc with faint rings, and no polishing can make it smaller. The only cures are a **wider mirror** or a **shorter wavelength**. This chapter shows why, how large the disc is, and what it does to a picture of anything else. This limit is the reason why telescopes are built so large, and nearly every later chapter uses it.

## Just beside the focus

A focus is the place where all the light arrives in step, because every way there takes the same time ({@ch:rays}). Now ask about the place right next to it. There the ways are no longer equal. But how unequal are they?

Take a mirror 2.4 m wide, as large as Hubble's. Move away from the centre of the star's image by a small angle $\theta$, measured on the sky. Light from one edge of the mirror now has further to go than light from the other edge. The difference is $D\,\theta$, the width of the mirror times the angle in radians. It is the same gap that a tilted crest leaves across the opening. In green light, with a wavelength of 550 nm:

| Angle from the centre | Difference between the edges | In wavelengths |
|---|---|---|
| 0.001″ | 12 nm | 0.02 |
| 0.01″ | 116 nm | 0.21 |
| 0.024″ | 279 nm | 0.51 |
| 0.047″ | 547 nm | 0.99 |

Look at the first row. At this angle the light from the two edges is out of step by only 1/50 of a wavelength. A crest still meets a crest, near enough, so the light still adds up, and **this spot is almost as bright as the centre**. The image cannot be a point, because the light has no way to tell the centre from a place where the times differ by next to nothing.

Further out the light falls out of step, and crests meet troughs. The table suggests where: when the difference is about one wavelength. To see exactly what happens there, we need a way to add up waves that are partly in step.

This spreading of light is called **diffraction**. You may have read that it happens because light bends round the edges of an opening. The table shows that every part of the mirror takes part. The edges matter because the light stops there.

## Adding little arrows

As a light wave passes, something at that place swings to and fro, as water does when a wave passes a pier. (In light, what swings is the electric field.) For green light it swings 545 million million times a second. To describe a swing we need two things: how large it is, and where in its cycle it is at a given moment. The second is called its **phase**.

An arrow can hold both. Its length is the size of the swing. Its direction is the phase, like the hand of a clock: one full turn is one full cycle. If light arrives late by one wavelength, its arrow is turned by one full turn, and so it points as before. Late by a quarter of a wavelength means a quarter turn.

Now let two waves of the same size meet.

{{fig swings wide | Two waves (blue and green) meet, and red is their sum. Top: the swings, as time passes. Bottom: the same as arrows, joined head to tail. In step, the sum is twice as large. Half a turn apart, nothing is left. A quarter turn apart, the sum lies in between.}}

In {@fig:swings} you can add the waves moment by moment, as in the top row. Or you can join the arrows head to tail, as in the bottom row, and measure from the first tail to the last head. Both give the same answer, and the arrows are far less work.

A camera does not see the swing, which is much too fast. It records the energy that arrives, and the energy of a swing grows as the square of its size, as it does for a child on a garden swing. So **brightness is the square of the length of the arrow**. For two waves in step, that is $2^2 = 4$. Half a turn apart, it is 0. A quarter turn apart, the sum is the long side of a triangle, $\sqrt{1^2+1^2} = 1.4$, and its square is 2.

Four times the light from two waves? That sounds like energy from nowhere. But wherever there are places where the waves arrive in step, there are others where they do not. Averaged over all of them, the brightness is 2, which is just what two waves bring. The light has been moved, and none was made or lost.

Then why do two lamps in a room never cancel? Because their light does not keep step. The phase between them jumps at random, far faster than any eye or camera can follow, and what you see is the average: 2. The same goes for two stars. So there are two rules. **Light from one star, by different ways: add the arrows, then square. Light from different stars: square first, then add the brightnesses.**

::: math Arrows as numbers
We will want to turn arrows by calculation, so let us make them numbers. Put the arrow's tail at the origin. An arrow of length 1 that points along the axis to the right is the number 1. An arrow that points up is called $\i$. Any other arrow is so much to the right and so much up: $x + \i y$. To add two arrows, add their parts, which is the same as joining them head to tail.

Now let multiplying by $\i$ mean "turn by a quarter turn". Do it twice and you have made half a turn, so 1 has become $-1$. That is all there is to the famous rule $\i^2 = -1$. Such numbers are called **complex numbers**.

The arrow of length 1 at the angle $\phi$ is $\cos\phi + \i\sin\phi$. To multiply by it means to turn by $\phi$. Turning by $\alpha$ and then by $\beta$ is turning by $\alpha+\beta$, so when you multiply such arrows, their angles add. Powers do the same, since $a^{\alpha}\,a^{\beta} = a^{\alpha+\beta}$. That is why this arrow is written as a power:

$$\e^{\i\phi} = \cos\phi + \i\sin\phi .$$

Read $\e^{\i\phi}$ as "the arrow of length 1 at the angle $\phi$", with the angle in radians, so that a full turn is $2\pi$. An arrow of length $a$ is $a\,\e^{\i\phi}$, and the bars in $|a\,\e^{\i\phi}| = a$ mean its length.
:::

::: cards
Q: What do the length and the direction of a wave's arrow stand for?
A: The length is the size of the swing. The direction is the phase, the place in the cycle: a full turn for each wavelength of extra path.
Q: Two equal waves meet a quarter turn apart. How bright is the result, if each alone has brightness 1?
A: 2. The arrows form a right angle, so the sum has length √2, and brightness is the square.
Q: When may you add arrows, and when must you add brightnesses?
A: Arrows for light from one star that came by different ways. Brightnesses for light from different sources, because their phases jump at random.
:::

## The chain of arrows

Back to the mirror. Cut it into strips, side by side, and give each strip an arrow. The brightness at any spot of the image is then a sum of arrows, squared.

**At the centre**, all ways are equal. All the arrows point the same way and form one long straight chain. Nothing can be longer, so the centre is the brightest place.

**A little to the side**, each strip's light arrives a bit later than that of the strip before, so each arrow is turned a bit further. Take only four strips, and go to the angle where the light from the far edge is one whole wavelength late. From strip to strip that is a quarter of a wavelength, a quarter turn. The arrows point right, up, left and down. Join them and they make a square: you are back where you started. The sum is zero, and this spot is dark.

With more strips the square becomes a circle, and the result is the same. You can also see it without drawing. Pair the first strip of the left half with the first strip of the right half. They are half the mirror apart, so half a wavelength out of step, and they cancel. So do the second strips of each half, and all the others.

{{widget chain | A mirror cut into 24 strips (left), their arrows joined up (middle), and the brightness at every angle (right). Move away from the centre and watch the chain curl. | phasors | A mirror cut into 12 strips, each with its arrow (top), and the arrows joined up (bottom). Red is the total. As we look further from the centre the chain curls up, until it closes. For a square mirror that happens at λ/D, where one edge lags the other by a whole wavelength. A round mirror needs 1.22 λ/D.}}

{@fig:chain} shows what lies between the centre and that dark place, and beyond it. In the live version, follow these with the slider:

1. **At ½ λ/D** the chain is a half circle. The red sum is the width of this half circle, and the chain is the way round it. So the sum is $2/\pi = 0.64$ of the full length, and the brightness is $0.64^2 = 0.41$.
2. **At 1 λ/D** the chain closes, and the brightness is zero.
3. **At 1½ λ/D** the chain has gone round one and a half times. A short piece is left over. The brightness is back, but only to 0.05.

So the image has a bright core, a dark edge, and then a series of weaker and weaker bright parts. The core ends where the difference between the two edges of the mirror, $D\,\theta$, equals one wavelength $\lambda$:

$$\theta \approx \frac{\lambda}{D}.$$ {#eq:lamd}

{@ch:why} gave this rule for telling two directions apart. Here it is again as the size of a star's image, and now we know how it comes about.

Read what the formula leaves out. It says nothing about the quality of the glass, the focal length or the magnification. **A bigger mirror gives a smaller spot because its edges are further apart**, so a smaller angle is enough to put them out of step. A longer wavelength gives a larger spot, because it takes more of a difference to spoil the step.

Does the energy come out right? Take two mirrors, one twice as wide as the other. The wide one has four times the area, so at the centre its arrows add up to a sum four times as long, and the peak is $4^2 = 16$ times as bright. Yet it caught only four times the light. Both are true, because its spot is half as wide and half as high, and covers a quarter of the area: $16\times\tfrac14 = 4$. So twice the diameter gives four times the light in a quarter of the space. This is why large telescopes do so well on faint stars.

::: cards
Q: Why is the image of a star at least about λ/D wide?
A: Close to the centre, light from all parts of the mirror is still nearly in step. Only at about λ/D do the edges differ by a whole wavelength, so that the contributions cancel.
Q: At the angle λ/D from the centre, how do the strips of a square mirror cancel?
A: In pairs. Two strips half a mirror apart are half a wavelength out of step.
Q: A mirror is made twice as wide. What happens to the peak brightness of a star's image (perfect optics)?
A: It grows 16 times: four times the light in a quarter of the area.
:::

## The image of a star

Real mirrors are usually round. Then the strips near the edges are shorter than those in the middle and bring less light. The middle counts for more, and so the mirror behaves like a square one that is a little narrower. In {@fig:chain}, choose the round mirror (on paper, see the last drawing) and find the angle where the red sum disappears. It is no longer 1 λ/D but 1.22.

In both directions together, the image of a star in a perfect round telescope is called the **Airy pattern**, after George Airy, who calculated it in 1835.

{{fig airy wide | The image of a star in a perfect round telescope. Left: the picture, dark where there is much light. Each step of grey stands for a factor in brightness, otherwise you would not see the rings. Right: a cut through the middle. The first bright ring reaches only 1.7% of the peak.}}

The picture on the left of {@fig:airy} exaggerates the rings. In the cut on the right, the blue curve shows their true strength, and you can barely see them. Memorise three numbers:

- **1.03 λ/D** is the width of the core, measured across at half its peak brightness.
- **1.22 λ/D** is the distance from the centre to the first dark ring.
- **84%** of the light falls inside that ring.

How large is that in the sky? For green light, the width of the core is

$$\theta \approx \frac{0.12''}{D/1\,\text{m}} \quad\text{at}\quad \lambda = 550\ \text{nm}.$$ {#eq:rule}

A 10 cm telescope makes stars 1.2″ wide, and Hubble makes them 0.05″ wide. This best possible sharpness is the **diffraction limit**. The same rule holds for every kind of light:

| Telescope | Diameter | Wavelength | Width of a star's image |
|---|---|---|---|
| Hubble, green light | 2.4 m | 0.55 µm | 0.049″ |
| JWST, infrared | 6.5 m | 2 µm | 0.065″ |
| The ELT (being built), infrared | 39 m | 2 µm | 0.011″ |
| A radio dish | 100 m | 21 cm | 450″ |

The last row is no mistake. The radio dish is the largest of the four, and its waves are so long that it sees less detail than your bare eye does. {@ch:arrays} shows what radio astronomers did about it.

Two things about this disc are easy to get wrong.

**The disc is not the star.** Betelgeuse, one of the largest stars in the sky, is about 0.042″ across, and Hubble's core is wider than that. Nearly every other star is far smaller, and its image says nothing about its size. It is a portrait of the telescope.

**All stars in a picture have the same pattern**, bright or faint. Then why do bright stars look larger in photographs? For a faint star only the tip of the core rises above the darkness of the sky. For a bright one you also see the foot of the core, and then the rings. The pattern is the same, and you see more of it.

::: cards
Q: For a perfect circular aperture: the width at half maximum, the radius of the first dark ring, and the light inside it?
A: 1.03 λ/D, 1.22 λ/D, 84%.
Q: What is the diffraction limit of a 1 m telescope in green light?
A: About 0.12 arcseconds. It scales as 1/D and as λ.
Q: Why do bright stars look larger than faint ones in a photograph?
A: Every star has the same pattern. For a bright star, more of its faint outer parts rise above the background.
:::

## One recipe for any opening

What if the mirror is not round? Nothing in our method needs a round one. Here it is as a recipe:

1. Choose a spot in the image, that is, a direction $\theta$ slightly off the centre.
2. For each small piece of the opening, find how far its light lags: its position across the opening, times $\theta$.
3. Give the piece an arrow, turned by one full turn for each wavelength of lag.
4. Join all the arrows and square the length of the sum. That is the brightness at this spot.
5. Go on to the next spot.

Steps 1 to 3 say: *take every part of the input, and turn it by an angle proportional to its position*. Then add. This sum has a name, the **Fourier transform**. It will come back in a quite different role before the chapter ends. So the whole recipe fits in one line: the image of a star is the Fourier transform of the opening, squared. In formulas the transform is written $\FT$.

::: math The arrow sum as a formula
Label a point on the aperture by its position $\mathbf{x}$ and let $A(\mathbf x)$ be 1 where light gets through and 0 where it does not. The direction $\boldsymbol\theta$ has two parts, sideways and up. Light from $\mathbf x$ has the extra path $\mathbf x\cdot\boldsymbol\theta$, which is sideways times sideways plus up times up. So its arrow turns through $2\pi\,\mathbf x\cdot\boldsymbol\theta/\lambda$. The total is

$$E(\boldsymbol\theta) = \int A(\mathbf x)\,\e^{-2\pi \i\,\mathbf x\cdot\boldsymbol\theta/\lambda}\,\dd^2x, \qquad I(\boldsymbol\theta) = |E(\boldsymbol\theta)|^2.$$

The minus sign is a convention. It turns all the arrows the other way round, and the length of the sum does not change.

For a disc the sum can be done exactly, and gives

$$I(\theta) = I_0\left[\frac{2J_1(u)}{u}\right]^2, \qquad u = \frac{\pi D\theta}{\lambda},$$

where $J_1$ is a Bessel function, a relative of the sine for round problems. Its first zero is at $u = 3.832$, which gives $\theta = (3.832/\pi)\,\lambda/D = 1.22\,\lambda/D$.
:::

The image of a point source is called the **point spread function**, or PSF. A computer can follow the recipe for any shape. Done piece by piece it would be slow: for 2048 × 2048 pieces and as many spots, 18 million million arrows. A famous shortcut, the **fast Fourier transform** or FFT, gives the same sums with about 90 million steps.

{{code psf.py | The image of a star is an FFT}}

The function `psf` is the whole recipe: transform, then square. (The two `shift` calls only keep the centre in the middle of the array.) The function `grid` surrounds the opening with a wide empty border. The border sends no light, and it makes the program calculate more spots in each $\lambda/D$: here 16.

The output gives back the three numbers to memorise, now without any Bessel functions. The last line puts in the size of Hubble's mirror and finds stars 49 milliarcseconds wide.

Nothing in `psf` knows about circles, so give it something else.

{{widget aperture | Paint your own aperture and see the star it makes. It starts with JWST's eighteen hexagons. Choose another shape, or clear all and drag to paint. The image is computed in your browser each time. | aperture-p | Six apertures (top) and the images of a star that they make (bottom, logarithmic scale). Every straight edge throws light out at right angles to itself. Two small holes make stripes, the seed of {@ch:arrays}.}}

Three patterns in {@fig:aperture} are worth taking away. For each one, try to say what the arrows do before you read on.

**Narrow in the aperture means wide in the image.** This is $\lambda/D$ once more, one direction at a time. Think of a slit that is tall and thin. Up and down, its ends are far apart and soon fall out of step, so the image is short. From side to side its edges are close together, and it takes a large angle to put them out of step. So the image is smeared out sideways, *across* the slit. In the live version, clear all, paint such a slit and look.

**Straight edges make spikes.** Along a straight edge, light finds many points in a row that stay in step with each other for every direction at right angles to the row. They act together, and send a narrow streak of light far out. An edge that runs up and down makes a streak from left to right. In the figure, the square has four spikes, and the triangle, with edges in three directions, has six. You have seen the spikes on stars in Hubble's pictures. They come from the four thin vanes that hold its second mirror. JWST's six large spikes come from the edges of its hexagons, which also run in three directions. The stars themselves have no spikes.

**Two holes make stripes.** Where the light from the two holes arrives in step, the image is bright, and where it is half a wavelength out, it is dark. With the holes a distance $b$ apart, the difference grows by one wavelength for each $\lambda/b$ of angle. So the bright stripes, called **fringes**, are $\lambda/b$ apart. The further apart the holes, the finer the stripes. Remember this pattern. At the end of the chapter it will explain everything that a telescope can and cannot see.

::: cards
Q: How do you compute a telescope's point spread function from its aperture?
A: Fourier transform the aperture function (including phase errors) and take the squared magnitude.
Q: Light passes through a tall, thin slit. In which direction is the image of a star smeared most?
A: Sideways, across the slit. Narrow in the aperture means wide in the image.
Q: Why do bright stars in Hubble images have four spikes?
A: Straight edges diffract light perpendicular to themselves. The four vanes holding the secondary mirror make four spikes.
Q: Two small holes are a distance b apart. How far apart are the stripes in the image of a star?
A: λ/b. Holes further apart make finer stripes.
:::

## A test on a real star

We now claim to know what a star looks like in any telescope, from nothing but a drawing of its mirror. JWST is a good test, because its mirror has such an unusual outline. So put the drawing through the recipe, take a picture that JWST made of a star, and compare.

{{fig jwst wide | Left: a drawing of JWST's mirror, Fourier-transformed at 2 µm and squared. Right: a real star photographed by JWST in July 2022, straight from the public archive. Same scale and stretch.}}

Eighteen hexagons and three struts went into the computer, and the same spiked snowflake came out of the computer and of the telescope. The bar in {@fig:jwst} is 1″ long. Notice how small the pattern is: one arcsecond is 16 λ/D.

The match can be put into a number. Compare the two pictures pixel by pixel, slightly smoothed and on a logarithmic scale so that the faint parts count too, and leave out the bright middle. The correlation is 0.79, where 1 would be a perfect match and 0 no likeness at all. Is that good? Both pictures fade from the middle outwards, and this alone makes them alike. So turn the drawing by 30°, which puts its spikes in the gaps between the real ones. The correlation falls to 0.64. The spikes do fit.

We had to find by trial which way round the drawing lies on the photograph, and nothing else was adjusted. The hexagons look the same after every sixth of a turn, so three positions fit about equally well. That leaves the struts in doubt. In the drawing, one of them makes the thin streak from the upper left to the lower right, and the photograph does not show it. The drawing also knows nothing about the noise of the detector, which is the grain on the right, or about the small remaining flaws of the real mirror. {@ch:flaws} takes up flaws like these.

## Two stars

When can you tell two stars from one? Each of them makes its own Airy pattern, and since they are different stars, their brightnesses add. Far apart, you see two peaks. Bring them together, and the dip between the peaks fills up until there is only one.

Lord Rayleigh proposed a simple convention: call them resolved when the peak of one falls on the first dark ring of the other, $1.22\,\lambda/D$ apart. At that distance the brightness halfway between two equal stars is 73% of the peaks, a dip that is easy to see.

{{widget resolve | Two stars, seen by a telescope without air. It starts as Hubble's mirror in green light, with the stars 60 milliarcseconds (mas) apart. | resolve-p | Two equal stars at four separations. The dip between them vanishes near 0.95 λ/D.}}

In the live version of {@fig:resolve}, try this:

1. **Move the stars together.** The dip is gone at about 45 mas, which is 0.95 λ/D. Below that you see one long blob.
2. **Then make the mirror larger**, and the two stars come apart again.
3. **Go back to 2.4 m and choose a wavelength of 2 µm.** Now even stars 150 mas apart run together. This is why an infrared telescope has to be large.
4. **Make the second star much fainter.** Go back to 550 nm and put the stars 75 mas apart, well beyond the Rayleigh limit. At 20% of the brightness you see the second star. At 1% it is lost, because the first bright ring of its neighbour lies there and is brighter. Finding a planet beside its star is this problem, many times harder ({@ch:planets}).

Is Rayleigh's limit a law of nature? No. Take two stars 0.6 λ/D apart, which is 28 mas for Hubble. The image has a single peak, but it is wider than one star would be, and a careful measurement can tell. If you *know* that there are exactly two stars, you can work out their distance well below $\lambda/D$, given enough photons. How far below is a question about information, and {@ch:limits} gives the surprising answer.

::: key
A perfect telescope of diameter $D$ blurs each point into a disc about $\lambda/D$ radians wide. The image of a star is $|\FT(\text{aperture})|^2$.
:::

## Pictures as sums of ripples

One star and two stars are simple. A galaxy has bright and dark patches of every size. What does the blur do to those? We could draw a disc for every point of the galaxy and add them all up, and that is indeed what happens. But it gives no feeling for which details survive. For that we need another way to look at a picture.

Start with a sound. A chord on a piano is a sum of a few pure notes, and you can say which ones, and how loud. Pictures can be taken apart in the same way. The pure note of a picture is a **ripple**: a pattern of smooth stripes, bright and dark in turn. The sharpest of patterns, stripes with hard edges, can be built from nothing else.

{{fig edge wide | Hard stripes (grey) built from smooth ripples. Top: the sum so far (blue). Bottom: the last ripple added. One ripple gives the rhythm. Finer and weaker ones square off the shoulders. With twenty, the edges are almost sharp.}}

Notice in {@fig:edge} what each ripple is for. The coarse one says roughly where it is bright. The fine ones are there to make the edges sharp. Leave them out, and the edges are soft.

In a picture the ripples can run in any direction. Each one has a direction, a fineness (how closely the stripes follow each other), a strength, and a shift that says where the bright stripes lie. **Any picture is a sum of such ripples.**

{{fig ripples wide | M51 rebuilt from its ripples, coarse ones first. Bottom: one ripple that is in the picture above it, and too fine for the picture before. Coarse ripples give the layout; fine ones give the edges and stars.}}

{@fig:ripples} does it with a galaxy. The ripples are counted by how many of their stripes fit across the picture. With up to 3, you see two blobs. With 8, spiral arms appear. With 24, there are knots in the arms, and only the finest ripples bring in the sharp points of the stars.

How do you find out how much of a certain ripple is in a picture? With arrows. Give each spot of the picture an arrow as long as the spot is bright. Turn it by an angle proportional to its position, one full turn for each stripe of the ripple you are looking for. If the picture has this ripple, its bright places all lie one stripe apart, so their arrows all point the same way, and the chain is long. If it does not, the arrows point everywhere, and the chain curls up. But this is the recipe that we already have: turn each part by an angle proportional to its position, and add. **The Fourier transform of a picture is the list of its ripples.** The length of each sum gives the strength of a ripple, and its direction gives the shift. Picture and list contain exactly the same information, and you can go from one to the other and back.

Fineness is called **spatial frequency** and is counted in cycles per radian, or per arcsecond: how many stripes fit in that angle.

## What a telescope does to a ripple

Now the blur. A telescope replaces every point of the sky with a copy of its PSF. This operation is called **convolution**. What happens to a ripple?

Each spot of the image is now a mixture of light from the spots around it. That is as if you laid many copies of the ripple on top of each other, each one shifted a little. Copies of one ripple have the same stripes with the same spacing, so their sum has that spacing too. Only the shifts differ, so bright stripes of one copy partly fill the dark stripes of another. **Blurring changes neither the direction nor the fineness of a ripple. It lowers its contrast**, the difference between bright and dark.

{{fig fade wide | Four ripples, from coarse to fine, in the sky (grey) and in the image of a perfect round telescope (blue). Above each is its fineness as a multiple of $D/\lambda$, and how much of its contrast is left. The coarse ripple hardly changes. The last one is gone.}}

In {@fig:fade}, the ripple with half the fineness $D/\lambda$ keeps 39% of its contrast, and the one with nine tenths of it keeps 4%. No other shape has this property. A blurred star is no longer a point, and a blurred edge is no longer an edge, but a blurred ripple is still the same ripple, only weaker. That is why it pays to think in ripples: the complicated operation on the picture turns into one multiplication for each ripple.

$$\FT(\text{image}) = \FT(\text{sky}) \times \FT(\text{PSF}).$$ {#eq:convolution}

In words: to get the list of ripples in the image, take each ripple of the sky and multiply its strength by a number that depends on the telescope. The size of this number, $|\FT(\text{PSF})|$ measured so that it is 1 for the coarsest ripples, is the **modulation transfer function**, or MTF. It says how much contrast survives at each fineness.

{{fig mtf wide | Left: the fraction of contrast that survives, for a clear mirror, one with a central hole, and one with a flawed surface. Right: a wheel of stripes seen through a clear telescope. Near the hub the stripes are too fine, and vanish into grey.}}

Read the left side of {@fig:mtf} from left to right, from coarse ripples to fine ones. For the clear mirror (blue), the contrast falls almost in a straight line and reaches zero at 1. The mirror with a hole in the middle (red) loses more of the coarse ripples and a little less of the finest. The flawed one (green) reaches equally far, but its medium-sized details come out pale. So a telescope can have its full resolution on paper and still make a flat, washed-out picture.

The wheel on the right shows the same thing in one picture. Its stripes get finer towards the hub. Before you reach the hub, they are gone.

## The finest ripple

The curves in {@fig:mtf} do not fade out slowly. They end, all three at the same place: at $D/\lambda$ cycles per radian. For Hubble in green light that is 21 stripes per arcsecond. Why is there a hard edge?

The answer lies in the two small holes. A pair of holes a distance $b$ apart lays stripes over the image of each star, spaced by $\lambda/b$. Suppose the sky has two equal stars. If they are half a stripe apart, the bright stripes of one fall on the dark stripes of the other, and no stripes are left. If they are a whole stripe apart, the two sets of stripes coincide and stay strong. In the same way, a sky with its bright places $\lambda/b$ apart keeps the stripes, and a sky whose light is spread evenly from stripe to stripe washes them out. So **one pair of holes measures one ripple of the sky**: the one with the spacing $\lambda/b$.

A mirror is full of such pairs. Take any two points on it, and you have a pair. Pairs that are close together measure coarse ripples, and pairs that are far apart measure fine ones. How many pairs of each kind are there?

{{fig pairs wide | Counting pairs on a round mirror (solid circle). Shift a copy of the mirror (dashed) by the distance between the points. Each point in the overlap has a partner that far to its left, so the blue area counts the pairs. Pairs that are far apart are rare, and beyond D there are none.}}

{@fig:pairs} counts them. For points 0.2 D apart, 75% of the mirror has a partner. For points 0.6 D apart it is 28%. Now look up 0.2 and 0.6 on the blue curve of {@fig:mtf}: it reads 0.75 and 0.28. **The contrast that survives is the share of pairs that measure the ripple.** And no two points on the mirror are further apart than its diameter. So no pair measures a ripple with stripes closer than $\lambda/D$.

Ripples finer than this are not faint in the image, they are **absent**. A longer exposure does not bring them back, and neither does any processing of the picture. Whatever fills them in is knowledge from outside, such as "there are exactly two stars here". That is how one can measure two stars closer than $\lambda/D$, and why the same trick does not work on a galaxy that nobody has seen before.

::: math The overlap as a formula
The image field is $\FT(A)$ and the image is its squared size. Fourier transforms turn products into overlaps, so the transform of the PSF is the overlap of the aperture with a shifted copy of itself, its **autocorrelation**:

$$\text{MTF}(\mathbf f) \propto \int A(\mathbf x)\,A(\mathbf x+\lambda\mathbf f)\,\dd^2x .$$

Here $\mathbf f$ is the spatial frequency of the ripple, and $\mathbf b = \lambda\mathbf f$ is the separation of the pairs that measure it. Divide by the area of the mirror to make the MTF 1 for $\mathbf f = 0$. For a disc, with $q = \lambda f/D$, the overlap of two circles gives

$$\text{MTF} = \frac2\pi\left(\arccos q - q\sqrt{1-q^2}\right) \quad\text{for } q\le1,$$

and zero for $q > 1$. At $q = 0.5$ this is 0.39, as in {@fig:fade}.
:::

This also turns a telescope into something new: a machine full of pairs of points, each of which measures one ripple. Then you do not need the whole mirror. Two small telescopes far apart measure one fine ripple just as well as the two edges of a giant would. {@ch:arrays} builds telescopes that way, up to the size of the Earth.

::: cards
Q: What does blurring do to a single ripple (one spatial frequency)?
A: Only lowers its contrast (and may shift it); direction and fineness do not change.
Q: What does the MTF of a telescope tell you?
A: The fraction of contrast that survives at each fineness of detail (spatial frequency).
Q: What is the finest ripple that a telescope of diameter D can transmit?
A: D/λ cycles per radian. Finer ones are absent from the image, not just faint.
Q: Why is there no trace of finer ripples?
A: A pair of points b apart measures the ripple with spacing λ/b. No two points of the mirror are further apart than D.
:::

## When the mirror is not perfect

All this was for a perfect telescope. At the centre of the image, every arrow pointed the same way, because every way to the focus took the same time. Now let one part of the mirror stand too high by a small fraction of a wavelength. Its light arrives early. Its arrow turns, even at the centre, and the chain is no longer straight. The peak loses light, and the light turns up somewhere else.

How exact must a mirror be before this no longer matters? And if a telescope is already in orbit and its stars look wrong, can you work backwards from the picture to the fault in the mirror? In 1990 that question became urgent. {@ch:flaws} tells what happened, and lets you repeat the calculation.

::: problems
P: Cut a square mirror into six strips. Draw the chain of arrows at the angle where the far edge lags by a whole wavelength. Then do it for the angle where it lags by two whole wavelengths. How bright are the two spots?
S: In the first case each arrow is turned by $360^\circ/6 = 60^\circ$ from the one before. The six arrows form a regular hexagon, which closes. In the second case the step is $120^\circ$. Three arrows make a closed triangle, and the next three go round it again. Both sums are zero, so both spots are dark. For a square mirror there is a dark place at every whole multiple of $\lambda/D$ except at the centre.
P: What is the diffraction limit ($1.03\lambda/D$) of your eye in green light, with a 3 mm pupil? Compare with the 1′ the eye achieves.
S: $1.03\times550\times10^{-9}/0.003 = 1.9\times10^{-4}$ rad $= 39''$. The eye achieves 60″. Evolution has come within a factor of two of the limit set by physics.
P: In films, a spy satellite reads the number plate of a car. Give the satellite a mirror as large as Hubble's, 2.4 m, in an orbit 300 km up, and no trouble from the air. What is the smallest detail it can see in green light? Can it read the plate?
S: By Rayleigh's convention, $1.22\,\lambda/D = 1.22\times550\times10^{-9}/2.4 = 2.8\times10^{-7}$ rad. At 300 km that is $2.8\times10^{-7}\times3\times10^{5}\text{ m} = 8$ cm. A letter on a number plate is about that high, so the whole letter becomes one blurred dot. The satellite can see the car, and it cannot read the plate.
P: JWST (6.5 m) works at 2 µm and Hubble (2.4 m) at 0.55 µm. Which is sharper?
S: $\lambda/D$ is $3.1\times10^{-7}$ rad (63 mas) for JWST and $2.3\times10^{-7}$ (47 mas) for Hubble. Hubble, slightly. JWST was made large to keep infrared pictures roughly as sharp as Hubble's visible ones.
P: Some telescopes hold their second mirror with three vanes, spaced evenly like the arms of a Mercedes star. How many spikes do their stars have? Why do four vanes in a cross make only four?
S: Six. Each vane throws light to *both* sides, at right angles to itself, so one vane makes two spikes. Three vanes in three different directions make $3\times2 = 6$. In a cross, opposite vanes lie on one line, so their spikes fall on top of each other. There are only two directions, and $2\times2 = 4$ spikes.
P: Without computing, sketch the image of a star through an aperture that is a tall thin rectangle. Then check with `psf.py`.
S: Narrow in the aperture means wide in the image. A tall thin slit gives a spot that is short vertically and wide horizontally, crossed by dark bands at equal steps of $\lambda/\text{width}$ horizontally and $\lambda/\text{height}$ vertically. In code: `psf(((abs(x) < .1) & (abs(y) < .8)).astype(float))`.
P: A central obstruction lowers the MTF at coarse detail but slightly raises it near the limit. Explain with point pairs.
S: Blocking the centre removes many pairs of points that are close together (coarse ripples) but no pairs that span nearly the full diameter. After normalising by the total light, which has fallen, the widest pairs are a larger *share*.
:::
