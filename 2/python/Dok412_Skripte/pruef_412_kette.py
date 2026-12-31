# pruef_412_kette.py -- Dok. 412, Saetze F und G: drei Kreise in einer Kette, zwei versetzte Spiegelungen.
# Nur numpy. Messwerte (PDG, NuFIT) dienen als Eingabe der Mischung und zum Vergleich.
import numpy as np
from math import sqrt, pi, degrees, radians
ok = n = 0
def chk(name, cond, info=""):
    global ok, n
    n += 1; ok += bool(cond); print(("  ok   " if cond else "  FEHLER ")+name+(f"   [{info}]" if info != "" else ""))
def nst(f, a, b, m=80):                                   # Nullstelle durch Halbieren
    fa = f(a)
    if fa*f(b) > 0: raise ValueError("kein Vorzeichenwechsel")
    for _ in range(m):
        c = (a+b)/2; fc = f(c)
        if fa*fc <= 0: b = c
        else: a, fa = c, fc
    return (a+b)/2
def U(s12, s23, s13, d):
    c12, c23, c13 = [sqrt(1-x*x) for x in (s12, s23, s13)]; e = np.exp(1j*d)
    return np.array([[c12*c13, s12*c13, s13/e], [-s12*c23-c12*s23*s13*e, c12*c23-s12*s23*s13*e, s23*c13],
                     [s12*s23-c12*c23*s13*e, -c12*s23-s12*c23*s13*e, c23*c13]])
def mat(u, l): return u@np.diag(l)@u.conj().T
Q = np.array([[1, 0, 0], [0, 1/sqrt(2), 1/sqrt(2)], [0, 1/sqrt(2), -1/sqrt(2)]])
def lanczos(w, l):                                        # Kette aus den Massen und den Anteilen der ersten Zeile
    v = np.sqrt(w); a1 = v@(l*v); r = l*v-a1*v; b1 = np.linalg.norm(r); r /= b1
    a2 = r@(l*r); q = l*r-a2*r-b1*v; b2 = np.linalg.norm(q); q /= b2
    return a1, b1, a2, b2, q@(l*q)
def aus_kette(k, phi, l):
    a1, b1, a2, b2, a3 = k
    K = np.array([[a1, b1, 0], [b1, a2, b2*np.exp(1j*phi)], [0, b2*np.exp(-1j*phi), a3]])
    ev, V = np.linalg.eigh(Q@K@Q); return ev, V[:, [int(np.argmin(abs(ev-x))) for x in l]]

print("TEIL A  Satz F: die Kette")
ln = np.array([-1, -sqrt(14/3), 11.]); t, x = .3038, .02237
kn = lanczos(np.array([(1-t)*(1-x), t*(1-x), x]), ln)
werte = {}
for g in (0, 60, 90, 120, 180):
    ev, V = aus_kette(kn, radians(g), ln); werte[g] = abs(V[1, 2])**2/(1-x)
    assert np.allclose(ev, np.sort(ln)) and abs(abs(V[0, 2])**2-x) < 1e-12
chk("A1 Massen und erste Zeile bleiben bei jeder Phase gleich; sin^2 theta23 bei 90 Grad genau 1/2", abs(werte[90]-.5) < 1e-12, {g: round(v, 3) for g, v in werte.items()})
rng = np.random.default_rng(1); gut = True
for _ in range(200):
    a = rng.normal(size=3); g = rng.normal(); b = rng.normal()+1j*rng.normal()
    M = np.array([[a[0], g, g], [g, a[1], b], [g, np.conj(b), a[2]]]); K = Q@M@Q
    gut &= abs(K[0, 2]) < 1e-12 and abs(K[1, 2]-((a[1]-a[2])/2-1j*b.imag)) < 1e-12
chk("A2 gleiche Verbindungen: die Welle 0 erreicht nur S; S-D ist (halbe Differenz der Massenglieder) - i Im b", gut)

print("TEIL B  Satz G: Vertauschungen allein")
w3 = np.exp(2j*pi/3); C = np.roll(np.eye(3), 1, 0); P = [np.zeros((3, 3)) for _ in range(3)]
for j in range(3):
    for k in range(3): P[j][(2*j-k) % 3, k] = 1
Fo = np.array([[w3**(r*j) for r in (0, 1, -1)] for j in range(3)])/sqrt(3)
gut = True
for _ in range(100):
    c = rng.normal(size=6)+1j*rng.normal(size=6)
    X = Fo.conj().T@sum(a*g for a, g in zip(c, [np.eye(3), C, C@C]+P))@Fo
    gut &= abs(X[0, 1:]).max() < 1e-12 and abs(X[1:, 0]).max() < 1e-12
chk("B1 jede Mischung der sechs Vertauschungen laesst die Welle 0 ohne Verbindung", gut)

print("TEIL C  Zwei versetzte Spiegelungen bei den unteren Quarks")
VUS, VCB = .2250, .0418
def rest(v, d, l, al, sg, vus=VUS, vcb=VCB):
    M = mat(U(vus, vcb, v, d), l); b = M[1, 2]*np.exp(1j*(np.angle(M[0, 1])-np.angle(M[0, 2])))
    g = sg*abs(M[0, 1]); z = (b-g)*np.exp(-1j*al); return abs(M[0, 1])-abs(M[0, 2]), z.imag, z.real, g
def loes(l, al, sg, vus=VUS, vcb=VCB):
    vb = lambda d: nst(lambda v: rest(v, d, l, al, sg, vus, vcb)[0], .0012, .0075, 50)
    f = lambda d: rest(vb(d), d, l, al, sg, vus, vcb)[1]
    ds = np.radians(np.linspace(2, 178, 45)); fs = [f(d) for d in ds]; out = []
    for i in range(44):
        if fs[i]*fs[i+1] < 0:
            d = nst(f, ds[i], ds[i+1], 40); v = vb(d); r = rest(v, d, l, al, sg, vus, vcb); out.append((degrees(d), v, 3*r[3], 2*r[2]))
    return out
l = np.array([-4.69, -92.74, 4950.]); L = {}
for al in (120, -120):
    for sg in (1, -1):
        L[al, sg], = loes(l, radians(al), sg); d, v, A, B = L[al, sg]
        print(f"       Versatz {al:5d}: delta = {d:7.2f}  |V_ub| = {v:.5f}  A = {A:7.1f} MeV  B = {B:7.1f} MeV")
d, v, A, B = L[-120, 1]
chk("C1 A > 0 und B > 0 gibt es genau einmal, mit delta = 64,6 Grad und |V_ub| = 0,00375", sum(z[2] > 0 and z[3] > 0 for z in L.values()) == 1 and abs(d-64.6) < .1 and abs(v-.00375) < 2e-5)
chk("C2 gemessen 65,7 +- 1,5 Grad (Gesamtauswertung): innerhalb einer Standardabweichung; die drei anderen Faelle weit daneben",
    abs(d-65.72) < 1.49 and all(abs(z[0]-65.72) > 6*1.49 for k, z in L.items() if k != (-120, 1)))
M = mat(U(VUS, VCB, v, radians(d)), l); p = np.diag(np.exp(1j*np.array([0, np.angle(M[0, 1]), np.angle(M[0, 2])]))); K = Fo@(p@M@p.conj().T)@Fo.conj().T
rst = [abs((lambda Z: Z@C-C@Z)(K-A*np.diag([1, 0, 0])-B/2*P[j])).max() for j in range(3)]
chk("C3 in den Kopien: Umlauf + A auf Platz 0 + (B/2) mal eine Spiegelung an einem anderen Platz; genau eine der drei passt", sorted(rst)[0] < 1e-6 and sorted(rst)[1] > 100, [round(r, 3) for r in rst])
D = []; R = []
for _ in range(60):
    lm = np.array([-4.69*(1+.015*rng.normal()), -92.74*(1+.0086*rng.normal()), 4950*(1+.003*rng.normal())])
    z, = loes(lm, radians(-120), 1, .2250+.0007*rng.normal(), .0418+.0008*rng.normal()); D.append(z[0]); R.append(z[3]/z[2])
chk("C4 Fehler aus den Eingaben: delta auf 0,1 Grad; B/A = 7,7 +- 0,2", np.std(D) < .2 and abs(np.mean(R)-7.7) < .1 and .1 < np.std(R) < .25, f"{np.mean(D):.2f}+-{np.std(D):.2f}; {np.mean(R):.2f}+-{np.std(R):.2f}")
al_ = [nst(lambda a: loes(l, radians(-a), 1)[0][0]-z, 112, 126, 20) for z in (65.72+1.49, 65.72, 65.72-1.49)]
chk("C5 umgekehrt verlangt die gemessene Phase einen Versatz von 119 +- 1,5 Grad", abs(al_[1]-119) < .3 and abs((al_[2]-al_[0])/2-1.45) < .2, [round(a, 1) for a in al_])
chk("C6 Zufall: vier Faelle, je +-1,15 Grad um den Messwert, auf 180 Grad: rund 5 %", abs(4*2*abs(d-65.72)/180-.05) < .01)

print("TEIL D  Dieselbe Konstruktion bei den Neutrinos")
alle = []
for S in ((-1, -1, 1), (1, 1, 1), (1, -1, 1), (-1, 1, 1)):
    lm = abs(ln)*np.array(S); a1, b1, a2, b2, a3 = lanczos(np.array([(1-t)*(1-x), t*(1-x), x]), lm)
    for g in (b1/sqrt(2), -b1/sqrt(2)):
        im = sqrt(3)*abs((a2-a3)/2-g)
        if im > b2: continue
        for e in (1, -1):
            k = e*sqrt(b2*b2-im*im)-1j*im
            X = Q@np.array([[a1, sqrt(2)*g, 0], [sqrt(2)*g, a2, k], [0, np.conj(k), a3]])@Q; ev, V = np.linalg.eigh(X); alle.append(abs(V[1, int(np.argmin(abs(ev-11)))])**2/(1-x))
chk("D1 zwei der vier Vorzeichenwahlen haben keine Loesung, die anderen geben sin^2 theta23 unter 0,15 oder ueber 0,85", len(alle) == 8 and all(y < .15 or y > .85 for y in alle), sorted(round(y, 3) for y in alle))
print("TEIL E  Eine stehende Welle statt zweier Beitraege")
dw = np.array([1, 0, -1])/sqrt(2)
P1m = np.zeros((3, 3)); P1m[1, 1] = P1m[0, 2] = P1m[2, 0] = 1
chk("E1 P1 = 1 - 2|d><d| mit d = (1,0,-1)/sqrt2: B ist bis auf einen gleichmaessigen Anteil eine einzige stehende Welle", np.allclose(P1m, np.eye(3)-2*np.outer(dw, dw)))
th = np.radians(np.arange(0, 60.5, .5)); mi = []
for a in (.3, 1, 2, 4, 8):
    V = [sum(np.cosh(a*np.cos(t0+2*pi*j/3)) for j in range(3)) for t0 in th]; mi.append((degrees(th[int(np.argmin(V))]), degrees(th[int(np.argmax(V))]) % 60))
chk("E2 Summe von m + 1/m ueber die Plaetze: am kleinsten beim Muster (+,0,-), am groessten bei 'einer anders, zwei gleich'", all(abs(z[0]-30) < 1e-9 and z[1] < 1e-9 for z in mi))
def zer(v, d0, G, sg):
    M = mat(U(VUS, VCB, v, d0), l); GW = Fo.conj().T@np.diag(G)@Fo; PW = Fo.conj().T@P1m@Fo
    X = np.diag(np.exp(1j*np.array([0, np.angle(M[0, 1])-np.angle(sg*GW[0, 1]), np.angle(M[0, 2])-np.angle(sg*GW[0, 2])]))); M = X@M@X.conj().T
    A = (M[0, 1]/GW[0, 1]).real; z = (M[1, 2]-A*GW[1, 2])/PW[1, 2]; return abs(M[0, 1])-abs(M[0, 2]), z.imag, A, z.real
def phase(eps):                                            # A > 0, B > 0; Betrag der CP-Phase
    G = (np.exp(eps*np.array([1, 0, -1.]))-1)/(np.exp(eps)-1)
    vb = lambda x_: nst(lambda v_: zer(v_, x_, G, 1)[0], .0012, .0075, 45); f = lambda x_: zer(vb(x_), x_, G, 1)[1]
    ds = np.radians(np.linspace(-90, -2, 45)); fs = [f(x_) for x_ in ds]
    for i in range(44):
        if fs[i]*fs[i+1] < 0:
            x_ = nst(f, ds[i], ds[i+1], 35); z = zer(vb(x_), x_, G, 1)
            if z[2] > 0 and z[3] > 0: return -degrees(x_)
ph = {e: phase(e) for e in (1, 3, 4, 5, 6, 12)}
chk("E3 Betrag der CP-Phase gegen die Staerke eps der Welle: 34,9; 59,9; 62,8; 63,9; 64,3; Grenzwert 64,6 Grad", all(abs(ph[k]-z) < .1 for k, z in {1: 34.9, 3: 59.9, 4: 62.8, 5: 63.9, 6: 64.3, 12: 64.57}.items()), {k: round(z, 2) for k, z in ph.items()})
chk("E4 zwei Standardabweichungen (62,7 Grad) verlangen eps von mindestens rund 4", phase(3.8) < 65.72-2*1.49 < phase(4))
Mn = np.array([[sqrt(14/3), 0, 0], [0, 6, -5], [0, -5, 6]]); dn = np.array([0, 1, -1])/sqrt(2)
chk("E5 Neutrinomatrix aus Dok. 423 = 1 + 10|d><d| + (sqrt(14/3)-1) E0, der Zusatz sitzt am Knoten", np.allclose(Mn, np.eye(3)+10*np.outer(dn, dn)+(sqrt(14/3)-1)*np.diag([1., 0, 0])))
# Neutrinos: reell in den Kopien, M = c + b(C+C^T) + B|d><d| + A diag(e^eps-1, 0, e^-eps-1); fuenf Zahlen fuer Massen, theta12, theta13
e0 = np.ones(3)/sqrt(3); s0 = np.array([1, -2, 1])/sqrt(6); Ts = np.array([e0, s0, dw]); erg = []
for S_ in ((1, 1, 1), (-1, -1, 1), (1, -1, 1), (-1, 1, 1)):
    lm = abs(ln)*np.array(S_); a1, b1, a2, b2, a3 = lanczos(np.array([(1-t)*(1-x), t*(1-x), x]), lm)
    for sg in (1, -1):
        f = lambda p_: (a2-a3)*np.sin(p_)*np.cos(p_)+sg*b2*np.cos(2*p_)-b1*np.sin(p_)/sqrt(2)
        gr = np.linspace(-pi, pi, 2001)
        for i in range(2000):
            if f(gr[i])*f(gr[i+1]) < 0:
                p_ = nst(f, gr[i], gr[i+1]); r_ = sqrt(3)/np.tan(p_)
                if not 0 < r_ < 1: continue
                X_, Y_ = b1*np.cos(p_), b1*np.sin(p_); c2, s2 = np.cos(p_), np.sin(p_)
                Rn = np.array([[c2, -s2], [s2, c2]])@np.array([[a2, sg*b2], [sg*b2, a3]])@np.array([[c2, s2], [-s2, c2]])
                K = np.array([[a1, X_, Y_], [X_, Rn[0, 0], Rn[0, 1]], [Y_, Rn[1, 0], Rn[1, 1]]]); Mk = Ts.T@K@Ts
                eps = 2*np.arctanh(r_)
                A_ = Y_*sqrt(6)/(2*np.sinh(eps)); rest_ = Mk-A_*np.diag([np.exp(eps)-1, 0, np.exp(-eps)-1])
                qq = rest_[0, 1]; Bq = 2*(qq-rest_[0, 2]); cq = rest_[1, 1]
                gut = np.allclose(rest_, cq*np.eye(3)+qq*(C+C.T)+Bq*np.outer(dw, dw), atol=1e-6)
                Mw = Fo.conj().T@Mk@Fo; ev, V = np.linalg.eigh(Mw); V = V[:, [int(np.argmin(abs(ev-z))) for z in lm]]
                y = abs(V[1, 2])**2/(1-x); J = (V[0, 0]*V[1, 1]*np.conj(V[0, 1]*V[1, 0])).imag; Jm = sqrt(t*(1-t)*y*(1-y)*x)*(1-x)
                erg.append((S_, round(float(eps), 2), gut and abs(y-.5) < 1e-6 and abs(abs(J/Jm)-1) < 1e-6 and abs(abs(V[0, 2])**2-x) < 1e-6))
chk("E6 Neutrinos ohne Umlaufsinn: mit einer schwaecheren Welle (eps 0,7 bis 2,8) passen Massen, theta12 und theta13; dann folgt sin^2 theta23 = 1/2 und delta = +-90 Grad", len(erg) >= 4 and all(z[2] for z in erg) and min(z[1] for z in erg) > .6 and max(z[1] for z in erg) < 2.8, [(z[0], z[1]) for z in erg])
H0, EP, xi = 1.44e-42, 1.2209e19, 4/30000; MU = 2*pi*xi*EP
chk("E7 kein Antrieb: Gesetz aus Dok. 415 gegen die Rueckstellung auf dem Torus 1e-116, Top-Quark 1e-59", (H0/MU)**2 < 1e-115 and 48*173.**4/(8*pi**2)*np.log(MU/173)/(EP**2/(8*pi)*MU**2) < 1e-58)
print(f"\nErgebnis: {ok}/{n}")
