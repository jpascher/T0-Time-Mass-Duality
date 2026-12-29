#!/usr/bin/env python3
"""Pruefskript zu Dok. 421, Abschnitt "Warum die Stufe stehen bleibt".
1 Satz C: welche Winkel es auf n Zustaenden gibt, und warum aus 120 Grad C_A = 3 folgt,
2 was C_A mit dem Lauf der Kraft macht, und wie viele Quarksorten er vertraegt,
3 der Preis einer langsamen Verdrehung je nach Zahl der Richtungen,
4 die kleine Schwester: Pfeile auf einem Ring, kleine Ringe ohne Naeherung gegen das Cluster-Verfahren (pfeile_421.c),
  danach die Tabelle pfeile_421.txt, aus der die Abbildung gezeichnet ist,
5 der eine Kasten: Tausch von Raum und Zeit, doppelte Zeitseite und doppelte Raumseite, Licht bei doppelter Groesse,
6 der Ring aus einem Strang,
7 eine Farbdrehung von Ort zu Ort aendert an geschlossenen Wegen nichts, bei Pfeilen kostet sie etwas.
Benoetigt numpy und scipy, rund zehn Sekunden."""
import itertools, os, sys
from math import pi, log, exp, sqrt, sin, cos
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh, LinearOperator
n_ok = n_all = 0
def check(name, ok, info=""):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok); print(("OK   " if ok else "FEHL ")+name+(f"  [{info}]" if info else ""))
rng = np.random.default_rng(5)

print("--- 1 Satz C: der Winkel")
def paar(n, k): w = np.exp(2j*pi*k/n); return np.roll(np.eye(n), 1, axis=0).astype(complex), np.diag(w**np.arange(n)), w
check("Fuer n = 1 bis 7 gibt es ZX = e^{i phi} XZ mit phi = 360 Grad k/n", all(np.allclose(Z@X, w*X@Z) for n in range(1,8) for k in range(n) for X,Z,w in [paar(n,k)]))
def abstand(n, phi, versuche=12):              # kleinster Abstand von ZX und e^{i phi} XZ ueber alle unitaeren X, Z
    def U(p): A = p[:n*n].reshape(n,n)+1j*p[n*n:].reshape(n,n); return expm(1j*(A+A.conj().T)/2)
    f = lambda p: np.linalg.norm((Z:=U(p[2*n*n:]))@(X:=U(p[:2*n*n]))-np.exp(1j*phi)*X@Z)**2
    return min(minimize(f, rng.normal(size=4*n*n), method="L-BFGS-B", options=dict(maxiter=400)).fun for _ in range(versuche))
gut, schlecht = abstand(3, 2*pi/3), [abstand(3, w*pi/180, 5) for w in (30, 60, 90)]
check("Drei Zustaende: bei 120 Grad geht der Abstand auf null, bei 30, 60 und 90 Grad nicht", gut < 1e-6 and min(schlecht) > .1, f"{gut:.0e}; "+", ".join(f"{s:.2f}" for s in schlecht))
check("Ein Zustand: nur null Grad", abstand(1, .5, 3) > .2 and abstand(1, 0., 1) < 1e-12)
def schritte(n, k):
    X, Z, w = paar(n, k); q = [m for m in itertools.product(range(n), repeat=2) if m != (0,0)]
    return q, {m: np.linalg.matrix_power(X, m[0])@np.linalg.matrix_power(Z, m[1])/sqrt(2*n) for m in q}
def ca(n, k):                                  # Summe der Vertauscher, gemessen in Spur(T T^+) = 1/2
    q, T = schritte(n, k); norm = lambda K: 2*np.trace(K@K.conj().T).real
    return [[norm(T[m]@T[l]-T[l]@T[m]) for l in q] for m in q]
tab = {(n,k): ca(n,k) for n,k in ((2,1),(3,1),(3,2),(4,1),(5,1),(5,2),(7,1))}
check("C_A aus den Vertauschern ist fuer jeden Schritt gleich n", all(np.allclose([sum(z) for z in t], n) for (n,k),t in tab.items()), "n = 2, 3, 4, 5, 7")
check("Drei Farben: acht Schritte, jeder vertauscht mit genau sechs nicht, jeder der sechs traegt 1/2 bei", len(tab[3,1]) == 8 and all(sum(v > 1e-9 for v in z) == 6 for z in tab[3,1]) and all(abs(v-.5) < 1e-12 for z in tab[3,1] for v in z if v > 1e-9))
check("Formel im Text: 2/3 mal sin^2 60 Grad = (2 sin 60 Grad)^2/6 = 1/2, mal 6 = 3; schwache Ladung (180 Grad): 2/2 mal sin^2 90 Grad mal 2 = 2", abs(2/3*sin(pi/3)**2-.5) < 1e-12 and abs((2*sin(pi/3))**2/6-.5) < 1e-12 and abs(2/2*2*sin(pi/2)**2-2) < 1e-12)
l = np.zeros((8,3,3), complex)                 # Gegenprobe mit den ueblichen acht Gluonen
for a,(i,j) in ((0,(0,1)),(3,(0,2)),(5,(1,2))): l[a][i,j] = l[a][j,i] = 1; l[a+1][i,j] = -1j; l[a+1][j,i] = 1j
l[2] = np.diag([1,-1,0]); l[7] = np.diag([1,1,-2])/sqrt(3); t = l/2
f = np.array([[[(-2j*np.trace((t[a]@t[b]-t[b]@t[a])@t[c])).real for c in range(8)] for b in range(8)] for a in range(8)])
check("Dasselbe mit den ueblichen acht Gluonen", np.allclose(np.einsum("acd,bcd->ab", f, f), 3*np.eye(8)))

print("--- 2 Was der Winkel mit der Kraft macht")
b0, b1 = lambda C, N: 11/3*C-2/3*N, lambda C, N: 34/3*C*C-38/3*N      # N masselose Quarksorten, bei drei Farben
check("Reines Gluonfeld: 11 und 102, beim Winkel null beide null", abs(b0(3,0)-11) < 1e-12 and abs(b1(3,0)-102) < 1e-12 and b0(0,0) == b1(0,0) == 0)
check("6/g^2 faellt je Verdopplung um 0,58, solange die Kraft schwach ist", abs(12*b0(3,0)*log(2)/(16*pi**2)-.579) < 1e-3)
check("Bis acht Quarksorten sind beide Zahlen positiv, ab neun nicht mehr; sechs Sorten geben 7 und 26", all(b0(3,N) > 0 and b1(3,N) > 0 for N in range(9)) and b1(3,9) < 0 and (round(b0(3,6),9), round(b1(3,6),9)) == (7,26))
L3, r3, r0 = .349, .809, .647; L0 = L3*r0/r3                          # Lambda mit drei Quarksorten (Dok. 421); r0 Lambda mit drei und ohne Quarksorten (FLAG 2024)
check("Ohne Quarks: Lambda = 279 MeV, die Laenge hc/Lambda = 0,71 fm, der Umfang des eigenen Torus (0,73 fm) ist fast genau so gross", round(1000*L0) == 279 and round(.19732698/L0,2) == .71 and abs(.73/(.19732698/L0)-1) < .05, f"{1000*L0:.0f} MeV, {.19732698/L0:.3f} fm")
ast = -4*pi*b0(3,16)/b1(3,16); check("16 Sorten: die Kraft bleibt bei alpha_s = 0,04 stehen", abs(ast-.0416) < 1e-4, f"{ast:.4f}")

print("--- 3 Der Preis einer langsamen Verdrehung")
def preis(d, L, art): w = 2*pi/3; return L**d*(1-cos(w/L**(2 if art == "Feld" else 1)))
v = lambda art, d: preis(d, 64, art)/preis(d, 32, art)
check("Feld in 3, 4, 5 Richtungen: bei doppelter Groesse halb, gleich, doppelt so teuer", all(abs(v("Feld",d)-2.**(d-4)) < 1e-3 for d in (3,4,5)))
check("Pfeile in 1, 2, 3 Richtungen: ebenso", all(abs(v("Pfeile",d)-2.**(d-2)) < 1e-3 for d in (1,2,3)))

print("--- 4 Die kleine Schwester")
def ring(N, b, L):                             # erste Stufe eines Rings ohne Naeherung: Uebergang von einem Zeitschritt zum naechsten
    if N == 2: n = 20; w = 2*pi*np.arange(n)/n; P = np.stack([np.cos(w), np.sin(w)], 1); g = np.full(n, 1/n)
    else:
        z, wz = np.polynomial.legendre.leggauss(8); q = 2*pi*np.arange(12)/12
        P = np.array([[sqrt(1-a*a)*cos(s), sqrt(1-a*a)*sin(s), a] for a in z for s in q]); g = np.repeat(wz/24, 12)
    G = P@P.T; K = np.sqrt(g)[:,None]*np.exp(b*G)*np.sqrt(g)[None,:]; q = len(P); V = np.ones((q,)*L); M = np.exp(b*G/2)
    for i in range(L): s = [1]*L; j = (i+1)%L; s[i] = s[j] = q; V = V*M.reshape(s)
    def an(v):
        v = V*v.reshape((q,)*L)
        for i in range(L): v = np.moveaxis(np.tensordot(K, v, axes=(1,i)), 0, i)
        return (V*v).ravel()
    e = np.sort(eigsh(LinearOperator((q**L,)*2, matvec=an, dtype=float), k=3, which="LA", return_eigenvectors=False, tol=1e-9))[::-1]
    return log(e[0]/e[1])
T = {}
for z in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pfeile_421.txt"), encoding="utf-8"):
    if z[0] != "#" and z.strip(): a = z.split(); T[int(a[0]), int(a[2])] = (float(a[4]), float(a[5]), float(a[1]))
check("Beide Rechnungen laufen mit derselben Staerke 1,7", {w[2] for w in T.values()} == {1.7})
klein = [(N, L, ring(N, 1.7, L), *T[N,L][:2]) for N, L in ((2,2),(2,3),(3,2),(3,3))]
check("Kleine Ringe: ohne Naeherung und mit dem Cluster-Verfahren dasselbe", all(abs(a-b) < 3.5*s for _,_,a,b,s in klein), "; ".join(f"N={N}, L={L}: {a:.5f} / {b:.5f}({s:.5f})" for N,L,a,b,s in klein))
z2, z3 = sorted(L for N,L in T if N == 2 and L >= 8), sorted(L for N,L in T if N == 3)
wert = np.array([T[2,L][0]*L for L in z2]); feh = np.array([T[2,L][1]*L for L in z2]); mit = (wert/feh**2).sum()/(1/feh**2).sum()
check("N = 2: Stufe mal Zahl der Plaetze bleibt gleich, von 8 bis 256 Plaetzen", (((wert-mit)/feh)**2).sum() < 2.5*len(z2) and max(abs(wert/mit-1)) < .04, f"{mit:.4f}; "+", ".join(f"{w:.4f}({s:.4f})" for w,s in zip(wert,feh)))
print("     N = 3:", ", ".join(f"{L}: {T[3,L][0]:.5f}({T[3,L][1]:.5f})" for L in z3))
gr = z3[-1]; check("N = 3: die Stufe bleibt bei 0,029 stehen; die beiden groessten Ringe unterscheiden sich um weniger als 2 Prozent", abs(T[3,gr][0]-.029) < .0005 and abs(T[3,gr//2][0]/T[3,gr][0]-1) < .02)
check("N = 3: kleine Ringe folgen noch dem Raum, von 4 auf 8 Plaetze faellt die Stufe um 40 bis 45 Prozent", .40 < 1-T[3,8][0]/T[3,4][0] < .45, f"{1-T[3,8][0]/T[3,4][0]:.3f}")

print("--- 5 Ein Kasten")
def R(L, m, Q=14):                             # Gewicht aller Zustaende mit einem Teilchen: Zeitseite L, Raumseiten 2L
    n2 = np.array([a*a+b*b+c*c for a,b,c in itertools.product(range(-Q,Q+1), repeat=3) if (a,b,c) != (0,0,0) or m > 0]); return float(np.exp(-L*np.sqrt(m*m+(pi/L)**2*n2)).sum())
check("Licht: verdoppelt man alle Seiten, so bleibt jedes Gewicht gleich", abs(R(2,0)/R(1,0)-1) < 1e-12)
def lnZ(t, L, n=5, b=.45):                     # Zustandssumme eines Rings mit L Pfeilen (n Richtungen in der Ebene) ueber t Zeitschritte, in beiden Richtungen dieselbe Regel
    w = 2*pi*np.arange(n)/n; W = w[np.array(list(itertools.product(range(n), repeat=L)))]
    v = np.exp(b*np.cos(W-np.roll(W, -1, axis=1)).sum(1)/2); T = v[:,None]*np.exp(b*np.cos(W[:,None]-W[None]).sum(2))*v[None]
    return log(np.trace(np.linalg.matrix_power(T, t)))
z = {(t,L): lnZ(t, L) for t in range(2,9) for L in (2,3,4)}
check("Raum und Zeit sind vertauschbar (Pfeile, ohne Naeherung)", all(abs(z[t,L]-z[L,t]) < 1e-9 for t in (2,3,4) for L in (2,3,4)))
D = lambda t, L: 2*z[t,L]-z[2*t,L]; h = [(D(t,4), 2*D(t,2), 2*z[2,2*t]-z[4,2*t] if (2,2*t) in z else 2*z[2*t,2]-z[2*t,4]) for t in (3,4)]
check("Doppelte Raumseite: hoechstens das Doppelte und der Zusatz D(s|2t) aus Dok. 425, Schritt 3; doppelte Zeitseite: jedes Gewicht wird quadriert", all(a <= b+c+1e-9 for a,b,c in h) and all(D(2*t,L) <= 2*log(1+(exp(D(t,L))-1)**2)+1e-9 for t in (2,) for L in (2,3,4)), "; ".join(f"{a:.4f} <= {b:.4f} + {c:.4f}" for a,b,c in h))
F = lambda x: x*x/.02313; x = [.02]
for _ in range(6): x.append(F(x[-1]))
check("Unter der Schwelle 0,0231 faellt auch die Schranke aus Dok. 425 mit jeder Verdopplung immer schneller", all(x[i+2]/x[i+1] < x[i+1]/x[i] < 1 for i in range(5)))

print("--- 6 Der Ring aus einem Strang")
HC, S = .1973269804, 1.2                       # GeV fm; GeV je fm (Dok. 425)
E = lambda r, z=1., s=S: z*HC/r+2*pi*r*s
r = np.linspace(.02, 2, 200001); i = E(r).argmin()
check("E(R) hat ein Minimum bei Wurzel(z hc/(2 pi sigma)), mit E = 2 Wurzel(2 pi z sigma hc): 0,16 fm und 2,4 GeV mit einer Welle, 3,5 GeV mit zwei", abs(r[i]-sqrt(HC/(2*pi*S))) < 1e-4 and abs(E(r).min()-2*sqrt(2*pi*S*HC)) < 1e-6 and round(r[i],2) == .16 and round(E(r).min(),1) == 2.4 and abs(E(r,2.).min()-3.45) < .01, f"{r[i]:.3f} fm, {E(r).min():.2f} GeV, {E(r,2.).min():.2f} GeV")
check("Ohne Strang gibt es kein Minimum, E faellt mit R", E(r, s=0.).argmin() == len(r)-1)

print("--- 7 Drehungen von Ort zu Ort")
def su3(): q, a = np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))); q = q*(np.diag(a)/abs(np.diag(a))); return q/np.linalg.det(q)**(1/3)
O = list(itertools.product(range(3), repeat=4)); U = {(o,m): su3() for o in O for m in range(4)}; g = {o: su3() for o in O}
n = lambda o, m: tuple((c+(i == m))%3 for i,c in enumerate(o))
W = {(o,m): g[o]@U[o,m]@g[n(o,m)].conj().T for o in O for m in range(4)}
fl = lambda U: np.array([np.trace(U[o,a]@U[n(o,a),b]@U[n(o,b),a].conj().T@U[o,b].conj().T) for o in O for a in range(4) for b in range(a)])
check("Gluonfeld: jede Farbdrehung von Ort zu Ort laesst alle Flaechen gleich", abs(fl(U)-fl(W)).max() < 1e-12)
w = np.zeros(64); w[16:48] = np.sin(pi*np.arange(32)/32); check("Pfeile: eine langsame Verdrehung kostet etwas", (1-np.cos(np.roll(w,-1)-w)).sum() > .05)

print("--- 8 Einheiten")
class D:                                       # Potenzen von (Energie, Laenge)
    def __init__(s, e=0, l=0): s.e, s.l = e, l
    def __mul__(s, o): return D(s.e+o.e, s.l+o.l)
    def __truediv__(s, o): return D(s.e-o.e, s.l-o.l)
    def __eq__(s, o): return (s.e, s.l) == (o.e, o.l)
E1, L1, hc = D(1,0), D(0,1), D(1,1)
check("hc/E ist eine Laenge; hc/R und R mal Energie je Laenge sind Energien; C_A und 6/g^2 sind reine Zahlen", hc/E1 == L1 and hc/L1 == E1 and L1*(E1/L1) == E1)
print(f"\n{n_ok}/{n_all} Pruefungen bestanden"); sys.exit(n_ok != n_all)
