from _c import *
import running as R
rng = np.random.default_rng(1)
# --- loops
f = fig(6.5, 1.95); ax = flat(f, [0, 0, 1, 1], (0, 13), (0, 3.6)); t = np.linspace(0, 2 * np.pi, 100)
wavy(ax, (.2, 2.2), (1.3, 2.2), n=4, amp=.1); line(ax, 2 + .7 * np.cos(t), 2.2 + .7 * np.sin(t), BLUE, 1.7); wavy(ax, (2.7, 2.2), (3.8, 2.2), n=4, amp=.1); ctr(ax, 2, 2.2, "k"); ctr(ax, 2, .75, "the vacuum hides charge")
fermion(ax, (4.6, 1.7), (5.5, 1.7)); fermion(ax, (5.5, 1.7), (7.3, 1.7)); fermion(ax, (7.3, 1.7), (8.2, 1.7)); arcwave(ax, (6.4, 1.7), .9, 0, 180, n=9, amp=.09); ctr(ax, 6.4, 2.95, "k"); ctr(ax, 6.4, .75, "changes the mass")
wavy(ax, (11, 3.5), (11, 2.7), n=3, amp=.1); fermion(ax, (9.3, 1.2), (11, 2.7)); fermion(ax, (11, 2.7), (12.7, 1.2)); wavy(ax, (9.95, 1.77), (12.05, 1.77), n=7, amp=.1); ctr(ax, 11, 1.38, "k"); ctr(ax, 11, .75, "changes the magnetism"); save(f, "loops")
# --- screening
f = fig(6.5, 2.8); ax = flat(f, [0, 0, .42, .92], (-3.15, 3.15), (-3.15, 3.15), "Pairs turn towards the charge"); ax.add_patch(plt.Circle((0, 0), .42, color=INK)); ctr(ax, 0, 0, "−", color=PAPER, fontsize=13)
pts, ends = [], [[], []]
while len(pts) < 34:
    p = rng.uniform(-2.8, 2.8, 2)
    if np.hypot(*p) > .95 and np.hypot(*p) < 3 and all(np.hypot(*(p - q)) > .75 for q in pts): pts.append(p)
for p in pts:
    r = np.hypot(*p); d = -p / r; w = rng.normal(0, .12 * r**1.4); d = np.array([d[0] * np.cos(w) - d[1] * np.sin(w), d[0] * np.sin(w) + d[1] * np.cos(w)]); e, q = p - .17 * d, p + .17 * d; ends[0].append(e); ends[1].append(q)
    ax.add_patch(plt.Circle(e, .15, color=BLUE)); ax.add_patch(plt.Circle(q, .15, fc=PAPER, ec=INK, lw=.8)); ctr(ax, *e, "−", color=PAPER, fontsize=7); ctr(ax, *q, "+", fontsize=7)
B = 1.8; ax.add_patch(plt.Circle((0, 0), B, fill=False, ec=GOLD, lw=1.6, ls=(0, (5, 3)))); ends = np.linalg.norm(ends, axis=2) < B; print("inside the ring: minus", ends[0].sum(), "plus", ends[1].sum())
ax = f.add_axes([.54, .18, .44, .75]); Q = np.logspace(-3.5, 3, 200); y = [R.alpha_em_leptons(q) if q > 1e-3 else 137.036 for q in Q]; line(ax, Q, 1 / np.maximum.accumulate(1 / np.array(y)), GOLD, 2.2); ax.set_xscale("log"); ax.set_ylim(130.5, 138.4); ax.invert_yaxis(); ax.set_xlabel("energy of the probe (GeV)"); ax.set_ylabel("1/α   (stronger ↑)"); ax.set_xticks([1e-3, 1, 1e3]); ax.set_xticklabels(["0.001", "1", "1,000"])
for m, n in ((.000511, "electron"), (.1057, "muon"), (1.777, "tau")): ax.plot([m, m], [138.4, 137.9], color=INK, lw=1.2); label(ax, m * 1.25, 138.1, n, fontsize=8, va="center")
save(f, "screen")
# --- muon g-2
f = fig(6.5, 3.0); ax = f.add_axes([.27, .47, .7, .5]); from scipy import constants
al = 1 / 137.035999177; rows = [("one photon (Schwinger)", al / (2 * np.pi), EM), ("more photons and leptons", 116584718.8e-11 - al / (2 * np.pi), EM), ("quarks and gluons", 7159e-11, STRONG), ("W, Z and Higgs", 154.4e-11, WEAK), ("uncertainty of theory", 62e-11, MUTE), ("uncertainty of experiment", 14.5e-11, MUTE)]
for i, (n, v, c) in enumerate(rows): ax.barh([-i], [np.log10(v) + 11], .62, color=c); label(ax, -.12, -i, n, ha="right", va="center", clip_on=False); print("g2", n, v)
ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_xlim(0, 9); ax.set_xticks(range(0, 9, 2)); ax.set_xticklabels(["10⁻¹¹", "10⁻⁹", "10⁻⁷", "10⁻⁵", "10⁻³"])
ax = f.add_axes([.27, .13, .7, .2]); ax.errorbar([-38], [1], xerr=[62], fmt="o", color=BLUE, ms=5, lw=1.6); ax.errorbar([0.], [0], xerr=[14.5], fmt="s", color=RED, ms=5, lw=1.6); label(ax, -210, 1, "theory 2025", ha="right", va="center", clip_on=False, color=BLUE); label(ax, -210, 0, "measured 2025", ha="right", va="center", clip_on=False, color=RED); ax.set_yticks([]); ax.set_ylim(-.7, 1.7); ax.set_xlim(-200, 200); ax.spines["left"].set_visible(False); ax.set_xlabel("difference from the measured value (in 10⁻¹¹)"); save(f, "gminus")
# --- block spins, Swendsen-Wang
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
n = 486; idx = np.arange(n * n).reshape(n, n); Tc = 2 / np.log(1 + np.sqrt(2))
def sample(T, sweeps):
    s = rng.choice([-1, 1], (n, n)) if T > Tc else np.ones((n, n), int); p = 1 - np.exp(-2 / T)
    for _ in range(sweeps):
        I, J = [], []
        for d in (0, 1): m = (s == np.roll(s, -1, d)) & (rng.random((n, n)) < p); I.append(idx[m]); J.append(np.roll(idx, -1, d)[m])
        I, J = np.concatenate(I), np.concatenate(J); k, lab = connected_components(coo_matrix((np.ones(len(I), bool), (I, J)), (n * n,) * 2), directed=False); s = rng.choice([-1, 1], k)[lab].reshape(n, n)
    return s if s.sum() > 0 else -s
f = fig(6.5, 4.9)
for j, (T, t) in enumerate(((.985 * Tc, "1.5% too cold"), (Tc, "special"), (1.03 * Tc, "3% too hot"))):
    s = sample(T, 60)
    for i in range(4):
        w = 54; ax = bare(f.add_axes([.12 + i * .222, .655 - j * .325, .214, .3]), ["original", "blocks of 3", "blocks of 9", "blocks of 27"][i] if j == 0 else None); q = s
        for _ in range(i): q = np.sign(q.reshape(len(q) // 3, 3, -1, 3).sum((1, 3)))
        m = min(w, len(q)); ax.imshow(q[:m, :m], cmap=plt.matplotlib.colors.ListedColormap([FILL, INK]), vmin=-1, vmax=1)
    f.text(.105, .805 - j * .325, t, ha="right", va="center", fontsize=8.5, color=INK)
save(f, "blocks")
# --- running lines to unification
f = fig(6.5, 2.9); i0 = np.array([59.01, 29.59, 8.47]); L = np.linspace(2, 18, 300); l0 = np.log10(91.19); sm, ss = np.array([41/10, -19/6, -7]), np.array([33/5, 1, -3])
for j, (t, M) in enumerate((("only known particles", 99), ("with partners at 1 TeV", 3.))):
    ax = f.add_axes([.07 + j * .48, .16, .42, .75]); ax.set_title(t, fontweight="normal", fontsize=8.5)
    for b, bs, a, c, n in zip(sm, ss, i0, (GOLD, TEAL, RED), ("hypercharge", "weak", "strong")):
        y = a - np.log(10) / (2 * np.pi) * (b * (np.minimum(L, M) - l0) + bs * np.maximum(L - M, 0)); line(ax, L, y, c, 2); k = np.argmin(abs(L - 6)); label(ax, 6 if n != "strong" else 6.4, y[k] + {"hypercharge": 3, "weak": 3.2, "strong": -6.5}[n], n, color=c)
    ax.set_ylim(0, 65); ax.set_xlim(2, 18); ax.set_xlabel("energy (GeV)"); ax.set_xticks([4, 8, 12, 16]); ax.set_xticklabels(["10⁴", "10⁸", "10¹²", "10¹⁶"])
    if not j: ax.set_ylabel("1 / strength"); 
save(f, "unify-p")
# --- where a loop gets its size: the share of each doubling of the momentum. Radial integrals over four directions, after Feynman's trick
from scipy.integrate import quad
charge = lambda L: .5 * (np.log(1 + L*L) - L*L / (1 + L*L)); magnet = lambda L: quad(lambda z: 2 * z * (L*L / (L*L + (1 - z)**2))**2, 0, 1)[0]; E = 2.**np.arange(-5, 9)
f = fig(6.5, 2.6)
for i, (F, n, t, c) in enumerate(((charge, np.log(2), "the charge (left loop)", GOLD), (magnet, 1, "the magnetism (right loop)", BLUE))):
    ax = f.add_axes([.08 + i * .5, .19, .41, .7]); ax.set_title(t, fontsize=8.5, fontweight="normal", loc="left", pad=3); y = np.array([F(2 * e) - F(e) for e in E]) / n * 100; ax.bar(np.arange(len(E)) + .5, y, .82, color=c); print(t, np.round(y, 2))
    ax.set_xticks([1, 5, 9, 13]); ax.set_xticklabels(["1/16", "1", "16", "256"]); ax.set_xlabel("momentum in the loop (electron masses)"); ax.set_xlim(0, 15.4 if not i else 14); ax.set_ylim(0, (118, 26)[i]); ax.set_yticks([[0, 50, 100], [0, 10, 20]][i])
    ax.set_ylabel(["one doubling (% of a full step)", "one doubling (% of the total)"][i])
    if not i: arr(ax, (13.2, 109), (15.3, 109), INK, 1.3); label(ax, 13, 109, "and so on, without end", ha="right", va="center")
    else: label(ax, 8, 8, "each step a quarter\nof the one before", va="center")
save(f, "doublings")
# --- two cutoffs, first with the same number put in, then each tuned to the measured strength at rest. Electron loop only
f = fig(6.5, 2.9); me = .511e-3; k = 2 / (3 * np.pi); xe = np.log10(me)
for i, t in enumerate(("the same number put in", "each tuned to the strength at rest")):
    ax = f.add_axes([.08 + i * .495, .18, .425, .72]); ax.set_title(t, fontsize=8.5, fontweight="normal", loc="left", pad=3)
    for Lc, c, ls, w in ((6, GOLD, "-", 3.4 if i else 2), (16, RED, (0, (5, 2.5)), 1.7)):
        b = 137.036 - k * np.log(10**Lc / me) if i else 126.; y = lambda x: b + k * np.log(10) * (Lc - x); line(ax, [xe, Lc], [y(xe), y(Lc)], c, w, ls=ls); dot(ax, (Lc, b), c, 34); print("cutoff", Lc, "in", round(b, 2), "at rest", round(y(xe), 2), "at 10 GeV", round(y(1), 2))
        label(ax, Lc - (.4 if Lc > 9 or not i else -.7), b + (-1.25 if not i or Lc > 9 else .9), f"cutoff 10{'⁶' if Lc == 6 else '¹⁶'} GeV", color=c, ha="right" if Lc > 9 or not i else "left")
    ax.scatter([xe], [137.036], s=70, facecolors="none", edgecolors=INK, lw=1.6, zorder=6); label(ax, xe + .9, 138.6, "measured at rest", va="center"); ax.set_xlim(-4.3, 17.5); ax.set_ylim(124, 141); ax.set_xticks([-3, 1, 6, 11, 16]); ax.set_xticklabels(["10⁻³", "10", "10⁶", "10¹¹", "10¹⁶"]); ax.set_xlabel("energy (GeV)")
    if not i: ax.set_ylabel("1/α")
save(f, "cutoff-p")
# --- the spin of a circling electron gains on its flight if g is more than 2
f = fig(6.5, 3.0)
for i, (a, t) in enumerate(((0, "g = 2"), (.1, "g = 2.2"))):
    ax = flat(f, [i * .5, 0, .49, .92], (-2.6, 2.6), (-2.05, 2.15), t); q = np.linspace(0, 2 * np.pi, 200); line(ax, 1.35 * np.cos(q), 1.35 * np.sin(q), GRID, 1.4)
    for j in range(9 if i else 8):
        u = 2 * np.pi * j / 8; p = np.array([np.cos(u - np.pi / 2), np.sin(u - np.pi / 2)]) * 1.35; h = u; s_ = u * (1 + a); last = i and j == 8
        if not last: arr(ax, p, p + .78 * np.array([np.cos(h), np.sin(h)]), MUTE, 1.2, 8)
        arr(ax, p, p + (.78 if last else .6) * np.array([np.cos(s_), np.sin(s_)]), RED if last else GOLD, 2.2, 11); dot(ax, p, BLUE, 26)
    if i: ctr(ax, 0, -1.8, "red: after one lap, 36° ahead", color=RED, fontsize=8)
    else: ctr(ax, 0, .15, "gold: spin", color=GOLD, fontsize=8); ctr(ax, 0, -.2, "grey: flight", color=MUTE, fontsize=8)
save(f, "spinrace-p")
