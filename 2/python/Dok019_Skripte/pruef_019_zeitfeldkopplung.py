#!/usr/bin/env python3
"""Pruefskript zu Dok. 019: Kopplung des Zeitfelds an die Materie (gilt auch fuer Dok. 180, 354, 201, 202, 205, 246).
1 Dimensionen, 2 Normierung aus der Wirkung von Dok. 410 und xi = 2 sqrt(G) m0, 3 Grundmasse m0, 4 Feldgleichung und Newton,
5 Austausch und gleiches Fallen, 6 Vergleich mit der Higgs-Kopplung, 7 Schleifenbeitrag zu a_l, 8 kurze Form eps (d dm)^2.
Benoetigt sympy und mpmath. Messwerte (PDG 2024, CODATA 2022) dienen nur dem Vergleich. hbar = c = 1."""
import sympy as sp
from mpmath import mp, mpf, quad, log
mp.dps = 40
n_ok = n_all = 0
def check(name, ok):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok)
    print(("OK   " if ok else "FEHL ") + name)
nah = lambda a, b, tol=1e-9: abs(float(a)/float(b)-1) < tol

xi = mpf(4)/30000
mP, lP, GeV_kg = mpf('1.220890e19'), mpf('1.616255e-35'), mpf('1.78266192e-27')   # GeV, m, kg je GeV
me, mmu, mtau = mpf('0.51099895069e-3'), mpf('0.1056583755'), mpf('1.77693')      # GeV
G = 1/mP**2; m0 = xi*mP/2; pi = mp.pi
L = dict(e=me, mu=mmu, tau=mtau)

print("--- 1 Dimensionen (Potenzen von E)")
psi2, dm, m, d, T = 3, 1, 1, 1, -1                                                # Psi-quer Psi, Delta m, Masse, Ableitung, Eigenzeit
check("xi m Psi-quer Psi Delta m hat E^5", m+psi2+dm == 5)
check("xi (m/m0) Psi-quer Psi Delta m hat E^4", (m-m)+psi2+dm == 4)
check("(m0^2/xi^2) (d ln m)^2 hat E^4", 2*m+2*(d+0) == 4)
check("1/2 (d Delta m)^2 und 1/2 m_T^2 Delta m^2 haben E^4", 2*(d+dm) == 4 and 2*m+2*dm == 4)
check("eps (d dm)^2 mit eps = xi m^2: E^6 mit dm als Masse, E^4 mit dm als Verhaeltnis dm/m", 2*m+2*(d+dm) == 6 and 2*m+2*(d+0) == 4)

print("--- 2 Normierung")
x, M0, Gs, ml, r, GM, s = sp.symbols('xi m0 G m_l r GM sigma', positive=True)
Gxi = x**2/(4*M0**2)                                                              # aus xi = 2 sqrt(G) m0
check("xi = 2 sqrt(G) m0 loest sich nach G = xi^2/(4 m0^2) auf", sp.simplify(2*sp.sqrt(Gxi)*M0-x) == 0)
check("1/(8 pi G) = m0^2/(2 pi xi^2)", sp.simplify(1/(8*sp.pi*Gxi)-M0**2/(2*sp.pi*x**2)) == 0)
a = sp.sqrt(4*sp.pi*Gxi)                                                          # sigma = a * Feld, damit der Vorfaktor 1/2 wird
check("ln m = -sqrt(pi) xi Delta m/m0 macht aus (1/(8 pi G))(d ln m)^2 genau 1/2 (d Delta m)^2",
      sp.simplify(a-sp.sqrt(sp.pi)*x/M0) == 0 and sp.simplify(a**2/(8*sp.pi*Gxi)-sp.Rational(1,2)) == 0)
g = ml*a
check("Kopplung g = sqrt(pi) xi m_l/m0 = sqrt(4 pi G) m_l", sp.simplify(g-sp.sqrt(sp.pi)*x*ml/M0) == 0 and sp.simplify(g**2-4*sp.pi*Gxi*ml**2) == 0)
check("g^2/(4 pi) = G m_l^2 = (xi^2/4)(m_l/m0)^2", sp.simplify(g**2/(4*sp.pi)-x**2/4*(ml/M0)**2) == 0)
b = sp.sqrt(8*sp.pi*Gxi/(2*sp.pi))
check("mit der Normierung (1/(2 pi))(d Delta m)^2 ist die Kopplung genau xi m_l/m0", sp.simplify(ml*b-x*ml/M0) == 0)
check("mit der Normierung (1/(8 pi))(d Delta m)^2 ist sie sqrt(G) m_l = xi m_l/(2 m0)", sp.simplify(ml*sp.sqrt(Gxi)-x*ml/(2*M0)) == 0)

print("--- 3 Grundmasse m0 = xi m_P/2")
print(f"     m0 = {float(m0):.4e} GeV = {float(m0*GeV_kg):.3e} kg")
check("m0 = 8,14e14 GeV = 1,45e-12 kg", f"{float(m0):.2e}" == "8.14e+14" and f"{float(m0*GeV_kg):.2e}" == "1.45e-12")
check("Schwarzschild-Laenge 2 G m0 = xi l_P = L0", nah(2*G*m0, xi/mP))
check("reduzierte Compton-Laenge 1/m0 = 2 l_P/xi", nah(1/m0, 2/(xi*mP)))
check("Staerke der Schwerkraft fuer die Grundmasse: G m0^2 = xi^2/4 = 4,44e-9", nah(G*m0**2, xi**2/4) and f"{float(xi**2/4):.2e}" == "4.44e-09")
xil = {k: 2*v/mP for k, v in L.items()}
check("Kopplung = sqrt(pi) mal eigenes xi_l = 2 m_l/m_P (Dok. 045)", all(nah(mp.sqrt(pi)*xi*v/m0, mp.sqrt(pi)*xil[k]) for k, v in L.items()))
gl = {k: mp.sqrt(pi)*xi*v/m0 for k, v in L.items()}
print("     g: " + ", ".join(f"{k} {float(v):.3e}" for k, v in gl.items()))
check("g: e 1,48e-22, mu 3,07e-20, tau 5,16e-19", [f"{float(gl[k]):.2e}" for k in L] == ["1.48e-22", "3.07e-20", "5.16e-19"])

print("--- 4 Feldgleichung")
t = sp.Function('t')(r)                                                           # t = ln m(r), statisch
Lag = -(1/(8*sp.pi*Gs))*sp.diff(t, r)**2*4*sp.pi*r**2 - sp.Function('rho')(r)*sp.exp(t)*4*sp.pi*r**2
el = sp.diff(Lag, t)-sp.diff(sp.diff(Lag, sp.diff(t, r)), r)
soll = (sp.diff(r**2*sp.diff(t, r), r)/r**2 - 4*sp.pi*Gs*sp.Function('rho')(r)*sp.exp(t))*r**2/Gs
check("aus der Wirkung folgt Laplace ln m = 4 pi G rho e^(ln m)", sp.simplify(el-soll) == 0)
u = sp.symbols('u', positive=True)                                                # u = G M/r
lap = lambda f: sp.simplify(sp.diff(r**2*sp.diff(f, r), r)/r**2)
check("aussen: ln m = -GM/r loest Laplace ln m = 0, die Quelle ist 4 pi G M", lap(-GM/r) == 0 and sp.simplify(4*sp.pi*r**2*sp.diff(-GM/r, r)-4*sp.pi*GM) == 0)
check("die lineare Form Laplace m = 4 pi G rho m wird aussen von m = 1-GM/r geloest", lap(1-GM/r) == 0)
g00 = lambda f: sp.series(f**2, u, 0, 3).removeO()
be = lambda f: g00(f).coeff(u, 2)/2                                               # g00 = 1-2u+2 beta u^2
check("m = exp(-GM/r) gibt beta = 1, die lineare Form beta = 1/2; die erste Ordnung ist gleich",
      be(sp.exp(-u)) == 1 and be(1-u) == sp.Rational(1,2) and g00(sp.exp(-u)).coeff(u, 1) == g00(1-u).coeff(u, 1) == -2)
check("T = 1/m: (d ln T)^2 = (d ln m)^2, Zeit und Masse tragen dasselbe Feld", sp.simplify(sp.diff(sp.log(sp.exp(-t)), r)**2-sp.diff(t, r)**2) == 0)
check("im ersten Glied: T = T0 (1 + GM/r)", sp.series(sp.exp(u), u, 0, 2).removeO() == 1+u)

print("--- 5 Austausch und Fallen")
m1, m2 = sp.symbols('m1 m2', positive=True)
V = -(a*m1)*(a*m2)/(4*sp.pi*r)
check("das masselose Feld gibt V = -g1 g2/(4 pi r) = -G m1 m2/r (Newton)", sp.simplify(V+Gxi*m1*m2/r) == 0)
check("Beschleunigung haengt nicht von der Masse des fallenden Koerpers ab", sp.diff(sp.simplify(sp.diff(V, r)/m1), m1) == 0)
Vg = -(sp.sqrt(sp.pi)*x)**2/(4*sp.pi*r)                                           # m0 = m_l: gleiche Kopplung fuer alle
check("mit m0 = m_l (gleiche Kopplung fuer alle) faellt jeder Koerper anders: a ~ 1/m", sp.diff(sp.simplify(sp.diff(Vg, r)/m1), m1) != 0)
v12 = (xi**2/4)/(G*me**2)
print(f"     gleiche Kopplung sqrt(pi) xi, masselos: zwischen zwei Elektronen {float(v12):.1e}-mal so stark wie die Schwerkraft")
check("und die Kraft zwischen zwei Elektronen waere (m0/m_e)^2 = 2,5e36-mal zu stark", f"{float(v12):.1e}" == "2.5e+36" and nah(v12, (m0/me)**2))
mT = mP/xi
check("mit m_T = m_P/xi reicht das Feld nur 1/m_T = xi l_P = L0 = 2,155e-39 m weit", nah(xi/mP*mP*lP, xi*lP) and f"{float(xi*lP):.3e}" == "2.155e-39" and nah(1/mT, xi/mP))

print("--- 6 Higgs-Kopplung zum Vergleich")
v = mpf('246.22'); fT = m0/(mp.sqrt(pi)*xi)
print(f"     m0/(sqrt(pi) xi) = {float(fT):.3e} GeV, v = 246,22 GeV, Verhaeltnis {float(v/fT):.3e}")
check("Zeitfeld: g = m_l/f mit f = m0/(sqrt(pi) xi) = m_P/(2 sqrt(pi)) = 3,44e18 GeV", nah(fT, mP/(2*mp.sqrt(pi))) and f"{float(fT):.2e}" == "3.44e+18")
check("Higgs: m_l/v; das Verhaeltnis v/f = 7,15e-17 ist fuer alle Leptonen gleich", all(nah(gl[k]/(L[k]/v), v/fT) for k in L) and f"{float(v/fT):.2e}" == "7.15e-17")

print("--- 7 Schleifenbeitrag")
def I(m, M):                                                                      # Standardform fuer einen skalaren Mediator
    R = (M/m)**2
    f = lambda y: (1-y)**2*(1+y)/((1-y)**2+R*y)
    return quad(f, [0, 1/R, 10/R, 1000/R, mpf('1e-20'), mpf('1e-10'), mpf('0.1'), 1]) if R > 1e6 else quad(f, [0, 0.1, 1])
check("masseloses Feld: Integral = 3/2", nah(quad(lambda y: 1+y, [0, 1]), 1.5))
J = lambda m, M: (m/M)**2*(log((M/m)**2)-mpf(7)/6)
check("schweres Feld: Integral -> (m/M)^2 (ln(M^2/m^2) - 7/6); fuer M/m = 1000: 12,65e-6", nah(I(mpf(1), mpf(1000)), J(mpf(1), mpf(1000)), 1e-3) and f"{float(I(mpf(1), mpf(1000))*1e6):.2f}" == "12.65")
grund = {k: 3*gl[k]**2/(16*pi**2) for k in L}
check("Grundmode: 3 g^2/(16 pi^2) = 3 G m_l^2/(4 pi) = (3 xi^2/(16 pi))(m_l/m0)^2", all(nah(grund[k], 3*G*v_**2/(4*pi)) and nah(grund[k], 3*xi**2/(16*pi)*(v_/m0)**2) for k, v_ in L.items()))
C = 3*G/(4*pi)
print(f"     C = 3 G/(4 pi) = {float(C):.3e} GeV^-2; " + ", ".join(f"{k} {float(w):.3e}" for k, w in grund.items()))
check("C = 1,60e-39 GeV^-2; e 4,18e-46, mu 1,79e-41, tau 5,06e-39", f"{float(C):.2e}" == "1.60e-39" and [f"{float(grund[k]):.2e}" for k in L] == ["4.18e-46", "1.79e-41", "5.06e-39"])
check("Verhaeltnisse genau quadratisch: e/mu 2,34e-5, tau/mu 283", f"{float(grund['e']/grund['mu']):.2e}" == "2.34e-05" and round(float(grund['tau']/grund['mu'])) == 283)
al = 1/mpf('137.035999')
check("gegen den Schwinger-Term alpha/(2 pi): Verhaeltnis (3/2) alpha_G/alpha", all(nah(grund[k]/(al/(2*pi)), mpf(3)/2*G*v_**2/al) for k, v_ in L.items()))
print(f"     zum Vergleich alle Gravitonen (Berends, Gastmans 1975): 7 G m^2/(4 pi)")
schwer = {k: gl[k]**2/(8*pi**2)*J(v_, mT) for k, v_ in L.items()}
print("     Mode mit m_T = m_P/xi: " + ", ".join(f"{k} {float(w):.1e}" for k, w in schwer.items()))
check("Mode mit m_T: (xi^2/(2 pi))(m_l/m_P)^4 (ln - 7/6), rund 1e-96, 2e-87, 1e-82", all(nah(schwer[k], xi**2/(2*pi)*(v_/mP)**4*(log((mT/v_)**2)-mpf(7)/6)) for k, v_ in L.items()) and [f"{float(schwer[k]):.0e}" for k in L] == ["1e-96", "2e-87", "1e-82"])
ag = 3*xi**2/(16*pi)
print(f"     m0 = m_l und masselos: Delta a = 3 xi^2/(16 pi) = {float(ag):.2e} fuer jedes Lepton")
check("mit m0 = m_l ginge die Massenabhaengigkeit verloren; masselos waeren es 1,06e-9 fuer jedes Lepton", f"{float(ag):.2e}" == "1.06e-09")

print("--- 8 kurze Form")
y, eps, k_ = sp.symbols('y eps k', positive=True)
w = sp.Function('w')(y)
eul = lambda pre: sp.diff(sp.diff(pre*sp.diff(w, y)**2, sp.diff(w, y)), y)
check("eps (d dm)^2 gibt fuer jeden festen Vorfaktor dieselbe Gleichung d^2 dm = 0", sp.simplify(eul(eps)/eps-eul(k_)/k_) == 0)
check("xi m^2 (d (dm/m))^2 = xi (d dm)^2", sp.simplify(x*ml**2*sp.diff(w/ml, y)**2-x*sp.diff(w, y)**2) == 0)
check("dm/m = -dT/T aus T m = 1", sp.simplify(sp.diff(1/ml, ml)*ml/(1/ml)+1) == 0)

print("--- 9 aus xi allein (Dok. 045, N = pi^2)")
q = 8/(3*pi**3)*xi**mpf('5.5')
print(f"     m_e/m_P = {float(q):.4e} (gemessen {float(me/mP):.4e}), alpha_G(e) = {float(q*q):.4e} (gemessen {float((me/mP)**2):.4e})")
check("m_e/m_P = (8/(3 pi^3)) xi^(11/2) auf 0,01 %, G m_e^2 = 1,75e-45 auf 0,03 %", abs(q/(me/mP)-1) < 2e-4 and abs(q*q/(me/mP)**2-1) < 4e-4 and f"{float(q*q):.2e}" == "1.75e-45")

print(f"\n{n_ok}/{n_all} bestanden")
raise SystemExit(0 if n_ok == n_all else 1)
