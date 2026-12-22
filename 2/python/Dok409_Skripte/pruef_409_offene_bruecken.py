#!/usr/bin/env python3
"""Dok. 409 - Offene Bruecken aus Dok. 190, die sich schliessen lassen.
(1) Gausssches Gesetz aus der Dualitaet, (2) Vorzeichen epsilon aus der Dreiheit A,
(3) Eichfaktoren unter A, (4) Partner B aus der Masserichtung, Fixpunkte und Orbits,
(5) Phasen von F in Dritteln, (6) alpha_s mit zwei Schleifen, (7) Graukoerperfaktoren,
(8) Fixpunkte unter Verformung, (9) Planckmasse. Messwerte [Q] dienen nur der Pruefung."""
import itertools, math
import numpy as np
from fractions import Fraction as F
from scipy.integrate import solve_ivp, quad
ok = tot = 0
def check(n, c, i=""):
    global ok, tot
    tot += 1; ok += bool(c); print(("PASS " if c else "FAIL ") + n + (f"   [{i}]" if i else ""))
rng = np.random.default_rng(409)

# ---------- 1  Lap u + c|grad u|^2 = 0 mit u = ln m; Loesung u = ln(1 - c g/r)/c
def rest(u, c, r, h=1e-3):
    d1 = (u(r+h)-u(r-h))/(2*h); d2 = (u(r+h)-2*u(r)+u(r-h))/h**2
    return d2 + 2*d1/r + c*d1**2
g = .3
for c in (1.0, .5, -.7):
    u = lambda r, c=c: math.log(1 - c*g/r)/c
    a, b = rest(u, c, 3.), rest(lambda r: -u(r), c, 3.)
    check(f"1a c={c}: m loest die Gleichung, T=1/m nicht", abs(a) < 1e-6 < 1e-4 < abs(b))
u = lambda r: -g/r
check("1b c=0: m und T=1/m loesen beide", abs(rest(u, 0, 3.)) < 1e-6 and abs(rest(lambda r: -u(r), 0, 3.)) < 1e-6)
def beta(c, e=1e-3):                                # -g_tt = m^2 = 1 - 2x + 2 beta x^2, x = g/r
    m2 = (lambda x: math.exp(-2*x)) if c == 0 else (lambda x: (1 - c*x)**(2/c))
    return (m2(e) + m2(-e) - 2)/(4*e*e)
check("1c beta_PPN = 1 - c/2: c=0 gibt 1, lineare Form c=1 gibt 1/2", abs(beta(0)-1) < 1e-5 and abs(beta(1)-.5) < 1e-5)
check("1d nur Verhaeltnisse: ln m -> ln m + const aendert die Gleichung nicht", abs(rest(lambda r: u(r)+7, 0, 3.)) < 1e-5)

# ---------- 2  epsilon(a,b) = (-1)^(a.Ab)
def qm(p, q):
    a,b,c,d = p; e,f,g_,h = q
    return np.array([a*e-b*f-c*g_-d*h, a*f+b*e+c*h-d*g_, a*g_-b*h+c*e+d*f, a*h+b*g_-c*f+d*e])
def R(q): return np.array([qm(e, q) for e in np.eye(4)]).T       # x -> x q
def Lm(q): return np.array([qm(q, e) for e in np.eye(4)]).T      # x -> q x
o3 = [np.array(s)/2 for s in itertools.product((-1, 1), repeat=4) if s[0] == -1]     # q^3 = 1
A = R(np.array([-1, -1, -1, -1])/2)
roots = [np.array(v) for v in itertools.product((-1, 0, 1), repeat=4) if sum(map(abs, v)) == 2]
idx = {tuple(v): i for i, v in enumerate(roots)}
key = lambda v: tuple(int(round(x)) for x in v)
check("2a A: Ordnung 3, Spur -2, D4 auf D4, A+A^T=-1", np.allclose(np.linalg.matrix_power(A, 3), np.eye(4)) and np.isclose(np.trace(A), -2)
      and all(key(A@v) in idx for v in roots) and np.allclose(A+A.T, -np.eye(4)))
B_ = np.array([[v@A@w for w in roots] for v in roots]); S_ = np.array([[v@w for w in roots] for v in roots])
check("2b a.Ab ganzzahlig und a.Ab + b.Aa = -a.b", np.allclose(B_, np.round(B_)) and np.allclose(B_+B_.T, -S_))
eps = lambda v, w: (-1)**int(round(v@A@w))
check("2c eps(a,b) = (-1)^(a.b) eps(b,a), eps(a,a) = -1", all(eps(v, w) == (-1)**int(v@w)*eps(w, v) for v in roots for w in roots) and all(eps(v, v) == -1 for v in roots))
check("2d eps ist A-invariant: A braucht keine Zusatzphase", all(eps(A@v, A@w) == eps(v, w) for v in roots for w in roots))
# Wellen mit halber Verschiebung: V_a psi(x) = e^{i a.x} psi(x + pi A a)
def V(a_, ps): return lambda x: np.exp(1j*a_@x)*ps(x + np.pi*(A@a_))
psi = lambda x: 1.3*np.exp(1j*(roots[3]@x)) - .4j*np.exp(1j*(roots[8]@x)) + .2
xs = rng.normal(size=(4, 4))
check("2e Welle und Verschiebung: V_a V_b = eps(b,a) V_{a+b}", all(np.isclose(V(v, V(w, psi))(x), eps(w, v)*V(v+w, psi)(x)) for v in roots[::3] for w in roots[::5] for x in xs))
check("2f reine Wellen geben das Vorzeichen nicht (vertauschen)", np.isclose(np.exp(1j*roots[0]@xs[0])*np.exp(1j*roots[5]@xs[0]), np.exp(1j*roots[5]@xs[0])*np.exp(1j*roots[0]@xs[0])))
D = 28; C = np.zeros((D, D, D))                                  # 0..23 E_a, 24..27 H_i
for i, v in enumerate(roots):
    for h in range(4): C[24+h, i, i] += v[h]; C[i, 24+h, i] -= v[h]
    for j, w in enumerate(roots):
        s = v+w
        if tuple(s) in idx: C[i, j, idx[tuple(s)]] = eps(v, w)
        elif not s.any(): C[i, j, 24:] = eps(v, -v)*v
jac = np.einsum('ijl,lkm->ijkm', C, C); jac = jac + jac.transpose(1, 2, 0, 3) + jac.transpose(2, 0, 1, 3)
kill = np.einsum('ikl,jlk->ij', C, C)
check("2g geschlossene Algebra der Dimension 28, Jacobi erfuellt, Killing-Form nicht entartet", abs(jac).max() < 1e-9 and np.linalg.matrix_rank(kill) == 28)
P = np.zeros((D, D))
for i, v in enumerate(roots): P[idx[key(A@v)], i] = 1
P[24:, 24:] = A
check("2h A ist mit diesem Vorzeichen ein Automorphismus, ohne Phasenwahl", np.allclose(np.einsum('ijk,lk->ijl', C, P), np.einsum('pi,qj,pql->ijl', P, P, C)))
w_, U = np.linalg.eig(P); fix = U[:, abs(w_-1) < 1e-9]
Kf = fix.T@kill@fix
check("2i unter A bleiben 8 Erzeugende mit nicht entarteter Killing-Form: su(3)", fix.shape[1] == 8 and np.linalg.matrix_rank(Kf) == 8)
B0 = np.array([[1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[0,0,1,1]])
gl = [M for M in (Lm(q) for q in o3)]+[R(q) for q in o3]
check("2j die Bilinearform -a.Mb zerlegt a.b fuer jede der 16 Drehungen vom Typ A", len(gl) == 16 and all(np.allclose(M+M.T, -np.eye(4)) for M in gl))

# ---------- 3  Eichfaktoren
so4 = []
for i, j in itertools.combinations(range(4), 2):
    M = np.zeros((4, 4)); M[i, j] = 1; M[j, i] = -1; so4.append(M)
Ad = np.array([[np.sum(N*(A@M@A.T))/2 for M in so4] for N in so4])
e_, W = np.linalg.eigh((Ad+Ad.T)/2 if np.allclose(Ad, Ad.T) else Ad.T@Ad*0 + (Ad+Ad.T)/2)
ker = [sum(c*M for c, M in zip(W[:, k], so4)) for k in range(6) if abs(e_[k]-1) < 1e-9]
com = np.array([[np.linalg.norm(X@Y-Y@X) for Y in ker] for X in ker])
sp = np.array([[ (X@Y-Y@X).ravel() for Y in ker] for X in ker]).reshape(-1, 16)
check("3a von so(4) bleiben unter A vier Erzeugende, Ableitung dreidimensional: su(2)+u(1)", len(ker) == 4 and np.linalg.matrix_rank(sp, tol=1e-9) == 3)
check("3b fest unter A in so(8)+so(4): 8+3+1 = 12", fix.shape[1] + len(ker) == 12)
s_ = [np.array([[0,1],[1,0]],complex), np.array([[0,-1j],[1j,0]]), np.diag([1.+0j,-1])]
qS = -.5*np.eye(2) + .5j*sum(s_)                                 # Hebung von A auf die rechte Haelfte
Z2, I2 = np.zeros((2, 2)), np.eye(2)
AS = np.block([[I2, Z2], [Z2, qS]]); TL = [np.block([[s/2, Z2], [Z2, Z2]]) for s in s_]; TR = [np.block([[Z2, Z2], [Z2, s/2]]) for s in s_]
check("3c auf Spinoren: su(2)_L vertauscht mit A, su(2)_R nicht", all(np.allclose(T@AS, AS@T) for T in TL) and not any(np.allclose(T@AS, AS@T) for T in TR))
n_ = sum(TR)/math.sqrt(3)
check("3d rechts bleibt nur die Achse von A: Werte +1/2, -1/2", np.allclose(n_@AS, AS@n_) and np.allclose(np.sort(np.linalg.eigvalsh(n_)), [-.5, 0, 0, .5]))
ev = np.sort_complex(np.linalg.eigvals(AS)); om = np.exp(2j*np.pi/3)
check("3e linkes Dublett neutral, rechte Singuletts mit omega und omega-quer", np.isclose(ev, 1).sum() == 2 and np.isclose(ev, om).sum() == 1 and np.isclose(ev, om.conj()).sum() == 1)
X = rng.normal(size=(5, 5))
check("3f Verschiebungen (X x 1) und Spinordrehung (1 x T) vertauschen", all(np.allclose(np.kron(X, np.eye(4))@np.kron(np.eye(5), T), np.kron(np.eye(5), T)@np.kron(X, np.eye(4))) for T in TL))
Y = {n: 2*(t3r + F(bl)/2) for n, t3r, bl in (("q_L", 0, F(1,3)), ("l_L", 0, -1), ("u_R", F(1,2), F(1,3)), ("d_R", -F(1,2), F(1,3)), ("nu_R", F(1,2), -1), ("e_R", -F(1,2), -1))}
check("3g Achse als T3R: Y = 2 T3R + (B-L) gibt die Hyperladungen aus Dok. 400", list(Y.values()) == [F(1,3), -1, F(4,3), -F(2,3), 0, -2])
check("3h unter su(3) sind beide anderen Sektoren von A zehndimensional: 28 = 8+10+10", (abs(w_-om) < 1e-9).sum() == 10 == (abs(w_-om.conjugate()) < 1e-9).sum())

# ---------- 4  Partner B, Fixpunkte, Orbits
e4 = np.eye(4)[3]
part = [Lm(q) for q in o3]
tr = [M for M in part if np.allclose(A@M@e4, e4)]
check("4a zur Masserichtung x4 gehoert genau ein Partner B mit A B x4 = x4", len(tr) == 1)
tau = A@tr[0]
check("4b sein Produkt hat Ordnung 3 und Spur 1 und vertauscht x1,x2,x3 zyklisch (bis auf Vorzeichen/Richtung)", np.isclose(np.trace(tau), 1) and np.allclose(np.linalg.matrix_power(tau, 3), np.eye(4)) and np.allclose(abs(tau), np.round(abs(tau))))
Bi = np.linalg.inv(B0.T.astype(float))
cl = {}
for n4 in itertools.product(range(3), repeat=4):                 # Fixpunkte: x = (1-A)^-1 lambda
    x = np.linalg.solve(np.eye(4)-A, B0.T@np.array(n4)); k = tuple(np.round((Bi@x) % 1 * 3).astype(int) % 3); cl[k] = x
gem = [k for k, x in cl.items() if np.allclose((lambda y: y-np.round(y))(Bi@(tr[0]@x-x)), 0, atol=1e-7)]
neg = lambda k: tuple((-i) % 3 for i in k)
check("4c neun Fixpunkte, drei davon gemeinsam: 0, p, -p", len(cl) == 9 and len(gem) == 3 and (0,)*4 in gem and all(neg(k) in gem for k in gem))
orb = {1: {1, 3, 9}, 2: {2, 5, 6}, 3: {4, 10, 12}, 4: {7, 8, 11}}
minus = {a_: next(b for b in orb if {(-x) % 13 for x in orb[a_]} == orb[b]) for a_ in orb}
inv = {a_: next(b for b in orb if {pow(x, -1, 13) for x in orb[a_]} == orb[b]) for a_ in orb}
check("4d -1 tauscht O1<->O3 und O2<->O4; Inversion laesst O1, O3 fest und tauscht O2<->O4", minus == {1:3, 3:1, 2:4, 4:2} and inv == {1:1, 3:3, 2:4, 4:2})
pt = [0, 1, 2]; mp = lambda p: (-p) % 3
aeq = [f for f in itertools.product(pt, repeat=4) if all(f[minus[a_]-1] == mp(f[a_-1]) for a_ in orb)]
sur = [f for f in aeq if set(f) == {0, 1, 2}]
getr = [f for f in sur if len({f[0], f[2], f[3]}) == 3]          # nu1 = O1, nu2 = O3, nu3 = O4 an drei Punkten
check("4e mit Punktspiegelung vertraeglich und die drei Neutrinos getrennt: bis auf p <-> -p genau eine Zuordnung", len(getr) == 2 and all(f[3] == 0 and f[1] == 0 for f in getr), f"{len(aeq)} vertraeglich, {len(sur)} treffen alle Punkte, {len(getr)} trennen")

# ---------- 5  Phasen von F
dr = [0, 1/3, 2/3]; null = [t for t in dr if np.isclose((2*t) % 1, 0)]
check("5a Drittelphasen auf Nullsektoren {0,pi}: nur 0", null == [0])
check("5b Kosinus auf geladenen Paaren: 1 oder -1/2", sorted({round(math.cos(2*math.pi*t), 12) for t in dr}) == [-.5, 1])

# ---------- 6  alpha_s
xi = 4/30000; at = 3*xi**.25; mt, mb, MZ = 1.77693, 4.18, 91.188
def lauf(al, m1, m2, nf, loops):
    b0 = (11-2*nf/3)/(2*math.pi); b1 = (102-38*nf/3)/(8*math.pi**2)
    f = lambda t, y: -b0*y**2 - (b1*y**3 if loops == 2 else 0)
    return solve_ivp(f, [0, math.log(m2/m1)], [al], rtol=1e-11, atol=1e-13).y[0, -1]
a1 = lauf(at, mt, MZ, 5, 1); a1s = lauf(lauf(at, mt, mb, 4, 1), mb, MZ, 5, 1); a2 = lauf(lauf(at, mt, mb, 4, 2), mb, MZ, 5, 2)
check("6a Dok. 323: eine Schleife, durchgehend n_f=5 gibt 0,1265", abs(a1-.1265) < 3e-4, f"{a1:.4f}")
check("6b eine Schleife mit Schwelle bei m_b", .11 < a1s < a1, f"{a1s:.4f}")
check("6c zwei Schleifen mit Schwelle: naeher am Messwert 0,1180", abs(a2-.118) < abs(a1-.118)/2, f"{a2:.4f}, {100*(a2/.118-1):+.1f} %")

# ---------- 7  Graukoerper (M = G = c = hbar = 1/k_B = 1)
def gamma(w, V, r0):
    # Integration in r* von Horizont nach aussen; r aus r* mitgefuehrt
    f = lambda rs, y: [1-2/y[0], y[2], (V(y[0])-w*w)*y[1], y[4], (V(y[0])-w*w)*y[3]]
    ra = 2+1e-6; end = 60 + 40/w
    s = solve_ivp(f, [0, end], [ra, 1, 0, 0, -w], rtol=1e-8, atol=1e-10, method="DOP853")
    r, a_, da, b_, db = s.y[:, -1]
    p = a_ + 1j*b_; dp = da + 1j*db
    k = np.sqrt(complex(w*w - V(r))); inn = (p + 1j*dp/k)/2
    return min(1., w/(k.real*abs(inn)**2))
def leistung(s, L):
    tot_, stat = 0, 1 if s == .5 else -1
    for l in L:
        if s == .5:
            V_ = lambda r, k=l+.5: (lambda f: k*k*f/r**2 - k*math.sqrt(f)*f*(1/r**2) + k*math.sqrt(f)/r**3)(1-2/r); deg = 2*l+1
        else:
            V_ = lambda r: (1-2/r)*(l*(l+1)/r**2 + (1-s*s)*2/r**3); deg = 2*l+1
        ws = np.linspace(.02, .9, 45); y = [w*gamma(w, V_, 0)/(math.exp(8*math.pi*w)+stat) for w in ws]
        tot_ += deg*(2 if s else 1)*np.trapezoid(y, ws)/(2*math.pi)
    return tot_
lum = {"Skalar": leistung(0, (0, 1)), "Neutrino": leistung(.5, (.5, 1.5)), "Photon": leistung(1, (1, 2)), "Graviton": leistung(2, (2, 3))}
soll = {"Skalar": 7.44e-5, "Neutrino": 8.18e-5, "Photon": 3.37e-5, "Graviton": 3.84e-6}
for k in lum: check(f"7 {k}: Leistung wie bei Page", abs(lum[k]/soll[k]-1) < .04, f"{lum[k]:.3e} gegen {soll[k]:.2e}")

# ---------- 8  Fixpunkte unter Verformung
check("8a Zahl der Fixpunkte = |det(1-A)| = 9, haengt nicht von der Metrik ab", round(abs(np.linalg.det(np.eye(4)-A))) == 9)
# aequivariante Verformung phi(x) = x + s*sum_k A^k v(A^-k x)
G_ = [np.array(v)*2*np.pi for v in np.linalg.inv(B0).T]             # duale Gittervektoren als Wellen
va = rng.normal(size=(4, 4))*.01
v0 = lambda x: sum(va[i]*math.sin(G_[i]@x) for i in range(4))
def_ = lambda x: x + sum(np.linalg.matrix_power(A, k)@v0(np.linalg.matrix_power(A.T, k)@x) for k in range(3))
check("8b vertraegliche Verformung bildet Fixpunkte auf Fixpunkte ab", all(np.allclose((lambda y: y-np.round(y))(Bi@(A@def_(x)-def_(x))), 0, atol=1e-6) for x in cl.values()))

# ---------- 9  Planckmasse
me = .51099895e-3
mp = me/((4/3)/(5*math.pi)*xi**5.5)
check("9 m_Pl = (15 pi/4) xi^(-11/2) m_e (Dok. 383), Rest der Ein-Anker-Kette unter 1,5 %", abs(mp/1.22089e19-1) < .015, f"{mp:.4e} GeV, {100*(mp/1.22089e19-1):+.2f} %")
print(f"\nErgebnis: {ok}/{tot}")
