from _c import *
import dirac
rng = np.random.default_rng(4)
# --- spinor turn
f = fig(6.5, 2.7); an = [0, 90, 180, 270, 360, 540, 720]
ax = flat(f, [0, 0, 1, 1], (-.9, 7), (-1.55, 1.75))
for i, a in enumerate(an):
    q = np.radians(a); ax.add_patch(plt.Circle((i, .95), .36, fill=False, color=GRID, lw=1.2)); arr(ax, (i, .95), (i + .36 * np.sin(q), .95 + .36 * np.cos(q)), BLUE, 2.2, 12); ctr(ax, i, 1.55, f"{a}°")
    c = np.cos(q / 2); ax.plot([i - .3, i + .3], [-.75, -.75], color=MUTE, lw=.8); ax.bar([i], [c * .6], .22, bottom=-.75, color=RED if c < -1e-9 else TEAL, lw=0); ctr(ax, i + .0, -1.5, f"{c:+.2f}".replace("+0.00", "0").replace("-0.00", "0").replace("-", "−"))
label(ax, -.95, .95, "spin\npoints", va="center", color=BLUE); label(ax, -.95, -.75, "ampli-\ntude", va="center"); save(f, "spin-p")
# --- bosons, fermions
f = fig(6.5, 2.9); x = np.linspace(0, 1, 260); X, Y = np.meshgrid(x, x); a = lambda x: np.sin(np.pi * x); b = lambda x: np.sin(2 * np.pi * x)
for i, (s, t) in enumerate(((0, "two different particles"), (1, "two bosons"), (-1, "two fermions"))):
    p = (a(X) * b(Y) + s * b(X) * a(Y))**2; p /= p.sum(); ax = f.add_axes([.04 + i * .325, .13, .3, .75]); ax.imshow(p, cmap=plate, extent=[0, 1, 0, 1], vmax=p.max() * 1.05); ax.plot([0, 1], [0, 1], color=RED, lw=1, ls=(0, (4, 3))); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("place of particle 1"); ax.set_title(t, fontweight="normal", fontsize=8.5)
    if not i: ax.set_ylabel("place of particle 2")
save(f, "exchange")
# --- antimatter zigzag
f = fig(6.5, 3.2); P = np.array([[-1.7, -1.6], [-.55, -.15], [.75, .25], [1.75, 1.75]]); v = .62; g = 1 / np.sqrt(1 - v*v); B = np.c_[g * (P[:, 0] - v * P[:, 1]), g * (P[:, 1] - v * P[:, 0])]
for i, (Q, t) in enumerate(((P, "Observer 1: one electron, scattered twice"), (B, "Observer 2, moving fast: a pair in between"))):
    ax = flat(f, [i * .505, 0, .495, .92], (-2.35, 2.45), (-1.95, 1.95), t); arr(ax, (-2.25, -1.85), (-2.25, 1.85), MUTE, .8, 7); label(ax, -2.15, 1.65, "time", color=MUTE)
    for j in range(3): back = Q[j + 1, 1] < Q[j, 1]; fermion(ax, Q[j], Q[j + 1], RED if back else BLUE, 2.2)
    dot(ax, Q[1], INK, 34); dot(ax, Q[2], INK, 34); label(ax, *(Q[1] + (.1, -.26)), "A"); label(ax, *(Q[2] + (-.02, .14) if i == 0 else Q[2] + (.12, -.18)), "B")
    if i: label(ax, *((Q[1] + Q[2]) / 2 + (-.1, .12)), "positron", color=RED, ha="right" if 0 else "left"); y = (Q[1, 1] + Q[2, 1]) / 2; ax.plot([-2.0, 2.3], [y, y], color=MUTE, lw=.8, ls=(0, (4, 3))); label(ax, 2.35, y - .3, "now: three particles", color=MUTE, ha="right"); print("zig", B)
save(f, "antimatter")
# --- handedness
f = fig(6.5, 2.2); ax = flat(f, [0, 0, 1, 1], (0, 13), (-.3, 4.1))
def screw(x, y, d, s, name, c=BLUE):
    """particle flying in direction d (+1 right), spin arrow direction s"""
    ax.add_patch(plt.Circle((x, y), .3, color=c)); arr(ax, (x, y + .55), (x + d * 1.5, y + .55), MUTE, 1.3); arr(ax, (x - s * .75, y), (x + s * .75, y), INK, 2.2, 13); label(ax, x + 1.75, y + .1, name, va="center")
label(ax, .1, 3.8, "no mass: everyone agrees"); screw(1.2, 2.5, 1, 1, "right-handed"); screw(1.2, .8, 1, -1, "left-handed"); ax.plot([6.3, 6.3], [-.2, 4], color=GRID, lw=1); label(ax, 6.7, 3.8, "with mass: depends on who looks"); screw(8.1, 2.5, 1, 1, "you: right-handed"); screw(8.1, .8, -1, 1, "seen from a faster\nship: left-handed"); label(ax, .1, -.15, "upper arrow: flight      arrow through the ball: spin", color=MUTE, fontsize=8); save(f, "handed")
# --- angular distribution
f = fig(6.5, 2.8); N = 4000; c = np.linspace(-1, 1, 41); m = (c[1:] + c[:-1]) / 2; w = np.array([dirac.M2(5, q) for q in m]); w /= w.sum(); u = rng.choice(40, N, p=w); X = c[u] + rng.random(N) * .05
ax = flat(f, [0, 0, .42, .92], (-1.25, 1.25), (-1.25, 1.25), "Muons, seen from the side"); ph = rng.random(N) * 2 * np.pi; Y = np.sqrt(1 - X**2) * np.cos(ph); ax.scatter(X, Y, s=1.2, color=BLUE, lw=0, rasterized=True); arr(ax, (-1.25, 0), (-.35, 0), INK, 1.5); arr(ax, (1.25, 0), (.35, 0), INK, 1.5); ctr(ax, 0, 0, "beams", fontsize=8, bbox=dict(fc=PAPER, ec="none", pad=1))
ax = f.add_axes([.54, .18, .45, .75]); h, _ = np.histogram(X, np.linspace(-1, 1, 21)); q = np.linspace(-.95, .95, 20); ax.errorbar(q, h, np.sqrt(h), fmt="o", ms=3.5, color=BLUE, lw=1); t = np.linspace(-1, 1, 200); line(ax, t, N * .1 * 3/8 * (1 + t*t), RED, 1.8); line(ax, t, N * .1 * 3/4 * (1 - t*t), MUTE, 1.2, ls=(0, (4, 3))); ax.set_ylim(0, 350); ax.set_xlabel("cos θ"); ax.set_ylabel("muons per bin"); label(ax, 0, 90, "1 + cos²θ", color=RED, ha="center"); label(ax, 0, 312, "if spin 0", color=MUTE, ha="center"); save(f, "angular")
# --- the second magnet, and an amplitude that turns half as far
f = fig(6.5, 3.1); ax = flat(f, [0, 0, 1, 1], (-1.15, 10.6), (-3.15, 1.75))
for i, a in enumerate((0, 60, 90, 180, 360)):
    x = i * 2.25 + .15; q = np.radians(a); h = q / 2; ax.add_patch(plt.Circle((x, .55), .8, fill=False, color=GRID, lw=1.2)); ctr(ax, x, 1.58, f"tilt {a}°")
    line(ax, [x, x], [.55, 1.35], MUTE, 1.2, ls=(0, (3, 2))); arr(ax, (x, .55), (x + .8 * np.sin(q), .55 + .8 * np.cos(q)), BLUE, 2.2, 12)
    o = (x, -1.75); ax.add_patch(plt.Circle(o, .8, fill=False, color=GRID, lw=1.2)); line(ax, [x - .9, x + .95], [o[1]] * 2, MUTE, .7); line(ax, [x, x], [o[1] - .9, o[1] + .95], MUTE, .7); u, d = np.cos(h), np.sin(h); c = RED if u < -.01 else TEAL
    if .01 < d < .99: line(ax, [x, x + .8 * d, x + .8 * d], [o[1] + .8 * u, o[1] + .8 * u, o[1]], MUTE, .9, ls=(0, (2, 2)))
    arr(ax, o, (x + .8 * d, o[1] + .8 * u), c, 2.2, 12); ctr(ax, x, -2.95, f"up: {round(100 * u * u)}%")
label(ax, -1.15, 1.58, "magnet", va="center", color=BLUE, fontsize=8); label(ax, -1.15, -.62, "amplitudes", va="center", fontsize=8); label(ax, .24, -.72, "up", fontsize=7.5, color=MUTE); label(ax, 1.0, -1.66, "down", fontsize=7.5, color=MUTE); save(f, "tilt-p")
# --- neutrons on two ways, one of them turned
f = fig(6.5, 2.5); ax = flat(f, [0, 0, .46, 1], (0, 10), (-.3, 7.6), eq=False)
for x in (1.5, 4.9, 8.3): ax.add_patch(plt.Rectangle((x - .12, .7), .24, 5.6, color=FILL, ec=MUTE, lw=.8))
arr(ax, (0, 3.5), (1.4, 3.5), BLUE, 1.8); line(ax, [1.5, 4.9, 8.3], [3.5, 5.5, 3.5], BLUE, 1.8); line(ax, [1.5, 4.9, 8.3], [3.5, 1.5, 3.5], BLUE, 1.8); arr(ax, (8.3, 3.5), (9.9, 3.5), BLUE, 1.8)
ax.add_patch(plt.Rectangle((2.55, 4.05), 1.3, 1.5, color=GOLD, alpha=.35, lw=0)); ctr(ax, 3.2, 6.05, "magnet", color=GOLD); ctr(ax, 4.9, 6.85, "crystal plates", color=MUTE); ctr(ax, 3.2, .1, "not turned", color=BLUE); ctr(ax, 9.0, 4.3, "beam", fontsize=8)
ax = f.add_axes([.55, .2, .44, .7]); t = np.linspace(0, 720, 400); line(ax, t, (1 + np.cos(np.radians(t))) / 2, MUTE, 1.2, ls=(0, (4, 3))); line(ax, t, (1 + np.cos(np.radians(t / 2))) / 2, BLUE, 2.2); ax.set_xticks([0, 180, 360, 540, 720]); ax.set_xticklabels([f"{k}°" for k in (0, 180, 360, 540, 720)]); ax.set_yticks([0, .5, 1]); ax.set_ylim(0, 1.18); ax.set_xlabel("turn on one of the two ways"); ax.set_ylabel("brightness"); label(ax, 360, 1.05, "if a full turn changed nothing", color=MUTE, ha="center", fontsize=8); save(f, "flip")
# --- filling a box
f = fig(6.5, 3)
for i, t in enumerate(("Six bosons: energy 6", "Six electrons: energy 28")):
    ax = flat(f, [i * .5, 0, .49, .92], (-.25, 1.35), (-.6, 11.2), t, eq=False); x = np.linspace(0, 1, 100)
    line(ax, [0, 0], [0, 10.8], INK, 2); line(ax, [1, 1], [0, 10.8], INK, 2)
    for n in (1, 2, 3): line(ax, [0, 1], [n*n, n*n], GRID, 1); line(ax, x, n*n + .75 * np.sin(n * np.pi * x), MUTE, 1); label(ax, 1.04, n*n, str(n*n), va="center", color=MUTE)
    if i: [arr(ax, (.5 + s * .08, n*n - s * .55), (.5 + s * .08, n*n + s * .55), BLUE, 2.2, 11) for n in (1, 2, 3) for s in (-1, 1)]
    else: ax.scatter(np.linspace(.2, .8, 6), np.ones(6), s=42, color=GOLD, zorder=5, lw=0)
save(f, "fill-p")
# --- two roots
f = fig(6.5, 2.8); ax = f.add_axes([.09, .16, .6, .8]); p = np.linspace(-2.2, 2.2, 300); e = np.sqrt(p*p + .511**2); line(ax, p, e, BLUE, 2.4); line(ax, p, -e, RED, 2.4); ax.axhline(0, color=GRID, lw=1); line(ax, p, abs(p), MUTE, .8, ls=(0, (4, 3))); line(ax, p, -abs(p), MUTE, .8, ls=(0, (4, 3)))
arr(ax, (0, .47), (0, -.47), INK, 1.4); label(ax, .1, .0, "gap: 1.02 MeV", va="center"); ax.set_xlabel("momentum (MeV)"); ax.set_ylabel("energy (MeV)"); label(ax, 2.3, 2.1, "electrons", color=BLUE, va="center"); label(ax, 2.3, -2.1, "the other root", color=RED, va="center"); label(ax, 2.3, 1.55, "dashed: without mass", color=MUTE, va="center", fontsize=8); save(f, "branches")
# --- quarks against muons. Averages, weighted by uncertainty, of the values collected by the Particle Data Group (rpp2022-hadronicrpp_page1001.dat):
# mean energy in GeV, mean R, median uncertainty of one measurement, for the bins 2, 2.5, 3.05 | 3.12, 3.68 | 4.5, 5, 6, 7, 8, 9.3 | 12, 15, 25, 31, 35, 40
R = np.array([[2.24, 2.22, .07], [2.77, 2.28, .08], [3.42, 2.21, .07], [4.58, 3.44, .21], [5.34, 3.46, .23], [6.34, 3.43, .22], [7.44, 3.61, .23], [8.71, 3.57, .21], [13.65, 3.95, .29], [21.94, 3.86, .19], [28.84, 3.94, .31], [33.71, 3.91, .22], [35.85, 3.99, .22]])
f = fig(6.5, 3); ax = f.add_axes([.08, .16, .9, .8]); ax.axvspan(3.7, 4.5, color=FILL, lw=0); ax.set_xscale("log"); ax.set_xlim(1.9, 45); ax.set_ylim(0, 4.6)
for N, c in ((1, MUTE), (3, RED)):
    line(ax, [2, 3.7, 3.7, 10.5, 10.5, 42], [N * k for k in (2/3, 2/3, 10/9, 10/9, 11/9, 11/9)], c, 1.8)
label(ax, 15, 3.3, "each quark counted three times", color=RED); label(ax, 15, .85, "each quark counted once", color=MUTE); ctr(ax, 4.08, .25, "charm", fontsize=8, color=MUTE); label(ax, 10.7, .25, "bottom", fontsize=8, color=MUTE, va="center"); label(ax, 2.05, 1.6, "u, d, s", fontsize=8, color=MUTE); ax.errorbar(R[:, 0], R[:, 1], R[:, 2], fmt="o", ms=4, color=BLUE, lw=1); label(ax, 5, 4.05, "measured", color=BLUE)
ax.set_xticks([2, 3, 5, 10, 20, 40]); ax.set_xticklabels(["2", "3", "5", "10", "20", "40"]); ax.minorticks_off(); ax.set_xlabel("total energy (GeV)"); ax.set_ylabel("R"); save(f, "rcount")
