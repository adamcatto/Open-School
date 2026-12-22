from _c import *
import path_integral as PI
rng = np.random.default_rng(5)
# --- double slit
f = fig(6.5, 2.7); x = np.linspace(-1, 1, 2001); d, a = 7., 2.2; env = np.sinc(a * x)**2; two = env * np.cos(np.pi * d * x)**2
for i, (N, p, t) in enumerate(((10, two, "10 electrons"), (300, two, "300"), (8000, two, "8,000"), (8000, env, "8,000, one slit closed"))):
    c = np.cumsum(p); c = c / c[-1]; X = np.interp(rng.random(N), c, x); Y = rng.uniform(-1, 1, N); ax = flat(f, [i * .252, .28, .244, .62], (-1, 1), (-1, 1), t, eq=False); ax.set_facecolor(FILL); ax.patch.set_visible(True); ax.scatter(X, Y, s=[9, 3, .45, .45][i], color=INK, lw=0, rasterized=N > 1000)
    ax = flat(f, [i * .252, 0, .244, .24], (-1, 1), (0, 1.1), eq=False); h, e = np.histogram(X, np.linspace(-1, 1, 81)); ax.fill_between((e[1:] + e[:-1]) / 2, h / max(h.max(), 3 if N < 20 else 1), step="mid", color=BLUE, lw=0)
save(f, "slit")
# --- arrows at the screen
f = fig(6.5, 2.55)
for i, (ph, t) in enumerate(((0, "bright stripe"), (90, "half way"), (180, "dark stripe"), (None, "with a detector"))):
    ax = flat(f, [i * .252, .16, .244, .74], (-.3, 2.3), (-.45, 1.75), t); q = np.radians(ph or 0)
    if ph is None:
        arr(ax, (.1, .9), (1.1, .9), BLUE, 2.2, 12); arr(ax, (1.2, .1), (1.2, 1.1), BLUE, 2.2, 12); label(ax, .1, 1.05, "left", color=BLUE); label(ax, 1.3, .6, "right", color=BLUE); s = "1² + 1² = 2, everywhere"
    else:
        b = np.array([1 + np.cos(q), np.sin(q)]); off = .07 if ph == 180 else 0; arr(ax, (0, off), (1, off), BLUE, 2.2, 12); arr(ax, (1, -off), (b[0], b[1] - off), BLUE, 2.2, 12); L = np.hypot(*b)
        if L > .05: arr(ax, (0, -.09 if ph == 0 else 0), (b[0], b[1] - (.09 if ph == 0 else 0)), RED, 2.6, 13)
        s = f"length {L:.2f}, squared {L*L:.0f}"
    ax.text(.5, -.02, s, transform=ax.transAxes, ha="center", va="top", fontsize=8.5, color=INK if ph is None else RED)
save(f, "doubleslit-p")
# --- stationary phase
f = fig(6.5, 2.7); ax = f.add_axes([.07, .17, .44, .77]); s = np.linspace(-6, 6, 241); ph = s**2; k = s[::8]; line(ax, s, ph, GRID, 1.6)
for q in k: c = RED if abs(q) < 1.3 else BLUE; z = np.exp(1j * q*q); ax.annotate("", (q + .33 * z.real, q*q + 2.2 * z.imag), (q - .33 * z.real, q*q - 2.2 * z.imag), arrowprops=dict(arrowstyle="-|>", color=c, lw=1.4, mutation_scale=8, shrinkA=0, shrinkB=0))
ax.set_xlabel("how far the path strays from the best one"); ax.set_ylabel("action / ħ (radians)"); ax.set_ylim(-4, 42)
ax = flat(f, [.55, .02, .44, .94], (-2.5, 2.5), (-2.2, 2.2)); w = np.exp(-(s / 4.6)**6); z = np.r_[0, np.cumsum(np.exp(1j * ph) * w) * (s[1] - s[0])]; z = z - z[-1] / 2; m = np.r_[abs(s) < 1.3, False]
line(ax, z.real, z.imag, BLUE, 1.4); i = np.where(m)[0]; line(ax, z.real[i], z.imag[i], RED, 2.8); arr(ax, (z[0].real, z[0].imag), (z[-1].real, z[-1].imag), INK, 1.5, 12); label(ax, .1, -.5, "sum", va="top"); label(ax, -.05, .72, "paths near\nthe best one", color=RED, ha="right"); ctr(ax, 1.5, 1.75, "wild paths\ngo in circles", color=BLUE); save(f, "pathsum")
# --- packets
f = fig(6.5, 2.7); x = np.linspace(-12, 12, 1200); k = np.linspace(2, 8, 400)
for i, s in enumerate((4., 1.4, .5)):
    ax = flat(f, [i * .337, .5, .326, .4], (-12, 12), (-1.1, 1.1), f"width Δx = {s:g}", eq=False); line(ax, x, np.exp(-x*x / (4*s*s)) * np.cos(5 * x), BLUE, 1.2)
    ax = f.add_axes([i * .337 + .01, .17, .306, .27]); ax.fill_between(k, np.exp(-(k - 5)**2 * 2 * s*s), color=RED, alpha=.85, lw=0); ax.set_yticks([]); ax.set_ylim(0, 1.25); ax.set_xticks([]); ax.set_xlabel(f"momentum, Δp = {1/(2*s):.2g} ħ"); ax.spines["left"].set_visible(False)
save(f, "packet")
# --- ladder
f = fig(6.5, 3.0); ax = f.add_axes([.07, .14, .62, .82]); x = np.linspace(-4.3, 4.3, 500); from numpy.polynomial.hermite import hermval; from math import factorial, pi
line(ax, x, x*x / 2, MUTE, 1.4)
for n in range(5):
    c = np.zeros(n + 1); c[n] = 1; y = hermval(x, c) * np.exp(-x*x/2) / np.sqrt(2.**n * factorial(n) * np.sqrt(pi)); E = n + .5; m = abs(x) < np.sqrt(2 * E) + 1.4; ax.plot(x[m], 0*x[m] + E, color=GRID, lw=.9); ax.fill_between(x[m], E, E + .62 * y[m], color=BLUE, alpha=.3, lw=0); line(ax, x[m], E + .62 * y[m], BLUE, 1.5); label(ax, 4.45, E, f"n = {n}:  {n} + ½", va="center", clip_on=False)
ax.set_ylim(0, 5.4); ax.set_xlim(-4.3, 4.3); ax.set_xlabel("position"); ax.set_ylabel("energy (units of ħω)"); arrow(ax, (3.95, 1.5), (3.95, 2.5), arrowstyle="<|-|>", color=RED); label(ax, 3.88, 2.0, "ħω", color=RED, ha="right", va="center"); save(f, "levels")
# --- paths from the Monte Carlo
f = fig(6.5, 2.7); ax = f.add_axes([.07, .17, .42, .77]); tt = np.arange(PI.N) * PI.a
for j, c in zip((3, 11, 27), (BLUE, TEAL, GOLD)): line(ax, PI.x[:, j], tt, c, 1.1)
ax.set_xlim(-2.8, 2.8); ax.set_xlabel("position"); ax.set_ylabel("imaginary time")
ax = f.add_axes([.58, .17, .41, .77]); p = PI.hist / PI.hist.sum() / .5; mid = (PI.edges[1:] + PI.edges[:-1]) / 2; ax.bar(mid, p, .46, color=BLUE, alpha=.45); q = np.linspace(-3, 3, 200); line(ax, q, np.exp(-q*q) / np.sqrt(np.pi), RED, 2); ax.set_xlabel("position"); ax.set_ylabel("how often visited"); label(ax, .85, .42, "exact", color=RED); save(f, "pimc")
