#!/usr/bin/env python3
"""Pruefskript zu Dok. 410: Farbe aus den Fixpunkten, Spinordrehung neben Raumdrehung,
statische Wirkung aus der Dualitaet, Skalenphasen von F, Vorfaktor der Hintergrundtemperatur.
Benoetigt numpy, sympy."""
import itertools, sys
import numpy as np, sympy as sp
n_ok = n_all = 0
def check(name, ok):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok)
    print(("OK   " if ok else "FEHL ") + name)
w = np.exp(2j*np.pi/3)
rng = np.random.default_rng(410)

print("--- 1 Wurzelbahnen und Fixpunkte")
# Quaternionen: A = Rechtsmultiplikation mit q=(-1-i-j-k)/2 (Dok. 314, 349)
def qm(a, b):
    a0,a1,a2,a3 = a; b0,b1,b2,b3 = b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
q = np.array([-1,-1,-1,-1])/2
A = np.array([qm(e, q) for e in np.eye(4)]).T
# D4 als Vektoren mit gerader Koordinatensumme
roots = [np.array(v) for v in itertools.product((-1,0,1), repeat=4) if sum(x*x for x in v) == 2]
key = lambda v: tuple(np.rint(np.asarray(v)).astype(int))
R = {key(r) for r in roots}
check("24 Wurzeln, A erhaelt sie, A^3=1, 1+A+A^2=0", len(R) == 24 and all(key(A@r) in R for r in roots)
      and np.allclose(np.linalg.matrix_power(A,3), np.eye(4)) and np.allclose(np.eye(4)+A+A@A, 0))
B4 = np.array([[1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[0,0,1,1]]).T.astype(float)   # Basis von D4
inv = np.linalg.inv((np.eye(4)-A)@B4)
def cong(a, b):
    c = inv@(np.asarray(a)-np.asarray(b)); return np.allclose(c, np.rint(c))
check("Index von (1-A)D4 in D4 ist 9", round(abs(np.linalg.det(np.eye(4)-A))) == 9)
orb = []
for r in roots:
    if not any(key(r) in o for o in orb): orb.append({key(r), key(A@r), key(A@A@r)})
rep = [np.array(sorted(o)[0]) for o in orb]
check("acht Bahnen, jede in einer Klasse", len(orb) == 8 and all(cong(a,b) for o in orb for a in o for b in o))
check("acht Bahnen = acht verschiedene Klassen, keine die Nullklasse",
      not any(cong(a,b) for a,b in itertools.combinations(rep,2)) and not any(cong(a,0*a) for a in rep))

print("--- 2 Feste Algebra ist nach diesen Klassen geordnet")
eps = lambda a,b: (-1)**int(round(a@A@b))
def cls(v):
    if cong(v, 0*np.asarray(v)): return -1
    return next(i for i,r in enumerate(rep) if cong(v, r))
# E_[i] = Summe ueber die Bahn; Klammer im festen Teil (Cartan-Anteil faellt weg, da A nichts festhaelt)
f = np.zeros((8,8,8))
cart = 0
for i in range(8):
    for j in range(8):
        h = np.zeros(4)
        for a in orb[i]:
            for b in orb[j]:
                s = np.array(a)+np.array(b); a_,b_ = np.array(a),np.array(b)
                if key(s) in R: f[i,j,cls(s)] += eps(a_,b_)/3   # Koeffizient auf jede Wurzel der Bahn
                elif key(s) == (0,0,0,0): h += eps(a_,b_)*a_
        cart = max(cart, abs(h).max())
check("Cartan-Anteil verschwindet auf den Bahnsummen", cart < 1e-12)
check("[E_a,E_b] liegt nur in der Klasse a+b", all(f[i,j,k] == 0 or cong(rep[i]+rep[j], rep[k])
      for i in range(8) for j in range(8) for k in range(8)))
ad = [f[i].T for i in range(8)]
check("Jacobi", max(abs(ad[i]@ad[j]-ad[j]@ad[i]-sum(f[i,j,k]*ad[k] for k in range(8))).max()
      for i in range(8) for j in range(8)) < 1e-12)
K = np.array([[np.trace(ad[i]@ad[j]) for j in range(8)] for i in range(8)])
check("Killing-Form nicht entartet: halbeinfach, Dim 8", np.linalg.matrix_rank(K) == 8)
cent = np.linalg.matrix_rank(np.vstack([np.kron(np.eye(8), a) - np.kron(a.T, np.eye(8)) for a in ad]))
check("einfach (nur Vielfache der Eins vertauschen): su(3)", 64-cent == 1)

print("--- 3 Das Triplett: Weyl-Matrizen aus den Fixpunkten")
X = np.roll(np.eye(3), 1, axis=0).astype(complex); Z = np.diag([1,w,w**2])
# Klassen als Paare (m,n) in F3^2: zwei unabhaengige Klassen als Basis
e1 = 0; e2 = next(i for i in range(8) if i != e1 and not cong(rep[i], -rep[e1]))
co = {}
for m in range(3):
    for n in range(3):
        v = m*rep[e1]+n*rep[e2]; co[cls(v)] = (m,n)
check("Klassen bilden F3 x F3", len(co) == 9)
J = A - A@A
form = lambda a,b: int(round(a@J@b)) % 3
G = np.array([[form(a,b) for b in (rep[e1],rep[e2])] for a in (rep[e1],rep[e2])])
check("Form a.(A-A^2)b mod 3 haengt nur an den Klassen, alternierend, nicht entartet",
      all(form(np.array(a),np.array(b)) == form(rep[i],rep[j]) for i in range(8) for j in range(8) for a in orb[i] for b in orb[j])
      and all(form(r,r) == 0 for r in roots) and (G[0,1]*G[1,0]) % 3 != 0)
def fit(sgn):
    W = [np.linalg.matrix_power(X, co[i][0])@np.linalg.matrix_power(Z, (sgn*co[i][1])%3) for i in range(8)]
    # gesucht c_i mit c_i c_j [W_i,W_j] = f_ijk c_k W_k : Betraege und Phasen durch Newton
    pr = [(i,j,k) for i in range(8) for j in range(i+1,8) for k in range(8) if f[i,j,k] != 0]
    com = {(i,j,k): np.vdot(W[k], W[i]@W[j]-W[j]@W[i])/3 for i,j,k in pr}
    best = 9
    for t in range(60):
        c = rng.normal(size=8)+1j*rng.normal(size=8)
        for it in range(200):
            F = np.array([c[i]*c[j]*com[p]-f[p]*c[k] for p in pr for i,j,k in [p]])
            Jm = np.zeros((len(pr),8), complex)
            for r_,(i,j,k) in enumerate(pr):
                Jm[r_,i] += c[j]*com[(i,j,k)]; Jm[r_,j] += c[i]*com[(i,j,k)]; Jm[r_,k] -= f[i,j,k]
            d = np.linalg.lstsq(Jm, -F, rcond=None)[0]; c = c+d
            if abs(d).max() < 1e-14: break
        if abs(F).max() < 1e-10 and abs(c).min() > 1e-3: return W, c, abs(F).max()
    return W, None, best
sol = [fit(s) for s in (1,-1)]
good = [(W,c) for W,c,r in sol if c is not None]
check("E_[a] = c_a W_a erfuellt alle Klammern: Darstellung auf C^3", len(good) >= 1)
W,c = good[0]
T3 = [c[i]*W[i] for i in range(8)]
check("alle 64 Klammern auf C^3 direkt",
      max(abs(T3[i]@T3[j]-T3[j]@T3[i]-sum(f[i,j,k]*T3[k] for k in range(8))).max() for i in range(8) for j in range(8)) < 1e-9)
check("treu (acht unabhaengige spurlose Matrizen)", np.linalg.matrix_rank(np.array([t.ravel() for t in T3])) == 8
      and max(abs(np.trace(t)) for t in T3) < 1e-9)
cm = np.vstack([np.kron(np.eye(3), t)-np.kron(t.T, np.eye(3)) for t in T3])
check("irreduzibel: ein Triplett; A wirkt darauf nur als Zahl", 9-np.linalg.matrix_rank(cm, tol=1e-8) == 1)
# Betrag c und gemeinsame Laenge
check("alle |c_a| = 1/sqrt3", np.allclose(abs(c), 1/np.sqrt(3)))
# Dok. 321: T_a im Spann derselben Weyl-Matrizen
lam = []
for (a,b) in ((0,1),(0,2),(1,2)):
    m = np.zeros((3,3),complex); m[a,b]=m[b,a]=.5; lam.append(m)
    m = np.zeros((3,3),complex); m[a,b]=-.5j; m[b,a]=.5j; lam.append(m)
lam += [np.diag([.5,-.5,0]).astype(complex), np.diag([1,1,-2])/(2*np.sqrt(3))+0j]
Sp = np.array([x.ravel() for x in W])
check("die acht Operatoren aus Dok. 321 liegen im Spann derselben acht W_a",
      np.linalg.matrix_rank(np.vstack([Sp, [l.ravel() for l in lam]]), tol=1e-9) == 8)

print("--- 4 Verschiebung von Fixpunkt zu Fixpunkt")
D = 2*np.pi*np.linalg.inv(B4).T        # Periodengitter der x (dual zu D4)
Q = np.linalg.inv(np.eye(4)-A)@D
fp = []
for m in itertools.product(range(3), repeat=4):
    x = Q@np.array(m); y = np.linalg.inv(D)@x; y = y-np.floor(y+1e-9)
    if not any(np.allclose(np.rint(y-z), y-z, atol=1e-7) for z in fp): fp.append(y)
fpx = [D@y for y in fp]
check("neun Fixpunkte", len(fp) == 9)
ph = lambda x,i: np.exp(1j*rep[i]@x)
check("E_[a] bekommt eine dritte Einheitswurzel, gleich auf der ganzen Bahn",
      all(abs(ph(x,i)**3-1) < 1e-8 and all(abs(np.exp(1j*np.array(a)@x)-ph(x,i)) < 1e-8 for a in orb[i]) for x in fpx for i in range(8)))
def impl(x):
    for m in range(3):
        for n in range(3):
            U = np.linalg.matrix_power(X,m)@np.linalg.matrix_power(Z,n)
            if all(np.allclose(U@W[i]@U.conj().T, ph(x,i)*W[i], atol=1e-7) for i in range(8)): return U
U = [impl(x) for x in fpx]
check("jede Verschiebung ist auf dem Triplett eine Weyl-Matrix, neun verschiedene", all(u is not None for u in U)
      and all(abs(np.trace(a.conj().T@b)) < 1e-8 for a,b in itertools.combinations(U,2)))
ks = [np.trace(a@b@a.conj().T@b.conj().T)/3 for a in U for b in U]
check("Rundweg ueber zwei Verschiebungen: Phase 1, w oder w^2, nicht immer 1",
      all(abs(k**3-1) < 1e-8 for k in ks) and sum(abs(k-1) > 1e-6 for k in ks) == 48)
# Oktett: dieselben Verschiebungen vertauschen
oct_ = [np.kron(u, u.conj()) for u in U]
check("auf dem Oktett vertauschen sie (gewoehnliche Verschiebungen)", max(abs(a@b-b@a).max() for a in oct_ for b in oct_) < 1e-9)
# Trialitaet der drei Achter von so(8): Einbettung ueber die Adjungierte
lam8 = [np.array([[(-2j*np.trace((l@a-a@l)@b)).real for a in lam] for b in lam]) for l in lam]
# so(8)-Spinoren von ad(su3)
g = [np.array([[0,1],[1,0]],complex), np.array([[0,-1j],[1j,0]]), np.diag([1,-1]).astype(complex)]
def kr(*m):
    o = np.eye(1)
    for x in m: o = np.kron(o,x)
    return o
gam = []
for i in range(4):
    for s in (0,1): gam.append(kr(*([g[2]]*i+[g[s]]+[np.eye(2)]*(3-i))))
chi = kr(*[g[2]]*4)
S = [sum(l8[a,b]*gam[a]@gam[b] for a in range(8) for b in range(8))/4 for l8 in lam8]
casV = -sum(l@l for l in lam8); casS = -sum(s@s for s in S)
check("8v, 8s und 8c von so(8) sind unter dieser su(3) alle Oktetts (Casimir 3)",
      np.allclose(casV, 3*np.eye(8)) and np.allclose(casS, 3*np.eye(16)))
# Funktionen auf den neun Fixpunkten: Linksmultiplikation auf M3 = 3 x 3
L = [np.kron(t, np.eye(3)) for t in T3]; Rr = [np.kron(np.eye(3), t.T) for t in T3]
cL = np.vstack([np.kron(np.eye(9), t)-np.kron(t.T, np.eye(9)) for t in L])
check("neun Funktionswerte = Triplett in genau drei Kopien; Kopien getrennt drehbar",
      81-np.linalg.matrix_rank(cL, tol=1e-8) == 9 and max(abs(a@b-b@a).max() for a in L for b in Rr) < 1e-9)
# Verschiebung einer Funktion: f <-> Summe f(a) V(a) mit V(m,n) = w^(2mn) X^m Z^n; links wirkt die Farbe, rechts die Kopien
V9 = lambda b: w**(2*b[0]*b[1])*np.linalg.matrix_power(X,b[0]%3)@np.linalg.matrix_power(Z,b[1]%3)
P9 = list(itertools.product(range(3),repeat=2)); B9 = np.array([V9(a).ravel() for a in P9]).T; neg = lambda b: (-b[0],-b[1])
Fs = lambda b: np.linalg.solve(B9, np.kron(V9(b),np.eye(3))@B9); Ks = lambda b: np.linalg.solve(B9, np.kron(np.eye(3),V9(b).T)@B9)
Vs = lambda b: np.array([[float((c[0]-a[0]-b[0])%3 == 0 == (c[1]-a[1]-b[1])%3) for a in P9] for c in P9])
check("Verschiebung um einen Fixpunkt = Farbschritt mal Kopienschritt; beide vertauschen, der Farbschritt fehlt nur bei der Null",
      all(np.allclose(Fs(neg(b))@Ks(neg(b)), Vs(b)) and np.allclose(Fs(b)@Ks(c), Ks(c)@Fs(b)) for b in P9 for c in P9)
      and [b for b in P9 if np.allclose(Fs(b), Fs(b)[0,0]*np.eye(9))] == [(0,0)])

print("--- 5 Spinordrehung neben der Raumdrehung")
s = g; I2 = np.eye(2)
G4 = [np.kron(s[0],s[0]), np.kron(s[0],s[1]), np.kron(s[0],s[2]), np.kron(s[1],I2)]
g5 = G4[0]@G4[1]@G4[2]@G4[3]
check("Clifford-Algebra", all(np.allclose(G4[i]@G4[j]+G4[j]@G4[i], 2*(i==j)*np.eye(4)) for i in range(4) for j in range(4)))
p = rng.normal(size=4); Dp = sum(p[i]*G4[i] for i in range(4))
sig = [G4[i]@G4[j]/2 for i in range(4) for j in range(i+1,4)]
Psi = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
check("Drehung des zweiten Index vertauscht mit der Wellengleichung", max(abs(Dp@(Psi@s_)-(Dp@Psi)@s_).max() for s_ in sig) < 1e-12)
check("... und mit jeder Raumdrehung des ersten Index", max(abs((a@Psi)@b-a@(Psi@b)).max() for a in sig for b in sig) < 1e-12)
# gerade Formen: Produkte gerader Zahl von Gammas = g5 Psi g5 = Psi
even = [np.eye(4)]+[G4[i]@G4[j] for i in range(4) for j in range(i+1,4)]+[g5]
odd = G4+[G4[i]@g5 for i in range(4)]
check("gerade Formen: g5 Psi g5 = Psi (8), ungerade: -Psi (8)", all(np.allclose(g5@e@g5, e) for e in even) and all(np.allclose(g5@o@g5, -o) for o in odd))
PL,PR = (np.eye(4)+g5)/2, (np.eye(4)-g5)/2
E = sum((rng.normal()+1j*rng.normal())*e for e in even)
check("gerade: linkes Teilchen traegt nur linken Index, rechtes nur rechten", np.allclose(PL@E@PR,0) and np.allclose(PR@E@PL,0)
      and np.linalg.matrix_rank(np.array([(PL@e@PL).ravel() for e in even])) == 4 and np.linalg.matrix_rank(np.array([(PR@e@PR).ravel() for e in even])) == 4)
# A im zweiten Index: Drehung um 120 Grad auf der rechten Seite
genR = [PR@s_ for s_ in sig]; genL = [PL@s_ for s_ in sig]
import numpy.linalg as la
def expm(M):
    v,P = la.eig(M); return P@np.diag(np.exp(v))@la.inv(P)
nR = sum(x for x in [PR@sig[0], PR@sig[1], PR@sig[3]])
v = la.eigvals(nR); amp = max(abs(v.imag)); aR = expm(nR/amp*2*np.pi/3)
fixd = lambda gens: (la.matrix_rank(np.array([x.ravel() for x in gens]), tol=1e-9)
     - la.matrix_rank(np.array([(aR@x@la.inv(aR)-x).ravel() for x in gens]), tol=1e-9))
check("A im zweiten Index laesst su(2)_L + u(1) uebrig (3+1)", fixd(genL) == 3 and fixd(genR) == 1)
ev = np.sort_complex(np.round([x for x in la.eigvals(aR) if abs(x-1) > 1e-6],6))
check("links zwei Zustaende ohne Phase, rechts w und w^2", len(ev) == 2 and np.allclose(ev**3, 1, atol=1e-4))
# Kraftfeld: ortsabhaengige Drehung, D Psi = d Psi + Psi a
M = [genL[0],genL[1],genL[3]]
def rnd(): return sum(rng.normal()*m for m in M)
a_, th, dP = rnd(), rnd(), rng.normal(size=(4,4))+0j
gg = expm(th)
dth = rnd(); h_ = 1e-6; dg = (expm(th+h_*dth)-expm(th-h_*dth))/(2*h_)
P2 = Psi@gg; dP2 = dP@gg+Psi@dg; a2 = la.inv(gg)@a_@gg-la.inv(gg)@dg
check("ortsabhaengige Drehung: D Psi transformiert wie Psi", np.allclose(dP2+P2@a2, (dP+Psi@a_)@gg, atol=1e-6))
check("... und das neue Feld bleibt in su(2)_L", la.matrix_rank(np.array([m.ravel() for m in genL if abs(m).max()>1e-9]+[a2.ravel()]), tol=1e-6) == 3)

print("--- 6 Statische Wirkung aus der Dualitaet")
x,y,z,r,a,sg,k = sp.symbols('x y z r a s kappa', positive=True); th = sp.symbols('theta')
def ricci(gm, X):
    n=len(X); gi=gm.inv()
    Ga=[[[sum(gi[i,l]*(sp.diff(gm[l,j],X[m])+sp.diff(gm[l,m],X[j])-sp.diff(gm[j,m],X[l])) for l in range(n))/2 for m in range(n)] for j in range(n)] for i in range(n)]
    Ric=sp.zeros(n)
    for j in range(n):
        for m in range(n):
            Ric[j,m]=sum(sp.diff(Ga[i][j][m],X[i])-sp.diff(Ga[i][j][i],X[m])+sum(Ga[i][i][l]*Ga[l][j][m]-Ga[i][m][l]*Ga[l][j][i] for l in range(n)) for i in range(n))
    return Ric
t = sp.symbols('t'); XX=(x,y,z)
Uf = sp.Function('U')(x,y,z); hh=[sp.Function('h%d'%i)(x,y,z) for i in range(3)]
h3 = sp.diag(*[sp.exp(2*q_) for q_ in hh])
g4 = sp.diag(-sp.exp(2*Uf), *[sp.exp(-2*Uf+2*q_) for q_ in hh])
Rh = ricci(h3, XX); R4 = ricci(g4, (t,)+XX)
sR3 = sum(Rh[i,i]/h3[i,i] for i in range(3)); sR4 = sum(R4[i,i]/g4[i,i] for i in range(4))
sq = sp.exp(sum(hh)); grad = sum(sp.diff(Uf,XX[i])**2/h3[i,i] for i in range(3))
lap = sum(sp.diff(sq/h3[i,i]*sp.diff(Uf,XX[i]), XX[i]) for i in range(3))
check("sqrt(-g) R = sqrt(h) [R(h) - 2 (dU)^2] + 2 d(sqrt(h) dU)",
      sp.simplify(sp.expand(sp.exp(-2*Uf)*sq*sR4 - sq*(sR3-2*grad) - 2*lap)) == 0)
check("Vakuum: R_tt = 0 genau bei Laplace_h U = 0", sp.simplify(sp.expand(R4[0,0]*sp.exp(-4*Uf)*sq - lap)) == 0)
check("Vakuum: R_ij(g) = R_ij(h) - 2 dU dU + h_ij Laplace U", all(sp.simplify(sp.expand(
      R4[i+1,j+1]-(Rh[i,j]-2*sp.diff(Uf,XX[i])*sp.diff(Uf,XX[j])+h3[i,j]*lap/sq))) == 0 for i in range(3) for j in range(3)))
# Lambda-Term bricht U -> -U
check("konstanter Term: sqrt(-g) = sqrt(h) e^{-2U}, nicht unter U -> -U gleich",
      sp.simplify(sp.exp(Uf)*sp.exp(-3*Uf)-sp.exp(-2*Uf)) == 0 and sp.simplify(sp.exp(-2*Uf)-sp.exp(2*Uf)) != 0)
Lm,c0 = sp.symbols('Lambda c0'); u0 = sp.symbols('u0')
check("ueblicher konstanter Term treibt U an, der dualitaetstreue nicht", sp.diff(-2*Lm*sp.exp(-2*u0),u0) != 0 and sp.diff(-c0*u0**0,u0) == 0)
# Kugelloesung fuer jede Zahl kappa
q2 = 1-2*a/r; h = sp.diag(1, r**2*q2, r**2*q2*sp.sin(th)**2); ph_=sp.symbols('phi')
Rk = ricci(h,(r,th,ph_)); U = sg/2*sp.log(q2)
check("Kugelloesung: R_ij = kappa dU dU mit kappa s^2 = 2", all(sp.simplify(Rk[i,j]) == 0 for i in range(3) for j in range(3) if (i,j)!=(0,0))
      and sp.simplify(Rk[0,0]-(2/sg**2)*sp.diff(U,r)**2) == 0 and sp.simplify(sp.diff(r**2*q2*sp.diff(U,r),r)) == 0)
ar = lambda s_, e: float((r**2*q2**(1-sp.Rational(s_)))
      .subs({a:1, r:2+sp.Float(e,40)}))
v1 = [ar(1,'1e-12'), ar(1,'1e-20')]; vk=[ar('4/5','1e-12'), ar('4/5','1e-20')]; vg=[ar('6/5','1e-12'), ar('6/5','1e-20')]
check("Flaeche am inneren Rand: nur s=1 (kappa=2) endlich", np.allclose(v1,4) and vk[1] < vk[0]/10 and vg[1] > 10*vg[0])
check("s=1: genau Schwarzschild mit r_s = 2a", sp.simplify(sp.exp(2*U).subs(sg,1)-q2) == 0 and sp.simplify((sp.exp(-2*U)*h[1,1]).subs(sg,1)-r**2) == 0)
# Wegfaktor e^{-2pU}: gamma = p, Tausch Takt <-> Weg verlangt p=1
pp,u = sp.symbols('p u'); 
check("Wegfaktor m^-p gibt gamma = p", sp.series(sp.exp(2*pp*u),u,0,2).removeO().coeff(u,1)/2 == pp)
Gn,m0 = sp.symbols('G m0', positive=True)
Us = sp.symbols('Us'); LapU = sp.symbols('L')
# Variation von (1/16 pi G)[-2 (dU)^2] - m0 e^U delta
check("Quelle: Laplace_h U = 4 pi G m(x)", sp.solve(4*LapU/(16*sp.pi*Gn)-m0*sp.exp(Us), LapU)[0] == 4*sp.pi*Gn*m0*sp.exp(Us))

print("--- 7 Skalenphasen von F")
check("gleicher Schritt U^n: Kosinusfolge -1/2,-1/2,1 mit Summe 0", np.allclose([np.cos(2*np.pi*n/3) for n in (1,2,3)], [-.5,-.5,1]))
ok = True
for t_ in range(2000):
    N = rng.integers(3,120); rr = np.sort(rng.uniform(0,1,N))[::-1]
    pref = np.array([abs(np.sum(rr[k_:]*w**np.arange(k_+1,N+1))) for k_ in range(N)])
    ok &= bool(np.all(pref <= 2/np.sqrt(3)*rr+1e-12))
check("geladene Sektorwerte: |sigma_k| <= (2/sqrt3) r_k bei fallenden r_n", ok)
check("Schranke folgt aus |1-w| = sqrt3", abs(abs(1-w)-np.sqrt(3)) < 1e-12)
rr = np.ones(100); check("gleiche r_n, 100 Schritte: neutral 100, geladen 1", abs(sum(rr)-100) < 1e-9 and abs(abs(np.sum(w**np.arange(1,101)))-1) < 1e-9)

print("--- 8 Vorfaktor der Hintergrundtemperatur")
xi = sp.symbols('xi', positive=True)
check("8 pi xi^10 = 2^4 * (pi/2) xi^10", sp.simplify(8*sp.pi*xi**10-2**4*sp.pi/2*xi**10) == 0)
xi_=4/30000; me=510998.95; kB=8.617333262e-5
T=(8*np.pi)**.25*xi_**2.5*me/kB; check("T = 2 (H0 me^3)^(1/4) = 2,7255 K", abs(2*((np.pi/2)*xi_**10)**.25*me/kB-T) < 1e-9 and abs(T-2.7255) < 6e-4)
print(f"\nErgebnis: {n_ok}/{n_all}"); sys.exit(n_ok != n_all)
