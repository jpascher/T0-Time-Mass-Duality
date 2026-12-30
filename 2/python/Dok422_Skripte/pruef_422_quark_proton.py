#!/usr/bin/env python3
"""Pruefskript zu Dok. 422: Vom Quark zum Proton (und zum Abschnitt "Wie die Quarks zusammenpassen" in Dok. 319).
1 Umlauf und Farbe, eigener Torus, 2 Leptonformel, 3 Regel (Grundwert und Phase dreifach) und die Massen von s, c, b,
4 Top und Vorfaktoren, 5 gemessenes Tripel, 6 Zufallsprobe, 7 Proton und Lambda_QCD, 8 Groesse, 9 up und down,
10 Mittel ueber die Farbdrehungen, 11 gemeinsame Energie,
12 vom Proton zum Atomkern.
Benoetigt nur numpy. Messwerte und Gitterwerte (PDG 2026, FLAG 2024, RQCD 2023, ALPHA 2026, Yang 2018, Shanahan 2014, Alexandrou 2010)
dienen dem Vergleich. Die PDG gibt bei den Quarks ausser dem Top 90-%-Bereiche an; durch 1,645 geteilt sind es
Standardabweichungen. Lambda_QCD kommt aus dem Pruefskript zu Dok. 421. Laufzeit etwa eine Minute."""
import contextlib, io, itertools, os, sys
import numpy as np
n_ok = n_all = 0
def check(name, ok):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok)
    print(("[ok]     " if ok else "[FEHLER] ") + name, flush=True)
xi, v, hc = 4/30000, 246220.0, 197.3269804                                       # v in MeV, hc in MeV fm
me, mmu, mtau = 0.51099895069, 105.6583755, 1776.93                              # PDG 2026, MeV
mu, md, ms, mc, mb, mt = 2.16, 4.70, 92.9, 1272.9, 4186.0, 172600.0              # PDG 2026, Tabelle "Quarks": u, d, s bei 2 GeV, c und b bei eigener Masse, t direkt
ber = dict(u=.07, d=.07, s=0.7, c=4.5, b=6.0)                                    # 90-%-Bereiche
sig = {k: x/1.645 for k, x in ber.items()}; sig["t"] = 270.0                     # Standardabweichungen
mp, mn, mpi = 938.27209, 939.56542, 139.57039
r2, r3 = np.sqrt(2), np.sqrt(3)

print("--- 1 Umlauf und Farbe")
grad = lambda q, a: 120*(q-a)                                                    # q Quarks, a Antiquarks, je Farbe ein Drittel Umlauf
offen = lambda q, a: grad(q, a) % 360 != 0
check("ein Quark kommt auf 120 Grad und bleibt offen, zwei auf 240 Grad ebenfalls", offen(1,0) and offen(2,0))
check("drei Quarks kommen auf 360 Grad und schliessen sich", grad(3,0) == 360 and not offen(3,0))
check("Quark und Antiquark kommen auf 0 Grad und schliessen sich", grad(1,1) == 0 and not offen(1,1))
w = np.exp(2j*np.pi/3)
check("dasselbe mit der dritten Einheitswurzel (Trialitaet, Dok. 321)",
      all((abs(w**(q-a)-1) < 1e-12) == (not offen(q,a)) for q in range(7) for a in range(7)))
rng = np.random.default_rng(422)
X = rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); X -= np.trace(X)/3*np.eye(3)
check("das Zentrum dreht ein Quark um 120 Grad und laesst ein Gluon unveraendert", np.allclose((w*np.eye(3))@X@(w*np.eye(3)).conj().T, X))
u6, d6 = 6*xi**1.5*v, 25/2*xi**1.5*v                                             # Dok. 006
print(f"     up {u6:.3f} MeV, down {d6:.3f} MeV (Dok. 006); hbar/(mc): up {hc/u6:.1f} fm, Proton {hc/mp:.4f} fm, Pion {hc/mpi:.2f} fm")
check("Ruhemassen von up, up, down: 9,3 MeV, 1,0 % der Protonmasse", round(2*u6+d6,1) == 9.3 and round(100*(2*u6+d6)/mp,1) == 1.0)
check("rechnerischer Torus des up-Quarks 87 fm, rund 400-mal so gross wie der des Protons (0,21 fm)",
      round(hc/u6) == 87 and round(hc/mp,2) == .21 and 380 < mp/u6 < 430)
check("ein Drittel der Protonmasse sind 313 MeV", round(mp/3) == 313)

print("--- 2 Leptonformel")
f = lambda M, th, r=r2: M*(1+r*np.cos(th+2*np.pi*np.arange(3)/3))**2             # Reihenfolge: tau, e, mu  bzw.  b, s, c
M = (me+mmu+mtau)/6; th = 2/9; L = f(M, th)
print(f"     M = {M:.3f} MeV; aus 2/9 und Wurzel 2: tau {L[0]:.2f}, e {L[1]:.5f}, mu {L[2]:.4f}")
check("die Formel gibt e, mu und tau auf 0,01 %", np.allclose(L, [mtau,me,mmu], rtol=1e-4))
check("die Summe der drei Massen ist 6 M, fuer jede Phase", all(np.isclose(f(1,x).sum(),6) for x in rng.uniform(0,7,20)))

print("--- 3 Regel: Grundwert und Phase dreifach")
b, s, c = f(3*M, 3*th); ab = lambda x, y: 100*(x/y-1)
print(f"     3M = {3*M:.2f} MeV, Phase 2/3: s {s:.2f} ({ab(s,ms):+.1f} %), c {c:.1f} ({ab(c,mc):+.1f} %), b {b:.1f} ({ab(b,mb):+.2f} %)")
print(f"     in Standardabweichungen: s {(s-ms)/sig['s']:+.1f}, c {(c-mc)/sig['c']:+.1f}, b {(b-mb)/sig['b']:+.1f}")
check("strange 92,3 MeV (-0,7 %)", round(s,1) == 92.3 and round(ab(s,ms),1) == -.7)
check("charm 1360 MeV (+6,8 %)", round(c,-1) == 1360 and round(ab(c,mc),1) == 6.8)
check("bottom 4197 MeV (+0,3 %)", round(b) == 4197 and round(ab(b,mb),1) == .3)
check("charm liegt das Neunzehnfache des Messbereichs daneben; eine Standardabweichung ist das 0,61-Fache des Bereichs",
      round((c-mc)/ber["c"]) == 19 and round(1/1.645,2) == .61)
hs = np.sort(f(3*M,3*th,1/r2)); print(f"     mit halber Staerke, 1/Wurzel 2 statt Wurzel 2: {hs[0]:.0f}, {hs[1]:.0f}, {hs[2]:.0f} MeV")
check("mit halber Staerke waeren es 111, 1141 und 2279 MeV, bottom um 46 % zu leicht", [round(x) for x in hs] == [111,1141,2279] and round(ab(hs[2],mb)) == -46)
wz = 1+r2*np.cos(3*th+2*np.pi*np.arange(3)/3)
check("die Wurzel aus der Masse von strange kommt von selbst negativ heraus, die beiden anderen positiv", wz[1] < 0 < min(wz[0],wz[2]))

check("geschlossene Form: Wurzel(b) = 2 Wurzel(3M) (1 + Wurzel(e mu tau / M^3))", np.isclose(np.sqrt(b), 2*np.sqrt(3*M)*(1+np.sqrt(np.prod(L)/M**3))))
def dritte(m1, m2):                                                              # Q=2/3 mit zwei bekannten Massen: quadratische Gleichung fuer die dritte Wurzel
    S, W = np.sqrt(m1)+np.sqrt(m2), np.sqrt(m1+m2+4*np.sqrt(m1*m2)); return 2*S-r3*W, 2*S+r3*W

print("--- 4 Top und Vorfaktoren")
S = np.sqrt(c)+np.sqrt(b); x1, x2 = dritte(c,b); t = x2**2
print(f"     Loesungen zu (c,b): {x1:.4f} und {x2:.3f}; -Wurzel(s) = {-np.sqrt(s):.4f}; Top {t/1000:.2f} GeV ({ab(t,mt):+.2f} %, {(t-mt)/sig['t']:+.1f} sigma)")
check("die Gleichung zu charm und bottom hat genau zwei Loesungen: strange (mit Minus) und eine schwere", np.isclose(x1,-np.sqrt(s)))
check("Wurzel(t) = 4 (Wurzel(c) + Wurzel(b)) + Wurzel(s)", np.isclose(x2, 4*S+np.sqrt(s)))
check("die schwere Loesung ist 173,3 GeV, +0,4 % gegen 172,60 GeV", round(t/1000,1) == 173.3 and round(ab(t,mt),1) == .4)
check("gegen die laufende Masse 162,5 GeV sind es +6,6 %", round(ab(t,162500),1) == 6.6)
g1, g2 = dritte(mc,mb); l1, l2 = dritte(2*xi**(2/3)*v, 1.5*xi**.5*v)
print(f"     mit den gemessenen Massen von c und b: Top {g2**2/1000:.1f} GeV ({ab(g2**2,mt):+.1f} %), strange {g1**2:.1f} MeV")
print(f"     mit den Vorfaktoren 2 und 3/2 der Leiter: Top {l2**2/1000:.1f} GeV ({ab(l2**2,mt):+.1f} %), strange {l1**2:.1f} MeV ({ab(l1**2,ms):+.0f} %)")
check("gemessene Massen von c und b: 168,7 GeV, -2,3 %", round(g2**2/1000,1) == 168.7 and round(ab(g2**2,mt),1) == -2.3)
check("Leiter (Dok. 006): 171,3 GeV (-0,8 %) und 85 MeV (-9 %), die Wurzel zu strange negativ", round(l2**2/1000,1) == 171.3 and round(l1**2) == 85 and l1 < 0 and round(ab(l1**2,ms)) == -9)
R = dict(s=s/(v*xi), c=c/(v*xi**(2/3)), b=b/(v*xi**.5), t=t/(v*xi**(-1/3))); alt = dict(s=26/9, c=2, b=3/2, t=1/28)
print("     Vorfaktoren: " + ", ".join(f"{k} {R[k]:.4f} statt {alt[k]:.4f} ({ab(R[k],alt[k]):+.1f} %)" for k in R))
check("die Vorfaktoren aus Dok. 006 (26/9, 2, 3/2, 1/28) folgen auf 6 %, ohne charm auf 3 %",
      all(abs(ab(R[k],alt[k])) < 6 for k in R) and all(abs(ab(R[k],alt[k])) < 3 for k in "sbt"))

print("--- 5 Das gemessene Tripel")
def tripel(s_, c_, b_):                                                          # Grundwert, Verhaeltnis r und Phase zu drei Massen, strange mit Minuszeichen
    w_ = np.array([np.sqrt(b_), -np.sqrt(s_), np.sqrt(c_)]); m0 = w_.mean(0); m1 = 2/3*(w_[0]+w_[1]*np.exp(-2j*np.pi/3)+w_[2]*np.exp(-4j*np.pi/3))
    return w_, m0, m1, m0**2, abs(m1)/m0, np.angle(m1)
wq, a0, a1, Mq, amp, ph = tripel(ms,mc,mb); Q = lambda *m: sum(x*x for x in m)/sum(m)**2
print(f"     Grundwert {Mq:.1f} MeV = {Mq/M:.2f} M, Phase {ph:.4f} = {ph/th:.2f} x 2/9, Amplitude {amp:.4f} (Wurzel 2 = {r2:.4f}), Q = {Q(*wq):.4f}")
check("Probe: aus Grundwert, Amplitude und Phase kommen die drei Massen zurueck", np.allclose(a0*(1+amp*np.cos(ph+2*np.pi*np.arange(3)/3)), wq))
check("gemessen sind das 2,91-Fache des Grundwerts und das 2,92-Fache der Phase", round(Mq/M,2) == 2.91 and round(ph/th,2) == 2.92)
check("Verhaeltnis von Halbmesser zu Mitte auf 1,1 % bei Wurzel 2, Koide-Groesse Q = 0,674", round(ab(amp,r2),1) == 1.1 and round(Q(*wq),3) == .674)
F_ = tripel(*[rng.normal(m_,sig[k],100000) for k,m_ in (("s",ms),("c",mc),("b",mb))]); d_ = F_[3].std()/M, F_[5].std()/th
print(f"     Messfehler: Grundwert +- {d_[0]:.4f} M, Phase +- {d_[1]:.4f} x 2/9; Abstand von 3: {(3-Mq/M)/d_[0]:.0f} und {(3-ph/th)/d_[1]:.0f} Standardabweichungen")
check("der Messfehler liegt bei beiden um ein Zehntel Prozent, der Abstand von der glatten Drei bei drei Prozent",
      all(.0007 < x/3 < .0013 for x in d_) and all(round(ab(3,x)) == 3 for x in (Mq/M,ph/th)))
q1, q2 = Q(*np.sqrt([md,ms,mb])), Q(*np.sqrt([mu,mc,mt]))
check(f"Tripel gleicher Ladung liegen fern von 2/3: Q = {q1:.2f} (d,s,b) und {q2:.2f} (u,c,t)", round(q1,2) == .73 and round(q2,2) == .85)

print("--- 6 Zufallsprobe")
tol = max(abs(np.log(np.array([b,s,c])/np.array([mb,ms,mc])))); tri = np.array(list(itertools.combinations(range(6),3)))
# Gebraeuchliche Definitionen der Quarkmasse. Leichte Quarks: 2 GeV, 1 GeV, von der Energie unabhaengige Form (Faktoren). Charm und bottom: bei
# eigener Masse, Polmasse mit zwei Schleifen, 1S-Masse, kinetische Masse bei 1 GeV, Masse bei 3 GeV (MeV); dazwischen linear in ln m.
# Schwere: direkt gemessen und laufend. Die Werte fuer Pol, 3 GeV und 1 GeV rechnet Teil 11 nach.
leicht = [1,1.336,1.396]; DEF = dict(c=np.array([1272.9,1682,1517,1127,986.1]), b=np.array([4186,4783,4688,4547,4471])); lc, lb = (np.log(DEF[k]/DEF[k][0]) for k in "cb")
def angaben(lm, frei):                                                           # ln m (n x 6) -> alle zugelassenen Angaben (n x 6 x 1 oder 5)
    if not frei: return lm[:,:,None]
    u_ = np.clip((lm-np.log(mc))/np.log(mb/mc),None,2)[:,:,None]; mittel = np.where((lm > np.log(2e4))[:,:,None],[0,.058,0,0,0],lc+(lb-lc)*u_)
    return lm[:,:,None]+np.where((lm < np.log(1e3))[:,:,None],np.append(np.log(leicht),[0,0]),mittel)
def treffer(lm, regeln, frei=False):                                             # Massensaetze, in denen eine Regel drei Quarks so gut trifft wie hier
    D = angaben(lm,frei)[:,:,:,None]; hit = np.zeros(len(lm),bool)
    for a,bb in regeln:
        X_ = np.abs(D-np.log(f(a*M,bb*th)+1e-300)).min(2) <= tol*(1+1e-9); i = np.flatnonzero(X_.any(1).all(1)); Y = X_[i]   # Quark trifft Wert 1, 2, 3
        hit[i] |= (Y.any(2).sum(1) >= 3) & np.all([(Y[:,:,j]|Y[:,:,k]).sum(1) >= 2 for j,k in ((0,1),(0,2),(1,2))],axis=0)   # drei verschiedene Quarks (Heiratssatz)
    return hit
F9, F49 = [1,2,3], [1/3,1/2,2/3,1,3/2,2,3]; F529 = sorted({p/q for p in range(1,7) for q in range(1,7)})
lm = np.log(np.array([[mu,md,ms,mc,mb,mt]]))
tr = [(a,bb,"".join("udscbt"[i] for i in k)) for a in F529 for bb in F529 for k in tri
      if np.abs(lm[0][k]-np.sort(np.log(f(a*M,bb*th)+1e-300))).max() < tol*(1+1e-9)]
print(f"     Guete: groesste Abweichung {100*(np.exp(tol)-1):.1f} %; {len(F529)**2} Regeln x 20 Tripel; Treffer: {tr}")
check("mit den ueblichen Angaben trifft unter 529 einfachen Regeln und 20 Tripeln nur (3, 3) mit strange, charm, bottom so gut", tr == [(3.0,3.0,"scb")])
usc = 100*(np.exp(np.abs(np.log(np.sort(f(2/3*M,5/3*th))/[mu,leicht[2]*ms,DEF["c"][3]])).max())-1); print(f"     mit gemischten Definitionen: (2/3, 5/3) mit up, strange, charm auf {usc:.1f} %")
check("darf man die Definition je Quark waehlen, so trifft auch (2/3, 5/3) mit up, strange und charm, auf 1,7 %", round(usc,1) == 1.7)
p, pf = {}, {}
for F,n,n2 in ((F9,400000,60000),(F49,200000,30000),(F529,40000,6000)):
    R_ = [(a,bb) for a in F for bb in F]; z = lambda n: rng.uniform(np.log(mu),np.log(mt),(n,6)); p[len(R_)] = 100*treffer(z(n),R_).mean(); pf[len(R_)] = 100*treffer(z(n2),R_,True).mean()
print("     zufaellige Massensaetze mit einem gleich guten Treffer: " + ", ".join(f"{k} Regeln {p[k]:.2f} %, Definition frei {pf[k]:.1f} %" for k in p))
check("uebliche Angaben: 0,1 % bei 9 Regeln, 0,7 % bei 49, 6 % bei 529", abs(p[9]-.11) < .02 and abs(p[49]-.66) < .05 and abs(p[529]-6) < .4)
check("Definition je Quark frei: 2 %, 9 % und 43 %", abs(pf[9]-2) < .3 and abs(pf[49]-8.8) < .6 and abs(pf[529]-43) < 2)
ln = lambda m, k: abs(np.log(m/(k*M)))
g = ln(mp,3); zz = np.exp(rng.uniform(np.log(1.5*M),np.log(6.5*M),400000)); q = np.min([ln(zz,k) for k in range(1,9)],axis=0) < g
print(f"     ein zufaelliger Wert zwischen 1,5 M und 6,5 M liegt mit {100*q.mean():.1f} % so nah an einem ganzen Vielfachen von M wie das Proton")
check("das sind 2 bis 3 %", .02 < q.mean() < .03)

print("--- 7 Proton und Lambda_QCD")
check("die drei Phasen heben sich auf, gleich wie gross die Phase ist", all(abs(np.cos(x+2*np.pi*np.arange(3)/3).sum()) < 1e-12 for x in rng.uniform(0,7,20)))
P = 3*M
print(f"     3M = {P:.2f} MeV = halbe Summe der Leptonmassen; Proton {ab(P,mp):+.2f} %, Neutron {ab(P,mn):+.2f} %")
check("3M = (m_e + m_mu + m_tau)/2 = 941,55 MeV", np.isclose(P,(me+mmu+mtau)/2) and round(P,2) == 941.55)
check("0,35 % ueber dem Proton", round(ab(P,mp),2) == .35)
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../Dok421_Skripte/pruef_421_massenluecke.py"); G = {"__name__": "pruef_421", "__file__": _p}
with contextlib.redirect_stdout(io.StringIO()):
    try: exec(compile(open(_p, encoding="utf-8").read(), _p, "exec"), G)
    except SystemExit: pass
Lam = lambda x: 1000*G["hinauf"](3*x**.25)[0]; L3 = Lam(xi); v0, dv = mp/338, mp/338*10/338
print(f"     Lambda = {L3:.1f} MeV; 3M/Lambda = {P/L3:.3f}; gemessenes Proton zu Gitterwert 338(10): {v0:.2f} +- {dv:.2f} ({(P/L3-v0)/dv:+.1f} sigma)")
check("Verhaeltnis 2,70 nach der Regel; mit dem Mittel der Gitterrechnungen von 2024 (338 +- 10) sind es 2,78 +- 0,08", round(P/L3,2) == 2.70 and round(v0,2) == 2.78 and round(dv,2) == .08 and abs(P/L3-v0) < dv)
def xi_aus(ziel):
    lo, hi = .5*xi, 2*xi
    for _ in range(50):
        mi = (lo+hi)/2; lo, hi = (mi,hi) if Lam(mi) < ziel else (lo,mi)
    return lo
x0, xm, xp = (xi_aus(P/(v0+k*dv)) for k in (0,1,-1))
print(f"     rueckwaerts gelesen: xi = {1e4*x0:.2f} (+{1e4*(xp-x0):.2f} -{1e4*(x0-xm):.2f}) x 10^-4, gesetzt 1,33")
check("daraus folgt xi auf etwa 7 % genau, vertraeglich mit 4/30000", xm < xi < xp and .05 < (xp-xm)/2/x0 < .09)
mN, dN, t1, d1, LA, dA, t2 = 941.7, 7.6, .1449, .0009, 344.4, 8.7, .1434          # RQCD 2023: Nukleon in MeV, Wurzel t0 in fm; ALPHA 2026: Lambda in MeV, Wurzel t0 in fm
cg = mN*t1/(LA*t2); dc = cg*((dN/mN)**2+(d1/t1)**2+(dA/LA)**2)**.5                 # beide Massen im jeweils eigenen Laengenmass t0, ohne gemessene Protonmasse
print(f"     m_N Wurzel(t0) = {mN*t1/hc:.4f}, Lambda Wurzel(t0) = {LA*t2/hc:.4f}; m_N/Lambda = {cg:.3f} +- {dc:.3f}")
check("Zahl vom Gitter, ohne die gemessene Protonmasse: 2,76 +- 0,08; die 2,70 der Regel liegen innerhalb", round(cg,2) == 2.76 and round(dc,2) == .08 and abs(P/L3-cg) < dc)
check("Masse des Protons ohne die Regel: 964 +- 26 MeV, eine Standardabweichung ueber dem Messwert", round(cg*L3) == 964 and round(dc*L3) == 26 and round((cg*L3-mp)/(dc*L3),1) == 1.0)
v1, d_1 = mp/LA, mp/LA*dA/LA; y0, ym, yp = (xi_aus(P/(v1+k*d_1)) for k in (0,1,-1))
check("mit der gemessenen Protonmasse und der Rechnung von 2026: 2,72 +- 0,07", round(v1,2) == 2.72 and round(d_1,2) == .07 and abs(P/L3-v1) < d_1)
check("rueckwaerts gelesen: xi = (1,30 +- 0,08) 10^-4, vertraeglich mit 1,33", round(1e4*y0,2) == 1.30 and round(1e4*(yp-ym)/2,2) == .08 and ym < xi < yp)
check("Lambda = 349 MeV liegt 1,1 Standardabweichungen ueber dem Mittel von 2024 und 0,5 ueber der Rechnung von 2026", round((L3-338)/10,1) == 1.1 and round((L3-LA)/dA,1) == .5)
check("9 % der Protonmasse sind rund 85 MeV, das Neunfache der 9 MeV von up, up und down (Messwerte)", abs(.09*mp-85) < 1 and round(2*mu+md) == 9 and round(.09*mp/(2*mu+md)) == 9)
check("Delta+(1232) wiegt fast ein Drittel mehr als das Proton, das ist fast das Hundertfache des Abstands der Regel", .30 < 1232/mp-1 < 1/3 and 80 < (1232-mp)/(P-mp) < 100)

print("--- 8 Groesse")
a_, b_ = 3.0, .7; r = np.linspace(.3,4,400001); E = a_/r+b_*r**3; r0 = r[E.argmin()]
check("Gleichgewicht von a/R und b R^3: das Feld traegt ein Viertel des Ganzen", np.isclose(b_*r0**3/E.min(), .25, atol=1e-4))
Rq = lambda m: 4*hc/m
print(f"     4 hbar/(Mc): Proton {Rq(mp):.4f} fm, gemessen 0,8407(6)")
check("das Vierfache des eigenen Torus: 0,841 fm, innerhalb des Fehlers von 0,8407(6) fm", round(Rq(mp),3) == .841 and abs(Rq(mp)-.8407) < .0006)
Rr = Rq((.51099895+105.6583755+1776.93)/2)                                       # mit der Masse aus der Regel statt der gemessenen
check("mit den 941,55 MeV der Regel sind es 0,838 fm, vier Messfehler unter dem gemessenen Wert", round(Rr,3) == .838 and round((.8407-Rr)/.0006) == 4)
riso = np.sqrt(.8407**2-.1155)                                                   # mittlere Lage aller drei Quarks: r_p^2 + r_n^2
vgl = [("Nukleon, alle Quarks",(mp+mn)/2,riso,0), ("Sigma-",1197.449,np.sqrt(.45),.03/2/np.sqrt(.45)), ("Xi-",1321.71,np.sqrt(.37),.02/2/np.sqrt(.37)), ("Omega-",1672.45,np.sqrt(.355),.014/2/np.sqrt(.355))]
for n_,m,x,dx in vgl: print(f"     {n_:21s} {Rq(m):.3f} fm, Vergleich {x:.3f} +- {dx:.3f} ({ab(Rq(m),x):+.0f} %)")
D = [round(ab(Rq(m),x)) for _,m,x,_ in vgl]
check("Abweichungen +9, -2, -2 und -21 %", D == [9,-2,-2,-21])
check("rechnet man 9 % der Masse den Quarkmassen zu (Yang 2018), so waeren es 0,92 fm statt 0,84", round(Rq(.91*mp),2) == .92)

print("--- 9 Up und down")
gr = np.radians(np.linspace(0,60,600001)); kl = np.min([(1+r2*np.cos(gr+2*np.pi*k/3))**2 for k in range(3)],0)*3*M; un = np.degrees(gr[kl < 5]); ep = np.sqrt(5/(3*M))
print(f"     mit dem Grundwert 3M liegt eine Masse unter 5 MeV nur zwischen {un.min():.1f} und {un.max():.1f} Grad; Phase der Leptonen {np.degrees(th):.1f}, der Regel {np.degrees(3*th):.1f} Grad")
check("die Massen aendern sich nicht, wenn die Phase um 120 Grad waechst oder ihr Vorzeichen wechselt",
      all(np.allclose(np.sort(f(1,x)),np.sort(f(1,y))) for x in rng.uniform(0,7,20) for y in (x+2*np.pi/3,-x)))
check("zwischen 0 und 60 Grad ist eine Masse genau bei 15 Grad null", abs(np.degrees(gr[kl.argmin()])-15) < 1e-3 and kl.min() < 1e-6 and (kl[np.abs(np.degrees(gr)-15) > .01] > 1e-5).all())
check("unter 5 MeV nur zwischen 11,0 und 19,3 Grad (Punkt bei 131,0 bis 139,3 Grad), die Regel hat 38,2 Grad", [round(x,1) for x in (un.min(),un.max(),np.degrees(3*th))] == [11.0,19.3,38.2]
      and round(ep,4) == .0729 and [round(np.degrees(np.arccos(-x/r2)),1) for x in (1-ep,1+ep)] == [131.0,139.3])
def andere(x, i): y = x.copy(); y[i] = 4*(x.sum()-x[i])-x[i]; return y            # eine Wurzel durch die zweite Loesung ersetzen
g1_ = g2_ = g3_ = True
for _ in range(3000):
    ph_, G_ = rng.uniform(0,2*np.pi), np.exp(rng.normal()); x = np.sqrt(G_)*(1+r2*np.cos(ph_+2*np.pi*np.arange(3)/3)); N_ = [andere(x,i) for i in range(3)]; s_ = x.sum()
    g1_ &= all(np.isclose(y.sum(),s_*(3-2*r2*np.cos(ph_+2*np.pi*i/3))) and y.sum() > 0 and np.isclose(Q(*y),2/3) for i,y in enumerate(N_)); g2_ &= sum(y.sum() < s_ for y in N_) <= 1
    g3_ &= all(y[i] > 2/3*y.sum() for i,y in enumerate(N_) if y.sum() > s_*(1+1e-9))
check("Schritt 1: die neue Summe ist das (3 - 2 Wurzel2 cos phi_i)-Fache der alten, immer positiv, und die Koide-Gleichung bleibt erfuellt", g1_)
check("Schritt 2: aus jedem Tripel fuehrt hoechstens ein Weg abwaerts", g2_)
check("Schritt 5: nach einem Schritt aufwaerts ist die neue Wurzel groesser als zwei Drittel der neuen Summe", g3_)
x0 = np.sqrt(3*M)*wz; tief = andere(x0,0); pt = np.degrees(np.arccos((tief/tief.mean()-1)/r2)); schr = (2/3*tief.sum())**2
print(f"     unterstes Tripel: {np.round(np.sign(tief)*tief**2)} MeV (Minus: negative Wurzel), Phasen {np.round(pt)} Grad; Schranke {schr:.0f} MeV")
check("Schritt 4: unterstes Tripel 1960, 92 (Wurzel negativ) und 1360 MeV, Phasen 53, 173 und 67 Grad, alle ueber 45", [round(x) for x in tief**2] == [1960,92,1360] and tief[1] < 0 and [round(x) for x in pt] == [53,173,67])
kl_, st = set(), [(tuple(tief),-1,0)]; nz = 0
while st:
    t_, l_, n = st.pop(); nz += 1; kl_ |= {round(x*x,1) for x in t_ if x*x < 5000}
    if n < 10: st += [(tuple(andere(np.array(t_),i)),i,n+1) for i in range(3) if i != l_]
print(f"     {nz} Tripel bis zur zehnten Ersetzung durchsucht: unter 5 GeV nur {sorted(float(x) for x in kl_)} MeV")
check("mit dem Minuszeichen der Regel entsteht nie eine Masse unter 92 MeV, unter 2275 MeV nur 92, 1360 und 1960", round(schr) == 2275 and np.allclose(sorted(kl_),[s,c,tief[0]**2,b],atol=.06))
check("mit den gemessenen Massen hat die Gleichung zu charm und strange (Minus) keine reelle Loesung: m_c/m_s = 13,7, noetig 13,9",
      round(mc/ms,1) == 13.7 and round((2+r3)**2,1) == 13.9 and mc+ms-4*np.sqrt(mc*ms) < 0 < c+s-4*np.sqrt(c*s))
uu = dritte(c,s)[0]**2; dd = dritte(s,uu)[0]**2
print(f"     mit umgedrehtem Vorzeichen: aus (c,s) {uu:.3f} MeV, aus (s,u) {dd:.2f} MeV; gemessen u 2,16(7), d 4,70(7)")
check("die 0,04 MeV fuer up entstehen nur mit umgedrehtem Vorzeichen von strange; gemessen sind 2,16", round(uu,2) == .04 and round(dd,1) == 5.3 and mu/uu > 50)

print("--- 10 Mittel ueber die Farbdrehungen")
g_ = 2*np.pi*np.arange(13)/13; p1, p2 = (x.ravel() for x in np.meshgrid(g_,g_)); PH = np.stack([p1,p2,-p1-p2],1)                          # Eigenwinkel der Farbdrehungen
GEW = np.prod([np.abs(np.exp(1j*PH[:,i])-np.exp(1j*PH[:,j]))**2 for i,j in ((0,1),(0,2),(1,2))],0); GEW = GEW/GEW.sum(); mit = lambda h: (GEW*h).sum()   # genaues Mittel ueber SU(3) (Weyl)
schritt = lambda r, t, k=0: 1+r*np.cos(PH+t+2*np.pi*k/3)                         # Eigenwerte des Schritts x = 1 + (r/2)(u + 1/u), u = e^(it) g, Kopie k
PR = [(r_,t_) for r_ in (.5,1.,r2,1.9,2.7) for t_ in (0.,th,.9,2.4)]; Z1 = np.exp(1j*PH); sp1, sp2 = Z1.sum(1), (Z1**2).sum(1)
eps = np.zeros((3,3,3))
for q in itertools.permutations(range(3)): eps[q] = round(np.linalg.det(np.eye(3)[list(q)]))
A_ = rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
check("det x ist die Staerke, mit der drei farblose Quarks bei gleichem Schritt farblos bleiben", np.isclose(np.einsum("abc,ijk,ai,bj,ck",eps,eps,A_,A_,A_)/6,np.linalg.det(A_)))
check("im Mittel null: Spur g, (Spur g)^2, Spur g^2; im Mittel eins: |Spur g|^2", max(abs(mit(x)) for x in (sp1,sp1**2,sp2)) < 1e-12 and np.isclose(mit(abs(sp1)**2),1))
A1 = lambda r, t: r*np.cos(PH+t)
check("die drei Glieder: 1, -r^2/2 und (r^3/4) cos 3 theta", all(abs(mit(A1(r_,t_).sum(1))) < 1e-12 and np.isclose(mit((A1(r_,t_).sum(1)**2-(A1(r_,t_)**2).sum(1))/2),-r_**2/2)
      and np.isclose(mit(A1(r_,t_).prod(1)),r_**3/4*np.cos(3*t_)) for r_,t_ in PR))
check("Satz 1: das Mittel ist (1 - r^2/2) + (r^3/4) cos 3 theta, 20 Paare (r, theta)", all(abs(mit(schritt(r_,t_).prod(1))-(1-r_**2/2+r_**3/4*np.cos(3*t_))) < 1e-12 for r_,t_ in PR))
Z_ = rng.normal(size=(100000,3,3))+1j*rng.normal(size=(100000,3,3)); q_, d_ = np.linalg.qr(Z_); d_ = np.einsum("nii->ni",d_); q_ = q_*(d_/abs(d_))[:,None,:]
g3 = q_/np.linalg.det(q_)[:,None,None]**(1/3)*w**rng.integers(0,3,len(q_))[:,None,None]; u3 = np.exp(1j*th)*g3; D3 = np.linalg.det(np.eye(3)+r2/2*(u3+np.conj(np.swapaxes(u3,1,2)))).real
print(f"     100000 zufaellige Farbdrehungen bei r = Wurzel 2 und theta = 2/9: {D3.mean():.4f} +- {D3.std()/len(D3)**.5:.4f}, Formel {np.cos(3*th)/r2:.4f}")
check("zufaellige Farbdrehungen bestaetigen die Formel", abs(D3.mean()-np.cos(3*th)/r2) < 4*D3.std()/len(D3)**.5)
ruhe = lambda r: np.mean([mit(schritt(r,t_).prod(1)) for t_ in 2*np.pi*np.arange(8)/8])
check("der ruhende Teil ist genau bei r = Wurzel 2 null", abs(ruhe(r2)) < 1e-12 and all(abs(ruhe(x)) > 1e-3 for x in (1.41,1.42,.5,1.,2.,3.)))
def kopien(ks, r, t): E_ = [schritt(r,t,k) for k in ks]; return mit(sum(E_[0][:,i]*E_[1][:,j]*E_[2][:,l] for i,j,l in itertools.permutations(range(3)))/6)   # jedes Quark auf seiner Kopie
tt = 2*np.pi*np.arange(8)/8; FK = {ks: np.fft.fft([kopien(ks,r2,t_) for t_ in tt])/8 for ks in itertools.product(range(3),repeat=3)}
check("Kopien k1, k2, k3: ruhender Teil 0 (gleich), 1 (zwei gleich), 3/2 (alle verschieden)", all(np.isclose(v_[0].real,{1:0,2:1,3:1.5}[len(set(k))],atol=1e-12) for k,v_ in FK.items()))
check("dazu nur die Welle (r^3/4) cos(3 theta + j 120 Grad), j = k1 + k2 + k3", all(np.isclose(v_[3],r2**3/8*w**sum(k)) and max(abs(v_[i]) for i in (1,2,4)) < 1e-12 for k,v_ in FK.items()))
check("je neun Belegungen mit gleichem j, im Mittel 1 + cos(3 theta + j 120 Grad)/Wurzel 2: halb so stark wie in der Regel",
      all(sum(sum(k)%3 == j for k in FK) == 9 and np.isclose(np.mean([v_[0].real for k,v_ in FK.items() if sum(k)%3 == j]),1) for j in range(3)) and np.isclose(r2**3/4,r2/2))
pts = list(itertools.product(range(3),repeat=2)); ix = {q:i for i,q in enumerate(pts)}; neg = lambda a: ((-a[0])%3,(-a[1])%3)
def op(a, s_):                                                                   # auf den neun Fixpunkten: Verschiebung (0), Farbschritt (1), Kopienschritt (-1)
    O_ = np.zeros((9,9),complex)
    for y in pts: O_[ix[((y[0]+a[0])%3,(y[1]+a[1])%3)],ix[y]] = w**(2*s_*(a[0]*y[1]-a[1]*y[0]))
    return O_
check("jede Verschiebung ist ein Farbschritt mal ein Kopienschritt, und beide vertauschen (Dok. 410)",
      all(np.allclose(op(a,0),op(neg(a),1)@op(neg(a),-1)) for a in pts) and all(np.allclose(op(a,1)@op(y,-1),op(y,-1)@op(a,1)) for a in pts for y in pts))
co = rng.normal(size=9)+1j*rng.normal(size=9); O_ = sum(x*op(a,0) for x,a in zip(co,pts))
check("Satz 2: im Mittel ueber die Farbe bleibt von jeder Vorschrift aus Verschiebungen fuer ein einzelnes Quark nur ein Vielfaches der Eins",
      np.allclose(sum(op(a,1)@O_@op(a,1).conj().T for a in pts)/9,co[0]*np.eye(9)) and abs(g3.mean(0)).max() < 5*3**-.5/len(g3)**.5)
pr_ = lambda A: (np.eye(9)+A+A@A)/3; v0 = pr_(op((0,1),1))@pr_(op((1,0),-1))@np.arange(1,10); v0 = v0/np.linalg.norm(v0); fa = [np.linalg.matrix_power(op((1,0),1),k)@v0 for k in range(3)]
psi = sum(eps[q]*np.einsum("i,j,k->ijk",*[fa[i] for i in q]) for q in itertools.permutations(range(3)))/6**.5
def dreimal(A, r, t): x = np.eye(9)+r/2*(np.exp(1j*t)*A+np.exp(-1j*t)*A.conj().T); return np.vdot(psi,np.einsum("ai,bj,ck,ijk->abc",x,x,x,psi,optimize=True)).real
ei = {r_: {a: np.mean([dreimal(op(a,0),r_,t_) for t_ in 2*np.pi*np.arange(4)/4])-1 for a in pts} for r_ in (.5,r2,2.5)}
check("mittelt man die neun Verschiebungen selbst, so traegt die ruhende +3r^2/2 bei, zwei je -3r^2/4, sechs nichts; es bleibt fuer jedes r die 1",
      all(np.allclose(sorted(x/r_**2 for x in e_.values()),[-.75]*2+[0]*6+[1.5]) and abs(sum(e_.values())) < 1e-10 for r_,e_ in ei.items()))
X3, Z3 = np.roll(np.eye(3),1,0).astype(complex), np.diag([1,w,w*w]); mpw = np.linalg.matrix_power
check("Satz 3: Verschiebung X und Ort Z erzeugen alle 3x3-Matrizen; was mit beiden vertauscht, ist auf den drei Kopien gleich",
      np.linalg.matrix_rank(np.array([(mpw(X3,i)@mpw(Z3,j)).ravel() for i in range(3) for j in range(3)])) == 9
      and np.linalg.matrix_rank(np.vstack([np.kron(np.eye(3),B)-np.kron(B.T,np.eye(3)) for B in (X3,Z3)])) == 8)

print("--- 11 Gemeinsame Energie")
cs, bc = 11.761, 4.580; ge = np.array([ms*cs*bc,ms,ms*cs]); reg = np.array([b,s,c])                                       # PDG 2026: m_c/m_s = 11,761(47) (90 %), m_b/m_c = 4,580(7)
print(f"     alle bei 2 GeV: strange {ge[1]:.1f}, charm {ge[2]:.0f}, bottom {ge[0]:.0f} MeV; Regel dagegen {ab(s,ge[1]):+.1f}, {ab(c,ge[2]):+.0f}, {ab(b,ge[0]):+.0f} %")
check("bei 2 GeV: charm 1093 und bottom 5004 MeV; die Regel liegt um +24 und -16 % daneben", [round(x) for x in ge[[2,0]]] == [1093,5004] and [round(ab(x,y)) for x,y in zip(reg[[2,0]],ge[[2,0]])] == [24,-16])
T0 = tripel(ge[1],ge[2],ge[0]); Q0 = Q(*T0[0]); frei = 100*(np.exp(np.ptp(np.log(reg/ge))/2)-1)
print(f"     Koide-Groesse {Q0:.4f}, r = {T0[4]:.3f}, Grundwert {T0[3]/M:.2f} M, Phase {T0[5]/th:.2f} x 2/9; mit frei gewaehltem Grundwert bestenfalls +-{frei:.0f} %")
check("Koide-Groesse 0,698 statt 2/3, r = 1,48 statt Wurzel 2", round(Q0,3) == .698 and round(T0[4],2) == 1.48 and np.isclose(np.sqrt(6*Q0-2),T0[4]))
check("auch mit frei gewaehltem Grundwert liegt immer mindestens eine Masse 22 % daneben", round(frei) == 22)
check("ein gemeinsamer Faktor aendert weder Q noch r noch die Phase", all(np.allclose([Q(*y[0]),y[4],y[5]],[Q0,T0[4],T0[5]]) for y in (tripel(*(x*ge[[1,2,0]])) for x in rng.uniform(.1,10,20))))
z3, z4, z5 = 1.2020569, 1.0823232, 1.0369278
be_ = lambda n: ((11-2*n/3)/4,(102-38*n/3)/16,(2857/2-5033*n/18+325*n*n/54)/64,(149753/6+3564*z3-(1078361/162+6508*z3/27)*n+(50065/162+6472*z3/81)*n*n+1093*n**3/729)/256)
ga_ = lambda n: (1,(202/3-20*n/9)/16,(1249-(2216/27+160*z3/3)*n-140*n*n/81)/64,(4603055/162+135680*z3/27-8800*z5+(-91723/27-34192*z3/9+880*z4+18400*z5/9)*n+(5242/243+800*z3/9-160*z4/3)*n*n+(-332/243+64*z3/27)*n**3)/256)
def lauf(a, m1, m2, n, N=300):                                                   # Lauf der starken Kraft, vier Schleifen: a = alpha_s/pi bei m2 und Faktor der Massen von m1 (GeV) nach m2
    B_, C_ = be_(n), ga_(n); h = 2*np.log(m2/m1)/N; l_ = 0.; F_ = lambda a: (-a*a*np.polyval(B_[::-1],a),-a*np.polyval(C_[::-1],a))
    for _ in range(N):
        k1, q1_ = F_(a); k2, q2_ = F_(a+h*k1/2); k3, q3_ = F_(a+h*k2/2); k4, q4_ = F_(a+h*k3); a += h*(k1+2*k2+2*k3+k4)/6; l_ += h*(q1_+2*q2_+2*q3_+q4_)/6
    return a, np.exp(l_)
MZ, gb, gc = 91.188, mb/1e3, mc/1e3; ab5 = lauf(.1180/np.pi,MZ,gb,5)[0]; ab4 = ab5*(1+11/72*ab5**2); ac4 = lauf(ab4,gb,gc,4)[0]; ac3 = ac4*(1+11/72*ac4**2); zb = 1+89/432*ab5**2; a2_ = lauf(ab4,gb,2.,4)[0]
def bei(m):                                                                      # Massen von s, c, b und t (laufend 162,5 GeV) in MeV bei der gemeinsamen Energie m
    k = lauf(ab5,gb,m,5)[1]; return ms*lauf(a2_,2.,gb,4)[1]/zb*k, mc*lauf(ac4,gc,gb,4)[1]/zb*k, mb*k, 162500*k/lauf(ab5,gb,162.5,5)[1]
E4 = [bei(m) for m in (5.,20.,MZ,160.)]; Qa = np.array([[Q(-x[0]**.5,x[1]**.5,x[2]**.5),Q((md/ms*x[0])**.5,x[0]**.5,x[2]**.5),Q((mu/ms*x[0])**.5,x[1]**.5,x[3]**.5)] for x in E4])
print("     mit dem Lauf der starken Kraft gerechnet, 5 bis 160 GeV: Q(s,c,b) = %.4f, Q(d,s,b) = %.3f, Q(u,c,t) = %.3f, c/s = %.2f, b/c = %.2f"%(*Qa[0],E4[0][1]/E4[0][0],E4[0][2]/E4[0][1]))
check("die Koide-Groesse haengt bei gemeinsamer Energie nicht von ihr ab und ist fuer s, c, b wieder 0,698", np.ptp(Qa,0).max() < 1e-9 and abs(Qa[0,0]-.698) < .001)
check("Quarks gleicher Ladung bei gemeinsamer Energie: 0,75 und 0,89", round(Qa[0,1],2) == .75 and round(Qa[0,2],2) == .89 and round(Q((md/ms)**.5,1,(cs*bc)**.5),2) == .75)
pol = lambda m, a, n: m*(1+4/3*a+(13.4434-1.0414*n)*a*a); nach = [pol(mc,ac4,3),pol(mb,ab5,4),mc*lauf(ac4,gc,3.,4)[1],mb*lauf(ab5,gb,3.,5)[1],ms*leicht[1]]
eins = ms*lauf(a2_,2.,gc,4)[1]*(1+89/432*ac4**2)*lauf(ac3,gc,1.,3)[1]; print("     Umrechnungen aus Teil 6: Pol %.0f und %.0f, bei 3 GeV %.0f und %.0f, strange bei 1 GeV %.0f MeV"%(*nach[:4],eins))
check("die Umrechnungen in Teil 6 stimmen: Pol und 3 GeV auf 0,5 %, 1 GeV (dort ist die Kraft gross) auf 2 %", np.allclose(nach[:4],[DEF["c"][1],DEF["b"][1],DEF["c"][4],DEF["b"][4]],rtol=.005) and abs(eins/nach[4]-1) < .02)

print("--- 12 Vom Proton zum Atomkern")
check("Reichweite hbar/(m_pi c) = 1,4 fm, gleich dem Halbmesser des eigenen Torus des Pions", round(hc/mpi,1) == 1.4)
check("rho und omega: 0,25 fm", all(round(hc/m,2) == .25 for m in (775.3,782.7)))
uM, mHu, mnu = 931.494102, 1.00782503, 1.00866492                                # gemessene Atommassen in u
Bn = {k: (Z_*mHu+(A_-Z_)*mnu-m)*uM/A_ for k,Z_,A_,m in (("C12",6,12,12.),("Fe56",26,56,55.934936),("Pb208",82,208,207.976652),("U238",92,238,238.050788))}
print("     Bindung je Nukleon: "+", ".join(f"{k} {x:.2f} MeV" for k,x in Bn.items()))
check("Bindung rund 8 MeV je Nukleon", all(7.5 < x < 8.9 for x in Bn.values()))
check("das ist weniger als ein Hundertstel der Masse des Nukleons", max(Bn.values())/mp < .01)
check("mittlerer Abstand bei 0,16 Nukleonen je fm^3: knapp 2 fm", 1.8 < .16**(-1/3) < 2)

print(f"\nErgebnis: {n_ok}/{n_all}")
sys.exit(0 if n_ok == n_all else 1)
