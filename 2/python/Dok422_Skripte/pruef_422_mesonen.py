# pruef_422_mesonen.py -- Dok. 422: Masse je Quark in Mesonen und Baryonen mit gleichgerichteten Spins. numpy, scipy. Messwerte: PDG, ueber Ladungen gemittelt.
import numpy as np
from itertools import permutations
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
ok = n_ = 0
def chk(name, cond, info=""):
    global ok, n_
    n_ += 1; ok += bool(cond); print(("  ok   " if cond else "  FEHLER ")+name+(f"   [{info}]" if len(str(info)) else ""))
# --- Farbkopplung je Quark
l = np.zeros((8, 3, 3), complex)
for k, (a, b) in zip((0, 3, 5), ((0, 1), (0, 2), (1, 2))): l[k][a, b] = l[k][b, a] = 1; l[k+1][a, b] = -1j; l[k+1][b, a] = 1j
l[2] = np.diag([1, -1, 0]); l[7] = np.diag([1, 1, -2])/3**.5; T = l/2
s = np.eye(3).reshape(9)/3**.5; e = np.zeros((3, 3, 3))
for p in permutations(range(3)): e[p] = np.linalg.det(np.eye(3)[list(p)])
e = e.reshape(27)/6**.5
mes = sum(s@np.kron(t, -t.conj())@s for t in T).real; bar = 3*sum(e@np.kron(np.kron(t, t), np.eye(3))@e for t in T).real
chk("A  Farbkopplung je Quark ist im Meson und im Baryon -2/3", abs(mes/2+2/3) < 1e-12 and abs(bar/3+2/3) < 1e-12)
# --- Massen ohne Spinkraft
pi, rho, Ks, phi, N, De, Sig, Ss, Xs, Om = 138.04, 775.3, 893.6, 1019.5, 938.9, 1232., 1193.2, 1384.6, 1533.4, 1672.5
D = De-N; x = (Ss-Sig)/D; u = D/6
chk("B1 b/a = 0,65", abs(x-.65) < .01, round(x, 3))
B = np.array([De-3*u, Ss-u*(1+2*x), Xs-u*(2*x+x*x), Om-3*u*x*x])
def meson(A): m = np.array([rho-A/4, Ks-A*x/4, phi-A*x*x/4]); return m, np.array([1.5*m[0], m[1]+m[0]/2, m[1]+m[2]/2, 1.5*m[2]])
m, V = meson(rho-pi); d = (B-V)/3
chk("B2 Tabelle: Baryonen, Mesonen, Ueberschuss je Quark", (np.round(B) == [1085, 1272, 1449, 1610]).all() and (np.round(V) == [924, 1098, 1265, 1427]).all() and (np.round(d) == [54, 58, 61, 61]).all(), (B.round(1), V.round(1), d.round(1)))
chk("B3 je strange-Quark 168 und 175 MeV", round((m[2]-m[0])/2) == 168 and round((B[3]-B[0])/3) == 175)
d2 = (B-meson(4/3*D)[1])/3
chk("B4 mit der Spinkraft aus dem Proton 23 bis 48 MeV", round(d2[0]) == 23 and round(d2[3]) == 48, d2.round(1))
# --- Bewegung mit ruhendem Schwerpunkt, linearer Strang, Gauss; GeV
def ek(m, s): return quad(lambda p: 4*np.pi*p*p*(np.pi*s*s)**-1.5*np.exp(-p*p/s/s)*np.sqrt(p*p+m*m), 0, 12*s)[0]
rng = np.random.default_rng(1); R, L = rng.normal(size=(2, 400000, 3))/2**.5
a = R*2**.5; c = (R+3**.5*L)/2**.5; k = np.sort([np.linalg.norm(v, axis=1) for v in (a, c, c-a)], 0)
F = np.linalg.norm(np.cross(a, c), axis=1)/2; Y = np.where(k[2]**2 > k[0]**2+k[1]**2+k[0]*k[1], k[0]+k[1], np.sqrt((k**2).sum(0)/2+2*3**.5*F))
h, y = k.sum(0).mean()/2, Y.mean(); sig = .18; hc = .19733
mini = lambda f: minimize_scalar(f, bounds=(.1, 2), method="bounded").fun
erg = {}
for mq in (0, .0935, .3):
    M = mini(lambda s: 2*ek(mq, s)+sig*2/np.pi**.5/s)/2
    erg[mq] = [1000*M]+[1000*(mini(lambda s: 3*ek(mq, (2/3)**.5*s)+sig*w/s)/3-M) for w in (h, y)]
chk("C1 halbe Paare 45 bis 50, Knoten 76 bis 85 MeV je Quark", all(44 < v[1] < 51 and 75 < v[2] < 86 for v in erg.values()), {q: [round(z) for z in v] for q, v in erg.items()})
chk("C2 je Quark im Meson 677 MeV gerechnet, 308 aus den Massen, Abstand rund 370", abs(erg[0][0]-677) < 1 and round(m[0]/2) == 308)
chk("C3 0,18 GeV^2 = 0,9 GeV/fm; Knoten im Mittel 10 % laenger als halbe Paare", abs(sig/hc-.91) < .01 and abs(y/h-1.10) < .01, round(y/h, 3))
# --- dazu die Anziehung bei kleinem Abstand: -(4/3) alpha_s/r im Meson, -(2/3) alpha_s/r je Paar im Baryon; <1/r> = 2s/sqrt(pi) bzw. sqrt(2) s/sqrt(pi)
def lauf(al, mq):
    M = mini(lambda s: 2*ek(mq, s)+sig*2/np.pi**.5/s-4/3*al*2*s/np.pi**.5)/2
    return [1000*M]+[1000*(mini(lambda s: 3*ek(mq, (2/3)**.5*s)+sig*w/s-3*2/3*al*2**.5*s/np.pi**.5)/3-M) for w in (h, y)]
al = 3*(4/30000)**.25; e1 = {q: lauf(al, q) for q in (0, .0935, .3)}
chk("D1 mit alpha_s = 3 xi^(1/4) = 0,3224: leichte Quarks 56 MeV Ueberschuss, 600 MeV je Quark im Meson", abs(al-.3224) < 1e-4 and abs(e1[0][1]-56) < 1 and abs(e1[0][0]-600) < 1, {q: [round(z) for z in v] for q, v in e1.items()})
e2 = lauf(.5, 0); chk("D2 mit alpha_s = 0,5: 60 MeV", abs(e2[1]-60) < 1, [round(z) for z in e2])
# --- magnetisches Moment des Quarks im schwankenden Vakuumfeld (Simonov 2001): je Quark -f sigma/(pi omega), f = 2 (spaeter 1,5); Meson in 24 Oszillatorzustaenden
from scipy.special import eval_genlaguerre, gammaln
X, W = np.polynomial.legendre.leggauss(1500); X = (X+1)*10; W = W*10; K = 24; vz = np.outer((-1.)**np.arange(K), (-1.)**np.arange(K))
def genau(L, al):
    U = np.array([np.exp(.5*(np.log(2)+gammaln(n+1)-gammaln(n+L+1.5)))*X**(L+1)*np.exp(-X*X/2)*eval_genlaguerre(n, L+.5, X*X) for n in range(K)])
    TT = (U*W*X)@U.T*vz; H = lambda b: 2*b*TT+(U*W*(sig*X/b-4/3*al*b/X))@U.T
    b = minimize_scalar(lambda b: np.linalg.eigvalsh(H(b))[0], bounds=(.2, 1.5), method="bounded").x
    en, v = np.linalg.eigh(H(b)); v = v[:, 0]; return 1000*en[0], b*(v@TT@v), hc/2*np.sqrt(v@((U*W*(X/b)**2)@U.T)@v)
def gauss(al):   # Energie und omega je Quark, Meson und Baryon
    e = lambda s: 2*s/np.pi**.5
    A = lambda s: 2*e(s)+sig*2/np.pi**.5/s-4/3*al*e(s); C = lambda s: 3*(2/3)**.5*e(s)+sig*h/s-2*al*2**.5*s/np.pi**.5
    p, q = (minimize_scalar(f, bounds=(.1, 2), method="bounded").x for f in (A, C)); return 1000*A(p)/2, e(p), 1000*C(q)/3, (2/3)**.5*e(q)
ab = lambda o, f: 1000*f*sig/np.pi/o
(E0, o0, r0), (E1, o1, _) = genau(0, al), genau(1, al); gm, om, gb, ob = gauss(al)
v = {f: (E0/2-ab(o0, f), E1-E0+2*ab(o0, f)-2*ab(o1, f), gb-gm+ab(om, f)-ab(ob, f)) for f in (0, 2, 1.5)}
chk("E1 ohne: 584, 520, 56 MeV", all(abs(a_-b_) < 1.5 for a_, b_ in zip(v[0], (584, 520, 56))), np.round(v[0], 1))
chk("E2 mit Faktor 2: 288, 630, 72 MeV; mit 1,5: 362 je Quark", all(abs(a_-b_) < 1.5 for a_, b_ in zip(v[2], (288, 630, 72))) and abs(v[1.5][0]-362) < 1.5, (np.round(v[2], 1), np.round(v[1.5], 1)))
chk("E3 Halbmesser 0,36 fm", abs(r0-.36) < .01, round(r0, 3))
z = genau(0, .9); chk("E4 selbst alpha_s = 0,9 gibt noch ueber 308 MeV je Quark", z[0]/2 > 308 and lauf(.9, 0)[1] > 70 and genau(1, .9)[0]-z[0] > 750, round(z[0]/2))
print(f"\nErgebnis: {ok}/{n_}")
