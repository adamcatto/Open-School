from _c import *
import calibrate as cal
from matplotlib.patches import Rectangle as Rc
# --- CCD bucket brigade
f = fig(6.5, 2.3); q = np.array([3, 8, 5, 1]); rng = np.random.default_rng(1)
for s, t in enumerate(["1  expose: photons free electrons", "2  shift one pixel at a time", "3  read each packet at the end"]):
    ax = bare(f.add_axes([s * .338, 0, .32, .88]), t); ax.set_xlim(-.3, 5.6); ax.set_ylim(-1.1, 3.5)
    for k in range(5): ax.add_patch(Rc((k, 0), .9, 1.6, color=FILL)); ax.plot([k, k, k + .9, k + .9], [1.6, 0, 0, 1.6], color=INK, lw=1.4)
    for k, n in enumerate(q):
        x0 = k + (0 if s == 0 else 1 if s == 1 else 1)
        if s == 2 and k == 3: continue
        for e in range(n): ax.plot(x0 + .15 + .2 * (e % 4), .18 + .24 * (e // 4), "o", color=BLUE, ms=3.4)
    if s == 0:
        for k, n in enumerate(q): [arrow(ax, (k + .2 + .09 * e, 3.2 - .12 * (e % 3)), (k + .2 + .09 * e, 1.8), color=GOLD) for e in range(min(n, 6))]
    if s == 1: [ax.annotate("", (k + 1.35, 2.0), (k + .45, 2.0), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.3, connectionstyle="arc3,rad=-.45", mutation_scale=9)) for k in range(4)]
    if s == 2: ax.plot(4.45, .3, "o", color=BLUE, ms=3.4); arrow(ax, (4.45, 1.7), (4.45, 2.5), color=RED); label(ax, 4.45, 2.6, "amplifier +\ncounter", ha="center")
    label(ax, 2.7, -.35, "pixels: wells in silicon, held by voltage", ha="center", va="top", color=MUTE, fontsize=7.5)
save(f, "ccd")
# --- band gaps
f = fig(6.5, 2.3); ax = f.add_axes([.25, .19, .72, .78]); M = [("Silicon", 1.12, BLUE), ("Germanium", .67, BLUE), ("InGaAs", .75, BLUE), ("HgCdTe (JWST, 2.5 µm)", .48, TEAL), ("HgCdTe (JWST, 5 µm)", .235, TEAL), ("InSb", .23, BLUE), ("Si:As (JWST MIRI)", .044, TEAL)]
for i, (n, E, c) in enumerate(M): lc = 1.2398 / E; ax.barh(-i, np.log10(lc) + 1, left=-1, height=.55, color=c, lw=0); label(ax, np.log10(lc) + .03, -i, f"{lc:.1f} µm  (gap {E:g} eV)", va="center")
ax.set_yticks([-i for i in range(len(M))], [m[0] for m in M]); ax.set_xticks([-1, 0, 1, np.log10(30)], ["0.1", "1", "10", "30"]); ax.set_xlim(-1, 1.95); ax.set_xlabel("sees wavelengths up to (µm)"); ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0, labelcolor=INK); save(f, "bandgap")
# --- calibration sequence
f = fig(6.5, 3.75); I = [("Raw frame", cal.raw, None), ("Bias: electronic offset", cal.bias, None), ("Dark: heat, hot pixels", cal.drk, (-2, 60)), ("Flat: pixel response", cal.flat, (.85, 1.06)), ("Result", cal.sci, None), ("What the sky sent", cal.stars * cal.T / cal.GAIN, None)]
for i, (t, d, v) in enumerate(I): ax = bare(f.add_axes([(i % 3) * .336, .5 - (i // 3) * .5, .328, .45]), t); v = v or ((np.percentile(d, 3), np.percentile(d, 99.5)) if i != 5 else (-20, np.percentile(cal.sci, 99.5) - np.median(cal.sci))); ax.imshow(d, cmap=plate if i != 3 else "gray", vmin=v[0], vmax=v[1])
save(f, "calib")
# --- photon transfer curve
f = fig(6.5, 2.9); ax = f.add_axes([.09, .17, .88, .74]); S = np.logspace(0, 5.3, 200); full = 1e5; rd, pr = 4., .012; ph = np.sqrt(S); tot = lambda S: np.sqrt(rd**2 + S + (pr * S)**2); ax.loglog(S, np.where(S < full, tot(S), np.nan), color=INK, lw=2.4)
for y, c in ((np.full_like(S, rd), TEAL), (ph, BLUE), (pr * S, RED)): ax.loglog(S, y, color=c, lw=1.3)
rng = np.random.default_rng(0); x = np.logspace(.3, 4.9, 24); ax.plot(x, tot(x) * rng.normal(1, .04, 24), "o", color=INK, ms=4, mec=PAPER, mew=.8)
label(ax, 700, 4.7, "read noise, the same at every signal", color=TEAL); label(ax, 9e3, 42, "photon noise, √S", color=BLUE); label(ax, 330, 2.1, "pixel differences, 1.2% of S", color=RED); label(ax, 2.2e3, 145, "all together", ha="right"); ax.axvline(full, color=MUTE, lw=1.4, ls=(0, (5, 3))); label(ax, full * 1.08, 1.3, "pixel\nfull"); ax.set_ylim(1, 3e3); ax.set_xlim(1, 2e5); ax.set_xlabel("signal S (electrons)"); ax.set_title("Noise (electrons), simulated detector"); save(f, "ptc")
print("noise table", [(q, round(float(ph_), 1), round(pr * q, 2), round(float(tot(q)), 1)) for q in (10, 100, 1e4, 1e5) for ph_ in [np.sqrt(q)]], "crossings", rd**2, 1 / pr**2)
# --- three photons and the gap of silicon
f = fig(6.5, 2.75); gap = 1.12; ok_ = lambda E: E > gap
for i, (lam, c, t) in enumerate([(.55, TEAL, "green, 0.55 µm"), (1.0, GOLD, "infrared, 1.0 µm"), (1.2, RED, "infrared, 1.2 µm")]):
    E = 1.2398 / lam; ax = bare(f.add_axes([.09 + i * .305, .03, .295, .85]), None); ax.set_title(f"{t}\n{E:.2f} eV", fontsize=8.5, fontweight="normal", loc="center", pad=3); ax.set_xlim(0, 3); ax.set_ylim(-.75, 2.6)
    ax.add_patch(Rc((0, -.6), 3, .6, color=FILL, lw=0)); ax.add_patch(Rc((0, gap), 3, 1.45, color=BLUE, alpha=.1, lw=0)); ax.plot([0, 3], [0, 0], color=INK, lw=1); ax.plot([0, 3], [gap, gap], color=INK, lw=1)
    for k in range(2 if ok_(E) else 0, 6): ax.plot(.25 + .5 * k, -.3, "o", ms=5, color=BLUE if not (k == 2 and E > gap) else PAPER, mec=BLUE)
    w = np.linspace(0, 1, 80); ok = E > gap; x1 = 1.12 if ok else 2.9; ax.plot(.05 + w * (x1 - .05), -.3 + .13 * np.sin(2 * np.pi * w * (4 if ok else 8)) + (.0 if ok else .72), color=c, lw=1.5)
    if ok:
        arrow(ax, (1.25, -.2), (1.25, E - .1), color=c, lw=1.6); ax.plot(1.25, E, "o", ms=5, color=BLUE)
        if E > 1.4: arrow(ax, (1.42, E), (2.0, gap + .12), color=MUTE, lw=1); label(ax, 1.85, 1.95, "the rest\nbecomes heat", color=MUTE, fontsize=8); ax.plot(2.1, gap + .08, "o", ms=5, color=BLUE)
        else: label(ax, 1.45, .55, "just enough", va="center", color=MUTE, fontsize=8)
    else: label(ax, 1.5, .72, "passes through", ha="center", color=MUTE, fontsize=8)
f.text(0, .62, "free", fontsize=8.5, color=MUTE); f.text(0, .3, "gap\n1.12 eV", fontsize=8.5, color=MUTE, va="center"); f.text(0, .1, "bound", fontsize=8.5, color=MUTE); save(f, "freeing")
# --- two chips, same average count, different scatter
f = fig(6.5, 2.2); rng = np.random.default_rng(4)
for i, (g, c) in enumerate([(1, BLUE), (10, TEAL)]):
    n = rng.poisson(1000 * g, 60) / g; print("gain", g, "mean", n.mean(), "scatter", n.std(), "electrons (mean/scatter)^2", (n.mean() / n.std())**2); ax = f.add_axes([.08 + i * .49, .2, .42, .66]); ax.axhspan(1000 - np.sqrt(1000 / g), 1000 + np.sqrt(1000 / g), color=c, alpha=.15, lw=0); ax.axhline(1000, color=c, lw=.8); ax.plot(np.arange(1, 61), n, "o", ms=3.5, color=c); ax.set_ylim(900, 1100); ax.set_xlim(0, 61); ax.set_xlabel("exposure"); ax.set_title(f"Chip {'AB'[i]}: counts in one pixel")
save(f, "gainnoise")
# --- ripples and pixels
f = fig(6.5, 4.0); L = 12
for i, (P, t) in enumerate([(4., "4 pixels per stripe"), (2., "2 pixels per stripe"), (1.25, "1¼ pixels per stripe: too coarse")]):
    ax = bare(f.add_axes([.0, .7 - i * .335, .71, .245]), t); u = np.linspace(0, L, 900); ph0 = .125 * P; W = lambda x, P=P, ph0=ph0: .5 + .5 * np.cos(2 * np.pi * (x - ph0) / P); ax.plot(u, W(u), color=MUTE, lw=1)
    m = [W(np.linspace(k, k + 1, 201)).mean() for k in range(L)]; ax.bar(np.arange(L) + .5, m, width=.96, color=BLUE, alpha=.45, lw=0); ax.set_xlim(0, L); ax.set_ylim(0, 1.05); ax.plot([0, L], [0, 0], color=INK, lw=.8)
    if P < 2: fa = 1 / P - 1; amp = np.sinc(1 / P) * .5; ax.plot(u, .5 + amp * np.cos(2 * np.pi * ((u - .5) * fa + (.5 - ph0) / P)), color=RED, lw=1.6); print("alias period", abs(1 / fa), "contrast", np.sinc(1 / P))
def star(p, dx, n): c = (np.arange(n) - n / 2 + .5) * p; k = np.arange(-.5, .5, .1) + .05; return sum(np.exp(-((c + a * p - dx)**2) * 4 * np.log(2)) for a in k)
for i, (p, t) in enumerate([(.2, "5 pixels per width"), (.5, "2 per width"), (2., "½ per width")]):
    n = int(6 / p); g = np.outer(star(p, .17, n), star(p, -.21, n)); ax = bare(f.add_axes([.76, .68 - i * .335, .17, .265]), t); ax.imshow(g, cmap=plate, vmin=0, vmax=g.max())
save(f, "sampling")
# --- calibration step by step (printed twin of the live figure)
f = fig(6.5, 2.05); blank = cal.stars < .02; zero = lambda: cal.expose(0 * cal.x, 0); b1 = zero(); d1 = cal.expose(0 * cal.x, cal.T) - b1; f1 = cal.expose(0 * cal.x + 4000., 5) - b1 - d1 * 5 / cal.T; f1 /= f1.mean()
for i, (t, d) in enumerate([("raw − bias", cal.raw - cal.bias), ("… − dark", cal.raw - cal.bias - cal.drk), ("… ÷ flat", cal.sci), ("one frame of each", (cal.raw - b1 - d1) / f1)]):
    d = d * cal.GAIN; m = np.median(d[blank]); sd = d[blank].std(); print("calib step", t, "scatter", sd); ax = bare(f.add_axes([i * .252, 0, .244, .8]), None); ax.set_title(f"{t}\nscatter {sd:.1f} e⁻", fontsize=8.5, fontweight="normal", loc="left", pad=3); ax.imshow(d, cmap=plate, vmin=m - 60, vmax=m + 160)
save(f, "calibrate-p")
