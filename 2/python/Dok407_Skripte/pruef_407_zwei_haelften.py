"""
pruef_407_zwei_haelften.py — Prüfskript zu Dok. 407 „Eine Dreiheit, zwei Händigkeiten“
Johann Pascher, 22. Dez. 2026

Rechnet nur mit dem D4-Gitter und seinen Z3-Wirkungen; keine Messwerte, keine Einheiten.
Teil 1  Gitter: Typ A (Spur -2) und Typ tau (Spur 1), Produktzerlegung, Fixpunkte
Teil 2  Verschiebungsalgebra: 24 Wurzeln + 4 Richtungen, Restalgebren der Dreiheiten
Teil 3  Kommutanten in der Drehalgebra so(4)
Aufruf aus der Repo-Wurzel: python3 2/python/Dok407_Skripte/pruef_407_zwei_haelften.py
"""
import itertools, sys
from collections import Counter
import numpy as np

n = ok = 0
def chk(c, t):
    global n, ok
    n += 1; ok += bool(c)
    print(("  OK     " if c else "  FEHLER ") + t)

# ------------------------------------------------------------------ Teil 1
print("Teil 1 — Gitter")
roots = [v for v in itertools.product((-1, 0, 1), repeat=4) if sum(x*x for x in v) == 2]
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
auts = []                                   # gespeichert als 2M, ganzzahlig
for b2 in roots:
    nb = [r for r in roots if dot(r, b2) == -1]
    for b1 in nb:
        for b3 in (r for r in nb if dot(r, b1) == 0):
            for b4 in (r for r in nb if dot(r, b1) == 0 and dot(r, b3) == 0):
                p, q, r, s = map(np.array, (b1, b2, b3, b4))
                e3 = r + s; e2 = 2*q + e3; e1 = 2*p + e2
                auts.append(np.array([e1, e2, e3, s - r]).T)
mul = lambda a, b: (a @ b)//2
I = 2*np.eye(4, dtype=int)
ord3 = [m for m in auts if (mul(mul(m, m), m) == I).all() and not (m == I).all()]
A = [m for m in ord3 if np.trace(m) == -4]; T = [m for m in ord3 if np.trace(m) == 2]
chk((len(auts), len(A), len(T)) == (1152, 16, 64), "1152 Isometrien, 16 vom Typ A, 64 vom Typ tau")
def seite(m):
    a = m - m.T
    d = (a[0, 1], a[0, 2], a[0, 3]); e = (a[2, 3], -a[1, 3], a[1, 2])
    return 1 if d == e else -1 if d == tuple(-x for x in e) else 0
P1 = [m for m in A if seite(m) == 1]; P2 = [m for m in A if seite(m) == -1]
chk(len(P1) == 8 and len(P2) == 8, "Typ A zerfällt in zwei Händigkeiten zu je acht")
chk(all((mul(a, b) == mul(b, a)).all() for a in P1 for b in P2), "jede der einen vertauscht mit jeder der anderen")
prod = Counter(mul(a, b).tobytes() for a in P1 for b in P2)
chk(set(prod) == {m.tobytes() for m in T} and set(prod.values()) == {1},
    "die 64 Produkte sind genau die 64 vom Typ tau, jedes einmal")

elA = np.array([[-1, -1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1], [1, 1, -1, -1]]).T   # A aus Dok. 330/349
tau = np.array([[0, 2, 0, 0], [0, 0, 2, 0], [2, 0, 0, 0], [0, 0, 0, 2]]).T            # tau aus Dok. 321
elK = elA                                    # A in den Koordinaten von Dok. 330/349
elA, elB = next((a, b) for a in P1 + P2 for b in P1 + P2
                if seite(a) == seite(elK) != seite(b) and (mul(a, b) == tau).all())
chk((mul(elA, elB) == tau).all() and not (elA == elK).all(), "tau = A·B; die Hälfte A von tau ist nicht dieselbe Matrix wie A aus Dok. 330")
chk(any((mul(mul(g, elK), g.T) == elA).all() for g in auts), "beide A gehen durch eine Gitterisometrie ineinander über")
chk(len({mul(mul(g, elK), g.T).tobytes() for g in auts}) == 16, "alle 16 vom Typ A sind untereinander gleichwertig")
print("  2A (Spalten):", elA.T.tolist(), " 2B (Spalten):", elB.T.tolist())

S = [(1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 1, 1)]
def co(v):
    a, b, c, d = v; s = a + b + c
    return (a, a + b, (s - d)//2, (s + d)//2)
def klasse(x6):                              # x6 = 6x, Klasse von x modulo D4
    a, b, c, d = x6; s = a + b + c
    return (a % 6, (a + b) % 6, ((s - d)*1) % 12, ((s + d)*1) % 12)
def red(x6):
    a, b, c, d = map(int, x6); s = a + b + c
    # Koordinaten in einfachen Wurzeln (mal 12), modulo 12
    return (2*a % 12, 2*(a + b) % 12, (s - d) % 12, (s + d) % 12)
def fixpunkte(m):
    F = {}
    for c in itertools.product(range(3), repeat=4):
        v = sum(ci*np.array(si) for ci, si in zip(c, S))
        x6 = (I - m.T) @ v                   # x = (1-M^T)v/3  =>  6x = (2-2M^T)v
        F[red(x6)] = x6
    return F
act = lambda m, x6: red((m @ x6)//2)
F = fixpunkte(elA)
chk(len(F) == 9 and all(act(elA, x) == k for k, x in F.items()), "A hat neun Fixpunkte auf R^4/D4")
def bahnen(gens, F):
    rest = set(F); out = []
    while rest:
        s = {rest.pop()}
        while True:
            t = s | {act(g, F[q]) for g in gens for q in s}
            if t == s: break
            s = t
        rest -= s; out.append(len(s))
    return tuple(sorted(out))
chk({bahnen([b], fixpunkte(a)) for a in P1 for b in P2} == {(1, 1, 1, 3, 3)},
    "für alle 64 Paare: die zweite Hälfte ordnet die neun Punkte zu 1+1+1+3+3")
gem = [k for k in F if act(elB, F[k]) == k]
chk(len(gem) == 3 and set(gem) == set(F) & set(fixpunkte(elB)) and (0, 0, 0, 0) in gem,
    "drei gemeinsame Fixpunkte von A und B, darunter der Ursprung")
chk(bahnen([-I], {k: F[k] for k in gem}) == (1, 2), "unter x -> -x: 1 + 2 (Ursprung und Paar p, -p)")
seite2 = [m for m in A if seite(m) == seite(elB)]
chk(bahnen(seite2, F) == (1, 8), "unter allen acht Partnern zusammen: 1 + 8, kein Paar bevorzugt")
paare = {frozenset(k for k in F if act(b, F[k]) == k) for b in seite2}
chk(len(paare) == 4 and all(len(p) == 3 for p in paare) and all(len(p & q) == 1 for p in paare for q in paare if p != q),
    "genau vier mögliche Dreiergruppen, je zwei teilen nur den Ursprung")
F27 = [np.array((2, 2, 2, 0)), np.array((4, 4, 4, 4))]
chk(all(not any(act(m, x) == red(x) for m in A) for x in F27), "F2 und F7 (Dok. 320) sind unter keiner Wirkung vom Typ A fest")
C = mul(elA, elB.T)
festw = lambda m: sum(tuple(m @ np.array(v)//2) == v for v in roots)
chk((festw(elA), festw(elB), festw(tau), festw(C)) == (0, 0, 0, 6), "feste Wurzeln: A 0, B 0, A·B 0, A·B^-1 sechs (Sechseck)")
chk(Counter(festw(m) for m in T) == {0: 32, 6: 32}, "die 64 vom Typ tau: 32 ohne, 32 mit sechs festen Wurzeln")

# ------------------------------------------------------------------ Teil 2
print("\nTeil 2 — Verschiebungsalgebra")
G = [[dot(a, b) for b in S] for a in S]
Q = [[1 if i == j else (G[i][j] % 2 if i > j else 0) for j in range(4)] for i in range(4)]
eps = lambda a, b: -1 if sum(x*Q[i][j]*y for i, x in enumerate(co(a)) for j, y in enumerate(co(b))) % 2 else 1
neg = lambda a: tuple(-x for x in a)
plus = lambda a, b: tuple(x + y for x, y in zip(a, b))
bas = [("h", i) for i in range(4)] + roots; ix = {k: i for i, k in enumerate(bas)}
c = np.zeros((28, 28, 28), dtype=np.int64)
for a in roots:
    for i in range(4):
        c[i, ix[a], ix[a]] = a[i]; c[ix[a], i, ix[a]] = -a[i]
    for b in roots:
        s = plus(a, b)
        if s in ix: c[ix[a], ix[b], ix[s]] = eps(a, b)
        elif s == (0, 0, 0, 0): c[ix[a], ix[b], :4] = eps(a, b)*np.array(a)
J = np.einsum("bcx,axk->abck", c, c)
chk((c == -c.transpose(1, 0, 2)).all() and not (J + J.transpose(2, 0, 1, 3) + J.transpose(1, 2, 0, 3)).any(),
    "24 Wurzeln + 4 Richtungen: Lie-Algebra der Dimension 28 (Jacobi für alle Tripel)")
Kill = np.einsum("acd,bdc->ab", c, c)
chk(round(abs(np.linalg.slogdet(Kill.astype(float))[0])) == 1, "Killing-Form nicht entartet: so(8)")
def lift(m):
    ap = lambda v: tuple(int(x)//2 for x in m @ np.array(v))
    X = np.zeros((28, 28), dtype=np.int64)
    for a in roots:
        cur = (0, 0, 0, 0); u = 1
        for i, k in enumerate(co(a)):
            st = S[i] if k > 0 else neg(S[i])
            for _ in range(abs(k)):
                if k < 0: u *= eps(S[i], neg(S[i]))*eps(ap(S[i]), ap(neg(S[i])))
                u *= eps(cur, st)*eps(ap(cur), ap(st)); cur = plus(cur, st)
        X[ix[ap(a)], ix[a]] = u
    H = m.astype(float)/2; Y = X.astype(complex); Y[:4, :4] = H
    return Y
def aut(X): return np.allclose(np.einsum("ai,bj,abk->ijk", X, X, c), np.einsum("ijx,kx->ijk", c, X))
def mit(X, ph): return X @ np.diag([1]*4 + [np.exp(2j*np.pi*sum(p*x for p, x in zip(ph, co(a)))) for a in roots])
def fest(*Xs):
    u, s, v = np.linalg.svd(np.vstack([X - np.eye(28) for X in Xs])); return v[(s > 1e-9).sum():].conj().T
def daten(B):                                # (dim, Rang der Killing-Form, dim [g,g], Rang)
    d = B.shape[1]; Bi = np.linalg.pinv(B); r = np.einsum("ia,jb,ijk->abk", B, B, c)
    if np.linalg.norm(r - np.einsum("abk,lk->abl", r, B @ Bi)) > 1e-8: return None
    t = np.einsum("abk,ck->abc", r, Bi); k = np.einsum("acd,bdc->ab", t, t)
    e = np.linalg.eigvals(np.einsum("a,abc->bc", np.random.default_rng(0).normal(size=d), t))
    return d, int(np.linalg.matrix_rank(k, 1e-8)), int(np.linalg.matrix_rank(r.reshape(d*d, 28), 1e-8)), int((abs(e) < 1e-6).sum())
LA, LB = lift(elA), lift(elB)
chk(aut(LA) and aut(LB) and np.allclose(LA@LA@LA, np.eye(28)), "A und B wirken als Automorphismen, A^3 = 1")
su3 = (8, 8, 8, 2)
chk(daten(fest(LA)) == su3, "unter A bleibt eine einfache Algebra: dim 8, Rang 2, nicht entartet = su(3)")
rng = np.random.default_rng(407)
chk(all(daten(fest(mit(LA, rng.random(4)))) == su3 for _ in range(60)), "dasselbe für 60 zufällige Phasenwahlen")
chk(abs(round(np.linalg.det((I - elA)/2))) == 9, "Grund: 1-A ist umkehrbar, jede Phasenwahl ist zur ersten konjugiert")
B8 = fest(LA); ad = lambda x: np.einsum("i,ijk->kj", x, c)
chk(np.linalg.matrix_rank(np.vstack([ad(B8[:, i]) for i in range(8)]), 1e-8) == 28,
    "kein Element der 28 vertauscht mit ganz su(3)")
Bi = np.linalg.pinv(B8); t = np.einsum("abk,ck->abc", np.einsum("ia,jb,ijk->abk", B8, B8, c), Bi)
Ki = np.linalg.inv(np.einsum("acd,bdc->ab", t, t))
cas = sum(Ki[a, b]*ad(B8[:, a]) @ ad(B8[:, b]) for a in range(8) for b in range(8))
chk(Counter(np.round(np.linalg.eigvals(cas).real, 6).tolist()) == {1.0: 8, 2.0: 20}, "28 = 8 + 20 unter su(3); die 20 sind 10 + konjugierte 10")
chk(sorted(Counter(np.round(np.degrees(np.angle(np.linalg.eigvals(LA)))).astype(int).tolist()).items()) == [(-120, 10), (0, 8), (120, 10)],
    "Sektoren von A: 8, 10, 10")
th = np.zeros((28, 28)); th[:4, :4] = -np.eye(4)
for a in roots: th[ix[neg(a)], ix[a]] = 1
pos = -(Kill @ th)
chk(aut(th) and np.allclose(th @ LA, LA @ th) and np.linalg.eigvalsh((pos + pos.T)/2).min() > 0, "kompakte Form: Cartan-Involution vertauscht mit A")
wahl = []
for ph in itertools.product(range(6), repeat=4):
    X = mit(LB, [p/6 for p in ph])
    if np.allclose(X @ LA, LA @ X) and np.allclose(X@X@X, np.eye(28)): wahl.append((ph, X))
typ = {ph: (daten(fest(LA, X)), daten(fest(LA @ X)), daten(fest(LA @ X.conj().T))) for ph, X in wahl}
gut = [ph for ph, d in typ.items() if d[0][0] == 4]
chk(len(wahl) == 9 and len(gut) == 3, "B neben A: neun Phasenwahlen, 3 + 6")
chk(all(typ[p] == ((4, 3, 3, 2), (10, 9, 9, 4), (14, 14, 14, 2)) for p in gut), "drei Wahlen: gemeinsam su(2)+u(1); A·B dim 10; A·B^-1 dim 14 = g2")
chk(all(typ[p][0] == (2, 0, 0, 2) for p in typ if p not in gut), "sechs Wahlen: gemeinsam nur zwei u(1)")
verschiebe = lambda ph, m: tuple(sum(p*x for p, x in zip(ph, co(tuple(int(y)//2 for y in m @ np.array(s))))) % 6 for s in S)
diff = lambda p: tuple((x - y) % 6 for x, y in zip(p, gut[0]))
chk({diff(p) for p in typ if verschiebe(diff(p), elB) == diff(p)} == {diff(p) for p in gut},
    "die drei Wahlen unterscheiden sich genau um die drei gemeinsamen Fixpunkte (im dualen Torus)")

# ------------------------------------------------------------------ Teil 3
print("\nTeil 3 — Drehalgebra so(4)")
def kom(*ms):
    r = []
    for a, b in itertools.combinations(range(4), 2):
        E = np.zeros((4, 4)); E[a, b] = 1; E[b, a] = -1
        r.append(np.concatenate([(E @ m - m @ E).ravel() for m in ms]))
    return 6 - np.linalg.matrix_rank(np.array(r))
chk((kom(elA), kom(elB), kom(tau)) == (4, 4, 2), "es vertauschen mit A: 4 = su(2)+u(1), mit tau nur 2 der 6 Drehungen")
print(f"\n{ok}/{n} Prüfungen bestanden.")
sys.exit(0 if ok == n else 1)
