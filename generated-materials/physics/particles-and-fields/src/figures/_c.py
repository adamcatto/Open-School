"""Helpers shared by the figure scripts."""
from plots import *
import numpy as np, sys, os
SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EM, WEAK, STRONG, HIGGS, MATTER = GOLD, TEAL, RED, VIOLET, BLUE
def line(ax, xs, ys, c=INK, lw=1.4, **k): return ax.plot(xs, ys, color=c, lw=lw, **k)
def ctr(ax, x, y, s, **k): return label(ax, x, y, s, **{"ha": "center", "va": "center", **k})
def flat(f, r, xl, yl, title=None, eq=True):
    """A blank drawing area with its own coordinates."""
    ax = bare(f.add_axes(r), title); ax.set_xlim(*xl); ax.set_ylim(*yl)
    if eq: ax.set_aspect("equal")
    return ax
def arr(ax, a, b, c=INK, lw=1.4, ms=9, **k): arrow(ax, a, b, color=c, lw=lw, mutation_scale=ms, **k)
def fermion(ax, a, b, c=MATTER, lw=1.7, back=False, at=.56):
    """Straight line with an arrowhead in the middle."""
    a, b = np.array(a, float), np.array(b, float); line(ax, [a[0], b[0]], [a[1], b[1]], c, lw)
    p, q = (b, a) if back else (a, b); m = p + (q - p) * at; d = (q - p) / np.hypot(*(q - p))
    ax.annotate("", m + d * 1e-3, m - d * 1e-3, arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, mutation_scale=11, shrinkA=0, shrinkB=0))
def wavy(ax, a, b, c=EM, n=6, amp=.09, lw=1.6, curl=False):
    """Photon or W (wave), gluon (curl=True)."""
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); d = (b - a) / L; q = np.array([-d[1], d[0]]); t = np.linspace(0, 1, 60 * n)
    if curl: s = t * L + amp * .9 * (np.cos(2*np.pi*n*t) - 1) * -1 * 0 + amp * np.sin(2*np.pi*n*t) * 1.1; o = amp * (1 - np.cos(2*np.pi*n*t)) - amp
    else: s = t * L; o = amp * np.sin(2 * np.pi * n * t)
    if curl: o = o + amp * np.exp(-t * 40) + amp * np.exp(-(1 - t) * 40)
    p = a + np.outer(s, d) + np.outer(o, q); line(ax, p[:, 0], p[:, 1], c, lw)
def arcwave(ax, cen, r, t0, t1, c=EM, n=8, amp=.08, lw=1.6):
    t = np.linspace(np.radians(t0), np.radians(t1), 80 * n); R = r + amp * np.sin(np.linspace(0, 2 * np.pi * n, len(t))); line(ax, cen[0] + R * np.cos(t), cen[1] + R * np.sin(t), c, lw)
def dot(ax, p, c=INK, s=22, **k): ax.scatter([p[0]], [p[1]], s=s, color=c, zorder=5, lw=0, **k)
