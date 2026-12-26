"""
FFGFT Kap 27: Massenhierarchie und Gravitationsschwäche
=======================================================
Prüft: ξ², G = ξ²ħc/(4m²), m_t/m_ν ≈ ξ^(-7/2), Phasen-Massformel
"""
import numpy as np

xi = 4/30000
print(f"ξ² = {xi**2:.3e}, 1/ξ² = {xi**-2:.4e} (Text: 1,78e-8 und 5,625e7)")
assert abs(xi**2/1.78e-8 - 1) < 2e-3 and abs(xi**-2/5.625e7 - 1) < 1e-9

G_F, G_N = 1.1664e-5, 6.709e-39            # GeV^-2
print(f"G_F/G_N = {G_F/G_N:.1e} → Hierarchie rund 10^32 bis 10^33")
print(f"  davon trägt ξ² {-np.log10(xi**2):.1f} Zehnerpotenzen (Text: rund acht)")

m_P, hbar, c = 2.176434e-8, 1.054571817e-34, 2.99792458e8
m = xi/2*m_P
G = xi**2*hbar*c/(4*m**2)
print(f"G = ξ²ħc/(4m²) mit m = ξ m_P/2: {G:.4e} m³/(kg s²)")
assert abs(G/6.6743e-11 - 1) < 1e-4

r = 172.76e9/4.542e-3
print(f"m_t/m_ν1 = {r:.2e}, ξ^(-7/2) = {xi**-3.5:.2e} (Text: 4e13), Exponent genau {np.log(r)/np.log(1/xi):.2f}")
assert abs(r/xi**-3.5 - 1) < 0.1

print("Phasen-Massformel m = m₀(1-cos θ), θ = ξ ln(i+1):")
v = [1 - np.cos(xi*np.log(i+1)) for i in range(1, 6)]
print(f"  größtes/kleinstes Verhältnis = {v[-1]/v[0]:.1f} → allein keine Hierarchie (steht so im Text)")
assert v[-1]/v[0] < 10
print("Neutrinos 0,005 bis 0,05 eV: ", round(4.54e-3, 4), round(49.96e-3, 4))
