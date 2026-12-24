from _c import *
from scipy.integrate import solve_ivp
g, T = 9.81, 2.; t = np.linspace(0, T, 400); A = lambda H: (8 * H * H / (3 * T) - g * 2 * H * T / 3)       # parabola of height H, per kg
f = fig(6.5, 2.8); ax = f.add_axes([.07, .17, .42, .77]); Hs = [0.5, 2.5, g * T * T / 8, 7.5, 9.5]
for H in Hs: r = abs(H - g*T*T/8) < 1e-6; line(ax, t, 4 * H * t * (T - t) / T**2, RED if r else BLUE, 2.4 if r else 1.2); ctr(ax, 1, H + .42, f"{H:.1f} m", color=RED if r else BLUE, fontsize=8)
ax.set_xlabel("time (s)"); ax.set_ylabel("height (m)"); ax.set_ylim(0, 10.6)
ax = f.add_axes([.6, .17, .39, .77]); H = np.linspace(0, 10.2, 200); line(ax, H, A(H), MUTE, 1.4)
for q in Hs: r = abs(q - g*T*T/8) < 1e-6; dot(ax, (q, A(q)), RED if r else BLUE, 45 if r else 28)
label(ax, 4.9, A(4.9) + 5, "the real ball", color=RED, ha="center"); ax.set_xlabel("greatest height (m)"); ax.set_ylabel("action (J s, for 1 kg)"); save(f, "paths")
# --- running total
f = fig(6.5, 2.7); ax = f.add_axes([.08, .17, .6, .77])
for H, c, n in ((2.3, BLUE, "too low"), (g*T*T/8, RED, "real path"), (8.6, TEAL, "too high")):
    x = 4 * H * t * (T - t) / T**2; v = np.gradient(x, t); L = v*v/2 - g*x; S = np.r_[0, np.cumsum((L[1:] + L[:-1]) / 2 * np.diff(t))]; line(ax, t, S, c, 1.8); dot(ax, (T, S[-1]), c, 30); label(ax, T + .06, S[-1], f"{n}: {S[-1]:.0f}", color=c, va="center", clip_on=False)
ax.axhline(0, color=GRID, lw=.8); ax.set_xlabel("time (s)"); ax.set_ylabel("running total of action (J s)"); save(f, "action-p")
# --- Noether
f = fig(6.5, 2.5)
def two(t, y): x1, x2, v1, v2 = y; F = -4 * (x1 - x2); return [v1, v2, F / 1., -F / 2.]
s = solve_ivp(two, (0, 8), [1, -.5, .9, .2], max_step=.02); ax = f.add_axes([.03, .16, .28, .68]); line(ax, s.t, s.y[2], BLUE, 1.2); line(ax, s.t, 2 * s.y[3], BLUE, 1.2, ls=(0, (4, 2))); line(ax, s.t, s.y[2] + 2 * s.y[3], RED, 2.2); ax.set_title("same laws everywhere:\nmomentum"); label(ax, 8, 1.75, "total", color=RED, ha="right", bbox=dict(fc=PAPER, ec="none", pad=1)); ax.set_yticks([]); ax.set_xlabel("time")
s = solve_ivp(lambda t, y: [y[2], y[3], *(-y[:2] / np.hypot(*y[:2])**3)], (0, 12), [1, 0, 0, 1.25], max_step=.02, rtol=1e-9); x, y, vx, vy = s.y; r = np.hypot(x, y); ax = f.add_axes([.365, .16, .28, .68]); line(ax, s.t, r / 2, BLUE, 1.2); line(ax, s.t, np.hypot(vx, vy), BLUE, 1.2, ls=(0, (4, 2))); line(ax, s.t, x * vy - y * vx, RED, 2.2); ax.set_title("same in every direction:\nspin about the centre"); ax.set_yticks([]); ax.set_xlabel("time"); label(ax, 6.2, 1.31, "spin", color=RED, ha="center"); label(ax, 7.6, 1.97, "½ distance", color=BLUE, fontsize=8, ha="right"); label(ax, 11.9, .92, "speed", color=BLUE, fontsize=8, ha="right"); ax.set_ylim(.2, 2.2)
t = np.linspace(0, 8, 400); x = np.cos(2 * t); ax = f.add_axes([.70, .16, .28, .68]); K_, V = np.sin(2*t)**2, x**2; line(ax, t, K_, BLUE, 1.2); line(ax, t, V, BLUE, 1.2, ls=(0, (4, 2))); line(ax, t, K_ + V, RED, 2.2); ax.set_title("same at all times:\nenergy"); ax.set_yticks([]); ax.set_ylim(0, 1.25); label(ax, 8, 1.06, "total", color=RED, ha="right"); ax.set_xlabel("time"); save(f, "noether")

# --- three neighbouring points
f = fig(6.5, 2.7); ax = f.add_axes([.07, .17, .38, .77]); h = .2; a, b = 3.2, 3.9; m = (a + b) / 2; d = g * h * h / 2
line(ax, [0, 2 * h], [a, b], MUTE, 1.2, ls=(0, (4, 3))); line(ax, [0, h, 2 * h], [a, m + d, b], BLUE, 2)
for q in ((0, a), (2 * h, b)): dot(ax, q, INK, 40)
dot(ax, (h, m + d), RED, 55); arr(ax, (h, m + d + .06), (h, m + d + .26), RED, 1.2, 8); arr(ax, (h, m - .06), (h, m - .26), RED, 1.2, 8)
label(ax, 0, a - .06, "held", ha="center", va="top"); label(ax, 2 * h, b + .06, "held", ha="center", va="bottom"); label(ax, h + .015, m + d + .2, "may move", color=RED, va="center"); label(ax, h - .012, m + d / 2 - .015, "20 cm", ha="right", va="center", bbox=dict(fc=PAPER, ec="none", pad=1)); line(ax, [h, h], [m, m + d], INK, 1.2)
ax.set_xlim(-.05, .45); ax.set_ylim(3, 4.15); ax.set_xticks([0, .2, .4]); ax.set_xlabel("time (s)"); ax.set_ylabel("height (m)")
ax = f.add_axes([.58, .17, .41, .77]); q = np.linspace(-.12, .5, 200); line(ax, 100 * q, q * q / h, BLUE, 1.4); line(ax, 100 * q, -g * h * q, BLUE, 1.4, ls=(0, (4, 2))); line(ax, 100 * q, q * q / h - g * h * q, RED, 2.2); dot(ax, (100 * d, d * d / h - g * h * d), RED, 45)
label(ax, 27, .62, "cost of speed", color=BLUE, ha="right"); label(ax, 33, -.86, "gain from height", color=BLUE, ha="right"); label(ax, 47, .04, "sum", color=RED, va="top"); label(ax, 100 * d, -.13, "best", color=RED, ha="center", va="bottom")
ax.axhline(0, color=GRID, lw=.8, zorder=0); ax.set_ylim(-1, 1.25); ax.set_xlabel("middle point above the straight line (cm)"); ax.set_ylabel("change of action (J s)"); save(f, "nudge")
# --- shift a history for a while
f = fig(6.5, 3.0); ax = flat(f, [.02, .06, .96, .92], (-.4, 10.6), (-1.0, 4.9), eq=False); t = np.linspace(0, 10, 1200); r = np.cos(1.1 * t + .4); cm = .75 + .1 * t; x1, x2 = cm - .62 * r * .8 - .55, cm + .31 * r * .8 + 1.75
e = .42 * np.clip(np.minimum((t - 2.6) / .45, (7.45 - t) / .45), 0, 1); ax.axvspan(3.05, 7., color=FILL, lw=0)
for x in (x1, x2): line(ax, t, x, BLUE, 5, alpha=.25); line(ax, t, x + e, BLUE, 2)
arr(ax, (0, -.55), (10.4, -.55), MUTE, .8, 7); label(ax, 10.4, -.8, "time", color=MUTE, ha="right", va="center"); arr(ax, (-.2, -.7), (-.2, 4.7), MUTE, .8, 7); label(ax, -.05, 4.6, "place", color=MUTE, va="center")
k = 1000 * 5 // 10 * 12 // 10
arr(ax, (t[k], x1[k] + e[k] + .06), (t[k], x2[k] + e[k] - .06), MUTE, .9, 7); arr(ax, (t[k], x2[k] + e[k] - .06), (t[k], x1[k] + e[k] + .06), MUTE, .9, 7); label(ax, t[k] + .1, (x1[k] + x2[k]) / 2 + e[k], "same distance", va="center")
label(ax, 2.8, 4.45, "moves over:\n+ momentum × shift", color=RED, ha="right", va="center"); label(ax, 5.03, 4.45, "stays shifted:\ncosts nothing", ha="center", va="center"); label(ax, 7.25, 4.45, "moves back:\n− momentum × shift", color=RED, va="center"); save(f, "shove")
# --- break a symmetry, lose a law (same numbers as the live figure)
f = fig(6.5, 3.0)
def pair(kind, t):
    def go(t, y):
        x1, x2, v1, v2 = y; F = -(3 * (1 + .12 * t) if kind == 2 else 3) * (x2 - x1 - 1.6); W = -2 * x1 if kind == 1 else 0; return [v1, v2, -F + W, F / 2]
    x1, x2, v1, v2 = solve_ivp(go, (0, 12), [0, 2.4, .5, .1], t_eval=t, rtol=1e-9, atol=1e-9).y; k = 3 * (1 + .12 * t) if kind == 2 else 3
    return v1 + 2 * v2, v1**2 / 2 + v2**2 + k * (x2 - x1 - 1.6)**2 / 2 + (x1**2 if kind == 1 else 0)
t = np.linspace(0, 12, 600)
for i, title in enumerate(("same everywhere,\nsame at all times", "one ball tied to a wall:\nthe place matters", "spring grows stiffer:\nthe time matters")):
    for j, (y, n, lo, hi) in enumerate(zip(pair(i, t), ("momentum", "energy"), (-2.6, 0), (2.6, 2.6))):
        ax = f.add_axes([.09 + i * .315, .55 - j * .41, .275, .32]); ok = np.ptp(y) < 1e-3; line(ax, t, y, RED if ok else BLUE, 2.2 if ok else 1.5); ax.set_ylim(lo, hi); ax.set_xlim(0, 12); ax.set_yticks([0]); ax.set_xticks([0, 6, 12])
        j or ax.set_title(title, fontsize=8.5); ax.axhline(0, color=GRID, lw=.8, zorder=0)
        if not i: ax.set_ylabel(n)
        if j: ax.set_xlabel("time")
        else: ax.set_xticklabels([])
        label(ax, 11.8, hi, "level" if ok else "not level", color=RED if ok else BLUE, ha="right", va="top")
save(f, "symmetry-p")
