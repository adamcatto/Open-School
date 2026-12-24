from _c import *
from snr import snr, limit, setups
from photons import photon_rate
# --- twenty stars, counted for longer and longer: the excess wanders off, its share shrinks
f = fig(6.5, 2.7); q = np.random.default_rng(3); n = np.arange(1, 1001); X = np.cumsum(q.poisson(10, (20, 1000)), 1) - 10 * n; N = 10 * n
for i, (y, e, s) in enumerate(((X, np.sqrt(N), "Photons above or below the expected number"), (100 * X / N, 100 / np.sqrt(N), "The same, as a share of the expected number"))):
    ax = f.add_axes([.07 + i * .52, .18, .42, .7]); ax.plot(N, y.T, color=BLUE, lw=.6, alpha=.55)
    for k in (1, -1): ax.plot(N, k * e, color=RED, lw=1.8)
    ax.axhline(0, color=MUTE, lw=.8); ax.set_xlim(0, 10000); ax.set_xticks([0, 2500, 5000, 7500, 10000], ["0", "2,500", "5,000", "7,500", "10,000"]); ax.set_xlabel("photons expected so far"); ax.set_title(s, fontsize=8.5)
    if i: ax.set_ylim(-12, 12); ax.set_yticks([-10, -5, 0, 5, 10], ["−10%", "−5%", "0", "5%", "10%"]); label(ax, 2600, 6, "√N / N", color=RED)
    else: ax.set_ylim(-260, 260); label(ax, 1500, 130, "√N", color=RED, ha="center")
print("walk: runs inside the band at the end", int((abs(X[:, -1]) < 100).sum()), "of 20"); save(f, "walk")
# --- an empty circle and one with a star, counted 400 times
f = fig(6.5, 2.4); q = np.random.default_rng(4)
for i, (k, s) in enumerate(((1, "Exposure 1: sky 10,000, star 100"), (25, "25 times as long: sky 250,000, star 2,500"))):
    ax = f.add_axes([.02 + i * .51, .2, .46, .68]); sd = np.sqrt(10000 * k); b = np.arange(-4, 10, .4)
    for m, c, t, x in ((0, MUTE, "no star", -.3 if i else -1.6), (100 * k, BLUE, "with star", 5.3 if i else 2.6)):
        d = (q.poisson(10000 * k + m, 400) - 10000 * k) / sd; ax.hist(d, b, color=c, alpha=.45, lw=0); ax.hist(d, b, histtype="step", color=c, lw=1.2); label(ax, x, 73, t, color=c, ha="right" if not i and m == 0 else "center" if i else "left")
    ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_ylim(0, 80); ax.set_xlim(-4, 9); T = [-2, 0, 2, 4, 6, 8]; ax.set_xticks(T, [f"{a * sd:+,.0f}".replace("-", "−").replace("+0", "0") for a in T]); ax.set_xlabel("electrons above the average sky"); ax.set_title(s, fontsize=8.5)
save(f, "overlap")
# --- regimes
f = fig(6.5, 3.); ax = f.add_axes([.08, .16, .86, .75]); t = np.logspace(-2, 5, 200); k = dict(D=8., fwhm=.7, read=5.)
for m, c in ((16, BLUE), (22, TEAL), (26, RED)): ax.loglog(t, [snr(m, a, **k) for a in t], color=c); label(ax, 1.25e5, snr(m, 1e5, **k), f"V = {m}", va="center")
a = np.array([1, 10]); ax.plot(a, .035 * a, color=INK, lw=1); label(ax, 3.5, .05, "10 times longer, 10 times better", fontsize=8); a = np.array([2e2, 2e4]); ax.plot(a, .55 * (a / a[0])**.5, color=INK, lw=1); label(ax, 2.5e3, .9, "100 times longer, 10 times better", fontsize=8)
ax.axhline(5, color=MUTE, lw=1.4, ls=(0, (5, 3))); label(ax, .012, 6, "5: a detection"); ax.set_ylim(.02, 1.5e5); ax.set_xlim(.01, 1e5); ax.set_yticks([.1, 1, 10, 100, 1000, 10000], ["0.1", "1", "10", "100", "1,000", "10,000"]); ax.set_xticks([.01, .1, 1, 10, 100, 1e3, 1e4, 1e5], ["0.01", "0.1", "1", "10", "100", "1,000", "10,000", "100,000"]); ax.set_xlabel("exposure (seconds)"); ax.set_title("Signal-to-noise ratio, 8 m telescope"); save(f, "regimes")
# --- twice the diameter, with and without sharper images
f = fig(6.5, 2.15); q = np.random.default_rng(6); n = 61; y, x = np.mgrid[:n, :n] - n // 2
for i, (s, st, sg, sky) in enumerate((("Diameter D", 500, 4.4, 1), ("2D, same blur", 2000, 4.4, 4), ("2D, half the blur", 2000, 2.2, 4))):
    r = .67 * 2.355 * sg; b = 10000 / (np.pi * (.67 * 2.355 * 4.4)**2) * sky; g = np.exp(-(x**2 + y**2) / 2 / sg**2) / (2 * np.pi * sg**2) * st / .71; im = q.poisson(g + b); sk = b * np.pi * r * r
    ax = bare(f.add_axes([i * .34, .12, .32, .76]), s); ax.imshow(im, cmap=plate, vmin=b - 3 * np.sqrt(b), vmax=b + 6 * np.sqrt(b)); ax.add_patch(plt.Circle((n // 2, n // 2), r, fill=False, color=RED, lw=1.2)); ax.text(.5, -.04, f"star {st:,}, sky {sk:,.0f}: S/N {st / np.sqrt(st + sk):.0f}", transform=ax.transAxes, ha="center", va="top", fontsize=8.5, color=INK); print(s, st, round(sk), round(st / np.sqrt(st + sk), 2))
save(f, "doubling")
# --- the faintest star reached in an hour
f = fig(6.5, 2.9); ax = f.add_axes([.08, .17, .86, .74]); D = np.logspace(-.7, np.log10(39), 40); reach = lambda d, kk=None: limit(5, t=3600., frames=6, D=d, **(kk or dict(fwhm=max(.206265 * .55 / d * 1.03, .001), pix=.206265 * .55 / d / 2)))
for kk, c in ((dict(fwhm=.7), BLUE), (None, RED)): ax.semilogx(D, [reach(d, kk) for d in D], color=c); print("reach", [(d, round(reach(d, kk), 1)) for d in (.2, 1, 8, 39)])
label(ax, 9, 26.4, "blurred by air to 0.7″", color=BLUE); label(ax, 7, 31.7, "as sharp as its size allows", color=RED, ha="right"); ax.set_xticks([.2, 1, 2.4, 8, 39], ["0.2", "1", "2.4", "8", "39"]); ax.minorticks_off(); ax.set_xlabel("diameter of the telescope (m)"); ax.set_title("Faintest star found in one hour (magnitude; higher is fainter)"); ax.set_ylim(21, 35); save(f, "reach")
# --- where is the centre of a blur?
f = fig(6.5, 2.35); q = np.random.default_rng(11)
for i, N in enumerate((10, 100, 1000)):
    p = q.normal(0, 1 / 2.355, (N, 2)); m = p.mean(0); e = 1 / 2.355 / np.sqrt(N); ax = bare(f.add_axes([i * .34, .1, .32, .8]), f"{N:,} photons"); ax.plot(*p.T, "o", ms=3 if N < 1000 else 1.8, color=BLUE, mew=0, alpha=.75 if N < 1000 else .45); ax.plot(0, 0, "+", ms=16, mew=1.6, color=INK); ax.plot(*m, "o", ms=6, color=RED, mec=PAPER, mew=1)
    ax.set_xlim(-1.4, 1.4); ax.set_ylim(-1.4, 1.4); ax.set_aspect("equal"); ax.text(.5, -.02, f"expected error {e:.2f}″" if N < 1000 else f"expected error {e:.3f}″", transform=ax.transAxes, ha="center", va="top", fontsize=8.5, color=INK); print("centre", N, round(float(np.hypot(*m)), 3), round(e, 3))
save(f, "centre")
# --- simulated star at growing S/N
f = fig(6.5, 1.9); rng = np.random.default_rng(12); n = 41; yy, xx = np.mgrid[:n, :n] - n // 2; g = np.exp(-(xx**2 + yy**2) / 2 / 2.1**2); g /= g.sum(); ap = np.hypot(xx, yy) <= .67 * 2.355 * 2.1; sky = 200.
for i, s in enumerate([2, 3, 5, 10, 30]): e = np.sqrt(sky * ap.sum()); S = (s**2 + np.sqrt(s**4 + 4 * s**2 * e**2)) / 2 / .71; im = rng.poisson(S * g + sky); ax = bare(f.add_axes([i * .2016, 0, .194, .88]), f"S/N = {s}"); ax.imshow(im, cmap=plate, vmin=sky - 25, vmax=sky + 25 + 45 * max(1, s / 10))
save(f, "etc-p")
# --- etendue
f = fig(6.5, 2.5); ax = f.add_axes([.27, .18, .68, .8]); T = [("Hubble ACS", 2.4, .87, .0031, RED), ("JWST NIRCam", 5.68, 1, .0027, RED), ("SDSS", 2.5, .77, 1.5, BLUE), ("Roman WFI", 2.36, .85, .281, RED), ("ZTF", 1.22, .8, 47., BLUE), ("Subaru HSC", 8.2, .85, 1.77, BLUE), ("Rubin", 6.42, 1, 9.6, BLUE)]
T = sorted([(n, np.pi / 4 * d * d * q * fov, c) for n, d, q, fov, c in T], key=lambda q: q[1]); print("etendue", [(a, round(b, 3)) for a, b, _ in T])
for i, (n, e, c) in enumerate(T): ax.barh(i, np.log10(e) + 2.5, left=-2.5, height=.55, color=c, lw=0); label(ax, np.log10(e) + .04, i, f"{e:.3g}", va="center")
ax.set_yticks(range(len(T)), [q[0] for q in T]); ax.set_xticks([-2, -1, 0, 1, 2], ["0.01", "0.1", "1", "10", "100"]); ax.set_xlim(-2.5, 3); ax.set_xlabel("survey speed: collecting area × field (m² deg², log scale)"); ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0, labelcolor=INK); save(f, "etendue")
# --- stacking real structure
s = m51_sky(200); f = fig(6.5, 1.85); e = s * 260 + 8
for i, k in enumerate([1, 10, 100, 1000]): im = rng.poisson(e * .06 * k) / k / .06 + rng.normal(0, 3 / .06 / np.sqrt(k), e.shape); ax = bare(f.add_axes([i * .252, 0, .244, .88]), f"{k:,} frame" + "s" * (k > 1)); ax.imshow(im, cmap=plate, vmin=8, vmax=75)
save(f, "stack")
