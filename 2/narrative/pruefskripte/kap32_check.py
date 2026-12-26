"""
FFGFT Kap 32: Reaktor-Antineutrino-Anomalie
===========================================
Prüft, was die Formeln für das frühere 6-%-Defizit und den Bump verlangen würden
"""
xi = 4/30000
hc = 197.327                               # MeV fm
l_P = 1.616255e-35
print(f"nötiges δρ/ρ₀ für 6 %: 0,06/ξ = {0.06/xi:.0f} (Text: rund 450)")
assert abs(0.06/xi - 450) < 1
for E in (4, 5, 6):
    print(f"  Länge zu {E} MeV: ħc/E = {hc/E:.1f} fm")
assert abs(hc/5/40 - 1) < 0.02
l0 = xi*l_P
print(f"l₀/ξ = {l0/xi:.3e} m = Planck-Länge → ħc/l_P = {hc/(l_P*1e15):.2e} MeV, nicht 4-6 MeV")
assert abs(l0/xi/l_P - 1) < 1e-12
print("→ Der Bump folgt nicht aus ξ (steht so im Text).")
