from _c import *
# --- refraction by slowing wavefronts
f = fig(6.5, 2.5); ax = bare(f.add_axes([0, 0, .55, 1])); ax.set_aspect("equal"); ax.set_xlim(-3, 3); ax.set_ylim(-2.1, 2.1)
ax.add_patch(plt.Rectangle((-3, -2.1), 6, 2.1, color=FILL, lw=0)); a1 = np.radians(45); a2 = np.arcsin(np.sin(a1) / 1.5)
d1 = np.array([np.sin(a1), -np.cos(a1)]); d2 = np.array([np.sin(a2), -np.cos(a2)])
for k in np.arange(-7, 8):
    x0 = k * .62                                        # where this crest meets the surface
    for d, up in ((d1, 1), (d2, -1)):
        t = np.array([-d[1], d[0]]) * up; t = t if t[1] * up > 0 else -t; L = np.linspace(0, 9, 200)
        x, y = x0 + L * t[0], L * t[1]; ok = (np.abs(x) < 2.99) & (np.abs(y) < 2.09); ax.plot(x[ok], y[ok], color=BLUE, lw=1.1)
ax.axhline(0, color=INK, lw=1); p = -d1 * 2.7
arrow(ax, p, (0, 0), color=RED, lw=1.8, mutation_scale=11); arrow(ax, (0, 0), d2 * 2.2, color=RED, lw=1.8, mutation_scale=11); ax.plot([0, 0], [-2, 2], color=MUTE, lw=.8, ls=(0, (5, 4)))
label(ax, -.45, .95, "$θ_1$", fontsize=10, bbox=dict(fc=PAPER, ec="none", pad=1)); label(ax, .12, -1.15, "$θ_2$", fontsize=10, bbox=dict(fc=FILL, ec="none", pad=1))
label(ax, 1.5, 1.8, "air: light at speed c", bbox=dict(fc=PAPER, ec="none", pad=1.5)); label(ax, 1.2, -1.95, "glass: speed c / 1.5", bbox=dict(fc=FILL, ec="none", pad=1.5))
ax = bare(f.add_axes([.6, 0, .4, 1])); ax.set_aspect("equal"); ax.set_xlim(-1.75, 2.7); ax.set_ylim(-1.5, 1.5)
y = np.linspace(-1, 1, 60); w = .32 * (1 - y**2); ax.fill(np.r_[-w, w[::-1]], np.r_[y, y[::-1]], color=FILL, ec=INK, lw=1)
for h in np.linspace(-.85, .85, 7):
    q = .32 * (1 - h * h); ax.plot([-1.7, -q], [h, h], color=RED, lw=1.1); ax.plot([-q, q, 2.2], [h, h * .97, 0], color=RED, lw=1.1)
for r in (.5, .9, 1.3, 1.7): t = np.radians(np.linspace(180 - 22, 180 + 22, 40)); ax.plot(2.2 + r * np.cos(t), r * np.sin(t), color=BLUE, lw=1)
for x in (-1.5, -1.15, -.8): ax.plot([x, x], [-1, 1], color=BLUE, lw=1)
label(ax, 0, 1.15, "a lens delays the middle most,\nso flat crests become curved", ha="center"); label(ax, 2.25, -.3, "focus", ha="center")
save(f, "refraction")
# --- parabola as equal-path curve
f = fig(6.5, 2.7)
for i, (ttl, K) in enumerate([("Paraboloid: all paths equal, one focus", -1), ("Sphere: edge rays cross too soon", 0)]):
    ax = bare(f.add_axes([i * .51, 0, .49, .92]), ttl); ax.set_aspect("equal"); F = 1.3; R = 2 * F; x = np.linspace(-1.5, 1.5, 200)
    z = lambda s: s**2 / (R * (1 + np.sqrt(1 - (1 + K) * s**2 / R**2)))
    ax.plot(x, z(x), color=INK, lw=2.2); ax.set_xlim(-1.75, 1.75); ax.set_ylim(-.12, 2.05)
    for h in np.linspace(-1.4, 1.4, 9):
        zz = z(h); n = np.array([h, (1 + K) * zz - R]); n /= np.hypot(*n); d = np.array([0, -1.]); o = d - 2 * (d @ n) * n
        t = (F - zz) / o[1] * (1.13 if K == 0 else 1); ax.plot([h, h], [1.95, zz], color=BLUE, lw=1); ax.plot([h, h + t * o[0]], [zz, zz + t * o[1]], color=RED, lw=1)
    if K == -1: ax.plot(0, F, "o", color=INK, ms=5); label(ax, .1, F + .1, "focus"); ax.plot([-1.6, 1.6], [1.8, 1.8], color=MUTE, lw=.8, ls=(0, (5, 4))); label(ax, 1.62, 1.86, "a flat wave crest", ha="right", color=MUTE, fontsize=8, bbox=dict(fc=PAPER, ec="none", pad=1))
save(f, "fermat")
# --- plate scale
f = fig(6.5, 2.0); ax = bare(f.add_axes([0, 0, 1, 1])); ax.set_xlim(-3.2, 5.4); ax.set_ylim(-1.35, 1.35); y = np.linspace(-1, 1, 50); w = .16 * (1 - y**2)
ax.fill(np.r_[-w, w[::-1]], np.r_[y, y[::-1]], color=FILL, ec=INK, lw=1); fl, t = 4., .17
for h in (-.85, 0, .85):
    line(ax, [-3, 0, fl], [h, h, 0], BLUE, 1.2); line(ax, [-3, 0, fl], [h + 3 * t, h, -fl * t], RED, 1.2)
ax.plot([fl, fl], [-1.1, .5], color=INK, lw=2); ax.plot(fl, 0, "o", color=BLUE, ms=6); ax.plot(fl, -fl * t, "o", color=RED, ms=6)
arrow(ax, (.1, -1.22), (fl, -1.22), arrowstyle="<|-|>"); label(ax, 2, -1.17, "focal length f", ha="center", va="bottom"); arrow(ax, (fl + .25, 0), (fl + .25, -fl * t), arrowstyle="<|-|>"); label(ax, fl + .33, -.35, "s = f θ", va="center", fontweight="bold")
label(ax, -1.45, 1.17, "from star 2", color=RED); label(ax, -3, -1.03, "from star 1, straight ahead", color=BLUE); label(ax, -1.25, .06, "θ", fontsize=11); label(ax, fl, .58, "detector", ha="center")
save(f, "platescale")
# --- two-lens telescope at three eyepieces
f = fig(6.5, 3.5)
for i, (fo, fe) in enumerate([(5., 1.6), (5., .8), (5., .4)]):
    ax = bare(f.add_axes([0, .68 - i * .33, 1, .31])); ax.set_xlim(-1.8, 10.6); ax.set_ylim(-1.1, 1.1); t = .05; D = .8
    for x, h, w0 in ((0, D + .1, .1), (fo + fe, .62, .08)): y = np.linspace(-h, h, 40); w = w0 * (1 - (y / h)**2); ax.fill(np.r_[x - w, x + w[::-1]], np.r_[y, y[::-1]], color=FILL, ec=INK, lw=1)
    ep = fe * (fo + fe) / fo
    for h in (-D, 0, D):
        for th, c in ((0, BLUE), (-t, RED)):
            yf = th * fo; ye = h + (yf - h) / fo * (fo + fe); sl = (yf - h) / fo - ye / fe; X = fo + fe + 1.35; ax.plot([-1.7, 0, fo + fe, X], [h - 1.7 * th, h, ye, ye + sl * (X - fo - fe)], color=c, lw=1)
    label(ax, 10.6, .3, f"$f_e$ = {fe:g}:  magnifies {fo/fe:.1f}×", ha="right", fontweight="bold"); label(ax, 10.6, -.1, f"exit beam {2*D*fe/fo:.2f} wide", ha="right", color=MUTE)
save(f, "telescope-p")
# --- the Plough on a card behind an opening, with and without a lens (lengths in mm)
STARS = [(165.93, 61.75, 1.79), (165.46, 56.38, 2.37), (178.46, 53.69, 2.44), (183.86, 57.03, 3.31), (193.51, 55.96, 1.77), (200.98, 54.93, 2.23), (206.89, 49.31, 1.86)]   # right ascension and declination in degrees, magnitude
def plough():
    a, d, m = np.array(STARS).T; a, d = np.radians(a), np.radians(d); a0, d0 = np.radians(186.5), np.radians(56.)
    q = np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(a - a0)
    return -np.cos(d) * np.sin(a - a0) / q, (np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(a - a0)) / q, 10**(-.4 * m)
def card(width, lens, half=False, d=100., F=100., n=301, size=64.):
    g = np.linspace(-size / 2, size / 2, n); x, y = np.meshgrid(g, g); I = np.zeros((n, n)); k = 1 - d / F if lens else 1.
    for tx, ty, b in zip(*plough()):
        r = max(width / 2 * abs(k), .85); u, v = x + d * tx, y + d * ty; ok = np.hypot(u, v) <= r
        if half and width / 2 * abs(k) > .85: ok &= v * np.sign(k) <= 0
        I += ok * b / max(ok.sum(), 1)
    return I
f = fig(6.5, 3.35)
for i, (ttl, w, lens, half, note) in enumerate([("Wide hole, no lens", 30, 0, 0, "light: 100%"), ("Tiny hole, no lens", 3, 0, 0, "light: 1%"), ("Lens", 30, 1, 0, "light: 100%"), ("Lens, upper half covered", 30, 1, 1, "light: 50%")]):
    ax = bare(f.add_axes([i * .253, .53, .241, .41]), ttl); ax.set_xlim(-52, 106); ax.set_ylim(-34, 34); h = np.linspace(-w / 2, w / 2, 5 if w > 9 else 2)
    if half: h = h[h <= 0]
    for t, c in ((.12, RED), (-.12, BLUE)):
        for q in h: line(ax, [-48, 0, 100], [q + 48 * t, q, (0 if lens else q) - 100 * t], c, .9)
    for s in (1, -1): line(ax, [0, 0], [s * w / 2, s * 33], INK, 2.4)
    if half: line(ax, [0, 0], [0, 33], INK, 2.4)
    line(ax, [100, 100], [-32, 32], INK, 1.6)
    if lens: y = np.linspace(-15, 15, 40); q = 4.5 * (1 - (y / 15)**2); ax.fill(np.r_[-q, q[::-1]], np.r_[y, y[::-1]], color=FILL, ec=INK, lw=1, zorder=3, alpha=.9)
    if i == 0: label(ax, 95, 34, "card", ha="right", va="top", fontsize=8); label(ax, -50, 34, "opening", va="top", fontsize=8)
    a = f.add_axes([i * .253, .07, .241, .43]); a.imshow(card(w, lens, half)**.6, cmap=plate, interpolation="bilinear"); bare(a)
    for s in a.spines.values(): s.set_visible(True); s.set_color(MUTE)
    a.set_xlabel(note, fontsize=8.5, labelpad=4)
save(f, "image-p")
# --- crests from a lamp look flatter the further you go
f = fig(6.5, 1.75)
for i, (d, ttl) in enumerate([(1., "Lamp close by"), (4., "Four times as far"), (1e6, "A star")]):
    ax = bare(f.add_axes([i * .34, 0, .32, .88]), ttl); ax.set_aspect("equal"); ax.set_xlim(-1.75, 1.25); ax.set_ylim(-.75, .75); y = np.linspace(-.72, .72, 100)
    for k in np.arange(-10, 6) * .25:
        r = d + k - .05
        if r <= .05 or k > .4: continue
        q = np.sqrt(np.clip(r * r - y * y, 0, None)); x = np.where(r > abs(y), q - d, np.nan); ok = (x < .4) & (x > -1.72); ax.plot(np.where(ok, x, np.nan), y, color=BLUE, lw=1.1)
    if i == 0: ax.plot(-1, 0, "o", color=GOLD, ms=7)
    ax.plot([.55, .55], [-.6, .6], color=INK, lw=3); label(ax, .66, 0, "opening", va="center")
save(f, "flat")
# --- which way is quickest from a lamp in air to a point in glass? (cm, ps)
def way(x, n=1.5, a=10., b=10., L=15.35): return (np.hypot(x, a) + n * np.hypot(L - x, b)) / .0299792
f = fig(6.5, 2.75); ax = bare(f.add_axes([0, 0, .47, 1])); ax.set_aspect("equal"); ax.set_xlim(-2.5, 19.5); ax.set_ylim(-11.8, 11.8); ax.add_patch(plt.Rectangle((-2.5, -11.8), 22, 11.8, color=FILL, lw=0)); ax.axhline(0, color=INK, lw=1)
for x, c, t in ((2., MUTE, "1"), (7.675, BLUE, "2"), (10., RED, "3"), (15.35, MUTE, "4")): line(ax, [0, x, 15.35], [10, 0, -10], c, 2.2 if t == "3" else 1.3); label(ax, x + (.35 if t != "4" else .4), .35, t, color=c, fontweight="bold")
ax.plot(0, 10, "o", color=GOLD, ms=8); ax.plot(15.35, -10, "o", color=INK, ms=6); label(ax, 1, 10.2, "lamp", va="center"); label(ax, 14.6, -10.6, "target", ha="right", va="center"); label(ax, 19.2, 8.3, "air", ha="right"); label(ax, -2, -11, "glass, n = 1.5")
ax = f.add_axes([.58, .17, .42, .74]); x = np.linspace(0, 15.35, 200); ax.plot(x, way(x), color=INK, lw=1.4)
for q, c, t in ((2., MUTE, "1"), (7.675, BLUE, "2"), (10., RED, "3"), (15.35, MUTE, "4")): ax.plot(q, way(q), "o", color=c, ms=6); label(ax, q + (0 if t != "4" else -.6), way(q) + 7, t, color=c, ha="center", fontweight="bold")
ax.set_xlabel("place where the light enters the glass (cm)"); ax.set_ylabel("time taken (ps)"); ax.set_ylim(1020, 1190); label(ax, 10, 1027, "quickest: 1,039 ps", ha="center", color=RED)
save(f, "quickest-p")
# --- a lens evens out the times: flat face to the star, exact shape for one focus
f = fig(6.5, 2.35); ax = bare(f.add_axes([0, 0, .56, 1])); ax.set_aspect("equal"); ax.set_xlim(-.75, 3.25); ax.set_ylim(-1.25, 1.25); F, n = 3., 1.5; T = np.hypot(F, 1)
def thick(h):
    lo, hi = 0., 1.
    for _ in range(50): m = (lo + hi) / 2; lo, hi = (m, hi) if n * m + np.hypot(F - m, h) < T else (lo, m)
    return lo
y = np.linspace(-1, 1, 81); t = np.array([thick(h) for h in y]); ax.fill(np.r_[0 * y, t[::-1]], np.r_[y, y[::-1]], color=FILL, ec=INK, lw=1); H = [.96, .5, 0, -.5, -.96]
for h, c in zip(H, (RED, GOLD, BLUE, GOLD, RED)): line(ax, [-.7, thick(h), F], [h, h, 0], c, 1.5)
line(ax, [-.45, -.45], [-1, 1], MUTE, 1); label(ax, -.45, 1.07, "flat crest", ha="center", color=MUTE); label(ax, F, -.2, "focus", ha="center"); ax.plot(F, 0, "o", color=INK, ms=5, zorder=5)
ax = f.add_axes([.69, .17, .31, .7])
for i, (h, c, l) in enumerate(((.96, RED, "near the edge"), (.5, GOLD, "half way"), (0, BLUE, "through the middle"))):
    g = n * thick(h); ax.barh(-i, g, .55, color=c); ax.barh(-i, T - g, .55, left=g, color=c, alpha=.3); label(ax, -.06, -i, l, ha="right", va="center")
for s in ("left", "bottom"): ax.spines[s].set_visible(False)
ax.set_yticks([]); ax.set_xticks([]); ax.axvline(T, color=INK, lw=1, ls=(0, (4, 3))); ax.set_xlim(0, T * 1.02); ax.set_title("Time from the flat side to the focus", fontsize=8.5, fontweight="normal"); ax.set_xlabel("solid: in glass     pale: in air", fontsize=8.5)
save(f, "evenout")
# --- what the eye sees through a 200 mm telescope at each magnification, pupil 7 mm
f = fig(6.5, 2.75); ax = f.add_axes([.09, .17, .89, .8]); M = np.geomspace(1, 100, 300); D, e = 200., 7.; m0 = D / e
star = np.minimum(M, m0)**2; neb = star / M**2; ax.loglog(M, star, color=BLUE); ax.loglog(M, neb, color=RED); ax.axvline(m0, color=MUTE, lw=.9, ls=(0, (4, 3)))
label(ax, 5.2, 60, "a star", color=BLUE, fontweight="bold", ha="right"); label(ax, 2.4, 1.3, "each patch of a nebula, or of the sky", color=RED, fontweight="bold"); label(ax, m0 * .94, 5, "beam as wide\nas the pupil", ha="right", va="center", color=MUTE)
label(ax, 1.1, .16, "beam too wide: light misses the pupil", color=MUTE); label(ax, m0 * 1.07, 5, "all the light gets in,\nspread ever wider", va="center", color=MUTE)
ax.set_xticks([1, 3, 10, 30, 100], ["1×", "3×", "10×", "30×", "100×"]); ax.set_yticks([.1, 1, 10, 100, 1000], ["0.1", "1", "10", "100", "1,000"]); ax.minorticks_off(); ax.set_ylim(.06, 2000); ax.set_xlim(1, 100); ax.set_xlabel("magnification"); ax.set_ylabel("brightness, bare eye = 1")
save(f, "eyeview")
