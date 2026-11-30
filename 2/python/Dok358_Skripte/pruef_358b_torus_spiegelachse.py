#!/usr/bin/env python3
"""Dok. 358, Abschnitt "Der temperierte Torus und die Spiegelachse D".

Prueft:
  T1  Z^2 / <(4,-1),(0,-3)> hat Ordnung 12 (|det|)
  T2  der Quotient ist zyklisch (Smith-Normalform diag(1,12)) -> Z_12
  T3  die Quintenkoordinate x -> 7x mod 12 bildet Z_12 bijektiv auf die Tonklassen ab
  T4  die weissen Tasten sind auf der Quintenachse die Strecke -3..+3 um D
  T5  diese Strecke ist invariant unter x -> -x
  T6  x -> -x auf Z_12 hat genau zwei Fixpunkte: D und Gis/As
  T7  Intervallmuster von D-dorisch ist ein Palindrom
  T8  D-dorisch ist der einzige diatonische Modus mit Palindrom-Muster
  T9  Spiegelung auf der Tonhoehe (Halbtonachse) um D erhaelt die weisse Menge
  T10 Nulltest: von 120 symmetrischen 7-Tonmengen in Z_12 (x->-x um festen Punkt)
      ist die Diatonik die einzige, die eine zusammenhaengende Quintenstrecke ist
"""
from itertools import combinations
import sympy as sp

ok = 0; n = 0
def check(name, cond):
    global ok, n
    n += 1; ok += bool(cond)
    print(("OK  " if cond else "FEHLER ") + name)

# T1/T2
M = sp.Matrix([[4, -1], [0, -3]])
check("T1 |det| = 12", abs(M.det()) == 12)
from sympy.matrices.normalforms import smith_normal_form
snf = smith_normal_form(M, domain=sp.ZZ)
d = sorted(abs(snf[i, i]) for i in range(2))
check("T2 Smith-Normalform diag(1,12) -> zyklisch Z_12", d == [1, 12])

names = ["C", "Cis", "D", "Dis", "E", "F", "Fis", "G", "Gis", "A", "B", "H"]
# Quintenkoordinate relativ zu D: Tonklasse = 2 + 7x mod 12
tone = lambda x: (2 + 7 * x) % 12
check("T3 x -> 7x mod 12 bijektiv", len({tone(x) for x in range(12)}) == 12)

white = {0, 2, 4, 5, 7, 9, 11}
seg = {tone(x) for x in range(-3, 4)}
check("T4 weisse Tasten = Quintenstrecke -3..+3 um D", seg == white)
check("T5 Strecke invariant unter x -> -x",
      {tone(-x) for x in range(-3, 4)} == seg)

fix = [names[tone(x)] for x in range(12) if (-x) % 12 == x % 12]
check("T6 Fixpunkte von x -> -x: D und Gis/As", sorted(fix) == ["D", "Gis"])

def pattern(root):
    sc = sorted((t - root) % 12 for t in white)
    return [(sc[(i + 1) % 7] - sc[i]) % 12 for i in range(7)]
check("T7 D-dorisch Palindrom", pattern(2) == pattern(2)[::-1])
pal = [names[r] for r in sorted(white) if pattern(r) == pattern(r)[::-1]]
check("T8 nur D-dorisch palindromisch", pal == ["D"])

check("T9 Halbton-Spiegelung um D erhaelt weisse Menge",
      {(4 - t) % 12 for t in white} == white)

# T10 Nulltest
sym, segs = 0, 0
for S in combinations(range(12), 7):
    S = set(S)
    for c in range(12):
        if {(2 * c - t) % 12 for t in S} == S:
            sym += 1
            # zusammenhaengende Quintenstrecke?
            xs = {x for x in range(12) if tone(x) in S}
            if any(xs == {(a + k) % 12 for k in range(7)} for a in range(12)):
                segs += 1
            break
check(f"T10 Nulltest: {sym} symmetrische 7-Tonmengen, davon {segs} Quintenstrecken "
      "(= 12 Transpositionen der Diatonik)", segs == 12)

print(f"\n{ok}/{n} bestanden")
