from _c import *
import rayleigh_curse as rc
# --- landscape: resolution against collecting area
f = fig(6.5, 3.9); ax = f.add_axes([.1, .13, .88, .82]); ax.set_xscale("log"); ax.set_yscale("log")
T = [("eye", 3.8e-5, 60, MUTE, 1, 0), ("Galileo 1609", 1.8e-4, 10, BLUE, 1, 0), ("Hubble", 4.0, .047, RED, -1, 0), ("JWST (2 µm)", 25.4, .068, RED, 1, -1), ("Roman", 3.6, .11, RED, -1, 0), ("Rubin", 32.4, .75, BLUE, 1, 0), ("Keck + AO", 76, .045, BLUE, 1, 0), ("ELT + AO", 978, .0087, BLUE, -1, 1), ("GMT + AO", 368, .014, BLUE, -1, 0), ("VLTI", 201, .0025, BLUE, 1, 0), ("CHARA", 4.9, 3e-4, BLUE, 1, 0), ("Chandra", .08, .5, VIOLET, 1, 0), ("Fermi (1 GeV)", .8, 2900, VIOLET, -1, 0), ("VLA", 1.33e4, .04, TEAL, 1, -1), ("ALMA", 6.6e3, .01, TEAL, 1, 0), ("SKA-Mid", 3.3e4, .03, TEAL, 1, 0), ("FAST", 7.1e4, 170, TEAL, 1, 0), ("Green Bank", 7.85e3, 12, TEAL, 1, 0), ("EHT", 7e3, 2.2e-5, TEAL, 1, 0)]
for n, a, r, c, s, d in T: ax.plot(a, r, "o", color=c, ms=7, mec=PAPER, mew=1.3, zorder=4); label(ax, a * (1.35 if s > 0 else .74), r * {0: 1, -1: 2.0, 1: .6}[d], n, ha="left" if s > 0 else "right", va="center", fontsize=8)
ax.set_xlim(1e-5, 2e6); ax.set_ylim(2e4, 8e-6); ax.set_yticks([3600, 60, 1, 1e-3, 1e-5 * 2], ["1°", "1′", "1″", "1 mas", "20 µas"]); ax.minorticks_off(); ax.set_xticks([1e-4, 1e-2, 1, 1e2, 1e4, 1e6], ["1 cm²", "100 cm²", "1 m²", "100 m²", "10⁴ m²", "10⁶ m²"]); ax.set_xlabel("collecting area: how faint"); ax.set_ylabel("finest detail: how sharp"); ax.grid()
for i, (t, c) in enumerate([("optical and infrared, ground", BLUE), ("optical and infrared, space", RED), ("radio", TEAL), ("X-ray and gamma ray", VIOLET)]): ax.plot(1.6e-5, 10**(-1.6 - i * .55), "o", color=c, ms=6); label(ax, 2.4e-5, 10**(-1.6 - i * .55), t, va="center", fontsize=8)
save(f, "landscape")
# --- Fisher information
rng = np.random.default_rng(0); s = np.linspace(.02, 6, 120); I = np.array([rc.fisher_direct(a) for a in s]); f = fig(6.5, 2.7); ax = f.add_axes([.07, .18, .4, .72]); ax.plot(s, 4 * I, color=BLUE); ax.axhline(1, color=RED, lw=2); ax.set_ylim(0, 1.12); ax.set_xlim(0, 6); ax.set_title("Information per photon (quantum limit = 1)"); ax.set_xlabel("separation (PSF σ)"); label(ax, .12, 1.03, "any measurement physics allows"); label(ax, 2.35, .55, "camera"); ax.axvline(2.9, ymax=.45, color=MUTE, lw=1.3, ls=(0, (5, 3))); label(ax, 2.98, .06, "Rayleigh")
ax = f.add_axes([.58, .18, .41, .72]); S = [.15, .3, .5, .75, 1, 1.5, 2, 3, 4]; R = np.array([rc.simulate(a, 2000, 120, rng) for a in S]); ax.plot(S, R[:, 0], "o-", color=BLUE, ms=5, mec=PAPER, lw=1.4); ax.plot(S, R[:, 1], "o-", color=RED, ms=5, mec=PAPER, lw=1.4); ax.plot(S, S, color=MUTE, lw=1.2, ls=(0, (5, 3))); ax.set_ylim(0, .3); ax.set_xlim(0, 4.1); label(ax, 1.0, .125, "camera"); label(ax, 2.2, .012, "sorter of shapes"); label(ax, .32, .26, "error = separation", color=MUTE); ax.set_xlabel("separation (PSF σ)"); ax.set_title("Error with 2,000 photons (simulated)"); save(f, "fisher")

# --- what a sorter sees: the wave of a star that stands a little to one side
x = np.linspace(-4.5, 4.5, 400); sep = .5; psi = lambda q: np.exp(-q**2 / 4); f = fig(6.5, 2.35); e = sep / 4
for i, (d, t) in enumerate([(0, "Star in the middle"), (e * 2, "Star a little to the right")]):
    ax = f.add_axes([.01 + i * .235, .2, .215, .62]); ax.axhline(0, color=GRID, lw=.7); ax.plot(x, psi(x - d), color=BLUE, lw=1.6); ax.plot(x, e * x * psi(x), color=RED, lw=1.6) if i else None; ax.set_ylim(-.3, 1.12); ax.set_xticks([]); ax.set_yticks([]); [z.set_visible(False) for z in ax.spines.values()]; ax.set_title(t, fontsize=8.6)
    label(ax, 0, -.4, "one bell" if not i else "= the bell + a small wave (red)", ha="center", fontsize=8)
ax = f.add_axes([.52, .2, .2, .62]); ax.plot(x, rc.g(x), color=GOLD, lw=1.4, ls="--"); ax.plot(x, (rc.g(x - sep / 2) + rc.g(x + sep / 2)) / 2, color=BLUE, lw=1.4); ax.set_ylim(-.1, .45); ax.set_xticks([]); ax.set_yticks([]); [z.set_visible(False) for z in ax.spines.values()]; ax.set_title("Camera", fontsize=8.6); label(ax, 0, -.14, "two stars, or one (broken)?", ha="center", fontsize=8)
ax = f.add_axes([.78, .2, .21, .62]); ax.set_title("Sorter: photons per box", fontsize=8.6); n1 = 2000 * sep**2 / 16
for j, (a, b, c) in enumerate([(2000, 0, GOLD), (2000 - n1, n1, BLUE)]):
    for k, v in enumerate((a, b)): ax.add_patch(plt.Rectangle((k * 1.1, 1.1 - j * 1.05), 1, .85, fc=FILL, ec=c, lw=1.2)); label(ax, k * 1.1 + .5, 1.52 - j * 1.05, f"{v:,.0f}", ha="center", va="center", fontsize=9.5, fontweight="bold")
    label(ax, -.08, 1.52 - j * 1.05, ["one", "two"][j], ha="right", va="center", fontsize=8)
ax.set_xlim(-.55, 2.15); ax.set_ylim(0, 2); bare_ = [z.set_visible(False) for z in ax.spines.values()]; ax.set_xticks([]); ax.set_yticks([]); label(ax, .5, -.12, "bell", ha="center", fontsize=8); label(ax, 1.6, -.12, "small wave", ha="center", fontsize=8); save(f, "shapes")
# --- printed twin of the live comparison
rng = np.random.default_rng(4); xx = rc.x; f = fig(6.5, 2.5)
for i, s0 in enumerate((0, .5, 1, 3)):
    p = rc.image(s0) * rc.dx; p /= p.sum(); cam = [rc.minimize_scalar(lambda q: -(n * np.log(rc.image(q))).sum(), bounds=(0, 6), method="bounded").x for n in rng.multinomial(2000, p, 40)]; so = 4 * np.sqrt(rng.poisson(2000 * s0**2 / 16, 40) / 2000)
    ax = f.add_axes([.05 + i * .245, .12, .2, .74]); ax.axhline(s0, color=GOLD, ls="--", lw=1.4); ax.plot(np.linspace(.05, .85, 40), cam, "o", color=BLUE, ms=3); ax.plot(np.linspace(1.15, 1.95, 40), so, "o", color=RED, ms=3); ax.set_xticks([.45, 1.55], ["camera", "sorter"]); ax.set_xlim(0, 2); ax.set_ylim(*[(-.04, 1), (-.04, 1), (0, 1.5), (0, 4)][i]); ax.set_title(f"truth: {s0:g} σ"); ax.tick_params(length=0); print(s0, [f"{np.sqrt(np.mean((np.array(q) - s0)**2)):.3f}" for q in (cam, so)])
save(f, "split-p")
# --- printed twin of the design figure
import design as de
f = fig(6.5, 2.9); ax = f.add_axes([.07, .16, .4, .74]); d = np.linspace(4.6, 32, 200); ax.plot(d, 1000 / d, color=BLUE); label(ax, 7.4, 158, "an Earth beside a Sun", color=BLUE)
for D, c in ((4, RED), (6, GOLD), (10, TEAL)): r = de.reach(D, 760e-9); ax.plot([0, r], [1000 / r] * 2, color=c, lw=1.3, ls="--"); ax.plot(r, 1000 / r, "o", color=c, ms=6, mec=PAPER); label(ax, r + .5, 1000 / r + 6, f"{D} m: {de.SHARE * de.STARS * (r / 10)**3:.0f} planets", color=c)
ax.set_xlim(0, 32); ax.set_ylim(0, 215); ax.set_xlabel("distance of the star (parsecs)"); ax.set_title("Angle from the star (mas)"); label(ax, .6, 6, "below its broken line, a telescope is blind", color=MUTE, fontsize=7.8)
ax = f.add_axes([.58, .16, .41, .74]); ax.set_yscale("log")
for D, c in ((4, RED), (6, GOLD), (10, TEAL)): r = de.reach(D, 760e-9); q = np.linspace(2, r, 100); ax.plot(q, de.hours(D, q), color=c); ax.plot(r, de.hours(D, r), "o", color=c, ms=6, mec=PAPER); label(ax, r, 112, f"{D} m", ha="center", color=c)
ax.set_ylim(1, 300); ax.set_xlim(0, 32); ax.set_yticks([1, 10, 100], ["1", "10", "100"]); ax.minorticks_off(); ax.grid(axis="y"); ax.set_xlabel("distance of the star (parsecs)"); ax.set_title("Hours for one spectrum"); save(f, "mission-p")
# --- an error budget drawn as areas
B = [("actuator spacing", 110, BLUE), ("loop delay", 90, TEAL), ("sensor noise", 80, GOLD), ("polishing", 60, VIOLET), ("vibration", 50, RED), ("rest: camera and sensor differ", 40, MUTE)]; f = fig(6.5, 2.5); tot = sum(v * v for _, v, _ in B)
for r, (t, ch) in enumerate([("As planned", {}), ("Smallest error halved", {5: 20}), ("Largest error halved", {0: 55})]):
    ax = f.add_axes([.2, .66 - r * .29, .79, .2]); u = 0; q = [ch.get(i, v) for i, (_, v, _) in enumerate(B)]
    for i, v in enumerate(q): ax.barh(0, v * v, left=u, color=B[i][2], ec=PAPER, lw=1.2, height=1); (label(ax, u + v * v / 2, 0, f"{v}²", ha="center", va="center", color=PAPER, fontsize=8, fontweight="bold") if v > 25 else None); (label(ax, u + v * v / 2, .62, ["actuators", "delay", "noise", "polish", "shake", "rest"][i], ha="center", va="bottom", fontsize=7.8) if r == 0 else None); u += v * v
    ax.set_xlim(0, tot * 1.12); ax.set_ylim(-.5, .5); ax.set_xticks([]); ax.set_yticks([]); [z.set_visible(False) for z in ax.spines.values()]; label(ax, -.01 * tot, 0, t, ha="right", va="center"); label(ax, u + .01 * tot, 0, f"{u**.5:.0f} nm", va="center", fontweight="bold")
save(f, "budget")
