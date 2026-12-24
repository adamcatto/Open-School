from _c import *
import clean as cl
from scipy.special import j0, j1
# --- two telescopes and fringes
f = fig(6.5, 2.9); ax = bare(f.add_axes([0, 0, .47, 1])); ax.set_xlim(-2.4, 2.4); ax.set_ylim(-1.15, 3.1); ax.set_aspect("equal"); th = np.radians(28); u = np.array([np.sin(th), np.cos(th)])
for x in (-1.4, 1.4): t = np.linspace(-.42, .42, 30); R = lambda a, b: (x + a * np.cos(th) + b * np.sin(th), -a * np.sin(th) + b * np.cos(th)); ax.plot(*R(t, .8 * t**2), color=INK, lw=2.6); ax.plot([x, x], [-.04, -.45], color=INK, lw=1.4); a0 = np.array([x, 0]) + u * (1.3 if x > 0 else 3.0); arrow(ax, a0, np.array([x, 0]) + u * .12, color=RED, lw=1.3)
p = np.array([-1.4, 0]) + u * 2.8 * np.sin(th); ax.plot([1.4, p[0]], [0, p[1]], color=BLUE, lw=1.2, ls=(0, (5, 3))); ax.plot([-1.4, p[0]], [0, p[1]], color=GOLD, lw=4, alpha=.55, zorder=0); label(ax, -1.25, .85, "extra path\nB sin θ", ha="right"); arrow(ax, (-1.4, -.62), (1.4, -.62), arrowstyle="<|-|>"); label(ax, 0, -.68, "baseline B", ha="center", va="top"); label(ax, .35, .95, "wave crest", rotation=-28, color=MUTE, fontsize=8)
ax.plot([-1.4, 0, 1.4], [-.45, -.45, -.45], alpha=0)
ax = f.add_axes([.56, .2, .42, .62]); x = np.linspace(-30, 30, 900); s = np.cos(2 * np.pi * x / (.06 / 1e3 / cl.AS)); ax.plot(x, s, color=INK, lw=1.2); ax.fill_between(x, 0, s, where=s > 0, color=BLUE, alpha=.45, lw=0); ax.fill_between(x, 0, s, where=s < 0, color=RED, alpha=.45, lw=0); ax.set_ylim(-1.25, 1.75); ax.set_yticks([-1, 0, 1]); ax.set_xlabel("position of the star, in arcseconds"); ax.set_title("Average product of the two signals")
arrow(ax, (0, 1.2), (.06 / 1e3 / cl.AS, 1.2), arrowstyle="<|-|>"); label(ax, 6.2, 1.28, "λ/B = 12.4″", ha="center", va="bottom")
save(f, "fringes")
# --- multiply and average
f = fig(6.5, 2.7); t = np.linspace(0, 3, 400)
for i, (ttl, d) in enumerate([("In step", 0), ("A quarter wave late", .25), ("Half a wave late", .5)]):
    a, b = np.cos(2 * np.pi * t), np.cos(2 * np.pi * (t - d)); ax = bare(f.add_axes([.03 + i * .33, .52, .29, .36]), ttl); ax.plot(t, a, color=BLUE); ax.plot(t, b, color=TEAL, lw=3.6 if i == 0 else 1.8, alpha=.5 if i == 0 else 1, zorder=1); ax.axhline(0, color=GRID, lw=1, zorder=0); ax.set_ylim(-1.15, 1.15)
    ax = bare(f.add_axes([.03 + i * .33, .13, .29, .34])); q = a * b; ax.plot(t, q, color=INK, lw=1.2); ax.fill_between(t, 0, q, color=GOLD, alpha=.4, lw=0); ax.axhline(0, color=GRID, lw=1, zorder=0); ax.axhline(q[:-1].mean(), color=RED, lw=1.8, ls=(0, (5, 2))); ax.set_ylim(-1.15, 1.15); f.text(.175 + i * .33, .04, "average " + ["+½", "0", "−½"][i], ha="center", color=RED, fontsize=9, fontweight="bold")
save(f, "product")
# --- one pair over a source: stripes over a disc
f = fig(6.5, 3.0); disc = lambda q: 2 * j1(np.pi * q) / (np.pi * q); m = np.linspace(-1, 1, 260); X, Y = np.meshgrid(m, m)
from matplotlib.colors import to_rgb
def stripes(q, shape):
    c = np.cos(2 * np.pi * q * X)[..., None]; w = (.13 + .72 * shape)[..., None] * np.abs(c); col = np.where(c > 0, np.array(to_rgb(BLUE)), np.array(to_rgb(RED))); return np.clip(w * col + (1 - w), 0, 1)
for i, q in enumerate([.3, .7, 1.22]):
    ax = bare(f.add_axes([.01 + i * .335, .34, .31, .56]), ["Close together", "Further apart", "Far enough"][i]); ax.imshow(stripes(q, (np.hypot(X, Y) < .5) * 1.), extent=[-1, 1, -1, 1], interpolation="bilinear"); ax.set_aspect("equal")
    f.text(.165 + i * .335, .235, f"B = {q:g} λ/size", ha="center", fontsize=9); ax = bare(f.add_axes([.065 + i * .335, .1, .2, .07])); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.add_patch(plt.Rectangle((0, 0), 1, 1, color=FILL)); ax.add_patch(plt.Rectangle((0, 0), abs(disc(q)), 1, color=BLUE)); f.text(.165 + i * .335, .02, f"fringe strength {abs(disc(q)):.2f}", ha="center", fontsize=9)
save(f, "pair-p")
# --- visibility signatures
f = fig(6.5, 2.35); q = np.linspace(0, 3, 400)
for i, (t, V, d) in enumerate([("Uniform disc", lambda q: np.abs(2 * j1(np.pi * q + 1e-9) / (np.pi * q + 1e-9)), 0), ("Two equal stars", lambda q: np.abs(np.cos(np.pi * q)), 1), ("Thin ring", lambda q: np.abs(j0(np.pi * q)), 2), ("Soft blob", lambda q: np.exp(-(np.pi * q)**2 / 4 / np.log(2)), 3)]):
    ax = f.add_axes([.04 + i * .245, .2, .215, .38]); ax.plot(q, V(q), color=BLUE); ax.set_ylim(0, 1.05); ax.set_xlim(0, 3); ax.set_yticks([0, 1]); ax.set_xticks(range(4)); m = np.linspace(-1.3, 1.3, 90); X, Y = np.meshgrid(m, m); r = np.hypot(X, Y); I = [r < .5, (np.hypot(X - .5, Y) < .09) | (np.hypot(X + .5, Y) < .09), abs(r - .5) < .06, np.exp(-r**2 * 4 * np.log(2))][d]; ax = bare(f.add_axes([.04 + i * .245, .64, .215, .28]), t); ax.imshow(I * 1., cmap=plate)
f.text(.5, .03, "baseline × source size / λ", ha="center", fontsize=9, color=INK); save(f, "signatures")
# --- from one pair to a picture
f = fig(6.5, 4.5); B = lambda P: np.array([P[j] - P[i] for i in range(len(P)) for j in range(i + 1, len(P))]); Yv = cl.vla(1 / 21e3)[:, :2]; g = np.linspace(-6, 6, 220); GX, GY = np.meshgrid(g, g)
for i, (ttl, P) in enumerate([("2 telescopes", np.array([[-.5, -.2], [.5, .2]])), ("3 telescopes", np.array([[-.55, -.4], [.6, -.25], [-.05, .7]])), ("6 telescopes", np.array([[-.55, -.4], [.6, -.25], [-.05, .7], [.1, -.75], [-.75, .35], [.35, .2]])), ("27, as in the VLA", Yv)]):
    b = B(P); x0 = .06 + i * .237; n = len(b); ax = bare(f.add_axes([x0, .68, .215, .27]), ttl); ax.set_aspect("equal"); ax.set_xlim(-1.1, 1.1); ax.set_ylim(-1.1, 1.1); [ax.plot(*zip(P[p], P[q]), color=GRID, lw=.9, zorder=0) for p in range(len(P)) for q in range(p) if len(P) < 7]; ax.plot(*P.T, "o", color=INK, ms=5 if len(P) < 7 else 2.6)
    ax = bare(f.add_axes([x0, .365, .215, .27])); ax.set_aspect("equal"); ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.axhline(0, color=GRID, lw=.7, zorder=0); ax.axvline(0, color=GRID, lw=.7, zorder=0); ax.plot(*np.r_[b, -b].T, "o", color=BLUE, ms=3.6 if n < 20 else 1.1)
    I = sum(np.cos(2 * np.pi * (p[0] * GX + p[1] * GY) * .45) for p in b) / n; ax = bare(f.add_axes([x0, .05, .215, .27])); ax.imshow(I, cmap=plate, vmin=-.15, vmax=1); ax.text(.5, -.03, f"{n} ripple{'s' * (n > 1)}", transform=ax.transAxes, ha="center", va="top", fontsize=8.5, color=INK)
for y, t in [(.815, "telescopes"), (.5, "map of ripples"), (.185, "their sum")]: f.text(.03, y, t, rotation=90, ha="center", va="center", fontsize=9, fontweight="bold")
save(f, "buildup")
# --- the Earth turns a baseline
f = fig(6.5, 2.7); H = np.radians(np.linspace(-90, 90, 200)); Hd = np.radians([-60, -30, 0, 30, 60])
for i, d in enumerate([90, 45, 10]):
    s = np.sin(np.radians(d)); ax = bare(f.add_axes([.02 + i * .33, .03, .31, .8]), ["Source over the pole", "Halfway to the equator", "Near the equator"][i]); ax.set_aspect("equal"); ax.set_xlim(-1.25, 1.25); ax.set_ylim(-1.25, 1.25); ax.axhline(0, color=GRID, lw=.7, zorder=0); ax.axvline(0, color=GRID, lw=.7, zorder=0)
    ax.plot(np.cos(H), s * np.sin(H), color=BLUE, lw=2); ax.plot(-np.cos(H), -s * np.sin(H), color=BLUE, lw=1.4, alpha=.4)
    for h, nm in zip(Hd, ["−4 h", "−2 h", "0 h", "+2 h", "+4 h"]):
        x, y = np.cos(h), s * np.sin(h); ax.plot([0, x], [0, y], color=GOLD, lw=1, zorder=1); ax.plot(x, y, "o", color=INK, ms=4.5)
        if i < 2: label(ax, x * 1.04 + .05, y * 1.12, nm, va="center", fontsize=7.5)
save(f, "turning")
# --- CLEAN by hand
f = fig(6.5, 2.35); d0 = np.zeros(14); sky1 = {4: 10, 9: 4}
for p, a in sky1.items(): d0[p] += a; d0[p - 3] += a / 2; d0[p + 3] += a / 2
r = d0.copy()
for i, ttl in enumerate(["Dirty image", "After the peak at 4", "After the peak at 9"]):
    if i: p = [4, 9][i - 1]; a = r[p]; r[p] -= a; r[p - 3] -= a / 2; r[p + 3] -= a / 2
    ax = f.add_axes([.055 + i * .33, .2, .275, .62]); ax.bar(range(1, 14), r[1:], color=BLUE, width=.7); ax.set_ylim(0, 11.5); ax.set_yticks([0, 5, 10]); ax.set_xticks([1, 4, 6, 7, 9, 12]); ax.set_title(ttl)
    [label(ax, x, r[x] + .25, f"{r[x]:g}", ha="center", va="bottom") for x in range(1, 14) if r[x] > 0]
    if i: [ax.plot([x, x], [0, sky1[x]], "-o", color=RED, lw=1.6, ms=5, markevery=[1]) for x in [4, 9][:i]]
f.text(.5, .02, "position on the sky", ha="center", fontsize=9); save(f, "cleanhand")
# --- uv coverage, beam, dirty, clean
n, cell, lam = 256, .3 * cl.AS, .06; rng = np.random.default_rng(0); sky = cl.make_sky(n, rng); f = fig(6.5, 3.55); from scipy.ndimage import gaussian_filter
for r, (nm, h) in enumerate([("One moment", [0.]), ("Eight hours", np.linspace(-4, 4, 97))]):
    u, v = cl.tracks(cl.vla(1.), 45., h, lam); Sg = cl.grid_uv(u, v, n, cell); d, b = cl.observe(sky, Sg, .02, rng); mod, res = cl.clean(d, b, niter=3000); fin = gaussian_filter(mod, 1.1) * 2 * np.pi * 1.21 + res
    P = [("uv samples", None), ("beam", b), ("dirty image", d), ("after CLEAN", fin)]
    for i, (t, q) in enumerate(P):
        ax = bare(f.add_axes([.03 + i * .245, .5 - r * .5, .235, .43]), t if r == 0 else None)
        if i == 0: ax.plot(np.r_[u, -u] / 1e3, np.r_[v, -v] / 1e3, ".", color=BLUE, ms=1.6 if r == 0 else .5, rasterized=True); ax.set_aspect("equal"); ax.set_xlim(-620, 620); ax.set_ylim(-620, 620); label(ax, -.06, .5, nm, rotation=90, va="center", ha="right", transform=ax.transAxes, fontweight="bold")
        elif i == 1: ax.imshow(b, cmap=plate, vmin=-.02, vmax=.3)
        else: ax.imshow(np.arcsinh(np.clip(q, -.05, None) * 60), cmap=plate, vmin=-.6, vmax=4.)
save(f, "array-p")
# --- what an array without short baselines misses
rng = np.random.default_rng(2); n = 256; yy, xx = np.mgrid[:n, :n] - n // 2; wide = .02 * np.exp(-(xx**2 + yy**2) / 2 / 34**2); pts = np.zeros((n, n))
for x, y, a in [(-30, 22, 1.), (25, -12, .8), (8, 48, .6)]: pts += a * np.exp(-((xx - x)**2 + (yy - y)**2) / 2 / 1.5**2)
sky = wide + pts; rr = np.hypot(np.fft.fftfreq(n)[:, None], np.fft.fftfreq(n)[None]) * n; F = np.fft.fft2(sky); f = fig(6.5, 2.75)
for i, (ttl, keep) in enumerate([("The sky", rr > -1), ("Long baselines only", (rr > 7) & (rr < 60)), ("Short ones added", rr < 60)]):
    q = np.fft.ifft2(F * keep * np.exp(-(rr / 45)**2 * (i > 0))).real; ax = bare(f.add_axes([.01 + i * .333, .02, .315, .84]), ttl); ax.imshow(q, cmap=plate, vmin=0, vmax=.032)
save(f, "missing")
# --- closure
f = fig(6.5, 2.2); ax = bare(f.add_axes([0, 0, .42, 1])); ax.set_xlim(-2.5, 2.5); ax.set_ylim(-1.5, 2.1); P = np.array([[-1.4, -.6], [1.4, -.6], [0, 1.4]])
for i in range(3): a, b = P[i], P[(i + 1) % 3]; ax.plot(*zip(a, b), color=BLUE, lw=1.6); m = (a + b) / 2; label(ax, *(m * [2.0, 1.75] + ([0, 0] if i == 0 else [0, .1])), ["φ₁₂ + e₁ − e₂", "φ₂₃ + e₂ − e₃", "φ₃₁ + e₃ − e₁"][i], ha="center", va="center", fontsize=8)
for i, p in enumerate(P): ax.plot(*p, "o", color=INK, ms=17); ax.text(*p, i + 1, color=PAPER, ha="center", va="center", fontweight="bold")
rng = np.random.default_rng(4); t = np.arange(60); ph = np.array([.5, -.9, 1.1]); er = np.cumsum(rng.normal(0, .55, (3, 60)), 1)
for j, (ttl, Y, k) in enumerate([("Phase on each baseline: scrambled by the air", [ph[i] + er[i] - er[(i+1)%3] for i in range(3)], 1), ("Their sum: steady", [sum(ph[i] + er[i] - er[(i+1)%3] for i in range(3)) + rng.normal(0, .12, 60)], 0)]):
    ax = f.add_axes([.5, .57 - j * .5, .48, .32]); [ax.plot(t, (y + np.pi) % (2 * np.pi) - np.pi, "o", ms=2.6, color=c) for y, c in zip(Y, C if k else [INK])]; ax.set_ylim(-3.4, 3.4); ax.set_yticks([-np.pi, 0, np.pi], ["−180°", "0", "180°"]); ax.set_xticks([]); ax.set_title(ttl)
save(f, "closure")
