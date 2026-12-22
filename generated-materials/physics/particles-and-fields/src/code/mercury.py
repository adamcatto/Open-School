"""Follow Mercury through curved spacetime and see how far its orbit turns in a century."""
import numpy as np
from scipy.integrate import solve_ivp

GM, c = 1.32712e20, 2.99792458e8                     # the Sun, in m^3/s^2; light, in m/s
a, e, days = 5.7909e10, 0.20563, 87.969              # Mercury's orbit: size, eccentricity, period
L2 = GM * a * (1 - e**2)                             # angular momentum per kg, squared

def orbit(angle, y, einstein):
    """u = 1/r obeys u'' + u = GM/L^2 (Newton) + 3 GM u^2/c^2 (Einstein). u in units of GM/L^2."""
    u, du = y
    return [du, 1 - u + einstein * 3 * GM**2 / (L2 * c**2) * u**2]

closest = lambda angle, y, einstein: y[1]            # u stops growing at the closest point
closest.direction = -1
for name, on in (("Newton", 0), ("Einstein", 1)):
    s = solve_ivp(orbit, (0.1, 130), [1 + e * np.cos(.1), -e * np.sin(.1)], args=(on,),
                  method="DOP853", rtol=1e-13, atol=1e-15, events=closest)
    turns = np.diff(s.t_events[0]) - 2 * np.pi
    century = turns.mean() * 206264.8 * 36525 / days
    print(f"{name:9s} closest point moves {century:6.2f} arcseconds per century")
