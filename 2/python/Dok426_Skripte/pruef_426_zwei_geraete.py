#!/usr/bin/env python3
"""Pruefskript zu Dok. 426 (Zwei Geraete, eine Tafel).
Teil 1: Satz 1, ein Geraet: |psi|^2 genau dann, wenn die Anteile des Geraets gleichverteilt sind.
Teil 2: Die Tafel: Rechenbeispiel in Bruechen, Satz 2 fuer zwei bis vier Teilchen, wie oft der erste Abschluss den zweiten aendert.
Teil 3: Satz 3 (Hauptsatz), das voll verschraenkte Paar, Satz 4 (ein einziges Paar genuegt).
Teil 4: Reihenfolge, Satz 5 (nicht zugleich), durchgehende Zeit des geschlossenen Raums.
Teil 5: Laufzeit der Verbindung.
Teil 6: Satz 6, warum S bei 2 Wurzel 2 endet, und woher die runde Zustandskugel kommt.
Teil 7: Rauschen an den Zeigern als moeglicher Vorgang, mit seinen Bedingungen; ein Uhrwerk ohne Zufallszahl.
Teil 8: Was sich messen laesst, Satz 7 (Signal und Abweichung).
Teil 9: Satz 8, wenn das Geraet nicht stillsteht (schwankender Grat, faires Spiel).
Aufruf: python3 pruef_426_zwei_geraete.py   (numpy, scipy; unter zwei Minuten)"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(_k, "1")
import itertools, math, random, time
from fractions import Fraction as Fr
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
T0 = time.time(); ok = n_ = 0
def p(name, b, info=""):
    global ok, n_; n_ += 1; ok += bool(b); print(("[ok]     " if b else "[FEHLER] ")+name+(": "+info if info else ""), flush=True)
rng = np.random.default_rng(426); random.seed(426)
XI = 4/30000; W2 = math.sqrt(2)
def sieger(q, a): return np.argmin(q/np.maximum(a, 1e-300), axis=-1)                       # Regel (1): kleinster Quotient
def gleich(N, d): return rng.exponential(size=(N, d))                                       # Anteile des Geraets, gleichverteilt (Normieren aendert den Sieger nicht)
def teilung(d): x = rng.exponential(size=d); return x/x.sum()

print("== Teil 1: Ein Geraet")
def det(M):
    M = [r[:] for r in M]; d = Fr(1); m = len(M)
    for c in range(m):
        q = next((r for r in range(c, m) if M[r][c] != 0), None)
        if q is None: return Fr(0)
        if q != c: M[c], M[q] = M[q], M[c]; d = -d
        d *= M[c][c]
        for r in range(c+1, m):
            f = M[r][c]/M[c][c]
            for k in range(c, m): M[r][k] -= f*M[c][k]
    return d
gut = True
for m in range(2, 7):
    for _ in range(40):
        w = [random.randint(1, 60) for _ in range(m)]; a = [Fr(x, sum(w)) for x in w]; w = [random.randint(1, 997) for _ in range(m)]; q = [Fr(x, sum(w)) for x in w]
        i = min(range(m), key=lambda j: q[j]/a[j]); t = q[i]/a[i]                               # q = t a + Summe (q_j - t a_j) e_j, j != i
        gew = [t]+[q[j]-t*a[j] for j in range(m) if j != i]; gut &= min(gew) >= 0 and sum(gew) == 1
        for j in range(m):
            if j != i: s = q[j]/a[j]; gut &= min([s]+[q[k]-s*a[k] for k in range(m) if k != j]) < 0 or s == t   # in keinem anderen Teil
        E = [[Fr(int(r == c)) for c in range(m)] for r in range(m)]; E[i] = a[:]; gut &= abs(det(E)) == a[i]
p("Der Punkt des Teilchens teilt den Koerper aller Teilungen in Stuecke; das Stueck i hat den Rauminhalt p_i (2 bis 6 Ausgaenge, in Bruechen)", gut)
N = 600000; ab = 0
for d in (2, 3, 5, 8): a = teilung(d); ab = max(ab, np.abs(np.bincount(sieger(gleich(N, d), a), minlength=d)/N-a).max())
p("gleichverteilte Anteile geben |psi_i|^2 bei 2, 3, 5 und 8 Ausgaengen", ab < .003, f"groesste Abweichung {ab:.4f}")
ecke = lambda q, a, b: np.mean((q[:, 0] >= a*q[:, 2]) & (q[:, 1] >= b*q[:, 2])); Q1, Q2 = gleich(N, 3), rng.gamma(2., size=(N, 3))
e1 = max(abs(ecke(Q1, a, b)-1/(1+a+b)) for a in (.3, 1, 2.5) for b in (.2, 1, 3)); e2 = max(abs(ecke(Q2, a, b)-1/(1+a+b)) for a in (.3, 1, 2.5) for b in (.2, 1, 3))
p("Umkehrung: die Ecken P(q1/q3>=a, q2/q3>=b) sind 1/(1+a+b) nur bei Gleichverteilung", e1 < .003 and e2 > .03, f"{e1:.4f} gegen {e2:.3f} bei einer anderen Verteilung")
q = rng.random(N); f1, f2 = np.sqrt(q), np.sqrt(1-q); ab = max(abs(np.mean(f1**2*(1-a) < f2**2*a)-a) for a in (.1, .3, .8))
p("feste Phasen, gleichverteilte Anteile: das Geraet hat eine Vorzugsrichtung und gibt trotzdem |psi|^2", ab < .003 and abs(np.mean(f1*f2)-math.pi/8) < 2e-3, f"Vorzugsrichtung {np.mean(f1*f2):.3f} statt 0")
springt = lambda a: Fr(sum(l < 2*a-1 for l in (Fr(-1, 2), Fr(1, 2))), 2)
p("Grat springt regellos zwischen -1/2 und +1/2: bei p = 0,7 kommt der Ausgang in 1/2 der Laeufe", springt(Fr(7, 10)) == Fr(1, 2) and springt(Fr(3, 10)) == Fr(1, 2) and springt(Fr(8, 10)) == 1)
r = np.mean(sieger(rng.normal(size=(N, 2))**2, np.array([.3, .7])) == 0); p("mit reellen statt komplexen Zahlen im Geraet kaeme (2/pi) arcsin sqrt p", abs(r-2/math.pi*math.asin(math.sqrt(.3))) < .003 and abs(r-.3) > .05, f"{r:.3f} statt 0,300")

print("== Teil 2: Zwei Teilchen, eine Tafel")
TA = [[Fr(40, 100), Fr(10, 100)], [Fr(5, 100), Fr(45, 100)]]                                      # Tafel des Rechenbeispiels: Zeilen A = +,-; Spalten B = +,-
def lauf(T, qa, qb, zuerst):
    k = lambda q, a: min(range(len(a)), key=lambda j: q[j]/a[j] if a[j] else math.inf); Z = [sum(z) for z in T]; S = [sum(c) for c in zip(*T)]
    if zuerst == "A": i = k(qa, Z); return i, k(qb, [x/Z[i] for x in T[i]])
    j = k(qb, S); return k(qa, [z[j]/S[j] for z in T]), j
qa, qb = (Fr(3, 10), Fr(7, 10)), (Fr(7, 10), Fr(3, 10))
lage = lambda a: 2*a-1; z0, z1 = lage(TA[0][0]+TA[1][0]), lage(TA[0][0]/sum(TA[0]))
p("Rechenbeispiel: dieselben Lagen geben (+,+), wenn A zuerst abschliesst, und (-,-), wenn B zuerst abschliesst", lauf(TA, qa, qb, "A") == (0, 0) and lauf(TA, qa, qb, "B") == (1, 1))
p("Rechenbeispiel als Grat: A Kugel 0, Grat -0,4; B Kugel -0,1, nach As Abschluss 0,6, Grat 0,4", (lage(sum(TA[0])), lage(qa[0]), z0, z1, lage(qb[0])) == (0, Fr(-2, 5), Fr(-1, 10), Fr(3, 5), Fr(2, 5)))
sp = [Fr(0), Fr(5, 55), Fr(10, 55), Fr(40, 45), Fr(1, 2), Fr(8, 10), Fr(1, 10), Fr(45, 100), Fr(1)]; sp = sorted(set(sp)); mi = [((a+b)/2, b-a) for a, b in zip(sp, sp[1:])]   # Einheitsquadrat, an allen Schwellen geteilt
fl = {"A": {}, "B": {}}; anders = geaendert = gleichgrat = Fr(0)
for u, du in mi:
    gleichgrat += du*(lauf(TA, (u, 1-u), (u, 1-u), "A")[1] == 0)
    for v, dv in mi:
        r = {z: lauf(TA, (u, 1-u), (v, 1-v), z) for z in "AB"}
        for z in "AB": fl[z][r[z]] = fl[z].get(r[z], 0)+du*dv
        anders += du*dv*(r["A"] != r["B"]); geaendert += du*dv*(r["A"][1] != (0 if v < Fr(45, 100) else 1))
p("Flaechen im Quadrat der beiden Lagen: 40, 10, 5 und 45 %, gleich wer zuerst abschliesst", all(fl[z].get((i, j), 0) == TA[i][j] for z in "AB" for i in (0, 1) for j in (0, 1)))
p("im Rechenbeispiel haengt der einzelne Lauf in 45 % der Faelle davon ab, wer zuerst abschliesst", abs(float(anders)-.4525) < 5e-4, f"{float(anders):.4f}")
halb = sum(abs(TA[i][j]-sum(TA[i])*(TA[0][j]+TA[1][j])) for i in (0, 1) for j in (0, 1))/2
p("As Abschluss aendert Bs Ausgang in 35 % der Laeufe; weniger geht nicht (halbe Summe der Abstaende vom Produkt)", geaendert == halb == Fr(35, 100))
p("gleicher Grat in beiden Geraeten: B zeigt + in 50 % statt in 45 % der Laeufe", gleichgrat == Fr(1, 2))
def cv(m): v = rng.normal(size=m)+1j*rng.normal(size=m); return v/np.linalg.norm(v)
def basis(d): return np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))[0]
def tafel(psi, bas):                                                                        # gemeinsame Anteile |<a_i b_j ...|Psi>|^2
    t = psi.reshape([b.shape[0] for b in bas])
    for m, b in enumerate(bas): t = np.moveaxis(np.tensordot(b.conj().T, t, axes=(1, m)), 0, m)
    return np.abs(t)**2
def zeile(P, k, fertig, m):                                                                 # Anteile von Teilchen m, wenn die Ausgaenge k der fertigen Teilchen feststehen
    ax = tuple(a for a in range(P.ndim) if a not in fertig and a != m); M = P.sum(axis=ax, keepdims=True) if ax else P
    return M[tuple(k[a] if a in fertig else (slice(None) if a == m else 0) for a in range(P.ndim))]
ab = 0
for dims in ((2, 2), (3, 2), (3, 4), (2, 3, 2), (2, 2, 2, 2)):
    for _ in range(4):
        P = tafel(cv(int(np.prod(dims))), [basis(d) for d in dims])
        for folge in itertools.permutations(range(len(dims))):
            for k in itertools.product(*[range(d) for d in dims]):
                w = 1.
                for s, m in enumerate(folge): z = zeile(P, k, folge[:s], m); w *= z[k[m]]/z.sum()
                ab = max(ab, abs(w-P[k]))
p("Satz 2: Zeile fuer Zeile gelesen gibt genau die Tafel, zwei bis vier Teilchen, jede Reihenfolge", ab < 1e-12, f"groesste Abweichung {ab:.0e}")
dims = (2, 3, 2); P = tafel(cv(12), [basis(d) for d in dims]); N = 400000; G = [gleich(N, d) for d in dims]; ab = 0
for folge in ((0, 1, 2), (2, 0, 1)):
    k = [np.zeros(N, int)]*3
    for s, m in enumerate(folge):
        Z = np.moveaxis(P.sum(axis=tuple(a for a in range(3) if a not in folge[:s+1]), keepdims=True), m, -1); r = [a for a in range(3) if a != m]
        k[m] = sieger(G[m], Z[tuple(k[a] if a in folge[:s] else np.zeros(N, int) for a in r)])
    ab = max(ab, np.abs(np.bincount(k[0]*6+k[1]*2+k[2], minlength=12)/N-P.ravel()).max())
p("dasselbe Lauf fuer Lauf mit drei eigenen Geraeten", ab < .004, f"groesste Abweichung {ab:.4f}")
N = 600000; la, lb = rng.uniform(-1, 1, (2, N)); A = np.where(la < 0, 1, -1); mu = np.where(la < 0, 2*la+1, 2*la-1); hf = []; un = 0
for g in (0, 40, 90, 130):
    c = math.cos(math.radians(g)); B = np.where(-A*c > mu, 1, -1); hf.append(abs(np.mean(A*B)+c)); un = max(un, np.mean(B != np.where(-A*c > lb, 1, -1)))
p("die Setzung zur Zeile folgt nicht aus den Haeufigkeiten: laegen Bs Kugeln nach As Abschluss schon im Tal, kaeme dieselbe Statistik", max(hf) < .006 and un > .4, f"andere Ausgaenge in bis zu {100*un:.0f} % der Laeufe")

print("== Teil 3: Was am zweiten Teilchen nicht zu merken ist")
def lp(M, eps, gekoppelt):                                                                  # groesste Abweichung von G(x)=x und H=p u unter allen Verteilungen mit Signal <= eps; Gitter M x M
    nh = M*M; m = nh+M*M+1; H = lambda a, r: [(i*M+j, 1.) for i in range(a) for j in range(r)]
    def mat(L):
        X = np.zeros((len(L), m))
        for i, z in enumerate(L):
            for k, v in z: X[i, k] += v
        return X
    S = mat([H(a, r)+[(i*M+j, 1.) for i in range(a, M) for j in range(s)]+[(nh+a*r+(M-a)*s, -1.)] for a in range(1, M) for r in range(M+1) for s in range(M+1)])
    eq = [H(M, M), [(nh, 1.)], [(nh+M*M, 1.)]]; be = [1, 0, 1]
    if gekoppelt:
        for r in range(1, M): eq.append(H(M, r)+[(nh+r*M, -1.)]); be.append(0)
    U = np.vstack([S, -S, mat([[(nh+k, 1.), (nh+k+1, -1.)] for k in range(M*M)])]); ub = np.r_[np.full(2*len(S), eps), np.zeros(M*M)]; E = mat(eq)
    def rand(z, soll):
        c = mat([z])[0]; return max(-linprog(-s*c, A_ub=U, b_ub=ub, A_eq=E, b_eq=be, bounds=(0, 1), method="highs").fun-s*soll for s in (1, -1))
    return max(rand([(nh+r*M, 1.)], r/M) for r in range(1, M)), max(rand(H(a, r), a*r/M**2) for a in range(1, M) for r in range(1, M))
g, h = lp(6, 0., False)
p("Satz 3: ohne Signal bleibt nur Gleichverteilung und Unabhaengigkeit, auch wenn Bs Geraet davon abhaengen darf, ob A misst", max(g, h) < 1e-8, f"groesste Abweichung {max(g, h):.0e}")
def merkt(F, G, a, R): return np.abs(sum(F(a)[i]*G(R[i]) for i in range(len(a)))-G(a@R)).max()
gesetz = lambda k: (lambda a: a**(k/2)/np.sum(a**(k/2))); sg = {k: max(merkt(gesetz(k), gesetz(k), teilung(d), np.array([teilung(d) for _ in range(d)])) for d in (2, 3, 4) for _ in range(400)) for k in (1, 1.8, 2, 2.2, 3)}
p("Haeufigkeiten nach |psi|^k: nur bei k = 2 merkt B nichts", sg[2] < 1e-13 and min(v for k, v in sg.items() if k != 2) > .01, ", ".join(f"k={k:g}: {v:.3f}" for k, v in sg.items()))
def paar(s):                                                                                # Zustand sqrt((1+s)/2)|00> + sqrt((1-s)/2)|11>, Richtungen in einer Ebene
    w = math.sqrt(1-s*s)
    def f(al, be):
        zA = s*np.cos(al); r = [(A*w*np.sin(al)*np.sin(be)+(s+A*np.cos(al))*np.cos(be))/(1+A*zA) for A in (1, -1)]; return zA, r[0], r[1]
    return f
ab = 0
for s in (0., .4, .9):
    psi = np.array([math.sqrt((1+s)/2), 0, 0, math.sqrt((1-s)/2)], complex); rb = lambda g: np.array([[math.cos(g/2), -math.sin(g/2)], [math.sin(g/2), math.cos(g/2)]])
    for al, be in rng.uniform(0, 2*math.pi, (20, 2)):
        P = tafel(psi, [rb(al), rb(be)]); z, u, v = paar(s)(al, be); ab = max(ab, abs(P[0].sum()-(1+z)/2), abs(P[0, 0]/P[0].sum()-(1+u)/2), abs(P[1, 0]/P[1].sum()-(1+v)/2))
p("Lagen von A und B aus der Tafel des Zustands", ab < 1e-12)
gl = lambda z: (1+np.clip(z, -1, 1))/2; mitte = lambda z: .5*(np.asarray(z) > -1e-3)+.5*(np.asarray(z) > 1e-3)     # Bs Grat regellos ein Tausendstel links oder rechts der Mitte
def PB(s, al, be, F, G): z, u, v = paar(s)(al, be); return F(z)*G(u)+(1-F(z))*G(v)
w = np.linspace(0, 2*math.pi, 73); AL, BE = np.meshgrid(w, w, indexing="ij"); hub = lambda s, F, G: np.ptp(PB(s, AL, BE, F, G), axis=0).max()
Ew = lambda G, g: 2*G(math.cos(math.radians(g)))-1; CH = lambda G: abs(Ew(G, 45)-Ew(G, 135)+Ew(G, 45)+Ew(G, 45))
p("voll verschraenktes Paar, Bs Grat fast in der Mitte: B merkt bei keinem Winkel etwas, und doch ist S = 4", hub(0., gl, mitte) < 1e-12 and abs(CH(mitte)-4) < 1e-12 and abs(CH(gl)-2*W2) < 1e-12, f"S = {CH(mitte):.3f}; mit gleichverteiltem Grat {CH(gl):.3f}")
v = PB(.5, np.array([.01, .5, 1., 2., math.pi-.01]), math.pi/2, gl, mitte); p("teilweise verschraenktes Paar (s = 1/2), dasselbe Geraet: B macht A nach, Bs Haeufigkeit laeuft mit As Richtung von 75 bis 25 %", np.allclose(v, (1+.5*np.cos([.01, .5, 1., 2., math.pi-.01]))/2, atol=1e-12) and abs(v[0]-.75) < 1e-4 and abs(v[-1]-.25) < 1e-4 and hub(.5, gl, gl) < 1e-12, f"{v[0]:.3f} bis {v[-1]:.3f}")
Tn = lambda k, x: np.polynomial.chebyshev.chebval(x, [0]*k+[1]); c = np.linspace(-1, 1, 41); rest = lambda k, s: np.abs(Tn(k, s*c)-Tn(k, s)*Tn(k, c)).max()
p("Satz 4, Kern des Beweises: T_n(s c) = T_n(s) T_n(c) gilt fuer 0 < s < 1 nur bei n = 1, fuer s = 0 bei jedem ungeraden n", max(rest(1, s) for s in (.1, .5, .9)) < 1e-13 and min(rest(k, s) for k in range(2, 13) for s in (.05, .3, .6, .9, .99)) > 1e-3 and all((rest(k, 0.) < 1e-13) == (k % 2 == 1) for k in range(1, 13)))
ab = 0
for s in (.2, .6, .93):
    w = math.sqrt(1-s*s)
    for al in rng.uniform(.1, 3., 12):
        gp, gm = [math.atan2(A*w*math.sin(al), s+A*math.cos(al)) for A in (1, -1)]; sig, de = (gp+gm)/2, (gp-gm)/2; zA = s*math.cos(al)
        ab = max(ab, abs(math.cos(de)-s*math.cos(sig)), abs(zA+s*math.sin(sig)/math.sin(de)), abs(np.hypot((1+zA)/2*math.sin(gp)+(1-zA)/2*math.sin(gm), (1+zA)/2*math.cos(gp)+(1-zA)/2*math.cos(gm)-s)))
        for k in range(1, 6):
            g, h = rng.normal(size=2); be = rng.uniform(0, 2*math.pi, 5); F = h*np.cos(k*(be-gp))+(g-h)*np.cos(k*(be-gm)); c1, s1 = [g*math.cos(k*de)*math.cos(k*sig)-(2*h-g)*math.sin(k*de)*math.sin(k*sig), g*math.cos(k*de)*math.sin(k*sig)+(2*h-g)*math.sin(k*de)*math.cos(k*sig)]
            ab = max(ab, np.abs(F-c1*np.cos(k*be)-s1*np.sin(k*be)).max())
p("Satz 4, Beweisschritte: Sehne durch den Punkt s der Achse, cos d = s cos g, z_A = -s sin g / sin d, Zerlegung in Winkelanteile", ab < 1e-12, f"{ab:.0e}")
def Gpol(y, eta=.1): return np.where(np.asarray(y) >= 1-1e-12, 1., (1-eta)*(1+np.asarray(y))/2)   # in 10 % der Laeufe liegt Bs Grat genau auf dem Pol +
s, al = .5, 1.; z, u, v = paar(s)(al, np.array([0.])); gp = math.atan2(math.sqrt(1-s*s)*math.sin(al), s+math.cos(al)); an = [float(gl(z)*Gpol(np.round(paar(s)(al, b)[1], 13))+(1-gl(z))*Gpol(paar(s)(al, b)[2])-Gpol(s*math.cos(b))) for b in (gp, gp+.2, 2.)]
p("Satz 4: laege Bs Grat manchmal genau auf einem Pol, so verriete es sich nur in der Richtung, in der Bs Ausgang sicher ist", abs(an[0]-.1*gl(z)) < 1e-9 and max(map(abs, an[1:])) < 1e-12, f"Signal {an[0]:.3f}, daneben {max(map(abs, an[1:])):.0e}")
def frei(s, L=4, m=1500):                                                                   # Zahl der Verteilungen (Ansatz: Legendre-Polynome bis Grad 4 in beiden Lagen), bei denen B nichts merkt
    al, be = rng.uniform(0, 2*math.pi, (2, m)); z, u, v = paar(s)(al, be); zB = s*np.cos(be)
    I = lambda x: np.array([(x+1)/2]+[(np.polynomial.legendre.legval(x, [0]*(k+1)+[1])-np.polynomial.legendre.legval(x, [0]*(k-1)+[1]))/(2*(2*k+1)) for k in range(1, L+1)])
    M = np.einsum("km,lm->mkl", I(z), I(u)-I(v)); M[:, 0, :] += (I(v)-I(zB)).T; sv = np.linalg.svd(M.reshape(m, -1), compute_uv=False); return int(np.sum(sv < 1e-10*sv[0]))
fr = {s: frei(s) for s in (0., .2, .5, .8, .95)}
p("Satz 4, Gegenprobe: unter 25 freien Groessen bleiben beim voll verschraenkten Paar 20, bei jedem anderen eine, die Gleichverteilung", fr[0.] == 20 and all(x == 1 for s, x in fr.items() if s > 0), str(fr))
hoch = lb > .5; h = [np.mean((lb < -A*math.cos(math.radians(g)))[hoch]) for g in (0, 90)]
p("waere Bs Lage ablesbar, saehe B in den Laeufen mit Lage ueber 1/2 die Richtung bei A", abs(h[0]-.5) < .006 and h[1] == 0, f"{h[0]:.3f} gegen {h[1]:.3f}")
achse = np.where(la < 0, 1, -1); An = achse*np.where(la < 0, 1, -1); Bn = np.where(lb < -An*1., 1, -1); Bo = np.where(lb < 0, 1, -1)   # A liest seinen Grat ab und waehlt danach a oder -a; B misst laengs a
p("koennte A seinen Grat vorher ablesen, so zeigte B laengs derselben Achse nie + statt in der Haelfte der Laeufe", np.mean(Bn > 0) == 0 and abs(np.mean(Bo > 0)-.5) < .004, f"{np.mean(Bn > 0):.3f} statt {np.mean(Bo > 0):.3f}")
mS = 0
for l2 in (la, -la, 0*la, rng.uniform(-1, 1, N)**3):
    for s in (0., .5, .9):
        e = {(a, b): np.mean(np.where(la < s*math.cos(math.radians(a)), 1, -1)*np.where(l2 < s*math.cos(math.radians(b)), 1, -1)) for a in (0, 90) for b in (45, 135)}; mS = max(mS, abs(e[0, 45]-e[0, 135]+e[90, 45]+e[90, 135]))
p("ohne die Setzung zur Zeile merkt B nie etwas, aber S bleibt bei hoechstens 2", mS <= 2+1e-12, f"groesster Wert {mS:.2f}")
u, v = np.meshgrid((np.arange(600)+.5)/600, (np.arange(600)+.5)/600); d3 = (u+v) % 1; eins = zwei = 0
for _ in range(12):
    P = tafel(cv(8), [basis(2) for _ in range(3)]); a1 = P.sum((1, 2)); P12 = P.sum(2); kA = np.where(u < a1[0], 0, 1); kB = np.where(v < (P12[:, 0]/a1)[kA], 0, 1); ohne = P[:, :, 0].sum()
    eins = max(eins, abs(np.mean(d3 < (P.sum(1)[:, 0]/a1)[kA])-ohne)); zwei = max(zwei, abs(np.mean(d3 < (P[:, :, 0]/P12)[kA, kB])-ohne))
p("drei Geraete, nur paarweise unabhaengig: nach einer Messung merkt C nichts, nach zweien schon", eins < 4e-3 and zwei > .03, f"groesstes Signal bei 12 Zustaenden {eins:.4f} gegen {zwei:.3f}")

print("== Teil 4: Wer zuerst kommt")
x = (np.arange(1500)+.5)/750-1; X, Y = np.meshgrid(x, x, indexing="ij"); ab = 0; info = []
for g in (0, 20, 45, 60, 90, 120):
    c = math.cos(math.radians(g)); A1 = np.where(X < 0, 1, -1); B1 = np.where(Y < -A1*c, 1, -1); B2 = np.where(Y < 0, 1, -1); A2 = np.where(X < -B2*c, 1, -1)
    D = np.mean((A1 != A2) | (B1 != B2)); ab = max(ab, abs(D-(abs(c)-c*c/2)), abs(np.mean(A1*B1)+c), abs(np.mean(A2*B2)+c)); info.append(f"{g} Grad {100*D:.1f} %")
p("voll verschraenktes Paar: gleiche Haeufigkeiten, aber in |c|-c^2/2 der Laeufe andere Ausgaenge", ab < 3e-3, ", ".join(info))
PM = (1, -1); p("haengt jeder Ausgang nur an der eigenen Richtung, so ist S hoechstens 2 (alle 16 Faelle)", max(abs(a*b-a*b2+a2*b+a2*b2) for a, a2, b, b2 in itertools.product(PM, repeat=4)) == 2)
N = 400000; U, V = gleich(N, 2), gleich(N, 2); prod = np.log(U[:, 0]*V[:, 0]*U[:, 1]*V[:, 1]/(U[:, 0]*V[:, 1]*U[:, 1]*V[:, 0])); Q = gleich(N, 4); frei4 = np.log(Q[:, 0]*Q[:, 3]/Q[:, 1]/Q[:, 2])
p("Satz 5: zwei eigene Geraete zugleich: q11 q22/(q12 q21) ist immer 1, fuer |psi|^2 muesste es streuen", np.abs(prod).max() < 1e-9 and frei4.std() > 2, f"Streuung {frei4.std():.2f}")
c = 1/W2; T4 = np.array([1-c, 1+c, 1+c, 1-c])/4; k = np.argmin(np.stack([U[:, 0]*V[:, 0], U[:, 0]*V[:, 1], U[:, 1]*V[:, 0], U[:, 1]*V[:, 1]], 1)/T4, 1); S5 = 4*abs(np.mean((k == 0) | (k == 3))-np.mean((k == 1) | (k == 2)))
p("Satz 5 am voll verschraenkten Paar: S waere 4 Wurzel 2 - 2 = 3,66 statt 2,83", abs(S5-(4*W2-2)) < .015, f"{S5:.3f}")
N = 300000; Phi = rng.normal(size=(N, 2, 2))+1j*rng.normal(size=(N, 2, 2)); dr = lambda g: np.array([[math.cos(g/2), -math.sin(g/2)], [math.sin(g/2), math.cos(g/2)]])
def gemeinsam(psi, a, b): P = tafel(psi, [dr(a), dr(b)]); q = np.abs(np.einsum("ki,nij,jl->nkl", dr(a).T, Phi, dr(b)))**2; return P, np.argmin((q/np.maximum(P, 1e-300)).reshape(N, 4), 1)
psi = cv(4); P, k = gemeinsam(psi, .4, 1.9); ab = np.abs(np.bincount(k, minlength=4)/N-P.ravel()).max(); u = np.kron([math.cos(.5), math.sin(.5)], [1, 0]).astype(complex); k1, k2 = [gemeinsam(u, .4, b)[1]//2 for b in (.8, 2.2)]; wie = np.mean(k1 != k2)
p("ein gemeinsamer innerer Zustand gibt die Tafel ohne Reihenfolge, koppelt aber auch unverschraenkte Teilchen", ab < .004 and wie > .05, f"groesste Abweichung {ab:.4f}; As Ausgang haengt in {100*wie:.0f} % der Laeufe an Bs Richtung")
L3 = np.array([w for w in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, w)) == 2]); v = rng.normal(size=(20000, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
p("geschlossener Raum: die Zeit t - v.x/c^2 springt fuer jede Bewegungsrichtung bei mindestens einem Umlauf", np.linalg.matrix_rank(L3) == 3 and np.abs(v@L3.T).max(1).min() > .99)

print("== Teil 5: Hat die Verbindung eine Laufzeit?")
ghz = np.zeros(8, complex); ghz[[0, 7]] = 1/W2; dreh = lambda g: np.array([[math.cos(g/2), -math.sin(g/2)], [math.sin(g/2), math.cos(g/2)]])
def fenster(al, be):                                                                       # A und B schliessen ohne einander ab, C liest danach die Zeile
    P = tafel(ghz, [dreh(al), dreh(be), dreh(math.pi/2)]); AB = P.sum(2); return (np.outer(AB.sum(1), AB.sum(0))*P[:, :, 0]/AB).sum(), P[:, :, 0].sum()
def formel(al, be): s, k = math.sin(al)*math.sin(be), math.cos(al)*math.cos(be); return .5-.5*s*k/(1-k*k)
gr = math.radians; ab = max(abs(fenster(gr(a), gr(b))[0]-formel(gr(a), gr(b))) for a in (15, 40, 75, 120, 165) for b in (15, 50, 130)); f1, f0 = fenster(gr(15), gr(15)); f2 = fenster(gr(165), gr(15))[0]
p("drei Teilchen: entscheiden zwei ohne einander, so zeigt das dritte + in 26 oder 74 % statt in 50 %, je nach As Richtung", ab < 1e-12 and abs(f1-.2587) < 1e-3 and abs(f2-.7413) < 1e-3 and abs(f0-.5) < 1e-12, f"{f1:.4f} und {f2:.4f}")
v147 = 1/(1+XI); v284 = 1/XI
p("Laufzeit d/c + xi d/c ist langsamer als Licht; xi d/c allein waere 7500 c, unter den gemessenen 10^4 c", v147 < 1 and abs(v284-7500) < 1e-9 and v284 < 1e4, f"{v147:.5f} c und {v284:.0f} c")
dt055 = 6.67430e-11*1e-3/(10*299792458.**2)*1.054571817e-34/1.602176634e-19
p("Dok. 055: hoechstens 5e-47 s, ein Tausendstel der Planck-Zeit", 4.5e-47 < dt055 < 5.5e-47 and 900 < 5.391247e-44/dt055 < 1300, f"{dt055:.1e} s")

print("== Teil 6: Warum bei 2 Wurzel 2 Schluss ist")
v, w = rng.normal(size=(2, 200000, 3)); v, w = [a*(rng.random((len(a), 1))**.1)/np.linalg.norm(a, axis=1)[:, None] for a in (v, w)]; no = lambda a: np.linalg.norm(a, axis=1)
p("Satz 6: |v+v'| + |v-v'| <= 2 Wurzel 2 fuer alle Punkte der Kugel", (no(v+w)+no(v-w)).max() <= 2*W2+1e-12 and (no(v+w)+no(v-w)).max() > 2.75, f"groesster Zufallswert {(no(v+w)+no(v-w)).max():.4f}")
ri = lambda g: np.array([math.cos(gr(g)), math.sin(gr(g))]); E6 = lambda a, b: sum(.5*A*(ri(b)@(-A*ri(a))) for A in PM)
p("der Gegenpol gibt E = -cos(a-b) und erreicht 2 Wurzel 2", abs(E6(10, 47)+math.cos(gr(37))) < 1e-12 and abs(abs(E6(0, 45)-E6(0, 135)+E6(90, 45)+E6(90, 135))-2*W2) < 1e-12)
t = np.linspace(0, 2*math.pi, 1441); R = np.stack([np.cos(t), np.sin(t)], 1); eck = R/np.abs(R).sum(1)[:, None]; e1 = lambda a: np.abs(a).sum(-1)
p("mit einem Quadrat statt der Kugel gaebe dieselbe Regel bis S = 4", abs(max((e1(k+eck)+e1(k-eck)).max() for k in eck[::12])-4) < 1e-9)
rn3 = np.random.default_rng(4262); zz = lambda: (lambda q: q/np.linalg.norm(q))(rn3.normal(size=2)+1j*rn3.normal(size=2)); pk = lambda q: np.array([2*(np.conj(q[0])*q[1]).real, 2*(np.conj(q[0])*q[1]).imag, abs(q[0])**2-abs(q[1])**2])
gx = 2*math.pi*np.arange(16)/16; X1, X2 = np.meshgrid(gx, gx, indexing="ij"); w0 = math.sqrt(1+.3**2); u = []                                    # zwei Wellen gleicher Frequenz auf einem Torus, Masse 0,3: e^(i x1) und e^(i x2)
def energie(q, t):                                                                         # Energie der Ueberlagerung, |dt|^2 + |grad|^2 + m^2 | |^2, auf dem Gitter gemittelt
    a_, b_ = q[0]*np.exp(1j*(X1-w0*t)), q[1]*np.exp(1j*(X2-w0*t)); return np.mean(abs(-1j*w0*(a_+b_))**2+abs(1j*a_)**2+abs(1j*b_)**2+.09*abs(a_+b_)**2)/(2*w0**2)
for _ in range(300):
    q, c_ = zz(), zz(); f1 = np.exp(1j*rn3.uniform(0, 7)); an1 = abs(np.vdot(c_, q))**2; u.append((abs(np.linalg.norm(pk(q))-1), np.abs(pk(q*f1)-pk(q)).max(), abs(an1-(1+pk(c_)@pk(q))/2), abs(energie(q, rn3.uniform(0, 9))-1)))
m_ = np.mean([pk(zz()) for _ in range(5)], 0); p("Zustandskugel: Ueberlagerungen zweier Wellen auf einem Torus liegen auf einer runden Kugel, die Energie bleibt, der Anteil jeder anderen Zerlegung ist (1 + a.r)/2; Mischungen liegen innen", np.max(u) < 1e-12 and np.linalg.norm(m_) < 1, f"300 Faelle, groesste Abweichung {np.max(u):.0e}")

print("== Teil 7: Rauschen an den Zeigern")
def wellen(M, N, a, dom=0.):                                                              # M Wellen gleicher Staerke, zwei Zeiger ohne feste Phase zueinander; dom = Anteil einer festen Welle
    e = np.exp(2j*math.pi*np.arange(M)/M).astype(np.complex64); n = 0
    for _ in range(N//100000):
        z = np.exp(2j*math.pi*rng.random((100000, M), dtype=np.float32)).astype(np.complex64); x, y = z.sum(1)/math.sqrt(M), z@e/math.sqrt(M)
        if dom: x, y = [math.sqrt(1-dom)*b+math.sqrt(dom)*np.exp(2j*math.pi*rng.random(100000)) for b in (x, y)]
        n += np.sum(np.abs(x)**2*(1-a) < np.abs(y)**2*a)
    return n/(N//100000*100000)
v1, v2 = wellen(48, 400000, .8), wellen(48, 400000, .8, .6); p("viele Wellen mit unaufgeloesten Phasen geben |psi|^2; traegt eine Welle 60 %, nicht", abs(v1-.8) < .005 and v2-.8 > .02, f"0,8 -> {v1:.3f} und {v2:.3f}")
v1 = wellen(16, 2000000, .2)-.2; fo = .2*.8*.6/32; p("Rest bei M Wellen: p(1-p)(1-2p)/(2M) in fuehrender Ordnung", abs(v1-fo) < 1.4e-3 and v1 > .0015, f"M = 16: {v1:+.4f}, Formel {fo:+.4f}")
def Lw(s, t, a): return a*(1-t)/(1-a*t-(1-a)*s)                                             # erzeugende Funktion aus dem Anhang
h = 1e-3; a = .2; d2s = (Lw(h, 0, a)-2*Lw(0, 0, a)+Lw(-h, 0, a))/h**2/2; d2t = (Lw(0, h, a)-2*Lw(0, 0, a)+Lw(0, -h, a))/h**2/2; dst = (Lw(h, h, a)-Lw(h, -h, a)-Lw(-h, h, a)+Lw(-h, -h, a))/(4*h*h)
p("Koeffizienten der Entwicklung im Anhang: p(1-p)^2, -p^2(1-p), -p(1-p)(1-2p)", abs(d2s-a*(1-a)**2) < 1e-5 and abs(d2t+a*a*(1-a)) < 1e-5 and abs(dst+a*(1-a)*(1-2*a)) < 1e-5 and abs(-(d2s+d2t)/2-dst-a*(1-a)*(1-2*a)/2) < 1e-5)
g = np.linspace(0, 1, 100001); mx = np.max(g*(1-g)*(1-2*g))/2; p("groesster Rest bei zwei Ausgaengen 0,048/M", abs(mx-math.sqrt(3)/36) < 1e-8, f"{mx:.4f}")
c = np.cos(np.linspace(0, math.pi, 721)); fk = lambda a, k: a*k/(a*k+1-a); WA = fk(.5, 1.1); hA = np.ptp(WA*(1-c)/2+(1-WA)*(1+c)/2); hB = np.ptp(.5*fk((1-c)/2, 1.1)+.5*fk((1+c)/2, 1.1))
p("10 % ungleiche Staerke an den Zeigern gaebe beim voll verschraenkten Paar ein Signal", abs(hA-.048) < 1e-3 and abs(hB-.024) < 1e-3, f"{hA:.3f} bei A, {hB:.3f} bei B")
N = 600000; z = lambda: (rng.normal(size=N)+1j*rng.normal(size=N))/W2; zu = 1-np.mean(np.abs(z()+1)**2 < np.abs(z())**2)
p("ein zugesetztes Feld von der Staerke des Rauschens hebt Bs Haeufigkeit von 50 auf 70 %", abs(zu-(1-.5*math.exp(-.5))) < .003 and abs(1-.5*math.exp(-.5)-.697) < 1e-3, f"{zu:.3f}")
def grat(kt, a, N, T=70):                                                                  # Grat aus Rauschen mit Kohaerenzzeit kt (in Rollzeiten), waehrend die Kugel rollt
    dt = .02*min(kt, 1); r = math.exp(-dt/kt); s = math.sqrt(1-r*r); f = lambda: rng.normal(size=N)+1j*rng.normal(size=N); b, d = f(), f(); y = np.full(N, math.atanh(2*a-1))
    for _ in range(int(T/dt)):
        i, j = np.abs(b)**2, np.abs(d)**2; y += dt*(np.tanh(y)-(i-j)/(i+j))*(np.abs(y) < 8)
        if np.all(np.abs(y) >= 8): break
        b, d = r*b+s*f(), r*d+s*f()
    return np.mean(y > 0)
g1, g2 = grat(300., .8, 6000), grat(.05, .7, 400); p("steht der Grat beim Abrollen, kommt 0,8; wechselt er schnell, gewinnt immer der groessere Anteil", abs(g1-.8) < .025 and g2 > .99, f"{g1:.3f}; schnell bei p = 0,7: {g2:.3f}")
tau = 1.054571817e-34/(1.380649e-23*300); p("Waermerauschen bei 300 K wechselt nach 25 fs", abs(tau-25.5e-15) < 3e-16, f"{tau*1e15:.1f} fs")
m = 500; xx = np.arange(m)/m; nn = np.where(np.abs(xx-.5) < .25, 1.5, 1.); La = (2*np.eye(m)-np.roll(np.eye(m), 1, 0)-np.roll(np.eye(m), -1, 0))*m*m; _, Ev = eigh(La, np.diag(nn**2), subset_by_index=[1, 80]); I = np.sum(Ev**2, 1); q_ = I[np.abs(xx-.5) < .15].mean()/I[xx < .15].mean()
p("in Materie ist die Feldstaerke nicht ueberall gleich (eindimensionales Beispiel, Brechzahl 1,5)", abs(q_-1/1.5) < .03, f"Verhaeltnis {q_:.2f} statt 1")
mo = np.r_[1:13, -12:0]; am = np.exp(2j*math.pi*rng.random(24)); an = lambda ph: np.array([(lambda s: s[0]/sum(s))([abs(np.sum(am*np.exp(2j*math.pi*(mo*x-ph*k))))**2 for x in (0, .37)]) for k in range(75)])
gl0, gl1 = an(np.full(24, -1/75)), an(np.where(mo > 0, -1/75, 1/75)); s = np.sort(gl1); d = max(np.max(np.arange(1, 76)/75-s), np.max(s-np.arange(75)/75))
p("Schliessungsdefekt: laufen alle Wellen gleich herum, bleiben die Anteile gleich; mit Gegenlauf hoechstens 75 Lagen, Abweichung mindestens 1/150", np.ptp(gl0) < 1e-9 and np.ptp(gl1) > .05 and d >= 1/150, f"Spanne {np.ptp(gl0):.0e} und {np.ptp(gl1):.2f}, Abweichung {d:.2f}")
rn2 = np.random.default_rng(4261); dq = {}
for a, b, c in itertools.product(range(12), repeat=3):
    if a >= b >= c and a*a+b*b+c*c: dq.setdefault(a*a+b*b+c*c, (a, b, c))
nn = np.array(sorted(dq)[:100], float); kk = np.array([dq[int(n)] for n in nn], float)          # je eine Welle zu den kleinsten hundert Summen dreier Quadrate
def uhr(N, al, mu2=math.pi, X=np.array([[.7, 1.9, 4.1], [3.3, .4, 5.2], [5.9, 2.8, 1.1], [2.2, 4.7, 3.6]])):    # Staerke des Rauschens an vier Zeigern, zwei bei A und zwei bei B; Zeit in l/(2 pi c)
    P = np.exp(1j*(X@kk.T+al))/10; w = np.sqrt(nn+mu2); return np.concatenate([np.abs(np.exp(-1j*np.outer(np.arange(i, i+5000), w))@P.T)**2 for i in range(0, N, 5000)])
def tafel(q):                                                                              # Tafelregel am voll verschraenkten Paar, A zuerst, Richtungen reihum
    E, m = [], []
    for i, (a, b) in enumerate(((0, 45), (0, 135), (90, 45), (90, 135))):
        u = q[i::4]; A = np.where(u[:, 0] < u[:, 1], 1, -1); pB = (1-A*math.cos(gr(a-b)))/2; B = np.where(u[:, 2]*(1-pB) < u[:, 3]*pB, 1, -1); E.append(np.mean(A*B)); m.append(np.mean(B > 0))
    return abs(E[0]-E[1]+E[2]+E[3]), max(abs(m[0]-m[2]), abs(m[1]-m[3]))
q = uhr(100000, 0.); an_ = [np.mean(q[:, 0]*(1-a) < q[:, 1]*a) for a in (.2, .5, .7)]; Su, si = tafel(q)
p("Uhrwerk aus hundert Wellen, alle Phasen am Anfang null, keine Zufallszahl: Anteile 0,2 / 0,5 / 0,7", max(abs(np.array(an_)-(.201, .5, .7))) < 6e-4, ", ".join(f"{x:.4f}" for x in an_))
p("dasselbe Uhrwerk an zwei Orten, Tafelregel: S = 2,83, und B merkt nichts", abs(Su-2.83) < .005 and si < .005, f"S = {Su:.3f}, groesster Unterschied bei B {si:.4f}")
o = [(lambda q: (*tafel(q), abs(np.mean(q[:, 0]*.3 < q[:, 1]*.7)-.7)))(uhr(100000, 2*math.pi*rn2.random(100))) for _ in range(6)]
p("bei jedem Anfang: sechs andere Anfangsstellungen geben dasselbe", all(abs(x-2*W2) < .025 and y < .015 and z_ < .008 for x, y, z_ in o), f"S von {min(x for x, _, _ in o):.3f} bis {max(x for x, _, _ in o):.3f}")
tt = np.arange(400000.); zm = lambda k, n, mu2: abs(np.mean(np.exp(1j*tt*sum(a*math.sqrt(b+mu2) for a, b in zip(k, n)))))
p("Satz von Weyl: ohne Beziehung zwischen den Frequenzen geht der zeitliche Mittelwert gegen null; Wurzel 8 = 2 Wurzel 2 laeuft im Takt", max(zm(k, n, math.pi) for k, n in (((2, -1), (2, 8)), ((1, 1, -1), (1, 2, 3)), ((3, -2, 1, -1), (1, 5, 6, 9)))) < 1e-3 and zm((2, -1), (2, 8), 0.) > 1-1e-6 and zm((1, 1, -1), (1, 2, 3), 0.) < 1e-3)
u = []
for _ in range(60):                                                                        # Produkt aller Vorzeichen: Polynom in X vom Grad 4 mit ganzen Vorfaktoren, nicht null
    n3 = sorted(rn2.choice(6, 3, replace=False)); b3 = rn2.integers(1, 3, 3); w = np.array([math.prod(sum(e*b*math.sqrt(n+X) for e, b, n in zip(es, b3, n3)) for es in itertools.product((1, -1), repeat=3)) for X in range(7)]); u.append((np.max(np.abs(w-np.rint(w))), np.max(np.abs(np.diff(np.rint(w), 5))), np.max(np.abs(np.rint(w)))))
p("Frequenzen mit Masse: das Produkt ueber alle Vorzeichen ist ein ganzzahliges Polynom in X und nie das Nullpolynom", max(x[0] for x in u) < 1e-4 and max(x[1] for x in u) == 0 and min(x[2] for x in u) >= 1, "60 Faelle")
M_, g_ = 60, 6; z = np.exp(2j*math.pi*rn2.random((20000, M_//g_, g_))).sum(2); C_ = (np.abs(z)**2).sum(1)/M_
p("je g Wellen im selben Takt: die Staerke weicht im quadratischen Mittel um Wurzel((g-1)/M) ab", abs(C_.std()-math.sqrt((g_-1)/M_)) < .006 and abs(C_.mean()-1) < .01, f"{C_.std():.3f} gegen {math.sqrt((g_-1)/M_):.3f}")

print("== Teil 8: Was sich messen laesst")
def zufall(m): w = rng.gamma(.5, size=(m, m)); return w/w.sum()
def fkt(w):
    m = len(w); C = np.zeros((m+1, m+1)); C[1:, 1:] = w.cumsum(0).cumsum(1)
    def H(a, u):
        P_, U_ = np.asarray(a, float)*m, np.asarray(u, float)*m; i, j = np.minimum(P_.astype(int), m-1), np.minimum(U_.astype(int), m-1); s, t = P_-i, U_-j
        return (1-s)*(1-t)*C[i, j]+s*(1-t)*C[i+1, j]+(1-s)*t*C[i, j+1]+s*t*C[i+1, j+1]
    return H
vh = []; kl = 9.
for m in (2, 3, 5, 8):
    for _ in range(10):
        H = fkt(zufall(m)); a, u, v = rng.uniform(size=(3, 120000)); k = 30000; v[:k] = 0; u[k:2*k] = 0; u[2*k:3*k] = 1; e = np.ones_like(a)
        eps = np.abs(H(a, u)+H(e, v)-H(a, v)-H(e, a*u+(1-a)*v)).max(); vh.append((np.abs(H(e, u)-u).max()/eps, np.abs(H(a, u)-a*u).max()/eps)); kl = min(kl, eps)
vh = np.array(vh); g, h = lp(6, .01, True)
p("Satz 7: Abweichung bei B hoechstens 2 mal, gemeinsam hoechstens 3 mal so gross wie das Signal", vh[:, 0].max() <= 2 and vh[:, 1].max() <= 3 and .005 < g <= .04 and .01 < h <= .05, f"40 Zufallsverteilungen: {vh[:, 0].max():.2f} und {vh[:, 1].max():.2f}; auf einem Gitter, das das Signal nur an wenigen Stellen begrenzt, sind es hoechstens {g/.01:.2f} und {h/.01:.2f}")
p("jede dieser 40 Verteilungen gibt ein Signal", kl > .005, f"kleinstes groesstes Signal {kl:.3f}")
m = 1e-3; Fm = lambda z: (1+z)/2+.75*m*(z*z-1); p("eine Vorliebe mit mittlerer Lage m gibt beim voll verschraenkten Paar ein Signal 1,5 m bei A oder 0,75 m bei B", abs(hub(0., Fm, gl)/m-1.5) < 2e-3 and abs(hub(0., gl, Fm)/m-.75) < 2e-3, f"{hub(0., Fm, gl)/m:.3f} m und {hub(0., gl, Fm)/m:.3f} m")
def zugleich(E0, m=90, dt=.1, T=150):                                                     # beide Kugeln rollen zugleich, jede kippt die Tafel: p_ij ~ p_ij(0) exp(i x + j y)
    s = (np.arange(m)+.5)/m*2-1; la, lb = [q.ravel() for q in np.meshgrid(s, s, indexing="ij")]; x = np.zeros(m*m); y = x.copy()
    def lage(x, y): a, b = np.tanh(x), np.tanh(y); D = 1+E0*a*b; return (a+E0*b)/D, (b+E0*a)/D
    for _ in range(int(T/dt)):
        z1, z2 = lage(x, y); u, v = lage(x+dt*(z1-la), y+dt*(z2-lb)); x = np.clip(x+dt/2*(z1+u-2*la), -18, 18); y = np.clip(y+dt/2*(z2+v-2*lb), -18, 18)
    z1, z2 = lage(x, y); return np.mean(np.sign(z1)*np.sign(z2))
Sz = 4*abs(zugleich(-1/W2)); ub = (2*W2-2.82759+2*.00051)/(2*W2-Sz)
p("rollen beide Kugeln zugleich, gibt die einfachste Gleichung S = 2,6; gemessen 2,82759(51), also hoechstens rund 1 % Ueberlappung", 2.58 < Sz < 2.66 and .005 < ub < .013, f"S = {Sz:.2f}, Anteil hoechstens {100*ub:.1f} %")
p("Zustand des NIST-Versuchs 0,982 |HH> + 0,191 |VV>: s = 0,93, weder voll noch gar nicht verschraenkt", abs((.982**2-.191**2)/(.982**2+.191**2)-.927) < 2e-3)
print("== Teil 9: Wenn das Geraet nicht stillsteht")
rn4 = np.random.default_rng(4268); I4, J4 = np.array([1, 1, -1, -1]), np.array([1, -1, 1, -1]); gewicht = lambda P, x, y: (lambda w: w/w.sum(-1, keepdims=True))(P*np.exp(I4*x[..., None]+J4*y[..., None]-(np.abs(x)+np.abs(y))[..., None]))
u = []
for _ in range(400):                                                                       # Drift jedes Feldes der Tafel nach Ito: null bei sigma^2 = k, sonst nicht
    P = teilung(4); kA, kB = rn4.uniform(.1, 3, 2); zA, zB = P@I4, P@J4
    def drift(sA, sB): m = kA*I4*zA+kB*J4*zB; q2 = sA*(I4-zA)**2+sB*(J4-zB)**2; return m-P@m-.5*(sA+sB-sA*zA**2-sB*zB**2)+.5*q2
    u.append((np.abs(drift(kA, kB)).max(), np.abs(drift(.5*kA, kB)).max()))
u = np.array(u); p("Satz 8: bei sigma^2 = k aendert sich im Mittel kein Feld der Tafel, auch wenn beide Kugeln zugleich und verschieden schnell rollen", u[:, 0].max() < 1e-12 and np.median(u[:, 1]) > .01, f"groesste Drift {u[:, 0].max():.0e}; bei halber Staerke im Mittel {np.median(u[:, 1]):.2f}")
def rollen(P, N, kB=1., t0=0., dt=.01, T=30., mess=None, A=True, ka=1.):                   # beide Kugeln rollen zugleich; ka = k/sigma^2; mess = Zeit, zu der Bs Weg abgelesen wird
    x, y, yt = np.zeros(N), np.zeros(N), None
    for m in range(int(T/dt)):
        w = gewicht(P, x, y); zA, zB = w@I4, w@J4
        if A: x = x+zA*dt+math.sqrt(dt/ka)*rn4.normal(size=N)
        if m*dt >= t0: y = y+kB*zB*dt+math.sqrt(kB*dt/ka)*rn4.normal(size=N)
        if mess and m == int(mess/dt): return y
        if m % 100 == 0 and m*dt > t0 and min(np.abs(x).min(), np.abs(y).min()) > 6: break
    return np.array([np.mean((x*i > 0) & (y*j > 0)) for i, j in zip(I4, J4)])
def voll(g): c = math.cos(gr(g)); return np.array([1-c, 1+c, 1+c, 1-c])/4
fS = lambda **kw: abs(sum(v*(rollen(voll(a-b), 4000, **kw)@(I4*J4)) for v, a, b in ((1, 0, 45), (-1, 0, 135), (1, 90, 45), (1, 90, 135))))
s1, s2_, s3_ = fS(), fS(kB=3., t0=.5), fS(ka=3.); p("voll verschraenktes Paar, Messungen ganz ueberlappend: S = 2,83, auch bei verschiedenem Tempo und Beginn; bei schwaecherem Schuetteln nicht", abs(s1-2*W2) < .1 and abs(s2_-2*W2) < .1 and s3_ > 3.1, f"{s1:.2f}, {s2_:.2f}; bei sigma^2 = k/3: {s3_:.2f}")
P = np.array([.5, .12, .08, .3]); h_ = rollen(P, 20000, kB=2.); p("schiefe Tafel, ueberlappende Messungen: jedes Feld im richtigen Anteil", np.abs(h_-P).max() < .012, ", ".join(f"{v:.3f}" for v in h_))
w0_, w1_, w2_ = [np.sort(rollen(q, 12000, mess=1., A=a)) for q, a in ((P, False), (P, True), (np.array([.35, .3, .23, .12]), True))]; ks = max(np.abs(np.searchsorted(b, w0_)/12000-np.arange(12000)/12000).max() for b in (w1_, w2_)); p("waehrend des Rollens merkt B nichts: Bs Weg nach der Zeit 1/k ist gleich verteilt, ob A misst oder nicht und in welcher Richtung", ks < .025, f"groesster Unterschied der Verteilungen {ks:.3f}")
def allein(z0, ka, N=8000, dt=.01):
    x = np.full(N, math.atanh(z0))
    for m in range(4000):
        x = x+np.tanh(x)*dt+math.sqrt(dt/ka)*rn4.normal(size=N)
        if m % 100 == 0 and np.abs(x).min() > 6: break
    return np.mean(x > 0)
gz = np.linspace(-1, 1, 200002)[1:-1]
def Fk(z, ka): w = (1-gz*gz)**(ka-1); return w[gz < z].sum()/w.sum()
u = [(allein(.6, ka), Fk(.6, ka)) for ka in (.5, 1., 3.)]; p("ein Geraet, Anteil 0,8: schwach geschuettelt gewinnt der groessere Anteil zu oft, stark geschuettelt zu selten, wie die Formel mit (1-z^2)^(kappa-1)", all(abs(a-b) < .02 for a, b in u) and u[0][1] < .75 and abs(u[1][1]-.8) < 1e-4 and u[2][1] > .9, ", ".join(f"{a:.3f} ({b:.3f})" for a, b in u))
pp = np.array([.5, .3, .2]); y = np.tile(np.log(pp), (12000, 1))
for m in range(6000):
    w = np.exp(y-y.max(1, keepdims=True)); w /= w.sum(1, keepdims=True); y += w*.01+.1*rn4.normal(size=y.shape)
    if m % 200 == 0 and w.max(1).min() > .999: break
h_ = np.bincount(y.argmax(1), minlength=3)/12000; p("drei Ausgaenge: jeder kommt in seinem Anteil", np.abs(h_-pp).max() < .013, ", ".join(f"{v:.3f}" for v in h_))
print(f"\n{ok}/{n_} Pruefungen bestanden   ({time.time()-T0:.0f} s)")
raise SystemExit(0 if ok == n_ else 1)
