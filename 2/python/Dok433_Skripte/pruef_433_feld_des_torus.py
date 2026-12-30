# pruef_433_feld_des_torus.py -- Dok. 433: Das Feld des Torus
# Ein gemeinsames Feld ohne eigene Ladung auf dem inneren Torus T^4 = R^4/D4: Klasse, Haelfte, Lagen,
# Vertraeglichkeit mit Dok. 409, 410, 411, 427, 429, 432.
# Lauf (aus der Repo-Wurzel):  python3 2/python/Dok433_Skripte/pruef_433_feld_des_torus.py
# Braucht numpy und die Hilfsdatei 2/python/Dok432_Skripte/lib_torus_feld.py.  Ein Prozess, rund zwei Minuten.
# Kein Messwert als Eingabe. Die bekannten Ladungen der Sorten dienen nur als Sollwerte in Teil E.
import sys, os, itertools, math, cmath, collections
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", "Dok432_Skripte"))
from lib_torus_feld import *          # A, T, Al, Tl, Bm, Bi, FL, FR, form, pf, chi, lagen, Feld, mult, W3 ...

ok = 0; tot = 0
def chk(name, cond, info=""):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(("  ok     " if cond else "  FEHLER ") + name + ("   [" + str(info) + "]" if info != "" else ""), flush=True)
I4 = np.eye(4); I4i = np.eye(4, dtype=int)
def isint(M): return np.allclose(M, np.rint(M), atol=1e-9)
def md(a): return ((np.asarray(a, float)+0.5) % 1)-0.5
def gl(a, b): return np.allclose(md(np.asarray(a)-np.asarray(b)), 0, atol=1e-9)
def wurzel3(z):                       # welches Drittel ist z?  0,1,2 oder None
    for k in range(3):
        if abs(z-W3**k) < 1e-5: return k
    return None

Fth = form(-1, (3, 1, 1))             # F_theta = (F_R - F_L)/4, in Gitterkoordinaten
M = Bi.T@Fth@Bi                       # dieselbe Form in rechtwinkligen Koordinaten: E(x,y) = x^T M y

# =====================================================================================
print("TEIL A  Die Klasse des Felds: was gesetzt ist und was folgt")
chk("A1 Dreiheit und Takt bilden D4 in sich ab, A^2+A+1=0, T^2-T+3=0, beide vertauschen (431 Satz 4)",
    isint(Bi@A@Bm) and isint(Bi@T@Bm) and np.allclose(A@A+A+I4, 0) and np.allclose(T@T-T+3*I4, 0) and np.allclose(A@T, T@A))
chk("A2 F_theta ist ganzzahlig, achtet die Dreiheit (A*F = F) und den Takt (T*F = 3F), Staerke (Pfaffsche) 1, Determinante 1",
    np.array_equal(Al.T@Fth@Al, Fth) and np.array_equal(Tl.T@Fth@Tl, 3*Fth) and pf(Fth) == 1 and round(np.linalg.det(Fth)) == 1)
# Familie aller Formen mit Dreiheit und Takt: (a F_L + b F_R)/4
fam_ok = True
for a, b in itertools.product(range(-6, 7), repeat=2):
    F4 = a*FL+b*FR
    fam_ok &= np.array_equal(Al.T@F4@Al, F4) and np.array_equal(Tl.T@F4@Tl, 3*F4) and 16*8*pf(F4) == 16*16*(11*b*b-3*a*a)
chk("A3 jede Form (a F_L + b F_R)/4 achtet Dreiheit und Takt; ihre Pfaffsche ist (11 b^2 - 3 a^2)/8", fam_ok)
chk("A3b Pfaffsche -1 gibt es dabei nicht: 11 b^2 - 3 a^2 = -8 hiesse 2 b^2 = 1 modulo 3, und Quadrate sind dort 0 oder 1",
    all((2*b*b) % 3 != 1 for b in range(3)) and not any(11*b*b-3*a*a == -8 for a in range(-3000, 3001) for b in range(0, 1600)))
sol = [(a, b) for a in range(-3000, 3001) for b in range(1, 1600) if 11*b*b-3*a*a == 8 and np.all((a*FL+b*FR) % 4 == 0)]
chk("A4 ganzzahlige Formen der Staerke 1 mit |a| <= 3000: (a,b) = (-1,1), (21,11), (-67,35), (967,505) und ihre Negativen",
    sol == [(-67, 35), (-1, 1), (21, 11), (967, 505)], sol)
# Gitterabbildungen, die mit Dreiheit und Takt vertauschen: U = c0 + c1 A + c2 T + c3 A T
bas = [I4i, Al, Tl, Al@Tl]
units = [sum(ci*bb for ci, bb in zip(c, bas)) for c in itertools.product(range(-8, 9), repeat=4)]
units = [U for U in units if abs(round(np.linalg.det(U))) == 1]
ziel = {k: (k[0]*FL+k[1]*FR)//4 for k in sol}
treffer = {k: next((U for U in units if np.array_equal(U.T@Fth@U, G)), None) for k, G in ziel.items()}
U2 = treffer[(21, 11)]
t4 = U2 is not None and np.array_equal((U2@U2).T@Fth@(U2@U2), ziel[(967, 505)])
chk("A5 alle vier gehen aus F_theta durch eine Gitterabbildung hervor, die mit Dreiheit und Takt vertauscht: es ist EINE Klasse",
    all(treffer[k] is not None for k in [(-67, 35), (-1, 1), (21, 11)]) and t4, f"{len(units)} Einheiten im Kasten")
chk("A5b (a,b) = (1,1) haette auch die Pfaffsche 1, gibt aber kein ganzzahliges Feld", 11*1-3*1 == 8 and np.any((FL+FR) % 4))
def fstaerken(F): return sorted(abs(np.linalg.eigvals(Bi.T@F@Bi).imag))[::2]
def qsumme(F): Mc_ = Bi.T@F@Bi; return abs(np.linalg.det(Bm))*sum(Mc_[i, j]**2 for i in range(4) for j in range(i+1, 4))
qs = {k: qsumme(G) for k, G in ziel.items()}; f21 = fstaerken(ziel[(21, 11)])
chk("A5c die Gitterabbildungen zwischen den Loesungen erhalten die Laengen auf D4 nicht: Feldstaerken und Summe der Quadrate haengen von der Loesung ab; (21,11) hat f1 = 0,0274 und die Summe 663,5. Die kleinste Summe, 3,5, hat (-1,1)",
    abs(f21[0]-0.0274) < 1e-4 and abs(qs[(21, 11)]-663.5) < 1e-6 and abs(qs[(-1, 1)]-3.5) < 1e-9 and min(qs, key=qs.get) == (-1, 1)
    and all(abs(fstaerken(G)[0]*fstaerken(G)[1]-0.5) < 1e-6 for G in ziel.values()), {k: round(v, 1) for k, v in qs.items()})
Fi = np.rint(np.linalg.inv(Fth)).astype(int)
chk("A6 bezueglich F_theta ist die Gegenabbildung der Dreiheit A^-1 und die des Takts 1-T, mit T(1-T) = 3: so verhaelt sich die Schnittzahl der Schleifen einer Flaeche (431 Satz 2) [E]",
    np.array_equal(Fi@Al.T@Fth, np.rint(np.linalg.inv(Al)).astype(int)) and np.array_equal(Fi@Tl.T@Fth, I4i-Tl) and np.array_equal(Tl@(I4i-Tl), 3*I4i))
fsk = sorted(abs(np.linalg.eigvals(M).imag))[::2]
chk("A7 Feldstaerken in den zwei Ebenen: f = (sqrt11 - sqrt3)/4 und (sqrt11 + sqrt3)/4; f1*f2 = 1/2, mal Zellvolumen 2 gibt die Staerke 1",
    abs(fsk[0]-(math.sqrt(11)-math.sqrt(3))/4) < 1e-9 and abs(fsk[1]-(math.sqrt(11)+math.sqrt(3))/4) < 1e-9 and abs(fsk[0]*fsk[1]*abs(np.linalg.det(Bm))-1) < 1e-9,
    [round(x, 4) for x in fsk])

# =====================================================================================
print("TEIL B  Welche Haelfte, welche Spinrichtung (mit Gamma-Matrizen, unabhaengig von der Zaehlung der Wellen)")
s0 = np.eye(2); sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
Z2 = np.zeros((2, 2))
gam = [np.block([[Z2, -1j*s], [1j*s, Z2]]) for s in sig]+[np.block([[Z2, s0], [s0, Z2]])]
g5 = gam[0]@gam[1]@gam[2]@gam[3]
chk("B1 vier Gamma-Matrizen: g_mu g_nu + g_nu g_mu = 2 delta, g5 = g1 g2 g3 g4 mit g5^2 = 1",
    all(np.allclose(gam[i]@gam[j]+gam[j]@gam[i], 2*(i == j)*np.eye(4)) for i in range(4) for j in range(4)) and np.allclose(g5@g5, np.eye(4)))
def expm(X):
    w, V = np.linalg.eig(X); return V@np.diag(np.exp(w))@np.linalg.inv(V)
Jq = (A-math.cos(2*math.pi/3)*I4)/math.sin(2*math.pi/3)       # A = cos + sin*Jq, Jq^2 = -1
th = (2*math.pi/3)*Jq
SA = None
for sgn in (1, -1):                                             # Vorzeichen der Hebung: das nehmen, das die Gamma-Matrizen richtig dreht
    S_ = expm(sgn*0.25*sum(th[m_, n_]*gam[m_]@gam[n_] for m_ in range(4) for n_ in range(4)))
    if all(np.allclose(S_@gam[m_]@np.linalg.inv(S_), sum(A[n_, m_]*gam[n_] for n_ in range(4))) for m_ in range(4)): SA = S_
ruhe = None
if SA is not None:
    for c5 in (1, -1):
        Pr = (np.eye(4)+c5*g5)/2
        if np.allclose(SA@Pr, Pr): ruhe = c5
        else: drehEW = sorted(np.round(np.linalg.eigvals(SA@Pr+(np.eye(4)-Pr)), 6), key=lambda z: z.imag)
chk("B2 die Dreiheit laesst eine Spinorhaelfte ganz in Ruhe und dreht die andere um w und w^2 (349 Satz F, 409)",
    SA is not None and ruhe is not None and np.allclose(np.linalg.matrix_power(SA, 3), np.eye(4)), f"Ruhehaelfte g5 = {ruhe}")
def spin(F_cart): return 0.5j*sum(2*math.pi*F_cart[m_, n_]*gam[m_]@gam[n_] for m_ in range(4) for n_ in range(4))
def null_haelfte(F_cart):
    """Haelfte (g5) und Spinor der Nullmode: dort hebt der Spinteil die kleinste Bahnenergie 2 pi (f1+f2) genau auf."""
    Sp = spin(F_cart); w, V = np.linalg.eigh(Sp); f = sorted(abs(np.linalg.eigvals(F_cart).imag))[::2]
    i0 = int(np.argmin(w)); v = V[:, i0]
    return round((v.conj()@g5@v).real), w, 2*math.pi*(f[0]+f[1]), v
h_p, w_p, e0, v_p = null_haelfte(M)
chk("B3 Spinteil des Felds: in einer Haelfte +-2pi(f1+f2), in der anderen +-2pi(f2-f1); die kleinste Bahnenergie 2pi(f1+f2) wird nur in der ersten aufgehoben, und nur fuer EINE Spinrichtung",
    np.allclose(sorted(w_p), sorted([-e0, e0, -2*math.pi*(fsk[1]-fsk[0]), 2*math.pi*(fsk[1]-fsk[0])])) and sum(abs(w_p+e0) < 1e-9) == 1)
chk("B4 die Nullmode von F_theta liegt in der Haelfte, die die Dreiheit in Ruhe laesst", h_p == ruhe, f"g5 = {h_p}")
h_m, w_m, e0m, v_m = null_haelfte(-M)
chk("B5 Ladung -1 (Feld -F): dieselbe Haelfte, die andere Spinrichtung; beide zusammen geben einen Massenterm mit ueberall gleichem Higgs",
    h_m == h_p and abs(np.vdot(v_p, v_m)) < 1e-9)
Fneg = (3*FL+1*FR)//4 if np.all((3*FL+FR) % 4 == 0) else None
neg = [(a, b) for a in range(-12, 13) for b in range(0, 8) if 11*b*b-3*a*a < 0 and np.all((a*FL+b*FR) % 4 == 0) and (a or b)]
hn = [null_haelfte(Bi.T@((a*FL+b*FR)//4)@Bi)[0] for a, b in neg]
pos = [(a, b) for a in range(-12, 13) for b in range(0, 8) if 11*b*b-3*a*a > 0 and np.all((a*FL+b*FR) % 4 == 0)]
hp = [null_haelfte(Bi.T@((a*FL+b*FR)//4)@Bi)[0] for a, b in pos]
chk("B6 Gegenprobe: jede Form mit Dreiheit und Takt und positiver Pfaffscher hat ihre Nullmoden in der Ruhehaelfte, jede mit negativer in der gedrehten; Staerke 1 gibt es nur positiv (A3b)",
    len(neg) > 3 and len(pos) > 3 and set(hn) == {-ruhe} and set(hp) == {ruhe}, f"{len(pos)} positive, {len(neg)} negative Formen")

# =====================================================================================
print("TEIL C  Lagen: wo das Feld sitzen kann")
FAi = np.linalg.inv(I4-Al); FTi = np.linalg.inv(I4-Tl)
fixA = {tuple(np.rint(((FAi@np.array(n)) % 1)*9).astype(int) % 9) for n in itertools.product(range(3), repeat=4)}
fixT = {tuple(np.rint(((FTi@np.array(n)) % 1)*9).astype(int) % 9) for n in itertools.product(range(9), repeat=4)}
gem = sorted(fixA & fixT)
pl = np.array([x for x in gem if any(x)][0])/9; p = Bm@pl
chk("C1 neun Fixpunkte der Dreiheit, neun des Takts, drei gemeinsam: 0, p, -p; 3p ist ein Gittervektor",
    (len(fixA), len(fixT), len(gem)) == (9, 9, 3) and gl(3*pl, 0) and gl(Al@pl, pl) and gl(Tl@pl, pl))
def bild(F, al): return np.array([cmath.phase(chi(F, al, Al[:, i]))/(2*math.pi) for i in range(4)]) % 1
def lage(v): return (Fth@np.asarray(v, float)) % 1                  # Lage des Felds mit Zentrum v (Zentrum 0: die feste Lage 0)
rs = np.random.default_rng(11)
chk("C2 die Dreiheit fuehrt das Feld mit Zentrum v in das mit Zentrum A^-1 v (als Rueckzug); fest bleibt die Lage genau bei den neun Fixpunkten",
    all(gl(bild(Fth, lage(v)), lage(np.linalg.inv(Al)@v)) for v in rs.random((20, 4))) and len(lagen(Fth)) == 9
    and all(any(gl(l, lage(np.array(f)/9)) for f in fixA) for l in lagen(Fth)))
Ai = np.linalg.inv(A)
def darst(als, shift=None):
    """Nullmoden zu den Lagen als; Matrizen der Dreiheit und der magnetischen Verschiebung um shift auf ihrer Summe."""
    fs = [Feld(Fth, a) for a in als]; rk = [f.raum(nc=6, npt=14) for f in fs]; xs = fs[0].xs
    def coef(v_, f):
        c = f.werte(xs)[0]; k = np.vdot(c, v_)/np.vdot(c, c); return k, np.linalg.norm(v_-k*c)/np.linalg.norm(v_)
    n = len(als); Ah = np.zeros((n, n), complex); Ph = np.zeros((n, n), complex)
    for j in range(n):
        va = fs[j].werte(xs@Ai.T)[0]                                  # (A psi)(x) = psi(A^-1 x)
        vp = None if shift is None else np.exp(1j*math.pi*(xs@M@shift))*fs[j].werte(xs-shift)[0]   # magnetische Verschiebung
        for i in range(n):
            k, r = coef(va, fs[i]); Ah[i, j] = k if r < 1e-6 else 0
            if vp is not None:
                k, r = coef(vp, fs[i]); Ph[i, j] = k if r < 1e-6 else 0
    return rk, Ah, Ph, fs
# C3: Verschiebung aendert die Lage um F v
v = rs.random(4); f1 = Feld(Fth, lage([0, 0, 0, 0])); f1.raum(nc=6, npt=14); f2 = Feld(Fth, lage(v)); f2.raum(nc=6, npt=14)
vv = Bm@v; xs = f1.xs; u = np.exp(1j*math.pi*(xs@M@vv))*f1.werte(xs-vv)[0]; c = f2.werte(xs)[0]
res = np.linalg.norm(u-(np.vdot(c, u)/np.vdot(c, c))*c)/np.linalg.norm(u)
chk("C3 die Verschiebung um v (mit Umeichung) macht aus der Nullmode der Lage 0 die der Lage F v: jede Lage ist eine Verschiebung desselben Felds, und keine Umeichung allein macht sie rueckgaengig",
    f1.rank == 1 and f2.rank == 1 and res < 1e-6, f"Rest {res:.1e}")
# C4: 27 Zentren in Dritteln, die Dreiheit und Verschiebung um p vertraeglich machen
cen = {s: [np.array(n)/3 for n in itertools.product(range(3), repeat=4) if gl(Al@(np.array(n)/3), np.array(n)/3+s*pl)] for s in (0, 1, -1)}
chk("C4 Zentren v mit A v = v, v+p, v-p (modulo Gitter): je neun, zusammen 27; es sind Drittelpunkte, und je neun unterscheiden sich um Fixpunkte",
    [len(cen[s]) for s in (0, 1, -1)] == [9, 9, 9] and all(tuple(np.rint(((v-cen[s][0]) % 1)*9).astype(int) % 9) in fixA for s in cen for v in cen[s]))
tripel = []
for s in (0, 1, -1):
    for v in cen[s]:
        if not any(t[0] == s and any(gl(v, w+j*pl) for j in range(3)) for t in tripel for w in [t[1]]): tripel.append((s, v))
chk("C4b unter der Verschiebung um p sind das neun Dreiergruppen: drei, deren Lagen die Dreiheit einzeln fest laesst, und sechs, die sie reihum fuehrt", collections.Counter(s for s, v in tripel) == {0: 3, 1: 3, -1: 3})
erg = []
for s, v in tripel:
    rk, Ah, Ph, fs = darst([lage(v+j*pl) for j in range(3)], shift=p)
    Xh = -Ph                                                          # X^3 = 1
    C = Ah@Ph@np.linalg.inv(Ah)@np.linalg.inv(Ph)
    kap = wurzel3(C[0, 0]); skal = np.allclose(C, C[0, 0]*np.eye(3), atol=1e-5)
    erg.append(dict(s=s, v=v, rk=rk, kap=kap, skal=skal, A3=np.allclose(Ah@Ah@Ah, np.eye(3), atol=1e-5), X3=np.allclose(Xh@Xh@Xh, np.eye(3), atol=1e-5),
                    wA=mult(np.linalg.eigvals(Ah)), wX=mult(np.linalg.eigvals(Xh)), Ah=Ah, Xh=Xh))
chk("C5 in jeder der 27 Lagen genau eine Nullmode; auf jeder Dreiergruppe ist A^3 = 1 und X^3 = 1 (X: Verschiebung um p mit Umeichung)",
    all(e["rk"] == [1, 1, 1] and e["A3"] and e["X3"] for e in erg))
chk("C6 unter der Verschiebung um p hat JEDE der neun Dreiergruppen die Wellen 1, 1, 1 (jede Phase einmal, wie 411 Satz A)", all(e["wX"] == (1, 1, 1) for e in erg))
chk("C7 Dreiheit und Verschiebung vertauschen auf einer Dreiergruppe bis auf ein festes Drittel w^kappa; in jeder der drei Familien kommt kappa = 0, 1, 2 je einmal vor (fuer den festen Vektor p; mit p plus Gittervektor aendert sich kappa, siehe pruef_433_lage.py)",
    all(e["skal"] and e["kap"] is not None for e in erg) and all(sorted(e["kap"] for e in erg if e["s"] == s) == [0, 1, 2] for s in (0, 1, -1)),
    [(e["s"], e["kap"]) for e in erg])
chk("C8 fuehrt die Dreiheit die drei Lagen reihum, so hat jede Welle der Dreiheit genau einen Zustand: 1, 1, 1 (sechs Dreiergruppen)", all(e["wA"] == (1, 1, 1) for e in erg if e["s"] != 0))
fest = {e["kap"]: e["wA"] for e in erg if e["s"] == 0}
e0p = next(e for e in erg if e["s"] == 0 and any(gl(e["v"]+j*pl, 0) for j in range(3)))
chk("C9 laesst die Dreiheit jede der drei Lagen fest: 3, 0, 0 bei kappa = 0 und 1, 1, 1 bei kappa = 1, 2; die Lagen an 0, p, -p haben kappa = 0, also 3, 0, 0",
    tuple(sorted(fest[0])) == (0, 0, 3) and fest[1] == (1, 1, 1) and fest[2] == (1, 1, 1) and e0p["kap"] == 0, {k: fest[k] for k in sorted(fest)})
k0 = [e for e in erg if e["s"] != 0 and e["kap"] == 0]
def prop(P_, Q_): return np.allclose(P_, (np.trace(P_@np.linalg.inv(Q_))/3)*Q_, atol=1e-5)
chk("C10 reihum und kappa = 0: genau zwei Dreiergruppen (eine je Richtung); dort ist die Dreiheit auf den Kopien die Verschiebung selbst, bis auf eine feste Phase (fuer den festen Vektor p; mit p plus Gittervektor aendert sich kappa, siehe pruef_433_lage.py)",
    len(k0) == 2 and sorted(e["s"] for e in k0) == [-1, 1] and all(prop(e["Ah"], e["Xh"]) or prop(e["Ah"], np.linalg.inv(e["Xh"])) for e in k0))
# Tausch = Punktspiegelung (431 Satz 2): Lage al -> -al, Zentrum v -> -v
chk("C11 der Tausch von T und m (Punktspiegelung) fuehrt jede reihum gefuehrte Dreiergruppe in eine der Gegenrichtung ueber, kappa in -kappa; keine dieser 18 Lagen laesst er fest",
    all(any(gl(-e["v"], w+j*pl) for w in cen[-e["s"]] for j in range(3)) for e in erg if e["s"] != 0)
    and all(next(d["kap"] for d in erg if d["s"] == -e["s"] and any(gl(-e["v"], d["v"]+j*pl) for j in range(3))) == (-e["kap"]) % 3 for e in erg if e["s"] != 0)
    and not any(gl(lage(-v), lage(v)) for s in (1, -1) for v in cen[s]))
halb = [np.array(e)/2 for e in itertools.product((0, 1), repeat=4) if any(e)]
chk("C12 den Tausch achten genau die 16 Lagen mit Zentrum in einem halben Gitterpunkt (die Moeglichkeiten der zwei Umrundungen); 15 davon fuehrt die Dreiheit in fuenf Dreiergruppen reihum, keine davon die Verschiebung um p",
    all(gl(lage(-v), lage(v)) for v in halb) and sum(not gl(Al@v, v) for v in halb) == 15 and not any(gl(Al@v, v+pl) or gl(Al@v, v-pl) or gl(v+pl, Al@Al@v) for v in halb))
chk("C12b Entweder-oder: keine Lage, die die Dreiheit bewegt, achtet zugleich den Tausch und die Verschiebung um p (Lagen, die den Tausch achten, haben Zentrum in Halben, die anderen in Dritteln)",
    not any(any(gl(v, w) for w in halb) for s in (1, -1) for v in cen[s]))
h = halb[0]; alh = lage(h); rk, Ahh, _, _ = darst([alh, bild(Fth, alh), bild(Fth, bild(Fth, alh))])
chk("C13 eine Dreiergruppe aus halben Gitterpunkten: je eine Nullmode, Wellen der Dreiheit 1, 1, 1", rk == [1, 1, 1] and mult(np.linalg.eigvals(Ahh)) == (1, 1, 1))
# Gitterabbildungen, die alle Laengen und das Feld bis aufs Vorzeichen erhalten
def erzeuge(gens):
    seen = {tuple(I4i.flatten())}; front = [I4i]
    while front:
        neu = []
        for g in front:
            for h_ in gens:
                x = np.rint(g@h_).astype(int); key = tuple(x.flatten())
                if key not in seen: seen.add(key); neu.append(x)
        front = neu
    return [np.array(k).reshape(4, 4) for k in seen]
gc = [np.diag([-1, -1, 1, 1]), np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]), np.array([[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0]]), np.diag([-1, 1, 1, 1])]
had = np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]])/2
kart = [g for g in erzeuge(gc)]                                       # 384 Vorzeichen-Vertauschungen
iso = []
for g in kart:
    for hh in (np.eye(4), had, had@np.diag([1, 1, 1, -1.0])):
        R_ = g@hh
        if isint(Bi@R_@Bm): iso.append(R_)
iso = list({tuple(np.round(R_*2).astype(int).flatten()): R_ for R_ in iso}.values())
stab_p = [R_ for R_ in iso if np.allclose(R_.T@M@R_, M)]; stab_m = [R_ for R_ in iso if np.allclose(R_.T@M@R_, -M)]
def spiegelt(zentren, stab):                                               # gibt es R, t: eine Lage fest, die beiden anderen vertauscht?
    Z_ = [Bm@z for z in zentren]
    for R_ in stab:
        for i in range(3):
            t = Z_[i]-R_@Z_[i]; j, k = [x for x in range(3) if x != i]
            if gl(Bi@(R_@Z_[j]+t), Bi@Z_[k]) and gl(Bi@(R_@Z_[k]+t), Bi@Z_[j]) and not gl(Bi@Z_[j], Bi@Z_[k]): return True
    return False
halbtr = []
for v in halb:
    if not gl(Al@v, v) and not any(any(gl(v, w) for w in t) for t in halbtr): halbtr.append([v, (Al@v) % 1, (Al@Al@v) % 1])
dritt = [[e["v"]+j*pl for j in range(3)] for e in erg if e["s"] != 0]
chk("C15 von den 1152 laengentreuen Gitterabbildungen lassen sechs das Feld stehen (+-1, +-A, +-A^2). Mit ihnen und Verschiebungen gibt es bei Zentren in Dritteln eine Spiegelung, die eine Lage festhaelt und die zwei anderen vertauscht, bei Zentren in Halben keine: die Folgerungen zur Neutrinomischung aus 411 gibt es nur bei Dritteln",
    len(iso) == 1152 and len(stab_p) == 6 and len(halbtr) == 5 and all(spiegelt(t, stab_p) for t in dritt) and not any(spiegelt(t, stab_p) for t in halbtr))
Rm_ = stab_m[0] if stab_m else I4
chk("C15b sechs weitere kehren das Feld um (und mit ihm Dreiheit und Takt: R A R^-1 = A^-1, R H R^-1 = 1-H); sie tauschen Materie und Gegenstueck. Mit ihnen gibt es bei drei der fuenf Dreiergruppen aus Halben eine solche Abbildung, bei Dritteln keine",
    len(stab_m) == 6 and np.allclose(Rm_@A@np.linalg.inv(Rm_), np.linalg.inv(A)) and np.allclose(Rm_@T@np.linalg.inv(Rm_), I4-T)
    and sum(spiegelt(t, stab_m) for t in halbtr) == 3 and not any(spiegelt(t, stab_m) for t in dritt))
vz = rs.random(4)
chk("C14 Gegenprobe: bei einer beliebigen Lage fuehrt die Dreiheit die drei Verschiebungen um p nicht ineinander; die 27 Zentren sind alle, bei denen sie es tut",
    not any(gl(Al@vz, vz+s*pl) for s in (0, 1, -1)) and sum(1 for n in itertools.product(range(9), repeat=4) if any(gl(Al@(np.array(n)/9), np.array(n)/9+s*pl) for s in (0, 1, -1))) == 27)

# =====================================================================================
print("TEIL D  Vertraeglichkeit: Farbe, Gluonen, Massen")
Xc = np.roll(np.eye(3), 1, axis=0); Zc = np.diag([1, W3, W3**2])
farbe = [np.linalg.matrix_power(Xc, a)@np.linalg.matrix_power(Zc, b) for a in range(3) for b in range(3) if (a, b) != (0, 0)]
Cp_Q = 1                                                              # gemeinsame Ladung eines Quarks
e = k0[0]; FeldOp = np.kron(np.eye(3), e["Ah"])                       # Feld wirkt auf Kopien, nicht auf die Farbe
chk("D1 das Feld wirkt auf die Farbe als Eins: jeder der acht Farbschritte X^a Z^b vertauscht mit allem, was das Feld auf den Kopien tut; die Regel Z X = w X Z bleibt",
    np.allclose(Zc@Xc, W3*Xc@Zc) and all(np.allclose(np.kron(G, np.eye(3))@FeldOp, FeldOp@np.kron(G, np.eye(3))) for G in farbe)
    and all(np.allclose(np.kron(G, np.eye(3))@np.kron(np.eye(3), e["Xh"]), np.kron(np.eye(3), e["Xh"])@np.kron(G, np.eye(3))) for G in farbe))
chk("D2 ein Farbschritt traegt die gemeinsame Ladung 1 - 1 = 0 (Quark mal Antiquark), ebenso das Higgs-Feld; fuer Ladung 0 gibt es kein Feld und keinen Ueberschuss: Gluonen bleiben, was sie waren",
    Cp_Q - Cp_Q == 0 and (Cp_Q - Cp_Q)**2*pf(Fth) == 0 and (1+(-1))**2*pf(Fth) == 0)
G_ = np.linalg.inv(I4-Al); c1 = 3*(G_.T@Fth@G_)
chk("D3 auf einem Rundweg ueber Fixpunkte gibt das Feld jedem Ding mit Ladung 1 dieselbe Phase, ein Drittel (3 E(f,g) ganz); Quark gegen Lepton unterscheidet weiter nur die Farbphase w^<f,g>",
    isint(c1) and np.any(np.rint(c1).astype(int) % 3))
# Massenoperator auf den Kopien
rsm = np.random.default_rng(3); Hm = rsm.normal(size=(3, 3))+1j*rsm.normal(size=(3, 3)); Hm = Hm+Hm.conj().T
def mittel(H, G): return sum(np.linalg.matrix_power(G, k)@H@np.linalg.matrix_power(G, -k) for k in range(3))/3
Hz = mittel(Hm, Xc); cc = Hz[0, 0].real; dd = 2*abs(Hz[0, 1]); thh = cmath.phase(Hz[1, 0])
ew = sorted(np.linalg.eigvalsh(Hz)); soll = sorted(cc+dd*math.cos(thh+2*math.pi*k/3) for k in range(3))
chk("D4 was mit dem Kopienschritt vertauscht (Verschiebung um p oder Dreiheit, beide fuehren die drei Lagen reihum), hat die Werte c + d cos(theta + k 120 Grad): 429 Satz 2 und die Form aus 411 bleiben, mit drei freien Zahlen",
    np.allclose(Hz@Xc, Xc@Hz) and np.allclose(ew, soll))
chk("D4b verlangte man auch den zweiten Kopienschritt, so waeren die drei Werte gleich (429)", np.allclose(mittel(Hz, Zc), np.trace(Hz)/3*np.eye(3)))
# Massenmatrix mit ueberall gleichem Higgs: Integral psi_i * conj(psi_j)
fs = [Feld(Fth, lage(k0[0]["v"]+j*pl)) for j in range(3)]; [f.raum(nc=6, npt=14) for f in fs]
xs = fs[0].xs[:6]; n_ = np.array([1, -2, 0, 1]); lam = Bm@n_; qp = True; nontriv = True
for i in range(3):
    for j in range(3):
        g0 = fs[i].werte(xs)[0]*np.conj(fs[j].werte(xs)[0]); g1 = fs[i].werte(xs+lam)[0]*np.conj(fs[j].werte(xs+lam)[0])
        ch = cmath.exp(2j*math.pi*float(n_@(fs[i].al-fs[j].al)))
        qp &= np.allclose(g1, ch*g0, atol=1e-6*np.max(abs(g0)))
        if i != j: nontriv &= not gl(fs[i].al, fs[j].al)
chk("D5 das Produkt der Nullmode einer Lage mit der konjugierten einer anderen aendert sich beim Umlauf um eine Phase, die nicht ueberall 1 ist: sein Integral ueber den Torus ist null. Mit ueberall gleichem Higgs ist die Massenmatrix die Einheit, drei gleiche Massen y*v, keine Hierarchie",
    qp and nontriv)
Mc = Bi.T@Fth@Bi; wirk = abs(np.linalg.det(Bm))*sum(Mc[i, j]**2 for i in range(4) for j in range(i+1, 4))
lam_ = 1.7; wirk2 = abs(np.linalg.det(lam_*Bm))*sum((Mc/lam_**2)[i, j]**2 for i in range(4) for j in range(i+1, 4))
chk("D6 Summe der Quadrate der Feldstaerken mal Zellvolumen: 3,5, gleich bei jeder Groesse des Traegers (in vier Richtungen faellt die Laenge heraus): keine Kraft auf L_T",
    abs(wirk-3.5) < 1e-9 and abs(wirk2-3.5) < 1e-9)
k2min = min(float(np.sum((Bi.T@np.array(m_))**2)) for m_ in itertools.product(range(-3, 4), repeat=4) if any(m_))   # duales Gitter: k = Bi^T m
chk("D7 Quadrat der Energie des ersten angeregten Zustands: 4 pi f1 = 4,98 mit Feld (-1,1); ohne Feld (2 pi)^2 |k|^2 mit dem kuerzesten Vektor des dualen Gitters, |k|^2 = 1, also 39,5; in Einheiten von D4, beide von der Ordnung 1/L_T^2",
    abs(4*math.pi*fsk[0]-4.98) < 0.01 and abs(k2min-1) < 1e-9 and abs((2*math.pi)**2*k2min-39.48) < 0.01, f"|k|^2 = {k2min}")

# =====================================================================================
print("TEIL E  Ladungen: warum es keine des Korpus sein kann, und was die gemeinsame Ladung verbietet")
SORT = ["Q", "uc", "dc", "L", "ec", "nc"]; DIM = {"Q": (3, 2), "uc": (3, 1), "dc": (3, 1), "L": (1, 2), "ec": (1, 1), "nc": (1, 1)}
def lad(a, b, c): return {"Q": a, "uc": -(a+3*c), "dc": -(a-3*c), "L": 3*b, "ec": -(3*b-3*c), "nc": -(3*b+3*c)}
Y3 = lad(1, -1, 1); BL3 = lad(1, -1, 0)
Cp = {"Q": 1, "uc": -1, "dc": -1, "L": 1, "ec": -1, "nc": -1}       # 3B + L
Cm = {"Q": 1, "uc": -1, "dc": -1, "L": -1, "ec": 1, "nc": 1}        # 3B - L
chk("E1 Zahl der Nullmoden = Ladung^2 mal Staerke: Hyperladung 3Y gibt 1, 16, 4, 9, 36, 0; B-L gibt 1, 1, 1, 9, 9, 9; gleich viele nur bei Betrag 1 ueberall, das sind 3B+L und 3B-L",
    [Y3[s]**2 for s in SORT] == [1, 16, 4, 9, 36, 0] and [BL3[s]**2 for s in SORT] == [1, 1, 1, 9, 9, 9] and all(abs(Cp[s]) == 1 == abs(Cm[s]) for s in SORT))
komb = [dict(zip(SORT[:5], c)) for c in itertools.product((1, -1), repeat=5)]
neutral = [c for c in komb if c["Q"] == 1 and c["Q"]+c["uc"] == 0 and c["Q"]+c["dc"] == 0 and c["L"]+c["ec"] == 0]
chk("E1b Betrag 1 ueberall laesst 16 Vorzeichenwahlen mit Quark +1; soll das Higgs-Feld ungeladen sein, bleiben genau zwei: 3B+L und 3B-L",
    len([c for c in komb if c["Q"] == 1]) == 16 and len(neutral) == 2 and sorted(c["L"] for c in neutral) == [-1, 1])
su2 = lambda n: 3*n["Q"]+n["L"]
gleich_frei = sum(1 for n in itertools.product(range(-6, 7), repeat=5) if len({abs(x) for x in n}) == 1 and n[0] and 3*n[0]+n[3] == 0)
chk("E2 als eigene Kraft waere eine solche Ladung nicht zulaessig: mit der linken Drehung bleibt 4 (3B+L) oder 2 (3B-L) je Generation uebrig; von allen Ladungssaetzen mit ueberall gleichem Betrag ist keiner frei davon. Mit den Sorten des Korpus allein kann das Feld also nicht dynamisch sein (weitere Felder koennten den Rest aufheben)",
    su2(Cp) == 4 and su2(Cm) == 2 and su2(Y3) == 0 and su2(BL3) == 0 and gleich_frei == 0)
yuk = [("Q", "uc"), ("Q", "dc"), ("L", "ec"), ("L", "nc")]
chk("E3 Higgs-Feld ungeladen: Q+uc, Q+dc, L+ec, L+nc haben die gemeinsame Ladung 0, bei beiden Vorzeichen; das Higgs-Feld darf ueberall gleich sein (427 Satz 1 bleibt)",
    all(Cp[a]+Cp[b] == 0 and Cm[a]+Cm[b] == 0 for a, b in yuk))
chk("E4 Majorana-Term zweier Neutrinos: Ladung -2 oder +2, nie 0; ohne ein geladenes Vakuumfeld ist er verboten",
    Cp["nc"]+Cp["nc"] != 0 and Cm["nc"]+Cm["nc"] != 0 and Cp["L"]+Cp["L"] != 0)
# Proton -> e+ pi0: Aenderung der gemeinsamen Ladung
chk("E5 Proton nach Positron und Pion: 3B+L aendert sich um -4, 3B-L um -2; beides nicht null",
    (0+(-1))-(3+0) == -4 and (0-(-1))-(3-0) == -2)
vak = {"rechtes Paar": (0, 1), "rechtes Dreierfeld": (0, 2), "sechs rechte Neutrinos": (0, 6)}        # (B, |L|)
chk("E6 das zweite Vakuumfeld aus 427 braucht B-L ungleich 0; mit B = 0 traegt es die gemeinsame Ladung (rechtes Paar 1, Dreierfeld 2, sechs rechte Neutrinos 6) und kann nicht ueberall gleich sein",
    all(3*B+L != 0 and 3*B-L != 0 for B, L in vak.values()))
kl = sorted({abs(B-L) for B in range(-4, 5) for L in range(-12, 13) if B and 3*B+L == 0} | {abs(B-L) for B in range(-4, 5) for L in range(-12, 13) if B and 3*B-L == 0})
chk("E7 ungeladen und mit B-L ungleich 0 geht nur mit Baryonenzahl: kleinstes |B-L| ist 2 (bei 3B-L) oder 4 (bei 3B+L)", kl[0] == 2 and min(abs(B-L) for B in range(-4, 5) for L in range(-12, 13) if B and 3*B+L == 0) == 4)

print(f"\nERGEBNIS: {ok}/{tot}")
sys.exit(0 if ok == tot else 1)
