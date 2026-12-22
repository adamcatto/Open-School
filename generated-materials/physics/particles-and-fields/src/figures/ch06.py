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
