"""Put a source in a field and see what force it makes.  A heavy field gives a short reach."""
import numpy as np

n, box = 128, 24.0                                     # grid points per side, box side in fm
dx = box / n
k = 2 * np.pi * np.fft.fftfreq(n, dx)
k2 = (k[:, None, None]**2 + k[None, :, None]**2 + k[None, None, :]**2)
x = (np.arange(n) - n // 2) * dx

def potential(m, width=.25):
    """Solve (k^2 + m^2) phi = source for a small round source of total strength 1."""
    source = np.exp(-k2 * width**2 / 2)                # Fourier transform of a tiny Gaussian blob
    phi = np.fft.ifftn(source / (k2 + m**2)).real / dx**3
    return np.fft.fftshift(phi)[n // 2:, n // 2, n // 2]  # values along a line from the source

hbarc = 197.327                                        # MeV fm
print("  r      field of the pion   exp(-r/1.41)/(4 pi r)")
m = 139.57 / hbarc                                     # pion mass as an inverse length, 1/fm
phi, r = potential(m), x[n // 2:]
for i in (6, 11, 16, 21, 27):
    print(f"{r[i]:4.2f} fm   {phi[i]:10.5f}   {np.exp(-m * r[i]) / (4 * np.pi * r[i]):16.5f}")
print(f"reach of the pion, 1/m:    {1 / m:.2f} fm")
print(f"reach of the W boson, 1/m: {hbarc / 80362:.5f} fm")
