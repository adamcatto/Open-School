"""Neutrons in the first minutes: when do they stop turning into protons, and how many are left?"""
import numpy as np
from scipy.integrate import solve_ivp

gap, life = 1.293, 878.4       # neutron minus proton in MeV; average life of a free neutron in s
MP, hbar = 1.22089e22, 6.5821e-22                    # Planck mass in MeV; MeV times seconds

def expansion(T):
    """Stretching per second at temperature T. Below 0.2 MeV the positrons have gone."""
    kinds = 10.75 if T > 0.2 else 3.36
    return 1.660 * np.sqrt(kinds) * T**2 / MP / hbar

def meetings(T):
    """How often per second a neutrino or positron turns a given neutron into a proton."""
    x = gap / T
    return 254 / life * (12 + 6 * x + x**2) / x**5

def change(step, y):
    """y = share of neutrons, age in s. One step cools the universe by a factor e."""
    T, share = np.exp(-step), y[0]
    back = meetings(T) * np.exp(-gap / T)            # proton to neutron: costs the energy gap
    rate = back * (1 - share) - meetings(T) * share - share / life
    return [rate / expansion(T), 1 / expansion(T)]

s = solve_ivp(change, (np.log(0.1), np.log(12)), [0.4677, 0.0074], "Radau",
              max_step=0.02, rtol=1e-8, dense_output=True)      # from 10 MeV to 0.083 MeV

if __name__ == "__main__":
    print("MeV    age (s)   stretching   meetings    protons per neutron")
    print("                 per second   per second  in balance   actual")
    for T in (3, 1, 0.7, 0.5, 0.2, 0.105):
        share, age = s.sol(-np.log(T))
        print(f"{T:<6} {age:7.2f} {expansion(T):10.3f} {meetings(T):12.4f}"
              f" {np.exp(min(gap / T, 99)):12.3g} {1 / share - 1:9.2f}")
    print(f"helium: {2 * share:.0%} of the mass (measured: 24.5%, give or take 0.3%)")
