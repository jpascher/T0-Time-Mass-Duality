#!/usr/bin/env python3
"""Pruefskript zu Dok. 165 und 387: Woher kommt die Zehn?
1 Ein Exponent haengt nicht am Zahlensystem, 2 Zehnen in 1/xi und in v/E_P, 3 H0 gegen die Planck-Energie ohne pi,
4 Drehachsen des Ikosaeders, 5 wie leicht eine kleine Zahl als Anzahl vorkommt.
Benoetigt nur numpy. Messwerte (CODATA 2022, PDG 2024) dienen dem Vergleich."""
import itertools, sys
from fractions import Fraction as F
from math import log, pi
import numpy as np
n_ok = n_all = 0
def check(name, ok):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok)
    print(("OK   " if ok else "FEHL ") + name)
xi = F(4, 30000)
me, EP, v = 0.51099895069e-3, 1.220890e19, 246.21965                             # GeV
hbar, Mpc = 6.582119569e-25, 3.0856775814913673e19                               # GeV s, km

print("--- 1 Der Exponent und das Zahlensystem")
x = 67.4/Mpc*hbar/me; n = lambda basis: log(x/(pi/2), basis)/log(float(xi), basis)
print("     Exponent mit Logarithmen zur Basis 2, 10, 12, 60:", *(f"{n(b):.6f}" for b in (2, 10, 12, 60)))
check("der Exponent ist in jedem Zahlensystem derselbe", max(abs(n(b)-n(10)) for b in (2, 3, 12, 60)) < 1e-12)
check("mit dem Planck-Wert von H0 ist er 9,9990", round(n(10), 4) == 9.9990)

print("--- 2 Zehnen in 1/xi und in v/E_P")
check("1/xi = 7500 = 12*5^4 = 60*5^3: keine Zehnerpotenz mehr", 1/xi == 7500 == 12*5**4 == 60*5**3)
a = float(xi)**4/(5*pi)/(v/EP)-1
print(f"     xi^4/(5 pi) gegen v/E_P: {100*a:+.2f} %")
check("(pi/2)*10 = 5 pi; damit trifft xi^4/(5 pi) das gemessene v/E_P auf -0,23 %", np.isclose(pi/2*10, 5*pi) and round(100*a, 2) == -.23)

print("--- 3 H0 gegen die Planck-Energie")
c = F(4, 3)/5*F(1, 2)                                                            # (4/3)/(5 pi) mal pi/2: pi kuerzt sich
check("(pi/2) xi^10 mal (4/3)/(5 pi) xi^(11/2) = (2/15) xi^(31/2): pi kuerzt sich weg", c == F(2, 15) and 10+F(11, 2) == F(31, 2))
H = lambda E: E/hbar*Mpc
H1, H2 = H(pi/2*float(xi)**10*me), H(2/15*float(xi)**15.5*EP)
print(f"     H0 ueber die gemessene Elektronmasse {H1:.2f}, ueber die Planck-Energie {H2:.2f} km/s/Mpc ({100*(H2/H1-1):+.1f} %)")
check("66,82 km/s/Mpc ueber m_e (Dok. 165), 65,94 ueber E_P", round(H1, 2) == 66.82 and round(H2, 2) == 65.94)
rest = 4/(15*pi)*float(xi)**5.5*EP/me-1
check("der Unterschied ist der bekannte Rest der Elektronmasse in der Kette, -1,3 % (Dok. 383)", np.isclose(H2/H1-1, rest) and round(100*rest, 1) == -1.3)

print("--- 4 Drehachsen des Ikosaeders")
A5 = [p for p in itertools.permutations(range(5)) if sum(p[i] > p[j] for i in range(5) for j in range(i+1, 5)) % 2 == 0]
def ordnung(p):
    q, k = p, 1
    while q != tuple(range(5)): q = tuple(p[i] for i in q); k += 1
    return k
z = {k: sum(ordnung(p) == k for p in A5) for k in (2, 3, 5)}
ach = {k: z[k]//(k-1) for k in z}
print("     Drehungen der Ordnung 2, 3, 5:", *(z[k] for k in (2, 3, 5)), "  Achsen:", *(ach[k] for k in (2, 3, 5)))
check("60 Drehungen; 15 zweizaehlige, 10 dreizaehlige, 6 fuenfzaehlige Achsen", len(A5) == 60 and (ach[2], ach[3], ach[5]) == (15, 10, 6))

print("--- 5 Wie leicht kommt eine kleine Zahl als Anzahl vor?")
anz = {5: "Fuenferdrehung", 6: "fuenfzaehlige Achsen", 8: "Gluonen", 9: "Fixpunkte", 10: "dreizaehlige Achsen",
       12: "Ecken des Ikosaeders", 13: "Paare in GF(27)*", 15: "zweizaehlige Achsen"}
treffer = sorted(k for k in anz if 5 <= k <= 15)
print("     von 5 bis 15 kommen vor:", *treffer)
check("8 der 11 Zahlen von 5 bis 15 kommen als einfache Anzahl vor", len(treffer) == 8)

print(f"\n{n_ok}/{n_all} Pruefungen bestanden")
sys.exit(n_ok != n_all)
