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
