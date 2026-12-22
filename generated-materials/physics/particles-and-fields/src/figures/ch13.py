from _c import *
import dimuon as D
from matplotlib.patches import Wedge
rng = np.random.default_rng(4)
# --- a slice through a detector, seen along the beam. Radii are CMS's in metres where the text gives them
f = fig(6.5, 4.5); ax = flat(f, [0, 0, .69, 1], (-7.7, 7.7), (-7.7, 7.7)); SH = [(1.29, 1.77, "#2563c9", .28), (1.8, 2.9, "#c98a00", .30), (3.0, 3.6, INK, .22)]
for a, b, c, al in SH: ax.add_patch(Wedge((0, 0), b, 0, 360, width=b - a, color=c, alpha=al, lw=0))
for a, b in ((4.1, 4.55), (4.9, 5.55), (5.95, 6.6)): ax.add_patch(Wedge((0, 0), b, 0, 360, width=b - a, color=STRONG, alpha=.2, lw=0))
for r in (3.95, 4.7, 5.75, 6.85): ax.add_patch(plt.Circle((0, 0), r, fill=False, color=MUTE, lw=2.2))
for r in np.linspace(.12, 1.1, 8): ax.add_patch(plt.Circle((0, 0), r, fill=False, color=GRID, lw=.7))
def track(a, R, q, r1, c, lw=1.8, ls="-", flip=True):                # bends with radius R (m) up to the coil, the other way in the iron
    x, y, t, P = 0., 0., a, [(0, 0)]
    while np.hypot(x, y) < r1: r = np.hypot(x, y); k = 0 if q == 0 else q / R * (1 if r < 3.2 else -.5); t += k * .02; x += .02 * np.cos(t); y += .02 * np.sin(t); P.append((x, y))
    P = np.array(P); line(ax, P[:, 0], P[:, 1], c, lw, ls=ls); return P[-1], t
def shower(p, t, n, L, c):
    for _ in range(n): u = t + rng.normal(0, .33); l = L * rng.uniform(.35, 1); s = np.array(p) + rng.uniform(0, .25 * L) * np.array([np.cos(t), np.sin(t)]); line(ax, [s[0], s[0] + l * np.cos(u)], [s[1], s[1] + l * np.sin(u)], c, .8)
p, t = track(2.55, 4, 1, 1.29, MATTER); shower(p, t, 12, .45, MATTER); p, t = track(3.65, 1, 0, 1.29, EM, ls=(0, (3, 2))); shower(p, t, 12, .45, EM)
p, t = track(5.5, 5, -1, 1.85, STRONG); shower(p, t, 16, .95, STRONG); p, t = track(4.6, 1, 0, 1.85, STRONG, ls=(0, (3, 2))); shower(p, t, 16, .95, STRONG)
track(.75, 9, -1, 7.5, INK, 2.2); track(1.75, 1, 0, 7.6, MUTE, 1.4, (0, (1, 2.2)))
for a, s, c, r in ((2.8, "electron", MATTER, 2.35), (3.65, "photon", EM, 2.35)): pass
T = [(MATTER, "-", "electron: a curved track, then a\nshower in the first calorimeter"), (EM, (0, (3, 2)), "photon: no track, same shower"), (STRONG, "-", "proton, pion, kaon: a track, then a\nshower in the second calorimeter"), (STRONG, (0, (3, 2)), "neutron: no track, same shower"), (INK, "-", "muon: goes through everything,\nand bends back in the iron"), (MUTE, (0, (1, 2)), "neutrino: leaves no sign at all")]
ax2 = flat(f, [.69, 0, .31, 1], (0, 10), (0, 10), eq=False); y = 9.5
label(ax2, 0, y, "what each one leaves", color=MUTE); y -= .55
for c, ls, s in T: k = s.count("\n"); line(ax2, [0, .95], [y - .02] * 2, c, 2, ls=ls); label(ax2, 1.25, y + .1, s, va="top" if 0 else "center" if not k else "top", fontsize=8); y -= .62 + .42 * k
y -= .1; label(ax2, 0, y, "from the inside out", color=MUTE); y -= .5
for c, al, s in ((GRID, 1, "tracker, 1.1 m"), (BLUE, .28, "first calorimeter: crystals"), (GOLD, .3, "second calorimeter: brass"), (INK, .22, "coil of the magnet, 3.8 tesla"), (STRONG, .2, "iron, with muon chambers")): ax2.add_patch(plt.Rectangle((0, y - .15), .95, .3, color=c, alpha=al, lw=0)); label(ax2, 1.25, y, s, va="center", fontsize=8); y -= .46
save(f, "detector")
# --- bending in the tracker
f = fig(6.5, 2.35); ax = f.add_axes([.09, .2, .87, .74])
for p, c in ((1, VIOLET), (2, BLUE), (5, TEAL), (20, GOLD), (100, RED)):
    R = p / (.3 * 3.8); x = np.linspace(0, 1.1, 100); y = R - np.sqrt(R**2 - x**2) if R > 1.1 else None
    if y is None: a = np.linspace(0, np.pi, 200); x, y = R * np.sin(a), R * (1 - np.cos(a)); m = y < .62; x, y = x[m], y[m]
    line(ax, x, y * 100, c, 2); print("p", p, "R", R, "end cm", y[-1] * 100, "sagitta mm", .3 * 3.8 * 1.21 / 8 / p * 1e3)
    label(ax, *{1: (.8, 57), 2: (1.115, y[-1] * 100), 5: (1.115, y[-1] * 100), 20: (1.115, 4.6), 100: (1.115, -1.6)}[p], f"{p} GeV", color=c, va="center", ha="right" if p == 1 else "left", clip_on=False)
ax.set_xlim(0, 1.1); ax.set_ylim(-2, 62); ax.set_xlabel("distance from the beam (m)"); ax.set_ylabel("sideways (cm)"); save(f, "bend")
# --- the spectrum
m, op = D.muon_pairs(); f = fig(6.5, 3.6); ax = f.add_axes([.1, .14, .88, .82]); e = np.logspace(np.log10(2), np.log10(110), 260); w = np.diff(e); x = np.sqrt(e[1:] * e[:-1])
for s, c, lw, n in ((~op, MUTE, 1, "same charges"), (op, BLUE, 1.6, "opposite charges")): h = np.histogram(m[s], e)[0] / w; ax.step(x, np.where(h > 0, h, np.nan), color=c, lw=lw, where="mid")
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(2, 110); ax.set_ylim(.4, 7e5)
for a, y, s, k in ((3.09, 1.15e5, "J/ψ\ncharm + anticharm", "center"), (3.8, 1.5e4, "ψ(2S)", "left"), (9.6, 1.4e4, "Υ\nbottom + antibottom", "center"), (91, 110, "Z", "center")): label(ax, a, y, s, ha=k)
label(ax, 26, 700, "opposite charges", color=BLUE); label(ax, 13.5, 14, "same charges", color=MUTE, ha="right"); ax.set_xticks([2, 5, 10, 20, 50, 100]); ax.set_xticklabels(["2", "5", "10", "20", "50", "100"]); ax.minorticks_off(); ax.set_xlabel("mass of the pair (GeV)"); ax.set_ylabel("pairs per GeV"); save(f, "dimuon")
# --- two zooms
f = fig(6.5, 2.7); ax = f.add_axes([.08, .17, .4, .72]); h, e = np.histogram(m[op], 60, (8.6, 11.2)); x = (e[1:] + e[:-1]) / 2; ax.errorbar(x, h, np.sqrt(h), fmt="o", ms=2.6, color=INK, lw=.9); ax.set_xlim(8.6, 11.2); ax.set_ylim(0, 480); ax.set_title("the Υ family", fontweight="normal", fontsize=8.5); ax.set_xlabel("mass (GeV)"); ax.set_ylabel("pairs")
from scipy.optimize import curve_fit
dm = np.array([0, 10.0234 - 9.4604, 10.3551 - 9.4604]); g = lambda x, a, b, c, q, s, u, v: sum(k * np.exp(-(x - q - d)**2 / 2 / s**2) for k, d in zip((a, b, c), dm)) + u + v * (x - 10); P, C = curve_fit(g, x, h, (300, 100, 60, 9.45, .08, 110, 0), np.sqrt(h)); t = np.linspace(8.6, 11.2, 400); line(ax, t, g(t, *P), BLUE, 1.8); line(ax, t, P[5] + P[6] * (t - 10), MUTE, 1, ls=(0, (4, 3))); print("Upsilon fit", P, np.sqrt(np.diag(C)))
for d, s, k in zip(dm, ("1S", "2S", "3S"), P[:3]): ctr(ax, P[3] + d, P[5] + k + (70 if s == "1S" else 45), s)
ax = f.add_axes([.57, .17, .4, .72]); b, er, x, h, sh = D.peak(m[op], 76, 106, 91, 2, 30); ax.errorbar(x, h, np.sqrt(np.maximum(h, 1)), fmt="o", ms=2.6, color=INK, lw=.9); t = np.linspace(76, 106, 300); line(ax, t, sh(t, *b), WEAK, 1.8); line(ax, t, b[3] + b[4] * (t - 91), MUTE, 1, ls=(0, (4, 3))); ax.set_xlim(76, 106); ax.set_ylim(0, 62); ax.set_title("the Z", fontweight="normal", fontsize=8.5); ax.set_xlabel("mass (GeV)"); label(ax, 77, 52, f"{b[1]:.1f} ± {er[1]:.1f} GeV", color=WEAK); print("Z", b, er); save(f, "peaks")
# --- how often things happen
f = fig(6.5, 2.5); ax = f.add_axes([.36, .19, .6, .79]); rows = [("collisions of protons", 1.38e16, "14 thousand million million"), ("Higgs bosons made", 7.65e6, "8 million"), ("falling apart into two photons", 7.65e6 * .00227, "17,000"), ("into Z, Z and then four e or µ", 7.65e6 * .0262 * .0673**2, "900")]
for i, (n, v, s) in enumerate(rows): ax.barh([-i], [np.log10(v)], .56, color=[MUTE, HIGGS, EM, WEAK][i]); label(ax, -.35, -i, n, ha="right", va="center", clip_on=False); label(ax, np.log10(v) + .2 if i else 15.9, -i, s, va="center", color=INK if i else PAPER, ha="left" if i else "right")
ax.set_xlim(0, 17); ax.set_yticks([]); ax.set_xticks([0, 4, 8, 12, 16]); ax.set_xticklabels(["1", "10⁴", "10⁸", "10¹²", "10¹⁶"]); ax.set_xlabel("number in the data of 2016 to 2018"); save(f, "ladder")
# --- a growing bump
MA = np.arange(100, 160) + .5; bg = np.exp(-.028 * (MA - 100)); bg *= 3000 / bg.sum(); sg = np.exp(-(MA - 125)**2 / 2 / 1.7**2); sg *= 40 / sg.sum()
def z(o, b): o = np.convolve(o, np.ones(5), "valid"); b = np.convolve(b, np.ones(5), "valid"); return np.sign(o - b) * np.sqrt(2 * np.maximum(0, o * np.log(np.maximum(o, 1e-9) / b) - o + b))
f = fig(6.5, 3.1); r = np.random.default_rng(6); N = np.zeros(60); last = 0
for k, y in enumerate((1, 4, 12)):
    N += r.poisson((bg + sg) * (y - last)); last = y; a = f.add_axes([.07 + k * .325, .46, .27, .45]); a.errorbar(MA, N, np.sqrt(N), fmt="o", ms=1.6, lw=.7, color=INK); line(a, MA, bg * y, BLUE, 1.4); a.set_title(f"{y} year{'s' if y > 1 else ''} of data", fontweight="normal", fontsize=8.5); a.set_xticklabels([]); a.set_ylim(0, N.max() * 1.12)
    q = z(N, bg * y); a = f.add_axes([.07 + k * .325, .15, .27, .24]); line(a, MA[2:-2], np.maximum(q, 0), HIGGS, 1.6); a.set_ylim(0, 9); [a.axhline(s, color=c, lw=.9, ls=(0, (4, 3))) for s, c in ((3, EM), (5, RED))]; a.set_yticks([3, 5]); a.set_yticklabels(["3σ", "5σ"]); a.set_xlabel("mass (GeV)"); print("bump", y, q.max(), MA[2:-2][q.argmax()])
save(f, "bump-p")
# --- look elsewhere: 20,000 empty experiments
r = np.random.default_rng(8); S = r.poisson(bg * 4, (20000, 60)); c5 = np.lib.stride_tricks.sliding_window_view(S, 5, axis=1).sum(2); b5 = np.convolve(bg * 4, np.ones(5), "valid"); Z = np.sign(c5 - b5) * np.sqrt(2 * np.maximum(0, c5 * np.log(np.maximum(c5, 1e-9) / b5) - c5 + b5)); one = Z[:, 23]; best = Z.max(1); print("one window >2,3:", (one > 2).mean(), (one > 3).mean(), "anywhere >2,3,4:", (best > 2).mean(), (best > 3).mean(), (best > 4).mean())
f = fig(6.5, 2.5); ax = f.add_axes([.08, .19, .88, .77]); e = np.arange(-4, 5.01, .2); ax.hist(one, e, color=GRID); ax.hist(best, e, color=HIGGS, alpha=.75); label(ax, -2.2, 1300, "at 125 GeV only", color=MUTE, ha="center"); label(ax, 3.1, 2400, "the largest bump anywhere", color=HIGGS); ax.axvline(3, color=EM, lw=1.3, ls=(0, (4, 3))); label(ax, 3.06, 900, f"3σ or more: 1 in {1 / (best > 3).mean():.0f}\ninstead of 1 in 741", color=EM); ax.set_xlim(-4, 5); ax.set_xlabel("size of the bump (σ)"); ax.set_ylabel("experiments"); save(f, "elsewhere")
