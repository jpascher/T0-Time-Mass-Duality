#!/usr/bin/env python3
# ffgft_308_p36_stufeC1_bullet_cluster.py  --  Dok. 308, P36 Stufe C (1/2)
# ============================================================
# Bullet Cluster: Wo liegt der Linsenpeak, wenn nur die gewoehnliche Materie zieht?
# Zwei Klumpen (Clowe et al. 2006, ApJ 648 L109), Projektion laengs der Sichtlinie,
# schwaches Linsen, n(r) = 1 + GM/(r c^2) (K3).
#   Gas des kleinen Haufens: M_gas = 0.23e14 Msun, 250 kpc hinter seinen Galaxien
#   Gas ~85 % der gewoehnlichen Materie, also M_gas/M_Sterne = 5,7
# Zur Veranschaulichung danach dasselbe mit der Ladung des Zeitzyklus um die Galaxien;
# ihre Masse (2.3e14 Msun) ist hier die Linsenmasse, also kein Test.
# Die Rechnung mit der Ladung aus den Messungen steht in Dok. 417 und 418.
# ============================================================
import numpy as np

G, c   = 6.67430e-11, 2.99792458e8
kpc    = 3.08568e19
Msun   = 1.98892e30
M_gas  = 0.23e14 * Msun            # Gas, gebremst
M_ster = M_gas / (0.85 / 0.15)     # Sterne, kollisionsfrei
M_hof  = 2.30e14 * Msun            # Linsenmasse bei den Galaxien (Ladung und Sterne)
Delta  = 250.0 * kpc               # Versatz Galaxien--Gas
r_gal, r_gas = 150.0 * kpc, 200.0 * kpc
x = np.linspace(-400, 600, 101) * kpc
z = np.linspace(-1000, 1000, 500) * kpc

def klumpen(r, M, rs):
    return M / (np.pi * rs) / (1.0 + (r / rs)**2)

def sigma(M_gal):
    """Projektion beider Klumpen laengs der Sichtlinie, Galaxien bei x = 0, Gas bei x = Delta"""
    X, Z = np.meshgrid(x, z, indexing="ij")
    return (klumpen(np.hypot(X, Z), M_gal, r_gal) + klumpen(np.hypot(X - Delta, Z), M_gas, r_gas)).sum(1)

peak = lambda M_gal: x[np.argmax(sigma(M_gal))] / kpc

print("=" * 72)
print(" P36 Stufe C -- Bullet Cluster: Linsenpeak in der Zwei-Klumpen-Projektion")
print("=" * 72)
p0 = peak(M_ster)
print(f"  nur gewoehnliche Materie (Gas:Sterne = 5,7): Peak bei {p0:.0f} kpc, {abs(p0 - Delta/kpc):.0f} kpc neben dem Gas")
q  = np.arange(0.5, 6.0, 0.05); w = [peak(M_gas / v) > 125 for v in q]; grenze = q[int(np.argmax(w))]
print(f"  der Peak liegt am Gas ab Gas:Sterne = {grenze:.2f}")
p1 = peak(M_hof)
print(f"  mit der Ladung um die Galaxien (Linsenmasse, kein Test): Peak bei {p1:.0f} kpc")
print("  beobachtet: bei den Galaxien (x = 0)")

ok = []
def check(name, cond):
    ok.append(bool(cond)); print(("  OK   " if cond else "  FAIL ") + name)
print()
check("nur gewoehnliche Materie: Peak am Gas, nicht bei den Galaxien", abs(p0 - Delta/kpc) <= 10 and p0 > 200)
check("der Wechsel liegt bei Gas:Sterne rund 1,4", 1.2 < grenze < 1.6)
check("mit der Ladung um die Galaxien: Peak bei den Galaxien", abs(p1) <= 10)
print(f"  {sum(ok)}/{len(ok)} OK")
