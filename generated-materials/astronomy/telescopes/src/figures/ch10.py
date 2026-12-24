from _c import *
from matplotlib.patches import Rectangle as Rc
wave = lambda l: ["#5a2ca0", "#2563c9", "#0a9080", "#c98a00", "#d8343a"][int(np.clip(l * 5, 0, 4))]
# --- layout
f = fig(6.5, 2.35); ax = bare(f.add_axes([0, 0, 1, 1])); ax.set_xlim(-1, 13); ax.set_ylim(-3.05, 2.1); ax.set_aspect("equal"); lens = lambda x, y, h, a=0: ax.add_patch(plt.matplotlib.patches.Ellipse((x, y), .28, 2 * h, angle=a, fc=FILL, ec=INK, lw=1))
ax.plot([1, 1], [.12, 1.1], color=INK, lw=2.5); ax.plot([1, 1], [-.12, -1.1], color=INK, lw=2.5); label(ax, 1, 1.25, "slit", ha="center"); ax.plot([-.6, 1, -.6], [.43, 0, -.43], color=INK, lw=1); label(ax, -.95, -.55, "light from\ntelescope", va="top", fontsize=8)
for h in (-.8, 0, .8): ax.plot([1, 4, 6.4 - .55 * h], [0, h, h], color=INK, lw=1)
lens(4, 0, 1.05); label(ax, 4, 1.25, "collimator\nmakes rays parallel", ha="center"); g = np.array([-.55, 1.]); ax.plot([6.4 - .55 * 1.15, 6.4 + .55 * 1.15], [1.15, -1.15], color=INK, lw=3); label(ax, 6.5, 1.35, "grating sends each colour\na different way", ha="left")
for k, l in enumerate(np.linspace(.05, .95, 5)):
    a = np.radians(-14 - 7 * k + 9); d = np.array([np.cos(a), np.sin(a)]); c0 = np.array([6.4, 0]); L = 3.0; e = c0 + d * L; an = np.radians(-19); cam = np.array([9.25, -.95]); foc = cam + 2.6 * np.array([np.cos(an), np.sin(an)]) + np.array([-np.sin(an), np.cos(an)]) * 2.6 * np.tan(a - an)
    for h in (-.7, .7): p0 = np.array([6.4 - .55 * h, h]); tt = ((cam - p0) @ np.array([np.cos(an), np.sin(an)])) / (d @ np.array([np.cos(an), np.sin(an)])); p1 = p0 + tt * d; ax.plot([p0[0], p1[0], foc[0]], [p0[1], p1[1], foc[1]], color=wave(l), lw=1)
lens(9.25, -.95, 1.6, -19); label(ax, 8.75, -2.85, "camera", ha="center"); u = np.array([np.sin(np.radians(19)), np.cos(np.radians(19))]); c = np.array([11.71, -1.8]); ax.plot(*np.stack([c - u * .95, c + u * .95]).T, color=INK, lw=3); label(ax, 12.05, -1.75, "detector", va="center"); save(f, "spectrograph")
# --- one spectrum at three resolutions
rng = np.random.default_rng(9); L = np.linspace(515, 520, 6000); ln = [(516.73, .85), (517.27, .93), (518.36, .95)] + [(rng.uniform(515, 520), d) for d in rng.uniform(.1, .7, 60)]; s = np.ones_like(L)
for i, (c, d) in enumerate(ln): s *= 1 - d * np.exp(-((L - c) / (.022 if i < 3 else .006))**2 / 2)
from scipy.ndimage import gaussian_filter1d; f = fig(6.5, 3.3)
for i, R in enumerate([500, 5000, 100000]): q = gaussian_filter1d(s, 517.5 / R / 2.355 / (L[1] - L[0]), mode="nearest"); ax = f.add_axes([.06, .72 - i * .295, .93, .23]); ax.plot(L, q, color=BLUE, lw=1.2); ax.set_ylim(0, 1.08); ax.set_xlim(515, 520); ax.set_yticks([0, 1]); ax.set_title(f"R = {R:,}", pad=2); ax.set_xticks(range(515, 521), [] if i < 2 else None); 
ax.set_xlabel("wavelength (nm): a made-up star near the green magnesium triplet"); save(f, "slit-p")
# --- echellogram
f = fig(6.5, 2.75); n = 520; E = np.zeros((300, n)); rng = np.random.default_rng(2); col = np.zeros((300, n, 3)); lines = np.sort(rng.uniform(390, 710, 900)); dep = rng.uniform(.1, .95, 900); K = 85 * 420.
for m in range(52, 90):
    lc = K / m; w = lc / m * 1.25; lam = lc + (np.arange(n) - n / 2) / n * w; b = np.sinc((lam - lc) / (lc / m) * .95)**2; t = np.ones(n)
    for l, d in zip(lines, dep):
        if lam[0] < l < lam[-1]: t *= 1 - d * np.exp(-((lam - l) / (lc / 45000))**2 / 2)
    y0 = 12 + (lc - 412) / 285 * 268; x = np.arange(n); yy = y0 + 5 * ((x - n / 2) / n * 2)**2; F = b * t; c = np.array(plt.matplotlib.colors.to_rgb(plt.get_cmap("rainbow")(np.clip((lc - 400) / 300, 0, 1))))
    for r in range(300): g = np.exp(-((r - yy) / 1.25)**2 / 2); col[r] += (g * F)[:, None] * c
ax = bare(f.add_axes([0, 0, .62, 1])); ax.imshow(np.clip(col * 1.15, 0, 1), aspect="auto"); ax = f.add_axes([.71, .17, .28, .74]); sb = np.linspace(-3.2, 3.2, 1200); N = 6
ax.plot(sb, (np.sin(N * np.pi * sb) / np.where(np.abs(np.sin(np.pi * sb)) < 1e-9, 1, np.sin(np.pi * sb)) / N)**2, color=BLUE, lw=1.4); ax.plot(sb, np.sinc(.45 * (sb - 2))**2, color=RED, lw=1.4); ax.set_ylim(0, 1.12); ax.set_xticks(range(-3, 4)); ax.set_xlabel("order m"); ax.set_title("Grating: sharp orders under a blaze"); save(f, "echelle")
# --- radial velocity
import radial_velocity as rv
rng = np.random.default_rng(5); t = np.sort(rng.uniform(0, 12.6, 40)); cts = 200**2; K = 55.9; tr = lambda t: K * np.sin(2 * np.pi * t / 4.23); v = np.array([rv.velocity(rng.poisson(rv.star(a) * cts) / cts, cts) for a in tr(t)]); f = fig(6.5, 2.5)
ax = f.add_axes([.07, .19, .4, .7]); m = slice(4960, 5110); vk = (rv.lnlam[m] - rv.lnlam[5035]) * rv.C / 1e3; ax.plot(vk, rv.star(0)[m], color=BLUE); ax.plot(vk, rv.star(3000.)[m], color=RED, lw=1.3); ax.set_title("A star's lines, and the same moved 3 km/s"); ax.set_xlabel("velocity scale (km/s)"); ax.set_ylim(0, 1.05); label(ax, vk[2], .08, "a hot Jupiter moves them 50 times\nless than this; an Earth, 30,000 times less", fontsize=8)
ax = f.add_axes([.57, .19, .42, .7]); T = np.linspace(0, 12.6, 400); ax.plot(T, tr(T), color=GRID, lw=3); ax.plot(t, v, "o", color=BLUE, ms=5, mec=PAPER, mew=1); ax.set_xlabel("nights"); ax.set_title("Measured velocity (m/s)"); save(f, "rv")
# --- hydrogen's rungs, and the lines they make
def rgb(l):
    """Rough screen colour of a wavelength in nm."""
    k = np.interp(l, [380, 440, 490, 510, 580, 645, 780], [0, 1, 2, 3, 4, 5, 6]); T = np.array([[.35, 0, .55], [0, .1, 1], [0, .95, 1], [0, 1, .1], [1, 1, 0], [1, 0, 0], [.55, 0, 0]]); return np.stack([np.interp(k, range(7), T[:, c]) for c in range(3)], -1)
f = fig(6.5, 3.0); ax = bare(f.add_axes([0, .02, .4, .9]), "Hydrogen: the energies its electron can have"); ax.set_xlim(0, 10); ax.set_ylim(-.9, 14.6)
rung = lambda n: 13.6 * (1 - 1 / n**2); up = {3: "#d8343a", 4: "#0a9080", 5: "#2563c9", 6: "#7a4fd0"}
for n in range(1, 7): ax.plot([2.6, 8], [rung(n)] * 2, color=INK, lw=1.6 if n < 4 else 1); n < 5 and label(ax, 8.2, rung(n), f"{rung(n):.1f} eV" if n > 1 else "0", va="center", fontsize=8); n < 4 and label(ax, 2.4, rung(n), f"rung {n}", va="center", ha="right", fontsize=8)
ax.plot([2.6, 8], [13.6] * 2, color=MUTE, lw=1, ls=(0, (3, 2))); label(ax, 8.2, 13.9, "13.6 eV: free", va="center", fontsize=8)
for i, (n, c) in enumerate(up.items()): arrow(ax, (3.4 + 1.2 * i, rung(2)), (3.4 + 1.2 * i, rung(n)), color=c, lw=1.6)
arrow(ax, (5.3, 0), (5.3, rung(2)), color=MUTE, lw=1.2); label(ax, 5.55, 5, "10.2 eV: only\nultraviolet can do it", va="center", fontsize=8, color=MUTE)
L = np.linspace(390, 700, 1400); HL = {656.3: 3, 486.1: 4, 434.0: 5, 410.2: 6}; prof = sum(np.exp(-((L - l) / 1.1)**2 / 2) for l in HL)
for i, (t, y) in enumerate([("Hot dense body: every colour", np.ones_like(L)), ("The same light after cooler hydrogen: dark lines", 1 - .95 * prof), ("The hydrogen alone, seen from the side: bright lines", prof)]):
    ax = bare(f.add_axes([.46, .685 - i * .285, .53, .17]), t); ax.imshow(np.clip(rgb(L) * y[:, None], 0, 1)[None], aspect="auto", extent=(390, 700, 0, 1), interpolation="bilinear")
for l in HL: label(ax, l, -.12, f"{l:.0f}", ha="center", va="top", fontsize=8)
label(ax, 700, -.12, "nm", ha="right", va="top", fontsize=8, color=MUTE); save(f, "ladder")
# --- a grating: extra path, and what many grooves do
f = fig(6.5, 2.9); ax = bare(f.add_axes([0, 0, .42, .93]), "Two grooves, close up"); ax.set_xlim(-2.6, 3.7); ax.set_ylim(-1.5, 4.6); ax.set_aspect("equal"); b = np.radians(30); o = np.array([np.sin(b), np.cos(b)])
for x in (-1.1, 1.1, 3.3): ax.add_patch(Rc((x - .2, -.35), .4, .35, color=INK, lw=0)); 
a0, a1 = np.array([-1.1, 0]), np.array([1.1, 0]); ax.plot([-2.45, 3.45], [-.35, -.35], color=INK, lw=1)
for q in (a0, a1): arrow(ax, q + [0, 4.1], q + [0, .06], color=MUTE, lw=1.2); arrow(ax, q, q + o * 3.6, color=BLUE, lw=1.5)
foot = a1 - 0 * o; e = a1 @ o - a0 @ o; c1 = a0 + o * e; ax.plot([a1[0], c1[0]], [a1[1], c1[1]], color=INK, lw=.9, ls=(0, (3, 2))); ax.plot([a0[0], c1[0]], [a0[1], c1[1]], color=RED, lw=3.4, zorder=6); label(ax, -1.35, 1.05, "extra\npath", color=RED, ha="right", va="center"); label(ax, -.93, 2.35, "β", va="center", fontsize=10)
ax.annotate("", (1.1, -.6), (-1.1, -.6), arrowprops=dict(arrowstyle="<->", color=INK, lw=.8, shrinkA=0, shrinkB=0)); label(ax, 0, -.72, "d", ha="center", va="top", fontsize=10)
B = np.linspace(14, 22, 2400); d = 1e6 / 600
for i, N in enumerate((2, 8, 80)):
    ax = f.add_axes([.49, .69 - i * .275, .5, .2])
    for l, c in ((500, BLUE), (520, TEAL)): u = np.pi * d * np.sin(np.radians(B)) / l; ax.plot(B, (np.sin(N * u) / np.sin(u) / N)**2, color=c, lw=1.5)
    ax.set_xlim(14, 22); ax.set_ylim(0, 1.08); ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_title(f"{N} grooves", pad=3); ax.set_xticks(range(14, 23, 2), [f"{k}°" for k in range(14, 23, 2)] if i == 2 else [])
    if i == 2: label(ax, 17.2, .8, "500 nm", ha="right", color=BLUE); label(ax, 18.45, .8, "520 nm", color=TEAL); ax.set_xlabel("angle β at which the light leaves")
save(f, "grooves")
# --- a line is a picture of the slit
f = fig(6.5, 2.0); lamp = [(-2.6, "#5a2ca0"), (-1.4, BLUE), (.4, TEAL), (.62, TEAL), (2.5, RED)]
for i, (t, w, h) in enumerate([("round hole", .5, .5), ("wide slit", .4, .8), ("narrow slit", .03, .8)]):
    ax = bare(f.add_axes([0, .66 - i * .31, .16, .28])); ax.set_xlim(-.92, .92); ax.set_ylim(-.5, .5); ax.add_patch(Rc((-.92, -.5), 1.84, 1, color=FILL)); shape = lambda x: plt.matplotlib.patches.Ellipse((x, 0), w, h) if i == 0 else Rc((x - w / 2, -h / 2), w, h); p = shape(0); p.set(fc=PAPER, ec=INK, lw=.9); ax.add_patch(p); ax.set_aspect("equal")
    label(f.add_axes([.17, .66 - i * .31, .15, .28], frameon=False, xticks=[], yticks=[]), 0, .5, t, va="center")
    ax = bare(f.add_axes([.34, .66 - i * .31, .65, .28])); ax.set_xlim(-3.75, 3.75); ax.set_ylim(-.5, .5); ax.set_aspect("equal"); ax.add_patch(Rc((-3.75, -.5), 7.5, 1, color=FILL))
    for x, c in lamp: p = shape(x); p.set(fc=c, lw=0, alpha=.7); ax.add_patch(p)
save(f, "slitlines")
# --- crests from a source at rest and from one that moves
f = fig(6.5, 2.2)
for i, (v, t) in enumerate([(0, "At rest"), (.3, "Moving to the right at 0.3 of the speed of light")]):
    ax = bare(f.add_axes([i * .5, 0, .49, .9]), t); ax.set_xlim(-7.4, 7.4); ax.set_ylim(-3.1, 3.1); ax.set_aspect("equal"); th = np.linspace(0, 2 * np.pi, 300)
    for k in range(0, 7): r = k + .6; x0 = -v * r + 1.0 * bool(v); ax.plot(x0 + r * np.cos(th), r * np.sin(th), color=INK if not v else MUTE, lw=.8, zorder=1); 
    if v:
        for k in range(0, 7): r = k + .6; x0 = 1 - v * r; m = np.radians(np.linspace(-14, 14, 40)); ax.plot(x0 + r * np.cos(m), r * np.sin(m), color=BLUE, lw=2.2); ax.plot(x0 - r * np.cos(m), r * np.sin(m), color=RED, lw=2.2)
        arrow(ax, (1, 0), (2.3, 0), color=INK, lw=1.4)
    ax.plot([1.0 * bool(v)], [0], "o", color=GOLD, ms=6, mec=INK, mew=.6, zorder=5)
save(f, "crests")
# --- one line, moved a little
f = fig(6.5, 2.4); w0, dp = 2.6, .5; prof = lambda x: 1 - dp * np.exp(-(x / w0)**2 / 2); px = np.arange(-9, 10); x = np.linspace(-9.5, 9.5, 600); ax = f.add_axes([.07, .2, .4, .7])
ax.plot(x, prof(x), color=BLUE); ax.plot(x, prof(x - 1), color=RED, lw=1.3); ax.set_ylim(.4, 1.04); ax.set_xlabel("pixel (1 pixel = 1 km/s)"); ax.set_title("One line, and the same moved by 1 km/s"); ax.annotate("darker", (3.1, .8), (5.1, .62), color=INK, fontsize=8.5, arrowprops=dict(arrowstyle="-|>", color=MUTE, lw=.8)); ax.annotate("brighter", (-2.1, .7), (-8.6, .55), color=INK, fontsize=8.5, arrowprops=dict(arrowstyle="-|>", color=MUTE, lw=.8))
ax = f.add_axes([.57, .2, .42, .7]); ch = 40000 * (prof(px - .001) - prof(px)); ax.bar(px, ch, width=.8, color=[RED if c < 0 else BLUE for c in ch], lw=0); ax.axhline(0, color=MUTE, lw=.7); ax.set_xlabel("pixel"); ax.set_title("Change for only 1 m/s (electrons)"); ax.set_ylim(-5.6, 5.6); label(ax, 9.4, 4.2, "photon noise of each\npixel: 140 to 200", ha="right", va="center", fontsize=8); save(f, "nudge")
# --- folding the measurements
f = fig(6.5, 2.2)
rng = np.random.default_rng(12); t = np.sort(np.arange(60)[rng.random(60) < .55] + .3 * rng.random(60)[: 1]); t = t + .3 * rng.random(len(t)); y = 12 * np.sin(2 * np.pi * t / 15.3 + 1) + rng.normal(0, 3, len(t))
for i, (p, tt) in enumerate([(None, "As measured"), (11.0, "Folded at 11.0 days"), (15.3, "Folded at 15.3 days")]):
    ax = f.add_axes([.05 + i * .335, .2, .275, .68]); ax.errorbar(t if p is None else t % p, y, 3, fmt="o", color=BLUE, ms=3.6, lw=.8, mec=PAPER, mew=.5); ax.set_ylim(-22, 22); ax.set_title(tt); ax.set_xlabel("nights" if p is None else "nights since the wave began"); ax.set_yticks([-20, 0, 20])
save(f, "wobble-p")
