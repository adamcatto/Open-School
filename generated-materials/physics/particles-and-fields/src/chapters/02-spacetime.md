---
id: spacetime
n: 2
part: The rules
title: Space, time and energy
lede: Nothing outruns light, and everybody measures the same speed for it. From that alone, moving clocks slow down and mass turns out to be energy at rest.
---

In {@ch:scale} we met particles that are made by smashing other particles together: the energy of motion becomes the mass of something new. How can motion turn into matter, and how much energy does a given mass cost? This chapter finds the answer. **Mass is a form of energy**, the energy that a thing has when it is at rest. That is what $E = mc^2$ says, and it is why we can give masses in electronvolts.

The way to that answer leads through time. The particles in these collisions move at nearly the speed of light, and at such speeds time does not pass at the same rate for everyone. A clock that moves past you runs slower than the one on your wrist, and the faster it moves, the slower it runs. The clock is not broken. As you measure it, everything that travels with it slows down in the same way. At everyday speeds the effect is far too small to notice. Once we know how motion changes time and space, the rule for energy and mass follows.

So we begin with clocks. Do moving ones really run slow? The evidence is falling on you now.

## Muons: clocks that fall from the sky

Fast particles from space, mostly protons, hit the Earth's air all the time. They are called **cosmic rays**. When one strikes an atom high in the air, new particles come out of the collision, and among what they leave behind are **muons**, the heavy copies of the electron from {@ch:scale}. This typically happens 15 km above the ground, higher than airliners fly. Many of the muons head down towards us.

A muon does not last -- its lifetime is quite short. It falls apart into lighter particles. A muon at rest does so after 2.2 millionths of a second on average. That makes muons a kind of clock. A clock, in this chapter, is anything that happens at a known pace: a swinging pendulum, a heartbeat, or a crowd of muons dying out. If half as many have decayed as you expected, less time has passed for them than you thought.

Now compare the time with the distance. Nothing outruns light, and in 2.2 millionths of a second light itself covers only 660 m. The ground is 15 km down, more than 20 times as far. Almost every muon should be gone long before it arrives. Yet about one per minute crosses each square centimetre of the ground, and several pass through you every second.

They arrive because the 2.2 millionths of a second are counted on the muon's own clock. The muon rushes past us at nearly the speed of light, so we see that clock run slow. While 2.2 millionths of a second pass for the muon, many times more pass for us, and in that time it can reach the ground.^[If you rode along with the muon, your clock and its clock would agree, and it would live no longer than usual. What changes for you is the distance. The air rushes up at you, and for a typical muon its 15 km measure only about 400 m.]

## One speed for everyone

Why would moving make a clock run slow? Because of something found by experiment: **light in empty space passes everyone at the same speed**, $c = 299{,}792{,}458$ m/s, whether they run towards the lamp or away from it.

To see what that does to time, take the simplest clock we can think of. A flash of light bounces between two mirrors, and one round trip is one tick. Now watch such a clock fly past.

{{fig clock wide | A light clock at rest (left) and flying to the right at 80% of the speed of light (right). The light in the moving clock has further to go. As its speed must be the same, each tick takes longer.}}

In the moving clock the mirrors move on while the flash is on its way, so the flash travels along a slant. That path is longer. At the same speed, a longer path takes more time, so the moving clock ticks slowly.

This is not a quirk of clocks made of light. Suppose you fly along with the light clock and wear a watch. If only the light clock slowed down, the two would disagree, and you could tell from inside your ship that you were moving. No experiment has ever been able to tell that: at a steady speed, everything on board happens just as it does at rest. So the watch must slow down with the light clock, and so must your heartbeat, and the decay of a muon.

::: math How much slower?
Let the mirrors be a height $h$ apart. At rest one crossing takes $\tau = h/c$. Seen moving at speed $v$, the crossing takes $t$, the clock advances $vt$, and Pythagoras gives $(ct)^2 = h^2 + (vt)^2$. So

$$t = \gamma\,\tau, \qquad \gamma = \frac{1}{\sqrt{1-v^2/c^2}}.$$

At $v = 0.8c$, $\gamma = 5/3$. At $v=0.9998c$ it is 50.
:::

The number $\gamma$ is the **stretch factor**. With it we can work out how many muons should reach the ground, first as if time were the same for all, and then with slow clocks.

{{code muons.py | Do muons reach the ground?}}

If clocks were the same for all, one muon in ten thousand million would arrive. With slow clocks, more than half of those with an energy of 4 GeV do. The program leaves out the energy that muons lose in the air. That makes the real share smaller, but nowhere near a billion times smaller.

::: cards
Q: What experimental fact is special relativity built on?
A: Light in empty space has the same speed for every observer, however they move.
Q: What is the stretch factor γ, and what does it do?
A: γ = 1/√(1 − v²/c²). Moving clocks run slow, and moving particles live longer, by this factor.
:::

## What everyone agrees on

If time and length depend on who measures them, is anything solid? Yes. Turn a map, and the "north" and "east" distances between two towns change, but the straight-line distance does not. Changing speed does the same to space and time. It mixes them, and one combination stays fixed:

$$\tau^2 = t^2 - x^2 \qquad (\text{with } c = 1).$$ {#eq:interval}

This is the time shown by a clock that travels between the two events, its **proper time**. Note the minus sign. All of relativity is in it.

{{widget boost | Spacetime, with time going up. Change your own speed and watch events slide. They stay on their hyperbolas, and light stays at 45 degrees. | boost-p | The same events seen by three observers. A change of speed slides each event along its hyperbola. Light, the diagonal lines, stays put. The two red events happen together for the first observer but not for the others.}}

Two lessons from {@fig:boost}. First, **"at the same time" depends on the observer**, for events far apart. Second, no change of speed moves an event out of the wedge above the origin, called the **future light cone**. If something can cause something else, everyone agrees which came first. That is what "nothing outruns light" protects: cause before effect.

This is why physics needs *fields*. If forces acted at a distance, instantly, then "instantly" would have to mean something for everyone, and it does not. Influence has to be passed from each point to its neighbours. We return to this in {@ch:fields}.

## Energy, momentum, mass

Energy and momentum mix in the same way as time and space. So they have a fixed combination too, and it is one of the most useful equations in physics:

$$\begin{gathered}m^2 = E^2 - p^2\\[3pt] E^2 = p^2 + m^2.\end{gathered}$$ {#eq:mass}

With $c$ put back, $E^2 = (pc)^2 + (mc^2)^2$. **Mass is what everyone agrees on** when they disagree about energy and momentum.

{{fig triangle wide | Left: the equation is Pythagoras, with energy as the long side. Right: energy against momentum. With no mass, the line is straight, as for light. With mass, there is a lowest energy, the energy of just existing: E = m.}}

Read off two cases. At rest, $p=0$, so $E=m$, better known as $E = mc^2$. This is the price we asked for at the start: to make a new particle of mass $m$, a collision must have at least the energy $mc^2$ to spare. Without mass, $E=p$, and the thing must move at the speed of light, since speed is $v = p/E$. Photons and gluons do, always.

::: math Where the equations come from
Put $x = vt$ in {@eq:interval}: a clock moving at $v$ shows $\tau = t\sqrt{1-v^2} = t/\gamma$, as before. Now build a momentum that transforms like position. Take the position $(t,\mathbf x)$ and divide by something all observers agree on, the proper time, then multiply by $m$:

$$p^\mu = m\,\frac{\dd x^\mu}{\dd\tau} = (\gamma m,\ \gamma m\mathbf v) = (E,\mathbf p).$$

Four numbers that mix like $(t,\mathbf x)$ are called a **four-vector**, and are written with an index $\mu = 0,1,2,3$. For any two of them, the product with the minus sign, $a\cdot b = a^0b^0 - \mathbf a\cdot\mathbf b$, also written $a_\mu b^\mu$, is the same for all. So $p\cdot p = \gamma^2m^2(1-v^2) = m^2$. For small $v$, $\gamma m \approx m + \tfrac12mv^2$: rest energy plus the kinetic energy you know from school. Rest energy went unnoticed because it does not change in daily life.
:::

An LHC proton of 6.8 TeV has $\gamma = 6{,}800/0.938 = 7{,}250$. It is slower than light by just 3 metres per second. Pushing harder hardly changes its speed any more. It changes the energy.

## The physicist's favourite trick

Add up the energies and momenta of several particles and apply {@eq:mass} to the total. The result is called the **invariant mass** $M$ of the group:

$$M^2 = \Big(\sum E\Big)^2 - \Big(\sum \mathbf p\Big)^2.$$ {#eq:invmass}

If the particles all came from one parent, $M$ is the parent's mass, no matter how fast it was going and how the pieces flew off. The parent may have lived for $10^{-25}$ s and moved less than the width of a proton. Its mass is still written in its children.

{{fig decay wide | The same decay of a particle of mass 125 into two photons, seen at rest and from the side at two speeds. Every energy and angle differs. The invariant mass is 125 each time.}}

This is how the Z and the Higgs boson were found, and most other particles that live too short a time to be seen. In {@ch:evidence} we do it with real data.

::: key
Energy and momentum depend on who looks. Mass does not: $m^2 = E^2-p^2$. For a group of particles it reveals the parent they came from.
:::

::: cards
Q: How are energy, momentum and mass related (c = 1)?
A: E² = p² + m². At rest E = m; with no mass, E = p and the speed is that of light.
Q: What is the invariant mass of a group of particles, and why is it useful?
A: √((ΣE)² − (Σp)²). All observers agree on it, and it equals the mass of the parent that decayed into them.
Q: Why must forces be carried by fields and not act instantly at a distance?
A: "At the same instant" differs between observers, so influence can only pass from point to neighbouring point, at most at light speed.
:::

::: problems
P: Two photons of 80 GeV and 60 GeV fly off with an angle of 129° between them. What parent could they have come from?
S: For photons $E=p$, so $M^2 = 2E_1E_2(1-\cos\theta) = 2\times80\times60\times(1+0.629) = 15{,}640$, and $M = 125$ GeV: the mass of the Higgs boson. This is one of the two ways in which it was discovered.
P: A proton of 6.8 TeV hits a proton at rest. What invariant mass is available for new particles? Compare with two such proton beams meeting head on.
S: At rest: $M^2 = (E+m)^2 - p^2 = 2m^2 + 2Em \approx 2\times6800\times0.938$, so $M = 113$ GeV. Head on, momenta cancel and $M = 13{,}600$ GeV. The first collision wastes nearly everything on moving the debris forward. That is why the largest machines are colliders.
P: The pion decays into a muon and a neutrino. With masses 139.57, 105.66 and 0 MeV, what is the muon's momentum if the pion is at rest?
S: The momenta are equal and opposite, $p$. Energy: $139.57 = p + \sqrt{p^2+105.66^2}$. Move $p$ over and square: $p = (139.57^2-105.66^2)/(2\times139.57) = 29.8$ MeV. Every such muon has exactly this momentum. When decays do *not* give a sharp value, a third particle is hiding, and that is how the neutrino was proposed.
P: You fall asleep on a spaceship at $\gamma=10$ for 8 hours. How much time passes on Earth? Does the crew see your heart beat slowly?
S: 80 hours. No: to them you are at rest and nothing is slow. They would say that the *Earth's* clocks run slow. There is no contradiction, because the two sides disagree about which distant events are simultaneous. Only if one party turns round can the clocks be compared in one place, and then the one that turned is younger.
:::
