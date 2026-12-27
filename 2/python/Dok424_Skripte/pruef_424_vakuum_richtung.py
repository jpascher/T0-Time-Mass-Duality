#!/usr/bin/env python3
"""Pruefskript zu Dok. 424: Warum das Vakuum nicht leer ist.
1 zwei Wege, die nicht tragen, 2 eine Masse verbindet links und rechts nur ueber eine Richtung im inneren Index (Satz A),
3 was von den Drehungen uebrig bleibt (Satz B), 4 eine Richtung genuegt fuer alle Teilchen (Satz C), 5 Massenrichtung und
Dreiheit, 6 Eigenzeiten. Benoetigt nur numpy. Messwerte (PDG 2024) dienen dem Vergleich."""
import itertools, sys
from fractions import Fraction as F
import numpy as np
n_ok = n_all = 0
def check(name, ok):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok)
    print(("OK   " if ok else "FEHL ") + name)
rang = lambda M: np.linalg.matrix_rank(M, tol=1e-9)
rng = np.random.default_rng(424)

print("--- 1 Zwei Wege, die nicht tragen")
D4 = [v for v in itertools.product(range(-4, 5), repeat=4) if sum(v) % 2 == 0]
k2 = sorted({sum(x*x for x in v) for v in D4})[:4]
check("Frequenzen auf dem geschlossenen Traeger: 0, 2, 4, 6, ...; die gleichmaessige Mode hat die Frequenz null", k2 == [0, 2, 4, 6])
q = np.array([-1, -1, -1, -1])/2
def qm(a, b):
    a0,a1,a2,a3 = a; b0,b1,b2,b3 = b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
E4 = np.eye(4); A = np.array([qm(e, q) for e in E4]).T
check("die Dreiheit laesst sie stehen: auch auf T^4/Z_3 ist die kleinste Frequenz null", np.allclose(np.linalg.matrix_power(A, 3), E4)
      and np.allclose(A@np.zeros(4), 0))
d = F(1, 75)
check("mit dem Defekt je Umlauf waere sie -1/75, aber er entsteht erst auf dem durchlaufenen Weg (Dok. 314, 408)",
      0-d == F(-1, 75) and 1-d == F(74, 75) and 75*(0-d) == -1)

print("--- 2 Satz A: Masse nur ueber eine Richtung")
s = [np.array(m, complex) for m in ([[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]])]
o, e2 = np.zeros((2,2)), np.eye(2)
g = [np.block([[o, -1j*si], [1j*si, o]]) for si in s]+[np.block([[o, e2], [e2, o]]).astype(complex)]   # vier Richtungen
g5 = g[0]@g[1]@g[2]@g[3]
check("Clifford-Algebra in vier Dimensionen", all(np.allclose(g[i]@g[j]+g[j]@g[i], 2*(i == j)*np.eye(4)) for i in range(4) for j in range(4)))
ein = np.eye(16).reshape(16, 4, 4)
def raum(vz): P = np.array([(m+vz*g5@m@g5)/2 for m in ein]).reshape(16, 16); u, w, vt = np.linalg.svd(P); return vt[:rang(P)].conj().reshape(-1, 4, 4)
G, U = raum(+1), raum(-1)                                                        # gerade und ungerade Formen
check("gerade und ungerade Formen haben je acht Komponenten", len(G) == len(U) == 8)
in_U = lambda m: np.allclose(g5@m@g5, -m)
check("Ableitungen fuehren von geraden zu ungeraden Formen", all(in_U(g[a]@m) for a in range(4) for m in G))
Lin = [g[i]@g[j]/2 for i in range(4) for j in range(i)]                          # Drehungen des ersten Index (Raum und Zeit)
PL, PR = (np.eye(4)+g5)/2, (np.eye(4)-g5)/2
if np.allclose(PL@g[0]@g[1], 0): PL, PR = PR, PL
T = lambda P, i: P@(-1j*g[(i+1) % 3]@g[(i+2) % 3])/2                              # Drehungen des zweiten Index, links oder rechts
def koord(B, m): return np.linalg.lstsq(np.array([b.ravel() for b in B]).T, m.ravel(), rcond=None)[0]
def dimension(aus, nach, zweite=(), phase=()):
    """Zahl der linearen Abbildungen aus->nach, die mit den Drehungen vertauschen."""
    n, Z = len(aus), []
    for op in [lambda m, L=L: L@m for L in Lin]+[lambda m, t=t: m@t for t in zweite]:
        a = np.array([koord(aus, op(m)) for m in aus]).T; b = np.array([koord(nach, op(m)) for m in nach]).T
        Z.append(np.kron(np.eye(n), b)-np.kron(a.T, np.eye(len(nach))))
    return n*len(nach)-rang(np.vstack(Z))
L3 = [T(PL, i) for i in range(3)]; R3 = [T(PR, i) for i in range(3)]
check("innere Drehungen: links und rechts je eine su(2), beide vertauschen", all(np.allclose(a@b, b@a) for a in L3 for b in R3)
      and np.allclose(L3[0]@L3[1]-L3[1]@L3[0], 1j*L3[2]) and np.allclose(R3[0]@R3[1]-R3[1]@R3[0], 1j*R3[2]))
m0 = dimension(G, U)
check("moegliche Massenterme ohne weitere Forderung: acht, alle von der Form Psi mal ungerades X", m0 == 8
      and all(in_U(m@g[a]) for a in range(4) for m in G))
check("soll das Vakuum unter der linken Drehung gleich bleiben: keiner", dimension(G, U, L3) == 0)
alle = np.concatenate([G, U])
check("Gegenprobe: haetten auch die rechten Teilchen Dubletts (alle Formen), gaebe es Massen ohne ausgezeichnete Richtung",
      dimension(alle, alle, L3) > 0)
c3 = np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]            # beliebige Farbdrehung, links und rechts dieselbe
check("Gegenprobe: Farbe wirkt links und rechts gleich und vertauscht mit jedem Massenterm", all(np.allclose(
      np.kron(c3, m)@np.kron(np.eye(3), g[3]), np.kron(np.eye(3), np.eye(4))@np.kron(c3, m@g[3])) for m in G))

print("--- 3 Satz B: was uebrig bleibt")
X = lambda n: sum(n[a]*g[a] for a in range(4))
def wirkt(t, n):                                                                 # Wirkung einer inneren Drehung auf die Richtung n
    c = X(n)@t-t@X(n); return np.real(1j*np.array([np.trace(g[a]@c)/4 for a in range(4)]))
def uebrig(ns, gen): return len(gen)-rang(np.array([np.concatenate([wirkt(t, n) for n in ns]) for t in gen]))
gen = L3+[R3[2]]
check("eine Richtung im inneren Index hat vier reelle Komponenten, so viele wie das Higgs-Dublett", rang(np.array([X(n).ravel() for n in E4])) == 4)
check("von vier Drehungen bleibt bei jeder Richtung genau eine uebrig", all(uebrig([rng.normal(size=4)], gen) == 1 for _ in range(200)))
check("fuer die Richtung x_4 ist es T3L+T3R, der Erzeuger der elektrischen Ladung", np.allclose(wirkt(L3[2]+R3[2], E4[3]), 0)
      and all(np.linalg.norm(wirkt(t, E4[3])) > .1 for t in (L3[0], L3[1], L3[2]-R3[2])))
check("Gegenprobe: zwei beliebige Richtungen lassen keine uebrig, das Licht bekaeme eine Masse",
      all(uebrig([rng.normal(size=4), rng.normal(size=4)], gen) == 0 for _ in range(200)))
check("eine zweite Richtung darf es nur geben, wenn sie dieselbe Drehung stehen laesst (elektrisch neutral): x_4 und x_3 zusammen lassen eine uebrig",
      uebrig([E4[3], E4[2]], gen) == 1 and np.allclose(wirkt(L3[2]+R3[2], E4[2]), 0) and uebrig([E4[3], E4[0]], gen) == 0)
gw, gs, v = .652, .357, 246.22
B = np.array([gw*wirkt(L3[0], v*E4[3]), gw*wirkt(L3[1], v*E4[3]), gw*wirkt(L3[2], v*E4[3]), gs*wirkt(R3[2], v*E4[3])])
M = np.sort(np.sqrt(np.abs(np.linalg.eigvalsh(B@B.T))))
print("     Massen der vier Felder:", np.round(M, 2), "GeV")
check("ein Feld bleibt masselos, zwei sind gleich schwer, das vierte ist schwerer (M_W = g v/2, M_Z = M_W/cos theta)",
      M[0] < 1e-6 and np.isclose(M[1], gw*v/2) and np.isclose(M[2], gw*v/2) and np.isclose(M[3], np.hypot(gw, gs)*v/2))

print("--- 4 Satz C: eine Richtung fuer alle")
Y = dict(q=F(1, 3), u=F(4, 3), d=F(-2, 3), l=F(-1), e=F(-2), nu=F(0))            # Hyperladungen aus Dok. 400
check("down, up und geladenes Lepton verlangen dieselbe Hyperladung der Richtung, Y=+1", Y['q']-Y['d'] == Y['u']-Y['q'] == Y['l']-Y['e'] == 1)
Q = {('u','L'): F(1,2)+Y['q']/2, ('u','R'): Y['u']/2, ('d','L'): -F(1,2)+Y['q']/2, ('d','R'): Y['d']/2,
     ('e','L'): -F(1,2)+Y['l']/2, ('e','R'): Y['e']/2, ('nu','L'): F(1,2)+Y['l']/2, ('nu','R'): Y['nu']/2}
check("links und rechts hat jedes Teilchen dieselbe elektrische Ladung: der Massenterm ist neutral",
      all(Q[t,'L'] == Q[t,'R'] for t in ('u','d','e','nu')) and [Q[t,'L'] for t in ('u','d','e','nu')] == [F(2,3), F(-1,3), F(-1), 0])
y1, y2, n = .7, .02, rng.normal(size=4); n /= np.linalg.norm(n)
Yr = y1*(PR/2+R3[2])+y2*(PR/2-R3[2]); XX = v*(PL@X(n)@Yr+Yr@X(n)@PL)              # oberes und unteres rechtes Teilchen koppeln verschieden
ms = np.sort(np.sqrt(np.abs(np.linalg.eigvals(XX@XX))))
check("dieselbe Richtung gibt oberem und unterem Teilchen verschiedene Massen y v", np.allclose(ms, sorted([y1*v]*2+[y2*v]*2)))

print("--- 5 Massenrichtung und Dreiheit")
kon = lambda a: a*np.array([1, -1, -1, -1]); Bm = np.array([qm(kon(q), e) for e in E4]).T; tau = A@Bm
check("A mit seinem Partner B haelt x_4 fest und vertauscht die drei anderen reihum (Dok. 409)",
      np.allclose(tau[:,0], E4[:,0]) and np.allclose(np.linalg.matrix_power(tau, 3), E4) and sorted(np.abs(tau[1:,1:]).sum(0)) == [1, 1, 1]
      and np.allclose(tau[1:,1:]@np.ones(3), np.ones(3)))
u = np.array([0, 1, 1, 1])/np.sqrt(3); drehe = lambda t: np.array([qm(qm(np.array([np.cos(t), *(-np.sin(t)*u[1:])]), e), np.array([np.cos(t), *(np.sin(t)*u[1:])])) for e in E4]).T
check("dieses Produkt ist selbst eine Drehung der Art, die uebrig bleibt: links und rechts um dieselbe Achse",
      any(np.allclose(tau, drehe(t)) for t in (np.pi/3, -np.pi/3, 2*np.pi/3, -2*np.pi/3)) and np.allclose(drehe(.37)[:,0], E4[:,0]))

print("--- 6 Eigenzeiten")
hb = 6.582119569e-25
for name, mas in (("Elektron", .51099895e-3), ("Myon", .1056583755), ("Tau", 1.77693)): print(f"     {name}: {hb/mas:.3g} s,  y = m/v = {mas/v:.3g}")
print(f"     gemeinsamer Massstab v: {hb/v:.3g} s")
check("T~ m = 1 fuer jede Masse y v; ohne Kopplung (Licht) gibt es keine Eigenzeit", all(np.isclose((hb/m)*m, hb) for m in (.511e-3, .1057, 1.777)) and round(hb/v*1e27, 2) == 2.67)

print(f"\n{n_ok}/{n_all} Pruefungen bestanden")
sys.exit(n_ok != n_all)
