"""The eight gluons as matrices, and the two numbers that decide how strongly things pull."""
import numpy as np

T = np.zeros((8, 3, 3), complex)                   # Gell-Mann's matrices, halved
for k, (i, j) in enumerate([(0, 1), (0, 2), (1, 2)]):
    T[2*k][i, j] = T[2*k][j, i] = .5               # swap two colours
    T[2*k + 1][i, j], T[2*k + 1][j, i] = -.5j, .5j  # swap them with a quarter-turn of phase
T[6] = np.diag([1, -1, 0]) / 2
T[7] = np.diag([1, 1, -2]) / np.sqrt(12)

comm = lambda a, b: a @ b - b @ a
f = np.array([[[-2j * np.trace(comm(a, b) @ c) for c in T] for b in T] for a in T]).real

print("does the order of two colour rotations matter?", bool(np.abs(comm(T[0], T[2])).max() > 0))
print("numbers f_abc that are not zero:", int(np.sum(abs(f) > 1e-9)), "of 512")
print(f"a quark's colour charge squared,  C_F = {sum(t @ t for t in T)[0, 0].real:.4f}")
print(f"a gluon's colour charge squared,  C_A = {np.einsum('acd,bcd->ab', f, f)[0, 0]:.4f}")

# Pull between two quarks = expectation of T.T in their joint colour state
pair = sum(np.kron(t, -t.conj()) for t in T)       # quark with antiquark
white = np.eye(3).ravel() / np.sqrt(3)             # red-antired + green-antigreen + blue-antiblue
octet = np.kron([1, 0, 0], [0, 1, 0])              # red-antigreen
two = sum(np.kron(t, t) for t in T)
anti = (np.kron([1, 0, 0], [0, 1, 0]) - np.kron([0, 1, 0], [1, 0, 0])) / np.sqrt(2)
for name, op, v in (("quark-antiquark, white", pair, white),
                    ("quark-antiquark, coloured", pair, octet),
                    ("two quarks, antisymmetric", two, anti)):
    e = (v.conj() @ op @ v).real
    print(f"{name:26s} {e:+.3f}  ({'attract' if e < 0 else 'repel'})")
