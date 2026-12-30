#!/usr/bin/env python3
"""Pruefskript zu Dok. 431 (FFGFT pur). Alles wird abgezaehlt oder mit ganzen Zahlen gerechnet; kein Messwert, kein xi als Eingang (Messwerte nur am Ende von Teil 8 zum Vergleich).
Teil 1  Innen: Paare T*m=1, Takt x -> x^3, Spur.              Teil 2  Grundgleichung z^3-z = T+m: Loesungen, zwoelf Symmetrien, T^4 mit Dreiheit.
Teil 3  Innen zaehlen, aussen messen: Plaetze = Luecke^2.     Teil 4  D4 traegt Dreiheit und Takt zugleich.
Teil 5  Vier Takte: Satz 5 mit vollstaendigem Beweis.         Teil 6  75, 7500 und xi (Satz 6); was sonst haette herauskommen koennen.
Teil 7  Form der Massenformel, 2/3 und 2/9 als Zahlen, kein Winkel im Bogenmass; die Rechnungen aus dem Abschnitt zum Nachrechnen.
Teil 8  Verhaeltnisse der Massen, alpha und G als reine Zahlen; Einheiten; wie nahe an der Messung und wie leicht zufaellig zu treffen.
Aufruf: python3 pruef_431_ffgft_pur.py  (nur Standardbibliothek, unter einer Minute)"""
import sys, time
from collections import Counter
from fractions import Fraction as Fr
from functools import reduce
from itertools import product
from math import acos, cos, degrees, gcd, log, pi, sqrt
T0 = time.time(); ok = n_ = 0
def p(name, b, info=""):
    global ok, n_; n_ += 1; ok += bool(b)
    print(("[ok]  " if b else "[FEHLER]  ") + name + (": " + str(info) if info != "" else ""), flush=True)

class GF:
    """Koerper mit 3^n Zahlen. Zahl = Ziffern zur Basis 3, Malnehmen ueber Logarithmen."""
    def __init__(s, n):
        s.n, s.q = n, 3**n
        for c in product(range(3), repeat=n):
            if c[0] == 0: continue
            red = [-x % 3 for x in c]; d = [1] + [0] * (n - 1); tab = []; da = set()
            while tuple(d) not in da:
                da.add(tuple(d)); tab.append(sum(x * 3**i for i, x in enumerate(d)))
                h = d[-1]; d = [(a + h * b) % 3 for a, b in zip([0] + d[:-1], red)]
            if len(tab) == s.q - 1: break
        s.exp, s.log = tab, {a: i for i, a in enumerate(tab)}
        assert len(s.log) == s.q - 1
    def add(s, a, b):
        r, k = 0, 1
        while a or b: r += (a % 3 + b % 3) % 3 * k; a //= 3; b //= 3; k *= 3
        return r
    def neg(s, a): return s.add(a, a)
    def mul(s, a, b): return 0 if a == 0 or b == 0 else s.exp[(s.log[a] + s.log[b]) % (s.q - 1)]
    def inv(s, a): return s.exp[-s.log[a] % (s.q - 1)]
    def takt(s, a): return 0 if a == 0 else s.exp[3 * s.log[a] % (s.q - 1)]
    def spur(s, a):
        r = t = a
        for _ in range(s.n - 1): t = s.takt(t); r = s.add(r, t)
        return r
    def quad(s, a): return 0 if a == 0 else 1 - 2 * (s.log[a] % 2)
W = {n: GF(n) for n in range(1, 7)}

print("== Teil 1: Innen")
p("zwei Ziffern: -1 = +1 und jede Zahl ist ihr eigener Kehrwert; drei Ziffern: -1 ist von +1 verschieden", (-1) % 2 == 1 and (-1) % 3 != 1)
for n in (1, 2, 3, 4):
    F = W[n]; I = {a: F.inv(a) for a in range(1, F.q)}
    p(f"3^{n} Zahlen: jede ausser 0 hat genau einen Partner T = 1/m, eigene Partner sind nur +1 und -1", all(F.mul(a, b) == 1 for a, b in I.items()) and sorted(a for a in I if I[a] == a) == [1, 2])
p("T und m verschieden gibt es ab 3^2 Zahlen: 3 Paare, dann 12 und 39", [(W[n].q - 3) // 2 for n in (1, 2, 3, 4)] == [0, 3, 12, 39])
p("in 3^2 Zahlen gibt es eine mit i*i = -1, in 3^3 keine", any(W[2].mul(a, a) == 2 for a in range(9)) and not any(W[3].mul(a, a) == 2 for a in range(27)))
p("nach n Takten ist jede Zahl wieder da, und keine Zahl kleiner als n genuegt fuer alle", all(all(reduce(lambda x, _: F.takt(x), range(n), a) == a for a in range(F.q)) and max(next(k for k in range(1, n + 1) if reduce(lambda x, _: F.takt(x), range(k), a) == a) for a in range(F.q)) == n for n, F in W.items() if n < 6))
p("der Takt laesst +, * und T*m = 1 stehen (3^3 Zahlen, alle Paare)", all(W[3].takt(W[3].add(a, b)) == W[3].add(W[3].takt(a), W[3].takt(b)) and W[3].takt(W[3].mul(a, b)) == W[3].mul(W[3].takt(a), W[3].takt(b)) for a in range(27) for b in range(27)))
p("innen gibt es keine Drittelphase: x^3 = 1 nur fuer x = 1 (bis 3^6 Zahlen)", all([a for a in range(1, F.q) if F.takt(a) == 1] == [1] for F in W.values()))
for n in (2, 3, 4):
    F = W[n]; c = [a for a in range(F.q) if all(F.spur(F.mul(a, F.takt(x))) == F.spur(F.mul(a, x)) for x in range(F.q))]
    p(f"3^{n}: die Spur ist bis auf das Vorzeichen die einzige additive Groesse, die der Takt nicht aendert", c == [0, 1, 2])
p("Satz 1: 1+1+1 ist innen 0, aussen 3; eine positive Zahl mit x^(q-1) = 1 ist 1", (1 + 1 + 1) % 3 == 0 and all((x**8 == 1) == (x == 1) for x in (Fr(1, 2), Fr(1), Fr(3, 2), Fr(2))))

print("== Teil 2: die Grundgleichung z^3 - z = T + m")
def verteilung(F, a=1):
    c = Counter(F.spur(F.add(F.mul(a, F.inv(m)), m)) for m in range(1, F.q)); return (c[0], c[1], c[2])
V = {n: verteilung(F) for n, F in W.items()}; P_ = {n: v[0] - v[1] for n, v in V.items()}
p("Paare mit Spur 0, +1, -1 der Summe T+m", list(V.values()) == [(0, 1, 1), (6, 1, 1), (14, 6, 6), (22, 29, 29), (60, 91, 91), (236, 246, 246)], list(V.values()))
p("Phasensummen P_n (Drittelphasen aller Paare)", list(P_.values()) == [-1, 5, 8, -7, -31, -10], list(P_.values()))
def loes(F, c=0):
    z = Counter(F.add(F.takt(w), F.neg(w)) for w in range(F.q)); return sum(z[F.add(F.add(m, F.inv(m)), c)] for m in range(1, F.q))
L = {n: loes(F) for n, F in W.items()}
p("Loesungen (T, m, z), mit den zwei Enden T = 0 und m = 0: 3^n + 1 + 2 P_n", all(L[n] + 2 == 3**n + 1 + 2 * P_[n] for n in W), [L[n] + 2 for n in W])
F = W[4]; C = [(T, F.inv(T), z) for T in range(1, 81) for z in range(81) if F.add(F.takt(z), F.neg(z)) == F.add(T, F.inv(T))]; S = set(C)
sym = [lambda T, m, z, b=b, t=t, v=v: (lambda x: tuple(F.neg(y) for y in x) if v else x)(((m, T) if t else (T, m)) + (F.add(z, b),)) for b in range(3) for t in (0, 1) for v in (0, 1)]
bild = {tuple(g(*c) for c in C) for g in sym}
p("zwoelf Symmetrien: z um 1 verschieben, T und m tauschen, alle Vorzeichen umkehren", len(bild) == 12 and all(set(b) == S for b in bild))
F = W[6]; br = [z for z in range(F.q) if F.add(F.mul(*[F.add(F.takt(z), F.neg(z))] * 2), 2) == 0]; U = 'u'
sub = lambda a, b: F.add(a, F.neg(b))
def bilde(M, z):
    a, b, c, d = M
    if z == U: return U if c == 0 else F.mul(a, F.inv(c))
    o, u = F.add(F.mul(a, z), b), F.add(F.mul(c, z), d); return U if u == 0 else F.mul(o, F.inv(u))
def nach01u(x):
    k, l = sub(x[1], x[2]), sub(x[1], x[0]); return (k, F.neg(F.mul(k, x[0])), l, F.neg(F.mul(l, x[2])))
def mm(X, Y): return tuple(F.add(F.mul(X[i], Y[j]), F.mul(X[i + 1], Y[j + 2])) for i in (0, 2) for j in (0, 1))
G = set()
for q in product(br, repeat=3):
    if len(set(q)) == 3:
        a, b, c, d = nach01u(q); M = mm((d, F.neg(b), F.neg(c), a), nach01u(br[:3]))
        if all(bilde(M, z) in br for z in br): k = F.inv(next(x for x in M if x)); G.add(tuple(F.mul(x, k) for x in M))
p("mehr gibt es nicht: die 6 Verzweigungspunkte lassen 6 Abbildungen der z-Geraden zu, mal Tausch von T und m", len(br) == 6 and len(G) == 6)
p("Geschlecht 2 auf beiden Wegen (6 Verzweigungspunkte; Dreierueberlagerung mit zwei Enden), also vier Richtungen", (6 - 2) // 2 == 2 and (3 * (-2) + 2 * (3 - 1) * 2 + 2) // 2 == 2)
p("mit p Ziffern waeren es 2(p-1) Richtungen: 2, 4, 8 fuer p = 2, 3, 5", [2 * ((p_ * (-2) + 2 * (p_ - 1) * 2 + 2) // 2) for p_ in (2, 3, 5)] == [2, 4, 8])
p("1 + A + A^2 = 0: ueber jedem Paar liegen z, z+1, z+2; die drei Verschiebungen zusammen haben 3(3^n+1) Punkte", all(sum(loes(W[n], next(x for x in range(W[n].q) if W[n].spur(x) == c)) for c in range(3)) + 6 == 3 * (3**n + 1) for n in range(1, 7)))
p("Tausch T <-> m ist die Punktspiegelung: zu jedem z gehoeren genau T und 1/T als Loesungen von x^2 - (z^3-z)x + 1 = 0", all(len({c[0] for c in C if c[2] == z} | {c[1] for c in C if c[2] == z}) == len([c for c in C if c[2] == z]) for z in range(81)))
def det(M):
    M = [[Fr(x) for x in r] for r in M]; d = Fr(1); N = len(M)
    for i in range(N):
        k = next((r for r in range(i, N) if M[r][i] != 0), None)
        if k is None: return 0
        if k != i: M[i], M[k] = M[k], M[i]; d = -d
        d *= M[i][i]
        for r in range(i + 1, N): f = M[r][i] / M[i][i]; M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    return d
A = [[0, -1, 0, 0], [1, -1, 0, 0], [0, 0, 0, -1], [0, 0, 1, -1]]; E4 = [[int(i == j) for j in range(4)] for i in range(4)]
mult = lambda X, Y: [[sum(a * b for a, b in zip(r, s)) for s in zip(*Y)] for r in X]
p("A auf vier Richtungen: A^2 + A + 1 = 0, neun Fixpunkte; Punktspiegelung: sechzehn", mult(A, A) == [[-A[i][j] - E4[i][j] for j in range(4)] for i in range(4)] and abs(det([[E4[i][j] - A[i][j] for j in range(4)] for i in range(4)])) == 9 and det([[2 * E4[i][j] for j in range(4)] for i in range(4)]) == 16)

print("== Teil 3: innen zaehlen, aussen messen")
def plaetze(F, a6=-1):
    N = 1
    for x in range(F.q): x2 = F.mul(x, x); N += 1 + F.quad(F.add(F.add(F.takt(x), x2), a6 % 3))
    return N
def zmul(u, v, t=1): return (u[0] * v[0] - 3 * u[1] * v[1], u[0] * v[1] + u[1] * v[0] + t * u[1] * v[1])
def zpot(n, t=1):
    r = (1, 0)
    for _ in range(n): r = zmul(r, (0, 1), t)
    return r
norm = lambda u, t=1: u[0]**2 + t * u[0] * u[1] + 3 * u[1]**2
luecke = lambda n, t=1: norm((zpot(n, t)[0] - 1, zpot(n, t)[1]), t)
N = {n: plaetze(F) for n, F in W.items()}
p("Satz 3: Plaetze auf E = 3^n + 1 + P_n = |a^n - 1|^2", all(N[n] == 3**n + 1 + P_[n] == luecke(n) for n in W) and list(N.values()) == [3, 15, 36, 75, 213, 720], list(N.values()))
p("mit x = z^2 - 1 und y = T - m liegt jede Loesung der Grundgleichung auf E (3^4 Zahlen)", all(F4.mul(y, y) == F4.add(F4.add(F4.takt(x), F4.mul(x, x)), 2) for F4 in (W[4],) for T, m, z in C for x, y in ((F4.add(F4.mul(z, z), 2), F4.add(T, F4.neg(m))),)))
class E:
    """y^2 = x^3 + x^2 - 1; None ist der Start."""
    def __init__(s, F): s.F = F
    def alle(s):
        F = s.F; w = {}
        for y in range(F.q): w.setdefault(F.mul(y, y), []).append(y)
        return [None] + [(x, y) for x in range(F.q) for y in w.get(F.add(F.add(F.takt(x), F.mul(x, x)), 2), [])]
    def add(s, P, Q):
        F = s.F
        if P is None or Q is None: return Q if P is None else P
        if P[0] == Q[0]:
            if F.add(P[1], Q[1]) == 0: return None
            l = F.mul(F.mul(2, P[0]), F.inv(F.mul(2, P[1])))
        else: l = F.mul(F.add(Q[1], F.neg(P[1])), F.inv(F.add(Q[0], F.neg(P[0]))))
        x = F.add(F.add(F.mul(l, l), 2), F.neg(F.add(P[0], Q[0]))); return (x, F.add(F.mul(l, F.add(P[0], F.neg(x))), F.neg(P[1])))
    def mal(s, k, P):
        if k < 0: k, P = -k, P and (P[0], s.F.neg(P[1]))
        R = None
        while k:
            if k & 1: R = s.add(R, P)
            P = s.add(P, P); k >>= 1
        return R
    def takt(s, P): return P and (s.F.takt(P[0]), s.F.takt(P[1]))
Er = {n: E(W[n]) for n in range(1, 6)}; Al = {n: e.alle() for n, e in Er.items()}
p("Takt^2 - Takt + 3 = 0 auf allen Plaetzen bis 3^5 (daher a^2 = a - 3)", all(e.add(e.add(e.takt(e.takt(P)), e.mal(-1, e.takt(P))), e.mal(3, P)) is None for n, e in Er.items() for P in Al[n]))
F8 = GF(8); z8 = Counter(F8.add(F8.takt(w), F8.neg(w)) for w in range(F8.q)); L[8] = sum(z8[F8.add(m, F8.inv(m))] for m in range(1, F8.q))
p("Plaetze auf T^4 = N_n^2 (n = 1 bis 4, aus den Loesungszahlen fuer n und 2n)", all(((L[n] + 2)**2 + L[2 * n] + 2) // 2 - 3**n == N[n]**2 for n in (1, 2, 3, 4)), [N[n]**2 for n in (1, 2, 3, 4)])
p("aussen: |a|^2 = 3, Winkel 73,22 Grad", norm((0, 1)) == 3 and abs(degrees(acos(1 / (2 * sqrt(3)))) - 73.2213) < 1e-4)
u = zmul((0, 1), (0, 1))                                      # a/a' = a^2/3, a' = 1 - a
p("die Drehung schliesst nie: a/a' erfuellt 3x^2 + 5x + 3 = 0, ist keine ganze algebraische Zahl und daher keine Einheitswurzel", (lambda x2, x: tuple(3 * Fr(r, 9) + 5 * Fr(s, 3) for r, s in zip(x2, x)))(zmul(u, u), u) == (-3, 0) and gcd(gcd(3, 5), 3) == 1)
p("eine einzige Gitterform zur Diskriminante -11: x^2 + xy + 3y^2", [(a, b, c) for a in range(1, 3) for b in range(-a + 1, a + 1) for c in range(a, 9) if b * b - 4 * a * c == -11 and not (a == c and b < 0)] == [(1, 1, 3)])
a1, a2, a3, a4, a6 = 0, -1, 1, -7, 10; b2, b4, b6 = a1**2 + 4 * a2, 2 * a4 + a1 * a3, a3**2 + 4 * a6; b8 = a1**2 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3**2 - a4**2
D = -b2**2 * b8 - 8 * b4**3 - 27 * b6**2 + 9 * b2 * b4 * b6
z3 = 1 + sum((y * y + y - (x**3 - x**2 - 7 * x + 10)) % 3 == 0 for x in range(3) for y in range(3))
p("der Aussentorus als Kurve y^2 + y = x^3 - x^2 - 7x + 10: j = -32768 = -32^3; bei 3 bis auf Spiegelung dieselbe Platzzahl", Fr((b2**2 - 24 * b4)**3, D) == -32768 and z3 in (3, 5), z3)

print("== Teil 4: das Gitter D4")
def quat(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
H = Fr(1, 2); qd, hd, eins = (-H, H, H, H), (H, 3 * H, H, H), (1, 0, 0, 0)
plus = lambda *v: tuple(map(sum, zip(*v))); mal = lambda c, v: tuple(c * x for x in v); n2 = lambda v: sum(x * x for x in v)
dreh, takt4 = lambda v: quat(qd, v), lambda v: quat(v, hd)
wz = [v for v in product((-1, 0, 1), repeat=4) if sum(map(abs, v)) == 2]; imD4 = lambda v: all(Fr(x).denominator == 1 for x in v) and sum(v) % 2 == 0
p("Dreiheit x -> qx mit q^2+q+1 = 0, Takt x -> xh mit h^2-h+3 = 0", plus(quat(qd, qd), qd, eins) == (0, 0, 0, 0) == plus(quat(hd, hd), mal(-1, hd), mal(3, eins)))
p("beide bilden D4 in sich ab und vertauschen; die Dreiheit ordnet die 24 Wurzeln um, der Takt streckt alle Laengen^2 auf das Dreifache", len(wz) == 24 and all(imD4(dreh(v)) and imD4(takt4(v)) and dreh(takt4(v)) == takt4(dreh(v)) and n2(dreh(v)) == n2(v) and n2(takt4(v)) == 3 * n2(v) for v in wz) and {tuple(dreh(v)) for v in wz} == set(wz))
v0 = (0, -1, 0, 1)
p("Satz 4: aus v = (0,-1,0,1) entsteht mit v, qv, vh, qvh ganz D4 (Zelle 2 wie D4 selbst); sechs der 24 Wurzeln leisten das", abs(det([v0, dreh(v0), takt4(v0), dreh(takt4(v0))])) == 2 and sum(abs(det([v, dreh(v), takt4(v), dreh(takt4(v))])) == 2 for v in wz) == 6)
Bd = [(1, 1, 0, 0), (1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1)]
def fix4(n):
    M = []
    for b in Bd:
        x = b
        for _ in range(n): x = takt4(x)
        M.append(plus(x, mal(-1, b)))
    return abs(det(M)) / abs(det(Bd))
p("Plaetze auf R^4/D4 = N_n^2 (n = 1 bis 6)", [fix4(n) for n in range(1, 7)] == [N[n]**2 for n in range(1, 7)], [int(fix4(n)) for n in range(1, 7)])
# Zahlbereich a + b w + (c + d w) l: eindeutige Zerlegung (Klassenzahl 1). Schranke 24/256 (4/Pi)^2 33 = 5,02: nur Primideale ueber 2 (Norm 4) und 3 (Norm 3) sind zu pruefen.
kron = lambda X, Y: [[X[i][j] * Y[k][l] for j in range(2) for l in range(2)] for i in range(2) for k in range(2)]
I2, Mw, Ml = [[1, 0], [0, 1]], [[0, -1], [1, -1]], [[0, -3], [1, 1]]
K4 = [kron(I2, I2), kron(I2, Mw), kron(Ml, I2), kron(Ml, Mw)]
nl = {abs(det([[sum(c * K[i][j] for c, K in zip(x, K4)) for j in range(4)] for i in range(4)])) for x in product(range(-2, 3), repeat=4)}
p("eindeutige Zerlegung im Zahlbereich: es gibt Zahlen der Norm 3 und 4, keine Primideale der Norm 5, und die Minkowski-Schranke ist kleiner als 5,5 (weil Pi > 3)", {3, 4} <= nl and all((x * x + 3) % 5 and (x * x - 33) % 5 for x in range(5)) and Fr(24, 256) * Fr(4, 3)**2 * 33 == Fr(11, 2))
MA = [[Fr(x) for x in r] for r in A]; e4 = E4; fm = kron(Ml, I2); am = kron(I2, Mw)            # Formen g mit A^T g A = g, F^T g F = 3 g
def rang(M):
    M = [[Fr(x) for x in r] for r in M]; rk = 0
    for c in range(len(M[0])):
        k = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if k is None: continue
        M[rk], M[k] = M[k], M[rk]
        for i in range(rk + 1, len(M)): f = M[i][c] / M[rk][c]; M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk
idx = [(i, j) for i in range(4) for j in range(i, 4)]; gl = []
for M, s in ((am, 1), (fm, 3)):
    for k, l in idx: gl.append([(M[i][k] * M[j][l] + (M[j][k] * M[i][l] if i != j else 0)) - s * int((i, j) == (k, l)) for i, j in idx])
p("Masse, in denen die Dreiheit alle Laengen laesst und der Takt alle um Wurzel 3 streckt: zwei freie Zahlen, also eine Schar mit einem Verhaeltnis", len(idx) - rang(gl) == 2, len(idx) - rang(gl))
eh = [u for u in product((-1, 0, 1), repeat=4) if n2(u) == 1] + [tuple(Fr(s, 2) for s in u) for u in product((1, -1), repeat=4)]
p("die zweite Dreiheit tau = links mal rechts vertraegt sich nicht mit dem Takt: keine der acht rechten Haelften vertauscht mit h", len([u for u in eh if plus(quat(u, u), u, eins) == (0, 0, 0, 0)]) == 8 and [u for u in eh if quat(u, hd) == quat(hd, u)] in ([(1, 0, 0, 0), (-1, 0, 0, 0)], [(-1, 0, 0, 0), (1, 0, 0, 0)]))

# Der Einwand: Vorzeichen umkehren. Zuerst alle laengentreuen Abbildungen von D4 (Bilder der vier Basisvektoren).
ip = lambda u, v: sum(x * y for x, y in zip(u, v)); iso = [[]]
for k in range(4): iso = [b + [w] for b in iso for w in wz if all(ip(b[j], w) == ip(Bd[j], Bd[k]) for j in range(k))]
def koord(v):                                                 # v = c1 b1 + ... + c4 b4
    c4_ = -v[3]; c3 = c4_ - v[2]; r = v[1] - c3; return (Fr(v[0] + r) / 2, Fr(v[0] - r) / 2, c3, c4_)
bild4 = lambda b, v: plus(*[mal(c, w) for c, w in zip(koord(v), b)])
assert all(plus(*[mal(c, w) for c, w in zip(koord(v), Bd)]) == v for v in wz)
mitTakt = [b for b in iso if all(bild4(b, takt4(Bd[k])) == takt4(b[k]) for k in range(4))]
kehrt = [b for b in mitTakt if all(dreh(bild4(b, dreh(Bd[k]))) == b[k] for k in range(4))]
p("D4 hat 1152 laengentreue Abbildungen, 24 vertauschen mit dem Takt, keine davon kehrt die Dreiheit um: das Umkehren aller Vorzeichen aendert dort Laengen", (len(iso), len(mitTakt), len(kehrt)) == (1152, 24, 0))
# Das Umkehren aller Vorzeichen auf dem Gitter Z[w] x Z[l]: vertauscht mit dem Takt, kehrt die Dreiheit um, zweimal ist nichts, und laesst den Abstand der beiden Enden stehen (Teil 7).
mm4 = lambda X, Y: [[sum(a * b for a, b in zip(r, s)) for s in zip(*Y)] for r in X]; tr = lambda X: [list(r) for r in zip(*X)]
lk = lambda *w: [[sum(c * M[i][j] for c, M in w) for j in range(4)] for i in range(4)]
sg = mm4(lk((4, K4[0]), (3, K4[1]), (-2, K4[3])), kron(I2, [[1, -1], [0, -1]]))
B0 = [[8, -4, 4, 9], [-4, 8, -13, 4], [4, -13, 24, -12], [9, 4, -12, 24]]
zw = {tuple(map(tuple, mm4(lk((v, M)), g))) for v in (1, -1) for M in (e4, am, mm4(am, am)) for g in (e4, sg)}
p("die zwoelf Symmetrien auf T^4: zwoelf verschiedene ganzzahlige Matrizen, alle vertauschen mit dem Takt, abgeschlossen", len(zw) == 12 and all(mm4(g, fm) == mm4(fm, g) for g in zw) and all(tuple(map(tuple, mm4(g, h))) in zw for g in zw for h in zw) and mm4(mm4(sg, am), sg) == mm4(am, am))
gl2 = gl + [[(sg[i][k] * sg[j][l] + (sg[j][k] * sg[i][l] if i != j else 0)) - int((i, j) == (k, l)) for i, j in idx] for k, l in idx]
wl = lk((2, fm), (-1, e4)); wi = lk((Fr(-1, 11), wl))         # (2l-1)^2 = -11
al = mm4(tr(wi), B0)
p("genau ein Mass laesst die Laengen unter allen zwoelf gleich; es gehoert zur Flaeche selbst (ganzzahlige schiefe Form mit Determinante 1)", len(idx) - rang(gl2) == 1 and all(mm4(mm4(tr(M), B0), M) == lk((s, B0)) for M, s in ((am, 1), (sg, 1), (fm, 3))) and mm4(wl, wl) == lk((-11, e4)) and al == lk((-1, tr(al))) and all(Fr(x).denominator == 1 for r in al for x in r) and abs(det(al)) == 1)
def minor(M, i): return det([[M[a][b] for b in range(4) if b != i] for a in range(4) if a != i])
gr = [max(g for g in range(20) if g * g * det(B0) <= 4 * minor(B0, i)) for i in range(4)]    # |x_i|^2 <= Norm * (B^-1)_ii
kz = Counter(sum(B0[i][j] * x[i] * x[j] for i in range(4) for j in range(4)) for x in product(*[range(-g, g + 1) for g in gr])); kz = {k: v for k, v in kz.items() if 0 < k <= 4}
p("seine Packung ist lockerer als die von D4: pi^2/22 = 0,449 statt pi^2/16 = 0,617", kz == {4: 12} and det(B0) == 121 and det([[ip(a, b) for b in Bd] for a in Bd]) == 4, (round(9.8696044 / 2 / 11, 3), round(9.8696044 / 2 * Fr(1, 4) / 2, 3)))

mod3 = lambda M, x: tuple(sum(a * b for a, b in zip(r, x)) % 3 for r in M); dr = list(product(range(3), repeat=4))   # Punkte x/3 des Aussentorus
fixA = [x for x in dr if mod3(am, x) == x]
p("neun Fixpunkte der Dreiheit aussen, innen drei: der Takt legt aussen je drei davon zusammen, innen ist er umkehrbar (ebenso 81 Drittelpunkte aussen, 9 innen)", (len(fixA), len({mod3(fm, x) for x in fixA}), len({mod3(fm, x) for x in dr})) == (9, 3, 9))

def rang(Z_):
    Z_ = [list(map(Fr, z_)) for z_ in Z_]; r_ = 0
    for s_ in range(len(Z_[0])):
        i_ = next((i for i in range(r_, len(Z_)) if Z_[i][s_]), None)
        if i_ is None: continue
        Z_[r_], Z_[i_] = Z_[i_], Z_[r_]
        for i in range(len(Z_)):
            if i != r_ and Z_[i][s_]: f_ = Z_[i][s_] / Z_[r_][s_]; Z_[i] = [a_ - f_ * b_ for a_, b_ in zip(Z_[i], Z_[r_])]
        r_ += 1
    return r_
ei = [tuple(int(i == j) for j in range(4)) for i in range(4)]
ks_ = [lambda v, e=e: quat(e, v) for e in ei[1:]] + [lambda v, e=e: quat(v, e) for e in ei[1:]]      # sechs Drehungen: drei von links, drei von rechts
frei_ = lambda *Ab: 6 - rang([[x for M_ in Ab for e in ei for x in plus(k_(M_(e)), mal(-1, M_(k_(e))))] for k_ in ks_])
p("von den sechs Drehungen vertauschen vier mit der Dreiheit, vier mit dem Takt und zwei mit beiden", (frei_(dreh), frei_(takt4), frei_(dreh, takt4)) == (4, 4, 2))
print("== Teil 5: vier Takte")
def runde(n, t=1):
    s, q = (0, 0), (1, 0)
    for _ in range(n): s = (s[0] + q[0], s[1] + q[1]); q = zmul(q, (0, 1), t)
    return s
p("Satz 5: 1 + a + a^2 + a^3 = -5", runde(4) == (-5, 0))
p("dasselbe auf allen Plaetzen bis 3^5: P + Takt P + Takt^2 P + Takt^3 P = -5 P", all(e.add(e.add(P, e.takt(P)), e.takt(e.takt(e.add(P, e.takt(P))))) == e.mal(-5, P) for n, e in Er.items() for P in Al[n]))
f2 = mm4(fm, fm); st = lk((1, e4), (1, fm), (1, f2), (1, mm4(f2, fm))); f4 = mm4(f2, f2)
p("und auf ganz T^4 ist die Rundensumme das Malnehmen mit -5", st == lk((-5, e4)))
def y_folge(N, M):
    y = [0, 0]
    while len(y) <= N: y.append((1 - 3 * y[-2] + y[-1]) % M)
    return y
yy = [0, 0]
while len(yy) <= 5000: yy.append(1 - 3 * yy[-2] + yy[-1])
p("die Folge y_(n+2) = 1 - 3 y_n + y_(n+1) ist der a-Anteil der Rundensumme (n bis 200)", all(runde(n)[1] == yy[n] for n in range(201)))
x, per = (0, 1), 1
while (x[0] % 23, x[1] % 23) != (1, 0): x = zmul(x, (0, 1)); x = (x[0] % 23, x[1] % 23); per += 1
y1, y2 = y_folge(40, 23), y_folge(40, 23**2)
p("kein anderes n: a^22 = 1 modulo 23, und modulo 23 verschwindet y_n nur fuer n = 0, 1, 4 (mod 22)", per == 22 and [n for n in range(22) if y1[n] == 0] == [0, 1, 4])
p("und in diesen drei Klassen nur einmal: y_(n+22)/23 ist fuer n = 0, 1, 4 nicht durch 23 teilbar", all(y2[n + 22] % 23 == 0 and y2[n + 22] // 23 % 23 for n in (0, 1, 4)), [y2[n + 22] // 23 for n in (0, 1, 4)])
p("direkte Probe bis n = 5000", [n for n in range(2, 5001) if yy[n] == 0] == [4])
p("Luecke nach vier Takten = -5 mal Luecke nach einem; 75 = 25 * 3", (zpot(4)[0] - 1, zpot(4)[1]) == (5, -5) and N[4] == 25 * N[1])
e = Er[4]; o = Counter(next(k for k in range(1, 76) if e.mal(k, P) is None) for P in Al[4])
p("die 75 Plaetze: 25 davon werden mit 5 multipliziert zum Start; nach hoechstens 15 Schritten schliesst sich jeder Weg", sum(v for k, v in o.items() if 5 % k == 0) == 25 and max(o) == 15 and all(15 % k == 0 for k in o), dict(sorted(o.items())))
def s4(t, q):                                                 # 1 + l + l^2 + l^3 mit l^2 = t l - q, als (ganzer Anteil, l-Anteil)
    s, x = (0, 0), (1, 0)
    for _ in range(4): s = (s[0] + x[0], s[1] + x[1]); x = (-q * x[1], x[0] + t * x[1])
    return s
p("warum vier: der l-Anteil ist 1 + t + t^2 - p und verschwindet bei p = 3 fuer t = 1 (1+1+1 = 3) und t = -2", all(s4(t, q) == (1 - q - t * q, 1 + t + t * t - q) for t in range(-6, 7) for q in range(1, 14)) and [t for t in range(-3, 4) if s4(t, 3)[1] == 0] == [-2, 1])
p("t = 1 kommt aus den zwei Paaren (1,1) und (-1,-1): ihre Phasen geben -1", P_[1] == -1 and V[1] == (0, 1, 1))
p("genau diese 25 heben sich ueber eine Runde auf", sum(e.add(e.add(P, e.takt(P)), e.takt(e.takt(e.add(P, e.takt(P))))) is None for P in Al[4]) == 25)

print("== Teil 6: 75, 7500 und xi")
runds = lambda e, P: e.add(e.add(P, e.takt(P)), e.takt(e.takt(e.add(P, e.takt(P)))))
p("75: von den Plaetzen der Viererrunde ist einer der Start, Anteil der uebrigen 74/75 = 1 - 100 xi mit xi = 4/30000", Fr(N[4] - 1, N[4]) == Fr(74, 75) == 1 - 100 * Fr(4, 30000))
p("innen auf E abgezaehlt: die Rundensummen der 75 Plaetze sind die 3 Plaetze der Welt mit einer Ziffer, jeder genau 25-mal", sorted(Counter(runds(e, P) for P in Al[4]).values()) == [25] * 3 and {runds(e, P) for P in Al[4]} == {P for P in Al[4] if e.takt(P) == P})
ap = lambda M, x, m: tuple(sum(a * b for a, b in zip(r, x)) % m for r in M)
null = list(product(range(5), repeat=4))
p("Satz 6, erster Teil: Rundensumme null haben auf T^4 genau 5^4 = 625 Punkte, und alle sind Plaetze der Viererrunde", len(null) == 625 and all(ap(st, x, 5) == (0,) * 4 and ap(f4, x, 5) == x for x in null))
m_ = 5 * 1009; x0 = (17, 1234, 3001, 4444); ziel = {ap(g, ap(st, x0, m_), m_) for g in zw}
pkt = {tuple((c + 1009 * u) % m_ for c, u in zip(ap(g, x0, m_), x)) for g in zw for x in null}
p("Satz 6, zweiter Teil: zu einem allgemeinen Punkt gehoeren 12 * 625 = 7500 verschiedene Punkte, deren Rundensummen durch die zwoelf Symmetrien auseinander hervorgehen, und mehr nicht", len(ziel) == 12 and len(pkt) == 7500 and all(ap(st, x, m_) in ziel for x in pkt) and sum(reduce(lambda k, c: k * (5 if c % 5 == 0 else 0), z, 1) for z in ziel) == 7500)
pl = [x for x in product(range(15), repeat=4) if ap(f4, x, 15) == x]                       # Plaetze der Viererrunde auf T^4, als x/15
kl = Counter(min(ap(g, ap(st, x, 15), 15) for g in zw) for x in pl)
p("Einschraenkung: fuer die 5625 Plaetze der Viererrunde selbst sind es nur 625, 1250 oder 3750 Punkte (drei Gruppen), denn manche Symmetrien bewegen ihre Rundensummen nicht", len(pl) == 5625 and sorted(kl.values()) == [625, 1250, 3750])
p("1/xi = 12 * 5^4 = 7500; 12 = 4*3, 5 = 3+3-1, 4 = 2*(3-1)", 1 / Fr(4, 30000) == 12 * 5**4 == (4 * 3) * (3 + 3 - 1)**(2 * (3 - 1)) == 7500)
zwei = [P for P in Al[3] if Er[3].mal(2, P) is None]; fuenf = [P for P in Al[4] if Er[4].mal(5, P) is None]
p("100 = 7500/75: Punkte von E, deren Rundensumme der Tausch P -> -P nicht aendert, 10 P = Start (2P = Start in 3^3, 5P = Start in 3^4 Zahlen abgezaehlt)", (len(zwei), len(fuenf)) == (4, 25) and 25 * norm((-2, 0)) == 100 == Fr(7500, N[4]))
p("Gegenprobe T - m statt T + m: Rundensumme +4, also 4^4 = 256 Punkte statt 625, und 96 Plaetze statt 75", runde(4, -2) == (4, 0) and luecke(4, -2) == 96)
F = W[4]; H = Counter(82 + verteilung(F, a)[0] - verteilung(F, a)[1] if verteilung(F, a)[1] == verteilung(F, a)[2] else None for a in range(1, 81))
p("Gegenprobe T*m = a: nur die zwoelf Vielfachen von 3 von 66 bis 99; 75 bei 5 von 80 Werten; als Platzzahl einer Runde kommt 100 nicht vor", sorted(H) == list(range(66, 100, 3)) and H[75] == 5, dict(sorted(H.items())))
p("Gegenprobe T - m statt T + m: 6, 12, 18, 96, 246, 684 Plaetze, Rundensumme +4", [plaetze(W[n], 1) for n in W] == [luecke(n, -2) for n in W] == [6, 12, 18, 96, 246, 684] and runde(4, -2) == (4, 0))
p("alle Tori dieser Art ueber drei Ziffern haben in 3^4 Zahlen 64, 75, 91 oder 96 Plaetze", {81 + 1 - (t**4 - 12 * t * t + 18) for t in range(-3, 4)} == {64, 75, 91, 96})
p("Gegenprobe andere Runden: 2/3, 14/15, 35/36, 74/75, 212/213, 719/720", [Fr(N[n] - 1, N[n]) for n in W] == [Fr(2, 3), Fr(14, 15), Fr(35, 36), Fr(74, 75), Fr(212, 213), Fr(719, 720)])
print("== Teil 7: 2/9 und die Rechnungen zum Nachrechnen")
# Drei Loesungen z, z+1, z+2 ueber jedem Paar: welche Groessen verbinden sie, ohne eine zu bevorzugen? M mit S M = M S, S = Verschiebung um 1.
S3 = [[int(i == (j + 1) % 3) for j in range(3)] for i in range(3)]; i3 = [(i, j) for i in range(3) for j in range(3)]
gls = [[(S3[i][k] if l == j else 0) - (S3[l][j] if k == i else 0) for k, l in i3] for i, j in i3]
wm = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1])         # x + y w mit w^2 = -1 - w
wp = [(1, 0), (0, 1), (-1, -1)]
p("die Form: nur a + b S + c S^2 (drei freie Zahlen); S hat die Werte 1, w, w^2, also drei Werte a + 2|b| cos(phi + 2 Pi k/3)", 9 - rang(gls) == 3 and all(tuple(sum(S3[i][j] * wp[k * j % 3][c] for j in range(3)) for c in (0, 1)) == wm(wp[-k % 3], wp[k * i % 3]) for k in range(3) for i in range(3)))
kj = lambda x: (x[0] - x[1], -x[1]); ad = lambda *v: tuple(map(sum, zip(*v))); wert = lambda a, b, k: ad((a, 0), wm(b, wp[k]), wm(kj(b), wp[-k % 3]))   # a + b w^k + b* w^-k
p("Summe der drei Werte 3a, Summe ihrer Quadrate 3a^2 + 6|b|^2; mit r = 2|b|/a ist (Summe der Massen)/(Summe der Wurzeln)^2 = (1 + r^2/2)/3, also 2/3 genau bei r^2 = 2", all(ad(*[wert(a, b, k) for k in range(3)]) == (3 * a, 0) and ad(*[wm(wert(a, b, k), wert(a, b, k)) for k in range(3)]) == (3 * a * a + 6 * wm(b, kj(b))[0], 0) for a in range(1, 6) for b in product(range(-3, 4), repeat=2)) and [r2 for r2 in range(9) if (1 + Fr(r2, 2)) / 3 == Fr(2, 3)] == [2])
p("die Form allein sagt nichts: aus a, b cos(phi), b sin(phi) wird jedes beliebige Zahlentripel (die Umrechnung ist umkehrbar)", det([[1, 1, 0], [1, Fr(-1, 2), -1], [1, Fr(-1, 2), 1]]) != 0)
p("dieselbe Regel (N_n - 1)/N_n: 2/3 bei einem Takt, 74/75 bei vier Takten", (Fr(N[1] - 1, N[1]), Fr(N[4] - 1, N[4])) == (Fr(2, 3), Fr(74, 75)))
# Die neun Plaetze der Welt mit einer Ziffer auf T^4 (alle sind Drittelpunkte)
pl1 = [x for x in dr if mod3(fm, x) == x]; ba = Counter(len({mod3(g, x) for g in zw}) for x in pl1); paar = [x for x in pl1 if len({mod3(g, x) for g in zw}) == 2]
p("die zwei Enden: unter den neun Plaetzen mit einer Ziffer sind der Start, ein Paar x, -x und eine Sechsergruppe; genau Start und Paar laesst auch die Dreiheit stehen", len(pl1) == 9 and ba == {1: 1, 2: 2, 6: 6} and sorted(x for x in pl1 if mod3(am, x) == x) == sorted(paar + [(0, 0, 0, 0)]) and set(paar) <= set(fixA) and len(fixA) == 9)
# Das Paar ist der Abstand der beiden Enden, hin und zurueck: Dreiheit und Takt lassen jedes Ende stehen, also ist ihr Abstand einer dieser drei Punkte. Der Start ist er nicht, denn auf einer
# Flaeche mit Loechern sind verschiedene Punkte auch auf dem Torus verschieden. Probe der Ordnung: T hat ueber jedem Wert drei Loesungen, ist also am einen Ende dreifach null, am anderen dreifach unendlich.
p("das Umkehren aller Vorzeichen laesst beide Enden stehen und deshalb auch das Paar, der Tausch vertauscht die Enden und das Paar", all(mod3(sg, x) == x and mod3(lk((-1, e4)), x) != x for x in paar))
p("dreimal der Abstand der Enden ist der Start: T nimmt jeden Wert dreimal an oder gar nicht (3^4 Zahlen)", set(Counter(c[0] for c in C).values()) == {3})
# Haendigkeit ohne Laengenmass: Ebenen (2-Formen) auf dem Torus, die A stehen laesst, und ihre Schnittform
e2 = [(i, j) for i in range(4) for j in range(i + 1, 4)]; L2 = lambda M: [[M[i][k] * M[j][l] - M[i][l] * M[j][k] for k, l in e2] for i, j in e2]
def kern(M):
    M = [[Fr(x) for x in r] for r in M]; n = len(M[0]); piv = []; rk = 0
    for c in range(n):
        k = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if k is None: continue
        M[rk], M[k] = M[k], M[rk]; M[rk] = [x / M[rk][c] for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0: M[i] = [a - M[i][c] * b for a, b in zip(M[i], M[rk])]
        piv.append(c); rk += 1
    B = []
    for f in (c for c in range(n) if c not in piv): v = [Fr(0)] * n; v[f] = Fr(1); [v.__setitem__(c, -M[i][f]) for i, c in enumerate(piv)]; B.append(v)
    return B
vz = {(0, 5): 1, (1, 4): -1, (2, 3): 1}; keil = lambda x, y: sum(s * (x[a] * y[b] + x[b] * y[a]) for (a, b), s in vz.items())
def traegheit(G):                                             # Zahl der positiven und negativen Richtungen einer Form, durch Diagonalisieren
    G = [r[:] for r in G]; n = len(G); pos = neg_ = 0
    for i in range(n):
        if G[i][i] == 0:
            k = next((k for k in range(i + 1, n) if G[k][k] != 0), None)
            if k is not None: G[i], G[k] = G[k], G[i]; [r.__setitem__(slice(None), [r[k] if c == i else r[i] if c == k else r[c] for c in range(n)]) for r in G]
            else:
                k = next((k for k in range(i + 1, n) if G[i][k] != 0), None)
                if k is None: continue
                G[i] = [a + b for a, b in zip(G[i], G[k])]
                for r in G: r[i] += r[k]
        pos += G[i][i] > 0; neg_ += G[i][i] < 0
        for r in range(i + 1, n):
            f = G[r][i] / G[i][i]; G[r] = [a - f * b for a, b in zip(G[r], G[i])]
            for z in G: z[r] -= f * z[i]
    return pos, neg_
LA = L2(am); K_ = kern([[LA[i][j] - (i == j) for j in range(6)] for i in range(6)]); tg = traegheit([[keil(x, y) for y in K_] for x in K_])
p("die Haendigkeit: von je drei Achsen laesst die Dreiheit in der einen Haendigkeit drei stehen, in der anderen eine, Ueberschuss 3 - 1 = 2", len(K_) == 4 and sorted(tg) == [1, 3], tg)
hf = Fr(1, 2); um = lambda x: quat(quat(qd, x), (-hf, -hf, -hf, -hf))   # q x q^-1
p("dasselbe mit Quaternionen: links i -> k -> j -> i (nur i+j+k bleibt), rechts bleiben alle drei", [um(x) for x in ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))] == [(0, 0, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)] and all(dreh(quat(v, x)) == quat(dreh(v), x) for v in wz for x in ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))))
sp2 = sum(LA[i][i] for i in range(6)); je = Fr(1, 3) * (Fr(3, 9) + Fr(3, 9))
p("je Fixpunkt 1/3 (3/9 + 3/9) = 2/9, alle neun zusammen 2; ebenso zwei Enden von neun Fixpunkten", sp2 == 3 and je == Fr(2, 9) == Fr(len(paar), len(fixA)) and 9 * je == abs(tg[0] - tg[1]) == 2)
aq = zmul((0, 1), (0, 1)); x2_ = zmul(aq, aq)                  # a^2 = 3 (a/|a|)^2
p("kein Winkel: alle Phasen loesen Gleichungen mit ganzen Zahlen (w^2+w+1 = 0; Takt 3v^4+5v^2+3 = 0 mit v = a/Wurzel 3); e^(2i/9) loest keine (Lindemann)", tuple(3 * Fr(r, 9) + 5 * Fr(s, 3) + 3 * int(c == 0) for c, (r, s) in enumerate(zip(x2_, aq))) == (0, 0) and tuple(map(sum, zip(*wp))) == (0, 0))
p("2/9 im Bogenmass sind 12,7 Grad, 2/9 des Vollkreises 80 Grad", abs(degrees(2 / 9) - 12.732) < 1e-3 and Fr(2, 9) * 360 == 80)
p("Rechnungen von Hand: a^3 = -2a-3, a^4 = -5a+6, |a-1|^2 = 3, 2g-2 = 2, P_2 = 6-1", zpot(3) == (-3, -2) and zpot(4) == (6, -5) and norm((-1, 1)) == 3 and 3 * (-2) + 2 * 4 == 2 and V[2] == (6, 1, 1) and P_[2] == 5)
print("== Teil 8: Verhaeltnisse der Massen, alpha und G")
wu = sorted((1 + sqrt(2) * cos(2 / 9 + 2 * pi * k / 3))**2 for k in range(3))
p("Massenformel mit Wurzel 2 und 2/9 im Bogenmass: 0,001628; 0,33665; 5,6617, also 1 : 206,77 : 3477,5", all(abs(x - y) < 5e-5 * y + 5e-7 for x, y in zip(wu, (0.001628, 0.33665, 5.6617))) and abs(wu[1] / wu[0] - 206.77) < 0.005 and abs(wu[2] / wu[0] - 3477.5) < 0.05, [round(x / wu[0], 3) for x in wu])
gr_ = sorted((1 + sqrt(2) * cos(2 * pi * (2 / 9 + k / 3)))**2 for k in range(3))
p("mit 2/9 des Vollkreises statt 2/9 im Bogenmass: rund 1 : 14 : 40", [round(x / gr_[0]) for x in gr_] == [1, 14, 40])
p("Leiter: (m_mu/m_e)^2 = 12^3 5^2 = (12/5)^2 7500 = 43200, Wurzel 207,85", 12**3 * 5**2 == Fr(12, 5)**2 * 7500 == 43200 and abs(sqrt(43200) - 207.85) < 0.005)
sp = Counter(W[4].spur(a) for a in range(81))
p("81 Zahlen mit vier Ziffern: 27 haben die Spur 0 und zeigen aussen nichts, 54 = 2 * 3^3 zeigen etwas", (sp[0], sp[1], sp[2]) == (27, 27, 27) and 81 - sp[0] == 54 == 2 * 3**3)
K = Fr(N[4] - 1, N[4]); x_ = Fr(1, 7500); al = 54 * x_ / K
p("1/alpha = 74/75 * 7500/54 = 7400/54 = 3700/27 = 137,037", 1 / al == K * 7500 / 54 == Fr(7400, 54) == Fr(3700, 27) and abs(float(1 / al) - 137.037) < 5e-5, float(1 / al))
p("andere Wahl: Paare, deren Summe aussen etwas zeigt, sind 29 + 29 = 58; das gaebe 127,6", V[4][1] + V[4][2] == 58 and abs(7400 / 58 - 127.6) < 0.05)
kr = K * 7500**11; aG = 54 * x_**12 / K**2
p("elektrische Kraft durch Schwerkraft zwischen zwei Elektronen: 74/75 * 7500^11 = 4,167e42; zusammen mit alpha ist G m_e^2/(hbar c) = 54 xi^12/K^2", al / aG == kr and abs(float(kr) / 4.167e42 - 1) < 1e-4 and abs(7500**11 / 4.2235e42 - 1) < 1e-5, f"{float(kr):.4e}")
p("11 = 12 - 1 (Symmetrien ohne die, die nichts bewegt) = 4*3 - 1^2 (Takt: a^2 - a + 3 = 0 hat 1 - 12 = -11) = 2*(4 + 3/2) (Leiter, Dok. 045)", len(bild) - 1 == 11 == 4 * 3 - 1**2 == 2 * (4 + Fr(3, 2)))
p("Dok. 045 hat statt 54 xi/K^2 die Zahl 64/(9 pi^6); beide unterscheiden sich um ein Zehntausendstel", abs(64 / (9 * pi**6) / float(54 * x_ / K**2) - 1 - 1.07e-4) < 1e-6, f"{64 / (9 * pi**6):.7f} und {float(54 * x_ / K**2):.7f}")
E_ = lambda *v: tuple(map(sum, zip(*v))); J_, hb, c_, G_, kg = (1, 2, -2), (1, 2, -1), (0, 1, -1), (-1, 3, -2), (1, 0, 0)
p("Einheiten (kg, m, s): alpha hbar c und G m_e^2 beide J m; hbar c/m_e^2 hat m^3 kg^-1 s^-2; m c^2 T/hbar ist eine reine Zahl", E_(hb, c_) == E_(G_, kg, kg) == E_(J_, (0, 1, 0)) and E_(hb, c_, (-2, 0, 0)) == G_ and E_(kg, c_, c_, (0, 0, 1)) == hb)
# Ab hier Messwerte (CODATA 2022), nur zum Vergleich.
h_, cc, Gm, me, alm, mumu = 1.054571817e-34, 299792458.0, 6.67430e-11, 9.1093837139e-31, 7.2973525643e-3, 206.7682827
km = alm * h_ * cc / (Gm * me**2); ab = (float(1 / al) * alm - 1, float(kr) / km - 1, wu[1] / wu[0] / mumu - 1)
p("Abstand von der Messung: 1/alpha 8 Millionstel, Kraefte 0,04 %, m_mu/m_e 1 Hunderttausendstel", abs(ab[0] - 7.6e-6) < 1e-7 and abs(ab[1] - 3.8e-4) < 1e-5 and abs(ab[2] - 9.8e-6) < 3e-7, ["%.1e" % x for x in ab])
p("mit der Masse des Elektrons in kg als Anker: G = 6,672e-11 (0,04 % unter dem Messwert)", abs(float(aG) * h_ * cc / me**2 - 6.672e-11) < 5e-15 and abs(float(aG) * h_ * cc / me**2 / Gm - 1 + 3.9e-4) < 1e-5, f"{float(aG) * h_ * cc / me**2:.5e}")
nz = 7400 * alm; ng = 2 * abs(nz - round(nz))
p("Zufall bei alpha: 7400 alpha = 54,0004 liegt so nahe an einer ganzen Zahl wie etwa eine von tausend Zahlen", round(nz) == 54 and 7e-4 < ng < 1e-3, f"{nz:.5f}, Anteil {ng:.1e}")
zf = 5 * 2 * 2 * abs(ab[1]) / log(7500)                       # 74/75 hoch -2 bis 2, 7500 hoch ganz- oder halbzahlig
p("Zufall bei den Kraeften: je Ziel etwa 1 zu 1000, bei acht moeglichen Zielen (vier Teilchen, mit und ohne alpha) etwa 1 zu 100; mit 54, 12, 5 als Faktor oder Teiler etwa 1 zu 20, mit 13 Zahlen von hier etwa 1 zu 5", 1 / zf > 1000 and 100 < 1 / (8 * zf) < 200 and 15 < 1 / (8 * 7 * zf) < 30 and 4 < 1 / (8 * 27 * zf) < 8, [round(1 / (f * zf)) for f in (1, 8, 56, 216)])
print(f"\n{ok}/{n_} bestanden, {time.time() - T0:.0f} s"); sys.exit(ok < n_)
