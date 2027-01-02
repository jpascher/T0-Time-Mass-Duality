#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dok. 438, Abschnitt "Was aus den offenen Fragen wurde", Saetze 14 bis 21.

Spiegelung der drei Lagen, neutrales Feld auf dem Torus, kleinste Zutat fuer
einen Umlaufsinn, Anteile, freie Zahlen, Bindung aus dem Zeitfeld, Rekursion,
Zerfallsrate, Suche nach einer Energie ohne angepasste Zahl.
numpy und scipy noetig, rund zwei Minuten.
"""
import itertools, math
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import minimize
ok = n = 0
def pruef(text, wahr, wert=""):
    global ok, n
    n += 1; ok += bool(wahr); print(f"[{'OK' if wahr else 'FEHLER'}] {text}" + (f": {wert}" if wert else ""), flush=True)

print("1. Satz 14: die drei Lagen und die Spiegelung")
H = Fr(1, 2)
def mul(a, b):
    p, q, r, s = a; t, u, v, w = b
    return (p*t-q*u-r*v-s*w, p*u+q*t+r*w-s*v, p*v-q*w+r*t+s*u, p*w+q*v-r*u+s*t)
im = lambda v: all(x.denominator == 1 for x in v) and sum(v) % 2 == 0          # Gitter D4
A = lambda v: mul((-H, H, H, H), v)
sub = lambda a, b: tuple(x-y for x, y in zip(a, b)); add = lambda a, b: tuple(x+y for x, y in zip(a, b))
B = [(1, 1, 0, 0), (1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1)]
P3 = [tuple(sum(Fr(c, 3)*b[i] for c, b in zip(cc, B)) for i in range(4)) for cc in itertools.product(range(3), repeat=4)]
fest = [v for v in P3 if im(sub(A(v), v))]; pruef("neun Fixpunkte der Dreiheit", len(fest) == 9)
zahl = gut = 0
for v in P3:
    d = sub(A(v), v)
    for p in fest:
        if any(p) and im(sub(d, p)):
            R = lambda x: sub(add(v, v), x); a, b, c = v, add(v, p), sub(v, p); zahl += 1
            gut += im(sub(R(a), a)) and im(sub(R(b), c)) and im(sub(R(c), b)) and im(sub(A(a), b)) and im(sub(A(b), c))
pruef("alle Lagen in Drittelpunkten: die Spiegelung laesst eine stehen und tauscht die anderen", zahl == gut == 72, f"{gut} von {zahl}")
rng = np.random.default_rng(438); F = rng.normal(size=(4, 4)); F = F-F.T
pruef("ein gleichmaessiges Feld aendert sich dabei nicht", np.allclose((-np.eye(4)).T@F@(-np.eye(4)), F))

print("2. Satz 15: ein neutrales Feld allein")
gut = []
for L in (8, 12, 20):
    N = 200; x = np.arange(N)*L/N; k = 2*np.pi*np.fft.fftfreq(N, L/N)
    lap = np.real(np.fft.ifft(-(k**2)[:, None]*np.fft.fft(np.eye(N), axis=0), axis=0)); f = np.sin(2*np.pi*x/L)
    for _ in range(60): f = f-np.linalg.lstsq(-lap+np.diag(3*f**2-1), -lap@f+f**3-f, rcond=1e-10)[0]
    w = np.linalg.eigvalsh(-lap+np.diag(3*f**2-1)); gut.append(np.ptp(f) > 1 and abs(-lap@f+f**3-f).max() < 1e-9 and w[0] < -1e-5 and abs(w[1]) < 1e-9)
pruef("ungleichmaessige Ruhelage: Eigenwert null fuer die Verschiebung, einer darunter", all(gut))

print("3. Satz 16: kleinste Zutat fuer einen Umlaufsinn")
Am = np.array([[float(z) for z in A(e)] for e in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))]).T
def fix(g):
    mon = list(itertools.combinations_with_replacement(range(4), g)); Y = rng.normal(size=(3*len(mon), 4)); f = lambda Z: np.stack([np.prod(Z[:, list(m)], axis=1) for m in mon], 1)
    return len(mon)-np.linalg.matrix_rank(f(Y@Am.T)-f(Y), tol=1e-8)
pruef("unter der Dreiheit feste Ausdruecke vom Grad 1, 2, 3: 0, 4, 8", [fix(g) for g in (1, 2, 3)] == [0, 4, 8])

print("4. Saetze 17 und 18: was die Setzungen offen lassen")
P0 = np.ones((3, 3))/3; pruef("Selbstanteil und Kopplungsanteil haben Dimension 1 und 2", np.linalg.matrix_rank(P0) == 1 and np.linalg.matrix_rank(np.eye(3)-P0) == 2)
X = np.roll(np.eye(3), 1, axis=0); gut = True
for _ in range(200):
    g, ph = rng.uniform(.01, .49), rng.uniform(0, 7); W = np.eye(3)+g*(np.exp(1j*ph)*X+np.exp(-1j*ph)*X.T); e = np.linalg.eigvalsh(W)
    M = W@W; T = np.linalg.inv(M); gut &= e[0] > 0 and np.allclose(W@X, X@W) and np.allclose(T@M, np.eye(3)) and np.allclose(np.diag(M).real, M[0, 0].real)
pruef("200 andere Staerken und Winkel erfuellen Dualitaet, Dreiheit und gleiche Kopien ebenso", gut)
q = lambda m: sum(m)/sum(np.sqrt(m))**2
pruef("Q der geladenen Leptonen: Ruhemassen 0,66666, bei der Energie des Z 0,6679", abs(q([.51099895, 105.6583755, 1776.93])-2/3) < 3e-6 and abs(q([.48307, 101.77, 1729.2])-.6679) < 1e-4)

print("5. Satz 21: Bindung aus dem Zeitfeld")
def E(r, G=1e-5, m=(1., 2.), s=.05):
    u = [0., 0.]
    for _ in range(100): u = [-G*(m[i]*math.exp(u[i])/s+m[1-i]*math.exp(u[1-i])/r) for i in (0, 1)]
    M = [m[i]*math.exp(u[i]) for i in (0, 1)]; return sum(M)-sum(M[i]*u[i] for i in (0, 1))/2
pruef("zwei schwache Quellen: Energie -G m1 m2/r", all(abs((E(r)-E(1e12))*r/(-2e-5)-1) < 2e-3 for r in (1, 3, 10)))

print("6. Rekursion und Zerfallsrate")
u = [75.]
for _ in range(200000): u.append(u[-1]+1+1/(u[-1]-1))
u = np.array(u); S = rng.uniform(2, 2000, 400); d = [abs(u/(75*s)-1).min()*150*s for s in S]
pruef("zu jeder Groesse S gibt es einen Schritt, der sie auf 1/(150 S) trifft", max(d) < 1.03, f"hoechstens {max(d):.2f} davon")
Mz, Wd = 3001, 20.; Ek = np.linspace(-Wd, Wd, Mz); rho = (Mz-1)/(2*Wd); g = .1
Hm = np.diag(np.r_[0, Ek]); Hm[0, 1:] = Hm[1:, 0] = g/math.sqrt(rho); w, U = np.linalg.eigh(Hm); t = np.linspace(2, 8, 7)/(8*np.pi*g*g)
p = abs((abs(U[0])**2*np.exp(-1j*np.outer(t, w))).sum(1))**2; rate = -np.polyfit(t, np.log(p), 1)[0]/(2*np.pi*g*g)
pruef("Zustand an sehr viele andere gekoppelt: Rate 2 pi g^2 mal Dichte", abs(rate-1) < .005, f"{rate:.4f}")

print("7. Suche nach einer Energie ohne angepasste Zahl")
L = np.log; PA = ((0, 1), (0, 2), (1, 2)); ab = lambda z: -sum(L(abs(z[i]-z[j])+1e-300) for i, j in PA)
En = [lambda m, s=s, p=p: s*np.sum(m**p*L(m)) for s in (-1, 1) for p in (4, 2, 1, .5)]+[lambda m: ab(m**.5), lambda m: ab(m), lambda m: ab(L(m)), lambda m: np.sum(1/m), lambda m: -np.sum(1/m), lambda m: -np.sum(m)*np.sum(1/m),
      lambda m: ab(m**.5)+np.sum(m), lambda m: ab(m)+np.sum(m), lambda m: ab(m**.5)+np.sum(m+1/m), lambda m: ab(L(m))+np.sum(m+1/m)]
Nb = [lambda y: np.exp(2*y)/np.sum(np.exp(y))**2, lambda y: np.exp(y)/np.sum(np.exp(y)), lambda y: np.exp(y-y.mean())]
z, G = 0, []
with np.errstate(all="ignore"):
    for f in En:
        for c in Nb:
            for sk in (1., 3.):
                z += 1; rs = [minimize(lambda y: f(sk*c(y)), rng.normal(0, 1.5, 3), method="Nelder-Mead", options=dict(maxiter=3000, xatol=1e-7, fatol=1e-10)) for _ in range(6)]
                r = min((q_ for q_ in rs if np.isfinite(q_.fun)), key=lambda q_: q_.fun, default=None)
                if r is None or abs(r.x-r.x.mean()).max() > 14: continue
                m = np.sort(sk*c(r.x))
                if np.diff(L(m)).min() > 1e-3: y = np.sqrt(m); G.append(abs((y*np.exp(2j*np.pi*np.arange(3)/3)).mean())/y.mean())
pruef("108 Energien: 16 geben drei verschiedene Massen, Staerke hoechstens 0,34 statt 0,71", z == 108 and len(G) == 16 and max(G) < .34, f"{z}, {len(G)}, {max(G):.3f}")

print("8. Satz 19: Abstossung der Massenwurzeln")
from scipy.special import roots_genlaguerre
gut = all(abs(sum(y**2)/sum(y)**2-2/N_) < 1e-12 for N_ in range(2, 9) for y in [np.r_[0, roots_genlaguerre(N_-1, 1.)[0]]])
pruef("genaue Lage (0 und die Nullstellen eines Laguerre-Polynoms): 2/N fuer N = 2 bis 8", gut)
def tief(be, la, c=0.):
    f = lambda y: -be*sum(L(abs(y[i]**2-y[j]**2)+1e-300) for i, j in PA)-be*c*np.sum(L(y**2+1e-300))+la*np.sum(y**2)
    r = min((minimize(f, rng.normal(0, 3, 3), method="Nelder-Mead", options=dict(maxiter=9000, xatol=1e-10, fatol=1e-13)) for _ in range(12)), key=lambda q_: q_.fun); return np.sort(r.x**2)*la/be
Y = [tief(be, la) for be in (.5, 2.) for la in (.3, 1., 7.)]
pruef("tiefster Zustand bei sechs Staerken: 0, 3-sqrt3, 3+sqrt3 (mal 1/2), Q = 2/3", all(np.allclose(y, [0, (3-3**.5)/2, (3+3**.5)/2], atol=1e-3) and abs(sum(y**2)/sum(y)**2-2/3) < 1e-6 for y in Y))
y = tief(1., 1., 1.); pruef("mit Zusatz -beta Summe ln x: Q = 1/2, alle Werte groesser null", abs(sum(y**2)/sum(y)**2-.5) < 1e-6 and y[0] > .1)
y = np.sqrt([.51099895, 105.6583755, 1776.93]); y = 6*y/y.sum(); pruef("gemessen, Summe 6: 0,081; 1,160; 4,759", np.allclose(y, [.0807, 1.1604, 4.7589], atol=1e-4))
pruef("m_tau/m_mu = 13,93 statt 16,82", abs(((3+3**.5)/(3-3**.5))**2-13.928) < 1e-3)

gut = True
for _ in range(40):                                         # zufaellige Kosten mit nie abnehmender Steigung, auch mit Anstieg bei null
    c = rng.uniform(0, 2, 4)*(rng.random(4) < .6); c[0] += .2
    f = lambda y: -sum(L(abs(y[i]**2-y[j]**2)+1e-300) for i, j in PA)+np.sum(c[0]*y**2+c[1]*y**4+c[2]*y**6-c[3]*L(y**2+1e-300))
    q_ = min((minimize(f, rng.normal(0, 1.5, 3), method="Nelder-Mead", options=dict(maxiter=6000, xatol=1e-9, fatol=1e-12)) for _ in range(6)), key=lambda q_: q_.fun).x**2
    pm = min(q_)/sum(q_); gut &= sum(q_**2)/sum(q_)**2 <= (1+(1-3*pm)**2)/3+1e-7
pruef("Satz 20: Schranke an 40 zufaelligen Kosten eingehalten", gut)
y = np.sqrt([.51099895, 105.6583755, 1776.93]); pm = y[0]/y.sum(); pruef("Elektron: Anteil 0,01345, also Q hoechstens 0,6403", abs(pm-.01345) < 1e-5 and abs((1+(1-3*pm)**2)/3-.6403) < 1e-4, f"{(1+(1-3*pm)**2)/3:.4f}")

print("9. Uebrige Fragen")
v = 246.21965/1.220890e19; x0 = 1/7500; d1, d2 = x0**4/(5*math.pi)/v-1, 1.25*x0**(13/3)/v-1
pruef("v/E_P: xi^4/(5 pi) -0,23 %, 5/4 xi^(13/3) +0,08 %", abs(d1+.0023) < 1e-4 and abs(d2-.0008) < 1e-4, f"{100*d1:.3f} %, {100*d2:.3f} %")
kv = 1/137.035999177/(6.67430e-11*9.1093837e-31**2/(1.054571817e-34*299792458.)); pruef("Kraefteverhaeltnis: mit 74/75 +0,04 %, ohne +1,4 %", abs(74/75*7500.**11/kv-1.0004) < 1e-4 and abs(7500.**11/kv-1.0139) < 2e-4, f"{100*(74/75*7500.**11/kv-1):.3f} %, {100*(7500.**11/kv-1):.2f} %")
print(f"\n{ok}/{n}")
