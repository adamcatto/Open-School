---
id: air
n: 6
part: Waves
title: Looking through moving air
lede: The atmosphere turns every large telescope on the ground into a 10 cm one. To beat it you must first know it well.
---

Take a mirror 8 m wide, polished as well as {@ch:flaws} asks. In green light it should show stars about 0.015″ wide. Put it on the ground, open the dome, and on an ordinary night they come out about 1″ wide. A telescope 10 cm wide shows them just as sharp. The mirror is not to blame. Its light has come through the air, and **the air bends light, differently from place to place and from moment to moment**.

This chapter finds out how the air spoils a picture, and how badly. The answer comes down to three numbers: how *large* a piece of the light is still good, how *long* it stays good, and over what *angle* of sky. We also meet a trick that beats the air with nothing but a fast camera. {@ch:ao} takes the three numbers and builds a machine that undoes the damage.

## How air can bend light

Look along a hot road in summer and the distance shimmers. Something in the air bends the light. But air is transparent and almost nothing. How can it bend anything?

Light travels a little more slowly in air than in empty space. The refractive index of air at sea level is 1.00028, so in the time that light needs for one metre of air, it would have covered 0.28 mm more in empty space. That is a small delay for us and a large one for light: about 560 wavelengths, at 500 nm.

If the air were the same everywhere, this would not matter. The whole crest would be late by the same amount, and all the arrows of {@ch:diffraction} would turn together. A picture is spoiled only when *parts* of a crest are late compared with other parts.

And they are, because air is never at one temperature. Warm air is thinner than cool air, so it delays light less. Take a pocket of air 1 m deep that is one degree warmer than the air beside it. The delay is proportional to the density, and one degree changes the density by about 1 part in 290. So of the 560 wavelengths, 1.9 are missing, and the light through the pocket comes out nearly two wavelengths ahead.

Compare this with what a telescope can bear. {@ch:flaws} allowed the wave an error of 1/14 of a wavelength. Our pocket uses that up when it is only **0.04 degrees** warmer than its surroundings. The light of a star passes through kilometres of such pockets.

{{fig pockets wide | Crests from a star on their way down. Where they cross warm air (red) they get ahead, and in cool air (blue) they fall behind. The dents are drawn far too deep. They stay in the crest after it has left the pockets, and the telescope receives all of them.}}

Follow one crest down {@fig:pockets}. It left its star years ago, perhaps thousands of years ago, and stayed flat all the way. Then it crosses the last 10 km in 33 millionths of a second, and arrives crumpled. A moment later the wind has moved the pockets, and the next crests are crumpled in another way.

So the air acts like one more piece of optics in front of the telescope, a badly made one, whose shape keeps changing.

::: cards
Q: Air is transparent. Why does it spoil a telescope's picture at all?
A: It slows light slightly, and warm air slows it less than cool air. So parts of each crest arrive ahead of others.
Q: The whole atmosphere delays starlight by more than two metres. Why does that not matter?
A: The delay is almost the same for every part of the crest. Only differences across the telescope's opening spoil the picture.
:::

## How large is a flat piece?

A crumpled sheet of paper is rough as a whole, but look at a small enough piece and it is nearly flat. The same is true of the crest. Two points close together have come through almost the same air. Two points far apart have come through different pockets.

{{fig zoom wide | One simulated wavefront, cut across. The gold band in each picture is the piece shown in the next. Over 8 m the wave is out by many wavelengths. Over 10 cm it is almost flat. The vertical scale is the same in all three.}}

How much do two points differ, typically? Here are the numbers for air of ordinary quality, in green light of 500 nm. We will see in a moment where they come from.

| Distance between two points | Typical difference in wavelengths | In radians |
|---|---|---|
| 1 cm | 0.06 | 0.39 |
| 3.1 cm | 0.16 | 1.0 |
| 10 cm | 0.42 | 2.6 |
| 1 m | 2.8 | 18 |
| 8 m | 16 | 101 |

The line for 10 cm is the one to notice. There the two points are close to half a wavelength apart, and light half a wavelength out of step cancels. So a round piece of the crest about 10 cm wide is the largest that still works together. This width is called the **Fried parameter**, after David Fried, and written $r_0$. The exact definition uses the whole piece and not two points: $r_0$ is the width of a round patch over which the wavefront is flat to about 1 radian rms, a sixth of a wavelength.

On an ordinary night at a fair site, $r_0$ is about 10 cm in green light. On good nights at the best mountains it is 20 cm. The larger it is, the better the air. What a telescope shows follows from comparing it with the width $D$ of the telescope.

## What a telescope makes of it

**Try it with a small telescope first**, with $D$ smaller than $r_0$. It receives one flat patch. The patch is usually tilted, and a tilted wave is just a wave from a slightly different direction ({@ch:why}). So the star is as sharp as the small telescope can make it, and it dances about.

**Now a large one.** An 8 m mirror holds $(8/0.1)^2 = 6{,}400$ patches of 10 cm. Each one is nearly flat, but each has its own delay. What will the star look like? Make a guess before you go on.

We can work it out with the rules of {@ch:diffraction}. First take one patch alone. It is a small opening of width $r_0$, so it spreads the light of the star over an angle of $\lambda/r_0$. All the patches do the same, so all the light lands somewhere within a cloud about $\lambda/r_0$ wide.

Inside the cloud, the arrows of the patches add up. Their directions are random, so at most spots they nearly cancel, and at some spots many of them happen to agree. The cloud is made of bright grains, called **speckles**. How large is a grain? Move by a small angle, and the arrows turn. The ones that turn most are those from opposite edges of the mirror. When they have turned by a full turn against each other, the lucky agreement is gone. That happens after an angle of $\lambda/D$. So **each speckle is as fine as the telescope's true limit, and the cloud of speckles is as wide as the image of a telescope of size $r_0$**.

A few thousandths of a second later the wind has brought other patches. The cloud is still there, but the speckles are in new places. A camera that stays open adds them all up.

{{fig addup wide | A star seen by a simulated 1 m telescope through air with r₀ = 10 cm. One instant shows speckles, each about 0.1″ wide. Add up more and more instants, and they fill in to a smooth round blur 0.85″ wide.}}

What is left at the end of {@fig:addup} is a smooth round blur. Its width has a name, **seeing**, and it is

$$\text{seeing} \approx 0.98\,\frac{\lambda}{r_0}.$$ {#eq:seeing}

Compare this with $1.03\,\lambda/D$ for a perfect telescope. The formula is almost the same, with $r_0$ in the place of $D$. For $r_0 = 10$ cm at 500 nm the seeing is 1.0″. The size of the mirror does not appear in it at all. (The blur in {@fig:addup} is a little narrower than 1.0″. The section on simulated air explains why.)

{{widget seeing | A star seen through air that blows past. Left: the wave across the mirror. Middle: the star at this instant. Right: a long exposure. The width of the picture in arcseconds stands under it. | seeing-p | The same air above four telescopes, with r₀ = 10 cm. Top: the wavefront across each aperture. Middle: one instant, 3″ wide. Bottom: several instants added up. Speckles get finer with D. The blur does not.}}

{@fig:seeing} lets you change the air and the telescope. On paper, go through the four columns instead. In the live version:

1. **Set the aperture to 0.1 m.** It is smaller than $r_0$, here 15 cm. There is one spot, and it wanders.
2. **Raise it to 1 m, then to 4 m.** The spot breaks into speckles, more and more of them. Watch the numbers below: the diffraction limit falls from 103 to 26 mas, and the seeing stays at 0.67″. The picture shows a smaller piece of sky for a larger telescope, so the speckles look equally large while they really get finer.
3. **Set the wind to 0 and restart the exposure.** Now the long exposure is no smoother than a single instant. It is the moving air that turns speckles into a blur.
4. **Turn the wind on again and choose a wavelength of 2.2 µm.** Only a few speckles are left. In this colour the same air is much less harmful, and we will soon see why.

{{fig limits6 wide | Left: image width against telescope size, with air of $r_0 = 15$ cm (solid) and without air (dashed). Right: how strong the turbulence is at each height, in a model that is often used for calculations. The scale at the bottom goes in steps of ten.}}

The left side of {@fig:limits6} puts every telescope on one line. Follow the blue curve from the left. Up to about 10 cm, a wider telescope is sharper, as in {@ch:diffraction}. Then the curve bends and runs flat. From there to the right edge, the telescope grows more than a hundred times wider and gains nothing in sharpness. The gap between the solid and the dashed line is what the air takes away.

Are large telescopes on the ground useless, then? No. They still catch light in proportion to $D^2$. But this light is spread over a disc 1″ wide, and in {@ch:noise} we will see how much that costs for faint stars. For three centuries nobody could do anything about it except to look for better air. In 1704 Isaac Newton wrote that telescopes "cannot be so formed as to take away that confusion of the Rays which arises from the Tremors of the Atmosphere". The only remedy, he said, was "a most serene and quiet Air, such as may perhaps be found on the tops of the highest Mountains".

::: key
A large telescope looking through air is as sharp as a telescope of width $r_0$, about 10 to 20 cm in green light. Each short instant still contains detail as fine as $\lambda/D$, scrambled into speckles.
:::

::: cards
Q: What does the Fried parameter r₀ mean, and what is its typical value in green light?
A: The width of a patch over which the wavefront is flat to about 1 radian rms. About 10–20 cm at a good site.
Q: What is the seeing-limited image width?
A: About 0.98 λ/r₀, independent of telescope diameter when D is much larger than r₀.
Q: What is a speckle?
A: One of many bright grains in a short exposure through turbulence. Each is about λ/D across, the telescope's true diffraction limit.
Q: Why is the cloud of speckles about λ/r₀ wide?
A: Each patch of width r₀ acts as a small opening of its own and spreads its light over λ/r₀.
:::

## Why stars twinkle

Your eye is a telescope too, with a pupil of 7 mm. That is far smaller than $r_0$, so the wave across it is flat, and the air does not blur a star for your eye. What you see is something else: the star gets brighter and fainter many times a second.

Look again at the crumpled crest in {@fig:pockets}. Light travels at right angles to the crests. Where the crest is hollow on its lower side, like a bowl turned upside down, the light draws together on its way down. Where it bulges downwards, the light spreads out. So at the ground, starlight falls in bright and dark patches, like the pattern of sunlight on the bottom of a swimming pool. For air 10 km up, the patches are about 7 cm wide.^[A pocket of width $s$ spreads light by the angle $\lambda/s$, which over the height $h$ is a distance $\lambda h/s$. Smaller pockets than $s = \sqrt{\lambda h}$ have their pattern washed out by this. Much larger ones bend the light too gently to matter. For $\lambda = 500$ nm and $h = 10$ km, $\sqrt{\lambda h}$ is 7 cm.] The wind carries them over you, and your pupil is small enough to be inside one at a time. That is twinkling.

A telescope much wider than 7 cm covers many bright and dark patches at once, and they average out. In a large telescope a star hardly twinkles. It is blurred instead. **Twinkling and blurring come from the same air, and a wide opening trades one for the other.**

## Where the numbers come from

The table above said how much two points of the crest differ. Why does the difference grow with the distance, and why at that rate?

Stir a cup of coffee and pour in some milk. The spoon makes one large swirl. The large swirl breaks up into smaller ones, and those into smaller ones still, until the milk is mixed evenly. The atmosphere does the same. Wind blowing over the ground, or over slower air, makes swirls tens of metres wide. They break into smaller ones, down to a few millimetres, where friction turns the motion into heat.

In 1941 Andrey Kolmogorov asked how fast the swirls of each size turn. His idea was that each size passes on the energy that it receives. Suppose swirls of size $\ell$ move at speed $v$. A kilogram of such air has an energy of about $v^2$, and it hands that on in about the time that the swirl needs to turn over, $\ell/v$. So the energy handed on per second is

$$\frac{v^2}{\ell/v} = \frac{v^3}{\ell}.$$

In between the largest and the smallest swirls nothing is added and nothing is lost, so this must be the same at every size. Then $v^3$ is proportional to $\ell$. A swirl 8 times as large moves only twice as fast, because $2^3 = 8$.

The swirls carry warm and cool air with them, so the temperature follows the same rule: between points 8 times as far apart, the typical difference in temperature doubles. And temperature sets the delay of the light. A light ray crosses a great many swirls on its way, and once their effects are added up (see the box), the typical difference between two points of the crest grows as $\ell^{5/6}$. That is a little more slowly than the distance itself. Ten times the distance gives $10^{5/6} = 6.8$ times the difference. Check it in the table: from 10 cm to 1 m, the difference grows from 0.42 to 2.8 wavelengths.

::: math From swirls to seeing
The speed rule says $\delta v \propto \ell^{1/3}$, so $\delta v^2\propto\ell^{2/3}$. Temperature follows the same law, and so does the refractive index $n$. The mean squared difference between two points a distance $\ell$ apart is

$$\langle [n(\mathbf x) - n(\mathbf x+\boldsymbol\ell)]^2\rangle = C_n^2\,\ell^{2/3}.$$

The number $C_n^2$ says how strong the turbulence is at a given height. The right side of {@fig:limits6} shows it.

Now send two rays, a distance $\ell$ apart, through a layer of thickness $L$. Swirls much larger than $\ell$ affect both rays alike. So what counts are swirls of about the size $\ell$. Along the way there are $L/\ell$ of them, and they are independent. Each one makes a difference in path of about $\ell\,\delta n$. Independent contributions add as squares:

$$\frac L\ell\times(\ell\,\delta n)^2 = L\,\ell\,\delta n^2 \propto L\,\ell^{5/3}.$$

So the layer brings one more power of $\ell$. The exact sum over all swirls gives, for the mean squared phase difference,

$$\mathcal D_\phi(\ell) = 6.88\left(\frac{\ell}{r_0}\right)^{5/3}, \qquad r_0 = \left[0.423\,k^2\sec z\int C_n^2(h)\,\dd h\right]^{-3/5}$$

with $k = 2\pi/\lambda$ and $z$ the angle from the zenith, the point straight up. $\mathcal D_\phi$ is called the **structure function**. Its square root is the last column of the table. The odd constants are chosen so that $r_0$ is the telescope diameter beyond which you gain little resolution.
:::

### Why infrared is easier

The rule for the growth also tells us what happens in other colours. A pocket of warm air puts the light ahead by some fraction of a micrometre, and that length is nearly the same in every colour. What matters for the picture is the length *counted in wavelengths*. Infrared light of 2.2 µm has waves 4.4 times as long as green light of 500 nm. So the same air puts it out of step by 4.4 times less.

Then how much wider is a good patch? We may go further apart until the difference has grown 4.4 times. The difference grows as $\ell^{5/6}$, so we need $\ell^{5/6} = 4.4$, and that gives $\ell = 4.4^{6/5} = 5.9$. The patch is nearly six times as wide. In general

$$r_0 \propto \lambda^{6/5}, \qquad \text{seeing} \propto \frac{\lambda}{r_0} \propto \lambda^{-1/5}.$$ {#eq:r0lambda}

| Wavelength | Patch $r_0$ | Patches on an 8 m mirror | Seeing | Limit of the 8 m mirror |
|---|---|---|---|---|
| 0.5 µm, green | 10 cm | 6,400 | 1.0″ | 0.013″ |
| 1 µm | 23 cm | 1,200 | 0.88″ | 0.027″ |
| 2.2 µm | 59 cm | 180 | 0.75″ | 0.058″ |
| 10 µm | 3.6 m | 5 | 0.56″ | 0.27″ |

The seeing itself improves only a little. Look at the third column instead. To repair the wave in green light, you would have to correct 6,400 patches. At 2.2 µm it is 180, and at 10 µm the mirror is hardly troubled by the air at all. This is why astronomers learned to undo the atmosphere in the infrared first.

::: cards
Q: How do the speeds of swirls depend on their size, by Kolmogorov's argument?
A: As the cube root. The energy handed on per second, v³/ℓ, is the same at every size, so swirls 8 times as large move twice as fast.
Q: How does r₀ depend on wavelength, and why?
A: r₀ ∝ λ^(6/5). The delay in micrometres is the same in all colours, so long waves are less out of step, and a wider patch counts as flat.
:::

## Make your own air

We can now simulate it. {@ch:diffraction} showed that any picture is a sum of ripples, and a crumpled wavefront is no exception. Kolmogorov's rule says how strong the ripples of each size are: the coarse ones are strongest. Which way they point and where their crests lie is left to chance.

{{fig airripples wide | A piece of simulated wavefront, 4 m wide, built up from its ripples. Red is ahead, blue is behind. The coarse ripples hold most of the height. The fine ones only roughen it, but they are what limits a small patch.}}

So the recipe is short. Take every ripple that fits into a square. Give each one a random strength, on average as large as the rule says, namely with a power of $0.0229\,r_0^{-5/3}k^{-11/3}$ at $k$ cycles per metre. Add them all up with one FFT. The function `screen` does this. Then the program sends a star through the result, using `psf` from {@ch:diffraction}.

{{code turbulence.py | Simulated air, and a star seen through it}}

Read the output from the top. The first line tests the air itself. Between points 20 cm apart the mean squared difference should be 21.8 by the theory in the box, and it comes out at 19.0. The program is a little low because its square of air has no ripples larger than itself.

The other three lines are for a 2 m telescope. Without air, its stars are 65 milliarcseconds wide in this program.^[The true value is 52. The program works with coarse pixels, 26 milliarcseconds each, which make the smallest image look wider than it is. The long exposure is so much wider that this does not matter for it.] With air they are 810. So the air has cost this telescope more than a factor of ten.

The seeing formula {@eq:seeing} promised 1011, and the simulation is sharper. This is not an error. The formula assumes swirls of every size without end. Our simulated air has none larger than 8 m, and the last line shows that theory then expects about 744. Real air has a largest size too, typically about 22 m at the Paranal observatory in Chile. Large telescopes therefore see somewhat better than {@eq:seeing} says: by about a fifth in visible light for one of 8 m, and more in the infrared.

## How long, and how wide?

Suppose you could measure the crumpled wave at this moment. You might bend a mirror into the opposite shape and flatten it. For how long would that be of use? And would it also help the star next door? Both answers can be read from the table of differences.

Say that a correction is out of date once it is wrong by 1 radian. In the table, that is the difference between two points **3.1 cm** apart, or $0.31\,r_0$. So as soon as something shifts the pattern of the air by 3.1 cm, the correction is spoiled. Two things can shift it.

{{fig threenumbers wide | Two ways to end up 3 cm away in the pattern. Left: the wind carries the crumpled wave across the telescope. Right: light from a second star crosses a high layer of air beside the light of the first.}}

**The wind.** It blows the pattern across the telescope at a speed $v$. At 10 m/s, the pattern has moved by 3.1 cm after 3.1 thousandths of a second. This is the **coherence time**:

$$\tau_0 \approx 0.31\,\frac{r_0}{v} \approx 3\ \text{ms}.$$ {#eq:tau0}

**The angle.** The light of two stars enters the telescope from two directions. At the mirror their beams coincide, but high up they lie side by side, separated by the height times the angle between the stars. For air at a typical height $\bar h$ of 5 km, they are 3.1 cm apart when the angle is 0.031 m divided by 5,000 m. This is the **isoplanatic angle**:

$$\theta_0 \approx 0.31\,\frac{r_0}{\bar h} \approx 1.3''.$$ {#eq:theta0}

It is tiny. The full Moon is about 1,400 times as wide. If you measure the air with one star, your correction is good for objects within an arcsecond or two of it, and not for the rest of the sky.

Notice how the height enters. Air close to the ground hardly affects $\theta_0$, since all beams pass through it together. High air is what limits the angle. In the model on the right of {@fig:limits6}, only 6% of the turbulence is above 5 km, and that 6% decides nearly the whole of $\theta_0$.

Do real sites behave like this? For Paranal, astronomers have measured the air at each height with special instruments. In their median, the seeing was 0.64″, $\tau_0$ was 4.2 ms and $\theta_0$ was 1.75″. Half of the turbulence lay below 2 km and 40% below 600 m.

So the air is described by a size, a time and an angle: $r_0$, $\tau_0$ and $\theta_0$. Since the last two are just $r_0$ divided by a speed and by a height, **all three grow as $\lambda^{6/5}$**. At 2.2 µm, the 3 ms become 19 ms, and the 1.3″ become 7.7″. Every method of beating the atmosphere has to work within these three numbers.

::: cards
Q: Name the three numbers that characterise turbulence for imaging, and typical green-light values.
A: Patch size r₀ ≈ 10 cm, coherence time τ₀ ≈ 3 ms, isoplanatic angle θ₀ ≈ 1–2 arcseconds.
Q: Where does the factor 0.31 in τ₀ and θ₀ come from?
A: Two points 0.31 r₀ apart differ by 1 radian. τ₀ is the time in which the wind covers that distance, and θ₀ the angle that spans it at the height of the turbulence.
Q: Why does turbulence near the ground not limit the isoplanatic angle?
A: Near the telescope the beams of all stars pass through the same air.
:::

## Getting lucky

One method needs no bending mirror, only a fast camera. Each short exposure still contains detail as fine as $\lambda/D$, and the patches change at random. So now and then, by pure chance, they should all agree. For that instant the wave is nearly flat, and the picture is sharp. Take thousands of short exposures, keep the few best, shift them so that the brightest speckles lie on top of each other, and add. This is called **lucky imaging**.

How often are you lucky? Think of dice. If one patch has a certain chance to be right, two patches are both right with that chance *squared*, and $N$ patches with its $N$th power. The number of patches is $(D/r_0)^2$, so the chance falls very steeply with the size of the telescope. In 1978 David Fried calculated it. Count a picture as lucky if the wave is flat to 1 radian, apart from a tilt, which only moves the star. The chance is

$$P \approx 5.6\,\e^{-0.156\,(D/r_0)^2} \quad\text{for } D/r_0 \text{ above about } 4.$$ {#eq:lucky}

| Telescope width in patches, $D/r_0$ | Chance of a sharp picture |
|---|---|
| 4 | 1 in 2 |
| 5 | 1 in 9 |
| 6 | 1 in 50 |
| 7 | 1 in 370 |
| 10 | 1 in a million |
| 30 | 1 in $10^{60}$ |

At seven patches it is still worth trying. A camera that takes 100 pictures a second finds a good one every four seconds. At ten patches you would wait almost three hours for one. At thirty you would wait for ever.

{{fig lucky wide | Lucky imaging, simulated for a telescope six patches wide. Left: how sharp each of 1,500 pictures is. Right: the average of all, as a normal camera would see it; the same pictures shifted to a common centre first; and the best 1% of them, shifted in the same way.}}

{@fig:lucky} shows it for six patches. A typical picture has a Strehl ratio of 0.16. The best 1% reach 0.40 or more. The average of all pictures is almost five times as wide as the telescope's limit. Shifting each picture before adding already helps a lot, because most of the air's effect on a small telescope is a tilt. With the best 1% alone, the core is as narrow as it would be without air, and the haze around it is much weaker.

How short must an exposure be? $\tau_0$ is a strict limit, meant for a correction that has to be right to 1 radian. The speckles themselves last until the pattern has moved by about a whole patch, which is 10 ms in our example, and longer in red light.

It works on real telescopes. Around the year 2000 a team used the 2.56 m Nordic Optical Telescope in this way, at a wavelength of 810 nm, where the mirror was about six patches wide. They took pictures of 5.4 ms and kept the best 1%. Their stars were less than 0.1″ wide, close to the limit of 0.066″.

Amateurs use the same method on Jupiter, with small telescopes and ordinary video cameras. For large telescopes the odds are hopeless unless something flattens the wave first. On the 5 m telescope at Palomar, astronomers put a lucky camera behind the machine of {@ch:ao}. They kept the best tenth of the pictures and got stars 0.035″ wide at 700 nm. Hubble's limit in that colour is 0.062″.

The method has two prices. You throw away most of the light. And you need a star near your target that is bright enough to show in a single short picture, or you cannot tell which pictures are the good ones.

::: cards
Q: Why does the chance of a lucky picture fall so steeply with telescope size?
A: All (D/r₀)² patches must agree by chance at the same time, and independent chances multiply.
Q: Why does lucky imaging fail for an 8 m telescope?
A: The chance of a flat wavefront falls as exp(−0.156 (D/r₀)²), which is hopeless when D/r₀ is large.
:::

## The air also blocks, dims, colours and glows

So far the air has only moved light around. It does four other things to it, and no clever optics can undo the first.

**It blocks.** The air above each square metre of ground weighs ten tonnes, as much as a layer of water 10 m deep. X-rays and gamma rays do not get through that. Ultraviolet light shorter than about 0.3 µm is absorbed by ozone. Much of the infrared is absorbed by water vapour and carbon dioxide. Radio waves longer than about 30 m are turned back by the ionosphere, a layer of electrically charged air high above us.

{{fig windows wide | Which light reaches the ground (blue, drawn by hand from the known windows). Bars show where some telescopes work: red in space, green on the ground. Every green bar lies over a window.}}

What is left is two wide windows and some narrow gaps in {@fig:windows}. Visible light has one window, radio waves have the other. This decides where a telescope must stand. For X-rays, for most of the ultraviolet and for much of the infrared, that is in space.

**It dims.** Even in the visible window some light is scattered and absorbed on the way. How much depends on how long the way is. Straight up is the shortest. At an angle $z$ from the zenith, the path is longer by $1/\cos z$, which is also written $\sec z$. This factor is the **airmass** $X$. At 30° above the horizon, $z$ is 60° and the starlight crosses twice as much air.^[Near the horizon the formula fails, because the Earth is round. At 10° altitude it gives 5.8, and the true airmass is 5.6.] The loss in magnitudes is $kX$. At a good site $k\approx0.12$ in green light, so a star straight up loses 10% and a star at 30° altitude loses 20%. The seeing gets worse as well when you look through more air.

**It spreads colours.** Air bends light like a very weak prism, and blue light more than red. High in the sky you do not notice. At an altitude of 30°, a star's image at 400 nm lies 1.9″ above its image at 700 nm. That is more than the seeing, so the star becomes a small upright spectrum. Large telescopes carry prisms that correct it.

{{fig airmass wide | Left: the fraction of light that arrives, against height above the horizon, in near ultraviolet (U), green (V) and near infrared (I). Right: how far a star's image shifts with colour, at three heights above the horizon, for a mountain site.}}

**It glows.** On the darkest night at a perfect site, the sky is not black. Atoms and molecules about 90 km up give off a faint light of their own. Beyond the air, dust between the planets scatters sunlight. Together they make each square arcsecond of sky as bright as a star of magnitude 21.8. The faintest galaxies in {@ch:why} have magnitude 29, so a single square arcsecond of empty sky outshines one of them 760 times. {@ch:noise} shows how anyone can measure them all the same. It also shows why the width of a star's image matters so much: the wider it is, the more sky comes with it.

::: cards
Q: What is airmass, and what is it at 30° above the horizon?
A: The length of the light's path through the air compared with straight up, about sec z. At 30° altitude it is 2.
Q: Why does a star low in the sky look like a small spectrum in a large telescope?
A: Air bends blue light more than red, so the images in different colours lie above each other.
:::

## Choosing a mountain, and its limits

Now it is clear what a good site needs. It is **high**, so that there is less air and less water vapour above it. It is **dry** and **dark**. And the air flows over it **smoothly**, as it does over an isolated peak near a cold ocean. Mauna Kea, the Chilean Andes and La Palma all qualify. The building has to help too. A mirror or a dome warmer than the night air makes its own pockets, right in front of the telescope.

All this can bring $r_0$ from 10 cm to 20 cm, and the seeing from 1″ to 0.5″. For an 8 m mirror with a limit of 0.013″, that is a small step. You could go above the air altogether, as Hubble did. But then you must fold your mirror into a rocket, and you cannot build one 39 m wide.

Waiting for luck does not help either, since an 8 m mirror is never flat by chance. So can the dents be undone instead? You have seen a clue. The air does not destroy the light. It delays each patch of the crest by a certain amount, and in every short instant the fine detail is still there, scrambled. If you could *measure* those delays, you could take them away again. You would need to do it for hundreds or thousands of patches, using light from a star within a few arcseconds, and finish within a few thousandths of a second. Then you would have to start again, all night. {@ch:ao} is about doing exactly that.

::: problems
P: A pocket of air 20 cm deep, at sea level, is half a degree warmer than the air around it. By how many wavelengths of green light (500 nm) does the light through it get ahead? Is that more than a good telescope can bear?
S: One metre and one degree make 1.9 wavelengths. So this pocket makes $1.9\times0.2\times0.5 = 0.19$ wavelengths. The limit is $1/14 = 0.07$. One small pocket is enough to spoil the picture.
P: The seeing is 0.8″ at 500 nm. What are $r_0$ at 500 nm and at 2.2 µm, and what is the seeing at 2.2 µm?
S: $r_0 = 0.98\times500\times10^{-9}\times206{,}265/0.8 = 0.126$ m. At 2.2 µm multiply by $4.4^{1.2} = 5.92$: 0.75 m. The seeing becomes $0.8\times4.4^{-0.2} = 0.59''$.
P: How many independent patches cover an 8 m mirror in the first case, and how many seconds pass before they are all replaced, if the wind blows at 10 m/s?
S: $(8/0.126)^2 \approx 4{,}000$ patches. The wind crosses the mirror in 0.8 s. But the image changes completely once the pattern has moved by about one patch, 0.0126 s, and correcting it well needs updates about every 4 ms.
P: You own a 25 cm telescope, and on a good night $r_0$ is 10 cm in green light. What fraction of your pictures of Jupiter are nearly free of blur? What about a 60 cm telescope on the same night?
S: For 25 cm, $D/r_0 = 2.5$. That is below the range of {@eq:lucky}, which would give a chance above 1. Nearly every short picture is sharp, and only a tilt moves it about. For 60 cm, $D/r_0 = 6$ and $P = 5.6\,\e^{-0.156\times36} = 0.02$. You would keep 1 picture in 50, and each would show finer detail.
P: Why do stars twinkle, but planets hardly at all?
S: The bright and dark patches in starlight are about 7 cm wide, for air 10 km up. Seen from the ground, 7 cm at that height is an angle of 1.5″. Jupiter's disc is up to about 45″ wide. Each point of the disc makes its own pattern of patches, shifted against those of the other points. Your eye receives the sum of hundreds of patterns, some bright and some dark, and the sum is steady.
:::
