# pruef_423_volumen.py -- Dok. 423, Satz D (Volumen der drei Generationen) und Satz E (Versatz um eine Generation).
import itertools as I
import numpy as np
ok = n = 0
def chk(name, cond, info=""):
    global ok, n
    n += 1; ok += bool(cond); print(("  ok   " if cond else "  FEHLER ")+name+(f"   [{info}]" if info != "" else ""))
E = list(I.product(range(3), repeat=3))
def mal(p, q, pol):
    r = [0]*5
    for i in range(3):
        for j in range(3): r[i+j] += p[i]*q[j]
    for d in (4, 3):
        z = r[d]; r[d] = 0
        for s, k in zip((1, 2, 3), pol): r[d-s] += z*k
    return tuple(a % 3 for a in r[:3])
def det(M): return round(np.linalg.det(np.array(M, float))) % 3
pols = [p for p in E if all((x**3-p[0]*x*x-p[1]*x-p[2]) % 3 for x in range(3))]
gut = True
for pol in pols:
    F = lambda y: mal(y, mal(y, y, pol), pol)
    tr = lambda y: sum(z[0] for z in (y, F(y), F(F(y)))) % 3
    v = {y: det([y, F(y), F(F(y))]) for y in E}; s = {v[y]*tr(y) % 3 for y in E if tr(y)}
    gut &= len(s) == 1 and all(v[y] == 0 for y in E if tr(y) == 0)
chk("D1 det(y, phi y, phi^2 y) = +-Spur(y), mit einem festen Vorzeichen je Darstellung", gut and len(pols) == 8, f"{len(pols)} Darstellungen, je 27 Elemente")
eps = np.zeros((3, 3, 3))
for p in I.permutations(range(3)): eps[p] = round(np.linalg.det(np.eye(3)[list(p)]))
C = np.roll(np.eye(3), 1, 0); X = np.einsum('abc,a->bc', eps, np.ones(3))
chk("D2 die antisymmetrische Dreierkopplung mit der Richtung (1,1,1) ist bis aufs Vorzeichen C - C^T", np.allclose(X, C-C.T) or np.allclose(X, C.T-C))
chk("E1 Kehrwert = Generationsschritt mal zweimal verdoppeln: -k = 3*(4k) mod 13", all(-k % 13 == 3*4*k % 13 for k in range(13)))
inv = lambda k: pow(k, -1, 13)
O = {'nu': (1, 3, 9), 'd': (2, 6, 5), 'u': (4, 12, 10), 'e': (8, 11, 7)}
fest = {(s, c): [k for k in o if c*inv(k) % 13 == k] for s, o in O.items() for c in (4, 12) if {c*inv(k) % 13 for k in o} == set(o)}
chk("E2 4/k und -1/k fuehren die Orbits von d und e in sich, mit verschiedenen festen Plaetzen", fest == {('d', 4): [2], ('d', 12): [5], ('e', 4): [11], ('e', 12): [8]}, fest)
chk("E3 nacheinander ergeben sie einen Generationsschritt", all(-inv(4*inv(k)) % 13 == 3*k % 13 for k in range(1, 13)))
print(f"\nErgebnis: {ok}/{n}")
