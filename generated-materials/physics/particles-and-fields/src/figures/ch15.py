from _c import *
import running as R, freeze_out as FO, helium as HE
from scipy.integrate import solve_ivp
# --- parallel transport on a sphere, done numerically
def transport(path, v):
    P = np.array(path); out = [v]
    for a, b in zip(P[:-1], P[1:]): v = v - b * (v @ b); v = v / np.linalg.norm(v); out.append(v)
    return P, np.array(out)
S = lambda la, lo: np.array([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)]); h = np.pi / 2; k = 600; d = 1.25
p = [S(0, q) for q in np.linspace(0, d, k)] + [S(q, d) for q in np.linspace(0, h, k)] + [S(q, 0) for q in np.linspace(h, 0, k)]; P, V = transport(p, np.array([0, 0, 1.])); end = np.degrees(np.arccos(V[0] @ V[-1])); print("holonomy", end, "excess", np.degrees(d))
f = fig(6.5, 3.0); el, az = .42, .62; e1 = np.array([-np.sin(az), np.cos(az), 0]); e3 = S(el, az); e2 = np.cross(e3, e1); pr = lambda q: np.array([q @ e1, q @ e2])
ax = flat(f, [0, 0, .5, 1], (-1.3, 1.3), (-1.2, 1.35)); ax.add_patch(plt.Circle((0, 0), 1, color=FILL)); ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=MUTE, lw=.8))
for la in np.radians((-60, -30, 0, 30, 60)): q = np.array([S(la, t) for t in np.linspace(0, 2*np.pi, 200)]); m = q @ e3 > 0; x = np.where(m[:, None], q @ np.c_[e1, e2], np.nan); line(ax, x[:, 0], x[:, 1], GRID, .8)
for lo in np.radians(range(0, 360, 30)): q = np.array([S(t, lo) for t in np.linspace(-h, h, 100)]); m = q @ e3 > 0; x = np.where(m[:, None], q @ np.c_[e1, e2], np.nan); line(ax, x[:, 0], x[:, 1], GRID, .8)
x = P @ np.c_[e1, e2]; line(ax, x[:, 0], x[:, 1], INK, 1.7)
for i in list(range(0, len(P), 200)) + [len(P) - 1]: a = pr(P[i]); b = pr(P[i] + .3 * V[i]); arr(ax, a, b, RED if i == len(P) - 1 else BLUE, 2.2 if i == len(P) - 1 else 1.7, 11)
s = pr(P[0]); label(ax, s[0] - .12, s[1] - .17, "start and end", ha="center"); f.text(.55, .62, f"corners: 90° + 90° + {np.degrees(d):.0f}° = {180 + np.degrees(d):.0f}°\n\nmore than a flat triangle: {np.degrees(d):.0f}°\n\nturn of the arrow: {end:.0f}°", fontsize=9.5, va="center", color=INK); f.text(.55, .3, "blue: carried along      red: on return", fontsize=8.5, color=MUTE); save(f, "holonomy")
# --- orbits in Schwarzschild, M = 1, by angle
def orb(u0, du0, L, turns=6):
    ev = lambda t, y: y[0] - .5; ev.terminal = True; ev2 = lambda t, y: y[0] - 1/900; ev2.terminal = True; ev2.direction = -1
    s = solve_ivp(lambda t, y: [y[1], 1 / L**2 - y[0] + 3 * y[0]**2], (0, 2 * np.pi * turns), [u0, du0], events=(ev, ev2), max_step=.02, rtol=1e-10); return np.cos(s.t) / s.y[0], np.sin(s.t) / s.y[0]
f = fig(6.5, 2.6)
for i, (r0, L, t, R0, n) in enumerate(((400., np.sqrt(400 * .6), "far away (at a tenth of the scale)", 440, 4), (24., 3.92, "close", 28, 5), (24., 3.4, "too slow: it falls in", 28, 5))):
    ax = flat(f, [i * .337, 0, .326, .92], (-R0, R0), (-R0, R0), t); ax.add_patch(plt.Circle((0, 0), max(2, R0 / 90), color=INK, zorder=4)); ax.add_patch(plt.Circle((0, 0), 6, fill=False, color=MUTE, lw=.9, ls=(0, (3, 3)))); x, y = orb(1 / r0, 0, L, n); line(ax, x, y, RED if i == 2 else BLUE, 1.2); dot(ax, (r0, 0), RED if i == 2 else BLUE, 24); print("orbit", i, np.hypot(x, y).min())
save(f, "orbit-p")
# --- light that climbs in a rocket, and in a tower (a sketch, not to scale)
f = fig(6.5, 3.0); ax = flat(f, [0, 0, 1, 1], (0, 13), (0, 6))
def cabin(x, y, w=1.7, h=3.4, flame=0):
    ax.add_patch(plt.Rectangle((x, y), w, h, fc=FILL, ec=MUTE, lw=1.1)); xs = x + w / 2
    if flame: ax.add_patch(plt.Polygon([(xs - .4, y), (xs + .4, y), (xs, y - .55)], color=RED, lw=0))
    for q in (y + .18, y + h - .18): ax.add_patch(plt.Circle((x + .32, q + (.12 if q < y + 1 else -.12)), .2, fc=PAPER, ec=INK, lw=1.1, zorder=5)); c = q + (.12 if q < y + 1 else -.12); line(ax, [x + .32, x + .32, x + .42], [c + .14, c, c - .03], INK, 1, zorder=6)
    return xs
def train(ax, x, a, b, n, c=EM): t = np.linspace(0, 1, 300); line(ax, x + .17 * np.sin(2 * np.pi * n * t), a + (b - a) * t, c, 1.7)
xs = cabin(.5, .9, flame=1); train(ax, xs + .3, 1.1, 2.2, 4); arr(ax, (2.55, .95), (2.55, 1.55), BLUE, 2); label(ax, 2.7, 1.1, "slow", color=BLUE)
xs = cabin(4.1, 1.9, flame=1); train(ax, xs + .3, 3.95, 5.2, 3); arr(ax, (6.15, 1.95), (6.15, 3.35), BLUE, 2); label(ax, 6.3, 2.5, "faster", color=BLUE); xs = cabin(9.6, .6)
ax.add_patch(plt.Rectangle((8.5, .28), 4, .32, color=GRID, lw=0)); train(ax, xs + .3, .8, 1.9, 4); train(ax, xs + .3, 2.65, 3.9, 3); arr(ax, (11.7, 3.4), (11.7, 2.2), INK, 1.6); label(ax, 11.85, 2.7, "weight")
label(ax, .5, 5.55, "Rocket: crests leave..."); label(ax, 4.1, 5.55, "...and arrive"); label(ax, 9.0, 5.55, "Tower: it must be the same"); ctr(ax, 10.45, .12, "ground", color=MUTE, va="center"); save(f, "climb")
# --- two walkers on a ball, and two balls in a space station
f = fig(6.5, 2.9); ax = flat(f, [0, 0, .44, 1], (-1.3, 1.3), (-1.25, 1.4)); ax.add_patch(plt.Circle((0, 0), 1, color=FILL)); ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=MUTE, lw=.8)); az = .3; e1 = np.array([-np.sin(az), np.cos(az), 0]); e3 = S(.45, az); e2 = np.cross(e3, e1); pr = lambda q: np.array([q @ e1, q @ e2])
for la in np.radians((-30, 0, 30, 60)): q = np.array([S(la, t) for t in np.linspace(0, 2*np.pi, 200)]); m = q @ e3 > 0; x = np.where(m[:, None], q @ np.c_[e1, e2], np.nan); line(ax, x[:, 0], x[:, 1], GRID, .8)
for lo, c in ((az - .45, BLUE), (az + .45, RED)):
    q = np.array([S(t, lo) for t in np.linspace(0, h, 100)]) @ np.c_[e1, e2]; line(ax, q[:, 0], q[:, 1], c, 2); arr(ax, q[40], q[46], c, 2, 12); dot(ax, q[0], c, 30)
a = pr(S(h, 0)); ctr(ax, a[0], a[1] + .2, "they meet at the pole"); b = pr(S(0, az)); ctr(ax, b[0], b[1] - .17, "start side by side")
ax = f.add_axes([.55, .19, .42, .68]); T = 2 * np.pi * np.sqrt((6.371e6 + 4.2e5)**3 / 3.986e14) / 60; t = np.linspace(0, T / 2, 200); y = np.cos(2 * np.pi * t / T) / 2; line(ax, t, y, BLUE, 2); line(ax, t, -y, RED, 2); ax.set_xlabel("minutes"); ax.set_ylabel("sideways position (m)"); ax.set_xticks([0, 10, 20, 30, 40]); ax.set_yticks([-.5, 0, .5]); label(ax, T / 4, .4, f"they meet\nafter {T/4:.0f} minutes", ha="center"); dot(ax, (T / 4, 0), INK, 26); ax.set_title("two balls let go in a space station", fontsize=8.5, fontweight="normal"); print("station", T, T / 4); save(f, "walkers")
# --- a small cloud of balls, falling
f = fig(6.5, 2.35); r = np.linspace(0, 2 * np.pi, 25)[:-1]; k2 = .22; tall = 1.45
for i, (sx, sy, n) in enumerate(((1, 1, "at the start"), (tall**-.5, tall, "falling, with the Earth below"), (1 - 1.25 * k2, 1 - 1.25 * k2, "falling, with matter inside"))):
    ax = flat(f, [i / 3, 0, .333, 1], (-1.9, 1.9), (-1.95, 2.1)); ctr(ax, 0, 1.85, n)
    if i: ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=MUTE, lw=.9, ls=(0, (3, 3))))
    if i == 2: g = np.random.default_rng(2); u = np.sqrt(g.random(60)) * .7; v = g.random(60) * 2 * np.pi; ax.scatter(u * np.cos(v), u * np.sin(v), s=5, color=MUTE, lw=0)
    ax.scatter(sx * np.cos(r), sy * np.sin(r), s=20, color=BLUE, lw=0, zorder=5)
    if i == 1: [arr(ax, a, b, INK, 1.4) for a, b in (((-1.5, 0), (-1.0, 0)), ((1.5, 0), (1.0, 0)), ((.0, .75), (.0, 1.25)), ((.0, -.75), (.0, -1.25)))]
    if i == 2: [arr(ax, (1.45 * np.cos(q), 1.45 * np.sin(q)), (1.02 * np.cos(q), 1.02 * np.sin(q)), INK, 1.4) for q in np.arange(8) * np.pi / 4]
    ctr(ax, 0, -1.8, ("", "volume: unchanged", "volume: shrinks")[i])
save(f, "dustball")
# --- how small a detail can be seen
f = fig(6.5, 2.8); ax = f.add_axes([.11, .17, .85, .78]); E = np.logspace(15, 23, 300); a = 1.97327e-16 / E; b = 2 * 1.61626e-35 * E / 1.22089e19; line(ax, E, a, EM, 2); line(ax, E, b, INK, 2); line(ax, E, np.maximum(a, b), RED, 6, alpha=.25)
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_ylim(1e-39, 1e-30); ax.set_xlabel("energy of the probe (GeV)"); ax.set_ylabel("length (m)"); label(ax, 1.4e17, 8e-33, "wavelength: finer\nwith more energy", color=EM); label(ax, 1.1e23, 5e-35, "black hole: larger\nwith more energy", ha="right"); ctr(ax, 8e18, 3e-38, "no probe sees anything\nsmaller than the thick line", color=RED); ax.axhline(1.61626e-35, color=MUTE, lw=.8, ls=(0, (3, 3))); label(ax, 1.3e15, 2.4e-35, "Planck length", color=MUTE); save(f, "smallest")
# --- the galaxy M33. Speeds read off figure 2b of Corbelli and Salucci (2000), astro-ph/9909252. Stars: their best fit, 3.4e9 suns, scale 1.2 kpc.
# Gas: a disc whose curve peaks at 40 km/s near 8 kpc and has 30 km/s at 16 kpc, as they state. 5 arcmin = 1 kpc.
from scipy.special import i0, i1, k0, k1
seen = np.array([(2, 37), (4, 55), (6, 68), (8, 80), (10, 87), (14, 93), (20, 101), (28, 105), (34, 109), (40, 117), (46, 119), (52.5, 118), (58.5, 120), (64.5, 124), (71, 131), (77, 135)]); r = np.linspace(.2, 16.4, 200); disc = lambda r, d: (r / d)**2 * (i0(r / 2 / d) * k0(r / 2 / d) - i1(r / 2 / d) * k1(r / 2 / d))
stars = 4.30091e-6 * 3.4e9 / 2 / 1.2 * disc(r, 1.2); gas = disc(r, 3.65); gas = gas / gas.max() * 40**2; lum = np.sqrt(stars + gas); print("M33 at 16 kpc: stars", np.sqrt(np.interp(16, r, stars)), "gas", np.sqrt(np.interp(16, r, gas)), "both", np.interp(16, r, lum), "peak", lum.max(), "mass ratio at 15.4", (135 / np.interp(15.4, r, lum))**2)
f = fig(6.5, 2.8); ax = f.add_axes([.1, .17, .86, .78]); line(ax, 3.2616 * r, lum, BLUE, 2.2); ax.scatter(3.2616 * seen[:, 0] / 5, seen[:, 1], s=20, color=INK, lw=0, zorder=5); ax.set_ylim(0, 160); ax.set_xlim(0, 55); ax.set_xlabel("distance from the centre (thousand light years)"); ax.set_ylabel("speed (km/s)"); label(ax, 26, 132, "measured"); label(ax, 17, 38, "expected from the stars and the gas", color=BLUE)
arr(ax, (50.2, 52), (50.2, 128), INK, 1.5); label(ax, 49.3, 88, "8 times the mass is needed here", ha="right"); save(f, "spinning")
# --- helium: neutrons in balance and in fact, for three strengths of the weak force
f = fig(6.5, 2.7)
for i, (w, n) in enumerate(((1, "as it is"), (2, "weak force twice as strong"), (.5, "weak force half as strong"))):
    def ch(u, y): T = np.exp(-u); m = HE.meetings(T) * w**2; b = m * np.exp(-HE.gap / T); return [(b * (1 - y[0]) - m * y[0] - w**2 * y[0] / HE.life) / HE.expansion(T), 1 / HE.expansion(T)]
    s = solve_ivp(ch, (-np.log(10), -np.log(.105)), [.4677, .0074], "Radau", max_step=.02, rtol=1e-8, dense_output=True); u = np.linspace(-np.log(10), -np.log(.105), 400); X, t = s.sol(u); m = t > .03
    ax = f.add_axes([.08 + i * .315, .2, .28, .68]); line(ax, t[m], 100 / (1 + np.exp(HE.gap * np.exp(u[m]))), INK, 1.2, ls=(0, (4, 3))); line(ax, t[m], 100 * X[m], BLUE, 2.2); dot(ax, (t[-1], 100 * X[-1]), INK, 26); ax.set_xscale("log"); ax.set_ylim(0, 50); ax.set_xlim(.03, 300); ax.set_xticks([.1, 1, 10, 100]); ax.set_xticklabels(["0.1", "1", "10", "100"]); ax.set_title(n, fontsize=8.5, fontweight="normal"); ax.set_xlabel("age (seconds)"); print("helium", w, 200 * X[-1])
    if i == 0: ax.set_ylabel("neutrons (% of all)")
    label(ax, 280, 100 * X[-1] + 6 if w > .7 else 100 * X[-1] + 6, f"helium {200*X[-1]:.0f}%", ha="right")
    if i == 0: label(ax, .045, 4, "dashed:\nin balance", color=MUTE)
save(f, "helium-p")
# --- strengths
f = fig(6.5, 2.9); ax = f.add_axes([.1, .17, .86, .78]); Q = np.logspace(2, 19.5, 300); l = np.log(Q / 91.19) / (2 * np.pi)
for a, b, c, n, y in ((59.01 / (5/3) , 41/10 * .6, EM, "hypercharge", .6), (29.59, -19/6, WEAK, "weak", 1.5), (8.47, -7, STRONG, "strong", 1.5)): v = 1 / ((a * 5/3 if n == "hypercharge" else a) - (41/10 if n == "hypercharge" else b) * l); line(ax, Q, v, c, 2); label(ax, {"strong": 2.5e3, "weak": 3e5, "hypercharge": 4e7}[n], .6, n, color=c, va="center")
line(ax, Q, (Q / 1.2209e19)**2, INK, 2.2); ax.set_xscale("log"); ax.set_yscale("log"); ax.set_ylim(1e-9, 9); ax.set_xlim(1e2, 3e19); label(ax, 1.2e14, 2e-7, "gravity", rotation=0); ax.set_xlabel("energy (GeV)"); ax.set_ylabel("strength (pure number)"); ax.axvline(1e3, color=MUTE, lw=.8, ls=(0, (3, 3))); label(ax, 1.4e3, 3e-8, "quarks at the LHC", color=MUTE); ax.axvline(1.22e19, color=MUTE, lw=.8, ls=(0, (3, 3))); label(ax, 9e18, 3e-9, "Planck energy", color=MUTE, ha="right"); save(f, "strength")
# --- thermal history
f = fig(6.5, 3.3); ax = f.add_axes([.1, .15, .86, .81]); T = np.logspace(3, -5, 400); from math import pi
knots = [(1e3, 106.75), (200, 106.75), (80, 96), (10, 86.25), (3, 76), (.4, 61.75), (.2, 45), (.15, 20), (.12, 17.25), (.05, 11.5), (.02, 10.75), (.001, 10.7), (.0004, 6), (.0001, 3.4), (1e-5, 3.4)]; g = np.interp(np.log(T), np.log([k[0] for k in knots][::-1]), [k[1] for k in knots][::-1]); t = .301 / np.sqrt(g) * 1.2209e19 / T**2 * 6.582e-25; print("t(160 GeV)", np.interp(-160, -T, t), "t(1 MeV)", np.interp(-1e-3, -T, t)); line(ax, t, T, RED, 2.2); ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("age of the universe (seconds)"); ax.set_ylabel("temperature (GeV)")
for q, n, right in ((160, "the Higgs field falls off its hill", 1), (.155, "quarks are caught in protons and neutrons", 1), (.0008, "neutrons fall out of balance", 1), (.0001, "helium nuclei form", 1)): x = np.interp(-q, -T, t); dot(ax, (x, q), INK, 30); label(ax, x * 2.2, q * 1.5, n, va="center")
ax.set_xlim(1e-13, 3e9); ax.set_ylim(1e-5, 2e3); ax.set_yticks([1e-4, 1e-2, 1, 100]); ax.set_xticks([1e-12, 1e-8, 1e-4, 1, 1e4]); ax.set_xticklabels(["10⁻¹²", "10⁻⁸", "10⁻⁴", "1", "10⁴"]); save(f, "history")
# --- freeze-out
f = fig(6.5, 2.9); ax = f.add_axes([.1, .17, .62, .78]); x = np.logspace(np.log10(5), 3, 400)
for sv, c, n in ((2e-27, TEAL, "2 × 10⁻²⁷: 1.07 is left"), (2e-26, BLUE, "2 × 10⁻²⁶: 0.12, as measured"), (2e-25, VIOLET, "2 × 10⁻²⁵: 0.013")): s, le, om = FO.relic(100, sv); y = np.exp(s.sol(x)[0]); line(ax, x, y, c, 2); label(ax, 1080, y[-1], n, color=c, va="center", clip_on=False); print("freeze", sv, om)
line(ax, x, np.exp(le(x)), INK, 1.3, ls=(0, (4, 3))); label(ax, 40, 2e-15, "if they stayed\nin balance"); ax.set_xscale("log"); ax.set_yscale("log"); ax.set_ylim(1e-16, 1e-2); ax.set_xlim(5, 1000); ax.set_xlabel("mass / temperature   (cooler →)"); ax.set_ylabel("particles per unit of entropy"); ax.set_xticks([10, 100, 1000]); ax.set_xticklabels(["10", "100", "1,000"]); save(f, "freeze")
