from _c import *
import vacuum as VA
# --- open questions by energy
f = fig(6.5, 3.4); ax = f.add_axes([.26, .15, .72, .82]); R = [("quantum gravity", 16, 19.1, "string scale to Planck scale"), ("three families, masses", 3, 19, ""), ("one force?", 14, 17, "protons decay?"), ("origin of neutrino masses", -1, 15, "seesaw"), ("excess of matter", 2, 15, ""), ("strong CP: the axion", 8, 17, "scale behind the axion"), ("why the Higgs is light", 2.5, 5, "colliders"), ("dark matter", -31, 19, "wider than this chart"), ("dark energy", -11.7, -11.6, "0.002 eV")]
for i, (n, a, b, s) in enumerate(R[::-1]):
    c = BLUE; lo = max(a, -13); ax.barh([i], [max(b - lo, .35)], .5, left=lo, color=BLUE, alpha=.85); label(ax, -13.6, i, n, ha="right", va="center", clip_on=False)
    if s: (ctr(ax, (lo + b) / 2, i, s, color=PAPER, fontsize=8) if b - lo > 8 else label(ax, lo - .4 if lo > 5 else b + .5, i, s, ha="right" if lo > 5 else "left", va="center", fontsize=8, color=MUTE))
ax.axvline(3.5, color=RED, lw=1, ls=(0, (4, 3)), zorder=0); label(ax, 3.3, 8.55, "LHC", color=RED, ha="right"); ax.set_xlim(-13, 20); ax.set_ylim(-.6, 9); ax.set_yticks([]); ax.set_xlabel("energy (GeV)"); ax.set_xticks([-12, -6, 0, 6, 12, 18]); ax.set_xticklabels(["10⁻¹²", "10⁻⁶", "1", "10⁶", "10¹²", "10¹⁸"]); save(f, "questions")
# --- SU(5)
f = fig(6.5, 3.35); ax = flat(f, [0, 0, 1, 1], (-.4, 13), (-1.05, 5.9)); ax5 = ["red", "green", "blue", "weak 1", "weak 2"]; q5 = ["−⅓", "−⅓", "−⅓", "+1", "0"]
label(ax, -.2, 5.5, "the 5: one axis each, charge reversed"); C = lambda x, y, s, c: (ax.add_patch(plt.Rectangle((x, y), .92, .82, color=c, lw=0)), ctr(ax, x + .46, y + .41, s, color=PAPER, fontsize=9, fontweight="bold"))
for i, s in enumerate(("d̄", "d̄", "d̄", "e", "ν")): label(ax, 1.9, 4.2 - i + .41, f"{ax5[i]}  {q5[i]}", ha="right", va="center", color=MUTE, fontsize=8); C(2.1, 4.2 - i, s, STRONG if i < 3 else TEAL)
label(ax, 5.6, 5.5, "the 10: a pair of different axes each, charges added"); T = [["", "ū", "ū", "u", "d"], ["", "", "ū", "u", "d"], ["", "", "", "u", "d"], ["", "", "", "", "ē"], [""] * 5]
for i in range(5):
    ctr(ax, 7.46 + i, .85, ax5[i], color=MUTE, fontsize=8); ctr(ax, 7.46 + i, .43, q5[i], color=MUTE, fontsize=8)
    if i < 4: label(ax, 6.8, 4.2 - i + .41, f"{ax5[i]}  {q5[i]}", ha="right", va="center", color=MUTE, fontsize=8)
    for j in range(5):
        if T[i][j]: C(7 + j, 4.2 - i, T[i][j], STRONG if j < 3 else (VIOLET if T[i][j] != "ē" else TEAL))
        elif i < 4: ax.add_patch(plt.Rectangle((7 + j, 4.2 - i), .92, .82, color=FILL, lw=0))
label(ax, -.2, -.8, "bar: antiparticle        3 + 2 = 5        3 + 6 + 1 = 10        5 + 10 = 15 fields", color=MUTE, fontsize=8.5); save(f, "su5")
# --- running of lambda
f = fig(6.5, 2.8); ax = f.add_axes([.09, .17, .66, .78]); ax.axhline(0, color=INK, lw=.8); ax.axhspan(-.2, 0, color=FILL, lw=0)
for d, c, n in ((-.05, TEAL, "top 5% weaker"), (-.03, TEAL, "3% weaker"), (0, HIGGS, "as measured"), (.02, RED, "2% stronger")):
    s = VA.run(yt=.9359 * (1 + d)); t = np.linspace(s.t[0], s.t[-1], 400); y = s.sol(t)[4]; m = y > -.12; line(ax, np.exp(t[m]), y[m], c, 2.4 if d == 0 else 1.4); i = np.where(m)[0][-1]; label(ax, 1.6e19, y[i] + {-.05: .006, -.03: .004, 0: .003, .02: -.008}[d], n, color=c, va="center", clip_on=False); print("lam", d, VA.turns_negative(s))
ax.set_xscale("log"); ax.set_xlim(173, 1.22e19); ax.set_ylim(-.12, .14); ax.set_xlabel("energy (GeV)"); ax.set_ylabel("self-coupling λ"); label(ax, 400, -.1, "below zero: our vacuum is not the lowest", color=MUTE); ax.set_xticks([1e4, 1e8, 1e12, 1e16]); ax.set_xticklabels(["10⁴", "10⁸", "10¹²", "10¹⁶"]); save(f, "vacuum-run")
# --- how hard a dark particle can knock a xenon nucleus, head on
f = fig(6.5, 2.9); ax = f.add_axes([.1, .17, .74, .78]); MXe = 131.29 * .931494; m = np.logspace(.7, 4, 300)
knock = lambda m, v: 2 * (m * MXe / (m + MXe))**2 * (v / 299792.458)**2 / MXe * 1e6
ax.axhspan(5.4, 55, color=FILL, lw=0)
for v, c, n in ((794, BLUE, "fastest,\n794 km/s"), (230, TEAL, "typical,\n230 km/s")): line(ax, m, knock(m, v), c, 2.2); label(ax, 1.15e4, knock(1e4, v), n, color=c, va="center", clip_on=False)
ax.axhline(248, color=RED, lw=1.2, ls=(0, (5, 3))); label(ax, 5.6, 285, "the event of 2023: 248 keV", color=RED); label(ax, 1050, 17, "where LZ usually\nlooks: 5 to 55 keV", color=MUTE, va="center"); dot(ax, (100, knock(100, 230)), TEAL, 36); print("knock 100 GeV", knock(100, 230), knock(100, 794), "40 GeV", knock(40, 230), knock(40, 794))
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(5, 1e4); ax.set_ylim(1, 2500); ax.set_xticks([10, 100, 1e3, 1e4]); ax.set_xticklabels(["10", "100", "1,000", "10,000"]); ax.set_yticks([1, 10, 100, 1000]); ax.set_yticklabels(["1", "10", "100", "1,000"]); ax.set_xlabel("mass of the dark particle (GeV)"); ax.set_ylabel("hardest knock (keV)"); save(f, "o-knock")
# --- matter thins out, the vacuum does not; and what that does to the expansion
from scipy.integrate import quad
OM, OL, TH = .315, .685, 977.8 / 67.4; age = lambda a, x=1: quad(lambda s: TH / np.sqrt(OM / s + OL * x * s * s), 0, a)[0]
f = fig(6.5, 2.9); ax = f.add_axes([.08, .18, .4, .72]); ax.set_title("energy per cubic metre", fontsize=8.5, fontweight="normal", loc="left", pad=3); s = np.linspace(.3, 1.6, 300); k = 3.5 / OL
line(ax, s, k * OM / s**3, BLUE, 2.2); line(ax, s, 0 * s + 3.5, VIOLET, 2.2); label(ax, .56, 11.5, "matter", color=BLUE); label(ax, 1.58, 3.9, "empty space", color=VIOLET, ha="right"); ax.axvline(1, color=MUTE, lw=.8, ls=(0, (3, 3))); label(ax, 1.02, 13.6, "today", color=MUTE)
ax.set_ylim(0, 15); ax.set_xlim(.3, 1.6); ax.set_xlabel("size of the universe (today = 1)"); ax.set_ylabel("in proton masses"); ax.set_xticks([.5, 1, 1.5])
ax = f.add_axes([.58, .18, .4, .72]); ax.set_title("size against time", fontsize=8.5, fontweight="normal", loc="left", pad=3); a = np.linspace(.001, 3, 240)
for x, c, n, at in ((0, MUTE, "no vacuum energy", (15.2, .62)), (1, VIOLET, "as measured", (15.2, 1.72)), (5, RED, "five times as much", (.6, 1.72))): line(ax, [age(q, x) for q in a], a, c, 2.2 if x == 1 else 1.5); label(ax, *at, n, color=c); print("vacuum energy x", x, "age at 1:", age(1, x), "speeds up from", (OM / 2 / OL / x)**(1/3) if x else None)
dot(ax, (age(1), 1), VIOLET, 30); q = (OM / 2 / OL)**(1/3); ax.scatter([age(q)], [q], s=34, facecolors=PAPER, edgecolors=VIOLET, lw=1.5, zorder=6); ax.set_xlim(0, 25); ax.set_ylim(0, 2); ax.set_xlabel("thousand million years"); ax.set_yticks([0, 1, 2]); save(f, "expand-p")
# --- energy of empty space: what we know of, against what is measured
f = fig(6.5, 2.2); ax = f.add_axes([.36, .2, .6, .76]); rho = 2.52e-11; R = [("measured", rho, INK), ("jitter up to the electron's mass", (.511e6)**4, EM), ("valley of the Higgs field", .129 * (246.22e9)**4 / 4, HIGGS), ("jitter up to 1 TeV, the LHC's reach", 1e48, EM), ("jitter up to the Planck energy", (1.22e28)**4, RED)]
for i, (n, e, c) in enumerate(R): y = np.log10(e / rho); line(ax, [0, y], [-i, -i], GRID, 1.2); dot(ax, (y, -i), c, 40); label(ax, -4, -i, n, ha="right", va="center", clip_on=False); print("vacuum", n, y)
ax.set_xlim(-2, 128); ax.set_ylim(-4.6, .6); ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_xticks([0, 30, 60, 90, 120]); ax.set_xticklabels(["1", "10³⁰", "10⁶⁰", "10⁹⁰", "10¹²⁰"]); ax.set_xlabel("size, compared with the measured energy of empty space"); save(f, "o-weights")
# --- a neutron with separated charge, and its mirror image
f = fig(6.5, 2.5); ax = flat(f, [0, 0, 1, 1], (0, 13), (0, 5)); line(ax, [6.5, 6.5], [.2, 4.8], MUTE, 1.2, ls=(0, (5, 4))); ctr(ax, 6.5, .02, "mirror", color=MUTE, fontsize=8, va="bottom", bbox=dict(fc=PAPER, ec="none", pad=1.5)); t = np.linspace(.15 * np.pi, 1.7 * np.pi, 80)
for x, up, n in ((3.6, 1, "a neutron"), (9.4, -1, "its mirror image")):
    ax.add_patch(plt.Circle((x, 2.6), 1.15, color=FILL, lw=0)); arr(ax, (x, 2.6 - 1.75 * up), (x, 2.6 + 1.75 * up), BLUE, 2.4, 15); X = x + up * .85 * np.cos(t); Y = 2.6 + .24 * np.sin(t); line(ax, X, Y, BLUE, 1.2); arr(ax, (X[-2], Y[-2]), (X[-1] + up * .06, Y[-1] + .02), BLUE, 1.2, 9)
    ctr(ax, x + .42, 3.3, "+", fontsize=15, color=GOLD); ctr(ax, x + .42, 1.85, "−", fontsize=15, color=GOLD); ctr(ax, x, .35, n); s = 1 if up < 0 else -1; ctr(ax, x + s * 2.05, 2.6 + 1.5 * up, "spin", color=BLUE, fontsize=8.5); ctr(ax, x + s * 2.05, 2.6, "+ at the top", color=GOLD, fontsize=8.5)
save(f, "o-edm")
# --- an angle that rolls to zero, and swings
from scipy.integrate import solve_ivp
f = fig(6.5, 2.6); ax = f.add_axes([.06, .19, .36, .68]); ax.set_title("energy against the angle", fontsize=8.5, fontweight="normal", loc="left", pad=3); q = np.linspace(-np.pi, np.pi, 200); line(ax, q, 1 - np.cos(q), RED, 2.2); dot(ax, (1.7, 1 - np.cos(1.7) + .1), INK, 60); arr(ax, (1.45, 1.05), (.75, .42), INK, 1.4); ax.set_xticks([-np.pi, 0, np.pi]); ax.set_xticklabels(["−180°", "0", "180°"]); ax.set_yticks([]); ax.set_ylim(0, 2.2); ax.set_xlabel("angle θ")
s = solve_ivp(lambda t, y: (y[1], -1.5 / t * y[1] - np.sin(y[0])), (.02, 75), (1.7, 0), rtol=1e-8, atol=1e-10, dense_output=True); t = np.linspace(.02, 75, 1500); y = np.degrees(s.sol(t)[0]); ax = f.add_axes([.53, .19, .45, .68]); ax.set_title("the angle against time, as space expands", fontsize=8.5, fontweight="normal", loc="left", pad=3); ax.axhline(0, color=MUTE, lw=.8); line(ax, t, y, RED, 1.5)
pk = [y[i] for i in range(1, len(y) - 1) if y[i] > y[i - 1] and y[i] > y[i + 1]]; print("axion swings", np.round(pk, 1)); ax.set_yticks([0, 45, 90]); ax.set_yticklabels(["0", "45°", "90°"]); ax.set_xticks([]); ax.set_xlabel("time"); ax.set_xlim(0, 75); save(f, "o-axion")
# --- a proton that decays
f = fig(6.5, 2.2); ax = flat(f, [0, 0, 1, 1], (0, 13), (.1, 4.5)); u1, u2, w = (4, 3), (5.9, 3), (4.95, 3)
fermion(ax, (1.6, 3.8), u1); fermion(ax, (1.6, 2.2), u1); wavy(ax, u1, (6.6, 3), INK, n=7, amp=.12, lw=1.8); fermion(ax, (11, 3.8), (6.6, 3)); fermion(ax, (11, 1.7), (6.6, 3)); fermion(ax, (1.6, 1), (11, 1))
for y, s in ((3.8, "u"), (2.2, "u"), (1, "d")): ctr(ax, 1.3, y, s)
ctr(ax, 5.3, 3.5, "X"); label(ax, 11.25, 3.8, "positron", va="center"); label(ax, 11.25, 1.7, "d̄", va="center"); label(ax, 11.25, 1, "d", va="center"); label(ax, 11.75, 1.35, "pion", va="center", color=MUTE); ctr(ax, .6, 2.3, "proton", color=MUTE); save(f, "o-pdecay")
