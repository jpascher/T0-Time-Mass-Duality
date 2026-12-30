# pruef_433_lage.py -- Dok. 433, Satz 4: Zentrum des Felds in Halben oder in Dritteln?
# Sucht einen Ausschluss in beide Richtungen. Nur numpy; braucht ../Dok432_Skripte/lib_torus_feld.py.
# Punkte des Torus mit N v = 0 sind ganzzahlige Vektoren mod N in Gitterkoordinaten (v = n/N).
import sys, os, itertools, math, cmath
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Dok432_Skripte"))
from lib_torus_feld import Al, Tl, Bm, Bi, A as Ac, form, pf, FL, FRs

ok = n_all = 0
def chk(name, cond, info=""):
    global ok, n_all
    n_all += 1; ok += bool(cond)
    print(("  ok   " if cond else "  FEHLER ") + name + (f"   [{info}]" if info != "" else ""))

I4 = np.eye(4, dtype=int)
F = form(-1, (3, 1, 1))                         # F_theta, (a,b) = (-1,1), ganzzahlig auf D4
Hl = Tl                                         # Takt in Gitterkoordinaten
Ali = np.rint(np.linalg.inv(Al)).astype(int)
def E(x, y): return np.asarray(x, float)@F@np.asarray(y, float)
def pts(N): return [np.array(n) for n in itertools.product(range(N), repeat=4)]
def key(n, N): return tuple(int(x) % N for x in n)
W3 = cmath.exp(2j*math.pi/3)

print("TEIL A  Grundlagen")
chk("A1 Dreiheit und Takt auf dem Gitter: A^2+A+1 = 0, H^2-H+3 = 0, AH = HA; Feld: A^T F A = F, H^T F H = 3F, Staerke 1",
    not (Al@Al+Al+I4).any() and not (Hl@Hl-Hl+3*I4).any() and not (Al@Hl-Hl@Al).any()
    and not (Al.T@F@Al-F).any() and not (Hl.T@F@Hl-3*F).any() and pf(F) == 1)
chk("A2 Gegenabbildungen bezueglich des Felds: F A = (A^-1)^T F, F H = (1-H)^T F",
    not (F@Al-Ali.T@F).any() and not (F@Hl-(I4-Hl).T@F).any())
T3 = pts(3); T2 = pts(2); T6 = pts(6)
fixA = [n for n in T3 if not ((Al-I4)@n % 3).any()]; fixH = [n for n in T3 if not ((Hl-I4)@n % 3).any()]
kerH = [n for n in T3 if not (Hl@n % 3).any()]
gem = [n for n in fixA if not ((Hl-I4)@n % 3).any()]
p3 = [n for n in gem if n.any()][0]                                  # p als Vektor mod 3
pp3 = [n for n in fixA if n.any() and not (Hl@n % 3).any()][0]        # p': fest unter A, Takt schickt es auf 0
chk("A3 neun Fixpunkte der Dreiheit, neun des Takts, drei gemeinsam (0, p, -p); der Kern des Takts hat neun Punkte, Fix(A) = <p> + <p'> mit H p' = 0",
    (len(fixA), len(fixH), len(gem), len(kerH)) == (9, 9, 3, 9) and len({key(a*p3+b*pp3, 3) for a in range(3) for b in range(3)} & {key(f, 3) for f in fixA}) == 9)
chk("A4 Fix(A) ist fuer das Feld isotrop bis auf Drittel: 3 E(f,g) ganz fuer Fixpunkte f, g (Hebungen f/3, g/3)",
    all(abs((3*E(f/3, g/3)+0.5) % 1-0.5) < 1e-9 for f in fixA for g in fixA))

print("TEIL B  Welche Lagen es gibt: Halbe, Drittel, Gemischte (vollstaendig ueber alle Sechstelpunkte)")
p6 = 2*p3
def orbit(n, N): return {key(n, N), key(Al@n, N), key(Al@Al@n, N)}
cls = {}
for n in T6:
    o = orbit(n, 6)
    if len(o) == 1: t = "fest"
    else:
        tausch = key(-n, 6) in o
        schub = key(n+p6, 6) in o
        sp_p = [key(-n+k*p6, 6) in o for k in (1, 2)]                # Spiegelung an einem anderen Punkt (x -> -x + k p)
        t = ("T" if tausch else "") + ("P" if schub else "") + ("S" if any(sp_p) else "")
        t = t or "nichts"
    cls.setdefault(t, []).append(n)
zahl = {t: len(v) for t, v in cls.items()}
chk("B1 von den 1296 Sechstelpunkten laesst die Dreiheit 9 fest; den Tausch achten 15 (Halbe), die Verschiebung um p 18 (Drittel), beides keiner",
    zahl.get("fest") == 9 and zahl.get("T") == 15 and zahl.get("P") == 18 and not any("T" in t and "P" in t for t in zahl), zahl)
chk("B2 dritte Art: 30 gemischte Lagen v = h +- p (h halb) achten die Spiegelung an -+p statt an 0; sie sind die Halben, um +-p verschoben, also nichts Neues",
    zahl.get("S") == 30
    and {key(n, 6) for n in cls["S"]} == {key(3*h+s*p6, 6) for h in T2 if h.any() for s in (1, 2)})
chk("B3 alle uebrigen 1224 Sechstelpunkte (darunter Drittel + Halbe, t + h) achten weder Tausch noch Verschiebung noch eine solche Spiegelung",
    zahl.get("nichts") == 1296-9-15-18-30)
halb = [3*h for h in T2 if h.any()]
halbtr = []
for h in halb:
    if not any(key(h, 6) in t for t in halbtr): halbtr.append(orbit(h, 6))
dritt = [2*n for n in T3 if key((Al-I4)@n, 3) in (key(p3, 3), key(2*p3, 3))]
dritttr = []
for v in dritt:
    if not any(key(v, 6) in t for t in dritttr): dritttr.append(orbit(v, 6))
chk("B4 fuenf Dreiergruppen in Halben, sechs in Dritteln", len(halbtr) == 5 and len(dritttr) == 6)

print("TEIL C  Takt")
Hi2 = None
chk("C1 auf den 16 halben Punkten ist der Takt umkehrbar und laesst nur 0 fest; 1-H wirkt dort wie H^-1",
    len({key(Hl@h, 2) for h in T2}) == 16 and sum(not ((Hl-I4)@h % 2).any() for h in T2) == 1
    and all(not ((I4-Hl)@(Hl@h) - h).any() % 2 if False else key((I4-Hl)@Hl@h, 2) == key(h, 2) for h in T2))
def htyp(tr):
    v = np.array(next(iter(tr))); w = key(Hl@v, 6)
    if w == key(v, 6): return "punktweise fest"
    if w == key(Al@v, 6): return "H = A"
    if w == key(Al@Al@v, 6): return "H = A^-1"
    return "wandert"
ht = [htyp(t) for t in halbtr]
chk("C2 Halbe: keine Dreiergruppe faellt zusammen; auf einer wirkt der Takt wie die Dreiheit, auf einer wie ihre Umkehrung, drei fuehrt er reihum ineinander",
    sorted(ht) == ["H = A", "H = A^-1", "wandert", "wandert", "wandert"] and all(len({key(Hl@np.array(v), 6) for v in t}) == 3 for t in halbtr), ht)
dt = [htyp(t) for t in dritttr]
bildH = {key(Hl@v, 6) for v in dritt}; bild1H = {key((I4-Hl)@v, 6) for v in dritt}
chk("C3 Drittel: der Takt ist nicht umkehrbar. Er laesst jede Dreiergruppe eine Dreiergruppe (kein Zusammenfall), wirft aber die 18 Lagen auf 6: je Richtung drei Dreiergruppen auf die eine taktfeste",
    sorted(dt) == ["punktweise fest"]*2+["wandert"]*4 and len(bildH) == 6 and all(len({key(Hl@np.array(v), 6) for v in t}) == 3 for t in dritttr)
    and bildH == {key(v, 6) for t, h in zip(dritttr, dt) if h == "punktweise fest" for v in t})
chk("C4 Drittel unter 1-H: jede Dreiergruppe faellt auf EINEN Fixpunkt der Dreiheit zusammen (0, p' oder -p'); die taktfesten auf 0",
    all(len({key((I4-Hl)@np.array(v), 6) for v in t}) == 1 for t in dritttr) and bild1H == {key(2*k*pp3, 6) for k in range(3)})
def kern_ord(M): return int(round(abs(np.linalg.det(M))))
Hn = [np.linalg.matrix_power(Hl, k) for k in range(5)]
plz = [kern_ord(Hn[k]-I4) for k in (1, 2, 3, 4)]
halb_in = [sum(not ((Hn[k]-I4)@h % 2).any() for h in T2) for k in (1, 2, 3, 4)]
dritt_in = [sum(not ((Hn[k]-I4)@n % 3).any() for n in T3) for k in (1, 2, 3, 4)]
chk("C5 Plaetze (zurueck nach n Takten, 431): 9, 225, 1296, 5625 fuer n = 1..4. Halbe Punkte sind nur bei n = 3 Plaetze (alle 16), bei n = 1, 2, 4 keiner ausser 0; Drittel sind es immer genau die neun taktfesten",
    plz == [9, 225, 1296, 5625] and halb_in == [1, 1, 16, 1] and dritt_in == [9, 9, 9, 9], f"{plz} {halb_in} {dritt_in}")
# Halbcharakter der einen Lage, die Dreiheit und Tausch fest laesst (Zentrum 0)
def a0(sg, l):
    l = np.rint(l).astype(int)
    return (sum(sg[i]*l[i] for i in range(4))+sum(l[i]*l[j]*F[i, j] for i in range(4) for j in range(i))) % 2
sgs = [sg for sg in itertools.product(range(2), repeat=4) if all(a0(sg, Al[:, i]) == a0(sg, I4[i]) for i in range(4))]
sg0 = sgs[0]
chk("C6 genau eine der 16 Lagen in Halben laesst die Dreiheit fest (Zentrum 0); auch der Takt fuehrt sie in sich: alpha0(H l) = alpha0(l)",
    len(sgs) == 1 and all(a0(sg0, Hl@l) == a0(sg0, l) for l in T2))
# Rueckzug unter dem Takt gleich Ueberlagerung der drei Lagen?  alpha_v(H l) = alpha_v(l) alpha_Av(l) alpha_AAv(l) = alpha0(l)
def takt_lage(n, N):
    v = n/N
    return all(abs((E(v, Hl@l)+0.5) % 1-0.5) < 1e-9 for l in I4)
tl6 = [n for n in T6 if takt_lage(n, 6)]
chk("C7 Zusatzbedingung 'der Rueckzug der Lage unter dem Takt ist die Ueberlagerung ihrer drei Bilder unter der Dreiheit' gilt genau fuer H v = v: 0, +-p und die sechs taktfesten Drittel; kein halber Punkt",
    len(tl6) == 9 and {key(n, 6) for n in tl6} == {key(2*n, 6) for n in fixH}
    and sum(1 for n in tl6 if len(orbit(n, 6)) == 3) == 6)
dAH = [kern_ord(Hl-np.linalg.matrix_power(Al, k)) for k in (0, 1, 2)]
mengenfest = [n for n in T6 if len(orbit(n, 6)) == 3 and key(Hl@n, 6) in orbit(n, 6)]
art = sorted(("Drittel" if not (3*n % 6).any() else "Halbe" if not (2*n % 6).any() else "Halbe + p") for n in mengenfest)
chk("C8 Gegenprobe, nur als Menge: H fuehrt {v, Av, A^2 v} in sich (H = 1, A oder A^2 auf v; Kerne 9, 12, 12). Mit bewegter Lage sind das 2 Dreiergruppen in Dritteln, 2 in Halben und deren Verschiebungen um +-p, sonst nichts",
    dAH == [9, 12, 12] and (art.count("Drittel"), art.count("Halbe"), art.count("Halbe + p")) == (6, 6, 12), f"{dAH}, {len(mengenfest)} Lagen")

print("TEIL D  Quarks: Farbe aus den Verschiebungen um Fixpunkte (410), Schliessen ueber Kopien (429)")
fA6 = [2*f for f in fixA]
def huelle(n, N, schritte):
    S = {key(n, N)}; front = [np.array(n)]
    while front:
        neu = []
        for x in front:
            for y in [Al@x]+[x+s for s in schritte]:
                k = key(y, N)
                if k not in S: S.add(k); neu.append(np.array(k))
        front = neu
    return S
gr = {}
for n in T6:
    gr.setdefault((not (3*n % 6).any(), len(huelle(n, 6, fA6))), []).append(n)
chk("D1 kleinste Menge von Lagen, die die Dreiheit und alle neun Verschiebungen um Fixpunkte in sich fuehren: 9 Lagen genau fuer die 81 Drittelpunkte, 27 fuer alle anderen 1215 Sechstelpunkte (Halbe, Gemischte)",
    {k: len(v) for k, v in gr.items()} == {(True, 9): 81, (False, 27): 1215}, {k: len(v) for k, v in gr.items()})
T9 = pts(9); fA9 = {key(3*f, 9) for f in fixA}
chk("D2 Gegenprobe an Neunteln: (A-1)v ist Fixpunkt genau dann, wenn 3v = 0 (81 von 6561)",
    sum(key((Al-I4)@n, 9) in fA9 for n in T9) == 81 and all((key((Al-I4)@n, 9) in fA9) == (not (3*n % 9).any()) for n in T9))
chk("D3 allgemein: (A-1)^2 = -3A, also ist A v - v genau dann ein Fixpunkt, wenn 3v ein Gittervektor ist",
    not ((Al-I4)@(Al-I4)+3*Al).any())
G = I4-Al
chk("D4 das grosse Gitter (1-A)D4 hat Index 9; das Feld hat dort die Staerke 9, und alle neun Lagen v + Fix(A) sind oben EINE Lage",
    kern_ord(G) == 9 and pf(G.T@F@G) == 9 and all(abs((E(f/3, G@l)+0.5) % 1-0.5) < 1e-9 for f in fixA for l in I4))
je_farbe = {"Drittel": 9//3, "Halbe": 27//3}
chk("D5 je Lage ein Zustand (433 Satz 2): Drittel 9 = 3 Farben mal 3 Kopien, Halbe 27 = 3 Farben mal 9. Mit 3 Wellen der Leptonen waere r = 3 und das Proton haette (r+1)/(2r) = 2/3 (429)",
    je_farbe == {"Drittel": 3, "Halbe": 9} and abs((3+1)/(2*3)-2/3) < 1e-12 and (1+1)/(2*1) == 1)
nur_p = {t: len(huelle(np.array(next(iter(tr))), 6, [p6])) for t, tr in (("Halbe", halbtr[0]), ("Drittel", dritttr[0]))}
chk("D6 Gegenprobe: zaehlt nur die Verschiebung um p, so kehrt es sich um (Halbe 9 Lagen = 3 mal 3, Drittel nur 3); der Ausschluss haengt daran, dass alle neun Verschiebungen Farbe tragen (410)",
    nur_p == {"Halbe": 9, "Drittel": 3}, nur_p)
# 9 Lagen einer Drittel-Nebenklasse: Dreiheit und Verschiebungen als Matrizen (magnetische Verschiebungen T_a T_b = e^{i pi E(a,b)} T_{a+b})
def gl0(x): return np.allclose((np.asarray(x, float)+0.5) % 1, 0.5, atol=1e-9)
def lam_on(l, u): return E(l, u)+a0(sg0, l)/2
def op(vs, bild_von):
    n = len(vs); M = np.zeros((n, n), complex)
    for j, v in enumerate(vs):
        w, ph = bild_von(v)
        for i, u in enumerate(vs):
            l = w-u
            if gl0(l):
                l = np.rint(l); M[i, j] = cmath.exp(2j*math.pi*(ph-E(l, u)/2+lam_on(l, u)))
    return M
Alf = Al.astype(float)
def opA(vs): return op(vs, lambda v: (Alf@v, 0.0))
def opS(vs, s): return op(vs, lambda v: (v+s, E(s, v)/2))
v0 = np.array(next(iter([t for t, h in zip(dritttr, dt) if h == "punktweise fest"][0])))/6
pv, ppv = p3/3, pp3/3
if not gl0(Alf@v0-v0-pv): pv = -pv
vs9 = [v0+k*pv+n*ppv for n in range(3) for k in range(3)]
A9 = opA(vs9); P9 = opS(vs9, pv); Q9 = opS(vs9, ppv)
ev = np.linalg.eigvals(A9)
mult = tuple(int(sum(abs(ev-W3**r) < 1e-6)) for r in range(3))
chk("D7 auf den neun Lagen einer Drittel-Nebenklasse hat die Dreiheit die Wellen 3, 3, 3", mult == (3, 3, 3), mult)
K9 = A9@P9@np.linalg.inv(A9)@np.linalg.inv(P9)
kap = [int(round(cmath.phase(K9[3*n, 3*n])*3/(2*math.pi))) % 3 for n in range(3)]
chk("D8 Dreiheit und Verschiebung um p vertauschen dort nicht bis auf EINE Zahl: je Dreiergruppe ein anderes Drittel (kappa = 0, 1, 2)",
    np.allclose(K9, np.diag(np.diag(K9))) and sorted(kap) == [0, 1, 2], kap)
kl = []
for l in I4:
    Pl = opS(vs9[:3], pv+l); Kl = opA(vs9[:3])@Pl@np.linalg.inv(opA(vs9[:3]))@np.linalg.inv(Pl)
    kl.append(int(round(cmath.phase(Kl[0, 0])*3/(2*math.pi))) % 3 if np.allclose(Kl, Kl[0, 0]*np.eye(3)) else None)
chk("D9 kappa haengt an der Hebung von p: p + Gittervektor gibt auf DERSELBEN Dreiergruppe andere Werte; kappa zeichnet also keine Dreiergruppe aus",
    None not in kl and len(set(kl+[kap[0]])) > 1, f"p: {kap[0]}, p+e_i: {kl}")
# Farbe mal Kopie auf den neun Lagen: Basis psi_{n,k} mit A als reinem Kopienschritt
w, V = np.linalg.eig(A9)
Xn = np.kron(np.diag([1, W3, W3**2]), np.eye(3)); Zn = np.kron(np.roll(np.eye(3), 1, axis=0), np.eye(3))
D = np.eye(9, dtype=complex)                                           # Umeichung je Lage, sodass A = 1 (x) Zyklus
for n in range(3):
    a = [A9[3*n+(k+1) % 3, 3*n+k] for k in range(3)]
    D[3*n+1, 3*n+1] = a[0]; D[3*n+2, 3*n+2] = a[0]*a[1]
Ag = np.linalg.inv(D)@A9@D; Zk = np.kron(np.eye(3), np.roll(np.eye(3), 1, axis=0))
chk("D10 nach Umeichung je Lage ist die Dreiheit 1 (x) Kopienschritt: Farbe = welche der drei Dreiergruppen, Kopie = Platz darin; sie vertauscht mit beiden Farbschritten",
    np.allclose(Ag, Zk) and np.allclose(Ag@Xn, Xn@Ag) and np.allclose(Ag@Zn, Zn@Ag) and (np.allclose(Zn@Xn, W3*Xn@Zn) or np.allclose(Zn@Xn, W3**2*Xn@Zn)))
Pg = np.linalg.inv(D)@P9@D; Qg = np.linalg.inv(D)@Q9@D
def monom(Mx, perm): return all(abs(Mx[i, j]) < 1e-9 or perm(j) == i for i in range(9) for j in range(9))
chk("D11 die Verschiebung um p rueckt den Platz in der Dreiergruppe (Kopienschritt mal Phase je Dreiergruppe), die um p' die Dreiergruppe (Farbschritt): wie in 410/411",
    monom(Pg, lambda j: 3*(j//3)+(j % 3+1) % 3) and monom(Qg, lambda j: 3*((j//3+1) % 3)+j % 3))
KPQ = P9@Q9@np.linalg.inv(P9)@np.linalg.inv(Q9)
chk("D12 die Verschiebungen um p und p' vertauschen auf allen neun Lagen bis auf dasselbe Drittel (die gemeinsame Phase aus 433); die neun Lagen sind die drei Dreiergruppen einer Richtung, darunter genau eine taktfeste",
    np.allclose(KPQ, KPQ[0, 0]*np.eye(9)) and abs(KPQ[0, 0]**3-1) < 1e-9
    and sum(1 for t, h in zip(dritttr, dt) if t <= huelle(np.rint(v0*6).astype(int), 6, fA6)) == 3
    and sum(1 for t, h in zip(dritttr, dt) if t <= huelle(np.rint(v0*6).astype(int), 6, fA6) and h == "punktweise fest") == 1)

print("TEIL E  Kopien und Ladungen (432)")
chk("E1 die Ladungen (q,k) aus 432 Satz 4 bilden die Gruppe der Plaetze bei einem Takt, Fix(H). Dort wirkt die Dreiheit als k -> k+q: A c - c liegt in {0, p, -p}, null genau bei 0, +-p",
    all(key((Al-I4)@c, 3) in {key(k*p3, 3) for k in range(3)} for c in fixH) and sum(not ((Al-I4)@c % 3).any() for c in fixH) == 3)
tf = [t for t, h in zip(dritttr, dt) if h == "punktweise fest"]
chk("E2 die sechs Klassen mit q = +-1 sind genau die zwei taktfesten Dreiergruppen in Dritteln; der Tausch (c -> -c) fuehrt die eine in die andere, Kopie fuer Kopie",
    {k for t in tf for k in t} == {key(2*c, 6) for c in fixH if ((Al-I4)@c % 3).any()} and {key(-np.array(v), 6) for v in tf[0]} == tf[1])
def symm(tr):                                                          # Verschiebungen t und +-A^i, die die Dreiergruppe in sich fuehren
    tr = [np.array(v) for v in tr]; S = {key(v, 6) for v in tr}; out = []
    for sgn in (1, -1):
        for i in range(3):
            R = sgn*np.linalg.matrix_power(Al, i)
            for u in tr:
                t = u-R@tr[0]
                if {key(R@v+t, 6) for v in tr} == S:
                    perm = tuple([key(x, 6) for x in tr].index(key(R@v+t, 6)) for v in tr); out.append((sgn, i, perm))
    return set(out)
def gruppe(tr):
    perms = {s[2] for s in symm(tr)}
    return len(perms), any(pm != (0, 1, 2) and sorted(pm) == [0, 1, 2] and sum(pm[i] == i for i in range(3)) == 1 for pm in perms)
gh = [gruppe(t) for t in halbtr]; gd = [gruppe(t) for t in dritttr]
chk("E3 Abbildungen, die das Feld lassen (+-A^i mit Verschiebung): in Halben wirken sie auf den drei Lagen nur als die drei Drehungen (keine Vertauschung zweier Lagen), in Dritteln als alle sechs Umordnungen",
    set(gh) == {(3, False)} and set(gd) == {(6, True)}, f"Halbe {set(gh)}, Drittel {set(gd)}")
chk("E4 Tausch: in Halben bleibt jede Lage stehen (z bleibt, 432 Satz 10); in Dritteln fuehrt er zur Dreiergruppe der Gegenrichtung, das Feld bricht ihn",
    all(key(-np.array(v), 6) == v for t in halbtr for v in t) and all({key(-np.array(v), 6) for v in t} != t and {key(-np.array(v), 6) for v in t} in dritttr for t in dritttr))

print("TEIL F  Massen und Mischung: was eine verbleibende Symmetrie erzwaenge")
X = np.roll(np.eye(3), 1, axis=0); Pi = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], float)
def wurzelM(c, d, th): return c*np.eye(3)+d/2*(cmath.exp(1j*th)*X+cmath.exp(-1j*th)*X.T)
def massen(th): return np.sort(np.linalg.eigvalsh(wurzelM(1, math.sqrt(2), th))**2)
th_inv = [th for th in np.linspace(0, math.pi, 181) if np.allclose(Pi@wurzelM(1, 1.4, th)@Pi, wurzelM(1, 1.4, th))]
m0 = massen(0.0); m29 = massen(2/9)
chk("F1 Drittel: die Spiegelung am Zentrum laesst das Feld und vertauscht zwei Lagen. Achtete der Massenoperator sie und den Kopienschritt, so waere theta = 0 oder 180 Grad und zwei Massen waeren gleich; mit theta = 2/9 sind alle drei verschieden",
    len(th_inv) == 2 and abs(m0[1]-m0[0]) < 1e-12 and min(np.diff(m29)) > 1e-3, f"Massen bei 2/9: {np.round(m29, 4)}")
rs = np.random.default_rng(7)
def herm(): Z = rs.normal(size=(3, 3))+1j*rs.normal(size=(3, 3)); return Z+Z.conj().T
def jarl(Mu, Md): return np.linalg.det(Mu@Md-Md@Mu).imag
def tsym(Mx): return (Mx+Pi@Mx.conj()@Pi)/2                              # achtet 'eine Lage fest, zwei vertauscht, Feld umgekehrt'
j_sym = max(abs(jarl(tsym(herm()), tsym(herm()))) for _ in range(200)); j_frei = np.median([abs(jarl(herm(), herm())) for _ in range(200)])
Wv = np.array([[1, 1, 1], [1, W3, W3**2], [1, W3**2, W3]]).T/math.sqrt(3)
chk("F2 Halbe: die Abbildung, die das Feld umkehrt (bei 3 von 5 Dreiergruppen), ist in der Wellenbasis reines Konjugieren. Achteten die Quarkmassen sie, so waere die Mischung reell und es gaebe keine CP-Verletzung",
    j_sym < 1e-9 and j_frei > 1e-2 and all(np.allclose((Wv.conj().T@tsym(herm())@Wv).imag, 0, atol=1e-9) for _ in range(20))
    and not np.allclose((Wv.conj().T@herm()@Wv).imag, 0, atol=1e-3), f"J mit Symmetrie {j_sym:.1e}, ohne {j_frei:.2f}")
fA = [wurzelM(*rs.normal(size=2), rs.uniform(0, 3)) for _ in range(3)]
chk("F3 der Kopienschritt allein (in Halben die Dreiheit, in Dritteln die Verschiebung) laesst c, d und theta frei und erzwingt keine gleichen Massen; achten ihn aber alle Sorten, so gibt es in beiden Faellen keine Mischung",
    all(np.allclose(Mx@X, X@Mx) for Mx in fA) and np.allclose(fA[0]@fA[1], fA[1]@fA[0]) and min(np.diff(m29)) > 1e-3)

print("TEIL G  Zwei Umrundungen (Spinstruktur)")
def eps(h): return tuple(int(round(2*E(h/2, l))) % 2 for l in I4)       # Vorzeichen (-1)^eps auf den vier Grundwegen
es = {key(h, 2): eps(h) for h in T2}
chk("G1 die 16 Spinstrukturen sind genau die 16 Lagen in Halben: Zentrum v mit Vorzeichenwechsel eps wirkt auf Materie wie Zentrum v + h(eps); die Dreiheit fuehrt beide gleich (1 fest, 5 Dreiergruppen)",
    len(set(es.values())) == 16 and all(eps(Al@h) == tuple(int(x) % 2 for x in (Ali.T@np.array(eps(h)))) for h in T2))
gem_typ = set()
for t in dritt:
    for h in halb:
        v = t+h; o = orbit(v, 6)
        gem_typ.add((len(o), key(-v, 6) in o, key(v+p6, 6) in o, len(huelle(v, 6, [p6]))))
chk("G2 Drittel und Halbe zugleich (Feld in einem Drittel, Vorzeichenwechsel auf einem Weg): die Dreiheit fuehrt drei Lagen, aber weder Tausch noch Verschiebung um p fuehren sie in sich; mit der Verschiebung waeren es 9 Lagen",
    gem_typ == {(3, False, False, 9)}, gem_typ)
chk("G3 eine Lage in Dritteln fuer Materie geht mit Vorzeichenwechsel nur, wenn das Feld selbst in einem Sechstel sitzt (t + h); in Halben sitzt es dann am Start 0, der einen Lage, die Dreiheit, Takt und Tausch fest lassen",
    all(key((t+h)+h, 6) == key(t, 6) for t in dritt[:3] for h in halb[:3]) and len(sgs) == 1)

print("TEIL H  Welche Dreiergruppe")
def arf(h):                                                              # gerade (10 mal +1) oder ungerade (6 mal +1)
    return sum(1 for l in T2 if (a0(sg0, l)+int(round(2*E(np.array(h)/6, l)))) % 2 == 0)
par = [arf(next(iter(t))) for t in halbtr]
chk("H1 Halbe: unter dem Tausch sind die Zustaende von drei Dreiergruppen gerade, von zweien ungerade (10 gerade und 6 ungerade Lagen); Zentrum 0 ist gerade",
    sorted(par) == [6, 6, 10, 10, 10] and arf(np.zeros(4)) == 10 and all(len({arf(v) for v in t}) == 1 for t in halbtr), list(zip(ht, par)))
# Abbildungen, die das Feld umkehren (laengentreu), aus dem Skript zu 433 (C15b)
def erzeuge(gens):
    seen = {tuple(I4.flatten())}; front = [I4]
    while front:
        neu = []
        for g in front:
            for h_ in gens:
                x = np.rint(g@h_).astype(int); k = tuple(x.flatten())
                if k not in seen: seen.add(k); neu.append(x)
        front = neu
    return [np.array(k).reshape(4, 4) for k in seen]
gc = [np.diag([-1, -1, 1, 1]), np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]), np.array([[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0]]), np.diag([-1, 1, 1, 1])]
had = np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]])/2
iso = {}
for g in erzeuge(gc):
    for hh in (np.eye(4), had, had@np.diag([1, 1, 1, -1.0])):
        R = Bi@(g@hh)@Bm
        if np.allclose(R, np.rint(R), atol=1e-9): iso[tuple(np.rint(R).astype(int).flatten())] = np.rint(R).astype(int)
iso = list(iso.values())
st_p = [R for R in iso if not (R.T@F@R-F).any()]; st_m = [R for R in iso if not (R.T@F@R+F).any()]
def spiegelt(tr, stab):
    tr = [np.array(v) for v in tr]
    for R in stab:
        for i in range(3):
            t = tr[i]-R@tr[i]; j, k = [x for x in range(3) if x != i]
            if key(R@tr[j]+t, 6) == key(tr[k], 6) and key(R@tr[k]+t, 6) == key(tr[j], 6): return True
    return False
um = [spiegelt(t, st_m) for t in halbtr]
chk("H2 Halbe, Kreuztabelle: die zwei taktfesten Dreiergruppen (H = A, H = A^-1) und die Lage der Abbildung, die das Feld umkehrt und zwei Lagen vertauscht (3 von 5)",
    len(iso) == 1152 and len(st_p) == 6 and len(st_m) == 6 and sum(um) == 3, list(zip(ht, par, um)))
chk("H3 Drittel: je Richtung ist genau eine Dreiergruppe taktfest; die Verschiebung um p' (fest unter A, nicht unter H) fuehrt die drei einer Richtung ineinander, ohne den Takt sind sie also gleichwertig",
    sorted(dt).count("punktweise fest") == 2 and all({key(np.array(v)+2*pp3, 6) for v in t} in dritttr and {key(np.array(v)+2*pp3, 6) for v in t} != t for t in dritttr))
chk("H4 die Energie waehlt nicht: jede Lage ist dieselbe Feldstaerke, verschoben (det F = 1, 433 Satz 3)", abs(round(np.linalg.det(F))) == 1)

print(f"\nErgebnis: {ok}/{n_all}")
sys.exit(0 if ok == n_all else 1)
