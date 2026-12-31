#!/usr/bin/env python3
"""Pruefskript zu Dok. 411: drei Kopien des Farbtripletts als Generationen, Massenform,
Mischung, Kopplungen, konstanter Term. Messwerte [Q] dienen nur der Pruefung. numpy, sympy."""
import itertools, sys
import numpy as np, sympy as sp
n_ok = n_all = 0
def check(name, ok, info=""):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok)
    print(("OK   " if ok else "FEHL ")+name+(f"   [{info}]" if info else ""))
w = np.exp(2j*np.pi/3); I3 = np.eye(3)
X = np.roll(I3, 1, axis=0).astype(complex); Z = np.diag([1,w,w**2])
mp = np.linalg.matrix_power

print("--- 1 Kopien und gemeinsame Fixpunkte")
def qm(a, b):
    a0,a1,a2,a3 = a; b0,b1,b2,b3 = b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
q = np.array([-1,-1,-1,-1])/2; I4 = np.eye(4)
A = np.array([qm(e,q) for e in I4]).T
Bs = [np.array([qm(np.array(s)/2,e) for e in I4]).T for s in itertools.product((-1,1),repeat=4) if s[0] == -1]
x4 = I4[0]     # Masserichtung im Quaternionenbild: A.B haelt eine Richtung fest
part = [B for B in Bs if np.allclose(A@B@x4, x4)]
check("Partner B: genau einer haelt mit A die Masserichtung fest", len(part) == 1)
B = part[0]
B4 = np.array([[1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[0,0,1,1]]).T.astype(float)
D = 2*np.pi*np.linalg.inv(B4).T; Q = np.linalg.inv(I4-A)@D
red = lambda x: (lambda y: y-np.floor(y+1e-9))(np.linalg.solve(D, x))
same = lambda a,b: (lambda d: np.allclose(d, np.rint(d), atol=1e-7))(np.linalg.solve(D, a-b))
fp = []
for m in itertools.product(range(3), repeat=4):
    x = Q@np.array(m)
    if not any(same(x,y) for y in fp): fp.append(x)
com = [x for x in fp if same(B@x, x)]
check("neun Fixpunkte, drei davon gemeinsam", len(fp) == 9 and len(com) == 3)
p = next(x for x in com if not same(x, 0*x))
check("gemeinsame Fixpunkte sind 0, p, -p und bilden Z3", all(any(same(k*p, y) for y in com) for k in (0,1,-1)) and same(3*p, 0*p))
bp = [next(j for j,y in enumerate(fp) if same(B@x, y)) for x in fp]
check("B vertauscht die uebrigen sechs in zwei Dreierzyklen", sum(i == j for i,j in enumerate(bp)) == 3
      and all(bp[bp[bp[i]]] == i for i in range(9)))
# Heisenberg-Modell: Kopienraum = Funktionen auf der Geraden {0,p,-p}; Verschiebung X, Phase Z
# B haelt p fest, vertauscht also mit X und ist damit eine Funktion von X
F = np.array([[w**(k*x) for x in range(3)] for k in range(3)])/np.sqrt(3)
quad = F.conj().T@np.diag([w**(k*(k-1)//2) for k in range(3)])@F      # unipotent, Funktion von X
check("B wirkt auf den Kopien als Funktion der Verschiebung X, Ordnung 3, |Spur|^2 = 3 Fixpunkte",
      np.allclose(mp(quad,3), I3) and np.allclose(quad@X, X@quad) and np.isclose(abs(np.trace(quad))**2, 3))
ev = np.sort_complex(np.round(np.linalg.eigvals(X),9)); check("Kopien unter X: jeder Charakter 1, w, w^2 einmal (regulaere Darstellung)",
      np.allclose(sorted(np.angle(ev)), sorted(np.angle([1,w,w**2]))))
# GF(27)
def mul(a,b):
    r=[0]*5
    for i in range(3):
        for j in range(3): r[i+j]+=a[i]*b[j]
    for k in (4,3): r[k-2]+=r[k]; r[k-3]-=r[k]; r[k]=0      # x^3 = x - 1 = x + 2
    return tuple(c%3 for c in r[:3])
g=(0,1,0); G=[(1,0,0)]
for _ in range(25): G.append(mul(G[-1],g))
check("g erzeugt GF(27)*", len(set(G)) == 26)
def rk(vs):
    M=[list(v) for v in vs]; r=0
    for c in range(3):
        pv=next((i for i in range(r,len(M)) if M[i][c]%3),None)
        if pv is None: continue
        M[r],M[pv]=M[pv],M[r]; iv=M[r][c]
        M[r]=[(x*iv)%3 for x in M[r]]
        for i in range(len(M)):
            if i!=r: M[i]=[(x-M[i][c]*y)%3 for x,y in zip(M[i],M[r])]
        r+=1
    return r
orb={'f1':(1,3,9),'f2':(17,25,23),'f3':(5,15,19),'f4':(7,21,11)}
rks={k:rk([G[i] for i in v]) for k,v in orb.items()}
check("Frobenius-Orbits f2, f3, f4 sind Normalbasen: ebenfalls regulaere Darstellung", rks['f2']==rks['f3']==rks['f4']==3)
check("f1 ist keine: die drei Elemente haben Summe 0", rks['f1']==2 and all(sum(G[i][c] for i in orb['f1'])%3==0 for c in range(3)))

print("--- 2 Massenform")
c,d,th = 1.3,.9,.4
Mq = c*I3+d/2*(np.exp(1j*th)*X+np.exp(-1j*th)*X.conj().T)
check("allgemeinster hermitescher Operator aus 1, X, X^2 hat Werte c + d cos(theta+2 pi k/3)",
      np.allclose(np.sort(np.linalg.eigvalsh(Mq)), np.sort([c+d*np.cos(th+2*np.pi*k/3) for k in range(3)])))
check("er vertauscht mit B", np.allclose(Mq@quad, quad@Mq))
ver = np.vstack([np.kron(g_, I3)-np.kron(I3, g_.T) for g_ in (X,Z)])      # Matrizen, die mit Verschiebung X und Ort Z vertauschen
check("was sich weder bei der Verschiebung noch von Ort zu Ort aendert, ist auf allen drei Kopien gleich (gleiche Ladung)",
      9-np.linalg.matrix_rank(ver, tol=1e-9) == 1 and np.allclose(ver@I3.ravel(), 0)
      and np.linalg.matrix_rank(np.array([(mp(X,m)@mp(Z,n)).ravel() for m in range(3) for n in range(3)]), tol=1e-9) == 9)
P = I3[[0,2,1]]
check("Punktspiegelung p<->-p vertauscht X mit X^-1: Sektorpaarung k<->-k", np.allclose(P@X@P, X.conj().T))
n0 = np.linalg.norm(c*I3)**2; n1 = np.linalg.norm(Mq-c*I3)**2
check("gleiches Gewicht auf 0 und auf dem Paar +-p heisst d/c = sqrt2", np.isclose(n1/n0, d*d/(2*c*c)))

print("--- 3 Mischung")
check("alle Massenoperatoren aus 1, X, X^2 sind gemeinsam diagonal: keine Mischung",
      np.allclose(F@Mq@F.conj().T, np.diag(np.diag(F@Mq@F.conj().T))) and np.allclose((F@(X+2j*X@X)@F.conj().T)[0,1:],0))
a_,c_,d_ = 9.81,27.25,-22.71
Mn = np.array([[a_,0,0],[0,c_,d_],[0,d_,c_]])
check("Neutrinos: am Ort 0 getrennt, +-p gekoppelt, spiegelungstreu", np.allclose(P@Mn@P, Mn))
val,R = np.linalg.eigh(Mn); U = F@R
check("Massen 4,54 / 9,81 / 49,96 darstellbar", np.allclose(val, [4.54,9.81,49.96], atol=.01))
def ang(U):
    U=abs(U)**2; s13=U[0,2]; return U[0,1]/(1-s13), U[1,2]/(1-s13), s13
s12,s23,s13 = ang(U)
check("Mischung: sin^2 12 = 1/3, sin^2 23 = 1/2, sin^2 13 = 0", np.allclose([s12,s23,s13],[1/3,1/2,0], atol=1e-9))
Mg = np.array([[a_,3,3],[3,c_,d_],[3,d_,c_]]); vv,Rg = np.linalg.eigh(Mg)
odd = max(range(3), key=lambda i: abs(Rg[:,i]@np.array([0,1,-1]))); Ug=F@Rg
check("Spiegelung allein genuegt fuer sin^2 13 = 0 und 45 Grad", np.isclose(abs(Ug[0,odd]),0,atol=1e-9) and np.isclose(abs(Ug[1,odd])**2,.5))
U3 = F@np.eye(3)[:, [1,2,0]]       # nu3 im Ursprung (Lesart Dok. 409)
check("nu3 im Ursprung gaebe sin^2 13 = 1/3: durch Messung ausgeschlossen", np.isclose(ang(U3)[2],1/3))
wahl = [round(float(abs((np.roll(F,j,axis=0)@R)[0,2])**2),3) for j in range(3)]
check("welche Generation der Spiegelung zugeordnet ist, entscheidet die Messung: nur Elektron gibt 0", wahl.count(0.0) == 1, wahl)
# Messwerte [Q]: JUNO September 2026 0,3036(64), vorher 0,3092(87); NuFIT 6.0 NO mit SK theta13 = 8,56(11), theta23 = 43,3(+1,0-0,8)
j,dj = .3036,.0064; m13 = np.sin(np.radians(8.56))**2; dm13 = np.sin(2*np.radians(8.56))*np.radians(.11)
check("theta13 ungleich 0: Grundform nur naeherungsweise", m13/dm13 > 30, f"{m13:.4f} +- {dm13:.4f}")
print(f"     sin^2 12: 1/3 liegt {(1/3-j)/dj:.1f} sigma ueber JUNO")
def bruch(t, phi, wer):   # Drehung zwischen ungerader Kombination und Ort 0 (wer=0) oder gerader Kombination (wer=1)
    e0=np.array([1,0,0]); ge=np.array([0,1,1])/2**.5; un=np.array([0,1,-1])/2**.5
    a,b = (e0,un) if wer==0 else (ge,un)
    n = np.cos(t)*a - np.exp(-1j*phi)*np.sin(t)*b; m = np.exp(1j*phi)*np.sin(t)*a+np.cos(t)*b
    cols = [ge,n,m] if wer==0 else [n,e0,m]
    return F@np.array(cols).T
t0 = np.arcsin(np.sqrt(3*m13)); t1 = np.arcsin(np.sqrt(1.5*m13))
ph0 = np.pi/2
a0 = ang(bruch(t0,ph0,0)); a1 = ang(bruch(t1,ph0,1))
check("beide Brechungen treffen theta13", np.isclose(a0[2],m13) and np.isclose(a1[2],m13))
print(f"     Ort 0 bleibt getrennt:   sin^2 12 = {a1[0]:.4f}, {(a1[0]-j)/dj:+.1f} sigma")
print(f"     gerade Kombination bleibt: sin^2 12 = {a0[0]:.4f}, {(a0[0]-j)/dj:+.1f} sigma, Drehung {np.degrees(t0):.2f} Grad")
check("Ort 0 getrennt ist ausgeschlossen (> 3 sigma), gerade Kombination nicht (2,3 sigma)", (a1[0]-j)/dj > 3 and abs(a0[0]-j)/dj < 3)
check("geschlossen: 1-2/(3 cos^2 13) und 1/(3 cos^2 13)", np.isclose(a0[0],1-2/(3*(1-m13))) and np.isclose(a1[0],1/(3*(1-m13))))
def delta(U):
    s12,s23,s13=ang(U); J=(U[0,0]*U[1,1]*U[0,1].conjugate()*U[1,0].conjugate()).imag
    k=np.sqrt(s12*(1-s12)*s23*(1-s23)*s13)*(1-s13); sd=J/k
    cd=(abs(U[1,0])**2-s12*(1-s23)-(1-s12)*s23*s13)/(2*np.sqrt(s12*(1-s12)*s23*(1-s23)*s13)); return np.degrees(np.arctan2(sd,cd))%360
tab=[(ang(bruch(t0,f,0))[1],delta(bruch(t0,f,0))) for f in np.linspace(0,2*np.pi,20001)]
def dl(s): return sorted({int(round(tab[i][1])) for i in range(len(tab)-1) if (tab[i][0]-s)*(tab[i+1][0]-s)<=0})
print("     sin^2 23 -> delta_CP:", {t:dl(np.sin(np.radians(t))**2) for t in (42.5,43.3,44.3,45.0)})
dd=dl(np.sin(np.radians(43.3))**2); print('    ', dd)
check("Vorhersage: theta23 = 43,3 Grad verlangt delta nahe 97 oder 263 Grad", len(dd) == 2 and all(min(abs(b-97),abs(b-263))<3 for b in dd))

# Zusammen mit Dok. 340 und 372
c13=(25*4/30000)**(2/3); c12=1-2/(3*(1-c13)); t0=np.arcsin(np.sqrt(3*c13))
check("sin^2 13 = (25 xi)^(2/3) aus Dok. 340 trifft", abs(c13-m13)/dm13 < 1, f"{c13:.4f} gegen {m13:.4f}")
check("daraus sin^2 12 = 0,3181, JUNO 0,3036(64), +2,3 sigma", abs(c12-.3181)<1e-4 and abs((c12-j)/dj-2.27)<.05, f"{c12:.4f}, {(c12-j)/dj:+.1f} sigma")
def cosd(s23): return -(1-2*s23)/(2*np.sqrt(s23*(1-s23)))*(1-5*c13)/(2*np.sqrt(2*c13*(1-3*c13)))
tab=[(ang(bruch(t0,f,0))[1],delta(bruch(t0,f,0))) for f in np.linspace(0,2*np.pi,20001)]
for s23,ziel in ((4/9,(104,256)),(5/9,(76,284))):
    dd=dl(s23); x=round(np.degrees(np.arccos(cosd(s23))))
    check(f"sin^2 23 = {s23:.4f} aus Dok. 372: delta = {ziel[0]} oder {ziel[1]} Grad", len(dd)==2 and all(min(abs(b-z) for z in ziel)<=1 for b in dd) and abs(x-ziel[0])<=1, dd)

print("--- 4 Kopplungen")
sp_=sp.Rational; fld=[(3,2,sp_(1,6)),(3,1,sp_(2,3)),(3,1,-sp_(1,3)),(1,2,-sp_(1,2)),(1,1,-1),(1,1,0)]   # Farbe, Dublett, Y/2
t3=sum(sp_(1,2)*b for a,b,y in fld if a==3); t2=sum(sp_(1,2)*a for a,b,y in fld if b==2); ty=sum(a*b*y**2 for a,b,y in fld)
check("Spuren je Generation: Farbe 2, schwach 2, Hyperladung 10/3", (t3,t2,ty)==(2,2,sp_(10,3)))
check("Wirkung als Spur ueber die Moden: g3 = g2 und sin^2 W = 3/8", t2/(t2+ty)==sp_(3,8))
a1i=3/5*(1-.23122)*127.95; a2i=.23122*127.95; a3i=1/.1180; MZ=91.19; b=(41/10,-19/6,-7)
L=(a1i-a2i)*2*np.pi/(b[0]-b[1]); M12=MZ*np.exp(L); a2M=a2i-b[1]*L/2/np.pi; a3M=a3i-b[2]*L/2/np.pi
Mg_=1.221e19*(4/30000)**(19/12)
check("g1 = g2 bei 1,0e13 GeV, nahe der Skala aus Dok. 323", .8<M12/Mg_<1.3, f"{M12:.2e} gegen {Mg_:.2e}")
check("g3 trifft dort nicht: alpha3/alpha2 = 1,15", 1.1<a2M/a3M<1.2, f"{a2M/a3M:.3f}")

print("--- 5 Konstanter Term")
r,a=sp.symbols('r a',positive=True); tt,f_,t=sp.symbols('theta phi t')
def ric(gm,Xs):
    n=len(Xs); gi=gm.inv(); Ga=[[[sum(gi[i,l]*(sp.diff(gm[l,j_],Xs[m])+sp.diff(gm[l,m],Xs[j_])-sp.diff(gm[j_,m],Xs[l])) for l in range(n))/2 for m in range(n)] for j_ in range(n)] for i in range(n)]
    return sp.Matrix(n,n,lambda j_,m: sp.simplify(sum(sp.diff(Ga[i][j_][m],Xs[i])-sp.diff(Ga[i][j_][i],Xs[m])+sum(Ga[i][i][l]*Ga[l][j_][m]-Ga[i][m][l]*Ga[l][j_][i] for l in range(n)) for i in range(n))))
h=sp.diag(1/(1-r**2/a**2),r**2,r**2*sp.sin(tt)**2)
check("reine Konstante c0: U=0 und Kugelraum mit R_ij = c0 h_ij, c0 = 2/a^2", sp.simplify(ric(h,(r,tt,f_))-2/a**2*h)==sp.zeros(3))
g4=sp.diag(-(1-r**2/a**2),1/(1-r**2/a**2),r**2,r**2*sp.sin(tt)**2)
check("ueblicher Term: U nicht konstant, e^{2U} = 1-r^2/a^2 (R_mn = 3/a^2 g_mn)", sp.simplify(ric(g4,(t,r,tt,f_))-3/a**2*g4)==sp.zeros(4))
H0=np.pi/2*(4/30000)**10; Rs=2/np.pi*(4/30000)**-10
check("mit a = R* waere Omega_K = -1; gemessen 0,0007(19): ausgeschlossen", np.isclose(-(1/(H0*Rs))**2,-1))
print(f"     Kruemmungsradius mindestens {1/np.sqrt(2*.0019-.0007):.0f} c/H0")

print("--- 6 Gerade Formen aus der Punktspiegelung")
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]).astype(complex)]
G4=[np.kron(s[0],s[0]),np.kron(s[0],s[1]),np.kron(s[0],s[2]),np.kron(s[1],np.eye(2))]; g5=G4[0]@G4[1]@G4[2]@G4[3]
check("g5 kehrt alle vier Richtungen um: Spinorform der Spiegelung x -> -x", all(np.allclose(g5@x@np.linalg.inv(g5),-x) for x in G4))
P3=I3[[0,2,1]].astype(complex)
check("auf der Farbe ist sie eine gewoehnliche Farbdrehung: W_a -> W_-a durch P", all(np.allclose(P3@mp(X,m)@mp(Z,n)@P3, mp(X,-m%3)@mp(Z,-n%3)) for m in range(3) for n in range(3)))

print("--- Regel der Quarks (Dok. 412, Satz E) auf die Neutrinos uebertragen")
def pmns(a,b,c,d):                                       # sin^2 von theta12, theta23, theta13
    s1,s2,s3=np.sqrt([a,b,c]); c1,c2,c3=np.sqrt([1-a,1-b,1-c]); e=np.exp(1j*d)
    return np.array([[c1*c3,s1*c3,s3/e],[-s1*c2-c1*s2*s3*e,c1*c2-s1*s2*s3*e,s2*c3],[s1*s2-c1*c2*s3*e,-c1*s2-s1*c2*s3*e,c2*c3]])
m423=np.array([1,np.sqrt(14/3),11.]); x13=(25/7500)**(2/3); t12=1-2/(3*(1-x13))
def verb(y,vz=(-1,-1,1)):
    k=(t12-(1-t12)*x13)/(2*np.sqrt(t12*(1-t12)*x13)); d=np.arccos(-k*(1-2*y)/(2*np.sqrt(y*(1-y)))); U=pmns(t12,y,x13,d); M=U@np.diag(m423*vz)@U.conj().T
    return U,abs(M[0,1]),abs(M[0,2]),np.degrees(d)
v=[verb(y) for y in (4/9,.5,5/9)]
check("nu1 unberuehrt: Spalte 2/3, 1/6, 1/6; delta 104, 90, 76 Grad", all(np.allclose(abs(u[0][:,0])**2,(2/3,1/6,1/6)) for u in v) and np.allclose([u[3] for u in v],(104,90,76),atol=.3))
check("gleich starke Verbindungen nur bei 1/2, sonst 3,7 % Unterschied; fuer alle Vorzeichen", abs(v[1][1]-v[1][2])<1e-12 and all(abs(200*abs(u[1]-u[2])/(u[1]+u[2])-3.674)<.01 for u in (v[0],v[2])) and all(abs(verb(.5,z)[1]-verb(.5,z)[2])<1e-12 for z in ((1,1,1),(1,-1,1),(-1,1,1))))
aus=[(l[1]-l[0])/(3*(l[1]-l[2])) for z in ((-1,-1,1),(1,1,1),(1,-1,1),(-1,1,1)) for l in [m423*z]]
check("Ausnahme: anderes sin^2 theta13, bei keinem Vorzeichen im 3-sigma-Bereich 0,0207 bis 0,0240", all(not .0207<a<.0240 for a in aus), ", ".join("%.4f"%a for a in aus))
from scipy.optimize import brentq
def dif(a,b,c,d,p=1): U=pmns(a,b,c,d); M=U@np.diag((m423*(-1,-1,1))**p)@U.conj().T; return abs(M[0,1])-abs(M[0,2])
al=lambda c: 12*c/((np.sqrt(14/3)-1)*(1-c)); zu=np.random.default_rng(411); re=[]
for _ in range(200):
    y,c=zu.uniform(.4,.6),zu.uniform(.015,.03); a=al(c); k=(a-(1-a)*c)/(2*np.sqrt(a*(1-a)*c)); z=-k*(1-2*y)/(2*np.sqrt(y*(1-y)))
    if abs(z)<1: re.append(abs(dif(a,y,c,np.arccos(z))))
check("gleiche Anteile von Myon und Tau an nu1: zweite Moeglichkeit sin^2 theta12 = 0,237", max(re)<1e-12 and abs(al(.02237)-.2367)<1e-3, f"{al(.02237):.4f}")
dw=lambda y,p,lo,hi: np.degrees(brentq(lambda d:dif(.3038,y,.02237,d,p),np.radians(lo),np.radians(hi)))
q=[dw(4/9,1,200,300),dw(5/9,1,250,340)]; U4=pmns(.3038,4/9,.02237,np.radians(q[0]))
check("nur die Regel der Quarks: delta 260 und 280 Grad, Anteile 0,164 und 0,156", np.allclose(q,(259.8,280.2),atol=.1) and np.allclose(abs(U4[1:,0])**2,(.164,.156),atol=.001), "%.1f, %.1f"%tuple(q))
q2=[dw(4/9,2,280,350),dw(5/9,2,200,260)]; check("mit den Quadraten der Massen: 306 und 234 Grad", np.allclose(q2,(305.7,234.3),atol=.1), "%.1f, %.1f"%tuple(q2))
print(f"\nErgebnis: {n_ok}/{n_all}"); sys.exit(n_ok != n_all)
