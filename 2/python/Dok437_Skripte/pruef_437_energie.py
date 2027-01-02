#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dok. 437: Welche Energie haelt drei verschiedene Massen fest?

Prueft die Saetze zur Energie E = Summe F(A_j), die Energie mit der sechsten
Potenz, die tauschgleichen Formen und den Vergleich mit dem tiefsten Zustand.
Nur numpy, scipy und mpmath noetig.
"""
import numpy as np, mpmath as mp
from scipy.optimize import fsolve

ok = n = 0
def pruef(text, wahr):
    global ok, n
    n += 1; ok += bool(wahr)
    print(f"[{'OK' if wahr else 'FEHLER'}] {text}")

mp.mp.dps = 30
t = mp.mpf(2) / 9
werte = sorted(1 + mp.sqrt(2) * mp.cos(t + 2 * mp.pi * j / 3) for j in range(3))
a, b, c = werte
M0 = 313.85                                   # MeV, Dok. 422
print(f"a, b, c = {float(a):.6f}, {float(b):.6f}, {float(c):.6f}")

def proben(F):
    """Steigung und Kruemmung von F an den drei Stellen"""
    return [mp.diff(F, x) for x in werte], [mp.diff(F, x, 2) for x in werte]
def spur_det(f):
    return sum(f), f[0]*f[1] + f[1]*f[2] + f[2]*f[0]

print("\n1. Die sechste Potenz")
K = mp.cos(mp.mpf(2) / 3) / mp.sqrt(2)
P = lambda x: (x-1)**3 - mp.mpf(3)/2*(x-1) - K
F6 = lambda x: P(x)**2
d, f = proben(F6)
pruef("P hat genau die drei Werte als Nullstellen", max(abs(P(x)) for x in werte) < 1e-25)
pruef("F = P^2: F' an allen drei Stellen null", max(map(abs, d)) < 1e-12)
pruef("Kruemmungen 3,189; 1,887; 35,42, alle positiv",
      np.allclose([float(x) for x in f], [3.189, 1.887, 35.42], rtol=1e-3))
# Grundzustand: Summe null nur, wenn jeder Wert eine Nullstelle ist und der Mittelwert 1 ist
kombi = [(i, j, k) for i in range(3) for j in range(i, 3) for k in range(j, 3)
         if abs(werte[i] + werte[j] + werte[k] - 3) < 1e-9]
pruef("bei festem Mittelwert gibt nur a, b, c zusammen die Energie null", kombi == [(0, 1, 2)])
pruef("drei gleiche Werte 1, 1, 1 kosten dann 0,926", abs(3 * F6(mp.mpf(1)) - 0.9264) < 1e-4)
pruef("bei freiem Mittelwert sind a, a, a ebenso tief", 3 * F6(a) < 1e-25)

print("\n2. Bis zur fuenften Potenz nur cos 3 theta")
rng = np.random.default_rng(437)
def A(th, r=2**.5):
    return 1 + r * np.cos(th + 2 * np.pi * np.arange(3) / 3)
schlecht = 0
for _ in range(50):
    k = rng.normal(size=6)
    E = lambda th: np.polyval(k, A(th)).sum()
    m = (E(0) + E(np.pi/3)) / 2; h = (E(0) - E(np.pi/3)) / 2
    schlecht += any(abs(E(x) - m - h * np.cos(3*x)) > 1e-9 for x in (.1, .3, .7))
pruef("50 zufaellige Polynome fuenften Grades: E = const + k cos 3 theta", schlecht == 0)

print("\n3. Der Tausch A -> s/A, Energie G(u) mit u = A^2/s + s/A^2")
def sB(v):
    s, B = v
    g = [2*(x*x/s + s/(x*x) - B) * (x/s - s/x**3) for x in map(float, werte)]
    return [(g[0]-g[1]) / 1e3, (g[1]-g[2]) / 1e3]
s, B = fsolve(sB, [0.108, 66.2], xtol=1e-14)
print(f"   s = {s:.10f}, B = {B:.8f}, Bezugsmasse {s*M0:.2f} MeV")
pruef("s = 0,1080 und B = 66,17 machen F' an drei Stellen gleich",
      abs(s - 0.1080035) < 1e-6 and abs(B - 66.16767) < 1e-4)
pruef("das sind 33,9 MeV", abs(s * M0 - 33.90) < 0.01)
Ft = lambda x: (x*x/s + s/(x*x) - B)**2 / 2
pruef("F bleibt beim Tausch gleich", abs(Ft(mp.mpf('0.7')) - Ft(s / mp.mpf('0.7'))) < 1e-9)
d, f = proben(Ft)
S, D = spur_det(f)
pruef("F' = -604,6 an allen drei Stellen", all(abs(x + 604.618) < .01 for x in d))
pruef("Kruemmung beim Myon negativ, Summe und Determinante positiv", f[1] < 0 and S > 0 and D > 0)
pruef("das lineare Glied hat das andere Vorzeichen als das quadratische", -B < 0)

print("\n4. Dieselbe Form mit Bezugswert s = 1 (die Masse m0)")
u = lambda x: x*x + 1/(x*x)
U = [u(x) for x in werte]; U1 = [mp.diff(u, x) for x in werte]
def rand(grad):
    """Loesungsraum: Koeffizienten k=1..grad mit gleichem F' an drei Stellen"""
    R = [[k * U[i]**(k-1) * U1[i] - k * U[i+1]**(k-1) * U1[i+1] for k in range(1, grad+1)] for i in range(2)]
    return mp.matrix(R)
pruef("quadratisch: keine Loesung (Determinante ungleich null)", abs(mp.det(rand(2))) > 1e-3)
R = rand(3)
k3 = mp.matrix([R[0,1]*R[1,2]-R[0,2]*R[1,1], R[0,2]*R[1,0]-R[0,0]*R[1,2], R[0,0]*R[1,1]-R[0,1]*R[1,0]])
k3 = k3 / k3[2]
F3 = lambda x: sum(k3[i] * u(x)**(i+1) for i in range(3))
d, f = proben(F3); S, D = spur_det(f)
pruef("kubisch: Ruhelage, aber nicht stabil (Determinante negativ)",
      abs(d[0]-d[1]) < 1e-9*abs(d[0]) + 1e-6 and D < 0)
# quartisch: zweidimensionaler Loesungsraum, stabile Richtung suchen
R4 = np.array(rand(4).tolist(), dtype=float); sk = np.abs(R4).max(0); N = np.linalg.svd(R4/sk)[2][2:] / sk
fk = np.array([[float(mp.diff(lambda x: u(x)**k, y, 2)) for k in range(1, 5)] for y in werte])
gut = False
for w in np.linspace(0, 2*np.pi, 20001):
    g = fk @ (np.cos(w)*N[0]*sk.max() + np.sin(w)*N[1]*sk.max())
    if g.sum() > 0 and g[0]*g[1]+g[1]*g[2]+g[2]*g[0] > 1e-9 * (g**2).sum(): gut = True; break
pruef("quartisch: stabile Loesung vorhanden", gut)

print("\n5. Der tiefste Zustand bei festem Mittelwert, Tauschform")
Fn = lambda x: (x*x/s + s/(x*x) - B)**2 / 2
L = [float(x) for x in werte]
E0, EL = 3*Fn(1.), sum(map(Fn, L))
pruef("drei gleiche: 4839,5; Leptonen: 2061,7", abs(E0-4839.48) < .05 and abs(EL-2061.75) < .05)
g = np.linspace(.002, 2.996, 2500); X, Y = np.meshgrid(g, g); Z = 3 - X - Y
m = Z > .002; E = np.full(X.shape, np.inf); E[m] = Fn(X[m]) + Fn(Y[m]) + Fn(Z[m])
i = np.unravel_index(E.argmin(), E.shape); tief = np.sort([X[i], Y[i], Z[i]])
pruef("Suche auf dem ganzen Dreieck: tiefster Punkt nahe 0,040; 0,040; 2,919",
      np.allclose(tief, [.04047, .04047, 2.91906], atol=.003))
dF = lambda x: 2*(x*x/s + s/(x*x) - B) * (x/s - s/x**3)
def ruhe(v): return [dF(v[0]) - dF(3-v[0]-v[1]), dF(v[1]) - dF(3-v[0]-v[1])]
v = fsolve(ruhe, [.0404, .0405]); Et = Fn(v[0]) + Fn(v[1]) + Fn(3-v.sum())
pruef("seine Energie ist 81,2, also 25-mal tiefer", abs(Et - 81.19) < .05 and 25 < EL/Et < 26)
v = fsolve(ruhe, [.0404, .4033]); Es = Fn(v[0]) + Fn(v[1]) + Fn(3-v.sum())
print(f"   Schwelle bei {v[0]:.4f}, {v[1]:.4f}, {3-v.sum():.4f} mit {Es:.1f}")
pruef("Schwelle dazwischen nur 0,1 % hoeher", 0 < Es/EL - 1 < .0015)
# von der Schwelle fuehrt der Weg mit sinkendem mittleren Wert ohne Anstieg nach unten
bw = np.linspace(v[1], .0405, 4000); Ew = []
for y in bw:
    x = .0404
    for _ in range(40):
        h = 1e-6; q = lambda z: dF(z) - dF(3-y-z); x -= q(x) / ((q(x+h)-q(x-h)) / (2*h))
    Ew.append(Fn(x) + Fn(y) + Fn(3-x-y))
pruef("hinter der Schwelle faellt die Energie bis zu zwei gleichen kleinen Massen", np.all(np.diff(Ew) < 1e-6))

print("\n6. Formen aus dem Korpus")
for name, F in (("cosh ln m", lambda x: mp.cosh(2*mp.log(x))),
                ("cosh ln m + cosh 2 ln m", lambda x: mp.cosh(2*mp.log(x)) + mp.cosh(4*mp.log(x)))):
    d, _ = proben(F); st = [(d[1]-d[0])/(b-a), (d[2]-d[1])/(c-b)]
    pruef(f"{name}: keine Ruhelage bei 2/9", abs(st[0]/st[1] - 1) > .1)
x = mp.mpf('0.7')
pruef("u'^2 aus Dok. 415 ist quadratisch in z = y + 1/y",
      abs((5*(x+1/x+3) + 7*(x*x+1/(x*x))) - (7*(x+1/x)**2 + 5*(x+1/x) + 5*3 - 2*7)) < 1e-20)

print(f"\n{ok}/{n} bestanden")
raise SystemExit(ok != n)
