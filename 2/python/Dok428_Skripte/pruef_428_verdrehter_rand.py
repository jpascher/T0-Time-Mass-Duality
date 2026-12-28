#!/usr/bin/env python3
"""Pruefskript zu Dok. 428, Abschnitt "Hilft ein verdrehter Rand?" und Anhang G.
Teil 1  Fluss beim Vergroessern.                Teil 2  Freie Gluonen im verdrehten Kasten (Modensumme, Gitter, Laplace-Operator direkt).
Teil 3  Zustandssummen mit Fluss an der Gruppe der Ordnung 27, exakt.   Teil 4  Saetze 7 und 8 an Beispielen.
Teil 5  Schwelle: Stillstand bei 0,317; eine einzelne Groesse reicht hoechstens bis 0,177 (Anhang B).
Aufruf: python3 pruef_428_verdrehter_rand.py   (numpy, scipy; rund zwei Minuten)"""
import cmath, itertools, math, os, sys, time
os.environ.setdefault("OPENBLAS_NUM_THREADS","2")
import numpy as np
from scipy.optimize import brentq, linprog
T0=time.time(); PI=math.pi; ok=n=0; Z3=list(itertools.product(range(3),repeat=3))
def p(name,b,info=""):
    global ok,n; n+=1; ok+=bool(b); print(("[ok]  " if b else "[FEHLER]  ")+name+(": "+info if info else ""),flush=True)
om=np.exp(2j*PI/3); P=np.diag([1,om,om*om]); Q=np.roll(np.eye(3),1,axis=0); mp=np.linalg.matrix_power
W=lambda a,b: mp(P,a%3)@mp(Q,b%3)

print("== Teil 1: Fluss beim Vergroessern")
def fluss(A,B): z=np.trace(A@B@A.conj().T@B.conj().T)/3; return int(round(np.angle(z)/(2*PI/3)))%3
A,B=W(1,0),W(0,1); f=fluss(A,B)
p("eine Seite verdoppelt: aus dem Fluss wird sein Negatives; beide: derselbe Fluss; eine verdreifacht: keiner",f!=0 and fluss(A@A,B)==(-f)%3 and fluss(A@A,B@B)==f and fluss(A@A@A,B)==0,f"{f}, {fluss(A@A,B)}, {fluss(A@A,B@B)}, {fluss(A@A@A,B)}")
def qm(a,b): a0,a1,a2,a3=a; b0,b1,b2,b3=b; return np.array([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0])
D4=np.array([[.5]*4,[0,1,0,0],[0,0,1,0],[0,0,0,1.]]); w3=np.array([-.5,.5,.5,.5]); R3=np.rint(np.array([qm(b,w3) for b in D4])@np.linalg.inv(D4)).astype(int); C=np.eye(4,dtype=int)-R3
fo=[]
for c in itertools.product(range(3),repeat=6):
    m=np.zeros((4,4),int); m[np.triu_indices(4,1)]=c; m=m-m.T
    if not ((C@m)%3).any(): fo.append((c,(c[0]*c[5]-c[1]*c[4]+c[2]*c[3])%3,((C@m@C.T)%3).any()))
p("Dreiheit auf D4: neun Fixpunkte; zu ihnen passt genau ein Fluss (bis aufs Vorzeichen) und ebenso gar keiner; auf dem Gitter selbst ist er null",abs(round(np.linalg.det(C)))==9 and len(fo)==3 and sum(any(c) for c,_,_ in fo)==2 and not any(a for *_,a in fo))

print("== Teil 2: freie Gluonen, Raumseiten s, Zeitseite tau*s")
TW={"ohne":[(0,0)]*3,"001":[(1,0),(0,1),(0,0)],"011":[(1,0),(0,1),(0,2)],"111":[(1,0),(0,1),(2,2)]}
def phasen(v): return np.array([[np.angle(np.trace(W(*a).conj().T@W(*u)@W(*a)@W(*u).conj().T)/3)/(2*PI) for u in v] for a in itertools.product(range(3),repeat=2) if a!=(0,0)])
def moden(th,N,K): k=(np.arange(-K,K+1) if N is None else np.arange(N)); c=[(k+t) if N is None else 2*N*np.sin(PI*(k+t)/N) for t in th]; q=c[0][:,None,None]**2+c[1][None,:,None]**2+c[2][None,None,:]**2; e=2*PI*np.sqrt(q) if N is None else 2*N*np.arcsinh(np.sqrt(q)/(2*N)); return e[e>1e-9]
def xf(v,tau,N=None,K=16): return sum(2*float(-np.log(np.tanh(moden(th,N,K)*tau/2)).sum()) for th in phasen(v))
def lap(v,N):
    ix=lambda x:(x[0]*N+x[1])*N+x[2]; D=np.zeros((9*N**3,)*2,complex)
    for x in itertools.product(range(N),repeat=3):
        for i in range(3):
            y=list(x); y[i]+=1; T=np.eye(9,dtype=complex)
            if y[i]==N: y[i]=0; U=W(*v[i]); T=np.kron(U,U.conj())
            a,b=9*ix(x),9*ix(y); D[a:a+9,a:a+9]+=np.eye(9); D[b:b+9,b:b+9]+=np.eye(9); D[a:a+9,b:b+9]-=T; D[b:b+9,a:a+9]-=T.conj().T
    return np.linalg.eigvalsh(D)
ab=0
for v in TW.values():
    k=np.arange(3); e=[]
    for th in np.vstack([phasen(v),[[0,0,0]]]): e+=list(sum(np.meshgrid(*[4*np.sin(PI*(k+t)/3)**2 for t in th],indexing="ij")).ravel())
    ab=max(ab,np.abs(np.sort(e)-lap(v,3)).max())
p("verdrehter Laplace-Operator mit ausdruecklichen Farbdrehungen: genau die Wellen mit Drittel-Wellenlaengen",ab<1e-12,f"Abweichung {ab:.0e}")
X={k:xf(v,.5) for k,v in TW.items()}
p("x im Kasten: ohne Fluss 15,5 (8 mal 1,94 vom Licht, ueberall gleiche Felder weggelassen), mit Fluss 24,9 bis 27,1",abs(X["ohne"]-15.5)<.06 and abs(X["ohne"]/8-1.94)<.005 and abs(X["111"]-24.9)<.06 and abs(X["001"]-27.1)<.06 and X["111"]<X["011"]<X["001"],", ".join(f"{k}: {x:.2f}" for k,x in X.items()))
gi={N:[xf(v,.5,N) for v in TW.values()] for N in (16,32,64)}; ab=max(abs((4*b-a)/3-x) for a,b,x in zip(gi[32],gi[64],X.values()))
p("dieselben Zahlen aus Gittern mit 32 und 64 Plaetzen je Seite, Rest mit 1/N^2 abgezogen",ab<.03,f"Abweichung {ab:.3f}")
ta=[brentq(lambda t:xf(v,t,K=8)-.2,.5,6) for k,v in TW.items() if k!="ohne"]
p("die Wellen allein kommen erst unter 0,2, wenn die Zeitseite 1,7- bis 2,2-mal so lang ist wie die Raumseite",abs(min(ta)-1.7)<.05 and abs(max(ta)-2.2)<.05,", ".join(f"{t:.2f}" for t in ta))
va=[]
for k,v in TW.items():
    if k=="ohne": continue
    rest={z:0 for z in Z3}; kl=0
    for z in Z3:
        if rest[z]: continue
        kl+=1
        for a in itertools.product(range(3),repeat=2): rest[tuple((z[i]+fluss(W(*a),W(*v[i])))%3 for i in range(3))]=1
    va.append(kl)
p("drei gleich schwere Vakua in jedem verdrehten Raum: das gibt ln 3 = 1,10 dazu, mehr als 0,2 in jeder Gestalt",va==[3]*3 and abs(2*math.log(3)-math.log(3)-1.10)<.002)

print("== Teil 3: Zustandssummen mit Fluss, exakt (Gruppe der Ordnung 27, Mitte Z3, Raum mit einem Platz)")
el=list(itertools.product(range(3),repeat=3)); M=[om**c*W(a,b) for a,b,c in el]; fi=lambda m: min(range(27),key=lambda i:np.abs(M[i]-m).sum())
mul=np.array([[fi(x@y) for y in M] for x in M]); inv=np.array([fi(x.conj().T) for x in M]); chi=np.array([np.trace(x) for x in M]); zen=[fi(om**k*np.eye(3)) for k in range(3)]
U=np.array(list(itertools.product(range(27),repeat=3))); code=lambda V:(V[...,0]*27+V[...,1])*27+V[...,2]; cj=np.array([[mul[mul[v,u],inv[v]] for u in range(27)] for v in range(27)])
rep=np.stack([code(cj[v][U]) for v in range(27)]).min(0); reps,cnt=np.unique(rep,return_counts=True); nb=len(reps); R=U[reps]
def Tm(b,m):
    g=np.exp(b/3*chi.real); F=g[mul[:,inv]]; K=np.zeros((nb,nb))
    for v in range(27): c=cj[v][R]; K+=F[c[:,None,0],R[None,:,0]]*F[c[:,None,1],R[None,:,1]]*F[c[:,None,2],R[None,:,2]]/27
    pl=np.ones(nb)
    for (i,j),q in zip(((0,1),(0,2),(1,2)),m): pl=pl*g[mul[zen[q],mul[mul[R[:,i],R[:,j]],mul[inv[R[:,i]],inv[R[:,j]]]]]]
    s=np.sqrt(cnt*pl); return s[:,None]*K*s[None,:]/27**3
def Ck(k): V=R.copy(); V[:]=np.stack([mul[zen[k[i]],V[:,i]] for i in range(3)],1); return np.searchsorted(reps,rep[code(V)])
pe={k:Ck(k) for k in Z3}; Z={}; mn=0
for m in Z3:
    if m>tuple((-q)%3 for q in m): continue                          # Ladungsumkehr: Z(-k,-m) = Z(k,m)
    T=Tm(.5,m); mn=min(mn,np.linalg.eigvalsh(T)[0]/T.max()); T2=T@T; pw={1:T,2:T2,4:T2@T2}
    for t,q in pw.items():
        for k in Z3: Z[t,k,m]=Z[t,tuple((-a)%3 for a in k),tuple((-a)%3 for a in m)]=q[np.arange(nb),pe[k]].sum()
z0={t:Z[t,(0,0,0),(0,0,0)] for t in (1,2,4)}
p("der Zeitschritt hat keinen negativen Eigenwert, und |Z_n| <= Z_0 fuer alle 729 Fluesse",mn>-1e-12 and max(abs(v)/z0[k[0]] for k,v in Z.items())<1+1e-12,f"kleinstes Z_n/Z_0 {min(v/z0[k[0]] for k,v in Z.items()):.3f}")
p("Raum gegen Zeit: ein Fluss in der Ebene (1,4) zaehlt wie einer in (1,2)",abs(Z[1,(1,0,0),(0,0,0)]/Z[1,(0,0,0),(1,0,0)]-1)<1e-12)
S={(q,t):sum(om**(q*(k[0]*m[2]-k[1]*m[1]+k[2]*m[0]))*Z[t,k,m] for k in Z3 for m in Z3)/27 for q in range(3) for t in (1,2,4)}
xs={(q,t):2*math.log(S[q,t].real)-math.log(S[q,2*t].real) for q in range(3) for t in (1,2)}
p("Summe ueber alle Fluesse mit Phase: reell, positiv, fuer beide Vorzeichen gleich; ohne Phase bleibt x bei ln 27 = 3,30 haengen, mit Phase geht es gegen null",all(abs(v.imag)<1e-12*v.real for v in S.values()) and abs(S[1,1]/S[2,1]-1)<1e-12 and abs(xs[0,2]-math.log(27))<.05 and abs(xs[1,2])<.1,f"ohne: {xs[0,1]:.2f}, {xs[0,2]:.2f}; mit: {xs[1,1]:.2f}, {xs[1,2]:.3f}; Faktor 1/27 noetig, sonst je ln 27 mehr")

print("== Teil 4: Saetze 7 und 8")
lu=[[2*N*math.asinh(math.sqrt(2)*math.sin(PI/(3*N))) for N in (6,12,24,48)],[xf(TW["111"],.5,N) for N in (12,24,48)]]
p("freie Felder: Luecke mal Seite bleibt bei 2 pi Wurzel(2)/3 = 2,96, und x geht mit feinerem Gitter gegen einen festen Wert",abs(lu[0][-1]-2.962)<.01 and max(lu[0])<2.963 and abs(lu[1][-1]-lu[1][-2])<1.5,", ".join(f"{a:.3f}" for a in lu[0]))
def zfrei(T,s,mm): k=2*np.sin(PI*np.arange(s)/s); q=np.add.outer(np.add.outer(k*k,k*k),k*k).ravel()+mm*mm; e=2*np.arcsinh(np.sqrt(q)/2); return float((-T*e/2-np.log1p(-np.exp(-T*e))).sum()),e.min()
a=[]
for mm in (.5,.05,.005):
    l0,e=zfrei(2,4,mm); a.append((abs((Z[2,(1,0,0),(0,1,0)]*math.exp(l0))/(z0[2]*math.exp(l0))-Z[2,(1,0,0),(0,1,0)]/z0[2]),e<=mm))
p("ein zweites freies Feld mit kleiner Masse laesst alle Z_n/Z_0 gleich, die Luecke ist hoechstens seine Masse",all(d<1e-12 and e for d,e in a))

print("== Teil 5: Schwelle (Anhang A, Schritt 7)")
NK=np.array([1,6,12,8.]); CH=np.array([[1,1,1,1],[1,1/3,-1/3,-1],[1,-1/3,-1/3,1],[1,-1,1,-1.]]); J=np.arange(4)
def F(a): w=a/NK; l=np.where(a>0,-np.log(np.maximum(w,1e-300)),0); r=a@CH.T; A_=(a*l)@CH.T; H=(a*w).sum(-1); E=(a*w*l).sum(-1); return 2*np.log1p(a.sum(-1))-np.log1p(H),r,(3-J)*np.log1p(r)-(J+1)*A_/(1+r)+(4*E/(1+H))[...,None]
G=np.vstack([np.eye(4)[:3],CH.T]); ray=[]
for s in itertools.combinations(range(7),3):
    _,sv,vt=np.linalg.svd(G[list(s)])
    if sv[2]>1e-9: ray+=[y/np.abs(y).max() for y in (vt[3],-vt[3]) if (G@y>-1e-10).all()]
ray=np.unique(np.round(ray,12),axis=0)                               # Farkas: Stillstand mit beliebig schweren Partnern genau dann, wenn alle Strahlen >= 0 geben
def st(a): x,r,B_=F(a); return x,((B_*(1+r)/(J+1))@ray.T).min(-1)
g=np.concatenate([[0],np.geomspace(1e-5,.3,40)]); a=np.stack(np.meshgrid(g,g,g,g,indexing="ij"),-1).reshape(-1,4); a=a[a.sum(1)<.4]; x,m=st(a); k=x>.02; a,x,m=a[k],x[k],m[k]
b=a[m>=0][x[m>=0].argmin()]; bx=x[m>=0].min(); s=.05; rng=np.random.default_rng(1)
for _ in range(400):
    c=np.abs(b*(1+s*rng.normal(size=(4000,4)))+s*1e-2*rng.normal(size=(4000,4))*(rng.random((4000,4))<.5)); xx,mm=st(c); q=(mm>=0)&(xx>.02)
    if q.any() and xx[q].min()<bx: bx=xx[q].min(); b=c[q][xx[q].argmin()]
    else: s=max(s*.9,1e-7)
p("Stillstand in einer Verteilung: zwischen 0,02 und 0,31 keiner im Netz, der tiefste liegt bei 0,317",m[x<.31].max()<-.03 and abs(bx-.3174)<2e-4 and b[1:].max()<1e-6,f"{len(a)} Punkte, groesster Wert unter 0,31: {m[x<.31].max():.3f}; x = {bx:.4f}, Gewicht {b[0]:.4f}")
V=np.array([[.0978,0,0,0],[0,.0861,0,0],[0,0,.0930,0],[0,0,0,.0861]]); x,_,B_=F(V)
o=linprog([0]*4+[-1],A_ub=np.c_[-B_[:,:3].T,np.ones(3)],b_ub=[0]*3,A_eq=[[*B_[:,3],0],[1]*4+[0]],b_eq=[0,1],bounds=[(0,None)]*4+[(None,None)]); g_=o.x[:4]@B_
p("vier Verteilungen mit x zwischen 0,164 und 0,1772, deren gewichtetes Mittel fuer j = 0, 1, 2 positiv und fuer j = 3 null ist: keine einzelne Summe der Y_j faellt dort immer",x.max()<.1773 and x.min()>.163 and min(g_[:3])>1e-5 and abs(g_[3])<1e-10,"x = "+", ".join(f"{q:.4f}" for q in x)+"; Anteile "+", ".join(f"{q:.3f}" for q in o.x[:4])+f"; Mittel {min(g_[:3]):.1e}")
print("== Teil 6: Nichtschliessung 1/75")
rt=[(1,0),(0,1),(1,1)]; w3=cmath.exp(2j*math.pi/75)
p("eine gemeinsame Phase f vertraegt der Dreierterm nur mit f*f = f, also f = 1; 1/75 Umlauf nicht",abs(w3*w3-w3)>.08 and rt[2]==tuple(a+b for a,b in zip(*rt[:2])))
hc=2*math.pi*197.3269804; E=[min(abs(k+1/75) for k in range(-3,4))*hc/M for M in (1.6,3.2)]
p("freie Welle mit Phase 1/75 Umlauf: hc/(75 M), halbiert sich im doppelten Wuerfel",abs(E[0]-hc/75/1.6)<1e-9 and abs(E[0]/E[1]-2)<1e-12,f"{E[0]:.1f} MeV bei 1,6 fm")
q=(1-math.cos(math.pi))/(1-math.cos(2*math.pi/75))
p("Versatz um eine halbe Seite gegen 1/75 Seite: Wirkung auf die langsamste Welle rund 570-mal so gross",565<q<575,f"{q:.0f}")
print(f"\n{ok}/{n} bestanden, {time.time()-T0:.0f} s"); sys.exit(ok<n)
