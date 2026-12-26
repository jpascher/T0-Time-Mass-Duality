#!/usr/bin/env python3
"""Dok. 032: rechnet die Zahlen des Dokuments nach (nur Standardbibliothek)."""
from math import gamma, sin, sqrt, pi

xi = 4 / 30000
Df = 3 - xi
alpha = (1 - xi) / 137
K = 1 - 100 * xi
E0 = 1 / xi                      # GeV (Setzung, Gl. E0)
me, mmu = 5.11e-4, 0.105658      # GeV
gam = gamma(Df) / gamma(3)

me_direct = E0 * xi * sqrt(alpha) * gam
Rf = gam * sqrt(E0 / me)
mT = me / xi * sin(pi * xi) * pi**2 * sqrt(alpha / K) * Rf


def integrand(x):
    return me**2 * x * (1 - x)**2 / (me**2 * x**2 + mT**2 * (1 - x))


# Mittelpunktsregel
n = 100000
I = sum(integrand((i + 0.5) / n) for i in range(n)) / n
r = sqrt(6 * I)
mT_target = mmu / (sqrt(alpha) * 1.5 * (1 - xi))
F_dual = 1 / (1 + mT**(2 / 3))
I_mu = 1.53e-9 / (alpha * K / (8 * pi**2) * K * F_dual)

print(f"alpha             = {alpha:.6e}  (CODATA: {(alpha / 7.2973525643e-3 - 1) * 100:+.3f} %)")
print(f"Gamma-Verhaeltnis = {gam:.5f}")
print(f"m_e direkt        = {me_direct:.4f} GeV  (Faktor {me_direct / 5.10e-4:.0f})")
print(f"m_T               = {mT:.3f} GeV")
print(f"I                 = {I:.3e}")
print(f"m_T * r           = {mT * r:.3e} GeV")
print(f"m_T Ziel          = {mT_target:.3f} GeV")
print(f"Nambu (3/2)/alpha : {(1.5 * 137.035999 / 206.768 - 1) * 100:+.2f} %")
print(f"F_dual            = {F_dual:.3f}")
print(f"I_mu (aus a_mu)   = {I_mu:.2e}")
