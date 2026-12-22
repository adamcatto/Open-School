"""Finding particles in 100,000 real collisions, from pairs of muons seen by CMS."""
from pathlib import Path
import numpy as np
from scipy.optimize import curve_fit

def muon_pairs():
    """Mass of each pair in GeV, and whether the two charges are opposite."""
    d = np.load(Path(__file__).parent.parent / "data/dimuon.npz")
    def energy_momentum(pt, eta, phi):            # pt: across the beam; eta: slant along it
        p = pt * np.cos(phi), pt * np.sin(phi), pt * np.sinh(eta)
        return np.array([np.sqrt(0.105658**2 + p[0]**2 + p[1]**2 + p[2]**2), *p])
    first, second = d["mu1"].astype(float), d["mu2"].astype(float)
    E, px, py, pz = energy_momentum(*first) + energy_momentum(*second)
    return np.sqrt(E**2 - px**2 - py**2 - pz**2), d["q1"] * d["q2"] < 0

def peak(m, lo, hi, guess, width, bins=40):
    """Fit a bell curve on a sloping background. Returns values, errors and the histogram."""
    n, edges = np.histogram(m, bins, (lo, hi));  x = (edges[1:] + edges[:-1]) / 2
    shape = lambda x, a, c, w, b, s: a * np.exp(-(x - c)**2 / (2 * w**2)) + b + s * (x - guess)
    start = n.max() - n.min(), guess, width, n.min(), 0
    best, cov = curve_fit(shape, x, n, start, np.sqrt(np.maximum(n, 1)))
    return best, np.sqrt(np.diag(cov)), x, n, shape

if __name__ == "__main__":
    m, opposite = muon_pairs()
    print(f"{len(m):,} pairs, {opposite.sum():,} with opposite charges")
    print("              measured (GeV)     known    pairs in peak")
    for name, lo, hi, guess, width, known in (
            ("J/psi", 2.9, 3.3, 3.1, .03, 3.0969), ("psi(2S)", 3.5, 3.9, 3.69, .03, 3.6861),
            ("Upsilon(1S)", 9.0, 9.85, 9.46, .08, 9.4604), ("Z", 76, 106, 91, 2, 91.188)):
        (a, c, w, b, s), err, x, n, shape = peak(m[opposite], lo, hi, guess, width)
        inside = a * abs(w) * np.sqrt(2 * np.pi) / (x[1] - x[0])       # area under the bell curve
        print(f"{name:12s} {c:8.3f} +- {err[1]:.3f} {known:9.3f} {inside:12.0f}")
