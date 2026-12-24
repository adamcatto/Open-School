from _c import *
import running as R, lattice_su2 as LS
rng = np.random.default_rng(8)
# --- order matters: a book
f = fig(6.5, 3.1); from itertools import product
def rot(a, t): c, s = np.cos(t), np.sin(t); return np.array({"x": [[1, 0, 0], [0, c, -s], [0, s, c]], "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[a])
def book(ax, M, ox, oy):
    h = np.array([.5, .16, .75]); V = np.array(list(product((-1, 1), repeat=3))) * h @ M.T; e = np.array([[.87, .5, 0], [-.28, .48, .83]]); view = np.array([.41, -.72, .55]); view = np.cross(e[0], e[1])
    faces = [((0, 1, 3, 2), FILL), ((4, 5, 7, 6), MUTE), ((0, 1, 5, 4), BLUE), ((2, 3, 7, 6), GOLD), ((0, 2, 6, 4), GRID), ((1, 3, 7, 5), PAPER)]
    P = V @ e.T
    for idx, c in sorted(faces, key=lambda q: (V[list(q[0])].mean(0) @ view)): q = P[list(idx)] + (ox, oy); ax.fill(q[:, 0], q[:, 1], fc=c, ec=INK, lw=1, joinstyle="round")
ax = flat(f, [0, 0, 1, 1], (-.2, 13), (-1.3, 5)); A, B = rot("x", np.pi / 2), rot("z", np.pi / 2)
for y, (n1, U, n2, V) in ((3.6, ("turn about x", A, "then about z", B)), (.3, ("turn about z", B, "then about x", A))):
    for i, M in enumerate((np.eye(3), U, V @ U)): book(ax, M, 1.2 + i * 4.6, y)
    for i, n in enumerate((n1, n2)): arr(ax, (2.7 + i * 4.6, y), (4.3 + i * 4.6, y), MUTE, 1.2); ctr(ax, 3.5 + i * 4.6, y + .4, n)
label(ax, 12.2, 1.95, "not the\nsame", color=RED, va="center", ha="center"); save(f, "order")
# --- vertices
f = fig(6.5, 1.9); ax = flat(f, [0, 0, 1, 1], (0, 13), (-.5, 3.3)); W = dict(c=STRONG, curl=True, amp=.13)
fermion(ax, (.3, .5), (2, 1.2)); fermion(ax, (2, 1.2), (3.7, .5)); wavy(ax, (2, 1.2), (2, 2.9), n=6, **W); label(ax, .2, .05, "red quark"); label(ax, 3.8, .05, "green quark", ha="right"); label(ax, 2.35, 2.2, "gluon:\nred, antigreen", color=STRONG, va="center")
c = np.array([6.9, 1.4])
for a in (90, 210, 330): wavy(ax, c, c + 1.5 * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]), n=6, **W)
c = np.array([11, 1.4])
for a in (45, 135, 225, 315): wavy(ax, c, c + 1.7 * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]), n=6, **W)
[dot(ax, p) for p in ((2, 1.2), (6.9, 1.4), (11, 1.4))]; ctr(ax, 6.9, -.3, "three gluons"); ctr(ax, 11, -.3, "four gluons"); save(f, "vertices")
# --- asymptotic freedom
f = fig(6.5, 2.7); ax = f.add_axes([.08, .18, .88, .77]); Q = np.logspace(np.log10(.75), 4, 70); a = [R.alpha_s(q) for q in Q]; line(ax, Q, a, STRONG, 2.3); ax.set_xscale("log"); ax.set_xlim(.2, 1e4); ax.set_ylim(0, .75); ax.axvspan(.2, 1, color=FILL, lw=0); label(ax, .23, .66, "quarks are\nconfined;\nno small\ncoupling", va="top")
# measured: tau decays (arXiv:1312.1501), jets at PETRA (0810.1389, table 3, y23), Z (PDG 2026), jets at the LHC (CMS, 1412.1633, table 4)
for q, v, lo, hi in ((1.777, .332, .012, .012), (14, .1671, .0143, .0143), (22, .1545, .0106, .0106), (34.6, .1404, .0072, .0072), (43.8, .1333, .0069, .0069), (91.19, .118, .0009, .0009), (361, .1013, .0043, .0060), (602, .0902, .0029, .0043), (1164, .0848, .0037, .0044), (1402, .0807, .0040, .0057)): ax.errorbar([q], [v], [[lo], [hi]], fmt="o", color=INK, ms=4, lw=1.1, zorder=5)
for n, q, v in (("tau decays", 2.1, .345), ("jets at PETRA", 16, .195), ("Z boson: 0.118", 95, .145), ("jets at the LHC", 480, .115)): label(ax, q, v, n)
ax.set_xticks([1, 10, 100, 1000, 10000]); ax.set_xticklabels(["1", "10", "100", "1,000", "10,000"]); ax.set_xlabel("energy (GeV)"); ax.set_ylabel("strong coupling"); save(f, "asym")
# --- static potential, SU(2), 12^4, beta 2.4, smeared spatial links
L = 12; U, par = LS.start(L); acc = {}; Rs, Ts = range(1, 7), (2, 3, 4); LS.rng = np.random.default_rng(11)
def smear(U, it=12, w=.35):
    V = U.copy()
    for _ in range(it):
        N = V.copy()
        for d in range(1, 4):
            s = 0
            for e in range(1, 4):
                if e == d: continue
                s = s + LS.mul(LS.mul(V[e], LS.step(V[d], e)), LS.dag(LS.step(V[e], d))); D = LS.step(V[e], e, -1); s = s + LS.mul(LS.mul(LS.dag(D), LS.step(V[d], e, -1)), LS.step(D, d))
            q = V[d] + w * s; N[d] = q / np.sqrt((q**2).sum(0))
        V = N
    return V
data = []
for i in range(260):
    LS.sweep(U, 2.4, par)
    if i >= 60 and i % 5 == 0:
        V = smear(U); T = {}; tt = None
        for t in range(1, 5): tt = U[0] if t == 1 else LS.mul(tt, LS.step(U[0], 0, t - 1)); T[t] = tt
        row = np.zeros((6, 5))
        for d in range(1, 4):
            sp = None
            for r in Rs:
                sp = V[d] if r == 1 else LS.mul(sp, LS.step(V[d], d, r - 1))
                for t in range(1, 5): row[r - 1, t] += LS.mul(LS.mul(sp, LS.step(T[t], d, r)), LS.mul(LS.dag(LS.step(sp, 0, t)), LS.dag(T[t])))[0].mean() / 3
        data.append(row)
D = np.array(data); est = lambda D: np.log(D.mean(0)[:, 3] / D.mean(0)[:, 4]); v = est(D); jk = np.array([est(np.delete(D, k, 0)) for k in range(len(D))]); er = np.sqrt((len(D) - 1) * jk.var(0)); r = np.arange(1, 7.); print("V", v.round(3), er.round(3))
A_ = np.c_[np.ones(6), -1 / r, r]; co = np.linalg.lstsq(A_ / er[:, None], v / er, rcond=None)[0]; print("fit c, e, sigma a^2", co)
f = fig(6.5, 2.7); ax = f.add_axes([.08, .17, .62, .78]); q = np.linspace(.6, 6.4, 200); line(ax, q, co[0] - co[1] / q + co[2] * q, STRONG, 1.8); ax.errorbar(r, v, er, fmt="o", color=INK, ms=4.5, lw=1.2, zorder=5); line(ax, q, co[0] - co[1] / q + (0 * q) + co[2] * 0, GOLD, 1.4, ls=(0, (4, 3))); label(ax, 6.5, co[0] - co[1] / 6.4 + co[2] * 6.4, "measured on\nthe grid", color=STRONG, va="center", clip_on=False); label(ax, 6.5, co[0] - co[1] / 6.4, "1/r part alone,\nas for electricity", color=GOLD, va="center", clip_on=False); ax.set_xlabel("distance (grid steps)"); ax.set_ylabel("energy (1 / grid step)"); ax.set_xlim(.5, 6.4); ax.set_ylim(0, None); save(f, "potential")
# --- field lines / tube
f = fig(6.5, 2.4)
ax = flat(f, [0, 0, .49, .9], (-3, 3), (-2, 2), "electric charges"); Y, X = np.mgrid[-2:2:160j, -3:3:240j]; E = lambda x0: ((X - x0) / np.hypot(X - x0, Y)**3, Y / np.hypot(X - x0, Y)**3); a, b = E(-1.3), E(1.3); ex, ey = a[0] - b[0], a[1] - b[1]; st = [(-1.3 + .12 * np.cos(q), .12 * np.sin(q)) for q in np.linspace(0, 2 * np.pi, 19)[:-1] + .17]; ax.streamplot(X, Y, ex, ey, color=GOLD, linewidth=1, start_points=st, integration_direction="forward", density=30, arrowsize=.7, broken_streamlines=False); ax.streamplot(X, Y, ex, ey, color=GOLD, linewidth=1, start_points=[(-x, y) for x, y in st if x < -1.3 - .03], integration_direction="backward", density=30, arrowsize=.7, broken_streamlines=False); [dot(ax, (x, 0), INK, 110) for x in (-1.3, 1.3)]; ctr(ax, -1.3, 0, "+", color=PAPER, zorder=6); ctr(ax, 1.3, 0, "−", color=PAPER, zorder=6); ax.set_xlim(-3, 3); ax.set_ylim(-2, 2)
ax = flat(f, [.51, 0, .49, .9], (-3, 3), (-2, 2), "quark and antiquark")
for k in np.linspace(-1, 1, 9): x = np.linspace(-2.2, 2.2, 200); line(ax, x, .42 * k * (1 - (x / 2.2)**12)**.5, STRONG, 1.1)
[dot(ax, (x, 0), INK, 110) for x in (-2.2, 2.2)]; ctr(ax, -2.2, -.5, "quark"); ctr(ax, 2.2, -.5, "antiquark"); save(f, "tube")
# --- Regge
f = fig(6.5, 2.7); ax = f.add_axes([.08, .18, .6, .77]); M = np.array([775.26, 1318.2, 1688.8, 1967.0]) / 1000; J = np.arange(1, 5); s, c = np.polyfit(M**2, J, 1); x = np.linspace(0, 4.4, 10); line(ax, x, c + s * x, STRONG, 1.6)
for m, j, n in zip(M, J, ("ρ(770)", "a₂(1320)", "ρ₃(1690)", "a₄(1970)")): dot(ax, (m*m, j), BLUE, 40); label(ax, m*m + .12, j - .24, n)
sig = 1 / (2 * np.pi * s); print("regge slope", s, "sigma GeV^2", sig, "GeV/fm", sig / .19733); ax.set_xlabel("mass squared (GeV²)"); ax.set_ylabel("spin"); ax.set_ylim(0, 4.6); ax.set_xlim(0, 4.4); f.text(.72, .5, f"slope {s:.2f} per GeV²\npull = 1/(2π × slope)\n= {sig:.2f} GeV²\n= {sig/.19733:.1f} GeV per fm", fontsize=8.5, va="center", color=INK); save(f, "regge")
# --- jets
f = fig(6.5, 3.0); ax = flat(f, [.0, 0, .64, .92], (-5, 5), (-.3, 5.4), "a tube snaps, again and again", eq=False); cuts = np.sort(np.r_[-1, 1, rng.uniform(-.93, .93, 7)]); tb = 1.1 + 1.4 * rng.random(7)
xs = [-1] + [c for c in cuts[1:-1]] + [1]
sx = [xs[i + 1] * tb[i] for i in range(7)]; ax.fill([0, -tb[0], *sx, tb[-1]], [0, tb[0], *tb, tb[-1]], color=STRONG, alpha=.3, lw=0); ctr(ax, 0, .85, "tube", color=STRONG)
for i in range(8): c = (xs[i] + xs[i + 1]) / 2; t0 = np.mean([tb[max(i - 1, 0)], tb[min(i, 6)]]); line(ax, [c * t0, c * 4.95], [t0, 4.95], BLUE, 3.2)
[arr(ax, (0, 0), (s * 4.95, 4.95), INK, 1.5, 12) for s in (1, -1)]; label(ax, 4.7, 4.2, "quark", ha="left"); label(ax, -4.75, 4.2, "antiquark", ha="right"); label(ax, .2, -.12, "collision", va="center")
ax = flat(f, [.68, .02, .31, .88], (-1.3, 1.3), (-1.3, 1.3), "what a detector sees"); ax.add_patch(plt.Circle((0, 0), 1.2, fill=False, color=GRID, lw=1.5))
for ax0 in (35, 215):
    for _ in range(9): q = np.radians(ax0 + rng.normal(0, 9)); r = rng.uniform(.6, 1.18); line(ax, [0, r * np.cos(q)], [0, r * np.sin(q)], BLUE, 1.2)
save(f, "jets")
# --- proton mass
f = fig(4.6, 1.15); ax = flat(f, [0, 0, 1, 1], (0, 940), (-.9, 1.5), eq=False); ax.barh([.4], [929], .8, left=9, color=STRONG); ax.barh([.4], [9.02], .8, color=HIGGS); ctr(ax, 470, .4, "motion of quarks and the gluon field: 929 MeV", color=PAPER); ax.annotate("masses of the three quarks: 9 MeV", (4, 0), (30, -.62), color=HIGGS, fontsize=8.5, va="center", arrowprops=dict(arrowstyle="-", color=HIGGS, lw=.9)); save(f, "masspie")
# --- 2D U(1) gauge field
from scipy.special import i0, i1
def u1(beta, n=48, sweeps=400):
    A = rng.uniform(-np.pi, np.pi, (2, n, n)) * (0 if beta > 2 else 1); par = np.indices((n, n)).sum(0) % 2; r = lambda a, d, s=1: np.roll(a, -s, d); out = []
    for s in range(sweeps):
        for d in (0, 1):
            e = 1 - d
            for p in (0, 1):
                up = np.exp(1j * (r(A[e], d) - r(A[d], e) - A[e])); dn = np.exp(1j * (-r(r(A[e], d), e, -1) - r(A[d], e, -1) + r(A[e], e, -1))); st = up + dn; new = A[d] + rng.uniform(-1.5, 1.5, (n, n)); dS = beta * ((np.exp(1j * new) - np.exp(1j * A[d])) * st).real; A[d] = np.where((par == p) & (np.log(rng.random((n, n))) < dS), new, A[d])
        if s > 100 and s % 4 == 0:
            q = []
            for k in (1, 2, 3, 4): a = sum(r(A[0], 0, i) for i in range(k)); b = sum(r(A[1], 1, i) for i in range(k)); q.append(np.cos(a + r(b, 0, k) - r(a, 1, k) - b).mean())
            out.append(q)
    F = A[0] + r(A[1], 0) - r(A[0], 1) - A[1]; return (F + np.pi) % (2 * np.pi) - np.pi, np.mean(out, 0)
f = fig(6.5, 2.7); res = {}
for i, (b, t) in enumerate(((6., "weak coupling"), (1.2, "strong coupling"))): F, W = u1(b); res[b] = W; ax = bare(f.add_axes([i * .325, .04, .315, .84]), t); ax.imshow(F, cmap=diverge, vmin=-np.pi, vmax=np.pi)
ax = f.add_axes([.74, .19, .25, .7]); k = np.array([1, 4, 9, 16]); x = np.linspace(0, 16, 50)
for b, c, t in ((6., BLUE, "weak"), (1.2, RED, "strong")): ax.semilogy(k[res[b] > 2e-3], res[b][res[b] > 2e-3], "o", color=c, ms=4); w = i1(b) / i0(b); line(ax, x, w**x, c, 1.3); print("u1", b, res[b], w)
ax.set_ylim(2e-3, 1.3); ax.set_xlabel("area of the loop"); ax.set_ylabel("average"); label(ax, 8.5, .62, "weak", color=BLUE); label(ax, 5.5, .06, "strong", color=RED); save(f, "lattice-p")
# --- colour carried round a square: turns about two axes
def carry(ax, a, ttl):
    ca, sa = np.cos(np.radians(a)), np.sin(np.radians(a)); H = np.array([[ca, -sa, 0], [sa, ca, 0], [0, 0, 1]]); V = np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]]); q = np.array([1., 0, 0])
    P = [(.9, .3), (6.1, .3), (6.1, 4.1), (.9, 4.1)]; line(ax, *zip(*P, P[0]), GRID, 1.5); ctr(ax, 3.5, 5.55, ttl)
    for i, (n, M) in enumerate((("red to green", H), ("green to blue", V), ("red to green, backwards", H.T), ("green to blue, backwards", V.T))):
        p, r = np.array(P[i]), np.array(P[(i + 1) % 4]); arr(ax, p + (r - p) * .42, p + (r - p) * .62, MUTE, 1.5, 11); m = (p + r) / 2; ctr(ax, m[0] + (0, -.35, 0, .35)[i], m[1] + (-.35, 0, .35, 0)[i], n, color=MUTE, fontsize=7.5, rotation=(0, 90, 0, 90)[i])
        bars(ax, p + (((-.75, .55), (.75, .55), (.75, .55), (-.75, .55))[i]), q, "start" if i == 0 else ""); q = M @ q
    bars(ax, (1.6, -1.55), q, "back")
def bars(ax, c, q, n):
    line(ax, [c[0] - .5, c[0] + .5], [c[1]] * 2, MUTE, .8)
    for k, (v, col, t) in enumerate(zip(q, (RED, TEAL, BLUE), "rgb")):
        x = c[0] + (k - 1) * .32; ax.add_patch(plt.Rectangle((x - .11, c[1]), .22, .75 * v, color=col, lw=0)); ctr(ax, x, c[1] - .17, t, fontsize=7)
    if n: ctr(ax, c[0], c[1] + 1, n, fontsize=8)
f = fig(6.5, 3.1)
for i, (a, t) in enumerate(((90, "links of 90°"), (20, "links of 20°"))): carry(flat(f, [i * .5, 0, .5, 1], (-1.2, 8.2), (-1.9, 5.9)), a, t)
save(f, "colourloop-p")
# --- one over the coupling, one loop, from the Z down to zero and up to 1e19 GeV
def inv(t, i0):
    """1/alpha_s at ln Q = t, from its value i0 at 1e19 GeV, dropping each quark below its mass."""
    top = np.log(1e19); v = i0
    for m, n in ((172.6, 6), (4.18, 5), (1.27, 4), (0, 3)): lo = max(t, np.log(m)) if m else t; v -= (11 - 2 * n / 3) / 2 / np.pi * (top - lo); top = lo
    return v
i0 = 1 / .118 - inv(np.log(91.19), 0); print("1/alpha_s at 1e19 GeV", i0)
def zero(i):
    lo, hi = np.log(1e-6), np.log(1e19)
    for _ in range(80): m = (lo + hi) / 2; lo, hi = (lo, m) if inv(m, i) > 0 else (m, hi)
    return np.exp(lo)
f = fig(6.5, 2.7); ax = f.add_axes([.08, .18, .88, .77])
for d in (-4, 4, 0):
    z = zero(i0 + d); t = np.linspace(np.log(z), np.log(1e19), 300); line(ax, np.exp(t), [inv(x, i0 + d) for x in t], STRONG, 2.3 if d == 0 else 1.2, ls="-" if d == 0 else (0, (4, 3))); dot(ax, (z, 0), STRONG, 30 if d == 0 else 16); print("zero for", i0 + d, "at", z, "GeV")
dot(ax, (91.19, 1 / .118), INK, 26); label(ax, 4e3, 3, "measured at the Z: 8.5"); line(ax, (110, 3e3), (7.9, 4.2), MUTE, .8); label(ax, 1e15, 34, f"{i0:.0f} at 10¹⁹ GeV", color=STRONG)
label(ax, .35, 15, "here the force\nis strong", color=STRONG); arr(ax, (.5, 14), (.17, 1.4), STRONG, 1)
ax.set_xscale("log"); ax.set_xlim(1e-3, 2e19); ax.set_ylim(0, 60); ax.set_xticks([1e-3, 1, 1e3, 1e6, 1e9, 1e12, 1e15, 1e18]); ax.set_xticklabels(["10⁻³", "1", "10³", "10⁶", "10⁹", "10¹²", "10¹⁵", "10¹⁸"]); ax.minorticks_off(); ax.set_xlabel("energy (GeV)"); ax.set_ylabel("1 / strong coupling"); save(f, "zero")
# --- tiles
f = fig(6.5, 2.5); ax = flat(f, [0, 0, 1, 1], (-2.4, 17.6), (-1.2, 9.4), eq=False)
for x0, R in ((0, 3), (8, 4)):
    for i in range(R):
        for j in range(8): ax.add_patch(plt.Rectangle((x0 + i + .06, j + .07), .88, .86, color=GOLD if i == 3 else FILL, alpha=.75 if i == 3 else 1, lw=0))
    [line(ax, [x0 + x] * 2, [0, 8], STRONG, 2.6) for x in (0, R)]; [line(ax, [x0, x0 + R], [y, y], MUTE, 1.2) for y in (0, 8)]; ctr(ax, x0 + R / 2, -.65, f"{R} steps apart: {8 * R} tiles"); label(ax, x0 + R + .2, 4, "antiquark", color=STRONG, va="center") if R == 4 else 0
label(ax, -.2, 4, "quark", color=STRONG, va="center", ha="right"); arr(ax, (-1.2, 5.4), (-1.2, 7.8), MUTE, 1.1); ctr(ax, -1.2, 8.4, "time", color=MUTE); label(ax, 12.2, 6.8, "one step more:\n8 more tiles", color=GOLD, va="center"); save(f, "looptiles")
# --- pulling a pair apart: a 1/r part and a tube
f = fig(6.5, 3.5); K, S_ = 4 / 3 * .3 * .19733, .9; E = lambda r: -K / r + S_ * r; ax = flat(f, [0, .6, 1, .4], (-.3, 6.2), (-.62, .62)); u = 1.05
def tube(x, L, n=7, w=.17):
    for k in np.linspace(-1, 1, n): t = np.linspace(0, L, 80); line(ax, x + t, .0 + w * k * (1 - np.abs(2 * t / L - 1)**10)**.5, STRONG, 1)
    [dot(ax, (x + e, 0), BLUE, 70) for e in (0, L)]
tube(.25, .3 * u); ctr(ax, .4, -.45, "0.3 fm"); tube(1.6, 1. * u); ctr(ax, 2.12, -.45, "1 fm"); tube(4.0, .3 * u); tube(5.35, .3 * u); ctr(ax, 4.83, -.45, "snapped: two mesons")
ax = f.add_axes([.08, .13, .86, .45]); r = np.linspace(.06, 2, 300); line(ax, r, E(r), STRONG, 2); line(ax, r, -K / r, GOLD, 1.4, ls=(0, (4, 3))); line(ax, [1.25, 2], [E(1.25)] * 2, BLUE, 2); dot(ax, (.3, E(.3)), INK, 24); dot(ax, (1, E(1)), INK, 24)
label(ax, 1.42, 1.62, "tube", color=STRONG); label(ax, 1.6, .82, "snapped", color=BLUE); label(ax, 1.5, -.32, "1/r part alone", color=GOLD); ax.set_xlim(0, 2); ax.set_ylim(-1, 1.9); ax.set_xlabel("distance (fm)"); ax.set_ylabel("energy (GeV)"); save(f, "pull-p")
