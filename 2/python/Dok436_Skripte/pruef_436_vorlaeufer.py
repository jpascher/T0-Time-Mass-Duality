#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pruef_436_vorlaeufer.py -- Dok. 436: Was daran schon bekannt war.

 1. Schalen von D4 gegen 24 * (Summe der ungeraden Teiler) (Jacobi)
 2. Z_D4(s) = 24 * 2^-s * (1 - 2^(1-s)) * zeta(s) * zeta(s-1)
 3. Wert bei s = -1/2 gegen Dok. 314
 4. x^3 - x = 1 modulo p gegen die Koeffizienten von q*prod(1-q^k)(1-q^23k)
 5. Zahl der Runden nach der Formel von Gauss (Dok. 339, 431, 432)
 6. Grundgleichung: in GF(27) ist der Takt die Verschiebung z -> z+1
 7. Plaetze des Rings aus Dok. 431 und die Streckung um Wurzel 3
 8. Ring mit demselben Gitter Z + lambda*Z gegen seine Welle auf dem Gitter
Nur Standardbibliothek.
"""
from collections import Counter
from itertools import product
from math import gamma, isclose, pi, sin

ok = 0


def pruefe(text, bedingung):
    global ok
    assert bedingung, text
    ok += 1
    print(f"ok  {text}")


# 1. Schalen: D4 = ganzzahlige Vektoren mit gerader Summe, Normen 2k
K = 40
c = Counter(sum(x * x for x in v) for v in product(range(-9, 10), repeat=4)
            if sum(v) % 2 == 0)
pruefe("D4 hat nur gerade Normen", all(n % 2 == 0 for n in c))


def sigma(k):
    return sum(d for d in range(1, k + 1) if k % d == 0)


pruefe(f"Schale 2k hat 24*(Summe der ungeraden Teiler von k) Punkte, k = 1..{K}",
       all(c[2 * k] == 24 * sum(d for d in range(1, k + 1, 2) if k % d == 0)
           for k in range(1, K + 1)))

# 2. Koeffizient von (2k)^-s im Produkt: 24*(sigma(k) - 2*sigma(k/2))
pruefe("Koeffizienten des Produkts zeta(s)zeta(s-1) mit Gitterfaktor stimmen",
       all(c[2 * k] == 24 * (sigma(k) - (2 * sigma(k // 2) if k % 2 == 0 else 0))
           for k in range(1, K + 1)))


# 3. Casimir-Punkt
def zeta(s):
    """Riemann-Zeta fuer s > 1 (Euler-Maclaurin), sonst Funktionalgleichung."""
    if s < 1:
        return 2 ** s * pi ** (s - 1) * sin(pi * s / 2) * gamma(1 - s) * zeta(1 - s)
    N = 50
    return (sum(n ** -s for n in range(1, N)) + N ** (1 - s) / (s - 1)
            + N ** -s / 2 + s * N ** (-s - 1) / 12
            - s * (s + 1) * (s + 2) * N ** (-s - 3) / 720)


def z_d4(s):
    return 24 * 2 ** -s * (1 - 2 ** (1 - s)) * zeta(s) * zeta(s - 1)


direkt = sum(24 * sum(d for d in range(1, k + 1, 2) if k % d == 0) * (2 * k) ** -6.0
             for k in range(1, 400))
pruefe("Direktsumme bei s = 6 stimmt auf 1e-9", isclose(direkt, z_d4(6), rel_tol=1e-9))
# Dok. 314 normiert das Gitter auf Kovolumen 1 (D4 hat 2): Faktor 2^(s/2)
wert = 2 ** -0.25 * z_d4(-0.5)
print(f"    Casimir-Punkt: {wert:.7f}  (Dok. 314: -0.2764778)")
pruefe("Wert bei s = -1/2 wie in Dok. 314", abs(wert + 0.2764778) < 1e-7)

# 4. Gleichung und Welle
N = 400
f = [0] * (N + 1)
f[0] = 1
for schritt in (1, 23):
    for n in range(schritt, N + 1, schritt):
        for k in range(N, n - 1, -1):
            f[k] -= f[k - n]
a = [0] + f[:N]
primzahlen = [p for p in range(2, N) if all(p % d for d in range(2, p)) and p != 23]
loes = {p: sum((x ** 3 - x - 1) % p == 0 for x in range(p)) for p in primzahlen}
pruefe(f"Loesungen von x^3-x=1 mod p = 1 + a_p fuer {len(primzahlen)} Primzahlen unter {N}",
       all(loes[p] == 1 + a[p] for p in primzahlen))
pruefe("p = 3, 5, 59: 0, 1, 3 Loesungen", [loes[p] for p in (3, 5, 59)] == [0, 1, 3])


# 5. Runden des Taktes k -> 3k auf den Zahlen ungleich null
def kreise(n):
    m, gesehen, laengen = 3 ** n - 1, set(), Counter()
    for k in range(m):
        if k not in gesehen:
            j, l = k, 0
            while j not in gesehen:
                gesehen.add(j)
                j, l = 3 * j % m, l + 1
            laengen[l] += 1
    return laengen


def gauss(n):
    """Anzahl der Kreise der Laenge n: (1/n) * sum mu(d) 3^(n/d)."""
    def mu(d):
        r, p = 1, 2
        while d > 1:
            if d % p == 0:
                d //= p
                if d % p == 0:
                    return 0
                r = -r
            p += 1
        return r
    return sum(mu(d) * 3 ** (n // d) for d in range(1, n + 1) if n % d == 0) // n


pruefe("drei Ziffern: 2 feste Punkte und 8 Dreierkreise",
       kreise(3) == {1: 2, 3: 8} and gauss(3) == 8)
pruefe("vier Ziffern: 2 + 3 + 18 = 23 Kreise",
       kreise(4) == {1: 2, 2: 3, 4: 18} and gauss(2) == 3 and gauss(4) == 18)

# 6. Grundgleichung in GF(27) = GF(3)[x]/(x^3-x-1), Zahlen als Tripel
def mal(u, v):
    c = [0] * 5
    for i in range(3):
        for j in range(3):
            c[i + j] += u[i] * v[j]
    for g in (4, 3):                      # x^3 = x + 1
        c[g - 2] += c[g]
        c[g - 3] += c[g]
    return tuple(k % 3 for k in c[:3])


def takt(u):
    return mal(u, mal(u, u))


def plus(u, v):
    return tuple((i + j) % 3 for i, j in zip(u, v))


eins = (1, 0, 0)
loesungen = [z for z in product(range(3), repeat=3) if takt(z) == plus(z, eins)]
pruefe("z^3 - z = 1: keine Loesung in GF(3), drei in GF(27)",
       len(loesungen) == 3 and all(z[1:] != (0, 0) for z in loesungen))
pruefe("auf ihnen ist der Takt die Verschiebung um eins",
       all(takt(z) == plus(z, eins) and takt(takt(takt(z))) == z for z in loesungen))
pruefe("T*m = 1 und T + m = 1 mit Ziffern nur fuer T = m = -1",
       [(t, m) for t in range(3) for m in range(3)
        if t * m % 3 == 1 and (t + m) % 3 == 1] == [(2, 2)])

# 7. Ring E: y^2 = x^3 + x^2 - 1 ueber GF(3) und GF(27), mit Fernpunkt
E3 = 1 + sum((y * y - x ** 3 - x * x + 1) % 3 == 0 for x in range(3) for y in range(3))
W = list(product(range(3), repeat=3))
quadrate = Counter(mal(y, y) for y in W)
E27 = 1 + sum(quadrate[plus(plus(takt(x), mal(x, x)), (2, 0, 0))] for x in W)
lam = complex(0.5, 11 ** 0.5 / 2)
pruefe("Plaetze 3 und 36 = Quadrat der Luecke |lambda^n - 1|^2",
       (E3, E27) == (3, 36) and isclose(abs(lam - 1) ** 2, 3)
       and isclose(abs(lam ** 3 - 1) ** 2, 36))
pruefe("|lambda| = Wurzel 3", isclose(abs(lam), 3 ** 0.5))

# 8. Kurve ueber den gewoehnlichen Zahlen mit demselben Gitter:
#    y^2 + y = x^3 - x^2 - 7x + 10. Welle: 1/2 * Summe chi(v) * v * q^(|v|^2)
#    ueber v = a + b*lambda, chi = Vorzeichen (a + 6b | 11).
welle = [0] * N
R = 45
for b_ in range(-R, R + 1):
    for a_ in range(-R, R + 1):
        n = a_ * a_ + a_ * b_ + 3 * b_ * b_
        r = (a_ + 6 * b_) % 11
        if 0 < n < N and r:
            chi = 1 if r in (1, 3, 4, 5, 9) else -1
            welle[n] += chi * (2 * a_ + b_)     # 2*Realteil von v
assert all(w % 4 == 0 for w in welle)
welle = [w // 4 for w in welle]


def punkte(p):
    links = Counter((y * y + y) % p for y in range(p))
    return 1 + sum(links[(x ** 3 - x * x - 7 * x + 10) % p] for x in range(p))


gute = [p for p in range(2, N) if all(p % d for d in range(2, p)) and p != 11]
pruefe(f"Punkte des Rings = p + 1 - (Welle) fuer {len(gute)} Primzahlen unter {N}",
       all(punkte(p) == p + 1 - welle[p] for p in gute))
pruefe("bei p = 3 Betrag 1 wie in Dok. 431", abs(welle[3]) == 1)
print("    Welle:", {p: welle[p] for p in gute[:8]})

print(f"\n{ok}/{ok} Pruefungen bestanden")
