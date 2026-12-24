"""Design a space telescope that looks for oxygen on Earths around stars like the Sun."""
import numpy as np
STARS = 26                              # stars of types F and G within 10 parsecs
SHARE = 0.24                            # of them with an Earth-like planet: an assumption

def reach(D, lam, k=3):
    """Largest distance (parsecs) at which 1 AU is still k lambda/D wide."""
    return D / (k * lam) / 206265

def hours(D, d, R=140, left=2, sn=10):
    """Time for a spectrum: sn in each element, starlight `left` times as bright as the planet."""
    mag = 29.6 + 5 * np.log10(d / 10)                         # an Earth beside a Sun
    photons = 8.8e9 * 10**(-.4 * mag) * np.pi * D**2 / 4      # per second, in the V band
    rate = photons * 0.10 / (0.16 * R)              # 10% are recorded, in 0.16 R colours
    return sn**2 * (1 + left) / rate / 3600

if __name__ == "__main__":
    print("   D   colour   reach   stars  planets   hours for one     days for")
    print("  (m)   (nm)    (pc)                    spectrum, at edge  all spectra")
    for D, lam in ((4, 760e-9), (6, 760e-9), (7.5, 760e-9), (10, 760e-9), (6, 500e-9)):
        d = reach(D, lam);  stars = STARS * (d / 10)**3;  planets = SHARE * stars
        t = hours(D, d)                             # the average planet takes 0.6 of this
        print(f"{D:5.1f}  {lam*1e9:4.0f}   {d:5.1f}   {stars:5.0f}   {planets:5.0f}   {t:9.0f}"
              f"        {planets * .6 * t / 24:9.0f}")
