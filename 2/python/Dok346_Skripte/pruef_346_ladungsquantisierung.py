"""pruef_346_ladungsquantisierung.py — Verifikation Dok. 346: Reste, Stufe, Spur und Ladung der Orbits.
Die Zuordnung zu den Teilchen ist gesetzt (Dok. 423)."""
from collections import Counter
from fractions import Fraction as Q

ORB = {"O1": [1, 3, 9], "O2": [2, 5, 6], "O3": [4, 10, 12], "O4": [7, 8, 11]}

print("Satz A: quadratische Reste mod 13")
QR13 = {k for k in range(1, 13) if any(j*j % 13 == k for j in range(1, 13))}
assert sorted(QR13) == [1, 3, 4, 9, 10, 12]
leg = lambda k: 1 if pow(k, 6, 13) == 1 else -1                     # Euler-Kriterium
assert all((leg(k) == 1) == (k in QR13) for k in range(1, 13))
assert all(k in QR13 for k in ORB["O1"]+ORB["O3"]) and all(k not in QR13 for k in ORB["O2"]+ORB["O4"])
print("  O1, O3 in den Resten, O2, O4 in den Nichtresten  [B]")

print("Satz B: Stufe N = log_2 k mod 4")
lg = {pow(2, n, 13): n for n in range(12)}
assert len(lg) == 12 and pow(2, 4, 13) == 3
N = {o: {lg[k] % 4 for k in v} for o, v in ORB.items()}
assert N == {"O1": {0}, "O2": {1}, "O3": {2}, "O4": {3}}
assert all((k in QR13) == (lg[k] % 4 % 2 == 0) for k in range(1, 13))
assert all(len({k % 3 for k in v}) > 1 for v in ORB.values())
print("  O1 0, O2 1, O3 2, O4 3; gerade Stufe = Rest; k mod 3 ist in keinem Orbit fest  [B]")

print("Satz C: Ladung = Spur mal Stufe / 3 in GF(27) = GF(3)[x]/(x^3+2x+1)")
def add(a, b): return tuple((p+q) % 3 for p, q in zip(a, b))
def mul(a, b):
    c = [0]*5
    for i in range(3):
        for j in range(3): c[i+j] += a[i]*b[j]
    for d in (4, 3): v = c[d]; c[d] = 0; c[d-2] += v; c[d-3] += 2*v
    return tuple(v % 3 for v in c[:3])
P = [(1, 0, 0)]
for _ in range(25): P.append(mul(P[-1], (0, 1, 0)))
assert len(set(P)) == 26 and mul(P[-1], (0, 1, 0)) == (1, 0, 0)
fro = lambda y: mul(y, mul(y, y))
def tr(y):
    s = add(y, add(fro(y), fro(fro(y)))); assert s[1] == s[2] == 0
    return {0: 0, 1: 1, 2: -1}[s[0]]
lad = {e: Q(tr(P[e])*(lg[e % 13] % 4), 3) for e in range(26) if e % 13}
z = Counter(lad.values())
assert z == {Q(0): 6, Q(1, 3): 3, Q(-1, 3): 3, Q(2, 3): 3, Q(-2, 3): 3, Q(1): 3, Q(-1): 3}
assert all(lad[(e+13) % 26] == -q and lad[3*e % 26] == q for e, q in lad.items())
assert {e % 13 for e, q in lad.items() if q == 0} == set(ORB["O1"]) and tr(P[0]) == tr(P[13]) == 0
print("  Werte 0 (6x), +-1/3, +-2/3, +-1 (je 3x); Spur null nur in O1 und bei +-1; Negation kehrt um  [B]")

print("Satz E: Gell-Mann-Nishijima aus der Stufe")
for n, (name, q, y) in enumerate((("Neutrino", Q(0), Q(-1)), ("Down-Quark", Q(-1, 3), Q(1, 3)), ("Up-Quark", Q(2, 3), Q(1, 3)), ("gel. Lepton", Q(-1), Q(-1)))):
    s = (-1)**n; I3 = Q(s, 2); Y = Q(s*(2*n-3), 3)
    assert Q(s*n, 3) == q and Y == y and I3+Y/2 == q
    print(f"  N={n} {name:12} Q={str(q):5} I3={str(I3):5} Y={str(Y):4} Farbklasse {n % 3}")
print("\nAlle Assertions bestanden. [B]")
