from _c import *
import vacuum as VA
# --- open questions by energy
f = fig(6.5, 3.4); ax = f.add_axes([.26, .15, .72, .82]); R = [("quantum gravity", 16, 19.1, "string scale to Planck scale"), ("three families, masses", 3, 19, ""), ("one force?", 14, 17, "protons decay?"), ("origin of neutrino masses", -1, 15, "seesaw"), ("excess of matter", 2, 15, ""), ("strong CP: the axion", 8, 17, "scale behind the axion"), ("why the Higgs is light", 2.5, 5, "colliders"), ("dark matter", -31, 19, "wider than this chart"), ("dark energy", -11.7, -11.6, "0.002 eV")]
for i, (n, a, b, s) in enumerate(R[::-1]):
    c = BLUE; lo = max(a, -13); ax.barh([i], [max(b - lo, .35)], .5, left=lo, color=BLUE, alpha=.85); label(ax, -13.6, i, n, ha="right", va="center", clip_on=False)
    if s: (ctr(ax, (lo + b) / 2, i, s, color=PAPER, fontsize=8) if b - lo > 8 else label(ax, lo - .4 if lo > 5 else b + .5, i, s, ha="right" if lo > 5 else "left", va="center", fontsize=8, color=MUTE))
ax.axvline(3.5, color=RED, lw=1, ls=(0, (4, 3)), zorder=0); label(ax, 3.3, 8.55, "LHC", color=RED, ha="right"); ax.set_xlim(-13, 20); ax.set_ylim(-.6, 9); ax.set_yticks([]); ax.set_xlabel("energy (GeV)"); ax.set_xticks([-12, -6, 0, 6, 12, 18]); ax.set_xticklabels(["10⁻¹²", "10⁻⁶", "1", "10⁶", "10¹²", "10¹⁸"]); save(f, "questions")
# --- SU(5)
f = fig(6.5, 3.1); ax = flat(f, [0, 0, 1, 1], (-.4, 13), (-1.1, 5.9)); ax5 = ["red", "green", "blue", "weak 1", "weak 2"]
label(ax, .2, 5.5, "the 5: one axis each"); C = lambda x, y, s, c: (ax.add_patch(plt.Rectangle((x, y), .92, .82, color=c, lw=0)), ctr(ax, x + .46, y + .41, s, color=PAPER, fontsize=9, fontweight="bold"))
for i, s in enumerate(("d̄", "d̄", "d̄", "e", "ν")): label(ax, 1.1, 4.2 - i + .41, ax5[i], ha="right", va="center", color=MUTE, fontsize=8); C(1.3, 4.2 - i, s, STRONG if i < 3 else TEAL)
label(ax, 5.6, 5.5, "the 10: a pair of different axes each"); T = [["", "ū", "ū", "u", "d"], ["", "", "ū", "u", "d"], ["", "", "", "u", "d"], ["", "", "", "", "ē"], [""] * 5]
for i in range(5):
    ctr(ax, 6.96 + i, -.35, ax5[i], color=MUTE, fontsize=8)
    if i < 4: label(ax, 6.3, 4.2 - i + .41, ax5[i], ha="right", va="center", color=MUTE, fontsize=8)
    for j in range(5):
        if T[i][j]: C(6.5 + j, 4.2 - i, T[i][j], STRONG if j < 3 else (VIOLET if T[i][j] != "ē" else TEAL))
        elif i < 4: ax.add_patch(plt.Rectangle((6.5 + j, 4.2 - i), .92, .82, color=FILL, lw=0))
label(ax, .2, -.9, "bar: antiparticle        3 + 2 = 5        3 + 6 + 1 = 10        5 + 10 = 15 fields", color=MUTE, fontsize=8.5); save(f, "su5")
# --- running of lambda
f = fig(6.5, 2.8); ax = f.add_axes([.09, .17, .66, .78]); ax.axhline(0, color=INK, lw=.8); ax.axhspan(-.2, 0, color=FILL, lw=0)
for d, c, n in ((-.05, TEAL, "top 5% weaker"), (-.03, TEAL, "3% weaker"), (0, HIGGS, "as measured"), (.02, RED, "2% stronger")):
    s = VA.run(yt=.9359 * (1 + d)); t = np.linspace(s.t[0], s.t[-1], 400); y = s.sol(t)[4]; m = y > -.12; line(ax, np.exp(t[m]), y[m], c, 2.4 if d == 0 else 1.4); i = np.where(m)[0][-1]; label(ax, 1.6e19, y[i] + {-.05: .006, -.03: .004, 0: .003, .02: -.008}[d], n, color=c, va="center", clip_on=False); print("lam", d, VA.turns_negative(s))
ax.set_xscale("log"); ax.set_xlim(173, 1.22e19); ax.set_ylim(-.12, .14); ax.set_xlabel("energy (GeV)"); ax.set_ylabel("self-coupling λ"); label(ax, 400, -.1, "below zero: our vacuum is not the lowest", color=MUTE); ax.set_xticks([1e4, 1e8, 1e12, 1e16]); ax.set_xticklabels(["10⁴", "10⁸", "10¹²", "10¹⁶"]); save(f, "vacuum-run")
