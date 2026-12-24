---
id: noise
n: 9
part: Measuring
title: Signal, noise and exposure time
lede: Every count of photons is a little wrong, by an amount that you can predict. One formula turns this into an answer to the question that every observer asks: how long must I expose?
---

At the end of {@ch:detectors} we had an honest picture, and a doubt. One of its pixels holds 20 electrons more than the blank sky around it. The blank sky itself is 287 electrons per pixel, give or take 17. Is there a star in that pixel, or did chance put the 20 there? And if you cannot tell yet, how much longer must you expose?

This chapter answers both questions with one formula. It needs only two facts: how large the scatter of a count is, and how the scatters of several counts combine. We work out both. Then the formula tells us more than we asked: which stars a telescope can reach, why sharp images are worth as much as large mirrors, and when to stop exposing and look for a better place.

## Why a steady star gives an unsteady count

Take a star that shines with perfect steadiness, and a perfect detector. On average, 100 photons arrive in a second. Count them for one second, and again, and again. You get 94, 108, 101, 89. The star has not changed, and the detector has made no mistake. So where does the scatter come from?

From the light itself. A star does not send photons in step, like a machine that makes one bottle every hundredth of a second. Each photon arrives when it arrives, and knows nothing of the others. In some seconds there happen to be more of them. This is **photon noise**, and better equipment cannot remove it.

How large is it? {@ch:why} gave the rule $\sqrt N$ on trust. To see where it comes from, we first need to know what happens when two errors meet.

### Independent errors add as squares

Suppose that a measurement has two errors. The first is either +3 or −3, and the second either +4 or −4, like two coins. How far off is the sum? There are four cases, all equally likely:

| First error | Second error | Sum | Square of the sum |
|---|---|---|---|
| +3 | +4 | +7 | 49 |
| +3 | −4 | −1 | 1 |
| −3 | +4 | +1 | 1 |
| −3 | −4 | −7 | 49 |

Sometimes the errors help each other, and sometimes they nearly cancel. For a typical size, average the squares and take the root. The average is $(49+1+1+49)/4 = 25$, and its root is 5. That is less than $3+4$. But look at the squares: $3^2 + 4^2 = 25$. **The squares add, and the errors themselves do not.**

This works for errors of any size, as long as they are *independent*: knowing one tells you nothing about the other. If both coins always fell the same way, the sum would be +7 or −7 every time, and the typical error would be 7. The average of the squares is called the **variance**, and its root is the scatter that we call **noise**. So the rule says that independent variances add.

### From the squares to √N

Now cut the second into 10,000 short slots. We expect 100 photons, so each slot has a chance of 1 in 100 to contain one. Nearly every slot is empty.

What is the error of a single slot? We expect 0.01 photons in it. It holds 0, which is off by 0.01, or it holds 1, which is off by 0.99. The first happens 99 times in 100, but its square is tiny. The second happens once in 100, and its square is almost 1. So the average square is about 1/100, the same as the chance of a photon.

The slots are independent, so their squares add: 10,000 slots with 1/100 each make 100. The root of that is 10. In general, the squares add up to the expected number of photons itself, and so

> a count that should be $N$ comes out as $N$ give or take $\sqrt N$.

About two counts out of three lie within this range. The four counts at the start of this section are typical for $N = 100$.

::: math The same for any number of slots
Let there be $n$ slots, each with a chance $p$ of holding a photon. The error of one slot is $1-p$ with probability $p$, and $-p$ with probability $1-p$. Its mean square is

$$p\,(1-p)^2 + (1-p)\,p^2 = p\,(1-p).$$

The variance of the whole count is $n$ times this, $np(1-p) = N(1-p)$, with $N = np$ the expected number. Photons can arrive at any moment, so make the slots ever shorter. Then $n$ grows, $p$ goes to zero, $N$ stays the same, and the variance becomes exactly $N$. This is the **Poisson distribution**.

Coins are different, because a coin has $p=\frac12$ and not a tiny $p$. The number of heads in 100 tosses has variance $100\times\frac12\times\frac12 = 25$. So heads scatter by 5, and 100 photons by 10.
:::

### Does more light make it worse?

A count of 100 scatters by 10, and a count of 10,000 by 100. So the longer you count, the *larger* the error. Should you then count less?

{{fig walk wide | Twenty simulated stars, all equally bright, counted for longer and longer. Left: how many photons too many or too few have come in so far. The lines wander further and further from zero. Right: the same numbers as a share of the total. Now they close in.}}

Look at the left side of {@fig:walk}. Many people expect that chance evens itself out, so that a star with 50 photons too few must soon send some extra. It does not. The photons do not know that any are missing, and the excess drifts away from zero as $\sqrt N$. But the total grows as $N$, which is faster. So on the right, the *share* of the error shrinks. The early excess is never paid back. It is drowned.

| Photons expected | Scatter | Share |
|---|---|---|
| 4 | 2 | 50% |
| 100 | 10 | 10% |
| 10,000 | 100 | 1% |
| 1,000,000 | 1,000 | 0.1% |

What tells you how good a measurement is, then, is neither the light nor the noise alone. It is how many times the one is larger than the other. This is the **signal-to-noise ratio**, written S/N. If photon noise is all there is,

$$\text{S/N} = \frac{N}{\sqrt N} = \sqrt N .$$ {#eq:sqrtn}

An S/N of 10 means that the brightness is known to 1 part in 10. To make it ten times better, you need a hundred times the light. Much of telescope building is a fight against this square root.

::: cards
Q: Two independent errors are typically 3 and 4 in size. How large is the error of the sum?
A: 5, because the squares add: 9 + 16 = 25.
Q: Why does the count of photons from a perfectly steady star scatter?
A: Each photon arrives independently of the others. A count that should be N comes out as N give or take √N.
Q: You count ten times as many photons. What happens to the scatter, and to the scatter as a share of the count?
A: The scatter grows √10 ≈ 3 times. As a share of the count it becomes √10 times smaller.
Q: If photon noise dominates, how does S/N depend on the number of photons N?
A: S/N = √N.
:::

## A faint star on a bright sky

By {@eq:sqrtn}, a star that gives 100 electrons has an S/N of 10. For a faint star this is much too hopeful, because the star does not stand on a black background. The sky glows.

Draw a small circle around the star and add up everything inside. Say this gives 10,100 electrons. Then find a blank piece of sky next to it. Circles of the same size hold 10,000 there on average. The difference, 100, is the star.

How sure is that? You have subtracted the sky's *average*. You could not subtract its scatter, because nobody knows whether this circle, during this exposure, held 10,000 sky electrons or 9,900 or 10,100. The scatter of the sky is $\sqrt{10{,}000} = 100$, as large as the star. **Subtracting the sky removes its light and leaves its noise.**

Now use the rule for squares. The star's own photon noise is $\sqrt{100} = 10$, with square 100. The square for the sky is 10,000. Together that is 10,100, and the root is 100.5. So the S/N is $100/100.5$, about 1, and not 10.

{{fig overlap wide | Electrons in the circle, minus the average sky, for 400 simulated exposures without a star (grey) and 400 with one (blue). Left: S/N 1. If you measure +100, you cannot say which heap it came from. Right: the same star and sky, exposed 25 times as long. Now S/N is 5, and the heaps hardly touch.}}

{@fig:overlap} shows what that means. On the left, an empty circle often gives +100 by chance, and a circle with a star often gives nothing. On the right we expose 25 times as long. Star and sky both grow 25 times, to 2,500 and 250,000. The noise is $\sqrt{252{,}500} = 502$, so S/N is 5. As before, 25 times the light has made it $\sqrt{25} = 5$ times better.

### The formula

{@ch:detectors} named two more sources of noise. Heat frees electrons at random, so their variance is their number, as for photons. And the amplifier adds an error $r$ each time it reads a pixel. That error is already a scatter, so its square goes into the sum. Put all four together, and you have the **CCD equation**:

$$\text{S/N} = \frac{S\,t}{\sqrt{\,S\,t + n_{\text{pix}}\left(B\,t + d\,t + r^2\right)}}$$ {#eq:ccd}

The top is the signal: $S$ electrons per second from the star, times the exposure time $t$. Under the root are four variances. The first is the star's. The other three come from each of the $n_{\text{pix}}$ pixels in the circle: $B$ electrons per second from the sky, $d$ from heat, and the read noise $r$. Only $r$ is squared, because $St$, $Bt$ and $dt$ are already the squares of their noises. And only $r^2$ has no $t$, because a pixel is read once, however long the exposure.^[The formula assumes that the average sky is known exactly. In practice it is measured in a ring around the star. If the ring has as many pixels as the circle, the sky's variance counts twice. So one uses a much larger ring.]

Try it on the pixel of {@ch:detectors}. There $St = 20$, $Bt = 287$, $r = 4$, and heat plays no part. The noise is $\sqrt{20 + 287 + 16} = 18$, and S/N is 1.1. That answers the first question: the star may be there, but you cannot say so. For the second question, let $t$ grow until S/N is 5. That takes 19 times the exposure. The simulated picture was exposed for one minute, so you need about 20 minutes. Not an hour and not a year.

But why 5?

## When is a star really there?

Suppose there is no star. How often will chance alone put the count above the average by one, two or five times the noise? For large counts the answers are known, and the middle column below gives them.^[They follow from the bell-shaped "normal" distribution, which the count comes close to when $N$ is large.] They get small quickly. But a picture from a large camera has millions of places where a star could be, and each is a chance to be fooled. The last column is for 10 million places:

| Threshold | Chance at one empty place | False stars in 10 million places |
|---|---|---|
| 1 × noise | 16% | 1.6 million |
| 2 × noise | 2.3% | 230,000 |
| 3 × noise | 1 in 740 | 13,500 |
| 4 × noise | 1 in 32,000 | 320 |
| 5 × noise | 1 in 3.5 million | 3 |

Three times the noise sounds convincing, and in a single test it is. In a picture it gives you 13,500 stars that do not exist. At five times the noise there are three, among the many thousands of real ones. This is why **S/N = 5 counts as a detection** by custom. If you know in advance where to look, for example because another telescope has seen the object, 3 may be enough.

The table is too kind to real pictures. Its chances hold for random noise and nothing else. A particle hit, a hot pixel or the edge of a bright galaxy can pass any threshold. So one also asks whether the thing has the shape of a star, and whether it is in a second picture.

And a detection is not yet a good measurement. At S/N 5, the brightness is known only to one part in five, or 20%. At S/N 100 it is known to 1%.

{{widget etc | An exposure-time calculator with a picture. The bars show where the noise comes from: the share of each term under the root of the formula. | etc-p | The same star at increasing signal-to-noise. At 2 and 3 there is nothing that you would point at. At 5 there is a smudge, if you know where to look. At 30 you could measure its brightness to 3%.}}

{@fig:etc} does the sum for you and shows the result as a picture. In the live version, the star is always at the centre:

1. **Raise the star's magnitude until you would no longer bet on it.** Then read the S/N. It starts at 18 for magnitude 24. At 25.4 it is 5. Are you as strict as the astronomers?
2. **Set the magnitude to 26.** S/N is 3. Now halve the image width, to 0.35″. S/N rises to 5.8. Go back to 0.70″ and double the aperture to 16 m instead. It rises to 6.1. Twice as sharp is worth almost as much as twice as wide.
3. **Press "Hubble", with the exposure at 100 s.** S/N is only 1, and 90% of the noise is read noise. Now make the exposure ten times as long, 17 minutes. S/N becomes 7.5. That is much more than the $\sqrt{10} = 3.2$ times that you might have expected. We will see why in a moment.

::: cards
Q: You subtract the average sky from the light of a star. What have you not removed?
A: The sky's random scatter. It stays in the result and often dominates it.
Q: Write the CCD equation in words.
A: Signal divided by the root of the sum of variances: star photons, plus per pixel the sky photons, dark electrons and read noise squared.
Q: Why is only the read noise squared in the CCD equation?
A: The variance of a random count is the count itself, so the terms for star, sky and heat are already squares. Read noise is given as a scatter.
Q: Why do astronomers ask for S/N = 5, when S/N = 3 is wrong only once in 740 tries?
A: A picture has millions of places where chance can imitate a star. At 3 there would be thousands of false stars.
:::

## The calculator

The next program is {@eq:ccd} and little else. The function `counts` finds the four terms under the root. For the star and the sky it uses the photon counter from {@ch:why}, and assumes that 35% of the photons end up as electrons. `snr` divides the first term by the root of the sum. `limit` turns the question round: it tries magnitudes until it finds the one that gives the S/N you want.

{{code snr.py | An exposure-time calculator}}

Go through the first line of the output. In one minute, an 8 m telescope gets 1,655 electrons from a star of magnitude 24. The sky in the circle gives 12,217, seven times as many. Heat gives 1, and the read noise adds a variance of 155. So the noise is $\sqrt{1655 + 12217 + 1 + 155} = 118$, and S/N is $1655/118 = 14$. The next three lines show the square root at work: each time the exposure is four times longer, S/N doubles.

The last lines give the faintest star that each telescope finds in one hour. A mirror of 20 cm in a dark garden reaches magnitude 21.3. In the 1950s, the Palomar survey photographed the sky with a telescope 1.2 m wide, and its blue plates went to about magnitude 21. A modern detector and some patience make up for a mirror six times wider.

But compare the 10 m telescope with Hubble. Hubble's mirror is four times narrower and catches 17 times less light. It still finds stars more than twice as faint. How?

## Which noise is in charge?

Under the root there are four terms, and usually one of them is much larger than the others. Then you can forget the rest, and the formula becomes simple. Find out which one it is, and you know what will help.

**Read noise in charge.** This happens in short exposures, when few photons have arrived. The noise is then a fixed number, however long you expose, while the signal grows with $t$. So S/N grows in proportion to $t$: twice the time, twice the S/N. This is the bargain that Hubble got in {@fig:etc}.

**Photons in charge.** Later the photons of star and sky outnumber the squared read noise. Then the noise grows too, as $\sqrt t$, and S/N grows only as $t/\sqrt t = \sqrt t$. {@fig:regimes} shows both, one after the other.

{{fig regimes wide | S/N against exposure time for three stars. Both scales go up in factors of ten. On the left the curves climb steeply, while read noise is in charge. Then they bend, and from there every factor of ten in S/N costs a hundred times the time.}}

Where is the bend? For a faint star, it is where each pixel has collected as many sky electrons as the square of the read noise. For $r=3$ that is 9 electrons. The 8 m telescope of the listing gets 12 per second in each pixel, so it passes the bend in less than a second. Hubble has a smaller mirror, a darker sky and much smaller pixels. It gets 0.017 per second, and needs nine minutes.

This tells you how to divide a long exposure. {@ch:detectors} advised taking several shorter ones, so that particle hits can be removed. Each reading adds its $r^2$ again. That does no harm if every single exposure is well past the bend, and a lot of harm if it is not.

::: cards
Q: Read noise dominates, and you double the exposure time. What happens to S/N? And if photon noise dominates?
A: With read noise in charge it doubles. With photon noise in charge it grows by √2, about 1.4.
Q: How long must a single exposure be, at least, so that read noise does little harm?
A: Long enough for each pixel to collect many more sky electrons than the read noise squared.
Q: An observation reaches S/N 5 in one hour. How long for S/N 20?
A: 16 hours, if photon or sky noise dominates.
:::

## What to build: larger or sharper?

Now to the telescope itself. Take a faint star on a bright sky, so that the sky is in charge. In a certain time you collect 500 electrons from the star and 10,000 from the sky in the circle. S/N is $500/\sqrt{10{,}500}$, about 5. Now build a telescope with twice the diameter. What will S/N be?

{{fig doubling wide | A simulated star seen with the same exposure time. Left: a telescope of diameter D. Middle: twice the diameter, with the same blur. Right: twice the diameter, and images half as wide. The red circle is where the electrons are counted.}}

The new mirror has four times the area, so the star gives 2,000. The sky also shines on all of the mirror, so it gives 40,000. The noise doubles, the signal is four times as large, and **S/N doubles**. That is the middle of {@fig:doubling}.

In the middle picture we assumed that the air blurs the images as before. Now let the larger telescope also be sharper, as it is in space or with perfect adaptive optics. By {@ch:diffraction}, twice the diameter makes the star's image half as wide. The circle around it can shrink to a quarter of the area, and there is a quarter of the sky in it: 10,000 again. The star still gives 2,000. **The signal is four times as large and the noise has hardly changed**, so S/N is almost four times as large.

What is it worth in time? With photons in charge, S/N grows as the root of the time. So an S/N twice as good is worth four times the time, and one four times as good is worth 16 times. In general:

| Star | Noise in charge | Time to reach a given S/N |
|---|---|---|
| Bright | its own photons | $t \propto 1/D^2$ |
| Faint, blurred by air | sky | $t \propto \text{(image width)}^2/D^2$ |
| Faint, as sharp as the telescope allows | sky | $t \propto 1/D^4$ |

::: math Where the fourth power comes from
Against a bright sky, $\text{S/N}\approx S\sqrt t/\sqrt{n_{\text{pix}}B}$, where $S\propto D^2$. The sky light under the star is $n_{\text{pix}}B \propto D^2\,w^2$, for a star image of width $w$. So

$$\text{S/N} \propto \frac{D^2\sqrt t}{D\,w} = \frac{D\sqrt t}{w}\qquad\Rightarrow\qquad t\propto\frac{w^2}{D^2}.$$

With blurring by air, $w$ is fixed and $t\propto D^{-2}$. At the diffraction limit $w\propto 1/D$ and $t\propto D^{-4}$.
:::

Go from an 8 m mirror to one of 39 m, which is 4.9 times wider. With blurred images, the same star needs 24 times less time. With perfectly sharp ones it needs about 560 times less, and a night of ten hours becomes a minute. This is why {@ch:ao} called adaptive optics the case for giant telescopes. {@fig:reach} shows it for all sizes: the wider the telescope, the more it gains from sharp images.

{{fig reach wide | The faintest star that reaches S/N 5 in one hour, from the calculator. Blue: every image is 0.7″ wide. Red: images get sharper as the telescope grows, down to its diffraction limit. The red line assumes perfect correction in green light, which no telescope on the ground achieves yet.}}

The second line of the table says that what counts for a faint star is $D/w$, the diameter divided by the image width. Now we can solve the puzzle of Hubble. It has $D/w = 2.4/0.07 = 34$, and the 10 m telescope has $10/0.7 = 14$. On top of that, Hubble's sky is darker, because it is above the glowing air. Together they make up for the small mirror and more.

It also says that halving the image width is worth as much as doubling the diameter. By the rule of thumb in {@ch:limits}, a mirror twice as wide costs perhaps six times as much. Better air costs a good mountain. That is why {@ch:air} asked so much of a good site.

::: key
Before you ask for telescope time, find out which noise is in charge. Is it the star's own photons? Then you need more light. The sky? Then sharper images or a darker sky help as well. The read noise? Then make each exposure longer.
:::

::: cards
Q: You double the diameter of a telescope. The images stay equally blurred, and the sky dominates the noise. What happens to S/N?
A: It doubles. The star gives four times the electrons, and the noise of the sky doubles.
Q: How does exposure time scale with diameter for faint stars, in the seeing limit and at the diffraction limit?
A: As D⁻² with fixed seeing, and D⁻⁴ at the diffraction limit.
Q: Why can Hubble, with 2.4 m, see fainter stars than a 10 m telescope through blurring air?
A: Its images are about ten times sharper, so there is far less sky under each star, and its sky is darker.
:::

## Getting the most out of the pixels

So far we have drawn a circle around the star, without saying how large. A small circle loses starlight. A large one collects sky. Somewhere in between is the best size. For a round star image on a bright sky it can be worked out:

| Radius of the circle, in image widths | Starlight inside | S/N, compared with the best circle |
|---|---|---|
| 0.3 | 22% | 0.69 |
| 0.5 | 50% | 0.94 |
| **0.67** | **71%** | **1** |
| 1 | 94% | 0.88 |
| 1.5 | nearly all | 0.63 |

The best circle throws away 29% of the starlight. That may feel wrong. But the light at the rim is so thin that it brings in more noise than it is worth. The program uses this radius.

A circle treats its pixels in a crude way: a pixel is either in or out. Could you do better by giving each pixel a *weight*? Take the smallest possible case. A star puts 3/4 of its light in pixel A and 1/4 in pixel B. Each pixel has a noise of 10. You want the total light of the star. Here are three ways to get it:

- **Use A alone**, and divide by 3/4. The noise is divided too: $10/0.75 = 13.3$.
- **Add A and B.** You have all of the light, and the noise is $\sqrt{10^2+10^2} = 14.1$. That is worse, although you used more light.
- **Give each pixel a weight equal to its share.** Take $\frac34A + \frac14B$. A star of 100 puts 75 in A and 25 in B, so this gives $56.25 + 6.25 = 62.5$. Divide by 0.625 to get 100. The noise is $10\sqrt{0.75^2+0.25^2}/0.625 = 12.6$. That is the best of the three.

So the weak pixel does carry information, if you listen to it only a little. The general rule is: weight each pixel by the starlight you expect in it, divided by its variance. Let $P_i$ be the share of the star's light that falls in pixel $i$, $V_i$ the variance of that pixel, and $x_i$ what it shows after the sky is subtracted. The best estimate of the star's light is

$$\hat S = \frac{\sum_i P_i\,x_i/V_i}{\sum_i P_i^2/V_i}.$$ {#eq:optimal}

In our case both $V_i$ are 100 and cancel, and the lower sum is $0.75^2+0.25^2 = 0.625$. A problem at the end asks you to derive the formula. On a bright sky, its S/N is 11% better than that of the best circle, which saves almost a fifth of the exposure time, for free.

This is a **matched filter**: you look for a known shape by weighting the data with that shape. The idea will come back for spectra and for planets. The detectors of gravitational waves use it too, with the shape of a wave in place of the shape of a star.

## Where exactly is the star?

A star 1″ wide sounds like something whose place you know to about 1″. You can know it much better.

Each photon lands somewhere in the blur. If you had only one, its position would tell you the star's place with an error of about 0.42″, the scatter within a blur 1″ wide.^[For a bell-shaped image, the width at half its height is 2.355 times the scatter.] With many photons, take the average of their positions. Each has an error of its own, and the errors are independent. So the squares add: the error of the *sum* of $N$ positions is $\sqrt N$ times that of one. The average is the sum divided by $N$, so its error is $\sqrt N$ times *smaller* than that of one. {@fig:centre} shows it for three numbers of photons.

{{fig centre wide | Simulated photons from a star whose image is 1″ wide. The black cross is the true position and the red dot is the average of the photons. The blur stays as wide as before. Its centre gets clearer and clearer.}}

For an image of width $w$ that gives

$$\sigma_{\text{pos}} \approx \frac{w}{2.355\,\sqrt N}\approx\frac{w}{2.355\times\text{S/N}} .$$ {#eq:centroid}

With 10,000 photons the error is $0.42''/100$, about 4 milliarcseconds. That is 240 times finer than the blur.^[The first form holds when the star's own photons dominate the noise. On a bright sky the error is about 1.4 times larger than the second form says.]

Does this break the rule of {@ch:diffraction}, that a telescope cannot show anything finer than $\lambda/D$? No, because it is another question. Here you know that there is *one* star, and ask where it is. Resolution asks whether there are one or two. Two stars close together still melt into one blob, and its centre tells you neither place.

What are such positions good for? As the Earth goes round the Sun, we look at the stars from changing places, and near stars shift a little against far ones. The size of the shift gives the distance. The Gaia satellite measured such shifts for more than a billion stars. For the brighter ones the typical error is 20 to 30 *micro*arcseconds. That is the angle of a golf ball on the Moon.

::: cards
Q: Why should the circle around a faint star not contain all of its light?
A: The outer part has little starlight and much sky, so it adds more noise than signal. The best radius is about 0.67 times the image width.
Q: How should pixels be weighted to measure a faint star best?
A: By the share of starlight expected in each pixel, divided by its variance. This is a matched filter.
Q: How well can you locate the centre of a star image of width w with signal-to-noise ratio q?
A: About w / (2.355 q).
:::

## How fast can you survey the sky?

Some questions need the whole sky and not one deep picture. How many asteroids come near the Earth? Which stars exploded this week? Then it matters how much sky you can cover in an hour, down to a given brightness.

The Rubin Observatory in Chile was built for this. Its mirror collects light like one of 6.4 m, and its camera sees 9.6 square degrees at once, the area of about 45 full Moons. Its main survey covers 18,000 square degrees. That is $18{,}000/9.6 = 1{,}875$ fields. At 30 seconds each, one pass takes 16 hours of exposure, or a few nights with the time for moving the telescope.

What if you did the same with the Subaru telescope in Hawaii? Its mirror is larger, so it needs only about 22 seconds for the same depth. But its camera HSC sees 1.77 square degrees, so it needs over 10,000 fields. One pass takes about 61 hours, four times as long. The larger mirror loses to the wider view.

The number of fields goes as one over the field of view $\Omega$, and the time for each as one over the collecting area $A$. So the speed of a survey goes as the product $A\,\Omega$. This is the **étendue** of {@ch:rays}.

{{fig etendue wide | The étendue of some imagers, in square metres times square degrees. Blue is on the ground, red is in space. The bars start at a small number and go up in factors of ten.}}

In {@fig:etendue} the cameras in space come last. That does not make them slow for every purpose. The comparison holds for telescopes with the same sharpness and the same sky, and we have just seen how much Hubble gains from both.

### Adding up the passes

Rubin began its ten-year survey in June 2026. It comes back to every point about 800 times. Comparing two passes shows what has changed. *Adding* passes shows what is too faint for any one of them.

How much fainter? The 800 are divided among six colour filters, and a red one called $r$ gets about 184. By the square-root rule, 184 passes together are $\sqrt{184} = 13.6$ times better than one, which is 2.8 magnitudes. A single pass is designed to reach magnitude 24.7, so the sum should reach 27.5. That is the goal that the survey's own designers give. {@fig:stack} shows what such a sum does for a picture.

{{fig stack wide | Adding frames of a faint simulated M51. The noise falls as the square root of the number of frames. So each panel has three times less noise than the one before, and costs ten times as much.}}

Can you go on like this for ever? The square root is slow, but it never stops. Something else does. It works for *random* errors, which differ from frame to frame. An error that is the same in every frame is not reduced at all. Suppose the flat field of {@ch:detectors} leaves an error of 0.1% of the sky. A star that is 1% as bright as the sky under it can then never be measured better than to 10%, not even in a year. In long exposures, this is the wall that observers hit. To push it back, they move the telescope a little between exposures, so that the star falls on other pixels each time. The error becomes random, and the square root works again.

::: cards
Q: What does étendue measure for a survey telescope?
A: Collecting area times field of view: how much sky it can cover to a given depth per unit of time.
Q: Which kind of error does not shrink when you add more frames?
A: One that is the same in every frame, such as an error in the flat field. Moving the telescope between frames makes it random.
:::

## Every photon counted alike

You can now say whether a star is there, how bright it is, where it stands, and how sure you are of each. For all that, we treated every photon in the same way. A chip does not see colour, and we added up whatever came.

So think of what we do not know. What is the star made of? How hot is it? Does it move towards us or away? None of this is in the number of photons. It is in their wavelengths. To read it, you have to spread the light out by colour before it reaches the chip, and then the photons of one star are shared among thousands of pixels. You have seen in this chapter what that will cost. {@ch:spectra} shows why it is worth it.

::: problems
P: The sky is 21.8 mag per square arcsecond. Within a circle of radius 0.47″ (for 0.7″ seeing), how much brighter is the sky than a star of magnitude 27?
S: The circle's area is 0.69 arcsec², so it holds a sky of magnitude $21.8 - 2.5\log_{10}0.69 = 22.2$. The difference of 4.8 magnitudes is a factor of 83. The star adds about 1% to the light that is already there. By the listing, an 8 m telescope still finds it within an hour.
P: You expose for 10 minutes and get S/N 2.5. How long would a single exposure have to be for S/N 5, if the sky is in charge? And if the read noise is?
S: With the sky in charge, S/N grows as $\sqrt t$, so twice the S/N needs four times the time: 40 minutes. With read noise in charge it grows as $t$, so 20 minutes are enough. (In a single exposure of 20 minutes. Two of 10 minutes, added up, have two read noises and give only $2.5\sqrt2 = 3.5$.)
P: A camera takes a picture of a blank field with 50 million independent places. How many false stars do you expect above 4 times the noise, and above 5? You take a second picture and keep only what is above 4 in both, at the same place. How many false ones are left?
S: Above 4: $50\times10^6/32{,}000 \approx 1{,}600$. Above 5: $50/3.5 \approx 14$. In both pictures by chance: $50\times10^6/32{,}000^2 = 0.05$, so most likely none. This is true only for random noise. A hot pixel would be in both.
P: A planet crossing its star dims it by 0.01%. How many photons are needed to see that at S/N 5? How long does that take on a 1 m space telescope for a star of magnitude 10, at 50% efficiency?
S: The dimming must be 5 times the noise. As a share of the light it is $10^{-4}$, and the noise is $1/\sqrt N$. So $\sqrt N\times10^{-4} = 5$ and $N = 2.5\times10^9$. By {@eq:photons} the star gives $8.8\times10^9\times10^{-4}\times0.785\times0.5 = 3.5\times10^5$ per second in the V band. That is 7,200 s, or two hours. This is why Kepler (0.95 m) could find planets the size of Earth, using a much wider band.
P: Derive {@eq:optimal} by minimising $\chi^2 = \sum_i (x_i - S P_i)^2/V_i$.
S: Each term compares what a pixel shows with what a star of brightness $S$ should put there, in units of the noise. The best $S$ makes the sum smallest. Set the derivative to zero: $-2\sum_i P_i(x_i - SP_i)/V_i = 0$. So $\sum_i P_ix_i/V_i = S\sum_i P_i^2/V_i$. Solve for $S$.
P: Doubling the exposure costs time $t$. Doubling the mirror's diameter costs perhaps 6 times the money ({@ch:limits}). When is each better?
S: For one target, exposure is cheap. For a telescope busy for 30 years, a doubled mirror does 4 to 16 times as much science for 6 times the capital, and does things that no exposure can, such as resolving detail and catching brief events.
:::
