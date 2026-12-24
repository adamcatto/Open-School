---
id: arrays
n: 12
part: The frontier
title: Telescopes made of pieces
lede: You do not need the whole mirror. Two small telescopes measure one ripple of the sky exactly as a giant would, and with enough pairs you can build a telescope the size of the Earth.
---

A radio dish is easy to make smooth enough, and it records the wave itself, with its phase. Yet it sees worse than your eye, because its waves are so long ({@ch:spectrum}). To see details of 1″ in waves of 21 cm, {@eq:lamd} asks for a dish 43 km wide. Nobody will build it. Is there another way to get its sharpness?

There is, and it follows from something we found in {@ch:diffraction}. A picture is a sum of ripples, and a mirror measures each ripple with *pairs of points*: two points a distance $b$ apart measure the ripple whose stripes are $\lambda/b$ apart. The rest of the mirror is not needed for that ripple. So **keep some pieces of the giant mirror, spread them over the same distance, and leave out the rest**. This is an **interferometer**, or an **array**.

It works, but it raises four questions, and this chapter takes them in turn. What exactly does one pair of telescopes measure? How do you get from pairs to a picture? What do you do about the ripples that no pair has measured? And how can it work through air that shakes every wave?

## What two telescopes measure

In a mirror, the light from two points meets at the focus. Two separate dishes have no common focus, so we have to bring their signals together ourselves. A radio dish turns the wave into a voltage that swings as the wave does, and a cable can carry that anywhere.

{{fig fringes wide | Left: light from a star reaches one telescope later than the other, by the extra path B sin θ. Right: what the pair reports for a star at different places in the sky, for telescopes 1 km apart and waves of 6 cm. Blue is positive, red is negative.}}

Look at the left side of {@fig:fringes}. The distance $B$ between the telescopes is called the **baseline**. When the star is not straight above it, one signal comes late, because its light has the extra path $B\sin\theta$ to travel. How late it is, counted in wavelengths, depends on where the star is. So if we can measure the delay, we learn something about the star's position.

### Multiply, then average

How do you find out whether two swings keep step? Adding them, as a mirror does, would work. Radio astronomers do something cleaner: they **multiply** the two voltages at every moment, and take the average.

{{fig product wide | Top: the voltages from two telescopes (blue and green). Bottom: their product at each moment, and its average (red dashes).}}

- **In step**, both are positive together and negative together. Minus times minus is plus, so the product is never negative. Its average is ½.
- **Half a wave late**, one is always positive when the other is negative. The average is −½.
- **A quarter wave late**, the product is positive as often as it is negative. The average is 0.

So the average says how well the two waves keep step. This operation is called **correlation**.

Why is it better than adding? Because of the noise. Each receiver hisses, and its hiss is usually far stronger than the source, as {@eq:radiometer} assumed. But the hiss of one receiver knows nothing of the hiss of the other. Their product is positive as often as negative, and it averages away. Only what *both* telescopes have received is left: the sky.

### Stripes on the sky

Now try it with numbers. Put two dishes 1 km apart, and use waves of 6 cm. For a star straight above the baseline, the signals are in step, and the average is positive. Move the star sideways until the extra path is 3 cm. The signals are half a wave apart, and the average is negative. At 6 cm of extra path they are in step again. How far has the star moved by then? By an angle of $6\text{ cm}/1\text{ km} = 6\times10^{-5}$ radians, or 12.4″.

The right side of {@fig:fringes} shows the result for every position. It is as if the pair had painted stripes on the sky, in turn positive and negative. Their spacing is

$$\Delta\theta = \frac{\lambda}{B}.$$ {#eq:fringe}

Compare this with one of the two dishes alone. If it is 25 m wide, its beam is about $\lambda/D$ = 500″ wide, and it cannot tell where in the beam the star is. The pair divides the same beam into stripes 40 times finer. Nothing about the dishes has improved. **Their distance has taken the place of their diameter.**

There is a price. The pair cannot tell you *which* stripe the star is on, since every blue stripe gives the same answer. One pair alone gives no picture. Keep that in mind, because the rest of the chapter depends on it.

::: cards
Q: Two voltages are multiplied and averaged. What do you get when they are in step, half a wave apart, and a quarter wave apart?
A: A positive average, a negative one, and zero.
Q: Why does an interferometer multiply the signals of two telescopes?
A: The average product shows how well the waves keep step, and the noise of the two receivers, which is independent, averages away.
Q: Two telescopes are a distance B apart. How far apart are the stripes they lay on the sky?
A: λ/B. A longer baseline makes finer stripes.
:::

## Measure a star without seeing it

A star so far was a point. What happens when the source has some width? Every bit of it lies on some stripe, and gives its own positive or negative contribution. Different bits of the source shine independently, so their contributions simply add up ({@ch:diffraction}).

If the source is much narrower than a stripe, all of it lies on the same stripe, and the pair answers at full strength. Now think of a bar of light that is exactly one full stripe wide, from one blue middle to the next. For every bit on blue there is a bit on red. The sum is zero, wherever the bar lies. The source is as bright as ever, and the pair reports nothing.

So there is a useful quantity between those two cases: the strongest answer that the pair can give for this source, as a share of what it would give if all the light came from one point. This is called the **visibility**, or the strength of the fringes. It is 1 for a point and 0 when the source cancels itself.

{{widget pair | A source under the stripes of one pair of telescopes. Start by moving the first slider until the arrow on the right disappears. | pair-p | A round star under the stripes of one pair, for three baselines. Blue parts count as positive, red ones as negative. When the telescopes are far enough apart, blue and red cancel. The bars show the strength of the fringes.}}

In {@fig:pair} the source is a round star. As the telescopes move apart, the stripes get finer, and more and more of the star turns red. The fringes vanish when

$$B = 1.22\,\frac{\lambda}{\text{size}}.$$ {#eq:starsize}

The 1.22 is the same as in the image of a star, and for the same reason: near its left and right edges a disc is short and brings less light than a square would, so it has to be a little wider before it cancels.

Read this formula from right to left, and you have a way to measure a star. **Move the telescopes apart until the fringes vanish. The distance tells you the size.** No picture is needed.

Albert Michelson and Francis Pease did this on 13 December 1920, with visible light. They laid a beam 6 m long across the top of the 2.5 m Hooker telescope, with small mirrors on it that they could move apart. The light from two of them met in the telescope and made fringes. For Betelgeuse the fringes were gone when the mirrors stood 121 inches apart, which is 3.07 m. With a wavelength of 575 nm,

$$\text{size} = 1.22\times\frac{575\times10^{-9}\text{ m}}{3.07\text{ m}} = 2.28\times10^{-7}\text{ rad} = 0.047''.$$

It was the first size ever measured for a star other than the Sun. (Later values lie between 0.042″ and 0.056″. The star has no sharp edge, and looks different at each wavelength.)

A careful reader will object: perhaps the fringes were missing because the instrument was out of order. Michelson and Pease thought so too. That night they pointed the same mirrors at other stars, which are smaller on the sky, and there the fringes were seen.

The 2.5 m telescope itself could not have done it. By {@eq:rule} it makes any star at least 0.05″ wide, and the air makes it far wider. The fringes trembled in the air as well, but one could still see whether they were there.

### One arrow

If you have the live version of {@fig:pair}, move the source sideways. The strength does not change. What changes is the direction of the arrow on the right. The pair measures two things at once:

- **the strength**, which says how much of this ripple there is in the source;
- **the phase**, which says where its bright stripes lie. Move the source by a quarter of a stripe, and the arrow makes a quarter turn.

Those are exactly the two things that describe a ripple, as in {@ch:diffraction}. In practice you multiply twice, once with the signals as they are and once with one of them delayed by a quarter of a wave. The first average gives the arrow's part to the right, and the second gives its part upwards.

::: math The visibility is a Fourier transform
Take a small patch of sky with brightness $I(\mathbf s)$, where $\mathbf s = (l,m)$ is a small angle from the centre. Its wave reaches the two telescopes with a phase difference $2\pi\,\mathbf b\cdot\mathbf s/\lambda$, where $\mathbf b$ is the baseline. Multiply the two voltages and average over time. Waves from different patches have random relative phase, so their cross terms average to zero, and only the sum of single patches is left:

$$V(u,v) = \iint I(l,m)\,\e^{-2\pi\i(ul+vm)}\,\dd l\,\dd m, \qquad (u,v) = \mathbf b/\lambda .$$

This is the **van Cittert–Zernike theorem**. Each pair of telescopes, at each moment, measures *one number of the Fourier transform of the sky*, at a point given by the separation of the pair in wavelengths. It is a complex number, so it has a size and a phase. Here $V$ is not yet divided by the total brightness $V(0,0)$. The strength of the fringes is $|V(u,v)|/V(0,0)$.
:::

::: key
One pair of telescopes does not take a picture. It measures one ripple of the picture: its strength and its position. A long baseline measures a fine ripple, a short one a coarse ripple.
:::

### Read a shape from the fringes

Measure the strength at many baselines, and you learn more than the size. Different shapes leave different signatures.

{{fig signatures wide | Fringe strength against baseline for four sources. A disc has its first zero at 1.22. Two stars go all the way back up. A ring has high side bumps. A soft blob fades and never returns. Remember the ring: you will meet it in the next chapter.}}

Try to explain the second curve of {@fig:signatures} before you read on. Two equal stars cancel when they are half a stripe apart, because whatever one of them gives, the other gives the opposite. That is at 0.5. Make the stripes twice as fine, and the stars are a whole stripe apart. Both lie on the same colour, and the strength is back at 1. A soft blob does not come back like this. It has no edge and no second bright place, so nothing in it can match fine stripes.

::: cards
Q: What does it mean if fringes vanish as the baseline grows?
A: The source is resolved: it is about as wide as the stripe spacing λ/B, and its parts cancel.
Q: For a uniform disc, at which baseline do the fringes first vanish?
A: At 1.22 λ divided by the angular size of the disc.
Q: What single quantity does one pair of telescopes measure at one moment?
A: One arrow (strength and phase): the value of the Fourier transform of the sky's brightness at (u,v) = baseline/λ.
Q: You move a source sideways without changing it. What happens to the strength and to the phase of its fringes?
A: The strength stays. The phase turns, by a full turn for each stripe that the source moves.
:::

## From pairs to a picture

One pair gives one ripple. A picture needs many, so we need many pairs. They come cheaper than you might think. Each of $N$ telescopes can be paired with the $N-1$ others, and this counts every pair twice, so there are

$$\frac{N(N-1)}{2}$$ {#eq:baselines}

pairs. Two telescopes make 1, three make 3, six make 15. The **Very Large Array** (VLA) in New Mexico has 27 dishes, each 25 m wide, and they make 351 pairs. All of them work at the same time, because a voltage can be copied and used in many pairs. (Light from a mirror cannot, as we will see.)

To keep track of so many ripples, draw a map of them. For each pair, draw its baseline as an arrow from the centre of the map, measured in wavelengths, and put a dot at its tip. Then the *distance* of the dot from the centre is the fineness of the ripple, and its *direction* is the direction in which the stripes follow each other. The two coordinates of this map are called $u$ and $v$, and the map is the **$(u,v)$ plane**. Each pair has two dots on opposite sides, since the baseline from A to B is as good as the one from B to A.

{{fig buildup wide | Top: arrays of 2, 3, 6 and 27 telescopes. Middle: the map of the ripples that they measure. Bottom: the picture you get of a single star, by adding up those ripples. In these pictures dark means bright.}}

Now build a picture by adding up the ripples that were measured. {@fig:buildup} does it for the simplest sky, one star in the middle.

- **2 telescopes** give one ripple. All we know is that the star is on one of the stripes.
- **3 telescopes** give three ripples in different directions. They agree at the star, and also at many other places. The picture shows a lattice of false stars.
- **6 telescopes** give 15 ripples. They still all agree at the true place, but hardly anywhere else.
- **27 telescopes** give 351. One star is left, with a faint six-armed pattern around it.

So a picture appears because all ripples have a bright stripe *at the star*, while everywhere else some are bright and others dark, and they cancel. That is the chain of arrows of {@ch:diffraction} again, now with one arrow for each pair.

How sharp is it? The finest ripple comes from the longest baseline, so the star's image is about $\lambda/B_{\max}$ wide. For the VLA the longest baseline is 36 km, and at 6 cm that gives 0.34″. At this wavelength a single dish of 25 m sees 500″.

### Let the Earth do the work

With the telescopes fixed to the ground, it seems that we are stuck with 351 ripples. But they are fixed to a ground that turns. Imagine that you sit on the source and look down at the Earth. The array turns as you watch. A baseline that pointed one way at noon points another way at four o'clock, and at some hours you see it at a slant, so it looks shorter. What counts is the baseline *as the source sees it*, because that decides the extra path.

{{fig turning wide | One baseline that runs from west to east, as the source sees it during 12 hours. Each dot is the ripple that it measures at that hour, counted from the moment when the source is highest. The pale half is the same baseline read from its other end.}}

For a source above the pole ({@fig:turning}, left) the baseline turns in a circle. In twelve hours it makes half a turn, and the opposite dots fill in the other half. For a source above the equator the array is seen edge-on, so the baseline never turns. It only seems to get shorter and longer.

So one pair measures a whole arc of ripples, if you wait. The only condition is that the source must not change in the meantime. This is **Earth-rotation synthesis**. Martin Ryle developed it at Cambridge with a few small telescopes that could be moved along a line of up to 5 km, and shared the Nobel Prize for it in 1974.

{{widget array | Place your own telescopes. Drag the dots on the left. Watch how gaps in the ripples (second panel) turn into false patterns in the image (third), and let the Earth turn to fill them. | array-p | A simulated Very Large Array observing a radio galaxy: a bright core with two thin jets and two faint clouds. Top: a snapshot. Bottom: eight hours, as the Earth turns. The beam is what a single point source would look like.}}

In the live version of {@fig:array}, try this:

1. **Choose "Two dishes" and set the hours and the CLEAN steps to 0.** The image is nothing but stripes. This is all that one pair can say.
2. **Choose "Y of 9", still at 0 hours.** Now 36 ripples are measured, about 1% of the map. The bright core stands out, and the rest is a mess. Raise the CLEAN steps to 300, a method explained in the next section. The jets still do not appear.
3. **Set the CLEAN steps back to 0 and raise the hours to 12.** The arcs fill 29% of the map, and the galaxy appears, with its two jets and two clouds. No dish was added. The strongest false pattern has dropped from 74% of the core's brightness to 7%.
4. **Now raise the CLEAN steps to 300** and watch most of the remaining false pattern go.

On paper, compare the two rows of {@fig:array}. In the snapshot the jets are lost among false patterns. After eight hours, the same 27 dishes show them.

::: cards
Q: How many pairs do N telescopes make, and how many has the VLA with 27?
A: N(N−1)/2, so 351.
Q: What do the distance and the direction of a dot in the (u,v) plane tell you?
A: The distance is the fineness of the ripple measured. The direction is the one in which its stripes follow each other.
Q: What sets the sharpness of an array?
A: Its longest baseline: about λ/B_max.
Q: How does the Earth's rotation help an interferometer?
A: It turns and foreshortens each baseline as seen from the source, so each pair measures a whole arc of (u,v) points.
:::

## Ripples nobody measured

Even after eight hours, the map has holes. In the program below, 55% of the map is filled. What should we put in the rest?

The data cannot tell. Think of two telescopes and a sky with some ripple that they do not measure. Make that ripple stronger, or remove it. Their answer stays the same to the last digit. So there are always many skies that agree perfectly with the data, and they differ in the ripples that nobody measured.

The simplest choice is to write zero for every missing ripple and add up the others. The result is called the **dirty image**. It has a property that will save us. If the sky is a single star, the dirty image is the pattern at the bottom of {@fig:buildup}, which depends only on where the telescopes stood. We can compute it exactly. It is called the **dirty beam**, and it plays the part that the PSF plays for a mirror. If the sky has many stars, each one brings a copy of this pattern, at its own place and with its own brightness. In the language of {@ch:diffraction}, the dirty image is the sky *convolved* with the dirty beam. The bright patterns away from its middle are the **sidelobes**.

But zero is a choice as well, and a poor one. The sky has no reason to lack just the ripples that we failed to measure. To do better we need to know something about the sky that is not in the data. The first and most famous idea is this: **the sky is mostly empty, with a few points of light in it.**

### Clean by hand

Here is a small case that you can do in your head. The sky is a line with 13 places. The dirty beam of our array is 1 in the middle and has two sidelobes of ½, three places to the left and to the right. The dirty image is the left side of {@fig:cleanhand}. Where are the stars?

{{fig cleanhand wide | Left: a dirty image on a line. Middle: the highest peak has been taken out, with its sidelobes. Right: the next one, too. The red pins are the stars that were found, and nothing else is left.}}

You might pick the three highest bars: 10, 5 and 5. Two of these are false. Do it step by step.

1. The highest bar is 10, at place 4. If a star of 10 stands there, it must also have made sidelobes of 5 at places 1 and 7. Take all three away. The two bars of 5 are gone.
2. The highest bar is now 4, at place 9. A star of 4 also makes 2 at places 6 and 12. Take them away.
3. Nothing is left. The sky has two stars, of 10 and 4.

The star of 4 was *lower* than the false peaks, and we found it because we knew exactly what the bright star does elsewhere. This method is called CLEAN.

In real images there is one more difficulty. Suppose that the same two stars stand at places 4 and 7, three apart. Each now lies on a sidelobe of the other. The first bar is $10 + 2 = 12$, and the second is $4 + 5 = 9$. If you take away a full star of 12, you have taken too much, and the second star comes out too faint. The cure is to take only a small part of the peak each time, and look again. Little by little the first bar goes down, and drags the second down half as fast. When the first star has given up 6, both bars stand at 6. From there on they take turns, each gives up 4 more, and nothing is left: 10 and 4 again.

::: algo CLEAN (Jan Högbom, 1974)
1. Find the brightest pixel of the dirty image.
2. Subtract 10% of its brightness, in the shape of the dirty beam, centred there. Note the position and the amount.
3. Repeat until only noise is left.
4. Draw every noted point as a neat, smooth spot of the natural width, and add what remains.
:::

Step 4 is a matter of honesty. The list of points is sharper than anything the array has measured, so it is blurred to $\lambda/B_{\max}$ again. And whatever could not be explained by points stays in the picture, where everyone can see it.

{{code clean.py | An interferometer, from antennas to a clean image}}

The program contains the whole chapter so far. `tracks` finds the baselines as the source sees them. `grid_uv` marks the ripples that were measured. `observe` gives the dirty image and the dirty beam, and `clean` is the recipe above, in seven lines.

Read the two lines of the output. The snapshot measures 1.1% of the ripples, and its worst sidelobe is 43% as bright as the star that makes it. After eight hours, 55.5% are measured, and the worst sidelobe is 2%. The last numbers show how uneven the image is before CLEAN and what remains after it. For the snapshot this falls from 0.072 to 0.005. But the jets are still not there: compare the top right picture of {@fig:array} on paper, or the second task in the live version. CLEAN has explained the data with a set of points, and they are the wrong points. **CLEAN cannot replace data that are missing.**

CLEAN was invented by a radio astronomer for practical reasons. Nearly twenty years later, mathematicians studied the same idea in general under the name *matching pursuit*. Another way is to write the assumption down openly, for example that the sky is smooth and never negative, and to look for the picture that fits both the data and the assumption best. The next chapter does that.

::: cards
Q: Why can the data not say which picture of the sky is the right one?
A: Ripples that no pair measured can have any strength without changing the data.
Q: What are the dirty image and the dirty beam?
A: The dirty image is the sum of the measured ripples, with zeros for the missing ones. The dirty beam is the dirty image of a single star. The dirty image is the sky convolved with the dirty beam.
Q: What does CLEAN assume, and what does it do?
A: That the sky is a collection of points. It repeatedly finds the peak and subtracts a part of it, in the shape of the dirty beam.
Q: Why does CLEAN subtract only about 10% of a peak at a time?
A: The peak may contain sidelobes of other sources. Taking all of it at once would take too much.
:::

## What an array cannot see

It is tempting to think that an array 36 km wide does whatever a dish 36 km wide would do. It has the same sharpness. In two other ways it falls far short.

**It catches little light.** The 27 dishes together have the area of one dish 130 m wide. A full dish of 36 km would have almost 80,000 times more. So an array sees fine detail in bright things, and it does not see especially faint things.

**It misses what is large and smooth.** A wide, even glow is made of coarse ripples, and coarse ripples need *short* baselines. Think of the stripes. If a glow covers many of them, blue and red cancel almost perfectly on every pair, and the array reports nothing. In its widest layout the VLA has no pair closer than 680 m. At 6 cm the stripes of that pair are 18″ apart, and a smooth cloud much larger than that disappears.

{{fig missing wide | A simulated sky of three small sources on a wide glow. Middle: what an array sees that has only long baselines. The small sources are sharp, and the glow is gone. Right: with short baselines added, it is back.}}

Nothing in the middle picture of {@fig:missing} tells you that a glow is missing. (The faint rings around the small sources come from the gaps in the map.) That is why the dishes of the VLA stand on rails. Every few months they are moved, between a layout 36 km wide for sharp pictures and one only 1 km wide for smooth, faint clouds. The pictures can then be combined. Yet two dishes can never be closer than their own width. The very coarsest ripples have to come from a single large dish. When you see a radio picture, ask not only how sharp it is, but also how large a thing it could have shown.

::: cards
Q: Why does an interferometer miss smooth, extended emission?
A: That is made of coarse ripples, which only short baselines measure.
Q: An array is 36 km wide. In what way is it like a dish of 36 km, and in what way not?
A: It is as sharp. But it collects only the light that falls on its small dishes, and it lacks the ripples that no pair measures.
:::

## Beat the air with triangles

We have treated each measured arrow as if it could be trusted. But the air above each telescope delays the wave by an amount that nobody knows ({@ch:air}), and so do cables and electronics. How bad is that? An extra delay of 1 mm turns the arrow by 6° for waves of 6 cm, which hardly matters. For waves of 1.3 mm it is 277°, three quarters of a turn, and for visible light it is thousands of turns.

The strength of the fringes survives, as it did for Michelson. The phase is ruined, and with it the information about *where* everything is. In long radio waves the delay changes slowly, so you can look at a known point source nearby every few minutes and correct for it. In millimetre waves the phase keeps for some seconds, and in visible light for a few thousandths of a second. Is it lost?

Not all of it, because of a simple fact: the errors belong to the *telescopes*, and the phases belong to the *pairs*. The VLA has 351 phases and only 27 unknown errors.

Take three telescopes. Suppose that the true phases of the three pairs are 40°, −70° and 50°, and the air adds 100° at telescope 1, −30° at telescope 2 and 60° at telescope 3. Each pair measures its true phase, plus the error of its first telescope, minus that of its second:

| Pair | True phase | First error | Second error | Measured |
|---|---|---|---|---|
| 1 to 2 | 40° | +100° | −(−30°) | 170° |
| 2 to 3 | −70° | −30° | −60° | −160° |
| 3 to 1 | 50° | +60° | −100° | 10° |
| **Sum** | **20°** | | | **20°** |

Every single phase is wrong by 90° or more except the last, which is wrong by 40°. But the sums agree. Going round the triangle, you meet each telescope twice: once as the first of a pair, and once as the second. So each error is added once and subtracted once. In symbols, with $\phi$ for the true phases and $e$ for the errors,

$$\begin{aligned}&(\phi_{12} + e_1 - e_2) + (\phi_{23} + e_2 - e_3) + (\phi_{31} + e_3 - e_1)\\ &\qquad = \phi_{12}+\phi_{23}+\phi_{31}.\end{aligned}$$ {#eq:closure}

This sum is called the **closure phase**. It belongs to the sky alone, whatever the air does.

{{fig closure wide | Left: three telescopes with unknown errors e. Right: the phase on each side of the triangle wanders at random, and the sum does not move.}}

Roger Jennison invented this in the 1950s for radio telescopes whose delays were not known.

What does a closure phase tell you? For a single star it is always zero. Wherever the star is, the arrows of the three pairs turn by amounts that cancel round the triangle, just as the errors do. That has two consequences. A closure phase cannot tell you where in the sky the source is, since a shift of the whole picture looks the same as an error of the telescopes. But if it is *not* zero, the source is more than a point. For any source that looks the same when you turn it by half a turn, it is 0° or 180°. Any other value, such as the 20° above, proves that the source is lopsided.

### How much is saved?

With three telescopes you have three phases, and one closure phase. Two thirds are lost. With more telescopes it gets better quickly. For $N$ telescopes, of the $N(N-1)/2$ phases, $N-1$ are used up by the unknown errors.^[Not $N$, because the same error added to all telescopes changes no difference between them.] What remains is

$$\frac{(N-1)(N-2)}{2},$$ {#eq:triangles}

a share of $(N-2)/N$ of all the phases:

| Telescopes | Phases | Saved | Share |
|---|---|---|---|
| 3 | 3 | 1 | 33% |
| 7 | 21 | 15 | 71% |
| 27 | 351 | 325 | 93% |

::: cards
Q: Why is closure phase immune to the atmosphere?
A: Errors belong to individual telescopes; round a triangle each appears once with + and once with −, and cancels.
Q: What is the closure phase of a single point source, and what does it say about its position?
A: Zero, wherever the source is. Closure phases know nothing about the position of the whole picture.
Q: With N telescopes, which share of the phase information do closure phases save?
A: (N−2)/N: a third with 3 telescopes, 93% with 27.
:::

## Without a cable

How far apart can the telescopes stand? Longer baselines give finer stripes, and nothing in our argument sets a limit. Only the cable does. But a radio telescope records a voltage, and a voltage can be stored. So write it to a disk at each telescope, together with the time from an atomic clock. Later, bring the disks to one place and multiply the recordings there. If a clock is slightly off, this is one more unknown delay at one telescope, and it cancels round a triangle like the others.

This is **very long baseline interferometry**, or VLBI. The telescopes can stand on different continents. The baselines are then as long as the Earth is wide.

### Why light is harder

Could you do the same with visible light, and combine telescopes in Chile and Hawaii? Nobody can so far, and the reason goes deeper than slow electronics.

To record a wave with its phase, you have to amplify it. Quantum physics demands that such an amplifier adds noise of its own, about as much as one photon for each sample. Is that much? In radio it is not. A good receiver at 6 cm already hisses like a body at 25 K, which is worth about a hundred photons in each sample. One more changes nothing.

A photon of green light carries 100,000 times as much energy as one at 6 cm. So for the same energy there are 100,000 times fewer of them, and most samples contain none. Even if you looked straight at the surface of the Sun, you would find one green photon in about 90 samples. The added noise of one in *every* sample would drown any star.^[In the units of {@eq:radiometer}, one photon per sample is a temperature of $hc/(\lambda k)$, where $k$ is Boltzmann's constant. That is 0.24 K at 6 cm and 26,000 K in green light. The Sun's surface has 5,800 K.]

So the light itself has to be brought together, before it is detected. That has two costs. Light cannot be copied, so the photons have to be shared among the pairs. And the two ways must be equally long, to within a few wavelengths. Starlight is a mixture of colours, and each colour has its own spacing of stripes. Only where the two ways are equal do the bright stripes of all colours lie on top of each other. Away from there, the stripes wash out.

But the star moves across the sky. Take two telescopes 100 m apart and a star 30° from straight up. One beam has 50 m further to go, and the Earth's rotation changes this by up to 6 mm each second. So the beams run through tunnels to a hall where mirrors ride on rails. They add the missing path and follow the star. In the CHARA array in California, with six telescopes up to 331 m apart, these carts keep to their course within 12 billionths of a metre.

Is it worth the trouble? The four 8 m telescopes of the VLT in Chile can be joined up to 130 m apart. At 2.2 µm this gives stripes 3.5 thousandths of an arcsecond apart. With an instrument called GRAVITY, astronomers followed a star on its 16-year orbit round the black hole in the centre of our galaxy. They measured its position to about 65 *millionths* of an arcsecond, far finer than the stripes, because the centre of a strong signal can be found much more closely than its width ({@ch:noise}). The orbit does not quite close. It turns by a fifth of a degree each time round, just as Einstein's theory of gravity predicts.

::: cards
Q: How can radio telescopes on different continents work as one?
A: Each records its voltage with the time from an atomic clock. The recordings are multiplied later.
Q: Why can visible light not be recorded with its phase and combined later, as radio waves are?
A: An amplifier that keeps the phase adds noise of about one photon per sample. A radio receiver has many photons in each sample anyway. Visible starlight brings far less than one.
Q: Why must the paths of the two beams be equal in an optical interferometer?
A: Each colour has its own stripe spacing. Only at equal paths do the bright stripes of all colours coincide.
:::

## The longest baseline on Earth

Put everything together and ask for the sharpest picture that can be made from the ground. Take the longest baseline there is, the width of the Earth, 12,700 km. Take the shortest radio waves that still get through dry air on high mountains, about 1.3 mm. The stripes are

$$\frac{1.3\times10^{-3}\text{ m}}{1.27\times10^{7}\text{ m}} = 1.0\times10^{-10}\text{ rad} = 21\text{ millionths of an arcsecond}$$

apart. There is something in the sky of just the right size to look at. The black hole in the galaxy M87 should be surrounded by a ring of light about 40 millionths of an arcsecond wide.

But look at what you would have to work with. There are only a few telescopes for such short waves, so the map of ripples is almost empty. The air ruins every single phase. And as we saw, many different pictures fit the same data. If you then see a ring, how do you know that it is not something you put in yourself? {@ch:m87} takes the real recordings of 2017 and finds out.

::: problems
P: Two dishes stand 5 km apart and observe at 21 cm. How far apart are their stripes? A cloud of gas is 60″ wide. Will this pair see it?
S: $0.21/5000 = 4.2\times10^{-5}$ rad $= 8.7''$. The cloud covers about seven stripes, so if it is smooth, blue and red cancel and the pair sees almost nothing. It would see small bright knots in the cloud. For the cloud as a whole you need stripes wider than 60″, so baselines shorter than about 700 m.
P: What baseline makes the fringes of a Sun-like star at 10 parsecs vanish, at 1.6 µm? (Its angular diameter is 0.93 mas.)
S: $B = 1.22\,\lambda/\theta = 1.22\times1.6\times10^{-6}/(4.5\times10^{-9}) = 433$ m. No optical array is this long yet. CHARA reaches 331 m. But sizes can be found from the partial drop in fringe strength, without reaching the zero.
P: The fringes of a source vanish at a baseline of 100 m and are back at full strength at 200 m, at a wavelength of 2 µm. What is it, and how large?
S: Of the shapes in {@fig:signatures}, only two equal points come back to full strength. At 100 m they are half a stripe apart. The stripe is $2\times10^{-6}/100 = 2\times10^{-8}$ rad $= 4.1$ mas, so the two stars are 2.1 mas apart, measured along the baseline.
P: Clean by hand. A line of sky is seen with a dirty beam of 1 in the middle and ½ two places to each side. The dirty image is 3 at place 1, 6 at place 3, 1 at place 4, 3 at place 5, 2 at place 6 and 1 at place 8. Where are the stars?
S: The highest is 6 at place 3. Take it away with its sidelobes of 3 at places 1 and 5. That leaves 1, 2 and 1 at places 4, 6 and 8. The highest is 2 at place 6, with sidelobes of 1 at places 4 and 8. Nothing is left. The stars are 6 at place 3 and 2 at place 6. The two bars of 3, which were higher than the second star, were both false.
P: How many independent closure phases do 8 telescopes give, and how many baselines?
S: Baselines: $8\times7/2 = 28$. There are 8 unknown errors, but one common shift changes nothing, so 7 combinations of phase are lost, and $28 - 7 = 21 = (N-1)(N-2)/2$ remain.
P: In `clean.py`, replace the uniform weighting by natural weighting, using the counts themselves instead of `S > 0`. What happens to the beam?
S: Cells sampled often are mostly short baselines, so the beam becomes wider with a broad skirt, while the noise falls. Every array observer must choose between sharpness and sensitivity.
:::
