from _c import *
import dirac
rng = np.random.default_rng(4)
# --- spinor turn
f = fig(6.5, 2.7); an = [0, 90, 180, 270, 360, 540, 720]
ax = flat(f, [0, 0, 1, 1], (-.9, 7), (-1.55, 1.75))
for i, a in enumerate(an):
    q = np.radians(a); ax.add_patch(plt.Circle((i, .95), .36, fill=False, color=GRID, lw=1.2)); arr(ax, (i, .95), (i + .36 * np.sin(q), .95 + .36 * np.cos(q)), BLUE, 2.2, 12); ctr(ax, i, 1.55, f"{a}°")
    c = np.cos(q / 2); ax.plot([i - .3, i + .3], [-.75, -.75], color=MUTE, lw=.8); ax.bar([i], [c * .6], .22, bottom=-.75, color=RED if c < -1e-9 else TEAL, lw=0); ctr(ax, i + .0, -1.5, f"{c:+.2f}".replace("+0.00", "0").replace("-0.00", "0").replace("-", "−"))
label(ax, -.95, .95, "spin\npoints", va="center", color=BLUE); label(ax, -.95, -.75, "ampli-\ntude", va="center"); save(f, "spin-p")
# --- bosons, fermions
f = fig(6.5, 2.9); x = np.linspace(0, 1, 260); X, Y = np.meshgrid(x, x); a = lambda x: np.sin(np.pi * x); b = lambda x: np.sin(2 * np.pi * x)
for i, (s, t) in enumerate(((0, "two different particles"), (1, "two bosons"), (-1, "two fermions"))):
    p = (a(X) * b(Y) + s * b(X) * a(Y))**2; p /= p.sum(); ax = f.add_axes([.04 + i * .325, .13, .3, .75]); ax.imshow(p, cmap=plate, extent=[0, 1, 0, 1], vmax=p.max() * 1.05); ax.plot([0, 1], [0, 1], color=RED, lw=1, ls=(0, (4, 3))); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("place of particle 1"); ax.set_title(t, fontweight="normal", fontsize=8.5)
    if not i: ax.set_ylabel("place of particle 2")
save(f, "exchange")
# --- antimatter zigzag
f = fig(6.5, 3.2); P = np.array([[-1.7, -1.6], [-.55, -.15], [.75, .25], [1.75, 1.75]]); v = .62; g = 1 / np.sqrt(1 - v*v); B = np.c_[g * (P[:, 0] - v * P[:, 1]), g * (P[:, 1] - v * P[:, 0])]
for i, (Q, t) in enumerate(((P, "Observer 1: one electron, scattered twice"), (B, "Observer 2, moving fast: a pair in between"))):
    ax = flat(f, [i * .505, 0, .495, .92], (-2.35, 2.45), (-1.95, 1.95), t); arr(ax, (-2.25, -1.85), (-2.25, 1.85), MUTE, .8, 7); label(ax, -2.15, 1.65, "time", color=MUTE)
    for j in range(3): back = Q[j + 1, 1] < Q[j, 1]; fermion(ax, Q[j], Q[j + 1], RED if back else BLUE, 2.2)
    dot(ax, Q[1], INK, 34); dot(ax, Q[2], INK, 34); label(ax, *(Q[1] + (.1, -.26)), "A"); label(ax, *(Q[2] + (-.02, .14) if i == 0 else Q[2] + (.12, -.18)), "B")
    if i: label(ax, *((Q[1] + Q[2]) / 2 + (-.1, .12)), "positron", color=RED, ha="right" if 0 else "left"); y = (Q[1, 1] + Q[2, 1]) / 2; ax.plot([-2.0, 2.3], [y, y], color=MUTE, lw=.8, ls=(0, (4, 3))); label(ax, 2.35, y - .3, "now: three particles", color=MUTE, ha="right"); print("zig", B)
save(f, "antimatter")
# --- handedness
f = fig(6.5, 2.2); ax = flat(f, [0, 0, 1, 1], (0, 13), (-.3, 4.1))
def screw(x, y, d, s, name, c=BLUE):
    """particle flying in direction d (+1 right), spin arrow direction s"""
    ax.add_patch(plt.Circle((x, y), .3, color=c)); arr(ax, (x, y + .55), (x + d * 1.5, y + .55), MUTE, 1.3); arr(ax, (x - s * .75, y), (x + s * .75, y), INK, 2.2, 13); label(ax, x + 1.75, y + .1, name, va="center")
label(ax, .1, 3.8, "no mass: everyone agrees"); screw(1.2, 2.5, 1, 1, "right-handed"); screw(1.2, .8, 1, -1, "left-handed"); ax.plot([6.3, 6.3], [-.2, 4], color=GRID, lw=1); label(ax, 6.7, 3.8, "with mass: depends on who looks"); screw(8.1, 2.5, 1, 1, "you: right-handed"); screw(8.1, .8, -1, 1, "seen from a faster\nship: left-handed"); label(ax, .1, -.15, "upper arrow: flight      arrow through the ball: spin", color=MUTE, fontsize=8); save(f, "handed")
# --- angular distribution
f = fig(6.5, 2.8); N = 4000; c = np.linspace(-1, 1, 41); m = (c[1:] + c[:-1]) / 2; w = np.array([dirac.M2(5, q) for q in m]); w /= w.sum(); u = rng.choice(40, N, p=w); X = c[u] + rng.random(N) * .05
ax = flat(f, [0, 0, .42, .92], (-1.25, 1.25), (-1.25, 1.25), "Muons, seen from the side"); ph = rng.random(N) * 2 * np.pi; Y = np.sqrt(1 - X**2) * np.cos(ph); ax.scatter(X, Y, s=1.2, color=BLUE, lw=0, rasterized=True); arr(ax, (-1.25, 0), (-.35, 0), INK, 1.5); arr(ax, (1.25, 0), (.35, 0), INK, 1.5); ctr(ax, 0, 0, "beams", fontsize=8, bbox=dict(fc=PAPER, ec="none", pad=1))
ax = f.add_axes([.54, .18, .45, .75]); h, _ = np.histogram(X, np.linspace(-1, 1, 21)); q = np.linspace(-.95, .95, 20); ax.errorbar(q, h, np.sqrt(h), fmt="o", ms=3.5, color=BLUE, lw=1); t = np.linspace(-1, 1, 200); line(ax, t, N * .1 * 3/8 * (1 + t*t), RED, 1.8); line(ax, t, N * .1 * 3/4 * (1 - t*t), MUTE, 1.2, ls=(0, (4, 3))); ax.set_ylim(0, 350); ax.set_xlabel("cos θ"); ax.set_ylabel("muons per bin"); label(ax, 0, 90, "1 + cos²θ", color=RED, ha="center"); label(ax, 0, 312, "if spin 0", color=MUTE, ha="center"); save(f, "angular")
