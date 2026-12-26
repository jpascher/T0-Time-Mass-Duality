"""
FFGFT Kap 26: Baryonische Asymmetrie
====================================
Prüft: δθ_CP = ξ·ln(1/ξ), η_B = ξ³·N_W·sin(δθ), Vorzugsrichtung der Windungen
"""
import numpy as np

xi = 4/30000
eta_B = 6.1e-10                            # gemessen

d = xi * np.log(1/xi)
print(f"ξ³ = {xi**3:.3e} (Text: 2,4e-12)")
print(f"δθ_CP = ξ·ln(1/ξ) = {d:.3e} (Text: 1,2e-3)")
assert abs(xi**3/2.4e-12 - 1) < 0.02 and abs(d/1.2e-3 - 1) < 0.02

N_W = eta_B / (xi**3 * np.sin(d))
print(f"Rückgerechnete Zahl der Windungen je Photon: N_W = {N_W:.3e} (Text: rund 2e5)")
assert 1.8e5 < N_W < 2.5e5
print("  → N_W ist aus der Beobachtung zurückgerechnet, nicht hergeleitet (offen)")

E = lambda n: 0.5 * (2*np.pi*n - d)**2     # in Einheiten von B
print(f"E(+1) = {E(1):.4f} B, E(-1) = {E(-1):.4f} B → Windung +1 bevorzugt: {E(1) < E(-1)}")
assert E(1) < E(-1)
print("Einheit: B = ρ₀²/ξ² ist eine Massendichte (kg/m³), mit c² eine Energiedichte (J/m³)")
