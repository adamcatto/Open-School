---
id: rays
n: 2
part: Seeing
title: Bending light to a point
lede: One principle, that light from a star must take equal time along every path, designs every lens and mirror in this booklet.
---

A wide opening catches a lot of light. That was the first job of a telescope in {@ch:why}, and a bucket would do it. But a bucket of light is not a picture. The light of one star falls on the whole width of the opening, metres across, and so does the light of every other star, all mixed together. How do you gather the light of each star into a point of its own?

The answer fits in one sentence: **give all the light from one star the same travel time to one spot**. This chapter shows why that works. Then it uses the rule to shape a lens and a mirror, to find where each star lands in the picture, and to see what an eyepiece adds. At the end we meet a limit that no telescope can beat, however well it is made.

## What a picture needs

Hold a sheet of white card up to the night sky. Starlight falls on it, but no picture of the sky appears. The reason is that every spot on the card receives light from every star. To get a picture, each spot must receive light from only *one* direction.

The simplest way to arrange that is a tiny hole in a dark box. Light travels in straight lines, so the light from one star passes through the hole and hits the card behind it in one small spot. Light from another star comes in at another angle and hits another spot. This is a pinhole camera, and it makes a true picture, upside down. But it gives up nearly all the light, because the hole must be small. Make the hole wider to catch more, and each spot grows as wide as the hole. The spots overlap, and the picture dissolves.

So the two jobs of {@ch:why} pull in opposite directions. Collecting light needs a wide opening, and telling directions apart needs a narrow one. A **lens** does both. It bends all the light that comes from one direction, over its whole width, to a single point, the **focus**.

{{widget image | Seven stars, the Plough or Big Dipper, shine through an opening onto a card, computed for a lens that focuses at 100 mm. The picture on the right is brightened so that you can always see it, and the first reading says how much light there really is. | image-p | The same seven stars, the Plough or Big Dipper, fall on a card in four ways. A wide hole blurs them together. A tiny hole separates them but lets in 1% of the light. A lens does both jobs. Covering half of the lens costs half of the light, and no part of the picture is lost. Computed; each picture is printed with its own exposure.}}

{@fig:image} compares the three. In the live version, try this:

1. Move the card until each star is a point. That happens at one distance only, 100 mm behind this lens.
2. Take the lens away. Then make the opening as narrow as it goes. The stars come back, but only 0.16% of the light is left.
3. Put the lens back, with the opening wide and the card at 100 mm. Before you cover the upper half of the lens, guess what will happen to the picture.

Many people expect half of the picture to go. In one survey of 940 students starting an engineering degree, two out of three said so, and one in eight gave the right answer: the picture stays whole and gets darker. Every part of the lens receives light from every star, and sends it to that star's point. So each part of the lens makes the whole picture, and the parts add up. This is good news for telescopes. Many of them have a second mirror hanging in front of the main one ({@ch:designs}). It costs some light, but leaves no hole in the picture.

::: cards
Q: Why is there no picture on a bare card held up to the sky?
A: Every spot on the card receives light from every star. A picture needs each spot to receive light from one direction only.
Q: You cover the upper half of a camera's lens. What happens to a picture that was in focus?
A: It stays whole and gets half as bright. Every part of the lens sends light to every point of the picture.
:::

## Flat crests from far away

How must a lens be shaped to do this? For that we need to know what arrives, and here it helps to think of light as a wave. Drop a stone in a pond, and rings run outward. Each ring is a **crest**, and the distance from one crest to the next is the **wavelength**. Light spreads from a lamp in the same way, with crests that are growing spheres. For green light the wavelength is 550 nm, so about 1,800 crests fit in a millimetre.

The direction in which the light travels is always at right angles to the crests. A line drawn in that direction is a **ray**. Rays and crests are two ways to draw the same light, and we will switch between them.

{{fig flat wide | Crests from a lamp are parts of spheres. The further away the lamp is, the flatter the part that reaches an opening. From a star, the crests are flat and the rays are parallel.}}

A small piece of a huge sphere looks flat, as the ground does under your feet. For a lamp 10 m away, a crest is still curved: over a lens 10 cm wide, its middle is 0.13 mm ahead of its edge. That is 230 wavelengths. For Vega, at 25 light years, even over a mirror 8 m wide, the middle is ahead by far less than the size of an atomic nucleus.^[A sphere of radius $d$ falls behind its flat tangent by $r^2/2d$ at a distance $r$ from the middle. For the lamp that is $(5\text{ cm})^2/(2\times10\text{ m}) = 0.125$ mm. For Vega it is $(4\text{ m})^2/(2\times2.4\times10^{17}\text{ m})$, about $3\times10^{-17}$ m.] So we may take it as a fact: **light from a star arrives as flat crests, with parallel rays**.

Now think of the lamp again, and run the film backwards. The spheres shrink, and all their light closes in on one point. That is what we want to happen behind the lens. The task is now precise: *turn flat crests into curved ones that shrink to a point*.

## Slowing light bends it

To reshape a crest, we must hold up some parts of it more than others. Glass can do that, because light travels more slowly in glass than in empty space. The factor is called the **refractive index**, $n$. Ordinary glass has $n \approx 1.5$, so light covers 30 cm in a billionth of a second in empty space and 20 cm in glass. For water $n$ is 1.33, and for diamond 2.42. For air it is 1.0003, so close to 1 that we can ignore it in this chapter.^[Why slower? The light shakes the electric charges in the glass, and they send out weak waves of their own. All these waves add up to one wave whose crests advance more slowly.]

What happens to a crest that meets the glass at an angle? Picture a marching band that walks from a road into mud, at a slant. The marchers at one end of a row reach the mud first and slow down, while those at the other end still march at full speed. So the row swings round, and the band walks off in a new direction. A crest of light does the same.

{{fig refraction wide | Left: crests (blue) crowd together in glass, so the direction of travel (red) bends. Right: a lens is thickest in the middle, so it delays the middle of each crest most. Flat crests leave curved and close in on the focus.}}

How much does it bend? Look at the surface of the glass on the left of {@fig:refraction}. Each crest in the air joins on to a crest in the glass, because it is one crest, partly in and partly out. So along the surface, the crests have the same spacing seen from above and from below. Inside the glass the crests are closer together, by the factor $n$, since each one covers less ground before the next one sets off. Closer crests can keep the same spacing along the surface only if they are tilted less.

To put that in symbols, measure the angles $\theta_1$ and $\theta_2$ from the dashed line, which stands at right angles to the surface. Crests a distance $\lambda$ apart that are tilted by $\theta$ cut the surface at points $\lambda/\sin\theta$ apart. The spacing must match, so $\lambda_1/\sin\theta_1 = \lambda_2/\sin\theta_2$. Each wavelength is the one in empty space divided by $n$, and we get **Snell's law**:

$$n_1 \sin\theta_1 = n_2\sin\theta_2.$$ {#eq:snell}

Try it on the figure. The light arrives at $\theta_1 = 45^\circ$, from air with $n_1 = 1$ into glass with $n_2 = 1.5$. Then $\sin\theta_2 = 0.707/1.5 = 0.471$, so $\theta_2 = 28^\circ$. Light that arrives straight on, at $\theta_1 = 0$, slows down but does not turn, because the whole crest slows at once. On the way out of the glass everything runs in reverse, and the ray bends away from the dashed line again.

::: cards
Q: What does it mean that glass has a refractive index of 1.5?
A: Light travels 1.5 times more slowly in it than in empty space, and its crests are 1.5 times closer together.
Q: Why does light bend when it enters glass at an angle?
A: One end of each crest enters first and slows first, so the crest swings round.
:::

## The quickest way

We could now shape a lens with Snell's law, by following rays one at a time and turning each surface until every ray hits the target. There is a shorter way, and it starts with a question that seems to have nothing to do with lenses. *Of all the ways from here to there, which one takes the least time?*

Put a lamp in the air and a target in a block of glass. The straight line between them is the shortest way. Is it also the quickest? Light is slow in the glass. So it may save time to go a little further through the air, if that makes the way through the glass shorter. A lifeguard makes the same choice when someone calls for help from the water, off to one side. It pays to run further along the beach, because swimming is slow.

{{widget quickest | A lamp in air, 10 cm above a block of glass, and a target 10 cm below the surface and 15.35 cm to the side. The path you see is only one of the possible ones. Move the place of entry until the time is shortest, and compare the last two readings. | quickest-p | Left: four of the possible ways from a lamp in air to a target in glass. Right: the time each takes, in picoseconds (millionths of a millionth of a second). The straight line (2) is the shortest way. The quickest (3) enters the glass at 45° and goes on at 28°, as Snell's law says. Near the bottom of the curve, a small change of route hardly changes the time.}}

In {@fig:quickest}, find the quickest way by hand before you press the button. Then look at $\sin\theta_1$ and $n\sin\theta_2$. They are equal at the quickest place and nowhere else. **The quickest way is the one that Snell's law picks.** The straight line takes 1,051 ps and the bent one 1,039 ps.

This is **Fermat's principle**, after Pierre de Fermat, who stated it in the 1600s. But how can light know which way is quickest before it has tried them all? It does not need to know. The light spreads out as a wave and goes all the ways. Look at the curve of times. Near its lowest point the curve is flat, so neighbouring ways take almost the same time. Light that comes by these ways arrives in step, crest on crest, and adds up. Away from the lowest point, each way takes noticeably longer than the one beside it. There, crests arrive together with troughs, and the light cancels. What survives is the light around the quickest way, and that is the ray we see.

::: math From the shortest time to Snell's law
Let the light enter the glass at a distance $x$ along the surface. Move this point by a tiny step $\Delta x$ towards the target. The path in the air gets longer by $\Delta x\,\sin\theta_1$, and the path in the glass gets shorter by $\Delta x\,\sin\theta_2$. As light in a material of index $n$ needs the time $n/c$ for each metre, the total time changes by

$$\Delta t = \frac{\Delta x}{c}\,\left(n_1\sin\theta_1 - n_2\sin\theta_2\right).$$

At the lowest point of the curve a tiny step makes no difference. So $\Delta t = 0$, and that is {@eq:snell}. (In some arrangements of mirrors the ray sits at the top of such a curve and not at the bottom. What matters is that the curve is flat there, so that the neighbours arrive in step.)
:::

## Equal time makes a focus

Now we can say what a lens must do. In {@fig:quickest} only a narrow bundle of ways arrives in step. For a bright point of light we want *all* the light that enters the opening to arrive in step. That happens if **every way from the flat crest to the focus takes the same time**. Then no way is quicker than the others, light takes them all, and at the focus all of it adds up.

The way through the middle of a lens is the shortest, and the ways through the edge are longer. To make the times equal, we must hold up the light in the middle. So a lens has to be thickest there.

{{fig evenout wide | A lens with its flat side to the star, with the exact shape computed from equal times. The way near the edge is long but almost all in air. The way through the middle is shorter, with more of it in glass, where light is slow. All the times add up to the same. The lens is drawn much thicker than usual.}}

How much glass does that take? Say we want a lens 100 mm wide that brings starlight together 1 m behind it. From its edge, 50 mm off the middle, the way to the focus is $\sqrt{1000^2 + 50^2} = 1001.25$ mm long. So the light from the edge has 1.25 mm further to go than the light from the middle. Each millimetre of glass costs as much time as 1.5 mm of air, so it delays the light by half a millimetre's worth. To make up for 1.25 mm, the middle must be 2.5 mm thicker than the edge. That small bulge is the whole lens. No ray had to be traced to find it.

The line through the middle of the lens, at right angles to it, is its **axis**, and the distance from the lens to the focus is the **focal length**, $f$. The lens in our example has $f = 1$ m. Strongly curved lenses have a short focal length.

::: math The bulge of a lens
Let $r$ be the distance from the axis. For $r$ much smaller than $f$, the extra way from there to the focus is $\sqrt{f^2 + r^2} - f \approx r^2/2f$. A thickness $t$ of glass delays light as much as an extra way $(n-1)\,t$ through air. So the middle must be thicker than the glass at $r$ by

$$t = \frac{r^2}{2f\,(n-1)}.$$

Check the example: $50^2/(2\times1000\times0.5) = 2.5$ mm. Keep an eye on the $n$ in this formula. It will cause trouble at the end of the chapter.
:::

::: cards
Q: State Fermat's principle as it applies to forming the image of a star.
A: Every path from a flat incoming wave crest to the focus must take the same time, so the light arrives in step.
Q: Why is a lens that focuses light thickest in the middle?
A: The way through the middle is the shortest. The extra glass, where light is slow, delays the light there until all the times are equal.
:::

## A mirror that focuses

A mirror can do the same job without any glass in the way. When light bounces off a mirror it stays in the air at one speed, so equal times mean equal *lengths*. Think of a mirror that lies on the ground and looks straight up at a star. Flat crests come down. The light goes down to the mirror and then up to the focus above it, and every way down and up must have the same length.

A flat mirror cannot do that. The light that lands far from the middle has further to go to reach the focus. To shorten its way, raise the mirror there. How high? A computer can find out by trial. This program takes a mirror 8 m wide with its focus 16 m up. At each distance $r$ from the middle it raises the mirror until the way is as long as the way through the middle.

{{code equal_time.py | Let equal time find the shape of a mirror}}

The first column of heights comes from nothing but equal lengths. At 4 m from the middle, the mirror must be 250 mm higher than in the middle. The next column is the formula $z = r^2/4f$, and it agrees every time. A curve in which the height grows with the square of the distance is a **parabola**. Spin it round its axis and you have a **paraboloid**, the shape of nearly every telescope's main mirror, satellite dish and car headlamp. (In a headlamp the light runs the other way: a small lamp at the focus makes a parallel beam.)

::: math The mirror that focuses perfectly
Put the bottom of the mirror at the origin and the focus at height $f$. A ray at distance $r$ from the axis comes down to the mirror at height $z$ and then travels to the focus. Measured from some high flat crest at height $H$, the path is

$$ (H - z) + \sqrt{r^2 + (f - z)^2}.$$

The ray along the axis ($r = 0$, $z = 0$) travels $H + f$. Set the two equal:

$$\sqrt{r^2 + (f-z)^2} = f + z \;\Rightarrow\; r^2 + f^2 - 2fz + z^2 = f^2 + 2fz + z^2 \;\Rightarrow\; z = \frac{r^2}{4f}.$$

Nothing was left out as small, so the paraboloid is exact at any width.
:::

{{fig fermat wide | Left: a paraboloid makes every path from a flat crest to the focus the same length. Right: a sphere, which is far easier to make, brings rays from its rim to a focus too close to the mirror.}}

The last column of the program is a sphere. You get one when you grind two surfaces together at random, because only spheres fit each other in every position. So it is the natural shape for glass workers. Near the middle, sphere and paraboloid are almost the same. Towards the rim the sphere curls up too fast. {@fig:fermat} shows what follows, called **spherical aberration**: rays from the rim meet too close to the mirror, and there is no single focus.

At the rim of the 8 m mirror the sphere is off by about 1 mm. That sounds harmless until you compare it with the light, as the last lines of the program do. It is 1,800 wavelengths, so the light from the rim is hopelessly out of step. For a mirror only 33 mm wide and a focal length of 15 cm, the difference is 0.6 of a wavelength. Newton's first telescope, of 1668, was about this small. He used a sphere, and at that size the difference hardly mattered. For a large telescope it matters a great deal. {@ch:flaws} works out how exact a mirror has to be.

::: cards
Q: What mirror shape focuses light from a star on its axis to a perfect point, and what is its equation?
A: A paraboloid, z = r²/4f.
Q: Why does a spherical mirror fail to focus starlight to one point?
A: Its rim rises more than a paraboloid's. Light from the rim has a shorter way, and its rays cross too close to the mirror. This is spherical aberration.
:::

## Angles become positions

So far there was one star, straight ahead. Now add a second star, slightly off to one side. Its crests are flat too, but they arrive tilted. At the old focus its light is out of step, because the side of the lens that a tilted crest reaches first is now ahead. There is another spot, a little to the side, where the times are equal again, or very nearly.^[Very nearly, not exactly. The further off the axis a star is, the worse the match. {@ch:designs} shows the blur that this makes, and how to fight it.] The second star has its focus there. This is the one fact to remember about imaging: **a telescope turns direction into position**.

{{fig platescale wide | Two stars, one straight ahead (blue) and one at angle θ (red). Rays through the centre of the lens are not bent, so the second image lands a distance fθ away.}}

How far to the side? All the light from the second star meets at one point, so we may follow whichever ray is easiest. That is the one through the centre of the lens in {@fig:platescale}. There the two faces of the lens are parallel, as in a window pane, so the ray leaves in the direction in which it came. It runs straight on for a distance $f$ at the angle $\theta$, and lands at

$$s = f\,\theta \qquad\text{and the plate scale is}\qquad \frac{206{,}265''}{f}\ \text{per unit length.}$$ {#eq:platescale}

Here $\theta$ is in radians, which is why the number of arcseconds in a radian appears. The **plate scale** says how much sky fits on each millimetre of the detector. ("Plate" is from the days when the detector was a glass plate with a coat of light-sensitive paint.) Only the focal length counts. The width of the lens is not in the formula: it sets how bright the picture is, and not how large.

Try it on the Moon, which is half a degree across, or 0.0087 radians:

| Focal length | Image of the Moon | One arcsecond becomes |
|---|---|---|
| 50 mm, an ordinary camera lens | 0.44 mm | 0.24 µm |
| 1 m, a small telescope | 8.7 mm | 4.8 µm |
| 10 m, a large one | 87 mm | 48 µm |

This is why the Moon comes out so small in holiday photographs. A long focal length gives large, spread-out images; a short one packs more sky onto the same detector.

Look at {@fig:platescale} once more. The red star is *above* the blue one in the sky, and its image is *below*. Every image that one lens or mirror makes is upside down. In space there is no up, so astronomers do not mind.

::: cards
Q: Two stars are separated by angle θ. How far apart are their images at focal length f?
A: s = f θ, with θ in radians.
Q: You replace a telescope's mirror with one twice as wide and with the same focal length. How does the size of the Moon's image change?
A: Not at all. The size depends only on the focal length. The image gets four times brighter.
:::

## Adding an eyepiece

A camera can sit at the focus and record the picture. Why can't you put your eye there? Because your eye is a camera too. It has a lens of its own, with a detector behind it, the retina. A relaxed eye is set for things far away: it brings *parallel* light to a point. At the focus of the telescope the light is not parallel. It closes in and then spreads out again.

What you can do is look at the picture from behind, with a magnifying glass. Any lens makes parallel light of a point that sits at its focus: this is {@fig:platescale} with the light running backwards. So put a second lens, the **eyepiece**, one of its own focal lengths behind the picture. Each star's point becomes a parallel beam again, and your eye can deal with it. The first lens or mirror, the one that faces the sky, is called the **objective**.

What have we gained? Parallel light went in and parallel light comes out. But the *angles* have changed. Take the small telescope with $f = 1$ m. The Moon's image is 8.7 mm wide. Look at it through an eyepiece with a focal length of 25 mm. By the same rule as before, 8.7 mm at a distance of 25 mm is an angle of $8.7/25 = 0.35$ radians, or 20 degrees. The Moon in the sky is half a degree wide. It has grown 40 times, and 40 is just $1000/25$.

In general, an angle $\theta$ in the sky becomes $s = f_{\text{objective}}\,\theta$ in the picture, and $s/f_{\text{eyepiece}}$ for the eye. The ratio of the two angles is the **magnification** $M$:

$$M = \frac{f_{\text{objective}}}{f_{\text{eyepiece}}}, \qquad d_{\text{exit}} = \frac{D}{M}.$$ {#eq:magnification}

{{widget telescope | Light from two stars through a two-lens telescope. Angles and the eyepiece are exaggerated for clarity; the readings below are exact. Shorten the eyepiece's focal length and watch the magnification rise while the beam entering your eye shrinks. | telescope-p | Two stars (blue, red) through a two-lens telescope with three eyepieces. A shorter eyepiece makes the red beam leave at a steeper angle, which is magnification, and makes both beams thinner. Lengths are in units of an arbitrary scale; the objective is 1.6 wide.}}

The second half of the equation is about the beam that leaves the eyepiece. Follow the two outermost blue rays in {@fig:telescope}. They cross at the focus and make two triangles, a long one on the side of the objective and a short one on the side of the eyepiece. The triangles have the same shape. The long one is $f_{\text{objective}}$ long and $D$ wide, and the short one is $f_{\text{eyepiece}}$ long. So the beam comes out narrower than it went in, by the same factor $M$. Its width $d_{\text{exit}}$ is called the **exit pupil**. You can see it. Point a pair of binoculars at a bright wall, hold them at arm's length, and look for a small bright disc floating in each eyepiece.

So a telescope does two things at once: it makes angles $M$ times larger and beams $M$ times narrower. You cannot have one without the other.

## How much magnification is useful?

Since the eyepiece sets the magnification, and eyepieces can be swapped, you can have any magnification you like. The exit pupil tells you which ones make sense. Take a telescope with an opening of $D = 200$ mm.

**Too little.** In the dark your own pupil opens to about 7 mm. If the beam from the eyepiece is wider than that, some of it lands on your iris and is lost. The beam is 7 mm wide at $M = 200/7 = 29$. Below that, part of the mirror collects light that never gets into your eye.

**Too much.** {@ch:diffraction} will show that a 200 mm opening cannot separate details finer than about 0.7″. The eye separates about 60″. So by 100×, the finest detail in the picture is as large as your eye needs, and a little more makes it comfortable. At 400× it is 280″ wide, nearly five times what the eye needs. Beyond that you only enlarge a blur. The exit pupil is then 0.5 mm wide.

So the useful range for a telescope of $D$ millimetres runs from about $M = D/7$ to $M = 2D$, whatever the box says. For the toy telescope in {@ch:why}, with $D = 60$ mm, it ends at 120×, not at 600×.

::: cards
Q: Why does a telescope for the eye need an eyepiece?
A: A relaxed eye focuses parallel light. The eyepiece turns each point of the image back into a parallel beam, at a larger angle.
Q: What is the magnification of a telescope with objective focal length F₁ and eyepiece focal length F₂?
A: F₁ / F₂.
Q: What is the exit pupil, and how wide is it?
A: The beam that leaves the eyepiece. It is D/M wide: the opening divided by the magnification.
:::

## Focal ratio: how bright is the picture?

Back to the camera at the focus. How long must it collect light? That depends on what it looks at.

A star is a point. All its light goes to one small spot, so what counts is how much light the opening catches, $D^2$. The focal length makes no difference.

A nebula is a glowing cloud of gas, wide enough to cover many pixels of the detector. So does the glow of the sky itself. We call such a thing an **extended source**. Its light is spread over the picture, and by {@eq:platescale} a picture twice as wide needs twice the focal length. The same light then covers four times the area. So the light on each pixel grows as $D^2$ and falls as $f^2$. Only the ratio matters:

$$F = \frac{f}{D}, \qquad \text{light per pixel from an extended source} \propto \frac{D^2}{f^2} = \frac{1}{F^2}.$$

$F$ is the **focal ratio**, written "f/8" for $F = 8$. It is the slimness of the cone of light that runs to the focus. A small $F$ means a short, fat cone and a bright picture that needs only a short exposure. That is why photographers call low-$F$ lenses "fast".

Three telescopes show the difference. All numbers are relative to the first one:

| Opening | Focal length | Focal ratio | Light from a star | Nebula, light per pixel | Moon's image |
|---|---|---|---|---|---|
| 100 mm | 500 mm | f/5 | 1 | 1 | 4.4 mm |
| 200 mm | 1000 mm | f/5 | 4 | 1 | 8.7 mm |
| 200 mm | 2000 mm | f/10 | 4 | 1/4 | 17 mm |

Compare the first two rows. The second telescope catches four times as much light, and yet each of its pixels gets no more light from the nebula. The extra light went into making the picture larger. For the stars, everything counts. The third row has the same opening with a slimmer cone, and it needs four times the exposure for the nebula.

## Why no telescope can brighten the Milky Way

The second row of the table hides something odd. Buy a telescope twice as wide and of the same focal ratio, and the nebula is no brighter on the detector. Is it better for the eye? A 200 mm telescope catches $(200/7)^2 = 816$ times as much light as your bare pupil. Surely the Milky Way must look far brighter through it?

It does not. To get all that light into your eye you need a beam no wider than 7 mm, so a magnification of at least 29. But magnifying 29 times makes each patch of the sky 29 times as wide and 29 times as high. It covers $29^2$ times the area on your retina, and that is the same factor of 816. You receive 816 times the light, spread over 816 times the area. Each patch looks *exactly as bright* as with the bare eye. (In practice a little less, since no mirror or lens passes all the light.)

{{fig eyeview wide | What the eye sees through a perfect 200 mm telescope, compared with the bare eye, with a pupil of 7 mm. A star gets brighter until all the light fits through the pupil. A patch of a nebula never gets brighter than it was, and too much magnification makes it fainter. The line for the star holds as long as it still looks like a point.}}

Could another magnification do better? {@fig:eyeview} tries them all. With less, the beam is wider than your pupil, so you lose light and spread it less, and the two cancel. With more, the same light is spread even wider, and the patch gets fainter. At 75× it has a seventh of its natural brightness.

The brightness of each patch has a name, **surface brightness**: the light received per unit area from each unit of area on the sky. The rule holds for every arrangement of lenses and mirrors.

::: key
A telescope can make a glowing patch of sky look **bigger**, but never brighter for its size. It can make a star **brighter**, because a star stays a point.
:::

::: math Why no telescope can make the sky brighter
Take a patch of sky of solid angle $\Omega$ (its area measured on the sky). A telescope of area $A$ collects light in proportion to the product $A\,\Omega$, called the **étendue**. Push that light through any set of lossless lenses and mirrors, and {@eq:magnification} says beams get narrower by $M$ while angles get larger by $M$. Area falls by $M^2$, solid angle rises by $M^2$, and

$$A_1\,\Omega_1 = A_2\,\Omega_2.$$

The étendue is conserved. So the light per unit area *per unit solid angle*, the surface brightness, cannot increase.

That argument covers only simple telescopes. Could a cleverer arrangement do it? No, and heat tells us why. Focus sunlight on a speck of dust with a burning glass. Seen from the speck, the lens is filled with Sun. The lens has not made the Sun brighter. It has made it look bigger, and so the speck gets hot. The best that any optics can do is to show the speck Sun in every direction, and then it gets as hot as the Sun's surface, as if it were there. If optics could increase surface brightness, you could heat the speck beyond that, and heat would flow from cold to hot by itself. That never happens.
:::

Is a telescope useless for nebulae, then? No. Big faint things are easier to notice than small ones, and in a larger picture there is more to see. And a camera, unlike an eye, can add up light for hours.

For stars the news is better still. The telescope puts all the light from its larger area into the same tiny spot, while the sky around the star gets no brighter. So a larger telescope raises stars against the sky. This is why you can see bright stars in daylight through a telescope. A nebula that is fainter than the blue sky stays hidden in it, whatever you look through.

::: cards
Q: A camera lens is changed from f/4 to f/8 with the same focal length. How does the light per pixel from a nebula change?
A: It falls to a quarter, as 1/F².
Q: Why can no telescope make a nebula look brighter per unit area than the naked eye sees it?
A: Étendue (area × solid angle) is conserved, so magnifying spreads the extra light over a proportionally larger apparent area.
Q: Why do stars, unlike nebulae, get brighter relative to the sky in a larger telescope?
A: They are unresolved points. All the collected light still goes into one spot, while the sky's surface brightness stays the same.
:::

## Lens or mirror?

We started with light spread over a wide opening and wanted each star in a point of its own. Equal time does it, and we found two things that provide equal time: a lens that is thicker in the middle, and a mirror in the shape of a paraboloid. Which one should you build a telescope from?

Look at how each of them gets the times right. The mirror uses lengths only. The lens uses the refractive index $n$, the slowness of light in glass. We have treated $n$ as one number, and it is not. Blue light travels a little more slowly in glass than red light does. A lens whose times are equal for green light is therefore wrong for blue and for red, and a white star cannot come to a single point.

The mirror has troubles of its own. Its shape is perfect for a star straight ahead, but the sky is full of stars that are not. We have also treated it as if it weighed nothing, and as if the sky stood still. What becomes of the perfect shape in a real telescope? {@ch:designs} takes up these troubles one by one, and shows why every large telescope today is built around a mirror.

::: problems
P: You use a magnifying glass with a focal length of 250 mm to throw a picture of the full Moon, half a degree wide, onto a sheet of paper. How large is it? You then stick a coin on the middle of the glass that covers a quarter of its area. What changes?
S: Half a degree is 0.0087 radians, so $s = f\theta = 250\times0.0087 = 2.2$ mm. The coin leaves the picture whole and in the same place. It has three quarters of its former brightness, because every part of the glass that is still open sends light to every point of the picture.
P: A lens 100 mm wide has a middle 2.5 mm thicker than its edge. In green light its glass has $n = 1.500$ and the focal length is 1000 mm. In violet light the same glass has $n = 1.510$. Where is the focus for violet light?
S: The bulge is $t = r^2/(2f(n-1))$, so $f = r^2/(2t(n-1)) = 50^2/(2\times2.5\times0.510) = 980$ mm. The violet focus is 20 mm closer to the lens than the green one. On a detector at the green focus, each star has a violet disc round it. By similar triangles it is $100\times20/980 = 2$ mm wide, almost a quarter as wide as the Moon's image.
P: A 200 mm f/6 telescope is used with a 10 mm eyepiece. Find the focal length, magnification and exit pupil. Is the setup sensible?
S: $f = 6\times200 = 1200$ mm, $M = 1200/10 = 120$, and the exit pupil is $200/120 = 1.7$ mm. Yes: it lies between the limits of 29× and 400×.
P: A detector has 10 µm pixels. You want each pixel to cover 0.2″. What focal length do you need? If the telescope is 8 m across, what focal ratio is that?
S: From {@eq:platescale}, $f = 206{,}265 \times 10\,\text{µm}/0.2'' = 10.3$ m. The focal ratio is $10.3/8 = 1.29$. That is extremely fast, which is why wide-field cameras on large telescopes need such difficult optics. The Rubin Observatory works at f/1.23 with exactly these pixels.
P: Show that a spherical mirror of radius of curvature $R$ has focal length $R/2$ for rays near the axis.
S: Near the bottom, a sphere has height $z = R - \sqrt{R^2 - r^2} \approx r^2/2R$. Compare with the paraboloid $z = r^2/4f$. They match when $4f = 2R$, so $f = R/2$.
:::
