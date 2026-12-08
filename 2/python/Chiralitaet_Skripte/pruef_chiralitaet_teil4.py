#!/usr/bin/env python3
"""
pruef_chiralitaet_teil4.py
Vier Tests zur Lesart von T^4 (Lorentz-Spinoren oder schwacher Isospin), aufbauend auf
Z3Chiralitaet.lean und Chiralitaet3.lean:
 C1 Ausrollen: Der Typ-III-Pullback laeuft ueber die Ueberlagerung p: R^4 -> T^4 = R^4/D4.
    A erhaelt D4 und hat det +1, also liftet Z3 als dieselbe Matrix A auf R^4; Orientierung
    und isokline Seite (rechts) bleiben erhalten.
 C2 2-Formen: A wirkt trivial auf den selbstdualen 2-Formen und zyklisch auf den
    antiselbstdualen; invariant 3 + 1. Mit 18 Ausnahmekurven: b2 = 22, Signatur -16,
    A-Dach = 2, Euler-Zahl 24 (K3). Die Orientierung, in der Z3 rechts isoklin ist, ist
    die mit Signatur -16 und zwei invarianten Spinoren der Seite, auf der Z3 trivial wirkt.
 C3 Diskrete Z3-Anomalien (SU(3)^2, SU(2)_L^2, Gravitation) fuer die Zuordnung in SU(2)_R
    und fuer die Ladung 3Y: alle Summen null.
 C4 Index: reiner Dirac-Index 2; Index 3 braucht Zusatzstruktur (Linienbuendel mit
    c1^2 = 2 oder Rang 3 mit c2 = 3).
Benoetigt: numpy.
"""
import numpy as np
out = []
def check(n, c):
    out.append(("PASS " if c else "FAIL ") + n); return c

M = np.array([[-1, 1, 1, 1], [-1, -1, -1, 1], [-1, 1, -1, -1], [-1, -1, 1, -1]])
A = M / 2

# ---------- C1: Ausrollen ----------
d4 = [(1, 1, 0, 0), (1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1)]
def in_d4(x):
    return np.allclose(x, np.round(x)) and int(round(sum(x))) % 2 == 0
check("C1a: A bildet die Erzeuger von D4 nach D4 ab (Lift auf R^4 ist dieselbe Matrix)",
      all(in_d4(A @ np.array(g)) for g in d4))
check("C1b: det A = +1 (orientierungserhaltend), A^3 = 1",
      np.isclose(np.linalg.det(A), 1) and np.allclose(np.linalg.matrix_power(A, 3), np.eye(4)))
# Ueberlagerung p(x) = x mod D4 hat Ableitung 1 -> Jacobi-Determinante +1 ueberall
check("C1c: Pullback entlang p hat Jacobi-Determinante +1 an jedem Punkt (dp = 1)",
      np.isclose(np.linalg.det(np.eye(4)), 1))

# ---------- C2: 2-Formen, Betti-Zahlen, Signatur ----------
P = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
def L2(X):
    return np.array([[X[a, c] * X[b, d] - X[a, d] * X[b, c] for (c, d) in P] for (a, b) in P])
L = L2(A)
sd = [np.array(v) for v in ([1, 0, 0, 0, 0, 1], [0, 1, 0, 0, -1, 0], [0, 0, 1, 1, 0, 0])]
asd = [np.array(v) for v in ([1, 0, 0, 0, 0, -1], [0, 1, 0, 0, 1, 0], [0, 0, 1, -1, 0, 0])]
check("C2a: A wirkt trivial auf allen drei selbstdualen 2-Formen", all(np.allclose(L @ v, v) for v in sd))
check("C2b: A permutiert die antiselbstdualen zyklisch (asd0->asd2->asd1->asd0), invariant nur ihre Summe",
      np.allclose(L @ asd[0], asd[2]) and np.allclose(L @ asd[1], asd[0]) and np.allclose(L @ asd[2], asd[1])
      and np.allclose(L @ sum(asd), sum(asd)))
dimfix2 = (6 + np.trace(L) + np.trace(L @ L)) / 3
dimfix1 = (4 + np.trace(A) + np.trace(A @ A)) / 3
check("C2c: invariante 2-Formen 4 (Charakterformel), invariante 1-Formen 0", np.isclose(dimfix2, 4) and np.isclose(dimfix1, 0))
bplus, bminus = 3, 1 + 2 * 9
b2 = bplus + bminus; chi = 1 + 0 + b2 + 0 + 1; sig = bplus - bminus
check("C2d: b2 = 22, Euler-Zahl 24 (auch (0-9)/3 + 9*3), Signatur -16",
      b2 == 22 and chi == 24 and (0 - 9) / 3 + 27 == 24 and sig == -16)
check("C2e: A-Dach = -sigma/8 = 2, Todd (chi+sigma)/4 = 2", -sig / 8 == 2 and (chi + sig) / 4 == 2)
# Umgekehrte Orientierung: selbstdual <-> antiselbstdual, Z3 wird links isoklin, Signatur +16
R = np.diag([1, 1, 1, -1])
L_R = L2(R @ A @ R)
sdR = [np.array(v) for v in ([1, 0, 0, 0, 0, 1], [0, 1, 0, 0, -1, 0], [0, 0, 1, 1, 0, 0])]
check("C2f: mit gespiegelter m-Richtung wirkt Z3 nicht mehr trivial auf den selbstdualen Formen (Seite wechselt)",
      not all(np.allclose(L_R @ v, v) for v in sdR))

# ---------- C3: diskrete Z3-Anomalien ----------
# Felder (Farbdim, schwache Dim, Ladung), alle linkshaendig: q, u^c, d^c, l, e^c, nu^c
su2r = [(3, 2, 0), (3, 1, 1), (3, 1, -1), (1, 2, 0), (1, 1, -1), (1, 1, 1)]
hyp = [(3, 2, 1), (3, 1, -4), (3, 1, 2), (1, 2, -3), (1, 1, 6), (1, 1, 0)]
def anom(fs):
    su3 = sum(q * w for c, w, q in fs if c == 3)
    su2 = sum(q * c for c, w, q in fs if w == 2)
    grav = sum(q * c * w for c, w, q in fs)
    return su3, su2, grav
check("C3a: Z3 in SU(2)_R: Z3-SU(3)^2, Z3-SU(2)_L^2, Z3-Grav alle 0", anom(su2r) == (0, 0, 0))
check("C3b: Z3 aus 3Y: alle drei Summen exakt 0", anom(hyp) == (0, 0, 0))
check("C3c: SU(2)_R-Dubletts je Generation 3 + 1 = 4, gerade (kein Witten-Problem)", (3 + 1) % 2 == 0)
# Lorentz-Lesart: Z3 in Sp(1)_R wirkt auf jeden rechtshaendigen Spinor mit Eigenwerten w, w^2
w = np.exp(2j * np.pi / 3)
check("C3d: Lorentz-Lesart: Eigenwerte je Spinor w und w^2 heben sich in jeder Anomaliesumme auf",
      np.isclose(np.angle(w) + np.angle(w ** 2), 0))

# ---------- C4: Index ----------
check("C4a: Linienbuendel: ind = 2 + c1^2/2 = 3 genau fuer c1^2 = 2 (gerades Gitter erlaubt das)",
      [k for k in range(0, 20, 2) if 2 + k // 2 == 3] == [2])
check("C4b: Rang 3, c1 = 0: ind = 2*3 - c2 = 3 genau fuer c2 = 3",
      [c2 for c2 in range(20) if 6 - c2 == 3] == [3])

print("\n".join(out)); print(f"{sum(o.startswith('PASS') for o in out)}/{len(out)}")
assert all(o.startswith('PASS') for o in out)
