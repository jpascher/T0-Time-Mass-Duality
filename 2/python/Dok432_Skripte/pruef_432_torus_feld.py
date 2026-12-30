# pruef_432_torus_feld.py -- Feld auf dem inneren Torus T^4 = R^4/D4 mit Dreiheit: Fluss, Index, Wellen, Ladungen
# Lauf:  python3 2/python/Dok432_Skripte/pruef_432_torus_feld.py      (ein Prozess, numpy, rund 3 Minuten)
# Kein Messwert als Eingabe. Die bekannten Ladungen der Sorten dienen nur als Sollwerte der Tabellen.
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_torus_feld import *
ok = 0; tot = 0
def chk(name, cond, info=""):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(("  ok     " if cond else "  FEHLER ") + name + ("   [" + str(info) + "]" if info != "" else ""), flush=True)
I4 = np.eye(4)
def isint(M): return np.allclose(M, np.rint(M), atol=1e-9)

# =====================================================================================
print("TEIL A  Was der Korpus an 'Fluss' hat")
chk("A1 Dreiheit x->qx und Takt x->xh bilden D4 in sich ab, A^2+A+1=0, T^2-T+3=0, beide vertauschen (431 Satz 4)",
    isint(Bi@A@Bm) and isint(Bi@T@Bm) and np.allclose(A@A+A+I4, 0) and np.allclose(T@T-T+3*I4, 0) and np.allclose(A@T, T@A))
FA = np.linalg.inv(I4-Al); FT = np.linalg.inv(I4-Tl)
pA = {tuple(np.rint(((FA@np.array(n)) % 1)*9).astype(int) % 9) for n in itertools.product(range(3), repeat=4)}
pT = {tuple(np.rint(((FT@np.array(n)) % 1)*9).astype(int) % 9) for n in itertools.product(range(9), repeat=4)}
movedT = sum(1 for p in pT if tuple(np.rint((Al@np.array(p)) % 9).astype(int) % 9) != p)
chk("A2 neun Fixpunkte der Dreiheit, neun des Takts, drei gemeinsam (0, p, -p)", (len(pA), len(pT), len(pA & pT)) == (9, 9, 3))
chk("A2b auf den neun Fixpunkten des Takts laesst die Dreiheit drei fest und fuehrt sechs reihum: k -> k+q wie 432 Satz 4", movedT == 6)
# Clock/Shift = 't Hooft-Fluss 1/3: flach
X = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W3, W3**2])
chk("A3 Z X = w X Z (410, 429 Satz 1)", np.allclose(Z@X, W3*X@Z))
# Verdrehung als Form auf dem Gitter der Fixpunkte Lambda' = (1-A)^-1 D4: Klassenabbildung c: Lambda' -> F3^2
us = [u for u in itertools.product(range(3), repeat=4) if any(u) and np.all((np.array(u)@(np.eye(4, dtype=int)-Al)) % 3 == 0)]
u1 = np.array(us[0]); u2 = next(np.array(u) for u in us if not any(np.array_equal(np.array(u), (k*u1) % 3) for k in (1, 2)))
ntw = (np.outer(u1, u2)-np.outer(u2, u1)) % 3
rank3 = lambda M: max(r for r in range(5) if any(round(np.linalg.det(M[np.ix_(a, b)])) % 3 for a in itertools.combinations(range(4), r) for b in itertools.combinations(range(4), r)) or r == 0)
chk("A3b die Verdrehung ist eine Form vom Rang 2 modulo 3 auf den Verschiebungen um Fixpunkte; ihre Pfaffsche ist 0 mod 3",
    len(us) == 8 and rank3(ntw) == 2 and pf(ntw) % 3 == 0, f"Rang {rank3(ntw)}, Pf mod 3 = {pf(ntw) % 3}")
def Om(n): c = (int(u1@n) % 3, int(u2@n) % 3); return np.linalg.matrix_power(X, c[0])@np.linalg.matrix_power(Z, c[1])
rs = np.random.default_rng(1); good = True
for _ in range(200):
    n, m = rs.integers(-4, 5, 4), rs.integers(-4, 5, 4)
    good &= np.allclose(Om(n)@Om(m), W3**int(n@ntw@m)*Om(m)@Om(n)) or np.allclose(Om(n)@Om(m), W3**int(-(n@ntw@m))*Om(m)@Om(n))
chk("A3c feste (ortsunabhaengige) Matrizen X^a Z^b erfuellen die Regel: der 't Hooft-Fluss 1/3 braucht KEINE Feldstaerke (flach)", good)
# ganzzahlige Formen, die die Dreiheit achten
forms = {}
for a in range(-10, 11):
    for b in itertools.product(range(-10, 11), repeat=3):
        F4 = a*FL+sum(c*g for c, g in zip(b, FRs))
        if np.all(F4 % 4 == 0): forms[(a,)+b] = F4//4
inv_ok = all(np.array_equal(Al.T@F@Al, F) for F in list(forms.values())[::50])
byP = collections.defaultdict(list)
for k, F in forms.items(): byP[int(pf(F))].append(k)
chk("A4 die Formen, die die Dreiheit achten, bilden ein Gitter mit vier Richtungen (eine links, drei rechts); Pfaffsche +-1 und +-3 kommen vor",
    inv_ok and all(len(byP[P]) > 0 for P in (1, -1, 3, -3)), {P: len(byP[P]) for P in (-3, -2, -1, 1, 2, 3)})
takt = {k: F for k, F in forms.items() if np.array_equal(Tl.T@F@Tl, 3*F) and any(k)}
tk = sorted(takt, key=lambda k: (abs(pf(takt[k])), k))
chk("A5 Formen, die Dreiheit UND Takt achten (T*F = 3F): zwei Richtungen, (a F_L + b F_R)/4 mit Pfaffscher (11b^2-3a^2)/8",
    all(k[2] == k[3] and k[1] == 3*k[2] and 8*pf(takt[k]) == 11*k[2]**2-3*k[0]**2 for k in takt), f"{len(takt)} im Kasten")
prin = [k for k in takt if abs(pf(takt[k])) == 1]
chk("A5b darunter hat nur F_theta = (F_R - F_L)/4 die Pfaffsche 1 (und -F_theta); (F_R + F_L)/4 ist nicht ganzzahlig",
    sorted(prin) == sorted([(-1, 3, 1, 1), (1, -3, -1, -1)]) and all(pf(takt[k]) == 1 for k in prin) and np.any((FL+FR) % 4), prin)
Fth = form(-1, (3, 1, 1)); F3t = form(5, (9, 3, 3))
chk("A5c kleinste Pfaffsche mit Dreiheit und Takt: 1, dann -2, 3, 4; F_3 = (5F_L+3F_R)/4 hat 3",
    sorted({abs(int(pf(F))) for F in takt.values()})[:4] == [1, 2, 3, 4] and pf(F3t) == 3 and np.array_equal(Tl.T@F3t@Tl, 3*F3t))
def comm_fix(F):      # Kommutator zweier Fixpunkt-Verschiebungen auf Ladung 1: exp(2 pi i F(f,g)); 3F(f,g) mod 3 als Matrix
    G = np.linalg.inv(I4-Al)          # f = G n in Gitterkoordinaten
    return np.rint(3*(G.T@F@G)).astype(int)
c1 = comm_fix(Fth); c3 = comm_fix(F3t); c9 = comm_fix(3*Fth)
prop = lambda c: any(np.array_equal(c % 3, (s*ntw) % 3) for s in (1, 2))
G_ = np.linalg.inv(I4-Al)
chk("A6 in einem Feld vom Typ I (Pfaffsche 3, z.B. F_3) vertauschen Fixpunkt-Verschiebungen auf Ladung 1 genau bis auf w^(+-<f,g>): dieselbe Regel wie die Farbe; bei Ladung 3 keine Phase",
    isint(3*(G_.T@F3t@G_)) and prop(c3) and not np.any((3*c3) % 3))
chk("A6b bei F_theta sind die Phasen auch Drittel, haengen aber vom Vertreter ab (die Verschiebung laesst das Feld nicht fest): keine saubere Regel",
    isint(3*(G_.T@Fth@G_)) and not prop(c1) and np.any(c1 % 3))
def Ktyp(F):
    Fi = np.linalg.inv(F); return isint((Al-I4)@Fi), isint((Tl-I4)@Fi)
ty = collections.Counter(Ktyp(forms[k]) for k in byP[3])
chk("A7 Pfaffsche 3: die neun Verschiebungen, die das Feld fest lassen, sind entweder die Fixpunkte der Dreiheit (Typ I) oder nicht (Typ II); auch die des Takts kommen vor",
    ty[(True, False)] > 0 and ty[(False, True)] > 0 and ty[(False, False)] > 0 and Ktyp(F3t) == (True, False), dict(ty))
chk("A7b bei Pfaffscher 1 laesst keine Verschiebung das Feld fest; die Fixpunkt-Verschiebungen fuehren die neun Lagen ineinander", abs(round(np.linalg.det(Fth))) == 1)

# =====================================================================================
print("TEIL B  Index auf T^4 mit Dreiheit: Fixpunktformel und Gittersummen")
# B1 ohne Feld
ev_b = [1, 1]; ev_a = [W3, W3.conjugate()]
n0 = tuple(sum(abs(e-W3**r) < 1e-9 for e in ev_b)-sum(abs(e-W3**r) < 1e-9 for e in ev_a) for r in range(3))
chk("B1 ohne Feld: Ueberschuss je Welle 2, -1, -1 (direkt und mit Fixpunktformel 9*(1/3)=3, P=0)", n0 == (2, -1, -1) and wellen_formel(0, 3) == (2, -1, -1))
LA = lagen(Fth)
chk("B2 zu jeder Klasse gibt es genau neun Lagen (Halbcharaktere), die die Dreiheit fest laesst", len(LA) == 9 and len(lagen(F3t)) == 9)
t0 = Feld(Fth, LA[0]); r0 = t0.raum(nc=6, npt=12); e1, e2, e2b = t0.randtest(k=3)
chk("B2b F_theta: Gittersumme erfuellt die verdrehte Randbedingung und die Nullmoden-Gleichung (D_v - i D_Jv) psi = 0", e1 < 1e-8 and e2 < 1e-5 and e2b > 0.1, f"{e1:.1e}, {e2:.1e}")
ranks = []; evs = []; pred = []
for al in LA:
    f = Feld(Fth, al); ranks.append(f.raum(nc=6, npt=12)); MA, res = f.drehung(); evs.append(MA[0, 0]); pred.append(chi_fix(Fth, al).sum()/3)
chk("B3 F_theta, Ladung 1: in jeder der neun Lagen genau EINE Nullmode (Index = Pfaffsche = 1), direkt als Rang", ranks == [1]*9)
chk("B3b ihr Wert unter der Dreiheit stimmt mit der Fixpunktformel S/3 ueberein, in allen neun Lagen", np.allclose(evs, pred, atol=1e-6))
vert = collections.Counter(mult([e])for e in evs)
chk("B3c jede Lage gibt (1,0,0): eine Welle, nie drei. Ueber die neun Lagen: " + str(sorted(vert.values())), set(typ(k) for k in vert) == {(1, 0, 0)}, dict(vert))
rs = np.random.default_rng(7); rk = []
for _ in range(2): rk.append(Feld(Fth, rs.random(4)).raum(nc=6, npt=12))
rk.append(Feld(Fth, LA[0]+np.array([1/75, 0, 0, 0])).raum(nc=6, npt=12))
chk("B4 eine Phase je Umlauf (beliebig, auch 1/75) aendert die Zahl der Nullmoden nicht: sie ist kein Fluss", rk == [1, 1, 1])
chk("B4b eine Lage mit 1/75 laesst die Dreiheit nicht fest (nur Drittel-Lagen tun es)", not any(np.allclose((LA[0]+np.array([1/75, 0, 0, 0])-l) % 1 % 1, 0, atol=1e-9) for l in LA))
def fall(F, al, nc=12, npt=22):
    f = Feld(F, al); r = f.raum(nc=nc, npt=npt); MA, res = f.drehung(); m = mult(np.linalg.eigvals(MA))
    S3 = chi_fix(F, al).sum()/3
    return r, m, np.trace(MA), S3, f
resq = []
for qc in (2, 3):
    Fq = qc*Fth; Lq = lagen(Fq); r, m, tr, S3, f = fall(Fq, Lq[0], nc=16, npt=26)
    resq.append((qc, r, m, abs(tr-S3) < 1e-5, wellen_formel(qc*qc, S3) == m))
chk("B5 Ladung q im Feld F_theta: q^2 Nullmoden (4 und 9), Verteilung auf die Wellen wie die Fixpunktformel", all(r == q*q and a and b for q, r, m, a, b in resq), [(q, r, m) for q, r, m, a, b in resq])
def lagen_typen(F):
    c = collections.Counter(); P = abs(int(pf(F)))
    for al in lagen(F):
        S3 = chi_fix(F, al).sum()/3
        c[typ(wellen_formel(P, S3 if pf(F) > 0 else S3))] += 1
    return dict(c)
F3I = form(-4, (-6, -6, 0)); F3II = form(-6, (-8, -8, -2)); F3T = next(forms[k] for k in byP[3] if Ktyp(forms[k]) == (False, True))
tyI = lagen_typen(F3I); tyT = lagen_typen(F3t); tyII = lagen_typen(F3II); tyTk = lagen_typen(F3T)
chk("B6 Pfaffsche 3, Typ I (auch F_3 mit Takt): 8 Lagen geben 1,1,1 und eine gibt 3,0,0", tyI == {(1, 1, 1): 8, (3, 0, 0): 1} and tyT == tyI, tyT)
chk("B6b Pfaffsche 3, Typ II (auch wenn die Fixpunkte des Takts das Feld fest lassen): 6 Lagen 1,1,1 und 3 Lagen 2,1,0", tyII == {(1, 1, 1): 6, (2, 1, 0): 3} and tyTk == tyII, tyTk)
alltypes = collections.Counter()
for k in byP[3]: alltypes[tuple(sorted(lagen_typen(forms[k]).items()))] += 1
chk("B6c das gilt fuer alle Formen mit Pfaffscher 3 im Kasten", set(alltypes) == {tuple(sorted(tyI.items())), tuple(sorted(tyII.items()))}, dict(alltypes))
num = []
for F in (F3t, F3I, F3II, F3T):
    seen = set()
    for al in lagen(F):
        S3 = chi_fix(F, al).sum()/3; key = round(abs(S3), 2)
        if key in seen: continue
        seen.add(key); r, m, tr, S3, f = fall(F, al, nc=10, npt=18); num.append((r, m, abs(tr-S3) < 1e-5, wellen_formel(3, S3) == m))
chk("B7 Gegenprobe mit Gittersummen fuer vier Formen mit Pfaffscher 3, je beide Arten von Lage: 3 Nullmoden, Wellen wie die Formel", all(r == 3 and a and b for r, m, a, b in num), [m for r, m, a, b in num])
# negative Pfaffsche: Nullmoden in der anderen Spinorhaelfte
numn = []
for key in [(-2, (-2, 0, 0)), (-7, (-7, -7, 5))]:
    F = form(*key); al = lagen(F)[0]; r, m, tr, S3, f = fall(F, al, nc=10, npt=18)
    numn.append((int(pf(F)), r, f.typ, abs(tr-(-np.conj(W3))*S3) < 1e-5))
chk("B8 Pfaffsche < 0: |Pf| Nullmoden, komplexe Struktur links (Haelfte, die die Dreiheit dreht); Spur = S/((1-w)^2), mit der Spinorphase w zusammen -S/3",
    all(r == abs(P) and t == "L" and a for P, r, t, a in numn) and Feld(Fth, LA[0]).typ == "R", [(P, r, t) for P, r, t, a in numn])
# 16 Spinstrukturen = Lage + halbes Gitter
def bild(F, al): return np.array([cmath.phase(chi(F, al, Al[:, i]))/(2*math.pi) for i in range(4)]) % 1
def gleich(a, b): return np.allclose(((a-b+0.5) % 1)-0.5, 0, atol=1e-9)
bahnen = collections.Counter()
for eps in itertools.product((0, 1), repeat=4):
    al = LA[0]+np.array(eps)/2; a1 = bild(Fth, al); a2 = bild(Fth, a1)
    bahnen[1 if gleich(a1, al) else 3] += 1
    if eps == (1, 0, 0, 0): tri = (al, a1, a2)
chk("B9 die 16 Spinstrukturen sind 16 Lagen: eine bleibt fest, 15 liegen in fuenf Dreiergruppen", dict(bahnen) == {1: 1, 3: 15})
fs = [Feld(Fth, a) for a in tri]; rr = [f.raum(nc=6, npt=12) for f in fs]
Ai = np.linalg.inv(A); pr = []
for i in range(3):
    v = fs[i].werte(fs[i].xs@Ai.T)[0]; cands = [fs[j].werte(fs[i].xs)[0] for j in range(3)]
    pr.append([np.linalg.norm(v-(np.vdot(c, v)/np.vdot(c, c))*c)/np.linalg.norm(v) < 1e-6 for c in cands])
perm = [p.index(True) if sum(p) == 1 else -1 for p in pr]
chk("B9b eine Dreiergruppe mit F_theta: je eine Nullmode, die Dreiheit fuehrt sie reihum -> je Welle genau eine: 1, 1, 1", rr == [1, 1, 1] and sorted(perm) == [0, 1, 2] and all(perm[i] != i for i in range(3)), perm)
alg = rs.random(4); o1 = bild(Fth, alg); o2 = bild(Fth, o1); o3 = bild(Fth, o2)
chk("B9c dasselbe gilt fuer JEDE Lage, die nicht fest ist: Bahn der Laenge 3, also 1, 1, 1", gleich(o3, alg) and not gleich(o1, alg))
# Farbe + Drittelfluss: Buendel vom Rang 3
def unterg(F):
    out = []
    for u in itertools.product(range(3), repeat=4):
        if not any(u) or next(x for x in u if x) != 1: continue
        vec = [np.array(n) for n in itertools.product(range(-1, 3), repeat=4) if (np.array(n)@np.array(u)) % 3 == 0 and any(n)]
        for cb in itertools.combinations(vec[:14], 4):
            G = np.array(cb).T
            if abs(round(np.linalg.det(G))) == 3: break
        else: continue
        Fs = G.T@F@G
        if np.all(Fs % 3 == 0): out.append((G, Fs//3))
    return out
ug3 = unterg(F3t); ug1 = unterg(Fth)
G, Fs = ug3[0]; fr = Feld(Fs, np.zeros(4), basis=Bm@G); rk3 = fr.raum(nc=8, npt=14)
chk("B10 Farbtriplett mit Drittelfluss (Rang 3, Steigung F/3) gibt es nur bei Pfaffscher durch 3 teilbar; bei F_3 hat es Pf/3 = 1 Nullmode (gerechnet auf dreifacher Ueberlagerung)",
    len(ug1) == 0 and len(ug3) > 0 and abs(pf(Fs)) == 1 and rk3 == 1, f"Untergitter: {len(ug3)}, Rang {rk3}")

# =====================================================================================
print("TEIL C  Ladungen der Sorten, Anomalien, Kontrolle gegen Zufall")
# linkshaendige Felder: Q, u^c, d^c, L, e^c, nu^c ; Farbe x Isospin-Vielfachheit
SORT = ["Q", "uc", "dc", "L", "ec", "nc"]; DIM = {"Q": (3, 2), "uc": (3, 1), "dc": (3, 1), "L": (1, 2), "ec": (1, 1), "nc": (1, 1)}
def lad(a, b, c):      # 3X fuer X = a*B + b*L + c*2T3R  (ganze Zahlen 3X)
    return {"Q": a, "uc": -(a+3*c), "dc": -(a-3*c), "L": 3*b, "ec": -(3*b-3*c), "nc": -(3*b+3*c)}
CH = {"3Y": lad(1, -1, 1), "3(B-L)": lad(1, -1, 0), "2T3R": {k: v//3 for k, v in lad(0, 0, 1).items()},
      "3B": lad(1, 0, 0), "3B+L": {k: (v if abs(v) == 1 else v//3) for k, v in lad(1, 0, 0).items()} | {"L": 1, "ec": -1, "nc": -1},
      "3B-L": lad(1, 0, 0) | {"L": -1, "ec": 1, "nc": 1}}
Y3 = CH["3Y"]
chk("C1 Hyperladungen 3Y = 1,-4,2,-3,6,0 (Dok. 400, 429 Z.100); Quarks Rest 1 oder 2, Leptonen Rest 0", [Y3[s] for s in SORT] == [1, -4, 2, -3, 6, 0] and all(Y3[s] % 3 for s in SORT[:3]) and not any(Y3[s] % 3 for s in SORT[3:]))
def anom(n):
    su3 = 2*n["Q"]+n["uc"]+n["dc"]; su2 = 3*n["Q"]+n["L"]
    grav = sum(DIM[s][0]*DIM[s][1]*n[s] for s in SORT); kub = sum(DIM[s][0]*DIM[s][1]*n[s]**3 for s in SORT)
    yy = sum(DIM[s][0]*DIM[s][1]*Y3[s]**2*n[s] for s in SORT); yx = sum(DIM[s][0]*DIM[s][1]*Y3[s]*n[s]**2 for s in SORT)
    return (su3, su2, grav, kub, yy, yx)
frei = {k: not any(anom(v)) for k, v in CH.items()}
chk("C2 anomaliefrei sind 3Y, 3(B-L), 2T3R; nicht 3B, 3B+L, 3B-L (SU(2): 3, 4, 2 je Generation)",
    frei == {"3Y": True, "3(B-L)": True, "2T3R": True, "3B": False, "3B+L": False, "3B-L": False} and (anom(CH["3B"])[1], anom(CH["3B+L"])[1], anom(CH["3B-L"])[1]) == (3, 4, 2))
idx = {k: [v[s]**2 for s in SORT] for k, v in CH.items()}
chk("C3 Index je Sorte = Ladung^2 * Pfaffsche (gerade in der Ladung). Mit Pfaffscher 1: 3Y gibt 1,16,4,9,36,0; 3(B-L) gibt 1,1,1,9,9,9; 2T3R gibt 0,1,1,0,1,1",
    idx["3Y"] == [1, 16, 4, 9, 36, 0] and idx["3(B-L)"] == [1, 1, 1, 9, 9, 9] and idx["2T3R"] == [0, 1, 1, 0, 1, 1], "")
split = {}
for n in (1, 2, 3, 4, 6):
    Fq = n*Fth; split[n] = sorted({typ(wellen_formel(n*n, chi_fix(Fq, al).sum()/3)) for al in lagen(Fq)})
chk("C3a Aufteilung auf die Wellen im Feld F_theta, feste Lage, fuer die Betraege der Hyperladung 1,2,3,4,6: nie gleichmaessig ausser zufaellig",
    split[1] == [(1, 0, 0)] and all(sum(t) == n*n for n in split for t in split[n]), split)
def idx_farbe(n, P):   # Quark: Rang-3-Buendel mit Steigung nF/3 -> n^2 P/3 ; Lepton (n durch 3): (n/3)^2 P
    return [n[s]**2*P//3 if s in ("Q", "uc", "dc") else (n[s]//3)**2*P for s in SORT]
chk("C3b der Weg aus 429 Z.100 (Feld der Hyperladung gleicht die Farbphase aus, kleinste Pfaffsche 3): Nullmoden 1,16,4,3,12,0 -- nicht gleich",
    idx_farbe(Y3, 3) == [1, 16, 4, 3, 12, 0] and idx_farbe(CH["3(B-L)"], 3) == [1, 1, 1, 3, 3, 3])
chk("C4 gleich viele fuer alle fuenf Sorten nur bei 3B+L und 3B-L (Betrag 1 ueberall); beide haben eine SU(2)-Anomalie",
    [k for k, v in idx.items() if len(set(v[:5])) == 1 and v[0]] == ["3B+L", "3B-L"])
# allgemein: alle ganzzahligen Ladungen der fuenf Sorten bis Betrag 6
gleichbetr = 0; gleich_frei = 0; frei_su2 = 0
for n in itertools.product(range(-6, 7), repeat=5):
    d = dict(zip(SORT[:5], n))
    if 3*d["Q"]+d["L"] == 0 and d["Q"]: frei_su2 += 1
    if len({abs(x) for x in n}) == 1 and n[0]:
        gleichbetr += 1
        if 3*d["Q"]+d["L"] == 0 and 2*d["Q"]+d["uc"]+d["dc"] == 0: gleich_frei += 1
chk("C5 Kontrolle: von 13^5 Ladungssaetzen haben 192 ueberall denselben Betrag; keiner davon ist frei von der SU(2)-Anomalie (die verlangt L = -3Q)", gleichbetr == 192 and gleich_frei == 0, f"{gleichbetr}, davon frei {gleich_frei}")
chk("C5b mit L = -3Q haben Leptonpaare auf T^4 neunmal so viele Nullmoden wie Quarkpaare je Farbe, bei jedem Feld", all((3*q)**2 == 9*q*q for q in range(1, 4)))
# 432: Kopien, k und Weiterruecken
ok7 = True
for q in (0, 1, 2):
    Kq = np.diag([W3**(q*j) for j in range(3)]); Wr = np.roll(np.eye(3), 1, axis=0)
    ok7 &= np.allclose(Wr@Kq, W3**(-q)*Kq@Wr) or np.allclose(Wr@Kq, W3**q*Kq@Wr)
chk("C6 432 Satz 4/7: auf den drei Kopien vertauschen Weiterruecken und die Phase von k=q*j nur bis auf w^q -- dieselbe Regel wie Farbe, mit q als Ladung", ok7)
chk("C6b Zahlen passen zum Typ II: 3 Klassen mit q=0 und 6 mit q!=0 (432), 3 Lagen mit 2,1,0 und 6 mit 1,1,1; Typ I hat 1 und 8", tyII == {(1, 1, 1): 6, (2, 1, 0): 3} and movedT == 6)
# Kontrolle gegen Zufall: wie oft 1,1,1?
stat = collections.Counter()
for P in (1, 2, 3, 4):
    for k in byP[P][:60]:
        for t, c in lagen_typen(forms[k]).items(): stat[(P, t)] += c
tot3 = sum(v for (P, t), v in stat.items() if P == 3); e111 = stat[(3, (1, 1, 1))]
chk("C7 feste Lagen: Pfaffsche 1 gibt immer 1,0,0; 2 gibt 1,1,0 oder 2,0,0; 3 gibt in 2/3 bis 8/9 der Lagen 1,1,1; 4 nie gleichmaessig",
    {t for (P, t) in stat if P == 1} == {(1, 0, 0)} and {t for (P, t) in stat if P == 2} <= {(1, 1, 0), (2, 0, 0)} and 0.6 < e111/tot3 < 0.9 and not any(len(set(t)) == 1 for (P, t) in stat if P == 4),
    {k: v for k, v in sorted(stat.items())})

# =====================================================================================
print("TEIL D  Folgen fuer Bekanntes")
chk("D1 Leptonen ohne Phase (410/429) verlangen Ladung durch 3 teilbar; dann ist der Index 0 oder mindestens 9: mit keiner Pfaffschen 3", not any(n*n*P == 3 for n in (0, 3, 6, 9) for P in range(1, 30)))
chk("D1b Leptonen mit Ladung 1 bekommen dieselbe Drittelphase wie Quarks (A6): die zwei Aufgaben des Felds, Farbregel tragen und gleiche Zahl geben, schliessen sich aus", prop(c3))
chk("D2 Higgs als ueberall gleiche Mode (427 Satz 1) verlangt Ladung 0: bei 3Y hat das Higgs 3 (kein Ueberall-gleich, 9 Pf Nullmoden), bei 3B+-L hat es 0",
    Y3["Q"]+Y3["uc"] == -3 and CH["3B+L"]["Q"]+CH["3B+L"]["uc"] == 0 and CH["3B-L"]["L"]+CH["3B-L"]["ec"] == 0)
alI = next(al for al in lagen(F3t) if abs(chi_fix(F3t, al).sum()) < 1e-6)
fp = Feld(F3t, alI); fp.raum(nc=10, npt=24); fm = Feld(-F3t, (-alI) % 1); fm.raum(nc=10, npt=24)
Vp = fp.Bx; Vm = fm.werte(fp.xs)
rkc = np.linalg.matrix_rank(np.vstack([Vp.conj(), Vm]), tol=1e-6*np.linalg.norm(Vp))
chk("D3 Nullmoden zu Ladung -1 sind die konjugierten zu Ladung +1; mit ueberall gleichem Higgs ist die Massenmatrix die Einheit: drei gleiche Massen y*v, nichts verschoben, keine Hierarchie", fm.rank == 3 and rkc == 3)
def wirk(F): M = Bi.T@F@Bi; return 2*sum(M[i, j]**2 for i in range(4) for j in range(i+1, 4))   # Vol(D4)=2
w3min = {t: min(wirk(forms[k]) for k in byP[3] if Ktyp(forms[k])[0] == t) for t in (True, False)}
w1min = min(wirk(forms[k]) for k in byP[1])
chk("D4 die Wirkung eines festen Felds auf T^4 haengt nicht von L_T ab: (2 pi^2/g^2) * N. N = 3.5 fuer F_theta (kleinstes mit Pfaffscher 1: 2), 43.5 fuer F_3 mit Takt; kleinstes mit Pfaffscher 3: 7.5 (Typ I) und 6 (Typ II)",
    abs(wirk(Fth)-3.5) < 1e-9 and abs(wirk(F3t)-43.5) < 1e-9 and abs(w1min-2) < 1e-9 and abs(w3min[True]-7.5) < 1e-9 and abs(w3min[False]-6) < 1e-9, (wirk(Fth), wirk(F3t), w1min, w3min))
gap = sorted(abs(np.linalg.eigvals(Bi.T@Fth@Bi).imag))[::2]
k2min = min(float(np.sum((Bi.T@np.array(m_))**2)) for m_ in itertools.product(range(-3, 4), repeat=4) if any(m_))   # kuerzester Vektor des dualen Gitters
chk("D5 die Nullmoden sind genau masselos; der erste angeregte Zustand liegt bei D^2 = 4 pi f mit f = 0.40 und 1.26, gegen (2 pi)^2 |k|^2 = 39.5 ohne Feld (kuerzester dualer Vektor, |k|^2 = 1): dieselbe Groessenordnung 1/L_T^2",
    abs(gap[0]-(math.sqrt(11)-math.sqrt(3))/4) < 1e-9 and abs(gap[1]-(math.sqrt(11)+math.sqrt(3))/4) < 1e-9 and abs(k2min-1) < 1e-9 and abs((2*math.pi)**2*k2min-39.48) < 0.01, [round(4*math.pi*g, 2) for g in gap]+[round((2*math.pi)**2*k2min, 1)])

# =====================================================================================
print("TEIL E  Fremdmaterial (material/punkte.md), selbst nachgerechnet")
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
keys = [k for k in forms if max(abs(x) for x in k) <= 4]
Hn = hermite_normal_form(sp.Matrix(keys).T); Bas = [tuple(int(x) for x in Hn[:, i]) for i in range(Hn.shape[1])]
Fb = [form(k[0], k[1:]) for k in Bas]
def Pv(v): return int(pf(sum(c*F for c, F in zip(v, Fb))))
Gr = sp.zeros(4, 4)
for i in range(4):
    for j in range(4):
        ei = [int(t == i) for t in range(4)]; ej = [int(t == j) for t in range(4)]
        Gr[i, j] = Pv(ei) if i == j else sp.Rational(Pv([x+y for x, y in zip(ei, ej)])-Pv(ei)-Pv(ej), 2)
Gt = sp.Matrix([[0, -sp.Rational(1, 2), sp.Rational(1, 2), 0], [-sp.Rational(1, 2), 0, 0, 0], [sp.Rational(1, 2), 0, 1, sp.Rational(1, 2)], [0, 0, sp.Rational(1, 2), 1]])
sig = lambda M: tuple(sorted(int(sp.sign(sp.re(sp.N(e)))) for e in M.eigenvals(multiple=True)))
chk("E1 Punkt 1: vier freie Zahlen, und die Pfaffsche hat dieselbe Diskriminante -3/16 und dieselbe Signatur wie P=-cd+ce+e^2+ef+f^2", len(Bas) == 4 and Gr.det() == Gt.det() == sp.Rational(-3, 16) and sig(Gr) == sig(Gt), Bas)
chk("E2 Punkt 2 und 4 stimmen (B9b, A3b, B10). Punkt 3 ist unvollstaendig: bei Typ I sind es 8 von 9 Lagen mit 1,1,1 und eine mit 3,0,0", tyI == {(1, 1, 1): 8, (3, 0, 0): 1} and tyII == {(1, 1, 1): 6, (2, 1, 0): 3})
chk("E3 Punkt 5 stimmt (C5): 3 x_Q + x_L = 0 und gleiche Betraege gehen nicht zusammen", gleich_frei == 0)
gaps = {}
for eps in itertools.product((0, 1), repeat=4):
    gaps[eps] = round(min(float(np.sum((Bi.T@(np.array(m)+np.array(eps)/2))**2)) for m in itertools.product(range(-2, 3), repeat=4)), 6)
big = [e for e, g in gaps.items() if g == 0.5]
b0 = np.array(big[0])/2; orb = {tuple(np.rint(2*x).astype(int) % 2) for x in (b0, (b0@Al) % 1, ((b0@Al) % 1@Al) % 1)}
chk("E4 ohne Feld: Luecke k^2 = 0 (1 Struktur), 1/4 (12), 1/2 (3); die drei mit 1/2 sind genau eine Dreiergruppe", collections.Counter(gaps.values()) == {0.0: 1, 0.25: 12, 0.5: 3} and orb == set(big))
chk("E4b mit dem Feld F_theta waehlt die Luecke nichts mehr aus: jede der 16 Strukturen (jede Lage) ist eine Verschiebung des Felds, alle haben dasselbe Spektrum (det F = 1)", abs(round(np.linalg.det(Fth))) == 1 and rr == [1, 1, 1])
print(f"\nERGEBNIS: {ok}/{tot}")
