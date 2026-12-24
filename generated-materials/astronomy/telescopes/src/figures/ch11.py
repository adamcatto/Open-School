from _c import *
from scipy.ndimage import gaussian_filter
# --- M51 in six bands from archive data
f = fig(6.5, 4.75); B = [("xray", "X-ray, 0.4–7 keV  (Chandra)", 1.6), ("fuv", "Far ultraviolet, 0.15 µm  (GALEX)", 0), ("g", "Green, 0.48 µm  (Pan-STARRS)", 0), ("i", "Near infrared, 0.75 µm  (Pan-STARRS)", 0), ("w1", "Infrared, 3.4 µm  (WISE)", 0), ("w3", "Infrared, 12 µm  (WISE)", 0)]
for i, (k, t, g) in enumerate(B): a = m51(k); a = gaussian_filter(a, g) if g else a; s = stretch(a, 45 if k != "xray" else 30, 99.6 if k != "xray" else 99.8, 14); ax = bare(f.add_axes([(i % 3) * .336, .5 - (i // 3) * .5, .328, .46]), t); ax.title.set_fontsize(7.8); ax.imshow(s(a)[60:660, 60:660][::1, ::1], cmap=glow)
save(f, "m51bands", dpi=170)
# --- which glow belongs to which temperature
f = fig(6.5, 2.9); ax = f.add_axes([.02, .2, .96, .6]); L = np.logspace(-10.2, -1.6, 1500)
for T, t, c in ((1e7, "gas at\n10 million K", VIOLET), (5800, "the Sun\n5,800 K", GOLD), (310, "you\n310 K", RED), (20, "cold dust\n20 K", TEAL), (2.7, "afterglow\n2.7 K", BLUE)):
    u = 1.4388e-2 / L / T; B = np.where(u < 600, 1 / L**5 / np.expm1(np.clip(u, 0, 600)), 0); B /= B.max(); ax.fill_between(L, B, color=c, alpha=.14, lw=0); ax.plot(L, B, color=c); label(ax, 2.898e-3 / T, 1.05, t, ha="center", fontsize=8)
ax.axvspan(4e-7, 7e-7, color=INK, alpha=.16, lw=0); label(ax, 4.6e-7, -.42, "visible", ha="center", fontsize=8)
for x, t in ((1e-9, "X-ray"), (6e-8, "ultraviolet"), (1.2e-5, "infrared"), (1.1e-3, "sub-mm"), (1.3e-2, "radio")): label(ax, x, -.42, t, ha="center", fontsize=8, color=MUTE)
ax.set_xscale("log"); ax.set_xlim(L[0], L[-1]); ax.set_ylim(0, 1.32); ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_xticks([1e-9, 1e-6, 1e-3], ["1 nm", "1 µm", "1 mm"]); ax.minorticks_off(); f.text(.02, .93, "Light given off at each wavelength (each curve scaled to the same height)", fontsize=9.5, fontweight="bold", color=INK); save(f, "warmth")
# --- M51 through the beam of one dish, at 21 cm: the green picture stands in for the sky
a = np.clip(m51("g"), 0, None); a = np.clip(a - np.percentile(a, 20), 0, np.percentile(a, 99.7)); px = 11.5 * 60 / 720; f = fig(6.5, 2.45)
for i, (t, w) in enumerate((("The galaxy", 0), ("10 km: beam 5″", 5.4), ("1 km: beam 54″", 54), ("100 m: beam 9′", 540))):
    b = gaussian_filter(np.pad(a, 720), w / px / 2.355)[720:1440, 720:1440] if w else a; ax = bare(f.add_axes([i * .252, .02, .244, .84]), t); ax.imshow(b[::2, ::2], cmap=glow, vmin=0, vmax=np.percentile(b, 99.8))
    if w > 20: ax.add_patch(plt.Circle((180, 180), w / px / 4, fill=False, color="#ffffff", lw=1, ls=(0, (4, 3))))
save(f, "beams", dpi=170)
# --- Ruze + dish
f = fig(6.5, 2.7); ax = f.add_axes([.08, .18, .9, .73]); lam = np.logspace(-.7, 2.5, 300)
for D, e, c, t in ((305, 2.2, TEAL, "Arecibo, 305 m\nerror 2.2 mm"), (100, .23, BLUE, "Green Bank, 100 m\nerror 0.23 mm"), (12, .025, RED, "ALMA dish, 12 m\nerror 0.025 mm")):
    G = (np.pi * D * 1e3 / lam)**2 * np.exp(-(4 * np.pi * e / lam)**2); ax.loglog(lam, G, color=c); ax.loglog(lam, (np.pi * D * 1e3 / lam)**2, color=c, lw=.9, ls=(0, (4, 3))); label(ax, {305: 13, 100: 1.05, 12: .215}[D], {305: 3e5, 100: 3e5, 12: 3e7}[D], t, fontsize=8)
ax.set_ylim(1e4, 6e10); ax.set_xlim(.2, 300); ax.set_xticks([1, 10, 100], ["1 mm", "1 cm", "10 cm"]); ax.set_xlabel("wavelength"); ax.set_title("Gain (dashed: a dish with no surface error)"); save(f, "radio")
# --- a weak source comes out of the hiss
rng = np.random.default_rng(3); n = 220; x = np.linspace(-6, 6, n); sig = 1e-3 * np.exp(-x**2 / 2); f = fig(6.5, 2.3)
for i, (N, t) in enumerate(((1e6, "1 second"), (1e8, "100 seconds"), (1e10, "3 hours"))): ax = f.add_axes([.07 + i * .32, .2, .28, .64]); ax.plot(x, 25e3 * (sig + rng.normal(0, 1 / np.sqrt(N), n)), color=BLUE, lw=.9); ax.set_title(t, fontweight="normal"); ax.set_xlim(-6, 6); ax.set_xticks([]); ax.set_xlabel("place on the sky"); ax.set_ylim(*((-90, 90), (-20, 45), (-20, 45))[i]); i and ax.set_yticks([0, 20, 40]); i or ax.set_ylabel("millikelvin")
save(f, "hiss")
# --- grazing incidence
f = fig(6.5, 2.6); ax = bare(f.add_axes([0, 0, .56, .9]), "X-rays meeting gold (angles enlarged)"); ax.set_xlim(-4.2, 4.2); ax.set_ylim(-2.6, 3); ax.fill_between([-4.2, 4.2], -2.6, 0, color=GOLD, alpha=.16, lw=0); ax.axhline(0, color=GOLD, lw=1.6)
for th, c in ((50, VIOLET), (32, TEAL), (14, RED)):
    a1 = np.radians(th); R = min(4.1 / np.cos(a1), 2.75 / np.sin(a1)); arrow(ax, (-R * np.cos(a1), R * np.sin(a1)), (0, 0), color=c, lw=1.6); q = np.cos(a1) / np.cos(np.radians(32))
    if q > 1: arrow(ax, (0, 0), (R * np.cos(a1), R * np.sin(a1)), color=c, lw=1.6)
    else: a2 = np.arccos(q); arrow(ax, (0, 0), (4 * np.cos(a2) if a2 < .3 else 2.9 * np.cos(a2), -(0 if a2 < .3 else 2.9) * np.sin(a2) - .04), color=c, lw=1.6)
label(ax, -2.9, -1.5, "steep: enters, and\nbends upwards a little", fontsize=8); label(ax, 1.9, -.42, "critical angle", fontsize=8); label(ax, 1.5, 1.25, "shallow: bounces off", fontsize=8); label(ax, -4, -2.3, "gold", fontsize=8.5)
ax = f.add_axes([.65, .19, .34, .7]); th = np.linspace(.05, 4.5, 300); from numpy import sqrt
for E, c in ((1., BLUE), (6., RED)):                                          # Fresnel, gold: optical constants near 1 and 6 keV
    d, b = {1.: (2.10e-3, 1.03e-3), 6.: (8.5e-5, 1.40e-5)}[E]; nn = 1 - d + 1j * b; s = np.sin(np.radians(th)); q = sqrt(nn**2 - np.cos(np.radians(th))**2); ax.plot(th, 100 * abs((s - q) / (s + q))**2, color=c); x = np.degrees(np.sqrt(2 * d)); ax.axvline(x, color=c, lw=.8, ls=(0, (4, 3)))
label(ax, 1.9, 68, "1 keV"); label(ax, .85, 30, "6 keV"); ax.set_ylim(0, 100); ax.set_xlim(0, 4.5); ax.set_xlabel("grazing angle (degrees)"); ax.set_title("Reflected by gold (%)"); save(f, "skip")
# --- Wolter telescope
f = fig(6.5, 2.7); ax = bare(f.add_axes([0, 0, .7, 1])); ax.set_xlim(-1.9, 10.4); ax.set_ylim(-1.5, 1.35); fo = 10.
def shell(r0):
    al = np.arctan(r0 / fo) / 4; x = np.array([-1.0, 0, 1.0]); r = np.array([r0 + np.tan(al), r0, r0 - np.tan(3 * al)])       # drawn as straight cones
    for s in (1, -1):
        ax.plot(x[:2], s * r[:2], color=BLUE, lw=2.4); ax.plot(x[1:], s * r[1:], color=TEAL, lw=2.4)
        a = r0 + .5 * np.tan(al); h = (-.5, a); m2 = .45; r2 = r0 - m2 * np.tan(3 * al); ax.plot([-1.9, h[0], m2, fo], [s * a, s * a, s * r2, 0], color=RED, lw=1)
for r in (1.15, .85, .6): shell(r)
label(ax, -1.6, -1.42, "paraboloid", fontsize=8); label(ax, .35, -1.33, "hyperboloid", fontsize=8); label(ax, 10, .13, "focus", ha="right"); label(ax, 4.6, -1.05, "angles enlarged about 5 times", color=MUTE, fontsize=8)
ax = bare(f.add_axes([.72, .06, .27, .8]), "Seen by the X-rays"); ax.set_aspect("equal"); ax.set_xlim(-.66, .66); ax.set_ylim(-.66, .66)
for D, g in ((1.23, .854), (.99, .688), (.87, .607), (.65, .451)): w = .84 * np.sin(np.radians(g)); ax.add_patch(plt.matplotlib.patches.Annulus((0, 0), D / 2, w, color=BLUE, lw=0))
label(ax, 0, 0, "four rings\ncatch light", ha="center", va="center", fontsize=8); save(f, "wolter")
# --- one row of a mask and the shadows of two stars
op = [1, 1, 1, 0, 1, 0, 0]; f = fig(6.5, 2.3); ax = bare(f.add_axes([0, 0, 1, 1])); ax.set_xlim(-3.2, 17.4); ax.set_ylim(-1.5, 3.9)
for sh, c, x0, t in ((0, BLUE, 0, "star A, straight above"), (2, RED, 10.2, "star B, to the left")):
    for i in range(7):                                                                    # cell i is lit through hole i - sh
        on = op[(i - sh) % 7]; top = sh * 3.3 / 2
        if on: ax.fill([x0 + i - top, x0 + i + 1 - top, x0 + i + 1, x0 + i], [3.3, 3.3, 0, 0], color=c, alpha=.18, lw=0)
        ax.add_patch(plt.Rectangle((x0 + i, -.45), 1, .45, facecolor=c if on else PAPER, edgecolor=INK, lw=.7)); label(ax, x0 + i + .5, -1, "15" if on else "5", ha="center", fontsize=8)
        ax.add_patch(plt.Rectangle((x0 + i - sh, 1.9), 1, .2, facecolor=PAPER if on else GOLD, edgecolor=INK, lw=.7, zorder=3))
    label(ax, x0 + 3.5 - sh * 1.6, 3.45, t, ha="center")
label(ax, -3.1, 1.85, "mask"); label(ax, -3.1, -.35, "detector"); label(ax, -3.1, -1, "photons"); save(f, "sevencells")
# --- coded mask
import coded_mask as cm
f = fig(6.5, 2.4)
for i, (t, d) in enumerate([("Mask (dark = open)", cm.mask), ("Shadows on the detector", cm.detector), ("Decoded sky", np.clip(cm.image, 0, None))]): ax = bare(f.add_axes([i * .336, 0, .328, .9]), t); ax.imshow(d, cmap=plate)
save(f, "coded")
# --- the same exposure through one hole and through many (the start of the live figure)
rng = np.random.default_rng(5); p = 53; pin = np.zeros((p, p)); pin[26, 26] = 1; f = fig(6.5, 4.5)
for r, (M, t) in enumerate(((pin, "One hole"), (cm.mask, "1,404 holes"))):
    o = M.mean(); G = M - o / (1 - o) * (1 - M); sh = lambda i, j: np.roll(M, (i, j), (0, 1)); det = rng.poisson(5 * sh(-10, -12) + 2.5 * sh(8, 9) + 40.); im = cm.corr(det, G); out = np.roll(im, (26, 26), (0, 1)); s = np.std(np.delete(out.ravel(), [16 * p + 14, 34 * p + 35]))
    for c, (u, d) in enumerate(((t, M), ("Detector", det), ("Decoded sky", out / s))): ax = bare(f.add_axes([c * .336, .5 - r * .5, .328, .455]), u); ax.imshow(d, cmap=plate, **({"vmin": 0, "vmax": 10} if c == 2 else {}))
    print(t, "S/N", out[16, 14] / s, out[34, 35] / s)
save(f, "codedmask-p")
# --- air shower
rng = np.random.default_rng(6); f = fig(6.5, 2.6); ax = bare(f.add_axes([0, 0, .43, .97])); ax.set_xlim(-3.4, 3.4); ax.set_ylim(0, 10.4)
def br(x, y, a, n):
    if n == 0 or y < 4: return
    L = rng.uniform(.5, .95); x2, y2 = x + L * np.sin(a), y - L * np.cos(a); ax.plot([x, x2], [y, y2], color=BLUE if n % 2 else VIOLET, lw=.4 + n * .14)
    for s in (-1, 1): br(x2, y2, a + s * rng.uniform(.03, .16), n - 1)
ax.plot([0, 0], [10.4, 9.2], color=RED, lw=2); label(ax, .15, 9.9, "gamma ray, 1 TeV"); br(0, 9.2, 0, 8); ax.fill([-.35, .35, 2.9, -2.9], [7, 7, .35, .35], color=BLUE, alpha=.13, lw=0); label(ax, -3.3, 2.2, "Cherenkov\nlight pool,\n250 m wide", fontsize=8); ax.plot([-3.4, 3.4], [.3, .3], color=INK, lw=1)
for x in (-1.6, 0, 1.6): t = np.linspace(-.35, .35, 20); ax.plot(x + t, .55 + t**2, color=INK, lw=2.4)
label(ax, 1.0, 6.2, "shower of electrons\nand positrons", fontsize=8); xx, yy = np.meshgrid(np.linspace(-3, 3, 40), np.linspace(-3, 3, 40)); 
for i, (ang, cx, cy, t) in enumerate([(.6, .9, .7, "camera 1"), (2.2, -.9, .9, "camera 2")]): u = (xx - cx) * np.cos(ang) + (yy - cy) * np.sin(ang); w = -(xx - cx) * np.sin(ang) + (yy - cy) * np.cos(ang); im = rng.poisson(9 * np.exp(-u**2 / 1.3 - w**2 / .16) + .35); ax = bare(f.add_axes([.44 + i * .19, .24, .182, .6]), t); ax.imshow(im * (np.hypot(xx, yy) < 3), cmap=plate, extent=[-3, 3, -3, 3]); r = np.linspace(-4, 4, 2); ax.plot(cx + r * np.cos(ang), cy + r * np.sin(ang), color=RED, lw=1, ls=(0, (4, 3))); ax.set_xlim(-3, 3); ax.set_ylim(-3, 3);
ax = bare(f.add_axes([.82, .24, .182, .6]), "both"); ax.set_aspect("equal"); t = np.linspace(0, 2 * np.pi, 90); ax.plot(3 * np.cos(t), 3 * np.sin(t), color=MUTE, lw=.7)
(a1, x1, y1), (a2, x2, y2) = (.6, .9, .7), (2.2, -.9, .9); k = np.linalg.solve([[np.cos(a1), -np.cos(a2)], [np.sin(a1), -np.sin(a2)]], [x2 - x1, y2 - y1])[0]; X = (x1 + k * np.cos(a1), y1 + k * np.sin(a1))
for a, x, y in ((a1, x1, y1), (a2, x2, y2)): ax.plot([x - 4 * np.cos(a), x + 4 * np.cos(a)], [y - 4 * np.sin(a), y + 4 * np.sin(a)], color=RED, lw=1, ls=(0, (4, 3))); ax.add_patch(plt.matplotlib.patches.Ellipse((x, y), 2.6, .8, angle=np.degrees(a), color=BLUE, alpha=.4, lw=0))
ax.plot(*X, "o", color=RED, ms=5); label(ax, X[0], X[1] - .85, "source", ha="center", fontsize=8); ax.set_xlim(-3.1, 3.1); ax.set_ylim(-3.1, 3.1); save(f, "shower")
# --- thermal glow of the telescope
f = fig(6.5, 2.6); ax = f.add_axes([.09, .18, .88, .72]); L = np.logspace(-.3, 1.6, 300); h, c, k = 6.626e-34, 2.998e8, 1.381e-23; Bq = lambda T, e: e * 2 * c / (L * 1e-6)**4 / (np.exp(np.clip(h * c / (L * 1e-6) / k / T, 0, 600)) - 1) * 1e-6 / 4.25e10
zod = 46 * (L / .5)**-.9 + Bq(265, 9e-8)        # scattered sunlight + dust glow, dark direction
for T, e, cc, t in ((280, .1, RED, "ground, 280 K"), (290, .05, VIOLET, "Hubble, 290 K"), (45, .05, BLUE, "JWST, 45 K")): ax.loglog(L, Bq(T, e), color=cc)
ax.loglog(L, zod, color=MUTE, lw=1.4, ls=(0, (5, 3))); label(ax, 2.5, 3e6, "mirrors at room temperature:\nHubble, or any on the ground", ha="right"); label(ax, 17, .3, "JWST mirrors\nat 45 K"); label(ax, .53, 130, "natural glow, in space"); ax.set_ylim(1e-3, 1e10); ax.set_xlim(.5, 40); ax.set_xticks([1, 10], ["1", "10"]); ax.set_xlabel("wavelength (µm)"); ax.set_title("Background (photons / s / m² / µm / arcsec²)"); save(f, "thermal")
