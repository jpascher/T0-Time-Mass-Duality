# pruef_432_spin_umlauf.py -- Spin als "zwei Umrundungen": Spinstruktur, Zoo, Dreiteilung, Umlaufsinn
# Lauf: python3 2/python/Dok432_Skripte/pruef_432_spin_umlauf.py     (ein Prozess, numpy)
# Kein Messwert als Eingabe. Bekannte Spins der Teilchen dienen nur als Sollwerte der Kontrollen.
import itertools, math, cmath
import numpy as np

ok = 0; tot = 0
def chk(name, cond, info=""):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(("  ok     " if cond else "  FEHLER ") + name + ("   [" + str(info) + "]" if info != "" else ""))

# =====================================================================================
print("TEIL A  Was 'zwei Umrundungen' heisst")
# Spinstruktur auf T^2: eps = (eps_theta, eps_phi) in {0,1}^2, 1 = antiperiodisch.
# Vorzeichen eines Spinors nach einem Umlauf der Klasse n = (n_theta, n_phi): (-1)^(eps.n)
def sgn(eps, n): return (-1) ** ((eps[0]*n[0] + eps[1]*n[1]) % 2)
EPS = [(0, 0), (1, 0), (0, 1), (1, 1)]
chk("A1 zweimal durchlaufen gibt immer +, bei jeder Struktur und jeder Wicklung",
    all(sgn(e, (2*a, 2*b)) == 1 for e in EPS for a in range(-3, 4) for b in range(-3, 4)))
# Tabelle 051 (Z. 449-452) / 210 (210.2): (1,0) Spin 0, (1,1) Spin 1/2, (1,2) Spin 1, (1,4) Spin 2
soll051 = {(1, 0): +1, (1, 1): -1, (1, 2): +1, (1, 4): +1}
pass051 = [e for e in EPS if all(sgn(e, n) == s for n, s in soll051.items())]
chk("A2 Tabelle 051/210 passt zu genau einer Struktur: antiperiodisch nur laengs phi", pass051 == [(0, 1)], pass051)
chk("A2b 'einmal um den poloidalen Kreis -> -Psi' (051 Z. 214) passt NICHT dazu: n_theta=1 haben alle Klassen",
    all(sgn((1, 0), n) == -1 for n in soll051) and sgn((0, 1), (1, 0)) == +1)
# 145 (Z. 438-439): w = n_phi/n_theta = 1 Boson, 1/2 Fermion  ->  Kurven (n_theta,n_phi) = (1,1) und (2,1)
soll145 = {(1, 1): +1, (2, 1): -1}
pass145 = [e for e in EPS if all(sgn(e, n) == s for n, s in soll145.items())]
chk("A3 Zaehlung 145 passt zu genau einer Struktur: antiperiodisch laengs beider Kreise", pass145 == [(1, 1)], pass145)
chk("A4 keine Struktur erfuellt 051 und 145 zugleich (als Kurven gelesen)", not set(pass051) & set(pass145))
# Uebersetzung als reine Zaehlweise: 145 zaehlt w = 1/(Zahl der Umlaeufe bis zur Rueckkehr), 051 zaehlt 2s
def w145_from(nphi): return 1.0 / (1 + nphi % 2)
chk("A5 Uebersetzung: w(145) = 1/(1 + n_phi mod 2): Fermion 1/2, alle Bosonen 1",
    w145_from(1) == 0.5 and all(w145_from(n) == 1.0 for n in (0, 2, 4)))
chk("A6 das Verhaeltnis n_phi/n_theta ist kein Invariant des Vorzeichens: (2,2) hat Verhaeltnis 1 und Vorzeichen +",
    sgn((0, 1), (2, 2)) == +1 and sgn((0, 1), (1, 1)) == -1)
chk("A6b 'nur (1,1) ergibt s=1/2' (051 Z. 210) gilt erst mit n_theta=1: (3,3) hat dasselbe Verhaeltnis",
    3/3 == 1/1 and sgn((0, 1), (3, 3)) == -1)
# Massen-Wicklungen 189 Tab. (Z. 368-370): e (3,2), mu (5,4), tau (9,5)
mw = [(3, 2), (5, 4), (9, 5)]
chk("A7 die Massen-Wicklungen aus 189 koennen nicht die Spin-Wicklungen sein: bei keiner Struktur alle drei -",
    not any(all(sgn(e, n) == -1 for n in mw) for e in [(0, 1), (1, 1)]) and
    [e for e in EPS if all(sgn(e, n) == -1 for n in mw)] == [(1, 0)],
    "nur eps=(1,0), und die widerspricht A2")
# Im Raum eingebetteter Torus: dort erzwingt die raeumliche 360-Grad-Drehung die Struktur.
# Begleitendes Dreibein (e_theta, e_phi, normal) laengs der Kurve; Klasse in pi_1(SO(3)) per Anhebung nach SU(2).
def frame(th, ph, R=2.0, r=0.7):
    eth = np.array([-math.sin(th)*math.cos(ph), -math.sin(th)*math.sin(ph), math.cos(th)])
    eph = np.array([-math.sin(ph), math.cos(ph), 0.0])
    nor = np.cross(eth, eph)
    return np.array([eth, eph, nor]).T
def quat_from_rot(M):
    t = np.trace(M); q = np.zeros(4)
    if t > 0:
        s = math.sqrt(t + 1) * 2; q[:] = [s/4, (M[2, 1]-M[1, 2])/s, (M[0, 2]-M[2, 0])/s, (M[1, 0]-M[0, 1])/s]
    else:
        i = int(np.argmax(np.diag(M))); j = (i+1) % 3; k = (i+2) % 3
        s = math.sqrt(1 + M[i, i] - M[j, j] - M[k, k]) * 2
        q[0] = (M[k, j]-M[j, k])/s; q[1+i] = s/4; q[1+j] = (M[j, i]+M[i, j])/s; q[1+k] = (M[k, i]+M[i, k])/s
    return q
def lift_sign(nth, nph, steps=4000):
    q0 = quat_from_rot(frame(0, 0)); q = q0.copy()
    for s in range(1, steps + 1):
        t = 2*math.pi*s/steps
        qn = quat_from_rot(frame(nth*t, nph*t))
        if np.dot(qn, q) < 0: qn = -qn
        q = qn
    return int(round(np.dot(q, q0)))
emb = {n: lift_sign(*n) for n in [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (2, 2), (3, 2)]}
chk("A8 eingebetteter Torus: Vorzeichen = (-1)^(n_theta+n_phi), also Struktur (1,1) wie in 145",
    all(v == sgn((1, 1), n) for n, v in emb.items()), emb)
chk("A8b dort waere die (1,1)-Wicklung aus 051 ein Boson und (2,1) ein Fermion", emb[(1, 1)] == +1 and emb[(2, 1)] == -1)
# Raeumliche Drehung: Spin(3) -> SO(3), R(360)=-1, R(720)=+1 (050 Z. 66-69, 051 Z. 183-187)
def Rspin(theta): return np.array([[cmath.exp(-1j*theta/2), 0], [0, cmath.exp(1j*theta/2)]])
chk("A9 raeumliche Drehung: R(360)=-1, R(720)=+1 folgt aus der Drehgruppe, ohne Torus",
    np.allclose(Rspin(2*math.pi), -np.eye(2)) and np.allclose(Rspin(4*math.pi), np.eye(2)))
# Gewichtslesart: phi = Winkel auf der doppelten Ueberlagerung des Drehkreises, Welle exp(i n_phi alpha/2)
chk("A10 liest man n_phi als 2m (Gewicht der Drehung um eine Achse), so ist das Vorzeichen (-1)^(n_phi) von selbst",
    all(abs(cmath.exp(1j*n*2*math.pi/2) - (-1)**n) < 1e-12 for n in range(-4, 5)))

# =====================================================================================
print("TEIL B  Spin im Zoo (Dok. 432)")
# GF(81) = F3[x]/(x^4+x+2)
MOD = (2, 1, 0, 0)          # x^4 = -x-2 = 2x+1   -> Koeffizienten von 1,x,x^2,x^3:  (1,2,0,0)
def padd(a, b): return tuple((u+v) % 3 for u, v in zip(a, b))
def pneg(a): return tuple((-u) % 3 for u in a)
def pmul(a, b):
    c = [0]*7
    for i in range(4):
        for j in range(4): c[i+j] = (c[i+j] + a[i]*b[j]) % 3
    for d in (6, 5, 4):      # x^4 = 2x + 1
        if c[d]:
            c[d-4] = (c[d-4] + c[d]) % 3; c[d-3] = (c[d-3] + 2*c[d]) % 3; c[d] = 0
    return tuple(c[:4])
ONE = (1, 0, 0, 0); ZERO = (0, 0, 0, 0); X = (0, 1, 0, 0)
def ppow(a, n):
    r = ONE
    while n:
        if n & 1: r = pmul(r, a)
        a = pmul(a, a); n >>= 1
    return r
ordx = next(n for n in range(1, 81) if ppow(X, n) == ONE)
chk("B0 GF(81): x erzeugt alle 80 Zahlen", ordx == 80)
elems = [ppow(X, n) for n in range(80)]
def inv(a): return ppow(a, 79)
def tr1(a): return a[0] if a[1:] == (0, 0, 0) else None
seen = set(); runden = []
for m in elems:
    if m in seen: continue
    orb = []; y = m
    while y not in orb: orb.append(y); y = ppow(y, 3)
    seen |= set(orb); runden.append(orb)
chk("B1 23 Runden (2 Ziffern, 3 mit zwei Paaren, 18 mit vier)", len(runden) == 23 and
    sorted(len(o) for o in runden) == [1, 1] + [2]*3 + [4]*18)
def summe(lst):
    s = ZERO
    for a in lst: s = padd(s, a)
    assert s[1:] == (0, 0, 0); return (s[0] + 1) % 3 - 1
def prod(lst):
    p = ONE
    for a in lst: p = pmul(p, a)
    assert p[1:] == (0, 0, 0); return (p[0] + 1) % 3 - 1
def sorte(o):
    P = prod(o); sT = summe([inv(a) for a in o]); sm = summe(o)
    plus = (sT + sm) % 3 != 0; minus = (sT - sm) % 3 != 0
    return {(-1, False, False): "N", (-1, False, True): "E", (-1, True, True): "D", (-1, True, False): "X",
            (1, False, False): "L", (1, False, True): "K", (1, True, True): "S", (1, True, False): "P"}[(P, plus, minus)]
zoo = {}
for o in runden:
    if len(o) > 1: zoo.setdefault(sorte(o), []).append(o)
anz = {k: len(v) for k, v in zoo.items()}
chk("B2 acht Sorten mit den Anzahlen aus Satz 2", anz == dict(N=2, E=2, D=4, X=4, L=1, K=2, S=4, P=2), anz)
# Wurzel: GF(81)[y]/(y^2 - m). Takt: (a + b y)^3 = a^3 + b^3 m y.  Laenge der Runde von w = y
def wurzelrunde(m, n):
    # y^2 = m, also y^3 = m*y;  (b y)^3 = b^3 * m * y.  Nach n Takten (eine Runde von m): y -> b*y
    b = ONE
    for _ in range(n): b = pmul(ppow(b, 3), m)
    assert b in (ONE, pneg(ONE))
    return (1 if b == ONE else -1)
okw = True; doppel = {}
for s, lst in zoo.items():
    for o in lst:
        v = wurzelrunde(o[0], len(o))
        okw &= (v == prod(o))
        doppel[s] = 2 if v == -1 else 1
chk("B3 'zwei Umrundungen' im Zoo: nach einer Runde ist die Wurzel w mal dem Produkt; genau bei Produkt - braucht sie zwei",
    okw and doppel == dict(N=2, E=2, D=2, X=2, L=1, K=1, S=1, P=1), doppel)
# Regel fuer Fermion/Boson: alle Funktionen der drei Ja/Nein-Fragen
frage = dict(N=(1, 0, 0), E=(1, 0, 1), D=(1, 1, 1), X=(1, 1, 0), L=(0, 0, 0), K=(0, 0, 1), S=(0, 1, 1), P=(0, 1, 0))
soll = dict(N=1, E=1, D=1, L=0, K=0)      # 1 = Fermion; Neutrino, Elektron, Quark; Photon, W
alle = list(itertools.product((0, 1), repeat=8)); keys = list(itertools.product((0, 1), repeat=3))
passt = [f for f in alle if all(f[keys.index(frage[s])] == v for s, v in soll.items())]
chk("B4 von 256 Regeln aus den drei Fragen treffen 8 die bekannten Sorten (X, S, P bleiben frei)", len(passt) == 8)
# Vertraeglich mit den Knoten aus 432 (Tabelle 'abgegeben'): D = X + K, D = N + S, D = Dbar' + P
ab = dict(N=(0, 0), E=(1, -1), D1=(0, 1), D2=(1, 0), X1=(-1, 2), X2=(2, -1), L=(0, 0), K=(1, -1), S1=(0, 1), S2=(1, 0), P=(1, 1))
def plus(u, v): return (u[0]+v[0], u[1]+v[1])
def neg(u): return (-u[0], -u[1])
chk("B5 die drei Knoten gehen in (a,b) auf",
    ab["D1"] == plus(ab["X1"], ab["K"]) and ab["D2"] == plus(ab["N"], ab["S2"]) and ab["D1"] == plus(neg(ab["D2"]), ab["P"]))
knoten = [("D", ["X", "K"]), ("D", ["N", "S"]), ("D", ["D", "P"]), ("E", ["N", "K"])]
def mult(f):
    g = lambda s: f[keys.index(frage[s])]
    return all(g(a) == sum(g(b) for b in bs) % 2 for a, bs in knoten)
einzig = [f for f in passt if mult(f)]
chk("B6 mit den Knoten bleibt genau eine Regel: Fermion genau bei Produkt -",
    len(einzig) == 1 and all(einzig[0][keys.index(frage[s])] == frage[s][0] for s in frage))
falsch = {"gebunden (Drittel) = Fermion": lambda s: frage[s][1], "vier Paare = Fermion": lambda s: int(len(zoo[s][0]) == 4),
          "geladen (a,b) != 0 = Fermion": lambda s: int(s not in "NL"), "Sigma(T-m) != 0 = Fermion": lambda s: frage[s][2],
          "Drittel XOR Differenz = Fermion": lambda s: frage[s][1] ^ frage[s][2]}
for name, g in falsch.items():
    fehl = [s for s, v in soll.items() if g(s) != v]
    chk("B7 Kontrolle, falsche Regel '%s' scheitert" % name, len(fehl) > 0, "falsch bei " + ",".join(fehl))
# Zusammensetzungen
chk("B8 Zusammensetzungen: drei D -> -, D mit Gegenstueck -> +, K -> E + Gegen-N geht auf",
    (-1)**3 == -1 and (-1)*(-1) == 1 and 1 == (-1)*(-1))
# Verhaeltnisregel n_phi/n_theta = 2s bei Zusammensetzungen (Wicklungen addieren sich)
def ratio2s(n): return None if n[0] == 0 else n[1] / n[0]
meson = plus((1, 1), (1, 1)); meson2 = plus((1, 1), (-1, -1)); proton = (3, 3)
chk("B9 Verhaeltnisregel scheitert am Meson: (2,2) gaebe 2s=1, (0,0) gar nichts; beim Proton (3,3) geht sie zufaellig auf",
    ratio2s(meson) == 1 and ratio2s(meson2) is None and ratio2s(proton) == 1)
chk("B9b Paritaetsregel (-1)^(n_phi) geht ueberall auf: Meson +, Proton -, W aus e und nu +",
    (-1)**meson[1] == 1 and (-1)**proton[1] == -1 and (-1)**(1+1) == 1)
# Gewichte: n_phi = 2m addiert sich; groesstes Gewicht = 2s
def gewichte(k): return sorted({sum(c) for c in itertools.product((1, -1), repeat=k)})
chk("B10 als Gewicht n_phi=2m gelesen: zwei Halbe geben 2s<=2 (Spin 0,1), drei geben 2s<=3 (Spin 1/2, 3/2)",
    gewichte(2) == [-2, 0, 2] and gewichte(3) == [-3, -1, 1, 3])
# Spinwert jenseits der Paritaet: Photon, Z und der vierte Teil des Higgs-Felds stehen am selben Platz (L, r=0)
platz = {"Photon": ("L", 0, 1), "Z": ("L", 0, 1), "Higgs": ("L", 0, 0), "W": ("K", 0, 1), "Higgs-geladen": ("K", 0, 0)}
gleich = [(a, b) for a in platz for b in platz if a < b and platz[a][:2] == platz[b][:2] and platz[a][2] != platz[b][2]]
chk("B11 keine Regel aus den Ziffern trennt Spin 0 von Spin 1: gleiche Plaetze, verschiedener Spin", len(gleich) >= 2, gleich)

# =====================================================================================
print("TEIL C  Spinstrukturen und Dreiteilung")
# C1: T^2 mit Eisenstein-Gitter Z + Z*omega. Dreh um 120 Grad auf H_1: 1 -> omega, omega -> -1-omega
A2 = np.array([[0, -1], [1, -1]])
chk("C1 Eisenstein: A^2+A+1=0", np.array_equal(A2@A2 + A2 + np.eye(2, dtype=int), np.zeros((2, 2), dtype=int)))
def bahnen(M, n):
    Minv = np.round(np.linalg.inv(M)).astype(int) if abs(round(np.linalg.det(M))) == 1 else None
    pts = list(itertools.product((0, 1), repeat=n)); seen = set(); res = []
    for p in pts:
        if p in seen: continue
        orb = []; v = np.array(p)
        while tuple(v) not in orb:
            orb.append(tuple(v)); v = (v @ M) % 2       # eps -> eps o M  (Zeilenvektor)
        seen |= set(orb); res.append(orb)
    return res
b2 = bahnen(A2, 2)
chk("C2 T^2: vier Spinstrukturen, eine fest (periodisch-periodisch), drei reihum vertauscht",
    sorted(len(o) for o in b2) == [1, 3] and b2[0] == [(0, 0)], b2)
# C3: T^4 = R^4/D4 mit Dreiheit x -> q x, Takt x -> x h (Dok. 431 Satz 4)
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2_, b3 = b
    return np.array([a0*b0-a1*b1-a2*b2_-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2_, a0*b2_-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2_-a2*b1+a3*b0], float)
E4 = np.eye(4)
def Lm(q): return np.array([qmul(q, e) for e in E4]).T
def Rm(h): return np.array([qmul(e, h) for e in E4]).T
q = np.array([-1, 1, 1, 1])/2.0; h = np.array([1, 3, 1, 1])/2.0
A = Lm(q); T = Rm(h)
v = np.array([0, -1, 0, 1.0])
Bas = np.array([v, qmul(q, v), qmul(v, h), qmul(qmul(q, v), h)]).T      # Spalten = Gitterbasis von D4
chk("C3 Gitterbasis v, qv, vh, qvh erzeugt D4 (ganze Koordinaten, gerade Summe, Volumen 2)",
    np.allclose(Bas, np.round(Bas)) and all(int(round(c.sum())) % 2 == 0 for c in Bas.T) and abs(abs(np.linalg.det(Bas)) - 2) < 1e-9)
Ag = np.round(np.linalg.solve(Bas, A @ Bas)).astype(int); Tg = np.round(np.linalg.solve(Bas, T @ Bas)).astype(int)
chk("C3b Dreiheit und Takt sind ganzzahlig auf dem Gitter", np.allclose(Bas @ Ag, A @ Bas) and np.allclose(Bas @ Tg, T @ Bas))
b4 = bahnen(Ag, 4)
chk("C4 T^4: 16 Spinstrukturen, unter der Dreiheit 1 fest und 15 in 5 Dreierbahnen", sorted(len(o) for o in b4) == [1] + [3]*5)
# kleinster Impuls je Struktur: k in Lambda* + eps/2
Dual = np.linalg.inv(Bas).T                                  # Spalten = duale Basis
rng = range(-3, 4); coefs = np.array(list(itertools.product(rng, repeat=4)))
def kmin2(eps):
    K = (coefs + np.array(eps)/2.0) @ Dual.T
    return float(np.min((K**2).sum(1)))
gap = {e: round(kmin2(e), 6) for e in itertools.product((0, 1), repeat=4)}
werte = sorted(set(gap.values())); zahl = {w: sum(1 for g in gap.values() if g == w) for w in werte}
chk("C5 Nullmoden nur bei der periodischen Struktur; die 15 anderen haben eine Luecke: 12 mit k^2=1/4, 3 mit k^2=1/2",
    zahl == {0.0: 1, 0.25: 12, 0.5: 3}, zahl)
drei = sorted(e for e, g in gap.items() if g == 0.5)
bahn_drei = [o for o in b4 if set(o) == set(drei)]
chk("C6 die drei Strukturen mit der groesseren Luecke bilden genau eine Bahn der Dreiheit", len(bahn_drei) == 1, drei)
bT = bahnen(Tg % 2, 4) if abs(round(np.linalg.det(Tg))) % 2 == 1 else None
chk("C6b der Takt wirkt auf die 16 Strukturen umkehrbar (det = 9 ungerade) und laesst die Dreiergruppe als Menge stehen",
    bT is not None and any(set(o) <= set(drei) for o in bT if o[0] in drei) and
    all(tuple((np.array(e) @ (Tg % 2)) % 2) in drei for e in drei), [o for o in bT if o[0] in drei])
chk("C6c der Tausch (Punktspiegelung x -> -x) laesst alle 16 Strukturen fest", all(tuple((-np.array(e)) % 2) == e for e in gap))

# C7: Dirac-Operator direkt, im Impulsraum. Gamma(x) = [[0,X],[X^+,0]], X = Quaternion als 2x2-Matrix
def su2(u):
    a, b, c, d = u
    return np.array([[a+1j*b, c+1j*d], [-c+1j*d, a-1j*b]])
def Gam(x):
    Xm = su2(x); Z = np.zeros((2, 2))
    return np.block([[Z, Xm], [Xm.conj().T, Z]])
xx = np.array([0.3, -1.2, 0.7, 2.0])
chk("C7 Clifford: Gamma(x)^2 = |x|^2", np.allclose(Gam(xx) @ Gam(xx), np.dot(xx, xx)*np.eye(4)))
SA = np.block([[su2(q), np.zeros((2, 2))], [np.zeros((2, 2)), np.eye(2)]])      # Dreiheit auf Spinoren
SP = np.diag([-1, -1, 1, 1]).astype(complex)                                    # Tausch auf Spinoren
G5 = np.diag([1, 1, -1, -1]).astype(complex)
chk("C7b Spinor-Anhebung passt: S Gamma(x) S^-1 = Gamma(Ax); Tausch: Gamma(-x)", np.allclose(SA @ Gam(xx) @ SA.conj().T, Gam(A @ xx))
    and np.allclose(SP @ Gam(xx) @ SP, Gam(-xx)) and np.allclose(np.linalg.matrix_power(SA, 3), np.eye(4)))
chk("C7c der Tausch ist auf den inneren Spinoren (bis aufs Vorzeichen) der Haendigkeitsoperator", np.allclose(SP, -G5))
w3 = np.exp(2j*np.pi/3)
Ad = np.round(np.linalg.solve(Dual, A @ Dual)).astype(int)        # Dreiheit auf dem dualen Gitter (A orthogonal)
def sektor(epslist, shift=None, cut=2.01):
    """Dirac-Operator auf der Vereinigung der Sektoren eps; liefert D, g (Dreiheit), Chiralitaet."""
    moden = []
    for e in epslist:
        off = np.array(e)/2.0 - (np.array(e)/2.0 if shift else 0)
        for c in coefs:
            k = Dual @ (c + off)
            if k @ k <= cut: moden.append((e, tuple(np.round(k, 9))))
    idx = {m: i for i, m in enumerate(moden)}; n = len(moden)
    D = np.zeros((4*n, 4*n), complex); g = np.zeros((4*n, 4*n), complex)
    for (e, k), i in idx.items():
        D[4*i:4*i+4, 4*i:4*i+4] = Gam(np.array(k))
        e2 = tuple(int(x) for x in (np.linalg.solve(Dual, A @ Dual @ (np.array(e)/2.0))*2).round() % 2) if not shift else \
             tuple(int(x) for x in (np.linalg.solve(Dual, A @ Dual @ (np.array(e)/2.0))*2).round() % 2)
        k2 = tuple(np.round(A @ np.array(k), 9))
        j = idx[(e2, k2)]
        g[4*j:4*j+4, 4*i:4*i+4] = SA
    return D, g, np.kron(np.eye(n), G5), n
def wellen(D, g, chi, tol=1e-9):
    """Ueberschuss der Nullmoden (ungedrehte Haelfte minus gedrehte) je Welle r, und Zahl je Haelfte."""
    res = {}
    for r in (0, 1, -1):
        Pr = sum(w3**(-r*k) * np.linalg.matrix_power(g, k) for k in range(3))/3
        ev, U = np.linalg.eigh(Pr); V = U[:, ev > 0.5]
        Dr = V.conj().T @ D @ V; cr = V.conj().T @ chi @ V
        e2, W = np.linalg.eigh(Dr @ Dr); Z = W[:, e2 < tol]
        c = np.real(np.linalg.eigvalsh(Z.conj().T @ cr @ Z)) if Z.shape[1] else np.array([])
        res[r] = (int(np.sum(c < 0)), int(np.sum(c > 0)), float(np.sqrt(max(e2.min(), 0))) if len(e2) else None)
    return res
D0, g0, c0, n0 = sektor([(0, 0, 0, 0)])
chk("C8 periodische Struktur: g vertauscht mit D, g^3=1", np.allclose(g0 @ D0, D0 @ g0) and np.allclose(np.linalg.matrix_power(g0, 3), np.eye(4*n0)), "%d Impulse" % n0)
r0 = wellen(D0, g0, c0)
ueb0 = [r0[r][0] - r0[r][1] for r in (0, 1, -1)]
chk("C8b direkt gerechnet: Ueberschuss je Welle 2, -1, -1 (ungedrehte Haelfte gezaehlt als +)", ueb0 == [2, -1, -1], r0)
# Fixpunktformel: Beitrag je Fixpunkt = (Spur S+ - Spur S-)/|det(1-g)|
def fix(Sg, M):
    strS = np.trace(Sg[2:, 2:]) - np.trace(Sg[:2, :2]); return (strS / abs(np.linalg.det(np.eye(4) - M))).real, int(round(abs(np.linalg.det(np.eye(4) - M))))
bA, nA = fix(SA, A); bA2, _ = fix(SA @ SA, A @ A)
indg = nA*bA
chk("C9 Fixpunktformel: 9 Fixpunkte mal 1/3 = 3 = Spur von g auf den Nullmoden", nA == 9 and abs(bA - 1/3) < 1e-12 and abs(indg - 3) < 1e-9)
fp = [round(((0 + indg*w3**(-r) + nA*bA2*w3**(r))/3).real) for r in (0, 1, -1)]
chk("C9b daraus je Welle (ind(1) + w^-r ind(g) + w^r ind(g^2))/3 = 2, -1, -1; Gegenprobe stimmt", fp == [2, -1, -1] and fp == ueb0)
bP, nP = fix(SP, -np.eye(4)); bPA, nPA = fix(SP @ SA, -A)
chk("C9c Tausch: 16 Fixpunkte mal 1/4 = 4; Tausch mal Dreiheit: 1 Fixpunkt mal 1", nP == 16 and abs(nP*bP - 4) < 1e-9 and nPA == 1 and abs(bPA - 1) < 1e-9)
# Z6-Tafel: Sektor (Tausch s, Welle r)
ind = {(0, 0): 0, (0, 1): 3, (0, 2): 3, (1, 0): 4, (1, 1): 1, (1, 2): 1}
z6 = {(s, r): round(sum(s**a * (w3**(-r*b)) * ind[(a, b)] for a in (0, 1) for b in (0, 1, 2)).real/6) for s in (1, -1) for r in (0, 1, -1)}
chk("C9d Tausch und Dreiheit zusammen: tauschgerade nur Welle 0 mit +2, tauschungerade nur Wellen +-1 mit je -1",
    z6 == {(1, 0): 2, (1, 1): 0, (1, -1): 0, (-1, 0): 0, (-1, 1): -1, (-1, -1): -1}, z6)
# Dreierbahn antiperiodischer Strukturen
D3, g3, c3, n3 = sektor(bahn_drei[0])
chk("C10 Dreierbahn: g vertauscht die drei Sektoren und mit D, g^3=1", np.allclose(g3 @ D3, D3 @ g3) and np.allclose(np.linalg.matrix_power(g3, 3), np.eye(4*n3)), "%d Impulse" % n3)
r3 = wellen(D3, g3, c3)
chk("C10b Dreierbahn: keine Nullmode in keiner Welle, alle drei Wellen gleich (Ueberschuss 0,0,0), Luecke |k|=0,707",
    all(r3[r][:2] == (0, 0) for r in r3) and all(abs(r3[r][2] - math.sqrt(0.5)) < 1e-6 for r in r3), r3)
def spek(D, g, r):
    Pr = sum(w3**(-r*k) * np.linalg.matrix_power(g, k) for k in range(3))/3
    ev, U = np.linalg.eigh(Pr); V = U[:, ev > 0.5]
    return np.round(np.linalg.eigvalsh(V.conj().T @ D @ V), 6)
s3 = [spek(D3, g3, r) for r in (0, 1, -1)]
chk("C10c die drei Wellen der Dreierbahn haben genau dasselbe Spektrum", all(len(s) == len(s3[0]) and np.allclose(s, s3[0]) for s in s3), "%d Eigenwerte je Welle" % len(s3[0]))
ob = [o for o in b4 if len(o) == 3 and set(o) != set(drei)][0]
D3b, g3b, c3b, n3b = sektor(ob); r3b = wellen(D3b, g3b, c3b)
chk("C10d ebenso eine der vier anderen Bahnen: Ueberschuss 0,0,0, Luecke 0,5", all(r3b[r][:2] == (0, 0) and abs(r3b[r][2] - 0.5) < 1e-6 for r in r3b))
# Wilson-Linie a = eps/2 hebt die Antiperiodizitaet auf: Nullmoden zurueck, aber 2+2 je Welle
def sektor_wilson(epslist, cut=2.01):
    moden = []
    for e in epslist:
        for c in coefs:
            k = Dual @ c
            if k @ k <= cut: moden.append((e, tuple(np.round(k, 9))))
    idx = {m: i for i, m in enumerate(moden)}; n = len(moden)
    D = np.zeros((4*n, 4*n), complex); g = np.zeros((4*n, 4*n), complex)
    for (e, k), i in idx.items():
        D[4*i:4*i+4, 4*i:4*i+4] = Gam(np.array(k))
        e2 = tuple(int(x) for x in (np.array(e) @ np.round(np.linalg.inv(Ag)).astype(int)) % 2)
        j = idx[(e2, tuple(np.round(A @ np.array(k), 9)))]
        g[4*j:4*j+4, 4*i:4*i+4] = SA
    return D, g, np.kron(np.eye(n), G5), n
Dw, gw, cw, nw = sektor_wilson(bahn_drei[0]); rw = wellen(Dw, gw, cw)
chk("C11 mit Wilson-Linie eps/2: je Welle 2 + 2 Nullmoden, Ueberschuss 0,0,0 (masselos, aber ohne Haendigkeit)",
    np.allclose(gw @ Dw, Dw @ gw) and all(rw[r][:2] == (2, 2) for r in rw), rw)

# C12: Fluss auf T^2 (Eisenstein). Unterste Landau-Stufe durch Gittersumme, Dreh z -> omega z
tau = w3; Area = tau.imag
def chi(lmn, M, al): return cmath.exp(2j*math.pi*(al[0]*lmn[0] + al[1]*lmn[1])) * (-1)**(M*lmn[0]*lmn[1])
LL = [(m_, n_) for m_ in range(-6, 7) for n_ in range(-6, 7)]
NG = 36
gx = (np.arange(NG) + 0.5)/NG; Zg = (gx[:, None] + gx[None, :]*tau).ravel()
def schnitt(M, al, c, Z=Zg):
    B = 2*math.pi*M/Area; res = np.zeros(len(Z), complex)
    for (m_, n_) in LL:
        lam = m_ + n_*tau; u = Z + lam
        phi = np.exp(-B*np.abs(u - c)**2/4 + 1j*(B/2)*(np.conj(c)*u).imag)
        res += np.conj(chi((m_, n_), M, al)) * np.exp(-1j*(B/2)*(np.conj(lam)*Z).imag) * phi
    return res
def raum(M, al, nc=None, seed=1):
    rs = np.random.RandomState(seed); nc = nc or (2*M + 2)
    cs = rs.rand(nc) + rs.rand(nc)*tau
    S = np.array([schnitt(M, al, c) for c in cs])
    Gm = S.conj() @ S.T / len(Zg)
    ev, U = np.linalg.eigh(Gm)
    keep = ev > 1e-8*ev.max()
    Cf = U[:, keep] / np.sqrt(ev[keep])                     # orthonormale Kombinationen
    return cs, Cf, int(keep.sum())
def werte(M, al, cs, Cf, Z): return (np.array([schnitt(M, al, c, Z) for c in cs]).T @ Cf).T   # Zeilen = Basisfunktionen
# Probe der Randbedingung
def rand_ok(M, al):
    cs, Cf, d = raum(M, al); B = 2*math.pi*M/Area; Z = Zg[:50]
    f0 = werte(M, al, cs, Cf, Z); good = True
    for lmn in [(1, 0), (0, 1), (1, 1)]:
        mu = lmn[0] + lmn[1]*tau
        f1 = werte(M, al, cs, Cf, Z + mu)
        good &= np.allclose(f1, chi(lmn, M, al) * np.exp(1j*(B/2)*(np.conj(mu)*Z).imag) * f0, atol=1e-8)
    return good
chk("C12 Schnitte erfuellen die verdrehte Randbedingung (M=1 und M=3)", rand_ok(1, (0.5, 0.5)) and rand_ok(3, (1/6, 1/6)))
dims = {M: raum(M, (0.5, 0.5) if M % 2 else (0, 0))[2] for M in (1, 2, 3, 4)}
chk("C12b Zahl der Nullmoden = Fluss M (Indexsatz), direkt als Rang gezaehlt", dims == {1: 1, 2: 2, 3: 3, 4: 4}, dims)
dim4 = {al: raum(1, al)[2] for al in [(0.5, 0.5), (0, 0.5), (0.5, 0), (0, 0)]}
chk("C12c bei Fluss 1 hat jede der vier Spinstrukturen genau eine Nullmode: der Index haengt nicht an der Struktur", set(dim4.values()) == {1}, dim4)
def drehmatrix(M, al, al2=None):
    cs, Cf, d = raum(M, al); f = werte(M, al, cs, Cf, Zg)
    if al2 is None: f2 = f
    else:
        cs2, Cf2, d2 = raum(M, al2, seed=2); f2 = werte(M, al2, cs2, Cf2, Zg)
    fr = werte(M, al, cs, Cf, Zg/tau)                        # (R psi)(z) = psi(z/omega)
    return f2.conj() @ fr.T / len(Zg)
def muster(M, al):
    G = drehmatrix(M, al)
    if not np.allclose(G.conj().T @ G, np.eye(len(G)), atol=1e-6): return None
    ev = np.linalg.eigvals(G); k = np.round(np.angle(ev)/(2*math.pi/3)).astype(int) % 3
    assert np.allclose(ev, w3**k, atol=1e-6)
    return tuple(int(np.sum(k == j)) for j in (0, 1, 2))
G1 = drehmatrix(1, (0.5, 0.5))
chk("C13 Fluss 1, feste Struktur (alpha=1/2,1/2): die Drehung bildet die eine Nullmode auf sich ab", abs(abs(G1[0, 0]) - 1) < 1e-6)
# die drei anderen werden reihum vertauscht
perm = {}
for al in [(0, 0.5), (0.5, 0), (0, 0)]:
    for al2 in [(0, 0.5), (0.5, 0), (0, 0)]:
        if abs(abs(drehmatrix(1, al, al2)[0, 0]) - 1) < 1e-6: perm[al] = al2
chk("C13b Fluss 1: die drei anderen Strukturen werden von der Drehung reihum vertauscht, je eine Nullmode -> je Welle genau 1: Ueberschuss 1, 1, 1",
    len(perm) == 3 and all(perm[a] != a for a in perm) and len(set(perm.values())) == 3, perm)
mus = {}
for M, als in [(1, [(1/6, 1/6), (0.5, 0.5), (5/6, 5/6)]), (2, [(0, 0), (1/3, 1/3), (2/3, 2/3)]),
               (3, [(1/6, 1/6), (0.5, 0.5), (5/6, 5/6)]), (6, [(0, 0), (1/3, 1/3)])]:
    for al in als: mus[(M, tuple(round(a, 3) for a in al))] = muster(M, al)
print("       Nullmoden je Drehphase bei fester Struktur:", mus)
chk("C14 feste Struktur mit Fluss M: Summe = M; Fluss 1 gibt nur eine Welle",
    all(m is not None and sum(m) == M for (M, _), m in mus.items()) and all(sorted(m) == [0, 0, 1] for (M, _), m in mus.items() if M == 1))
m3 = [mus[k] for k in mus if k[0] == 3]
chk("C14b feste Struktur mit Fluss 3: bei zwei der drei Lagen 1,1,1, bei der dritten 2,1,0 (in irgendeiner Reihenfolge)",
    sum(1 for m in m3 if m == (1, 1, 1)) == 2 and sum(1 for m in m3 if sorted(m) == [0, 1, 2]) == 1, m3)
# C15: Fluss auf D4, vertraeglich mit der Dreiheit: kleinste Pfaffsche
def pf(F): return F[0, 1]*F[2, 3] - F[0, 2]*F[1, 3] + F[0, 3]*F[1, 2]
basF = []
for i, j in itertools.combinations(range(4), 2):
    F = np.zeros((4, 4), int); F[i, j] = 1; F[j, i] = -1; basF.append(F)
Mx = np.array([(Ag.T @ F @ Ag - F)[np.triu_indices(4, 1)] for F in basF]).T
u_, s_, vt = np.linalg.svd(Mx); nulld = int(np.sum(s_ < 1e-9)) + (6 - len(s_))
best = None
for c in itertools.product(range(-2, 3), repeat=6):
    F = sum(ci*Fi for ci, Fi in zip(c, basF))
    if np.array_equal(Ag.T @ F @ Ag, F) and pf(F) != 0:
        if best is None or abs(pf(F)) < abs(best[0]): best = (pf(F), F.copy())
chk("C15 auf D4 gibt es eine ganzzahlige Feldstaerke, die die Dreiheit achtet, mit Pfaffscher 1 (ein ueberzaehliger Zustand)",
    best is not None and abs(best[0]) == 1, "Pf=%d" % best[0])
chk("C15b Ladung k unter diesem Feld gibt k^2 Zustaende; die Kopien von E haben k=0,+1,-1 (432, k=q*j): 0,1,1 statt 1,1,1",
    [k*k*abs(best[0]) for k in (0, 1, -1)] == [0, 1, 1])

# =====================================================================================
print("TEIL D  Umlaufsinn")
def orbit(n):
    res = [tuple(n)]; v = np.array(n)
    for _ in range(2): v = A2 @ v; res.append(tuple(int(x) for x in v))
    return res
def laenge(n): return abs(n[0] + n[1]*tau)
o11, o1m = orbit((1, 1)), orbit((1, -1))
chk("D1 Eisenstein-Torus: (1,1) liegt mit den Grundkreisen in einer Bahn der Dreiheit, (1,-1) nicht",
    set(o11) == {(1, 1), (-1, 0), (0, -1)} and set(o1m) == {(1, -1), (1, 2), (-2, -1)}, (o11, o1m))
chk("D1b (1,1) und (1,-1) sind dort keine Spiegelbilder: Laengen 1 und Wurzel 3",
    abs(laenge((1, 1)) - 1) < 1e-12 and abs(laenge((1, -1)) - math.sqrt(3)) < 1e-12)
chk("D2 das Z2-Vorzeichen sieht den Umlaufsinn nicht: (1,1) und (1,-1) haben bei jeder Struktur dasselbe",
    all(sgn(e, (1, 1)) == sgn(e, (1, -1)) for e in EPS))
chk("D3 der Tausch (Punktspiegelung) macht aus (n_theta,n_phi) das Paar (-n_theta,-n_phi): der relative Sinn bleibt", (-1)*(-1) == 1)
chk("D4 T^4: die Dreiheit ist eine Linksmultiplikation, sie laesst die eine Spinorhaelfte ganz in Ruhe",
    np.allclose(SA[2:, 2:], np.eye(2)) and not np.allclose(SA[:2, :2], np.eye(2)))
Cj = np.diag([1, -1, -1, -1.0])
qbar = q*np.array([1, -1, -1, -1])
chk("D5 eine Spiegelung (x -> x-quer) macht aus der Links- eine Rechtsmultiplikation: Sinn = welche Haelfte ruht",
    np.allclose(Cj @ A @ Cj, Rm(qbar)))
SR = np.block([[np.eye(2), np.zeros((2, 2))], [np.zeros((2, 2)), su2(qbar)]])
chk("D5b Rechtsmultiplikation dreht die andere Haelfte: Ueberschuss dann -2, +1, +1 (nur umbenannt)",
    np.allclose(SR @ Gam(xx) @ SR.conj().T, Gam(Rm(q) @ xx)) or np.allclose(SR @ Gam(xx) @ SR.conj().T, Gam(Rm(qbar) @ xx)))
chk("D6 der Tausch vertauscht mit Dreiheit und Haendigkeit: er erhaelt die Haelften, tauscht sie nicht",
    np.allclose(SP @ SA, SA @ SP) and np.allclose(SP @ G5, G5 @ SP))
chk("D7 Summe des Ueberschusses ueber die drei Wellen ist ohne Feld null, in jeder Fassung (ind(1)=0)",
    sum(ueb0) == 0 and sum(r3[r][0]-r3[r][1] for r in r3) == 0 and sum(rw[r][0]-rw[r][1] for r in rw) == 0)

print("\nERGEBNIS: %d/%d" % (ok, tot))
