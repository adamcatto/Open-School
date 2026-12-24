from _c import *
# --- light clock
f = fig(6.5, 2.35); ax = flat(f, [0, 0, 1, 1], (0, 13), (-.6, 4.1)); h = 3.
for x in (1.2,): 
    line(ax, [x-.7, x+.7], [0, 0], INK, 3); line(ax, [x-.7, x+.7], [h, h], INK, 3); arr(ax, (x-.12, .05), (x-.12, h-.05), GOLD); arr(ax, (x+.12, h-.05), (x+.12, .05), GOLD); ctr(ax, x, -.42, "at rest: up and down")
v = .8; dx = h * v / np.sqrt(1 - v*v); x0 = 4.0
for i in range(3):
    x = x0 + i * dx; a = [.35, .65, 1][i]; line(ax, [x-.7, x+.7], [0, 0], INK, 3, alpha=a); line(ax, [x-.7, x+.7], [h, h], INK, 3, alpha=a)
arr(ax, (x0, .05), (x0 + dx, h - .05), GOLD); arr(ax, (x0 + dx, h - .05), (x0 + 2 * dx, .05), GOLD); ctr(ax, x0 + dx, -.42, "at 0.8 c: up and down again, on a longer path"); arr(ax, (x0 + .9, 3.7), (x0 + 2.6, 3.7), MUTE); label(ax, x0 + 2.75, 3.7, "motion", color=MUTE, va="center")
line(ax, [x0, x0], [.1, h], MUTE, .8, ls=(0, (3, 3))); label(ax, x0 - .18, h / 2, "h", ha="right", va="center"); ctr(ax, x0 + dx * .43 + .55, h * .4, "5/3 h"); line(ax, [x0 + .75, x0 + dx - .75], [0, 0], MUTE, .8, ls=(0, (3, 3))); ctr(ax, x0 + dx / 2, .24, "4/3 h"); save(f, "clock")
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

# --- how many muons are left on the way down
f = fig(6.5, 2.7); ax = f.add_axes([.09, .17, .88, .78]); g = 4 / .10566; v = np.sqrt(1 - 1 / g**2); d = np.linspace(0, 15, 400); t = d * 1e3 / (v * 2.998e8) / 2.197e-6
line(ax, d, 100 * np.exp(-t / g), BLUE, 2.2); line(ax, d, 100 * np.exp(-t), MUTE, 2.2, ls=(0, (4, 2))); ax.set_xlim(0, 15); ax.set_ylim(0, 104); ax.set_xticks(range(0, 16, 3), [f"{15 - k}" for k in range(0, 16, 3)])
ax.set_xlabel("height above the ground (km)"); ax.set_ylabel("muons left (%)"); label(ax, 7.4, 80, "if moving clocks run slow", color=BLUE, weight="bold"); label(ax, 2.2, 22, "if time were the same for everyone", color=MUTE, weight="bold"); label(ax, 14.8, 45, "55% reach the ground", color=BLUE, ha="right"); save(f, "survival")
# --- light clocks at three speeds, all watched for the same time: six beats of a clock at rest
f = fig(6.5, 3.5); h = 1.
for i, v in enumerate((.3, .6, .9)):
    ax = flat(f, [.0, .68 - i * .325, 1, .30], (-1.9, 7.2), (-.35, 1.3)); g = 1 / np.sqrt(1 - v*v); n = 6 / g; k = np.append(np.arange(0, np.floor(n) + 1), n); xs = k * g * v; ys = np.abs((k + 1) % 2 - 1); line(ax, [-.18, 6 * v + .3], [0, 0], GRID, 2); line(ax, [-.18, 6 * v + .3], [h, h], GRID, 2)
    line(ax, xs, ys, GOLD, 1.8); dot(ax, (xs[-1], ys[-1]), GOLD, 26); label(ax, -1.85, .62, f"at {v:g} c", weight="bold", va="center"); label(ax, -1.85, .28, f"{n:.1f} beats", va="center")
save(f, "lightclock-p")
# --- one flash in a carriage, for two observers (length 300 m for the passengers, 180 m for the platform)
f = fig(6.5, 3.3)
def wagon(ax, x, w, y, a=1, c=BLUE): ax.add_patch(plt.Rectangle((x - w / 2, y), w, .62, fc=FILL, ec=c, lw=1.4, alpha=a))
for i, title in enumerate(("For the passengers", "For people on the platform")):
    ax = flat(f, [[0, .39][i], 0, [.36, .61][i], .92], [(-1.75, 1.75), (-1.35, 4.6)][i], (-.75, 3.75), title, eq=False); w = [3, 1.8][i]; v = [0, .8][i]
    for j, (t, y) in enumerate(((0, 2.75), (.5, 1.35), ((1.5, 4.5)[i], -.05))):
        x = v * t; wagon(ax, x, w, y); q = y + .31
        for s in (-1, 1):
            X = s * t; wall = x + s * w / 2; hit = X >= wall if s > 0 else X <= wall
            if hit: ax.scatter([wall], [q], s=90, marker="*", color=RED, zorder=6, lw=0)
            else: dot(ax, (X, q), GOLD, 34); t and arr(ax, (X - .0 * s, q), (X + .3 * s, q), GOLD, 1.3, 8)
        if j == 0 and not i: label(ax, 0, y - .1, "flash", ha="center", va="top")
        if i and j < 2: arr(ax, (x + w / 2 + .12, y + .31), (x + w / 2 + .62, y + .31), BLUE, 1.2, 8)
        if not i and j == 1: label(ax, 0, y - .1, "on its way", ha="center", va="top")
        if not i and j == 2: label(ax, 0, y - .1, "both walls together", ha="center", va="top")
        if i: label(ax, [0, .4, 3.35][j], y - .1, ["flash", "back wall is hit first", "front wall is hit later"][j], ha="center", va="top")
save(f, "train")
# --- what stays the same: circle and hyperbola
f = fig(6.5, 2.9); ax = flat(f, [.02, 0, .44, .92], (-1.1, 6.2), (-1, 6.3), "Turn the map"); a = np.linspace(-.12, np.pi / 2 + .12, 100); line(ax, 5 * np.cos(a), 5 * np.sin(a), GRID, 2)
arr(ax, (0, -.6), (0, 6.1), MUTE, .8, 7); arr(ax, (-.6, 0), (6.1, 0), MUTE, .8, 7); label(ax, .12, 5.95, "north", color=MUTE, va="center"); label(ax, 6.1, -.4, "east", color=MUTE, ha="right", va="center")
for (x, y), s in (((4, 3), "4 and 3"), ((1.4, 4.8), "1.4 and 4.8")): line(ax, [0, x], [0, y], BLUE, 1.3, ls=(0, (3, 2))); dot(ax, (x, y), BLUE, 40); label(ax, x + .22, y + .22, s)
ax.text(2.25, 1.35, "always 5", rotation=36.9, ha="center", va="center", fontsize=8.5, color=INK)
ax = flat(f, [.52, 0, .46, .92], (-1.9, 1.95), (-.3, 2.6), "Change your speed"); s = np.linspace(-1.35, 1.35, 100); line(ax, np.sinh(s), np.cosh(s), GRID, 2); line(ax, [0, 1.95], [0, 1.95], GOLD, 1.1); line(ax, [0, -1.9], [0, 1.9], GOLD, 1.1); label(ax, 1.55, 1.38, "light", color=GOLD)
arr(ax, (0, -.2), (0, 2.5), MUTE, .8, 7); arr(ax, (-1.8, 0), (1.9, 0), MUTE, .8, 7); label(ax, .06, 2.42, "time", color=MUTE, va="center"); label(ax, 1.9, -.16, "space", color=MUTE, ha="right", va="center")
for (x, y), s, o, k in (((0, 1), "time 1,\ndistance 0", (.07, .42), "left"), ((4/3, 5/3), "time 5/3,\ndistance 4/3", (-.1, .33), "right")): line(ax, [0, x], [0, y], BLUE, 1.3, ls=(0, (3, 2))); dot(ax, (x, y), BLUE, 40); label(ax, x + o[0], y + o[1], s, ha=k, va="center")
label(ax, -1.15, 2.02, "always one beat", ha="center"); save(f, "turn")
# --- how to read a spacetime diagram
f = fig(4.6, 3.3); ax = flat(f, [.0, 0, 1, 1], (-3.6, 3.9), (-.75, 4.35)); ax.fill([0, 3.5, -3.5], [0, 3.5, 3.5], color=FILL, lw=0)
arr(ax, (-3.4, 0), (3.6, 0), MUTE, .8, 7); label(ax, 3.6, -.3, "distance (light-seconds)", color=MUTE, ha="right", va="center"); label(ax, -.12, 4.15, "time (seconds)", color=MUTE, ha="center", va="center")
for k in (1, 2, 3): label(ax, -.12, k, str(k), color=MUTE, ha="right", va="center", fontsize=8)
for k in (-3, -2, -1, 1, 2, 3): line(ax, [k, k], [-.06, .06], MUTE, .8)
line(ax, [0, 0], [0, 3.8], BLUE, 2); line(ax, [0, 1.75], [0, 3.5], BLUE, 2); line(ax, [0, 3.5], [0, 3.5], GOLD, 2); line(ax, [0, -3.5], [0, 3.5], GOLD, 2); dot(ax, (0, 0), INK, 36); label(ax, -.2, -.3, "you, here and now", ha="right", va="center")
label(ax, .06, 3.72, "sitting still", color=BLUE, va="center"); label(ax, 1.55, 3.68, "at half c", color=BLUE, va="center"); label(ax, 3.5, 3.68, "light", color=GOLD, ha="center", va="center"); label(ax, -3.4, 3.68, "light", color=GOLD, ha="center", va="center"); ctr(ax, -1.25, 2.6, "within reach"); ctr(ax, 2.75, 1.2, "too far away\nto reach in time", color=MUTE); save(f, "worldlines")
# --- twins
f = fig(4.6, 3.3); ax = flat(f, [0, 0, 1, 1], (-6, 9.5), (-.9, 11)); line(ax, [0, 0], [0, 10], BLUE, 2.2); line(ax, [0, 4, 0], [0, 5, 10], RED, 2.2); line(ax, [4, 4], [0, 10], GRID, 1.4)
for k in range(11): dot(ax, (0, k), BLUE, 20)
for k in range(7): x, y = (4 * k / 3, 5 * k / 3) if k <= 3 else (4 * (6 - k) / 3, 5 * k / 3); ax.scatter([x], [y], s=34, marker="D", color=RED, zorder=6, lw=0)
label(ax, -.35, 5, "stays on Earth:\n10 years", color=BLUE, ha="right", va="center"); label(ax, 4.35, 5, "travels at 0.8 c:\n3 + 3 = 6 years", color=RED, va="center"); label(ax, 4.0, -.4, "star, 4 light-years away", color=MUTE, ha="center", va="center"); label(ax, 0, -.4, "Earth", color=MUTE, ha="center", va="center"); label(ax, 0, 10.5, "they meet again", ha="center", va="center"); label(ax, 4.2, 8.9, "one mark for each\nyear on their clock", color=MUTE, va="center"); save(f, "twins")
# --- two lumps stick
f = fig(6.5, 2.0)
for i, title in enumerate(("Before", "After")):
    ax = flat(f, [i * .56, 0, [.56, .44][i], .9], [(-3.1, 3.1), (-2.4, 2.4)][i], (-1.5, 1.2), title)
    if not i:
        for s in (-1, 1): dot(ax, (2 * s, .2), BLUE, 520); arr(ax, (2 * s - .45 * s, .2), (.55 * s, .2), BLUE, 1.6, 11); label(ax, 2 * s, -.55, "mass 1\nenergy 1.25", ha="center", va="top"); label(ax, 1.05 * s, .5, "0.6 c", ha="center")
        label(ax, 0, -.78, "+", ha="center", va="center", fontsize=11)
    else: dot(ax, (-.12, .2), BLUE, 620); dot(ax, (.12, .2), BLUE, 620); label(ax, 0, -.55, "at rest, energy 2.5\nso its mass is 2.5", ha="center", va="top")
save(f, "stick")
# --- pushing harder
f = fig(4.6, 2.7); ax = f.add_axes([.12, .17, .85, .8]); K = np.linspace(0, 4, 400); line(ax, K, np.sqrt(2 * K), MUTE, 1.8, ls=(0, (4, 2))); line(ax, K, np.sqrt(1 - 1 / (1 + K)**2), BLUE, 2.2); line(ax, [0, 4], [1, 1], GOLD, 1.2); ax.set_xlim(0, 4); ax.set_ylim(0, 1.75)
label(ax, 3.95, 1.04, "speed of light", color=GOLD, ha="right"); label(ax, 1.42, 1.56, "school formula", color=MUTE, ha="left"); label(ax, 1.6, .8, "what really happens", color=BLUE); ax.set_xlabel("kinetic energy (in units of m c²)"); ax.set_ylabel("speed (in units of c)"); save(f, "limit")
