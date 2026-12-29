#!/usr/bin/env python3
"""Pruefskript zu Dok. 421, Satz B: Mit Quarks steht eine Grenze fest.
1 die drei Schritte des Beweises: Schranke fuer ein Quark in jedem Gluonfeld (Zufallsfelder in SU(3), gestaffelte Quarks,
  vier Richtungen), das Mitzaehlen aendert die Summe ueber alle Zustaende nicht, und diese Summe hat nur positive Glieder,
2 der Satz ohne Naeherung in einer Raumrichtung: Baryon aus drei Quarks gegen 3m, geladenes Meson gegen 2m, 60 Faelle;
  dazu zwei Faelle, in denen eine Voraussetzung fehlt und die Grenze unterschritten wird,
3 Quarkmassen an der kleinsten Laenge und die Zahlen im Text,
4 warum es beim Gluon nicht geht: magnetisches Moment, 11 = 12 - 1,
5 unbekannte farbige Teilchen (Dok. 432) auf dem Weg zum Kasten.
Benoetigt numpy und scipy, rund zehn Sekunden. Messwerte (PDG) dienen als Eingabe in Teil 3 und 5."""
import itertools, sys
from math import pi, log, exp
import numpy as np
import scipy.sparse as sps
from scipy.sparse.linalg import eigsh
from scipy.integrate import solve_ivp
from scipy.linalg import expm, logm
n_ok = n_all = 0
def check(name, ok):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok); print(("OK   " if ok else "FEHL ")+name)
rng = np.random.default_rng(3)

print("--- 1 Ein Quark in jedem Gluonfeld")
def su3():
    q, r = np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))); q = q*(np.diag(r)/abs(np.diag(r))); return q/np.linalg.det(q)**(1/3)
def operator(L, T, zufall):                  # D antihermitesch, H = Sprung in der Zeit mit gleichem statt entgegengesetztem Vorzeichen
    V = [(x,y,z,t) for t in range(T) for z in range(L) for y in range(L) for x in range(L)]; nr = {v: i for i, v in enumerate(V)}
    D = np.zeros((3*len(V),)*2, complex); H = D.copy()
    for v in V:
        x,y,z,t = v; eta = (1, (-1)**x, (-1)**(x+y), (-1)**(x+y+z))
        for mu in range(4):
            if mu == 3 and t == T-1: continue
            u = list(v); u[mu] = (u[mu]+1) % (T if mu == 3 else L); i, j = 3*nr[v], 3*nr[tuple(u)]
            U = (su3() if zufall else np.eye(3))*eta[mu]/2
            D[i:i+3,j:j+3] += U; D[j:j+3,i:i+3] -= U.conj().T
            if mu == 3: H[i:i+3,j:j+3] += U; H[j:j+3,i:i+3] += U.conj().T
    return D, H
def grenze(m, t):
    mu = np.linspace(0, np.arcsinh(m)*.9999, 4000); return (np.exp(-mu*t)/(m-np.sinh(mu))).min()
gut = anti = pos = True; eng = 9.; L, T = 2, 10; nT = 3*L**3
for zufall in (False, True, True, True):
    D, H = operator(L, T, zufall); E = np.eye(len(D)); anti &= np.allclose(D, -D.conj().T) and np.linalg.norm(H, 2) <= 1+1e-12
    t = np.repeat(np.arange(T), nT); G = np.exp(.3*t); anti &= np.allclose(D/G[:,None]*G, D+(np.cosh(.3)-1)*(D*(t[:,None] != t))+np.sinh(.3)*H)
    for m in (.1, .5, 1.):
        S = np.linalg.inv(D+m*E); s, ld = np.linalg.slogdet(D+m*E); pos &= abs(s-1) < 1e-9
        for k in range(T): a, b = np.linalg.norm(S[k*nT:(k+1)*nT,:nT], 2), grenze(m, k); gut &= a <= b*(1+1e-9); eng = min(eng, b/a)
check("D ist antihermitesch, der Sprung H in der Zeit hat hoechstens die Norm eins, und e^(-mu t) D e^(mu t) = A + sinh(mu) H", anti)
check("det(D+m) ist in jedem Feld positiv", pos)
check(f"das Quark kommt ueber die Zeit t mit hoechstens e^(-mu t)/(m - sinh mu) durch, frei und in Zufallsfeldern (engstes Verhaeltnis {eng:.2f})", gut)

def gewicht(L, T, U, mu, m, Nc, d):          # log det(D_mu+m), Quarks in der Zeit antiperiodisch, Schritt vorwaerts mal e^mu, zurueck mal e^-mu
    V = list(itertools.product(*([range(L)]*d+[range(T)]))); nr = {v: i for i, v in enumerate(V)}; D = m*np.eye(Nc*len(V), dtype=complex)
    for v in V:
        for k in range(d+1):
            u = list(v); u[k] = (u[k]+1) % (T if k == d else L); i, j = Nc*nr[v], Nc*nr[tuple(u)]
            W = U[v,k]*(1. if k == d else (-1)**(v[d]+sum(v[:k])))*(-1. if k == d and v[d] == T-1 else 1.)/2; e = np.exp(mu) if k == d else 1.
            D[i:i+Nc,j:j+Nc] += W*e; D[j:j+Nc,i:i+Nc] -= W.conj().T/e
    return np.linalg.slogdet(D)
def rest(T, mu, zufall):                     # |Gewicht mit Mitzaehlen / Gewicht ohne - 1| bei m = 0,5
    U = {(v, k): su3() if zufall else np.eye(3) for v in itertools.product(range(2), range(2), range(2), range(T)) for k in range(4)}
    a, b = gewicht(2, T, U, mu, .5, 3, 3), gewicht(2, T, U, 0., .5, 3, 3); return abs(a[0]/b[0]*np.exp(a[1]-b[1])-1)
w = {(z, mu): [rest(T, mu, z) for T in (12, 24, 36)] for z in (False, True) for mu in (.3, .6)}
print("     Aenderung durch das Mitzaehlen bei 12, 24, 36 Zeitschritten, mu = 0,3: frei "+", ".join(f"{x:.0e}" for x in w[False,.3])+"; Zufallsfeld "+", ".join(f"{x:.0e}" for x in w[True,.3]))
check("Mitzaehlen mit mu unter arsinh m = 0,48 aendert die Summe immer weniger, je laenger die Zeit; frei etwa um e^(-0,18) je Schritt", w[False,.3][2] < .04 and w[True,.3][2] < 1e-7
      and abs(np.log(w[False,.3][1]/w[False,.3][2])/12-(np.arcsinh(.5)-.3)) < .02)
check("mit mu ueber arsinh m waechst sie ohne Kraft unbegrenzt", w[False,.6][0] > 1e9 and w[False,.6][2] > 1e30)

def leiter(n):                               # Vernichter fuer n Plaetze
    A = [np.zeros((2**n,)*2) for _ in range(n)]
    for i, s in itertools.product(range(n), range(2**n)):
        if s >> i & 1: A[i][s^(1 << i),s] = (-1)**bin(s & ((1 << i)-1)).count("1")
    return A
A4 = leiter(8); qa, qb = A4[:4], A4[4:]; zahl = [np.diag(sum(x.T@x for x in y)).round() for y in (qa, qb)]
heb = lambda M, y: expm(sum(K*(y[i].T@y[j]) for (i, j), K in np.ndenumerate(logm(M))))
def schritt(M):                              # Uebergang ueber einen Zeitschritt: Integral ueber chi, chi-quer zwischen zwei Kanten
    Mi = np.linalg.inv(M); p = sum(Mi[i,j]*qa[i].T@qb[j].T for i in range(4) for j in range(4)); q = sum(Mi[i,j]*qb[i]@qa[j] for i in range(4) for j in range(4))
    return np.linalg.det(M)*expm(-p/2)@heb(Mi/2, qa)@np.diag((-1.)**zahl[1])@heb(Mi.T/2, qb)@expm(-q/2)
def su2():
    a = rng.normal(size=4); a /= np.linalg.norm(a); return np.array([[a[0]+1j*a[1], a[2]+1j*a[3]], [-a[2]+1j*a[3], a[0]-1j*a[1]]])
T = 4; U = {((x, t), k): su2() if k == 0 or t == T-1 else np.eye(2) for x in range(2) for t in range(T) for k in range(2)}
def raumteil(t):
    M = np.zeros((4,4), complex)
    for x in range(2): y = 1-x; M[2*x:2*x+2,2*y:2*y+2] += U[(x,t),0]/2; M[2*y:2*y+2,2*x:2*x+2] -= U[(x,t),0].conj().T/2
    return M
X = [schritt(.5*np.eye(4)+(-1)**t*raumteil(t)) for t in range(T)]; Y = schritt(.5*np.eye(4)+raumteil(1)); g = np.zeros((4,4), complex)
for x in range(2): g[2*x:2*x+2,2*x:2*x+2] = U[(x,T-1),1]
gut = np.allclose(X[1], Y.conj().T) and np.linalg.eigvalsh(X[1]@Y)[0] > -1e-12 and np.linalg.eigvalsh(schritt(.5*np.eye(4)))[0] < -1e-3
for mu in (0., .4, 1.1):
    P = heb(g.conj().T, qa)@heb(g.T, qb)@X[3]@X[2]@X[1]@X[0]@np.diag(np.exp(T*mu*(zahl[1]-zahl[0]))); s, l = gewicht(2, T, U, mu, .5, 2, 1); gut &= abs(np.trace(P)/(s*np.exp(l))-1) < 1e-9
check("das Gewicht der Quarks ist die Summe ueber alle Zustaende mit e^(mu n) je Schritt; zwei Schritte zusammen sind X^+ X, also nie negativ, einer allein kann es sein", gut)

print("--- 2 Der Satz ohne Naeherung in einer Raumrichtung (stetige Zeit, offene Enden, nur farblose Zustaende)")
def erzeuger(N):
    T = []
    for i, j in itertools.combinations(range(N), 2):
        a = np.zeros((N,N), complex); a[i,j] = a[j,i] = .5; b = np.zeros((N,N), complex); b[i,j] = -.5j; b[j,i] = .5j; T += [a, b]
    for k in range(1, N): d = np.diag([1.]*k+[-k]+[0.]*(N-k-1)).astype(complex); T.append(d/np.sqrt(2*k*(k+1)))
    return T
def bilinear(B, terme):                      # Summe von c psi+_i psi_j auf den Bitmustern B
    R, C, W = [], [], []
    for i, j, c in terme:
        ok = ((B >> j) & 1 == 1) & ((i == j) | ((B >> i) & 1 == 0)); q = np.nonzero(ok)[0]
        lo, hi = min(i, j), max(i, j); z = B[q] & (((1 << hi)-1) ^ ((1 << (lo+1))-1) if hi > lo else 0); n = np.zeros(len(q), int)
        while np.any(z): n += z & 1; z = z >> 1
        R.append(np.searchsorted(B, (B[q] ^ (1 << j)) | (1 << i))); C.append(q); W.append(c*(1-2*(n % 2)))
    return sps.csr_matrix((np.concatenate(W), (np.concatenate(R), np.concatenate(C))), shape=(len(B),)*2, dtype=complex)
def tiefste(L, Nc, Nf, zahl, m, g2):         # H = Spruenge + m (-1)^n + (g2/2) Summe (Farbladung links von der Kante)^2
    nr = lambda n, f, c: (n*Nf+f)*Nc+c; B = [0]
    for f in range(Nf): B = [x | sum(1 << q for q in k) for x in B for k in itertools.combinations([nr(n, f, c) for n in range(L) for c in range(Nc)], zahl[f])]
    B = np.array(sorted(B), dtype=np.int64); alle = [(n, f, c) for n in range(L) for f in range(Nf) for c in range(Nc)]
    H = bilinear(B, [(nr(n, f, c), nr(n+1, f, c), .5) for n, f, c in alle if n < L-1]); H = H+H.conj().T
    H = H+bilinear(B, [(nr(*a), nr(*a), m*(-1)**a[0]) for a in alle])
    for t in erzeuger(Nc):
        S = 0
        for n in range(L):
            S = S+bilinear(B, [(nr(n, f, c), nr(n, f, d), t[c,d]) for f in range(Nf) for c in range(Nc) for d in range(Nc) if t[c,d]])
            H = H+(g2/2 if n < L-1 else 50.)*(S@S)
    return np.linalg.eigvalsh(H.toarray())[0] if len(B) < 400 else eigsh(H, k=1, which="SA", return_eigenvectors=False, tol=1e-9)[0]
bar, mes = [], []
for L, m, g2 in itertools.product((2, 4), (.05, .3, 1.), (0., .1, 1., 5., 25.)):
    h = 3*L//2; bar.append((tiefste(L, 3, 1, (h+3,), m, g2)-tiefste(L, 3, 1, (h,), m, g2))/(3*m))
    h = L; mes.append((tiefste(L, 2, 2, (h+1, h-1), m, g2)-tiefste(L, 2, 2, (h, h), m, g2))/(2*m))
print(f"     kleinstes Verhaeltnis zur Schranke: Baryon {min(bar):.4f}, Meson {min(mes):.4f}")
check("drei Farben, Baryon: immer mindestens 3m (30 Faelle)", len(bar) == 30 and min(bar) >= 1-1e-9)
check("zwei Farben und zwei Sorten, geladenes Meson: immer mindestens 2m (30 Faelle)", len(mes) == 30 and min(mes) >= 1-1e-9)
check("am knappsten sind es gut ein Prozent", 1.01 < min(bar+mes) < 1.02)
frei = lambda L, m: np.linalg.eigvalsh(np.diag(m*(-1.)**np.arange(L))+.5*(np.eye(L, k=1)+np.eye(L, k=-1)))
e = [min(abs(frei(L, .3))) for L in (4, 16, 64, 256)]
check("ohne Kraft naehert sich ein Quark in einem grossen Raum der Schranke von oben: schaerfer geht es allgemein nicht", all(x >= .3 for x in e) and all(a > b for a, b in zip(e, e[1:])) and e[-1]/.3 < 1.001)

def ring(m, g2, th, zahl, L=6, Lm=3):        # eine Ladung statt Farbe, zwei Sorten, Ring; th/2pi ist ein festes Feld zusaetzlich
    cf = [[sum(1 << n for n in k) for k in itertools.combinations(range(L), z)] for z in zahl]; st = [(c, l) for c in itertools.product(*cf) for l in range(-Lm, Lm+1)]; nr = {s: i for i, s in enumerate(st)}
    R, C, W = [], [], []
    for i, (c, l) in enumerate(st):
        E = np.cumsum([sum(x >> n & 1 for x in c)-2*(n % 2) for n in range(L)])+l+th/(2*pi); R.append(i); C.append(i)
        W.append(g2/2*np.sum(E**2)+sum(m[f]*(-1)**n for f in range(2) for n in range(L) if c[f] >> n & 1))
        for f, n in itertools.product(range(2), range(L)):
            y = (n+1) % L; k = l+(y == 0)
            if c[f] >> y & 1 and not c[f] >> n & 1 and k <= Lm:
                lo, hi = min(n, y), max(n, y); s = (-1)**bin(c[f] >> (lo+1) & ((1 << (hi-lo-1))-1)).count("1"); d = list(c); d[f] ^= (1 << y)^(1 << n); j = nr[tuple(d),k]; R += [i, j]; C += [j, i]; W += [s/2]*2
    return eigsh(sps.csr_matrix((W, (R, C)), shape=(len(st),)*2), k=1, which="SA", return_eigenvectors=False, tol=1e-10)[0]
hoehe = lambda m, g2, th: ring(m, g2, th, (4, 2))-ring(m, g2, th, (3, 3))
gerade_, gedreht, gemischt = [[hoehe(*x) for x in y] for y in ([((1., 1.), g, 0.) for g in (.5, 2., 8., 50.)], [((1., 1.), g, pi) for g in (8., 50.)], [((1., -1.), g, 0.) for g in (1., 2.)])]
print("     Grenze 2: mit allen Voraussetzungen "+", ".join(f"{x:.2f}" for x in gerade_)+"; mit Winkel 180 Grad "+", ".join(f"{x:.3f}" for x in gedreht)+"; mit Massen +1 und -1 "+", ".join(f"{x:.3f}" for x in gemischt))
check("beide Voraussetzungen sind noetig: mit einem Zusatz, der Bild und Spiegelbild unterscheidet, oder mit Massen verschiedenen Vorzeichens geht es bis zu drei Prozent unter die Grenze", min(gerade_) > 2 and max(gedreht) < 2 and max(gemischt) < 2 and min(gedreht+gemischt) > 1.93)

print("--- 3 Zahlen")
hc = .1973269804; EP = 1.220890e19; xi = 4/30000; UV = EP/xi; z3 = 1.2020569
beta = lambda n: ((11-2*n/3)/4, (102-38*n/3)/16, (2857/2-5033*n/18+325*n**2/54)/64)
gamma = lambda n: (1., (202/3-20*n/9)/16, (1249+(-2216/27-160*z3/3)*n-140*n**2/81)/64)
def lauf(a, lm, m1, m2, n, o):
    b, g = beta(n), gamma(n); f = lambda l, y: [-2*y[0]**2*sum(b[i]*y[0]**i for i in range(o)), -2*y[0]*sum(g[i]*y[0]**i for i in range(o))]
    s = solve_ivp(f, (log(m1), log(m2)), [a, lm], rtol=1e-10, atol=1e-14); return s.y[0,-1], s.y[1,-1]
fak = []
for o in (2, 3):
    a, l = lauf(.1180/pi, 0., 91.188, 4.18, 5, o); a, l = lauf(a, l, 4.18, 2., 4, o); a2, l2 = lauf(.1180/pi, 0., 91.188, 162.7, 5, o); a2, l2 = lauf(a2, l2, 162.7, UV, 6, o); fak.append(exp(l2-l))
mu, md, mt = 2.16*fak[1], 4.70*fak[1], 162.7e3*exp(l2)/exp(lauf(.1180/pi, 0., 91.188, 162.7, 5, 3)[1])
print(f"     1/L0 = {UV:.2e} GeV; m(L0)/m(2 GeV) = {fak[0]:.4f} und {fak[1]:.4f} (zwei und drei Schleifen); m_u = {mu:.2f}, m_d = {md:.2f} MeV; Pion {mu+md:.2f}, Proton {2*mu+md:.2f} MeV")
check("Quarkmassen an der kleinsten Laenge rund 0,4 und 0,8 MeV; Pion mindestens 1,2 MeV, Proton 1,6 MeV", round(mu,1) == .4 and round(md,1) == .8 and round(mu+md,1) == 1.2 and round(2*mu+md,1) == 1.6)
g2 = 4*pi**2*a2                                                              # g^2 = 4 pi alpha_s, a2 = alpha_s/pi an der kleinsten Laenge
print(f"     6/g^2 = {6/g2:.1f}; Umrechnung MS-quer in die Gittermasse gestaffelter Quarks: 39,1 g^2/(16 pi^2) = {39.1*g2/(16*pi**2)*100:.1f} %")
check("in der Zaehlweise des Gitters rund 5 % weniger (eine Schleife, Bhattacharya/Gupta 1998)", round(39.1*g2/(16*pi**2)*100) == 5)
check("in Gitterabstaenden: Top kleiner als 1e-20, arsinh x = x auf 40 Stellen", mt/1e3/UV < 1e-20 and (mt/1e3/UV)**2/6 < 1e-40)
check("Halbmesser des eigenen Torus des Protons hoechstens rund 120 fm", round(hc*1e3/(2*mu+md),-1) == 120)
Rs = 1.4e26; licht = hc*1e9*1e-15/Rs                                      # eV
check("Licht 1,4e-33 eV; bis zum Proton 42 Groessenordnungen, bis zur Schranke 39", round(licht*1e33,1) == 1.4 and round(np.log10(938.272e6/licht)) == 42 and int(np.log10((2*mu+md)*1e6/licht)) == 39)
check("Proton: rund 600-mal so schwer wie die Schranke", round(938.272/(2*mu+md),-2) == 600)
check("anderthalb Pionen sind 207 MeV", round(1.5*138.04) == 207)

print("--- 4 Warum es beim Gluon nicht geht")
b0 = lambda s, T, paare: (-1)**int(2*s)*(4*s*s-1/3)*T*paare                 # Spin s: 4 s^2 vom Spin, -1/3 von der Bewegung; Vorzeichen bei halbem Spin
check("Lauf der starken Kraft: Gluonen 11 = 12 - 1, ein Quark -2/3, ein Boson ohne Spin -1/6", np.isclose(b0(1,3,1), 11) and np.isclose(4*3, 12) and np.isclose(-3/3, -1) and np.isclose(b0(.5,.5,2), -2/3) and np.isclose(b0(0,.5,1), -1/6))
N = 24; F = 2*pi*2/N**2                                                    # gleichmaessiges Feld auf einem N x N-Torus, zwei Flusseinheiten
M = sps.lil_matrix((N*N,)*2, dtype=complex)
for x, y in itertools.product(range(N), repeat=2):
    i = x*N+y; M[i,i] = 4; M[i,((x+1) % N)*N+y] -= np.exp(-1j*F*N*y*(x == N-1)); M[((x+1) % N)*N+y,i] -= np.exp(1j*F*N*y*(x == N-1)); M[i,x*N+(y+1) % N] -= np.exp(1j*F*x); M[x*N+(y+1) % N,i] -= np.exp(-1j*F*x)
e0 = eigsh(M.tocsr(), k=1, sigma=-.01, which="LM", return_eigenvectors=False)[0]
print(f"     tiefste Bewegungsenergie im gleichmaessigen Feld F: {e0/F:.3f} F")
check("mit Spin 1/2 bleibt die Summe bei null, mit Spin 1 wird sie negativ, rund -F", abs(e0/F-1) < .02 and abs(e0-F)/F < .02 and round((e0-2*F)/F) == -1)

print("--- 5 Unbekannte farbige Teilchen auf dem Weg zum Kasten")
i3 = lambda neu, M=2e3: 1/.1180+23/3/(2*pi)*log(172.57/91.188)+7/(2*pi)*log(UV/172.57)-neu/(2*pi)*log(UV/M)
g = lambda v: 6*v/(4*pi)
print(f"     6/g^2 an L0: bekannte Quarks {g(i3(0)):.1f}, dazu S und P ohne Spin {g(i3(1.5)):.1f}, dazu X {g(i3(5.5)):.1f}")
check("6/g^2 an der kleinsten Laenge: 30 mit den bekannten Quarks, 11 mit allen bei 2 TeV", round(g(i3(0))) == 30 and round(g(i3(5.5))) == 11)
print(f"\n{n_ok}/{n_all} Pruefungen bestanden"); sys.exit(n_ok != n_all)
