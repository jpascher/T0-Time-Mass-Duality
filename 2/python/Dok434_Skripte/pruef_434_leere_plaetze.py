#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prüfskript zu Dok. 434 (Die leeren Plätze).

Teil 1  Steckbrief: Runden aus GF(81), ganze Zahlen (a,b), Ladungen, 36 leere Plätze
Teil 2  Was im Vakuum stehen kann
Teil 3  Mischung ohne und mit dem Feld, Gestalt des Beitrags
Teil 4  Neutrinos: reeller Fall, Untergrenze Majorana und Dirac
Teil 5  Quarks: ein Feld genügt nicht
Teil 6  Auswahlregeln
Teil 7  Vierte Farbe, Grenzen an M/g
Messwerte dienen nur dem Vergleich. Läuft rund zwei Minuten."""
import itertools
import numpy as np
from scipy.optimize import least_squares

N_OK = N_ALL = 0


def check(text, ok, extra=""):
    global N_OK, N_ALL
    N_ALL += 1
    N_OK += bool(ok)
    print(("  [OK]   " if ok else "  [FEHLER] ") + text + (f"   ({extra})" if extra else ""))


rng = np.random.default_rng(434)
w = np.exp(2j * np.pi / 3)
J3 = np.arange(3)
F = np.array([[w ** (r * j) for r in (0, 1, 2)] for j in range(3)]) / np.sqrt(3)  # Spalte r = Welle
X = np.roll(np.eye(3), 1, axis=0)  # Weiterrücken

# ---------------------------------------------------------------- Teil 1
print("Teil 1  Steckbrief")


def mul(p, q):  # GF(81) = GF(3)[x]/(x^4+x+2)
    c = [0] * 7
    for i, u in enumerate(p):
        for k, v in enumerate(q):
            c[i + k] += u * v
    for d in (6, 5, 4):
        c[d - 3] -= c[d]
        c[d - 4] -= 2 * c[d]
        c[d] = 0
    return tuple(v % 3 for v in c[:4])


EINS = (1, 0, 0, 0)
alle = [z for z in itertools.product(range(3), repeat=4) if any(z)]
inv = {z: next(y for y in alle if mul(z, y) == EINS) for z in alle}
runden, frei = [], set(alle)
while frei:
    z = min(frei)
    b = [z]
    while True:
        n = mul(b[-1], mul(b[-1], b[-1]))
        if n == z:
            break
        b.append(n)
    frei -= set(b)
    runden.append(b)
check("23 Runden, 21 davon mit mehr als einem Paar", len(runden) == 23 and sum(len(b) > 1 for b in runden) == 21)


def ziffer(v):
    assert v[1:] == (0, 0, 0)
    return {0: 0, 1: 1, 2: -1}[v[0]]


def summe(zs):
    return ziffer(tuple(sum(c) % 3 for c in zip(*zs)))


def merkmale(b):
    p = EINS
    for z in b:
        p = mul(p, z)
    return ziffer(p), summe([inv[z] for z in b]), summe(b)


name = {(-1, 0, 0): "N", (1, 0, 0): "L"}
for s in (1, -1):
    name[(-1, s, -s)] = "E"
    name[(1, s, -s)] = "K"
    name[(-1, s, s)] = "X"
    name[(1, s, s)] = "P"
    for t in ((s, 0), (0, s)):
        name[(-1, *t)] = "D"
        name[(1, *t)] = "S"
sorten = {}
for b in runden:
    if len(b) > 1:
        sorten.setdefault(name[merkmale(b)], []).append(merkmale(b))
check("Sorten N2 E2 D4 X4 L1 K2 S4 P2", {k: len(v) for k, v in sorten.items()} == dict(N=2, E=2, D=4, X=4, L=1, K=2, S=4, P=2))

GANZ = dict(N=[(0, 0)] * 2, E=[(1, -1), (-1, 1)], D=[(1, 0), (-1, 0), (0, 1), (0, -1)],
            X=[(2, -1), (-2, 1), (-1, 2), (1, -2)], L=[(0, 0)], K=[(1, -1), (-1, 1)],
            S=[(1, 0), (-1, 0), (0, 1), (0, -1)], P=[(1, 1), (-1, -1)])
ok = all(sorted(((a + 1) % 3 - 1, (b + 1) % 3 - 1) for a, b in GANZ[k]) == sorted(m[1:] for m in sorten[k]) for k in GANZ)
check("die ganzen Zahlen (a,b) haben die Reste der Runden", ok)
MATERIE = "NEDX"
plaetze = [(k, ab, r) for k in GANZ for ab in GANZ[k] for r in (0, 1, -1)]
besetzt = [p for p in plaetze if p[0] in "NED" or (p[0] in "LK" and p[2] == 0)]
leer = [p for p in plaetze if p not in besetzt or p[0] in "XSP"]
leer = [p for p in plaetze if not (p[0] in "NED" or (p[0] in "LK" and p[2] == 0))]
check("63 Plätze, 27 besetzt, 36 leer", (len(plaetze), len(besetzt), len(leer)) == (63, 27, 36))
Q3 = lambda ab: 2 * ab[1] - ab[0]  # dreifache Ladung
check("leere Plätze: X 12, L 2, K 4, S 12, P 6", {k: sum(p[0] == k for p in leer) for k in "XLKSP"} == dict(X=12, L=2, K=4, S=12, P=6))
check("neue Materie nur mit 5/3 und -4/3 (und Gegenstücken)", {Q3(p[1]) for p in leer if p[0] in MATERIE} == {5, -5, 4, -4})
check("neue Kraft nur mit 0, 1, 2/3, 1/3 (und Gegenstücken)", {abs(Q3(p[1])) for p in leer if p[0] not in MATERIE} == {0, 3, 2, 1})
check("keine freie Materie unter den leeren Plätzen", not [p for p in leer if p[0] in MATERIE and sum(p[1]) % 3 == 0])

# ---------------------------------------------------------------- Teil 2
print("Teil 2  Vakuum")
vak = [p for p in plaetze if p[0] not in MATERIE and Q3(p[1]) == 0 and sum(p[1]) % 3 == 0]
check("Produkt +, Q = 0, kein Drittel: genau die drei Wellen von L", vak == [("L", (0, 0), 0), ("L", (0, 0), 1), ("L", (0, 0), -1)])
check("davon leer: r = +1 und r = -1, Gegenstücke voneinander", [p[2] for p in vak if p in leer] == [1, -1])
frei_neutral = [p for p in leer if Q3(p[1]) == 0]
check("einziger leerer Platz ohne Ladung ist L mit r = +-1", {p[0] for p in frei_neutral} == {"L"})
check("L(r) kann in zwei N verschiedener Generation zerfallen: Zahlen und r gehen auf",
      all(any((ra - rb - r) % 3 == 0 for ra in (0, 1, 2) for rb in (0, 1, 2) if ra != rb) for r in (1, -1)))

# ---------------------------------------------------------------- Teil 3
print("Teil 3  Mischung")
C = sum(rng.normal() * np.linalg.matrix_power(X, k) * np.exp(1j * rng.uniform(0, 6.28)) for k in range(3))
W = F.conj().T @ C @ F
check("vertauscht mit dem Weiterrücken: in den Wellen diagonal", np.allclose(W - np.diag(np.diag(W)), 0))
u, v = .7 - .2j, .3 + .5j
D = np.diag(u * w ** J3 + v * w ** (-J3))
WD = F.conj().T @ D @ F
check("Beitrag des Felds in den Wellen: null auf der Diagonale", np.allclose(np.diag(WD), 0))
check("r -> r+1 dreimal u, r -> r-1 dreimal v", np.allclose([WD[(r + 1) % 3, r] for r in range(3)], u) and np.allclose([WD[(r - 1) % 3, r] for r in range(3)], v))
check("Summe über die Kopien ist null", abs(np.trace(D)) < 1e-12)

# ---------------------------------------------------------------- Teil 4
print("Teil 4  Neutrinos (meV; sin2 th12 = 0,3092, th13: 0,0222, Dm2 = 75 und 2510 meV^2)")
S12, S13, D21, D31 = .3092, .0222, 75., 2510.


def zerlege(M):  # M in der Kopienbasis
    ev, U = np.linalg.eigh(M @ M.conj().T)
    return ev, F.conj().T @ U


A = rng.normal(size=(3, 3))
_, V = zerlege(A)
check("M reell: |U_mu,i| = |U_tau,i| für jede reelle Matrix", np.allclose(abs(V[1]), abs(V[2])))


def reell(x):
    c0, c1, d, p = x
    return c0 * np.eye(3) + c1 * (X + X.T) + np.diag(d * np.cos(p + 2 * np.pi * J3 / 3))


loes = []
for _ in range(250):
    def f(x):
        ev, V = zerlege(reell(x))
        P = abs(V[0]) ** 2
        return [(P[1] / (1 - P[2]) - S12) * 100, (P[2] - S13) * 100, (ev[1] - ev[0] - D21) / 10, (ev[2] - ev[0] - D31) / 100]
    r = least_squares(f, np.r_[rng.normal(size=3) * 40, rng.uniform(0, 6.28)], max_nfev=300)
    if r.cost < 1e-16:
        ev, V = zerlege(reell(r.x))
        m = np.sqrt(np.abs(ev))
        mee = abs((F.T @ reell(r.x) @ F)[0, 0])
        JJ = abs(np.imag(V[0, 0] * V[1, 1] * V[0, 1].conj() * V[1, 0].conj()))
        s23 = abs(V[1, 2]) ** 2 / (1 - abs(V[0, 2]) ** 2)
        JM = np.sqrt(S12 * (1 - S12) * s23 * (1 - s23) * S13) * (1 - S13)
        loes.append((*m, m.sum(), mee, s23, JJ / JM, *np.abs(r.x[:3]), np.degrees(r.x[3]) % 60))
loes = np.array(loes)
print("     Lösung:", loes.mean(axis=0)[:10].round(3), " gefunden:", len(loes))
check("reell und symmetrisch: überall dieselbe Lösung", len(loes) > 40 and np.ptp(loes[:, :10], axis=0).max() < 1e-3)
L0 = loes[0]
check("Massen 33,0 / 34,2 / 60,0 meV, Summe 127,2 meV", np.allclose(L0[:4], [33.0, 34.2, 60.0, 127.2], atol=.06))
check("m_ee = 10,7 meV, falls das Neutrino sein eigenes Gegenstück ist", abs(L0[4] - 10.7) < .06)
check("sin2 th23 = 1/2 und |sin delta| = 1", abs(L0[5] - .5) < 1e-8 and abs(L0[6] - 1) < 1e-6)


def U_std(s23, de):
    a, b, g = np.sqrt([S12, S13, s23])
    A_, B_, G_ = np.sqrt([1 - S12, 1 - S13, 1 - s23])
    e = np.exp(1j * de)
    return np.array([[A_ * B_, a * B_, b / e], [-a * G_ - A_ * g * b * e, A_ * G_ - a * g * b * e, g * B_],
                     [a * g - A_ * G_ * b * e, -A_ * g - a * G_ * b * e, G_ * B_]])


gr = []
for de in np.linspace(0, 2 * np.pi, 721):  # Zeilen Myon und Tau gleich lang
    f = lambda s: sum(q * (abs(U_std(s, de)[1, i]) ** 2 - abs(U_std(s, de)[2, i]) ** 2) for q, i in ((D21, 1), (D31, 2)))
    a_, b_ = .3, .7
    for _ in range(50):
        c_ = (a_ + b_) / 2
        a_, b_ = (c_, b_) if f(c_) < 0 else (a_, c_)
    gr.append(a_)
check("symmetrisch: sin2 th23 zwischen 0,498 und 0,502", .4978 < min(gr) < .4982 and .5018 < max(gr) < .5022, f"{min(gr):.4f} bis {max(gr):.4f}")
check("Phase liegt 8,9 Grad neben einem Vielfachen von 60 Grad", abs(min(L0[10] % 60, 60 - L0[10] % 60) - 8.9) < .05)
uu, vv, c0, c1 = [complex(*rng.normal(size=2)) for _ in range(4)]
MW = F.T @ (c0 * np.eye(3) + c1 * (X + X.T) + np.diag(uu * w ** J3 + vv * w ** (-J3))) @ F
check("symmetrisch: M_e,mu = M_tau,tau und M_e,tau = M_mu,mu", np.isclose(MW[0, 1], MW[2, 2]) and np.isclose(MW[0, 2], MW[1, 1]))


def maj(m1, n=40):
    for _ in range(n):
        def f(y):
            s23 = .515 + .085 * np.sin(y[3])
            m = np.array([m1 * np.exp(1j * y[0]), np.sqrt(m1 ** 2 + D21) * np.exp(1j * y[1]), np.sqrt(m1 ** 2 + D31)])
            V = U_std(s23, y[2])
            M = V.conj() @ np.diag(m) @ V.conj().T
            return [abs(M[0, 1]) - abs(M[2, 2]), abs(M[0, 2]) - abs(M[1, 1])]
        if least_squares(f, rng.uniform(0, 6.28, 4)).cost < 1e-12:
            return True
    return False


lo, hi = 5., 60.
while hi - lo > .02:
    mi = (lo + hi) / 2
    lo, hi = (lo, mi) if maj(mi) else (mi, hi)
su = hi + np.sqrt(hi ** 2 + D21) + np.sqrt(hi ** 2 + D31)
check("symmetrisch, beliebig komplex: leichtestes Neutrino mindestens 30,6 meV, Summe mindestens 121 meV", abs(hi - 30.6) < .15, f"{hi:.2f}, {su:.1f}")
check("die Massen aus Dok. 340 (4,54 / 9,81 / 49,96 meV) gehen nicht", not maj(4.54, 80))


def dirac(m1, n=40):
    b = 1e9
    for _ in range(n):
        def f(x):
            z = x[:5] + 1j * x[5:]
            M = np.diag(z[:3]) + z[3] * X + z[4] * X.T
            ev, U = np.linalg.eigh(M @ M.conj().T)
            P = abs(U) ** 2
            s = P[0, 2]
            return [np.sqrt(abs(ev[0])) - m1, (ev[1] - ev[0] - D21) / 5, (ev[2] - ev[0] - D31) / 50,
                    (P[0, 1] / (1 - s) - S12) / .01, (s - S13) / .001, max(0, abs(P[1, 2] / (1 - s) - .515) - .085) / .01]
        b = min(b, least_squares(f, rng.normal(size=10) * 30, max_nfev=400).cost)
        if b < 1e-12:
            break
    return b


b29, b30, b45 = dirac(29.0, 60), dirac(29.3, 60), dirac(4.54, 25)
check("ganz allgemein (Dirac, komplex, unsymmetrisch): 29,0 meV geht nicht, 29,3 meV geht", b29 > 1e-4 and b30 < 1e-10, f"{b29:.1e}, {b30:.1e}")
su = lambda m: m + np.sqrt(m ** 2 + D21) + np.sqrt(m ** 2 + D31)
check("Summe dort mindestens rund 118 meV", abs(su(29.23) - 117.7) < .1, f"{su(29.23):.1f}")
check("und 4,54 meV geht auch dort nicht", b45 > 100, f"{b45:.0f}")

# Gegenbeispiel ohne grosse atmosphaerische Mischung und direkte Schranke (Zusatz zu Satz 5)
G = np.array([[5.4713, -2.0740, 7.9827], [7.9827, 2.9347, -2.0740], [-2.0740, 7.9827, 48.6901]])
gw, gv = np.linalg.eigh(G @ G.T)
gA = gv ** 2
check("allgemeine Form erreicht die Massen aus Dok. 340, aber nur mit sin2 th23 = 0,0014",
      np.allclose(np.sqrt(gw), [4.542, 9.812, 49.964], atol=.002) and abs(gA[0, 2] - .022) < 1e-4
      and abs(gA[0, 1] / (1 - gA[0, 2]) - .309) < 1e-4 and abs(gA[1, 2] / (1 - gA[0, 2]) - .0014) < 1e-4)
schl = 0
rg = np.random.default_rng(5)
for _ in range(20000):
    a_, b_, c_, u_, v_ = (rg.normal(size=5) + 1j * rg.normal(size=5)) * 10 ** rg.uniform(-1.5, 1, 5)
    Z_ = np.array([[a_, u_, v_], [v_, b_, u_], [u_, v_, c_]])
    H_ = Z_ @ Z_.conj().T
    he = H_[0, 0].real
    schl = max(schl, abs(H_[1, 2]) / (he / 2 + np.sqrt(he * (np.trace(H_).real - he))))
check("Schranke |H_mutau| <= H_ee/2 + sqrt(H_ee (Sp H - H_ee)) an 20000 Zufallsmatrizen", schl <= 1, f"groesster Quotient {schl:.3f}")
q4 = np.array([4.54221, 9.81230, 49.96434]) ** 2
he = (1 - .022) * (.691 * q4[0] + .309 * q4[1]) + .022 * q4[2]
ob, un = he / 2 + np.sqrt(he * (q4.sum() - he)), (q4[2] - q4[0]) * .978 * np.sqrt(.24) - (q4[1] - q4[0]) / 2
check("Massen aus Dok. 340: hoechstens 545, noetig mindestens 1148 meV^2", abs(ob - 545.4) < .5 and abs(un - 1148.4) < .5, f"{ob:.1f}, {un:.1f}")

# ---------------------------------------------------------------- Teil 5
print("Teil 5  Quarks (Massen bei M_Z in GeV)")
mu, md = np.array([.00123, .62, 168.]), np.array([.00267, .0532, 2.839])


def quark(x):
    l = np.exp(x[:3] + 1j * x[3:6])
    return np.diag(l) + np.exp(x[6] + 1j * x[7]) * X + np.exp(x[8] + 1j * x[9]) * X.T


def zer(M):
    U, s, _ = np.linalg.svd(M)
    return s[::-1], U[:, ::-1]


FEHL = np.array([.1, .03, .03]), np.array([.1, .1, .03])


def ziel(x):
    su_, Uu = zer(quark(x[:10]))
    sd, Ud = zer(quark(x[10:]))
    V = abs(Uu.conj().T @ Ud)
    return np.r_[np.log(su_ / mu) / FEHL[0], np.log(sd / md) / FEHL[1], np.log(V[0, 1] / .225) / .01, np.log(V[1, 2] / .0418) / .03, np.log(V[0, 2] / .00373) / .05]


best = (1e9, None)
for _ in range(40):
    st = lambda m, o: np.r_[np.log(m * rng.uniform(.5, 2, 3)), rng.uniform(0, 6.28, 3), np.log(10 ** rng.uniform(-3, o)), rng.uniform(0, 6.28), np.log(10 ** rng.uniform(-3, o)), rng.uniform(0, 6.28)]
    r = least_squares(ziel, np.r_[st(mu, 1.5), st(md, 0)], max_nfev=250)
    if r.cost * 2 < best[0]:
        best = (r.cost * 2, r.x)
sd = zer(quark(best[1][10:]))[0]
check("ein Feld mit gleich starken Verbindungen trifft Massen und Mischung nicht zugleich", best[0] > 25, f"chi2 = {best[0]:.0f}, m_s x {sd[1]/md[1]:.2f}, m_b x {sd[2]/md[2]:.2f}")
check("Verhältnis: V_ub/V_us = 0,0166 gegen m_s/m_b = 0,0187", abs(.00373 / .225 - .0166) < 1e-4 and abs(md[1] / md[2] - .0187) < 1e-4)



def schranke(e1, e2):  # Satz 6
    E = np.sqrt(e1 ** 2 + e2 ** 2 + (e1 * e2) ** 2)
    s = np.sqrt(E / np.sqrt(3))
    for _ in range(300):
        s = min(s, (E + s * s) / (1 - np.sqrt(2) * s))
    return s, s / (1 - s)


so, sod = schranke(*(mu[:2] / mu[2])), schranke(*(md[:2] / md[2]))
check("Satz 6: s höchstens 0,0037 (oben) und 0,0197 (unten)", abs(so[0] - .0037) < 5e-5 and abs(sod[0] - .0197) < 5e-5)
check("Satz 6: Mischung mit der dritten Generation höchstens 0,024, gemessen 0,042", so[1] + sod[1] < .024 and abs(np.hypot(.0418, .00373) - .042) < 1e-4, f"{so[1]+sod[1]:.4f}")
f18 = schranke(md[0] / md[2], 1.8 * md[1] / md[2])[1]
check("erst mit 1,8-fachem m_s ginge es", so[1] + f18 > .042 > so[1] + schranke(md[0] / md[2], 1.7 * md[1] / md[2])[1])
verst = zahl = 0
for _ in range(20000):
    z = np.zeros(5, complex)
    z[0] = 1
    z += (rng.normal(size=5) + 1j * rng.normal(size=5)) * 10 ** rng.uniform(-4, -1.5)
    M = np.diag(z[:3]) + z[3] * X + z[4] * X.T
    if rng.random() < .5:
        M = F @ M @ F.conj().T
    U, s, _ = np.linalg.svd(M)
    if s[1] / s[0] < .05:
        zahl += 1
        nah = max(abs(U[:, 0]).max(), abs(F.conj().T @ U[:, 0]).max())
        verst += np.sqrt(max(0, 1 - nah ** 2)) > schranke(s[2] / s[0], s[1] / s[0])[1] + 1e-9
check("Probe der Schranke an Zufallsmatrizen", zahl > 5000 and verst == 0, f"{zahl} Matrizen")
z = rng.normal(size=5) + 1j * rng.normal(size=5)
M = np.diag(z[:3]) + z[3] * X + z[4] * X.T
K = F @ M @ F.conj().T
t2 = abs(K[1, 0]) ** 2 + abs(K[0, 1]) ** 2
check("Abweichungen der Diagonale vom Mittel haben die Quadratsumme 3 t^2", np.isclose((abs(z[:3] - z[:3].mean()) ** 2).sum(), 3 * t2))

# ---------------------------------------------------------------- Teil 6
print("Teil 6  Auswahlregeln (r als Rest bei Division durch drei)")
zu = list(itertools.permutations((0, 1, 2)))  # r der drei Generationen 0,1,2 (leicht nach schwer)
check("Summe der drei r ist immer null", all(sum(z) % 3 == 0 for z in zu))
check("zweimal derselbe Wechsel a->b ist nie erlaubt (Mischung K, D, B, B_s)", all((2 * (z[a] - z[b])) % 3 for z in zu for a in range(3) for b in range(3) if a != b))
erl = {z: {(x, y, k) for x in range(3) for y in range(x, 3) for k in range(3) if (z[2] - z[x] - z[y] + z[k]) % 3 == 0 and 2 not in (x, y, k)} for z in zu}
check("tau in drei leichtere Leptonen: genau (mu,mu,anti-e) und (e,e,anti-mu)", all(e == {(1, 1, 0), (0, 0, 1)} for e in erl.values()))
check("mu -> e e anti-e nie erlaubt", all((z[1] - 2 * z[0] + z[0]) % 3 for z in zu))
check("a -> b und Licht nie erlaubt", all((z[a] - z[b]) % 3 for z in zu for a in range(3) for b in range(3) if a != b))

# ---------------------------------------------------------------- Teil 7
print("Teil 7  Vierte Farbe und Grenzen")
m = dict(b=2.839, s=.0532, d=.00267, tau=1.72856, mu=.101766, e=.000483)
g1, g2, g3 = [np.sqrt(4 * np.pi * a) for a in (.01695, .0338, .1179)]
yt = 168.26 / 174.1
R = dict.fromkeys(m, 1.)
t, dt, erg = 0., .01, {}
lauf = lambda: [m[a] * R[a] / (m[b] * R[b]) for a, b in (("b", "tau"), ("s", "mu"), ("d", "e"))]
erg[91.19] = lauf()
zielE = [1e6, 1.7e16]
while zielE:
    if 91.19 * np.exp(t) >= zielE[0]:
        erg[zielE.pop(0)] = lauf()
        continue
    k = dt / (16 * np.pi ** 2)
    T = 3 * yt ** 2
    bd = T - (g1 ** 2 / 4 + 9 / 4 * g2 ** 2 + 8 * g3 ** 2)
    be = T - 9 / 4 * (g1 ** 2 + g2 ** 2)
    for a in "sd":
        R[a] *= 1 + k * bd
    R["b"] *= 1 + k * (bd - 1.5 * yt ** 2)
    for a in ("tau", "mu", "e"):
        R[a] *= 1 + k * be
    yt *= 1 + k * (4.5 * yt ** 2 - (17 / 12 * g1 ** 2 + 9 / 4 * g2 ** 2 + 8 * g3 ** 2))
    g1 *= 1 + k * 41 / 6 * g1 ** 2
    g2 *= 1 - k * 19 / 6 * g2 ** 2
    g3 *= 1 - k * 7 * g3 ** 2
    t += dt
for E_, z in erg.items():
    print(f"     {E_:8.2g} GeV: m_b/m_tau, m_s/m_mu, m_d/m_e = " + " ".join(f"{q:.2f}" for q in z))
check("m_b/m_tau = 1 bei rund 10^6 GeV", abs(erg[1e6][0] - 1) < .03)
check("dort m_s/m_mu = 0,34 und m_d/m_e = 3,6: nie alle drei gleich", abs(erg[1e6][1] - .34) < .01 and abs(erg[1e6][2] - 3.6) < .05)
GF, BRmu = 1.1664e-5, .1739
Cmax = 2 * GF * np.sqrt(2.5e-8 / BRmu)
check("tau -> mu mu anti-e unter 2,5e-8: M/g über 10,6 TeV", abs(Cmax ** -.5 / 1000 - 10.6) < .1, f"{Cmax**-.5/1000:.1f} TeV")

# ---------------------------------------------------------------- Teil 8
print("Teil 8  Kopplung mit Kopienwechsel (Saetze 8 und 9)")
om = np.exp(2j * np.pi / 3)
FW = np.array([[om ** (r * j) for r in range(3)] for j in range(3)]) / np.sqrt(3)   # Spalten: Wellen 0, 1, 2 = -1
DD = np.array([2., -1., -1.])
EE = np.array([[0 if i == j else DD[3 - i - j] for j in range(3)] for i in range(3)])
gut = True
for ka in (0., .25, .366, .5, .6):
    W_ = FW.conj().T @ (np.diag(DD) + ka * EE) @ FW
    gut &= np.allclose(W_, [[0, 1 - ka, 1 - ka], [1 - ka, 0, 1 + 2 * ka], [1 - ka, 1 + 2 * ka, 0]])
check("Satz 8: Verbindungen 1-k, 1-k, 1+2k", gut)
Rk = lambda k: (1 + 2 * k) / (1 - k)

# Ueberdeckung an den neun Fixpunkten des Hurwitz-Gitters, A = Linksmultiplikation mit (-1+i+j+k)/2
BH = np.array([[.5, .5, .5, .5], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]).T
LA = np.array([[-.5, -.5, -.5, -.5], [.5, -.5, -.5, .5], [.5, .5, -.5, -.5], [.5, -.5, .5, -.5]])
inv = np.linalg.inv(np.eye(4) - LA)
fp = []
for c_ in itertools.product(range(3), repeat=4):
    x_ = np.linalg.solve(BH, inv @ BH @ np.array(c_)) % 1
    if not any(np.allclose((x_ - y_ + .5) % 1, .5) for y_ in fp):
        fp.append(x_)
gi = np.array(list(itertools.product(range(-4, 5), repeat=4)))
def ueber(t_):
    s_ = np.array([np.exp(-np.pi * t_ * (((gi + ((x_ + .5) % 1 - .5)) @ BH.T) ** 2).sum(1)).sum() for x_ in fp])
    return np.sort(s_ / s_.max())[:-1]
b1, b2 = ueber(6 ** .5), ueber(2 ** .5)
check("neun Fixpunkte; Ueberdeckung 1/4 (Gitter gegen Fixpunktgitter) und 3/4 (gegen duales Gitter)",
      len(fp) == 9 and np.allclose(b1, .25, atol=1e-6) and np.allclose(b2, .75, atol=1e-4))
kg = lambda b_: 3 * b_ / (1 + 2 * b_)
check("je drei Fixpunkte zusammengefasst: R = 4 und R = 28", abs(Rk(kg(.25)) - 4) < 1e-12 and abs(Rk(kg(.75)) - 28) < 1e-9)

# Farbe mal Kopie: Matrix aus X^m Z^n, Farbe links, Kopie rechts
XX, ZZ = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], complex), np.diag([1, om, om ** 2])
WM = lambda m, n: np.linalg.matrix_power(XX, m) @ np.linalg.matrix_power(ZZ, n)
pk = list(itertools.product(range(3), repeat=2))
Bas = np.array([WM(*p_).ravel() for p_ in pk]).T
Pd = sum(np.linalg.matrix_power(ZZ, k) for k in range(3)) / 3
def wirk(zust, b_):
    f_ = [np.linalg.solve(Bas, s_.ravel()) for s_ in zust]
    M_ = np.zeros((3, 3), complex)
    for i, x_ in enumerate(pk):
        for k, y_ in enumerate(pk):
            g_ = (1 if x_ == y_ else b_) * DD[(-x_[0] - y_[0]) % 3]
            for j in range(3):
                for l in range(3):
                    M_[j, l] += f_[j][i] * f_[l][k] * g_
    return M_ / M_[0, 0] * 2
farben, kopien = wirk([WM(r, 0) @ Pd for r in range(3)], .25), wirk([Pd @ WM(r, 0) for r in range(3)], .25)
check("Gruppensummen sind drei Farben einer Kopie (Projektor vom Rang 1)", np.linalg.matrix_rank(Pd, tol=1e-9) == 1 and abs(abs(farben[1, 2]) - 1) < 1e-9)
check("drei Kopien einer Farbe: keine Verbindung, R = 1", np.allclose(kopien - np.diag(np.diag(kopien)), 0, atol=1e-9))
Y_ = FW.conj().T @ sum(np.linalg.matrix_power(XX, k) @ ZZ for k in range(3)) @ FW
ne = np.sort(np.abs(Y_[np.abs(Y_) > 1e-9]))
check("Satz 9: Spur X^m Z^n nur fuer die Eins; gleiche Schritte geben 0:0:1", all(abs(np.trace(WM(*p_))) < 1e-9 for p_ in pk[1:]) and len(ne) == 1)

# Satz 10: Kopien an drei Lagen des Felds aus Dok. 433
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Dok432_Skripte"))
import lib_torus_feld as tf
Fl_ = tf.form(-1, (3, 1, 1))
Mf = tf.Bi.T @ Fl_ @ tf.Bi
pp = np.array([2, -1, 0, 1]) / 3
drittel = lambda x_: np.allclose(tf.Bi @ x_, np.rint(tf.Bi @ x_), atol=1e-8)
lage = next(v_ for v_ in (tf.Bm @ (np.array(n_) / 3) for n_ in itertools.product(range(3), repeat=4))
            if drittel(tf.A @ v_ - v_ - pp) and drittel(tf.T @ v_ - v_))
rand = (tf.Bm.T @ (Mf.T @ pp)) % 1
check("Umlaufphase zwischen zwei Lagen ist nicht eins: kein periodisches Feld wechselt die Kopie",
      round(np.linalg.det(Fl_)) == 1 and np.abs(np.exp(2j * np.pi * rand) - 1).max() > 1, str(np.round(rand, 3)))
ev_, Ve_ = np.linalg.eigh(-Mf @ Mf)
Gf = (Ve_ * np.sqrt(ev_)) @ Ve_.T
br = 1 / np.sqrt(2 * np.pi * np.sqrt(ev_))
check("Breiten 0,634 und 0,355 L_T", np.allclose(br[[0, 3]], [.6338, .3551], atol=1e-4))
gk = np.array(list(itertools.product(range(-6, 7), repeat=4))) @ tf.Bi
wk = np.exp(-np.pi * np.einsum("ij,jk,ik->i", gk, np.linalg.inv(Gf), gk))
check("Dichten zweier Kopien ueberdecken sich zu 79 %", abs(wk @ np.cos(2 * np.pi * gk @ pp) / wk.sum() - .7912) < 1e-3)
rw = np.rint(np.angle(np.exp(2j * np.pi * (gk @ pp))) / (2 * np.pi / 3)).astype(int) % 3
check("laengste Welle mit r = +-1 hat |k| = 1/L_T, je neun", all(abs(((gk[rw == r_] ** 2).sum(1)).min() - 1) < 1e-9
      and ((gk[rw == r_] ** 2).sum(1) < 1 + 1e-9).sum() == 9 for r_ in (1, 2)))
netz = (np.array(list(itertools.product(range(7), repeat=4))) / 7) @ tf.Bm.T
wel = []
for v_ in (lage, lage + pp, lage - pp):
    z_ = tf.Feld(Fl_, (tf.Bm.T @ (Mf.T @ v_)) % 1).psi(np.array([.11, .07, -.13, .05]), netz)
    wel.append(z_ / np.sqrt((abs(z_) ** 2).mean()))
ok10 = True
for r_ in (1, 2):
    for k_ in gk[(rw == r_) & ((gk ** 2).sum(1) < 1 + 1e-9)][:3]:
        d_ = [(abs(z_) ** 2 * np.exp(2j * np.pi * (netz @ k_))).mean() for z_ in wel]
        q_ = d_[1] / d_[0]
        ok10 &= min(abs(q_ - om), abs(q_ - om.conjugate())) < .02 and abs(d_[2] / d_[0] - q_.conjugate()) < .02
check("gleiche Lage: Beitraege im Verhaeltnis 1 : w : w^2, die Form aus Satz 4", ok10)

# Satz 11: farbneutral = Malnehmen von rechts mit X^a Z^b; Phase je Kopienschritt ist w^b
ok11 = True
for a_, b_ in pk:
    for m_, n_ in pk:
        P1, P2 = WM(m_, n_) @ WM(a_, b_), WM((m_ + 1) % 3, n_) @ WM(a_, b_)
        Q1, Q2 = WM((m_ + a_) % 3, (n_ + b_) % 3), WM((m_ + 1 + a_) % 3, (n_ + b_) % 3)
        f1, f2 = np.vdot(Q1, P1) / 3, np.vdot(Q2, P2) / 3
        ok11 &= abs(abs(f1) - 1) < 1e-9
        u1 = np.vdot(om ** (2 * m_ * n_) * om ** (2 * a_ * b_) * P1, om ** (2 * ((m_ + a_) % 3) * ((n_ + b_) % 3)) * Q1) / 3
        m2 = (m_ + 1) % 3
        u2 = np.vdot(om ** (2 * m2 * n_) * om ** (2 * a_ * b_) * P2, om ** (2 * ((m2 + a_) % 3) * ((n_ + b_) % 3)) * Q2) / 3
        ok11 &= abs((u2 / u1).conjugate() - om ** b_) < 1e-9
check("Satz 11: farbneutraler Schritt a p + b q hat r = b; Leptonen (b = 0) also r = 0", ok11)

# Feste Loesungen bei R = 4: Quarks mit CP-Verletzung, Neutrinos mit den Massen aus Dok. 340
BR = lambda R_: np.array([[0, 1, 1], [1, 0, R_], [1, R_, 0.]])
def links4(d_, h_):
    U_, s_, _ = np.linalg.svd(np.diag(d_) + h_ * BR(4.))
    return U_[:, ::-1], s_[::-1]
QU = [15.765947442791218, 0.8767856680483281, -0.9999574023301243, 3.3795919914823926, -0.188410228996936, 0.006210478760198462, 6.661909071531256, -1.4543009126331394, -0.8128176593580444, -0.9984832083472984, 0.0788864281151858, -0.041355618472255294, 0.006164353760967129, -2.1271404730368957]
mq = np.array([[1.23, 620, 168260], [2.67, 53.16, 2839]])
fq = np.array([[.21, 17, 750], [.19, 4.61, 26]])
UU, chi = [], 0.
for k in (0, 1):
    y_, sk = np.array(QU[7 * k:7 * k + 7]), mq[k] * [3, 1, 1]
    U_, s_ = links4(y_[:3] * sk + 1j * y_[3:6] * sk, y_[6] * np.sqrt(mq[k][0] * mq[k][1]))
    UU.append(U_)
    chi += (((s_ - mq[k]) / fq[k]) ** 2).sum()
Vq = UU[0].conj().T @ UU[1]
Jq = abs((Vq[0, 1] * Vq[1, 2] * np.conj(Vq[0, 2] * Vq[1, 1])).imag)
chi += sum(((a_ - b_) / c_) ** 2 for a_, b_, c_ in ((abs(Vq[0, 1]), .22501, .00068), (abs(Vq[1, 2]), .04183, .00079), (abs(Vq[0, 2]), .003732, .00009), (Jq, 3.12e-5, .13e-5)))
check("R = 4: Quarkmassen, Mischung und CP-Verletzung zugleich", chi < .1, f"chi2 = {chi:.3f}")
NL = [1.1745040546642689, -7.982300540129321, -2.1670003726712617, -2.067857004633409, 22.702176269189504, -19.096807433028573, -6.788885541435119]
Un, mn = links4(np.array(NL[:3]) + 1j * np.array(NL[3:6]), NL[6])
An = abs(Un) ** 2
check("R = 4: Neutrinos mit den Massen aus Dok. 340 und den gemessenen Winkeln", np.allclose(mn, [4.54221, 9.8123, 49.96434], atol=1e-4)
      and abs(An[0, 2] - .02212) < 1e-5 and abs(An[0, 1] / (1 - An[0, 2]) - .3033) < 1e-5 and abs(An[1, 2] / (1 - An[0, 2]) - .546) < 1e-5)

print(f"\nErgebnis: {N_OK}/{N_ALL}")
raise SystemExit(N_OK != N_ALL)
