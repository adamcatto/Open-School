from _c import *
import coronagraph as co
# --- contrast vs separation: planets, the glare of a bare telescope, and what instruments reach
f = fig(6.5, 3.6); ax = f.add_axes([.1, .14, .88, .79]); ax.set_xscale("log"); ax.set_yscale("log"); RE, AU, AS = 6.371e6, 1.496e11, 1 / 206265
u = np.pi * np.geomspace(.045, 5, 200) * AS * 8 / 600e-9; glare = 4 / np.pi / u**3                       # mean over the Airy rings, far from the peak
ax.plot(u * 600e-9 / 8 / np.pi / AS, glare, color=GOLD); label(ax, .066, 1.1e-3, "glare of the star, perfect 8 m\ntelescope in visible light", va="bottom", color=GOLD)
P = [("Venus", .72, .95, .65), ("Earth", 1, 1, .2), ("Mars", 1.52, .53, .15), ("Jupiter", 5.2, 11.2, .5), ("Saturn", 9.5, 9.4, .5), ("Neptune", 30, 3.9, .4)]
for n, a, R, al in P: c = al / np.pi * (R * RE / a / AU)**2; ax.plot(a / 10, c, "o", color=BLUE, ms=7, mec=PAPER, mew=1.3, zorder=5); label(ax, a / 10 * (1.12 if n != "Neptune" else .9), c, n, va="center" if n != "Earth" else "bottom", ha="left" if n != "Neptune" else "right"); print(n, f"{c:.1e}", f"glare {4 / np.pi / (np.pi * a / 10 * AS * 8 / 600e-9)**3 / c:.1e} times brighter")
star = 5.28 - 5 * np.log10(39.4 / 10)                                                                     # HR 8799 in the H band: absolute magnitudes from Marois and others, 2008
for n, s, m in [("b", 1.73, 14.87), ("c", .95, 13.93), ("d", .63, 13.86)]: c = 10**(-.4 * (m - star)); ax.plot(s, c, "D", color=RED, ms=6, mec=PAPER, mew=1.2, zorder=5); print("HR 8799", n, f"{c:.1e}")
label(ax, .85, 4.2e-5, "HR 8799 d, c, b\n(young and hot, infrared)", ha="left", va="bottom", color=RED)
ax.plot([.2, .8, 3], 10**(-.4 * np.array([11.8, 13.1, 15.8])), "--", color=TEAL, lw=1.5); label(ax, .2, 3.6e-5, "SPHERE, from the\nground, infrared", color=TEAL)
for x, y, t in [(.15, 1e-8, "Roman's goal"), (3 * 600e-9 / 6 / AS, 1e-10, "goal for a 6 m telescope in space")]: ax.plot([x, 5], [y, y], ":", color=VIOLET, lw=1.6); label(ax, *((.16, y * 1.3) if x > .1 else (4.9, y * .72)), t, ha="left" if x > .1 else "right", va="bottom" if x > .1 else "top", color=VIOLET)
ax.set_xlim(.045, 5); ax.set_ylim(2e-12, 2e-2); ax.set_xticks([.05, .1, .5, 1, 5], ["0.05", "0.1", "0.5", "1", "5"]); ax.set_xlabel("angle from the star (arcsec)"); ax.set_title("Brightness ÷ brightness of the star"); ax.grid(axis="y"); save(f, "contrast")
# --- why the leftover light sits at the rim: one line across the mirror
N, Q = 4096, 32; x = (np.arange(N) - N // 2) * 2 * Q / N; s = (np.arange(N) - N // 2) / Q; A = np.clip((1 - abs(x)) * N / 2 / Q + .5, 0, 1); ft = lambda q: np.fft.fftshift(np.fft.fft(np.fft.ifftshift(q))); ift = lambda q: np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(q))); spot = np.exp(-(s / 4)**2 * np.log(2)); f = fig(6.5, 2.9)
for r, (nm, E) in enumerate([("star", A + 0j), ("planet", A * np.exp(1j * np.pi * 7 * x))]):
    out = ift(ft(E) * spot)
    for i, (t, q) in enumerate([("The wave that arrives", E), ("− what the dark spot takes", out), ("= what is left", E - out)]):
        ax = f.add_axes([.07 + i * .315, .55 - r * .48, .285, .36]); ax.axhline(0, color=GRID, lw=.7); ax.plot(x, q.real, color=[BLUE, MUTE, RED][i], lw=1.5); ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.25, 1.25); ax.set_xticks([]); ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False)
        if r == 0: ax.set_title(t, fontsize=8.8)
        if i == 0: label(ax, -.02, .5, nm, transform=ax.transAxes, rotation=90, ha="right", va="center", fontweight="bold")
        if i == 2: [ax.axvspan(k * 1.3, k * .72, color=MUTE, alpha=.22, lw=0) for k in (1, -1)]
        if i == 2 and r == 0: label(ax, 0, -.95, "the stop keeps this part", ha="center", fontsize=7.8)
save(f, "rim")
# --- Lyot planes
n, pad = co.n, co.pad; E = co.soft(1.) + 0j; foc = co.F(E); fm = foc * (1 - np.exp(-(co.sep / 4)**2 * np.log(2))); ly = co.Fi(fm); fin = np.abs(co.F(ly * co.soft(.72)))**2; ref = co.contrast_scale(); f = fig(6.5, 1.75)
I = [("1  telescope pupil", crop(np.abs(E)**2, 90), dict(cmap=plate)), ("2  first focus", np.log10(crop(np.abs(foc)**2, 80) / (np.abs(foc)**2).max() + 1e-12), dict(cmap=plate, vmin=-5, vmax=0)), ("3  mask at focus", crop(np.exp(-(co.sep / 4)**2 * np.log(2)), 80), dict(cmap=plate)), ("4  next pupil: leak at rim", crop(np.abs(ly)**2, 90), dict(cmap=plate)), ("5  stop, then image", np.log10(crop(fin, 80) / ref + 1e-14), dict(cmap=plate, vmin=-12, vmax=-5))]
for i, (t, q, k) in enumerate(I): ax = bare(f.add_axes([i * .2016, 0, .194, .84]), t); ax.title.set_fontsize(7.8); ax.imshow(q, **k); (ax.add_patch(plt.Circle((90, 90), 64 * .72, fill=False, ec=RED, lw=1.4)) if i == 3 else None)
save(f, "lyot")
# --- ADI
rng = np.random.default_rng(3); k = np.hypot(*np.meshgrid(*[np.fft.fftfreq(n)] * 2)) * n / pad / 2; mk = lambda: np.fft.ifft2(np.fft.fft2(rng.normal(size=(n, n))) * np.where(k > .4, (k + .4)**-1.3, 0)).real; S0 = mk(); S0 /= S0[co.r < 1].std(); fr = []; T = 12; from scipy.ndimage import rotate
for t in range(T):
    d = mk(); d /= d[co.r < 1].std(); ph = (S0 * 6 + d * .8) * 2 * np.pi / 1600; a = np.radians(-40 + 80 * t / (T - 1)); st = co.coronagraph(ph) / ref; xx = np.pi * 8 * (np.cos(a) * co.x + np.sin(a) * co.y); EE = co.soft(1.) * np.exp(1j * (ph + 2 * 0 + xx)); pl = np.abs(co.F(co.Fi(co.F(EE) * (1 - np.exp(-(co.sep / 4)**2 * np.log(2)))) * co.soft(.72)))**2 / ref; fr.append(crop(st + 1.2e-5 * pl, 110))
fr = np.array(fr); med = np.median(fr, 0); der = lambda q, t: rotate(q, -40 + 80 * t / (T - 1), reshape=False, order=1); out = np.mean([der(q - med, t) for t, q in enumerate(fr)], 0); f = fig(6.5, 1.95)
for i, (t, q, v) in enumerate([("frame 1", fr[0], 1.2e-5), ("frame 12, sky has turned", fr[-1], 1.2e-5), ("median: speckles only", med, 1.2e-5), ("subtract, derotate, stack", out, 6e-6)]): ax = bare(f.add_axes([i * .252, 0, .244, .88]), t); ax.imshow(q, cmap=plate, vmin=0, vmax=v); (ax.add_patch(plt.Circle((110 + 64, 110), 14, fill=False, ec=RED, lw=1.3)) if i == 3 else None)
save(f, "adi")

# --- one ripple, two false planets, and the mirror that cancels them
from psf import psf; m = np.arange(-15, 15.01, .1); X, Y = np.meshgrid(m, m); from scipy.special import j1
airy = lambda a, b: (2 * j1(np.pi * np.hypot(X - a, Y - b) + 1e-9) / (np.pi * np.hypot(X - a, Y - b) + 1e-9))**2; f = fig(6.5, 3.1); t = np.linspace(-1, 1, 400); fl = 10 * np.exp(1j * np.radians(130))
for i, (ttl, mi) in enumerate([("Mirror flat", 0), ("Right height, wrong place", 10 * np.exp(1j * np.radians(220))), ("Hollows on the crests", -fl)]):
    e = fl + mi; c = (np.pi * abs(e) / 6e5)**2; ax = f.add_axes([.01 + i * .333, .69, .315, .22]); ax.set_title(ttl); w = lambda q: (q * np.exp(-1j * np.pi * 7 * t)).real
    ax.plot(t, w(fl), color=RED, lw=1.4); (ax.plot(t, w(mi), color=BLUE, lw=1.4, ls="--") if mi else None); ax.set_ylim(-13, 13); ax.set_xticks([]); ax.set_yticks([]); [z.set_visible(False) for z in ax.spines.values()]
    ax = bare(f.add_axes([.01 + i * .333, 0, .315, .62])); ax.imshow(np.sqrt(c * (airy(7, 0) + airy(-7, 0)) + 1.2e-10 * airy(5, 9)), cmap=plate, vmin=0, vmax=np.sqrt(4e-9), extent=[-15, 15, -15, 15]); ax.add_patch(plt.Circle((0, 0), 4, fill=False, ec=TEAL, ls="--", lw=1)); label(ax, 0, 0, "star", ha="center", va="center", fontsize=7.5, color=TEAL)
    label(ax, 6.6, 9, "Earth", va="center", fontsize=7.8); label(ax, 0, -11, f"false planets: {c / 1.2e-10:.0f} Earths" if c > 1e-12 else "false planets: gone", ha="center", fontsize=8.2); print(ttl, f"{c:.1e}")
save(f, "nuller-p")
