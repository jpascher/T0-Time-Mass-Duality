#!/usr/bin/env python3
"""
pruef_400_hyperladung_anomalie.py
Hyperladung der geladenen Leptonen aus Darstellungsinhalt + Anomaliefreiheit + Neutralitaet der Neutrinos.
Eingaenge:
  - Darstellungsinhalt je Generation: Q(3,2), u_R(3,1), d_R(3,1), L(1,2), e_R(1,1), optional nu_R(1,1)
    [SU(3)_c aus Z3-Sektoren, SU(2)_L aus Z2-Paarung, U(1)_Y aus T^1: Dok. 321; Farbe = N mod 3: Dok. 346]
  - Freiheit von Eichanomalien [E]
  - Neutralitaet der Neutrinos (O_1 hat Spur null, Dok. 346/423) [B], Zuordnung gesetzt
Ergebnis: Y(L) = -1 in der Konvention Q = I3 + Y/2; Ladungen Q_e=-1, Q_u=2/3, Q_d=-1/3 als Gegenprobe zu Dok. 346.
Benoetigt: sympy. Aufruf aus der Repo-Wurzel: python3 2/python/Dok400_Skripte/pruef_400_hyperladung_anomalie.py
"""
import sympy as sp
R = sp.Rational
yQ, yu, yd, yL, ye, yn, lam = sp.symbols('yQ yu yd yL ye yn lam')

def anomalien(nuR):
    return [2*yQ - yu - yd,                                                   # SU(3)^2 U(1)
            3*yQ + yL,                                                        # SU(2)^2 U(1)
            6*yQ - 3*yu - 3*yd + 2*yL - ye - (yn if nuR else 0),              # Gravitation^2 U(1)
            6*yQ**3 - 3*yu**3 - 3*yd**3 + 2*yL**3 - ye**3 - (yn**3 if nuR else 0)]  # U(1)^3

ok = 0; n = 0
def check(name, cond):
    global ok, n
    n += 1; ok += bool(cond); print(("PASS " if cond else "FAIL ") + name)

# 1. Allgemeine Loesung ohne nu_R: zwei Zweige, die sich nur durch Vertauschung u_R <-> d_R unterscheiden
sol = sp.solve(anomalien(False), [yu, yd, yL, ye], dict=True)
check("ohne nu_R: genau zwei Zweige (yQ != 0)", len(sol) == 2)
s = [x for x in sol if sp.simplify(x[yu] - 4*yQ) == 0][0]
check("Zweig A: yu=4yQ, yd=-2yQ, yL=-3yQ, ye=-6yQ",
      all(sp.simplify(a - b) == 0 for a, b in [(s[yu], 4*yQ), (s[yd], -2*yQ), (s[yL], -3*yQ), (s[ye], -6*yQ)]))
s2 = [x for x in sol if x is not s][0]
check("Zweig B = Zweig A mit u_R <-> d_R vertauscht", sp.simplify(s2[yu] - s[yd]) == 0 and sp.simplify(s2[yd] - s[yu]) == 0)

# 2. Trivialzweig yQ = 0: dann yL = 0, nu_L traegt Q = 1/2, nicht neutral -> durch Dok. 346 ausgeschlossen
check("yQ=0 erzwingt yL=0 (SU(2)^2 U(1))", sp.solve(anomalien(False)[1].subs(yQ, 0), yL) == [0])
a = sp.symbols('a')
check("Trivialfamilie yQ=yL=ye=0, yu=-yd=a erfuellt alle Anomaliegleichungen",
      all(sp.simplify(e.subs({yQ: 0, yL: 0, ye: 0, yu: a, yd: -a})) == 0 for e in anomalien(False)))
check("Trivialfamilie: Q(nu_L) = 1/2 + lam*0 != 0 -> durch Neutralitaet (Dok. 346) ausgeschlossen", R(1, 2) + lam*0 != 0)

# 3. Skala aus Neutralitaet von nu_L: 1/2 + lam*yL = 0
lv = sp.solve(R(1, 2) + lam*s[yL], lam)[0]
Y = {k: sp.simplify(2*lv*v) for k, v in {'Q': yQ, 'u_R': s[yu], 'd_R': s[yd], 'L': s[yL], 'e_R': s[ye]}.items()}
check("Y(L) = -1", Y['L'] == -1)
check("Y(e_R) = -2", Y['e_R'] == -2)
check("Y(Q) = 1/3, Y(u_R) = 4/3, Y(d_R) = -2/3", (Y['Q'], Y['u_R'], Y['d_R']) == (R(1, 3), R(4, 3), R(-2, 3)))

# 4. Gegenprobe zu Dok. 346: Ladungen
Q = {'nu_L': R(1, 2) + lv*s[yL], 'e_L': -R(1, 2) + lv*s[yL], 'e_R': lv*s[ye],
     'u_L': R(1, 2) + lv*yQ, 'd_L': -R(1, 2) + lv*yQ, 'u_R': lv*s[yu], 'd_R': lv*s[yd]}
Q = {k: sp.simplify(v) for k, v in Q.items()}
check("Q(e_L) = Q(e_R) = -1", Q['e_L'] == -1 and Q['e_R'] == -1)
check("Q(u_L) = Q(u_R) = 2/3, Q(d_L) = Q(d_R) = -1/3",
      Q['u_L'] == R(2, 3) and Q['u_R'] == R(2, 3) and Q['d_L'] == R(-1, 3) and Q['d_R'] == R(-1, 3))
check("alle Ladungen in {0, +-1/3, +-2/3, +-1} (Dok. 346, Satz C)",
      all(v in [0, R(1, 3), -R(1, 3), R(2, 3), -R(2, 3), 1, -1] for v in Q.values()))
check("kein neutrales farbiges Fermion (Dok. 346, Satz B)", Q['u_L'] != 0 and Q['d_L'] != 0)
check("geladenes Lepton geladen (O_4, Dok. 346)", Q['e_L'] != 0)

# 5. Wicklungszahl n4 = 3Y (Dok. 321: 3Y ganzzahlig) und Farbklasse
n4 = {k: 3*v for k, v in Y.items()}
check("n4 ganzzahlig fuer alle Felder", all(v.is_integer for v in n4.values()))
check("n4 = -3 fuer das Leptondublett", n4['L'] == -3)
check("n4 mod 3 = 0 fuer Farbsinguletts (L, e_R)", n4['L'] % 3 == 0 and n4['e_R'] % 3 == 0)
check("n4 mod 3 = 1 fuer Farbtripletts (Q, u_R, d_R)", all(n4[k] % 3 == 1 for k in ('Q', 'u_R', 'd_R')))
feld = {'u_L': 'Q', 'd_L': 'Q', 'u_R': 'u_R', 'd_R': 'd_R', 'nu_L': 'L', 'e_L': 'L', 'e_R': 'e_R'}
check("n4 = -3Q (mod 3) fuer alle Felder; 3Q = Spur mal Stufe (Dok. 346, 423)",
      all((n4[f] + 3*Q[k]) % 3 == 0 for k, f in feld.items()))

# 5b. Higgs-Dublett aus Yukawa-Invarianz: y_H = yQ - yd = yu - yQ = yL - ye
yH = [sp.simplify(x) for x in (yQ - s[yd], s[yu] - yQ, s[yL] - s[ye])]
check("Yukawa-Terme verlangen dasselbe y_H (Down, Up, Lepton)", yH[0] == yH[1] == yH[2])
YH = sp.simplify(2*lv*yH[0])
check("Y(Higgs-Dublett) = +1, neutrale Komponente Q = -1/2 + Y/2 = 0", YH == 1 and -R(1, 2) + YH/2 == 0)

# 6. Antiteilchen (Negation, gleicher Rest mod 13) tragen -Y
check("Antineutrino: Y = +1, Q = 0", -Y['L'] == 1 and -Q['nu_L'] == 0)

# 7. Mit nu_R: eine Ein-Parameter-Familie (B-L); Neutralitaet von nu_R fixiert sie
solR = sp.solve(anomalien(True), [yu, yd, yL, ye], dict=True)
sR = [x for x in solR if sp.simplify(x[yu] - (4*yQ + yn)) == 0][0]
check("mit nu_R: Familie yu=4yQ+yn, yd=-2yQ-yn, ye=-6yQ-yn", sp.simplify(sR[yd] + 2*yQ + yn) == 0 and sp.simplify(sR[ye] + 6*yQ + yn) == 0)
check("Q(nu_R) = lam*yn = 0 erzwingt yn = 0 -> eindeutig wie ohne nu_R",
      all(sp.simplify(sR[k].subs(yn, 0) - s[k]) == 0 for k in (yu, yd, yL, ye)))

print(f"\n{ok}/{n} Assertionen bestanden")
assert ok == n
