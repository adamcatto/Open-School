"""Three neutrino waves drift out of step: which flavour arrives?"""
import numpy as np

s12, s13, s23 = np.sqrt([0.308, 0.02215, 0.470])               # NuFIT 6.0, normal ordering
dm21, dm31 = 7.49e-5, 2.513e-3                                 # differences of mass squared, eV^2

def mixing(delta):
    c12, c13, c23 = np.sqrt(1 - np.array([s12, s13, s23])**2);  e = np.exp(1j * delta)
    return (np.array([[1, 0, 0], [0, c23, s23], [0, -s23, c23]])
            @ np.array([[c13, 0, s13 / e], [0, 1, 0], [-s13 * e, 0, c13]])
            @ np.array([[c12, s12, 0], [-s12, c12, 0], [0, 0, 1]]))

def probability(a, b, L, E, delta=np.radians(212), density=0., anti=False):
    """Chance that flavour a (0 e, 1 mu, 2 tau) is seen as b after L km at energy E in GeV."""
    U = mixing(-delta if anti else delta)
    H = U @ np.diag([0, dm21, dm31]) @ U.conj().T / (2 * E * 1e9)    # in eV
    electrons = density * 0.5 * 6.022e23 * 1.97327e-5**3              # per cm^3, turned into eV^3
    H[0, 0] += (-1 if anti else 1) * np.sqrt(2) * 1.16638e-23 * electrons         # drag of matter
    w, V = np.linalg.eigh(H)
    phase = np.exp(-1j * w * L * 1e3 / 197.327e-9)                   # metres to 1/eV
    return abs((V * phase) @ V.conj().T)[b, a]**2

if __name__ == "__main__":
    U2 = abs(mixing(np.radians(212)))**2
    print("share of each mass in each flavour (rows e, mu, tau)\n", U2.round(3))
    print("\nmuon neutrinos after 295 km at 0.6 GeV (Japan):")
    print("  still muon type:", round(probability(1, 1, 295, .6, density=2.7), 3))
    for d in (0, 90, 180, 270):
        p = [probability(1, 0, 295, .6, np.radians(d), 2.7, q) for q in (False, True)]
        print(f"  delta = {d:3d}: becomes electron type {p[0]:.4f}, antineutrinos {p[1]:.4f}")
