"""Give the vacuum a direction and read off the masses of the photon, W and Z."""
import numpy as np

g, gp, v = 0.6517, 0.3576, 246.22               # weak couplings at the Z mass, Higgs value in GeV
s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
gens = [g * q / 2 for q in s] + [gp * np.eye(2) / 2]  # what each field does to the Higgs
vac = np.array([0, v / np.sqrt(2)])             # the vacuum points one way

push = [t @ vac for t in gens]                  # how each field tries to turn the vacuum
M2 = np.array([[2 * (a.conj() @ b).real for b in push] for a in push])
m2, mix = np.linalg.eigh(M2)
print("masses (GeV):", np.sqrt(abs(m2)).round(2))
photon = mix[:, 0] * np.sign(mix[3, 0])
print("the massless mixture (W1, W2, W3, B):", photon.round(3) + 0.)
print(f"sin^2 of the mixing angle: {photon[2]**2:.4f}")
e = g * abs(photon[2])
print(f"electric charge e = {e:.4f}, so 1/alpha = {4 * np.pi / e**2:.1f}")

Q = s[2] / 2 + np.eye(2) / 2
print("the photon's generator acting on the vacuum:", Q @ vac)
