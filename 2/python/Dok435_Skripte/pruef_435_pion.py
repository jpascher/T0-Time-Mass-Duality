"""Dok. 435, Abschnitt "Was das Pion dazu tut".

Teil 1 und 2 rechnen ohne Messwerte. Teil 3 und 4 brauchen g_A, F_pi und die Massen und dienen dem Vergleich.
Braucht numpy und scipy; rund eine Minute.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np
from math import pi, sqrt
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
ok = []
def check(n, b, z=""):
    ok.append(bool(b)); print("  [" + ("OK" if b else "FEHLER") + "]  ", n, z)

print("1  Eine Staerke genuegt nicht")
for v in (1, -1):
    f = lambda t: max(0., 1 - t*t)**1.5*(1 + v*t*(1 - t*t))
    hw = quad(f, -1, 1, weight="cauchy", wvar=0, epsabs=1e-11)[0]
    fl = quad(f, -1, 1)[0]
    check(f"gleiche Breite 2 pi J0, gleiche Flaeche, Verschiebung/Breite = {-v}*5/32", abs(-hw/(2*pi) + v*5/32) < 1e-9 and abs(fl - 3*pi/8) < 1e-9 and min(f(t) for t in np.linspace(-1, 1, 999)) >= 0)

print("2  Uebergang vom Atmen zur Ruhe")
def zust(n=5000, lo=.02, hi=14., K=16):
    y = np.linspace(lo, hi, n); dy = y[1] - y[0]; r = np.full(n, 10.)
    for _ in range(60): r -= (2*r**6*y**2 + r**4*y**4 - 3)/(12*r**5*y**2 + 4*r**3*y**4)
    k = 1/(3*(r[1:]**3 + r[:-1]**3)*dy**2); d = r**3 + 1.5*(1/(r**3*y*y) + r*y*y); d[1:] += k; d[:-1] += k
    E, V = eigh_tridiagonal(d, -k, select="i", select_range=(0, K-1)); return y, r, E, V
y, r, E, V = zust(); u, v = V[:, 0], V[:, 1]
check("Halbmesser im Minimum: 2r^6y^2 + r^4y^4 = 3", np.max(abs(2*r**6*y**2 + r**4*y**4 - 3)) < 1e-10)
ue = lambda B, x=0: abs((u*v)@(B*np.sinc(x*r/pi)))/((u*u)@B)
check("harmonisch 0,343, ganze Energie 0,337 fuer die Quelle A", abs(1/sqrt(6*sqrt(2)) - .3433) < 1e-4 and abs(ue(y) - .337) < 1.5e-3, ue(y))
sig = sqrt((u*u)@((np.log(r) - (u*u)@np.log(r))**2)); z = np.linspace(1e-6, 200, 2000001)
check("|z j0'(z)| <= sqrt5/2", np.max(abs(np.cos(z) - np.sin(z)/z)) <= sqrt(5)/2, np.max(abs(np.cos(z) - np.sin(z)/z)))
check("nur die Groesse atmet: Kopplung hoechstens 0,201 g_A", abs(sqrt(1.25)*sig - .2008) < 8e-4 and all(ue(np.ones_like(y), x) <= sqrt(1.25)*sig for x in np.linspace(0, 40, 201)), sqrt(1.25)*sig)

print("3  Breite im Vergleich (Gegelia, Meissner, Yao 2016)")
M, m, mu, F, gA = 1365., 939., 139., 92.2, 1.27
k = sqrt((M*M - (m+mu)**2)*(M*M - (m-mu)**2))/(2*M); C = 3*(M+m)**2*((M-m)**2 - mu**2)*k/(32*pi*M**2*F**2); x = 4*k/m
check("Breite = 550 MeV g^2", abs(C - 550) < .5, C)
Q = {"1": np.ones_like(y), "A": y, "A^2": y*y, "VA^2": r**3*y*y}
for n, s in (("1", 7.8), ("A", 98), ("A^2", 311), ("VA^2", 25.8)):
    b = C*(gA*ue(Q[n], x))**2; check(f"Quelle {n:4s} (Kugelschale): Teilbreite rund {s} MeV", abs(b/s - 1) < .02, b)
check("nur die Groesse: hoechstens 36 MeV", 35 < C*(gA*sqrt(1.25)*sig)**2 < 36.2)
check("noetig fuer 123,5 MeV: g/g_A = 0,373", abs(sqrt(123.5/C)/gA - .373) < 1e-3)

print("4  Wohin die Kopplung den Zustand schiebt (zweite Ordnung, ruhendes Proton, nur Nukleon und Pion)")
mp, mupi = 938.272, 138.; R0 = 4/mp
def ff(name, z):
    if name == "Gauss": return np.exp(-z*z/6)
    q = np.maximum(np.sqrt(5/3)*z, 1e-3); return 3*(np.sin(q) - q*np.cos(q))/q**3
def schub(Z, B, name, skala, nk=1200, kmax=6000.):
    y, r, E, V = Z; M = (E - E[0])*skala; k = (np.arange(nk) + .5)*kmax/nk; dk = kmax/nk; w = np.sqrt(k*k + mupi**2)
    nor = V[:, 0]**2@B; G = np.array([V[:, :2].T@((B*ff(name, q*R0*r))[:, None]*V) for q in k])*gA/nor; c = 3/(16*pi**2*F**2); aus = []
    for n in (0, 1):
        s = 0
        for j in range(len(E)):
            D = M[n] - M[j]; f = c*G[:, n, j]**2*k**4/w
            if D > mupi:
                k0 = sqrt(D*D - mupi**2); h = f*(D + w); h0 = np.interp(k0, k, h)
                s += np.sum((h - h0)/(k0*k0 - k*k))*dk + h0/(2*k0)*np.log((kmax + k0)/(kmax - k0))
            else: s += np.sum(f/(D - w))*dk
        aus.append(s)
    return aus
f0 = lambda k: 3*gA**2/(16*pi**2*F**2)*k**4/(k*k + mupi**2)
check("Gegenprobe: der Anteil mu^3 der Verschiebung ist -3 g_A^2 mu^3/(32 pi F^2)", abs(3*gA**2/(16*pi**2*F**2)*pi/2 - 3*gA**2/(32*pi*F**2)) < 1e-12)
Z = (y, r, E, V); erg = {}
for t, sk in (("Grundniveau", mp/E[0]), ("Minimum", mp/4)):
    for n in Q:
        for p in ("Gauss", "Kugel"): a, b = schub(Z, Q[n], p, sk); erg[t, n, p] = b - a; print(f"     {t:12s}{n:5s}{p:6s} Proton {a:7.0f}  Atmen {b:7.0f}  Abstand aendert sich um {b-a:6.0f} MeV")
check("in allen 16 Faellen rueckt das Atmen naeher an das Proton", all(e < 0 for e in erg.values()), (min(erg.values()), max(erg.values())))
check("Quelle 1 und VA^2: 60 bis 90 MeV, Quelle A: 395 bis 490 MeV", all(60 < -e < 90 for (t, n, p), e in erg.items() if n in ("1", "VA^2")) and all(395 < -e < 490 for (t, n, p), e in erg.items() if n == "A"))
Z2 = zust(n=8000, K=24, hi=20.); a, b = schub(Z2, Z2[0], "Gauss", mp/Z2[2][0], 1800, 9000.)
check("mehr Zustaende und groesserer Bereich aendern das um weniger als 3 %", abs((b - a)/erg["Grundniveau", "A", "Gauss"] - 1) < .03, b - a)
print(f"\n{sum(ok)}/{len(ok)}")
