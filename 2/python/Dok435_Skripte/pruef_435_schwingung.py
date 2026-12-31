"""Dok. 435 (Das schwingende Proton): alle Rechnungen.

Einheiten in Teil 1 bis 5: Halbmesser im Gleichgewicht R0 = 1, Energie in hbar*c/R0, Frequenz in c/R0.
Messwerte stehen nur in Teil 6 und dienen dem Vergleich.
Braucht numpy, scipy, sympy; rund zwei Minuten.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np, sympy as s
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.optimize import minimize_scalar
from scipy.sparse.linalg import LinearOperator, eigsh
ok = []
def check(name, b, z=""):
    ok.append(bool(b)); print("  [" + ("OK" if b else "FEHLER") + "]  ", name, z)
I, J = s.eye(3), s.ones(3)
r = s.symbols("r1:4", positive=True); a = s.symbols("a1:4", positive=True)
eins = lambda v: dict.fromkeys(v, 1)

print("1  Rueckstellkraft")
R, c, b = s.symbols("R c b", positive=True); E = 3*c/R + b*R**3
g = {b: c/R**4}
check("Gleichgewicht c = b R^4", s.simplify(E.diff(R).subs(g)) == 0)
check("E0 = 4c/R", s.simplify(E.subs(g) - 4*c/R) == 0)
check("R^2 E''/E0 = 3", s.simplify((R**2*E.diff(R, 2)/E).subs(g)) == 3)
for name, W, soll in (("R1R2R3", r[0]*r[1]*r[2], {4: 1, 1: 2}), ("Mittel hoch 3", (sum(r)/3)**3, {4: 1, 2: 2}), ("Mittel der Kuben", sum(x**3 for x in r)/3, {4: 3})):
    U = sum(1/x for x in r) + W
    check("Feld " + name, U.subs(eins(r)) == 4 and all(U.diff(x).subs(eins(r)) == 0 for x in r) and s.hessian(U, r).subs(eins(r)).eigenvals() == soll, soll)

print("2  Drei Wellen mit eigener Amplitude")
t = s.symbols("t", real=True)
check("Mittel von 2cos^2 und 2sin^2 ist 1, gemischt 0", s.integrate(2*s.cos(t)**2, (t, 0, 2*s.pi))/(2*s.pi) == 1 and s.integrate(2*s.sin(t)**2, (t, 0, 2*s.pi))/(2*s.pi) == 1 and s.integrate(s.cos(t), (t, 0, 2*s.pi)) == 0)
V = r[0]*r[1]*r[2]
U = V + sum(1/(V*y**2) + V*y**2/x**2 for x, y in zip(r, a))/2
x0 = {a[i]: s.sqrt(r[i]/V) for i in range(3)}
check("Amplituden im Minimum geben 1/R1+1/R2+1/R3+R1R2R3", s.simplify(U.subs(x0) - sum(1/x for x in r) - V) == 0)
H = s.hessian(U, r + a).subs(eins(r + a)); A, B, C = H[:3, :3], H[:3, 3:], H[3:, 3:]
check("Bloecke A=2(I+J), B=2(J-I), C=4I, BB=2A", A == 2*(I+J) and B == 2*(J-I) and C == 4*I and B*B.T == 2*A)
check("Amplituden folgen sofort: I+J, also 4:1:1", A - B*C.inv()*B.T == I + J)
check("Halbmesser folgen sofort: 2I, also 2:2:2", C - B.T*A.inv()*B == 2*I)
e = s.ones(3, 1)
check("ein gemeinsamer Halbmesser: 2,4,4", (C - (B.T*e)*(e.T*B)/(e.T*A*e)[0]).eigenvals() == {2: 1, 4: 2})
z = s.symbols("z", positive=True); a0 = s.symbols("a0", positive=True)
U1 = z/3*R**3 + z/2*(1/(R**3*a0**2) + R*a0**2); h = s.hessian(U1, (R, a0)).subs({R: 1, a0: 1})
check("Atmen: (wR/c)^2 = 2 fuer jede Zahl z der Wellen", s.simplify((h[1, 1] - h[0, 1]**2/h[0, 0])/z) == 2 and s.simplify(U1.subs({R: 1, a0: 1})) == 4*z/3)
ka = s.symbols("kappa", positive=True)
U2 = R**3 + s.Rational(3, 2)*ka**2/(R**3*a0**2) + s.Rational(3, 2)*R*a0**2      # Wirkung kappa*hbar je Welle, b = 1
Rk = ka**s.Rational(1, 4); g2 = {R: Rk, a0: s.sqrt(ka)/Rk}; h2 = s.hessian(U2, (R, a0)).subs(g2)
w2 = s.simplify((h2[1, 1] - h2[0, 1]**2/h2[0, 0])/(3*Rk**3)); E2 = s.simplify(U2.subs(g2))
check("Wirkung kappa: E0 = 4 kappa^(3/4), w = sqrt2/R0, hw/E0 = sqrt2/(4 kappa)", s.simplify(E2 - 4*ka**s.Rational(3, 4)) == 0 and s.simplify(w2*Rk**2) == 2 and s.simplify(s.sqrt(w2)/E2 - s.sqrt(2)/(4*ka)) == 0)
def niveaus(n=2000):
    """Gemeinsame Bewegung als Quantenproblem, Halbmesser ohne Traegheit, volle Energie."""
    y = np.linspace(.02, 5, n); q = y[1] - y[0]; W = lambda R, y: R**3 + 1.5*(1/(R**3*y*y) + R*y*y)
    rr = np.array([minimize_scalar(W, bounds=(.02, 30), args=(t,), method="bounded", options=dict(xatol=1e-10)).x for t in y])
    k = 1/(3*(rr[1:]**3 + rr[:-1]**3))/q**2; dd = W(rr, y); dd[1:] += k; dd[:-1] += k
    return eigh_tridiagonal(dd, -k, select="i", select_range=(0, 1))[0]
nv = niveaus()
check("ganze Energie: Schritt 0,321 (Grundniveau) bis 0,385 (Minimum)", abs((nv[1] - nv[0])/nv[0] - .3206) < 5e-4 and abs((nv[1] - nv[0])/4 - .3845) < 5e-4, nv)

print("3  Die Luecke 2 < l < 4")
rng = np.random.default_rng(435); An, Bn = np.array(A, float), np.array(B, float); N3 = np.zeros((3, 3)); treffer = 0; tief = 0; hoch = 99
K = np.block([[An, Bn], [Bn.T, 4*np.eye(3)]])
for _ in range(20000):
    X = rng.normal(size=(3, 3))*10**rng.uniform(-2, 2)
    w = eigh(K, np.block([[X@X.T + 1e-9*np.eye(3), N3], [N3, np.eye(3)]]), eigvals_only=True)
    treffer += np.sum((w > 2 + 1e-7) & (w < 4 - 1e-7)); tief = max(tief, w[w < 3].max()); hoch = min(hoch, w[w > 3].min())
check("20000 zufaellige Traegheiten: keine Schwingung in der Luecke", treffer == 0, (tief, hoch))
def mit_kreis(m, mu, om2):
    """Gemeinsame Bewegung; am Halbmesser haengt ein Kreis mit Traegheit mu und eigener Frequenz^2 om2."""
    k = mu*om2; KK = np.array([[8 + k, 4, -k], [4, 4, 0], [-k, 0, k]]); return eigh(KK, np.diag([m, 1, mu]), eigvals_only=True)
drin = lambda w: [x for x in w if 2 + 1e-9 < x < 4 - 1e-9]
schlecht = 0; tiefe = []
for _ in range(20000):
    m, mu, om2 = 10**rng.uniform(-3, 2), 10**rng.uniform(-3, 2), rng.uniform(.01, 8)
    for x in drin(mit_kreis(m, mu, om2)):
        if x < om2: schlecht += 1
        tiefe.append(x/om2)
check("Schwingung in der Luecke nur, wenn der Kreis tiefer liegt", schlecht == 0 and len(tiefe) > 100, (len(tiefe), min(tiefe)))

print("4  Daempfung und Hoecker")
def pole(m, d):
    p = np.polymul([-m, -1j*d, 1], [-1, 0, 4]); p[-1] -= 2; return p, np.roots(p)
def hoecker(m, d):
    p, _ = pole(m, d); x = np.linspace(.001, 6, 600001); q = 2/abs(np.polyval(p, x))**2
    return x[1:-1][(q[1:-1] > q[:-2]) & (q[1:-1] > q[2:])]
for d, np_, soll in ((.1, 2, (.6600, 2.1354)), (1.2, 2, (2.0951,)), (2., 1, (2.0597,))):
    w = pole(1, d)[1]; n = np.sum(w.real > 1e-6); hh = hoecker(1, d)
    check(f"d={d}: {np_} Schwingungen, {len(soll)} Hoecker", n == np_ and len(hh) == len(soll) and np.allclose(hh, soll, atol=2e-4), hh)
q = lambda m, d, x: 4 - x*x
check("Nullstelle am Halbmesser bei z=2, an der Amplitude 1/sqrt2", all(abs(np.polyval(pole(m, d)[0], 2) + 2) < 1e-9 for m in (.1, 1, 7) for d in (0, .3, 5)))

print("5  Gegenprobe: jeder Strang mit eigenem Impuls, H = sum sqrt(p^2+1/r^2) + r1r2r3")
def spektrum(n, L, N):
    h = L/(n+1); x = h*np.arange(1, n+1)
    D = np.diag(2/h**2 + 1/x**2) - np.diag(np.ones(n-1)/h**2, 1) - np.diag(np.ones(n-1)/h**2, -1)
    w, v = np.linalg.eigh(D); T = (v*np.sqrt(w))@v.T
    w, v = np.linalg.eigh(T + np.diag(1.2*x + .15*x**2)); v = v[:, :N]; T = v.T@T@v; Q = v.T@(x[:, None]*v)
    summe = lambda M, u: np.einsum('ij,jkl', M, u) + np.einsum('ij,kjl->kil', M, u) + np.einsum('ij,klj->kli', M, u)
    f = lambda u: (summe(T, u.reshape(N, N, N)) + np.einsum('ia,jb,kc,abc->ijk', Q, Q, Q, u.reshape(N, N, N), optimize=True)).ravel()
    w, v = eigsh(LinearOperator((N**3,)*2, matvec=f, dtype=float), k=6, which='SA'); o = np.argsort(w); w, v = w[o], v[:, o]
    S = summe(Q, v[:, 0].reshape(N, N, N)).ravel()
    return w/w[0], w[0]*(S@v[:, 0])/3, (v.T@S)**2/3
s1, s2 = spektrum(500, 14, 14), spektrum(1000, 14, 18)
check("Verhaeltnisse 1,121 (doppelt) und 1,194, zwei Netze gleich", np.allclose(s1[0][1:4], s2[0][1:4], atol=3e-4) and np.allclose(s2[0][1:4], (1.1211, 1.1211, 1.1945), atol=3e-4), s2[0][:4])
check("die doppelte Schwingung bleibt bei gleichmaessiger Anregung unsichtbar", s2[2][1:3].max() < 1e-12 and s2[2][3] > .1, s2[2][3])
check("E0*R = 7,56 statt 4, ueber der Untergrenze 2*sqrt5", abs(s2[1] - 7.564) < 5e-3 and s2[1] > 2*5**.5, s2[1])

print("6  Vergleich mit Messwerten (PDG 2026, MeV)")
hc, mp, cl = 197.3269804, 938.27209, 299792458
R0 = 4*hc/mp; atem = 2**.5/4*mp
check("R0 = 0,841 fm, b = hc/R0^4 = 0,394 GeV/fm^3 (geteilt durch 4pi/3: 0,094)", abs(R0 - .8412) < 1e-4 and abs(hc/R0**4/1000/(4*np.pi/3) - .0941) < 2e-4, hc/R0**4/1000)
check("Atmen 331,7 MeV, Zustand bei 1270 MeV", abs(atem - 331.7) < .1 and abs(mp + atem - 1270.0) < .1)
check("mit M_p = 3M = 941,55 MeV: 1274 MeV", abs(941.55*(1 + 2**.5/4) - 1274.4) < .1)
om = 2**.5*cl/(R0*1e-15); check("w = 5,04e23 1/s, f = 8,0e22 Hz, h f = 331,7 MeV", abs(om/5.04e23 - 1) < .002 and abs(om/2/np.pi/8.02e22 - 1) < .002 and abs(6.62607015e-34*om/2/np.pi/1.602176634e-13 - atem) < .01, om)
rel = lambda M: (M - mp)/mp
check("Luecke: 1270 bis 1407 MeV", abs(mp*1.5 - 1407.4) < .1)
check("Pol von N(1440) 1360..1380: 0,449..0,471, in der Luecke", abs(rel(1360) - .4495) < 1e-4 and abs(rel(1380) - .4708) < 1e-4)
check("Breit-Wigner 1410..1470: 0,503..0,567, darueber", abs(rel(1410) - .5028) < 1e-4 and abs(rel(1470) - .5667) < 1e-4)
check("Schwelle p+pi0 bei 1073 MeV: 0,144, also unter der Luecke", abs(134.977/mp - .1439) < 1e-4)
check("Schwelle Delta+pi: Pol 1210+135 = 1345, Name 1232+135 = 1367", abs(rel(1345) - .4335) < 1e-4 and abs(rel(1367) - .4569) < 1e-4, (rel(1345), rel(1367)))
kap = (1210/mp)**(4/3); schritt = atem*kap**-.25
check("Delta: kappa 1,40, Schritt 305, Zustand 1515; Spin nur addiert 1542; gemessen 1470..1590", abs(kap - 1.4037) < 1e-3 and abs(1210 + schritt - 1514.8) < .2 and abs(1210 + atem - 1541.7) < .1, (kap, schritt))
check("volle Energie: 1239 bis 1299 MeV", abs(mp*nv[1]/nv[0] - 1239) < 1 and abs(mp*(1 + (nv[1] - nv[0])/4) - 1299) < 1)
check("Schritt gemessen: 422..442 gegen 259..381 MeV", 1360 - mp > 1590 - 1209 and round(1360 - mp) == 422 and 1590 - 1209 == 381, 1360 - mp - 381)
zp = (1370 - mp - 95j)/mp*4
D = lambda m, d: (1 - m*zp**2 - 1j*d*zp)*(4 - zp**2) - 2
y = 1 - 2/(4 - zp**2); m_, d_ = np.linalg.solve([[(zp**2).real, (1j*zp).real], [(zp**2).imag, (1j*zp).imag]], [y.real, y.imag])
check("zwei freie Zahlen treffen Lage und Breite des Pols genau (keine Vorhersage)", abs(D(m_, d_)) < 1e-9 and m_ > 0 and d_ > 0, (m_, d_))
print(f"\n{sum(ok)}/{len(ok)}")
