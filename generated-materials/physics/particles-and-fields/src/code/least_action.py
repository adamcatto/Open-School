"""Find the path of a thrown ball without a force: try paths, keep the one of least action."""
import numpy as np

m, g, T, N = 1.0, 9.81, 2.0, 40                 # thrown and caught at height 0, two seconds apart
dt = T / N
t = np.linspace(0, T, N + 1)

def action(x):
    v = np.diff(x) / dt
    return np.sum(m * v**2 / 2 - m * g * (x[1:] + x[:-1]) / 2) * dt

rng = np.random.default_rng(1)
x = np.zeros(N + 1);  x[1:-1] = rng.normal(0, 3, N - 1)  # start from nonsense, ends fixed
for step in range(6001):
    if step in (0, 10, 100, 1000, 6000):
        print(f"after {step:4d} steps: action {action(x):9.3f}   greatest height {x.max():.3f} m")
    slope = m * (2 * x[1:-1] - x[:-2] - x[2:]) / dt - m * g * dt  # change of action with x
    x[1:-1] -= 0.45 * dt / m / 2 * slope                        # walk downhill

newton = -m * g**2 * T**3 / 24
print(f"Newton's answer:  action {newton:9.3f}   greatest height {g * T**2 / 8:.3f} m")
print(f"largest gap to Newton's parabola: {abs(x - g * t * (T - t) / 2).max():.1e} m")
