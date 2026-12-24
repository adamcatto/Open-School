from _c import *
from psf import grid, psf
from turbulence import screen
# --- seeing: aperture vs r0
f = fig(6.5, 4.0); rng = np.random.default_rng(11); n, pad = 256, 4; x, y = grid(n, pad); A = (np.hypot(x, y) <= 1) * 1.; r0 = .1
for i, D in enumerate([.1, .5, 2., 8.]):
    dx = D * pad / n; sc = lambda: screen(512, dx, r0, rng)[:n, :n]; ph = sc(); q = np.where(A > 0, ph - ph[A > 0].mean(), np.nan); L = 4 * max(1, D / .5)**.6
    ax = bare(f.add_axes([i * .252, .69, .244, .26]), f"D = {D*100:.0f} cm" if D < 1 else f"D = {D:.0f} m"); ax.imshow(crop(q, 34), cmap=diverge, vmin=-3 * np.nanstd(q), vmax=3 * np.nanstd(q))
    lamD = 500e-9 / D * 206265; half = 1.6; N = int(half / (lamD / pad)) if D < 1 else 0
    if D >= 2: nn, pp = (512, 2) if D < 4 else (1024, 2); X, Y = grid(nn, pp); AA = (np.hypot(X, Y) <= 1) * 1.; dd = D * pp / nn; gen = lambda: psf(AA * np.exp(1j * screen(2 * nn, max(dd, 16 / nn / 2) if 0 else dd, r0, rng)[:nn, :nn])); px = lamD / pp
    else: gen = lambda: psf(A * np.exp(1j * sc())); px = lamD / pad
    fr = [gen() for _ in range(60 if D < 8 else 14)]; h = max(2, int(half / px)); h = min(h, fr[0].shape[0] // 2 - 1)
    for j, P in enumerate([fr[0], np.mean(fr, 0)]): ax = bare(f.add_axes([i * .252, .345 - j * .345, .244, .32])); ax.imshow(crop(P, h)**.7, cmap=plate, extent=[-h * px, h * px] * 2, interpolation="bicubic" if D < 1 else "nearest"); ax.set_xlim(-half, half); ax.set_ylim(-half, half); ax.add_patch(plt.Rectangle((-half, -half), 2*half, 2*half, fill=False, ec=GRID))
    if i == 0:
        for j, t in enumerate(["instant", "long exposure"]): ax = f.axes[1 + j]; label(ax, -1.5, 1.25, t, va="center")
save(f, "seeing-p")
# --- resolution vs diameter
f = fig(6.5, 2.6); ax = f.add_axes([.09, .18, .5, .72]); D = np.logspace(-1.7, 1.7, 200); d = lambda l: .98 * l / D * 206265
for l, r, c, t in ((5e-7, .15, BLUE, "0.5 µm"), (2.2e-6, .15 * 4.4**1.2, RED, "2.2 µm")):
    ax.loglog(D, np.hypot(d(l), .98 * l / r * 206265), color=c); ax.loglog(D, d(l), color=c, lw=1.2, ls=(0, (5, 3)))
label(ax, 4, .8, "0.5 µm", va="bottom", color=BLUE); label(ax, 4, .43, "2.2 µm", va="top", color=RED); label(ax, .025, .012, "dashed: no air", color=MUTE)
ax.set_xlabel("telescope diameter (m)"); ax.set_title("Image width (arcsec)"); ax.set_yticks([.01, .1, 1, 10], ["0.01", "0.1", "1", "10"]); ax.set_xticks([.1, 1, 10], ["0.1", "1", "10"]); ax.set_ylim(.004, 8); ax.set_xlim(.02, 45); ax.grid()
ax = f.add_axes([.68, .18, .31, .72]); z = np.linspace(0, 20, 300); cn = 5.94e-53 * (21/27)**2 * (z*1e3)**10 * np.exp(-z) + 2.7e-16 * np.exp(-z/1.5) + 1.7e-14 * np.exp(-z/.1); ax.semilogx(cn, z, color=BLUE); ax.set_title("Turbulence with height (km)"); ax.set_xlabel("strength $C_n^2$ (m$^{-2/3}$)"); ax.set_ylim(0, 20); ax.set_xlim(1e-19, 3e-14)
label(ax, 3.5e-16, 1., "ground layer", va="bottom"); label(ax, 4e-17, 12.5, "jet stream"); save(f, "limits6")
# --- lucky imaging
rng = np.random.default_rng(5); n, pad, D, r0 = 128, 4, 1.2, .2; x, y = grid(n, pad); A = (np.hypot(x, y) <= 1) * 1.; fr = []
for _ in range(1500): ph = screen(256, D * pad / n, r0, rng)[:n, :n]; fr.append(psf(A * np.exp(1j * ph))[20:108, 20:108])
pk = np.array([q.max() for q in fr]); o = np.argsort(-pk); rec = lambda q: np.roll(q, (44 - np.array(np.unravel_index(q.argmax(), q.shape))), (0, 1)); f = fig(6.5, 2.35); ax = f.add_axes([.03, .2, .36, .68]); ax.hist(pk, 40, color=BLUE, rwidth=.85); ax.axvline(pk[o[15]], color=MUTE, lw=1.4, ls=(0, (5, 3))); label(ax, pk[o[15]] + .01, ax.get_ylim()[1] * .8, "best 1%"); ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_xlabel("sharpness (Strehl ratio) of each frame"); ax.set_xlim(0, pk.max() * 1.25)
for i, (t, q) in enumerate([("average of all", np.mean(fr, 0)), ("all, recentred", np.mean([rec(q) for q in fr], 0)), ("best 1%, recentred", np.mean([rec(fr[k]) for k in o[:15]], 0))]): ax = bare(f.add_axes([.42 + i * .196, .1, .188, .78]), t); ax.imshow(q[16:72, 16:72]**.7, cmap=plate)
save(f, "lucky")
# --- atmospheric windows with telescopes (schematic)
f = fig(6.5, 3.1); ax = f.add_axes([.02, .16, .96, .5]); L = np.logspace(-13, 2.3, 3000); lg = np.log10(L); sm = lambda a, b, w: 1 / (1 + np.exp(-(lg - a) / w)) * 1 / (1 + np.exp((lg - b) / w)); T = .95 * sm(np.log10(3.05e-7), np.log10(1.05e-6), .012) + 1.0 * sm(np.log10(1.2e-2), np.log10(14), .1)
for c, w, h in [(1.24e-6, .06e-6, .9), (1.65e-6, .15e-6, .95), (2.2e-6, .18e-6, .9), (3.8e-6, .35e-6, .85), (4.75e-6, .12e-6, .5), (10.5e-6, 1.9e-6, .8), (19e-6, 2e-6, .35), (3.5e-4, 2.2e-5, .45), (4.5e-4, 3e-5, .45), (8.6e-4, 5e-5, .75), (1.3e-3, 2e-4, .9), (3.2e-3, 5e-4, .95), (8e-3, 1.8e-3, .95)]: T = np.maximum(T, h * np.exp(-((L - c) / w)**4))
ax.fill_between(L, T, color=BLUE, alpha=.85, lw=0); ax.set_xscale("log"); ax.set_xlim(1e-13, 2e2); ax.set_ylim(0, 1.02); ax.spines["left"].set_visible(False); ax.set_yticks([]); ax.set_xticks([1e-12, 1e-9, 1e-6, 1e-3, 1, 100], ["1 pm", "1 nm", "1 µm", "1 mm", "1 m", "100 m"]); ax.set_xlabel("wavelength"); label(ax, 1.5e-13, .08, "sky opaque to the ground", color=MUTE); label(ax, 2.7e-7, .5, "visible", color=INK, rotation=90, ha="right", va="center"); label(ax, .4, .5, "radio window", ha="center", color="#ffffff", fontweight="bold")
for a, b, t, y, c in [(2e-13, 1.2e-11, "Fermi", 1.13, RED), (1.2e-10, 6e-9, "Chandra", 1.13, RED), (1e-7, 1.7e-6, "Hubble", 1.13, RED), (6e-7, 2.8e-5, "JWST", 1.33, RED), (3.2e-7, 1.05e-6, "Rubin", 1.53, TEAL), (1e-12, 1e-12 * 1.0001, "", 1.5, RED), (3e-4, 9e-3, "ALMA", 1.13, TEAL), (7e-3, 4.3, "VLA", 1.33, TEAL), (.6, 6, "SKA-Low", 1.13, TEAL)]:
    if t: ax.plot([a, b], [y, y], color=c, lw=4, clip_on=False, solid_capstyle="round"); label(ax, np.sqrt(a * b), y + .045, t, ha="center", va="bottom")
label(ax, 2e-13, 1.72, "in space", va="center"); label(ax, 2e-11, 1.72, "on the ground", va="center"); ax.plot(1.3e-13, 1.72, "o", color=RED, clip_on=False); ax.plot(1.25e-11, 1.72, "o", color=TEAL, clip_on=False); save(f, "windows")
# --- airmass, extinction, dispersion
f = fig(6.5, 2.4); al = np.linspace(8, 90, 200); X = 1 / np.sin(np.radians(al + 244 / (165 + 47 * al**1.1)))
ax = f.add_axes([.06, .19, .4, .7]); 
for k, c, t in ((.45, VIOLET, "U"), (.12, TEAL, "V"), (.05, RED, "I")): ax.plot(al, 100 * 10**(-.4 * k * X), color=c, label=f"{t} band")
ax.legend(loc="lower right"); ax.set_xlabel("altitude (degrees)"); ax.set_title("Starlight that gets through (%)"); ax.set_ylim(0, 100); ax.set_xlim(8, 90); ax.set_xticks([10, 30, 50, 70, 90])
nr = lambda l: (64.328 + 29498.1 / (146 - l**-2) + 255.4 / (41 - l**-2)) * 1e-6 * .75; ax = f.add_axes([.56, .19, .42, .7]); L = np.linspace(.35, 1., 100)
for a, c in ((70, BLUE), (45, TEAL), (30, RED)): y = 206265 * (nr(L) - nr(.55)) / np.tan(np.radians(a)); ax.plot(L * 1000, y, color=c, label=f"altitude {a}°")
ax.legend(loc="upper right"); ax.set_xlabel("wavelength (nm)"); ax.set_title("Shift relative to green light (arcsec)"); ax.set_xlim(350, 1000); save(f, "airmass")
# --- crests that cross pockets of warm and cool air (a drawing, delays computed from the pockets)
f = fig(6.5, 3.); ax = bare(f.add_axes([0, 0, 1, 1])); rng = np.random.default_rng(8); xs, ys = np.linspace(0, 10, 700), np.linspace(0, 4.6, 330); X, Y = np.meshgrid(xs, ys); T = np.zeros_like(X)
for x0, y0, w, a in zip(rng.uniform(0, 10, 34), rng.uniform(1.75, 3.35, 34), rng.uniform(.28, .75, 34), rng.choice([-1, 1], 34)): T += a * np.exp(-((X - x0)**2 / w**2 + (Y - y0)**2 / (.55 * w)**2))
ax.imshow(np.ma.masked_inside(T, -.12, .12), extent=[0, 10, 0, 4.6], cmap=diverge, vmin=-2.2, vmax=2.2, alpha=.75, aspect="auto", interpolation="bilinear")
lag = np.cumsum(T[::-1], 0)[::-1] * (ys[1] - ys[0])                         # warm air (positive) puts a crest ahead, so lower down
for y0 in np.arange(.85, 4.6, .4): i = np.argmin(abs(ys - y0)); line(ax, xs, y0 - .17 * lag[i], INK, 1.2)
ax.plot([3.3, 6.7], [.17, .17], color=BLUE, lw=5, solid_capstyle="round"); ax.set_xlim(0, 10); ax.set_ylim(0, 4.6); box = dict(fc=PAPER, ec="none", pad=1.5)
label(ax, .1, 4.25, "flat crests from a star", bbox=box, va="center"); label(ax, .1, 2.65, "pockets of warm (red)\nand cool (blue) air", bbox=box, va="center"); label(ax, .1, .17, "crumpled crests", bbox=box, va="center"); label(ax, 6.9, .17, "telescope", bbox=box, va="center"); arrow(ax, (9.8, 4.4), (9.8, 3.6), color=INK, lw=1.4); save(f, "pockets")
# --- one cut through one wavefront, at three scales
s = screen(2048, .008, .1, np.random.default_rng(21)); cut = s[700] / 2 / np.pi; f = fig(6.5, 2.2); at = 1130
for i, (w, t) in enumerate([(8, "8 m of the wavefront"), (1, "1 m of it"), (.1, "10 cm of it")]):
    m = int(w / .008 / 2); q = cut[at - m:at + m + 1]; q = q - q.mean(); u = np.arange(-m, m + 1) * .008; ax = f.add_axes([.07 + i * .33, .2, .255, .67]); line(ax, u * (100 if i == 2 else 1), q, BLUE, 1.5); ax.set_ylim(-10, 10); ax.set_title(t); ax.set_xlabel("cm" if i == 2 else "m"); ax.axhline(0, color=GRID, lw=.8, zorder=0)
    print(t, "largest minus smallest (waves)", round(np.ptp(q), 2))
    ax.set_xticks([(-4, -2, 0, 2, 4), (-.5, 0, .5), (-5, 0, 5)][i])
    if i == 0: ax.set_ylabel("ahead or behind (waves)", fontsize=8.5)
    if i < 2: h = (.5, .05)[i]; c = 0 - cut[at - m:at + m + 1].mean() + cut[at]; ax.axvspan(-h, h, color=GOLD, alpha=.3 if i == 0 else .5, lw=0)
save(f, "zoom")
# --- speckles add up to a smooth blur
rng = np.random.default_rng(31); n, pad, D = 256, 4, 1.; x, y = grid(n, pad); A = (np.hypot(x, y) <= 1) * 1.; f = fig(6.5, 1.95); acc = 0; k = 0; half = 1.6; px = 500e-9 / D * 206265 / pad; h = int(half / px) + 1
for i, stop in enumerate((1, 10, 100, 1000)):
    while k < stop: acc = acc + psf(A * np.exp(1j * screen(512, D * pad / n, .1, rng)[:n, :n])); k += 1
    ax = bare(f.add_axes([i * .252, 0, .244, .86]), "1 instant" if stop == 1 else f"{stop:,} added up"); ax.imshow(crop(acc, h)**.7, cmap=plate, extent=[-h * px, h * px] * 2); ax.set_xlim(-half, half); ax.set_ylim(-half, half); ax.add_patch(plt.Rectangle((-half, -half), 2 * half, 2 * half, fill=False, ec=GRID))
    if i == 0: ax.plot([-1.4, -.4], [-1.35, -1.35], color=INK, lw=1.6); label(ax, -.9, -1.27, "1″", ha="center", va="bottom")
save(f, "addup")
# --- air built from ripples, coarse ones first
n, L = 1024, 16.; s = screen(n, L / n, .1, np.random.default_rng(12)); F = np.fft.fft2(s); q = np.fft.fftfreq(n, L / n); K = np.hypot(*np.meshgrid(q, q)); f = fig(6.5, 1.95); m = 256
for i, (c, t) in enumerate([(4, "longer than 4 m"), (1, "longer than 1 m"), (.25, "longer than 25 cm"), (0, "all")]):
    p = np.fft.ifft2(F * (K <= (1 / c if c else 1e9))).real[300:300 + m, 420:420 + m]; ax = bare(f.add_axes([i * .252, 0, .244, .86]), t); v = 2.2 * s[300:300 + m, 420:420 + m].std(); ax.imshow(p - p.mean(), cmap=diverge, vmin=-v, vmax=v)
    if i == 0: ax.plot([14, 78], [18, 18], color=INK, lw=1.6); label(ax, 46, 24, "1 m", ha="center", va="bottom")
save(f, "airripples")
# --- one shift, two numbers: time and angle
f = fig(6.5, 2.7); s = screen(1024, .002, .1, np.random.default_rng(4))[500, 200:560]; u = np.arange(360) * .2; s = (s - np.polyval(np.polyfit(u, s, 1), u)) / 2 / np.pi
ax = bare(f.add_axes([0, .02, .47, .86]), "Time: the wind moves the pattern"); line(ax, u[16:], s[16:], BLUE, 2); line(ax, u[16:], s[:-16], RED, 2); lo, hi = s.min(), s.max(); r = hi - lo; ax.set_xlim(3, 72); ax.set_ylim(lo - .75 * r, hi + .5 * r)
arrow(ax, (8, hi + .35 * r), (24, hi + .35 * r), color=INK, lw=1.4); label(ax, 26, hi + .35 * r, "wind, 10 m/s", va="center"); label(ax, 4, lo - .33 * r, "now", color=BLUE, va="center"); label(ax, 13, lo - .33 * r, "3 ms later, 3 cm further on", color=RED, va="center"); line(ax, [10, 20], [lo - .62 * r] * 2, INK, 1.6); label(ax, 22, lo - .62 * r, "10 cm, one patch", va="center")
ax = bare(f.add_axes([.53, .02, .47, .86]), "Angle: two stars use different air"); ax.set_xlim(0, 10); ax.set_ylim(0, 10); top = 9.6; lay = 6.9
for sl, c, nm in ((0, BLUE, "star 1"), (.3, RED, "star 2")): ax.fill([3, 5, 5 + sl * (top - 1), 3 + sl * (top - 1)], [1, 1, top, top], color=c, alpha=.22, lw=0); label(ax, 4 + sl * (top - 1) + (.2 if sl else -.2), 9.1, nm, color=c, ha="center", va="center")
ax.plot([3, 5], [.85, .85], color=INK, lw=4, solid_capstyle="round"); label(ax, 2.6, .85, "telescope", ha="right", va="center"); xx = np.linspace(.2, 9.4, 200); line(ax, xx, lay + .18 * np.sin(4.1 * xx) + .13 * np.sin(9.7 * xx + 1), MUTE, 1.3); label(ax, .1, lay + .55, "a layer 5 km up", va="bottom", color=MUTE); d = .3 * (lay - 1); arrow(ax, (3, lay - .75), (3 + d, lay - .75), color=INK, arrowstyle="<|-|>"); label(ax, 2.8, lay - .75, "3 cm", ha="right", va="center"); label(ax, 5.5, 1.35, "the angle is 1.3″,\nmuch exaggerated here", va="center"); save(f, "threenumbers")
