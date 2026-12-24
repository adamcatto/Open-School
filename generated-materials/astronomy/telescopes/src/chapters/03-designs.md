---
id: designs
n: 3
part: Seeing
title: Lenses, mirrors and the shapes of telescopes
lede: The perfect mirror works for one star, in one colour, if it weighs nothing and the sky stands still. Telescopes look the way they do because none of that is true.
---

{@ch:rays} found a shape that brings all the light of a star to one point. So why is a telescope not just a paraboloid with a camera at its focus? Because the proof was about an easy case. The star was straight ahead. The mirror kept its shape, as if it weighed nothing. The sky stood still. And the light had no colour, which does not matter for a mirror and matters a great deal for a lens.

A real telescope has to deal with all four. This chapter takes them one at a time: colour, stars beside the axis, weight, and the turning sky. **Each trouble has a cure, and the cures together are what you see when you look at a modern telescope**: a mirror and not a lens, a second mirror hanging in front of it, a surface made of hexagons, and a mount like that of a cannon.

## Colour: the trouble with lenses

Galileo's telescopes of 1609 used lenses, and for almost three centuries people built larger and larger ones. Every large telescope today uses a mirror. The first reason is a rainbow.

Send white light through a glass prism and it fans out into colours, because glass does not slow all colours equally. It slows blue light more than red. For a common glass called BK7, the refractive index is 1.522 for blue-green light and 1.514 for red. A lens bends light by slowing it, so it bends blue more than red and focuses it closer in.

That difference looks tiny, but follow it to the picture. What bends the light is the part of $n$ above 1, and between these two colours it changes by 1.6%. The focal length changes by the same 1.6%. For a lens with $f = 1$ m, blue comes together 16 mm before red. Put the camera at the best place in between, and both colours are still 8 mm out of focus. A star that is sharp in green sits in a purple haze of blue and red. This is **chromatic aberration**.

{{fig chromatic wide | Left: a single lens has a different focus for each colour (exaggerated). Right: the actual change for a simple lens of common BK7 glass, and for an achromat, a pair of different glasses whose errors nearly cancel.}}

How large is the haze? Say the lens is 100 mm wide, so it is an f/10. The cone of light is 100 mm wide at the lens and closes to a point over 1 m. A distance of 8 mm from the point, it is 0.8 mm wide. By {@eq:platescale} that is 160 arcseconds on the sky, more than three times the width of Jupiter. The haze is faint, since the eye is most sensitive to the green in the middle. But it lies over everything.

### Two ways out

**Make the telescope longer.** With a slimmer cone, the same 0.8% out of focus gives a narrower haze. The haze is about $1{,}600''/F$ wide, where $F$ is the focal ratio: 160″ at f/10, 16″ at f/100. The astronomers of the 1600s took this way, and Hevelius built a telescope 46 metres long, slung from a mast. It does not go far. To shrink the haze to the finest detail that a 10 cm lens can show, about 1″, you need f/1400. That tube is 140 m long. For a 20 cm lens it would be almost 600 m.

**Let a second lens undo the damage.** At first sight this looks hopeless. A second lens that spreads the light apart will cancel the colours of the first, but won't it also cancel the bending? It would, if all glass were alike. But flint glass, which is heavy and contains lead, separates the colours 1.8 times as much as crown glass, the ordinary kind, for the same amount of bending. So take a crown lens that brings light together, and behind it a flint lens that spreads it, with only 57% of the strength. The colour errors are now equal and opposite. The bending is not: 43% of it is left, enough to make a focus.

Such a pair is an **achromat**. Chester Moor Hall had the first ones made in secret in the 1700s, and John Dollond patented the design in 1758. {@fig:chromatic} shows how well it works. From blue-green to red, the focus of a 1 m lens now moves by about half a millimetre and not by 16.

### Why the lens lost all the same

The achromat gave lenses another 140 years. What ended them was size. Light must go *through* a lens, so you can hold it only by its edge. Nothing supports the middle, and glass bends under its own weight like any other solid.

{{fig sag wide | Why large lenses fail. Left: a lens rests on its rim, so its middle sinks (much exaggerated) and its two faces change shape. Right: light touches only the front of a mirror, so the back is free for as many supports as you like.}}

Making the lens bigger makes this worse quickly. Double the size of a lens in every direction, and it sags four times as much. Light must also pass through all of the glass, so every bubble and streak inside it matters. The largest lens ever used for research on the night sky is 1.02 m across and stands at Yerkes Observatory. It was finished in 1897. No larger one has followed.^[A 1.25 m lens telescope was built as an attraction for the 1900 Paris Exposition. It could not be aimed, nobody would buy it, and it was scrapped.]

A mirror has none of these troubles:

- **It treats every colour alike.** A ray leaves a mirror at the angle at which it came in. No $n$ appears in that rule.
- **It can be supported from behind, everywhere.**
- **It needs one perfect surface.** An achromat has four, and perfect glass between them.

If mirrors are so much better, why did lenses hold out until 1897? Newton had built a telescope with a mirror in 1668. But a good mirror needs a good reflecting surface. The mirrors of the time were cast from speculum, an alloy of copper and tin. It gave back only 66% of the light, so two reflections in a row left less than half. It also tarnished, and each time it was polished again its shape had to be restored. This changed in 1856 and 1857, when Karl August von Steinheil and Léon Foucault learned to put a thin layer of silver on glass. Silver reflects about 90%. When it dulls, you replace the layer and leave the glass as it is. Since the 1930s most telescopes have used aluminium instead.

From then on, growth belonged to mirrors.

{{fig growth wide | The leading telescopes since 1609. On a logarithmic scale the growth is close to a straight line. Not every telescope of each era is shown. The ELT is under construction. As of December 2026, its first light is planned for March 2029.}}

::: cards
Q: Why does a single lens give a star a coloured haze?
A: Glass slows blue light more than red, so blue comes to a focus closer to the lens. Only one colour can be sharp at a time.
Q: How can two lenses cancel each other's colours without cancelling the focus?
A: Flint glass spreads colours more than crown glass for the same bending. A weaker flint lens cancels all the colour error of the crown lens and only part of its bending.
Q: Give three reasons why large telescopes use mirrors instead of lenses.
A: No chromatic aberration; a mirror can be supported across its whole back while a lens is held only at the edge; only one surface must be perfect and light does not pass through the glass.
:::

## A star beside the axis

So we take a mirror, and give it the perfect shape. Now point it at a cluster of stars. Only one star can sit exactly on the axis, straight ahead. What happens to the others?

They blur, and the reason can be seen without any algebra. In {@ch:rays} a star at an angle $\theta$ landed at a distance $f\,\theta$ from the centre of the picture. The $f$ in that rule is the distance from the mirror to the focus. But which part of the mirror? The rim of a paraboloid is curled up by a height $z$, and its distance to the focus is longer than that of the middle: it is $f + z$, as the proof in {@ch:rays} showed. **So the rim acts as a telescope with a slightly longer focal length, and puts the same star slightly further out.** Each ring of the mirror makes the picture at its own scale. In the centre of the picture all the scales agree, because zero times anything is zero. Away from the centre they do not.

{{fig coma wide | Why a star off the axis blurs. Left: each ring of the mirror has its own distance to the focus. Right: where each ring of an f/2 paraboloid puts a star that is 300″ off the axis, traced exactly. The middle of the mirror puts it at 300″. The rings further out put it further out, spread round circles. Together they draw a comet.}}

Try it with numbers. For an f/2 mirror the rim is 1/64 further from the focus than the middle is. A star 300″ from the centre should then be off by at least $300/64 = 4.7''$, and that is where the circle of the rim begins on the right of {@fig:coma}. It reaches three times as far, to 314″, because the rays that hit the tilted parts of the rim are thrown further still. The star has become a comet 14″ long, with its bright head towards the centre and its tail pointing outward. The flaw is called **coma**, after the hazy head of a comet. All the stars in the picture have such tails, and the further they are from the centre, the longer the tails.

This is no fault of the workmanship. A flawless paraboloid does it.

::: math How long is the tail?
Return to equal paths, and work in the plane in which the star is tilted. Take a point of the mirror at a distance $x$ from the axis, where the height is $z = x^2/4f$. Its distance to the focus is $f + z$.

A star off the axis by the small angle $\theta$ sends crests that reach this point early or late by $x\,\theta$. The image should be at $s = f\,\theta$. Moving from the focus to that place makes the way from the mirror point shorter by $x\,s/(f+z)$. The two would cancel if $z$ were zero. What is left is

$$E = x\,\theta\left(1 - \frac{f}{f+z}\right) \approx x\,\theta\,\frac{z}{f} = \frac{\theta\,x^3}{4f^2}.$$

The error grows as $x^3$, so it has opposite signs on opposite sides of the mirror. That is why the blur is lopsided. Rays run at right angles to crests, so a crest that is wrong by a slope $\text{d}E/\text{d}x$ sends its ray wrong by that angle:

$$\frac{\text{d}E}{\text{d}x} = \frac{3\,\theta\,x^2}{4f^2}, \qquad\text{at the rim } \left(x = \tfrac{D}{2}\right)\text{:}\quad \frac{3\,\theta\,D^2}{16f^2} = \frac{3\,\theta}{16F^2}.$$

For $\theta = 300''$ and $F = 2$ this is $14''$. Rays from the sides of the rim, at right angles to this plane, are off by a third of that, the 4.7″ of the text.
:::

## Let the computer follow the rays

That argument covers one shape. What if you want to try others? You could do pages of algebra for each, or let the computer follow the rays. Each ray needs three steps: find where it hits the mirror, find which way the surface faces there, and reflect.

For the last step there is a neat formula. Describe the ray by an arrow $\mathbf d$ of length 1, its direction. Let $\mathbf n$ be the arrow of length 1 that stands at right angles to the surface. Reflection reverses the part of $\mathbf d$ that lies along $\mathbf n$, and leaves the rest alone. The length of that part is $\mathbf d\cdot\mathbf n$: multiply the arrows component by component and add. So

$$\mathbf d' = \mathbf d - 2(\mathbf d\cdot\mathbf n)\,\mathbf n.$$ {#eq:reflect}

Subtracting that part once would leave a ray that skims along the surface. Subtracting it twice sends it back out. Test it on a ray falling straight down, $\mathbf d = (0, -1)$, onto a mirror tilted by 45°, with $\mathbf n = (0.71, 0.71)$. Then $\mathbf d\cdot\mathbf n = -0.71$, and $\mathbf d' = (0,-1) + 1.41\times(0.71, 0.71) = (1, 0)$. The ray leaves sideways, as it should.

For the shapes, one formula covers the whole family of **conic sections**, which includes spheres and paraboloids. The height at distance $r$ from the axis is

$$z(r) = \frac{r^2}{R\left(1+\sqrt{1-(1+K)\,r^2/R^2}\right)}.$$ {#eq:conic}

It looks worse than it is. $R$ is the radius of curvature at the centre: a sphere of that radius fits the middle of the mirror, and the focal length is $R/2$. $K$, the **conic constant**, says how the rim differs. Set $K = -1$ and the square root becomes 1. What remains is $z = r^2/2R$, the paraboloid. Any other $K$ gives almost the same middle, with a rim that is a little higher or lower. For a mirror 8 m wide at f/2:

| $K$ | Shape | Height of the rim, compared with the paraboloid |
|---|---|---|
| 0 | sphere | 0.98 mm higher |
| between 0 and −1 | ellipsoid | higher, by less |
| −1 | paraboloid | the same |
| −2 | a hyperboloid, like all $K$ below −1 | 0.98 mm lower |

A millimetre in 4 metres is all that separates these shapes. The program shows what it costs, for a mirror of 1 m at f/4.

{{code raytrace.py | A ray tracer for any conic mirror}}

It prints the **rms blur**, a kind of average distance of the rays from the middle of the spot. The sphere smears the star over 25 arcseconds. It does so on and off the axis alike, because a sphere looks the same from every direction. Remember that: it will be useful. The paraboloid is perfect in the centre, 0.00, and at 300″ it has a blur of 0.96″. (That is the average. The whole comet is 3.5″ long.)

In {@fig:conic} you can choose the shape yourself. Before you touch the sliders, guess: is there a $K$ that makes the star sharp both in the centre and 10′ to the side?

{{widget conic | Trace the rays yourself. Set K to −1 and the star on axis: the spot vanishes. Now move the star off axis, and see how much faster the damage grows at a low focal ratio. The circle on the right is one arcsecond across at the centre. | conic-p | Where rays land for a star 10 arcminutes off axis, for four mirror shapes and two focal ratios. The faster mirror (bottom) is far less forgiving. Note the change of scale.}}

There is none. One mirror has one $K$, and the star in the centre has already used it up. The slider for the focal ratio does help, and a lot.

### Fast mirrors, short telescopes

If blur depends so much on the focal ratio, why not make every mirror slow? These two rules, which {@fig:conic} obeys, say what you would gain. For a mirror of focal ratio $F$ and a star at the angle $\theta$ off the axis,

$$\text{sphere: blur} \approx \frac{1}{128F^3}\ \text{rad}, \qquad \text{paraboloid: coma} \approx \frac{3\theta}{16F^2}.$$ {#eq:blur}

The first gives the rms blur that the program prints, and the second the length of the comet, from the box above. Here is what they mean for a mirror 8 m wide:

| Focal ratio | Sphere, blur | Paraboloid, comet of a star 5′ off the axis | From mirror to focus |
|---|---|---|---|
| f/2 | 201″ | 14″ | 16 m |
| f/4 | 25″ | 3.5″ | 32 m |
| f/8 | 3.1″ | 0.9″ | 64 m |
| f/16 | 0.4″ | 0.2″ | 128 m |

The air above a good site blurs stars by about 0.7″. By that measure f/16 is excellent, and even a sphere would do. But the last column says that the telescope would be 128 m long. It would have to be stiff, turn smoothly, and live inside a dome of that size. Fast mirrors give short, stiff, cheap telescopes, and they punish errors as $F^2$ or $F^3$. Telescope design lives in that tension. **We want the length of f/2 and the sharpness of f/16.** A second mirror comes close to giving us both.

::: cards
Q: What aberration remains in a paraboloid for stars off the axis, and how does it scale?
A: Coma. The blur is proportional to field angle and to 1/F², where F is the focal ratio.
Q: Why does a perfect paraboloid blur a star beside the axis?
A: The rim is further from the focus than the middle. Each ring of the mirror makes the picture at its own scale, so they put the star at different distances from the centre.
Q: What are the conic constants of a sphere, a paraboloid and a hyperboloid?
A: K = 0, K = −1, and K < −1.
Q: Why build fast mirrors (low F) although they blur more?
A: The telescope is shorter, so it is stiffer and cheaper and fits in a smaller dome.
:::

## Add a second mirror

There is also a plain practical reason for one. A single mirror puts its focus in the middle of the incoming light, 16 m up in our example. Something must carry the camera there, and a heavy camera would block the light and bend the telescope. A second mirror can send the light to a better place.

Does that mirror not leave a dark hole in the middle of the picture? No. Every part of the main mirror makes the whole picture, so blocking some parts makes the picture dimmer and leaves it complete. A second mirror one third as wide as the main one blocks one ninth of the light.

The second mirror does more than turn the light round. Make it bulge outward, and it closes the cone of light more slowly, so the light behaves as if it came from a much longer telescope. Hubble shows how far this goes. Its main mirror has a focal ratio of 2.3, and its focus would be 5.5 m away. The second mirror sits 4.9 m up, just before that focus, and makes the cone ten times slimmer. The light runs 6.4 m back, through a hole in the main mirror, and arrives as an f/24 beam. The focal length is 57.6 m. The path from the second mirror to the camera is 6.4 m. **That is how a long telescope fits into a short tube.**

{{fig designs wide | Six ways to fold light, with rays traced through the first four and the last; the three-mirror design is schematic. Black: mirrors. Blue: where the image forms.}}

{@fig:designs} shows the classic arrangements. Each is an answer to one need:

- **Newtonian.** You want a simple telescope that you can look into. A flat mirror sends the focus out to the side. It is cheap, and the amateur's favourite. It does nothing about the length or the coma.
- **Cassegrain.** You want a long focal length in a short tube, and room for heavy cameras behind the main mirror. The second mirror bulges outward, as in Hubble. Most large telescopes are of this type.
- **Gregorian.** You want to keep out stray light. The second mirror is hollow and sits beyond the first focus. The tube is longer, but there is now a real image inside the telescope, and a plate with a small hole there lets only the wanted light through.
- **Schmidt camera.** You want an enormous field of 5° or more. Start from the sphere, whose blur is the same in every direction. An error that is the same everywhere can be repaired once for all. One thin plate of glass, at the centre of curvature, does it.
- **Off-axis.** You want nothing at all in front of the mirror. Use only one side of a paraboloid, and the focus lies beside the incoming light. Radio astronomers and planet hunters value this ({@ch:planets}).
- **Three-mirror anastigmat.** You want a wide field that is sharp to the edge. To see why that takes three mirrors, we need one more idea.

### Two mirrors can do what one cannot

One mirror has one conic constant, and the centre of the picture uses it up. Two mirrors have two, $K_1$ and $K_2$. So give the main mirror a slightly *wrong* shape. The star in the centre blurs. Now shape the second mirror so that it undoes exactly this blur. You can do that for any $K_1$ you like. There is not one pair of mirrors that is perfect in the centre. There is an endless row of them.

All these pairs agree about the centre. They do not agree about the coma. Some have more than the paraboloid and some have less. Somewhere along the row there is a pair that has none.

{{widget twomirror | An 8 m telescope with two mirrors: the main mirror is f/2, both together f/8. The three boxes show one star in the centre, 5′ off the axis and 10′ off it, each at its own best focus. Move K down from −1 and look for the value where the comets vanish. Then leave the second mirror as it was, and see what the same change does to the centre. The red circle is 0.7″ wide, the blur of good air. | twomirror-p | One star at three places in the picture of an 8 m telescope. Top: the f/2 paraboloid alone. Middle: a second mirror makes the light f/8, and the comets shrink to a sixteenth. Bottom: both mirrors are hyperboloids, and the comets are gone. What remains at 10′ is a small round blur from the next flaw, astigmatism. The red circle is 0.7″ wide, the blur of good air. Note the change of scale.}}

{@fig:twomirror} shows both gains. The second mirror alone turns a 14″ comet at 5′ into one of 0.9″, because the light now closes in as slowly as in an f/8 telescope, and {@eq:blur} asks only about that. This is why the tube may be short. Then the choice of $K_1 = -1.034$ removes the comet altogether. Both mirrors are now hyperboloids. This is the **Ritchey–Chrétien** design, used by Hubble, Keck and the VLT.

How different is this main mirror from a paraboloid? Its rim, 4 m from the centre, is lower by 33 thousandths of a millimetre, less than the width of most hairs. You could not see it or feel it, and it is the difference between comets and points.

::: math Counting flaws against freedoms
Expand the errors of any symmetric optical system in powers of field angle and aperture, and at the first level that matters there are five, named after Ludwig von Seidel: **spherical aberration, coma, astigmatism, field curvature** and **distortion**. Spherical aberration is there even in the centre. Coma grows in proportion to $\theta$, and is lopsided. Astigmatism grows as $\theta^2$: light from two crossed directions of the mirror comes to a focus at two different depths. Field curvature also grows as $\theta^2$: each star is sharp, but on a bowl and not on a flat detector. Distortion moves images without blurring them. So four of the five blur the picture.

Each mirror offers its conic constant and its curvature and position. Fixing the focal length and the place of the final focus uses some of these up. What is left:

- One mirror: choose $K$, cancel spherical aberration. Paraboloid.
- Two mirrors: choose $K_1, K_2$, cancel spherical aberration *and* coma. For a Cassegrain both turn out to be hyperboloids. This is the Ritchey–Chrétien.
- Three mirrors: also cancel astigmatism, and with the right curvatures field curvature. This is the **anastigmat**, used by JWST and Rubin.

Rubin needs it: its field is 3.5° across, more than forty times the Moon's area, at f/1.23.
:::

The rule behind the box is worth keeping even if you skip the rest: **each extra curved mirror cancels one more flaw, so the sharp part of the picture grows with the number of mirrors.** The price is one more surface to make, to align and to lose light on.

::: cards
Q: Why does the second mirror in front of a telescope leave no hole in the picture?
A: Every part of the main mirror contributes to the whole picture. Blocking a part only makes the picture dimmer.
Q: How does a Cassegrain fit a long focal length into a short tube?
A: The second mirror bulges outward and makes the cone of light slimmer, as if it came from a longer telescope.
Q: What does a Ritchey–Chrétien telescope correct that a classical Cassegrain does not?
A: Coma. Two hyperboloidal mirrors cancel both spherical aberration and coma.
:::

## Weight: a mirror eight metres wide, or thirty-nine

We now know the shape to within a hair. Can anyone make a mirror that exact, and will it stay so?

How exact must it be? A bump of height $h$ on a mirror shortens the way of the light twice, once going down to it and once coming back. So it puts the light ahead by $2h$. To keep the crests in step, that should be a small part of a wavelength, say a tenth. For green light, with a wavelength of 550 nm, this allows bumps of about 25 nm ({@ch:flaws} works out what a larger error costs). Scale an 8 m mirror up to the size of the Mediterranean, and its tallest ripple may be 1 cm.^[The Mediterranean is about 3,700 km long. $25\,\text{nm}\times3.7\times10^{6}\,\text{m}/8\,\text{m} \approx 1$ cm.]

Polishing can reach this. Gravity then ruins it. Take a solid disc of glass 8 m wide and 1 m thick, and rest it on its rim. It weighs 127 tonnes, and its middle sinks by 0.05 mm. That sounds like nothing, and it is 2,000 times the 25 nm that we can allow. And the sag changes whenever the telescope tilts to look at another part of the sky.

::: math The sag of a glass disc
For a flat disc of diameter $D$ and thickness $t$ that rests on its rim, the theory of plates gives the sag of the middle:

$$w = \frac{3\,(1-\nu)(5+\nu)}{256}\,\frac{\rho g}{E}\,\frac{D^4}{t^2}.$$

$\rho$ is the density, $E$ the stiffness of the material and $\nu$ a number that says how much it bulges sideways when squeezed. For Zerodur, a glass made for telescopes, $\rho = 2{,}530$ kg/m³, $E = 90.3$ GPa and $\nu = 0.24$. With $D = 8$ m and $t = 1$ m, $w = 53$ µm.

The last factor is the one to remember. Scale the whole disc up by 2, and $D^4/t^2$ grows by $16/4 = 4$. Keep the thickness and double the width, and it grows by 16.
:::

Thicker glass is stiffer, so why not use more? Because of heat. Glass is a poor conductor. Our disc, warm from the day, would need about 39 hours to get rid of most of the difference in temperature to the night air, and by then it is day again.^[A slab of thickness $t$ that is cooled on both faces loses its heat with a time constant $t^2/(\pi^2\kappa)$. For Zerodur the thermal diffusivity is $\kappa = 0.72\times10^{-6}$ m²/s. For 1 m this gives 39 hours, for 17.5 cm 1.2 hours.] A mirror that is warmer than the air stirs up warm air above it, and the picture shimmers as it does above a hot road.

So a large mirror must be stiff and thin at once, and it cannot be. There are three ways out, and each gives up something else:

- **Honeycomb: give up the solid block.** What makes a plate stiff is the distance between its front and its back. The glass in between does little, as in corrugated cardboard. So the glass is cast over hundreds of hexagonal cores, which are then removed. The result is stiff, and 80% air. Its walls are only a few centimetres thick, so it follows the temperature of the night. Rubin and the Giant Magellan Telescope use 8.4 m honeycombs.
- **Meniscus: give up stiffness.** The VLT's mirrors are 8.2 m wide and only 17.5 cm thick, in the proportions of a plate 25 cm wide and 5 mm thick. They cannot hold their shape, and nobody asks them to. Each lies on 150 motorised supports. The telescope watches a star, works out from its image how the mirror is bent, and adjusts the supports every minute or so. This is **active optics**.
- **Segments: give up the single piece.** Build the mirror from hexagons. For the same thickness, a piece 1.4 m wide sags 600,000 times less than one of 39 m, because of the $D^4$. The trouble moves to the gaps, since dozens or hundreds of pieces must act as one surface. Keck has 36 of them, each 1.8 m wide. There are 168 sensors on their edges, which feel when a neighbour moves up or down, and motors correct the pieces twice a second, to a few nanometres.

Keck's mirror was completed in 1992, and since then the glass no longer limits the size of a telescope. The structure that must hold and turn it does, and so does the budget.

{{fig mirrors wide | Primary mirrors at the same scale. The ELT drawing has the real number of segments, 798.}}

::: cards
Q: Why must a mirror be about twice as exact as you might think from the wavelength?
A: Light crosses a bump twice, going to the mirror and coming back, so a bump of height h puts the light out of step by 2h.
Q: Why not make a large mirror stiff by making it a very thick solid block?
A: It would be heavy, and it would take days to cool to the temperature of the night air. A warm mirror makes the air above it shimmer.
Q: Name the three ways of making very large mirrors.
A: Stiff honeycomb castings, thin menisci with active supports, and segments with edge sensors.
:::

## The turning sky

One easy assumption is left: that the sky stands still. The Earth turns once a day, 360° in 24 hours. That is 15° in an hour, and 15 arcseconds in every second. A star leaves its own blur of 0.7″ in a twentieth of a second. An exposure of an hour is possible only if the telescope follows.

The old solution is the **equatorial mount**. The sky seems to turn about a line through the Earth's poles, so tilt one axis of the telescope until it is parallel to that line. One steady motor, one turn a day, then cancels the rotation of the Earth. The trouble is the tilt. A telescope of hundreds of tonnes hangs at an angle, and its weight pulls on the axis from a different side as it turns.

Nearly every large telescope since the 1980s uses the **alt-azimuth** mount instead. It turns about a vertical axis, and tips up and down about a horizontal one, like a cannon. The weight always rests on the ground in the same way, so the mount can be compact and strong. The price is that following a star now takes both motors, at speeds that change all the time. That had to wait for computers. The 6 m telescope in the Caucasus, first used in 1975, led the way.

### The picture turns too

The alt-azimuth mount has a stranger cost. Watch Orion through a winter night, from a latitude of 30° north. It rises lying on its side, stands upright in the south, and sets lying on its other side.

{{fig skyturn wide | Orion as it crosses the sky, seen from 30° north. An alt-azimuth telescope keeps its camera level with the horizon (solid blue). Orion turns inside that frame, by 116° from left to right. An equatorial mount carries the camera round with the stars (dashed).}}

An alt-azimuth telescope can keep the star in the middle of its picture perfectly still, and the rest of the picture turns about that star, slowly, like a wheel about its axle. Leave the camera open and every other star draws an arc. This is **field rotation**. Its speed is

$$\frac{\text{d}q}{\text{d}t} = 15.04^\circ/\text{h}\times\frac{\cos\phi\,\cos A}{\cos a},$$ {#eq:fieldrot}

for latitude $\phi$, altitude $a$ above the horizon, and azimuth $A$, the direction round the horizon counted from north. (The Earth turns 15.04° an hour and not 15°, as measured against the stars.) Read it from the two ends. Due east or west, $\cos A = 0$, and the picture does not turn at all for a moment. High up, $\cos a$ is small, and it turns fast.

Take a target due south at an altitude of 60°, seen from 30° north. The formula gives $15.04\times0.87\times(-1)/0.5 = -26^\circ$ an hour. (The minus sign gives the sense of the turn.) In a ten-minute exposure the picture turns by 4.3°. A star 5′ from the centre moves by 23″, thirty times the blur of the air. So the camera must turn to match, on a **derotator**, a third motor.

{{fig fieldrot wide | Left: a long exposure on an alt-azimuth mount that tracks its guide star perfectly, but does not turn its camera. Right: how fast the field turns across the sky.}}

Straight overhead, $\cos a \to 0$ and the rate goes to infinity. The whole telescope would have to spin round at once to follow a star through that point, and no motor can. So every alt-azimuth telescope has a small blind spot at the zenith, and astronomers plan their nights around it.

In {@ch:planets} this nuisance becomes a tool: planets rotate with the sky while the telescope's own flaws stay still, so the rotation tells one from the other.

::: cards
Q: Why does an alt-azimuth telescope need a rotating camera?
A: The sky turns about the target as the telescope tracks (field rotation), at a rate that becomes infinite at the zenith.
Q: What does an alt-azimuth mount gain over an equatorial one?
A: The weight always rests on a vertical axis, so it can be compact and strong. It needs two motors at changing speeds.
:::

## Is a point really a point?

Look at a modern telescope again, and you can now say why each part is there. It has a mirror, because glass separates colours and sags. It has a second one, because a single mirror is sharp only in the middle and would have to be very long. The surface is made of hexagons or floats on motors, because glass bends under its own weight. It stands on a mount like a cannon's, and its camera turns, because the Earth does.

Suppose that all of it works. The shapes are right, the surface is smooth and the tracking is steady. The ray tracer then says that the image of a star in the centre has a blur of 0.00″, for a mirror of any size. But {@ch:why} said that a telescope tells directions apart only down to an angle proportional to $1/D$, so a small one must be less sharp than a large one, however well it is made. Both cannot be true. Which one is wrong, the rays or the rule? {@ch:diffraction} settles it.

::: problems
P: Use {@eq:blur} to find the coma of an f/2 paraboloid for a star 1 arcminute off axis. Is it hidden by 0.7″ seeing? How far off the axis may a star be before its comet is longer than that?
S: $3\times60''/(16\times4) = 2.8''$. No. The comet reaches 0.7″ at a quarter of that angle, 15″ off the axis. So the sharp field is only half an arcminute wide, a sixtieth of the Moon, and all fast telescopes need extra mirrors or a lens corrector.
P: A single lens 60 mm wide has a focal length of 900 mm. How wide is its coloured haze, using $1{,}600''/F$? How long would the telescope have to be to make the haze no wider than Jupiter, 45″?
S: The focal ratio is $900/60 = 15$, so the haze is $1{,}600/15 = 107''$ wide. For 45″ you need $F = 1{,}600/45 = 36$, a length of $36\times60\text{ mm} = 2.1$ m.
P: The honeycomb mirrors for Rubin and the Giant Magellan Telescope are cast in a furnace that turns, almost 7 times a minute for Rubin's. The surface of a liquid that turns at $\omega$ radians per second rises to $z = \omega^2r^2/2g$ at a distance $r$ from the axis. What shape is that, and what is its focal length at 7 turns a minute?
S: The height goes as $r^2$, so it is a paraboloid. Compare with $z = r^2/4f$: $4f = 2g/\omega^2$, so $f = g/2\omega^2$. Seven turns a minute is $\omega = 7\times2\pi/60 = 0.733$ per second, and $f = 9.81/(2\times0.537) = 9.1$ m. The width of the furnace does not matter. The glass flows into nearly the right shape by itself, which saves grinding away many tonnes.
P: The second mirror of a Cassegrain is 1.7 m wide and hangs in front of an 8 m main mirror. What share of the light does it block? How many magnitudes is that?
S: $(1.7/8)^2 = 0.045$, or 4.5%. The stars get $-2.5\log_{10}(0.955) = 0.05$ magnitudes fainter. That is a small price.
P: What is the smallest focal ratio at which a 20 cm *spherical* mirror is as good as a paraboloid for visual use? Take the diffraction blur, 1.03 λ/D at 550 nm ({@ch:diffraction}), as the standard.
S: Diffraction gives $1.03\times550\times10^{-9}/0.2 = 2.8\times10^{-6}$ rad. Set $1/(128F^3)$ equal to it: $F^3 = 1/(128\times2.8\times10^{-6}) = 2{,}760$, so $F \approx 14$. That is why beginners' mirror-making books recommend small mirrors of long focus: a sphere is then good enough.
P: Modify the ray tracer to include a flat detector placed slightly inside the focus of the sphere, and find the position that gives the smallest rms blur.
S: Replace the target plane `R / 2` in step 5 by a variable and scan it. For $D = 1$ m at f/4 the best plane is 5 mm closer to the mirror than the paraxial focus, and the rms blur falls from 25.4″ to 8.4″. Defocus and spherical aberration partly cancel. The same trade reappears for waves in {@ch:flaws}, where the best-focus version of spherical aberration is one of the Zernike shapes.
:::
