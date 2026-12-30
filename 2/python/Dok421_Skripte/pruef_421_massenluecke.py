#!/usr/bin/env python3
"""Pruefskript zu Dok. 421: Die Massenluecke der starken Kraft.
1 Phasen der acht Gluonen von Fixpunkt zu Fixpunkt (Satz A), 2 Ausrollen der vierten Richtung,
3 Luecke auf einem endlichen Gitter (Beispiel mit drei Phasen), 4 Lauf der starken Kopplung und Lambda,
5 Groesse der Luecke und die uebrigen Zahlen im Text, 6 eigener Torus (Dok. 182),
7 was das System zusammenhaelt: Bewegung und Feld, Lichtgeschwindigkeit, Schwerkraft, schaerfere Lueckenfrage, Wege, die nicht tragen.
Benoetigt nur numpy. Messwerte und Gitterwerte (PDG, FLAG 2024, Athenodorou/Teper 2020) dienen dem Vergleich."""
import itertools, sys
import numpy as np
n_ok = n_all = 0
def check(name, ok):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok)
    print(("OK   " if ok else "FEHL ") + name)
w = np.exp(2j*np.pi/3); xi = 4/30000

print("--- 1 Phasen von Fixpunkt zu Fixpunkt")
# Bausteine wie in Dok. 410: Quaternionen, A = Rechtsmultiplikation mit q der Ordnung 3
def qm(a, b):
    a0,a1,a2,a3 = a; b0,b1,b2,b3 = b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
q = np.array([-1,-1,-1,-1])/2; E4 = np.eye(4)
A = np.array([qm(e, q) for e in E4]).T
roots = [np.array(v) for v in itertools.product((-1,0,1), repeat=4) if sum(x*x for x in v) == 2]
key = lambda v: tuple(np.rint(np.asarray(v)).astype(int))
B4 = np.array([[1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[0,0,1,1]]).T.astype(float)      # Basis von D4
MB = (E4-A)@B4; inv = np.linalg.inv(MB)                                         # (1-A)D4
def cong(a, b=0):
    c = inv@(np.asarray(a,float)-np.asarray(b)); return np.allclose(c, np.rint(c), atol=1e-8)
orb = []
for r in roots:
    if not any(key(r) in o for o in orb): orb.append({key(r), key(A@r), key(A@A@r)})
rep = [np.array(sorted(o)[0]) for o in orb]
check("neun Klassen; acht Wurzelbahnen fuellen die acht Klassen ungleich null",
      round(abs(np.linalg.det(E4-A))) == 9 and len(orb) == 8 and not any(cong(r) for r in rep)
      and not any(cong(a,b) for a,b in itertools.combinations(rep,2)))
e1 = rep[0]; e2 = next(r for r in rep if not cong(r,e1) and not cong(r,-e1))
co = [next((m,n) for m in range(3) for n in range(3) if cong(r, m*e1+n*e2)) for r in rep]
X = np.roll(np.eye(3), 1, axis=0).astype(complex); Z = np.diag([1,w,w**2])
wm = lambda m,n: np.linalg.matrix_power(X,m)@np.linalg.matrix_power(Z,n)
W = [wm(*c) for c in co]
P = 2*np.pi*np.linalg.inv(MB).T                                                  # Schritte zwischen den Fixpunkten
D = 2*np.pi*np.linalg.inv(B4).T; Q = np.linalg.inv(D)                            # Perioden des Traegers
check("jeder dieser Schritte fuehrt von Fixpunkt zu Fixpunkt von A", all(
      np.allclose(Q@((E4-A)@P[:,i]), np.rint(Q@((E4-A)@P[:,i])), atol=1e-8) for i in range(4)))
ph = lambda x,k: np.exp(1j*np.asarray(k)@x)
def impl(x):
    for m,n in itertools.product(range(3), repeat=2):
        U = wm(m,n)
        if all(np.allclose(U@W[i]@U.conj().T, ph(x,rep[i])*W[i], atol=1e-7) for i in range(8)): return (m,n)
fix = {}
for c in itertools.product(range(3), repeat=4):
    g = P@np.array(c,float); fix.setdefault(impl(g), g)
check("neun Verschiebungen wirken auf die Gluonen als Farbdrehung U W U^+ = Phase W", len(fix) == 9 and None not in fix)
ks = [np.trace(wm(*a)@wm(*b)@wm(*a).conj().T@wm(*b).conj().T)/3 for a in fix for b in fix]
check("zwei solche Drehungen vertauschen bis auf 1, w, w^2 (Bedingung von 't Hooft)",
      all(abs(k**3-1) < 1e-9 for k in ks) and any(abs(k-1) > 1e-6 for k in ks))
check("jedes Gluon bekommt bei einem Schritt eine Phase ungleich 1: kein ueberall gleiches Gluonfeld",
      all(any(abs(ph(g,r)-1) > 1e-6 for g in fix.values()) for r in rep))
vec = [np.array(v) for v in itertools.product(range(-4,5), repeat=4) if sum(v)%2 == 0 and sum(x*x for x in v) <= 12]
cl = {key(v): (-1 if cong(v) else next(i for i,r in enumerate(rep) if cong(v,r))) for v in vec}
check("Wellen mit der Phase der Farbe a sind genau die Gittervektoren der Klasse a", all(
      all(abs(ph(g,v)-(1 if cl[key(v)] < 0 else ph(g,rep[cl[key(v)]]))) < 1e-7 for g in fix.values()) for v in vec))
kmin = lambda i: min(int(v@v) for v in vec if cl[key(v)] == i and (i >= 0 or v@v > 0))
check("je Gluon genau drei laengste Wellen (k^2=2): die drei Wurzeln seiner Bahn", all(kmin(i) == 2 and
      {key(v) for v in vec if cl[key(v)] == i and v@v == 2} == orb[i] for i in range(8)))
check("farblos: ueberall gleiches Feld erlaubt, laengste Welle k^2=6, also Faktor sqrt 3 in der Laenge",
      cl[(0,0,0,0)] == -1 and kmin(-1) == 6 and np.isclose(np.sqrt(6/2), np.sqrt(3)))
s3 = np.diag([1,-1]); some = vec[:40]
check("Drehung am Spinorindex vertauscht mit jeder Verschiebung: Photon ohne Phase", all(np.allclose(
      np.kron(np.diag([ph(g,v) for v in some]), np.eye(2))@np.kron(np.eye(40), s3),
      np.kron(np.eye(40), s3)@np.kron(np.diag([ph(g,v) for v in some]), np.eye(2))) for g in fix.values()))

print("--- 2 Ausrollen der vierten Richtung")
o3 = [np.array(v,float) for v in itertools.product((-.5,.5), repeat=4) if v[0] == -.5]
Bs = [B for B in (np.array([qm(u,e) for e in E4]).T for u in o3) if np.allclose((A@B)[:,0], E4[:,0])]
check("genau ein Partner B; A B haelt die Massenrichtung fest und vertauscht die drei anderen zyklisch",
      len(Bs) == 1 and np.allclose((A@Bs[0])[1:,1:], np.roll(np.eye(3), 1, axis=1)))
isfix = lambda M,x: np.allclose(Q@(M@x-x), np.rint(Q@(M@x-x)), atol=1e-7)
gem = {l for l,g in fix.items() if isfix(Bs[0], g)}
def raum(ax):                                                                    # Fixpunkte, die ohne Schritt laengs ax erreichbar sind
    return {impl(P@np.array(c,float)) for c in itertools.product(range(-2,3), repeat=4) if abs((P@np.array(c,float))[ax]) < 1e-9}
check("im Raum erreichbar sind drei Fixpunkte: die gemeinsamen von A und B", raum(0) == gem and len(gem) == 3)
def ohne(ax): return {i for i in range(8) if all(abs(ph(fix[l],rep[i])-1) < 1e-7 for l in raum(ax))}
check("sechs Gluonen behalten im Raum ihre Phase, zwei verlieren sie", len(ohne(0)) == 2)
check("es sind die beiden, deren drei Wurzeln ganz im Raum liegen", ohne(0) == {i for i in range(8) if all(v[0] == 0 for v in orb[i])})
i,j = sorted(ohne(0)); check("diese beiden vertauschen miteinander", np.allclose(W[i]@W[j], W[j]@W[i]))
check("dasselbe fuer jede der vier Achsen", all(len(raum(a)) == 3 and ohne(a) == {i for i in range(8) if all(v[a] == 0 for v in orb[i])} for a in range(4)))

print("--- 3 Endliches Gitter: ein Beispiel mit drei Phasen auf 2 x 2 Plaetzen")
S = [(x,y) for x in range(2) for y in range(2)]; ln = {(s,d): 2*k+d for k,s in enumerate(S) for d in (0,1)}
stp = lambda s,d: ((s[0]+(d==0))%2, (s[1]+(d==1))%2)
idx = np.indices((3,)*8)
theta = [idx[ln[(s,0)]]+idx[ln[(stp(s,0),1)]]-idx[ln[(stp(s,1),0)]]-idx[ln[(s,1)]] for s in S]
cosp = sum(np.cos(2*np.pi*t/3) for t in theta)
lab = -np.ones((3,)*8, int); reps_ = []
for st in itertools.product(range(3), repeat=8):                                 # Bahnen unter oertlichen Farbdrehungen
    if lab[st] >= 0: continue
    for g in itertools.product(range(3), repeat=4):
        t = list(st)
        for k,s in enumerate(S):
            for d in (0,1):
                t[ln[(s,d)]] = (t[ln[(s,d)]]+g[k])%3; z = stp(s,d); t[ln[(s,d)]] = (t[ln[(s,d)]]-g[S.index(z)])%3
        lab[tuple(t)] = len(reps_)
    reps_.append(st)
nb = len(reps_); size = np.bincount(lab.ravel(), minlength=nb)
def stufen(beta):
    k1 = np.array([[np.exp(beta*np.cos(2*np.pi*(a-b)/3)) for b in range(3)] for a in range(3)])
    V = np.exp(beta*cosp/2); T = np.zeros((nb,nb))
    for b in range(nb):
        v = V*(lab == b)/np.sqrt(size[b])
        for ax in range(8): v = np.moveaxis(np.tensordot(k1, v, axes=(1,ax)), 0, ax)
        T[:,b] = np.bincount(lab.ravel(), weights=(V*v).ravel(), minlength=nb)/np.sqrt(size)
    return T, np.sort(np.linalg.eigvalsh((T+T.T)/2))[::-1]
gaps = []
for beta in (.3,.8,1.5,2.5):
    T,ev = stufen(beta); gaps.append(np.log(ev[0]/ev[1])); pos = T.min() > 0 and np.allclose(T, T.T)
    print(f"     beta={beta}: Abstand der beiden tiefsten Stufen {gaps[-1]:.4g}")
    if not pos: break
check("lauter positive Eintraege, ein tiefster Zustand, Abstand groesser null bei jeder Kopplung", pos and min(gaps) > 1e-9 and len(gaps) == 4)
check("groesser null heisst nicht gross: bei schwacher Kopplung schrumpft der Abstand", gaps[-1] < gaps[0]/100)

print("--- 4 Lauf der starken Kopplung")
z3,z4,z5 = 1.2020569031595942,1.0823232337111382,1.0369277551433699
def betas(nf):                                                                   # a=alpha_s/pi, da/dln mu^2 = -a^2(b0+b1 a+...), fuenf Schleifen
    return np.array([(11-2*nf/3)/4, (102-38*nf/3)/16, (2857/2-5033*nf/18+325*nf**2/54)/64,
      (149753/6+3564*z3-(1078361/162+6508*z3/27)*nf+(50065/162+6472*z3/81)*nf**2+1093*nf**3/729)/256,
      (8157455/16+621885*z3/2-88209*z4/2-288090*z5+nf*(-336460813/1944-4811164*z3/81+33935*z4/6+1358995*z5/27)
       +nf**2*(25960913/1944+698531*z3/81-10526*z4/9-381760*z5/81)+nf**3*(-630559/5832-48722*z3/243+1618*z4/27+460*z5/9)
       +nf**4*(1205/2916-152*z3/81))/1024])
gx,gw = np.polynomial.legendre.leggauss(200)
def Lam(al, mu, nf):                                                             # Lambda_MSbar
    a = al/np.pi; b = betas(nf); r = b/b[0]; x = (gx+1)/2*a; po = sum(r[k]*x**k for k in range(5))
    return mu*np.exp(-0.5*(1/a+r[1]*np.log(b[0]*a)-np.sum(gw*a/2*((1/po-1)/x**2+r[1]/x)))/b[0])
def lauf(al, m1, m2, nf, N=3000):
    b = betas(nf); f = lambda a: -a*a*sum(b[k]*a**k for k in range(5)); a = al/np.pi; h = np.log(m2**2/m1**2)/N
    for _ in range(N):
        k1=f(a); k2=f(a+h*k1/2); k3=f(a+h*k2/2); k4=f(a+h*k3); a += h*(k1+2*k2+2*k3+k4)/6
    return a*np.pi
def ab(al, nl): a = al/np.pi; return al*(1+11/72*a**2+(564731/124416-82043/27648*z3-2633/31104*nl)*a**3)
def auf(al, nl):
    x = al
    for _ in range(60): x = al*x/ab(x,nl)
    return x
mtau,mc,mb,MZ = 1.77693,1.273,4.183,91.1880
def hinauf(al, mu=mtau):
    a4 = auf(lauf(al,mu,mc,3),3); a5 = auf(lauf(a4,mc,mb,4),4)
    return Lam(al,mu,3), lauf(a5,mb,MZ,5)
def hinunter(aZ):
    a4 = ab(lauf(aZ,MZ,mb,5),4); a3 = ab(lauf(a4,mb,mc,4),3)
    return Lam(a3,mc,3), Lam(a4,mb,4), Lam(aZ,MZ,5)
num = lambda n: 524.56-181.8*n+17.16*n**2-.22586*n**3-.0017993*n**4
check("fuenfte Schleife wie veroeffentlicht (Baikov, Chetyrkin, Kuehn)", all(abs(betas(n)[4]-num(n)) < .1 for n in (3,4,5)))
L = [1000*x for x in hinunter(0.1183)]; print("     Kontrolle: alpha_s(M_Z)=0,1183 gibt Lambda(3,4,5) =", np.round(L,1), "MeV; FLAG 338, 295, 213")
check("Kontrolle am FLAG-Mittel: Lambda fuer 3, 4 und 5 Quarksorten auf 3 MeV", all(abs(a-b) < 3 for a,b in zip(L,(338,295,213))))
al = 3*xi**.25; L3,aZ = hinauf(al)
print(f"     alpha_s(m_tau)={al:.4f}  Lambda(3)={1000*L3:.1f} MeV  alpha_s(M_Z)={aZ:.4f}")
check("alpha_s(m_tau) = 3 xi^(1/4) = 0,3224", round(al,4) == .3224)
check("Lambda = 349 MeV, 1,1 Standardabweichungen ueber 338 +- 10", round(1000*L3) == 349 and round((1000*L3-338)/10,1) == 1.1)
L5 = hinunter(aZ)[2]
check("Lambda fuer fuenf Quarksorten = 222 MeV, 1,1 Standardabweichungen ueber 213 +- 8 (Dok. 318, 372)", round(1000*L5) == 222 and round((1000*L5-213)/8,1) == 1.1)
check("alpha_s(M_Z) = 0,1191 gegen 0,1183 +- 0,0007", round(aZ,4) == .1191)
check("genauere Gitterrechnung von 2026 (ALPHA): 344,4 +- 8,7 MeV und 0,11876 +- 0,00058; beide Abstaende sind rund eine halbe Standardabweichung", .4 < (1000*L3-344.4)/8.7 < .65 and .4 < (aZ-.11876)/.00058 < .65)
def xi_aus(z):                                                                   # xi, das ein gegebenes Lambda verlangt
    lo,hi = .5*xi,2*xi
    for _ in range(50): mi = (lo+hi)/2; lo,hi = (mi,hi) if 1000*Lam(3*mi**.25,mtau,3) < z else (lo,mi)
    return 1e4*lo
xa,xb,xc = (xi_aus(344.4+k*8.7) for k in (-1,0,1)); print(f"     rueckwaerts gelesen: xi = {xb:.3f} ({xa:.3f} bis {xc:.3f}) x 10^-4, gesetzt 1,333")
check("rueckwaerts gelesen: xi = (1,29 +- 0,08) 10^-4, vertraeglich mit 1,33", round(xb,2) == 1.29 and round((xc-xa)/2,2) in (.07,.08) and xa < 1e4*xi < xc)
ein = lambda x: mtau*np.exp(-2*np.pi/(27*x**.25))
check("einfachste Naeherung: m_tau exp(-2pi/(9 alpha_s)) = m_tau exp(-2pi/(27 xi^(1/4))) = 204 MeV",
      np.isclose(ein(xi), mtau*np.exp(-2*np.pi/(9*al))) and round(1000*ein(xi)) == 204)
ex = lambda x: (np.log(ein(1.001*x))-np.log(ein(.999*x)))/(np.log(1.001)-np.log(.999))
check("keine Potenz von xi: der oertliche Exponent haengt von xi ab", ex(xi)/ex(16*xi) > 1.9)
s = np.log(hinauf(1.01*al)[0]/hinauf(.99*al)[0])/np.log(1.01/.99); alt = hinauf(np.pi*xi**.25)[0]/L3-1
print(f"     1 % mehr alpha_s gibt {s:.2f} % mehr Lambda; mit pi statt 3: {100*alt:+.1f} %")
check("1 % in alpha_s sind 1,7 % in Lambda; mit pi xi^(1/4) waere Lambda 8 % groesser", round(s,1) == 1.7 and round(100*alt) == 8)
def vor(z):                                                                      # Vorfaktor in alpha_s(m_tau) = Vorfaktor mal xi^(1/4), den ein gegebenes Lambda verlangt
    lo,hi = 2.,4.
    for _ in range(50): mi = (lo+hi)/2; lo,hi = (mi,hi) if 1000*Lam(mi*xi**.25,mtau,3) < z else (lo,mi)
    return lo
va,vb,vc = (vor(344.4+k*8.7) for k in (-1,0,1)); Lpi = 1000*Lam(np.pi*xi**.25,mtau,3); print(f"     Vorfaktor aus der Gitterrechnung von 2026: {vb:.3f} ({va:.3f} bis {vc:.3f}); mit pi waere Lambda {Lpi:.0f} MeV")
check("Vorfaktor aus der Gitterrechnung von 2026: 2,98 +- 0,04; mit pi waeren es 377 MeV, 3,7 Standardabweichungen darueber", round(vb,2) == 2.98 and round((vc-va)/2,2) == .04 and va < 3 < vc and round(Lpi) == 377 and round((Lpi-344.4)/8.7,1) == 3.7)
check("m_tau aus der Leiter (Dok. 006) statt gemessen aendert Lambda um weniger als 0,5 %", abs(hinauf(al, 25/9*xi**(2/3)*246.22)[0]/L3-1) < .005)

print("--- 5 Groesse der Luecke und uebrige Zahlen")
hc = .1973269804; r0L,dr = .809,.023; ms,dms = 3.405,.021; r0s,drs = 1.160,.006   # FLAG 2024; Athenodorou/Teper 2020
v = ms*r0s/r0L; dv = v*np.sqrt((dr/r0L)**2+(dms/ms)**2+(drs/r0s)**2); m = v*L3
print(f"     Luecke/Lambda = {v:.2f} +- {dv:.2f};  Luecke = {m:.3f} +- {dv*L3:.3f} GeV")
check("Luecke/Lambda = 4,88 +- 0,14, Luecke = 1,70 +- 0,05 GeV", (round(v,2),round(dv,2),round(m,2),round(dv*L3,2)) == (4.88,.14,1.70,.05))
g = ms*.485; dg = g*np.hypot(dms/ms, .006/.485)
check("Gitterrechnung mit eigenem Massstab: 1,65 +- 0,02 GeV", (round(g,2),round(dg,2)) == (1.65,.02))
um = 38*.10/.485*hc*34/26                                                        # 38 Schritte zu 0,10/sqrt(sigma); groesster Raum 34 statt 26 Schritte
check("groesster Raum der Gitterrechnung: Umfang rund 2 fm", round(um) == 2)
check("laengster Zyklus 3,9e-25 s, das 0,55-Fache des Protons", round(6.582119569e-25/m*1e25,1) == 3.9 and round(.93827/m,2) == .55)
Rs = 2/np.pi*xi**-10*3.8615926796e-13; EL = hc*1e-15/Rs*1e9
print(f"     R* = {Rs:.3e} m, hbar c/R* = {EL:.2e} eV, Verhaeltnis 10^{np.log10(m*1e9/EL):.1f}")
check("Licht bei R*: 1,4e-33 eV; Luecke 42 Groessenordnungen darueber", round(EL*1e33,1) == 1.4 and round(np.log10(m*1e9/EL)) == 42)
L0 = xi*1.616255e-35; vd = np.log2(hc/L3*1e-15/L0)
check("hbar c/Lambda = 0,57 fm; von L0 dorthin 78 Verdopplungen", round(hc/L3,2) == .57 and round(vd) == 78)
b0,b1 = 11/(16*np.pi**2), 102/(16*np.pi**2)**2; LL = .647/r0L*L3/28.809             # reine Gluontheorie, r0 Lambda(0)=0,647 (FLAG 2024)
f = lambda g2: (b0*g2)**(-b1/(2*b0**2))*np.exp(-1/(2*b0*g2)); lo,hi = 1e-3,2.
for _ in range(200):
    mid = (lo+hi)/2; lo,hi = (mid,hi) if f(mid) < L0/(hc*1e-15)*LL else (lo,mid)
print(f"     6/g^2 bei L0: {6/lo:.1f};  bewiesener Bereich 6/g^2 < {9/48:.4f}")
check("Kopplung an der kleinsten Laenge 6/g^2 = 50; bewiesen ist die Schranke fuer 6/g^2 < 9/48 = 0,19", round(6/lo) == 50 and round(9/48,2) == .19)

print("--- 6 Eigener Torus: Halbmesser hbar/(m c) (Dok. 182), und der Raum ringsum")
RT = lambda M: hc/M                                                              # fm, M in GeV
RG,dRG = RT(m), RT(m)*dv*L3/m; RL,dRL = RT(g), RT(g)*dg/g
print(f"     Proton {RT(.93827):.4f} fm;  reines Gluonfeld {RG:.4f} +- {dRG:.4f} fm (Gitterrechnung {RL:.4f} +- {dRL:.4f});  Pion {RT(.13957):.3f} fm")
check("Proton 0,21 fm wie in Dok. 182 (2,10e-16 m); aussen gemessen sind es 0,84 fm", round(RT(.93827),2) == .21
      and abs(RT(.93827)*1e-15/2.10e-16-1) < .005 and .8409/RT(.93827) > 3)
check("groesster Torus aus reinem Gluonfeld: 0,116 +- 0,003 fm, aus der Gitterrechnung 0,119 +- 0,002 fm",
      (round(RG,3),round(dRG,3),round(RL,3),round(dRL,3)) == (.116,.003,.119,.002))
check("der Halbmesser ist der Lichtweg in einem Zyklus", np.isclose(RG*1e-15, 299792458*6.582119569e-25/m))
check("sein Umfang ist 0,73 fm, das 1,3-Fache von hbar c/Lambda", round(2*np.pi*RG,2) == .73 and round(2*np.pi*RG/(hc/L3),1) == 1.3)
check("Umfang des eigenen Torus = 2 pi = 6,28 mal hbar/(m c): oberhalb von 6 ist gleichgueltig, wie der Raum sich schliesst (van Baal 2000)",
      np.isclose(2*np.pi*RG*m/hc, 2*np.pi) and 2*np.pi > 6)
check("die beiden Tori, R* und der des Gluonsystems, liegen 42 Groessenordnungen auseinander, so weit wie die Energien",
      round(np.log10(Rs/(RG*1e-15))) == 42 and np.isclose(Rs/(RG*1e-15), m*1e9/EL))
check("mit Quarks geht es groesser: Pion 1,4 fm", round(RT(.13957),1) == 1.4)

print("--- 7 Was das System zusammenhaelt")
G,cl,hb,eV,mpk = 6.67430e-11, 299792458., 1.054571817e-34, 1.602176634e-19, 1.67262192595e-27
Mp = .93827; hcG = hb*cl/eV/1e9*1e15                                             # GeV fm
def gl(z, eps):                                                                  # Minimum von z hc/R + eps 4pi/3 R^3, durch Suche
    R = np.geomspace(.05,5,400001); E = z*hcG/R+eps*4*np.pi/3*R**3; i = E.argmin(); return R[i], E[i], eps*4*np.pi/3*R[i]**3/E[i]
eps = 3*hcG/(4*np.pi*(4*hcG/Mp)**4); Rg,Eg,an = gl(3, eps); E2 = gl(2, eps)[1]
print(f"     eps = {eps:.4f} GeV/fm^3 = {eps*1e9*eV*1e45:.2e} J/m^3; Minimum R = {Rg:.3f} fm, E = {Eg:.4f} GeV, Feldanteil {an:.4f}; zwei Wellen {E2:.2f} GeV")
check("Proton: Minimum bei der Protonmasse, Feld 1/4, Bewegung 3/4, eps = 0,094 GeV/fm^3", abs(Eg-Mp) < 1e-6 and abs(an-.25) < 1e-4 and round(eps,3) == .094)
check("zwei Wellen mit demselben eps: 0,7 GeV statt 1,7", round(E2,1) == .7)
R1 = hb/(mpk*cl); sch = G*mpk/(R1*cl**2)
print(f"     GM/(Rc^2) = {sch:.2e}; Umlauf 2 pi R/c = {2*np.pi*R1/cl:.2e} s")
check("Schwerkraft: GM/(Rc^2) = G m^2/(hbar c) = 6e-39, also 1e38-mal zu schwach", f"{sch:.0e}" == "6e-39" and np.isclose(sch, G*mpk**2/(hb*cl)) and round(-np.log10(sch)) == 38)
check("Umlauf auf dem eigenen Torus des Protons 4,4e-24 s", round(2*np.pi*R1/cl*1e24,1) == 4.4)
r = np.geomspace(1e-3,1e12,300001); l = np.log(r); st = lambda E: np.gradient(np.log(E*r), l).max()   # E = z(R)/R
mit, ohne_ = 1+1/r, (1+30*np.exp(-(l-np.log(10))**2))/r
check("'z waechst irgendwo so schnell wie R' ist weder noetig (E = 1+1/R: Luecke, Steigung < 1) noch hinreichend (Berg bei R = 10: keine Luecke)",
      (r/(1+r)).max() < 1 and mit.min() >= 1 and st(ohne_) > 1 and ohne_[-1] < 1e-11)
check("Schwelle fuer den Ueberschuss: 0,2/16 = 0,0125 (Dok. 428, Satz 2 und 6)", np.isclose(.2/16, .0125))
nn = np.arange(-40,41); n2 = sum(np.meshgrid(nn**2,nn**2,nn**2)).astype(float); n2[40,40,40] = np.inf   # Wuerfel mit vier Seiten L, masselos: Casimir-Energie und Wellen
ue = 2*((1/n2**2).sum()/(2*np.pi**2)-np.log1p(-np.exp(-2*np.pi*np.sqrt(n2))).sum()); print(f"     Ueberschuss beim Licht (ohne ueberall gleiche Felder): {ue:.2f}, fuer jedes L gleich")
check("beim Licht bleibt der Ueberschuss weit ueber der Schwelle stehen", ue > 1.6)
EP = np.sqrt(hb*cl**5/G)/eV/1e9; D = 1-(1+2*np.cos(2*np.pi/5))/3                 # naechste Drehung der Gruppe mit 1080 Elementen
print(f"     xi E_P = {xi*EP:.2e} GeV; endliche Gruppe bei 6/g^2 = 50: {200*D*EP/xi:.1e} GeV (1080 Elemente), {200*EP/xi:.1e} GeV (27)")
check("feste Platzzahl: Masse mindestens xi E_P = 1e15 GeV; endliche Gruppe: Luecke um 1e25 GeV (fuehrende Ordnung)", 1e15 < xi*EP < 2e15 and all(round(np.log10(200*d*EP/xi)) == 25 for d in (D,1)))
check("groberes Gitter: hbar/(m_tau c) = 0,11 fm, tausendmal ueber 1e-4 fm", round(hcG/mtau,2) == .11 and round(hcG/mtau/1e-4,-2) == 1100)
y = 1/75; m1 = 2000; m2 = 200000                                                 # y -> y(1-y): 1/y = n + k ln n + ...; k = 1, also b1/b0^2 = ln(Schritt)
for i in range(1,m2+1):
    y *= 1-y
    if i == m1: u1 = 1/y
k = (1/y-u1-(m2-m1))/np.log((m2+75)/(m1+75))
check("Rekursion: zweites Glied mit dem Schritt Wurzel 3 um 30 % zu gross gegen 51/121", abs(k-1) < .01 and round(100*(np.log(3)/2/(51/121)-1)) == 30)

# Dok. 432: ein Farbschritt allein ist nicht geschlossen; Dreierstruktur je Zelle und Kette; Takt der Innenwelt
X3 = np.roll(np.eye(3), 1, axis=0); Z3 = np.diag([1, w, w**2]); St = {(a, b): np.linalg.matrix_power(X3, a)@np.linalg.matrix_power(Z3, b) for a in range(3) for b in range(3)}
prop = lambda M: np.allclose(M, M[0,0]*np.eye(3))
check("kein einzelner der acht Farbschritte ist geschlossen, zu jedem gibt es genau einen, der ihn aufhebt", all(not prop(St[k]) and [l for l in St if prop(St[k]@St[l])] == [(-k[0] % 3, -k[1] % 3)] for k in St if k != (0, 0)))
def kette(N, g):                          # je Zelle [[2,-1,-1],[-1,2,-1],[-1,-1,2]], Nachbarn mit -g(Z Z'+ + konj.), Kette geschlossen
    d = 3**N; z = np.arange(d); s = [(z//3**i) % 3 for i in range(N)]; M = np.zeros((d, d))
    M[z, z] = 2*N-g*sum(np.where(s[i] == s[(i+1) % N], 2., -1.) for i in range(N))
    for i in range(N):
        for k in (1, 2): M[z, z+((s[i]+k) % 3-s[i])*3**i] -= 1
    e = np.linalg.eigvalsh(M); return e[1]-e[0]
schw = [kette(N, .25) for N in (3, 4, 5, 6)]; krit = [N*kette(N, 1.) for N in (3, 4, 5, 6)]
print("     Kette aus Dreierzellen, Luecke je Zelle 3: bei g = 0,25 " + ", ".join(f"{x:.3f}" for x in schw) + "; bei g = 1 Luecke mal N " + ", ".join(f"{x:.3f}" for x in krit))
check("Dreierzelle: Luecke 3; in der Kette bleibt sie bei schwacher Kopplung, bei g = 1 faellt sie wie 1/N", np.allclose(np.linalg.eigvalsh(3*np.eye(3)-1), [0, 3, 3]) and max(schw)-min(schw) < .01 and all(2.2 < x < 2.3 for x in krit))
P = np.zeros((81, 81)); P[0, 0] = 1       # Takt x -> x^3 auf 81 Zahlen: 0 und g^k -> g^(3k)
for k in range(80): P[1+3*k % 80, 1+k] = 1
ev = np.rint(np.linalg.eigvalsh((np.eye(81)-P).T@(np.eye(81)-P)), ).astype(int)
check("Takt der Innenwelt: Stufen 0, 2, 4; auf der untersten 24 Zustaende (23 Runden und die Null); bei n Takten liegt die naechste bei 4 sin^2(pi/n)", {x: list(ev).count(x) for x in (0, 2, 4)} == {0: 24, 2: 36, 4: 21} and all(abs(min(x for x in abs(1-np.exp(2j*np.pi*np.arange(n)/n))**2 if x > 1e-9)-4*np.sin(np.pi/n)**2) < 1e-9 for n in range(2, 40)))

print(f"\n{n_ok}/{n_all} Pruefungen bestanden")
sys.exit(n_ok != n_all)
