from _c import *
r = np.linspace(.05, 5, 500)
f = fig(6.5, 2.7); ax = f.add_axes([.09, .17, .62, .78])
for m, c, t in ((0, GOLD, "no mass"), (1 / 1.414, BLUE, "pion, 140 MeV"), (1 / .4, RED, "four times heavier")): line(ax, r, np.exp(-m * r) / r, c, 1.9)
ax.set_yscale("log"); ax.set_ylim(1e-3, 20); ax.set_xlim(0, 5); ax.set_xlabel("distance (fm)"); ax.set_ylabel("e$^{-mr}$ / r"); label(ax, 5.08, .2, "no mass: endless reach", color=GOLD, va="center", clip_on=False); label(ax, 5.08, .0075, "pion, 140 MeV:\nreach 1.4 fm", color=BLUE, va="center", clip_on=False); label(ax, 2.55, .0014, "3.5 times heavier:\nreach 0.4 fm", color=RED); save(f, "yukawa")
# --- two sources
f = fig(6.5, 3.2); x = np.linspace(-3, 3, 300); X, Y = np.meshgrid(x, np.linspace(-1.7, 1.7, 170))
for i, m in enumerate((.2, 3.)):
    a = [np.hypot(np.hypot(X - s * .75, Y), .12) for s in (-1, 1)]; ph = -sum(np.exp(-m * q) / q for q in a); ax = bare(f.add_axes([i * .505, .36, .495, .56]), "light carrier: reach 5" if not i else "heavy carrier: reach 0.33"); ax.imshow(np.clip(-ph, 0, 5)**.6, cmap=plate, aspect="auto", vmax=2.8, vmin=0)
    ax = flat(f, [i * .505, 0, .495, .32], (-3, 3), (-6, .5), eq=False); q = -sum(np.exp(-m * np.hypot(x - s * .75, .12)) / np.hypot(x - s * .75, .12) for s in (-1, 1)); ax.fill_between(x, np.clip(q, -6, 9), 0, color=BLUE, alpha=.25, lw=0); line(ax, x, q, BLUE, 1.7); ax.axhline(0, color=GRID, lw=.8)
save(f, "force-p")
# --- basic diagrams
f = fig(6.5, 2.35); ax = flat(f, [0, 0, 1, 1], (0, 13), (-.5, 4.2))
fermion(ax, (.4, 3.4), (2, 2.7)); fermion(ax, (2, 2.7), (3.6, 3.4)); fermion(ax, (.4, .4), (2, 1.1)); fermion(ax, (2, 1.1), (3.6, .4)); wavy(ax, (2, 2.7), (2, 1.1), n=4, amp=.13); [dot(ax, p) for p in ((2, 2.7), (2, 1.1))]
for p, s in (((.25, 3.7), "e⁻"), ((3.75, 3.7), "e⁻"), ((.25, .1), "e⁻"), ((3.75, .1), "e⁻")): ctr(ax, *p, s)
label(ax, 2.3, 1.9, "photon", color=EM, va="center")
fermion(ax, (5, 3.4), (6, 1.9)); fermion(ax, (5, .4), (6, 1.9), back=True); wavy(ax, (6, 1.9), (7.6, 1.9), n=4, amp=.13); fermion(ax, (7.6, 1.9), (8.6, 3.4)); fermion(ax, (7.6, 1.9), (8.6, .4), back=True); [dot(ax, p) for p in ((6, 1.9), (7.6, 1.9))]
for p, s in (((4.8, 3.7), "e⁻"), ((4.8, .1), "e⁺"), ((8.8, 3.7), "µ⁻"), ((8.8, .1), "µ⁺")): ctr(ax, *p, s)
c = np.array([10.6, 3.05]); fermion(ax, c + (-.9, .45), c); fermion(ax, c, c + (.9, .45)); wavy(ax, c, c + (0, -1), n=3, amp=.12); dot(ax, c); c = np.array([11.6, .75]); fermion(ax, c + (-.8, .8), c); fermion(ax, c + (-.8, -.8), c, back=True); wavy(ax, c, c + (1.1, 0), n=3, amp=.12); dot(ax, c); label(ax, 9.75, 3.85, "the corner"); arr(ax, (4.6, -.35), (8.9, -.35), MUTE, .9); ctr(ax, 4.2, -.35, "time", color=MUTE); save(f, "feyn")
# --- orders
f = fig(6.5, 3.6); ax = flat(f, [0, 0, 1, 1], (0, 13), (-.1, 7.1)); 
def box(x, y, kind):
    y1, y2 = y + .62, y - .62; fermion(ax, (x - 1.05, y1 + .2), (x, y1), at=.4) if kind in "a" else None
    if kind == "a": fermion(ax, (x, y1), (x + 1.05, y1 + .2)); fermion(ax, (x - 1.05, y2 - .2), (x, y2), at=.4); fermion(ax, (x, y2), (x + 1.05, y2 - .2)); wavy(ax, (x, y1), (x, y2), n=4, amp=.09); return
    line(ax, [x - 1.05, x + 1.05], [y1, y1], BLUE, 1.6); line(ax, [x - 1.05, x + 1.05], [y2, y2], BLUE, 1.6)
    for a, b in {"b": [(-.45, -.45), (.45, .45)], "c": [(-.45, .45), (.45, -.45)], "g": [(-.6, -.6), (0, 0), (.6, .6)], "h": [(-.6, -.6), (0, .6), (.6, 0)]}.get(kind, []): wavy(ax, (x + a, y1), (x + b, y2), n=4, amp=.08, lw=1.3)
    if kind in "dfi":
        t = np.linspace(0, 2*np.pi, 60); wavy(ax, (x, y1), (x, y + .27), n=2, amp=.08); wavy(ax, (x, y - .27), (x, y2), n=2, amp=.08); line(ax, x + .27 * np.cos(t), y + .27 * np.sin(t), BLUE, 1.5)
        if kind == "i": wavy(ax, (x - .27, y), (x + .27, y), n=2, amp=.07, lw=1.2)
    if kind == "e": wavy(ax, (x, y1), (x, y2), n=4, amp=.08); arcwave(ax, (x, y1), .55, 0, 180, n=7, amp=.06, lw=1.3)
    if kind == "f": wavy(ax, (x + .7, y1), (x + .7, y2), n=4, amp=.08, lw=1.3)
for y, ks, t in ((6., "a", "α:  the main part"), (3.7, "bcde", "α² :  about 1/137 of it"), (1.4, "fghi", "α³ :  1/137 again, and many more")):
    label(ax, .1, y, t.split(":")[0], va="center", fontsize=11, fontweight="bold"); label(ax, .1, y - .95 if len(ks) > 1 else y - .6, t.split(":")[1].strip(), va="center", color=MUTE, fontsize=8)
    for i, k in enumerate(ks): box(3.2 + i * 2.75, y + (.15 if k == "e" else 0), k)
save(f, "orders")
# --- resonances
f = fig(6.5, 2.6); ax = f.add_axes([.07, .18, .9, .77]); d = np.linspace(-300, 300, 6001)
for G, c, n in ((2495.5, GOLD, ""), (147.4, BLUE, ""), (.0926, RED, "")): line(ax, d, (G/2)**2 / (d*d + G*G/4), c, 1.8)
label(ax, 190, .93, "Z boson, Γ = 2,496 MeV", color=GOLD, ha="center", va="top"); label(ax, 95, .5, "ρ meson, Γ = 147 MeV", color=BLUE); label(ax, 8, .15, "J/ψ, Γ = 0.09 MeV", color=RED); ax.set_ylim(0, 1.06); ax.set_xlabel("energy above or below the particle's mass (MeV)"); ax.set_ylabel("rate / peak"); save(f, "resonance")
# --- the row of springs, pushed down: depths 8, 4, 2, 1, and two sources three steps apart
f = fig(6.5, 2.7)
for i, (S, xs, t) in enumerate((((0,), range(-4, 5), "one source"), ((0, 3), range(-3, 7), "two sources, three steps apart"))):
    ax = f.add_axes([i * .505, .02, .49, .86]); bare(ax, t); xs = np.array(xs); ax.set_xlim(xs[0] - .6, xs[-1] + .6); ax.set_ylim(-12.8, 4.6); d = lambda q: sum(8. * .5**np.abs(q - s) for s in S)
    line(ax, [xs[0] - .5, xs[-1] + .5], [0, 0], MUTE, 1); [line(ax, [q, q], [0, -d(q)], GRID, 1.6) for q in xs]; line(ax, xs, -d(xs), BLUE, 1.8); ax.scatter(xs, -d(xs), s=46, color=BLUE, zorder=5, lw=0)
    if i: line(ax, xs, -8 * .5**np.abs(xs), BLUE, 1.1, ls="--")
    for q in xs: ctr(ax, q + (.42 * np.sign(q - 1.5) if i and d(q) == 4.5 else 0), -d(q) - 1.35, f"{d(q):.3g}" if d(q) >= .99 else {.5: "½"}.get(d(q), ""), fontweight="bold" if q in S else "normal")
    for s in S: arr(ax, (s, 3.6), (s, .35), RED, 2, 13); label(ax, s + .22, 2.2, "push 12", color=RED, va="center")
    label(ax, xs[0] - .5, .5, "ground line", color=MUTE, fontsize=8)
ctr(ax, 1.5, -12.3, "dashed: the left source alone", color=BLUE, fontsize=8); save(f, "dents")
# --- a field of mass 140 MeV, shaken in the middle at energy E
f = fig(6.5, 2.6); x = np.linspace(-12, 12, 900); M = 139.57 / 197.327
for i, (E, t) in enumerate(((0, "at rest: a dent"), (100, "100 MeV: it stays near"), (200, "200 MeV: waves run off"))):
    ax = f.add_axes([i * .337, .2, .326, .68]); ax.set_title(t, fontsize=8.5, fontweight="normal", loc="left", pad=3); ax.set_yticks([]); ax.spines["left"].set_visible(False); w = E / 197.327; ax.set_xlim(-12, 12); ax.set_ylim(-1.25, 1.25); ax.axvline(0, color=MUTE, lw=.9, ls="--")
    for j, a in enumerate((0, .25, .5) if E else (0,)):
        q = 2 * np.pi * a; y = -np.exp(-np.sqrt(M*M - w*w) * abs(x)) * np.cos(q) if w < M else np.sin(np.sqrt(w*w - M*M) * abs(x) - q); line(ax, x, y, BLUE, (1.9, 1.4, 1.1)[j], alpha=(1, .65, .4)[j])
    ax.set_xlabel("distance (fm)")
save(f, "shake-p")
# --- Geiger and Marsden 1913, Table II, gold: angle in degrees, number of scintillations
gm = np.array([(150, 33.1), (135, 43.0), (120, 51.9), (105, 69.5), (75, 211), (60, 477), (45, 1435), (37.5, 3300), (30, 7800), (22.5, 27300), (15, 132000)]); law = lambda a: np.sin(np.radians(a) / 2)**-4.
h = np.exp(np.mean(np.log(gm[:, 1] / law(gm[:, 0])))); f = fig(6.5, 3.0); ax = f.add_axes([.11, .16, .86, .8]); a = np.linspace(12.5, 180, 400); line(ax, a, h * law(a), GOLD, 2); ax.scatter(gm[:, 0], gm[:, 1], s=34, color=INK, zorder=5, lw=0)
ax.set_yscale("log"); ax.set_xlim(0, 180); ax.set_xticks(range(0, 181, 30)); ax.set_xlabel("angle by which the alpha turns (degrees)"); ax.set_ylabel("flashes counted"); label(ax, 40, 9000, "one exchanged photon: 1/sin⁴(θ/2)", color=GOLD); label(ax, 66, 520, "counted in 1913"); save(f, "gm")
# --- photon and W arrows against momentum transfer. A corner of the W counts g/sqrt(2)
f = fig(6.5, 2.9); ax = f.add_axes([.12, .17, .85, .79]); Q = np.geomspace(1, 1000, 400); mW = 80.362; line(ax, Q, 4 * np.pi / 137.036 / Q**2, GOLD, 2); line(ax, Q, .65**2 / 2 / (Q**2 + mW**2), TEAL, 2, ls=(0, (6, 2)))
ax.axvline(mW, color=MUTE, lw=.9, ls=":"); label(ax, 88, .03, "mass of the W", color=MUTE); ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(1, 1000); ax.set_ylim(5e-8, .2); ax.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1000"]); ax.set_xlabel("momentum Q carried by the line (GeV)"); ax.set_ylabel("size of the arrow (GeV⁻²)")
label(ax, 4.2, .008, "photon", color=GOLD); label(ax, 1.3, 1.2e-5, "W boson", color=TEAL); save(f, "meet")
# --- a wave that dies out, and its bump
f = fig(6.5, 2.7); t = np.linspace(0, 60, 1500); e = np.linspace(-.6, .6, 800); ax2 = f.add_axes([.6, .17, .38, .74]); ax2.set_title("its bump", fontsize=8.5, fontweight="normal", loc="left", pad=3)
for i, (G, c, n) in enumerate(((.05, BLUE, "lives long"), (.2, RED, "dies four times as fast"))):
    ax = bare(f.add_axes([0, .53 - i * .47, .54, .38]), n); ax.set_ylim(-1.1, 1.1); line(ax, t, np.exp(-G * t / 2) * np.cos(t), c, 1.5); [line(ax, t, s * np.exp(-G * t / 2), MUTE, .9, ls="--") for s in (1, -1)]; line(ax2, e, (G/2)**2 / (e*e + G*G/4), c, 1.9)
ax2.set_xlabel("energy above or below the mass"); ax2.set_ylabel("count / peak"); ax2.set_xticks([0]); ax2.set_ylim(0, 1.06); label(ax2, .06, .8, "long life", color=BLUE); label(ax2, .14, .34, "short life", color=RED); save(f, "ring-p")
