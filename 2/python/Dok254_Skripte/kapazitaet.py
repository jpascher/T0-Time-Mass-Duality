"""Dok. 254: Kapazitaet N_max gegen die naive Zaehlung Q = M/m_e."""
from math import pi, log
hbar, c, G = 1.054571817e-34, 2.99792458e8, 6.67430e-11
M_sun, m_e = 1.989e30, 9.1093837e-31
ratio = lambda M: (4 * pi * G * M**2 / (hbar * c * log(2))) / (M / m_e)
for M in (M_sun, 1e20, 1e11):
    print(f"M = {M:.2e} kg   N_max/Q = {ratio(M):.1e}")
print(f"N_max = Q bei M = {M_sun / ratio(M_sun):.1e} kg")
