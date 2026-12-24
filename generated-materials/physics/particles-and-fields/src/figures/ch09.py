from _c import *
rng = np.random.default_rng(6)
def ph(ax, x, y, a, c=BLUE, L=.36, lw=1.7, ms=10): d = np.array([np.cos(a), np.sin(a)]) * L; arr(ax, (x - d[0], y - d[1]), (x + d[0], y + d[1]), c, lw, ms)
# --- dial
f = fig(6.5, 2.7); ax = flat(f, [0, 0, 1, 1], (-2.6, 14), (-.8, 5.6)); a = np.arange(14) * .33; al = np.cumsum(rng.normal(0, 1.4, 14))
for y, q, t, c in ((4.8, a, "the wave", BLUE), (2.4, a + 1.2, "all turned\ntogether", BLUE), (0, a + al, "each turned by\nits own amount", RED)):
    label(ax, -2.6, y, t, va="center")
    for i in range(14): ax.add_patch(plt.Circle((i, y), .43, color=FILL, lw=0)); ph(ax, i, y, q[i], c)
save(f, "dial")
# --- twin of the gauge widget
f = fig(6.5, 2.75); n = 6; X, Y = np.meshgrid(range(n), range(n), indexing="ij"); base = .28 * X + .12 * Y; al = rng.uniform(0, 2 * np.pi, (n, n))
from matplotlib.patches import Rectangle
for k, t in enumerate(("calm arrows", "zeros scrambled", "a real field inside")):
    ax = flat(f, [k * .337, .0, .326, .92], (-.6, n - .4), (-.6, n - .4), t); 
    if k == 2:
        for i in range(n - 1):
            for j in range(n - 1):
                B = np.exp(-((i - 2)**2 + (j - 2)**2) / 1.8); ax.add_patch(Rectangle((i, j), 1, 1, color=GOLD, alpha=.75 * B, lw=0))
    for i in range(n):
        for j in range(n):
            for d in ((1, 0), (0, 1)):
                if i + d[0] < n and j + d[1] < n:
                    turn = (al[i + d[0], j + d[1]] - al[i, j] + np.pi) % (2 * np.pi) - np.pi if k == 1 else 0; ax.plot([i, i + d[0]], [j, j + d[1]], color=GRID, lw=1, zorder=1)
                    if k == 1: ax.plot([i + d[0] * .5], [j + d[1] * .5], marker="o", ms=.8 + 1.6 * abs(turn), color=GOLD, lw=0, zorder=2)
            ph(ax, i, j, base[i, j] + (al[i, j] if k == 1 else 0) + (1.6 * np.arctan2(j - 2.5, i - 2.5) if k == 2 else 0), BLUE, .29, 1.4, 8)
save(f, "gauge-p")
# --- loop
f = fig(6.5, 2.7)
for k, (F, t) in enumerate(((0, "no field: it comes back as it left"), (1.15, "field through the square: it comes back turned"))):
    ax = flat(f, [k * .505, 0, .495, .92], (-1.1, 4.7), (-.8, 3.7), t)
    if F: ax.add_patch(Rectangle((0, 0), 3, 3, color=GOLD, alpha=.28, lw=0)); ctr(ax, 1.5, 1.5, "field F", color=GOLD)
    C = [(0, 0), (1.5, 0), (3, 0), (3, 1.5), (3, 3), (1.5, 3), (0, 3), (0, 1.5)]
    for i in range(4): a, b = np.array(C[2*i]), np.array(C[(2*i + 2) % 8]); d = (b - a) / 3; line(ax, *zip(a, b), GRID, 1.2); m = a + (b - a) * .3; arr(ax, m - d * .1, m + d * .12, MUTE, 1.2)
    for i, c in enumerate(C): ph(ax, *c, .9 + F * i / 8, BLUE, .4, 1.9, 11)
    if F: ph(ax, 0, 0, .9 + F, RED, .52, 2.1, 12)
    label(ax, -.55, -.6, "start" + (" (blue), end (red)" if F else " and end"), color=MUTE)
save(f, "loopfield")
# --- Aharonov-Bohm
f = fig(6.5, 2.7); ax = flat(f, [0, 0, .47, .92], (0, 6.6), (-2.1, 2.1), "The coil sits between the two paths"); dot(ax, (.3, 0), INK, 40); label(ax, 0, -1.1, "source"); ax.plot([5.9, 5.9], [-1.9, 1.9], color=INK, lw=2.5); label(ax, 5.75, 1.85, "screen", ha="right")
t = np.linspace(0, 1, 60)
for s in (1, -1): p = np.outer((1-t)**2, (.3, 0)) + np.outer(2*t*(1-t), (2.6, 2.5*s)) + np.outer(t*t, (5.9, .25)); line(ax, p[:, 0], p[:, 1], BLUE, 1.7); arr(ax, p[30], p[32], BLUE, 1.7, 11)
ax.add_patch(plt.Circle((2.75, .02), .36, color=GOLD)); label(ax, 2.75, -.62, "field only in here", color=GOLD, ha="center", va="center", fontsize=8)
x = np.linspace(-1, 1, 600)
for i, q in enumerate((0, .25, .5, 1.)):
    I = np.sinc(1.1 * x)**2 * np.cos(np.pi * 5 * x - np.pi * q)**2; ax = flat(f, [.52, .72 - i * .225, .3, .2], (-1, 1), (0, 1), eq=False); ax.imshow(np.tile(I, (2, 1)), cmap=plate, extent=[-1, 1, 0, 1], aspect="auto", vmax=1.1); ax.plot([0, 0], [0, 1], color=RED, lw=1); f.text(.835, .82 - i * .225, ["no field", "¼ turn of phase… shift ¼", "½ turn", "one full turn"][i].split("…")[0], fontsize=8.5, va="center", color=INK)
save(f, "ab")
# --- three countries, three sets of rates
f = fig(6.5, 2.75); V = np.array([(0, 0), (4, 0), (2, 3.1)]); names = ("crowns", "stars", "shells"); off = ((0, -.75), (0, -.75), (0, .72))
for k, (t, m, rt, c) in enumerate((("at first", (100, 200, 600), ("× 2", "× 3", "÷ 6"), INK), ("stars lose two zeros", (100, 2, 600), ("× 0.02", "× 300", "÷ 6"), INK), ("one rate really differs", (100, 200, 600), ("× 2", "× 3", "÷ 5"), RED))):
    ax = flat(f, [k * .337, 0, .326, .9], (-1.35, 5.35), (-2.45, 4.45), t)
    for i in range(3):
        a, b = V[i], V[(i + 1) % 3]; d = (b - a) / np.hypot(*(b - a)); q = np.array([d[1], -d[0]]); arr(ax, a + d * .62, b - d * .62, GOLD, 1.8, 11); ctr(ax, *((a + b) / 2 + q * (.42 if i == 0 else .72)), rt[i], color=RED if k == 1 and i < 2 or k == 2 and i == 2 else GOLD, fontsize=8.5)
        ax.add_patch(plt.Circle(a, .56, color=FILL, lw=0)); ctr(ax, *a, str(m[i]), color=BLUE); ctr(ax, *(a + off[i]), names[i], fontsize=8, color=MUTE)
    ctr(ax, 2, -1.75, "back home: " + ("120 crowns" if k == 2 else "100 crowns"), color=c)
save(f, "money")
# --- twin of the push widget: a slope of voltage winds the arrows up
f = fig(6.5, 2.9); ax = flat(f, [0, 0, 1, 1], (-3.1, 13.4), (-1.15, 6.6)); s = np.linspace(-.3, 12.3, 500)
for y, w, t in ((5.4, 0, "start"), (2.7, .3, "a little later"), (0, .6, "twice as late")):
    label(ax, -3.1, y, t, va="center"); line(ax, [-.5, 12.5], [y - .85] * 2, GRID, .8); line(ax, s, y - .85 + .3 * np.cos(w * s), GOLD, 1.3)
    for i in range(13): ax.add_patch(plt.Circle((i, y + .15), .43, color=FILL, lw=0)); ph(ax, i, y + .15, np.pi / 2 - w * i)
save(f, "push-p")
# --- a wave front that a magnetic field turns
f = fig(6.5, 2.5); ax = flat(f, [0, 0, 1, 1], (-.2, 13), (-.6, 4.4)); ax.add_patch(Rectangle((4, 0), 4, 3.8, color=GOLD, alpha=.25, lw=0)); T = .3; ctr(ax, 6, 4.15, "magnetic field", color=GOLD)
def ray(x, y0):
    """height of a ray that enters at y0 and bends steadily between x = 4 and x = 8"""
    u = np.clip(x - 4, 0, 4); return y0 + T * u * u / 8 + T * np.clip(x - 8, 0, None)
for x in np.arange(.4, 11.6, .55):
    a = T * np.clip(x - 4, 0, 4) / 4; m = np.array([x, ray(x, 1.35)]); d = np.array([-np.sin(a), np.cos(a)]) * .8; line(ax, *zip(m - d, m + d), BLUE, 1.5)
for y in (-.8, .8): xs = np.linspace(.2, 11.7, 200); a = T * np.clip(xs - 4, 0, 4) / 4; line(ax, xs - y * np.sin(a), ray(xs, 1.35) + y * np.cos(a), MUTE, .8, ls=(0, (4, 3)))
arr(ax, (11.75, ray(11.75, 1.35)), (12.75, ray(12.75, 1.35)), BLUE, 2, 13); label(ax, .1, 2.45, "upper way", color=MUTE, fontsize=8); label(ax, .1, .1, "lower way", color=MUTE, fontsize=8); save(f, "crests")
# --- a large loop is the sum of the small ones inside
f = fig(6.5, 2.5); B = [[0, 0, 0], [0, 40, 0], [0, 0, 0]]
for k, t in enumerate(("inner sides are walked twice", "only the outer walk is left")):
    ax = flat(f, [.1 + k * .45, 0, .36, .92], (-.15, 3.15), (-.15, 3.15), t); ax.add_patch(Rectangle((1, 1), 1, 1, color=GOLD, alpha=.35, lw=0))
    for i in range(4): line(ax, [i, i], [0, 3], GRID, 1); line(ax, [0, 3], [i, i], GRID, 1)
    if k == 0:
        for i in range(3):
            for j in range(3):
                q = [(i + .13, j + .13), (i + .87, j + .13), (i + .87, j + .87), (i + .13, j + .87)]
                for n_ in range(4): arr(ax, q[n_], q[(n_ + 1) % 4], BLUE, 1.1, 6)
                ctr(ax, i + .5, j + .5, f"{B[i][j]}°", fontsize=8)
    else:
        for a, b in (((0, 0), (3, 0)), ((3, 0), (3, 3)), ((3, 3), (0, 3)), ((0, 3), (0, 0))): arr(ax, a, b, BLUE, 2.4, 13)
        ctr(ax, 1.5, 1.5, "40°")
save(f, "tiles")
