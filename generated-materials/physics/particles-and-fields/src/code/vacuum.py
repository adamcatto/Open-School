"""Is empty space stable?  Follow the Higgs self-coupling up in energy."""
import numpy as np
from scipy.integrate import solve_ivp

def beta(t, y):
    """One-loop change with ln(energy) of: hypercharge, weak, strong, top, Higgs self-coupling."""
    g1, g2, g3, yt, lam = y
    return np.array([41/6 * g1**3, -19/6 * g2**3, -7 * g3**3,
        yt * (9/2 * yt**2 - 17/12 * g1**2 - 9/4 * g2**2 - 8 * g3**2),
        24 * lam**2 - 6 * yt**4 + 3/8 * (2 * g2**4 + (g1**2 + g2**2)**2)
        + lam * (12 * yt**2 - 9 * g2**2 - 3 * g1**2)]) / (16 * np.pi**2)

def run(yt=0.9359, lam=0.1258, top=173.):
    return solve_ivp(beta, (np.log(top), np.log(1.22e19)), [0.358, 0.648, 1.1645, yt, lam],
                     rtol=1e-9, dense_output=True)

def turns_negative(s):
    t = np.linspace(s.t[0], s.t[-1], 4000);  bad = s.sol(t)[4] < 0
    if not bad.any(): return "positive all the way"
    return f"negative above 10^{t[bad][0] / np.log(10):.1f} GeV"

if __name__ == "__main__":
    for d in (-.05, -.03, 0, .02):
        s = run(yt=0.9359 + d)
        print(f"top coupling {0.9359 + d:.3f}: self-coupling {turns_negative(s)}")
