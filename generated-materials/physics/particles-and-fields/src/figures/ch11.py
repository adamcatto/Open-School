from _c import *
rng = np.random.default_rng(3)
# --- hat
f = fig(6.5, 2.9); r = np.linspace(0, 1.32, 40); th = np.linspace(0, 2 * np.pi, 90); R, T = np.meshgrid(r, th); X, Y = R * np.cos(T), R * np.sin(T)
from matplotlib.colors import LinearSegmentedColormap
vm = LinearSegmentedColormap.from_list("v", ["#cdbcf0", "#7a4fd0"])
for i, (V, t) in enumerate(((lambda R: .55 * R**2, "hot: the lowest point is zero"), (lambda R: -1.1 * R**2 + .62 * R**4 + .5, "now: the lowest points form a ring"))):
    ax = f.add_axes([i * .5 - .02, -.1, .54, 1.08], projection="3d", computed_zorder=False); Z = V(R); ax.plot_surface(X, Y, Z, cmap=vm, lw=.25, edgecolor="#62656e", rstride=6, cstride=4, alpha=.93, antialiased=True); ax.set_axis_off(); ax.view_init(33, -60); ax.set_box_aspect((1, 1, .62)); r0 = 0 if i == 0 else np.sqrt(1.1 / 1.24); z0 = V(r0); ax.scatter([r0 * np.cos(-1.05)], [r0 * np.sin(-1.05)], [z0 + .06], s=75, color=INK, zorder=10, depthshade=False); f.text(.02 + i * .5, .93, t, fontsize=8.5, color=INK); ax.set_facecolor("none")
save(f, "hat")
# --- quench: 2D complex field, damped wave equation
n = 128; dx = 1.; dt = .2; p = .02 * (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))); v = 0 * p; snap = {}
lap = lambda p: sum(np.roll(p, s, a) for s in (1, -1) for a in (0, 1)) - 4 * p
for s in range(2401):
    if s in (60, 200, 700, 2400): snap[s] = p.copy()
    v += dt * (.5 * lap(p) + p * (1 - abs(p)**2) - .35 * v); p = p + dt * v
f = fig(6.5, 2.2); wr = lambda a: (a + np.pi) % (2 * np.pi) - np.pi; hue = LinearSegmentedColormap.from_list("ring", ["#1d2440", "#7a4fd0", "#f1f1f3", "#c98a00", "#1d2440"])
for i, (s, p) in enumerate(snap.items()):
    a = np.angle(p); ax = bare(f.add_axes([i * .252, .02, .244, .86]), f"time {s * dt:.0f}"); ax.imshow(a, cmap=hue, vmin=-np.pi, vmax=np.pi, interpolation="nearest"); W = wr(np.roll(a, -1, 1) - a) + wr(np.roll(np.roll(a, -1, 0), -1, 1) - np.roll(a, -1, 1)) + wr(np.roll(a, -1, 0) - np.roll(np.roll(a, -1, 0), -1, 1)) + wr(a - np.roll(a, -1, 0)); y, x = np.where(abs(W) > 3); print("vortices", s, len(x))
    if i: ax.scatter(x + .5, y + .5, s=13, color=RED, ec="#ffffff", lw=.6, zorder=5); q = 12; g = np.arange(q // 2, n, q); GX, GY = np.meshgrid(g, g); d = p[GY, GX]; ax.quiver(GX, GY, d.real, d.imag, color="#ffffff", scale=20, width=.009, pivot="mid", headwidth=4)
    ax.set_xlim(-.5, n - .5); ax.set_ylim(-.5, n - .5)
save(f, "quench-p")
# --- modes
f = fig(6.5, 2.4); x = np.linspace(-1.5, 1.5, 300); V = -1.1 * x**2 + .62 * x**4 + .5; v0 = np.sqrt(1.1 / 1.24); ax = flat(f, [0, .02, .5, .88], (-1.55, 1.55), (-.12, 1.15), "Up the wall: curved, so massive", eq=False); line(ax, x, V, HIGGS, 2); dot(ax, (v0, V.min() + .04), INK, 60); ax.annotate("", (1.28, .27), (v0 + .03, .09), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=1.6, connectionstyle="arc3,rad=.2")); label(ax, .62, .52, "Higgs\nboson", color=RED, ha="center"); label(ax, 0, .56, "zero field", ha="center", color=MUTE)
ax = flat(f, [.52, .02, .48, .88], (-1.9, 1.9), (-1.35, 1.35), "Round the ring, from above: flat, so massless"); yy, xx = np.mgrid[-1.35:1.35:200j, -1.35:1.35:200j]; rr = np.hypot(xx, yy); Z = -1.1 * rr**2 + .62 * rr**4 + .5; ax.imshow(np.where(rr < 1.33, Z, np.nan), extent=[-1.35, 1.35] * 2, cmap=LinearSegmentedColormap.from_list("w", ["#8c66d8", "#eee9fa"])); q = np.linspace(-.25, 1.2, 40); dot(ax, (v0, 0), INK, 60); ax.annotate("", (v0 * np.cos(1.15), v0 * np.sin(1.15)), (v0 * np.cos(-1.15), v0 * np.sin(-1.15)), arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.8, connectionstyle="arc3,rad=.55")); save(f, "modes")
# --- mixing
f = fig(6.5, 2.7); ax = flat(f, [0, 0, .5, 1], (-.85, 1.6), (-.35, 1.45)); w = np.arctan(.3576 / .6517); print("angle", np.degrees(w)); arr(ax, (0, 0), (1.25, 0), MUTE, 1.4); arr(ax, (0, 0), (0, 1.25), MUTE, 1.4); label(ax, 1.3, 0, "B", va="center"); label(ax, 0, 1.31, "W³", ha="center"); arr(ax, (0, 0), (1.2 * np.cos(w), 1.2 * np.sin(w)), EM, 2.4, 13); arr(ax, (0, 0), (-1.2 * np.sin(w), 1.2 * np.cos(w)), WEAK, 2.4, 13); label(ax, 1.24 * np.cos(w), 1.24 * np.sin(w), "photon", color=EM); label(ax, -1.2 * np.sin(w) - .04, 1.24 * np.cos(w), "Z", color=WEAK, ha="right")
q = np.linspace(0, w, 30); line(ax, .5 * np.cos(q), .5 * np.sin(q), INK, 1); label(ax, .55, .1, "28.8°")
ax = flat(f, [.52, 0, .48, 1], (-.2, 2.1), (-.35, 1.45)); m = np.array([[0, 0], [80.36, 0], [80.36, 80.36 * np.tan(w)], [0, 0]]) / 55; ax.fill(m[:, 0], m[:, 1], color=FILL); line(ax, m[:, 0], m[:, 1], INK, 1.5); ctr(ax, .75, -.13, "W: 80.4 GeV", color=WEAK); ax.text(.66, .52, "Z: 91.2 GeV", rotation=np.degrees(w), ha="center", va="center", fontsize=8.5, color=WEAK); label(ax, .42, .06, "28.8°"); ctr(ax, .9, 1.25, "the same angle relates the masses"); save(f, "mixing")
# --- couplings
f = fig(6.5, 2.9); ax = f.add_axes([.09, .17, .88, .78]); v = 246.22; P = [("electron", .000511, 0), ("up", .00216, 0), ("down", .0047, 0), ("strange", .0929, 0), ("muon", .10566, 1), ("charm", 1.273, 0), ("tau", 1.777, 1), ("bottom", 4.186, 1), ("W", 80.36, 1), ("Z", 91.19, 1), ("top", 172.6, 1)]
x = np.logspace(-3.7, 2.6, 10); ax.loglog(x, x / v, color=HIGGS, lw=1.6)
for n, m, s in P: ax.plot([m], [m / v], "o", ms=6, mfc=HIGGS if s else PAPER, mec=HIGGS, mew=1.4); lf = n in ("strange", "charm", "W") ; label(ax, m * (.72 if lf else 1.4), m / v * (1.25 if lf else .72), n, ha="right" if lf else "left", va="center" if lf else "top")
ax.set_xlabel("mass (GeV)"); ax.set_ylabel("coupling to the Higgs boson, m/v"); label(ax, .0003, .3, "filled: tested at the LHC\nopen: not yet", color=MUTE, va="center"); ax.set_ylim(5e-7, 3); save(f, "couplings")
# --- roll: the energy for three strengths of the tie at zero
f = fig(6.5, 2.5); x = np.linspace(-3.05, 3.05, 400)
for i, (s, t) in enumerate(((4, "the tie pulls in: +4"), (0, "no tie: 0"), (-4, "the tie pushes out: −4"))):
    ax = f.add_axes([.05 + i * .325, .13, .29, .74]); V = s * x**2 / 2 + x**4 / 4; ax.plot(x, V, color=HIGGS, lw=2); ax.set_ylim(-5.2, 9); ax.set_xlim(-3.05, 3.05); ax.axhline(0, color=GRID, lw=.8, zorder=0); ax.set_title(t, fontsize=8.5, fontweight="normal"); ax.set_xticks([-2, 0, 2]); ax.set_yticks([-4, 0, 4, 8]); ax.set_xlabel("field", labelpad=1)
    r0 = np.sqrt(max(0, -s)); ax.scatter([r0], [s * r0**2 / 2 + r0**4 / 4 + .55], s=60, color=INK, zorder=5, lw=0)
    if i == 0: ax.set_ylabel("energy", labelpad=1)
    if i == 2: ax.annotate("", (1.75, .1), (.35, .8), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.5, connectionstyle="arc3,rad=-.35"))
save(f, "roll-p")
# --- eaten: a ripple in the arrows, and the same state with all arrows upright
f = fig(6.5, 2.5); ax = flat(f, [0, 0, 1, 1], (-1.95, 9.0), (-1.25, 2.95)); a = [0, 10, 30, 60, 90, 110, 120]; d = np.diff(a)
for y, ang, lk, n in ((1.75, a, [0] * 6, "a ripple in\nthe arrows"), (-.25, [0] * 7, [-q for q in d], "the same, after\neach point has\nreset its zero")):
    ctr(ax, -1.2, y, n, fontsize=8, color=MUTE); line(ax, [0, 8.4], [y, y], GRID, 1, zorder=0)
    for j, q in enumerate(ang):
        X = j * 1.4; u = np.array([np.sin(np.radians(q)), np.cos(np.radians(q))]) * .42; arr(ax, (X - u[0], y - u[1]), (X + u[0], y + u[1]), HIGGS, 2.4, 12); label(ax, X, y + .56, f"{q}°", ha="center", fontsize=7.5, color=HIGGS)
        if j < 6: l = lk[j]; line(ax, [X + .7 - abs(l) / 30 * .34, X + .7 + abs(l) / 30 * .34], [y, y], WEAK, 5, zorder=4) if l else None; ctr(ax, X + .7, y - .32, f"{l}°".replace("-", "−"), color=WEAK, fontsize=7.5)
ctr(ax, 4.2, .72, "arrow difference minus link, in both rows:   " + "   ".join(f"{q}°" for q in d), fontsize=8)
label(ax, 8.95, 1.43, "links", color=WEAK, ha="right", va="center", fontsize=7.5); label(ax, 8.95, -.57, "links", color=WEAK, ha="right", va="center", fontsize=7.5); save(f, "eaten")
# --- compass: mass of each mixture of B and W3
f = fig(6.5, 2.6); ax = f.add_axes([.09, .18, .88, .74]); q = np.linspace(0, 180, 721); g, gp, v = .6517, .3576, 246.22; M = lambda q: v / 2 * abs(gp * np.cos(np.radians(q)) - g * np.sin(np.radians(q))); ax.plot(q, M(q), color=WEAK, lw=2); w = np.degrees(np.arctan(gp / g))
print("pure B, pure W3, photon, Z:", [round(float(M(k)), 1) for k in (0, 90, w, w + 90)], "at", round(w, 1))
for k, s, c, dx, dy, ha in ((0, "pure B", INK, 3, 5, "left"), (w, "photon: 28.8°, no mass", EM, 9, 6, "left"), (90, "pure W³", INK, -2, 7, "right"), (w + 90, "Z: 118.8°, the largest", WEAK, 0, 7, "center")): ax.plot([k], [M(k)], "o", ms=7, color=c, clip_on=False, zorder=5); label(ax, k + dx, M(k) + dy, s, color=c, ha=ha, va="center")
ax.set_xlim(0, 180); ax.set_ylim(0, 110); ax.set_xticks([0, 45, 90, 135, 180]); ax.set_xticklabels([f"{k}°" for k in (0, 45, 90, 135, 180)]); ax.set_xlabel("direction of the mixture, from B towards W³"); ax.set_ylabel("mass from the vacuum (GeV)"); save(f, "compass-p")
# --- handswap: an electron at rest swaps hands at the vacuum's field
f = fig(6.5, 1.9); ax = flat(f, [0, 0, 1, 1], (-.35, 10.4), (-1.35, 1.75)); X = [0, 2.0, 4.0, 6.0, 8.0, 10.0]
for j in range(5):
    L = j % 2 == 0; y0, y1 = (-.45, .45) if L else (.45, -.45); c = WEAK if L else MATTER; fermion(ax, (X[j], y0), (X[j + 1], y1), c, 2.2); ctr(ax, (X[j] + X[j + 1]) / 2 + (-.45 if L else .45), .42, "left" if L else "right", color=c); ctr(ax, (X[j] + X[j + 1]) / 2 + (.5 if L else -.5), -.52, "−½" if L else "0", color=c)
    if j < 4: y = y1; e = 1.05 if y > 0 else -1.05; line(ax, [X[j + 1]] * 2, [y, e], HIGGS, 1.6, ls=(0, (3, 2))); ax.plot([X[j + 1]], [e], "x", color=HIGGS, ms=8, mew=2)
label(ax, 2.25, 1.12, "× the field that fills space", color=HIGGS, va="center"); label(ax, 0, -1.12, "number: weak charge carried", color=MUTE, va="center"); save(f, "handswap")
