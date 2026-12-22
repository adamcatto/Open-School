"""Shoot alpha particles at gold atoms: a soft pudding of charge or a tiny hard nucleus?"""
import numpy as np

KE, Z = 7.7, 79                      # alpha energy in MeV, protons in gold
K = 2 * Z * 1.44                     # charge x charge, in MeV fm
ATOM, NUCLEUS = 1.4e5, 7.0           # radii in fm (1 fm = 1e-15 m)
M = 3727.4                           # alpha mass in MeV/c^2

def deflection(b, R, steps=40000):
    """Follow one alpha past a ball of charge of radius R.  Distances in fm, c = 1."""
    v0 = np.sqrt(2 * KE / M)
    far = 40 * max(R, b, K / KE)
    p, v = np.array([-far, b]), np.array([v0, 0.])
    acc = lambda p: K / M * p / max(np.hypot(*p), R)**3  # inside the ball the force fades to zero
    while p[0] > -1.01 * far and np.hypot(*p) < 1.01 * np.hypot(far, b):
        dt = max(np.hypot(*p), R / 4) / v0 / 400         # small steps where the force is strong
        v = v + acc(p) * dt / 2;  p = p + v * dt;  v = v + acc(p) * dt / 2
    return np.degrees(np.arctan2(v[1], v[0]))

print("aim off by    pudding atom   nucleus")
for b in (1e5, 1e3, 100, 30, 10, 3):
    print(f"{b:8.0f} fm   {deflection(b, ATOM):9.4f} deg {deflection(b, NUCLEUS):8.2f} deg")

half = K / KE / 2                    # aim closer than this and it bounces back (over 90 degrees)
atoms = 5.9e28 * 0.4e-6              # gold atoms per square metre in a foil 0.4 micrometres thick
print(f"bounces back if aimed within {half:.1f} fm")
print(f"through the foil, 1 in {1 / (atoms * np.pi * (half * 1e-15)**2):,.0f} bounces back")
