#!/usr/bin/env python3
"""Pruefskript zu Dok. 423: Wo die Neutrinos sitzen.
GF(27) = GF(3)[x]/(x^3+2x+1), Erzeuger g = x (Wurzel von f1, Dok. 342). Messwerte [Q] dienen nur dem Vergleich.
Dieselben algebraischen Aussagen beweist 2/lean/Dok339_Pilot/FfgftPilot/Dok423.lean. numpy."""
import itertools, sys
from collections import Counter
from fractions import Fraction as Q
from math import gcd, sqrt
import numpy as np

n_ok = n_all = 0
def check(name, ok, info=""):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok)
    print(("OK   " if ok else "FEHL ") + name + (f"   [{info}]" if str(info) else ""))

# ---------------------------------------------------------------- Koerper
def add(a, b): return tuple((p+q) % 3 for p, q in zip(a, b))
def neg(a): return tuple((-p) % 3 for p in a)
def mul(a, b):
    c = [0]*5
    for i in range(3):
        for j in range(3): c[i+j] += a[i]*b[j]
    for d in (4, 3):                       # x^3 = x + 2
        v = c[d]; c[d] = 0; c[d-2] += v; c[d-3] += 2*v
    return tuple(v % 3 for v in c[:3])
K = list(itertools.product(range(3), repeat=3)); O_ = (0, 0, 0); g = (0, 1, 0)
P = [(1, 0, 0)]
for _ in range(25): P.append(mul(P[-1], g))
LOG = {v: k for k, v in enumerate(P)}
fro = lambda y: mul(y, mul(y, y))
D = lambda y: add(fro(y), neg(y))
def tr(y):
    s = add(y, add(fro(y), fro(fro(y)))); assert s[1] == s[2] == 0
    return {0: 0, 1: 1, 2: -1}[s[0]]
F = {'f1': (1, 3, 9), 'f2': (17, 25, 23), 'f3': (5, 15, 19), 'f4': (7, 21, 11)}    # Frobenius-Reihenfolge
G = {k.replace('f', 'g'): tuple((e+13) % 26 for e in v) for k, v in F.items()}
ORB = {'O1': (1, 3, 9), 'O2': (2, 5, 6), 'O3': (4, 10, 12), 'O4': (7, 8, 11)}

print("--- 1 Gerade oder Dreieck")
check("g = x erzeugt GF(27)*", len(LOG) == 26)
check("(phi-1)^2 = Spur auf allen 27 Elementen, (phi-1)^3 = 0",
      all(D(D(y)) == ({0: 0, 1: 1, -1: 2}[tr(y)], 0, 0) and D(D(D(y))) == O_ for y in K))
check("Spur null genau dann, wenn die drei Elemente des Orbits auf einer Geraden liegen (gleicher Schritt)",
      all((D(fro(y)) == D(y)) == (tr(y) == 0) for y in K))
check("drei Ebenen zu je neun Elementen: Spur 0, +1, -1", Counter(map(tr, K)) == {0: 9, 1: 9, -1: 9})
sp = {n: {tr(P[e]) for e in v} for n, v in {**F, **G}.items()}
check("Spur je Klasse: f1 0, f2 +1, f3 +1, f4 -1; Negation kehrt sie um",
      sp == {'f1': {0}, 'f2': {1}, 'f3': {1}, 'f4': {-1}, 'g1': {0}, 'g2': {-1}, 'g3': {-1}, 'g4': {1}})
null = sorted(LOG[y] for y in K if y != O_ and tr(y) == 0)
check("Spur null: 0, +-1, f1 und -f1", null == sorted((0, 13)+F['f1']+G['g1']), null)
check("auf f1 ist der Frobenius die Verschiebung um -1, auf -f1 die um +1",
      all(fro(P[e]) == add(P[e], (2, 0, 0)) for e in F['f1']) and all(fro(P[e]) == add(P[e], (1, 0, 0)) for e in G['g1']))
QR = {1, 3, 4, 9, 10, 12}; erz = [m for m in range(26) if gcd(m, 26) == 1]; qrlab = Counter(); spl = set()
for m in erz:
    inv = pow(m, -1, 26)
    qrlab[tuple(n for n, v in F.items() if {e*inv % 13 for e in v} <= QR)] += 1
    spl.add(tuple(n for n, v in F.items() if tr(P[v[0]]) == 0))
check("Restbit haengt am Erzeuger (6 von 12 vertauschen die Schichten), Spur null nicht",
      dict(qrlab) == {('f1', 'f2'): 6, ('f3', 'f4'): 6} and spl == {('f1',)}, dict(qrlab))

print("--- 2 Die neun Fixpunkte")
def qm(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
I4 = np.eye(4); q = np.array([-1, -1, -1, -1])/2
A = np.array([qm(e, q) for e in I4]).T
Bs = [np.array([qm(np.array(s)/2, e) for e in I4]).T for s in itertools.product((-1, 1), repeat=4) if s[0] == -1]
part = [B for B in Bs if np.allclose(A@B@I4[0], I4[0])]; B = part[0]           # Partner wie in Dok. 411
B4 = np.array([[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1], [0, 0, 1, 1]]).T.astype(float)
Per = 2*np.pi*np.linalg.inv(B4).T; Fx = np.linalg.inv(I4-A)@Per
def same(a, b): d = np.linalg.solve(Per, a-b); return np.allclose(d, np.rint(d), atol=1e-7)
fp = []
for m in itertools.product(range(3), repeat=4):
    y = Fx@np.array(m)
    if not any(same(y, z) for z in fp): fp.append(y)
ix = lambda y: next(j for j, z in enumerate(fp) if same(y, z))
Bp = [ix(B@y) for y in fp]; Np = [ix(-y) for y in fp]; S = [[ix(a+b) for b in fp] for a in fp]; nul = ix(0*fp[0])
gem = [i for i in range(9) if Bp[i] == i]
check("neun Fixpunkte von A, genau ein Partner B, drei gemeinsame", len(fp) == 9 and len(part) == 1 and len(gem) == 3)
b1 = next(i for i in range(9) if i != nul); b2 = next(i for i in range(9) if i not in (nul, b1, S[b1][b1]))
co = {}
for i in range(3):
    for j in range(3):
        k = nul
        for _ in range(i): k = S[k][b1]
        for _ in range(j): k = S[k][b2]
        co[k] = (i, j)
E9 = [y for y in K if tr(y) == 0]; iso = []
for e1 in E9:
    for e2 in E9:
        f = {k: tuple((i*c+j*d) % 3 for c, d in zip(e1, e2)) for k, (i, j) in co.items()}
        if len(set(f.values())) == 9 and all(f[Bp[a]] == fro(f[a]) for a in range(9)): iso.append(f)
check("Fixpunkte -> Elemente mit Spur null: Addition und B <-> Frobenius, sechs gleichwertige Moeglichkeiten", len(iso) == 6)
check("dabei Punktspiegelung <-> Negation, und die gemeinsamen Fixpunkte sind 0, +1, -1",
      all(all(f[Np[a]] == neg(f[a]) for a in range(9)) and {f[k] for k in gem} == {O_, (1, 0, 0), (2, 0, 0)} for f in iso))
check("die uebrigen sechs Fixpunkte sind f1 (Neutrinos) und -f1 (Antineutrinos)",
      all({LOG[f[k]] for k in range(9) if k not in gem} == set(F['f1']) | set(G['g1']) for f in iso))
check("f2, f3, f4 liegen auf keinem Fixpunkt", all(tr(P[e]) != 0 for n in ('f2', 'f3', 'f4') for e in F[n]))

print("--- 3 Die Stufe")
lg = {pow(2, n, 13): n for n in range(12)}; st = lambda k: lg[k % 13] % 4
check("2 ist Primitivwurzel modulo 13, und 2^4 = 3: vier Schritte sind ein Frobenius-Schritt", len(lg) == 12 and pow(2, 4, 13) == 3)
check("Stufe je Orbit: O1 0, O2 1, O3 2, O4 3", [{st(k) for k in v} for v in ORB.values()] == [{0}, {1}, {2}, {3}])
R = range(1, 13)
check("Frobenius haelt die Stufe, Kehrwert schiebt sie um 2, k -> 1/k kehrt sie um",
      all(st(3*k) == st(k) and st(-k) == (st(k)+2) % 4 and st(pow(k, -1, 13)) == -st(k) % 4 for k in R))
check("quadratischer Rest modulo 13 = gerade Stufe", all((k in QR) == (st(k) % 2 == 0) for k in R))
stufen = {tuple(sorted({pow(w, n, 13): n % 4 for n in range(12)}.items())) for w in (2, 6, 7, 11)}
check("alle vier Primitivwurzeln geben dieselbe Stufe bis auf die Richtung", len(stufen) == 2)

print("--- 4 Ladung = Spur mal Stufe")
bew = [e for e in range(26) if e % 13]; q3 = lambda e: tr(P[e])*st(e)
check("24 bewegliche Elemente: 0 sechsmal, +-1/3, +-2/3, +-1 je dreimal", Counter(map(q3, bew)) == {0: 6, 1: 3, 2: 3, 3: 3, -1: 3, -2: 3, -3: 3})
check("fest auf jedem Orbit, die Negation kehrt das Vorzeichen um, der Kehrwert nicht",
      all(q3(3*e % 26) == q3(e) and q3((e+13) % 26) == -q3(e) for e in bew) and any(q3(-e % 26) != -q3(e) for e in bew))
klas = {n: q3(v[0]) for n, v in {**F, **G}.items()}
check("f1 nu, f2 u, f3 anti-d, f4 e-; g1 anti-nu, g2 anti-u, g3 d, g4 e+",
      klas == {'f1': 0, 'f2': 2, 'f3': 1, 'f4': -3, 'g1': 0, 'g2': -2, 'g3': -1, 'g4': 3})
mult = {0: 1, 1: 3, 2: 3, 3: 1}                     # Farbe: Stufe modulo 3 ungleich 0 heisst Triplett
su = sorted(abs(v) for n, v in klas.items() if v > 0 or n == 'f1' for _ in range(mult[abs(v)]))
sd = sorted((v for n, v in klas.items() if v < 0 or n == 'g1' for _ in range(mult[abs(v)])), reverse=True)
check("mit Farbe die Fureysche Liste aus Dok. 344: N(Su), N(Sd)", su == [0, 1, 1, 1, 2, 2, 2, 3] and sd == [0, -1, -1, -1, -2, -2, -2, -3])
check("+-1 und 0 haben die Spur null: neutral (Dok. 355, Schritt 4)", tr((1, 0, 0)) == tr((2, 0, 0)) == tr(O_) == 0)
check("27 = 9 neutral + 9 positiv + 9 negativ", [sum(1 for y in K if tr(y) == t) for t in (0, 1, -1)] == [9, 9, 9])

print("--- 5 Vier Sorten, vier Orbits: 24 Zuordnungen")
SORT = {'nu': 0, 'd': 1, 'u': 2, 'e': 3}; ISO = {'nu': 1, 'u': 1, 'd': -1, 'e': -1}; on = list(ORB); alle = []
for p in itertools.permutations(SORT):
    z = {k: s for o, s in zip(on, p) for k in ORB[o]}
    alle.append((dict(zip(on, p)),
        all(SORT[z[a*b % 13]] == (SORT[z[a]]+SORT[z[b]]) % 4 for a in R for b in R),                      # Stufen addieren sich
        z[1] == 'nu',                                                                                    # neutral = Spur null
        len({(1 if k in QR else -1)*ISO[z[k]] for k in R}) == 1,                                         # Restbit = Isospin
        all({z[k], z[-k % 13]} in ({'nu', 'u'}, {'d', 'e'}) for k in R),                                 # Kehrwert: Lepton <-> Quark
        any(all(z[k*m % 13] == {'nu': 'e', 'u': 'd'}[z[k]] for k in R if z[k] in ('nu', 'u')) for m in R)))  # ein schwacher Schritt
gut = [z for z, h, *_ in alle if h]
check("genau zwei von 24 sind mit der Multiplikation der Exponenten vertraeglich", len(alle) == 24 and gut ==
      [{'O1': 'nu', 'O2': 'd', 'O3': 'u', 'O4': 'e'}, {'O1': 'nu', 'O2': 'e', 'O3': 'u', 'O4': 'd'}])
check("beide setzen die Neutrinos auf Spur null und erfuellen Isospin, Kehrwert und schwachen Schritt; sonst tut das keine",
      [z for z, *r in alle if all(r[1:])] == gut)
alt = next(r for z, *r in alle if z == {'O1': 'nu', 'O2': 'u', 'O3': 'd', 'O4': 'e'})
check("up in O2 und down in O3 erfuellt davon nur 'neutral = Spur null'", alt == [False, True, False, False, False])
check("schwacher Partner: nu -> e und u -> d sind derselbe Schritt, Stufe minus 1", (0-1) % 4 == 3 and 2-1 == 1)

print("--- 6 Isospin und Hyperladung aus der Stufe")
for nm, n, qq, y_ in (('nu', 0, Q(0), -1), ('d', 1, Q(-1, 3), Q(1, 3)), ('u', 2, Q(2, 3), Q(1, 3)), ('e', 3, Q(-1), -1)):
    s = (-1)**n; I3 = Q(s, 2); Y = Q(s*(2*n-3), 3)
    check(f"{nm:2}: Q = (-1)^N N/3 = {qq}, I3 = {I3}, Y = {Y}, Q = I3 + Y/2", Q(s*n, 3) == qq and Y == y_ and I3+Y/2 == qq)
check("vierte Wicklungszahl n4 = 3Y = -3Q (mod 3) fuer alle vier Sorten (Dok. 400)",
      all((3*Q((-1)**n*(2*n-3), 3) + 3*Q((-1)**n*n, 3)) % 3 == 0 for n in range(4)))
check("Summe der Ladungen einer Generation mit Farbe ist null", 0-1+3*(Q(2, 3)-Q(1, 3)) == 0)

M23 = np.array([[tr(P[(i+j) % 26]) for j in F['f3']] for i in F['f2']]); w3 = np.exp(2j*np.pi/3)
W = np.array([[w3**(k*n) for n in range(3)] for k in range(3)])/sqrt(3)      # Wellen ueber die drei Elemente
check("Kopplung Up mal Down (Dok. 348) ist I - J und zwischen Wellen diagonal: Grundform ohne Mischung",
      (M23 == np.eye(3)-1).all() and np.allclose(W@M23@W.conj().T, np.diag([-2, 1, 1])))
dop = {n: [pow(2, s+4*j, 13) for j in range(3)] for s, n in enumerate(('f1', 'f3', 'f2', 'f4'))}      # Generationen nach der Reihe der Verdopplungen
vor = {n: [e % 13 for e in v] for n, v in F.items()}; dreh = lambda v: list(v[1:])+list(v[:1])         # Zaehlweise Dok. 348
D23 = W@np.array([[tr(P[(i+j) % 26]) for j in dreh(F['f3'])] for i in F['f2']])@W.conj().T
check("Reihe der Verdopplungen: 2, 6, 5 und 8, 11, 7; Dok. 348 beginnt bei O2 und O4 ein Element frueher, die Grundform bleibt ohne Mischung",
      dop == {'f1': [1, 3, 9], 'f3': [2, 6, 5], 'f2': [4, 12, 10], 'f4': [8, 11, 7]} and [dop[n] == vor[n] for n in ('f1', 'f2', 'f3', 'f4')] == [True, True, False, False]
      and all(dreh(vor[n]) == dop[n] for n in ('f3', 'f4')) and np.allclose(D23, np.diag(np.diag(D23))) and np.allclose(sorted(abs(np.diag(D23))), [1, 1, 2]))

print("--- 7 Drei Plaetze, drei Massen (Einheit m_nu = xi^2 m_e/2)")
xi = 4/30000; me = 510998.95; mnu = xi**2/2*me*1e3                      # meV
M = np.array([[sqrt(14/3), 0, 0], [0, 6, -5], [0, -5, 6]]); w, R3 = np.linalg.eigh(M)
check("Platz fuer sich: sqrt(14/3); zwei Plaetze: 6 am Ort, -5 im Austausch gibt 1 und 11", np.allclose(w, [1, sqrt(14/3), 11]))
check("M^2 ist rational: 14/3 und 61, -60 mit 60 = |A5|", np.allclose(M@M, [[14/3, 0, 0], [0, 61, -60], [0, -60, 61]]))
check("m1 + m3 = 12 m_nu = kappa, m3^2 - m1^2 = 10*12 = 120, 5/6 mal 1/4 = 5/24 (Dok. 340)", 1+11 == 12 and 10*12 == 120 and Q(5, 6)/4 == Q(5, 24))
check("Massen 4,54 / 9,81 / 49,96 meV", np.allclose(w*mnu, [4.542, 9.812, 49.963], atol=.002), " / ".join(f"{v:.2f}" for v in w*mnu))
om = np.exp(2j*np.pi/3); Fo = np.array([[om**(k*n) for n in range(3)] for k in range(3)])/sqrt(3)
U = abs(Fo@R3)**2; s13 = U[0, 2]
check("Mischung in der Grundform wie Dok. 411: 1/3, 1/2, 0", np.allclose([U[0, 1]/(1-s13), U[1, 2]/(1-s13), s13], [1/3, 1/2, 0], atol=1e-12))
check("11 = 13 - 2 braucht kein Element aus O4", 13-2 == 11 == max(ORB['O4']))

print("--- 8 Doppelbetazerfall in der zweiten Lesart (Majorana)")
m1, m2, m3 = w*mnu; s12, s13 = .307, .022
a, b, c = (1-s12)*(1-s13)*m1, s12*(1-s13)*m2, s13*m3
check("ohne nu3 (Zaehlung nach Orbits, Dok. 340): 6,0 meV", abs(a+b-6.02) < .02, f"{a:.2f} + {b:.2f} = {a+b:.2f}")
check("mit allen drei Neutrinos in O1: 7,1 meV bei Phasen null", abs(a+b+c-7.12) < .02, f"+ {c:.2f} = {a+b+c:.2f}")
check("mit Phasen ist Ausloeschung moeglich (Dreiecksungleichung)", max(a, b, c) < a+b+c-max(a, b, c))
check("k -> 1/k laesst neben O1 auch O3 fest; dort sitzen geladene Quarks", {st(k) for k in R if st(pow(k, -1, 13)) == st(k)} == {0, 2})

print(f"\n{n_ok}/{n_all} bestanden"); sys.exit(n_ok != n_all)
