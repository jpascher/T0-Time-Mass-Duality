"""
FFGFT Kap 25: Neutrinomassen
============================
Prüft: m_ν = ξ²/2 · m_e, erste (quasi-entartete) Fassung, heutiges Spektrum (Dok. 340),
Massendifferenzen, Massensummen, Koide-Quotient, Geschwindigkeit
Referenz: Dok 007, 047, 340, 423
"""
import numpy as np

xi = 4/30000
m_e_eV = 0.51099895e6
dm21_exp, dm32_exp = 7.53e-5, 2.44e-3      # eV², nur Vergleich

def Q(m):
    m = np.array(m); return m.sum() / np.sqrt(m).sum()**2

def zeige(text, wert, soll, tol):
    ok = abs(wert - soll) <= tol * abs(soll)
    print(f"  {'✓' if ok else '✗'} {text}: {wert:.4g} (Text: {soll:.4g})")
    assert ok, text

print("1. Grundformel")
m_nu = xi**2 / 2 * m_e_eV * 1e3            # meV
zeige("m_ν = ξ²/2·m_e [meV]", m_nu, 4.54, 2e-3)
zeige("T_x = 1/m_ν [1/eV]", 1 / (m_nu*1e-3), 220, 5e-3)
zeige("T_x [s]", 6.582e-16 / (m_nu*1e-3), 1.45e-13, 5e-3)
dv = (m_nu*1e-3)**2 / (2 * 1e7**2)
print(f"  Δv/c bei 10 MeV = {dv:.1e} (Text: rund 1e-19)")
assert 0.5e-19 < dv < 2e-19

print("2. Erste Fassung (quasi-entartet)")
alt = [4.20, 4.54, 5.12]
zeige("Σm [meV]", sum(alt), 13.86, 1e-3)
zeige("Q_ν", Q(alt), 0.334, 2e-3)
zeige("Δm²21 [eV²]", (alt[1]**2 - alt[0]**2)*1e-6, 2.97e-6, 5e-3)
zeige("Δm²32 [eV²]", (alt[2]**2 - alt[1]**2)*1e-6, 5.60e-6, 5e-3)
print("  → durch die Oszillationsdaten ausgeschlossen (Dok. 007)")

print("3. Heutiges Spektrum (Dok. 340)")
m = [m_nu, np.sqrt(14/3)*m_nu, 11*m_nu]
for w, s in zip(m, (4.54, 9.81, 49.96)):
    zeige("Masse [meV]", w, s, 1e-3)
zeige("Σm [meV]", sum(m), 64.3, 1e-3)
zeige("Q_ν (Kap. 24)", Q(m), 0.42, 1e-2)
d21, d32 = (m[1]**2 - m[0]**2)*1e-6, (m[2]**2 - m[1]**2)*1e-6
zeige("Δm²21 [eV²]", d21, 7.56e-5, 2e-3)
zeige("Δm²32 [eV²]", d32, 2.40e-3, 2e-3)
zeige("Δm²31 = 120 m_ν² [eV²]", (m[2]**2 - m[0]**2)*1e-6, 120*(m_nu*1e-3)**2, 1e-9)
print(f"  Abweichung: Δm²21 {100*(d21/dm21_exp-1):+.2f} %, Δm²32 {100*(d32/dm32_exp-1):+.2f} %")

print("4. Mindestsumme aus Oszillationen, normale Hierarchie")
zeige("Σ_min [meV]", 1e3*(np.sqrt(dm21_exp) + np.sqrt(dm21_exp + dm32_exp)), 59, 1e-2)
print("Alle Zahlen aus Kap 25 bestätigt.")
