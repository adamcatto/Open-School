from _c import *
from photons import photon_rate
# --- ladder of angles
f = fig(6.5, 3.5); ax = f.add_axes([0, 0, 1, 1]); bare(ax); ax.set_xlim(4.2, -6.2); ax.set_ylim(0, 1)
ax.plot([3.9, -5.6], [.5, .5], color=INK, lw=1.2)
for e in range(3, -6, -1): ax.plot([e, e], [.485, .515], color=INK, lw=.8)
for e, s in [(np.log10(3600), "1°"), (np.log10(60), "1′"), (0, "1″"), (-3, "1 mas"), (np.log10(1e-6)+.55, "")]:
    if s: ax.plot([e, e], [.47, .53], color=INK, lw=1.8); label(ax, e, .435, s, ha="center", fontweight="bold")
top = [(1865, "Moon", .60), (45, "Jupiter", .60), (.1, "Pluto", .60), (.045, "Betelgeuse's\ndisc", .74), (5e-4, "Sun at\n30 light years", .60), (42e-6, "M87* black\nhole ring", .60)]
for a, s, y in top:
    e = np.log10(a); ax.plot([e, e], [.52, y - .01], color=BLUE, lw=1); ax.plot(e, .5, "o", ms=6, color=BLUE, mec=PAPER, mew=1.2, zorder=5); label(ax, e, y, s, ha="center", va="bottom")
bot = [(60, "human eye", .33), (1.0, "10 cm telescope,\nor any size\nthrough bad air", .33), (.05, "Hubble", .33), (.0085, "39 m ELT\n(1.6 µm: 8.5 mas)", .19), (3e-3, "VLTI\n130 m", .33), (20e-6, "Event Horizon\nTelescope", .33)]
for a, s, y in bot:
    e = np.log10(a); ax.plot([e, e], [.48, y + .01], color=RED, lw=1); ax.plot(e, .5, "D", ms=5, color=RED, mec=PAPER, mew=1.2, zorder=5); label(ax, e, y, s, ha="center", va="top")
label(ax, 4.1, .93, "Things to see (how wide they look)", color=INK, fontweight="bold"); label(ax, 4.1, .03, "Finest detail an instrument can show", fontweight="bold")
ax.plot(4.15, .945, "o", color=BLUE, ms=6, clip_on=False); ax.plot(4.15, .045, "D", color=RED, ms=5, clip_on=False)
for t in ax.texts[-2:]: t.set_x(4.05)
save(f, "angles")
# --- buckets: same field, growing apertures
rng = np.random.default_rng(4); n = 150; f = fig(6.5, 2.05)
xy = rng.uniform(5, n - 5, (420, 2)); m = 12 + 12 * rng.power(3.0, 420); yy, xx = np.mgrid[:n, :n]
base = np.zeros((n, n))
for (x, y), q in zip(xy, m): base += 10**(-.4 * q) * np.exp(-((xx - x)**2 + (yy - y)**2) / 2 / 1.3**2) / (2*np.pi*1.3**2)
for i, (D, s) in enumerate([(.05, "5 cm"), (.25, "25 cm"), (1., "1 m"), (8., "8 m")]):
    r = photon_rate(0, D, throughput=.4) * 10; img = rng.poisson(base * r + photon_rate(26.5, D) * 10)
    ax = bare(f.add_axes([i * .252, 0, .244, .86]), f"{s}:  {photon_rate(18, D, throughput=.4)*10:,.0f} photons");
    sky = photon_rate(26.5, D) * 10; ax.imshow(np.arcsinh((img - sky) / np.sqrt(sky + 1) / 5), cmap=plate, vmin=.12, vmax=[2, 3, 4, 5.5][i])
save(f, "buckets")
# --- magnitude scale
f = fig(6.5, 2.6); ax = f.add_axes([.02, .2, .96, .7]); ax.set_xlim(-28.5, 32.5); ax.set_ylim(0, 1); ax.spines["left"].set_visible(False); ax.set_yticks([])
ax.set_xticks(range(-25, 31, 5)); ax.set_xlabel("apparent magnitude   (smaller is brighter; 5 magnitudes = a factor of 100)")
for x, s, y in [(-26.7, "Sun", .2), (-12.7, "full Moon", .2), (-4.6, "Venus", .45), (0, "Vega", .2), (6, "eye limit", .45), (14, "Pluto", .2), (21.3, "20 cm telescope\nlimit (1 h)", .5), (27.4, "8 m limit\n(1 h)", .2), (31, "Hubble\ndeepest", .55)]:
    ax.plot([x, x], [0, y - .02], color=GRID, lw=1); ax.plot(x, 0, "o", color=BLUE, ms=6, clip_on=False, zorder=4); label(ax, x, y, s, ha="center", va="bottom")
for x in (0, 10, 20, 30):
    label(ax, x, .9, ["$9×10^9$", "$9×10^5$", "88", "0.009"][x // 10], ha="center", fontweight="bold")
label(ax, -3, .9, "photons per second on 1 m² (visible band):", ha="right", color=MUTE)
save(f, "mags")
# --- aperture buys two things
from scipy.ndimage import gaussian_filter
s = m51_sky(260); f = fig(6.5, 3.05); rng = np.random.default_rng(1)
def view(blur, ph): b = gaussian_filter(s, blur) if blur else s; return rng.poisson((b + .004) * ph) / ph
T = [("Few photons, blurred", 6, 12), ("Many photons, blurred", 6, 4e4), ("Many photons, sharp", 0, 4e4)]
for i, (t, b, p) in enumerate(T):
    v = view(b, p); ax = bare(f.add_axes([i * .336, 0, .328, .92]), t); ax.imshow(np.arcsinh(np.clip(v, 0, None) * 12), cmap=plate, vmin=.03, vmax=2.2)
save(f, "twogains")
# --- inverse square: the same light through three frames
f = fig(6.5, 2.5); ax = bare(f.add_axes([0, 0, 1, 1])); ax.set_aspect("equal"); ax.set_xlim(-.45, 6.55); ax.set_ylim(-1.75, 1.2)
P = lambda d, u, v: (1.75 * d + .3 * u * d, .28 * v * d + .08 * u * d)        # a frame at distance d; u, v run from -1 to 1
for u in (-1, 1):
    for v in (-1, 1): x, y = P(3, u, v); ax.plot([0, x], [0, y], color=GOLD, lw=.9, zorder=1)
for d in (1, 2, 3):
    c = np.array([P(d, u, v) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); ax.fill(*c.T, color=PAPER, alpha=.8, zorder=d + 1, lw=0); ax.fill(*c.T, fc="none", ec=INK, lw=1.1, zorder=d + 1)
    e = np.linspace(-1, 1, d + 1); q = np.array([P(d, u, v) for u, v in ((e[0], e[0]), (e[1], e[0]), (e[1], e[1]), (e[0], e[1]))]); ax.fill(*q.T, color=BLUE, zorder=d + 1, lw=0)
    for t in e[1:-1]:
        for A, B in ((P(d, t, -1), P(d, t, 1)), (P(d, -1, t), P(d, 1, t))): ax.plot([A[0], B[0]], [A[1], B[1]], color=MUTE, lw=.7, zorder=d + 1)
    label(ax, 1.75 * d, -1.7, ["distance 1:\nall in one pupil", "distance 2:\none pupil gets 1/4", "distance 3:\none pupil gets 1/9"][d - 1], ha="center", va="bottom", fontsize=8.5, zorder=9, bbox=dict(fc=PAPER, ec="none", pad=1))
ax.plot(0, 0, "o", color=GOLD, ms=11, zorder=5); label(ax, 0, .24, "star", ha="center")
save(f, "spread")
# --- two directions reach an opening: the gap at its far edge
f = fig(6.5, 2.7)
for i, (D, ttl) in enumerate([(.9, "Narrow opening: the gap is a quarter of a wave"), (3.6, "Four times wider: the gap is a whole wave")]):
    ax = bare(f.add_axes([i * .51, 0, .49, .91]), ttl); ax.set_aspect("equal"); ax.set_xlim(-2.45, 2.75); ax.set_ylim(-1.0, 3.45); lam = .8; t = lam / 3.6; x0 = -D / 2
    ax.plot([-2.4, x0], [0, 0], color=INK, lw=4, solid_capstyle="butt"); ax.plot([-x0, 2.4], [0, 0], color=INK, lw=4, solid_capstyle="butt")
    for k in range(4):
        w = 1.8 if k == 0 else 1.1; ax.plot([x0, -x0], [k * lam] * 2, color=BLUE, lw=w); ax.plot([x0, -x0], [k * lam, k * lam + D * t], color=RED, lw=w)
    ax.annotate("", (-x0 + .12, D * t + .02), (-x0 + .12, -.02), arrowprops=dict(arrowstyle="-", color=INK, lw=1.4)); label(ax, -x0 + .2, D * t / 2 + (.12 if i == 0 else 0), "gap = Dθ", va="center", fontweight="bold")
    arrow(ax, (x0, -.33), (-x0, -.33), arrowstyle="<|-|>"); label(ax, 0, -.45, "opening D", ha="center", va="top")
    if i == 0: arrow(ax, (-.75, lam), (-.75, 2 * lam), arrowstyle="<|-|>"); label(ax, -.85, 1.5 * lam, "one wavelength", ha="right", va="center")
save(f, "tilt")
# --- what the eyepiece shows: model of Jupiter, blurred by the opening and the eye
def jupiter(M, n=420, half=240.):
    """Model planet 45 arcsec wide, magnified M times. Coordinates are arcminutes as the eye sees them."""
    y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j] * half; R = 22.5 * M / 60; u, v = x / R, y / R / .935; r2 = u**2 + v**2
    b = .80 + sum(a * np.exp(-((v - c + .02 * np.sin(9 * u + 40 * c) + .008 * np.sin(31 * u + 9 * c)) / w)**2) for c, w, a in ((.17, .085, -.42), (-.2, .10, -.36), (.45, .04, -.2), (-.5, .045, -.18), (.8, .16, -.25), (-.82, .16, -.25)))
    b -= .28 * np.exp(-((u - .32) / .13)**2 - ((v + .36) / .065)**2)
    if R < 1: g = 0 * r2; g[n//2-1:n//2+1, n//2-1:n//2+1] = 3 * (np.pi * R**2 / 4 / (2 * half / n)**2)**.25; return g      # smaller than a pixel
    edge = np.clip((1 - np.sqrt(r2)) * R / (2 * half / n) + .5, 0, 1); return b * np.sqrt(np.clip(1 - .75 * r2, 0, 1)) * edge
def eyepiece(D, M):
    d = min(D, 7. * M); s = np.hypot(1.03 * 550e-6 / d * 206265 * M / 60, 1.) / 2.355 / (480 / 420)
    return gaussian_filter(jupiter(M), s) * min(1, d / M / 7)**.5
f = fig(6.5, 1.98)
for i, (D, M, s) in enumerate([(7, 1, "Bare eye"), (60, 600, "60 mm at 600×"), (60, 100, "60 mm at 100×"), (200, 200, "200 mm at 200×")]):
    ax = bare(f.add_axes([i * .252, 0, .244, .86]), s); ax.imshow(eyepiece(D, M), cmap="gray", vmin=0, vmax=.62)
save(f, "magnify-p")
# --- a bare card mixes directions, a telescope sorts them
f = fig(6.5, 2.7)
for i, ttl in enumerate(["A bare card: every spot gets both stars", "A telescope: one spot for each star"]):
    ax = bare(f.add_axes([i * .51, 0, .49, .91]), ttl); ax.set_xlim(-2.5, 2.5); ax.set_ylim(-.55, 3.6); t = .22; top = 3.4; yl = 1.75
    for h in np.linspace(-1.5, 1.5, 6):
        for c, s, X in ((BLUE, 0, -.55), (RED, t, .55)):
            if i == 0: ax.plot([h + s * top, h], [top, 0], color=c, lw=1.1)
            else: ax.plot([h + s * (top - yl), h, -.38 * np.sign(s)], [top, yl, 0], color=c, lw=1.1)
    ax.plot([-2, 2], [-.05, -.05], color=INK, lw=3); label(ax, 0, -.18, "card" if i == 0 else "card, or detector", ha="center", va="top")
    if i: ax.add_patch(plt.Rectangle((-1.85, yl - .17), 3.7, .34, fc=FILL, ec=INK, lw=1, zorder=5)); label(ax, 0, yl, "lens or mirror", ha="center", va="center", zorder=6); ax.plot(0, 0, "o", color=BLUE, ms=6, zorder=6); ax.plot(-.38, 0, "o", color=RED, ms=6, zorder=6)
save(f, "sort")
