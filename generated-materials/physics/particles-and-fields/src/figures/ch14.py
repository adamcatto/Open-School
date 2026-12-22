from _c import *
import neutrinos as N
FL = [(BLUE, "e", ""), (GOLD, "µ", "//"), (RED, "τ", "")]
# --- content of the mass states
f = fig(6.5, 2.8); U2 = abs(N.mixing(np.radians(212)))**2
for k, (t, ys) in enumerate((("order 1: two light, one heavier", (0.35, 1.05, 3.5)), ("order 2: one light, two heavier", (2.75, 3.45, .35)))):
    ax = flat(f, [.02 + k * .5, 0, .47, .92], (0, 10), (-.3, 4.4), t, eq=False)
    for i, y in enumerate(ys):
        x = .9
        for a, (c, n, h) in enumerate(FL):
            w = 6.6 * U2[a, i]; ax.add_patch(plt.Rectangle((x, y), w, .42, color=c, lw=0)); 
            if w > .5: ctr(ax, x + w / 2, y + .2, n, color=PAPER, fontweight="bold")
            x += w
        label(ax, .72, y + .2, f"ν{'₁₂₃'[i]}", ha="right", va="center")
    lo, hi = (1.3, 3.5) if k == 0 else (.8, 2.75); arrow(ax, (8.0, lo + .15), (8.0, hi), arrowstyle="<|-|>"); label(ax, 8.2, (lo + hi) / 2, "2.5 × 10⁻³\neV²", va="center"); m = .9 if k == 0 else 3.3; label(ax, 7.75, m, "7.5 × 10⁻⁵ eV²", va="center", fontsize=8) if k == 0 else label(ax, 7.75, m, "7.5 × 10⁻⁵ eV²", va="center", fontsize=8); ax.plot([.9, 7.5], [-.1, -.1], color=MUTE, lw=.8, ls=(0, (3, 3))); label(ax, 7.75, -.1, "zero?", color=MUTE, va="center", fontsize=8)
save(f, "numix")
# --- oscillation along the way
f = fig(6.5, 3.3); L = np.linspace(1, 2400, 1400)
for k, E in enumerate((.6, 2.)):
    P = np.array([[N.probability(1, b, l, E) for b in range(3)] for l in L]); ax = f.add_axes([.07, .57 - k * .43, .84, .36]); lo = 0
    for b, (c, n, h) in zip((1, 2, 0), (FL[1], FL[2], FL[0])): ax.fill_between(L, lo, lo + P[:, b], color=c, lw=0, alpha=.88); lo = lo + P[:, b]
    ax.set_xlim(0, 2400); ax.set_ylim(0, 1); ax.set_yticks([0, 1]); ax.set_title(f"muon neutrinos of {E:g} GeV", fontweight="normal", fontsize=8.5); ax.set_ylabel("share")
    if k: ax.set_xlabel("distance (km)"); [label(ax, 2430, y, n, color=c, va="center", clip_on=False) for y, n, c in ((.95, "electron", BLUE), (.62, "tau", RED), (.12, "muon", GOLD))]
    else: ax.set_xticklabels([])
save(f, "nu-p")
# --- CKM and PMNS squares
f = fig(6.5, 2.9); V = np.array([[.97431, .22517, .003763], [.22503, .97345, .04189], [.00863, .04117, .999115]]); U = np.sqrt(U2)
for k, (M, r, c, t) in enumerate(((V, "uct", "dsb", "quarks"), (U, ("e", "µ", "τ"), ("ν₁", "ν₂", "ν₃"), "neutrinos"))):
    ax = flat(f, [k * .5 + .02, 0, .46, .92], (-.9, 3.2), (-3.35, .75), t)
    for i in range(3):
        label(ax, -.65, -i - .5 + .02, r[i], va="center", ha="right"); ctr(ax, i + .5, .28, c[i])
        for j in range(3): s = M[i, j] * .94; ax.add_patch(plt.Rectangle((j + .5 - s/2, -i - .5 - s/2), s, s, color=BLUE, lw=0)); ctr(ax, j + .5, -i - .5 - (0 if s > .4 else .3), f"{M[i, j]:.2g}" if M[i, j] < .1 else f"{M[i, j]:.2f}", color=PAPER if s > .4 else INK, fontsize=8)
save(f, "ckm")
# --- unitarity triangle
f = fig(6.5, 2.5); rb, eb = .1576, .3556; ax = f.add_axes([.08, .15, .88, .8]); ax.fill([0, 1, rb], [0, 0, eb], color=FILL); line(ax, [0, 1, rb, 0], [0, 0, eb, 0], INK, 1.8); g = np.degrees(np.arctan2(eb, rb)); b = np.degrees(np.arctan2(eb, 1 - rb)); a = 180 - g - b; print("angles", a, b, g); ax.errorbar([rb], [eb], xerr=.0092, yerr=.007, color=RED, lw=2); label(ax, rb + .03, eb + .012, "measured corner", color=RED); label(ax, .055, .025, f"γ = {g:.0f}°"); label(ax, .8, .02, f"β = {b:.0f}°"); label(ax, .165, .27, f"α = {a:.0f}°")
arrow(ax, (.42, 0), (.42, eb), arrowstyle="<|-|>", color=RED); ax.plot([rb, .44], [eb, eb], color=RED, lw=.7, ls=(0, (3, 3))); label(ax, .435, .29, "height: how much\nmatter and antimatter differ", color=RED, va="center"); ax.set_xlim(-.05, 1.05); ax.set_ylim(0, .42); ax.set_aspect("equal"); ax.set_xticks([0, 1]); ax.set_yticks([0, .2, .4]); save(f, "unitarity")
# --- CP ellipse
f = fig(6.5, 3.0); ax = f.add_axes([.09, .17, .44, .8]); d = np.radians(np.arange(0, 361, 5)); p = np.array([[N.probability(1, 0, 295, .6, q, 2.7, s) for s in (False, True)] for q in d]) * 100; line(ax, p[:, 0], p[:, 1], BLUE, 2); line(ax, [2, 6.4], [2, 6.4], MUTE, 1, ls=(0, (4, 3)))
for q, n, dx, dy in ((0, "δ = 0°", .12, .05), (90, "90°", .1, .12), (180, "180°", -.12, -.12), (270, "270°", .12, -.1)): i = q // 5; dot(ax, p[i], RED, 34); label(ax, p[i, 0] + dx, p[i, 1] + dy, n, ha="left" if dx > 0 else "right", va="center")
ax.set_xlim(2, 7); ax.set_ylim(2, 6); ax.set_xlabel("neutrinos: % turned into electron type"); ax.set_ylabel("antineutrinos: %"); label(ax, 5.35, 5.72, "equal", color=MUTE, ha="right"); f.text(.6, .56, "Each point on the loop is one value of\nthe unknown phase δ. A detector counts\nboth numbers, and so finds the point.\n\nOff the dashed line at 0° and 180° too:\nthe Earth itself is made of matter,\nnot antimatter.", fontsize=8.5, va="center", color=INK); save(f, "cpnu")
