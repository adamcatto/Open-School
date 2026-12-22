"""A row of coupled springs is a field.  Send a ripple along it and time how fast it goes."""
import numpy as np

N, dx, dt = 4000, 0.1, 0.05
x = np.arange(N) * dx

def race(k, m, T=120.):
    """Start a wave packet of wave number k; return the measured speed of its middle."""
    w = np.sqrt(k**2 + m**2)
    bump = np.exp(-((x - 100) / 12)**2)
    phi = bump * np.cos(k * (x - 100))                     # the field now ...
    late = np.exp(-((x - 100 + k / w * dt) / 12)**2) * np.cos(k * (x - 100) + w * dt)  # before
    for _ in range(int(T / dt)):
        pull = (np.roll(phi, 1) - 2 * phi + np.roll(phi, -1)) / dx**2   # neighbours pull it level
        phi, late = 2 * phi - late + dt**2 * (pull - m**2 * phi), phi   # springs pull it to zero
    mid = np.sum(x * phi**2) / np.sum(phi**2)
    return (mid - 100) / T

print("  m     k    speed measured    k/sqrt(k^2+m^2)")
for m, k in ((0, .5), (0, 2), (.5, .5), (1, .5), (1, 1), (1, 2)):
    print(f"{m:4.1f}  {k:4.1f}   {race(k, m):10.3f}   {k / np.sqrt(k*k + m*m):14.3f}")
