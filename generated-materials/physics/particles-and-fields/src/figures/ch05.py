from _c import *
rng = np.random.default_rng(2)
# --- springs
f = fig(6.5, 2.9); ax = flat(f, [0, 0, 1, 1], (0, 13), (-.2, 6.2), eq=False)
def spring(a, b, n=5, w=.09): t = np.linspace(0, 1, 60); d = np.array(b) - a; L = np.hypot(*d); q = np.array([-d[1], d[0]]) / L; s = np.sin(2 * np.pi * n * t) * w * (t > .12) * (t < .88); p = np.array(a) + np.outer(t, d) + np.outer(s, q); line(ax, p[:, 0], p[:, 1], MUTE, .8)
for y0, N in ((4.9, 10), (2.8, 28), (.8, 0)):
    x = np.linspace(.3, 12.7, N or 400); y = y0 + .62 * np.exp(-((x - 5) / 1.9)**2) * np.cos(1.6 * (x - 5)); ax.plot([.3, 12.7], [y0 - .75] * 2, color=GRID, lw=1.2)
    if N:
        for a, b in zip(range(N - 1), range(1, N)): spring((x[a], y[a]), (x[b], y[b]), 5 if N < 20 else 3, .1 if N < 20 else .06)
        for a in range(N): spring((x[a], y0 - .75), (x[a], y[a]), 4, .07) if N < 20 else ax.plot([x[a]] * 2, [y0 - .75, y[a]], color=GRID, lw=.6)
        ax.scatter(x, y, s=70 if N < 20 else 18, color=BLUE, zorder=5, lw=0)
    else: ax.fill_between(x, y0 - .75, y, color=BLUE, alpha=.15, lw=0); line(ax, x, y, BLUE, 2.4)
label(ax, 9.9, 5.75, "masses on springs", color=MUTE); label(ax, 9.9, 3.45, "finer", color=MUTE); label(ax, 9.9, 1.4, "a field, φ(x)", color=MUTE); save(f, "chain")
# --- pluck in time
f = fig(6.5, 2.9); N, dx, dt = 600, .1, .08; x = (np.arange(N) - N // 2) * dx
for i, m in enumerate((0., .5, 1.5)):
    ph = np.exp(-(x / 1.)**2); old = ph.copy(); out = []; lap = lambda p: (np.roll(p, 1) - 2*p + np.roll(p, -1)) / dx**2; old = ph + dt*dt/2 * (lap(ph) - m*m*ph)
    for s in range(312): out.append(ph); ph, old = 2*ph - old + dt*dt * (lap(ph) - m*m*ph), ph
    ax = f.add_axes([.05 + i * .32, .15, .305, .75]); ax.set_title(f"mass {m:g}", fontweight="normal", fontsize=8.5); ax.imshow(np.array(out), cmap=diverge, vmin=-.6, vmax=.6, extent=[-30, 30, 0, 25], aspect="auto", interpolation="bilinear"); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("position"); ax.plot([0, 25], [0, 25], color=INK, lw=.8, ls=(0, (3, 3))); ax.plot([0, -25], [0, 25], color=INK, lw=.8, ls=(0, (3, 3))); ax.set_xlim(-26, 26)
    if not i: ax.set_ylabel("time")
save(f, "ripple-p")
# --- dispersion
f = fig(6.5, 2.7); ax = f.add_axes([.08, .17, .6, .78]); k = np.linspace(-3, 3, 300)
for m, c in ((0, GOLD), (1, BLUE), (2, BLUE)): line(ax, k, np.sqrt(k*k + m*m), c, 1.9, ls="-" if m else (0, (4, 3)))
for m in (1, 2): arrow(ax, (0, 0), (0, m), arrowstyle="<|-|>") if m == 1 else None; label(ax, 0, m + .14, f"m = {m}", ha="center")
label(ax, .12, .45, "gap = mass", va="center", bbox=dict(fc=PAPER, ec="none", pad=1)); label(ax, 3.08, 3.0, "m = 0, light", color=GOLD, va="center", clip_on=False); label(ax, 3.08, 3.65, "m = 2", va="center", clip_on=False); ax.set_xlabel("wave number k (momentum)"); ax.set_ylabel("frequency ω (energy)"); ax.set_ylim(0, 3.8); ax.set_xlim(-3, 3); save(f, "dispersion")
# --- ladders per mode
f = fig(6.5, 3.0); ax = flat(f, [0, 0, 1, 1], (0, 13), (-1.3, 5.6), eq=False); occ = [0, 1, 0, 2, 0]
for i, (k, n) in enumerate(zip((0.4, .9, 1.4, 1.9, 2.4), occ)):
    x0 = .8 + i * 2.5; w = np.sqrt(k*k + 1) * .85; q = np.linspace(0, 1.7, 200); line(ax, x0 + q, -.55 + .28 * np.sin(2 * np.pi * (i + 1) * q / 1.7), BLUE, 1.5); ctr(ax, x0 + .85, -1.15, ["long wave", "", "", "", "short wave"][i], color=MUTE, fontsize=8)
    for j in range(6):
        y = (j + .5) * w
        if y < 5.2: ax.plot([x0, x0 + 1.7], [y, y], color=MUTE if j != n else RED, lw=1 if j != n else 2.4)
    dot(ax, (x0 + .85, (n + .5) * w), RED, 60); ctr(ax, x0 + .85, 5.4, ["no particle", "1 particle", "none", "2 particles", "none"][i], color=RED if n else MUTE)
save(f, "quanta")
# --- vacuum
f = fig(6.5, 3.1); n = 256; kx = np.fft.fftfreq(n) * n; KX, KY = np.meshgrid(kx, kx); k = np.hypot(KX, KY); w = np.sqrt(k*k + 4.); z = np.fft.fft2(rng.normal(size=(n, n)))
for i, (c, t) in enumerate(((10, "waves down to 1/10 of the width"), (80, "down to 1/80"))): p = np.fft.ifft2(z * (k <= c) / np.sqrt(2 * w)).real; print("vac", p.std()); ax = bare(f.add_axes([i * .505, 0, .495, .92]), t); ax.imshow(p, cmap=diverge, vmin=-.16, vmax=.16, interpolation="bilinear" if i == 0 else "nearest", aspect="auto")
save(f, "vacuum")
# --- the pulls on one mass
f = fig(6.5, 2.35)
for i, (h, t, force) in enumerate(((4, "level with its neighbours", "neighbours: 0"), (2, "it sags below them", "neighbours: +1 + 3 = +4"), (2, "the same, with the tie", "+4 from them, −1 from the tie"))):
    ax = flat(f, [i * .338, .13, .325, .74], (-.7, 2.7), (-.5, 6.2), t, eq=False); ax.plot([-.5, 2.5], [0, 0], color=MUTE, lw=1.2); y = (3, h, 5)
    if h != 4: line(ax, [0, 2], [3, 5], MUTE, .9, ls=(0, (3, 3)))
    for a in (0, 1): p, q = np.array([a, y[a]], float), np.array([a + 1, y[a + 1]], float); u = np.linspace(0, 1, 90); s = np.sin(2 * np.pi * 6 * u) * .22 * (u > .1) * (u < .9); line(ax, p[0] + u * (q - p)[0], p[1] + u * (q - p)[1] + s, MUTE, .8)
    if i == 2: u = np.linspace(0, 1, 90); line(ax, 1 + .06 * np.sin(2 * np.pi * 5 * u) * (u > .1) * (u < .9), u * h, MUTE, .8)
    for a in range(3): dot(ax, (a, y[a]), BLUE, 95); label(ax, a + (.17 if a else -.12), y[a] - .75 if a == 1 else y[a] + .5, str(y[a]))
    if i: arrow(ax, (1, h + .35), (1, h + (2.9 if i == 1 else 2.2)), color=RED, lw=2, mutation_scale=12)
    f.text(i * .338 + .02, .05, force, fontsize=8.5, color=RED if i else INK)
save(f, "pulls")
# --- two masses, two notes
f = fig(6.5, 3.2)
def two(r, a, b, t, c=BLUE):
    ax = flat(f, r, (-.6, 1.6), (-1.5, 2.6), t, eq=False); line(ax, [-.45, 1.45], [0, 0], GRID, 1.2); u = np.linspace(0, 1, 90); w = np.sin(2 * np.pi * 6 * u) * (u > .12) * (u < .88)
    line(ax, u, a + (b - a) * u + .13 * w, MUTE, .8)
    for x, h in ((0, a), (1, b)): (line(ax, x + .035 * w, h * u, MUTE, .8) if h else None); dot(ax, (x, h), c, 100)
two([.02, .52, .27, .4], 2, 0, "lift one mass by 2"); two([.37, .52, .27, .4], 1, 1, "in step: frequency 1", TEAL); two([.71, .52, .27, .4], 1, -1, "opposite: frequency 2", VIOLET); f.text(.325, .69, "=", fontsize=15, ha="center"); f.text(.675, .69, "+", fontsize=15, ha="center")
ax = f.add_axes([.06, .11, .92, .33]); q = np.linspace(0, 4 * np.pi, 500); line(ax, q, 0 * q, GRID, 1); line(ax, q, np.cos(q), TEAL, 1.2); line(ax, q, np.cos(2 * q), VIOLET, 1.2); line(ax, q, np.cos(q) + np.cos(2 * q), BLUE, 2.4); ax.set_xlim(0, 4 * np.pi); ax.set_ylim(-1.6, 2.2); ax.set_yticks([0]); ax.set_xticks([]); ax.set_xlabel("time"); ax.set_ylabel("height"); label(ax, 6.75, 1.75, "the left mass", color=BLUE); label(ax, 3.3, 1.12, "opposite", color=VIOLET); label(ax, np.pi, -1.38, "in step", color=TEAL, ha="center")
save(f, "pair")
# --- a row of nine masses with fixed ends: heights, and the energy in each of its nine waves (same model as the live figure "rowwaves")
M, KAP, TIE = 9, 1.0, .15; j = np.arange(1, M + 1); S = np.sqrt(2 / (M + 1)) * np.sin(np.pi * np.outer(j, j) / (M + 1)); W2 = TIE + 4 * KAP * np.sin(np.pi * j / 2 / (M + 1))**2
def row(lam, T, y, h=.01):
    v = np.zeros(M); out = []
    acc = lambda y: KAP * (np.r_[0, y[:-1]] + np.r_[y[1:], 0] - 2 * y) - TIE * y - lam * y**3
    for s in range(int(T / h) + 1):
        if s % 10 == 0: q, p = S @ y, S @ v; out.append((s * h, y.copy(), (p * p + W2 * q * q) / 2))
        v += h / 2 * acc(y); y += h * v; v += h / 2 * acc(y)
    return out
calm = row(0, 9, np.eye(M)[2]); f = fig(6.5, 3.3)
for i, n in enumerate((0, 40, 90)):
    t, y, e = calm[n]; ax = flat(f, [.02, .67 - i * .32, .53, .27], (-.3, 10.3), (-1.15, 1.25), "the row" if not i else None, eq=False); line(ax, [0, 10], [0, 0], GRID, 1); line(ax, range(11), np.r_[0, y, 0], MUTE, 1); ax.scatter(j, y, s=42, color=BLUE, zorder=5, lw=0); label(ax, 7.6, .8, "just plucked" if not i else f"time {t:g}", color=MUTE)
    ax = f.add_axes([.62, .69 - i * .32, .36, .23]); ax.bar(j, e, .62, color=BLUE); ax.set_ylim(0, .56); ax.set_yticks([]); ax.set_xticks(j if i == 2 else []); (ax.set_title("energy in each wave", fontweight="normal", fontsize=8.5) if not i else None); (ax.set_xlabel("number of half-waves") if i == 2 else None)
save(f, "rowwaves-p")
# --- interaction: energy moves between the waves
f = fig(6.5, 2.6); one = 1.6 * S[2]      # start with wave 3 alone
calm, stiff = row(0, 80, one.copy()), row(3, 80, one.copy())
for i, (run, t) in enumerate(((calm, "plain springs"), (stiff, "a tie that stiffens when stretched"))):
    ax = f.add_axes([.07 + i * .49, .17, .43, .7]); ax.set_title(t, fontweight="normal", fontsize=8.5); T = np.array([r[0] for r in run]); E = np.array([r[2] for r in run]); c = np.cumsum(np.vstack([np.zeros(M), E]), axis=0); T, E = T[30:-30], (c[61:] - c[:-61]) / 61      # mean over 6 units of time, about one swing
    for n, c in ((2, BLUE), (0, RED), (4, TEAL)): line(ax, T, E[:, n], c, 1.5)
    ax.set_xlim(0, 80); ax.set_ylim(-.03, 2.05); ax.set_xticks([]); ax.set_yticks([0]); ax.set_xlabel("time"); (ax.set_ylabel("energy in one wave") if not i else None)
    if not i:
        label(ax, 5, 1.31, "wave 3", color=BLUE); label(ax, 5, .06, "all others: nothing", color=MUTE)
    else: label(ax, 5, 1.78, "wave 3", color=BLUE); k = E[:, 0].argmax(); label(ax, T[k], E[k, 0] + .06, "wave 1", color=RED, ha="right"); label(ax, 17, .16, "wave 5", color=TEAL)
save(f, "mix")
