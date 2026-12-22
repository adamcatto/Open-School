from _c import *
# --- light clock
f = fig(6.5, 2.35); ax = flat(f, [0, 0, 1, 1], (0, 13), (-.6, 4.1)); h = 3.
for x in (1.2,): 
    line(ax, [x-.7, x+.7], [0, 0], INK, 3); line(ax, [x-.7, x+.7], [h, h], INK, 3); arr(ax, (x-.12, .05), (x-.12, h-.05), GOLD); arr(ax, (x+.12, h-.05), (x+.12, .05), GOLD); ctr(ax, x, -.42, "at rest: one tick")
v = .8; dx = h * v / np.sqrt(1 - v*v); x0 = 4.0
for i in range(3):
    x = x0 + i * dx; a = [.35, .65, 1][i]; line(ax, [x-.7, x+.7], [0, 0], INK, 3, alpha=a); line(ax, [x-.7, x+.7], [h, h], INK, 3, alpha=a)
arr(ax, (x0, .05), (x0 + dx, h - .05), GOLD); arr(ax, (x0 + dx, h - .05), (x0 + 2 * dx, .05), GOLD); ctr(ax, x0 + dx, -.42, "at 0.8 c: the same tick, a longer path"); arr(ax, (x0 + .9, 3.7), (x0 + 2.6, 3.7), MUTE); label(ax, x0 + 2.75, 3.7, "motion", color=MUTE, va="center")
line(ax, [x0, x0], [.1, h], MUTE, .8, ls=(0, (3, 3))); label(ax, x0 - .18, h / 2, "h", ha="right", va="center"); ctr(ax, x0 + dx * .43 + .55, h * .4, "5/3 h"); save(f, "clock")
# --- boosts
f = fig(6.5, 2.75); ev = [(0, 1.2), (.9, 1.5), (-1.3, .9), (1.1, 0.0), (-1.1, 0.0)]
for i, v in enumerate((0, .4, .7)):
    ax = flat(f, [i * .337, 0, .326, .9], (-2.4, 2.4), (-1.35, 2.75), f"observer at {v:g} c" if v else "observer at rest"); g = 1 / np.sqrt(1 - v*v)
    s = np.linspace(-2.4, 2.4, 200)
    for q in (.9, 1.2, 1.5): line(ax, s, np.sqrt(q*q + s*s), GRID, 1)
    for q in (1.1,): line(ax, np.sqrt(q*q + s*s), s, GRID, 1); line(ax, -np.sqrt(q*q + s*s), s, GRID, 1)
    line(ax, [-2.4, 2.4], [-2.4, 2.4], GOLD, 1.1); line(ax, [-2.4, 2.4], [2.4, -2.4], GOLD, 1.1); arr(ax, (0, -1.3), (0, 2.7), MUTE, .8, 7); arr(ax, (-2.4, 0), (2.4, 0), MUTE, .8, 7); label(ax, .08, 2.55, "time", color=MUTE, fontsize=8); label(ax, 2.36, -.28, "space", color=MUTE, fontsize=8, ha="right")
    for j, (x, t) in enumerate(ev):
        X, T = g * (x - v * t), g * (t - v * x); c = RED if j > 2 else BLUE; ax.scatter([X], [T], s=30, color=c, marker="D" if j > 2 else "o", zorder=5, lw=0)
    p = [(g * (x - v * t), g * (t - v * x)) for x, t in ev[3:]]; line(ax, *zip(*p), RED, 1, ls=(0, (2, 2)))
save(f, "boost-p")
# --- triangle and E(p)
f = fig(6.5, 2.6); ax = flat(f, [0, .02, .42, .96], (-.6, 5.3), (-.9, 3.9)); P = np.array([[0, 0], [4, 0], [4, 3], [0, 0]]); ax.fill(P[:, 0], P[:, 1], color=FILL); line(ax, P[:, 0], P[:, 1], INK, 1.6); line(ax, [3.7, 3.7, 4], [0, .3, .3], INK, .8); ctr(ax, 2, -.4, "momentum p"); label(ax, 4.15, 1.5, "mass m", va="center"); ax.text(1.75, 1.75, "energy E", rotation=36.9, ha="center", va="center", fontsize=8.5, color=INK)
ax = f.add_axes([.52, .17, .46, .78]); p = np.linspace(0, 3, 200); ax.set_xlim(0, 3.05); ax.set_ylim(0, 3.7)
for m, c in ((0, GOLD), (1, BLUE), (2, BLUE)): line(ax, p, np.hypot(p, m), c, 1.8)
label(ax, 1.55, 1.25, "m = 0 (light)", color=GOLD, va="center"); label(ax, .08, 1.22, "m = 1"); label(ax, .08, 2.22, "m = 2"); ax.set_xlabel("momentum p"); ax.set_ylabel("energy E"); save(f, "triangle")
# --- invariant mass
f = fig(6.5, 2.7)
for i, v in enumerate((0, .5, .85)):
    ax = flat(f, [i * .337, .2, .326, .7], (-70, 175), (-85, 85), "parent at rest" if not v else f"parent moving at {v:g} c"); g = 1 / np.sqrt(1 - v*v); th = np.radians(65); E0 = 62.5; dot(ax, (0, 0), VIOLET, 60); Es = []
    for s in (1, -1):
        px, py = s * E0 * np.cos(th), s * E0 * np.sin(th); X, E = g * (px + v * E0), g * (E0 + v * px); Es.append((E, X, py)); arr(ax, (0, 0), (X, py), GOLD, 1.8, 11); ctr(ax, X + 4, py + 11 * s, f"{E:.0f} GeV")
    if v: arr(ax, (-68, 0), (-14, 0), VIOLET, 1.2)
    S = sum(e for e, _, _ in Es); PX = sum(x for _, x, _ in Es); PY = sum(y for _, _, y in Es); ax.text(.5, -.1, f"total energy {S:.0f}, momentum {abs(PX):.0f}\ninvariant mass {np.sqrt(S*S-PX*PX-PY*PY):.0f} GeV", transform=ax.transAxes, ha="center", va="top", fontsize=8.5, color=INK)
save(f, "decay")
