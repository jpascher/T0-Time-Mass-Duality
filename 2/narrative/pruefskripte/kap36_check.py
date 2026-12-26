#!/usr/bin/env python3
"""
Kapitel 36: Warum QFT keine Gravitationstheorie wurde
=====================================================
Prüft: Einheiten von ΔG, 1/ξ², kleinste Länge und obere Energie
"""
xi = 4/30000
l_P, E_P = 1.616255e-35, 1.220890e19       # m, GeV
hc = 1.973269804e-16                       # GeV m
print("ΔG ∝ G²Λ²: E^(2·(-2)+2) = E^%d, G hat E^-2" % (2*(-2)+2))
assert 2*(-2)+2 == -2
print(f"1/ξ² = {xi**-2:.2e} (Text: 5,6e7)")
l0 = xi*l_P
print(f"l₀ = ξ·l_P = {l0:.3e} m, ħc/l₀ = {hc/l0:.3e} GeV, E_P/ξ = {E_P/xi:.3e} GeV")
assert abs(hc/l0/(E_P/xi) - 1) < 1e-4
print("δρ/ρ₀ = ξ²·Gm/(c²r) ist dimensionslos")
print("Dass die Gravitation nicht quantisiert wird, ist eine Setzung (Dok. 403).")
