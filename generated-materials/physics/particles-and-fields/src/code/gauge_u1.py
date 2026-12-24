"""Local phase freedom: re-aim every arrow at will, and see which quantities notice."""
import numpy as np

rng = np.random.default_rng(3);  n = 32
x = np.arange(n)[:, None] * np.ones(n)
psi = np.exp(2j * np.pi * 2 * x / n)                         # matter: a calm wave
A = rng.normal(0, .1, (2, n, n))                             # connection: small angles on links
right = lambda f, d: np.roll(f, -1, d)                       # value at the next point along d

def naive(psi):
    """Energy from comparing neighbouring arrows directly."""
    return sum(np.sum(abs(right(psi, d) - psi)**2) for d in (0, 1))

def covariant(psi, A):
    """Same, but carry the neighbour's arrow back through the link before comparing."""
    return sum(np.sum(abs(np.exp(-1j * A[d]) * right(psi, d) - psi)**2) for d in (0, 1))

def field(A):
    """Total turn round each small square: right, up, back, down."""
    return A[0] + right(A[1], 0) - right(A[0], 1) - A[1]

turn = rng.uniform(0, 2 * np.pi, (n, n))                     # a different dial setting everywhere
psi2 = psi * np.exp(1j * turn)
A2 = np.array([A[d] + right(turn, d) - turn for d in (0, 1)])  # the links absorb the difference

for name, f, g in (("energy, compared directly ", naive(psi), naive(psi2)),
                   ("energy, compared via links", covariant(psi, A), covariant(psi2, A2))):
    print(f"{name}  before {f:9.3f}   after {g:9.3f}")
print(f"field in one square          before {field(A)[5, 7]:9.3f}   after {field(A2)[5, 7]:9.3f}")
print(f"largest change of the field anywhere: {abs(field(A2) - field(A)).max():.0e}")
