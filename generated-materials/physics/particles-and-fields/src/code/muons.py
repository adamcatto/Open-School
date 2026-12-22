"""Muons made 15 km up live 2.2 microseconds.  How many reach the ground?"""
import numpy as np

m, tau, c = 0.10566, 2.197e-6, 2.998e8         # mass in GeV, lifetime in s, speed of light in m/s
height = 15e3

print("energy   speed/c   stretch   arrive if time is    arrive if moving")
print(" (GeV)              factor   the same for all     clocks run slow")
for E in (1, 2, 4, 6, 10, 20):
    gamma = E / m                                # energy is mass times the stretch factor
    v = np.sqrt(1 - 1 / gamma**2)
    t = height / (v * c)                         # time of flight on our clocks
    naive, true = np.exp(-t / tau), np.exp(-t / tau / gamma)
    print(f"{E:5d}   {v:.5f}   {gamma:6.1f}   {naive:12.1e}   {true:18.3f}")
