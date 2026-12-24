---
id: ao
n: 7
part: Waves
title: Untwinkling the stars
lede: Measure the dents in the wave, push a flexible mirror into the opposite shape, and do it again a thousand times a second.
---

Moving air delays some parts of a star's light more than others, and an 8 m telescope on the ground then sees no finer detail than a small one ({@ch:air}). Waiting for a calm moment does not help, because over so wide a mirror a flat wave practically never comes. But a delay can be taken away again. So can we undo the dents while the light is on its way through the telescope?

{@ch:flaws} showed that a dent is cancelled by an opposite dent. That was how Hubble got its sharp sight back, with small mirrors polished once to the opposite of the flaw. Air needs a mirror whose shape can change, and quickly. The job has three parts: **find the shape of the dents, give a flexible mirror the opposite shape, and start again before the air has changed.** This is called **adaptive optics**. It works, and most of this chapter explains how. The rest is about what stops it from working everywhere: there is rarely enough starlight to measure with.

## A mirror that changes its shape

First, how big is the job? Take an 8 m telescope on a fairly good night, with a seeing of 0.8″. The patches over which the wave is nearly flat are then $r_0 = 13$ cm wide in green light, and about 4,000 of them cover the mirror. At 2.2 µm in the infrared the patches are 75 cm wide, by {@eq:r0lambda}, and about 110 cover the mirror. So we start in the infrared, and come back to green light later.

The dents themselves are small. In the simulation used below, the wave is wrong by 1.2 µm rms, a hundredth of the width of a hair. Air delays light of every colour by nearly the same *distance*, so these are the same 1.2 µm in green light and in the infrared. What differs is how many wavelengths that is.

Nobody bends the 8 m mirror itself for this.^[At some telescopes the *second* mirror is a thin, flexible one. The Extremely Large Telescope has a flexible fourth mirror.] Further along the light path, lenses or mirrors form a small image of it, and a thin **deformable mirror** sits exactly there. In that image each part of the big mirror has its own place, so each dent meets the piece of flexible mirror that is meant for it. Behind the thin mirror stand rows of small pushers, called **actuators**.

How far must they push? Light crosses a bump on a mirror twice. So to remove a dent of 1 µm from the wave, move the mirror by half of that. The flexible mirror takes **half the shape of the wave**.

{{fig aoloop wide | The adaptive optics loop. The mirror's correction is applied before the sensor, so the sensor sees only what is left over.}}

{@fig:aoloop} shows the whole machine. Light comes in from the left and meets the flexible mirror first. Then a beam splitter sends part of it to a sensor and lets the rest go on to the camera. Often it divides the light by colour: the sensor gets visible light, which would be no use to an infrared camera anyway. That works because the dents are the same distance deep in both. A computer turns the readings of the sensor into commands for the actuators.

Nothing here repairs a picture afterwards, as the Richardson–Lucy algorithm of {@ch:flaws} does. The light itself is put back in step before it reaches the camera.

::: history From an oil film to a working telescope
In 1953 Horace Babcock proposed to do this with a mirror covered by a thin film of oil, shaped by a beam of electrons. He wanted about 1,200 points, corrected 60 times a second. He also worked out the weak spot: such a system would need a star brighter than about magnitude 6, close to the limit of the naked eye.

The first practical system was put to work in 1982, on a 1.6 m telescope on Maui. Astronomers had their first test in October 1989, on a 1.52 m telescope in southern France. That mirror had 19 actuators and was corrected 100 times a second. At wavelengths of 3.5 µm and longer it always reached the diffraction limit.
:::

::: cards
Q: Which three steps does adaptive optics repeat?
A: Measure the dents in the wave, give a flexible mirror the opposite shape, and start again before the air has changed.
Q: A wave is dented by 1 µm. How far must the deformable mirror move to flatten it?
A: Half a micrometre, because light crosses the bump twice.
Q: Why can the sensor use visible light while the camera uses infrared light?
A: Air delays all colours by nearly the same distance, so the dents have the same depth in both.
:::

## Seeing the dents

How do you find the shape of a wave with detectors that see only brightness? {@ch:flaws} did it from pictures out of focus, with a computer that went back and forth many times. That was fine for a mirror that stays the same for days. Here we have about a millisecond, so the answer should be nearly readable from the picture.

Start from the one thing that a telescope is good at: a lens or a mirror turns *direction* into *position*, as in {@eq:platescale}. If a flat wave arrives leaning to one side, the star moves to one side in the picture. Its wave may be dented all over, but a small enough piece of it is nearly flat and only leans. So cut the wave into small pieces and look at each piece alone. A grid of small lenses does that. Each lens makes its own spot of the star, and **the shift of the spot says how much the wave leans there**. This is the **Shack–Hartmann sensor**.

{{fig lenslets wide | A row of five small lenses, seen from the side. Behind a flat wave, each spot is in the middle of its box. Behind a dented wave, each spot moves by the angle at which its piece of the wave leans. The slopes are hugely exaggerated.}}

Read the right side of {@fig:lenslets} with numbers. Suppose that each lens receives the light of a piece of the main mirror 0.5 m wide. A lean of 1″ is $1/206{,}265$ of a radian, so from one edge of the piece to the other the wave rises by $0.5\ \text{m}/206{,}265 = 2.4$ µm. The second spot has moved by 0.2″, so the wave rises by 0.48 µm there. The third has moved by 0.4″, another 0.96 µm. Under the fourth the wave is level, and under the fifth it falls by 0.72 µm. Walk along the row and add up the steps:

$$0,\quad 0.48,\quad 1.44,\quad 1.44,\quad 0.72\ \text{µm}.$$

That is the shape of the wave, found from the positions of five spots. The sensor measures *slopes*, and adding slopes gives heights, just as you could draw a mountain path from its steepness at each step.

{{fig shwfs wide | One instant of simulated air above an 8 m telescope. Left: the wavefront. Middle: the spots made by a 16 × 16 grid of small lenses. Right: the shift of each spot from the centre of its box, which is the local slope.}}

{@fig:shwfs} does the same in two dimensions. Compare left and right: where the colours change quickly, the arrows are long, and on level ground they are short. Of the 256 lenses, 208 lie behind the round mirror, and each gives a slope sideways and a slope upwards. That makes 416 numbers for each measurement.

::: cards
Q: What does a Shack–Hartmann sensor measure?
A: The local slope of the wavefront at many places, from the shift of the star's image behind each small lens.
Q: Why does the lean of a wave show up in a picture, although a camera sees only brightness?
A: A lens turns direction into position. A leaning wave comes from a slightly different direction, so the spot moves.
:::

## From slopes to commands

In one row you can add up slopes by hand. In two dimensions there are many ways to walk from one point to another, and with noisy slopes each way gives a slightly different height. Also, we do not really want the heights. We want to know what to do with each actuator. Both problems have the same solution: **ask the machine what each actuator does.**

Take the smallest machine that shows the idea: three actuators in a row under a flexible strip, and two lenses that look at the pieces between them.

{{fig pokes wide | Three actuators under a flexible strip, seen from the side. Blue: the slopes that two lenses see, one for each half of the strip.}}

Push up actuator 1 by one unit and leave the others down. The first lens sees a slope of −1 and the second sees 0. Actuator 2 gives +1 and −1, and actuator 3 gives 0 and +1. Write down each answer as a column of a table:

| | poke 1 | poke 2 | poke 3 |
|---|---|---|---|
| slope at lens 1 | −1 | +1 | 0 |
| slope at lens 2 | 0 | −1 | +1 |

Now you know the answer to *any* set of pushes. If you push the three by $a_1$, $a_2$ and $a_3$, the slopes are $a_2 - a_1$ and $a_3 - a_2$. In mathematics such a table is a **matrix**, $M$. With all the pushes in a list $\mathbf a$ and all the slopes in a list $\mathbf s$, the rule is written $\mathbf s = M\mathbf a$.

The telescope asks the opposite question: which pushes would make the slopes that I see? Suppose that the slopes are 2 and −1. Then actuator 2 stands 2 higher than actuator 1, and actuator 3 stands 1 lower than actuator 2. The pushes 0, 2, 1 fit. But so do 5, 7, 6. The last picture in {@fig:pokes} shows why: raising all three together makes no slope anywhere, so the lenses cannot see it. No harm is done, since an even shift of the whole wave does not change the picture ({@ch:flaws}). Among all the answers that fit, take the one with the smallest pushes: −1, 1, 0.

The real machine works in the same way, with more numbers. Poke each of 241 actuators, record 416 slopes each time, and $M$ is known. A computer then works out a second matrix $R$ that goes backwards:

$$\mathbf a = R\,\mathbf s.$$ {#eq:recon}

$R$ gives the pushes that explain the slopes *best*: the squares of the differences between the measured slopes and the explained ones add up to as little as possible. With 416 slopes and only 241 unknown pushes, this also averages out part of the noise. $R$ is worked out once, before the night begins. After that each measurement costs only one multiplication by a matrix, and that is quick enough.

### The patterns that the sensor cannot see

A sensor of slopes misses every pattern that has no slope. One such pattern is everything raised together. In two dimensions there is a second one, and it is less innocent.

{{fig blind wide | Three shapes of the flexible mirror. The sensor sees the first. It sees neither the second nor the third: under each lens of the checkerboard, two opposite corners are up and two are down, so the average slope is zero.}}

In a checkerboard, neighbouring actuators stand alternately high and low. Each small lens sits between four of them. Whatever rises on one side falls on the other, the average slope is zero, and the spot stays in the middle. But the wave is badly dented, and the image suffers. If the computer ever puts a checkerboard into the mirror, the sensor will not report it, and it stays.

The cure is a rule: never command what you cannot see. When the computer works out $R$, it leaves out every pattern to which the sensor is blind or nearly blind.

::: math Best pushes, and what to do about blind patterns
We want the $\mathbf a$ that makes $|\mathbf s - M\mathbf a|^2$ smallest. Setting the derivative to zero gives

$$M^{\mathsf T}M\,\mathbf a = M^{\mathsf T}\mathbf s.$$

If $M^{\mathsf T}M$ had an inverse, the answer would be $R = (M^{\mathsf T}M)^{-1}M^{\mathsf T}$. But for a blind pattern $\mathbf b$ we have $M\mathbf b = 0$, so there is no inverse. A *nearly* blind pattern is as bad in practice: a tiny error in the slopes would call for an enormous push.

The **singular value decomposition** sorts this out. It writes $M = \sum_k w_k\,\mathbf u_k\mathbf v_k^{\mathsf T}$, where the $\mathbf v_k$ are patterns of pushes at right angles to each other, the $\mathbf u_k$ are the patterns of slopes that they cause, and $w_k$ says how strongly the sensor sees each one. Going backwards means dividing by $w_k$:

$$R = \sum_{w_k > \text{limit}} \frac{1}{w_k}\,\mathbf v_k\mathbf u_k^{\mathsf T}.$$

Patterns below the limit are left out. In the listing below, `pinv` does this, and `rcond=.03` sets the limit at 3% of the largest $w_k$.
:::

::: cards
Q: How do you find the matrix that connects a deformable mirror to the wavefront sensor?
A: Poke each actuator in turn and record the slopes; these are its columns.
Q: Which two mirror shapes are invisible to a sensor that measures average slopes under small lenses?
A: Everything raised by the same amount, and a checkerboard of actuators.
Q: Why must the computer leave out patterns that the sensor cannot see?
A: Nothing would ever report them, so once they are in the mirror they stay and spoil the image.
:::

## Closing the loop

The sensor in {@fig:aoloop} sits *behind* the flexible mirror. It does not see the dents of the air, but only what the mirror has left of them. That looks awkward, and it is a great help. If the mirror moves a little less than it was told to, some error remains, the sensor sees it, and the next step removes it. The machine does not have to be exact. It has to keep reducing its own mistakes. A thermostat keeps a room warm in the same way, without knowing how thick the walls are. This is called a **closed loop**.

So each measurement gives a *correction* to the shape that the mirror already has. You might expect that the best is to correct all of the error at once. Try it with one single dent, 100 nm deep, that appears suddenly and then stays.

There is a catch: each correction comes late. The camera has to collect light, and the computer has to read it and calculate. Say that each correction takes effect one step late, so the error that you correct is the one from the step before.

| Step | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Error left, correcting all of it | 100 | 100 | 0 | −100 | −100 | 0 | 100 | 100 | 0 |
| Error left, correcting half of it | 100 | 100 | 50 | 0 | −25 | −25 | −12 | 0 | 6 |

Follow the first row. At step 0 the sensor sees 100. At step 1 nothing has happened yet, so it sees 100 again and orders a second correction. At step 2 the first correction arrives, and the dent is gone. But the second one is on its way, and at step 3 it makes a dent of −100. The loop now chases its own corrections, and it never stops.

In the second row each order is only half of what the sensor sees. The error swings a little past zero and dies away. The fraction is called the **gain**, $g$. What happens with a gain larger than 1?

{{widget gain | One dent and a loop that corrects it late. Blue is the error that is left, grey is the dent without any correction. | gain-p | One dent, corrected one step late, with three values of the gain. Top: a dent that appears and stays. Bottom: a dent that keeps changing, measured by a noisy sensor. Dashed: the dent without correction. Low gain is too slow for changing air, and a gain of 1 never settles.}}

In the live version of {@fig:gain}:

1. **Raise the gain to 1.** You get the first row of the table. **At 1.1** each swing is larger than the last, and the mirror would soon be shaken to its limits.
2. **Set the delay to 0.** Now a gain of 1 is perfect: one step and the dent is gone. The delay causes the trouble.
3. **Set the gain to 0.5 and raise the delay.** With 2 steps the error still dies away, slowly. With 3 it grows. The later the news, the more careful you must be.
4. **Choose "Changing air, noisy sensor"**, with a delay of 1 step. Look for the gain that leaves the least. It is near the middle. With a low gain the loop falls behind the air. With a high gain it rings, and it also copies the noise of each measurement into the mirror. A gain of about 0.5 averages over the last few measurements.

::: math Where the limit lies
With a delay of one step, the error obeys $e_{t+1} = e_t - g\,e_{t-1}$. Try a solution that changes by the same factor $z$ in each step, $e_t = z^t$. Then

$$z^2 - z + g = 0.$$

For $g > \tfrac14$ the two solutions are complex, $z = \tfrac12 \pm \i\sqrt{g-\tfrac14}$. A complex $z$ means a swing, because each step turns the arrow of {@ch:diffraction} by an angle. Its length obeys $|z|^2 = \tfrac14 + g - \tfrac14 = g$. So the error shrinks by $\sqrt g$ in each step if $g < 1$, stays the same at $g = 1$ and grows beyond.

With a delay of two steps the limit is $g = 0.62$, and with three it is 0.45.^[In general it is $2\sin\frac{\pi}{2(2d+1)}$ for a delay of $d$ steps.]
:::

Put the pieces together. In each step the computer takes the slopes $\mathbf s_t$ of what is left over, turns them into pushes with $R$, and adds a fraction $g$ of these to the pushes $\mathbf a_t$ that the mirror already has:

$$\mathbf a_{t+1} = 0.999\,\mathbf a_t + g\,R\,\mathbf s_t .$$ {#eq:integrator}

Here $\mathbf a$ is the shape that the mirror takes *away* from the wave. The factor 0.999 is a slow leak. If a pattern gets into the mirror that no measurement supports, it fades within a few thousand steps.

{{code adaptive_optics.py | A complete adaptive optics system}}

Now you can read the whole program. `slopes` is the sensor. `bumps` holds the shape that each actuator makes, and the line with `M` pokes them one after the other. In `run`, the wind blows a sheet of frozen air across the telescope. In each step `res` is the air minus the mirror, `meas` is what the noisy sensor sees, and `cmd` is {@eq:integrator}. The `queue` delays each command by one extra step, as in the table.

The output says that 2 patterns are invisible, the two of {@fig:blind}. Without correction, the peak of the star has 0.002 of the brightness that it should have. With the loop running 1,000 times a second, it has 0.82. **The peak is 400 times brighter, and not one extra photon has been collected.** The same light now falls into a much smaller spot. Slower loops do worse, because the wind moves the air by 12 cm in a hundredth of a second.

{{fig aorun wide | The listing at work on a simulated 8 m telescope at 2.2 µm. The wave had 1.2 µm rms of error and keeps 0.16 µm. The cloud of speckles becomes one point with rings around it. Right: the Strehl ratio after the loop is closed.}}

Look at the curve on the right of {@fig:aorun}. For two steps nothing happens, because the first command is still on its way. Then the Strehl ratio jumps to 0.70, falls back to 0.53, and settles near 0.8 within ten milliseconds. The dip is the overshoot from the table.

{{widget ao | A working adaptive optics system. Left: the wave after the mirror. Middle and right: the star, now and in a long exposure. | ao-p | The same air above an 8 m telescope with four systems. Top: the wave after the mirror. Bottom: the star in a long exposure. Simulated. Each change of one setting costs a large part of the peak.}}

The live version of {@fig:ao} starts with a good system, with a Strehl ratio near 0.9. The printed one starts with a similar system and changes one thing at a time. Break it in the live one:

1. **Press "Loop open", then "Restart exposure".** The star becomes a cloud of speckles, and the long exposure becomes a wide blur. Close the loop, and restart again.
2. **Lower the actuators to 5.** The Strehl ratio falls to about 0.2. The mirror is too stiff for the fine dents.
3. **Go back to 16, and lower the wavelength to 0.5 µm.** The same machine, in the same air, is now almost useless. Then raise the actuators to 40, and the star comes back.
4. **At 2.2 µm, set the delay to 10 ms and the wind to 30 m/s.** Either one alone does little harm. Together they do.

::: cards
Q: Why does the sensor sit behind the deformable mirror and not in front of it?
A: It sees what is left over. Errors of the mirror are then seen and corrected too, so the machine need not be exact.
Q: Why is the loop gain less than 1?
A: The measurement is late and noisy. Full correction of an out-of-date error overshoots and makes the loop unstable.
Q: Why must the gain not be too low either?
A: The air keeps changing, and a slow loop falls behind it.
:::

## What limits it

The simulated system reached 0.82. Where did the rest go? And why did the live one fail in green light? Each imperfection leaves some error, and independent errors add as squares ({@ch:flaws}). So work out the square $\sigma^2$ for each one, in radians squared, add them up, and {@eq:strehl} gives the Strehl ratio, $\e^{-\sigma^2}$.

| What is left over | Its size $\sigma^2$ | Cure |
|---|---|---|
| **Fine dents.** Actuators a distance $d$ apart cannot make anything finer | $0.28\,(d/r_0)^{5/3}$ | more actuators |
| **Late news.** The air has moved on for a time $\tau$ | $(\tau/\tau_0)^{5/3}$ | faster loop, prediction |
| **Wrong direction.** The star that is measured is an angle $\theta$ away from the target | $(\theta/\theta_0)^{5/3}$ | closer star, several stars |
| **Noise.** Each spot is made of few photons | $\propto 1/N_{\text{photons}}$ | brighter star |

You have met $r_0$, $\tau_0$ and $\theta_0$ in {@ch:air}: the width, the lifetime and the angle over which the air stays about the same. The table says that you must keep $d$, $\tau$ and $\theta$ smaller than these three.^[The number 0.28 is for a thin mirror that bends smoothly between its actuators. All the powers of 5/3 come from the same law of turbulence. For example, air that moves by $v\tau$ changes the wave by $6.88\,(v\tau/r_0)^{5/3}$, and $\tau_0$ is defined so that this equals $(\tau/\tau_0)^{5/3}$.]

Try it on the listing, at 2.2 µm:

- **Fine dents.** The actuators are $d = 0.5$ m apart, and $r_0 = 0.75$ m. So $\sigma^2 = 0.28\times(0.5/0.75)^{5/3} = 0.14$.
- **Late news.** The wind of 12 m/s gives $\tau_0 = 0.31\times0.75/12 = 20$ ms. With a gain of 0.45 the loop trails the air by about $1/0.45 = 2.2$ steps, or 2.2 ms.^[If the dent grows by the same amount $v$ in each step, the error settles where the correction $g\,e$ equals $v$. So $e = v/g$: the loop is $1/g$ steps behind.] So $\sigma^2 = (2.2/20)^{5/3} = 0.03$.
- **Wrong direction.** None, because the target is the guide star itself.
- **Noise.** With the noise set to zero, the program gives almost the same Strehl ratio, so this is below 0.01.

The sum is about 0.17, and $\e^{-0.17} = 0.84$. The program printed 0.82. The rest is mostly a small fault of the sensor that the table leaves out: a lens averages over everything finer than itself, and takes some of the fine dents for coarse ones.

### Why green light is so hard

Now keep everything as it is and look at the star in green light, at 0.5 µm. The leftover error is the same in nanometres, but a wavelength is 4.4 times shorter. All the angles are 4.4 times larger, and their squares 19 times. So $\sigma^2$ is $19\times0.17 = 3.3$, and the Strehl ratio is 0.04. **A nearly perfect correction in the infrared is almost no correction in green light.**

{{fig aocolor | The Strehl ratio for three amounts of leftover error, from {@eq:strehl}. The same error matters less and less towards long waves.}}

To do as well in green light you would need actuators every 10 cm in place of every 50 cm, so about 28 times as many, all of them running 6 times faster. This is why adaptive optics began in the infrared. In {@fig:aocolor}, a system that leaves 150 nm is good at 2.2 µm, fair at 1 µm and poor in visible light. Only the best, on very bright stars, bring visible light into reach.

::: cards
Q: Name the four main error terms in adaptive optics.
A: Fitting (actuator spacing), delay, angle to the guide star, and sensor noise.
Q: Why is adaptive optics easier in the infrared than in green light?
A: The leftover error in nanometres is a smaller fraction of the wavelength. In other words, r₀, τ₀ and θ₀ are all larger.
:::

## Making your own star

More actuators and faster computers can be bought. Starlight cannot. The sensor needs a **guide star**, and it wants a great deal of light from it.

Count the photons. Behind each small lens there is a piece of the main mirror of 0.5 m by 0.5 m, and it collects light for one millisecond. From a star of magnitude 0, {@eq:photons} promises $8.8\times10^9\times0.25\times0.001 = 2.2$ million photons in a green filter. Suppose that the detector registers 30% of them, 660,000. From a star of magnitude 9.5, which is $10^{0.4\times9.5}$ or 6,300 times fainter, there are about 100 left.

Is 100 enough? The spot is blurred by the air to about 0.8″, so single photons land with a scatter of some 0.34″ around its middle. The average of 100 photons is ten times better, 0.034″. Across half a metre that is an error of 80 nm in the wave. The loop averages over several measurements and brings it down further. So 100 photons are enough, and 10 would be poor.

A wider filter and a slower loop help. With such means the Keck telescopes can use stars down to about magnitude 13.5. Babcock's oil film would have needed magnitude 6. But the star must also be close to the target, within about 30″ at the Keck. Look through a tube 1′ wide at a random spot in the sky, and you will rarely find such a star. **For 99% of the sky there is no star good enough.**

So astronomers make stars. Around 90 km above the ground there is a thin layer of air that contains sodium atoms. These atoms take up yellow light of 589 nm, the colour of old street lamps, and send it out again in all directions. A laser of exactly this colour, fired from the telescope, makes a small glowing spot up there. That is a **laser guide star**. You can put it wherever you want to look.

The laser does nothing to the air. It neither calms it nor clears a path. It only provides something to measure.

{{fig aomodes wide | Which air does the light of the guide star cross? Blue: the column of air that the target's light comes through. The heights are not to scale.}}

A laser star has two faults:

- **It is too close.** A real star is so far away that its light comes down as a straight column, as wide as the mirror. The light from a spot 90 km up comes down as a cone. At a height of 10 km the cone over an 8 m mirror is $8\times(1-10/90) = 7.1$ m wide. So the outermost 45 cm of the column, all around, are never measured, and the rest is measured in slightly the wrong place. This is the **cone effect**. For a mirror of 39 m the missing ring is 2.2 m wide.
- **It cannot show a lean of the whole wave.** Air that leans everywhere to one side bends the laser beam on the way up. It bends the light back by the same angle on the way down. So the spot always seems to be where you aimed, however much the stars are dancing. You still need a real star for that one measurement. But now the light of the whole mirror can go into one spot, so the star may be much fainter. At the Keck, magnitude 19 has been enough.

### More lasers

The answer to the cone is more cones. In the middle panel of {@fig:aomodes} one laser star leaves the edges of the high air dark. On the right, three of them fill the column. Now each piece of high air is crossed by several beams at different angles. If a dent is low, all the laser stars see it in the same part of the mirror. If it is high, each sees it shifted by a different amount. From the shifts a computer works out which dent lies at which height. A hospital scanner finds the inside of a body in the same way, from pictures taken at many angles, and both are called **tomography**.

What you then do with the known air depends on what you want:

| You want | So you correct | Name |
|---|---|---|
| one very sharp point | the exact column towards the target | laser tomography |
| a sharp field, an arcminute or two wide | two or three layers of air, each with a flexible mirror of its own | multi-conjugate |
| a somewhat sharper field, several arcminutes wide | only the air near the ground, which all the directions share | ground-layer |
| the best possible point, to see a planet beside its star | the star's own light, with very many actuators | extreme |

{@ch:planets} comes back to the last one.

The largest system of all is being built into the Extremely Large Telescope in Chile, with a main mirror 39 m wide. For one actuator every half metre, such a mirror needs about 4,800. Its flexible fourth mirror, 2.4 m wide and less than 2 mm thick, has more than 5,000. It floats on magnetic forces and can change its shape 1,000 times a second. As of December 2026, first light is planned for 2029.

::: cards
Q: Why can adaptive optics with natural stars reach only about 1% of the sky?
A: The guide star must be bright, to beat the noise, and within about half an arcminute of the target, so that its light crosses the same air.
Q: What is a laser guide star and what can it not measure?
A: A spot of sodium atoms 90 km up, lit by a laser. It cannot measure overall tip and tilt, and because it is near it suffers the cone effect.
Q: Why use several laser guide stars?
A: Their cones cross the high air at different angles, so a computer can work out which dent lies at which height.
:::

## What it is good for

The centre of our galaxy is hidden behind dust that infrared light can pass. Without correction, the crowd of stars there is blurred to about 0.5″ at best. With adaptive optics, the 10 m Keck telescope separates them at 0.05″. Two teams, led by Andrea Ghez and Reinhard Genzel, followed single stars there for decades. One of them, called S2, goes around in 16 years, and it circles a point where nothing is seen. From the size and period of such orbits follows the mass at that point: about four million Suns, in a region no larger than the solar system. The best explanation is a black hole. Ghez and Genzel shared the Nobel Prize in Physics in 2020.

Sharpness brings a second gain. A faint star has to be found against the glow of the sky, and a sharper image of the star covers less sky. At 2.2 µm the seeing in our example is 0.59″, and an 8 m telescope at its limit makes a star of 0.057″. The star then sits on about 100 times less sky.

::: key
Adaptive optics concentrates light. For faint points against a bright sky the required exposure falls as $1/D^4$ instead of $1/D^2$ ({@ch:noise}). That is the case for giant telescopes in one sentence, and it holds only if adaptive optics works.
:::

So the light of a distant star, crumpled in the last moments of its journey, can be flattened again and brought to a small, sharp spot. But look at what the whole machine depends on: a hundred photons behind each lens, a thousand times a second. If the detector misses half of them, you need a guide star twice as bright, and there are fewer of those. In the camera, too, every photon that is missed has travelled for nothing. So how do you catch a photon, and how do you count it? That is the subject of {@ch:detectors}.

::: problems
P: A row of four lenses, each covering 0.5 m of the main mirror, shows spots shifted by 0.1″, 0.3″, −0.2″ and −0.2″. How high is the wave at the end of each lens, compared with the start of the row? How far must the deformable mirror move at the highest point?
S: A lean of 1″ makes 2.4 µm across 0.5 m. So the steps are 0.24, 0.73, −0.48 and −0.48 µm, and the heights are 0.24, 0.97, 0.48 and 0.00 µm. The wave ends as high as it began. At the highest point, after the second lens, the mirror must move by half of 0.97 µm, so 0.48 µm.
P: You want the fitting error alone to allow a Strehl ratio of 0.9 at 2.2 µm, where $r_0 = 0.6$ m. What actuator spacing do you need, and how many actuators on an 8 m mirror? Repeat for 0.55 µm.
S: $\sigma^2 = -\ln 0.9 = 0.105$, so $(d/r_0)^{5/3} = 0.376$ and $d = 0.556\,r_0 = 0.33$ m. That is $\frac\pi4(8/0.33)^2 \approx 450$ actuators. At 0.55 µm, $r_0$ is $4^{1.2} = 5.3$ times smaller, so you need 28 times more: about 12,600, running 5 times faster.
P: How bright must a star be to give 100 detected photons to each 0.5 m subaperture every 2 ms, if 30% of the photons in the green filter of {@eq:photons} are detected?
S: $8.8\times10^9\times0.25\times0.3\times0.002 = 1.3\times10^6$ photons at magnitude 0. Dropping to 100 is a factor of $1.3\times10^4$, or 10.3 magnitudes. A filter 2.5 times wider gains about another magnitude.
P: The system of the listing uses a guide star 10″ away from the target. Take $\theta_0 = 0.31\,r_0/\bar h$ with $\bar h = 5$ km. What Strehl ratio do you expect at the target?
S: $\theta_0 = 0.31\times0.75/5000 = 4.7\times10^{-5}$ rad, or 9.6″. So the angle adds $(10/9.6)^{5/3} = 1.07$ to $\sigma^2$, the total is $0.17+1.07 = 1.24$, and the Strehl ratio is about 0.29. The guide star itself still has 0.84.
P: In the listing, set `gain=0.9` and `delay=2`. What happens, and why?
S: The Strehl ratio falls to zero. With `delay=1` the same gain still gives 0.76. The loop corrects errors that it has already corrected but has not yet seen the effect of. The longer the delay, the smaller the largest stable gain: 1 for one step, 0.62 for two. You can see the same in {@fig:gain}.
:::
