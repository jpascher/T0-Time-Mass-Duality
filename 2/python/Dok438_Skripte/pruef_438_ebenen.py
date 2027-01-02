#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dok. 438, Saetze 6 bis 13: Was verbindet die Ebenen, und was nicht?

Schalen des D4-Torus, lineares Feld, eigene Laenge einer Kraft, Kernkraft,
Uebergabe zwischen drei Kopien, Anteil der Kopplung an den Massen, Umlauf
ohne Schluss, Masse und Groesse, Winkel aus einem gerichteten Glied.
numpy und scipy noetig, rund eine Minute.
"""
import itertools, math
import numpy as np
from fractions import Fraction as Fr
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize
from scipy.stats import chi2
ok = n = 0
def pruef(text, wahr, wert=""):
    global ok, n
    n += 1; ok += bool(wahr); print(f"[{'OK' if wahr else 'FEHLER'}] {text}" + (f": {wert}" if wert else ""))

print("1. Satz 6: Schalen des D4-Torus und die drei Wellen")
def mul(a, b):
    p, q, r, s = a; t, u, v, w = b
    return (p*t-q*u-r*v-s*w, p*u+q*t+r*w-s*v, p*v-q*w+r*t+s*u, p*w+q*v-r*u+s*t)
# doppelte Koordinaten: Punkte des dualen Gitters, alle gerade oder alle ungerade
S = {}
for v in itertools.product(range(-6, 7), repeat=4):
    if len({x % 2 for x in v}) == 1 and 0 < sum(x*x for x in v) <= 36: S.setdefault(sum(x*x for x in v)//4, set()).add(v)
q = (-1, 1, 1, 1)                                           # Dreiheit A = (-1+i+j+k)/2
A = lambda v: tuple(x//2 for x in mul(q, v))
pruef("A^2 + A + 1 = 0 auf allen Punkten", all(tuple(x+y+z for x, y, z in zip(v, A(v), A(A(v)))) == (0,)*4 for s in S.values() for v in s))
pruef("jede Schale geht in sich ueber, kein Punkt bleibt stehen", all({A(v) for v in s} == s and all(A(v) != v for v in s) for s in S.values()))
Z = [len(S[k]) for k in sorted(S)]; pruef("Zahlen 24, 24, 96, 24, 144, 96, 192, 24, 312", Z == [24, 24, 96, 24, 144, 96, 192, 24, 312])
def spur(s):                                                # Spur von A^j auf der Schale gibt die Zahl je Welle
    L = sorted(s); w = np.exp(2j*np.pi/3); sp = [len(L), sum(A(v) == v for v in L), sum(A(A(v)) == v for v in L)]
    return [round((sum(sp[j]*w**(-j*r) for j in range(3))/3).real) for r in range(3)]
pruef("drei Wellen gleich oft, 8 auf der ersten Schale", all(len(set(spur(s))) == 1 for s in S.values()) and spur(S[1]) == [8]*3)

print("2. Satz 7 und 8: lineares Feld, Groesse")
rng = np.random.default_rng(438); N = 64; k = np.fft.fftfreq(N, 1/N)
def energie(u, v, g=0.):                                    # Feld auf einem Kreis, g: Glied vierter Ordnung
    return np.sum(v**2+np.fft.ifft(1j*k*np.fft.fft(u)).real**2+u**2)/2+g*np.sum(u**4)/4
x = 2*np.pi*np.arange(N)/N; u1, v1, u2, v2 = np.cos(x), .3*np.sin(x), .7*np.cos(3*x), .2*np.sin(3*x)
d = lambda g: energie(u1+u2, v1+v2, g)-energie(u1, v1, g)-energie(u2, v2, g)
pruef("lineares Feld: Energie zweier Schwingungen ist die Summe", abs(d(0)) < 1e-9, f"Rest {d(0):.0e}")
pruef("mit einem Glied vierter Ordnung nicht mehr", abs(d(-.5)) > 1, f"{d(-.5):.1f}")
pruef("das Feldquadrat in vier Richtungen haengt nicht von der Groesse ab: R^4 * (1/R^2)^2", all(abs(R**4*(1/R**2)**2-1) < 1e-12 for R in (.1, 1, 7, 1e5)))

print("3. Satz 9: nur 1/r hat keine eigene Laenge")
def psi(b, kk, s=None):                                     # s=None: exp(-x)/x, sonst x^-s
    f = lambda x, y: [y[1], (kk*kk-b*(math.exp(-x)/x if s is None else x**-s))*y[0]]
    y = solve_ivp(f, (1e-6, 25), [1e-6, 1], rtol=1e-9, atol=1e-14).y[:, -1]; return y[1]+kk*y[0]
def laenge(s, mu, g=1.):                                    # kleinste Energie fuer V=-g r^-s mit a als Mass: 1/(2 mu a^2) - g a^-s
    return (1/(s*g*mu))**(1/(2-s))
ver = lambda s: [laenge(s, m1*m2/(m1+m2))/(1/m1+1/m2) for m1, m2 in ((1, 1), (1, 7), (20, 300), (5, 2))]
pruef("s=1: a/(R1+R2) fuer vier Massenpaare gleich", np.ptp(ver(1)) < 1e-12)
pruef("s=1/2 und s=3/2: nicht gleich", all(np.ptp(ver(s)) > .1 for s in (.5, 1.5)))

print("4. Kernkraft: wie genau muss die Staerke stimmen?")
b0 = brentq(lambda b: psi(b, 1e-4), 1.3, 2.2); g = 45.70/138.04; bd = brentq(lambda b: psi(b, g), 1.7, 4)
e = lambda b: brentq(lambda kk: psi(b, kk), 1e-3, 2)**2
pruef("Mindeststaerke 1,680 fuer einen gebundenen Zustand", abs(b0-1.680) < .002, f"{b0:.4f}")
pruef("fuer das Deuteron 43 % mehr", abs(bd/b0-1.433) < .005, f"{bd:.4f}")
st = math.log(e(bd*1.01)/e(bd*.99))/math.log(1.01/.99); pruef("1 % Staerke gibt knapp 7 % Bindung", 6.5 < st < 7, f"{st:.2f}")

print("5. Satz 11: drei Kopien mit Phase 2/9")
def ueber(g, th, t, quad=False):
    lam = 1+2*g*np.cos(th+2*np.pi*np.arange(3)/3); lam = lam**2 if quad else lam
    return [abs((np.exp(2j*np.pi*np.arange(3)*j/3)[:, None]*np.exp(-1j*np.outer(lam, t))).sum(0)/3)**2 for j in (1, 2)]
t = np.linspace(0, 1000, 1000001); w2 = 2**-.5
pruef("Phase 0: hoechstens 4/9", abs(max(p.max() for p in ueber(w2, 0, t))-4/9) < 1e-5)
pruef("Phase 30 Grad: ganz", max(p.max() for p in ueber(w2, np.pi/6, t)) > 1-1e-6)
p = ueber(w2, 2/9, t); m16 = max(z[t < 16].max() for z in p); pruef("Phase 2/9: 99,5 % bis t=16, 99,8 % bis t=1000, nie ganz", .994 < m16 < .996 and .998 < max(z.max() for z in p) < .999, f"{m16:.4f}, {max(z.max() for z in p):.4f}")

print("6. Satz 12: Anteil der Kopplung an der Massensumme")
def anteil(m): r = np.sqrt(m); return 1-3*r.mean()**2/sum(m), sum(m)/r.sum()**2
T = dict(Leptonen=(.51099895, 105.6583755, 1776.93), up=(2.16, 1273, 172560), down=(4.70, 93.5, 4183), Neutrinos=(4.54, 9.81, 49.96))
W = {a: anteil(np.array(b)) for a, b in T.items()}
pruef("geladene Leptonen genau die Haelfte", abs(W['Leptonen'][0]-.5) < 1e-5, f"{W['Leptonen'][0]:.6f}")
pruef("Quarks 0,607 und 0,544, Neutrinos 0,21", abs(W['up'][0]-.607) < .001 and abs(W['down'][0]-.544) < .001 and abs(W['Neutrinos'][0]-.212) < .002)
zu = []
for _ in range(200):
    gg, th = rng.uniform(.1, 1.2), rng.uniform(0, 7); r = 1+2*gg*np.cos(th+2*np.pi*np.arange(3)/3); zu.append(abs(1-3/sum(r**2)-2*gg**2/(1+2*gg**2)) < 1e-12)
gg = np.linspace(.01, 3, 299991); p0 = 1/(1+2*gg**2); H = -p0*np.log(p0)-(1-p0)*np.log(1-p0)
pruef("Anteil 2g^2/(1+2g^2) fuer jeden Winkel; groesste Unordnung bei g=1/sqrt2", all(zu) and abs(gg[H.argmax()]-w2) < 1e-4)

print("7. Satz 10: der Umlauf mit laufendem Versatz schliesst nie")
d_, s_, gut = Fr(1, 75), Fr(0), True
for i in range(11): s_ += d_; gut &= d_.denominator == 75**2**i == s_.denominator; d_ *= 1-d_
pruef("Nenner von Versatz und Summe 75^(2^n), elf Schritte genau gerechnet", gut)
u, D, i, R = 75., 0., 0, [75.]
while len(R) < 6:
    D += 1/u; u += 1+1/(u-1); i += 1
    if D >= len(R): R.append(u)
f = [b/a for a, b in zip(R, R[1:])]; pruef("1/xi waechst je Umlauf um einen Faktor, der gegen e geht", abs(f[0]-2.733) < .002 and abs(f[4]-math.e) < .002, ", ".join(f"{z:.3f}" for z in f))

print("8. Masse und Groesse, Zahlen aus Kopplungen")
K = dict(H=(1.67e-27, 5.3e-11), Eisen=(9.27e-26, 1.26e-10), Wasser=(2.99e-26, 1.4e-10), C60=(1.196e-24, 3.5e-10), Virus=(1e-18, 5e-8), Bakterium=(1e-15, 5e-7), Zelle=(1e-12, 6e-6), Mensch=(70, .5), Berg=(1e14, 3e3), Ceres=(9.38e20, 4.7e5), Erde=(5.97e24, 6.37e6), Jupiter=(1.898e27, 6.99e7), Sonne=(1.988e30, 6.96e8))
M_, R_ = np.log10(np.array(list(K.values()))).T; pz = np.polyfit(M_, R_, 1); rest = (R_-np.polyval(pz, M_)).std()
pruef("vom Atom bis zur Sonne: Groesse wie Masse^0,335", abs(pz[0]-.335) < .003 and rest < .2, f"{pz[0]:.3f}, Streuung {rest:.2f} Zehnerpotenzen")
al = 1/137.036; aG = (938.27209/1.220890e22)**2; N1, N2 = aG**-1.5, (al/aG)**1.5
pruef("Stern 2,2e57 (Sonne 1,2e57), Planet 1,4e54 (Jupiter 1,1e54) Protonmassen", abs(N1/2.20e57-1) < .01 and abs(N2/1.37e54-1) < .01 and .5 < 1.989e30/1.6726e-27/N1 < 1 and .5 < 1.898e27/1.6726e-27/N2 < 1)

print("9. Zerfall und Gegenproben")
me, mm, mp = .51099895, 105.6583755, 139.57039; r = (me/mm)**2*((mp**2-me**2)/(mp**2-mm**2))**2
pruef("Pion: Elektron 1,28e-4-mal so oft wie Myon, trotz 4,1-mal so viel uebriger Energie", abs(r/1.283e-4-1) < .002 and abs((mp-me)/(mp-mm)-4.1) < .05)
c = sum(z*z for z in (.4, 2.3, 2.7, 1.1)); pruef("vier Werte ohne angepasste Zahl: chi2 = 14,0, Wahrscheinlichkeit 0,8 %", abs(c-13.95) < .01 and abs(chi2.sf(c, 4)-.0075) < .0003)

print("10. Satz 13: ein gerichtetes Glied legt den Winkel fest")
def X(a, z): return np.array([(a+2*(z*np.exp(2j*np.pi*j/3)).real) for j in range(3)])
gut = True
for _ in range(50):
    a, b, th = rng.normal(size=3); y = X(a, b*np.exp(1j*th))
    gut &= abs(y.prod()-(a**3-3*a*b*b+2*b**3*np.cos(3*th))) < 1e-9 and abs((y[0]-y[1])*(y[1]-y[2])*(y[2]-y[0])-6*3**.5*b**3*np.sin(3*th)) < 1e-9
pruef("Produkt enthaelt cos 3theta, Produkt der Unterschiede ist 6 sqrt3 b^3 sin 3theta", gut)
def tief(dl, eps=1e-3):
    E = lambda v: (v[0]**2-2*(v[1]**2+v[2]**2))**2+(v[0]-1)**2-eps*(np.exp(-1j*dl)*(v[1]+1j*v[2])**3).real
    b = min((minimize(E, np.r_[1, rng.normal(0, .7, 2)], method="BFGS", options=dict(gtol=1e-12)) for _ in range(25)), key=lambda z: z.fun)
    z = b.x[1]+1j*b.x[2]; return b.fun, abs(z)/b.x[0], np.angle(z) % (2*np.pi/3), sorted(X(b.x[0], z)**2)
E0, g0, th0, m0 = tief(2/3); gl = min((a**4+(a-1)**2) for a in np.linspace(0, 1.5, 15001))
pruef("Phase 2/3: tiefster Zustand bei Winkel 2/9, Staerke 1/sqrt2, tiefer als drei gleiche Massen", abs(th0-2/9) < 1e-5 and abs(g0-w2) < 2e-4 and E0 < 0 < gl, f"{th0:.5f}, {g0:.5f}, {E0:.1e} gegen {gl:.2f}")
_, _, _, m1 = tief(0.); pruef("ohne Richtung (Phase 0): zwei gleiche Massen", abs(m1[1]/m1[0]-1) < 1e-3)
_, _, _, m2 = tief(-2/3); pruef("umgekehrte Richtung: dieselben drei Massen", np.allclose(m0, m2, rtol=1e-3))
def verh(ph): y = sorted((1+2**.5*np.cos(ph+2*np.pi*np.arange(3)/3))**2); return y[1]/max(y[0], 1e-12), y[2]/max(y[0], 1e-12)
mu, ta = verh(2/9); pruef("2/9 und 1/sqrt2: Myon 206,7703 statt 206,7683", abs(mu-206.7703) < 1e-4 and 9e-6 < mu/206.7682827-1 < 1.1e-5, f"{mu:.4f}, {ta:.2f}")
def fehl(p, q): y = verh(p/q*np.pi/3); return max(abs(y[0]/206.7682827-1), abs(y[1]/3477.37-1))
L = [(fehl(p, q), p, q) for q in range(1, 61) for p in range(q+1) if math.gcd(p, q) == 1]
b32, b60 = min(z for z in L if z[2] <= 32), min(L); pruef("Phase als Bruch von pi: bis Nenner 32 nichts besser als 9 %, dann 7/33 mit 0,5 %", b32[0] > .09 and b60[1:] == (7, 33) and abs(b60[0]-.005) < 3e-4, f"{b32[1]}/{b32[2]} {100*b32[0]:.1f} %, {b60[1]}/{b60[2]} {100*b60[0]:.2f} %")
print(f"\n{ok}/{n}")
