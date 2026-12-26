#!/usr/bin/env python3
"""Pruefskript zu Dok. 422: Vom Quark zum Proton (und zum Abschnitt "Wie die Quarks zusammenpassen" in Dok. 319).
1 Umlauf und Farbe, eigener Torus, 2 Leptonformel, 3 Regel (Grundwert und Phase dreifach) und die Massen von s, c, b,
4 Top und Vorfaktoren, 5 gemessenes Tripel, 6 Zufallsprobe, 7 Proton und Lambda_QCD, 8 Groesse, 9 Fortsetzung zu u und d.
Benoetigt nur numpy. Messwerte und Gitterwerte (PDG 2024, FLAG 2024, Yang 2018, Shanahan 2014, Alexandrou 2010)
dienen dem Vergleich. Lambda_QCD kommt aus dem Pruefskript zu Dok. 421. Laufzeit etwa eine Minute."""
import contextlib, io, itertools, os, sys
import numpy as np
n_ok = n_all = 0
def check(name, ok):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok)
    print(("OK   " if ok else "FEHL ") + name)
xi, v, hc = 4/30000, 246220.0, 197.3269804                                       # v in MeV, hc in MeV fm
me, mmu, mtau = 0.51099895069, 105.6583755, 1776.93                              # PDG 2024, MeV
mu, md, ms, mc, mb, mt = 2.16, 4.70, 93.5, 1273.0, 4183.0, 172570.0
sig = dict(s=0.8, c=4.6, b=7.0, t=290.0)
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
f = lambda M, th: M*(1+r2*np.cos(th+2*np.pi*np.arange(3)/3))**2                  # Reihenfolge: tau, e, mu  bzw.  b, s, c
M = (me+mmu+mtau)/6; th = 2/9; L = f(M, th)
print(f"     M = {M:.3f} MeV; aus 2/9 und Wurzel 2: tau {L[0]:.2f}, e {L[1]:.5f}, mu {L[2]:.4f}")
check("die Formel gibt e, mu und tau auf 0,01 %", np.allclose(L, [mtau,me,mmu], rtol=1e-4))
check("die Summe der drei Massen ist 6 M, fuer jede Phase", all(np.isclose(f(1,x).sum(),6) for x in rng.uniform(0,7,20)))

print("--- 3 Regel: Grundwert und Phase dreifach")
b, s, c = f(3*M, 3*th); ab = lambda x, y: 100*(x/y-1)
print(f"     3M = {3*M:.2f} MeV, Phase 2/3: s {s:.2f} ({ab(s,ms):+.1f} %), c {c:.1f} ({ab(c,mc):+.1f} %), b {b:.1f} ({ab(b,mb):+.2f} %)")
print(f"     in Standardabweichungen: s {(s-ms)/sig['s']:+.1f}, c {(c-mc)/sig['c']:+.1f}, b {(b-mb)/sig['b']:+.1f}")
check("strange 92,3 MeV (-1,3 %)", round(s,1) == 92.3 and round(ab(s,ms),1) == -1.3)
check("charm 1,36 GeV (+6,8 %)", round(c/1000,2) == 1.36 and round(ab(c,mc),1) == 6.8)
check("bottom 4,20 GeV (+0,3 %)", round(b/1000,2) == 4.20 and round(ab(b,mb),1) == .3)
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
check("die schwere Loesung ist 173,3 GeV, +0,4 % gegen 172,57 GeV", round(t/1000,1) == 173.3 and round(ab(t,mt),1) == .4)
check("gegen die laufende Masse 162,5 GeV sind es +6,6 %", round(ab(t,162500),1) == 6.6)
g1, g2 = dritte(mc,mb); l1, l2 = dritte(2*xi**(2/3)*v, 1.5*xi**.5*v)
print(f"     mit den gemessenen Massen von c und b: Top {g2**2/1000:.1f} GeV ({ab(g2**2,mt):+.1f} %), strange {g1**2:.1f} MeV")
print(f"     mit den Vorfaktoren 2 und 3/2 der Leiter: Top {l2**2/1000:.1f} GeV ({ab(l2**2,mt):+.1f} %), strange {l1**2:.1f} MeV ({ab(l1**2,ms):+.0f} %)")
check("gemessene Massen von c und b: 168,6 GeV, -2,3 %", round(g2**2/1000,1) == 168.6 and round(ab(g2**2,mt),1) == -2.3)
check("Leiter (Dok. 006): 171,3 GeV (-0,8 %) und 85 MeV (-9 %), die Wurzel zu strange negativ", round(l2**2/1000,1) == 171.3 and round(l1**2) == 85 and l1 < 0 and round(ab(l1**2,ms)) == -9)
R = dict(s=s/(v*xi), c=c/(v*xi**(2/3)), b=b/(v*xi**.5), t=t/(v*xi**(-1/3))); alt = dict(s=26/9, c=2, b=3/2, t=1/28)
print("     Vorfaktoren: " + ", ".join(f"{k} {R[k]:.4f} statt {alt[k]:.4f} ({ab(R[k],alt[k]):+.1f} %)" for k in R))
check("die Vorfaktoren aus Dok. 006 (26/9, 2, 3/2, 1/28) folgen auf 6 %, ohne charm auf 3 %",
      all(abs(ab(R[k],alt[k])) < 6 for k in R) and all(abs(ab(R[k],alt[k])) < 3 for k in "sbt"))

print("--- 5 Das gemessene Tripel")
wq = np.array([np.sqrt(mb), -np.sqrt(ms), np.sqrt(mc)]); a0 = wq.mean(); a1 = (wq*np.exp(-2j*np.pi*np.arange(3)/3)).mean()*2
Mq, amp, ph = a0**2, abs(a1)/a0, np.angle(a1); Q = lambda *m: sum(x*x for x in m)/sum(m)**2
print(f"     Grundwert {Mq:.1f} MeV = {Mq/M:.2f} M, Phase {ph:.4f} = {ph/th:.2f} x 2/9, Amplitude {amp:.4f} (Wurzel 2 = {r2:.4f}), Q = {Q(*wq):.4f}")
check("Probe: aus Grundwert, Amplitude und Phase kommen die drei Massen zurueck", np.allclose(a0*(1+amp*np.cos(ph+2*np.pi*np.arange(3)/3)), wq))
check("gemessen sind das 2,91-Fache des Grundwerts und das 2,92-Fache der Phase", round(Mq/M,2) == 2.91 and round(ph/th,2) == 2.92)
check("Amplitude auf 1,2 % bei Wurzel 2", round(ab(amp,r2),1) == 1.2)
q1, q2 = Q(*np.sqrt([md,ms,mb])), Q(*np.sqrt([mu,mc,mt]))
check(f"Tripel gleicher Ladung liegen fern von 2/3: Q = {q1:.2f} (d,s,b) und {q2:.2f} (u,c,t)", round(q1,2) == .73 and round(q2,2) == .85)

print("--- 6 Zufallsprobe")
tol = max(abs(np.log(np.array([b,s,c])/np.array([mb,ms,mc])))); tri = np.array(list(itertools.combinations(range(6),3)))
def treffer(lm, regeln):                                                         # Anteil der Massensaetze, in denen eine Regel ein Tripel so gut trifft wie hier
    T = np.sort(lm,axis=1)[:,tri]; hit = np.zeros(len(lm),bool)
    for a,bb in regeln:
        P = np.sort(np.log(f(a*M,bb*th)+1e-300)); hit |= (np.abs(T-P).max(-1) < tol).any(1)
    return hit
F9, F49 = [1,2,3], [1/3,1/2,2/3,1,3/2,2,3]; F529 = sorted({p/q for p in range(1,7) for q in range(1,7)})
lm = np.log(np.array([[mu,md,ms,mc,mb,mt]]))
tr = [(a,bb,"".join("udscbt"[i] for i in k)) for a in F529 for bb in F529 for k in tri
      if np.abs(lm[0][k]-np.sort(np.log(f(a*M,bb*th)+1e-300))).max() < tol*(1+1e-9)]
print(f"     Guete: groesste Abweichung {100*(np.exp(tol)-1):.1f} %; {len(F529)**2} Regeln x 20 Tripel; Treffer: {tr}")
check("unter 529 einfachen Regeln und 20 Tripeln trifft nur (3, 3) mit strange, charm, bottom so gut", tr == [(3.0,3.0,"scb")])
p = {}
for F,n in ((F9,400000),(F49,200000),(F529,40000)):
    z = rng.uniform(np.log(mu),np.log(mt),(n,6)); p[len(F)**2] = treffer(z,[(a,bb) for a in F for bb in F]).mean()
print("     zufaellige Massensaetze mit einem gleich guten Treffer: " + ", ".join(f"{k} Regeln {100*x:.2f} %" for k,x in p.items()))
check("bei 9 Regeln unter 0,2 %, bei 49 unter 1 %, bei 529 unter 10 %", p[9] < .002 and p[49] < .01 and p[529] < .1)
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
check("Verhaeltnis 2,70 gegen 2,78 +- 0,08", round(P/L3,2) == 2.70 and round(v0,2) == 2.78 and round(dv,2) == .08 and abs(P/L3-v0) < dv)
def xi_aus(ziel):
    lo, hi = .5*xi, 2*xi
    for _ in range(50):
        mi = (lo+hi)/2; lo, hi = (mi,hi) if Lam(mi) < ziel else (lo,mi)
    return lo
x0, xm, xp = (xi_aus(P/(v0+k*dv)) for k in (0,1,-1))
print(f"     rueckwaerts gelesen: xi = {1e4*x0:.2f} (+{1e4*(xp-x0):.2f} -{1e4*(x0-xm):.2f}) x 10^-4, gesetzt 1,33")
check("daraus folgt xi auf etwa 7 % genau, vertraeglich mit 4/30000", xm < xi < xp and .05 < (xp-xm)/2/x0 < .09)

print("--- 8 Groesse")
a_, b_ = 3.0, .7; r = np.linspace(.3,4,400001); E = a_/r+b_*r**3; r0 = r[E.argmin()]
check("Gleichgewicht von a/R und b R^3: das Feld traegt ein Viertel des Ganzen", np.isclose(b_*r0**3/E.min(), .25, atol=1e-4))
Rq = lambda m: 4*hc/m
print(f"     4 hbar/(Mc): Proton {Rq(mp):.4f} fm, gemessen 0,8409(4)")
check("das Vierfache des eigenen Torus: 0,841 fm", round(Rq(mp),3) == .841 and abs(Rq(mp)-.8409) < .0004*1.1)
riso = np.sqrt(.8409**2-.1155)                                                   # mittlere Lage aller drei Quarks: r_p^2 + r_n^2
vgl = [("Nukleon, alle Quarks",(mp+mn)/2,riso,0), ("Sigma-",1197.449,np.sqrt(.45),.03/2/np.sqrt(.45)), ("Xi-",1321.71,np.sqrt(.37),.02/2/np.sqrt(.37)), ("Omega-",1672.45,np.sqrt(.355),.014/2/np.sqrt(.355))]
for n_,m,x,dx in vgl: print(f"     {n_:21s} {Rq(m):.3f} fm, Vergleich {x:.3f} +- {dx:.3f} ({ab(Rq(m),x):+.0f} %)")
D = [round(ab(Rq(m),x)) for _,m,x,_ in vgl]
check("Abweichungen +9, -2, -2 und -21 %", D == [9,-2,-2,-21])
check("rechnet man 9 % der Masse den Quarkmassen zu (Yang 2018), so waeren es 0,92 fm statt 0,84", round(Rq(.91*mp),2) == .92)

print("--- 9 Fortsetzung zu u und d")
uu = dritte(c,s)[0]**2; dd = dritte(s,uu)[0]**2
print(f"     dieselbe Gleichung weiter: aus (c,s) {uu:.3f} MeV, aus (s,u) {dd:.2f} MeV; gemessen u 2,16(7), d 4,70(7)")
check("up kommt nicht heraus (0,04 statt 2,16 MeV), down nur ungefaehr (5,3 statt 4,70 MeV)", round(uu,2) == .04 and round(dd,1) == 5.3)

print(f"\nErgebnis: {n_ok}/{n_all}")
sys.exit(0 if n_ok == n_all else 1)
