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
