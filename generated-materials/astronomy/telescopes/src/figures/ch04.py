from _c import *
from psf import grid, psf
from scipy.special import j1, jv
from scipy.ndimage import gaussian_filter, zoom, rotate
airy = lambda v: np.where(np.abs(v) < 1e-9, 1., (2 * j1(np.pi * np.where(v == 0, 1, v)) / (np.pi * np.where(v == 0, 1, v)))**2)
# --- adding two swings: in step, a quarter turn apart, opposite
f = fig(6.5, 2.75); t = np.linspace(0, 2, 300)
for i, (turn, name) in enumerate([(0, "in step"), (.25, "a quarter turn apart"), (.5, "half a turn apart")]):
    ax = bare(f.add_axes([i * .345, .43, .31, .48]), name); one, two = np.cos(2 * np.pi * t), np.cos(2 * np.pi * (t - turn))
    line(ax, t, one + 5.2, BLUE); line(ax, t, two + 2.9, TEAL); line(ax, t, one + two, RED, 2); ax.set_xlim(0, 2); ax.set_ylim(-2.2, 6.4)
    for y in (5.2, 2.9, 0): line(ax, [0, 2], [y, y], GRID, .7, zorder=0)
    ax = bare(f.add_axes([i * .345, .02, .31, .37])); z1, z2 = 1, 1 + np.exp(2j * np.pi * turn); ax.set_aspect("equal"); ax.set_xlim(-.35, 3.1); ax.set_ylim(-.5, 1.25); k = dict(lw=1.8, mutation_scale=9); lift = .13 * (turn != .25)
    arrow(ax, (0, lift), (1, lift), color=BLUE, **k); up = .2 * (turn == .5); arrow(ax, (1, lift + up), (z2.real, z2.imag + lift + up), color=TEAL, **k)
    if abs(z2) > .1: arrow(ax, (0, 0 - lift), (z2.real, z2.imag - lift), color=RED, **{**k, "lw": 2.4})
    else: ax.plot([0], [-.13], "o", color=RED, ms=5)
    label(ax, 3.1, 1.15, f"sum {round(abs(z2), 1):g}\nbrightness {abs(z2)**2:.0f}", ha="right", va="top")
save(f, "swings")
# --- phasors: adding arrows from strips of a mirror, square and round
f = fig(6.5, 3.1); N = 12; edge = np.linspace(-1, 1, N + 1); area = lambda x: x * np.sqrt(1 - x * x) + np.arcsin(x)
for i, (q, t, rnd) in enumerate([(0, "straight ahead", 0), (.5, "½ λ/D", 0), (1.0, "λ/D", 0), (1.5, "1½ λ/D", 0), (1.22, "round, 1.22 λ/D", 1)]):
    w = np.diff(area(edge)) / np.pi if rnd else np.ones(N) / N; ph = 2 * np.pi * q * (np.arange(N) + .5) / N; z = np.r_[0, np.cumsum(w * np.exp(1j * ph))]; x = (edge[1:] + edge[:-1]) / 2
    ax = bare(f.add_axes([i * .202, .66, .185, .26]), t); h = np.sqrt(1 - x * x) if rnd else np.ones(N)
    ax.bar(x, 1.1 * h, width=.145, bottom=-.55 * h, color=FILL, edgecolor=MUTE, lw=.5); ax.set_xlim(-1.08, 1.08); ax.set_ylim(-.62, .62)
    for a, b in zip(x, ph): arrow(ax, (a - .085 * np.cos(b), -.085 * np.sin(b)), (a + .085 * np.cos(b), .085 * np.sin(b)), color=BLUE, lw=1.1, mutation_scale=5)
    ax.set_aspect("equal"); ax = bare(f.add_axes([i * .202, .2, .185, .44]))
    for a, b in zip(z[:-1], z[1:]): arrow(ax, (a.real, a.imag), (b.real, b.imag), color=BLUE, lw=1.2, mutation_scale=6)
    if abs(z[-1]) > .02: arrow(ax, (0, 0), (z[-1].real, z[-1].imag), color=RED, lw=2, mutation_scale=11)
    ax.set_aspect("equal"); m = (z.real.min() + z.real.max()) / 2, (z.imag.min() + z.imag.max()) / 2; ax.set_xlim(m[0] - .54, m[0] + .54); ax.set_ylim(m[1] - .42, m[1] + .42)
    label(ax, .5, -.02, f"sum {abs(z[-1]):.2f}\nbrightness {abs(z[-1])**2:.2f}", transform=ax.transAxes, ha="center", va="top")
save(f, "phasors")
# --- Airy pattern
n, pad = 1024, 8; A = pupil("disc", n, pad); p = psf(A); f = fig(6.5, 2.7)
ax = bare(f.add_axes([0, .02, .37, .88]), "Image of a star (log scale)"); logim(ax, crop(p, 44), 3.7)
ax = f.add_axes([.48, .17, .51, .74]); v = np.linspace(-4.2, 4.2, 900); ax.plot(v, airy(v), color=BLUE); ax.plot(v, airy(v) * 20, color=RED, lw=1.2); ax.set_ylim(0, 1.05); ax.set_xlabel("angle (units of λ/D)"); ax.set_title("Brightness across the middle")
ax.plot([1.22, 1.22], [0, .72], color=MUTE, lw=1); label(ax, 1.32, .72, "first dark ring\n1.22 λ/D", va="top"); label(ax, 1.32, .97, "true brightness", color=BLUE, va="center"); arrow(ax, (1.28, .97), (.12, .97), color=BLUE); label(ax, 2.0, .34, "same, 20 times enlarged", va="center", color=RED); ax.set_ylabel("brightness (peak = 1)")
arrow(ax, (-.515, .5), (.515, .5), arrowstyle="<|-|>"); label(ax, -.62, .5, "width 1.03 λ/D", ha="right", va="center", bbox=dict(fc=PAPER, ec="none", pad=1)); save(f, "airy")
# --- gallery of apertures
f = fig(6.5, 2.75); G = [("disc", dict(), "disc"), ("square", dict(), "square"), ("triangle", dict(), "triangle"), ("disc", dict(eps=.33, spider=.02), "Hubble-like"), ("jwst", dict(), "JWST"), ("two", dict(), "two small holes")]
for i, (k, o, t) in enumerate(G):
    A = pupil("disc" if k == "two" else k, 1024, 8, **o)
    if k == "two": x, y = grid(1024, 8); A = ((np.hypot(abs(x) - .75, y) < .22)).astype(float)
    ax = bare(f.add_axes([i * .168, .56, .16, .37]), t); ax.imshow(crop(A, 74), cmap=plt.matplotlib.colors.ListedColormap([FILL, INK])); ax = bare(f.add_axes([i * .168, 0, .16, .52])); ax.set_anchor("N"); logim(ax, crop(psf(A), 64), 3.6)
save(f, "aperture-p")
# --- resolving two stars
f = fig(6.5, 3.0); m = np.linspace(-3.4, 3.4, 240); X, Y = np.meshgrid(m, m)
for i, s in enumerate([.6, .95, 1.22, 2.0]):
    im = airy(np.hypot(X - s/2, Y)) + airy(np.hypot(X + s/2, Y)); ax = bare(f.add_axes([i * .252, .36, .244, .56]), f"{s:g} λ/D" + ("  (Rayleigh)" if s == 1.22 else "")); ax.imshow(im**.6, cmap=plate, extent=[-3.4, 3.4] * 2)
    ax = bare(f.add_axes([i * .252, 0, .244, .31])); ax.plot(m, airy(m - s/2), color=MUTE, lw=1); ax.plot(m, airy(m + s/2), color=MUTE, lw=1); ax.plot(m, airy(m - s/2) + airy(m + s/2), color=BLUE); ax.set_ylim(0, 2.05)
save(f, "resolve-p")
# --- JWST: model versus real star
d = np.load(f"{SRC}/data/jwst_star.npz"); f = fig(6.5, 3.55); lam = 1.99e-6; Dm = 6.5; n, pad = 1024, 8
A = pupil("jwst", n, pad); tot = 0
for l in np.linspace(1.76, 2.22, 9) * 1e-6:                                   # broad F200W filter
    P = psf(A); s = (l / Dm / pad * 206265) / float(d["px200"]); h = 190; yy, xx = (np.mgrid[-h:h+1, -h:h+1]) / s + n // 2
    from scipy.ndimage import map_coordinates; tot = tot + map_coordinates(P, [yy, xx], order=1) / l**2
im = np.clip(d["f200w"], 1e-3, None); th = None
def best():                                                                   # detector orientation: turn the model to match
    c = np.log10(np.clip(gaussian_filter(im, 1.5) / im.max(), 1e-5, 1)); b = (-9, 0); yy, xx = np.mgrid[-190:191, -190:191]; w = (np.hypot(xx, yy) > 6) & (np.hypot(xx, yy) < 40)
    for a in np.arange(0, 360, 2.):
        for fl in (0, 1):
            q = rotate(np.log10(np.clip(gaussian_filter(tot, 1.5) / tot.max(), 1e-5, 1))[::(-1 if fl else 1)], a, reshape=False, order=1, cval=-5); r = np.corrcoef(q[w], c[w])[0, 1]; b = max(b, (r, a, fl))
    return b
b = best(); print("jwst match (corr, angle, flip)", b); mod = rotate(np.log10(np.clip(gaussian_filter(tot, .7) / tot.max(), 1e-7, 1))[::(-1 if b[2] else 1)], b[1], reshape=False, order=1, cval=-7)
for i, (t, q) in enumerate([("Computed: |FFT of the 18-hexagon mirror|²", mod), ("Observed: 2MASS J18022716+6043356, 2 µm", np.log10(im / im.max()))]):
    ax = bare(f.add_axes([i * .505, 0, .495, .93]), t); ax.imshow(crop(q, 62), cmap=plate, vmin=-3.9, vmax=-.5)
ax.plot([6, 6 + 1 / float(d["px200"])], [6, 6], color=INK, lw=2); label(ax, 6 + .5 / float(d["px200"]), 8.5, "1″", ha="center"); save(f, "jwst")
# --- Fourier: a picture is a sum of ripples
s = m51_sky(256)**.4; F = np.fft.fftshift(np.fft.fft2(s)); yy, xx = np.mgrid[-128:128, -128:128]; R = np.hypot(xx, yy); f = fig(6.5, 3.1)
for i, k in enumerate([3, 8, 24, 128]):
    r = np.fft.ifft2(np.fft.ifftshift(F * (R <= k))).real; ax = bare(f.add_axes([i * .252, .42, .244, .5]), f"up to {k} ripples across"); ax.imshow(r, cmap=plate, vmin=.05, vmax=.62)
for i, (kx, ky) in enumerate([(1, 1), (3, -2), (9, 4), (30, 11)]): ax = bare(f.add_axes([i * .252, 0, .244, .34])); ax.imshow(np.cos(2 * np.pi * (kx * xx + ky * yy) / 256)[60:196], cmap=plate, vmin=-1.4, vmax=1.4, aspect="auto")
save(f, "ripples")
# --- stripes with hard edges built from smooth ripples
f = fig(6.5, 1.75); x = np.linspace(0, 2, 1200); hard = np.where((x % 1) < .5, 1., 0.); rip = lambda k: 2 / np.pi / k * np.sin(2 * np.pi * k * x)
for i, (ks, t) in enumerate([((1,), "one ripple"), ((1, 3), "two ripples"), ((1, 3, 5), "three"), (range(1, 40, 2), "twenty")]):
    ax = bare(f.add_axes([i * .252, .42, .236, .43]), t); line(ax, x, hard, MUTE, .8); line(ax, x, .5 + sum(rip(k) for k in ks), BLUE); ax.set_ylim(-.2, 1.2); ax.set_xlim(0, 2)
    ax = bare(f.add_axes([i * .252, .02, .236, .32])); line(ax, x, rip(list(ks)[-1]), RED, 1.2); ax.set_ylim(-.7, .7); ax.set_xlim(0, 2)
save(f, "edge")
# --- what blurring does to one ripple
f = fig(6.5, 2.35); x = np.linspace(0, 10, 900); keep = lambda q: 2 / np.pi * (np.arccos(min(q, 1)) - min(q, 1) * np.sqrt(1 - min(q, 1)**2))
for i, q in enumerate([.1, .5, .9, 1.1]):
    ax = f.add_axes([.012 + i * .25, .2, .232, .66]); wave = np.cos(2 * np.pi * q * x); line(ax, x, .5 + .5 * wave, MUTE, .8); line(ax, x, .5 + .5 * keep(q) * wave, BLUE, 2); ax.set_ylim(-.05, 1.05); ax.set_xlim(0, 10); ax.set_yticks([]); ax.set_xticks([0, 5, 10] if i == 3 else [0, 5])
    ax.set_title(f"{q:g} D/λ: {100 * keep(q):.0f}% left", fontsize=8.5, fontweight="normal", pad=4); ax.set_xlabel("angle (λ/D)", fontsize=8)
save(f, "fade")
# --- pairs of points a distance b apart = overlap of the mirror with its shifted copy
f = fig(6.5, 2.2); from matplotlib.patches import Circle
for i, b in enumerate([.2, .6, 1.]):
    ax = bare(f.add_axes([i * .335, .16, .325, .72]), f"pairs {b:g} D apart" if b < 1 else "pairs D apart"); ax.set_aspect("equal"); ax.set_xlim(-.55, 1.55); ax.set_ylim(-.56, .56)
    c = Circle((0, 0), .5, fc="none", ec=INK, lw=1.2); d = Circle((b, 0), .5, fc="none", ec=BLUE, lw=1.2, ls="--"); ax.add_patch(c); ax.add_patch(d); h = Circle((0, 0), .5, fc=BLUE, alpha=.22, lw=0); ax.add_patch(h); h.set_clip_path(d)
    if b < 1:
        for y in ((-.25, 0, .25) if b < .5 else (-.12, .12)): arrow(ax, (-b / 2 + (0 if b > .5 else .1), y), (b / 2 + (0 if b > .5 else .1), y), color=RED, lw=1.3)
    else: arrow(ax, (-.5, 0), (.5, 0), color=RED, lw=1.3)
    label(ax, b / 2, -.62, f"overlap {100 * keep(b):.0f}%", ha="center", va="top")
save(f, "pairs")
# --- MTF
f = fig(6.5, 2.7); ax = f.add_axes([.07, .17, .5, .74]); n, pad = 1024, 4; x, y = grid(n, pad)
def mtf(A): o = np.fft.fftshift(np.abs(np.fft.ifft2(np.fft.ifftshift(psf(A))))); o /= o.max(); return o
fr = np.arange(0, n // 2) * pad / n * (n / pad) / (n / pad) * 1.0; q = np.arange(0, n // 2 + 1) / (n / pad)
full, ob = pupil("disc", n, pad), pupil("disc", n, pad, eps=.33); sph = np.exp(1j * 2 * np.pi * .14 * np.sqrt(5) * (6 * (x*x+y*y)**2 - 6 * (x*x+y*y) + 1))
S6 = lambda A: mtf(A)[n // 2, n // 2:]; k = len(S6(full)); q = np.arange(k) / (n / pad)
for A, c, t in ((full, BLUE, "clear disc"), (ob, RED, "33% central obstruction"), (full * sph, TEAL, "1/7 wave rms aberration")): ax.plot(q, S6(A), color=c, label=t)
ax.set_xlim(0, 1.05); ax.set_ylim(0, 1); label(ax, .42, .55, "clear disc", color=BLUE); label(ax, .64, .3, "33% central obstruction", color=RED); label(ax, .13, .1, "1/7 wave rms\naberration", color=TEAL, va="center", ha="center"); ax.set_xlabel("fineness of detail (cycles per λ/D)"); ax.set_title("Contrast that survives (MTF)")
star = (np.cos(36 * np.arctan2(*np.meshgrid(np.arange(-128, 128) + .5, np.arange(-128, 128) + .5))) > 0).astype(float)
ax = bare(f.add_axes([.62, .02, .38, .88]), "Radial target through the telescope"); O = np.fft.ifftshift(mtf(full)); from numpy.fft import fft2, ifft2
kx = np.fft.fftfreq(256) * 7.; KX, KY = np.meshgrid(kx, kx); qn = np.clip(np.hypot(KX, KY), 0, 1); H = 2 / np.pi * (np.arccos(qn) - qn * np.sqrt(1 - qn**2)); ax.imshow(ifft2(fft2(star) * H).real, cmap=plate, vmin=0, vmax=1); save(f, "mtf")
