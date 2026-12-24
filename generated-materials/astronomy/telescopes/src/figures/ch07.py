from _c import *
import adaptive_optics as ao
from psf import grid, psf
from turbulence import screen
from matplotlib.patches import FancyBboxPatch as Bx, Rectangle as Rc, Ellipse
# --- the loop
f = fig(6.5, 2.75); ax = bare(f.add_axes([0, 0, 1, 1])); ax.set_xlim(0, 13); ax.set_ylim(0, 5.5); xs = np.linspace(0, 1, 60); rough = lambda s: .13 * (np.sin(9 * xs + s) + .6 * np.sin(17 * xs + 2 * s) + .4 * np.sin(29 * xs))
for x0 in (.4, 1.0, 1.6): ax.plot(x0 + rough(1), 3.1 + 1.6 * xs, color=RED, lw=1.5)
label(ax, .1, 5.05, "bumpy wavefront from the star"); arrow(ax, (2.1, 3.9), (3.5, 3.9))
r = .9 * rough(1); ax.plot(4.0 + r, 3.1 + 1.6 * xs, color=INK, lw=3.5); [ax.plot([4.0 + r[k], 4.75], [3.1 + 1.6 * xs[k]] * 2, color=MUTE, lw=2) for k in range(4, 60, 9)]; ax.add_patch(Rc((4.75, 3.0), .22, 1.8, color=INK)); label(ax, 4.45, 5.05, "deformable mirror", ha="center")
label(ax, 4.45, 2.68, "(drawn unfolded)", ha="center", color=MUTE, fontsize=7.5)
for x0 in (5.7, 6.2, 6.7): ax.plot([x0, x0], [3.1, 4.7], color=BLUE, lw=1.5)
arrow(ax, (7.0, 3.9), (7.9, 3.9)); ax.plot([8.0, 8.5], [3.4, 4.4], color=INK, lw=2.5); label(ax, 8.3, 4.6, "beam splitter", ha="center"); arrow(ax, (8.6, 3.9), (10.3, 3.9)); ax.add_patch(Rc((10.4, 3.4), 1.0, 1.0, color=INK)); label(ax, 11.55, 3.9, "science\ncamera", va="center"); arrow(ax, (8.25, 3.4), (8.25, 2.15))
for x, t in ((8.25, "wavefront sensor\nmeasures slopes"), (4.45, "computer\nslopes → commands")): ax.add_patch(Bx((x - 1.45, .75), 2.9, 1.25, boxstyle="round,pad=0,rounding_size=.12", fc=FILL, ec="none")); label(ax, x, 1.38, t, ha="center", va="center")
arrow(ax, (6.75, 1.38), (5.95, 1.38)); arrow(ax, (4.45, 2.05), (4.45, 2.55)); label(ax, 6.35, .3, "500 to 2,000 times a second", ha="center", fontweight="bold"); save(f, "aoloop")
# --- Shack-Hartmann spots
s, atm, res = ao.run(steps=250); f = fig(6.5, 2.75); P = np.where(ao.A, atm - atm[ao.A].mean(), np.nan); v = np.nanstd(P) * 2.5
ax = bare(f.add_axes([0, 0, .31, .88]), "Wavefront, 8 m aperture"); ax.imshow(P, cmap=diverge, vmin=-v, vmax=v)
g = np.zeros((16 * 16,) * 2); b = atm.reshape(16, 8, 16, 8).transpose(0, 2, 1, 3)
for i in range(16):
    for j in range(16):
        if ao.lit[i, j]: g[i*16:(i+1)*16, j*16:(j+1)*16] = np.fft.fftshift(np.abs(np.fft.fft2(np.exp(1j * b[i, j]), (16, 16)))**2)
ax = bare(f.add_axes([.335, 0, .31, .88]), "What the sensor sees"); ax.imshow(g**.6, cmap=plate, extent=[0, 16, 0, 16]); [(ax.axhline(k, color=GRID, lw=.5), ax.axvline(k, color=GRID, lw=.5)) for k in range(17)]
sl = ao.slopes(atm); q = np.argwhere(ao.lit); n = len(q); ax = bare(f.add_axes([.67, 0, .31, .88]), "Slopes measured"); ax.set_aspect("equal"); ax.quiver(q[:, 1], q[:, 0], sl[:n], sl[n:], color=BLUE, angles="xy", scale_units="xy", scale=np.abs(sl).max() / 1.6, width=.006); ax.set_xlim(-1, 16); ax.set_ylim(-1, 16); save(f, "shwfs")
# --- a row of small lenses, seen from the side
f = fig(6.5, 3.1); xs = np.linspace(0, 5, 501); tilt = np.array([0, 1, 2, 0, -1.5]) * .13; j = np.minimum(xs.astype(int), 4)
for i, (t, s) in enumerate([("Flat wave: every spot in the middle", tilt * 0), ("Dented wave: spots move where it leans", tilt)]):
    ax = bare(f.add_axes([i * .51, 0, .49, .9]), t); ax.set_xlim(-.55, 5.1); ax.set_ylim(-.95, 3.5); y = np.concatenate([[0], np.cumsum(s[j][1:] * np.diff(xs))]); y = y - y.mean() + 2.9
    for k in (0, .28): ax.plot(xs, y + k, color=RED if i else BLUE, lw=1.5)
    for k in range(5):
        m = k + .5; yy = 1.9; ax.add_patch(Ellipse((m, yy), .94, .2, fc=FILL, ec=INK, lw=1)); x = m + s[k] * 1.55
        ax.fill([m - .44, m + .44, x], [yy - .04, yy - .04, .35], color=GOLD, alpha=.35, lw=0); ax.plot(x, .35, "o", ms=5, color=INK); ax.plot([m, m], [.24, .46], color=MUTE, lw=1)
        label(ax, m, -.12, ["0", "0.2″", "0.4″", "0", "−0.3″"][k] if i else "0", ha="center", fontsize=8)
        if k: ax.plot([k, k], [.2, .55], color=GRID, lw=1)
    ax.plot([0, 5], [.2, .2], color=INK, lw=2); label(ax, 2.5, -.62, "how far each spot has moved", ha="center", color=MUTE, fontsize=8)
    if not i: label(ax, -.12, 3.0, "wave", ha="right", va="center", color=MUTE, fontsize=8, rotation=90); label(ax, -.12, 1.9, "lenses", ha="right", va="center", color=MUTE, fontsize=8, rotation=90); label(ax, -.12, .4, "camera", ha="right", va="center", color=MUTE, fontsize=8, rotation=90)
save(f, "lenslets")
# --- three actuators and two lenses: the columns of the matrix, and the invisible pattern
f = fig(6.5, 1.75)
for i, (t, a) in enumerate([("Poke actuator 1", (1, 0, 0)), ("Poke actuator 2", (0, 1, 0)), ("Poke actuator 3", (0, 0, 1)), ("Raise all three", (1, 1, 1))]):
    ax = bare(f.add_axes([i * .253, 0, .235, .86]), t); ax.set_xlim(-.3, 2.3); ax.set_ylim(-1.15, 1.5); a = np.array(a) * .8
    for k in range(3): ax.add_patch(Rc((k - .09, -.35), .18, .35 + a[k], color=RED if a[k] else MUTE, lw=0)); label(ax, k, -.62, str(k + 1), ha="center", color=MUTE, fontsize=8)
    ax.plot([0, 1, 2], a + .06, color=INK, lw=3)
    for k in range(2): s = round((a[k + 1] - a[k]) / .8); label(ax, k + .5, -1.08, ("+1", "0", "−1")[1 - s], ha="center", color=BLUE, fontsize=10, fontweight="bold")
save(f, "pokes")
# --- the two patterns that the sensor cannot see, and one that it can
f = fig(6.5, 2.2); ch = np.array([(-1)**round((p + q) * 8) for p, q in ao.acts]); xt = np.array([p for p, q in ao.acts])
for i, (t, c) in enumerate([("A lean: seen", xt), ("Everything raised: invisible", ch * 0 + 1), ("Checkerboard: invisible", ch)]):
    h = (c @ ao.bumps).reshape(128, 128); s = ao.slopes(h); print(t, "largest slope", abs(s).max()); ax = bare(f.add_axes([i * .34, 0, .32, .88]), t); ax.imshow(np.where(ao.A, h, np.nan), cmap=diverge, vmin=-1.3, vmax=1.3, extent=[0, 16, 0, 16])
save(f, "blind")
# --- one error, corrected late
def follow(gain, delay, target, noise, a=0.):
    e = []; q = [a] * (delay + 1)
    for x, z in zip(target, noise): e.append(x - q[0]); a += gain * (e[-1] + z); q = q[1:] + [a]
    return np.array(e)
f = fig(6.5, 3.4); n = 41; one = np.full(n, 100.); rng = np.random.default_rng(2); t = np.arange(400); drift = sum(np.cos(2 * np.pi * (t / p + rng.random())) for p in (23, 37, 61, 97)); drift *= 100 / drift.std(); jitter = rng.normal(0, 40, 400)
for i, g in enumerate((.1, .5, 1.)):
    for j, x in enumerate((one, drift)):
        e = follow(g, 1, x, jitter if j else one * 0); ax = f.add_axes([.07 + i * .32, .56 - j * .48, .28, .34]); ax.axhline(0, color=GRID, lw=1); ax.plot(x[:n], color=MUTE, lw=1, ls=(0, (4, 3))); ax.plot(e[:n], "-o", color=RED if g == 1 else BLUE, ms=2, lw=1.3); ax.set_ylim(-270, 270) if j else ax.set_ylim(-130, 130); ax.set_xlim(0, 40)
        if j: ax.set_xlabel("step"); label(ax, 39, -250, f"left over: {e[40:].std():.0f} rms", ha="right", fontsize=8)
        else: ax.set_title(f"gain {g:g}")
        if i: ax.set_yticklabels([])
        elif j == 0: label(ax, 20, 106, "the dent, uncorrected", color=MUTE, fontsize=7.5, ha="center")
        print("gain", g, "sudden" if not j else "drift", np.round(e[:9], 1), e[40:].std())
save(f, "gain-p")
# --- before and after
s, atm, res = ao.run(steps=300); P = np.where(ao.A, atm - atm[ao.A].mean(), np.nan); v = np.nanstd(P) * 2.5
f = fig(6.5, 2.4); full = lambda ph: psf(np.pad(ao.A * np.exp(1j * ph), 192)); a, r = full(atm), full(res); R = np.where(ao.A, res - res[ao.A].mean(), np.nan); print("rms um before, after", np.nanstd(P) * .35, np.nanstd(R) * .35, "strehl", s[-1], [round(x, 3) for x in s[:10, 1]])
for i, (t, d, k) in enumerate([("Before: wave", P, dict(cmap=diverge, vmin=-v, vmax=v)), ("After, same scale", R, dict(cmap=diverge, vmin=-v, vmax=v)), ("Star before", crop(a / a.max(), 30)**.6, dict(cmap=plate)), ("Star after", crop(r / r.max(), 30)**.6, dict(cmap=plate))]): ax = bare(f.add_axes([[0, .185, .38, .565][i], .16, .175, .7]), t); ax.set_anchor("N"); ax.imshow(d, **k)
ax = f.add_axes([.8, .3, .195, .52]); ax.plot(np.arange(60), s[:60, 1], color=BLUE); ax.set_ylim(0, 1); ax.set_xlabel("milliseconds"); ax.set_title("Strehl"); save(f, "aorun")
# --- four settings of the live figure: same method, sensor and mirror reduced to "a smoothed copy of the air, a little old"
from scipy.ndimage import map_coordinates, uniform_filter
air = screen(1024, .125, .15, np.random.default_rng(4)); npx = 64; u = (np.arange(npx) - 31.5) / 32; ux, uy = np.meshgrid(u, u); on = np.hypot(ux, uy) <= 1
def shot(lam, acr, lag, frames=60, wind=10.):
    amp = .5 / lam; sp = 8 / (acr - 1); sm = uniform_filter(air, max(1, round(sp / 2 / .125)), mode="wrap"); g = np.linspace(-4, 4, acr); tot = 0; base = psf(np.pad(on * 1., 96)).max()
    for k in range(frames):
        x0 = 20 + k * .83; y0 = 20 + 3 * (k % 12); look = lambda b, x, y: map_coordinates(b, [y / .125, x / .125], order=1, mode="wrap")
        gx, gy = np.meshgrid(g, g); G = look(sm, gx + x0 - lag * wind, gy + y0); m = map_coordinates(G, [(uy + 1) / 2 * (acr - 1), (ux + 1) / 2 * (acr - 1)], order=1, mode="nearest")
        ph = (look(air, ux * 4 + x0, uy * 4 + y0) - m) * amp; ph -= ph[on].mean(); tot = tot + psf(np.pad(on * np.exp(1j * ph), 96)) / base / frames
    return np.where(on, ph, np.nan), tot
f = fig(6.5, 3.5)
for i, (t, k) in enumerate([("2.2 µm\n16 across, 2 ms late", (2.2, 16, .002)), ("5 actuators across\n", (2.2, 5, .002)), ("20 ms late\n", (2.2, 16, .02)), ("0.5 µm\n", (.5, 16, .002))]):
    ph, I = shot(*k); ax = bare(f.add_axes([i * .253, .47, .235, .42]), t); ax.imshow(ph, cmap=diverge, vmin=-3, vmax=3); ax = bare(f.add_axes([i * .253, 0, .235, .42])); ax.imshow(np.sqrt(crop(I, 24) / I.max()), cmap=plate); label(ax, 1, 44, f"Strehl {I.max():.2f}", va="top", fontsize=8); print("live twin", t.split("\n"), I.max())
save(f, "ao-p")
# --- Strehl against wavelength for a given error in nanometres
f = fig(6.5, 2.7); ax = f.add_axes([.08, .17, .8, .74]); L = np.linspace(.4, 5, 200); ax.axvspan(.4, .7, color=FILL, lw=0); label(ax, .55, .96, "visible", ha="center", va="top", fontsize=8, color=MUTE)
for w, c, y in ((60, VIOLET, .995), (150, BLUE, .94), (300, TEAL, .8)): ax.plot(L, np.exp(-(2 * np.pi * w / 1000 / L)**2), color=c); label(ax, 5.05, np.exp(-(2 * np.pi * w / 5000)**2) + (.02 if w == 60 else -.02), f"{w} nm left", color=c, va="center"); print(w, [round(float(np.exp(-(2 * np.pi * w / 1000 / l)**2)), 3) for l in (.55, 1, 1.6, 2.2)])
ax.set_xlabel("wavelength (µm)"); ax.set_title("Strehl ratio"); ax.set_ylim(0, 1.02); ax.set_xlim(.4, 5); save(f, "aocolor")
# --- which air does the guide star's light cross?
f = fig(6.5, 3.1)
for i, t in enumerate(["Natural star, off to one side", "One laser star", "Several laser stars"]):
    ax = bare(f.add_axes([i * .335, .02, .32, .88]), t); ax.set_xlim(-1.5, 1.5); ax.set_ylim(-.55, 3.4)
    for y, k in ((.55, 5), (1.7, 9)): xx = np.linspace(-1.45, 1.45, 100); ax.plot(xx, y + .05 * np.sin(k * xx) + .04 * np.sin(2.3 * k * xx), color=MUTE, lw=1.2)
    ax.plot([-.6, .6], [0, 0], color=INK, lw=3); ax.fill([-.6, .6, .6, -.6], [0, 0, 3.4, 3.4], color=BLUE, alpha=.15, lw=0)
    if i == 0: ax.fill([-.6, .6, 1.4, .2], [0, 0, 3.4, 3.4], color=RED, alpha=.22, lw=0); label(ax, -1.45, 1.86, "high air", fontsize=8, color=MUTE); label(ax, -1.45, .71, "low air", fontsize=8, color=MUTE); label(ax, 0, -.2, "right air low down,\nwrong air high up", ha="center", va="top", fontsize=8)
    if i == 1: ax.fill([-.6, .6, 0], [0, 0, 2.7], color=GOLD, alpha=.5, lw=0); ax.plot(0, 2.7, "*", color=GOLD, ms=10); label(ax, 0, -.2, "the cone misses the\nouter part of the high air", ha="center", va="top", fontsize=8)
    if i == 2: [(ax.fill([-.6, .6, x], [0, 0, 2.7], color=GOLD, alpha=.28, lw=0), ax.plot(x, 2.7, "*", color=GOLD, ms=9)) for x in (-.75, 0, .75)]; label(ax, 0, -.2, "together the cones\nfill the whole column", ha="center", va="top", fontsize=8)
save(f, "aomodes")
