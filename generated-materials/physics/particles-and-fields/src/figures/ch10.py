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
for n, q in (("tau lepton", 1.777), ("bottom quark", 4.18), ("Z boson", 91.19), ("LHC jets", 2000)): v = R.alpha_s(q); dot(ax, (q, v), STRONG, 28); label(ax, q * 1.12, v + .035, f"{n}: {v:.2f}" if n != "Z boson" else "Z boson: 0.118")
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
