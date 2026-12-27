#!/usr/bin/env python3
"""Pruefskript zu Dok. 427: Das Higgs-Feld auf dem Traeger.
1 Traeger, Dreiheit A, Partner B, Fixpunkte   2 drei Lesarten der Dreiheit, beide Indizes voll ausgeschrieben
3 Beweisschritte zu den Saetzen 1 bis 3, Windungszahlen   4 B-L modulo 3 und Majorana (Satz 4)   5 welche Drehungen Kraefte sein koennen
6 rechte Drehung, zweites Vakuumfeld, Lauf der Kopplungen (zwei Schleifen oberhalb, drei unterhalb der Schwelle)
7 Groesse von v: oertliches Potential (Satz 5), Zaehlung der Formeln, Streuung   8 Masse des Higgs-Teilchens (Satz 6)
Einheiten: hbar = c = 1, Energien in GeV, auf dem Traeger L_T = 1. Phasen in Umlaeufen. Messwerte: PDG 2024, CODATA 2022.
In Teil 6 und 8 gehen gemessene Kopplungen, m_t und M_W ein, sonst dienen Messwerte dem Vergleich. numpy, scipy, sympy.
Gegenprobe: 'python3 pruef_427_higgs_richtung.py falsch' rechnet mit absichtlich falschen Eingaben und muss [FEHLER] melden."""
import itertools, sys, time
from fractions import Fraction as F
from math import gcd, log, pi
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, fsolve
T0 = time.time(); n_ok = n_all = 0; FALSCH = 'falsch' in sys.argv[1:]
def check(name, ok, info=''):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok); print(('[ok]     ' if ok else '[FEHLER] ')+name+(f'   [{info}]' if info else ''), flush=True)
rng = np.random.default_rng(427); E2, E4 = np.eye(2), np.eye(4)
s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1.+0j, -1])]
def qm(a, b):                                                                    # Quaternionen (x4, x1, x2, x3)
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
kon = lambda a: np.array(a)*np.array([1, -1, -1, -1])
M2 = lambda a: a[0]*E2-1j*sum(a[i+1]*s[i] for i in range(3))                      # Quaternion als 2x2-Matrix
q = np.array([-1, -1, -1, -1])/2 if not FALSCH else np.array([-1, 1, -1, -1])/2
Q3 = np.array([-1, -1, -1, -1])/2                                                 # Partner B: x -> qbar x (qbar zu q = (-1-i-j-k)/2)
A = np.array([qm(e, q) for e in E4]).T; B = np.array([qm(kon(Q3), e) for e in E4]).T; AB = A@B

print('--- 1 Traeger R^4/D_4, Dreiheit und Partner')
G = np.array([[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1], [0, 0, 1, 1]]).T.astype(float)   # D_4, Laenge in L_T
gitter = lambda L: np.rint(np.linalg.inv(G)@L@G).astype(int); MA, MB = gitter(A), gitter(B)
check('A und B bilden das Gitter auf sich ab, beide haben die Ordnung 3 und vertauschen', np.allclose(G@MA, A@G) and np.allclose(G@MB, B@G)
      and all(np.allclose(np.linalg.matrix_power(L, 3), E4) for L in (A, B, AB)) and np.allclose(A@B, B@A))
fest = lambda L: 4-np.linalg.matrix_rank(L-E4, tol=1e-9)
check('A haelt keine Richtung fest (1+A+A^2=0), A B haelt x4 fest und vertauscht x1, x2, x3 reihum', fest(A) == 0 and np.allclose(E4+A+A@A, 0)
      and np.allclose(AB@E4[0], E4[0]) and sorted(map(tuple, np.rint(AB[:, 1:]).astype(int).T)) == [(0, 0, 0, 1), (0, 0, 1, 0), (0, 1, 0, 0)])
fp = sorted({tuple(int(v) for v in np.rint((np.linalg.solve(E4-MA, np.array(m, float)) % 1)*3) % 3) for m in itertools.product(range(3), repeat=4)})
bahn = {frozenset(tuple(int(z) for z in (np.linalg.matrix_power(MB, k)@np.array(f)) % 3) for k in range(3)) for f in fp}
check('neun Fixpunkte von A; der Partner haelt drei fest und fuehrt sechs in zwei Dreierkreisen: setzt A B Orte gleich, bleiben fuenf Plaetze',
      len(fp) == 9 and sorted(map(len, bahn)) == [1, 1, 1, 3, 3])
R = np.linalg.inv(G).T
def wellen(K): return np.array([k for k in (R@np.array(m) for m in itertools.product(range(-4, 5), repeat=4)) if k@k <= K+1e-9])
ks = wellen(2); schl = lambda k: tuple(np.rint(4*k).astype(int)); ix = {schl(k): i for i, k in enumerate(ks)}
nz = [k for k in ks if k@k > 1e-9]
check('laengste Welle: Laenge L_T, Energie 2 pi/L_T; unter A bilden alle Wellen ausser der gleichmaessigen Dreiergruppen',
      np.isclose(min(k@k for k in nz), 1) and all(len({schl(k), schl(A@k), schl(A@A@k)}) == 3 for k in nz), f'{len(ks)} Wellen')

print('--- 2 Drei Lesarten: Moden und Massen')
u1 = np.array([0, 1, 1, 1])/3**.5; T3 = -1j*M2(u1)/2                             # Achse der Dreiheit am zweiten Index, T3 = +-1/2; A dreht dort um exp(2 pi i (2/3) T3)
y1, y2 = .7, .45; Y = y1*(E2/2+T3)+y2*(E2/2-T3)                                   # Kopplungen des oberen und unteren rechten Teilchens
qb = M2(kon(q)); qB = M2(kon(Q3))
# Wellengleichung: d Psi_R = Psi_L n y,  dbar Psi_L = Psi_R y n^+ ; Massen sind die kleinsten Werte dieses Operators
# Regel: Ort x -> a x b^+, erster Index a (links) und b (rechts), zweiter Index cL (links) und cR (rechts)
REG = {'A, beide Indizes': (A, E2, qb, E2, qb), 'A, nur erster': (A, E2, qb, E2, E2), 'AB, nur erster': (AB, qB, qB, E2, E2), 'AB, beide Indizes': (AB, qB, qB, qB, qB)}
def proj(k_, L, l, r):                                                           # Moden psi mit psi(Lx) = l psi(x) r^+
    N = len(k_); S = np.kron(l, r.conj()); jx = {schl(k): i for i, k in enumerate(k_)}; T = np.zeros((4*N, 4*N), complex)
    for i, k in enumerate(k_): j = jx[schl(L@k)]; T[4*j:4*j+4, 4*i:4*i+4] = S
    P = (np.eye(4*N)+T+T@T)/3; e, V = np.linalg.eigh((P+P.conj().T)/2); return V[:, e > .5]
def raeume(name, k_):
    if name == 'Symmetrie': I_ = np.eye(4*len(k_), dtype=complex); return I_, I_, I_, I_
    L, a, b, cL, cR = REG[name]; return proj(k_, L, a, cL), proj(k_, L, b, cR), proj(k_, L, a, cR), proj(k_, L, b, cL)   # Psi_L, Psi_R, Gleichung 1, Gleichung 2
def werte(name, richtung=None, seed=0):
    N = len(ks); PL, PR, G1, G2 = raeume(name, ks); r_ = np.random.default_rng(seed)
    if richtung is not None: c = np.array([M2(richtung) if k@k < 1e-9 else np.zeros((2, 2)) for k in ks])
    else: L, a, b, cL, cR = REG[name]; h = proj(ks, L, cL, cR); c = (h@(r_.normal(size=h.shape[1])+1j*r_.normal(size=h.shape[1]))).reshape(N, 2, 2)
    kin = np.zeros((4*N, 4*N), complex); m1 = np.zeros((4*N, 4*N), complex); m2 = np.zeros((4*N, 4*N), complex)
    for i, k in enumerate(ks):
        kin[4*i:4*i+4, 4*i:4*i+4] = 2j*pi*np.kron(M2(k), E2)
        for j, l in enumerate(ks):
            z = ix.get(schl(k-l))
            if z is not None: m1[4*i:4*i+4, 4*j:4*j+4] = np.kron(E2, (c[z]@Y).T)                     # Psi_L n y
            z = ix.get(schl(l-k))
            if z is not None: m2[4*i:4*i+4, 4*j:4*j+4] = np.kron(E2, (Y@c[z].conj().T).T)            # Psi_R y n^+
    D = np.block([[-G1.conj().T@m1@PL, G1.conj().T@kin@PR], [-G2.conj().T@kin.conj().T@PL, -G2.conj().T@m2@PR]])
    return np.sort(np.linalg.svd(D, compute_uv=False)), D.shape
gl = {n: tuple(x.shape[1] for x in raeume(n, wellen(0))) for n in ('Symmetrie', *REG)}
print('     ueberall gleiche Moden je Paar (Psi_L, Psi_R | Gleichung 1, Gleichung 2):', gl)
check('Zahl der ueberall gleichen Moden wie in der Tabelle im Anhang', gl == {'Symmetrie': (4, 4, 4, 4), 'A, beide Indizes': (4, 2, 0, 0), 'A, nur erster': (4, 0, 4, 0),
      'AB, nur erster': (0, 0, 0, 0), 'AB, beide Indizes': (2, 2, 2, 2)})
x4 = E4[0]; n0 = rng.normal(size=4); n0 /= np.linalg.norm(n0)
w = werte('Symmetrie', n0)[0]
check('Symmetrie: beliebige Richtung ueberall gleich; Massen y v, je Teilchen vier Zustaende (links und rechts je zwei Spinrichtungen), keine Mode ohne Masse',
      np.allclose(w[:8], [y2]*4+[y1]*4) and w[8] > 2*pi, np.round(w[8], 3))
w = werte('A, nur erster', n0)[0]
check('A setzt Orte gleich, dreht nur den ersten Index: Massen y v, je Teilchen beide Spinrichtungen; danach erst 2 pi/L_T',
      np.allclose(w[:4], [y2]*2+[y1]*2) and w[4] > 2*pi)
nu = [(lambda z: z[1][1]-int((z[0] > 1e-8).sum()))(werte('A, beide Indizes', seed=i)) for i in range(3)]
check('A setzt Orte gleich, dreht beide Indizes: je Paar sechs, je Teilchen drei Moden ohne Masse, bei drei Zufallsverlaeufen des Felds', nu == [6]*3, nu)
w = werte('AB, nur erster', n0)[0]
check('A B setzt Orte gleich, dreht nur den ersten Index: kein leichtes Teilchen, kleinste Masse mindestens 2 pi/L_T', w[0] >= 2*pi and w[0] < 2*pi*1.01, f'{w[0]/2/pi:.4f} * 2 pi/L_T')
w = werte('AB, beide Indizes', x4)[0]; PL0 = raeume('AB, beide Indizes', wellen(0))[0]; oben = np.kron(E2, (E2/2+T3).T)
check('A B setzt Orte gleich, dreht beide Indizes: mit der Richtung x4 hat jedes Teilchen die Masse y v, aber je Haendigkeit nur eine Spinrichtung',
      np.allclose(w[:4], [y2]*2+[y1]*2) and w[4] > 2*pi and np.isclose(np.trace(PL0.conj().T@oben@PL0).real, 1))

print('--- 3 Beweisschritte')
drehT3 = lambda n, th: M2(n)@(lambda e, V: V@np.diag(np.exp(-1j*th*2*e))@V.conj().T)(*np.linalg.eigh(T3))     # Hyperladungsdrehung exp(i th Y) auf n (Y = 2 T3R)
ns = rng.normal(size=(200, 4))
check('Satz 1: n q ist fuer jede Richtung dasselbe wie eine Hyperladungsdrehung um 120 Grad; die Laenge bleibt', all(np.allclose(M2(qm(n, q)), drehT3(n, 2*pi/3))
      and np.isclose(np.linalg.norm(qm(n, q)), np.linalg.norm(n)) for n in ns))
check('Satz 2: an einem Fixpunkt verlangt n = n q die Null (1-A umkehrbar, det = 9)', np.isclose(np.linalg.det(E4-A), 9))
check('Satz 2: jede Dreiergruppe von Wellen gibt gleich viele Loesungen wie Bedingungen; der Unterschied kommt allein von den gleichmaessigen Moden',
      all(x.shape[1] == gl['A, beide Indizes'][i]+4*len(nz)/3 for i, x in enumerate(raeume('A, beide Indizes', ks))))
sp2 = lambda l, r: int(np.rint(np.trace(np.eye(4)+np.kron(l, r.conj())).real/2))    # ueberall gleiche Moden mit psi = l psi r^+ unter x -> -x
check('Punktspiegelung (Dok. 411): gaelten x und -x als derselbe Ort und drehte sie beide Indizes, so blieben je Teilchen vier Moden ohne Masse, und die Richtung wechselte das Vorzeichen',
      [sp2(E2, E2), sp2(-E2, -E2), sp2(E2, -E2), sp2(-E2, E2)] == [4, 4, 0, 0] and np.allclose(E2@M2(n0)@(-E2).conj().T, -M2(n0)))
su = lambda: (lambda x: x/np.sqrt(np.linalg.det(x)))(M2(rng.normal(size=4)))
check('Satz 2 (c): aus cL n cR^+ = n folgt cR = n^-1 cL n; dreht links nichts, so dreht rechts nichts',
      all(np.allclose(g@N@np.linalg.inv(np.linalg.inv(N)@g@N), N) and np.isclose(np.trace(np.linalg.inv(N)@g@N), np.trace(g)) for g, N in ((su(), M2(rng.normal(size=4))) for _ in range(100))))
# Gegenprobe zu Satz 2 (c): alle Drehungen aus T3L, T3R (Drittel) und B-L (Neuntel) an A und auf zwei Rundwegen
K_, A_, J_ = np.array(list(itertools.product(range(3), range(3), range(9)))).T
ph = {'uL': 3*K_+J_, 'dL': -3*K_+J_, 'uR': 3*A_+J_, 'dR': -3*A_+J_, 'nL': 3*K_-3*J_, 'eL': -3*K_-3*J_, 'nR': 3*A_-3*J_, 'eR': -3*A_-3*J_}
I_ = np.array(list(itertools.product(range(81), repeat=3)), dtype=np.int32); alle = lambda x: ((x % 9)[I_] == 0).all(1)
gut = np.all([alle(3*x) for x in ph.values()], 0) & alle(6*K_) & alle(3*K_+3*A_) & alle(-3*K_+3*A_)
check('Satz 2 (c), Gegenprobe: 531 441 Regeln, 27 erfuellen alles, in keiner spuert der rechte zweite Index etwas', len(I_) == 531441 and gut.sum() == 27 and (gut & ~alle(6*A_)).sum() == 0)
lo = [(k, a, j, z) for k, a, j, z in itertools.product(range(3), range(3), range(9), range(3)) if (3*k+3*a) % 9 == 0 or (3*a-3*k) % 9 == 0]
lo = [x for x in lo if all(v % 9 in (3, 6) for v in ([sg*3*c+x[2]+3*x[3] for c in x[:2] for sg in (1, -1)]+[sg*3*c-3*x[2] for c in x[:2] for sg in (1, -1)]))]
check('Satz 3 (b): unter A B ist das Mitdrehen um 120 Grad links und rechts die einzige Regel ohne eigene Phasen', len(lo) == 12 and all(k and a and (j+3*z) % 9 == 0 and j % 3 == 0 for k, a, j, z in lo))
fx = [v for v in np.linalg.eigh((AB-E4).T@(AB-E4))[1].T[:2]]
check('Satz 3 (c): fest bleiben nur Richtungen aus x4 und der Achse (1,1,1), und jede davon ist bis auf eine Hyperladungsdrehung x4',
      fest(AB) == 2 and all(abs(v[1]-v[2])+abs(v[2]-v[3]) < 1e-9 for v in fx) and all(np.allclose(drehT3(x4, -t), M2(np.cos(t)*x4+np.sin(t)*u1)) for t in (.3, 1.1, 2.5)))

wv = [k for k in ks if np.allclose(A@k, k)], [k for k in ks if np.allclose(AB@k, k)]
check('Windungszahlen: als Symmetrie alle vier; unter A geht nur die Welle ohne Windung in sich ueber, unter A B die einer Ebene, also zwei',
      np.linalg.matrix_rank(np.array(ks)) == 4 and [len(wv[0]), np.linalg.matrix_rank(np.array(wv[1]))] == [1, 2] and fest(A) == 0 and fest(AB) == 2)
bew = [(t, np.linalg.solve(E4-A, t)) for t in G.T]
check('Wege: jede Bewegung x -> x q + t hat einen Fixpunkt, und die Verschiebung um t ist das Produkt zweier Drehungen um Fixpunkte',
      all(np.allclose(A@p+t, p) for t, p in bew) and all(np.allclose(A@(np.linalg.inv(A)@x_)+t, x_+t) for (t, p), x_ in zip(bew, rng.normal(size=(4, 4)))))
PB = raeume('AB, beide Indizes', ks)[0]; TO = np.zeros((len(ks),)*2); TO[[ix[schl(AB@k)] for k in ks], range(len(ks))] = 1; om = np.exp(2j*pi/3); IX = np.kron(qB, qB.conj())
Po = lambda m: np.kron(sum(om**(-m*j)*np.linalg.matrix_power(TO, j) for j in range(3))/3, E4); Pi_ = lambda m: np.kron(np.eye(len(ks)), sum(om**(-m*j)*np.linalg.matrix_power(IX, j) for j in range(3))/3)
gew = np.array([[np.linalg.norm(Po(a)@Pi_(b)@PB) for b in range(3)] for a in range(3)])
check('Sektoren: setzen A und B Orte gleich, so liegt die Sorte des Ortsteils durch die Phase der Indizes fest; als Symmetrie sind alle Verbindungen moeglich',
      all((g > 1e-9).sum() <= 1 for g in gew.T) and (gew > 1e-9).any(0).all() and all(np.linalg.norm(Po(a)@Pi_(b)) > 1 for a in range(3) for b in range(3)))

print('--- 4 B-L modulo 3 und Majorana')
h, d = F(1, 2), F(1, 3); mod = lambda x: x-(x.numerator//x.denominator)
TE = {'nu_L': (h, 0, -1), 'e_L': (-h, 0, -1), 'u_L': (h, 0, d), 'd_L': (-h, 0, d), 'nu_R': (0, h, -1), 'e_R': (0, -h, -1), 'u_R': (0, h, d), 'd_R': (0, -h, d),
      'Richtung': (-h, h, 0), 'W links': (1, 0, 0), 'W rechts': (0, 1, 0)}
TE = {k: tuple(F(x) for x in v) for k, v in TE.items()}; Yh = lambda f: 2*f[1]+f[2]; Ql = lambda f: f[0]+f[1]+f[2]/2; BL = lambda f: f[2]
inA = lambda f: F(2, 3)*f[1]; inAB = lambda f: F(2, 3)*(f[0]+f[1])
check('A am zweiten Index ist eine Hyperladungsdrehung mal exp(-2 pi i (B-L)/3), A B eine Ladungsdrehung mal demselben Faktor, fuer alle Teilchen',
      all(mod(inA(f)-Yh(f)/3+BL(f)/3) == 0 and mod(inAB(f)-F(2, 3)*Ql(f)+BL(f)/3) == 0 for f in TE.values()))
check('danach steht die Richtung still, der Majorana-Term des rechten Neutrinos (zweimal B-L = -1) bekommt 2/3 und ist verboten', BL(TE['Richtung']) == 0 and mod(-2*BL(TE['nu_R'])/3) == F(2, 3)
      and Yh(TE['nu_R']) == 0 == Ql(TE['nu_R']))
check('ein zweites Vakuumfeld mit B-L = 1 oder 2 ist selbst nicht fest: es hebt das Verbot auf; mit B-L = 3 bliebe es', mod(-F(1)/3) != 0 and mod(-F(2)/3) != 0 and mod(-F(3)/3) == 0)

print('--- 5 Welche Drehungen Kraefte sein koennen')
o = np.zeros((2, 2)); bl = lambda a, b: np.block([[a, o], [o, b]]); so4 = [bl(x/2, o) for x in s]+[bl(o, x/2) for x in s]
def bleibt(a, b): P = bl(a, b); M = 2*np.array([[np.trace(g@P@x@P.conj().T).real for x in so4] for g in so4]); return int(np.isclose(np.linalg.eigvals(M), 1).sum())
wu = [np.array(v) for v in itertools.product((-1, 0, 1), repeat=4) if sum(map(abs, v)) == 2]
okt = len({min(tuple(np.rint(np.linalg.matrix_power(A, j)@v).astype(int)) for j in range(3)) for v in wu})
check('mit A vertauschen acht Drehungen der Farbe, drei links, eine rechts: zwoelf; mit B-L dreizehn; ohne A am zweiten Index fuenfzehn', okt == 8 and (okt+bleibt(E2, qb), okt+bleibt(E2, qb)+1, okt+bleibt(E2, E2)+1) == (12, 13, 15))
check('unter A B bekommen linkes und rechtes W dieselbe Phase: die Dreiheit unterscheidet sie nicht', mod(inAB(TE['W links'])) == mod(inAB(TE['W rechts'])) == F(2, 3) and bleibt(qB, qB) == 2)
check('Drehungen aus T3L, T3R und B-L vertauschen untereinander: keine Lesart nimmt T3R oder B-L weg', all(np.allclose(x@y, y@x) for x in (bl(T3, o), bl(o, T3)) for y in (bl(qB, qB), bl(E2, qb))))
ew = lambda L, x: int(np.isclose(np.linalg.eigvals(L)*np.exp(2j*pi*x), 1).sum())
check('ein Kraftfeld traegt eine Traegerrichtung: setzt A Orte gleich, hat keines ohne innere Phase eine ueberall gleiche Mode; unter A B sind es zwei Richtungen', ew(A, 0) == 0 and ew(AB, 0) == 2)
def terme(acht):                                                                 # Massenterme X(n), die unter linker und rechter Drehung mitgehen
    b4 = [M2(e) for e in E4]; bas = b4+([1j*x for x in b4] if acht else []); N = len(bas); W = []
    ko = lambda m: np.linalg.lstsq(np.array([np.r_[b.real.ravel(), b.imag.ravel()] for b in bas]).T, np.r_[m.real.ravel(), m.imag.ravel()], rcond=None)[0]
    for _ in range(4): g, k = su(), su(); W.append(np.kron(E4, np.array([ko(g@b@k.conj().T) for b in bas]))-np.kron(np.kron(g, k.conj()), np.eye(N)))
    return 4*N-np.linalg.matrix_rank(np.vstack(W), tol=1e-9)
check('volle rechte Drehung: mit einem Higgs-Paar (vier Komponenten) gibt es einen einfachen Massenterm, also m_u = m_d; mit zwei Paaren zwei', (terme(0), terme(1)) == (1, 2))
a_, b_, h_ = [rng.normal(size=2)+1j*rng.normal(size=2) for _ in range(3)]; N_ = M2(rng.normal(size=4)); tt = lambda a, N, h, b: a.conj()@N@h*(h.conj()@b)
check('mit dem zweiten Vakuumfeld h ist auch q_L^+ n h h^+ q_R erlaubt und trennt beide', all(np.isclose(tt(a_, N_, h_, b_), tt(g@a_, g@N_@k.conj().T, k@h_, k@b_)) for g, k in ((su(), su()) for _ in range(30))))

print('--- 6 Rechte Drehung und zweites Vakuumfeld')
EP = 1.220890e19; xi = 4/30000 if not FALSCH else 4/29000; v0 = 246.21965; MT, MH, AS, MW, MZ = 172.57, 125.20, .1180, 80.3692, 91.1876; ET = 2*pi*xi*EP; lP = 1.616255e-35
L1 = 1/(16*pi**2)
def beta(t, x, nl=3):
    """Standardmodell, d/d ln mu von (g', g, g_s, y_t, lambda), V = lambda |H|^4; drei Schleifen nach arXiv:1307.3536, Anhang B"""
    gp, g, c, y, l = x; p, w_, r, z = gp*gp, g*g, c*c, y*y; a = 5/3*p; K2, K3 = L1*L1, L1**3
    dp = L1*gp*p*41/6; dg = -L1*g*w_*19/6; dc = -7*L1*c*r; dy = L1*y*(4.5*z-17/12*p-9/4*w_-8*r)
    dl = L1*(24*l*l+12*l*z-6*z*z-3*l*(3*w_+p)+3/8*(2*w_*w_+(w_+p)**2))
    if nl > 1:
        dp += K2*gp*p*(199/18*p+9/2*w_+44/3*r-17/6*z); dg += K2*g*w_*(3/2*p+35/6*w_+12*r-3/2*z); dc += K2*c*r*(11/6*p+9/2*w_-26*r-2*z)
        dy += K2*y*(-12*z*z+z*(131/16*p+225/16*w_+36*r-12*l)+1187/216*p*p-3/4*p*w_+19/9*p*r-23/4*w_*w_+9*w_*r-108*r*r+6*l*l)
        dl += K2*(-312*l**3-144*l*l*z-3*l*z*z+30*z**3+80*l*z*r+45/2*l*z*w_+85/6*l*z*p-32*z*z*r-8/3*z*z*p-9/4*z*w_*w_+21/2*z*w_*p-19/4*z*p*p
              +l*l*(108*w_+36*p)-73/8*l*w_*w_+39/4*l*w_*p+629/24*l*p*p+305/16*w_**3-289/48*w_*w_*p-559/48*w_*p*p-379/48*p**3)
    if nl > 2:
        dp += gp*a*K3*(z*(189*z/16-29*r/5-471*w_/32-2827*a/800)+l*(-9*l/5+9*w_/10+27*a/50)+297*r*r/5+789*w_*w_/64-388613*a*a/24000-3*r*w_/5-137*r*a/75+123*w_*a/160)
        dg += g*w_*K3*(z*(147*z/16-7*r-729*w_/32-593*a/160)+l*(-3*l+1.5*w_+.3*a)+81*r*r+324953*w_*w_/1728-5597*a*a/1600+39*r*w_-r*a/5+873*w_*a/160)
        dc += c*r*K3*(z*(15*z-40*r-93*w_/8-101*a/40)+65*r*r/2+109*w_*w_/8-523*a*a/120+21*r*w_+77*r*a/15-3*w_*a/40)-2472.28*c*r**4*L1**4
        dy += y*K3*(z*z*(58.6028*z+198*l-157*r-1593*w_/16-2437*a/80)+l*z*(15*l/4+16*r-135*w_/2-127*a/10)+z*(363.764*r*r+16.990*w_*w_-24.422*a*a+48.370*r*w_+18.074*r*a+34.829*a*w_)
              +l*l*(-36*l+45*w_+9*a)+l*(-171*w_*w_/16-1089*a*a/400+117*a*w_/40)-619.35*r**3+169.829*w_**3+16.099*a**3+73.654*r*r*w_-15.096*r*r*a-21.072*r*w_*w_-22.319*r*a*a
              -321*r*w_*a/20-4.743*w_*w_*a-4.442*w_*a*a)
        dl += 2*K3*(l**3*(6011.35*l+873*z-387.452*w_-77.490*a)+l*l*z*(1768.26*z+160.77*r-359.539*w_-63.869*a)+l*l*(-790.28*w_*w_-185.532*a*a-316.64*w_*a)
              +l*z*z*(-223.382*z-662.866*r-5.470*w_-21.015*a)+l*z*(356.968*r*r-319.664*w_*w_-74.8599*a*a+15.1443*r*w_+17.454*r*a+5.615*w_*a)
              +l*w_*w_*(-57.144*r+865.483*w_+79.638*a)+l*a*a*(-8.381*r+61.753*w_+28.168*a)+z**3*(-243.149*z+250.494*r+74.138*w_+33.930*a)
              +z*z*(-50.201*r*r+15.884*w_*w_+15.948*a*a+13.349*r*w_+17.570*r*a-70.356*w_*a)+z*r*(16.464*w_*w_+1.016*a*a+11.386*w_*a)+z*w_*w_*(62.5*w_+13.041*a)
              +z*a*a*(10.627*w_+11.117*a)+r*(7.536*w_**3+.663*a**3+1.507*w_*w_*a+1.105*w_*a*a)-114.091*w_**4-1.508*a**4-37.889*w_**3*a+6.5*w_*w_*a*a-1.543*w_*a**3)
    return [dp, dg, dc, dy, dl]
def lauf(E, mt=MT, mh=MH, as_=AS, mw=MW, nl=3, dicht=False):                     # Startwerte bei m_t nach arXiv:1307.3536, Gl. 55-60
    a, b, c, e = mt-173.34, mh-125.15, (as_-.1184)/.0007, (mw-80.384)/.014
    x = [.35830+.00011*a-.00020*e, .64779+.00004*a+.00011*e, 1.1666+.00314*c-.00046*a, .93690+.00556*a-.00042*c, .12604+.00206*b-.00004*a]
    return solve_ivp(beta, (log(mt), log(E)), x, args=(nl,), method='DOP853', rtol=1e-10, atol=1e-13, dense_output=dicht)
x = lauf(1.2209e19, 173.34, 125.15, .1184, 80.384).y[:, -1]
check('Lauf trifft die Werte der Quelle bei der Planck-Energie', np.allclose([x[0]*(5/3)**.5, *x[1:]], [.6154, .5055, .4873, .3825, -.0143], atol=2e-4), ' '.join('%.4f' % z for z in x))
C3 = {1: 0, 3: 4/3}; C2 = lambda D: (D*D-1)/4
def koeff(FE, SK, u1q):                                                          # Felder (Farbe, links, rechts, U(1)); Weyl-Fermionen, komplexe Skalare; ein und zwei Schleifen
    cas = lambda f: np.array([C3[f[0]], C2(f[1]), C2(f[2]), u1q(f[3])]); ind = lambda f: cas(f)*f[0]*f[1]*f[2]/np.array([8, 3, 3, 1]); CG = np.array([3, 2, 2, 0.])
    b = -11/3*CG; M = np.diag(-34/3*CG**2)
    for f in FE: b = b+2/3*ind(f); M = M+np.outer(ind(f), 2*cas(f))+np.diag(10/3*CG*ind(f))
    for f in SK: b = b+1/3*ind(f); M = M+np.outer(ind(f), 4*cas(f))+np.diag(2/3*CG*ind(f))
    return b, M
b, M = koeff([(3, 2, 1, 1/6), (3, 1, 1, 2/3), (3, 1, 1, 1/3), (1, 2, 1, 1/2), (1, 1, 1, 1)]*3, [(1, 2, 1, 1/2)], lambda z: .6*z*z); i3 = [3, 1, 0]
check('Beiwerte des Laufs am Standardmodell geprueft', np.allclose(b[i3], [4.1, -19/6, -7]) and np.allclose(M[np.ix_(i3, i3)], [[3.98, 2.7, 8.8], [.9, 35/6, 12], [1.1, 4.5, -26]]))
GEN = [(3, 2, 1, 1/3), (3, 1, 2, 1/3), (1, 2, 1, 1), (1, 1, 2, 1)]*3; PAAR = (1, 2, 2, 0)
SKA = {'ohne zweites Vakuumfeld': [PAAR], 'rechtes Dublett': [PAAR, (1, 1, 2, 1)], 'rechtes Triplett': [PAAR, (1, 1, 3, 2)], 'je ein eigenes Dublett': [(1, 2, 1, 1), (1, 1, 2, 1)]}
def oben(sk, sm, lnMR, lnE, aR=None, nl=2):                                       # 1/alpha (Farbe, links, rechts, B-L) bei lnE
    b, M = koeff(GEN, SKA[sk], lambda z: 3/8*z*z); x = sm.sol(lnMR); a1, a2, a3 = [4*pi/z for z in (5/3*x[0]**2, x[1]**2, x[2]**2)]; aR = a2 if aR is None else aR
    return solve_ivp(lambda t, u: -(b/(2*pi)+(nl > 1)*(M@(1/u))/(8*pi*pi)), (lnMR, lnE), [a3, a2, aR, (a1-.6*aR)/.4], rtol=1e-10, atol=1e-10).y[:, -1]
def treff(sk, mt=MT, as_=AS, dU=(0, 0, 0), nl=2, nsm=3):                          # alle vier gleich am Treffpunkt; dU: Schwellen dort
    sm = lauf(3e18, mt=mt, as_=as_, nl=nsm, dicht=True)
    def f(z): u = oben(sk, sm, z[0], z[1], z[2], nl); return [u[0]-u[1]-dU[0], u[2]-u[1]-dU[1], u[3]-u[1]-dU[2]]
    for st in ((24.5, 37.5, 38.), (22., 37.5, 37.), (27., 37., 40.)):
        z, _, ier, _ = fsolve(f, st, full_output=True)
        if ier == 1 and max(map(abs, f(z))) < 1e-6: return np.exp(z[0]), np.exp(z[1]), oben(sk, sm, z[0], z[1], z[2], nl)[1]
    return (np.nan,)*3
TR = {k: treff(k) for k in SKA}
for k, z in TR.items(): print('     %-24s M_R = %.2e  M_U = %.2e GeV  1/alpha = %.1f' % (k, *z))
print('     mit einer Schleife:', ', '.join('%s %.1e/%.1e' % (k, *treff(k, nl=1, nsm=1)[:2]) for k in list(SKA)[:3]))
check('M_R = 1,1e11 ohne, 6,5e10 mit rechtem Dublett, 3,0e9 GeV mit rechtem Triplett', all(abs(TR[k][0]/z-1) < .03 for k, z in zip(SKA, (1.1e11, 6.5e10, 3.0e9))))
check('M_U = 1,5 bis 1,8e16 GeV, ueber der Protonengrenze 5e15', all(1.45e16 < TR[k][1] < 1.80e16 for k in list(SKA)[:3]))
TB = [(TR_, bl_) for TR_ in (h, F(1), F(3, 2), F(2), F(5, 2)) for bl_ in range(1, 7) for m_ in [-F(bl_)/2] if abs(m_) <= TR_ and (TR_-m_).denominator == 1]
check('kleinstes Vakuumfeld mit Y = 0 und durch drei teilbarem B-L: vier rechte Zustaende, B-L = 3', min(x for x in TB if x[1] % 3 == 0) == (F(3, 2), 3) and TB[:2] == [(h, 1), (F(1), 2)])
SK4 = {**SKA, 'rechtes Viererfeld': [PAAR, (1, 1, 4, 3)]}; bv = {k: koeff(GEN, x, lambda z: 3/8*z*z)[0] for k, x in SK4.items()}; sm4 = lauf(3e18, dicht=True)
def spanne(MR, Emin, gitter, nl=2):                                              # kleinster Abstand (+-) der vier Werte 1/alpha fuer ein festes M_R, Treffpunkt ueber Emin
    bb, MM = koeff(GEN, SK4['rechtes Viererfeld'], lambda z: 3/8*z*z); x = sm4.sol(log(MR)); a1, a2, a3 = [4*pi/z for z in (5/3*x[0]**2, x[1]**2, x[2]**2)]; best = 9.
    for aR in gitter:
        so_ = solve_ivp(lambda t, u: -(bb/(2*pi)+(nl > 1)*(MM@(1/u))/(8*pi*pi)), (log(MR), log(3e17)), [a3, a2, aR, (a1-.6*aR)/.4], rtol=1e-8, atol=1e-8, dense_output=True)
        U = so_.sol(np.linspace(log(Emin), log(3e17), 1500)); best = min(best, ((U.max(0)-U.min(0))/2).min())
    return best
def einfach(k):                                                                  # eine Schleife oberhalb M_R: linear, M_R aus der Bedingung fuer die Hyperladung
    b_ = bv[k]/(2*pi)
    def f(l): x = sm4.sol(l); a1, a2, a3 = [4*pi/z for z in (5/3*x[0]**2, x[1]**2, x[2]**2)]; L = (a3-a2)/(b_[0]-b_[1]); U = a2-b_[1]*L; return a1-U-(.6*b_[2]+.4*b_[3])*L
    return np.exp(brentq(f, log(5), log(1e14)))
m4 = einfach('rechtes Viererfeld'); s1, s2 = spanne(MZ, 1e13, np.arange(38.6, 39, .02)), spanne(6000, 5e15, np.arange(38.3, 38.8, .02))
check('Viererfeld: 3/5 b_R + 2/5 b_BL = -0,2, 0, 0,8 und 2,6; in erster Ordnung M_R = 52 GeV; in zweiter bleiben ab M_Z mindestens +-0,2, bei 6 TeV +-0,77',
      np.allclose([.6*bv[k][2]+.4*bv[k][3] for k in ('ohne zweites Vakuumfeld', 'rechtes Dublett', 'rechtes Triplett', 'rechtes Viererfeld')], [-.2, 0, .8, 2.6]) and np.allclose(bv['rechtes Viererfeld'], [-7, -3, -4/3, 8.5])
      and abs(m4/52-1) < .03 and abs(s1-.208) < .003 and abs(s2-.766) < .003 and spanne(150, 1e13, [38.8]) > s1, '%.1f GeV, %.3f, %.3f' % (m4, s1, s2))
ver = [treff('rechtes Dublett', dU=x)[0] for x in ((1.6, 0, 0), (-1.6, 0, 0), (0, 0, 1.6), (0, 0, -1.6))]; vert = [treff('rechtes Triplett', dU=x)[0] for x in ((1.6, 0, 0), (-1.6, 0, 0))]
check('Schwellen am Treffpunkt von 1,6 in 1/alpha verschieben M_R um bis zum Sechsfachen (Dublett) und um mehr als das Zehnfache (Triplett)',
      5 < max(ver)/TR['rechtes Dublett'][0] < 6 and 5 < TR['rechtes Dublett'][0]/min(ver) < 6 and max(vert)/TR['rechtes Triplett'][0] > 10, ' '.join('%.1e' % z for z in ver+vert))
check('Traeger: L_T = l_P/xi = 1,2e-31 m, erste Welle 2 pi/L_T = 2 pi xi E_P = 1,0e16 GeV', abs(ET/1.02e16-1) < .005 and abs(lP/xi/1.212e-31-1) < .002, f'{ET:.3e} GeV, {lP/xi:.3e} m')
sm = lauf(3e18, dicht=True); lt = log(ET); lu = brentq(lambda l: (lambda u: u[0]-u[1])(oben('ohne zweites Vakuumfeld', sm, lt, l)), lt, log(1e19)); u = oben('ohne zweites Vakuumfeld', sm, lt, lu); lue = .4*(u[1]-u[3])
check('wuerde die rechte Drehung erst dort frei, so fehlten der Hyperladung rund acht Einheiten in 1/alpha', 7.8 < lue < 8.8, f'{lue:.1f} von {u[1]:.0f}')
check('das ist 160 000-mal (Dublett) und gut drei Millionen Mal (Triplett) ueber M_R', 1.5e5 < ET/TR['rechtes Dublett'][0] < 1.65e5 and 3.2e6 < ET/TR['rechtes Triplett'][0] < 3.6e6, '%.2e %.2e' % (ET/TR['rechtes Dublett'][0], ET/TR['rechtes Triplett'][0]))

print('--- 7 Groesse von v')
r0 = v0/EP; abw = lambda f: 100*(f/r0-1)
check('xi^4/(5 pi) liegt 0,23 % unter, 2 xi^4/pi^3 (Zahl der D_4-Punkte, Dok. 045) 1,09 % ueber dem Messwert', abs(abw(xi**4/5/pi)+.23) < .01 and abs(abw(2*xi**4/pi**3)-1.09) < .01, '%.2f %.2f' % (abw(xi**4/5/pi), abw(2*xi**4/pi**3)))
N, z, c0, eps = sp.symbols('N z c0 eps', positive=True)
ex = [sp.simplify(sp.diff(sp.log(sp.solve(c0*z**(2*k)-eps/N, z)[0]), N)*N) for k in (1, 2, 3)]
check('E_P auf N = f^4 Punkte verteilt, oertliches Potential c |n|^(2k): |n| faellt wie N^(-1/2k), also xi^2, xi, xi^(2/3), nie xi^4', ex == [-sp.Rational(1, 2), -sp.Rational(1, 4), -sp.Rational(1, 6)]
      and [-4*e for e in ex] == [2, 1, sp.Rational(2, 3)], f'xi^2 E_P = {xi**2*EP:.1e}, xi E_P = {xi*EP:.1e}, xi^4 E_P = {xi**4*EP:.1e} GeV')
check('auch der Massenterm verduennt: mu^2 = E_P^2/N gibt |n| = N^(-1/2)', sp.simplify(sp.solve(sp.diff(-(1/N)*z**2/2+c0*z**4/4, z), z)[0]*sp.sqrt(N*c0)) == 1)
check('den Exponenten 4 gaebe nur ein in |n| linearer Term', sp.solve(c0*z-eps/N, z)[0] == eps/(N*c0))
lam, Bk, Rr = sp.symbols('lambda B R', positive=True); V = lam/4*z**4+Bk*z**4*(sp.log(z**2*Rr**2)-sp.Rational(1, 2)); so = sp.solve(sp.simplify(sp.diff(V, z)/z**3), z)
check('laufende Kopplung: v R = exp(-lambda/8B), beliebig klein; der Traeger verlangt v L_T = 1,5e-13', sp.simplify(so[0]*Rr-sp.exp(-lam/(8*Bk))) == 0 and abs(v0/(xi*EP)/1.51e-13-1) < .01, f'{v0/(xi*EP):.2e}')
def vorrat(a, b, k, exps, nurzahl):
    S = set()
    for i in range(1, a+1):
        for j in range(1, b+1):
            if gcd(i, j) > 1 or (nurzahl and i > 1 and j > 1): continue
            for m in range(-k, k+1):
                for p in exps: S.add(round(log(i/j)+m*log(pi)+float(p)*log(xi), 12))
    return np.array(sorted(S))
def deckung(X, lo, hi, t):                                                       # Anteil der Zahlen zwischen e^lo und e^hi, die naeher als t an einer Formel liegen
    X = X[(X > lo-t) & (X < hi+t)]; S = 0; e = lo
    for a, b in zip(np.maximum(X-t, lo), np.minimum(X+t, hi)): S += max(0, b-max(a, e)); e = max(e, b)
    return S/(hi-lo)
GZ = [F(i) for i in range(1, 8)]; HD = sorted({*GZ}|{F(i, 2) for i in range(2, 15)}|{F(i, 3) for i in range(3, 22)}); tol = abs(log(xi**4/5/pi/r0)); zl = []
for nm, X in (('eine Zahl bis 10, hoechstens ein pi, ganze Exponenten', vorrat(10, 10, 1, GZ, True)), ('dasselbe mit halben und drittel Exponenten', vorrat(10, 10, 1, HD, True)),
              ('Bruch bis 10/10, pi^-3 bis pi^3, halbe und drittel Exponenten', vorrat(10, 10, 3, HD, False)), ('Bruch bis 25/25 ohne pi, halbe und drittel Exponenten', vorrat(25, 25, 0, HD, False))):
    zl.append((len(X), int((abs(X-log(r0)) <= tol+1e-12).sum()), 100*deckung(X, log(1e-18), log(1e-16), tol))); print('     %-62s %6d Formeln, %d so gut wie xi^4/(5 pi), Zufallszahl trifft mit %.0f %%' % (nm, *zl[-1]))
check('Zaehlung: 399, 1425, 11025, 9975 Formeln; eine Zufallszahl trifft ebenso gut mit 2, 13, 60, 69 %', [x[0] for x in zl] == [399, 1425, 11025, 9975] and [round(x[2]) for x in zl] == [2, 13, 60, 69] and [x[1] for x in zl] == [1, 1, 2, 1])
check('5/4 xi^(13/3) trifft auf 0,08 %, besser als xi^4/(5 pi), ohne einen Grund', abs(abw(1.25*xi**(13/3))-.08) < .01, '%.3f' % abw(1.25*xi**(13/3)))
kH, kK = 8*pi**1.5*xi**.5, 11/8*(288/2113)**.5
vs = np.array([.51099895e-3/(4/3*xi**1.5), .1056583755/(16/5*xi), 1.77693/(25/9*xi**(2/3)), MH/kH, MZ/(288/2113)**.5, MT/(121/64*(288/2113)**.5)]); str_ = 100*(vs/v0).std(ddof=1)
check('eine Masse und xi geben v = 248,9 (e), 247,6 (mu), 245,1 (tau), 243,4 (Higgs), 247,0 (Z), 247,2 (Top); Streuung 0,8 %', np.allclose(vs, [248.93, 247.64, 245.10, 243.40, 247.00, 247.24], atol=.06) and abs(str_-.8) < .03, f'{str_:.2f} %')
check('daraus der Faktor N in v = E_P xi^4/((pi/2) N): 9,87 bis 10,02 bei den Leptonen; 10 und pi^2 = 9,87 lassen sich so nicht trennen', np.allclose([EP*xi**4/(pi/2)/z for z in vs[:3]], [9.868, 9.920, 10.022], atol=2e-3))
g23 = np.exp(brentq(lambda t: (lambda x: x[1]-x[2])(sm.sol(t)), log(1e14), log(1e18)))
check('Vergleich: im Standardmodell sind starke und schwache Kraft bei 2,9e16 GeV gleich stark, beim Dreifachen von 2 pi xi E_P', abs(g23/2.93e16-1) < .02 and 2.8 < g23/ET < 2.95, f'{g23:.2e}, {g23/ET:.2f}')

print('--- 8 Masse des Higgs-Teilchens')
L_, R_, m_, l0, lp = sp.symbols('L R m lambda0 lambdap', positive=True); V = -m_**2*(L_+R_)+l0/2*(L_+R_)**2+lp*L_*R_
Rs = sp.solve(sp.diff(V, R_), R_)[0]; Ve = sp.expand(sp.simplify(V.subs(R_, Rs))); R0 = m_**2/l0
check('Potential, links und rechts gleich: nach dem Herausrechnen des rechten Felds Massenterm lambda\' R0 und Selbstkopplung -lambda\'(1+lambda\'/2 lambda0)',
      sp.simplify(Ve.coeff(L_, 1)-lp*R0) == 0 and sp.simplify(Ve.coeff(L_, 2)+lp*(1+lp/(2*l0))) == 0)
MRd = TR['je ein eigenes Dublett'][0]; check('dafuer ist lambda\' hoechstens rund v^2/M_R^2 = 5e-17, die Selbstkopplung bei M_R also null', abs(v0**2/MRd**2/5e-17-1) < .05, f'{v0**2/MRd**2:.1e}')
def schwelle(x):                                                                 # Rest der Selbstkopplung bei M_R, arXiv:1902.07726
    gp, g, _, y, _ = x; g2 = g*g+gp*gp; e = np.e
    return -3/(8*pi**2)*y**4*log(e/y)+3/(128*pi**2)*g2*g2*log(e/(g2/2)**.5)+3/(64*pi**2)*g**4*log(e/(g/2**.5))
def mHiggs(MR, th=1, mt=MT, as_=AS):
    def f(mh): x = lauf(MR, mt=mt, mh=mh, as_=as_).y[:, -1]; return x[4]-th*schwelle(x)
    return brentq(f, 90, 170, xtol=1e-3)
m0, m1 = mHiggs(MRd, 0), mHiggs(MRd); sr = schwelle(lauf(MRd, mh=m1).y[:, -1])
check('je ein eigenes Dublett links und rechts: M_R = 3,5e10, M_U = 3,0e16 GeV; m_H = 125,1 ohne und 124,2 GeV mit Rest an der Schwelle', abs(MRd/3.48e10-1) < .02 and abs(TR['je ein eigenes Dublett'][1]/3.0e16-1) < .02 and abs(m0-125.07) < .06 and abs(m1-124.24) < .06, f'{m0:.2f} {m1:.2f}, Rest {sr:.4f}')
dm = lambda **k: mHiggs(treff('je ein eigenes Dublett', **k)[0], 1, **{a: b for a, b in k.items() if a in ('mt', 'as_')})-m1
f1 = [dm(dU=(1.6, 0, 0)), dm(dU=(-1.6, 0, 0))]; f2 = [dm(dU=(0, 0, 1.6)), dm(dU=(0, 0, -1.6))]; f3 = dm(mt=MT+.5); f4 = dm(as_=AS+.0009)
ges = (np.mean(np.abs(f1))**2+np.mean(np.abs(f2))**2+f3**2+f4**2)**.5
check('Fehler: Schwellen am Treffpunkt 1,2 und 0,6, m_t (0,5 GeV) 0,9, alpha_s 0,6; zusammen 1,7 GeV', abs(ges-1.7) < .06 and np.allclose([np.mean(np.abs(f1)), np.mean(np.abs(f2)), abs(f3), abs(f4)], [1.2, .6, .9, .6], atol=.06), ' '.join('%+.2f' % z for z in (*f1, *f2, f3, f4))+f' -> {ges:.2f}')
check('Abstand zum Messwert 125,20 GeV: 0,6 Fehlerbreiten', abs(MH-m1)/ges < .65, f'{(m1/MH-1)*100:+.1f} %')
wege = {'Higgs-Weg, 8 pi^(3/2) sqrt(xi) v': kH*v0, '11/8 M_Z': 11/8*MZ, 'Spurregel': (v0**2/2-16/9*MZ**2)**.5, '11/8 und Spurregel, nur v': kK*v0}
check('andere Wege: 126,7 (Higgs-Weg), 125,4 (11/8), 124,6 (Spurregel), 125,0 GeV (beide aus v)', np.allclose(list(wege.values()), [126.66, 125.38, 124.61, 124.99], atol=.06), ' '.join('%.2f' % z for z in wege.values()))
check('Higgs-Weg gegen 11/8 mit Spurregel: m_H/v = 0,5144 gegen 0,5076, 1,3 % auseinander; nicht beide koennen genau sein', abs(kH-.5144) < 1e-4 and abs(kK-.5076) < 1e-4 and abs(kH/kK-1.0133) < 5e-4)
print(f'\n{n_ok}/{n_all} Pruefungen bestanden, {time.time()-T0:.0f} s'); sys.exit(n_ok != n_all)
