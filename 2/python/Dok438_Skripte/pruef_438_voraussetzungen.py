#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dok. 438, Abschnitt 1: Was geschieht, wenn man eine Annahme aendert, und
wie viel erklaert eine Formel?

Teil 1 zaehlt mit endlichen Koerpern, Teil 2 vergleicht jede Formel mit allen
gleich einfachen. Nur numpy noetig, rund eine Minute.
"""
import numpy as np
from math import gcd, log, log2, pi, exp, sqrt
ok = n = 0
def pruef(text, wahr):
    global ok, n
    n += 1; ok += bool(wahr); print(f"[{'OK' if wahr else 'FEHLER'}] {text}")

print("1. Andere Ziffernzahl p, andere Groesse nach aussen: z^p - z = T + s/T")
def takt(p, s):
    """Eigenwerte des Takts aus den Summen ueber w^(T+s/T)"""
    w = np.exp(2j*np.pi/p)
    return np.concatenate([np.roots([1, sum(w**(c*(t+s*pow(t, -1, p)) % p) for t in range(1, p)).real, p]) for c in range(1, p)])
def runden(ev, bis):
    """Rundenlaengen, nach denen die Rundensumme eine ganze Zahl ist"""
    aus, S = [], np.ones(len(ev), complex); P = np.ones(len(ev), complex)
    for k in range(2, bis+1):
        P = P*ev; S = S+P; g = 1e-7*abs(ev[0])**k
        if np.all(abs(S.imag) < g) and np.ptp(S.real) < g and abs(S.real[0]-round(S.real[0])) < g: aus.append((k, round(S.real[0])))
    return aus
erg = {}
for p in (2, 3, 5, 7):
    ev = takt(p, 1); r = runden(ev, 30); erg[p] = r
    print(f"   p = {p}: {len(ev)} Richtungen, Takt streckt um {abs(ev[0]):.4f}, ganze Rundensummen {r}")
pruef("nur p = 3 gibt vier Richtungen", [len(takt(p, 1)) for p in (2, 3, 5, 7)] == [2, 4, 8, 12])
pruef("p = 3: genau eine Runde, vier Takte, Summe -5", erg[3] == [(4, -5)])
pruef("p = 2: zwei Runden (3 und 11 Takte)", erg[2] == [(3, -1), (11, 23)])
pruef("p = 5 und 7: bis 30 Takte keine", erg[5] == erg[7] == [])
pruef("Symmetrien 12 mal 5^4 = 7500", 12*5**4 == 7500)
e = takt(3, -1); pruef("Unterschied T - m statt Summe: Rundensumme 4, also 12 mal 4^4 = 3072", runden(e, 30) == [(4, 4)] and 12*4**4 == 3072)
# Anzahl der Plaetze auf E unmittelbar gezaehlt, n = 1
def plaetze(s): return 1 + sum(1 for x in range(3) for y in range(3) if (y*y - (x**3 + x*x*1 - 1)) % 3 == 0)
pruef("Kurve y^2 = x^3 + x^2 - 1: drei Plaetze bei einer Ziffer", plaetze(1) == 3)
pruef("(T+m)^2 nach aussen: zwei Enden zweiter Ordnung, acht Richtungen", 2*((3*(-2) + 2*(3-1)*3)/2 + 1) == 8)
g = lambda enden: (3*(-2) + enden)/2 + 1
pruef("Loecher der Flaeche: Summe 2, nur T nach aussen 0", g(4+4) == 2 and g(4) == 0)

print("\n2. Wie viele gleich einfache Formeln treffen ebenso gut?")
K, X = 74/75, 7500.
me, mu, ta = .51099895, 105.6583755, 1776.93; al = 1/137.035999177; mP = 1.220890e22; v = 246219.65; mZ = 91188.
def kost(p, q, a, b, c, d): return log2(p*q) + (log2(1+abs(a))+1 if a else 0) + log2(b) + (1+abs(c) if c else 0) + (1+abs(d) if d else 0)
def wert(p, q, a, b, c, d): return log(p/q) + a/b*log(X) + c*log(pi) + d*log(K)
# Name: (p, q, a, b, c, d), Messwert, Messunsicherheit relativ
Z = {'el. Kraft / Schwerkraft = K 7500^11': ((1, 1, 11, 1, 0, 1), al/(me/mP)**2, 2.2e-5),
     '1/alpha = 3700/27': ((1, 54, 1, 1, 0, 1), 1/al, 1e-10),
     'v/E_P = xi^4/(5 pi)': ((1, 5, -4, 1, -1, 0), v/mP, 1.1e-5),
     'lambda = xi^(1/6)': ((1, 1, -1, 6, 0, 0), .2250, .003),
     'mt/MZ = 121/64': ((121, 64, 0, 1, 0, 0), 172570/mZ, .0017),
     'mh/MZ = 11/8': ((11, 8, 0, 1, 0, 0), 125130/mZ, .0009),
     'alpha_s(tau) = 3 xi^(1/4)': ((3, 1, -1, 4, 0, 0), .330, .042),
     'mmu/me = 12/5 xi^(-1/2)': ((12, 5, 1, 2, 0, 0), mu/me, 2e-8),
     'mtau/mmu = 125/144 xi^(-1/3)': ((125, 144, 1, 3, 0, 0), ta/mu, 5e-5)}
ab = [(a, b) for b in range(1, 7) for a in range(-14, 15) if gcd(abs(a), b) == 1 or (a == 0 and b == 1)]
rest = [(a/b*log(X)+c*log(pi)+d*log(K), kost(1, 1, a, b, c, d)) for a, b in ab for c in (-2, -1, 0, 1, 2) for d in (-1, 0, 1)]
bruch = np.array([(log(p/q), log2(p*q)) for p in range(1, 401) for q in range(1, 401) if gcd(p, q) == 1 and p*q <= 20000])
E = {}
for name, (f, m, sig) in Z.items():
    L, k = log(m), kost(*f); d = max(abs(wert(*f)-L), sig)
    z = sum(int(np.sum((bruch[:, 1] <= k-kr+1e-9) & (abs(bruch[:, 0]+w-L) < 2))) for w, kr in rest if kr <= k+1e-9)
    E[name] = z*d/2; print(f"   {name:38s} Abweichung {100*(exp(wert(*f)-L)-1):+.4f} %, erwartete Zufallstreffer {E[name]:.2g}")
e = list(E.values())
pruef("Kraefteverhaeltnis, alpha und v: je weniger als 0,1 Zufallstreffer", max(e[:3]) < .1)
# 74/75 nicht als fertiger Baustein, sondern als gewoehnlicher Bruch bezahlt
gross = [(log(p/q_), log2(p*q_)) for p in range(1, 4001) for q_ in range(1, 4001) if p*q_ <= 1.1e5 and gcd(p, q_) == 1]; gross = np.array(gross)
rest0 = [(w, kr) for (w, kr), (c, d) in zip(rest, [(c, d) for _ in ab for c in (-2, -1, 0, 1, 2) for d in (-1, 0, 1)]) if d == 0]
def ohneK(L, d, k): return sum(int(np.sum((gross[:, 1] <= k-kr+1e-9) & (abs(gross[:, 0]+w-L) < 2))) for w, kr in rest0 if kr <= k+1e-9)*d/2
Ea = ohneK(log(1/al), abs(log(3700/27*al)), kost(3700, 27, 0, 1, 0, 0)); Lg = log(al/(me/mP)**2)
Eg = ohneK(Lg, abs(wert(1, 1, 11, 1, 0, 1)-Lg), kost(74, 75, 11, 1, 0, 0))
print(f"   ohne 74/75 als Baustein: alpha {Ea:.2g}, Kraefteverhaeltnis {Eg:.2g}")
pruef("dann sind alpha und das Kraefteverhaeltnis nicht mehr auffaellig", Ea > 1 and Eg > 1)
pruef("alpha_s und beide Stufen der Leiter: mehr als ein Zufallstreffer", min(e[6:]) > 1)

print("\n3. Die Leptonformel: zwei Zahlen")
def koide(t):
    r = np.sqrt([t, me, mu]); x = r/r.mean()-1; z = np.sum(x*np.exp(-2j*np.pi*np.arange(3)/3))*2/3
    return (me+mu+t)/r.sum()**2, abs(np.angle(z))
Q, th = koide(ta); dQ = abs(koide(ta+.09)[0]-Q); dt = abs(koide(ta+.09)[1]-th)
print(f"   Q = {Q:.7f} +- {dQ:.7f}, Winkel {th:.7f} +- {dt:.7f}")
pruef("Q = 2/3 und Winkel 2/9 im Rahmen der Messung", abs(Q-2/3) < dQ and abs(th-2/9) < dt)
def brueche(h, lo, hi): return len({p/q for q in range(1, h+1) for p in range(1, h+1) if p*q <= h and lo < p/q < hi})
EQ = brueche(6, 1/3, 1)*2*dQ/(2/3); Et = brueche(18, 0, pi/3)*2*dt/(pi/3)
print(f"   erwartete Zufallstreffer: Q {EQ:.1e}, Winkel {Et:.1e}")
pruef("beide weit unter eins: 3e-5 und 3e-4", 2e-5 < EQ < 4e-5 and 2e-4 < Et < 4e-4)
fr = sorted({p/q_ for p in range(1, 13) for q_ in range(1, 13)}); ziel = np.log([mu/me, ta/me]); treff = []
for a2 in fr:
    for w_ in fr:
        m_ = np.sort((1+sqrt(a2)*np.cos(w_+2*np.pi*np.arange(3)/3))**2)
        if m_[0] > 0: treff.append((np.max(abs(np.log(m_[1:]/m_[0])-ziel)), a2, w_))
treff.sort(); print(f"   {len(treff)} Paare (Amplitude^2, Winkel): bestes {treff[0]}, zweitbestes {treff[1]}")
pruef("von 8281 Paaren trifft nur (2, 2/9); das naechste liegt 18 % daneben", len(treff) == 8281 and treff[0][0] < 5e-5 and abs(treff[0][1]-2) < 1e-9 and abs(treff[0][2]-2/9) < 1e-9 and .18 < treff[1][0] < .19)
A = np.sort(1+sqrt(2)*np.cos(2/9+2*np.pi*np.arange(3)/3))**2; x = A[1]/A[0]/(mu/me)-1
pruef(f"als genaue Werte zusammen nicht: m_mu/m_e waere um {x:+.1e} daneben, gemessen auf 2e-8", 5e-6 < abs(x) < 2e-5)
print("\n4. Freie Zahlen des Standardmodells")
zahl = dict(Kopplungen=3, Massen_geladen=9, Higgsmasse=1, v=1, Quarkmischung=4, theta_QCD=1); neu = dict(Massen=3, Winkel=3, Phase=1)
pruef("19, davon eine Einheit; mit Neutrinos 26", sum(zahl.values()) == 19 and sum(zahl.values())+sum(neu.values()) == 26)
print(f"\n{ok}/{n} bestanden"); raise SystemExit(ok != n)
