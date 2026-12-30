#!/usr/bin/env python3
# pruef_424_zeitfeld_moden.py
# Ist das Higgs eine zweite, eigene Schwingung desselben Zeitfelds?
# Pruefrechnungen (30. Dez. 2026). Ein Prozess, wenige Sekunden, braucht sympy.
# Aufruf: python3 2/python/Dok424_Skripte/pruef_424_zeitfeld_moden.py
import math, itertools, sys
from fractions import Fraction as Fr
import sympy as sp

ok = 0; n_tests = 0
def check(name, cond, info=""):
    global ok, n_tests
    n_tests += 1; ok += bool(cond)
    print(("  ok   " if cond else "  FEHLER ") + name + (("   [" + info + "]") if info else ""))

def rel(a, b): return a / b - 1.0

# ---------------------------------------------------------------- Eingaben
# gesetzt in SI: hbar, c (exakt). gemessen: G (CODATA 2022), v aus G_F, m_H, m_e (PDG 2024/CODATA 2022)
hbar = 1.054571817e-34; c = 299792458.0; G = 6.67430e-11
GeV = 1.602176634e-10                      # J
v_GeV = 246.21965; mH_GeV = 125.20; me_GeV = 0.51099895e-3
EP_J = math.sqrt(hbar * c**5 / G); EP_GeV = EP_J / GeV
lP = math.sqrt(hbar * G / c**3)
xi = 4 / 30000; f = 1 / xi
K = 74 / 75

print("A. Zwei Steifigkeiten (SI, Einheit Newton)")
# Dimensionsrechnung: Exponenten von (kg, m, s)
def dim(**k): return (k.get('kg', 0), k.get('m', 0), k.get('s', 0))
def mul(a, b, pa=1, pb=1): return tuple(pa * x + pb * y for x, y in zip(a, b))
d_c = dim(m=1, s=-1); d_G = dim(kg=-1, m=3, s=-2); d_hbar = dim(kg=1, m=2, s=-1)
d_J = dim(kg=1, m=2, s=-2); d_N = dim(kg=1, m=1, s=-2)
d_KT = mul(mul(d_c, d_c, 4, 0), d_G, 1, -1)              # c^4/G
d_KH = mul(d_J, mul(d_hbar, d_c), 2, -1)                 # v^2/(hbar c)
check("Einheit c^4/(4 pi G) ist Newton", d_KT == d_N, str(d_KT))
check("Einheit v^2/(hbar c) ist Newton", d_KH == d_N, str(d_KH))
KT = c**4 / (4 * math.pi * G); KH = (v_GeV * GeV)**2 / (hbar * c)
R_mess = KT / KH
check("K_T = 9,6e42 N, K_H = 4,9e10 N", abs(KT / 9.63e42 - 1) < 5e-3 and abs(KH / 4.92e10 - 1) < 5e-3,
      "%.4g N, %.4g N" % (KT, KH))
check("gemessenes Haerteverhaeltnis 1,96e32", abs(R_mess / 1.957e32 - 1) < 2e-3, "%.4g" % R_mess)
check("dasselbe natuerlich: E_P^2/(4 pi v^2)", abs(rel(EP_GeV**2 / (4 * math.pi * v_GeV**2), R_mess)) < 1e-12)
fT = EP_GeV / (2 * math.sqrt(math.pi))
check("Dok. 019: v/f_T = 7,1e-17; Quadrat ist der Kehrwert", abs(v_GeV / fT / 7.1e-17 - 1) < 1e-2
      and abs(rel((fT / v_GeV)**2, R_mess)) < 1e-12, "%.3g" % (v_GeV / fT))

print("B. Folgt das Verhaeltnis aus den Korpusformeln fuer G und v?")
X, N = sp.symbols('xi N', positive=True)
voEP = 2 / (sp.pi * N)                                    # Dok. 149/427: v/E_P = 1/((pi/2) N)
R_sym = sp.simplify(1 / (4 * sp.pi * voEP**2))
check("v/E_P = 1/((pi/2)N)  =>  K_T/K_H = pi N^2/16 (Identitaet)", sp.simplify(R_sym - sp.pi * N**2 / 16) == 0)
R10 = float(R_sym.subs(N, 10 * f**4)); Rpi = float(R_sym.subs(N, math.pi**2 * f**4))
check("N = 10 f^4: 25 pi/(4 xi^8) = 1,966e32, +0,46 % (= 2 x 0,23 %)",
      abs(rel(R10, 25 * math.pi / (4 * xi**8))) < 1e-12 and abs(rel(R10, R_mess) - 0.0046) < 3e-4,
      "%.4g, %+.2f %%" % (R10, 100 * rel(R10, R_mess)))
check("N = pi^2 f^4: pi^5/(16 xi^8) = 1,915e32, -2,2 %", abs(rel(Rpi, R_mess) + 0.0215) < 1e-3,
      "%.4g, %+.2f %%" % (Rpi, 100 * rel(Rpi, R_mess)))
# Dok. 045: G = 64/(9 pi^6) xi^11 hbar c/m_e^2  (Leiter m_e = (4/3) xi^(3/2) v, N = pi^2)
me_kg = me_GeV * GeV / c**2
G045 = 64 / (9 * math.pi**6) * xi**11 * hbar * c / me_kg**2
check("Dok. 045: G = 6,672e-11 (Anker m_e)", abs(G045 / 6.672e-11 - 1) < 3e-4, "%.4e" % G045)
# dieselbe Beziehung: (m_e/m_P)^2 aus Dok. 045 und Leiter  =>  v/E_P = 2 xi^4/pi^3
me_o_mP = sp.sqrt(sp.Rational(64, 9) / sp.pi**6 * X**11)
v_o_EP = sp.simplify(me_o_mP / (sp.Rational(4, 3) * X**sp.Rational(3, 2)))
check("G-Formel (045) + Leiter ergeben genau v/E_P = 2 xi^4/pi^3 (zirkulaer)", sp.simplify(v_o_EP - 2 * X**4 / sp.pi**3) == 0)
# zweiter Weg Dok. 431: G m_e^2/(hbar c) = 54 xi^12/K^2
ratio431 = G * me_kg**2 / (hbar * c) / (54 * xi**12 / K**2)
check("Dok. 431: G m_e^2/(hbar c) = 54 xi^12/K^2 auf 0,04 %", abs(ratio431 - 1) < 6e-4, "%+.3f %%" % (100 * (ratio431 - 1)))
R431 = 2 * K**2 / (243 * math.pi * xi**9)
check("431 + Leiter: K_T/K_H = 2K^2/(243 pi xi^9) = 1,915e32, -2,2 % (Exponent 9 statt 8)",
      abs(rel(R431, R_mess) + 0.0215) < 2e-3, "%.4g, %+.2f %%" % (R431, 100 * rel(R431, R_mess)))

print("C. Kontrolle: wie viele gleich einfache Formeln treffen ebenso gut?")
target = v_GeV / EP_GeV
tol = abs(rel(xi**4 / (5 * math.pi), target))
check("xi^4/(5 pi) trifft v/E_P auf -0,23 %", abs(rel(xi**4 / (5 * math.pi), target) + 0.0023) < 2e-4,
      "%+.3f %%" % (100 * rel(xi**4 / (5 * math.pi), target)))
def klasse(avals, ks, ps):
    forms = sorted({(float(a) * math.pi**k * xi**float(p)) for a in avals for k in ks for p in ps})
    hits = sum(1 for x in forms if abs(rel(x, target)) <= tol * 1.0000001)
    # Wahrscheinlichkeit, dass ein log-gleichverteiltes Ziel im Bereich der Formeln ebenso gut getroffen wird
    lo, hi = math.log(forms[0]), math.log(forms[-1])
    iv = sorted((math.log(x) - tol, math.log(x) + tol) for x in forms)
    cov = 0.0; cur_lo, cur_hi = iv[0]
    for a, b in iv[1:]:
        if a > cur_hi: cov += cur_hi - cur_lo; cur_lo, cur_hi = a, b
        else: cur_hi = max(cur_hi, b)
    cov += cur_hi - cur_lo
    return len({(a, k, p) for a in avals for k in ks for p in ps}), hits, cov / (hi - lo + 2 * tol)
a1 = [Fr(i) for i in range(1, 11)] + [Fr(1, i) for i in range(2, 11)]
n1, h1, p1 = klasse(a1, (-1, 0, 1), range(1, 8))
check("einfachste Bauart: 399 Formeln, 1 Treffer, Zufall rund 2 %", n1 == 399 and h1 == 1 and 0.01 < p1 < 0.04,
      "%d Formeln, %d Treffer, %.1f %%" % (n1, h1, 100 * p1))
ps2 = sorted({Fr(i, 6) for i in range(6, 43) if Fr(i, 6).denominator in (1, 2, 3)})
a2 = sorted({Fr(i, j) for i in range(1, 11) for j in range(1, 11)})
n2, h2, p2 = klasse(a2, range(-3, 4), ps2)
check("Bauart der Massenleiter: Zufall ueber 50 %, mehr als ein Treffer", p2 > 0.5 and h2 >= 2,
      "%d Formeln, %d Treffer, %.0f %%" % (n2, h2, 100 * p2))
check("Gegenbeispiel (5/4) xi^(13/3) trifft besser (0,08 %)", abs(rel(1.25 * xi**(13 / 3), target)) < 1e-3,
      "%+.3f %%" % (100 * rel(1.25 * xi**(13 / 3), target)))

print("D. Skala: Torusmoden")
E1 = 2 * math.pi * xi * EP_GeV
check("erste Welle 2 pi xi E_P = 1,0e16 GeV", abs(E1 / 1.02e16 - 1) < 1e-2, "%.3g GeV" % E1)
check("das ist 8e13-mal m_H: keine Welle des Traegers bei 125 GeV", 7e13 < E1 / mH_GeV < 9e13, "%.2g" % (E1 / mH_GeV))
LT = lP / xi; L_need = 2 * math.pi * hbar * c / (mH_GeV * GeV)
check("L_T = 1,2e-31 m; noetig waeren 9,9e-18 m", abs(LT / 1.212e-31 - 1) < 1e-2 and abs(L_need / 9.9e-18 - 1) < 1e-2,
      "%.3g m, %.3g m" % (LT, L_need))
check("kurzreichweitige Mode aus Dok. 019: m_T = E_P/xi = 9,2e22 GeV", abs(EP_GeV / xi / 9.16e22 - 1) < 1e-2)
E0 = 7.398e-3
check("Sektor mit Basismasse E_0: m_T = E_0/xi = 55,5 GeV, nicht 125", abs(E0 / xi - 55.5) < 0.1 and abs(E0 / xi - mH_GeV) > 60)
check("v L_T = 1,5e-13 (Dok. 427)", abs(v_GeV / (xi * EP_GeV) / 1.5e-13 - 1) < 2e-2, "%.3g" % (v_GeV / (xi * EP_GeV)))
mH_kette = 8 * math.sqrt(math.pi) / 5 * xi**4.5 * EP_GeV
check("Kette: m_H = (8 sqrt(pi)/5) xi^(9/2) E_P = 126,4 GeV (+0,9 %), zwei gesetzte Formeln",
      abs(rel(mH_kette, mH_GeV) - 0.0093) < 2e-3, "%.1f GeV" % mH_kette)

print("E. Zerlegung: zwei gemeinsame Anteile sind noetig")
# Zeilen: Aenderung von ln m bei (sigma = alles gemeinsam), (chi = Laenge |n| gegen den Rest)
# Spalten: Elektron, Top, W, Z, Proton, Gluonsystem (Glueball)
fN = 0.308
Mcoup = sp.Matrix([[1, 1, 1, 1, 1, 1],
                   [1, 1, 1, 1, sp.Rational(308, 1000), sp.Rational(2, 9)]])
check("Kopplungsmatrix hat Rang 2: ein einziges gemeinsames Feld genuegt nicht", Mcoup.rank() == 2)
check("Higgs um 1 %: Proton/Elektron aendert sich um -0,69 %; Schwerkraft: 0", abs((fN - 1) + 0.692) < 1e-9)
# vier Teile = eine Laenge + drei Verhaeltnisse; Eichteil
g, gp, vv, h = sp.symbols('g gp v h', positive=True)
s = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
Hd = sp.Matrix([0, (vv + h) / sp.sqrt(2)])
gens = [g * s[0] / 2, g * s[1] / 2, g * s[2] / 2, gp * sp.eye(2) / 2]
M2 = sp.Matrix(4, 4, lambda i, j: sp.simplify(((gens[i] * Hd).H * (gens[j] * Hd) + (gens[j] * Hd).H * (gens[i] * Hd))[0]))
ev = M2.subs(h, 0).eigenvals()
check("Paar (4 Teile): genau eine Drehung bleibt masselos (Licht), drei werden schwer",
      sum(m for e, m in ev.items() if sp.simplify(e) == 0) == 1)
MW2 = M2[0, 0]; MZ2 = sp.simplify(M2[2, 2] + M2[3, 3])
check("M_W^2 = g^2 (v+h)^2/4, M_Z^2 = (g^2+g'^2)(v+h)^2/4", sp.simplify(MW2 - g**2 * (vv + h)**2 / 4) == 0
      and sp.simplify(MZ2 - (g**2 + gp**2) * (vv + h)**2 / 4) == 0)
kV = sp.simplify(sp.diff(MW2, h).subs(h, 0) / (2 * MW2.subs(h, 0) / vv))
k2V = sp.simplify(sp.diff(MW2, h, 2).subs(h, 0) / (2 * MW2.subs(h, 0) / vv**2))
check("Laenge schwingt: kappa_V = 1 und kappa_2V = 1", kV == 1 and k2V == 1)
sg = sp.symbols('sigma')
MWe = g**2 * vv**2 * sp.exp(2 * sg) / 4      # ln m schwingt, sigma = h/v
k2Ve = sp.simplify(sp.diff(MWe, sg, 2).subs(sg, 0) / (2 * MWe.subs(sg, 0)))
check("Logarithmus schwingt: kappa_2V = 2 (gemessen 0,73 bis 1,3)", k2Ve == 2 and not (0.73 < 2 < 1.3))
# Dreiheit allein: Leiter aus drei (reelles Triplett, Y=0), Vakuum im mittleren Glied
T1 = sp.Matrix([[0, 0, 0], [0, 0, -sp.I], [0, sp.I, 0]]); T2 = sp.Matrix([[0, 0, sp.I], [0, 0, 0], [-sp.I, 0, 0]])
T3 = sp.Matrix([[0, -sp.I, 0], [sp.I, 0, 0], [0, 0, 0]])
vev3 = sp.Matrix([0, 0, vv])
m3 = [sp.simplify(((T * vev3).H * (T * vev3))[0]) for T in (T1, T2, T3)]
check("Leiter aus drei statt Paar: W schwer, Z masselos -> falsch (Dok. 432)", m3[0] != 0 and m3[1] != 0 and m3[2] == 0)
check("Zahl der Richtungen 2(p-1): p=3 gibt 4, p=2 gibt 2, p=5 gibt 8 (Dok. 431)",
      [2 * (p - 1) for p in (2, 3, 5)] == [2, 4, 8])

print("F. Gemeinsamer Anteil ohne eigenes Teilchen (nur Verhaeltnisse)")
t = sp.symbols('t'); Om = sp.Function('Omega')(t); ch = sp.Function('chi')(t)
# konform flache Metrik g = Omega^2 delta (4 Dim.), R = -6 Omega''/Omega^3 ; sqrt(g) = Omega^4
def Lagr(xi_nm):
    chi_ = ch / Om
    return sp.Rational(1, 2) * Om**2 * sp.diff(chi_, t)**2 + sp.Rational(1, 2) * xi_nm * (-6 * sp.diff(Om, t, 2) / Om**3) * Om**4 * chi_**2
def is_total_derivative(expr):
    # Euler-Operator nach chi und nach Omega muss verschwinden
    e1 = sp.simplify(sp.diff(expr, ch) - sp.diff(sp.diff(expr, sp.diff(ch, t)), t))
    e2 = sp.simplify(sp.diff(expr, Om) - sp.diff(sp.diff(expr, sp.diff(Om, t)), t) + sp.diff(sp.diff(expr, sp.diff(Om, t, 2)), t, 2))
    return e1 == 0 and e2 == 0
free = sp.Rational(1, 2) * sp.diff(ch, t)**2
check("Kopplung 1/6: gemeinsames Verstellen (Omega) faellt ganz heraus", is_total_derivative(sp.expand(Lagr(sp.Rational(1, 6)) - free)))
check("Kopplung 0 (Dok. 430, 'dieselbe Metrik'): faellt nicht heraus", not is_total_derivative(sp.expand(Lagr(0) - free)))
Mred = EP_GeV / math.sqrt(8 * math.pi)
mix1 = math.sqrt(6) * v_GeV / Mred
check("Mischung je Einheit der Kopplung: 2,5e-16; mit 1/6: 4e-17", abs(mix1 / 2.48e-16 - 1) < 1e-2 and abs(mix1 / 6 / 4.1e-17 - 1) < 2e-2,
      "%.3g, %.3g" % (mix1, mix1 / 6))
check("Schranke 2,6e15 liegt 16 Groessenordnungen ueber 1/6", 2.6e15 / (1 / 6) > 1e16)

print("G. Was sich pruefen laesst: Form der Feder")
sv, m = sp.symbols('s m', positive=True)
V_feder = sp.Rational(1, 2) * m**2 * (sv - vv)**2                    # Laenge an einer Feder, linear + quadratisch in |n|
lam = m**2 / (2 * vv**2)
V_sm = lam / 4 * (sv**2 - vv**2)**2                                   # uebliche Form, Polynom in |n|^2
for nm, V in (("Feder", V_feder), ("ueblich", V_sm)):
    assert sp.simplify(sp.diff(V, sv).subs(sv, vv)) == 0 and sp.simplify(sp.diff(V, sv, 2).subs(sv, vv) - m**2) == 0
k3_f = sp.simplify(sp.diff(V_feder, sv, 3).subs(sv, vv) / (3 * m**2 / vv))
k3_s = sp.simplify(sp.diff(V_sm, sv, 3).subs(sv, vv) / (3 * m**2 / vv))
check("beide Formen: Minimum bei v, Masse m_H; Selbstkopplung kappa_lambda = 0 (Feder) gegen 1 (ueblich)", k3_f == 0 and k3_s == 1)
check("Feder: Glied linear in |n| mit Beiwert m_H^2 v (Satz 5, Dok. 427: nur linear gibt xi^4)",
      sp.simplify(sp.expand(V_feder).coeff(sv, 1) + m**2 * vv) == 0)
check("kappa_lambda = 0 ist heute erlaubt (-0,71 bis 6,1)", -0.71 < 0 < 6.1)
check("HL-LHC erwartet -26/+29 %: 0 gegen 1 mehr als 3 Messfehler", 1 / 0.29 > 3)
lam_xi = 32 * math.pi**3 * xi; lam_tree = mH_GeV**2 / (2 * v_GeV**2)
check("Higgs-Weg genau genommen: lambda = 32 pi^3 xi = 0,1323, kappa_lambda = 1,023",
      abs(lam_xi - 0.1323) < 1e-4 and abs(lam_xi / lam_tree - 1.0234) < 1e-3, "%.4f, %.4f" % (lam_xi, lam_xi / lam_tree))
check("Higgs-Weg unveraendert: xi_EFT = (m_H/v)^2/(4 pi)^3 = 1,303e-4 (-2,3 %)",
      abs((mH_GeV / v_GeV)**2 / (4 * math.pi)**3 / 1.303e-4 - 1) < 1e-3
      and abs(rel((mH_GeV / v_GeV)**2 / (4 * math.pi)**3, xi) + 0.023) < 2e-3)
check("naechste weitere Mode der Richtung: erste Welle, 1e16 GeV, 12 Groessenordnungen ueber dem LHC", E1 / 1.36e4 > 1e11)

print("\nErgebnis: %d/%d" % (ok, n_tests))
sys.exit(0 if ok == n_tests else 1)
