#!/usr/bin/env python3
"""
pruef_045_G_natuerlich.py -- Dok. 045: G aus xi in natürlichen Einheiten.

Form (hbar = c = G = 1, Massen in Planck-Massen):  xi = 2 sqrt(G) m,
also xi_i = 2 m_i,  f_i = xi_i/xi,  G = xi_i^2/(4 m_i^2) = 1.
Leiter (Dok. 383):  m_i = 2 r_i/(pi N) xi^(p_i+4),  N = 10 (Dok. 149, angepasst) oder
N = pi^2 (Zahl der D4-Gitterpunkte in einer Kugel mit Radius f kürzeste Schritte, geteilt durch f^4).
Umrechnung:  G_SI = (hbar c / m_e^2) * (m_e/m_P)^2.
Messwerte nur als Anker m_e und zum Vergleich.
"""
import math

ok = n = 0
def check(name, cond, info=""):
    global ok, n
    n += 1; ok += bool(cond)
    print(f"  [{'OK ' if cond else 'FAIL'}] {name}" + (f"  ({info})" if info else ""))

pi = math.pi; xi = 4 / 30000
hbar, c, MeV = 1.054571817e-34, 299792458.0, 1.602176634e-13
G_mess = 6.67430e-11
mP = math.sqrt(hbar * c / G_mess) * c**2 / MeV            # MeV, nur Vergleich
mess = {"e": 0.51099895, "mu": 105.6583755, "tau": 1776.86}
r = {"e": 4/3, "mu": 16/5, "tau": 25/9}
p = {"e": 3/2, "mu": 1.0, "tau": 2/3}
kg = MeV / c**2
def m(l, N): return 2 * r[l] / (pi * N) * xi**(p[l] + 4)   # in Planck-Massen
def f(l, N): return 2 * m(l, N) / xi

print("1. Form in natürlichen Einheiten")
for l in mess:
    q = mess[l] / mP
    check(f"{l}: xi_i = 2 m_i gibt xi_i^2/(4 m_i^2) = 1", abs((2*q)**2/(4*q**2) - 1) < 1e-12)
m0 = xi / 2
check("Grundmasse m_0 = xi/2 (f = 1): G = xi^2/(4 m_0^2) = 1 und 2 G m_0 = xi",
      abs(xi**2/(4*m0**2) - 1) < 1e-12 and abs(2*m0/xi - 1) < 1e-12)
fm = {l: 2 * (mess[l] / mP) / xi for l in mess}
check("gemessen: f_e = 6,278e-19", abs(fm['e'] - 6.278e-19) < 1e-22, f"{fm['e']:.4e}")
check("gemessen: f_mu = 1,298e-16", abs(fm['mu'] - 1.298e-16) < 1e-19, f"{fm['mu']:.4e}")
check("gemessen: f_tau = 2,183e-15", abs(fm['tau'] - 2.183e-15) < 1e-18, f"{fm['tau']:.4e}")

print("\n2. f_i aus der Leiter")
check("f_e = 16/(3 pi N) xi^(9/2)", all(abs(16/(3*pi*N)*xi**4.5/f('e', N) - 1) < 1e-12 for N in (10, pi**2)))
check("f_i = 4 r_i/(pi N) xi^(p_i+3)", all(abs(4*r[l]/(pi*N)*xi**(p[l]+3)/f(l, N) - 1) < 1e-12 for l in r for N in (10, pi**2)))
check("f_mu/f_e = m_mu/m_e = (12/5) xi^(-1/2) = 207,85, ohne N", all(abs(f('mu', N)/f('e', N) - 12/5*xi**-0.5) < 1e-9 for N in (10, pi**2))
      and abs(12/5*xi**-0.5 - 207.85) < 0.005)
soll = {(10, 'e'): -1.318, (10, 'mu'): -0.803, (10, 'tau'): 0.226,
        (pi**2, 'e'): -0.014, (pi**2, 'mu'): 0.507, (pi**2, 'tau'): 1.550}
for (N, l), s in soll.items():
    d = (m(l, N) * mP / mess[l] - 1) * 100
    check(f"m_{l}/m_P mit N = {N:.4f}: {s:+.2f} %", abs(d - s) < 0.01, f"{d:+.3f} %, f = {f(l, N):.4e}")

print("\n3. G in SI: ein Anker")
def G(l, N): return hbar * c * (m(l, N) / (mess[l] * kg))**2
check("G m_e^2/(hbar c) = 64/(9 pi^2 N^2) xi^11", all(abs(64/(9*pi**2*N**2)*xi**11/m('e', N)**2 - 1) < 1e-12 for N in (10, pi**2)))
for (N, l), s in {(10, 'e'): -2.62, (10, 'mu'): -1.60, (10, 'tau'): 0.45,
                  (pi**2, 'e'): -0.03, (pi**2, 'mu'): 1.02, (pi**2, 'tau'): 3.13}.items():
    d = (G(l, N) / G_mess - 1) * 100
    check(f"G mit Anker m_{l}, N = {N:.4f}: {s:+.2f} %", abs(d - s) < 0.01, f"{G(l, N):.4e}")

print("\n4. Der Umrechnungsfaktor C_conv (Dok. 012)")
K = 74/75
def C(N): return G('e', N) * 4 * mess['e'] / xi**2 / K
check("C_conv = 4 hbar c m_e/(xi^2 m_P^2 K): N = 10 gibt 7,57e-3", abs(C(10) - 7.57e-3) < 5e-6, f"{C(10):.4e}")
check("N = pi^2 gibt 7,775e-3", abs(C(pi**2) - 7.775e-3) < 5e-6, f"{C(pi**2):.4e}")
check("C_conv K = hbar c f_e^2/m_e (zweite Masse und f_e^2 stecken in C_conv)",
      all(abs(C(N)*K / (hbar*c*f('e', N)**2/(mess['e']*kg)**2*mess['e']) - 1) < 1e-12 for N in (10, pi**2)))
check("Dok. 012: 7,7777e-3 gibt 6,6745e-11", abs(xi**2/(4*0.511)*7.7777e-3*K - 6.6745e-11) < 5e-15)

print("\n5. Die Zahl N")
v = 246.21965e3
check("v/E_P mit N = 10: -0,23 %", abs((2*xi**4/(pi*10)*mP/v - 1)*100 + 0.23) < 0.01)
check("v/E_P mit N = pi^2: +1,09 %", abs((2*xi**4/pi**3*mP/v - 1)*100 - 1.09) < 0.01)
def mittel(N): return math.sqrt(sum((m(l, N)*mP/mess[l] - 1)**2 for l in r) / 3) * 100
check("quadratisches Mittel der drei Leptonen: 0,90 % (10) und 0,94 % (pi^2)",
      abs(mittel(10) - 0.90) < 0.01 and abs(mittel(pi**2) - 0.94) < 0.01, f"{mittel(10):.3f} / {mittel(pi**2):.3f}")
check("(pi/2) pi^2 = pi * (pi^2/2), Volumen der Einheitskugel in 4D = pi^2/2",
      abs(pi**2/2 - pi**2/math.gamma(3)) < 1e-14)

print("\n6. pi^2 aus dem D4-Gitter")
def Z(x):
    """Punkte von D4 mit Norm <= 2x: 1 + 24*Summe der ungeraden Teiler aller n <= x (exakt, ganzzahlig)."""
    odd = lambda y: ((y + 1) // 2)**2                     # Summe der ungeraden Zahlen <= y
    s, d = 0, 1
    while d <= x:                                         # Blöcke mit gleichem x//d
        q = x // d; e = x // q
        s += q * (odd(e) - odd(d - 1)); d = e + 1
    return 1 + 24 * s
def Z_direkt(R):
    g = int(math.sqrt(2) * R) + 1; w = range(-g, g + 1)
    return sum(1 for a in w for b in w for k in w for h in w
               if (a + b + k + h) % 2 == 0 and a*a + b*b + k*k + h*h <= 2*R*R)
check("24 kürzeste Schritte", Z(1) - 1 == 24)
check("Formel = direkte Zählung (R = 2, 5, 8)", all(Z(R*R) == Z_direkt(R) for R in (2, 5, 8)), f"{Z(4)}, {Z(25)}, {Z(64)}")
q = Z(7500**2) / 7500**4
check("f = 7500: Z/f^4 = pi^2 auf 1e-8", abs(q / pi**2 - 1) < 1e-8, f"{q:.8f}, relativ {q/pi**2-1:+.1e}")
gitter = lambda min2, kovol: pi**2 / 2 * min2**2 / kovol  # N = V4 * (kürzester Schritt)^4 / Kovolumen
check("D4: pi^2; Z^4: pi^2/2 = 4,93; A4: 2 pi^2/sqrt5 = 8,83",
      abs(gitter(2, 2) - pi**2) < 1e-12 and abs(gitter(1, 1) - 4.93) < 0.01 and abs(gitter(2, math.sqrt(5)) - 8.83) < 0.01)
Ne = 10 * m('e', 10) * mP / mess['e']
check("vom Elektron verlangt: N = 9,868", abs(Ne - 9.868) < 0.001, f"{Ne:.4f}")
check("Leiter allein: mu/e +0,52 %, tau/e +1,56 %", abs((m('mu',10)/m('e',10)/(mess['mu']/mess['e'])-1)*100-0.52) < 0.01
      and abs((m('tau',10)/m('e',10)/(mess['tau']/mess['e'])-1)*100-1.56) < 0.01)
check("nacktes v mit pi^2: 248,9 GeV; mal 74/75: -0,26 %", abs(2*xi**4/pi**3*mP/1e3 - 248.9) < 0.05
      and abs((2*xi**4/pi**3*mP/v*74/75 - 1)*100 + 0.26) < 0.01)
check("G = 64/(9 pi^6) xi^11 hbar c/m_e^2 = 6,672e-11",
      abs(64/(9*pi**6)*xi**11*hbar*c/(mess['e']*kg)**2 - 6.672e-11) < 5e-15)

print("Einheiten: Exponenten von (kg, m, s)")
J, hq, cq, G_, kg_, eins_ = (1, 2, -2), (1, 2, -1), (0, 1, -1), (-1, 3, -2), (1, 0, 0), (0, 0, 0)
mal = lambda *v: tuple(map(sum, zip(*v)))
hoch = lambda v, k: tuple(x * k for x in v)
check("hbar c/m^2: J s * m/s / kg^2 = m^3 kg^-1 s^-2", mal(J, (0, 0, 1)) == hq and mal(hq, cq, hoch(kg_, -2)) == G_)
check("Planck-Masse sqrt(hbar c/G) in kg", hoch(mal(hq, cq, hoch(G_, -1)), 0.5) == kg_)
check("xi = 2 m sqrt(G/(hbar c)) ist eine reine Zahl", mal(kg_, hoch(mal(G_, hoch(mal(hq, cq), -1)), 0.5)) == eins_)
check("C_conv K = hbar c f_e^2/m_e in m^3 s^-2, geteilt durch m_e in kg wieder G", mal(hq, cq, hoch(kg_, -1)) == (0, 3, -2) and mal((0, 3, -2), hoch(kg_, -1)) == G_)
u1, u2, u3 = xi**11, 64 / (9 * pi**6), hbar * c / (mess['e'] * kg)**2
check("Schritte: xi^11 = 2,368e-43; 64/(9 pi^6) = 7,397e-3; Produkt 1,751e-45", abs(u1/2.368e-43 - 1) < 3e-4 and abs(u2/7.397e-3 - 1) < 1e-4 and abs(u1*u2/1.751e-45 - 1) < 3e-4, f"{u1:.4e}, {u2:.4e}, {u1*u2:.4e}")
check("hbar c = 3,1615e-26 J m, m_e = 9,1094e-31 kg, hbar c/m_e^2 = 3,8100e34; mal 1,751e-45 = 6,672e-11", abs(hbar*c/3.1615e-26 - 1) < 2e-5 and abs(mess['e']*kg/9.1094e-31 - 1) < 1e-5 and abs(u3/3.8100e34 - 1) < 2e-5 and abs(u1*u2*u3 - 6.672e-11) < 5e-15, f"{hbar*c:.5e}, {mess['e']*kg:.5e}, {u3:.5e}")

print(f"\nErgebnis: {ok}/{n}")
raise SystemExit(ok != n)
