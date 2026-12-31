#!/usr/bin/env python3
"""Dok. 435, Abschnitt "Warum das Pion so leicht ist": U(3) bei unendlich starker Kopplung ohne weitere Näherung.
Wurmverfahren in wurm_435.c (wird mit gcc übersetzt). Braucht numpy, scipy, gcc; rund drei Minuten.
Aufruf mit "lang": 2 x 9 Minuten, Masse des rho für U(3)."""
import numpy as np, itertools as it, subprocess, os, sys, tempfile
from scipy.integrate import solve_ivp
ok=[]; hc_=197.327
def check(t,b,w=""): ok.append(bool(b)); print("  [OK]  " if b else "  [FEHLER]",t,w)
hier=os.path.dirname(os.path.abspath(__file__)); tmp=tempfile.mkdtemp(); prog=os.path.join(tmp,"wurm")
subprocess.run(["gcc","-O3","-o",prog,os.path.join(hier,"wurm_435.c"),"-lm"],check=True)
def lauf(L,T,n,s): return np.array([[float(x) for x in z.split()] for z in subprocess.run([prog,str(L),str(T),str(n),str(s)],capture_output=True,text=True).stdout.splitlines()])
# exakte Gegenprobe: dieselbe Regel auf einem 2x2-Gitter, dort lassen sich alle Belegungen abzählen
w=[1,1/3,1/12,1/36]; ed=[(i,j) for i in range(4) for j in(i^1,i^2)]
def summe(src):
    t=0
    for k in it.product(range(4),repeat=8):
        n=list(src)
        for q,(a,b) in zip(k,ed): n[a]+=q; n[b]+=q
        if n==[3]*4: t+=np.prod([w[q] for q in k])
    return t
Z=summe([0]*4); G=[summe([int(i==0)+int(i==j) for i in range(4)])/Z for j in range(4)]
rng=np.random.default_rng(3); k=[0]*8; k[0]=k[4]=3; N_=[[(e,b if a==x else a) for e,(a,b) in enumerate(ed) if x in(a,b)] for x in range(4)]
h=t=-1; tz=0; H=[0]*4; n=600000; U=rng.random((n,3)); I=rng.integers(0,4,(n,3))
for q in range(n):
    if h<0:
        tz+=1; x=I[q,0]; e,y=N_[x][I[q,1]]
        if k[e]>0 and U[q,0]<w[k[e]-1]/w[k[e]]: k[e]-=1; t,h=x,y
    else:
        H[h^t]+=1; e,z=N_[h][I[q,0]]
        if U[q,1]<.5:
            if z==t and k[e]<3 and U[q,0]<w[k[e]+1]/w[k[e]]: k[e]+=1; h=t=-1
        else:
            f,y=N_[z][I[q,1]]
            if f!=e and k[e]<3 and k[f]>0 and U[q,0]<w[k[e]+1]/w[k[e]]*w[k[f]-1]/w[k[f]]: k[e]+=1; k[f]-=1; h=y
g=[x/tz/2 for x in H]; check("Verfahren gegen Abzählen auf 2x2: G = 30/17 für Nachbarn, 0 sonst",abs(G[1]-30/17)<1e-12 and G[0]==G[3]==0 and abs(g[1]-G[1])<.04 and abs(g[2]-G[2])<.04,(g,G))
A={L:lauf(L,T,m,L) for L,T,m in((4,8,100000),(6,6,20000))}
def werte(A):
    Y=(3*A[:,0]+A[:,1])/4; S=np.sqrt(2*A[:,2]); n=len(A)**.5; return Y.mean(),Y.std()/n,S.mean(),S.std()/n
for L,a in A.items():
    Y,dY,S,dS=werte(a); r=2*S/Y; print(f"     L={L}: Steifigkeit {Y:.4f}({dY:.4f}), Paardichte {S:.4f}({dS:.4f}), m_pi^2 a^2/(m a) = {r:.3f}({r*dY/Y:.3f})")
Y,dY,S,dS=werte(A[4]); check("m_pi^2 a^2 = 4,5 m a (Näherung: 4 Wurzel 2 = 5,66), F_pi a = Wurzel(Y/2) = 0,466",abs(2*S/Y-4.53)<.15 and abs((Y/2)**.5-.466)<.01,(2*S/Y,(Y/2)**.5))
check("Kasten mit 6 Punkten verträglich",abs(werte(A[6])[0]-Y)<4*werte(A[6])[1]+.01)
if "lang" in sys.argv:
    a=np.vstack([lauf(4,8,1200000,s) for s in(11,12)]); R=a[:,11:19]; R=(R+np.roll(R[:,::-1],1,1))/2; m=R.mean(0); e=R.std(0,ddof=1)/len(R)**.5
    mr=np.log(m[1]/m[2]); d=np.hypot(e[1]/m[1],e[2]/m[2]); check("m_rho a",abs(mr-2.16)<3*d,(mr,d))
# SU(3) mit Quarks bei endlicher Kopplung: gespeicherte Mittelwerte aus gitter_435.c, dazu ein kurzer Probelauf
mq=(2.272+4.734)/2; W=np.loadtxt(os.path.join(hier,"gitter_435_messwerte.txt")); inv=775/W[:,9]; mp=(W[:,3]*mq*inv)**.5; F=W[:,5]*inv
for a,b_,c_ in zip(W,mp,F): print("     beta=%g: a = %.2f fm, Pion %.0f MeV, F_pi %.0f MeV, Y/r^2 = %.3f (Ziel 0,028)"%(a[0],hc_/775*a[9],b_,c_,2*(a[5]/a[9])**2))
check("Pion 82, 88, 94, 103 MeV und F_pi 193, 192, 179, 157 MeV bei beta = 0, 2, 4, 5",np.allclose(mp[[0,1,3,4]],(82.5,88.2,94.4,102.6),atol=1) and np.allclose(F[[0,1,3,4]],(193,192,179,157),atol=1.5))
check("Tabelle in sich stimmig: F_pi aus m_pi^2 F^2 = m <chi^chi>/2; bei beta = 0 passt dazu die getrennt gemessene Steifigkeit",np.allclose(W[:,3]*W[:,5]**2,W[:,7]/2,rtol=.01) and abs((Y/2)**.5/W[0,5]-1)<.04,W[:,3]*W[:,5]**2/(W[:,7]/2))
p2=os.path.join(tmp,"gitter"); subprocess.run(["gcc","-O3","-ffast-math","-o",p2,os.path.join(hier,"gitter_435.c"),"-lm"],check=True)
z=np.array([[float(x) for x in l.split()] for l in subprocess.run([p2,"4","4","5","0.1","40","25","16","3"],capture_output=True,text=True).stdout.splitlines()])
check("Probelauf: Mittel von exp(-dH) = 1",abs(z[:,1].mean()-1)<.1,(z[:,1].mean(),z[:,0].mean()))
# Laufen der Quarkmasse mit alpha_s(m_tau) = 3 xi^(1/4) (Dok. 421), vier Schleifen, drei Sorten
z3,z4,z5=1.2020569,1.0823232,1.0369278; n=3
b=[(11-2*n/3)/4,(102-38*n/3)/16,(2857/2-5033*n/18+325*n*n/54)/64,(149753/6+3564*z3-(1078361/162+6508*z3/27)*n+(50065/162+6472*z3/81)*n*n+1093*n**3/729)/256]
c=[1,(202/3-20*n/9)/16,(1249-(2216/27+160*z3/3)*n-140*n*n/81)/64,(4603055/162+135680*z3/27-8800*z5+(-91723/27-34192*z3/9+880*z4+18400*z5/9)*n+(5242/243+800*z3/9-160*z4/3)*n*n+(-332/243+64*z3/27)*n**3)/256]
f=lambda t,y,o:[-y[0]*sum(b[i]*y[0]**(i+1) for i in range(o)),-y[1]*sum(c[i]*y[0]**(i+1) for i in range(o))]
def lauf_m(mu,o): return solve_ivp(f,(0,2*np.log(mu/1.77686)),[3*(4/3e4)**.25/np.pi,1.],args=(o,),rtol=1e-9).y[1,-1]
v=[[lauf_m(mu,o)/lauf_m(2,o) for o in(1,2,3,4)] for mu in(1.375,.7)]; check("Quarkmasse gegen 2 GeV: bei 1,38 GeV 1,14; bei 0,7 GeV je nach Ordnung 1,3 bis 2,1",abs(v[0][3]-1.138)<.003 and 1.3<v[1][0]<1.33 and 2.0<v[1][3]<2.1,v)
print(f"\n{sum(ok)}/{len(ok)}")
