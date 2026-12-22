from _c import *
# --- charges
f = fig(6.5, 3.1); ax = f.add_axes([.1, .15, .88, .8]); ax.set_xlim(-1.25, 1.08); ax.set_ylim(-.78, .8)
for Q, s in ((-1, "−1"), (-1/3, "−1/3"), (0, "0"), (2/3, "+2/3")): y = np.array([-.62, .62]); ax.plot(Q - y, y, color=GRID, lw=1.2, zorder=0); ctr(ax, *((Q - .69, .71) if Q > -1 else (Q + .68, -.7)), "Q = " + s, color=MUTE, fontsize=8)
def P(x, y, n, q, dx=.05, dy=.0, ha="left"):
    if q: [ax.scatter([x + a], [y + b], s=62, color=c, zorder=4, lw=0) for a, b, c in ((-.022, -.022, BLUE), (.022, -.022, BLUE), (0, .032, BLUE))]
    else: ax.scatter([x], [y], s=80, color=PAPER, edgecolor=BLUE, linewidth=2, zorder=4)
    label(ax, x + dx, y + dy, n, va="center", ha=ha)
for a, b, n in ((1/6, .5, 1), (-.5, .5, 1)): ax.annotate("", (a, .44), (a, -.44), arrowprops=dict(arrowstyle="<|-|>", color=WEAK, lw=1.4))
label(ax, .19, .17, "W", color=WEAK); label(ax, -.475, .17, "W", color=WEAK)
P(1/6, .5, "up, left-handed", 1, .06); P(1/6, -.5, "down, left-handed", 1, .06); P(-.5, .5, "neutrino, left-handed", 0, .05); P(-.5, -.5, "electron, left-handed", 0, .05); P(2/3, 0, "up,\nright-handed", 1, .055); P(-1/3, 0, "down,\nright-handed", 1, .06); P(-1, 0, "electron,\nright-handed", 0, .05)
ax.set_xticks([-1, -.5, -1/3, 1/6, 2/3]); ax.set_xticklabels(["−1", "−1/2", "−1/3", "1/6", "2/3"]); ax.set_yticks([-.5, 0, .5]); ax.set_yticklabels(["−1/2", "0", "+1/2"]); ax.set_xlabel("hypercharge Y"); ax.set_ylabel("weak charge T₃"); label(ax, -1.22, -.68, "three dots: three colours   ring: no colour", color=MUTE, fontsize=8); save(f, "smtable")
# --- weak processes
f = fig(6.5, 2.35); ax = flat(f, [0, 0, 1, 1], (0, 13), (-.4, 4.3)); W = dict(c=WEAK, n=4, amp=.12)
for y, s in ((3.5, "u"), (3.2, "d")): line(ax, [.5, 3.4], [y, y], MATTER, 1.5); label(ax, .3, y, s, ha="right", va="center", fontsize=8); label(ax, 3.5, y, s, va="center", fontsize=8)
fermion(ax, (.5, 2.9), (1.7, 2.9)); fermion(ax, (1.7, 2.9), (3.4, 2.9)); label(ax, .3, 2.88, "d", ha="right", va="center", fontsize=8, color=WEAK); label(ax, 3.5, 2.88, "u", va="center", fontsize=8, color=WEAK); wavy(ax, (1.7, 2.9), (2.4, 1.5), **W); fermion(ax, (2.4, 1.5), (3.5, 2)); fermion(ax, (3.5, .7), (2.4, 1.5)); label(ax, 3.6, 2, "e⁻", va="center"); label(ax, 3.6, .7, "ν̄", va="center"); label(ax, 1.5, 2.1, "W⁻", color=WEAK, ha="right"); label(ax, .1, 3.95, "neutron", fontsize=8.5); label(ax, 3.7, 3.95, "proton", ha="right"); 
o = 4.6; fermion(ax, (o, 3), (o + 1.3, 3)); fermion(ax, (o + 1.3, 3), (o + 3, 3.4)); wavy(ax, (o + 1.3, 3), (o + 2, 1.7), **W); fermion(ax, (o + 2, 1.7), (o + 3.1, 2.2)); fermion(ax, (o + 3.1, .9), (o + 2, 1.7)); label(ax, o, 3.2, "µ⁻"); label(ax, o + 3.1, 3.4, "νµ", va="center"); label(ax, o + 3.2, 2.2, "e⁻", va="center"); label(ax, o + 3.2, .9, "ν̄e", va="center"); label(ax, o + 1.3, 2.2, "W⁻", color=WEAK, ha="right")
o = 9.2; fermion(ax, (o, 3), (o + 1.4, 3)); fermion(ax, (o + 1.4, 3), (o + 3, 3)); label(ax, o, 3.2, "proton"); label(ax, o + 3, 3.2, "neutron", ha="right"); wavy(ax, (o + 1.4, 3), (o + 2, 1.7), **W); fermion(ax, (o + 2, 1.7), (o + 3, 2.2)); fermion(ax, (o + 3, 1.1), (o + 2, 1.7)); label(ax, o + 3.1, 2.2, "ν", va="center"); label(ax, o + 3.1, 1.1, "e⁺", va="center"); line(ax, [o, o + 3], [.35, .35], MATTER, 2.4); label(ax, o, .5, "second proton"); label(ax, o + 1.35, 2.2, "W⁺", color=WEAK, ha="right"); label(ax, o + 3.1, .35, "looks on", va="center", fontsize=8, color=MUTE)
for x, s in ((0.1, "radioactivity"), (4.6, "a muon decays"), (9.2, "how the Sun burns")): label(ax, x, -.3, s)
save(f, "weakdecay")
# --- parity
f = fig(6.5, 2.6); rng = np.random.default_rng(2)
for k, (sg, t) in enumerate(((1, "what Wu saw"), (-1, "the same in a mirror: never seen"))):
    ax = flat(f, [k * .51, 0, .49, .92], (-3, 3), (-2.1, 2.1), t); ax.add_patch(plt.Circle((0, 0), .5, color=TEAL)); arr(ax, (0, .5), (0, .5 + 1.15) if sg > 0 else (0, 1.65), INK, 2.6, 14) if sg > 0 else arr(ax, (0, -.5), (0, -1.65), INK, 2.6, 14)
    q = np.linspace(.35, 2 * np.pi - .35, 80) + (np.pi / 2); e = .95 * np.cos(q), .27 * np.sin(q); line(ax, *e, INK, 1.4); i = 78 if sg > 0 else 1; j = i - 3 if sg > 0 else 4; arr(ax, (e[0][j], e[1][j]), (e[0][i], e[1][i]), INK, 1.4, 11); label(ax, .2, 1.4 if sg > 0 else -1.6, "spin")
    for _ in range(26):
        c = rng.uniform(-1, 1)
        while rng.random() > (1 - .95 * c) / 1.95: c = rng.uniform(-1, 1)
        s = np.sqrt(1 - c*c) * rng.choice([-1, 1]); d = np.array([s, c]); arr(ax, d * .62, d * 1.35, BLUE, 1, 7) if abs(s) > .14 or c * sg < 0 and sg > 0 else None
    label(ax, 1.5, -1.5, "electrons", color=BLUE)
save(f, "parity")
# --- bookkeeping table
f = fig(6.5, 2.65); ax = flat(f, [0, 0, 1, 1], (0, 13), (0, 6.6), eq=False); R = [("n → p + e⁻ + ν̄", "1111", "weak, 880 s"), ("n → p + e⁻", "1101", "never"), ("p → e⁺ + π⁰", "1001", "never seen"), ("µ⁻ → e⁻ + γ", "1110", "never seen"), ("π⁰ → γ + γ", "1111", "electromagnetic"), ("Δ⁺⁺ → p + π⁺", "1111", "strong")]; H = ["charge", "baryons", "leptons", "each lepton family"]
R[1] = (R[1][0], "1100", "never"); R[2] = (R[2][0], "1000", "never seen"); 
for i, h in enumerate(H): ctr(ax, 5 + i * 1.75, 6.2, h, fontsize=8, color=MUTE)
ctr(ax, 11.8, 6.2, "result", fontsize=8, color=MUTE)
for j, (r, m, res) in enumerate(R):
    y = 5.3 - j * .97; ax.plot([.1, 12.9], [y + .5] * 2, color=GRID, lw=.7); label(ax, .1, y, r, va="center", fontsize=9)
    for i, q in enumerate(m):
        x = 5 + i * 1.75
        if q == "1": line(ax, [x - .16, x - .04, x + .2], [y, y - .17, y + .2], TEAL, 1.8)
        else: line(ax, [x - .14, x + .14], [y - .17, y + .17], RED, 2); line(ax, [x - .14, x + .14], [y + .17, y - .17], RED, 2)
    ctr(ax, 11.8, y, res, fontsize=8.5)
save(f, "reaction-p")
# --- anomaly bars
from fractions import Fraction as F
f = fig(6.5, 2.4); ax = f.add_axes([.08, .16, .9, .8]); rows = [("quark pair\n(left)", 6, F(1, 6)), ("up\n(right)", 3, F(-2, 3)), ("down\n(right)", 3, F(1, 3)), ("lepton pair\n(left)", 2, F(-1, 2)), ("electron\n(right)", 1, F(1))]; tot = 0
for i, (n, k, y) in enumerate(rows): v = k * y**3; ax.bar([i], [float(v)], .6, bottom=float(tot), color=BLUE); ctr(ax, i, float(max(tot, tot + v)) + .07, f"{'+' if v > 0 else '−'}{abs(v)}"); ax.plot([i - .3, i + 1.3], [float(tot + v)] * 2, color=MUTE, lw=.8); tot += v; print("anom", n.replace("\n", " "), v, tot)
ax.axhline(0, color=INK, lw=.9); ax.set_xticks(range(6)); ax.set_xticklabels([r[0] for r in rows] + ["total"]); ctr(ax, 5, .07, "0", color=RED, fontsize=11); ax.set_ylabel("running sum of Y³"); ax.set_ylim(-1.15, .28); save(f, "anomaly")
