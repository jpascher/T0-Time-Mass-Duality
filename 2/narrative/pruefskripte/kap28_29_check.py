"""
FFGFT Kap 28: Newton-Gesetz auf Quantenskala
FFGFT Kap 29: Delayed-Choice Quantum Eraser
============================================
"""
import numpy as np

xi = 4/30000
G, m_p, l_P = 6.6743e-11, 1.67262e-27, 1.616255e-35
r = 1e-15
F = G*m_p**2/r**2
Fc = 8.98755e9*(1.602177e-19)**2/r**2
print("Kap 28")
print(f"  Gravitation zweier Protonen bei 1 fm: {F:.2e} N (Text: 2e-34)")
print(f"  elektrische Abstoßung: {Fc:.0f} N (Text: 230), Verhältnis {Fc/F:.1e} (Text: 1e36)")
assert abs(F/2e-34 - 1) < 0.1 and abs(Fc/230 - 1) < 0.02 and 0.8e36 < Fc/F < 1.5e36
print("  kein Zusatzfaktor ξ: im schwachen Feld gilt β = γ = 1 (Dok. 403)")

print("Kap 29")
l_0 = xi*l_P
for dx in (1, 100, 1e6):
    L = np.log(dx/l_0)
    print(f"  C({dx:g} m) = {xi*L + xi**2/2*L**2:.4f}")
C1 = xi*np.log(1/l_0)
assert abs(C1/0.012 - 1) < 0.02
print("  Erasure: V ≈ 1, bekannter Weg: V ≈ 0; Zahlen der Quantenmechanik unverändert (Dok. 401)")
print("  Detektoren (Kim et al.): D1, D2 löschen; D3, D4 zeigen den Weg")
