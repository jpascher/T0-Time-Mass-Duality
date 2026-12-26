"""Dok. 254: Knotenzahl, Temperaturverhaeltnis und Remnant-Skala."""
from math import pi, log, sqrt
hbar, c, G, kB = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.380649e-23
M_sun, xi = 1.989e30, 4 / 30000
L0 = xi * sqrt(hbar * G / c**3)
N = lambda M: 4 * pi * G * M**2 / (hbar * c * log(2))
T_H = lambda M: hbar * c**3 / (8 * pi * G * M * kB)
M_krit = c**2 * L0 / (8 * pi * G)
print(f"kB T_H / E_max (M_sun) = {kB * T_H(M_sun) / (hbar * c / L0):.2e}")
print(f"N_Knoten(M_sun)        = {N(M_sun):.2e}")
print(f"M_krit                 = {M_krit:.3e} kg")
print(f"N_Knoten(M_krit)       = {N(M_krit):.1e}")
