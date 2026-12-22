"""Quantum mechanics by drawing random paths: the ground state of a mass on a spring."""
import numpy as np

# Units with mass = spring constant = hbar = 1, so the exact ground energy is 1/2.
a, N, chains = 0.2, 80, 4000              # time step, steps per path, paths followed side by side
rng = np.random.default_rng(0)
x = np.zeros((N, chains))                 # each column is one closed path in imaginary time

def sweep(x, size=1.1):
    """Metropolis: jiggle every second point, accept with probability exp(-change of action)."""
    for start in (0, 1):
        old = x[start::2]
        left, right = np.roll(x, 1, 0)[start::2], np.roll(x, -1, 0)[start::2]
        S = lambda q: ((q - left)**2 + (right - q)**2) / (2 * a) + a * q**2 / 2
        new = old + rng.uniform(-size, size, old.shape)
        x[start::2] = np.where(rng.random(old.shape) < np.exp(S(old) - S(new)), new, old)

for _ in range(500): sweep(x)             # forget the starting point
sq, near, hist = [], 0, 0
edges = np.linspace(-3, 3, 13)
for _ in range(400):
    sweep(x);  sq.append((x**2).mean());  hist = hist + np.histogram(x, edges)[0]

if __name__ == "__main__":
    exact = .5 / np.sqrt(1 + a*a / 4)
    print(f"mean x^2 = {np.mean(sq):.4f}   (exact, at this time step: {exact:.4f})")
    print(f"ground energy = mean x^2 = {np.mean(sq):.3f}   (exact 1/2; a spring at rest: 0)")
    print("\n   x     from paths   exact exp(-x^2)")
    p = hist / hist.sum() / 0.5;  mid = (edges[1:] + edges[:-1]) / 2
    for q, v in zip(mid[6:], p[6:]):
        print(f"{q:5.2f}   {v:8.3f}   {np.exp(-q*q) / np.sqrt(np.pi):10.3f}")
