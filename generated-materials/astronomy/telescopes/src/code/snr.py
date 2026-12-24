"""A working exposure-time calculator."""
import numpy as np
from photons import photon_rate

def counts(mag, t, D, fwhm, sky=21.8, pix=.2,
           read=3., dark=.001, thru=.35, frames=1):
    """Electrons in the circle: star, sky, heat, and read noise squared.
    fwhm, pix in arcsec, sky in mag/arcsec^2, t in seconds, V band."""
    r = .67 * fwhm                      # near-optimal radius of the circle
    area = np.pi * r**2;  npix = max(area / pix**2, 1)
    star = .71 * photon_rate(mag, D, throughput=thru) * t  # 71% is inside
    glow = photon_rate(sky, D, throughput=thru) * t * area
    return star, glow, dark * t * npix, frames * npix * read**2

def snr(mag, t, D, fwhm, **k):
    """Signal-to-noise for a star."""
    c = counts(mag, t, D, fwhm, **k)
    return c[0] / np.sqrt(sum(c))

def limit(target, **k):
    """Faintest magnitude reaching the target S/N (bisection)."""
    lo, hi = 0., 40.
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if snr(m, **k) > target else (lo, m)
    return lo

setups = {
    "20 cm backyard":  dict(D=.2, fwhm=2.5, sky=20.5, pix=1.0),
    "8 m, seeing 0.7": dict(D=8., fwhm=.7),
    "10 m, seeing 0.7": dict(D=10., fwhm=.7),
    "Hubble 2.4 m":    dict(D=2.4, fwhm=.07, sky=22.8, pix=.04),
    "39 m with AO":    dict(D=39., fwhm=.005, pix=.002),
}

if __name__ == "__main__":
    a = setups["8 m, seeing 0.7"]
    print("8 m, V=24, 60 s: star {:.0f}, sky {:.0f}, heat {:.0f}, "
          "read noise squared {:.0f}".format(*counts(24, 60, **a)))
    for t in (60, 240, 960):
        print(f"  {t} s -> S/N {snr(24, t, **a):.0f}")
    print("Faintest star with S/N = 5 in one hour (6 exposures):")
    for name, s in setups.items():
        print(f"  {name:17s} V = {limit(5, t=3600, frames=6, **s):.1f}")
