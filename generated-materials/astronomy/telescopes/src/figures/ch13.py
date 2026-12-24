import os; os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")    # many threads slow down small matrices
from _c import *
import eht_image as e
from scipy.special import j0, j1, jv
from scipy.integrate import solve_ivp
from scipy.ndimage import gaussian_filter, zoom
from scipy.optimize import minimize
r = np.load(f"{SRC}/data/eht_result.npz"); uv = r["uv"] / 1e9; q = np.hypot(*uv.T); UAS = e.UAS
PLACE = {"AA": "Chile", "AP": "Chile", "SM": "Hawaii", "JC": "Hawaii", "AZ": "Arizona", "LM": "Mexico", "PV": "Spain"}
# --- light passing a black hole: rays and the view.  Lengths in units of m = GM/c^2
def path(b):
    """Ray that comes back from the eye with sideways offset b: u'' = 3u^2 - u, with u = m/r."""
    end = lambda p, y: y[0] - .5; end.terminal = True
    out = lambda p, y: y[0] - 1 / 60; out.terminal = True; out.direction = -1
    s = solve_ivp(lambda p, y: [y[1], 3 * y[0]**2 - y[0]], (0, 40), [1 / 60, np.sqrt(1 / b**2 - (1 - 2 / 60) / 60**2)], events=(end, out), max_step=.02, rtol=1e-9)
    p0 = np.arcsin(b / 60); return np.cos(s.t + p0) / s.y[0], np.sin(s.t + p0) / s.y[0], len(s.t_events[0]) > 0
def glowing(b):
    """Brightness of thin gas that falls in from rest, glowing as 1/r^2 (a simple model)."""
    rt = 2. if b < 27**.5 else max(np.roots([1, 0, -b * b, 2 * b * b]).real); R = rt + 1e-4 + np.geomspace(1e-4, 60, 4000); f = 1 - 2 / R; k = np.sqrt(np.clip(1 - f * b * b / R**2, 1e-12, None)); I = 0
    for s in ((1, -1) if b > 27**.5 else (1,)): g = 1 / (1 / f - s * k / f * np.sqrt(2 / R)) if s < 0 else 1 / (1 / f + k / f * np.sqrt(2 / R)); I = I + np.trapezoid(g**2 / R**2 / k, R)
    return I
f = fig(6.5, 3.0); ax = bare(f.add_axes([0, 0, .6, .93]), "Lines of sight, followed back from the eye"); ax.set_aspect("equal"); ax.set_xlim(-14, 21); ax.set_ylim(-11.5, 11.5)
for b in (1, 2.5, 4, 5, 5.3, 6, 7.5, 9.5):
    for s in (1, -1): x, y, fell = path(b); x = np.where(x > 14, np.nan, x); ax.plot(x, s * y, color=RED if fell else BLUE, lw=1.1, ls=(0, (4, 2)) if fell else "-")
ax.add_patch(plt.Circle((0, 0), 2, color=INK, zorder=5)); arrow(ax, (15, -5.196), (15, 5.196), arrowstyle="<|-|>", color=INK); ax.text(15.7, 0, "10.4 m\nend in\nthe hole", va="center", fontsize=8.5); label(ax, 17.6, -8.0, "to the eye", ha="center", va="center", color=MUTE); arrow(ax, (15.6, -9.6), (19.6, -9.6))
ax = bare(f.add_axes([.63, .12, .36, .72]), "What the eye sees (a simple model)"); m = np.linspace(-13, 13, 261); X, Y = np.meshgrid(m, m); bb = np.linspace(.01, 19, 900); ax.imshow(np.interp(np.hypot(X, Y), bb, [glowing(b) for b in bb]), cmap=glow, extent=[-13, 13, -13, 13], vmin=0, interpolation="bilinear"); ax.add_patch(plt.Circle((0, 0), 2, fill=False, ec="#fefefe", lw=1, ls=(0, (2, 2)))); ax.text(0, 0, "size of\nthe hole", color="#fefefe", ha="center", va="center", fontsize=6); save(f, "shadow")
# --- the Earth as M87 sees it, and the ripples measured
ST = dict(Chile=(-23.03, -67.75), Hawaii=(19.82, -155.48), Mexico=(18.99, -97.31), Spain=(37.07, -3.39), Arizona=(32.70, -109.89)); dec = np.radians(12.39)
def seen(lat, lon, lon0): a, o = np.radians(lat), np.radians(np.asarray(lon) - lon0); return np.cos(a) * np.sin(o), np.sin(a) * np.cos(dec) - np.cos(a) * np.sin(dec) * np.cos(o), np.sin(a) * np.sin(dec) + np.cos(a) * np.cos(dec) * np.cos(o)
f = fig(6.5, 3.1)
for i, (lon0, ttl) in enumerate([(-62, "Early in the night"), (-108, "Three hours later")]):
    ax = bare(f.add_axes([.0 + i * .265, .18, .255, .62]), ttl); ax.set_aspect("equal"); ax.add_patch(plt.Circle((0, 0), 1, color=FILL, zorder=0)); ax.set_xlim(-1.08, 1.08); ax.set_ylim(-1.08, 1.08)
    for la in range(-60, 90, 30): x, y, z = seen(la, np.arange(0, 361, 3), lon0); x[z < 0] = np.nan; ax.plot(x, y, color=MUTE if la == 0 else GRID, lw=.8, zorder=1)
    for lo in range(0, 360, 30): x, y, z = seen(np.arange(-90, 91, 3), lo, lon0); x[z < 0] = np.nan; ax.plot(x, y, color=GRID, lw=.8, zorder=1)
    P = {k: seen(*v, lon0) for k, v in ST.items()}; P = {k: p for k, p in P.items() if p[2] > .15}
    for a in P:
        for b in P:
            if a < b: ax.plot(*zip(P[a][:2], P[b][:2]), color=BLUE, lw=.9, zorder=2)
    for k, p in P.items(): ax.plot(*p[:2], "o", color=RED, ms=5, zorder=3); ax.text(p[0] + .04, p[1] + {"Arizona": .1, "Spain": .1}.get(k, -.14), k, fontsize=7.5, ha="center", va="center", zorder=4)
ax = f.add_axes([.62, .15, .37, .74]); ax.plot(*np.r_[uv, -uv].T, ".", color=BLUE, ms=3); ax.set_aspect("equal"); ax.set_xlim(10.5, -10.5); ax.set_ylim(-9.6, 9.6); ax.set_xticks([-8, -4, 0, 4, 8]); ax.set_yticks([-8, -4, 0, 4, 8]); ax.set_title("Ripples measured (billions of λ)"); [ax.add_patch(plt.Circle((0, 0), k, fill=False, ec=GRID, lw=1)) for k in (206265 / 25e-6 / 1e9, 206265 / 50e-6 / 1e9)]
label(ax, 0, 8.4, "25 µas", ha="center", fontsize=7.5, color=MUTE, va="bottom"); label(ax, 0, 1.75, "50 µas", ha="center", fontsize=7.5, color=MUTE, va="bottom"); save(f, "ehtsites")
# --- strength against baseline
def ringV(d, w, b): return .6 * np.abs(j0(np.pi * d * UAS * b)) * np.exp(-(np.pi * w * UAS * b)**2 / 4 / np.log(2))
f = fig(6.5, 2.9); ax = f.add_axes([.075, .16, .9, .76]); b = np.linspace(.01, 8.6, 700) * 1e9; ax.errorbar(q, r["amp"], np.minimum(r["sig"], r["amp"] * .8), fmt="o", ms=3.4, color=BLUE, elinewidth=.6, ecolor=GRID, mec=PAPER, mew=.3); ax.set_yscale("log"); no = r["amp"] < 3e-3; ax.plot(q[no], 0 * q[no] + 3.9e-3, "v", color=BLUE, ms=3.6); print(no.sum(), "strengths too weak to measure, between", q[no].min(), q[no].max())
ax.plot(b / 1e9, ringV(42, 15, b), color=RED, lw=1.6); ax.plot(b / 1e9, ringV(21, 15, b), color=GOLD, lw=1.6, ls=(0, (5, 2))); ax.set_ylim(3e-3, 1); ax.set_yticks([.01, .1, 1], ["0.01", "0.1", "1"]); ax.set_xlim(0, 8.7); ax.set_xlabel("baseline (billions of λ)"); ax.set_title("Strength of the fringes (Jy)")
label(ax, 3.3, .47, "a ring 21 µas wide", ha="left", color=GOLD, fontweight="bold"); label(ax, 2.05, .012, "a ring\n42 µas wide", ha="center", color=RED, fontweight="bold")
for x, y, t in [(1.35, .1, "Arizona–\nMexico"), (4.15, .15, "Chile–\nMexico"), (5.35, .24, "Chile–\nArizona"), (6.5, .24, "Chile–\nSpain"), (7.2, .125, "Chile–\nHawaii"), (8.25, .075, "Hawaii–\nSpain")]: label(ax, x, y, t, ha="center", va="center", fontsize=7.5, color=MUTE)
save(f, "ehtdata")
# --- closure phase through the night, against rings with a bright side
uB = np.array([e.uv[l] for l in e.legs]); uA = r["uv"]; T0 = {s: np.mean([float(x[0]) for x, k in zip(e.rows, e.scan) if k == s]) for s in np.unique(e.scan)}
def model(kind, p, d, w, a=0, pa=0):
    x = np.pi * d * UAS * np.hypot(*p.T) + 1e-9; c = np.cos(np.arctan2(p[:, 0], p[:, 1]) - np.radians(pa)); g = .6 * np.exp(-(np.pi * w * UAS * np.hypot(*p.T))**2 / 4 / np.log(2))
    return g * {"ring": j0(x) + 1j * a * j1(x) * c, "disc": 2 * j1(x) / x + 2j * a * jv(2, x) / x * c, "blob": 1 + 0 * c}[kind]
tri = lambda V: np.degrees(np.angle(V[e.leg].prod(1)))
k = [i for i, t in enumerate(e.tri) if "-".join((t[0][0][1], t[0][1][1], t[0][2][1])) == "AA-AZ-LM"]; t = [T0[e.tri[i][0][0][0]] for i in k]
f = fig(6.5, 2.6); ax = f.add_axes([.09, .18, .62, .72]); ax.errorbar(t, np.degrees(e.cp[k]), np.degrees(e.sC[k]), fmt="o", color=BLUE, ms=4.5, elinewidth=1, zorder=4)
for pa, c, s, n in [(180, RED, "-", "ring, bright in the south"), (0, VIOLET, (0, (5, 2)), "ring, bright in the north")]: y = tri(model("ring", uB, 42, 15, .5, pa))[k]; ax.plot(t, y, color=c, ls=s); label(ax, max(t) + .12, y[-1], n, color=c, va="center", fontweight="bold")
ax.plot([min(t), max(t)], [0, 0], color=TEAL, ls=(0, (1, 1.5))); label(ax, max(t) + .12, 0, "even ring", color=TEAL, va="center", fontweight="bold"); ax.set_ylim(-180, 180); ax.set_yticks([-180, -90, 0, 90, 180]); ax.set_xlabel("time, in hours (UT), 11 April 2017"); ax.set_title("Closure phase of Chile, Arizona and Mexico (degrees)"); save(f, "ehtclosure")
# --- printed twin of the live figure: four shapes against the data
f = fig(6.5, 4.5); g = np.linspace(-45, 45, 180); GX, GY = np.meshgrid(-g, g); R_ = np.hypot(GX, GY); C = np.cos(np.arctan2(GX, GY) - np.pi)
SH = [("Soft blob", "blob", (0, 42), np.exp(-R_**2 * 4 * np.log(2) / 42**2)), ("Even disc", "disc", (68, 8), 1. * (R_ < 34)), ("Even ring", "ring", (42, 15), 1. * (abs(R_ - 21) < 1.5)), ("Ring, brighter\nin the south", "ring", (42, 15, .5, 180), (abs(R_ - 21) < 1.5) * (1 + .5 * C))]
for i, (n, kd, p, I) in enumerate(SH):
    s = {"disc": 8, "ring": 15}.get(kd, 0) / 2.355 * 2; ax = bare(f.add_axes([.055 + i * .242, .72, .215, .215]), n); ax.imshow(gaussian_filter(I, s), cmap=glow, extent=[45, -45, -45, 45], vmin=0); VA, W = np.abs(model(kd, uA, *p)), tri(model(kd, uB, *p))
    ax = f.add_axes([.055 + i * .242, .43, .195, .215]); ax.semilogy(q, r["amp"], ".", color=GRID, ms=5); ax.semilogy(q, VA, ".", color=RED, ms=2.6); ax.set_ylim(3e-3, 1); ax.set_xlim(0, 8.7); ax.set_xticks([0, 4, 8]); ax.set_yticks([.01, .1, 1], ["0.01", "0.1", "1"] if i == 0 else ["", "", ""]); ax.minorticks_off(); m1 = np.mean(((VA - r["amp"]) / r["sig"])**2); ax.set_title(f"misfit {m1:.0f}", fontsize=8.5, fontweight="normal", loc="right", pad=2)
    ax = f.add_axes([.055 + i * .242, .09, .195, .215]); ax.plot([-180, 180], [-180, 180], color=GRID, lw=3, zorder=0); ax.plot(np.degrees(e.cp), W, ".", color=TEAL, ms=4); ax.set_xlim(-185, 185); ax.set_ylim(-195, 195); ax.set_xticks([-180, 0, 180], ["−180°", "0°", "180°"]); [z.set_ha(h) for z, h in zip(ax.get_xticklabels(), ("left", "center", "right"))]; ax.set_yticks([-180, 0, 180], ["−180°", "0°", "180°"] if i == 0 else ["", "", ""]); m2 = np.mean(2 * (1 - np.cos(np.radians(W) - e.cp)) / e.sC**2); ax.set_title(f"misfit {m2:.0f}", fontsize=8.5, fontweight="normal", loc="right", pad=2); print(n, f"amplitude misfit {m1:.1f}, closure misfit {m2:.1f}")
f.text(.5, .345, "baseline (billions of λ)", ha="center", fontsize=8); f.text(.5, .005, "closure phase measured", ha="center", fontsize=8); f.text(.0, .535, "strength (Jy)", rotation=90, va="center", ha="right", fontsize=8.5, fontweight="bold"); f.text(.0, .195, "from the shape", rotation=90, va="center", ha="right", fontsize=8.5, fontweight="bold"); save(f, "ehtshapes-p")
# --- the search on its way downhill
def show(ax, im, bar=False):
    ax.imshow(zoom(im, 6, order=1), cmap=glow, vmin=0, extent=[60, -60, -60, 60])
    if bar: ax.plot([-15, -55], [-52, -52], color="#fefefe", lw=2); ax.text(-35, -49, "40 µas", color="#fefefe", ha="center", va="bottom", fontsize=8)
soft = lambda s: gaussian_filter(s.reshape(40, 40), 15 / 2.355 / 3); f = fig(6.5, 2.05); p0 = e.blob(50)
def score(I): return np.mean(((np.abs(e.A @ I) - e.d) / e.sA)**2), np.mean(2 * (1 - np.cos(np.angle((e.B @ I)[e.leg].prod(1)) - e.cp)) / e.sC**2)
for i, (n, ttl) in enumerate([(0, "Start: the prior"), (10, "After 10 steps"), (40, "After 40 steps"), (-1, "The end")]):
    I = p0 if n == 0 else r["sharp50"].ravel() if n < 0 else np.exp(minimize(e.loss, np.log(p0), args=(p0, 300, 30), jac=True, method="L-BFGS-B", bounds=[(-30, 0)] * 1600, options=dict(maxiter=n)).x)
    ax = bare(f.add_axes([i * .252, .13, .244, .76]), ttl); show(ax, soft(I), i == 3); a, c = score(I); f.text(.122 + i * .252, .02, f"misfits {a:.1f} and {c:.1f}", ha="center", fontsize=8.5); print(ttl, f"{a:.2f} {c:.2f}")
save(f, "ehtsteps")
f = fig(6.5, 3.3)
for i, (t, k) in enumerate([("Our picture", "im50"), ("The bare pixels", "sharp50")]):
    im = r[k]; ax = bare(f.add_axes([i * .5, 0, .49, .93]), t); ax.imshow(zoom(im, 6, order=1) if i == 0 else im, cmap=glow, vmin=0, extent=[60, -60, -60, 60]); ax.plot([-15, -55], [-52, -52], color="#fefefe", lw=2); ax.text(-35, -50, "40 µas", color="#fefefe", ha="center", va="bottom", fontsize=8.5)
    if i == 0: ax.text(0, 53, "north", color="#fefefe", ha="center", va="center", fontsize=8.5); ax.text(55, 0, "east", color="#fefefe", ha="center", va="center", fontsize=8.5, rotation=90)
save(f, "ehtimage")
# --- two pictures, and the ripples in which they differ
f = fig(6.5, 2.35); G = np.linspace(-9e9, 9e9, 121); U, V_ = np.meshgrid(G, G); M = np.exp(2j * np.pi * (U.ravel()[:, None] * e.X.ravel() + V_.ravel()[:, None] * e.Y.ravel())); D = np.abs(np.abs(M @ r["sharp50"].ravel()) - np.abs(M @ r["sharp66"].ravel())).reshape(121, 121)
for i, (t, k) in enumerate([("Prior 50 µas wide", "im50"), ("Prior 66 µas wide", "im66")]): ax = bare(f.add_axes([i * .315, .06, .305, .84]), t); show(ax, r[k], i == 0)
ax = f.add_axes([.695, .15, .3, .75]); ax.imshow(D, cmap=plate, extent=[-9, 9, -9, 9], vmin=0, vmax=.14); ax.plot(*np.r_[uv, -uv].T, ".", color=RED, ms=1.8); ax.set_xlim(9, -9); ax.set_xticks([-8, 0, 8]); ax.set_yticks([-8, 0, 8]); ax.set_title("Where they differ", fontsize=8.5, fontweight="normal", pad=3); save(f, "ehtghost")
i = D.argmax(); print(f"largest difference {D.max():.2f} Jy at {np.hypot(U.ravel()[i], V_.ravel()[i])/1e9:.2f} billion wavelengths")
# --- fake skies: the same telescopes, gaps, noise and miscalibration, but a sky that we know
X, Y = e.X / UAS, e.Y / UAS; rr = np.hypot(X, Y); th = np.array([a[2] for a in e.amps]); real = e.d.copy(), e.cp.copy(), e.sA.copy()
FAKE = {"A ring": np.exp(-(rr - 21)**2 / 32) * (1 - .5 * np.cos(np.arctan2(X, Y))), "A disc": 1 / (1 + np.exp((rr - 28) / 2)), "Two blobs": np.exp(-((X - 14)**2 + (Y - 14)**2) / 72) + .7 * np.exp(-((X + 14)**2 + (Y + 14)**2) / 72)}
def fake(I, seed):
    rng = np.random.default_rng(seed); G = {}; gain = lambda s, x: G.setdefault((s, x), np.exp(rng.normal() * (.3 if x == "LM" else .07)))
    d = np.array([abs(v) * gain(s, a) * gain(s, b) for v, ((s, a, b), _, _) in zip(e.A @ I, e.amps)]); e.d = np.abs(d + th * (rng.normal(size=len(d)) + 1j * rng.normal(size=len(d))))
    e.sA = np.hypot(th, np.where(e.LMT, .3, .1) * e.d); e.cp = np.angle((e.B @ I)[e.leg].prod(1)) + e.sC * rng.normal(size=len(e.cp))
f = fig(6.5, 6.2)
for j, (n, I) in enumerate(FAKE.items()):
    I = .6 * I / I.sum(); ax = bare(f.add_axes([.04 + j * .32, .655, .31, .305]), n); show(ax, soft(I), j == 0)
    for i, w in enumerate((50, 66)): fake(I.ravel(), 1); s, *_ = e.image(w); ax = bare(f.add_axes([.04 + j * .32, .33 - i * .325, .31, .305])); show(ax, soft(s)); print(n, "prior", w, "misfits %.2f %.2f" % score(s.ravel()), "ring %.0f, PA %.0f" % e.ring(soft(s)))
for y, t in [(.807, "the true sky"), (.483, "our program, prior 50"), (.158, "our program, prior 66")]: f.text(.02, y, t, rotation=90, ha="center", va="center", fontsize=9, fontweight="bold")
e.d, e.cp, e.sA = real; save(f, "ehtfake")
# --- prediction against measurement
f = fig(6.5, 2.3); d = r["amp"]; ax = f.add_axes([.07, .2, .4, .7]); ax.loglog(d, r["V50"], "o", ms=3.4, color=BLUE, mec=PAPER, mew=.3); ax.plot([1e-3, 1], [1e-3, 1], color=MUTE, lw=1); ax.set_xlim(8e-3, .6); ax.set_ylim(8e-3, .6); ax.set_xticks([.01, .1], ["0.01", "0.1"]); ax.set_yticks([.01, .1], ["0.01", "0.1"]); ax.set_xlabel("measured strength (Jy)"); ax.set_title("From the picture (Jy)")
ax = f.add_axes([.58, .2, .4, .7]); g = np.degrees; ax.errorbar(g(r["cp"]), g(r["W50"]), None, g(r["scp"]), fmt="o", ms=3.4, color=TEAL, elinewidth=.6, ecolor=GRID, mec=PAPER, mew=.3); ax.plot([-180, 180], [-180, 180], color=MUTE, lw=1); ax.set_xticks([-180, -90, 0, 90, 180]); ax.set_yticks([-180, 0, 180]); ax.set_xlabel("measured closure phase (degrees)"); ax.set_title("From the picture (degrees)"); save(f, "ehtfit")
