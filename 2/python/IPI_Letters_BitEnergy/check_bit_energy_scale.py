#!/usr/bin/env python3
"""Check script for the IPI Letters manuscript on scale-dependent bit energy.
1. Symbolic: k_B T_H = hbar c/(4 pi r_s), k_B T_U = hbar c/(2 pi c^2/a), k_B T_GH = hbar c/(2 pi c/H).
2. Equivalence length L_T = hbar c/(k_B T ln2) at several temperatures.
3. Bit energy and bit mass hbar/(cL) vs Vopson's k_B T ln2/c^2.
4. Discriminant: temperature scaling of the two mass assignments.
"""
import math
import sympy as sp
PASS = FAIL = 0
def check(name, ok):
    global PASS, FAIL
    PASS += bool(ok); FAIL += (not ok)
    print(("[OK]  " if ok else "[FAIL]") + " " + name)

hb, c, kB, G, M, a, H = sp.symbols("hbar c k_B G M a H", positive=True)
rs = 2*G*M/c**2
TH = hb*c**3/(8*sp.pi*G*M*kB)
check("Hawking: k_B T_H = hbar c/(4 pi r_s) exactly", sp.simplify(kB*TH - hb*c/(4*sp.pi*rs)) == 0)
TU = hb*a/(2*sp.pi*c*kB)
check("Unruh: k_B T_U = hbar c/L with L = 2 pi c^2/a", sp.simplify(kB*TU - hb*c/(2*sp.pi*c**2/a)) == 0)
TGH = hb*H/(2*sp.pi*kB)
check("Gibbons-Hawking: k_B T = hbar c/L with L = 2 pi c/H", sp.simplify(kB*TGH - hb*c/(2*sp.pi*c/H)) == 0)

# CODATA 2018 exact / recommended values (SI)
hbar = 1.054571817e-34; cc = 299792458.0; kb = 1.380649e-23
ln2 = math.log(2)
def L_T(T): return hbar*cc/(kb*T*ln2)
print("\n    T [K]      L_T = hbar c/(k_B T ln2)")
rows = {"CMB 2.7255": 2.7255, "liquid helium 4.2": 4.2, "liquid nitrogen 77": 77.0,
        "room 300": 300.0, "1000": 1000.0}
for n, T in rows.items():
    print(f"    {n:20s} {L_T(T):.4e} m")
check("L_T(300 K) = 11.0 micrometre", abs(L_T(300.0) - 11.01e-6) < 0.02e-6)
check("L_T(CMB) = 1.21 mm", abs(L_T(2.7255) - 1.212e-3) < 0.005e-3)

# bit masses
mV300 = kb*300*ln2/cc**2
print(f"\n    Vopson bit mass at 300 K: {mV300:.4e} kg")
check("Vopson m_bit(300 K) = 3.19e-38 kg", abs(mV300 - 3.19e-38) < 0.01e-38)
for L in (1e-9, 10e-9, 1e-6, 11.01e-6):
    m = hbar/(cc*L)
    print(f"    hbar/(cL) at L = {L:.2e} m: {m:.4e} kg  ratio to Vopson(300K) = {m/mV300:.3g}")
check("hbar/(cL) equals Vopson mass exactly at L = L_T", abs(hbar/(cc*L_T(300.0)) - mV300)/mV300 < 1e-12)

# temperature scaling discriminant: 77 K vs 300 K
r_V = (kb*77*ln2)/(kb*300*ln2)
print(f"\n    Vopson mass ratio m(77K)/m(300K) = {r_V:.4f}; carrier-scale assignment at fixed L: 1.0000")
check("discriminant: 77 K vs 300 K differ by factor 3.90 under temperature scaling", abs(1/r_V - 3.896) < 0.001)

# solar-mass black hole: L = 4 pi r_s and T_H
Msun = 1.98892e30; Gn = 6.67430e-11
r_s = 2*Gn*Msun/cc**2
T_H = hbar*cc/(4*math.pi*r_s*kb)
print(f"\n    solar mass: r_s = {r_s:.1f} m, L = 4 pi r_s = {4*math.pi*r_s:.4e} m, T_H = {T_H:.4e} K")
check("T_H(solar mass) = 6.17e-8 K", abs(T_H - 6.17e-8) < 0.01e-8)
print(f"\nTOTAL: {PASS} PASS / {FAIL} FAIL")
