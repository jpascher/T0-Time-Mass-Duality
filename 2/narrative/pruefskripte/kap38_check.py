#!/usr/bin/env python3
"""
Kapitel 38: Schwarze Löcher und Singularitäten (Dok. 306, 403, 412, 413)
========================================================================
"""
import numpy as np

xi = 4/30000
G, c, hbar = 6.6743e-11, 2.99792458e8, 1.054571817e-34
l_P, m_P = np.sqrt(hbar*G/c**3), np.sqrt(hbar*c/G)
M_sun, m_e = 1.989e30, 9.10938e-31

print("(1) Sättigung: tanh(r_s/(rξ)) → 1 für r → 0, ρ ≤ ρ₀")
assert np.tanh(1/(1e-3*xi)) == 1.0

rho_max = 3/(8*np.pi)*xi**-2*m_P/l_P**3
R = (3*M_sun/(4*np.pi*rho_max))**(1/3)
print(f"(2) ρ_max = 3/(8π)·ξ⁻²·ρ_P = {rho_max:.2e} kg/m³; Kernradius Sonnenmasse {R:.2e} m (Text: 2e-25)")
assert 2e-25 <= R < 2.6e-25

M_min = 1.54*xi*m_P
print(f"(3) kleinste Masse mit Horizont 1,54·ξ·m_P = {M_min:.2e} kg (Text: 4,5e-12)")
assert abs(M_min/4.5e-12 - 1) < 0.02

t_P = l_P/c
M_heute = np.sqrt(13.8e9*3.156e7*3*xi/(8*np.pi*t_P))*m_P
print(f"(4) τ = 8π/(3ξ)·(M/m_P)²·t_P; Grenze für 13,8 Mrd. Jahre: {M_heute:.2e} kg (Text: 2,5e20)")
assert abs(M_heute/2.5e20 - 1) < 0.05

l0 = xi*l_P
a = l0/xi
r = np.linspace(0, 12*a, 200001)
f = m_e*xi**3/(np.pi**1.5*l0**3)*np.exp(-xi**2*r**2/l0**2)*4*np.pi*r**2
I = float(np.sum((f[1:] + f[:-1])/2)*(r[1] - r[0]))
print(f"(5) Integral des Massenprofils / m = {I/m_e:.6f}")
assert abs(I/m_e - 1) < 1e-4
dE = G*m_e**2*xi/l0/1.602177e-19
print(f"(6) Selbstenergie Elektron G m² ξ/l₀ = {dE:.1e} eV (Text: 2e-17)")
assert abs(dE/2e-17 - 1) < 0.1
