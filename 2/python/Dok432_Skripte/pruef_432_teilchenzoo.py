#!/usr/bin/env python3
"""Pruefskript zu Dok. 432 (Der Teilchenzoo aus T*m = 1). Abgezaehlt oder mit ganzen Zahlen gerechnet; in Teil 1 bis 6 geht weder ein Messwert noch ein etabliertes Modell ein.
Teil 1  Was eine Runde nach aussen zeigen kann: Vorzeichen und Drittel     Teil 2  Die 23 Runden mit vier Ziffern, drei Fragen, acht Sorten
Teil 3  Frei und gebunden, drei Kopien                                     Teil 4  Umwandlungen auf der Flaeche, neun Ladungen
Teil 5  Ganz zaehlen: die Aussensumme und die kleinsten ganzen Zahlen      Teil 6  Knoten, Wellen und Wurzeln
Teil 7  Vergleich mit den bekannten Teilchen                               Teil 8  Gegenproben
Teil 9  Was den Dreier schuetzt, die strengere Regel und was den Tausch von T und m bricht
Teil 10 Die leeren Plaetze: S als vierte Farbe, Lauf der Kraefte bis zur kleinsten Laenge, S und P und das Proton (hier mit gemessenen Staerken)
Teil 11 Nachtraege aus einer getrennten Gegenpruefung
Teil 12 Higgs-Feld, Haendigkeit und was den Tausch aussen bricht
Aufruf: python3 pruef_432_teilchenzoo.py  (nur Standardbibliothek, unter einer Minute)"""
import sys, time
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from functools import reduce
from itertools import combinations, combinations_with_replacement as cwr, product
from math import comb, cos, exp, fsum, log, pi, sin
T0 = time.time(); ok = n_ = 0
def p(name, b, info=""):
    global ok, n_; n_ += 1; ok += bool(b)
    print(("[ok]  " if b else "[FEHLER]  ") + name + (": " + str(info) if info != "" else ""), flush=True)
z3 = lambda a: (a + 1) % 3 - 1                                   # Rest als Ziffer -1, 0, +1
Z = {1: 1, -1: 2, 0: 0}                                          # Ziffern als Koerperzahlen
zf = lambda a: {0: 0, 1: 1, 2: -1}[a]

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
    def sub(s, a, b): return s.add(a, s.neg(b))
    def mul(s, a, b): return 0 if a == 0 or b == 0 else s.exp[(s.log[a] + s.log[b]) % (s.q - 1)]
    def inv(s, a): return s.exp[-s.log[a] % (s.q - 1)]
    def takt(s, a, k=1): return 0 if a == 0 else s.exp[3**k * s.log[a] % (s.q - 1)]
    def pot(s, a, k): return 1 if k == 0 else 0 if a == 0 else s.exp[s.log[a] * k % (s.q - 1)]
    def spur(s, a, n=None):
        r = t = a
        for _ in range((n or s.n) - 1): t = s.takt(t); r = s.add(r, t)
        return r
W = {n: GF(n) for n in range(1, 9)}

print("== Teil 1: Was eine Runde nach aussen zeigen kann")
p("malnehmende Phasen, die der Takt nicht aendert: genau zwei (1 und das Vorzeichen), bis 3^8 Zahlen", all(sum(1 for j in range(F.q - 1) if (3 * j - j) % (F.q - 1) == 0) == 2 for F in W.values()))
p("zusammenzaehlende Phasen, die der Takt nicht aendert: genau drei (1 und die zwei Drittel), bis 3^4 Zahlen", all([a for a in range(F.q) if all(F.spur(F.mul(a, F.takt(x))) == F.spur(F.mul(a, x)) for x in range(F.q))] == [0, 1, 2] for n, F in W.items() if n < 5))
def runde(F, x):
    o = [x]
    while (a := F.takt(o[-1])) != x: o.append(a)
    return o
def runden(F):
    da, L = set(), []
    for x in range(1, F.q):
        if x not in da: o = runde(F, x); da.update(o); L.append(o)
    return L
def kenn(F, o):                                                  # Laenge, Produkt, Summe T, Summe m ueber die eigene Runde
    return len(o), zf(reduce(F.mul, o)), zf(reduce(F.add, [F.inv(m) for m in o])), zf(reduce(F.add, o))
b = []
for n in (1, 2, 3):                                              # Wurzel aus m in der doppelt so grossen Welt
    F, G = W[n], W[2 * n]; e = (G.q - 1) // (F.q - 1)
    for k in range(F.q - 1):                                     # m = G.exp[e*k], w = Wurzel
        w = G.exp[e * k // 2]; m = G.mul(w, w); L = len(runde(G, m)); pr = reduce(G.mul, runde(G, m)); b.append(G.takt(w, L) == G.mul(pr, w) and pr in (1, 2))
p("Wurzel w aus m: nach einer Runde ist sie w mal Produkt der Runde, also wieder w oder -w", all(b), f"{len(b)} Zahlen")
b = []
for n in (1, 2):                                                 # z in der dreimal so langen Welt
    F, G = W[n], W[3 * n]; e = (G.q - 1) // (F.q - 1); kub = defaultdict(list)
    for z in range(G.q): kub[G.sub(G.takt(z), z)].append(z)
    for k in range(F.q - 1):
        m = G.exp[e * k]; u = G.add(G.inv(m), m); L = len(runde(G, m)); s = G.spur(u, L)
        b += [len(kub[u]) == 3 and s in (0, 1, 2) and all(G.takt(z, L) == G.add(z, s) for z in kub[u])]
p("z rueckt in einer Runde um die Summe aller T+m weiter: 0 heisst zurueck, +-1 heisst erst nach drei Runden", all(b), f"{len(b)} Paare")

print("== Teil 2: Die 23 Runden mit vier Ziffern")
F = W[4]; R = [tuple(o) for o in runden(F)]; I = {o: kenn(F, o) for o in R}
p("23 Runden: zwei Ziffern, drei mit 2 Paaren, achtzehn mit 4 Paaren", Counter(len(o) for o in R) == {1: 2, 2: 3, 4: 18})
G21 = [o for o in R if len(o) > 1]
SORTE = {(-1, 0, 0): "N", (-1, 0, 1): "E", (1, 0, 0): "L", (1, 0, 1): "K", (-1, 1, 0): "X", (-1, 1, 1): "D", (1, 1, 0): "P", (1, 1, 1): "S"}
def fragen(k): return k[1], int((k[2] + k[3]) % 3 != 0), int((k[2] - k[3]) % 3 != 0)
S = {o: SORTE[fragen(I[o])] if len(o) > 1 else "Ziffer" for o in R}
p("drei Ja/Nein-Fragen (Produkt, Summe der T+m, Summe der T-m): alle acht Faelle kommen vor", len({fragen(I[o]) for o in G21}) == 8)
p("Zahl der Runden je Sorte", Counter(S[o] for o in G21) == {"N": 2, "E": 2, "D": 4, "X": 4, "L": 1, "K": 2, "S": 4, "P": 2}, "N 2, E 2, D 4, X 4, L 1, K 2, S 4, P 2")
def ordnung(m):
    k, x = 1, m
    while x != 1: x = F.mul(x, m); k += 1
    return k
p("Ordnung von m (kleinste Potenz gleich 1): L 4, E 8, N 16, P 5 und 10, K 20, S 40, D und X 80", {k: sorted({ordnung(o[0]) for o in G21 if S[o] == k}) for k in "LENPKSDX"} == {"L": [4], "E": [8], "N": [16], "P": [5, 10], "K": [20], "S": [40], "D": [80], "X": [80]})
T = F.inv; dif = lambda m: F.sub(T(m), m); su = lambda m: F.add(T(m), m)
el = lambda w, c: w != 0 and F.sub(w, F.inv(w)) == Z[c]          # w - 1/w = c, dieselbe Gleichung wie T-m = c
PM = (1, -1)
GL = {"L": [lambda m: su(m) == 0], "E": [lambda m, c=c: dif(m) == Z[c] for c in PM], "N": [lambda m, c=c: F.mul(dif(m), su(m)) == Z[c] for c in PM],
      "K": [lambda m, c=c: el(dif(m), c) for c in PM], "P": [lambda m, c=c: el(su(m), c) for c in PM],
      "X": [lambda m, c=c, g=g: F.mul(dif(m), F.add(su(m), Z[g])) == Z[c] for c in PM for g in PM],
      "D": [lambda m, c=c: F.sub(T(m), F.takt(m)) == Z[c] for c in PM] + [lambda m, c=c: F.sub(m, F.takt(T(m))) == Z[c] for c in PM],
      "S": [lambda m, c=c: F.add(su(m), F.takt(m)) == Z[c] for c in PM] + [lambda m, c=c: F.add(su(m), F.takt(T(m))) == Z[c] for c in PM]}
los = {k: [frozenset(m for m in range(1, 81) if g(m)) for g in v] for k, v in GL.items()}
p("jede dieser Runden hat ihre eigene Gleichung in T und m, ohne weitere Loesungen", all(sorted(map(sorted, los[k])) == sorted(sorted(o) for o in G21 if S[o] == k) for k in GL) and sum(map(len, los.values())) == 21, "21 Gleichungen")
fach = {s: Counter((I[o][1], z3(I[o][2] - I[o][3])) for o in G21 if z3(I[o][2] + I[o][3]) == s) for s in (0, 1, -1)}
p("drei Faecher (Summe 0, +1, -1) mit denselben sieben: Produkt - mit Differenz -1, 0, 0, +1 und Produkt + mit -1, 0, +1", all(f == {(-1, -1): 1, (-1, 0): 2, (-1, 1): 1, (1, -1): 1, (1, 0): 1, (1, 1): 1} for f in fach.values()))
wo_ = {m: o for o in R for m in o}
p("Tausch von T und m und Umkehr aller Vorzeichen fuehren jede Sorte in sich ueber; nur L geht bei beidem in sich selbst ueber", all(S[wo_[f(o[0])]] == S[o] for o in R for f in (T, F.neg)) and [S[o] for o in G21 if T(o[0]) in o and F.neg(o[0]) in o] == ["L"])

print("== Teil 3: Frei und gebunden, drei Kopien")
frei = [o for o in G21 if (I[o][2] + I[o][3]) % 3 == 0]; geb = [o for o in R if o not in frei]
p("frei sind genau L, E, N, K (sieben Runden), gebunden die uebrigen vierzehn und die zwei Ziffern", Counter(S[o] for o in frei) == {"L": 1, "E": 2, "N": 2, "K": 2} and len(geb) == 16)
def zerlegbar(c):
    a, m = c.count(1), c.count(-1); k = min(a, m); return (a - k) % 3 == 0 and (m - k) % 3 == 0
p("ohne Drittelphase sind genau die Sammlungen aus Freien, Paaren (+,-) und Dreiern (+,+,+) oder (-,-,-), bis acht Runden", all((sum(c) % 3 == 0) == zerlegbar(c) for r in range(1, 9) for c in cwr((-1, 0, 1), r)))
KOMB = {"T+m": (1, 1), "T-m": (1, -1), "T": (1, 0), "m": (0, 1)}
ruht = {v: [k for k, w in KOMB.items() if (w[0] * v[0] + w[1] * v[1]) % 3 == 0] for v in product((-1, 0, 1), repeat=2)}
p("vier Zaehler z^3-z = T+m, T-m, T, m: bei jeder Runde mit Ziffern ausser (0,0) ruht genau einer, bei (0,0) ruhen alle", all(len(ruht[v]) == (4 if v == (0, 0) else 1) for v in ruht))
rs = defaultdict(set)
for o in G21: rs[S[o]].add(tuple(ruht[I[o][2:]]))
p("es ruht: bei E und K der Zaehler von T+m, bei X und P der von T-m, bei D und S der von T oder von m", rs["E"] == rs["K"] == {("T+m",)} and rs["X"] == rs["P"] == {("T-m",)} and rs["D"] == rs["S"] == {("T",), ("m",)})
kub4 = defaultdict(list)
for z in range(81): kub4[F.sub(F.takt(z), z)].append(z)
def marke(o, art):                                               # Merkmal je Kopie auf der Flaeche, deren Zaehler ruht
    m = o[0]; t = T(m); n = len(o); r = []
    for z in kub4[{"T+m": F.add(t, m), "T-m": F.sub(t, m), "T": t, "m": m}[art]]:
        if art == "T+m": r.append(z3(zf(F.spur(F.sub(F.mul(m, m), F.mul(z, m)), n)) + n))
        elif art == "T-m": r.append(zf(F.spur(F.add(F.mul(m, m), F.mul(z, m)), n)))
        else: r.append(tuple(zf(reduce(F.mul, [F.sub(y, c) for y in runde(F, z)])) for c in (0, 1, 2)))
    return r
b = {k: {len(set(marke(o, ruht[I[o][2:]][0]))) for o in G21 if S[o] == k} for k in "EKXPDS"}
p("auf ihrer ruhenden Flaeche haben E, K, X, P, D, S je drei Kopien, die sich in einem Merkmal unterscheiden, das der Takt nicht aendert", all(v == {3} for v in b.values()))
p("bei D ist es die Stelle eines einzelnen Minuszeichens, bei S die eines einzelnen Pluszeichens, bei L ebenso", all(sorted(marke(o, a)) == sorted(tuple(x if i == j else -x for i in range(3)) for j in range(3)) for o in G21 for k, x in (("D", -1), ("S", 1), ("L", 1)) if S[o] == k for a in ruht[I[o][2:]] if a in ("T", "m")))
p("die drei Kopien von L und von N haben auf der Flaeche zu T+m gleiche Merkmale", all(len(set(marke(o, "T+m"))) == 1 for o in G21 if S[o] in "LN"))

print("== Teil 4: Umwandlungen auf der Flaeche, neun Ladungen")
def flaeche(n):
    """geschlossene Runden von z^3-z = T+m mit genau n Paaren: (n, Produkt, q, k, Umlauf)"""
    F = W[n]; kub = defaultdict(list); da = set(); L = []
    for z in range(F.q): kub[F.sub(F.takt(z), z)].append(z)
    for m in range(1, F.q):
        t = F.inv(m)
        for z in kub[F.add(t, m)]:
            if (m, z) in da: continue
            o = [(m, z)]
            while (a := (F.takt(o[-1][0]), F.takt(o[-1][1]))) != (m, z): o.append(a)
            da.update(o)
            if len(o) == n: L.append((n, 1 - 2 * (F.log[m] % 2), zf(F.spur(t)), z3(zf(F.spur(F.sub(F.mul(m, m), F.mul(z, m)))) + n), tuple(o)))
    return L
C = {n: flaeche(n) for n in range(1, 7)}
def sorte(r):
    F, (m, z) = W[r[0]], r[4][0]; t = F.inv(m); y, u = F.sub(t, m), F.add(t, m)
    return "L" if u == 0 else "E" if y in (1, 2) else "N" if F.mul(u, y) in (1, 2) else "K" if F.sub(y, F.inv(y)) in (1, 2) else "?"
V = [(sorte(r),) + r for n in (2, 4) for r in C[n]]; je = lambda k: [v for v in V if v[0] == k]
p("geschlossene Runden der Flaeche in der Welt mit vier Ziffern: L 3, E 6, N 6, K 6", Counter(v[0] for v in V) == {"L": 3, "E": 6, "N": 6, "K": 6})
lad = lambda k: Counter((v[3], v[4]) for v in je(k))
p("Ladungen (q, k): L dreimal (0,0), N dreimal (0,+1) und dreimal (0,-1), E und K je alle sechs mit q = +-1", lad("L") == {(0, 0): 3} and lad("N") == {(0, 1): 3, (0, -1): 3} and lad("E") == lad("K") == {(a, c): 1 for a in PM for c in (-1, 0, 1)})
b = []
for v in je("E"):
    G, (m, z) = W[2], v[5][0]; t = G.inv(m); j = G.sub(z, G.add(t, m)); b.append(G.sub(t, m) == Z[v[3]] and j in (0, 1, 2) and v[4] == z3(v[3] * zf(j)))
p("bei E ist q = T-m, die Kopie j = z-(T+m) ist eine Ziffer, und k = q*j", all(b), f"{len(b)} Runden")
wo = {n: {a: r for r in C[n] for a in r[4]} for n in C}
def bild(r, f): m, z = r[4][0]; return wo[r[0]][f(W[r[0]], m, z)]
alle = [r for n in range(2, 7) for r in C[n]]
p("Tausch von T und m kehrt q und k um und laesst das Produkt: das Gegenstueck", all(bild(r, lambda F, m, z: (F.inv(m), z))[1:4] == (r[1], -r[2], -r[3]) for r in alle), f"{len(alle)} Runden bis 6 Paare")
p("die Dreiheit z -> z+1 laesst q und macht aus k k+q: Kopien sind genau dann verschieden geladen, wenn q nicht null ist", all(bild(r, lambda F, m, z: (m, F.add(z, 1)))[1:4] == (r[1], r[2], z3(r[3] + r[2])) for r in alle))
sam = {(0, 1, 0, 0): 1}                                          # Sammlungen nach (Paare, Produkt, q, k)
for r in alle:
    neu = defaultdict(int)
    for (n, c, q, k), v in sam.items():
        i = 0
        while n + i * r[0] <= 6: neu[n + i * r[0], c * r[1]**i, z3(q + i * r[2]), z3(k + i * r[3])] += v; i += 1
    sam = neu
KL = [(c, q, k) for c in PM for q in (-1, 0, 1) for k in (-1, 0, 1)]
p("mit 5 und 6 Paaren enthaelt jede der 18 Klassen gleich viele Sammlungen, 9 und 27: die Kennzahlen sind vollstaendig", all(sam.get((n,) + kl, 0) == 3**(n - 3) for n in (5, 6) for kl in KL))
# Umwandlung unmittelbar: Funktion a(z)+b(z)y mit gleichen Werten an beiden Enden, ohne die Kennzahlen zu benutzen.
# Flaeche zu T+m: y = m-T, y^2 = u^2-1; Flaeche zu T-m: y = T+m, y^2 = u^2+1; jeweils u = z^3-z
G = W[4]
def punkte(c):
    da = set(); L = []
    for m in range(1, 81):
        t = G.inv(m); u, y = (G.add(t, m), G.sub(m, t)) if c < 0 else (G.sub(t, m), G.add(t, m))
        for z in kub4[u]:
            if (z, m) in da: continue
            o = [(z, m)]
            while (a := (G.takt(o[-1][0]), G.takt(o[-1][1]))) != (z, m): o.append(a)
            da.update(o); L.append((S[wo_[m]], [(zz, G.sub(mm, G.inv(mm)) if c < 0 else G.add(mm, G.inv(mm))) for zz, mm in o], wo_[m]))
    return L
def kern(M):
    M = [r[:] for r in M]; rk = 0; piv = []; nc = len(M[0])
    for c in range(nc):
        i = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if i is None: continue
        M[rk], M[i] = M[i], M[rk]; iv = G.inv(M[rk][c]); M[rk] = [G.mul(iv, a) for a in M[rk]]
        for j in range(len(M)):
            if j != rk and M[j][c]: f = G.neg(M[j][c]); M[j] = [G.add(a, G.mul(f, e)) for a, e in zip(M[j], M[rk])]
        piv.append(c); rk += 1
    B = []
    for f in (c for c in range(nc) if c not in piv):
        v = [0] * nc; v[f] = 1
        for r, c in enumerate(piv): v[c] = G.neg(M[r][f])
        B.append(v)
    return B
def zeilen(P, mult, n, c):                                       # Nullstelle der Ordnung mult in P, ueber die oertliche Reihe y(z)
    z0, y0 = P
    if y0 == 0:                                                  # dort ist y selbst die oertliche Groesse
        assert mult <= 2; return [[G.pot(z0, d) for d in range(n + 1)] + [0] * (n - 2), [0] * (n + 1) + [G.pot(z0, d) for d in range(n - 2)]][:mult]
    def reihe(co):
        r = [0] * mult
        for i, x in enumerate(co):
            for k in range(min(i, mult - 1) + 1):
                if x and comb(i, k) % 3: r[k] = G.add(r[k], G.mul(G.mul(x, comb(i, k) % 3), G.pot(z0, i - k)))
        return r
    fs = reihe([c % 3, 0, 1, 0, 1, 0, 1]); ys = [y0] + [0] * (mult - 1); assert G.mul(y0, y0) == fs[0]
    for k in range(1, mult):
        s = fs[k]
        for i in range(1, k): s = G.sub(s, G.mul(ys[i], ys[k - i]))
        ys[k] = G.mul(s, G.inv(G.add(y0, y0)))
    A = [reihe([0] * d + [1]) for d in range(n + 1)]; B = []
    for d in range(n - 2):
        t = reihe([0] * d + [1]); B.append([reduce(G.add, [G.mul(t[i], ys[k - i]) for i in range(k + 1)]) for k in range(mult)])
    return [[a[k] for a in A] + [b_[k] for b_ in B] for k in range(mult)]
def weg(D1, D2, c=-1):                                           # gibt es eine Funktion von D1 nach D2 mit gleichen Werten an beiden Enden?
    n = sum(len(r[1]) for r in D1); Q = Counter(a for r in D1 for a in r[1]) + Counter((z, G.neg(y)) for r in D2 for z, y in r[1])
    return any(n < 3 or v[-1] == 0 for v in kern([r for a, k in Q.items() for r in zeilen(a, k, n, c)]))
PK = punkte(-1); PM2 = punkte(1); LK = [r for r in PK if r[0] == "L"]; LM = [r for r in PM2 if r[0] == "L"]
zwei = [r for r in PK if len(r[1]) == 2]; vier = [r for r in PK if len(r[1]) == 4]
p("zwei Paare, unmittelbar ueber Funktionen: nur die drei L gehen ineinander ueber, jede E-Runde steht fuer sich", [(a[0], c[0]) for a, c in combinations(zwei, 2) if weg([a], [c])] == [("L", "L")] * 3)
kla = []
for c in [(r,) for r in vier] + list(cwr(zwei, 2)):
    for kl in kla:
        if weg(c, kl[0]): kl.append(c); break
    else: kla.append([c])
bes = Counter(tuple(sorted(Counter("+".join(sorted(r[0] for r in c)) for c in kl).items())) for kl in kla)
p("vier Paare, ebenso: N nur untereinander (zweimal drei), E+Gegenstueck in L+L, K in E+E", bes == {(("N", 3),): 2, (("E+E", 2), ("K", 1)): 6, (("E+E", 3), ("L+L", 6)): 1, (("E+L", 3),): 6, (("E+E", 3),): 2}, f"57 Sammlungen, {len(kla)} Klassen")
def wechsel(PT, L, c):
    gr = defaultdict(list); r = defaultdict(set)
    for x in PT: gr[x[2]].append(x)
    for o, v in gr.items():
        if S[o] in "LZiffer": continue
        for x, y in combinations(v, 2): r[S[o]].add("allein" if weg([x], [y], c) else "mit L" if any(weg([x, a], [y, d], c) for a in L for d in L) else "nie")
    return dict(r)
p("Kopien auf der Flaeche zu T+m: N gehen von selbst ineinander ueber, E und K auch im Austausch mit L nie", wechsel(PK, LK, -1) == {"N": {"allein"}, "E": {"nie"}, "K": {"nie"}})
wm = wechsel(PM2, LM, 1)
p("Kopien auf der Flaeche zu T-m: X und P auch im Austausch mit L nie", wm["X"] == wm["P"] == {"nie"})
mL = [marke(o, "m") for o in G21 if S[o] == "L"][0]; mal = lambda *v: tuple(reduce(lambda a, c: a * c, x) for x in zip(*v))
b = [[any(mal(x, a) == mal(y, d) for a in mL for d in mL) for x, y in combinations(marke(o, ruht[I[o][2:]][0]), 2)] for o in G21 if S[o] in "DS"]
p("Kopien von D und S: nie von selbst, aber im Austausch mit L (die Merkmale sind dort Werte an den Enden, L traegt selbst welche)", all(all(x) for x in b) and len(b) == 8)
E = {(v[3], v[4]): v for v in je("E")}
def geht(li, re):                                                # Kennzahlen (Produkt, q ganz, k) gleich, Paare mit L aufgefuellt
    f = lambda c: (reduce(lambda a, x: a * x[2], c, 1), sum(x[3] for x in c), sum(x[4] for x in c) % 3)
    return f(li) == f(re) and (sum(x[1] for x in li) - sum(x[1] for x in re)) % 2 == 0
ej = lambda q, j: E[q, z3(q * j)]
p("E mit anderer Kopie plus L: verboten", not any(geht([ej(q, a)], [ej(q, c)]) for q in PM for a in (0, 1, -1) for c in (0, 1, -1) if a != c))
b = {(a, c, d, e) for a, c, d, e in product((0, 1, -1), repeat=4) if c <= d and geht([ej(1, a)], [ej(1, c), ej(1, d), ej(-1, e)]) and a not in (c, d)}
sechs = {(a, c, c, e) for a, c, e in product((0, 1, -1), repeat=3) if len({a, c, e}) == 3}; drei = {(a, *sorted({0, 1, -1} - {a}), a) for a in (0, 1, -1)}
p("E -> E+E+Gegenstueck in andere Kopien: zwei gleiche und das Gegenstueck der dritten (6 Faelle), oder das Gegenstueck der Ausgangskopie selbst (3)", b == sechs | drei, f"{len(b)} Faelle")
EK_, NK_, KK_ = ([r for r in PK if r[0] == c] for c in "ENK")
b = [sum(1 for e in EK_ if any(weg([k_, LK[0]], [e, nn]) for nn in NK_)) for k_ in KK_]
p("K+L -> E+N, unmittelbar ueber Funktionen: jede Kopie von K erreicht genau zwei der drei Kopien von E, die dritte nie", b == [2] * 6)
e3 = defaultdict(list)
for e in EK_: e3[e[2]].append(e)
n3 = defaultdict(list)
for nn in NK_: n3[nn[2]].append(nn)
p("ohne ganze Zahlen waere auf der Flaeche sogar E+E+E (drei Kopien, gleiche Ladung) + 3 L -> 3 N erlaubt (Funktion gefunden)", all(any(weg(v + [LK[0]] * 3, w) for w in n3.values()) for v in e3.values()))
Np = {k: next(v for v in je("N") if v[4] == k) for k in PM}
p("E -> E in anderer Kopie + zwei N: die beiden N sind von derselben Sorte, nie N mit Gegenstueck", all(geht([ej(1, a)], [ej(1, c), Np[x], Np[y]]) == (x == y == z3(c - a) or False) for a, c in product((0, 1, -1), repeat=2) if a != c for x in PM for y in PM if x <= y))

print("== Teil 5: Ganz zaehlen")
PHI = {0: 1, 8: -1, 16: 1, 24: -1, 32: 1}                        # Kreisteilungsgleichung der 80. Einheitswurzeln
def red(v):
    v = list(v)
    for d in range(79, 31, -1):
        c = v[d]
        if c:
            for j, w in PHI.items(): v[d - 32 + j] -= c * w
    return tuple(v[:32])
def aussen(o, f):                                                # Summe ueber die Runde; m = g^a wird zur Phase zeta^a, T zu zeta^-a; exakt
    v = [0] * 80
    for m in o:
        for e, c in f(F.log[m]): v[e % 80] += c
    return red(v)
ES = {o: aussen(o, lambda a: ((a, 1), (-a, 1))) for o in R}; ED = {o: aussen(o, lambda a: ((-a, 1), (a, -1))) for o in R}; EE = {o: aussen(o, lambda a: ((a, 1),)) for o in R}
null = lambda v: not any(v)
p("Aussensumme der T+m genau null: bei den sieben freien Runden immer, bei den sechzehn gebundenen nie", all(null(ES[o]) == (o in frei) for o in R))
p("Grund: nach der halben Runde wird m bei L und N zu -m, bei E und K zu -T; bei keiner gebundenen", all({F.takt(m, len(o) // 2) == F.neg(m) for m in o} == {S[o] in "LN"} and {F.takt(m, len(o) // 2) == F.neg(T(m)) for m in o} == {S[o] in "EK"} for o in frei) and not any(F.takt(m, len(o) // 2) in (F.neg(m), F.neg(T(m))) for o in geb if len(o) > 1 for m in o))
p("Aussendifferenz der T-m genau null: nur bei L, N, P und den Ziffern; bei X nicht, obwohl ihre Ziffer null ist", {S[o] for o in R if null(ED[o])} == {"L", "N", "P", "Ziffer"} and all(null(ED[o]) for o in R if S[o] in ("L", "N", "P", "Ziffer")) and all(z3(I[o][2] - I[o][3]) == 0 for o in R if S[o] == "X"))
zahl = lambda o: (2 * fsum(cos(2 * pi * F.log[m] / 80) for m in o), 2 * fsum(sin(2 * pi * F.log[m] / 80) for m in o))
qu = {k: sorted({(round(zahl(o)[0]**2, 6), round(zahl(o)[1]**2, 6)) for o in R if S[o] == k}) for k in "LNEKPSDX"}
w10 = 10**.5
p("Quadrate von Aussensumme und Aussendifferenz", qu == {"L": [(0, 0)], "N": [(0, 0)], "E": [(0, 8)], "K": [(0, 20)], "P": [(4, 0)], "S": [(10, 2)], "D": [(round(10 + 3 * w10, 6), round(10 + w10, 6))], "X": [(round(10 - 3 * w10, 6), round(10 - w10, 6))]}, "L, N (0,0); E (0,8); K (0,20); P (4,0); S (10,2); D (10+3w,10+w), X (10-3w,10-w) mit w = Wurzel 10")
GZ = {}
for o in R:                                                      # kleinste ganze Zahlen (a,b): Ziffern wie (Summe T, Summe m); a+b und a-b null genau dort, wo es aussen null ist
    k = [(x * x + y * y, (x, y)) for x in range(-7, 8) for y in range(-7, 8) if (x - I[o][2]) % 3 == 0 and (y - I[o][3]) % 3 == 0 and (x + y == 0) == null(ES[o]) and (x == y) == null(ED[o])]
    GZ[o] = [v for q, v in sorted(k) if q == min(k)[0]]
p("kleinste ganze Zahlen zu den Ziffern, null nur wo es aussen null ist: eindeutig, bei X zwei Loesungen, die der Tausch verbindet", all(len(GZ[o]) == (2 if S[o] == "X" else 1) for o in R) and all(GZ[o][0] == GZ[o][1][::-1] for o in R if S[o] == "X"))
ohne = {min((x * x + y * y, (x, y)) for x in range(-7, 8) for y in range(-7, 8) if (x - I[o][2]) % 3 == 0 and (y - I[o][3]) % 3 == 0 and (x + y == 0) == null(ES[o]))[1] for o in R if S[o] == "X"}
p("ohne die Bedingung an die Aussendifferenz haette X die Zahlen von P", ohne == {(1, 1), (-1, -1)})
g = {o: v[0] for o, v in GZ.items() if len(v) == 1}
for o in R:
    if o not in g:
        a, c = GZ[o][0]; t = wo_[T(o[0])]; u = wo_[F.neg(o[0])]; tu = wo_[F.neg(T(o[0]))]; g[o] = (a, c); g[t] = (c, a); g[u] = (-a, -c); g[tu] = (-c, -a)
p("Tausch vertauscht die beiden Zahlen, Umkehr kehrt sie um", all(g[wo_[T(o[0])]] == g[o][::-1] and g[wo_[F.neg(o[0])]] == (-g[o][0], -g[o][1]) for o in R))
werte = {k: sorted({max(v, (-v[0], -v[1])) for v in (g[o] for o in R if S[o] == k)}) for k in list("NEDXLKSP") + ["Ziffer"]}
p("die ganzen Zahlen (a, b), bis auf das Vorzeichen", werte == {"N": [(0, 0)], "L": [(0, 0)], "E": [(1, -1)], "K": [(1, -1)], "D": [(0, 1), (1, 0)], "S": [(0, 1), (1, 0)], "X": [(1, -2), (2, -1)], "P": [(1, 1)], "Ziffer": [(1, 1)]}, werte)
def rang(M):
    M = [[Fr(x) for x in r] for r in M]; rk = 0
    for c in range(len(M[0])):
        i = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if i is None: continue
        M[rk], M[i] = M[i], M[rk]
        for j in range(rk + 1, len(M)):
            if M[j][c]: f = M[j][c] / M[rk][c]; M[j] = [x - f * y for x, y in zip(M[j], M[rk])]
        rk += 1
    return rk
r1, r2 = rang([EE[o] for o in R]), rang([list(EE[o]) + list(g[o]) for o in R])
p("jede ganzzahlige Beziehung zwischen den Aussenwerten der 23 Runden gilt auch fuer (a, b): wer die Aussenwerte erhaelt, erhaelt auch sie", r1 == r2 == 8, f"Rang {r1} und {r2}")
b1, b2 = [], []
for c in cwr([o for o in G21 if S[o] in "DX"], 3):
    s = {z3(I[o][2] + I[o][3]) for o in c}
    if len(s) == 1: b1.append(sum(I[o][2] + I[o][3] for o in c) % 3 == 0); b2.append(abs(sum(sum(g[o]) for o in c)))
p("Dreier aus D und X mit gleichem Drittel: als Drittel null, ganz gezaehlt immer +-3", all(b1) and set(b2) == {3}, f"{len(b1)} Dreier")
kls = lambda c, w: (reduce(lambda a, o: a * I[o][1], c, 1),) + tuple(sum(w[o][i] for o in c) for i in (0, 1))
zr = {o: I[o][2:] for o in R}; frk = defaultdict(list)
for r in range(1, 4):
    for c in cwr(frei, r): frk[kls(c, zr)[0], z3(kls(c, zr)[1]), z3(kls(c, zr)[2])].append(c)
b = [(kls(c, zr)[0], z3(kls(c, zr)[1]), z3(kls(c, zr)[2])) in frk for c in cwr([o for o in G21 if S[o] in "DX"], 3) if len({z3(sum(I[o][2:])) for o in c}) == 1]
p("zaehlt man nur Drittel, koennten alle diese Dreier in freie Runden zerfallen", all(b), f"{len(b)} von {len(b)}")
def poly(o):                                                     # Produkt der (x - T) ueber die Runde, Koeffizienten als Ziffern
    c = [1]
    for m in o:
        t = T(m); c = [F.sub(a, F.mul(t, d)) for a, d in zip([0] + c, c + [0])]
    return [zf(x) for x in c]
p("auf der T-Geraden: Vorzahlen des Polynoms einer Runde geben Produkt, Summe T und Summe m", all((lambda c: (c[0] * (-1)**len(o) == I[o][1], z3(-c[-2]) == I[o][2] if len(o) > 1 else True, z3(-c[1] * c[0]) == I[o][3] if len(o) > 1 else True) == (True, True, True))(poly(o)) for o in R))
b = []
for n in range(2, 9):
    H = W[n]; q = H.q - 1; f = nf = gn = 0; da = bytearray(q)
    for a in range(q):
        if da[a]: continue
        o = []; e = a
        while not da[e]: da[e] = 1; o.append(e); e = 3 * e % q
        if len(o) < n: continue
        s = reduce(H.add, [H.add(H.exp[e], H.exp[-e % q]) for e in o]); x = abs(fsum(cos(2 * pi * e / q) for e in o)) < 1e-9
        f += s == 0 and x; nf += s == 0 and not x; gn += s != 0 and x
    b.append((n, f, nf, gn))
p("frei heisst aussen null: bei Runden mit 2 und 4 Paaren ohne Ausnahme, bei 3, 5, 6, 7, 8 nicht", [(n, nf == 0 and gn == 0) for n, f, nf, gn in b] == [(2, True), (3, False), (4, True), (5, False), (6, False), (7, False), (8, False)], "freie Runden mit/ohne Aussensumme null: " + ", ".join(f"n={n}: {f}/{nf}" for n, f, nf, gn in b))

print("== Teil 6: Knoten, Wellen und Wurzeln")
TYP = defaultdict(set)
for o in G21: TYP[S[o]].add(g[o])
p("der Partner von D und X bei P ist das Gegenstueck der vertauschten Runde", all((v[0] - w[0], v[1] - w[1]) == (-v[1], -v[0]) for t in "DX" for v in TYP[t] for w in TYP["P"] if (v[0] - w[0], v[1] - w[1]) in TYP[t]))
kn = {(x, y, k) for x in "NEDX" for y in "NEDX" for k in "LKSP" if any((a[0] - c[0], a[1] - c[1]) in TYP[k] for a in TYP[x] for c in TYP[y])}
soll = {("N", "N", "L"), ("E", "E", "L"), ("D", "D", "L"), ("X", "X", "L"), ("E", "N", "K"), ("N", "E", "K"), ("D", "D", "K"), ("D", "X", "K"), ("X", "D", "K"),
        ("D", "N", "S"), ("N", "D", "S"), ("D", "E", "S"), ("E", "D", "S"), ("X", "E", "S"), ("E", "X", "S"), ("D", "D", "P"), ("X", "X", "P")}
p("Knoten Materie <-> Materie + Kraftart mit ganzen Zahlen", kn == soll, "L: jede mit sich; K: E-N, D-D', D-X; S: D-N, D-E, X-E; P: D und X mit Gegenstueck")
lei = sorted((v for o in G21 if S[o] in "DX" and sum(g[o]) == 1 for v in [g[o]]), key=lambda v: v[1])
p("im Fach +1 bilden X, D, D', X' eine Leiter mit Schritten (-1,+1), der Zahl von K", lei == [(2, -1), (1, 0), (0, 1), (-1, 2)], lei)
p("im Fach 0 bilden E, N, Gegenstueck von E die Leiter mit demselben Schritt", sorted({g[o] for o in G21 if S[o] in "EN"}, key=lambda v: v[1]) == [(1, -1), (0, 0), (-1, 1)])
wei = lambda r: bild(r, lambda F, m, z: (m, F.add(z, 1)))[1:4]
gel = [r for r in alle if r[2]]; neu_ = [r for r in alle if not r[2]]
p("Satz 7: alles Geladene auf der Flaeche hat drei verschieden geladene Kopien, alles Neutrale drei gleich geladene", all(wei(r) != r[1:4] for r in gel) and all(wei(r) == r[1:4] for r in neu_), f"{len(gel)} geladene, {len(neu_)} neutrale Runden bis 6 Paare")
p("Satz 7: ein Kraftteilchen mit festem k und q = +-1 erreicht von E aus mit einem N immer genau zwei der drei Kopien, eines mit q = 0 laesst jede Kopie, wie sie ist", all(sum(any(z3(q * j - x) == k for x in PM) for j in (-1, 0, 1)) == 2 for q in PM for k in (-1, 0, 1)))
def kq_(F, m, z):                                                # k, q und Laenge einer Runde auf der Flaeche, fuer jede Zahl von Ziffern
    r = t = c = 0; a, b = m, z
    while True:
        r = F.add(r, F.sub(F.mul(a, a), F.mul(b, a))); t = F.add(t, F.inv(a)); c += 1; a, b = F.takt(a), F.takt(b)
        if (a, b) == (m, z): return z3(zf(r) + c), zf(t)
b = []
for n in range(2, 9):
    F_ = W[n]; wu = defaultdict(list); da = set()
    for z in range(F_.q): wu[F_.sub(F_.takt(z), z)].append(z)
    for m in range(1, F_.q):
        for z in wu.get(F_.add(m, F_.inv(m)), []):
            if (m, z) in da: continue
            x, y = m, z
            while (x, y) not in da: da.add((x, y)); x, y = F_.takt(x), F_.takt(y)
            k, q = kq_(F_, m, z); b.append(kq_(F_, m, F_.add(z, 1)) == (z3(k + q), q) and kq_(F_, F_.inv(m), z) == (-k, -q) and kq_(F_, F_.neg(m), F_.neg(z)) == (k, -q))
p("allgemein: Weiterruecken macht k zu k+q, der Tausch k zu -k, das Umkehren aller Vorzeichen laesst k; Probe zum Beweis mit 2 bis 8 Ziffern", all(b) and len(b) == 1408, f"{len(b)} Runden")
p("Satz 7 (b): behandelt ein Schritt alle Kopien gleich und aendert er q um eins, so aendert er k auf den drei Kopien um drei verschiedene Werte", all(len({z3((k2 + q2 * i) - (k1 + q1 * i)) for i in range(3)}) == (3 if z3(q2 - q1) else 1) for q1 in (-1, 0, 1) for q2 in (-1, 0, 1) for k1 in (-1, 0, 1) for k2 in (-1, 0, 1)))
p("genau drei Kopien, weil k ein Rest ist: ganz gezaehlt kaeme bei jedem weiteren Schritt ein neuer Wert dazu", all(len({z3(k + q * i) for i in range(60)}) == 3 and len({k + q * i for i in range(60)}) == 60 for q in PM for k in (-1, 0, 1)))
# Zahlen u+v*omega mit Bruechen, exakt
O, E1 = (Fr(0), Fr(0)), (Fr(1), Fr(0)); w_ = lambda e: ((Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(-1), Fr(-1)))[e % 3]
ad_ = lambda x, y: (x[0] + y[0], x[1] + y[1]); sb = lambda x, y: (x[0] - y[0], x[1] - y[1])
ml = lambda x, y: (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1]); bq = lambda x: x[0]**2 - x[0] * x[1] + x[1]**2
def iv_(x): n = bq(x); return ((x[0] - x[1]) / n, -x[1] / n)
# Wellen: E_j -> N_(j+d) + K mit k_K = q*j - kappa; Welle r = Summe omega^(r j) |j>. Amplitude fuer E_r -> N_s + K_b, mal 3^(3/2)
def amp(gl, r_, s_, b_): return reduce(ad_, [ml((Fr(gl.get((i - j) % 3, 0)), Fr(0)), w_(r_ * j - s_ * i - b_ * j)) for i in range(3) for j in range(3)], O)
fo_ = [{0: 1}, {1: 1}, {0: 1, 1: 2}, {0: 1, 1: 1, 2: 1}]
p("Satz 7: das Weiterruecken macht aus omega^k mal Welle dieselbe Welle mit omega^(k+q); festes k und festes r zugleich nur bei q = 0", all((len({z3(k + q * i) for i in range(3)}) == 1) == (q == 0) for q in (-1, 0, 1) for k in (-1, 0, 1)))
p("Satz 7: bevorzugt ein Vorgang keine Kopie, so geht nur r_E = r_N + r_K, bei jeder Staerkeverteilung", all((amp(gl, x, y, u) == O) or (x - y - u) % 3 == 0 for gl in fo_ for x, y, u in product(range(3), repeat=3)))
p("Satz 7: wird die Kopie mitgenommen, so ist die Staerke von K mit r = 0 fuer alle drei Wellen gleich", all(len({bq(amp(gl, x, x, 0)) for x in range(3)}) == 1 and bq(amp(gl, 0, 0, 0)) == 9 for gl in fo_[:2]) and len({bq(amp(fo_[2], x, x, 0)) for x in range(3)}) > 1)
p("Zerfall des Myons: r_1 -> r_2 mit N(r_1) und Gegenstueck von N(r_2) geht fuer alle r_1, r_2 auf", all((x - (y + x - y)) % 3 == 0 for x in range(3) for y in range(3)))
p("Tau in drei: von den sechs Faellen mit e und mu gehen genau zwei auf, bei jeder Zuordnung der drei Wellen", all([(x, y, u) for x, y in (("e", "e"), ("e", "m"), ("m", "m")) for u in "em" if (v["t"] - v[x] - v[y] + v[u]) % 3 == 0] == [("e", "e", "m"), ("m", "m", "e")] for z_ in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)) for v in [dict(zip("emt", z_))]))
hf = {h: {(q, x) for q in PM for x in PM if q * x == h} for h in PM}
p("zwei Haelften q_E*k_N = +1 und -1: der Tausch laesst jede stehen, das Umkehren der Vorzeichen vertauscht sie; in der Haelfte +1 bleibt q bei E, k bei N erhalten", all({(-q, -x) for q, x in hf[h]} == hf[h] for h in PM) and {(-q, x) for q, x in hf[1]} == hf[-1] and all(q == x for q, x in hf[1]))
p("mit r = 0 gibt es unter den freien Kraftsorten genau drei Wellen: eine neutrale und zwei geladene", sorted(Q0 for Q0 in {(S[o], I[o][2]) for o in frei if I[o][1] == 1}) == [("K", -1), ("K", 1), ("L", 0)])
# Schritte (t, mu) auf drei Stellen, exakt
def reduz(M):
    M = [r[:] for r in M]; rk = 0; piv = []
    for c in range(len(M[0]) if M else 0):
        i = next((i for i in range(rk, len(M)) if M[i][c] != O), None)
        if i is None: continue
        M[rk], M[i] = M[i], M[rk]; v = iv_(M[rk][c]); M[rk] = [ml(v, x) for x in M[rk]]
        for j in range(len(M)):
            if j != rk and M[j][c] != O: f = M[j][c]; M[j] = [sb(x, ml(f, y)) for x, y in zip(M[j], M[rk])]
        piv.append(c); rk += 1
    return M[:rk], piv
fl = lambda A: [x for r in A for x in r]; rg = lambda L: len(reduz([fl(A) for A in L])[0]) if L else 0
mm = lambda A, B: [[reduce(ad_, [ml(A[i][k], B[k][j]) for k in range(len(A))]) for j in range(len(A))] for i in range(len(A))]
ma = lambda A, B: [[ad_(x, y) for x, y in zip(r, s)] for r, s in zip(A, B)]; kom = lambda A, B: [[sb(x, y) for x, y in zip(r, s)] for r, s in zip(mm(A, B), mm(B, A))]
St = lambda t, mu: [[w_(mu * j) if (j + t) % 3 == i else O for j in range(3)] for i in range(3)]
kr = lambda A, B: [[ml(a, b) for a in ra for b in rb] for ra in A for rb in B]
Id = St(0, 0); Tsch = [[E1 if (i + j) % 3 == 0 else O for j in range(3)] for i in range(3)]; TM = [x for x in product(range(3), repeat=2) if x != (0, 0)]; acht = [St(*x) for x in TM]
p("neun Schritte (t, mu) zwischen drei Stellen sind unabhaengig, ohne das Nichtstun acht", rg(acht + [Id]) == 9 and rg(acht) == 8)
def kommutante(L, n):                                            # alle Matrizen, die mit den gegebenen vertauschen
    ze = []
    for A in L:
        for i, j in product(range(n), repeat=2):
            z_ = [O] * (n * n)
            for k in range(n): z_[k * n + j] = ad_(z_[k * n + j], A[i][k]); z_[i * n + k] = sb(z_[i * n + k], A[k][j])
            ze.append(z_)
        ze = reduz(ze)[0]
    B, piv = reduz(ze); out = []
    for f in (c for c in range(n * n) if c not in piv):
        v = [O] * (n * n); v[f] = E1
        for r, c in enumerate(piv): v[c] = sb(O, B[r][f])
        out.append([v[i * n:(i + 1) * n] for i in range(n)])
    return out
fa = [kr(St(1, 0), Id), kr(St(0, 1), Id)]; zw = [kr(Id, A) for A in acht + [Id]]; K9 = kommutante(fa, 9)
p("zweiter Zaehler (a): mit allen acht Farbschritten vertauschen genau die neun Schritte des zweiten Zaehlers", len(K9) == 9 and rg(K9 + zw) == 9)
gg = {x: next(y for y in TM if any(mm(mm(Tsch, St(*x)), Tsch) == [[ml(w_(e), v) for v in r] for r in St(*y)] for e in range(3))) for x in TM}
p("zweiter Zaehler (b): der Tausch macht aus (t, mu) den Schritt (-t, -mu), vier Paare; stehen bleiben vier Summen und das Nichtstun", all(gg[t, m] == (-t % 3, -m % 3) for t, m in TM) and len(kommutante(fa + [kr(Id, Tsch)], 9)) == 5)
vier_ = [ma(St(*x), mm(mm(Tsch, St(*x)), Tsch)) for x in ((1, 0), (0, 1), (1, 1), (1, 2))]; abl = [kom(A, B) for A in vier_ for B in vier_]
zen = [[fl(kom(A, B))[e] for A in vier_] for B in vier_ for e in range(9)]; dz = 4 - len(reduz(zen)[0])
b3 = []
for A in abl:
    if rg(b3 + [A]) > len(b3): b3.append(A)
p("zweiter Zaehler (c): die vier Summen zerfallen in eine, die mit allen vertauscht, und drei, deren Vertauschungen wieder genau diese drei geben", rg(vier_) == 4 and dz == 1 and len(b3) == 3 and rg([kom(A, B) for A in b3 for B in b3]) == 3)
ges = [kr(A, Id) for A in acht] + [kr(Id, A) for A in vier_]
p("zweiter Zaehler (d): zusammen 8 + 3 + 1 Schritte, abgeschlossen unter Vertauschen", rg(ges) == 12 and rg(ges + [kom(A, B) for A in ges for B in ges]) == 12)

kp_ = {(1, 0): lambda u: u[1], (0, 1): lambda u: u[0], (1, 1): lambda u: (u[0] - u[1]) % 3}      # gebundene Runde laeuft in Richtung d, Kopie = ruhender Zaehler
b = []
for d, c in kp_.items():
    for u in product(range(3), repeat=2):
        v = ((u[0] + 1) % 3, (u[1] - 1) % 3); b.append(c(((u[0] + d[0]) % 3, (u[1] + d[1]) % 3)) == c(u) and sum(v) % 3 == sum(u) % 3 and c(v) != c(u))
p("zweiter Zaehler (e): ein Schritt auf ihm laesst die Farbe und aendert bei D und X die Kopie; mit dem W hat er nichts zu tun, denn der Tausch macht aus K sein Gegenstueck", all(b) and {v[::-1] for v in TYP["K"] if v == (1, -1)} == {(-1, 1)})
# Satz 8: Wurzeln
art = {m: S[o] for o in G21 for m in o}; art.update({1: "+1", 2: "-1"}); wo2 = {m: o for o in G21 for m in o}
qd = {(art[m], art[F.mul(m, m)]) for m in range(1, F.q)}
p("Quadrieren fuehrt N nach E, E nach L, D und X nach S, S nach K, K und P nach P", qd == {("N", "E"), ("E", "L"), ("L", "-1"), ("-1", "+1"), ("+1", "+1"), ("D", "S"), ("X", "S"), ("S", "K"), ("K", "P"), ("P", "P")})
wz = defaultdict(set)
for m in range(1, F.q): wz[F.mul(m, m)].add(wo2.get(m))
p("Satz 8: beide Wurzeln eines E liegen in derselben Runde N, und zu jedem E gehoert ein eigenes N", all(len(wz[m]) == 1 and {S[o] for o in wz[m]} == {"N"} for e in G21 if S[e] == "E" for m in e) and len({next(iter(wz[e[0]])) for e in G21 if S[e] == "E"}) == 2)
wu_ = defaultdict(list)
for z in range(F.q): wu_[F.sub(F.takt(z), z)].append(z)
b = []
for e in (o for o in G21 if S[o] == "E"):
    for m in next(iter(wz[e[0]])):
        z0 = F.sub(F.add(m, F.pot(m, 3)), F.add(F.pot(m, 5), F.pot(m, 7)))
        b.append(all(kq_(F, m, z)[0] == I[wo2[F.mul(m, m)]][2] for z in wu_[F.add(m, F.inv(m))]) and F.pot(m, 8) == 2 and F.sub(F.takt(z0), z0) == F.add(m, F.inv(m)) and zf(F.neg(F.add(F.pot(m, 2), F.pot(m, 6)))) == I[wo2[F.mul(m, m)]][2])
p("Satz 8: fuer die Wurzel N eines E ist immer k_N = q_E; z = m + m^3 - m^5 - m^7 loest z^3 - z = T + m", all(b) and len(b) == 8)
p("das Umkehren aller Vorzeichen fuehrt E in sein Gegenstueck und laesst jedes N stehen, aendert also die Paarung; der Tausch erhaelt sie", all(wo2[F.neg(e[0])] != e and F.neg(n[0]) in n and wz[T(e[0])] == {wo2[T(n[0])]} for e in G21 if S[e] == "E" for n in wz[e[0]]))
b = []
for n in (2, 4):                                                 # Wurzel in der doppelt so langen Welt
    G = W[2 * n]; e = (G.q - 1) // (3**n - 1); da = set()
    for i in range(0, G.q - 1, e):
        o = runde(G, G.exp[i])
        if o[0] in da or len(o) != n: continue
        da.update(o)
        if zf(reduce(G.mul, o)) == -1: b.append((n, kenn(G, runde(G, G.exp[i // 2]))))
p("Satz 8 (a): die Wurzel jedes Dings mit Produkt - hat doppelt so viele Takte, Summe T = Summe m = 0 und wieder Produkt -; geprueft an E und an N, D, X", all(k == (2 * n, -1, 0, 0) for n, k in b) and [n for n, _ in b].count(2) == 2 and [n for n, _ in b].count(4) == 10)
p("die Wurzeln von D und X liegen nicht in der Welt mit vier Ziffern", all(not wz[m] for o in G21 if S[o] in "DX" for m in o))

print("== Teil 7: Vergleich mit den bekannten Teilchen")
fo = []
for j in range(-9, 8):                                           # Q = (j a + (j+3) b)/3: E hat -1, Geschlossenes hat ganze Ladung
    Q = lambda v: Fr(j * v[0] + (j + 3) * v[1], 3); fo.append((max(abs(Q(v)) for v in ((1, 0), (0, 1))), j))
al = [Fr(i, 60) for i in range(-180, 181)]                       # alle linearen Formeln Q = x a + (x+1) b mit Q(1,-1) = -1 und ganzer Ladung bei (3,0), (2,1), (1,2), (0,3)
g3 = [x for x in al if all((x * a + (x + 1) * c).denominator == 1 for a, c in ((3, 0), (2, 1), (1, 2), (0, 3)))]
p("Ladung linear in a und b, E hat -1, Geschlossenes hat ganze Ladung: Q = (j a + (j+3) b)/3 mit ganzem j", all((3 * x).denominator == 1 for x in g3) and len(g3) == 19)
p("fuer j = 0 waeren alle Ladungen ganz (D: 0 und 1); Drittel entstehen erst durch die Wahl der kleinsten", Fr(0 * 1 + 3 * 0, 3) == 0 and Fr(0 * 0 + 3 * 1, 3) == 1)
p("am kleinsten ist sie fuer j = -1 und das Spiegelbild j = -2: Q = (2b-a)/3", sorted(j for m, j in fo if m == min(fo)[0]) == [-2, -1] and min(fo)[0] == Fr(2, 3))
Q = lambda v: Fr(2 * v[1] - v[0], 3); B = lambda v: Fr(v[0] + v[1], 3)
p("dieselbe Formel als Q = I + B/2 mit I = (b-a)/2 und B = (a+b)/3", all(Q(v) == Fr(v[1] - v[0], 2) + B(v) / 2 for v in g.values()))
lq = {k: sorted({Q(v) for v in TYP[k]}) for k in "NEDXLKSP"}
p("Ladungen: N 0; E +-1; D +-1/3, +-2/3; X +-4/3, +-5/3; L 0; K +-1; S +-1/3, +-2/3; P +-1/3", lq == {"N": [0], "E": [-1, 1], "D": [Fr(-2, 3), Fr(-1, 3), Fr(1, 3), Fr(2, 3)], "X": [Fr(-5, 3), Fr(-4, 3), Fr(4, 3), Fr(5, 3)], "L": [0], "K": [-1, 1], "S": [Fr(-2, 3), Fr(-1, 3), Fr(1, 3), Fr(2, 3)], "P": [Fr(-1, 3), Fr(1, 3)]})
c24 = Counter(Q(g[o]) for o in G21 if S[o] in "NED" for _ in range(3))
p("N, E und D mit je drei Kopien: 24 Zustaende, Ladung 0 sechsmal, +-1/3, +-2/3, +-1 je dreimal, wie in Dok. 423", c24 == {Fr(0): 6, Fr(1): 3, Fr(-1): 3, Fr(1, 3): 3, Fr(-1, 3): 3, Fr(2, 3): 3, Fr(-2, 3): 3} and sum(c24.values()) == 24)
Dp = [g[o] for o in G21 if S[o] == "D" and sum(g[o]) == 1]; ad = lambda *v: tuple(map(sum, zip(*v)))
p("Dreier aus D: Ladungen -1, 0, 1, 2 und B = 1; Paare D mit Gegenstueck: -1, 0, 1 und B = 0", {(Q(ad(*c)), B(ad(*c))) for c in cwr(Dp, 3)} == {(-1, 1), (0, 1), (1, 1), (2, 1)} and {(Q(ad(a, (-c[0], -c[1]))), B(ad(a, (-c[0], -c[1])))) for a in Dp for c in Dp} == {(-1, 0), (0, 0), (1, 0)})
p("Zerfall des Neutrons: (2,1) -> (1,2) + E + N geht auf, Produkt - auf beiden Seiten", ad((1, 2), (1, -1), (0, 0)) == (2, 1) and (-1)**3 == (-1)**3 * -1 * -1)
fr_B = {B(g[o]) for o in frei}
p("nichts Freies traegt B: der Dreier kann bei ganzer Zaehlung nicht in Freies zerfallen", fr_B == {0})

bek = [o for o in G21 if S[o] in "NED"]; geht_ = defaultdict(set)
for i in (1, 2, 3):
    for c in cwr(bek, i): geht_[kls(c, g)].add("+".join(sorted(S[x] for x in c)))
b = {S[o]: min(geht_[(I[o][1],) + g[o]], key=lambda t: (t.count("+"), t != "D+E+N", t)) for o in G21 if S[o] in "XKSP" and geht_[(I[o][1],) + g[o]]}
p("keine der vier unbekannten Sorten ist geschuetzt: jede kann nach Produkt, a und b in Bekanntes uebergehen", all(geht_[(I[o][1],) + g[o]] for o in G21 if S[o] in "XKSP") and "E+N" in geht_[(1, 1, -1)] and b["X"] == "D+E+N" and b["P"] == "D+D", b)
# Satz 9: W+ als Schritt zwischen den Sorten, Staerke s[i] auf der Sprosse von i nach i+1; Zahlen des neutralen Schritts W+W- - W-W+
neutral = lambda s: [(s[i - 1]**2 if i else 0) - (s[i]**2 if i < len(s) else 0) for i in range(len(s) + 1)]
ql = [Q(v) for v in lei]
p("Satz 9 (a): der neutrale Schritt hat auf jeder Leiter die Summe null und ist auf der Leiter X, D, D', X' nie ein Vielfaches der Ladung", ql == [Fr(-4, 3), Fr(-1, 3), Fr(2, 3), Fr(5, 3)] and all(sum(neutral(s)) == 0 and any(neutral(s)[i] * ql[j] != neutral(s)[j] * ql[i] for i in range(4) for j in range(i)) for s in product(range(5), repeat=3) if any(s)))
vt = lambda v: v[::-1]
p("der Tausch zerlegt die Ladung: I = (b-a)/2 wechselt das Vorzeichen, B/2 bleibt, zusammen Q", all((Q(v) - Q(vt(v))) / 2 == Fr(v[1] - v[0], 2) and (Q(v) + Q(vt(v))) / 2 == B(v) / 2 for v in g.values()))
p("Satz 9 (a), zweiter Weg: achten die Staerken den Tausch, so wechselt der neutrale Schritt dabei das Vorzeichen; die Ladung der D tut das nicht", all(neutral(s)[::-1] == [-x for x in neutral(s)] for s in product(range(5), repeat=3) if s == s[::-1]) and all(Q(vt(v)) != -Q(v) for v in ((1, 0), (0, 1))) and Q((-1, 1)) == -Q((1, -1)))
p("Satz 9 (a): Ladungen, die von Sprosse zu Sprosse um eins steigen, haben mit Dritteln nie die Summe null, mit ganzen und halben Zahlen schon", not any(sum(Fr(t, 3) + i for i in range(l)) == 0 for t in range(-90, 91) if t % 3 for l in range(1, 31)) and all(any(sum(Fr(t, 2) + i for i in range(l)) == 0 for t in range(-90, 91)) for l in range(1, 31)))
xs = lambda l, i: Fr(i * (l + 1 - i), 2)                         # Quadrat der Staerke auf Sprosse i bei l Sprossen, in Einheiten von lambda
def det_(l): a, b = 1, 2; return b if l == 1 else reduce(lambda ab, _: (ab[1], 2 * ab[1] - ab[0]), range(l - 1), (a, b))[1]
p("Satz 9 (b): gibt W+ mit dem neutralen Schritt wieder ein Vielfaches von W+, so liegen die Staerken fest: Quadrate 1 bei zwei Sorten, 2, 2 bei drei, 3, 4, 3 bei vier", all(2 * xs(l, i) - xs(l, i - 1) - xs(l, i + 1) == 1 for l in range(1, 12) for i in range(1, l + 1)) and all(det_(l) == l + 1 for l in range(1, 12)) and [[2 * xs(l, i) for i in range(1, l + 1)] for l in (1, 2, 3)] == [[1], [2, 2], [3, 4, 3]])
gz = [complex(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1)]; sk = lambda v, w: sum(a.conjugate() * b for a, b in zip(v, w)); arten = Counter(); falsch = 0
for v in product(gz, repeat=2):                                  # Pfeile v (E zu den beiden N) und u (die N zum Gegenstueck), kleine ganze komplexe Zahlen, exakt
    for u in product(gz, repeat=2):
        vv, uu, uv = sk(v, v).real, sk(u, u).real, sk(u, v)
        if vv == 0 or uu == 0: continue
        l1 = [2 * vv * v[i] - uv * u[i] for i in (0, 1)]; l2 = [2 * uu * u[i] - uv.conjugate() * v[i] for i in (0, 1)]
        la = 2 * vv if uv == 0 else vv; geht__ = all(l1[i] == la * v[i] and l2[i] == la * u[i] for i in (0, 1)); par = v[0] * u[1] == v[1] * u[0]
        geht2 = any(all(l1[i] == x * v[i] and l2[i] == x * u[i] for i in (0, 1)) for x in range(1, 40))
        falsch += geht2 != (vv == uu and (uv == 0 or par)) or geht2 != geht__
        if geht2: arten["zwei Leitern aus zwei Sorten" if uv == 0 else "eine Leiter aus drei"] += 1
p("Satz 9 (b): fuer E, die beiden N und das Gegenstueck gibt es genau zwei Arten: Pfeile senkrecht oder parallel, je gleich lang", falsch == 0 and len(arten) == 2, dict(arten))
p("Satz 9: auf der Leiter aus drei Sorten ist der neutrale Schritt die Ladung, und kein N spuert ihn; auf zwei Leitern aus zwei spuert es ihn", neutral([1, 1]) == [-1, 0, 1] and neutral([1]) == [-1, 1])
IW = {("E", 1): (Fr(-1, 2), 1), ("N", 1): (Fr(1, 2), 1), ("N", -1): (Fr(-1, 2), -1), ("Eq", -1): (Fr(1, 2), -1)}; LQ = {"E": (1, -1), "N": (0, 0), "Eq": (-1, 1)}
p("Ladung Q = I_W + (B - l)/2 auf den Leitern aus zwei Sorten, fuer Leptonen und fuer die beiden D", all(Q(LQ[s]) == i - Fr(l, 2) for (s, _), (i, l) in IW.items()) and all(Q(v) == i + B(v) / 2 for v, i in (((1, 0), Fr(-1, 2)), ((0, 1), Fr(1, 2)), ((-1, 0), Fr(1, 2)), ((0, -1), Fr(-1, 2)))))
p("neun gleich starke Wege des W: 1/9 je Lepton; mit einem X in der Leiter der D 1/15, mit beiden 1/27; mit 4 % mehr fuer die Quarks 10,8 %", Fr(1, 3 + 6) == Fr(1, 9) and Fr(1, 3 + 6 * 2) == Fr(1, 15) and Fr(1, 3 + 6 * 4) == Fr(1, 27) and round(100 / (3 + 6 * 1.04), 1) == 10.8)
# W zwischen den beiden D: Stellungen (zT, zm); Kopie des einen D ist zm, des anderen zT; V achtet zT+1 und zm+1 und laesst zT+zm stehen
F9 = list(product(range(3), repeat=2)); offen = {(u, v) for u in F9 for v in F9 if sum(u) % 3 == sum(v) % 3}; bahn = []
while offen:
    st = [min(offen)]; bb = set()
    while st:
        u, v = x = st.pop()
        if x in bb: continue
        bb.add(x); st += [(((u[0] + s0) % 3, (u[1] + s1) % 3), ((v[0] + s0) % 3, (v[1] + s1) % 3)) for s0, s1 in ((1, 0), (0, 1))]
    offen -= bb; bahn.append(bb)
def paar(bb):                                                    # welche Wellen (r des einen, r des anderen) verbunden werden
    erg = set()
    for r1, r2, c in product(range(3), repeat=3):
        z_ = Counter((r1 * j - r2 * i) % 3 for j in range(3) for i in range(3) if (((c - j) % 3, j), (i, (c - i) % 3)) in bb)
        if len({z_[e] for e in range(3)}) > 1: erg.add((r1, r2))
    return erg
p("achtet das W das Weiterruecken auf beiden Zaehlern und laesst es die Farbe stehen, so verbindet es die Welle r des einen D nur mit der Welle -r des anderen", len(bahn) == 3 and all(paar(bb) == {(0, 0), (1, 2), (2, 1)} for bb in bahn))
# Satz 10: was Tausch und Umkehren mit den Kopien machen
kopE = lambda m, z: zf(F.sub(z, F.add(m, F.inv(m)))); EE = [(e, m, z) for e in G21 if S[e] == "E" for m in e for z in wu_[F.add(m, F.inv(m))]]
p("Satz 10: der Tausch fuehrt die Kopie j von E in die Kopie j des Gegenstuecks, das Umkehren in die Kopie -j, beides zusammen E in sich mit j -> -j", all(kopE(F.inv(m), z) == kopE(m, z) and wo2[F.inv(m)] != e and kopE(F.neg(m), F.neg(z)) == -kopE(m, z) and wo2[F.neg(m)] != e and wo2[F.neg(F.inv(m))] == e and kopE(F.neg(F.inv(m)), F.neg(z)) == -kopE(m, z) for e, m, z in EE) and len(EE) == 12)
p("Satz 10: bei den D fuehrt der Tausch die Kopie z des einen (Zaehler von m) in die Kopie z des anderen (Zaehler von T)", all(S[wo2[F.inv(m)]] == "D" and I[wo2[F.inv(m)]][2:] == (0, I[o][2]) and z in wu_[F.inv(F.inv(m))] for o in G21 if S[o] == "D" and I[o][3] == 0 for m in o for z in wu_[m]))
# Masse der Welle r bei Kopplung C zwischen Nachbarkopien: A + C w^r + konj; C = u + v w mit Bruechen, konj(w) = w^2
def welle(A_, C_, r): k_ = lambda x: (x[0] - x[1], -x[1]); s_ = ml(C_, w_(r)); return ad_((Fr(A_), Fr(0)), ad_(s_, k_(s_)))
p("Satz 10: ist die Kopplung der Kopien reell, so sind r = +1 und -1 gleich schwer, sonst nicht", all((welle(5, (Fr(u), Fr(v)), 1) == welle(5, (Fr(u), Fr(v)), 2)) == (v == 0) and welle(5, (Fr(u), Fr(v)), 0)[1] == 0 for u in range(-3, 4) for v in range(-3, 4)))
def huelle(L):                                                   # kleinste Menge, die mit je zweien auch die Vertauschung enthaelt
    B_ = []
    for A in L:
        if rg(B_ + [A]) > len(B_): B_.append(A)
    while True:
        neu = [kom(X_, Y_) for i, X_ in enumerate(B_) for Y_ in B_[:i]]; alt = len(B_)
        for A in neu:
            if any(x != O for r in A for x in r) and rg(B_ + [A]) > len(B_): B_.append(A)
        if len(B_) == alt: return B_
hoch, runter = [[O, O], [E1, O]], [[O, E1], [O, O]]              # Leiter (E, N): E -> N und zurueck; Kopie j mit Phase omega^(r j)
Kw = lambda r: [kr(hoch, St(0, r)), kr(runter, St(0, -r))]; Li = kr([[(Fr(-1), Fr(0)), O], [O, O]], Id)
p("eine einzelne Welle von K gibt mit dem Licht vier Vermittler, gleich welche; zwei verschiedene verlangen alle drei und zusammen zehn", [len(huelle(Kw(r) + [Li])) for r in range(3)] == [4, 4, 4] and [len(huelle(Kw(r) + Kw(s_) + [Li])) for r, s_ in ((0, 1), (0, 2), (1, 2))] == [10, 10, 10] and rg(huelle(Kw(0) + Kw(1) + [Li]) + Kw(2)) == 10)
eK = {r[2:4] for r in alle if r[0] == 4 and r[1] == 1 and r[2]}; eE = {r[2:4] for r in alle if r[0] == 2 and r[1] == -1 and r[2]}
p("zwei K koennen nach Produkt, a, b, q und k in zwei E und zwei L uebergehen: die Leptonenzahl ist nicht geschuetzt wie B", eK == eE and len(eE) == 6 and TYP["K"] == TYP["E"] and 1 * 1 == (-1) * (-1) and 4 + 4 == 2 + 2 + 2 + 2)
print("== Teil 8: Gegenproben")
f2 = [o for o in R if (I[o][2] - I[o][3]) % 3 == 0]
p("mit T-m statt T+m waeren 11 der 23 Runden frei, und bei vier davon (X) waere die Aussendifferenz nicht null", len(f2) == 11 and sorted(S[o] for o in f2 if not null(ED[o])) == ["X"] * 4)
H = W[3]; R3 = runden(H); k3 = [kenn(H, o) for o in R3]
p("mit drei Ziffern: 10 Runden, vier davon frei, keine mit T+m = 0 (kein L), keine Ladungsfreie mit Produkt +", len(R3) == 10 and sum((k[2] + k[3]) % 3 == 0 for k in k3) == 4 and not any(H.add(o[0], H.inv(o[0])) == 0 for o in R3) and not any(k[1] == 1 and k[2] == k[3] == 0 for k in k3))
H = W[2]; R2_ = [o for o in runden(H) if len(o) == 2]
p("mit zwei Ziffern gibt es nur L und E", sorted(kenn(H, o)[1:] for o in R2_) == [(-1, -1, 1), (-1, 1, -1), (1, 0, 0)])
b = Counter()
for r in (1, 2, 3):
    for c in cwr(G21, r): b[(sum(len(o) for o in c),) + kls(c, g), sum(1 for o in c) % 2] += 1
ge = sum(1 for k, x in b if x == 0 and (k, 1) in b); al_ = len({k for k, x in b})
p("waeren alle 21 Runden Materie, muesste ihre Zahl modulo 2 erhalten bleiben; bis drei Runden verletzen das mehrere Klassen, das Produkt nie", ge > 0, f"{ge} von {al_} Klassen gemischt")

print("== Teil 9: Was den Dreier schuetzt, die strengere Regel, der Tausch")
# Enden der T-Geraden: Sammlung = Polynom p(x) = Produkt der (x-T); Umwandlung p -> p', wenn p/p' an x = unendlich (m = 0) bis zur Ordnung e1 und an x = 0 (T = 0) bis zur Ordnung e2 dieselbe Zahl hat
b = {}
for n in (4, 5, 6):
    for e1, e2 in product((1, 2), repeat=2):
        kl = defaultdict(set)
        for c in product(range(3), repeat=n):
            if c[-1]: sT, sm = -c[0] % 3, -c[-2] * c[-1] % 3; kl[(c[-1],) + (sT,) * (e1 - 1) + (sm + 5,) * (e2 - 1)].add((sT, sm))
        b[n, e1, e2] = (all(len({(x + y) % 3 for x, y in v}) == 1 for v in kl.values()), all(len(v) == 1 for v in kl.values()), len(kl))
p("jedes Ende fuer sich: das Drittel T+m bleibt nur erhalten, wenn beide Enden auch das naechste Glied festhalten; dann bleiben Summe T und Summe m einzeln, 18 Klassen", all(v == ((True, True, 18) if k[1:] == (2, 2) else (False, False, 2 * 3**(k[1] + k[2] - 2))) for k, v in b.items()))
rD = {g[o]: o for o in G21 if S[o] == "D"}; rE = {g[o]: o for o in G21 if S[o] == "E"}; rL = next(o for o in G21 if S[o] == "L")
li_, re_ = (rD[0, 1], rD[0, 1], rD[1, 0]), (rE[-1, 1],) + (rL,) * 5; zg = lambda c: (sum(len(o) for o in c), reduce(lambda a, o: a * I[o][1], c, 1), sum(sum(I[o][2:]) for o in c) % 3, sum(Q(g[o]) for o in c)); rst = lambda c: tuple(sum(I[o][i] for o in c) % 3 for i in (2, 3))
p("Gegenbeispiel: (2,1)-Dreier aus D -> E und fuenf L hat gleiche Zahl, gleiches Produkt, gleiches Drittel und gleiche Ladung, aber andere Reste; die getrennte Pruefung ist also eine Setzung", zg(li_) == zg(re_) == (12, -1, 0, 1) and rst(li_) == (1, 2) and rst(re_) == (2, 1))
from math import gcd
sp_ = range(-36, 37); wk = lambda al_, be: {a + c for a in sp_ for c in sp_ if al_ * a + be * c == 0 and a % 3 == 0}
form = [(x, y) for x in range(-7, 8) for y in range(-7, 8) if gcd(x, y) == 1]
p("Satz 6 (b): bleibt eine Ladung (alpha a + beta b)/3 genau und Summe T als Rest, so aendert sich a+b nur um Vielfache von 9, wenn sie bei allem ohne Drittel ganz ist", all(all(v % 9 == 0 for v in wk(x, y)) for x, y in form if (x - y) % 3 == 0), f"{sum((x - y) % 3 == 0 for x, y in form)} Ladungen")
p("ohne diese Eigenschaft gilt es nicht, auch nicht fuer Q = b, wo die D die ganzen Ladungen 1 und 0 haetten", all(any(v % 9 for v in wk(x, y)) for x, y in form if (x - y) % 3 and max(abs(x), abs(y)) < 7) and any(v % 9 for v in wk(0, 1)) and all((3 * v[1]) % 3 == 0 for v in g.values()))
p("a = 2B - Q, b = B + Q und a - b = B - 2Q fuer alle 23 Runden", all(v[0] == 2 * B(v) - Q(v) and v[1] == B(v) + Q(v) and v[0] - v[1] == B(v) - 2 * Q(v) for v in g.values()))
sq = lambda *v: (sum(x[0] for x in v) + sum(Q(x) for x in v)) % 3; mn = lambda v: (-v[0], -v[1])
p("Summe T plus Ladung: null bei allem Freien und bei Paaren aus D und Gegenstueck, zwei bei jedem Dreier aus D mit Drittel +1", all(sq(g[o]) == 0 for o in frei) and all(sq(a, mn(c)) == 0 for a in Dp for c in Dp) and all(sq(*c) == 2 for c in cwr(Dp, 3)))
u_, d_, e_, ep, nu_ = (0, 1), (1, 0), (1, -1), (-1, 1), (0, 0); Pr, Ne = [u_, u_, d_], [u_, d_, d_]; p0, pp_ = [u_, mn(u_)], [u_, mn(d_)]
darf = lambda A, C: (sum(x[0] for x in A) - sum(x[0] for x in C)) % 3 == 0 and sum(map(Q, A)) == sum(map(Q, C))
p("Reste und ganze Ladung erlauben Beta-, Myon- und Pionzerfall und verbieten p -> e+ pi0, p -> nu pi+, n -> e- pi+, n -> Antineutron, zwei Nukleonen -> Leptonen", all(darf(*x) for x in ((Ne, Pr + [e_, nu_]), ([e_], [e_, nu_, nu_]), (pp_, [ep, nu_]))) and not any(darf(*x) for x in ((Pr, [ep] + p0), (Pr, [nu_] + pp_), (Pr, [ep, ep, e_]), (Pr, [e_] + pp_ + pp_), (Ne, [e_] + pp_), (Ne, [mn(x) for x in Ne]), (Ne, [nu_]), (Pr * 2, [ep, ep]), (Pr + Ne, [ep, nu_]))))
p("drei Dreier zusammen duerften sich aufloesen: Aenderung von a+b genau 9", darf(Pr * 3, [ep] * 3) and sum(map(sum, Pr * 3)) == 9)
vek = {(v, I[o][1]) for o, v in g.items() if S[o] != "Ziffer"}; sch = [{((0, 0), 1)}]
for _ in range(6): sch.append({((s_[0] + v[0], s_[1] + v[1]), q_ * w) for s_, q_ in sch[-1] for v, w in vek})
p("bis fuenf Teilnehmer kein Unterschied zu 'a und b bleiben ganz erhalten', der erste kommt bei sechs", [any(((6 * s_, 3 * s_), 1) in m for s_ in (1, -1, 2, -2)) for m in sch] == [False] * 6 + [True] and ((6, 3), -1) in sch[5] and ((6, 3), -1) not in sch[4])
aw = {}
for o in G21:
    if not null(ES[o]): aw.setdefault(max(ES[o], tuple(-x for x in ES[o])), set()).add(S[o])
p("strengere Regel: die Aussensummen von D, X, S und P sind ueber den Bruchzahlen unabhaengig, ihre Zahlen bleiben dann einzeln erhalten", sorted(map(sorted, aw.values())) == [["D"], ["P"], ["S"], ["X"]] and rang(list(aw)) == 4)
pl = lambda x, y: tuple(i + j for i, j in zip(x, y)); mt_, kf_ = [o for o in G21 if S[o] in "NEDX"], [o for o in G21 if S[o] in "LKSP"]
ein = lambda f: {"".join(sorted((S[a], S[c]))) + "+" + S[k] for a in mt_ for c in mt_ for k in kf_ if g[a] == pl(g[c], g[k]) and f(a, c, k)}
p("mit ihr bleiben von den Knoten nur die mit L und K, und K verbindet D nicht mehr mit X; S und P kann kein einzelnes Ding abgeben", ein(lambda a, c, k: ES[a] == pl(ES[c], ES[k])) == {"DD+L", "XX+L", "NN+L", "EE+L", "DD+K", "EN+K"} and ein(lambda *_: True) > {"DX+K", "DN+S", "DE+S", "EX+S", "DD+P"})
FL = [(m, z) for m in range(1, 81) for z in range(81) if F.sub(F.pot(z, 3), z) == F.add(m, F.inv(m))]; Ja = lambda m, z: (F.inv(m), z)
p("der Tausch vertraegt sich mit Takt, Weiterruecken und Umkehren der Vorzeichen, keines davon bricht ihn", len(FL) == 66 and all(Ja(*f(m, z)) == f(*Ja(m, z)) for m, z in FL for f in (lambda m, z: (F.takt(m), F.takt(z)), lambda m, z: (m, F.add(z, 1)), lambda m, z: (F.neg(m), F.neg(z)))))
p("Satz 10 (b): kehrt der Tausch auch die Phasen um, so wird aus der Welle r mit theta die Welle -r mit -theta, die drei Massen bleiben dieselben", all(welle(5, (Fr(u), Fr(v)), r_) == welle(5, (Fr(u - v), Fr(-v)), -r_ % 3) for u in range(-3, 4) for v in range(-3, 4) for r_ in range(3)))
ms = lambda th, n: fsum((1 + 2**.5 * cos(th + 2 * pi * k / 3))**(2 * n) for k in range(3)); gi = [i * pi / 1800 for i in range(601)]
p("Summe der Massen haengt nicht von theta ab; Summe der Quadrate und der dritten Potenzen haben ihre tiefste Lage bei 3 theta = pi, nicht bei 2/3", max(ms(x, 1) for x in gi) - min(ms(x, 1) for x in gi) < 1e-12 and all(min(gi, key=lambda x: ms(x, n)) == gi[-1] for n in (2, 3)))

print("== Teil 10: die leeren Plaetze")
N_, E_, U_, D_, S1, S2, P_ = (0, 0), (1, -1), (0, 1), (1, 0), (0, 1), (1, 0), (1, 1); ab = lambda x, y: (x[0] - y[0], x[1] - y[1])
p("S mit 2/3 macht aus N ein u und aus E ein d, derselbe Schritt (0,1); S mit -1/3 macht aus N ein d und aus dem Gegenstueck von E ein u", ab(U_, N_) == ab(D_, E_) == S1 and Q(S1) == Fr(2, 3) and ab(D_, N_) == ab(U_, mn(E_)) == S2 and Q(S2) == Fr(-1, 3))
def huelle(erz):                                                 # alle Schritte, die durch Vertauschen dazukommen; Matrizen als {(i, j): Zahl}
    mal = lambda x, y: {k: v for k, v in ((k, sum(x.get((k[0], m), 0) * y.get((m, k[1]), 0) for m in {b for a, b in x if a == k[0]})) for k in {(a, d) for a, b in x for c, d in y if b == c}) if v}
    minus = lambda x, y: {k: v for k, v in ((k, x.get(k, 0) - y.get(k, 0)) for k in set(x) | set(y)) if v}
    stufe, basis = {}, []
    def dazu(x):
        y = {k: Fr(v) for k, v in x.items()}
        while y:
            k = min(y)
            if k not in stufe: stufe[k] = {i: v / y[k] for i, v in y.items()}; basis.append(x); return True
            f_ = y[k]; y = {i: v for i, v in ((i, y.get(i, 0) - f_ * stufe[k].get(i, 0)) for i in set(y) | set(stufe[k])) if v}
        return False
    for x in erz: dazu(x)
    i = 0
    while i < len(basis):
        for j in range(i): dazu(minus(mal(basis[i], basis[j]), mal(basis[j], basis[i])))
        i += 1
    return basis, dazu, mal, minus
reihe = lambda n, *paare: {(n * o + i, n * o + j): v for o in (0, 1) for i, j, v in paare}      # obere Reihe u u u N (und Gegenstueck von E), untere d d d E (und N')
farbe = lambda n: [reihe(n, (i, j, 1)) for i in range(3) for j in range(3) if i != j] + [reihe(n, (0, 0, 1), (1, 1, -1)), reihe(n, (1, 1, 1), (2, 2, -1))]
schr = lambda n, q: [reihe(n, x) for c in range(3) for x in ((c, q, 1), (q, c, 1))]
bl = reihe(4, (0, 0, 1), (1, 1, 1), (2, 2, 1), (3, 3, -3)); g8, g15 = huelle(farbe(4)), huelle(farbe(4) + schr(4, 3)); neu8, neu15 = g8[1](bl), g15[1](bl)
wp = {(i, 4 + i): 1 for i in range(4)}
p("acht Farbschritte und S mit 2/3 geben zusammen 15 Schritte; der neue ist 3(B-l), und alle vertragen sich mit dem W", len(g15[0]) == 15 and neu8 and not neu15 and not any(g15[3](g15[2](x, wp), g15[2](wp, x)) for x in g15[0]))
kopien = lambda paare, ks: {(3 * i + k, 3 * j + k): v for i, j, v in paare for k in ks}; hin = lambda x: {(j, i): v for (i, j), v in x.items()}
f3 = [kopien([(i, j, 1)], (0, 1, 2)) for i in range(3) for j in range(3) if i != j]; s1_ = [kopien([(c, 3, 1)], (0, 1, 2)) for c in range(3)]; s3_ = [kopien([(c, 3, 1)], (k,)) for c in range(3) for k in range(3)]
p("ein S, das alle drei Kopien gleich behandelt: 15 Schritte; drei S, eines je Kopie: 45", (len(huelle(f3 + s1_ + [hin(x) for x in s1_])[0]), len(huelle(f3 + s3_ + [hin(x) for x in s3_])[0])) == (15, 45))
# alle vier Kraftsorten: acht Dinge u u u N d d d E (0 bis 7) und ihre Gegenstuecke (8 bis 15); auf den Gegenstuecken wirkt ein Schritt umgekehrt
dinge = [U_] * 3 + [N_] + [D_] * 3 + [E_]; zab = dinge + [mn(v) for v in dinge]; zb = [Fr(1, 3)] * 3 + [0] + [Fr(1, 3)] * 3 + [0]; zb += [-x for x in zb]; zl = [0, 0, 0, 1] * 2 + [0, 0, 0, -1] * 2
def tz(*paare):                                                  # Ding -> Ding
    x = {}
    for i, j, v in paare: x[i, j] = v; x[j + 8, i + 8] = -v
    return x
def zu(*paare):                                                  # Gegenstueck -> Ding
    x = {}
    for i, j, v in paare: x[i, j + 8] = v; x[j, i + 8] = -v
    return x
wq = [tz(*[(i, i + 4, 1) for i in range(4)])]; wq.append(hin(wq[0])); fq = [tz((i, j, 1), (i + 4, j + 4, 1)) for i in range(3) for j in range(3) if i != j]
sq1 = [tz((c, 3, 1), (c + 4, 7, 1)) for c in range(3)]; sq2 = [zu((c, 7, 1), (c + 4, 3, -1)) for c in range(3)]; sq = [y for x in sq1 + sq2 for y in (x, hin(x))]
h36, h39 = huelle(fq + sq), huelle(fq + sq + wq); weite = lambda x: {ab(zab[i], zab[j]) for i, j in x}; feld_ = {(0, 0), (1, -1), (-1, 1), (1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)}
anz = {}
for x in h39[0]: anz[max(weite(x))] = anz.get(max(weite(x)), 0) + 1
p("Farbe, W und beide S, wenn das W beide Haendigkeiten gleich behandelt: 39 Schritte, alle mit Zahlen a, b von L, K, S oder P", len(h36[0]) == 36 and len(h39[0]) == 39 and all(len(weite(x)) == 1 and weite(x) <= feld_ for x in h39[0]), anz)
p("dabei 8+1+1+1 neutrale, zweimal zwei mit (1,-1), je 6 von beiden S, 12 von P", anz == {(0, 0): 11, (1, -1): 2, (-1, 1): 2, (1, 0): 3, (-1, 0): 3, (0, 1): 3, (0, -1): 3, (1, 1): 6, (-1, -1): 6})
dia = lambda z: {(i, i): z[i] for i in range(16) if z[i]}
p("jeder dieser Schritte aendert B und l um einen festen Betrag, und B und l sind selbst zwei der neutralen", all(len({(zb[i] - zb[j], zl[i] - zl[j]) for i, j in x}) == 1 for x in h39[0]) and not h39[1](dia(zb)) and not h39[1](dia(zl)))
pp = [x for x in h36[0] if weite(x) == {(1, 1)}]
p("die P-Schritte sind in den Farben symmetrisch: P traegt zwei Farben zugleich, S nur eine", len(pp) == 6 and all(x.get((c, 12 + k), 0) == x.get((k, 12 + c), 0) for x in pp for c in range(3) for k in range(3)))
minus_, mal_ = h36[3], h36[2]; halb = {(4 + i, i): 1 for i in range(4)}; geht = {(0, 15): 1}
k_ = minus_(mal_(halb, geht), mal_(geht, halb)); ganz = minus_(mal_(wq[1], sq2[0]), mal_(sq2[0], wq[1]))
p("wirkt das W nur auf eine Haelfte, so verlangt es mit dem S mit -1/3 einen Schritt (2,-1) mit der Ladung -4/3; wirkt es auf beide, hebt sich das auf", weite(k_) == {(2, -1)} and Q((2, -1)) == Fr(-4, 3) and not ganz and (2, -1) not in feld_)
p("mit S mit 2/3 als Vermittler braucht jedes X einen farblosen Partner; der von -4/3 haette die Ladung -2, und (2,-2) gibt es im Zoo nicht", Q(ab((2, -1), S1)) == -2 and ab((2, -1), S1) == (2, -2) and Q(ab((-1, 2), S1)) == 1)
gut_ = lambda su, sd: all((-sd * r_) % 3 == (su * r_) % 3 for r_ in range(3))      # E(r) -> d(sd r) -> u(-sd r) gegen E(r) -> N(r) -> u(su r)
p("S muss die Kopie so mitnehmen wie das W: N(r) -> u(r) und E(r) -> d(-r) oder beides umgekehrt", [(a, c) for a in (1, -1) for c in (1, -1) if gut_(a, c)] == [(1, -1), (-1, 1)])
stark = lambda nf, ns: 11 - Fr(2, 3) * nf - Fr(1, 6) * ns; qx, qs, qp = (Fr(5, 3), Fr(-4, 3)), (Fr(2, 3), Fr(-1, 3)), (Fr(1, 3),); y2 = lambda qs_: 9 * sum(q * q for q in qs_)
p("starke Kraft: 7 mit den bekannten Quarks, 3 mit den X, 3/2 mit allen; Hyperladung: 164/3 von den X, 2 von S und P ohne Spin, -42 mit Spin 1", (stark(6, 0), stark(12, 0), stark(12, 9)) == (7, 3, Fr(3, 2)) and (Fr(4, 3) * y2(qx), Fr(1, 3) * (y2(qs) + y2(qp)), -7 * (y2(qs) + y2(qp))) == (Fr(164, 3), 2, -42))
EP, UV = 1.220890e19, 1.220890e19 * 7500; ay = lambda m: (1 - .23122) * 127.930 - 41 / 6 / (2 * pi) * log(m / 91.188)     # 1/alpha_Y mit den bekannten Teilchen, m in GeV
pol = 2e3 * exp(2 * pi * ay(2e3) / (41 / 6 + 164 / 3)); mx = UV * exp(-2 * pi * ay(UV) / (164 / 3))
lo, hi = log(2e3), log(UV)
for _ in range(100):
    mi = (lo + hi) / 2; w_ = ay(UV) + 42 / (2 * pi) * log(UV / 2e3) - 164 / 3 / (2 * pi) * (log(UV) - mi); lo, hi = (lo, mi) if w_ > 0 else (mi, hi)
mp_ = EP * exp(-2 * pi * ay(EP) / (164 / 3))
def zwei(m_, ziel):                                              # zwei Schleifen, ohne Yukawa; 1/alpha von Hyperladung, schwacher und starker Kraft; X ab m_
    y_ = [(1 - .23122) * 127.930, .23122 * 127.930, 1 / .1180]; t_, h_ = log(91.188), .002; x4 = 3 * Fr(625 + 256, 81); x2 = 3 * Fr(41, 9)
    B1_, B2_ = [41 / 6, -19 / 6, -7.], [[199 / 18, 9 / 2, 44 / 3], [3 / 2, 35 / 6, 12.], [11 / 6, 9 / 2, -26.]]
    while t_ < log(ziel):
        an = t_ > log(m_); b1 = [B1_[0] + an * 164 / 3, B1_[1], B1_[2] + an * 4]; b2 = [z[:] for z in B2_]
        if an: b2[0][0] += float(12 * x4); b2[0][2] += float(16 * x2); b2[2][0] += float(2 * x2); b2[2][2] += 76
        y_ = [y_[i] - h_ / (2 * pi) * (b1[i] + sum(b2[i][j] / y_[j] for j in range(3)) / (4 * pi)) for i in range(3)]; t_ += h_
        if y_[0] < .3: return exp(t_)
    return None
pol2 = zwei(2e3, 1e30); lo2, hi2 = log(1e18), log(UV)
for _ in range(12): mi = (lo2 + hi2) / 2; lo2, hi2 = (mi, hi2) if zwei(exp(mi), UV) else (lo2, mi)
p("bis zur Planckmasse endlich erst ab 2e16 GeV; zwei Schleifen aendern die Zahlen um weniger als das Doppelte", f"{mp_:.0e}" == "2e+16" and .5 < pol2 / pol < 1 and 1 < exp(hi2) / mx < 2, f"{mp_:.1e} GeV; {pol2:.1e} GeV statt {pol:.1e}; {exp(hi2) / EP:.0f} statt {mx / EP:.0f} Planckmassen")
p("X bei 2 TeV: Hyperladungskraft unendlich bei 3e7 GeV; bis zur kleinsten Laenge endlich erst ab 39 Planckmassen; mit S und P vom Spin 1 bei 2 TeV ab rund 400 TeV", f"{pol:.0e}" == "3e+07" and round(mx / EP) == 39 and round(exp(hi) / 1e5) == 4, f"{pol:.2e} GeV, {mx:.2e} GeV, {exp(hi):.2e} GeV")
p("S und P ohne X stoeren nicht: 1/alpha_Y bleibt bis zur kleinsten Laenge positiv", ay(UV) - 2 / (2 * pi) * log(UV / 2e3) > 30)
dig = lambda v: v[0] + Q(v)
p("P und das Gegenstueck von S mit -1/3: gleiche Ladung, gleiches Drittel, aber Ziffer plus Ladung 4/3 gegen -2/3", Q(P_) == Q(mn(S2)) == Fr(1, 3) and (sum(P_) - sum(mn(S2))) % 3 == 0 and (dig(P_), dig(mn(S2))) == (Fr(4, 3), Fr(-2, 3)) and (dig(P_) - dig(mn(S2))) % 3 == 2)
tau = 2e3**4 / .938272**5 * 6.582120e-25
p("mischten sie sich, so lebte das Proton bei 2 TeV rund 1e-11 s; gemessen ist mehr als 2,4e34 Jahre, der Schutz muesste auf 1e-27 genau sein", f"{tau:.0e}" == "1e-11" and 1e-27 < (tau / (2.4e34 * 3.156e7))**.5 < 1e-26 and 15 * (.3 / 2e3)**2 * 938 < 1e-3, f"{tau:.1e} s, {(tau / (2.4e34 * 3.156e7))**.5:.0e}")

print("== Teil 11: Nachtraege aus einer getrennten Gegenpruefung")
def gleich_(n):                                                  # z^3 - z = T + m: m^2 - z m = z^6 - z^2 + 1 + z T - T^2, und T = z^3 - z - m
    F_ = W[n]; s_ = lambda *l: reduce(F_.add, l)
    for m_ in range(1, F_.q):
        T_ = F_.inv(m_)
        for z_ in range(F_.q):
            if F_.sub(F_.pot(z_, 3), z_) != F_.add(T_, m_): continue
            if F_.sub(F_.mul(m_, m_), F_.mul(z_, m_)) != s_(F_.pot(z_, 6), F_.neg(F_.mul(z_, z_)), 1, F_.mul(z_, T_), F_.neg(F_.mul(T_, T_))): return False
            if T_ != F_.sub(F_.sub(F_.pot(z_, 3), z_), m_): return False
    return True
p("Beweis von Satz 4: an den Enden bleibt von T und m^2 - zm nur h^3 - h und etwas Endliches; Gleichung auf allen Punkten bis 3^5 Zahlen", all(gleich_(n) for n in range(1, 6)))
uud, epl = (1, 2), (-1, 1)
p("die Ladung allein genuegt nicht: u, u, d und das Gegenstueck von E haben gleiche Ladung und gleiches Produkt, aber verschiedene Summe T", Q(uud) == Q(epl) == 1 and (-1)**3 == -1 and (uud[0] - epl[0]) % 3 != 0)
p("nicht jeder gebundene Dreier ist geschuetzt: die beiden D und das Gegenstueck von P haben a = b = 0 und Produkt +", tuple(map(sum, zip((1, 0), (0, 1), (-1, -1)))) == (0, 0) and (-1) * (-1) * 1 == 1)

print("== Teil 12: Higgs-Feld, Haendigkeit und was den Tausch aussen bricht")
from math import gcd
zul = [(al, be) for al in range(-20, 21) for be in range(-20, 21) if gcd(al, be) == 1 and (al - be) % 3 == 0 and al != be]
p("keine Ladung nach Satz 6 (b), bei der E geladen ist, bleibt beim Tausch gleich oder wird genau umgekehrt", len(zul) > 80 and all(al != be and al != -be for al, be in zul), f"{len(zul)} Ladungen")
QQ = lambda a, b: Fr(2 * b - a, 3); II = lambda a, b: Fr(b - a, 2); BB = lambda a, b: Fr(a + b, 3)
p("Q = I + B/2; der Tausch kehrt I um und laesst B stehen: aus 2/3 wird -1/3, aus der Ladung von E das Gegenteil", all(QQ(a, b) == II(a, b) + BB(a, b) / 2 and II(b, a) == -II(a, b) and BB(b, a) == BB(a, b) for a in range(-3, 4) for b in range(-3, 4))
  and (QQ(0, 1), QQ(1, 0)) == (Fr(2, 3), Fr(-1, 3)) and QQ(1, -1) == -QQ(-1, 1) == -1)
hf = sorted((a, b) for a in range(-4, 5) for b in range(-4, 5) if BB(a, b) == 0 and QQ(a, b) in (-1, 0, 1))
p("Higgs-Feld: Q = -1, 0, 0, 1 mit B = 0 gibt (1,-1), (0,0), (0,0), (-1,1), also K, zweimal L und das Gegenstueck von K; Q = B = 0 gibt nur (0,0)", hf == [(-1, 1), (0, 0), (1, -1)] and [(a, b) for a in range(-9, 10) for b in range(-9, 10) if QQ(a, b) == 0 == BB(a, b)] == [(0, 0)])
mm = lambda A_, B_: [[sum(A_[i][k] * B_[k][j] for k in range(len(B_))) for j in range(len(B_[0]))] for i in range(len(A_))]
kom = lambda A_, B_: [[x - y for x, y in zip(u, v)] for u, v in zip(mm(A_, B_), mm(B_, A_))]
kron = lambda A_, B_: [[A_[i][j] * B_[k][l] for j in range(len(A_)) for l in range(len(B_))] for i in range(len(A_)) for k in range(len(B_))]
E3, X3, sp_, sm_, s3_ = [[int(i == j) for j in range(3)] for i in range(3)], [[int(i == (j + 1) % 3) for j in range(3)] for i in range(3)], [[0, 1], [0, 0]], [[0, 0], [1, 0]], [[1, 0], [0, -1]]
null = lambda A_: not any(any(z) for z in A_); W_ = kron(sp_, E3); lt = []
for U_ in (E3, X3, mm(X3, X3)):
    g_ = [kron(sm_, U_)]
    while not null(g_[-1]): g_.append(kom(W_, g_[-1]))
    lt.append(len(g_) - 1)
p("K mit r = 0, 1, -1 bildet unter dem W Leitern aus drei; ebenso der Unterschied zweier Sorten (mittleres Glied), der gemeinsame Teil vertauscht mit dem W", lt == [3, 3, 3] and null(kom(W_, kron([[1, 0], [0, 1]], E3))) and kom(W_, kom(W_, kron(s3_, E3))) == [[0] * 6] * 6 and not null(kom(W_, kron(s3_, E3))))
iw = [Fr(1, 2), Fr(-1, 2)]
p("alle Zustaende einer Leiter haben I_W = +-1/2, jeder Schritt zwischen ihnen aendert I_W um eine ganze Zahl, nie um 1/2", {x - y for x in iw for y in iw} == {-1, 0, 1})
ri = [1, 2, 2, 1]; gew = [(s1, s2) for s1 in (1, -1) for s2 in (1, -1)]                       # Drittelphasen: eingerollte Richtungen; Gewichte der Spinoren
p("eingerollte Richtungen haben die Phasen w, w^2, w^2, w; nur r = +-1 gleicht aus, nie r = 0", all(any((s_ + r_) % 3 == 0 for r_ in (1, 2)) and s_ % 3 != 0 for s_ in ri))
ue = [sum((1 if s1 == s2 else -1) for s1, s2 in gew if (r_ + (s1 - s2) // 2) % 3 == 0) for r_ in (0, 1, -1)]
p("Ueberschuss der drei Wellen, wenn nur zaehlt, was unter der Dreiheit fest bleibt: 2, -1, -1, zusammen null", ue == [2, -1, -1] and sum(ue) == 0, ue)
def rest409(r_):                                                 # Dok. 427, Satz 2: links Phasen 1, 1; rechts w, w^2 mal w oder w^-1 je nach rechtem Index
    return 2 * (r_ % 3 == 0), [sum((r_ + a_ + t_) % 3 == 0 for a_ in (1, 2)) for t_ in (1, -1)]
p("mit der Regel aus Dok. 427: gelten gedrehte Orte als derselbe, so behaelt eine Generation zwei linke und einen rechten Zustand, eine nur einen rechten, eine keinen", all(sorted((rest409(r_)[0], rest409(r_)[1][i_]) for r_ in (0, 1, -1)) == [(0, 0), (0, 1), (2, 1)] for i_ in (0, 1)))
fest = [(q_, k_) for q_ in range(3) for k_ in range(3) if (k_ + q_) % 3 == k_]
p("unter dem Weiterruecken bleiben von neun Paaren (q,k) genau die drei mit q = 0 stehen; bei q = +-1 haben die drei Kopien drei verschiedene k", fest == [(0, 0), (0, 1), (0, 2)] and all(len({(q_ * j_) % 3 for j_ in range(3)}) == 3 for q_ in (1, 2)))
from itertools import permutations
mq = [(2.16e-3, 4.70e-3), (1.273, 93.5e-3), (172.57, 4.183)]     # Quarkmassen in GeV (PDG), nur zum Vergleich
st = min(max(v_) / min(v_) for pm in permutations(range(3)) for v_ in [[mq[i][0] / mq[pm[i]][1] for i in range(3)]])
p("ein gemeinsames Verhaeltnis passt nicht: u/d, c/s, t/b = 0,46, 13,6, 41; bei jeder Zuordnung streuen sie um mehr als den Faktor 50", abs(mq[0][0] / mq[0][1] - .46) < .01 and abs(mq[1][0] / mq[1][1] - 13.6) < .1 and 38 < mq[2][0] / mq[2][1] < 42 and st > 50, f"{st:.1f}")

print(f"\n{ok}/{n_} bestanden, {time.time()-T0:.0f} s"); sys.exit(ok < n_)
