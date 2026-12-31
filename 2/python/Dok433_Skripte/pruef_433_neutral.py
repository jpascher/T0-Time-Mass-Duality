# pruef_433_neutral.py -- Dok. 433, Satz 6: was ein neutrales Feld zwischen den drei Lagen kann.
# Nur numpy; braucht ../Dok432_Skripte/lib_torus_feld.py. Punkte in Sechsteln, n = 6 x in Gitterkoordinaten.
import sys, os, itertools, math, cmath
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Dok432_Skripte"))
from lib_torus_feld import Al, Tl, Bm, form
ok = n_ = 0
def chk(name, cond, info=""):
    global ok, n_
    n_ += 1; ok += bool(cond); print(("  ok   " if cond else "  FEHLER ")+name+(f"   [{info}]" if info != "" else ""))
I4 = np.eye(4, dtype=int); F = form(-1, (3, 1, 1)); Hl = Tl
key = lambda n, N=6: tuple(int(x) % N for x in n)
T3 = [np.array(v) for v in itertools.product(range(3), repeat=4)]; T6 = [np.array(v) for v in itertools.product(range(6), repeat=4)]
fixA = [v for v in T3 if not ((Al-I4)@v % 3).any()]
p3 = [v for v in fixA if v.any() and not ((Hl-I4)@v % 3).any()][0]; q3 = [v for v in fixA if v.any() and not (Hl@v % 3).any()][0]
G = np.array(Bm).T@np.array(Bm)
if abs(np.linalg.det(G)-4) > 1e-6: G = np.array(Bm)@np.array(Bm).T
B = np.linalg.cholesky(G).T; Fe = np.linalg.inv(B).T@F@np.linalg.inv(B); w, V = np.linalg.eigh(Fe.T@Fe)
S = B.T@(V@np.diag(np.sqrt(w))@V.T)@B
chk("A1 Feldstaerken 0,396 und 1,262; die Dichte der Zustaende achtet die Dreiheit", np.allclose(np.sqrt(w), [.39614]*2+[1.26217]*2, atol=1e-4) and np.allclose(Al.T@S@Al, S))
def a0(sg, l): return (sum(sg[i]*l[i] for i in range(4))+sum(l[i]*l[j]*F[i, j] for i in range(4) for j in range(i))) % 2
sg0, = [sg for sg in itertools.product(range(2), repeat=4) if all(a0(sg, Al[:, i]) == a0(sg, I4[i]) for i in range(4))]
L = np.array([l for l in itertools.product(range(-7, 8), repeat=4) if np.array(l)@S@np.array(l) < 16])
c = np.array([(-1)**a0(sg0, l) for l in L])*np.exp(-math.pi/2*np.einsum('ij,jk,ik->i', L, S, L)); LF = L@F
rho = lambda x: float(c@np.cos(2*math.pi*(LF@np.asarray(x, float))))
rng = np.random.default_rng(0)
chk("A2 die Dichte ist nirgends negativ, im Mittel 1", min(rho(rng.random(4)) for _ in range(3000)) > -1e-9 and abs(np.mean([rho(rng.random(4)) for _ in range(4000)])-1) < .05)
tr = []
for v in T3:
    if key((Al-I4)@v, 3) in (key(p3, 3), key(2*p3, 3)):
        o = [2*v, 2*Al@v, 2*Al@Al@v]
        if not any({key(a) for a in o} == {key(a) for a in t} for t in tr): tr.append(o)
chk("B1 sechs Dreiergruppen in Dritteln", len(tr) == 6)
R = np.array(list(itertools.product(range(3), repeat=4))); ph = np.bincount((R@F@p3) % 3, minlength=3)
chk("B2 der Umlauf l gibt zwei um p versetzten Lagen die Phasen w^(3E(l,p)); alle drei kommen gleich oft vor, die Mittelung laesst nur die Lagen selbst uebrig", list(ph) == [27, 27, 27], list(ph))
zahl = []; dicht = set(); farb = set(); dritt = True
for t in tr:
    pl = []
    for n in T6:
        r = [rho((n-z)/6) for z in t]
        if sum(x > 1e-8 for x in r) == 1:
            pl.append(int(np.argmax(r))); dicht.add(round(max(r), 4)); dritt &= not (3*n % 6).any()
            f = sorted((sum(rho((n+2*m*q3-z)/6) for m in range(3))/3 for z in t), reverse=True); farb.add(tuple(round(x, 4) for x in f))
    zahl.append(sorted(pl))
chk("C1 je Dreiergruppe sechs Punkte unter den Sechsteln, zwei je Lage, an denen nur EIN Zustand lebt; alle sind Drittelpunkte", all(z == [0, 0, 1, 1, 2, 2] for z in zahl) and dritt, f"Dichte {dicht}")
chk("C2 ueber die drei Farblagen gemittelt: eine Lage 1,947, die beiden anderen je 0,584", farb == {(1.9473, .5842, .5842)}, farb)
Gi = np.linalg.inv(G); K = [np.array(k) for k in itertools.product(range(-3, 4), repeat=4)]; k0 = F@p3/3
per = min(k@Gi@k for k in K if k.any()); ged = [(k+k0)@Gi@(k+k0) for k in K]
chk("D1 kleinstes Impulsquadrat: 1 fuer ein periodisches, 1/3 fuer ein um 120 Grad gedrehtes Feld (drei Schwingungen)", abs(per-1) < 1e-9 and abs(min(ged)-1/3) < 1e-9 and sum(abs(g-min(ged)) < 1e-9 for g in ged) == 3)
# D2: zwei gleich starke Quellen, Ausbreitung 1/k^2, Ueberlappung mit den Zustaenden, Farbe gemittelt
E = lambda x, y: x@F@y
z = [(tr[0][0] if key(Hl@tr[0][0]) == key(tr[0][0]) else [t for t in tr if key(Hl@t[0]) == key(t[0])][0][0])/6+j*p3/3 for j in range(3)]
RR = np.array(list(itertools.product(range(-6, 7), repeat=4))); T = {}
for j in range(3):
    for i in range(3):
        lam = (z[j]-z[i])+RR; m = np.einsum('ij,jk,ik->i', lam, S, lam) < 12; lam = lam[m]; k = lam@F; k2 = np.einsum('ij,jk,ik->i', k, Gi, k)
        a = np.array([cmath.exp(1j*math.pi*(E(x, z[i])-E(z[j], x+z[i])))*(-1)**a0(sg0, l) for x, l in zip(lam, RR[m])]); g = k2 > 1e-9
        T[j, i] = (k[g], a[g]*np.exp(-math.pi/2*np.einsum('ij,jk,ik->i', lam[g], S, lam[g]))/k2[g]*(1+2*np.cos(2*math.pi*(k[g]@q3)/3))/3)
As = []; Ps = []
for n in T6:
    X = np.array([[(T[j, i][1]*np.exp(-2j*math.pi*(T[j, i][0]@n)/6)).sum() for i in range(3)] for j in range(3)])
    d = np.diag(X).real; o = abs(np.array([X[1, 2], X[2, 0], X[0, 1]]))
    for a in range(3):
        b, e = (a+1) % 3, (a+2) % 3
        if abs(d[b]-d[e]) < 1e-8 and abs(d[a]-d[b]) > 1e-6: As.append(d[a]-d[b])
        if abs(o[b]-o[e]) < 1e-8 and abs(o[a]-o[b]) > 1e-6: Ps.append((abs(o[a]-o[b]), o[a]+o[b]))
Ap = [a for a in As if a > 0]; r1 = 2*max(x[0] for x in Ps)/min(Ap); r2 = 2*max(x[1] for x in Ps)/min(Ap)
chk("D2 gleich starke Quellen geben mit Farbe hoechstens B/A = 1,1 (Verbindungen gleichen Vorzeichens) oder 5,3 (verschiedenen); noetig sind 7,7 +- 0,2", abs(r1-1.12) < .02 and abs(r2-5.29) < .02, f"{r1:.2f}; {r2:.2f}")
print(f"\nErgebnis: {ok}/{n_}")
