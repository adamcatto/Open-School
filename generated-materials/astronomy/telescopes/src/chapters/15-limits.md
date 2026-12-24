---
id: limits
n: 15
part: The frontier
title: Limits, and how to design a telescope
lede: Is λ/D really the last word on sharpness? And when the demands on a telescope pull against each other, how do you choose?
---

The search for another Earth left two questions open ({@ch:planets}). Everything in it rested on $\lambda/D$, the finest angle that a mirror of width $D$ can show. Is that a law of nature? And the demands on the telescope pulled against each other: a wide mirror, a steady one, one that fits into a rocket. How do you choose?

This last chapter answers both, and the answers have something in common. **Start from what you want to know, and ask what the photons can tell you about it.** For the first question, this shows that a camera can miss something that the light carries. For the second, it turns a wish into a list of numbers, and shows which of them stands in the way.

## Is λ/D the last word?

Take two stars of equal brightness, so close together that their images melt into one blob. {@ch:diffraction} promised that you can still find their distance, if you know that there are exactly two. Let us see how, and what it costs.

Call the scatter of a single star's image $\sigma$. That is the typical distance from the centre at which a photon lands. We measure all angles in units of $\sigma$. Rayleigh's limit, the distance at which two stars are called separate, is then about 2.9 σ. For Hubble in green light, σ is about 20 milliarcseconds.

### What a camera can do

Put the two stars 0.5 σ apart, a sixth of Rayleigh's limit. How much wider does that make the blob? A photon now has two reasons to land away from the middle. It comes from a star that stands 0.25 σ to one side, and the blur scatters it by 1 σ. The two are independent, so their squares add ({@ch:noise}):

$$\text{width}^2 = 1^2 + 0.25^2 = 1.0625 .$$

The square of the width is 6% larger than for one star. Can you measure that? With 2,000 photons you know the square of a width to about 3%.^[The mean square of $N$ random distances has a relative error of $\sqrt{2/N}$. For $N = 2{,}000$ that is 3.2%.] So the blob is too wide by twice the error. You begin to suspect a second star, but you cannot be sure.

Now halve the distance. The extra term is a *square*, so it falls to a quarter: 1.6%, lost in an error of 3%. To see it as well as before, you need 16 times as many photons. Ten times closer costs 10,000 times as many. So $\lambda/D$ was never a wall. For a camera it is the foot of a slope that quickly gets very steep.

Why is it so steep? Swap the two stars, and the picture stays the same, since they are equally bright. So the picture cannot depend on whether the distance is $+s$ or $-s$. It can only depend on $s^2$, and the square of a small number is tiny.

### Asking how much a photon can tell

Could a cleverer analysis of the same picture do better? There is a way to settle that without trying them all.

Look at one pixel. It should receive $n$ photons, and the true count scatters around that by $\sqrt n$. If the distance $s$ grows a little, $n$ changes. Say that it changes by $n'$ for each unit of $s$. Then this pixel alone tells you $s$ with an error of $\sqrt n/n'$: the scatter, divided by how strongly the pixel responds. ({@ch:spectra} measures a star's velocity in the same way.)

Each pixel gives such an answer, and good ones deserve more weight. When you combine them as well as possible, the numbers $1/\text{error}^2$ add up:

$$\frac{1}{\sigma_s^2} = \sum_{\text{pixels}} \frac{n'^2}{n} .$$ {#eq:fisher}

The sum is called the **Fisher information**. It is large if the picture changes a lot when $s$ changes, in places where few photons make noise. No honest method of analysis can have a smaller error than this.^[Strictly, no method that is right on average. A method may cheat: "always answer 0.5" has no scatter at all, and is useless. The formula {@eq:centroid} for the position of a star comes from the same sum.]

For two close stars, the picture depends on $s^2$. So near $s = 0$ it hardly responds, $n'$ goes to zero in every pixel, and the information vanishes. The left side of {@fig:fisher} shows it in blue. This is known as **Rayleigh's curse**. No program can remove it, because what you are looking for is not in the picture.

{{fig fisher wide | Left: information per photon about the distance of two equal stars. A camera (blue) goes blind well below the Rayleigh limit. Quantum mechanics (red) sets no such limit. Right: typical errors in simulated measurements with 2,000 photons.}}

### Is it in the light?

A camera records where each photon lands, which means the brightness of the wave. It does not record the phase ({@ch:diffraction}). In 2016 Mankei Tsang, Ranjith Nair and Xiao-Ming Lu asked how much *any* measurement that quantum mechanics allows could find out. Their answer is the red line in {@fig:fisher}. It is flat. However close the two stars are, each photon carries as much information about their distance as when they are far apart. The camera throws it away.

How do you get at it? Look at the wave itself, before anybody squares it.

{{fig shapes wide | Two stars 0.5 σ apart and 2,000 photons. The wave of a star in the middle is a bell. The wave of a star to one side is the same bell plus a small wave with one hollow and one crest. A camera shows both on top of each other. A sorter sends them into different boxes.}}

A star exactly in the middle makes a wave with the shape of a bell. A star that stands a little to the right makes the same bell, moved. And a bell that has moved a little is the old bell plus something small: a bit more on the right and a bit less on the left. That is the red wave in {@fig:shapes}. The star on the left makes the same small wave upside down.

Now build a device that sorts light by *shape* and not by place. It sends the bell into the first box, and the small wave with its hollow and crest into the second.^[Such devices exist. One is a glass fibre or waveguide that lets each shape leave through its own exit. Another turns the wave upside down on one half, so that the light of the bell cancels and that of the small wave adds up.] A single star in the middle sends nothing at all into the second box. For a pair at distance $s$, the share is

$$\left(\frac{s}{4\sigma}\right)^2 .$$ {#eq:share}

At 0.5 σ that is 1/64. Of our 2,000 photons, 31 arrive in the second box, where one star would give none.

How well do they tell you the distance? A count of 31 scatters by $\sqrt{31} = 5.6$, or 18%. The count goes as the square of $s$, so $s$ is uncertain by half of that, 9%, which is 0.045 σ. The best that the camera can do is 0.13 σ.

You may object that the share is a square again, so why does it not suffer from the same curse? Because of what it is compared with. Put the second box into {@eq:fisher}. It holds $n = Ns^2/16$ photons (with σ as the unit), and it changes by $n' = Ns/8$. Both get small, but

$$\frac{n'^2}{n} = \frac{N^2s^2/64}{Ns^2/16} = \frac N4 ,\qquad\text{so}\qquad \sigma_s = \frac{2}{\sqrt N} .$$ {#eq:sorter}

The distance has dropped out. The camera received those 31 photons too. But there they lay among 1,969 others, and the noise of the many buried the few. It is the faint star on the bright sky ({@ch:noise}), and the cure is to look at the faint thing in the dark. A **coronagraph** follows the same idea: remove the light that a single star on the axis would send, and look at the rest.

::: math Where the share comes from
Let the wave of a star in the middle be $\psi(x) = \e^{-x^2/4\sigma^2}$, so that its brightness $\psi^2$ is a bell with scatter σ. Move the star by a small $d$:

$$\psi(x-d) \approx \psi(x) - d\,\psi'(x) = \psi(x) + \frac{d}{2\sigma}\cdot\frac{x}{\sigma}\,\psi(x).$$

The second shape, $(x/\sigma)\,\psi$, is negative on one side and positive on the other. It contains as much light as $\psi$, because the average of $x^2/\sigma^2$ over the bell is 1. The two shapes do not overlap, since their product adds up to zero. So a sorter can separate them completely, and the second one gets the share $(d/2\sigma)^2$. The two stars stand at $d = \pm s/2$. The sign disappears in the square, and both give $(s/4\sigma)^2$.

At larger distances some light goes into further shapes, with more waves. With a box for each of them, the result $\sigma_s = 2/\sqrt N$ holds for every $s$. It is exactly the quantum limit for a bell-shaped image.
:::

The next program compares both ways. `fisher_direct` is {@eq:fisher} for the camera. `simulate` throws photons at random and lets each method find the distance, again and again.

{{code rayleigh_curse.py | Beating the Rayleigh limit}}

Read the line for 0.5. The camera gets 0.0279 of information per photon, and the sorter 0.25, nine times as much. The errors with 2,000 photons are 0.18 and 0.046, which is close to our 0.045. (The camera does even worse than its 0.13, because its best guess is often "one star", so zero. At 0.2 σ that guess is even a lucky one, which is why the error there looks small.) In the last line, at 4 σ, both are equally good. When two stars are clearly apart, a camera is all you need.

{{widget split | Forty measurements of the same two stars, by a camera and by a sorter of shapes. | split-p | Forty simulated measurements each, with 2,000 photons, for four true distances (broken line). At 3 σ camera and sorter agree. The closer the stars, the more the camera scatters. For a single star it often reports two.}}

In the live version of {@fig:split}:

1. **Look at the left picture first.** The broken line is what one star would give. Would you have noticed the second?
2. **Move the separation to 3 σ, and then slowly down to 0.5 σ.** On the right, the red points keep the same scatter all the way. The blue ones spread out.
3. **Set the separation to zero.** The sorter reports zero every time. The camera reports two stars in about half of the tries, some of them 0.5 σ apart.
4. **Go back to 0.5 σ and raise the photons.** At about 20,000 the camera has caught up with what the sorter did with 2,000.

### What it does not mean

Photons needed to know the distance to 10%:

| Distance | Camera | Sorter |
|---|---|---|
| 0.5 σ | 14,000 | 1,600 |
| 0.05 σ | 130 million | 160,000 |

The sorter's numbers grow too, because 10% of a smaller distance is a smaller error. It is not magic. And it needs three things that a telescope does not give away:

- **You must know what you are looking at.** We assumed exactly two equal stars. The mirror still stops every ripple finer than $\lambda/D$ ({@ch:diffraction}), so for a picture of something unknown, $\lambda/D$ remains a good guide.
- **You must know where the middle is.** If the sorter points a little to one side, a single star also sends light into the second box. Some of the photons have to be spent on finding the centre first.
- **The wave must be clean.** Air and flawed mirrors change its shape, and also send light into the wrong box.

In laboratories it works: in 2016 a group in Toronto measured the distance of two light spots this way, and their errors did not grow when the spots came close. On the sky it has begun. In 2025 a team at the 8.2 m Subaru telescope reported on a shape sorter called a photonic lantern, behind adaptive optics. With it they followed how the centre of light of a star with a rotating disc of gas moves from colour to colour. In about ten minutes they reached 0.05 milliarcseconds. The $\lambda/D$ of that telescope is 330 times larger.^[This was a position and not the distance of two stars. A camera can also find a position far better than $\lambda/D$, by {@eq:centroid}.]

::: key
Ask what the photons know. Then ask whether your instrument is listening.
:::

::: cards
Q: Two equal stars are s apart, and each image has scatter σ. What is the squared width of the blob?
A: σ² + (s/2)². The squares of independent scatters add.
Q: For a camera, two stars ten times closer need how many times more photons to be noticed?
A: 10,000 times, because the blob widens as s², and photon noise shrinks only as 1/√N.
Q: What is Rayleigh's curse?
A: For a camera, the information per photon about the distance of two stars falls to zero as they get closer than the diffraction limit.
Q: Is Rayleigh's curse a law of nature?
A: No. The quantum limit does not depend on the distance. Sorting light by the shape of its wave can reach it.
Q: Why does sorting by shape beat a camera, though both receive the same photons?
A: Light that only a second star can cause goes into a box of its own, so it is not buried in the photon noise of the bright blob.
Q: What does Fisher information tell the designer of an instrument?
A: The smallest error that any analysis could reach with a given measurement, before any data are taken.
:::

## Design one yourself

Now the second question. We design a telescope that is to answer this: **is there oxygen in the air of planets like ours, around stars like the Sun?** On Earth, plants and microbes make the oxygen, so it could be a sign of life. We begin with the question and let it fix one number after the other.

### From the question to a mirror

**Colour.** Oxygen takes a dark bite out of the spectrum at 760 nm. So we must work at that wavelength.

**Number of planets.** Suppose you study one planet and find no oxygen. That says little. How many do you need, so that finding nothing means something? Say that one Earth-like planet in ten has oxygen. The chance that a single one has none is then 0.9, and that 25 of them all have none is $0.9^{25} = 0.07$. So if you look at 25 and find nothing, you can be fairly sure that oxygen is rarer than one in ten. Let 25 be the goal.

**Number of stars.** What share of stars has such a planet? Nobody knows well. Planners often assume 24%. Then we need about 105 stars.

**Distance.** Within 10 parsecs (33 light years) there are 26 stars of the types F and G, the ones most like the Sun. The number grows as the volume, so as the cube of the distance. For 105 stars, four times as many, we must go 1.6 times as far: 16 parsecs.

**Angle.** At 10 parsecs, a planet as far from its star as we are from the Sun stands at 0.1″. At 16 parsecs it is 0.063″.

**Mirror.** A coronagraph shows planets from about $3\,\lambda/D$ outwards ({@ch:planets}). So the mirror must be at least

$$D = \frac{3\lambda}{\theta} = \frac{3\times760\times10^{-9}}{0.063/206{,}265} = 7.5\ \text{m}.$$ {#eq:mirror}

Notice what decided. We never asked how bright the planets are. The *angle* fixed the mirror. Is it also large enough to collect the light?

### How long does it take?

An Earth at 10 parsecs sends 0.36 photons per second through a 6 m mirror, in a broad band of colours. The bite of oxygen is narrow, so we need a resolving power $R$ of about 140 to see it well. That divides the band into 22 colours. If a tenth of the photons are recorded, each colour gets one photon every ten minutes.

We want S/N 10 in each colour. With nothing but photons from the planet, that takes 100 of them. But some starlight always gets past the coronagraph. If it is twice as bright as the planet, there are three times as many photons making noise, and it takes three times as long: 52 hours. The program does this for any mirror and any distance.

{{code design.py | A telescope in thirty lines}}

Go along the line for 7.5 m. It reaches 15.9 parsecs, with 105 stars and 25 planets, as we found by hand. The spectrum of the farthest planet takes 84 hours. The nearer ones are quicker, and all 25 take 53 days. That leaves out the time to search the stars, to come back when a planet was hidden, and to cancel the speckles again for each star. One recent study reserved two years for everything.

Now look down the column of hours. **At the edge of its reach, every mirror needs the same 84 hours.** (The last line is for another colour. We come to it below.) A larger mirror collects more light, but its farthest planets are fainter by just as much. So size does not buy speed here. It buys planets, and as the *cube* of $D$: from 4 m to 10 m, 2.5 times wider, the number grows from 4 to 60.

::: math Why the hours do not depend on the mirror
The rate of photons from a planet goes as $D^2/d^2$, with $d$ the distance of its star. The farthest star in reach is at $d_{\max} = 1\,\text{AU}\times D/(3\lambda)$, proportional to $D$. So at the edge $D^2/d_{\max}^2$ is always the same.

For stars spread evenly through space, the average of $d^2$ is $\tfrac35 d_{\max}^2$. The time for one spectrum goes as $d^2$, so the average is 0.6 of that at the edge. Multiply by the number of planets, which goes as $D^3$, for the time in the last column.
:::

### The other rows

The rest follows in the same way, each from an earlier chapter:

| Step | Reasoning | Result |
|---|---|---|
| Site | Moving air makes speckles far brighter than $10^{-10}$ ({@ch:planets}) | space |
| Mirror | Webb's rocket was 5.4 m wide | folded, made of segments |
| Steadiness | One ripple of 2 pm in the wave makes a false Earth ({@ch:planets}) | a few picometres |
| Pointing | The star must stay behind the mask to a small part of $\lambda/D = 21$ mas | under 1 mas |
| Detector | One photon per colour every ten minutes, spread over several pixels | counts single photons, almost no dark current |

The last row deserves a second look. Spread one photon in ten minutes over ten pixels, and each pixel waits more than an hour and a half for the next one. The detector of {@ch:detectors} adds an error of 4 electrons at each reading. That would drown everything. So this telescope needs a detector that recognises single electrons, and that frees less than one by itself in that hour and a half.

This list is close to a real plan. NASA is studying the **Habitable Worlds Observatory**, a space telescope with a mirror of 6 to 8 m, to find and study at least 25 planets that might support life. It is proposed for the 2040s.

### When the demands pull against each other

So far each row gave way to the next. Real design begins when they fight. Try it.

{{widget mission | A space telescope that looks for Earths around stars like the Sun. Left: the angle of such a planet, and the zone that the mask hides. Right: how long one spectrum takes. | mission-p | Three mirrors at 760 nm. Left: the angle between an Earth and its star gets smaller with distance, until it falls below what the telescope can show (broken lines). Right: the time for one spectrum. At the edge of its reach, each mirror needs the same time.}}

In the live version of {@fig:mission}:

1. **Start with a mirror as wide as Webb's rocket, 5.4 m.** You get 9 planets. Which slider gets you to 25 without touching the mirror?
2. **The colour does.** At 540 nm there are 26. But at 540 nm there is no band of oxygen. You can find these planets, and cannot ask them your question. (The last line of the program shows the same for 6 m.)
3. **Go back to 760 nm and let the mask hide less, 2.1 λ/D instead of 3.** Now there are 28 planets. A better coronagraph is worth as much as a mirror of 7.7 m. But close to the star more light leaks through. Raise the leftover starlight to 10 times the planet, and one spectrum at the edge takes 632 hours, which is 26 days.
4. **Take the leftover starlight down to zero.** The time falls, and the number of planets does not change at all.

The fourth step holds the lesson. Of all the demands, one is in charge, as one noise is in charge of an exposure ({@ch:noise}). Here it is the angle. Money spent on less starlight buys time, and time is not what this telescope lacks. **So count every choice in the thing you want, here planets, and spend where the count goes up.** When the angle has been dealt with, another row will take charge, and then you go round again.

In real projects this is also how a question gets changed. If oxygen is too hard, look for water first, which has stronger bands and needs a lower resolving power. If 25 planets cost too much, ask what you could conclude from 10.

::: cards
Q: What is the first step in designing a telescope?
A: The scientific question. It fixes the wavelength, the angle, the number of targets and the number of photons, and these fix the rest.
Q: You study 25 Earth-like planets and find no oxygen. What can you conclude?
A: Oxygen is probably rarer than one in ten, since otherwise the chance of finding none would be only 0.9²⁵ = 7%.
Q: A mask hides everything within 3 λ/D. How does the number of planets in reach grow with the mirror's diameter?
A: As D³, because the reach grows as D and the number of stars as the volume.
Q: The demands on a design conflict. How do you decide where to spend?
A: Find the demand that is in charge, by counting what each change gains in the thing you want to know. Improving the others gains almost nothing.
:::

## Error budgets

A design says how good the whole telescope must be. But a telescope is built by many teams: one polishes, one writes the control loop, one damps the vibrations. How much error may each of them make?

Take a case that is easier than picometres: a telescope of 8 m on the ground with adaptive optics. We ask for a Strehl ratio of 0.6 at 1.65 µm. By {@eq:strehl}, the errors of the wave may then add up to 188 nm. Independent errors add as squares. So the *squares* are what you divide among the teams. A plausible division, made up for this example, is:

| Cause | Allowed (nm rms) | Square |
|---|---|---|
| Actuators too far apart | 110 | 12,100 |
| The loop comes late | 90 | 8,100 |
| Noise of the wave sensor | 80 | 6,400 |
| Polishing and alignment | 60 | 3,600 |
| Vibration | 50 | 2,500 |
| Camera and sensor see different errors | 40 | 1,600 |
| **Together** | **185** | **34,300** |

This is an **error budget**. The six numbers add up to 430, and yet the total is only 185. That is the kindness of the squares. It turns one hard demand into six that are each a little less hard.

It also shows where effort is wasted, and {@fig:budget} makes that visible:

{{fig budget wide | The budget drawn as lengths in proportion to the squares. Halving the smallest error (middle) changes almost nothing. Halving the largest (bottom) removes a large piece. The number at the right is the root of the total.}}

Halve the smallest error, from 40 to 20. The total falls from 185 to 182. Halve the largest, from 110 to 55, and it falls to 159. The team with the smallest error may do brilliant work, and nobody will see it in the images. The same holds for your own measurements: before you improve something, find out whether it is the largest term.

## What it costs

A mirror twice as wide has four times the area. If the cost grew like the area, it would go as $D^2$. In fact, for telescopes with a single mirror, it has grown faster: about as $D^{2.8}$ before 1980 and $D^{2.5}$ after. That is because much of a telescope is not mirror. A mirror that is to stay stiff has to get thicker as it gets wider, its mount must carry the weight, and a building must go around it all. With $D^{2.5}$, twice as wide costs 5.7 times as much.

By that rule, a 39 m telescope would cost 52 times as much as one of 8 m. The two 8.1 m Gemini telescopes were built in the 1990s for 184 million dollars together, 92 million each. The budget of the 39 m ELT is 1.45 billion euros, about 16 times as much. That is before counting inflation, which makes the ratio smaller still.

Why is the ELT below the curve? Because it is not a larger copy. Its mirror is made of 798 segments, held in shape by motors and computers instead of by stiff glass ({@ch:designs}). The same has happened before. Silver on glass, honeycomb mirrors, thin mirrors that are bent into shape: each made the next size affordable. **The curve tells you what it costs to repeat an idea on a larger scale.** When you cannot afford that, you need another idea.

::: cards
Q: How do independent errors combine in an error budget, and what follows?
A: As the root of the sum of squares. So effort belongs on the largest term, and shrinking a small one gains almost nothing.
Q: How has the cost of telescopes with a single mirror grown with diameter?
A: About as D^2.5 (for those built after 1980), so twice as wide costs nearly six times as much.
Q: How can a 39 m telescope cost far less than the D^2.5 rule says?
A: The rule holds for larger copies of one design. Segments controlled by computers are another design.
:::

## What comes next

{@fig:landscape} puts the telescopes of this booklet on one map. To the right they collect more, so they see fainter things. Further up they see finer detail.

{{fig landscape wide | Telescopes placed by what they collect and how sharply they see. Upper right is better. Colours show the kind of light. Arrays of telescopes stand high for their area, because their sharpness comes from their width. Areas and angles are rounded, and ELT, GMT and SKA are not finished.}}

The map leaves out how much sky a telescope sees at once, how often it comes back, and what it does with colours. New telescopes push in all of these directions. As of December 2026:

- **Rubin** began its ten-year survey in June 2026. It takes the whole southern sky every few nights, to catch whatever moves, flares or explodes.
- **Roman** was launched in August 2026 and showed its first pictures in December. They are about as sharp as Hubble's, and at least a hundred times as large.
- **ELT**, in Chile, will have a mirror of 39 m. First light is planned for March 2029, and the first scientific observations for December 2030.
- **SKA** is two radio arrays that are being built, with dishes in South Africa and more than 100,000 small antennas in Australia.
- **LISA** is to be launched around 2035: three spacecraft, 2.5 million km apart. They will record gravitational waves that are too slow for detectors on the ground, such as those of merging giant black holes.
- **Habitable Worlds Observatory** is the design from this chapter, and still a study.

What will they find? Each has a list of questions, as ours had. But look at what happened to earlier lists. In 1965 Arno Penzias and Robert Wilson were hunting for the source of a noise in their radio antenna. It was the afterglow of the Big Bang. In 1967 Jocelyn Bell and Antony Hewish were using a new radio telescope to watch the flicker of distant radio sources, and Bell noticed a signal that repeated itself: the first pulsar. In the same year, satellites that watched for secret nuclear tests recorded flashes of gamma rays. They came from far outside the Solar System.

It does not always go like this. The ring of M87 ({@ch:m87}) looked much as it had been predicted. But a telescope that sees ten times fainter, sharper or faster than any before it has a good chance of finding something that nobody asked for. So a good design leaves some room beyond its question.

## Now go and look

- **With your eyes.** Find an astronomy club near you and ask for Saturn. A telescope of 20 cm shows its rings well.
- **With archives.** Most professional data become public after a while. JWST and Hubble images are in the MAST archive. Chandra, ESO, ALMA and the EHT have archives of their own. The star in {@fig:jwst}, the galaxy in {@fig:m51bands} and the black hole in {@fig:ehtimage} were made from such data.
- **With code.** Change the programs of this booklet. In `psf.py`, replace `(r <= 1)` by `((r <= 1) & (r > .33))`, a mirror with a hole like Hubble's. Is the first dark ring closer in or further out? In `design.py`, put in your own guess for the share of stars with an Earth.

At the start, a telescope was something that collects light and separates directions. Now you can say it more exactly. A wave arrives from the sky. A mirror cuts a piece out of it, and the size of that piece decides the detail that survives. Air and flawed glass bend the wave, and some of that can be undone. A detector turns it into counts, which scatter. From those counts you infer what is out there, and how sure you are. Each step loses something. Building telescopes is the art of knowing what you can afford to lose.

::: problems
P: Design a telescope to see a planet like Jupiter (contrast $10^{-9}$, 5.2 AU from its star) at 10 parsecs, at 600 nm. What is the smallest mirror, and how steady must the wave be?
S: The angle is 0.52″ $= 2.5\times10^{-6}$ radians. $D = 3\lambda/\theta = 0.71$ m. A ripple with crests of $a$ radians makes a false planet of brightness $(a/2)^2$. For $10^{-9}$ that gives $a = 6.3\times10^{-5}$ radians, or 6 pm in a wave of 600 nm. The angle is easy, and steadiness is in charge.
P: Two equal stars are 0.2 σ apart. You collect 10,000 photons. How many go into the second box of a sorter, and how well do you know the distance? Would a camera notice that there are two?
S: The share is $(0.2/4)^2 = 1/400$, so 25 photons. They scatter by 5, or 20%, so the distance is known to 10%, or 0.02 σ. That is $2/\sqrt{10{,}000}$, as {@eq:sorter} says. For the camera, the squared width grows by $0.1^2 = 1\%$, and with 10,000 photons it is known to $\sqrt{2/10{,}000} = 1.4\%$. It would not notice.
P: The sorter points 0.1 σ beside a *single* star. How many of 2,000 photons go into the second box? Which false distance would you report?
S: The share is $(d/2\sigma)^2 = 0.05^2 = 1/400$, so 5 photons. From {@eq:share}, $s = 4\sigma\sqrt{1/400} = 0.2\,\sigma$, twice the error in pointing. This is why the centre must be known first.
P: You may choose between a mirror of 8 m instead of 7.5 m, and a coronagraph that halves the leftover starlight from 2 to 1 times the planet. What does each do for the number of planets, and for the hours per spectrum at the edge?
S: The mirror: $25\times(8/7.5)^3 = 31$ planets, and still 84 hours at the new edge. The coronagraph: still 25 planets, and $84\times2/3 = 56$ hours. If you need planets, take the mirror. If you run out of time, take the coronagraph.
P: In the error budget, a new sensor halves the noise term. For the same money, a faster computer cuts the delay term by a third. Which is better?
S: The sensor: noise falls from 80 to 40, which removes $6400-1600 = 4800$ nm². The computer: $90\to60$ removes $8100-3600 = 4500$ nm². The sensor is slightly better, and brings the total to 172 nm.
P: Design your own. Choose a question that interests you, and work out what it demands: wavelength, angle, mirror, site, steadiness, photons, detector, time. Which demand is in charge?
S: There is no model answer. If one demand seems impossible, look for a way round it: another wavelength, many small telescopes, a target that moves, single photons, or a slightly different question. Most instruments in this booklet began that way.
:::
