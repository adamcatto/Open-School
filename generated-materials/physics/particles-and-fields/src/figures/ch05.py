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
