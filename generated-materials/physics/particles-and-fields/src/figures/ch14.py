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

# --- SNO 2002: fluxes of solar neutrinos above 5 MeV in 10^6 per cm^2 and s, statistical and systematic errors combined (nucl-ex/0204008)
f = fig(6.5, 2.1); ax = f.add_axes([.3, .2, .62, .76])
for y, (n, v, e, c, h) in enumerate((("expected from the Sun", 5.05, (.81, 1.01), FILL, ""), ("counted: all kinds", 5.09, (.61, .64), TEAL, ""), ("counted: electron kind only", 1.76, (.1, .1), BLUE, ""))):
    ax.barh(2 - y, v, .56, color=c, lw=.8, edgecolor=MUTE); ax.errorbar([v], [2 - y], xerr=[[e[0]], [e[1]]], color=INK, lw=1.2, capsize=3); label(ax, .12, 2 - y, f"{v:.2f}", color=INK if c == FILL else PAPER, va="center", fontweight="bold"); label(ax, -.12, 2 - y, n, ha="right", va="center")
ax.annotate("", (5.09, -.42), (1.76, -.42), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=1.2, shrinkA=0, shrinkB=0)); label(ax, 2.05, .0, "the other two kinds: 3.41", color=RED, va="center")
ax.set_xlim(0, 6.6); ax.set_ylim(-.6, 2.45); ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_xlabel("million neutrinos per second through each square centimetre"); save(f, "snocount")
# --- two arrows out of step
def chain(ax, a, b, o, c1=BLUE, c2=GOLD):
    """Two complex arrows head to tail from o, and their sum. Returns the squared length."""
    q = o + a; e = q + b; n = lambda z: (z.real, z.imag)
    arr(ax, n(o), n(q), c1, 1.8, 10); arr(ax, n(q), n(e), c2, 1.8, 10)
    d = -.17j if abs((a * np.conj(b)).imag) < 1e-6 else 0      # on one line: draw the sum just below
    if abs(a + b) > .03: arr(ax, n(o + d), n(e + d), INK, 3, 13)
    else: dot(ax, n(o + d), INK, 26)
    return abs(a + b)**2
f = fig(6.5, 3.7)
for k, (s, t) in enumerate(((.5, "even mixture: shares ½ and ½"), (.2, "uneven mixture: shares 0.8 and 0.2"))):
    ax = flat(f, [.01 + k * .5, 0, .48, .93], (-1.35, 3.55), (-5.0, .85), t); m = np.sqrt(s * (1 - s)); ctr(ax, .55, .5, "still the first kind", fontsize=8); ctr(ax, 2.55, .5, "now the other kind", fontsize=8)
    for i, (d, n) in enumerate(((0, "in step"), (90, "¼ turn"), (180, "½ turn"))):
        z = np.exp(-1j * np.radians(d)); y = -.55 - i * 1.5; label(ax, -.2, y, n, ha="right", va="center", fontsize=8, color=MUTE)
        p = chain(ax, 1 - s + 0j, s * z, .05 + 1j * y); q = chain(ax, -m + 0j, m * z, 2.55 + m * (1 if d == 180 else .5) + 1j * y)
        ctr(ax, .55, y - .8, f"{100 * p:.0f}%", fontweight="bold"); ctr(ax, 2.55, y - .8, f"{100 * q:.0f}%", fontweight="bold")
    label(ax, -1.3, -4.85, "wave 1", color=BLUE, fontsize=8); label(ax, -.35, -4.85, "wave 2", color=GOLD, fontsize=8); label(ax, .6, -4.85, "sum: thick", fontsize=8)
save(f, "lag-p")
# --- muon neutrinos from above and from below. Measured: up/down from A = -0.296 +- 0.048 (Super-Kamiokande 1998)
f = fig(6.5, 3.0); ax = flat(f, [0, 0, .38, .95], (-1.45, 1.45), (-1.5, 1.7)); ax.add_patch(plt.Circle((0, 0), 1.16, fc="none", ec=MUTE, lw=.8, ls=(0, (4, 3)))); ax.add_patch(plt.Circle((0, 0), 1, color=FILL, lw=0)); dot(ax, (0, .93), INK, 40)
for t in (90, 60, 118): arr(ax, (1.16 * np.cos(np.radians(t)), 1.16 * np.sin(np.radians(t))), (0, .97), GOLD, 1.3, 8)
for t in (-90, -58, -124): arr(ax, (1.16 * np.cos(np.radians(t)), 1.16 * np.sin(np.radians(t))), (0, .89), GOLD, 1.3, 8)
label(ax, .75, 1.2, "from above:\n15 km", va="center", fontsize=8); ctr(ax, 0, -1.38, "from below: up to 13,000 km", fontsize=8); ctr(ax, -.62, -.1, "Earth", color=MUTE); label(ax, -.12, 1.42, "detector", ha="center", fontsize=8); ax.plot([-.1, 0], [1.36, .98], color=MUTE, lw=.7)
ax = f.add_axes([.47, .17, .5, .76]); L = np.logspace(1, np.log10(13000), 260); Es = np.logspace(np.log10(1.3), 1, 160); P = np.array([np.mean([N.probability(1, 1, l, e) for e in Es]) for l in L]); line(ax, L, P, GOLD, 2.2); ax.set_xscale("log")
A = np.array([-.296, -.296 - .048, -.296 + .048]); r, lo, hi = (1 + A) / (1 - A); print("up/down", r, lo, hi, "mean of curve beyond 2550 km", P[L > 2550].mean())
ax.fill_between([2550, 12800], lo, hi, color=RED, alpha=.25, lw=0); line(ax, [2550, 12800], [r, r], RED, 2.4); line(ax, [15, 75], [1, 1], RED, 2.4); label(ax, 13000, .74, "measured, below:\n54 for every 100", color=RED, ha="right", va="center"); label(ax, 15, 1.05, "above: set to 1", color=RED); label(ax, 160, .83, "computed", color=GOLD, ha="center")
ax.set_ylim(0, 1.14); ax.set_xlim(10, 14000); ax.set_yticks([0, .5, 1]); ax.set_xticks([10, 100, 1000, 10000], ["10", "100", "1,000", "10,000"]); ax.set_xlabel("way from the air to the detector (km)"); ax.set_title("share that is still of the muon kind", fontweight="normal", fontsize=8.5); save(f, "updown")
# --- two ways, for a particle and its antiparticle
f = fig(6.5, 3.9)
for i, (j, t, y) in enumerate(((60, 60, 0), (0, 60, 1))):
    for k, (sg, n) in enumerate(((1, "particle"), (-1, "antiparticle"))):
        ax = flat(f, [.24 + k * .38, .5 - i * .5, .37, .44], (-.35, 2.35), (-1.35, 1.1)); o = 0j; a = np.radians(j + sg * t); p = chain(ax, 1 + 0j, np.exp(1j * a), o); label(ax, 0, -1.28, f"{n}: angle {j + sg * t:d}°, square {p:.0f}".replace("-", "−"), fontsize=8.5, fontweight="bold")
        if abs(a) > .01: g = np.linspace(0, a, 40); line(ax, 1 + .32 * np.cos(g), .32 * np.sin(g), MUTE, .9); line(ax, [1, 1.5], [0, 0], MUTE, .8, ls=(0, (3, 3)))
    f.text(.01, .72 - i * .5, f"journey: {j}°\ntable: {t}°,\nreversed for\nthe antiparticle", fontsize=8.5, va="center", color=INK)
f.text(.01, .93, "first way", color=BLUE, fontsize=8); f.text(.115, .93, "second way", color=GOLD, fontsize=8); save(f, "cparrows-p")
