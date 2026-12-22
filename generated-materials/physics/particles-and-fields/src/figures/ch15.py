from _c import *
import running as R, freeze_out as FO
from scipy.integrate import solve_ivp
# --- parallel transport on a sphere, done numerically
def transport(path, v):
    P = np.array(path); out = [v]
    for a, b in zip(P[:-1], P[1:]): v = v - b * (v @ b); v = v / np.linalg.norm(v); out.append(v)
    return P, np.array(out)
S = lambda la, lo: np.array([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)]); h = np.pi / 2; k = 600; d = 1.25
p = [S(0, q) for q in np.linspace(0, d, k)] + [S(q, d) for q in np.linspace(0, h, k)] + [S(q, 0) for q in np.linspace(h, 0, k)]; P, V = transport(p, np.array([0, 0, 1.])); end = np.degrees(np.arccos(V[0] @ V[-1])); print("holonomy", end, "excess", np.degrees(d))
f = fig(6.5, 3.0); el, az = .42, .62; e1 = np.array([-np.sin(az), np.cos(az), 0]); e3 = S(el, az); e2 = np.cross(e3, e1); pr = lambda q: np.array([q @ e1, q @ e2])
ax = flat(f, [0, 0, .5, 1], (-1.3, 1.3), (-1.2, 1.35)); ax.add_patch(plt.Circle((0, 0), 1, color=FILL)); ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=MUTE, lw=.8))
for la in np.radians((-60, -30, 0, 30, 60)): q = np.array([S(la, t) for t in np.linspace(0, 2*np.pi, 200)]); m = q @ e3 > 0; x = np.where(m[:, None], q @ np.c_[e1, e2], np.nan); line(ax, x[:, 0], x[:, 1], GRID, .8)
for lo in np.radians(range(0, 360, 30)): q = np.array([S(t, lo) for t in np.linspace(-h, h, 100)]); m = q @ e3 > 0; x = np.where(m[:, None], q @ np.c_[e1, e2], np.nan); line(ax, x[:, 0], x[:, 1], GRID, .8)
x = P @ np.c_[e1, e2]; line(ax, x[:, 0], x[:, 1], INK, 1.7)
for i in list(range(0, len(P), 200)) + [len(P) - 1]: a = pr(P[i]); b = pr(P[i] + .3 * V[i]); arr(ax, a, b, RED if i == len(P) - 1 else BLUE, 2.2 if i == len(P) - 1 else 1.7, 11)
s = pr(P[0]); label(ax, s[0] - .12, s[1] - .17, "start and end", ha="center"); f.text(.55, .62, f"corners: 90° + 90° + {np.degrees(d):.0f}° = {180 + np.degrees(d):.0f}°\n\nmore than a flat triangle: {np.degrees(d):.0f}°\n\nturn of the arrow: {end:.0f}°", fontsize=9.5, va="center", color=INK); f.text(.55, .3, "blue: carried along      red: on return", fontsize=8.5, color=MUTE); save(f, "holonomy")
# --- orbits in Schwarzschild, M = 1, by angle
def orb(u0, du0, L, turns=6):
    ev = lambda t, y: y[0] - .5; ev.terminal = True; ev2 = lambda t, y: y[0] - 1/900; ev2.terminal = True; ev2.direction = -1
    s = solve_ivp(lambda t, y: [y[1], 1 / L**2 - y[0] + 3 * y[0]**2], (0, 2 * np.pi * turns), [u0, du0], events=(ev, ev2), max_step=.02, rtol=1e-10); return np.cos(s.t) / s.y[0], np.sin(s.t) / s.y[0]
f = fig(6.5, 2.6)
for i, (r0, L, t, R0, n) in enumerate(((400., np.sqrt(400 * .6), "far away (at a tenth of the scale)", 440, 4), (24., 3.92, "close", 28, 5), (24., 3.4, "too slow: it falls in", 28, 5))):
    ax = flat(f, [i * .337, 0, .326, .92], (-R0, R0), (-R0, R0), t); ax.add_patch(plt.Circle((0, 0), max(2, R0 / 90), color=INK, zorder=4)); ax.add_patch(plt.Circle((0, 0), 6, fill=False, color=MUTE, lw=.9, ls=(0, (3, 3)))); x, y = orb(1 / r0, 0, L, n); line(ax, x, y, RED if i == 2 else BLUE, 1.2); dot(ax, (r0, 0), RED if i == 2 else BLUE, 24); print("orbit", i, np.hypot(x, y).min())
save(f, "orbit-p")
# --- strengths
f = fig(6.5, 2.9); ax = f.add_axes([.1, .17, .86, .78]); Q = np.logspace(2, 19.5, 300); l = np.log(Q / 91.19) / (2 * np.pi)
for a, b, c, n, y in ((59.01 / (5/3) , 41/10 * .6, EM, "hypercharge", .6), (29.59, -19/6, WEAK, "weak", 1.5), (8.47, -7, STRONG, "strong", 1.5)): v = 1 / ((a * 5/3 if n == "hypercharge" else a) - (41/10 if n == "hypercharge" else b) * l); line(ax, Q, v, c, 2); label(ax, {"strong": 2e2, "weak": 1.5e5, "hypercharge": 4e7}[n], .6, n, color=c, va="center")
line(ax, Q, (Q / 1.2209e19)**2, INK, 2.2); ax.set_xscale("log"); ax.set_yscale("log"); ax.set_ylim(1e-9, 9); ax.set_xlim(1e2, 3e19); label(ax, 1.2e14, 2e-7, "gravity", rotation=0); ax.set_xlabel("energy (GeV)"); ax.set_ylabel("strength (pure number)"); ax.axvline(1e4, color=MUTE, lw=.8, ls=(0, (3, 3))); label(ax, 1.4e4, 3e-8, "LHC", color=MUTE); ax.axvline(1.22e19, color=MUTE, lw=.8, ls=(0, (3, 3))); label(ax, 9e18, 3e-9, "Planck energy", color=MUTE, ha="right"); save(f, "strength")
# --- thermal history
f = fig(6.5, 3.3); ax = f.add_axes([.1, .15, .86, .81]); T = np.logspace(3, -5, 400); from math import pi
knots = [(1e3, 106.75), (200, 106.75), (80, 96), (10, 86.25), (3, 76), (.4, 61.75), (.2, 45), (.15, 20), (.12, 17.25), (.05, 11.5), (.02, 10.75), (.001, 10.7), (.0004, 6), (.0001, 3.4), (1e-5, 3.4)]; g = np.interp(np.log(T), np.log([k[0] for k in knots][::-1]), [k[1] for k in knots][::-1]); t = .301 / np.sqrt(g) * 1.2209e19 / T**2 * 6.582e-25; print("t(160 GeV)", np.interp(-160, -T, t), "t(1 MeV)", np.interp(-1e-3, -T, t)); line(ax, t, T, RED, 2.2); ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("age of the universe (seconds)"); ax.set_ylabel("temperature (GeV)")
for q, n, right in ((160, "the Higgs field falls off its hill", 1), (.155, "quarks are caught in protons and neutrons", 1), (.0008, "neutrinos go their own way; neutrons freeze", 1), (.00007, "helium nuclei form", 1)): x = np.interp(-q, -T, t); dot(ax, (x, q), INK, 30); label(ax, x * 2.2, q * 1.5, n, va="center")
ax.set_xlim(1e-13, 3e9); ax.set_ylim(1e-5, 2e3); ax.set_yticks([1e-4, 1e-2, 1, 100]); ax.set_xticks([1e-12, 1e-8, 1e-4, 1, 1e4]); ax.set_xticklabels(["10⁻¹²", "10⁻⁸", "10⁻⁴", "1", "10⁴"]); save(f, "history")
# --- freeze-out
f = fig(6.5, 2.9); ax = f.add_axes([.1, .17, .62, .78]); x = np.logspace(np.log10(5), 3, 400)
for sv, c, n in ((2e-27, TEAL, "2 × 10⁻²⁷: Ωh² = 1.07"), (2e-26, BLUE, "2 × 10⁻²⁶: 0.12, as measured"), (2e-25, VIOLET, "2 × 10⁻²⁵: 0.013")): s, le, om = FO.relic(100, sv); y = np.exp(s.sol(x)[0]); line(ax, x, y, c, 2); label(ax, 1080, y[-1], n, color=c, va="center", clip_on=False); print("freeze", sv, om)
line(ax, x, np.exp(le(x)), INK, 1.3, ls=(0, (4, 3))); label(ax, 40, 2e-15, "if they stayed\nin balance"); ax.set_xscale("log"); ax.set_yscale("log"); ax.set_ylim(1e-16, 1e-2); ax.set_xlim(5, 1000); ax.set_xlabel("mass / temperature   (cooler →)"); ax.set_ylabel("particles per unit of entropy"); ax.set_xticks([10, 100, 1000]); ax.set_xticklabels(["10", "100", "1,000"]); save(f, "freeze")
