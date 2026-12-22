"""Dirac's matrices: a square root of E^2 = p^2 + m^2, half-turn spin, a real cross-section."""
import numpy as np

I, O = np.eye(2), np.zeros((2, 2))
s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]  # Pauli's
G = [np.block([[O, I], [I, O]])] + [np.block([[O, q], [-q, O]]) for q in s]       # gamma matrices
metric = np.diag([1, -1, -1, -1])
slash = lambda p: sum(metric[i, i] * p[i] * G[i] for i in range(4))

worst = max(abs(G[i] @ G[j] + G[j] @ G[i] - 2 * metric[i, j] * np.eye(4)).max()
            for i in range(4) for j in range(4))
p = np.array([5., 1., 2., 3.])
print(f"gamma_i gamma_j + gamma_j gamma_i = 2 g_ij, error {worst:.0f}")
print(f"(p-slash)^2 = {(slash(p) @ slash(p))[0, 0].real:.0f},  E^2 - p^2 = {p @ metric @ p:.0f}")

turn = lambda angle: np.cos(angle / 2) * I - 1j * np.sin(angle / 2) * s[2]        # rotate about z
print("spin-up after one full turn: ", (turn(2 * np.pi) @ [1, 0]).real.round(3))
print("spin-up after two full turns:", (turn(4 * np.pi) @ [1, 0]).real.round(3))

def M2(E, cos, m=0.10566, e2=4 * np.pi / 137.036):
    """|amplitude|^2 for e- e+ -> mu- mu+ through one photon, averaged and summed over spins."""
    q, sin = np.sqrt(E**2 - m**2), np.sqrt(1 - cos**2)
    p1, p2 = np.array([E, 0, 0, E]), np.array([E, 0, 0, -E])
    p3, p4 = np.array([E, q * sin, 0, q * cos]), np.array([E, -q * sin, 0, -q * cos])
    def L(a, b, m):                              # one pair of particles, all spins summed
        A, B = slash(a) + m * np.eye(4), slash(b) - m * np.eye(4)
        return np.array([[np.trace(B @ G[i] @ A @ G[j]) for j in range(4)] for i in range(4)])
    low = metric @ L(p3, p4, m) @ metric
    return (e2**2 / (4 * E**2)**2 * np.sum(L(p1, p2, 0) * low) / 4).real

if __name__ == "__main__":
    base = M2(5, 0)
    print("\ncos(angle)   computed   1 + cos^2")
    for c in (0, .5, .9): print(f"{c:8.1f}   {M2(5, c) / base:8.4f}   {1 + c*c:8.4f}")
    x, w = np.polynomial.legendre.leggauss(8)
    E, m = 5., 0.10566;  S = 4 * E**2
    average = sum(wi * M2(E, xi) for xi, wi in zip(x, w))
    sigma = average * 2 * np.pi * np.sqrt(1 - m**2 / E**2) / (64 * np.pi**2 * S)
    print(f"\ntotal cross-section at 10 GeV: {sigma * 0.38938e6:.3f} nanobarn")
