#!/usr/bin/env python3
"""Dok. 399 -- Akkordraeume als Orbifolds und der Orbifold T^4/Z_3.

Prueft:
  P1  Dreiklang-Differenzentorus: 12 Z^3 / Diagonale projiziert auf ein hexagonales Gitter
  P2  zyklische Stimmvertauschung = Drehung A mit A^3=1, Spur -1, |det(1-A)|=3
  P3  genau 3 Fixpunkte: Unisono, uebermaessiger Dreiklang (0,4,8) und (0,8,4)
  P4  Stimmtausch (Z_2 in S_3) wirkt als Spiegelung (det -1) mit Fixlinie (Tonverdopplung)
  P5  n-TET: Fixpunkte der zyklischen Vertauschung = 3 wenn 3|n, sonst 1
  P6  reine Stimmung: drei grosse Terzen verfehlen die Oktave um die Diesis 128/125
  P7  Produkt zweier Dreiklangtori: |det(1-A+A)| = 9, Aufzaehlung 9 Fixpunkte
  P8  D4: es gibt Z_3-Automorphismen mit Spur -2; jeder hat |det(1-A)|=9 und 9 Fixpunkte
  P9  aequivariante Identitaet: D4 ist als Z[omega]-Modul frei vom Rang 2
      (Basis v1, A v1, v2, A v2) -> T^4/Z_3 aequivariant = (T^2_hex/Z_3)^2
  P10 Metrik verschieden: A2+A2 (Minimalnorm 2) ist kein Teilgitter endlichen Index von D4
  P11 Nulltest: Z_3-Wirkungen mit Spur 1 (Eigenwerte 1,1,w,w^2) haben keine isolierten Fixpunkte
  P12 Fall B: Rotationszahl 74/75 schliesst nach genau 75 Umlaeufen (ggT = 1)
  P13 Quintenkette schliesst nie: 3^a = 2^b nur fuer a=b=0; Naeherungen 12, 41, 53 mit Restkomma
  P14 Wolfsquinte: pythagoreisches Komma in einer Quinte gesammelt (678,49 Cent statt 701,96)
  P15 reine Stimmung: Quintenfolge auf dem Kreis gleichverteilt (Diskrepanz faellt)
  P16 Fall C: Rekursion xi_{n+1} = xi_n (1 - 100 xi_n), kumulierter Defekt waechst wie ln n -> keine Schliessung
"""
import itertools
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

ok = n = 0
def check(name, cond):
    global ok, n
    n += 1; ok += bool(cond)
    print(("OK  " if cond else "FEHLER ") + name)

def fixed_points(A, lattice_basis=None):
    """Fixpunkte von x -> A x auf R^d / Z^d (A ganzzahlig in Gitterbasis):
    Loesungen (1-A) x = k, k in Z^d, x mod Z^d. Anzahl = |det(1-A)|, explizit aufgezaehlt."""
    A = sp.Matrix(A); d = A.shape[0]
    M = sp.eye(d) - A
    if M.det() == 0:
        return None
    Minv = M.inv()
    det = abs(int(M.det()))
    pts = set()
    for k in itertools.product(range(det), repeat=d):
        x = Minv * sp.Matrix(k)
        pts.add(tuple(sp.Rational(v) % 1 for v in x))
    return pts

# ---------- P1/P2: Dreiklang-Differenzentorus ----------
# Stimmen (x1,x2,x3) in R/12Z, modulo Transposition (Diagonale).
# Koordinaten: Intervalle a = x2-x1, b = x3-x1 in R/12Z  ->  T^2 = R^2/(12Z)^2.
# Zyklische Vertauschung (x1,x2,x3) -> (x2,x3,x1): a' = x3-x2 = b-a, b' = x1-x2 = -a
A = sp.Matrix([[-1, 1], [-1, 0]])
check("P2a A^3 = 1", A**3 == sp.eye(2))
check("P2b Spur -1 (Eigenwerte omega, omega^2)", A.trace() == -1)
check("P2c |det(1-A)| = 3", abs((sp.eye(2) - A).det()) == 3)
# Metrik: Projektion von (1,-1,0),(1,0,-1)... Gram der Differenzkoordinaten auf der Ebene sum=0
P = np.eye(3) - np.ones((3, 3)) / 3
e2, e3 = P @ np.array([0, 1, 0]), P @ np.array([0, 0, 1])   # a-, b-Richtung
G = np.array([[e2 @ e2, e2 @ e3], [e3 @ e2, e3 @ e3]])
ratio = G[0, 1] / G[0, 0]
check("P1 Gitter hexagonal (Winkel 120 Grad bzw. 60 Grad, gleiche Laengen)",
      abs(G[0, 0] - G[1, 1]) < 1e-12 and abs(abs(ratio) - 0.5) < 1e-12)
# A erhaelt die Metrik
Am = np.array(A).astype(float)
check("P2d A ist Isometrie dieser Metrik (Drehung um 120 Grad)",
      np.allclose(Am.T @ G @ Am, G) and abs(np.linalg.det(Am) - 1) < 1e-12)

# ---------- P3 ----------
fp = fixed_points(A)
chords = sorted(tuple(int(12 * v) for v in p) for p in fp)   # (a,b) in Halbtoenen
check(f"P3 Fixpunkte (Intervalle a,b) = {chords}: Unisono, (0,4,8), (0,8,4)",
      chords == [(0, 0), (4, 8), (8, 4)])

# ---------- P4 ----------
# Tausch x2<->x3: a' = b, b' = a
S = sp.Matrix([[0, 1], [1, 0]])
check("P4a Stimmtausch ist Spiegelung (det -1, S^2 = 1)", S.det() == -1 and S**2 == sp.eye(2))
check("P4b Fixmenge ist eine Linie a=b (x2=x3, Tonverdopplung)",
      (sp.eye(2) - S).rank() == 1)
check("P4c S A S = A^-1 (S_3 = Z_3 x| Z_2)", S * A * S == A.inv())

# ---------- P5: n-TET ----------
def tet_fixed(nn):
    cnt = 0
    for a in range(nn):
        for b in range(nn):
            if ((b - a) % nn, (-a) % nn) == (a, b):
                cnt += 1
    return cnt
res = {nn: tet_fixed(nn) for nn in [12, 15, 18, 19, 22, 24, 31, 41, 53, 72]}
check(f"P5 n-TET Fixpunkte {res}: 3 genau wenn 3|n",
      all(v == (3 if k % 3 == 0 else 1) for k, v in res.items()))

# ---------- P6: reine Stimmung ----------
diesis = Fr(2) / Fr(5, 4) ** 3
cents = 1200 * np.log2(float(diesis))
check(f"P6 2/(5/4)^3 = {diesis} (Diesis, {cents:.2f} Cent) = Generator (0,-3) aus Dok. 358",
      diesis == Fr(128, 125))

# ---------- P7: Produkt ----------
AA = sp.diag(A, A)
fp4 = fixed_points(AA)
check("P7 |det(1-(A+A))| = 9 und 9 Fixpunkte aufgezaehlt",
      abs((sp.eye(4) - AA).det()) == 9 and len(fp4) == 9)

# ---------- P8: D4 ----------
# D4 in Basis der einfachen Wurzeln a1,a2,a3,a4 (a2 zentral)
G4 = sp.Matrix([[2, -1, 0, 0], [-1, 2, -1, -1], [0, -1, 2, 0], [0, -1, 0, 2]])
# Wurzeln: ganzzahlige Vektoren c mit c^T G c = 2
roots = [sp.Matrix(c) for c in itertools.product(range(-2, 3), repeat=4)
         if (sp.Matrix(c).T * G4 * sp.Matrix(c))[0] == 2]
check(f"P8a D4 hat 24 Wurzeln (gefunden {len(roots)})", len(roots) == 24)
Gn = np.array(G4).astype(int)
R = [np.array(r).astype(int).flatten() for r in roots]
autos3 = []
for imgs in itertools.product(range(24), repeat=4):
    M = np.column_stack([R[i] for i in imgs])
    if not np.array_equal(M.T @ Gn @ M, Gn):
        continue
    if np.trace(M) != -2:
        continue
    if np.array_equal(np.linalg.matrix_power(M, 3), np.eye(4, dtype=int)):
        autos3.append(M)
dets = {abs(round(np.linalg.det(np.eye(4) - M))) for M in autos3}
check(f"P8b Z_3-Automorphismen mit Spur -2 in Aut(D4): {len(autos3)} gefunden, |det(1-A)| = {dets}",
      len(autos3) > 0 and dets == {9})
fpD = fixed_points(autos3[0])
check("P8c 9 Fixpunkte, alle in Drittelkoordinaten",
      len(fpD) == 9 and all(all((3 * v) % 1 == 0 for v in p) for p in fpD))

# ---------- P9: Z[omega]-Freiheit ----------
A4 = sp.Matrix(autos3[0])
found = None
rng = range(-1, 2)
for v1 in itertools.product(rng, repeat=4):
    v1 = sp.Matrix(v1)
    if v1 == sp.zeros(4, 1):
        continue
    for v2 in itertools.product(rng, repeat=4):
        v2 = sp.Matrix(v2)
        B = sp.Matrix.hstack(v1, A4 * v1, v2, A4 * v2)
        if abs(B.det()) == 1:
            found = B; break
    if found is not None:
        break
ok9 = found is not None
if ok9:
    C = found.inv() * A4 * found          # Wirkung in der neuen Basis
    ok9 = C == sp.diag(sp.Matrix([[0, -1], [1, -1]]), sp.Matrix([[0, -1], [1, -1]]))
check("P9 D4 = Z[omega]^2: Basis (v1, A v1, v2, A v2) mit Blockform (Drehung + Drehung)", ok9)

# ---------- P10: Metrik ----------
det_A2A2 = 9; det_D4 = int(G4.det())
q = Fr(det_A2A2, det_D4)
check(f"P10 det(A2+A2)/det(D4) = {q} ist kein Quadrat einer ganzen Zahl -> kein Teilgitter endlichen Index",
      q.denominator != 1)

# ---------- P11: Nulltest ----------
B1 = sp.diag(sp.eye(2), A)
check("P11 Spur-1-Wirkung (1,1,w,w^2): det(1-A)=0, Fixmenge nicht isoliert",
      (sp.eye(4) - B1).det() == 0)

# ---------- P12: Fall B ----------
from math import gcd, log2, log
check("P12 Rotationszahl 74/75: ggT(74,75)=1, Schliessung nach genau 75 Umlaeufen",
      gcd(74, 75) == 1 and min(k for k in range(1, 200) if (74 * k) % 75 == 0) == 75)

# ---------- P13: Quintenkette ----------
# 3^a = 2^b mit a,b>0 unmoeglich (eindeutige Primfaktorzerlegung); Naeherungen
rests = {}
for N, Q in [(12, 7), (41, 24), (53, 31)]:
    rests[N] = 1200 * (N * log2(3 / 2) - Q)
check("P13 keine exakte Schliessung; Restkommas (Cent) " +
      ", ".join(f"{k}: {v:.3f}" for k, v in rests.items()),
      all(abs(v) > 0 for v in rests.values()) and abs(rests[12] - 23.46) < 0.01)

# ---------- P14: Wolfsquinte ----------
pure = 1200 * log2(3 / 2)
pyth = 1200 * (12 * log2(3 / 2) - 7)
wolf = pure - pyth
check(f"P14 Wolfsquinte {wolf:.2f} Cent = reine Quinte {pure:.2f} - pyth. Komma {pyth:.2f}; "
      f"gleichstufig verteilt: {pure - pyth / 12:.2f} Cent",
      abs(wolf - 678.49) < 0.01 and abs((pure - pyth / 12) - 700.0) < 1e-9)

# ---------- P15: Gleichverteilung ----------
def discrepancy(N):
    pts = sorted((k * log2(3 / 2)) % 1 for k in range(N))
    return max(max(abs((i + 1) / N - p), abs(i / N - p)) for i, p in enumerate(pts))
D = [discrepancy(N) for N in (100, 1000, 10000)]
check(f"P15 Diskrepanz der Quintenfolge {', '.join(f'{d:.4f}' for d in D)} faellt (dicht, gleichverteilt)",
      D[0] > D[1] > D[2] and D[2] < 0.01)

# ---------- P16: Fall C ----------
xi = 4 / 30000
x, S, rec = xi, 0.0, {}
for k in range(1, 200001):
    S += 100 * x
    x = x * (1 - 100 * x)
    if k in (7500, 75000):
        rec[k] = S
dec = rec[75000] - rec[7500]
check(f"P16 kumulierter Defekt S(7500)={rec[7500]:.3f}, S(75000)={rec[75000]:.3f}, "
      f"Zuwachs je Dekade {dec:.3f} ~ ln 10 = {log(10):.3f}: unbeschraenkt, keine Schliessung",
      abs(dec - log(10)) < 0.05)

print(f"\n{ok}/{n} bestanden")
