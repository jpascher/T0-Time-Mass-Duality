#!/usr/bin/env python3
"""
pruef_341_5blade_polynom.py
===========================
Charakteristisches Polynom des 5-Blade-Elements der Ordnung 26 (Dok. 341).

Das 5-Blade-Element ist NICHT die Konstruktion C_f + C_f + (-I_2). Diese hat
(x^3+2x+1)^2 (x+1)^2, das 5-Blade-Element hat
    (x^2-1)(x^3+x^2-x+1)(x^3-x^2-x-1) = (x^2-1)(x^6-x^2-1) = x^8-x^6-x^4+1.
Auf dem sechsdimensionalen Teil erfuellt sein Quadrat y = x^2 die Gleichung y^3 - y = 1.

Gerechnet wird direkt in Cl(6) mit e_i^2 = +1 und Koeffizienten a+bi modulo 3
(Z3C = GF(9)), nur mit der Standardbibliothek.

Autor: Johann Pascher, ORCID 0009-0000-6518-4064
Datum: 29. Dezember 2026
"""
def zmul(u, v): return ((u[0]*v[0] - u[1]*v[1]) % 3, (u[0]*v[1] + u[1]*v[0]) % 3)
def zinv(u): return next((a, b) for a in range(3) for b in range(3) if zmul(u, (a, b)) == (1, 0))
def vorz(x, y):                                   # Vorzeichen beim Ordnen von Blade x * Blade y
    n = 0; x >>= 1
    while x: n += bin(x & y).count("1"); x >>= 1
    return -1 if n & 1 else 1
def sauber(d): return {k: v for k, v in d.items() if v != (0, 0)}
def add(A, B, f=(1, 0)):
    r = dict(A)
    for k, v in B.items():
        w = zmul(f, v); a = r.get(k, (0, 0)); r[k] = ((a[0] + w[0]) % 3, (a[1] + w[1]) % 3)
    return sauber(r)
def mul(A, B):
    r = {}
    for k, v in A.items():
        for l, w in B.items():
            p = zmul(v, w); s = vorz(k, l); a = r.get(k ^ l, (0, 0)); r[k ^ l] = ((a[0] + s*p[0]) % 3, (a[1] + s*p[1]) % 3)
    return sauber(r)
EINS = {0: (1, 0)}
def pot(A, n):
    r = EINS
    for _ in range(n): r = mul(r, A)
    return r
def blade(*idx): return sum(1 << (i - 1) for i in idx)
MINUS = (2, 0)

X = {blade(1, 2): (2, 2), blade(1, 2, 3, 6): (1, 1), blade(1, 2, 5, 6): (1, 2), blade(1, 4, 5, 6): (1, 1), blade(1, 2, 3, 4, 6): (2, 0)}
n = ok = 0
def p(name, b):
    global n, ok; n += 1; ok += bool(b); print(("[ok]  " if b else "[FEHLER]  ") + name)

p("X^26 = 1, X^13 und X^2 nicht", pot(X, 26) == EINS != pot(X, 13) and pot(X, 2) != EINS)
q = lambda k: pot(X, k)
p("x^8 - x^6 - x^4 + 1 verschwindet auf X", add(add(add(q(8), q(6), MINUS), q(4), MINUS), EINS) == {})
def rang(L):
    basis = {}
    for v in L:
        v = dict(v)
        while v:
            k = min(v)
            if k not in basis: f = zinv(v[k]); basis[k] = {a: zmul(f, b) for a, b in v.items()}; break
            v = add(v, basis[k], zmul(MINUS, v[k]))
    return len(basis)
p("kein kleineres Polynom: 1, X, ..., X^7 sind unabhaengig; bei acht Dimensionen ist es damit das charakteristische Polynom", rang([q(k) for k in range(8)]) == 8)
def pmul(a, b):
    r = [0]*(len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = (r[i + j] + x*y) % 3
    return r
f, g = [1, 2, 1, 1], [2, 2, 2, 1]                 # x^3+x^2-x+1 und x^3-x^2-x-1, aufsteigend
p("Zerlegung (x^2-1)(x^3+x^2-x+1)(x^3-x^2-x-1); beide Kubiken ohne Nullstelle in GF(3)", pmul(pmul([2, 0, 1], f), g) == [1, 0, 0, 0, 2, 0, 2, 0, 1] and all(sum(c*x**i for i, c in enumerate(h)) % 3 for h in (f, g) for x in range(3)))
Y = q(2); P = add(pot(Y, 3), Y, MINUS)
p("Y = X^2 hat Ordnung 13, und Y^3 - Y ist der Projektor auf den sechsdimensionalen Teil", pot(Y, 13) == EINS != Y and mul(P, P) == P and P not in ({}, EINS) and mul(P, X) == mul(X, P))
print(f"\n{ok}/{n} bestanden"); raise SystemExit(ok < n)
