"""Particles left over from the Big Bang: they stop meeting each other, and what is left stays."""
import numpy as np
from scipy.integrate import solve_ivp

MP, G = 1.22089e19, 86.25                # Planck mass in GeV, kinds of light particle at the time
def relic(m, sv, g=2):
    """Leftover density for mass m (GeV) and annihilation rate sv (cm^3/s)."""
    sigma = sv / 1.16733e-17                           # to GeV^-2
    lam = np.sqrt(np.pi / 45) * np.sqrt(G) * MP * m * sigma # collisions per expansion time
    lneq = lambda x: np.log(0.145 * g / G * x**1.5) - x  # log of the number in balance
    f = lambda x, W: -lam / x**2 * (np.exp(W) - np.exp(2 * lneq(x) - W))
    s = solve_ivp(f, (5, 1000), [lneq(5)], "Radau", rtol=1e-8, atol=1e-8, dense_output=True)
    return s, lneq, 2.742e8 * m * np.exp(s.y[0, -1])   # today's density as Omega h^2

if __name__ == "__main__":
    print("annihilation rate   leftover density (measured dark matter: 0.120)")
    for sv in (2e-27, 2e-26, 2e-25): print(f"{sv:10.0e} cm3/s   {relic(100, sv)[2]:10.3f}")
    print(f"mass 10x larger, 2e-26: {relic(1000, 2e-26)[2]:8.3f}")
