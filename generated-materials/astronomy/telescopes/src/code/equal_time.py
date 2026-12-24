"""Shape a mirror so that all light from a flat crest reaches the focus together."""
import numpy as np

def path(r, z, f, H=100.0):
    """From a crest at height H, down to the mirror at (r, z), up to the focus."""
    return (H - z) + np.hypot(r, f - z)

def height(r, f):
    """Raise the mirror at r until the path is as long as the one down the middle."""
    lo, hi = 0.0, f                      # too low: path too long.  Too high: too short
    for _ in range(60):
        mid = (lo + hi) / 2
        if path(r, mid, f) > path(0, 0, f): lo = mid
        else: hi = mid
    return mid

def sphere(r, f):
    R = 2 * f                            # same focus as the paraboloid near the middle
    return R - np.sqrt(R**2 - r**2)

f = 16.0
print("A mirror 8 m wide with its focus 16 m up")
print(" r (m)   equal time    r^2/4f    sphere   (heights in mm)")
for r in (1, 2, 3, 4):
    print(f"{r:5d} {1000*height(r, f):12.3f} {1000*r*r/(4*f):9.3f} {1000*sphere(r, f):9.3f}")

print("\nSphere minus paraboloid at the rim, in wavelengths of green light")
for name, width, f in [("8 m mirror", 8.0, 16.0), ("33 mm mirror", 0.033, 0.15)]:
    gap = sphere(width / 2, f) - (width / 2)**2 / (4 * f)
    print(f"{name:13s} {gap / 550e-9:8.1f}")
