from _c import *
import json
sys.path.insert(0, f"{SRC}/code")
KE, K, M = 7.7, 2 * 79 * 1.44, 3727.4
def track(b, R, far, steps=6000):
    v0 = np.sqrt(2 * KE / M); p = np.array([-far, b], float); v = np.array([v0, 0.]); P = [p.copy()]
    a = lambda p: K / M * p / max(np.hypot(*p), R)**3
    for _ in range(steps):
        dt = max(np.hypot(*p), 8.) / v0 / 60; v = v + a(p) * dt / 2; p = p + v * dt; v = v + a(p) * dt / 2; P.append(p.copy())
        if max(abs(p)) > 1.2 * far: break
    return np.array(P)
# --- pudding / nucleus
f = fig(6.5, 3.1)
ax = flat(f, [0, 0, .49, .92], (-2.2e5, 2.2e5), (-1.9e5, 1.9e5), "Charge spread through the atom"); ax.add_patch(plt.Circle((0, 0), 1.4e5, color=FILL)); ax.add_patch(plt.Circle((0, 0), 1.4e5, fill=False, color=MUTE, lw=.8))
for b in np.linspace(-1.5e5, 1.5e5, 13): p = track(b, 1.4e5, 2.2e5); line(ax, p[:, 0], p[:, 1], BLUE, 1.2)
ctr(ax, 0, -1.68e5, "280,000 fm wide", color=MUTE)
ax = flat(f, [.51, 0, .49, .92], (-75, 75), (-65, 65), "The same charge in a nucleus")
for b in np.r_[-np.linspace(3, 55, 8)[::-1], np.linspace(3, 55, 8)]: p = track(b, 7., 90); line(ax, p[:, 0], p[:, 1], RED if abs(b) < 14.8 else BLUE, 1.2)
ax.add_patch(plt.Circle((0, 0), 7, color=INK, zorder=5)); label(ax, 12, -3, "nucleus,\n14 fm wide", va="center", bbox=dict(fc=PAPER, ec="none", pad=1)); label(ax, -72, 56, "red: thrown back", color=RED, bbox=dict(fc=PAPER, ec="none", pad=1)); save(f, "rutherford")
# --- the energy it takes to push an alpha up to a distance r from the centre
f = fig(6.5, 3.1); ax = f.add_axes([.1, .15, .88, .8]); r = np.logspace(.3, 6, 700); U = lambda r, R: np.where(r > R, K / r, K / (2 * R) * (3 - (r / R)**2))
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(2, 1e6); ax.set_ylim(1e-4, 300); ax.set_xlabel("distance from the centre of the atom (fm)"); ax.set_ylabel("energy needed to get there (MeV)")
line(ax, r, U(r, 7.), GOLD, 2.2); line(ax, r, U(r, 1.4e5), GOLD, 2.2, ls=(0, (5, 2.5))); ax.axhline(KE, color=BLUE, lw=1.3); near = K / KE; dot(ax, (near, KE), BLUE, 34)
ax.set_yticks([1e-3, 1, 1e3 / 10]); ax.set_yticklabels(["0.001", "1", "100"]); ax.set_xticks([10, 1e3, 1e5]); ax.set_xticklabels(["10", "1,000", "100,000"]); ax.minorticks_off()
label(ax, 7e5, KE * 1.35, "what the alpha has: 7.7 MeV", color=BLUE, ha="right"); label(ax, near * 1.5, 30, f"it stops here, {near:.0f} fm from the centre", va="center"); arr(ax, (near * 1.45, 25), (near * 1.08, KE * 1.25), MUTE, .9, 7)
label(ax, 2.3, 75, "nucleus", color=GOLD, fontweight="bold"); label(ax, 2.3, U(1., 1.4e5) * 1.7, "pudding: 0.0024 MeV at the very top", color=GOLD, fontweight="bold"); ax.plot([1.4e5] * 2, [1e-4, U(1.4e5, 1.4e5)], color=MUTE, lw=.8, ls=(0, (2, 2))); label(ax, 1.25e5, 1.6e-4, "edge of the atom", ha="right", color=MUTE); save(f, "hill"); print("hill", U(7., 7.), U(1., 1.4e5), near)
# --- what "aim off by" means
f = fig(4.6, 2.5); ax = flat(f, [0, 0, 1, 1], (-120, 92), (-22, 92)); b = 30; full = track(b, 7., 6000, 20000); p = full[np.hypot(full[:, 0], full[:, 1]) < 112]; line(ax, [-108, 88], [0, 0], MUTE, .9, ls=(0, (4, 3))); line(ax, [-20, 78], [b, b], MUTE, .9, ls=(0, (4, 3))); line(ax, p[:, 0], p[:, 1], BLUE, 2)
arr(ax, p[-30], p[-1], BLUE, 2, 12); ax.add_patch(plt.Circle((0, 0), 7, color=INK, zorder=5)); ctr(ax, 0, -15, "nucleus"); ax.annotate("", (-84, 0), (-84, b), arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1, mutation_scale=8, shrinkA=0, shrinkB=0)); label(ax, -80, b / 2 - 2, "aim off by 30 fm", va="center"); label(ax, -108, b + 6, "alpha comes in", color=BLUE)
d = full[-1] - full[-2]; an = np.arctan2(d[1], d[0]); q = np.linspace(0, an, 40); x0 = p[-1][0] - (p[-1][1] - b) * d[0] / d[1]; line(ax, x0 + 30 * np.cos(q), b + 30 * np.sin(q), RED, 1.4); label(ax, x0 + 33, b + 11, f"turned by {np.degrees(an):.0f}°", color=RED, va="center"); save(f, "aim"); print("aim", np.degrees(an))
# --- twin of the widget
f = fig(6.5, 2.5)
for i, R in enumerate((7, 40, 80)):
    ax = flat(f, [i * .337, 0, .326, .9], (-90, 90), (-75, 75), f"radius {R} fm"); ax.add_patch(plt.Circle((0, 0), R, color=FILL if R > 10 else INK)); ax.add_patch(plt.Circle((0, 0), R, fill=False, color=MUTE, lw=.8)); worst = 0
    for b in np.r_[-np.linspace(2, 62, 9)[::-1], np.linspace(2, 62, 9)]:
        p = track(b, R, 110); d = p[-1] - p[-2]; an = abs(np.degrees(np.arctan2(d[1], d[0]))); worst = max(worst, an); line(ax, p[:, 0], p[:, 1], RED if an > 90 else BLUE, 1.1)
    label(ax, -86, -70, f"largest angle {worst:.0f}°", bbox=dict(fc=PAPER, ec="none", pad=1.5)); print("scatter", R, worst)
save(f, "scatter-p")
# --- wave and obstacle: exact scattering of a plane wave by a hard disc
from scipy.special import jv, hankel1, jvp, h1vp
f = fig(6.5, 3.0); x = np.linspace(-6, 6, 420); X, Y = np.meshgrid(x, x * .92); r = np.hypot(X, Y); th = np.arctan2(Y, X)
for i, (lam, t) in enumerate(((12., "wavelength 6 × the disc"), (.45, "wavelength ¼ of the disc"))):
    k = 2 * np.pi / lam; a = 1.; u = np.exp(1j * k * X); rr = np.maximum(r, a)
    for n in range(0, int(k * a) + 14): u = u - (1 if n == 0 else 2) * 1j**n * jvp(n, k * a) / h1vp(n, k * a) * hankel1(n, k * rr) * np.cos(n * th)
    u[r < a] = 0; ax = bare(f.add_axes([i * .505, 0, .495, .92]), t); ax.imshow(np.clip(u.real, -1.7, 1.7), cmap=diverge, extent=[-6, 6, -5.52, 5.52], vmin=-1.7, vmax=1.7); ax.add_patch(plt.Circle((0, 0), 1, color=INK))
save(f, "probe")
# --- zoom ladder
f = fig(6.5, 3.6); ax = f.add_axes([.02, .1, .96, .86]); ax.set_xlim(-20.4, .8); ax.set_ylim(-1.1, 4.2); ax.set_yticks([]); ax.spines["left"].set_visible(False)
ax.set_xticks(range(-20, 1, 2)); ax.set_xticklabels([f"$10^{{{q}}}$" for q in range(-20, 1, 2)]); ax.set_xlabel("size (metres)")
for x0, s, h in ((0, "you", 1), (-2.1, "fingernail", 2), (-4.1, "hair's width", 3), (-5.1, "living cell", 1), (-7, "virus", 2), (-8.7, "DNA's width", 3), (-10, "atom", 1), (-14.2, "nucleus", 2), (-15, "proton", 3)):
    ax.plot([x0, x0], [0, h - .15], color=MUTE, lw=.8); dot(ax, (x0, 0), BLUE, 26); ctr(ax, x0, h, s)
ax.annotate("", (-20.2, .55), (-19, .55), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.4)); ax.plot([-19, -19], [-.2, 3.6], color=RED, lw=1.1, ls=(0, (4, 3))); label(ax, -18.85, 3.75, "electrons and quarks: no size seen", color=RED, ha="left"); ctr(ax, -19.7, 1.0, "?", color=RED, fontsize=12)
ax.axhline(0, color=INK, lw=.8)
for e, s in ((2, "1 eV"), (3 + 2, "keV"), (8, "MeV"), (11, "GeV"), (14, "TeV")):
    E = 10.**(e - 2); xx = np.log10(197.327e6 * 1e-15 / E); 
for E, s in ((1., "1 eV"), (1e3, "1 keV"), (1e6, "1 MeV"), (1e9, "1 GeV"), (1e12, "1 TeV")): xx = np.log10(1.97327e-7 / E); ax.plot([xx, xx], [-.12, .12], color=GOLD, lw=1.6); ctr(ax, xx, -.45, s, color=GOLD)
label(ax, -5.6, -.5, "energy needed to see it", color=GOLD, va="center"); save(f, "zoom")
# --- cast of particles
f = fig(6.5, 4.0); ax = flat(f, [0, 0, 1, 1], (0, 13), (0, 8)); 
rows = [("up-type quarks, +2/3", [("up", 2.16), ("charm", 1273), ("top", 172600)]), ("down-type quarks, −1/3", [("down", 4.7), ("strange", 92.9), ("bottom", 4186)]), ("charged leptons, −1", [("electron", .511), ("muon", 105.7), ("tau", 1776.9)]), ("neutrinos, 0", [("ν electron", 0), ("ν muon", 0), ("ν tau", 0)])]
s0 = .86 / np.sqrt(172600)
for j, (t, ps) in enumerate(rows):
    y = 6.75 - j * 1.75; label(ax, .05, y, t.replace(", ", "\ncharge "), va="center", color=MUTE, fontsize=8)
    for i, (n, m) in enumerate(ps):
        x = 3.1 + i * 1.95; R = s0 * np.sqrt(m); ax.add_patch(plt.Circle((x, y + .12), max(R, .035), color=BLUE if R > .035 else PAPER, ec=BLUE, lw=1)); ctr(ax, x, y - .98 if R > .5 else y - .42, n, fontsize=8.5)
for i, t in enumerate(("1st family", "2nd family", "3rd family")): ctr(ax, 3.1 + i * 1.95, 7.85, t, fontsize=8.5, fontweight="bold")
ax.plot([8.35, 8.35], [.4, 7.9], color=GRID, lw=1); ctr(ax, 10.7, 7.85, "carriers of forces", fontweight="bold")
for (n, m, c, x, y, t) in (("photon", 0, EM, 9.4, 6.4, "electromagnetism"), ("gluons (8)", 0, STRONG, 11.9, 6.4, "strong force"), ("W", 80362, WEAK, 9.4, 4.4, "weak force"), ("Z", 91188, WEAK, 11.9, 4.4, "weak force"), ("Higgs", 125130, HIGGS, 10.65, 1.9, "gives masses")):
    R = s0 * np.sqrt(m); ax.add_patch(plt.Circle((x, y + .1), max(R, .035), color=c, lw=1)); yy = y - max(R, .1) - .22; ctr(ax, x, yy, n, fontsize=8.5); ctr(ax, x, yy - .36, t, fontsize=7.5, color=MUTE)
save(f, "cast")
# --- protons, neutrons, and one turning into the other
f = fig(6.5, 2.75); ax = flat(f, [0, 0, 1, 1], (0, 13), (0, 5.5))
def bag(x, y, qs, name, total):
    ax.add_patch(plt.Circle((x, y), 1.12, color=FILL)); ax.add_patch(plt.Circle((x, y), 1.12, fill=False, color=STRONG, lw=1.2))
    for (dx, dy), (q, c) in zip(((-.48, .36), (.48, .36), (0, -.52)), qs): ax.add_patch(plt.Circle((x + dx, y + dy), .37, color=MATTER if q == "up" else PAPER, ec=MATTER, lw=1.3)); ctr(ax, x + dx, y + dy, c, color=PAPER if q == "up" else INK, fontsize=8, zorder=6)
    ctr(ax, x, y + 1.5, name, fontweight="bold"); ctr(ax, x, y - 1.5, total, fontsize=8)
u, d = ("up", "+⅔"), ("down", "−⅓")
bag(1.5, 2.9, (u, u, d), "proton", "⅔ + ⅔ − ⅓ = 1"); ax.plot([3.35, 3.35], [1, 5.2], color=GRID, lw=1); bag(5.1, 2.9, (d, d, u), "neutron", "⅔ − ⅓ − ⅓ = 0"); arr(ax, (6.5, 2.9), (7.6, 2.9), WEAK, 2, 13); ctr(ax, 7.05, 3.3, "weak force", color=WEAK, fontsize=8); bag(9, 2.9, (d, u, u), "proton", "charge +1")
for y, n, t, fc in ((3.75, "electron", "charge −1", MATTER), (1.95, "antineutrino", "charge 0", PAPER)): ax.add_patch(plt.Circle((10.95, y), .16, color=fc, ec=MATTER, lw=1.3)); label(ax, 11.25, y, n, va="center", fontweight="bold", fontsize=8); label(ax, 11.25, y - .42, t, va="center", fontsize=8)
ctr(ax, 10.42, 3.75, "+"); ctr(ax, 10.42, 1.95, "+"); label(ax, .4, .45, "filled: up quark     open: down quark", color=MUTE, fontsize=8, va="center"); save(f, "build")
# --- masses on a log scale
f = fig(6.5, 3.0); ax = f.add_axes([.02, .16, .96, .8]); ax.set_xlim(-3.6, 12); ax.set_ylim(-.2, 4.3); ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_xlabel("mass (eV)"); ax.set_xticks(range(-3, 13, 3)); ax.set_xticklabels(["0.001", "1", "1,000 (keV)", "10⁶ (MeV)", "10⁹ (GeV)", "10¹² (TeV)"])
ax.plot([np.log10(.0001) + .5, np.log10(.45)], [1, 1], color=BLUE, lw=6, alpha=.35, solid_capstyle="butt"); ctr(ax, -1.9, 1.45, "neutrinos: only limits known")
for n, m, h, c in (("electron", .511e6, 1, BLUE), ("up", 2.16e6, 2, BLUE), ("down", 4.7e6, 3, BLUE), ("strange", 92.9e6, 1, BLUE), ("muon", 105.7e6, 2, BLUE), ("charm", 1.273e9, 3, BLUE), ("tau", 1.777e9, 1, BLUE), ("bottom", 4.186e9, 2, BLUE), ("W", 80.4e9, 3.05, WEAK), ("Z", 91.2e9, 1, WEAK), ("Higgs", 125.1e9, 2, HIGGS), ("top", 172.6e9, 3.75, BLUE)):
    x = np.log10(m); ax.plot([x, x], [-.2, h - .2], color=c, lw=.9); dot(ax, (x, h - .15), c, 24); label(ax, x + .1, h + .06, n, va="center", fontsize=8.5, zorder=6, bbox=dict(fc=PAPER, ec="none", pad=.6))
save(f, "masses")
