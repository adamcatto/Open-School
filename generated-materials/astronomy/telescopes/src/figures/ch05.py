from _c import *
from psf import grid, psf
from math import factorial as F
from scipy.signal import fftconvolve
def zern(j_n, m, x, y):
    n = j_n; r, t = np.hypot(x, y), np.arctan2(y, x); R = sum((-1)**s * F(n - s) / (F(s) * F((n + abs(m)) // 2 - s) * F((n - abs(m)) // 2 - s)) * r**(n - 2*s) for s in range((n - abs(m)) // 2 + 1))
    return np.sqrt(n + 1) * R * (1 if m == 0 else np.sqrt(2) * (np.cos(m * t) if m > 0 else np.sin(-m * t)))
# --- wavefront error sketch
f = fig(6.5, 2.0)
for i, (t, w) in enumerate([("Perfect: spherical crests, one point", 0), ("Flawed: dented crests, light misses", 1)]):
    ax = bare(f.add_axes([i * .51, 0, .49, .88]), t); ax.set_aspect("equal"); ax.set_xlim(-3.3, .75); ax.set_ylim(-.9, .9); a = np.linspace(-.27, .27, 200); bump = lambda a, R: w * .035 * np.sin(a * 21) * np.exp(-(a * 5)**2)
    for R in (3.1, 2.5, 1.9): r = R + bump(a, R); ax.plot(-r * np.cos(a), r * np.sin(a), color=BLUE, lw=1.3)
    if w: ax.plot(-2.5 * np.cos(a), 2.5 * np.sin(a), color=MUTE, lw=1, ls=(0, (4, 3))); label(ax, -2.35, -.86, "ideal shape", color=MUTE, fontsize=8)
    for b in np.linspace(-.24, .24, 9):
        e = 1e-4; R = 1.9; P = lambda b: np.array([-(R + bump(b, R)) * np.cos(b), (R + bump(b, R)) * np.sin(b)]); T = (P(b + e) - P(b - e)); nrm = np.array([T[1], -T[0]]); nrm = nrm / np.hypot(*nrm); nrm *= np.sign(nrm[0]); p = P(b); k = (.5 - p[0]) / nrm[0]; ax.plot([p[0], .5], [p[1], p[1] + k * nrm[1]], color=RED, lw=.9)
    ax.plot(0, 0, "o", ms=4, color=INK)
save(f, "wavefront")
# --- Zernike pyramid with PSFs
f = fig(6.5, 4.3); n = 256; x, y = grid(n, 4); A = (np.hypot(x, y) <= 1) * 1.; xs, ys = grid(64, 1); names = {(1, -1): "tilt", (1, 1): "tip", (2, -2): "astigmatism", (2, 0): "defocus", (2, 2): "astigmatism", (3, -3): "trefoil", (3, -1): "coma", (3, 1): "coma", (3, 3): "trefoil", (4, 0): "spherical"}
for k in (1, 2, 3, 4):
    for m in range(-k, k + 1, 2):
        cx = .5 + m * .099; yy = 1 - k * .25; Z = zern(k, m, xs, ys); Z[np.hypot(xs, ys) > 1] = np.nan
        ax = bare(f.add_axes([cx - .094, yy + .03, .092, .155])); ax.imshow(Z, cmap=diverge, vmin=-2.4, vmax=2.4); ax.set_title(names.get((k, m), "quatrefoil" if abs(m) == 4 else "2nd astig."), fontsize=7.5, fontweight="normal", loc="center", pad=2, x=1.02)
        P = psf(A * np.exp(1j * 2 * np.pi * .16 * zern(k, m, x, y))); ax = bare(f.add_axes([cx + .002, yy + .03, .092, .155])); ax.imshow(crop(P, 18)**.5, cmap=plate, vmin=0, vmax=.95)
save(f, "zernike-p")
# --- Strehl
f = fig(6.5, 2.6); ax = f.add_axes([.07, .18, .48, .72]); w = np.linspace(0, .25, 60); ax.plot(w, np.exp(-(2*np.pi*w)**2), color=BLUE, label="exp(−σ²)"); rng = np.random.default_rng(0); n = 128; x, y = grid(n, 2); A = np.hypot(x, y) <= 1; pts = []
for _ in range(130):
    c = rng.normal(size=10); Z = sum(a * zern(k, m, x, y) for a, (k, m) in zip(c, [(2,0),(2,2),(2,-2),(3,1),(3,-1),(3,3),(3,-3),(4,0),(4,2),(4,4)])); Z = (Z - Z[A].mean()) / Z[A].std(); s = rng.uniform(0, .25); pts.append((s, abs(np.exp(2j*np.pi*s*Z[A]).mean())**2))
ax.scatter(*np.array(pts).T, s=9, color=RED, lw=0, label="130 random mirrors", zorder=1); ax.set_xlabel("rms wavefront error (waves)"); ax.set_title("Peak brightness relative to perfect (Strehl ratio)"); ax.set_ylim(0, 1.02); ax.set_xlim(0, .25); ax.plot([1/14] * 2, [0, .8], color=MUTE, lw=1); label(ax, 1/14 + .003, .06, "λ/14 → 0.8", fontsize=8); ax.legend(loc="upper right")
n = 512; x, y = grid(n, 4); A = (np.hypot(x, y) <= 1) * 1.; r = rng.normal(size=(n, n)); k = np.hypot(*np.meshgrid(*[np.fft.fftfreq(n)] * 2)) * n / 8; W = np.fft.ifft2(np.fft.fft2(r) * np.where(k > .3, (k + .5)**-2.2, 0)).real; W = (W - W[A > 0].mean()) / W[A > 0].std()
for i, s in enumerate([0, .07, .15, .25]):
    P = psf(A * np.exp(2j * np.pi * s * W)); ax = bare(f.add_axes([.6 + (i % 2) * .205, .5 - (i // 2) * .5, .19, .42]), ["perfect", "λ/14", "λ/7", "λ/4"][i] + f":  S = {abs(np.exp(2j*np.pi*s*W[A>0]).mean())**2:.2f}"); ax.imshow(crop(P, 24)**.5, cmap=plate, vmin=0, vmax=1)
save(f, "strehl")
# --- Hubble's flaw, deconvolution, repair
K0, K1, R = -1.00230, -1.0139, 11.04; dz = (K1 - K0) * 1.2**4 / (8 * R**3); print("edge surface error um", dz * 1e6)
n, pad = 512, 2; x, y = grid(n, pad); r = np.hypot(x, y); A = pupil("disc", n, pad, eps=.33, spider=.012); on = A > 0; W = 2 * dz * r**4
b = np.stack([np.ones(on.sum()), r[on]**2], 1); W = W - (np.linalg.lstsq(b, W[on], rcond=None)[0] @ np.stack([np.ones(n*n), r.ravel()**2])).reshape(n, n); print("rms wavefront nm", W[on].std() * 1e9)
lam = 550e-9; Pb, Pg = psf(A * np.exp(2j * np.pi * W / lam)), psf(A); print("strehl", Pb.max(), "light within .1 arcsec")
as_px = lam / 2.4 / pad * 206265; Rr = np.hypot(*(np.mgrid[:n, :n] - n // 2)) * as_px
for P in (Pg, Pb): print(" EE(0.1\")", P[Rr < .1].sum() / P.sum())
s = m51_sky(256); rng = np.random.default_rng(3)
for _ in range(40): i, j = rng.integers(4, 252, 2); s[i, j] += 10**rng.uniform(-.3, 1.3)
s += .002; conv = lambda a, P: np.fft.ifft2(np.fft.fft2(a) * np.fft.fft2(np.fft.ifftshift(P[128:384, 128:384] / P[128:384, 128:384].sum()))).real; obs = lambda P: rng.poisson(np.clip(conv(s, P), 0, None) * 3e5) / 3e5; bad, good = obs(Pb), obs(Pg)
est = np.full_like(s, bad.mean()); kb = np.roll(Pb[::-1, ::-1], (1, 1), (0, 1))
for _ in range(150): est *= conv(bad / np.clip(conv(est, Pb), 1e-6, None), kb)
f = fig(6.5, 2.5)
for i, (t, q) in enumerate([("With the flaw (1990)", bad), ("Same data, deconvolved", est), ("Optics corrected (1993)", good)]): ax = bare(f.add_axes([i * .336, 0, .328, .9]), t); ax.imshow(np.arcsinh(np.clip(q, 0, None) * 18), cmap=plate, vmin=.12, vmax=2.8)
save(f, "hubble")
# --- phase retrieval
import phase_retrieval as pr
e = pr.retrieve(); on = pr.A > 0; e = np.angle(np.exp(1j * (e - np.angle(np.exp(1j * (e - pr.truth))[on].sum())))); f = fig(6.5, 1.65)
for i, (d, t) in enumerate(zip(pr.data, ["before focus", "in focus", "past focus"])): ax = bare(f.add_axes([i * .2, 0, .19, .86]), t); ax.imshow(crop(d, 32), cmap=plate, vmax=np.percentile(d, 99.9))
for i, (q, t) in enumerate([(e, "recovered mirror"), (pr.truth, "true mirror")]): q = np.where(on, q, np.nan); ax = bare(f.add_axes([.61 + i * .2, 0, .19, .86]), t); ax.imshow(crop(q, 66), cmap=diverge, vmin=-2.6, vmax=2.6)
save(f, "retrieval")
# --- part of a mirror raised: profile, chain of arrows, star (print twin of the live figure "dents")
f = fig(6.5, 3.9); n = 512; x, y = grid(n, 4); A = (np.hypot(x, y) <= 1) * 1.; on = A > 0
for i, (h, share, t) in enumerate([(0, .5, "flat"), (1/8, .5, "half of it raised\nby λ/8"), (1/4, .5, "half of it raised\nby λ/4"), (1/4, .2, "a fifth of it raised\nby λ/4")]):
    edge = np.quantile(x[on], 1 - share); up = on & (x > edge); P = psf(A * np.exp(2j * np.pi * 2 * h * up)); S = abs(1 - share + share * np.exp(2j * np.pi * 2 * h))**2; print("raised", h, share, "centre", S, P[n//2, n//2])
    ax = bare(f.add_axes([.07 + i * .235, .77, .2, .1])); ax.set_title(t, fontsize=8.5, fontweight="normal", loc="center", pad=4); ax.set_xlim(-1.05, 1.05); ax.set_ylim(-.35, .45); ax.fill_between([-1, edge, edge, 1], [0, 0, h, h], -.3, color=FILL, lw=0); ax.plot([-1, edge, edge, 1], [0, 0, h, h], color=BLUE, lw=1.6)
    ax = bare(f.add_axes([.07 + i * .235, .47, .2, .26])); ax.set_aspect("equal"); ax.set_xlim(-.08, 1.08); ax.set_ylim(-.14, .66); m = 10; k = round(m * (1 - share)); a = np.r_[np.zeros(k), np.full(m - k, 4 * np.pi * h)]; p = np.r_[0, np.cumsum(np.exp(1j * a)) / m]; o = 0 if h < .25 else .1
    for q in range(m): z = 1j * o * (q >= k); ax.annotate("", ((p[q+1] + z).real, (p[q+1] + z).imag), ((p[q] + z).real, (p[q] + z).imag), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1, shrinkA=0, shrinkB=0, mutation_scale=6))
    if S > 1e-6 and h: ax.annotate("", (p[-1].real, p[-1].imag - (.08 if h == .25 else 0)), (0, -.08 if h == .25 else 0), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.8, shrinkA=0, shrinkB=0, mutation_scale=9))
    label(ax, .5, -.36 if h else -.36, f"centre: {100 * S:.0f}%", ha="center", va="bottom", color=RED if h else INK, fontsize=8.5)
    ax = bare(f.add_axes([.07 + i * .235, .0, .2, .4])); ax.imshow(crop(P, 16)**.5, cmap=plate, vmin=0, vmax=1)
for y0, t in ((.82, "mirror"), (.6, "arrows"), (.2, "star")): f.text(.0, y0, t, fontsize=8.5, color=MUTE, va="center")
save(f, "dents-p")
# --- chains of arrows from mirrors with random errors
f = fig(6.5, 2.0); ax = bare(f.add_axes([0, 0, 1, 1])); ax.set_aspect("equal"); m = 24; rng = np.random.default_rng(11); g = rng.normal(size=m); g = (g - g.mean()) / g.std(); ax.set_xlim(-.62, 1.32); ax.set_ylim(-.52, .08)
for i, (w, t) in enumerate([(0, "perfect"), (1/28, "λ/28 rms"), (1/14, "λ/14 rms"), (1/7, "λ/7 rms"), (1/4, "λ/4 rms")]):
    q = np.r_[0, np.cumsum(np.exp(2j * np.pi * w * g)) / m]; y0 = -.115 * i; L = abs(q[-1]); print("chain", t, "length", L, "squared", L**2)
    ax.plot([1, 1], [-.5, .04], color=GRID, lw=1, zorder=0) if i == 0 else None
    for u, v in zip(q[:-1], q[1:]): ax.annotate("", (v.real, y0 + v.imag), (u.real, y0 + u.imag), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1, shrinkA=0, shrinkB=0, mutation_scale=5))
    label(ax, -.05, y0, t, ha="right", va="center"); label(ax, 1.05, y0, f"{L**2:.2f}", va="center", color=RED)
label(ax, 1.05, .06, "peak", color=RED, va="center", fontsize=8.5); save(f, "wiggle")
# --- star test: flaws through focus
f = fig(6.5, 5.2); n = 512; x, y = grid(n, 4); A = (np.hypot(x, y) <= 1) * 1.; row = [("no flaw", None), ("astigmatism", (2, 2)), ("coma", (3, 1)), ("trefoil", (3, 3)), ("spherical", (4, 0))]
for i, (t, k) in enumerate(row):
    Z = 0 * x if k is None else zern(*k, x, y); q = np.where(np.hypot(x, y) <= 1, Z, np.nan); ax = bare(f.add_axes([.14 + i * .173, .765, .165, .2]), None); ax.set_title(t, fontsize=8.5, fontweight="normal", loc="center", pad=3); ax.imshow(crop(q, 66), cmap=diverge, vmin=-2.4, vmax=2.4)
    for j, d in enumerate((-.3, 0, .3)):
        P = psf(A * np.exp(2j * np.pi * (.12 * Z + d * zern(2, 0, x, y)))); ax = bare(f.add_axes([.14 + i * .173, .51 - j * .25, .165, .235])); c = crop(P, 20); ax.imshow((c / c.max())**.5, cmap=plate, vmin=0, vmax=1)
for y0, t in ((.865, "wavefront"), (.63, "before\nfocus"), (.38, "in focus"), (.13, "past\nfocus")): f.text(.0, y0, t, fontsize=8.5, color=MUTE, va="center")
save(f, "startest")
# --- the shape of Hubble's flaw, and where its light goes
r1 = np.linspace(0, 1, 300); raw = 2 * abs(dz) * r1**4 * 1e6; ra = np.linspace(.33, 1, 4000); B = lambda r: np.stack([np.ones_like(r), r**2], 1); sw = np.sqrt(ra); co = np.linalg.lstsq(B(ra) * sw[:, None], 2 * abs(dz) * ra**4 * 1e6 * sw, rcond=None)[0]
f = fig(6.5, 2.6); ax = f.add_axes([.07, .18, .4, .7]); s = r1 >= .33; res = raw - B(r1) @ co; print("Hubble: rim um", raw[-1], "waves", raw[-1] / .55, "left after refocusing: min max um", res[s].min(), res[s].max(), "rms", np.sqrt((ra * (2 * abs(dz) * ra**4 * 1e6 - B(ra) @ co)**2).sum() / ra.sum()))
for q, c in ((raw, RED), (res, BLUE)): ax.plot(r1[s] * 1.2, q[s], color=c); ax.plot(-r1[s] * 1.2, q[s], color=c)
ax.axhline(0, color=GRID, lw=.8, zorder=0); ax.axvspan(-.396, .396, color=FILL, lw=0, zorder=0); label(ax, 0, 2.6, "shadow of the\nsecond mirror", ha="center", color=MUTE, fontsize=8); label(ax, .96, 3.3, "at the planned\nfocus", color=RED, ha="right", fontsize=8); label(ax, -.8, -.9, "at the best focus", color=BLUE, ha="center", fontsize=8); ax.set_ylim(-1.1, 4.7); ax.set_xlabel("distance from the middle of the mirror (m)"); ax.set_title("How far the light is out of step (µm)")
ax = f.add_axes([.57, .18, .41, .7]); lim = np.linspace(0, .72, 73)
for P, c, t, xy in ((Pg, TEAL, "as designed", (.16, .78)), (Pb, RED, "with the flaw", (.45, .42))): e = [P[Rr <= q].sum() / P.sum() * 100 for q in lim]; ax.plot(lim, e, color=c); label(ax, xy[0], xy[1] * 100, t, color=c); print(t, "light within .1, .3, .7 arcsec", [round(P[Rr <= q].sum() / P.sum() * 100, 1) for q in (.1, .3, .7)])
ax.set_ylim(0, 102); ax.set_xlim(0, .72); ax.axvline(.1, color=GRID, lw=1, zorder=0); ax.set_xlabel("within this angle of the centre (″)"); ax.set_title("Share of a star’s light (%)")
save(f, "hubbleshape")
