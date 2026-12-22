"""How the strengths of the forces change with energy."""
import numpy as np
from scipy.integrate import solve_ivp

MZ = 91.188
def alpha_s(Q, start=0.1180):
    """Strong coupling at energy Q in GeV: two loops, dropping each quark below its own mass."""
    def slope(t, a):
        n = 3 + sum(np.exp(t) > m for m in (1.27, 4.19, 172.6))  # quarks light enough
        return -2 * a**2 * ((33 - 2 * n) / (12 * np.pi) + (153 - 19 * n) / (24 * np.pi**2) * a)
    return solve_ivp(slope, (np.log(MZ), np.log(Q)), [start], rtol=1e-9, max_step=.05).y[0, -1]

def alpha_em_leptons(Q):
    """1/alpha at Q from the electron, muon and tau loops alone."""
    masses = (0.000510999, 0.105658, 1.77693)
    return 137.036 - sum(2 / (3 * np.pi) * (np.log(Q / m) - 5 / 6) for m in masses if Q > m)

if __name__ == "__main__":
    print("strong force")
    places = ("tau mass", 1.777), ("bottom", 4.19), ("Z", MZ), ("1 TeV", 1e3), ("10 TeV", 1e4)
    for name, Q in places:
        print(f"  {name:9s} {Q:8.1f} GeV   alpha_s = {alpha_s(Q):.3f}")
    print(f"electricity: 1/alpha = 137.0 at rest, "
          f"{alpha_em_leptons(MZ):.1f} at the Z mass from leptons alone")

    inv = np.array([59.01, 29.59, 1 / 0.1180])           # 1/alpha at the Z for U(1), SU(2), SU(3)
    slopes = ("Standard Model", [41/10, -19/6, -7]), ("with superpartners", [33/5, 1, -3])
    for name, b in slopes:
        b = np.array(b)
        cross = lambda i, j: (inv[i] - inv[j]) * 2 * np.pi / (b[i] - b[j])  # ln(Q/MZ) at meeting
        where = [np.log10(MZ * np.exp(cross(i, j))) for i, j in ((0, 1), (0, 2), (1, 2))]
        powers = ", ".join(f"10^{w:.1f}" for w in where)
        print(f"{name:19s} pairs of forces meet at {powers} GeV")
