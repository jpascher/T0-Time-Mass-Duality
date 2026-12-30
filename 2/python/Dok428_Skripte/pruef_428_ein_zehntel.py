#!/usr/bin/env python3
"""Pruefskript zu Dok. 428 (Ein Zehntel genuegt).
Teil 1  Satz 1: kleine Schritte, x < 0,059.             Teil 2  Satz 2: verschobene Kaesten, x < 0,2 (Bausteine, Zellrechnung, Weg, Gitter).
Teil 3  Wie hoch eine Schwelle liegen kann (Anhang B).  Teil 4  Was es bringt: Zahlen.
Teil 5  Starke Kraft (Satz 3, Anhang C).                Teil 6  Rechnung auf groben Gittern (Anhang D, liest gitter_ergebnisse.txt).
Teil 7  Zwei Wege, die nicht genuegen (Satz 4, Anhang E).  Teil 8  Was x misst (Saetze 5 und 6, Anhang F).
Teil 9  Glattheit und der fehlende Satz (Saetze 10 und 11, Anhang H).
Aufruf: python3 pruef_428_ein_zehntel.py   (numpy, scipy; unter zwei Minuten; mit gcc laeuft zusaetzlich die Intervallrechnung zelle_428.c)"""
import itertools, math, os, shutil, subprocess, sys, tempfile, time
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, least_squares, linprog, minimize
from scipy.special import iv, kn
HIER=os.path.dirname(os.path.abspath(__file__)); T0=time.time(); ln=math.log; l1=math.log1p; PI=math.pi; ok=n=0
def p(name,b,info=""):
    global ok,n; n+=1; ok+=bool(b); print(("[ok]  " if b else "[FEHLER]  ")+name+(": "+info if info else ""),flush=True)
rng=np.random.default_rng(428); XS=.0231257                        # Schwelle aus Dok. 425

print("== Teil 1: Satz 1, kleine Schritte")
d=lambda q: 2*l1(q)-l1(q*q)                                       # x eines Kastens mit einem einzigen uebrigen Zustand vom Gewicht q, Gleichung (428q)
def qx(x):
    lo,hi=0.,1.
    for _ in range(80): m=(lo+hi)/2; lo,hi=(m,hi) if d(m)<x else (lo,m)
    return hi
sig=lambda q: l1(q*q)+2*q*q*ln(1/q)/(1+q*q)
M=lambda q: (1+q)/(1-q)*((1+q*q)*l1(q)/q+q*ln(1/q))
w=[-9.]*4
for _ in range(20000):                                            # Zufallsspektren: Schritt 1 (Raumseite) und Schritt 2 (Zeitseite)
    e=np.exp(-rng.exponential(rng.choice([.3,1.5,4]),rng.integers(1,12))-rng.choice([1.,2.,4.])); R=e.sum(); H=(e*e).sum(); x=2*l1(R)-l1(H)
    if not 1e-8<x<.45: continue
    q=qx(x); h=rng.choice([1e-3,.05,.4,1.]); w[0]=max(w[0],R-q); f=e**(1+h); w[2]=max(w[2],qx(2*l1(f.sum())-l1((f*f).sum()))-q**(1+h))
    if q<.36: w[1]=max(w[1],(1+h)*l1(H)-l1((e**(2+2*h)).sum())-h*sig(q)); w[3]=max(w[3],l1(H)+2/(1+H)*(e*e*np.log(1/e)).sum()-sig(q))
p("Zufallsspektren: R <= q(x); eine Raumseite bringt hoechstens h(D+sigma(q)); die Zeitseite macht aus q hoechstens q^(1+h); S <= sigma",max(w)<1e-12,"groesste Verletzung "+", ".join(f"{a:.0e}" for a in w))
g=np.geomspace(1e-9,.2,3000); Mg=np.array([M(q) for q in g]); dq=lambda q: 2/(1+q)-2*q/(1+q*q)
p("M(q) = (D+sigma)/(q dD/dq) wie angegeben und wachsend; q dD/dq waechst bis 0,3",all(abs(M(q)-(d(q)+sig(q))/(q*dq(q)))<1e-9*M(q) for q in g[::97]) and np.all(np.diff(Mg)>0) and np.all(np.diff([q*dq(q) for q in np.linspace(1e-6,.3,2000)])>0))
qs=brentq(lambda q:3*M(q)-ln(1/q),.01,.1); q1=qx(.059); qh=q1*math.exp(2e-3*M(q1*1.01))
p("3M(q) = ln(1/q) bei q = 0,0306, x = 0,0594 (Lanciano, Bemerkung 3)",abs(qs-.0306)<5e-5 and abs(d(qs)-.0594)<5e-5,f"{qs:.5f}, {d(qs):.5f}")
p("x = 0,059: q = 0,03042, 3M = 3,482 gegen ln(1/q) = 3,493; fuer h <= 1/1000 deckt der Abstand alle Glieder mit h^2",abs(q1-.03042)<5e-6 and abs(3*M(q1)-3.482)<1e-3 and abs(ln(1/q1)-3.493)<1e-3 and 1.001*3*M(qh)<ln(1/q1),f"{1.001*3*M(qh):.4f} < {ln(1/q1):.4f}")
p("in Gewichten: 2,9 % genuegen immer; eine Raumseite verkleinert ln(1/q) bei 3 % um hoechstens 1,16 h",2*l1(.029)<.059 and abs(M(.03)-1.16)<.005,f"x <= {2*l1(.029):.4f}, M = {M(.03):.3f}")
def lnZ(T,S,m2,J=()):                                             # freies Gitterfeld in vier Dimensionen; J nicht leer: halbe Zeit T/2 und halbe Verschiebung in den Richtungen J
    k=[4*np.sin(PI*np.arange(s)/s)**2 for s in S]; E=2*np.arcsinh(np.sqrt(m2+np.add.outer(np.add.outer(k[0],k[1]),k[2]))/2); t=T if J==() else T//2; ph=np.ones(E.shape)
    for j in J or (): sh=[1,1,1]; sh[j]=S[j]; ph=ph*((-1.)**np.arange(S[j])).reshape(sh)
    return float(-t*E.sum()/2-np.log1p(-ph*np.exp(-t*E)).sum())
D=lambda t,S,m2: 2*lnZ(t,S,m2)-lnZ(2*t,S,m2)
def umlauf(q,h):                                                  # drei Raumschritte, ein Zeitschritt
    x=d(q)
    for _ in range(3): x+=h*(x+sig(qx(x)))
    return qx(x)**(1+h)
b=[]
for m2 in (2.,3.,4.,6.,9.):
    for L in (2,3,4,5,6):
        if D(L,(2*L,)*3,m2)>=.0231: continue
        for h in (1/L,2/L): t_=round(L*(1+h)); b.append(qx(D(t_,(2*t_,)*3,m2))<=umlauf(qx(D(L,(2*L,)*3,m2)),h)*(1+1e-9))
p("Gegenprobe am freien Gitterfeld mit Masse: ein Umlauf haelt sich an die Schranke",len(b)>=8 and all(b),f"{len(b)} Faelle")
def kette(L,x,N=4000):                                            # y - y1 waechst mindestens wie t
    y=ln(1/qx(x)); y1=ln(1/q1); y0=y; t_=L; g=True
    for _ in range(N): h=1/t_; y=-ln(umlauf(math.exp(-y),h)); t_+=1; g&=y-y1>=t_/L*(y0-y1)*(1-1e-9)
    return g
p("Folge der Umlaeufe ab L = 1000: ln(1/q) - ln(1/q1) waechst mindestens wie t, daraus die Luecke in Satz 1",all(kette(1000,x) for x in (.058,.04,.0231)))

print("== Teil 2: Satz 2, verschobene Kaesten")
P4=np.array(list(itertools.product(range(-2,3),repeat=4)),float); G4=np.concatenate([P4,P4+.5])*2                        # Einheit L: Seiten 2, dazu der Punkt (1,1,1,1)
r=np.sort((G4**2).sum(1)); k=G4[abs((G4**2).sum(1)-4)<1e-9]; nur=lambda v: (v==0).sum()
p("vierundzwanzig gleich lange kuerzeste Wege der Laenge 2L: 16 schraege, 6 um den Raum, 2 durch die Zeit",r[0]==0 and r[1]==4 and len(k)==24 and sum(nur(v)==0 for v in k)==16 and sum(v[0]==0 for v in k)==6 and sum(abs(v[0])==2 for v in k)==2)
sk=np.array(sorted(np.round(k@k.T,9).ravel())); D4=np.array([v for v in itertools.product((-1,0,1),repeat=4) if sum(a*a for a in v)==2],float)
p("die Punkte bilden das Gitter D4: dieselben Winkel zwischen den 24 kuerzesten Wegen, und sie erzeugen alle Punkte",np.allclose(sk,np.array(sorted((2*D4@D4.T).ravel()))) and abs(abs(np.linalg.det(np.array([[2,0,0,0],[0,2,0,0],[0,0,2,0],[1,1,1,1.]])))-8)<1e-9 and all(np.allclose(np.round(np.linalg.solve(np.array([[2,0,0,0],[0,2,0,0],[0,0,2,0],[1,1,1,1.]]).T,v)),np.linalg.solve(np.array([[2,0,0,0],[0,2,0,0],[0,0,2,0],[1,1,1,1.]]).T,v)) for v in k))
def halb2(sch): P=np.array([(2*m+(j%2)*sch,j) for m in range(-3,4) for j in range(-3,4)],float); r=np.hypot(*P.T); return P[abs(r-r[r>0].min())<1e-9],P
A_,B_=halb2(0),halb2(1); dreh=lambda P: {(round(-y,6),round(x,6)) for x,y in P if max(abs(x),abs(y))<2.5}; pt=lambda P: {(round(x,6),round(y,6)) for x,y in P if max(abs(x),abs(y))<2.5}
p("Bild mit einer Raumrichtung: zwei kuerzeste Wege links, vier rechts; nur rechts laesst eine Vierteldrehung das Muster gleich",len(A_[0])==2 and len(B_[0])==4 and dreh(B_[1])==pt(B_[1]) and dreh(A_[1])!=pt(A_[1]))
a=max(abs(lnZ(T,S,.6,J)-lnZ(S[j],tuple(T if i==j else s for i,s in enumerate(S)),.6,J)) for T,S in ((8,(12,4,8)),(4,(8,12,8)),(12,(8,8,4))) for J in ((0,),(1,),(0,1),(0,2),(0,1,2)) for j in J)
p("Z^J ist symmetrisch unter dem Tausch von T und s_j, j aus J (freies Feld, vier Dimensionen)",a<1e-8,f"{a:.0e}")
def spin(t,S,v,q=2,b_=.35):                                       # mit Wechselwirkung: q Zustaende je Platz, Raum S (zwei Richtungen), Spur(T^t mal Verschiebung v)
    N=S[0]*S[1]; C=np.array(list(itertools.product(range(q),repeat=N))).reshape(-1,*S); eq=sum(((C==np.roll(C,1,1+i))*(1 if S[i]>1 else 0)).sum((1,2)) for i in (0,1)); F=C.reshape(len(C),N); K=np.exp(b_*(F[:,None,:]==F[None,:,:]).sum(2)); V=np.exp(b_/2*eq); A=V[:,None]*K*V
    ix=(np.roll(C,v,(1,2)).reshape(len(C),N)*q**np.arange(N)[::-1]).sum(1); return ln(np.trace(np.linalg.matrix_power(A,t)[:,ix]))
a=[abs(spin(2,(2,2),(1,0))-spin(1,(4,2),(2,0))),abs(spin(2,(2,2),(1,1))-spin(1,(4,2),(2,1))),abs(spin(3,(2,2),(1,1))-spin(1,(6,2),(3,1))),abs(spin(3,(4,1),(2,0),3)-spin(2,(6,1),(3,0),3))]
p("dasselbe mit Wechselwirkung (Ising in drei Dimensionen, Potts mit drei Zustaenden)",max(a)<1e-9,f"{max(a):.0e}")
def bahnen(s,d4=False):                                           # kleinste Vielfachheit je Klasse, Mittel des Vorzeichens (-1)^(Summe in J), |J| = j; auf D4 sind n und n+(s/2,s/2,s/2) derselbe Impuls
    N=[10**9]*4; chi=np.zeros((4,4))
    for m in itertools.combinations_with_replacement(range(s),3):
        B={tuple((v*x)%s for v,x in zip(V,P)) for P in itertools.permutations(m) for V in itertools.product((1,-1),repeat=3)}; k=sum(x%2 for x in m)
        if d4: B={min(v,tuple((x+s//2)%s for x in v)) for v in B}
        if len(B)<N[k]: N[k]=len(B); chi[:,k]=[sum((-1)**sum(x[i] for i in range(j)) for x in B)/len(B) for j in range(4)]
    return N,chi
CHI=np.array([[1,1,1,1],[1,1/3,-1/3,-1],[1,-1/3,-1/3,1],[1,-1,1,-1]]); NK=np.array([1,6,12,8.])
B={s:bahnen(s) for s in (6,8,12,16)}
p("Vielfachheiten 1, 6, 12, 8 und die Vorzeichen in r_0 bis r_3, wenn die Seite durch 4 teilbar ist; bei 6 sind sie kleiner",all(B[s][0]==[1,6,12,8] and abs(B[s][1]-CHI).max()<1e-12 for s in (8,12,16)) and B[6][0]!=[1,6,12,8],f"Seite 6: {B[6][0]}")
p("auf dem Gitter D4 muss die Raumseite durch 8 teilbar sein, L also durch 4",bahnen(8,True)[0]==[1,6,12,8] and bahnen(16,True)[0]==[1,6,12,8] and bahnen(12,True)[0][3]==4,f"Seite 12: {bahnen(12,True)[0]}")
Y=lambda J,T,S,m2: lnZ(T,S,m2,J or None)-.5*lnZ(T,S,m2); a=[]; u=[]
for m2,s,s1 in ((.1,8,12),(.5,12,16),(1.,8,12)):                  # ein Umlauf: erst die Seiten aus J, dann T, dann die uebrigen
    h=s1/s-1
    for J in ((),(0,),(0,1),(0,1,2)):
        k=len(J); box=[s]*3; y0=Y(J,s,box,m2); tau=Y(J,s1,box,m2)-y0; f=y0+(k+1)*tau
        for m,j in enumerate(J,1): b2=list(box); b2[j]=s1; f+=(k+1-m)*(Y(J,s1,b2,m2)-Y(J,s,b2,m2)-Y(J,s1,box,m2)+Y(J,s,box,m2)); a.append(abs(Y(J,s,b2,m2)-Y(J,s1,box,m2))); box=b2
        a.append(abs(f-Y(J,s1,box,m2)))
        for j in range(k,3): b2=list(box); b2[j]=s1; u.append(Y(J,s1,b2,m2)-(1+h)*Y(J,s1,box,m2)-.5*((1+h)*lnZ(s,b2,m2)-lnZ(s1,b2,m2))); box=b2
p("ein Umlauf auf dem Gitter (Schritt 11): Zeitschritte und gemischte Differenzen gehen genau auf, die uebrigen Raumseiten als Ungleichung",max(a)<1e-9 and max(u)<1e-12,f"Gleichungen auf {max(a):.0e}, kleinster Abstand der Ungleichungen {-max(u):.0e}")
CS=np.array([[1,.22,.11,-.04],[1,.04,.02,.11],[1,.14,.57,.02]]); BS=np.array([1.15,1.15,1.25]); C=CS.sum(1); JF=np.arange(1,5)
def VG(w,n_,k):                                                   # genaues V_a und dV_a/du eines Spektrums (Gewichte, Vielfachheiten, Klassen); dazu Klassengewichte und H
    l=-np.log(w); c=CHI[:,k]*n_; r=c@w; A=c@(w*l); H=(n_*w*w).sum(); E=(n_*w*w*l).sum(); y=np.log1p(r)-.5*l1(H); f=(3-np.arange(4))*np.log1p(r)-JF*A/(1+r)+4*E/(1+H); return CS@y,CS@f,np.bincount(k,n_*w,4),H
s1=s2=-9.
for _ in range(12000):
    m=rng.integers(1,9); k=rng.integers(0,4,m); w_=np.exp(-rng.exponential(2,m)-rng.uniform(1.5,6)); n_=NK[k]*rng.integers(1,4,m)
    if (n_*w_).sum()>.26: continue
    V,G,a_,H=VG(w_,n_,k); i=a_>0; Ve,Ge,_,He=VG(a_[i]/NK[i],NK[i],np.arange(4)[i]); eta=.5*(l1(He)-l1(H)); r=CHI@a_
    gk=np.array([(CS[a]*JF/(1+r))@CHI for a in range(3)]); GeH=Ge+4*C*((a_[i]**2/NK[i]*np.log(NK[i]/a_[i])).sum()*He/(1+He)); s1=max(s1,abs(V-Ve-C*eta).max()); s2=max(s2,(G-GeH+2*eta*(gk[:,i]*NK[i]/a_[i]).min(1)).max())
p("Zufallsspektren: gleiche Gewichte je Klasse sind der unguenstigste Fall; bei ungleichen ist V um C eta groesser, dV/du um 2 eta min g N/a kleiner",s1<1e-12 and s2<1e-12,f"{s1:.0e}, {s2:.0e}")
m=-9.; m3=-9.
for _ in range(30000):
    a_=rng.dirichlet([.4]*4)*rng.uniform(0,.13); H=(a_*a_/NK).sum()*rng.uniform(0,1); y=np.log1p(CHI@a_)-.5*l1(H)
    if y[0]>0 and 2*y[0]<.21: m=max(m,((CS@y)/BS).max()/(2*y[0])); m3=max(m3,-y[3]/y[0])
p("Anfang: -Y_3 <= 1,3 Y_0 und W <= 0,692 x, also W < 0,139 aus x < 0,2",m<=.692+1e-9 and m3<1.3 and .692*.2<.139,f"groesstes W/x {m:.4f}, groesstes -Y_3/Y_0 {m3:.3f}")
# --- Zellrechnung (Schritt 9): V und dV/du in Zellen der vier Klassengewichte; RD deckt die Rundung (unter 300 Rechnungen mit Zahlen unter 700, Fehler < 3e-11)
N=NK[:,None]; RD=1e-10; CP=np.maximum(CHI,0); CM=np.minimum(CHI,0); QA=C/BS
def V12(L,U):
    rl=CP@L+CM@U; rh=CP@U+CM@L; ll=np.log1p(rl); lh=np.log1p(rh); cp=np.maximum(CS,0); cm=np.minimum(CS,0)
    return rl,rh,(cp@ll+cm@lh-.5*np.outer(C,np.log1p((U*U/N).sum(0)))-RD)/BS[:,None],(cp@lh+cm@ll-.5*np.outer(C,np.log1p((L*L/N).sum(0)))+RD)/BS[:,None]
def schranke(L,U,Wend,LIP,m0=1e-4):
    rl,rh,Vl,Vh=V12(L,U); wl=Vl.max(0); wh=Vh.max(0); rm=.5*(rl+rh)[:3]; f=CS[:,:3]*np.array([3,2,1]); t=1/(1+rm); G=f@(np.log1p(rm)-rm*t); il=1/(1+rl); ih=1/(1+rh)
    lU=np.log(N/np.maximum(U,1e-300)); lL=np.log(N/np.maximum(L,1e-300)); m=U/N; ub=np.full(L.shape[1],-9.); e0=np.maximum(0,(Wend-wh)/QA.max())
    for a in range(3):
        y=(CS[a]*JF)[:,None]*CHI; g=np.maximum(y,0).T@ih+np.minimum(y,0).T@il; e=(f[a][:,None]*CHI[:3]).T@t                  # g von unten, ln(1+r) durch die Tangente in der Mitte
        fa=2*(g/np.maximum(m,1e-12)).min(0)/BS[a]-LIP*QA.max(); s=((g<=4*C[a]*m)|(m>.367)|(g<4*C[a]*m*(3-2*lU))).any(0)|(fa<0)     # Voraussetzungen: fallend in w, konvex in a_k
        G1=(G[a]+np.maximum(L*(e-lL*(g-4*C[a]*L/N)),U*(e-lU*(g-4*C[a]*m))).sum(0)+RD)/BS[a]; et=e0.copy(); nie=np.zeros(L.shape[1],bool)
        for c in range(3):
            if c!=a:
                df=Vl[c]-Vh[a]-m0
                if QA[c]>=QA[a]: nie|=df>0
                else: et=np.maximum(et,df/(QA[a]-QA[c]))
        ub=np.maximum(ub,np.where(nie,-9.,np.where(s,9.,G1-fa*et)))
    return wl,wh,ub
def zellen(rm=.26,k=8): e=np.linspace(0,rm,k+1); return (np.stack([x.ravel() for x in np.meshgrid(*[q]*4,indexing="ij")]) for q in (e[:-1],e[1:]))
def teile(l,u): dd=np.argmax((u-l)*np.array([1.6,1,.8,.8])[:,None],0); j=np.arange(l.shape[1]); mi=.5*(l+u); u1=u.copy();u1[dd,j]=mi[dd,j];l2=l.copy();l2[dd,j]=mi[dd,j]; return np.concatenate([l,l2],1),np.concatenate([u1,u],1)
def beweis(xs,ys,W0,rm=.26,maxz=3e7):
    """In {xs[0] <= W <= W0, r <= rm} faellt jede (fast) groesste Zahl V_a/b_a mindestens mit dem Tempo mu(W) (Streckenzug); auf r = rm ist W > W0."""
    xs=np.array(xs);ys=np.array(ys); s=xs[ys.argmax()]; LIP=abs(np.diff(ys)/np.diff(xs)).max(); mu=lambda a,b: np.where((a<=s)&(b>=s),ys.max(),np.maximum(np.interp(a,xs,ys),np.interp(b,xs,ys))); L,U=zellen(rm); z=0
    for _ in range(70):
        i=L.sum(0)<=rm+RD; L=L[:,i];U=U[:,i]; z+=L.shape[1]
        if not L.shape[1]: return True,z
        if z>maxz: return False,z
        neu=[]
        for q in range(0,L.shape[1],200000):
            l=L[:,q:q+200000];u=U[:,q:q+200000]; wl,wh,ub=schranke(l,u,xs[0],LIP); weg=(wl>W0)|(wh+QA.max()*.05<xs[0])|((ub<=-mu(np.clip(wl,xs[0],W0),np.clip(wh,xs[0],W0)))&(u.sum(0)<rm-RD)); neu.append(teile(l[:,~weg],u[:,~weg]))
        L=np.concatenate([x[0] for x in neu],1);U=np.concatenate([x[1] for x in neu],1)
    return False,z
def xgrenze(w_,x1,rm=.26):                                        # aus W <= w_ folgt x < x1
    L,U=zellen(rm)
    for _ in range(60):
        wl=V12(L,U)[2].max(0); i=(L.sum(0)<=rm)&(2*np.log1p(U.sum(0))>=x1)&(wl<=w_); L=L[:,i];U=U[:,i]
        if not L.shape[1]: return True
        if L.shape[1]>2e6: return False
        L,U=teile(L,U)
    return False
a=-9.;b_=9.
for _ in range(300):                                              # Zellenschranke gegen Zufallsspektren in Zufallszellen
    Lz=rng.dirichlet([.5]*4)*rng.uniform(.005,.2); Uz=Lz+rng.uniform(0,.01,4); wl,wh,ub=schranke(Lz[:,None],Uz[:,None],.0055,0.)
    for _ in range(10):
        a_=rng.uniform(Lz,Uz); mu_=rng.integers(1,3,4) if rng.random()<.5 else np.ones(4); V,G,_,H=VG(a_/NK/mu_,NK*mu_,np.arange(4)); w_=(V/BS).max(); akt=V/BS>=w_-1e-12
        if w_>=.0055: a=max(a,(G/BS)[akt].max()-ub[0]); b_=min(b_,w_-wl[0])
p("Zellenschranke gegen Zufallsspektren in Zufallszellen: nie verletzt",a<=0 and b_>=0,f"kleinster Abstand {-a:.1e} und {b_:.1e}")
XT=[.0055,.0070,.0095,.013,.018,.024,.030,.040,.050,.060,.070,.080,.090,.100,.110,.120,.130,.1384,.145,.150,.155,.160]; YT=[.0201,.0242,.0305,.0382,.0477,.0574,.0652,.0749,.0814,.0852,.0865,.0858,.0830,.0782,.0710,.0621,.0515,.0415,.0327,.0252,.0155,.0045]
t=time.time(); r=beweis(XT,YT,.155); p("Zellrechnung: fuer 0,0055 <= W <= 0,155 faellt W mindestens mit dem Tempo mu(W); auf r_0 = 0,26 ist W > 0,155",r[0] and r[1]>1.2e7,f"{r[1]} Zellen, {time.time()-t:.0f} s; W = 0,155 entspricht x = {.155/.692:.3f}")
WT=[.0055,.013,.03,.05,.07,.09,.11,.13,.145,.155]; MT=[.020,.038,.065,.081,.086,.083,.071,.051,.032,.015]                    # Tabelle in Schritt 9
p("die Tabelle in Schritt 9 liegt nirgends ueber dem gerechneten Tempo",all(np.interp(x,WT,MT)<=np.interp(x,XT,YT) for x in np.linspace(.0055,.155,3000)))
p("aus W <= 0,140 / 0,0236 / 0,0095 / 0,0055 folgt x < 0,37 / 0,059 / 0,0231 / 0,0137",xgrenze(.14,.37) and xgrenze(.0236,.059) and xgrenze(.0095,.0231) and xgrenze(.0055,.0137))
K0=.005; x0=.2                                                    # ein grober Umlauf mit h = 0,005 von 2L aus
for _ in range(3): x0+=K0*(x0+sig(qx(x0)))
x0=d(qx(x0)**(1+K0))
def faktor(von,bis,ab=1e-4):                                      # e^(Integral dW/(mu-ab)) mit der Tabelle aus Schritt 9
    P=sorted({von,bis,*[x for x in WT if bis<x<von]}); u=0
    for a_,b_ in zip(P[:-1],P[1:]): ma,mb=(np.interp(v,WT,MT)-ab for v in (a_,b_)); u+=(b_-a_)/ma if abs(ma-mb)<1e-12 else (b_-a_)/(mb-ma)*ln(mb/ma)
    return (1+K0)*math.exp(u)
FA=[faktor(.692*x0,w_) for w_ in (.0236,.0095,.0055)]
p("Weg: nach hoechstens 6-, 8-, 9-facher Groesse ist x < 0,059, < 0,0231, < 0,0137; am Anfang x <= 0,2022, W <= 0,140",x0<.2022 and .692*x0<.140 and FA[0]<6 and FA[1]<8 and FA[2]<9,"Faktoren "+", ".join(f"{v:.2f}" for v in FA))
p("Luecke in jedem Wuerfel ab 2L groesser als 0,15 hbar c/L: am Ende nach Satz 1, unterwegs aus x < 0,37",qx(.0137)<.007 and ln(.0304/.007)/9>.16 and qx(.37)<.24 and ln(1/.24)/9>.15,f"{ln(.0304/.007)/9:.3f} und {ln(1/.24)/9:.3f}")
b=[]
for _ in range(200):                                              # Schritt 12 an Zufallsfunktionen mit logarithmischer Spitze: Gleichung fuer B(2b)-4B(b) und Schranke
    c=rng.normal(size=6); e_=10**rng.uniform(-6,-1); F=lambda x,y: c[0]*x*y*ln(x*x+y*y+e_)+c[1]*math.sin(3*x+c[2]*y)+c[3]*x*y+c[4]*x*x*y*y+c[5]*math.cos(5*y); K_=5; hh=1/2**K_; G=np.array([[F(i*hh,j*hh) for j in range(2**K_+1)] for i in range(2**K_+1)])
    c2=max(max(abs(G[2*q:]-2*G[q:-q]+G[:-2*q]).max(),abs(G[:,2*q:]-2*G[:,q:-q]+G[:,:-2*q]).max())/(q*hh)**2 for q in (2**i for i in range(K_))); B1=G[1,1]-G[1,0]-G[0,1]+G[0,0]; B2=G[2,2]-G[2,0]-G[0,2]+G[0,0]
    de=lambda j: G[2,j]-2*G[1,j]+G[0,j]; ep=lambda i: G[i,2]-2*G[i,1]+G[i,0]; b+=[abs(B2-4*B1-(de(2)-de(0)+2*ep(1)-2*ep(0)))<1e-12,abs(B1)<=abs(G[-1,-1]-G[-1,0]-G[0,-1]+G[0,0])/4**K_+1.5*K_*c2*hh*hh]
p("gemischte Differenz (Schritt 12): Gleichung und Schranke",all(b),f"{len(b)//2} Zufallsfunktionen")
def gitter(L,X=1/64,x_=.37):                                      # Schritt 13: Fehler je Umlauf in W ist <= Err*h^2; h Vielfaches von 4/(2L), 2^K h zwischen X/2 und X
    K=int(math.floor(math.log2(X/(2/L))))-1; h=X/2**K; x=x_
    for _ in range(3): x+=((1+K0)*(1+X)-1)*(x+sig(qx(x)))
    r=qx(x); e=math.e; A1=(1+K0)*r/(e*K0); A2=(1+K0)**2*(2/(e*K0))**2*r; CY=A2/(1-r)+(A1/(1-r))**2+2*r*A2; CF=4*r*A2; sY=max(-l1(-r)+.5*l1(r*r),l1(r)); EY=1.5*K*CY+4*sY/(X/2)**2; EF=1.5*K*CF+sig(r)/(X/2); E2=.5*A2/(1-r)+1.1*(A1/(1-r))**2+r*A2
    er=[(k+1)*E2+sum(range(1,k+1))*EY+.5*sum(range(k+1,4))*1.001*EF+(3.1*sY+3*((k+1)*(A1/(1-r)+r*A1)+1) if k<3 else 0) for k in range(4)]; return h,r,A2,max(sum(abs(c)*v for c,v in zip(cc,er))/b_ for cc,b_ in zip(CS,BS))
h,r,A2,Err=gitter(1e12)
p("Gitter (Schritt 13): R <= 0,27, Summe w ln^2(1/w) <= 6000, Fehler je Umlauf hoechstens 2 10^6 h^2, ab 10^12 Abstaenden unter 1 % des Gewinns",r<=.27 and A2<6000 and Err<=2.0e6 and 2e-12<=h<1.6e-11 and Err*h<.01*.02,f"R <= {r:.4f}, Summe <= {A2:.0f}, {Err:.2e} h^2, h = {h:.1e}")
W=lambda s,m2: max((CS@np.array([Y(J,s,(s,)*3,m2) for J in ((),(0,),(0,1),(0,1,2))]))/BS); b=[]
for m2 in (.8,1.2,1.7,2.5): v=[W(s,m2) for s in (4,8,12,16)]; b+=[v[i+1]<v[i] for i in range(3) if v[i]<.155]
p("Gegenprobe am freien Gitterfeld: unter 0,155 ist W im groesseren Wuerfel kleiner",len(b)>=5 and all(b),f"{len(b)} Faelle")
if shutil.which("gcc"):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["gcc","-O2","-ffp-contract=off","-o",tmp+"/zelle",os.path.join(HIER,"zelle_428.c"),"-lm"],check=True)
        a_=subprocess.run([tmp+"/zelle",*"3 .22 .11 -.04 1.15 .04 .02 .11 1.15 .14 .57 .02 1.25 bew .1484 0 .26 .002 0 0".split()],capture_output=True,text=True).stdout
        p("zweite Rechnung mit Intervallen, jede Rundung nach aussen: W faellt fuer W <= 0,148 (r_0 zwischen 0,002 und 0,26)","JA" in a_,a_.split("JA, ")[-1].split(",")[0])
else: print("        (kein C-Uebersetzer: Intervallrechnung zelle_428.c uebersprungen)")

print("== Teil 3: Wie hoch eine Schwelle liegen kann (Anhang B)")
def zp(S): k=[4*np.sin(PI*(np.arange(s//2)+.5)/s)**2 for s in S]; return float(np.log(np.add.outer(np.add.outer(np.add.outer(k[0],k[1]),k[2]),k[3])).sum())
def zs(T,S): k=[4*np.sin(PI*(np.arange(s//2)+.5)/s)**2 for s in S]; E=2*np.arcsinh(np.sqrt(np.add.outer(np.add.outer(k[0],k[1]),k[2]).ravel())/2); return float((T*E/2+np.log1p(np.exp(-T*E))).sum()),E.min()
a=max(abs(zp((T,*S))-zs(S[j],[T if i==j else s for i,s in enumerate(S)])[0]) for T,S in ((4,(6,8,10)),(12,(6,6,4)),(2,(14,8,6))) for j in range(3)); a=max(a,abs(zp((4,6,8,10))-zs(4,(6,8,10))[0]))
m_=np.arange(16)+.5; e=np.exp(-PI*np.sqrt(np.add.outer(np.add.outer(m_*m_,m_*m_),m_*m_)).ravel()); xg=float(2*np.log1p(e).sum()-np.log1p(e*e).sum()); v=[(2*zp((L,2*L,2*L,2*L))-zp((2*L,)*4),2*L*zs(2,(2*L,)*3)[1]) for L in (8,16,24)]
p("Gegenbeispiel: in allen vier Richtungen das Produkt der 1 + e^(-TE); x geht gegen 0,166, die kleinste Energie mal Raumseite gegen Wurzel(3) pi",a<1e-9 and abs(xg-.166)<5e-4 and abs(v[2][0]-xg)<2e-3 and abs(v[2][1]-math.sqrt(3)*PI)<.02,f"{a:.0e}; "+", ".join(f"{x:.4f}" for x,_ in v)+f"; Grenzwert {xg:.4f}")
p("zwei gleich schwere Vakua: x = ln 2 = 0,69",abs(d(1.)-ln(2))<1e-15 and abs(ln(2)-.69)<.005)
def fk(w_,n_,k): l=-np.log(w_); c=CHI[:,k]; r=c@(n_*w_); A=c@(n_*w_*l); H=(n_*w_*w_).sum(); E=(n_*w_*w_*l).sum(); return 2*l1(r[0])-l1(H),(3-np.arange(4))*np.log1p(r)-JF*A/(1+r)+4*E/(1+H)
l=60.; gg=lambda a_: fk(np.array([.194,*[math.exp(-l)]*3]),np.array([1,*(np.maximum(a_,0)*math.exp(l))]),np.arange(4))
o=minimize(lambda a_:-min(gg(a_)[1][:3])*10,np.array([.3,.2,.05])/l*1.2,constraints=[dict(type="eq",fun=lambda a_:gg(a_)[1][3]*10)],bounds=[(0,1)]*3,method="SLSQP",options=dict(maxiter=500,ftol=1e-13)); x,F=gg(o.x)
p("Stillstand bei x = 0,33: ein ruhender Zustand mit Gewicht 0,194, dazu schwere mit zusammen 1 %; Schritt 7 gibt fuer j = 0, 1, 2 nichts Negatives, fuer j = 3 null",min(F[:3])>1e-6 and abs(F[3])<1e-7 and abs(x-.334)<.003 and abs(np.maximum(o.x,0).sum()-.01)<.003,f"x = {x:.4f}, schwere {np.maximum(o.x,0).sum():.3f}")
def grenzfall(w_):                                                # Partner beliebig schwer: nur a_k ln(N_k/a_k) =: u_k zaehlt; groesstes kleinstes f_0, f_1, f_2 bei f_3 = 0
    H=w_*w_; E=H*ln(1/w_); c=(3-np.arange(4))*l1(w_)-JF*w_*ln(1/w_)/(1+w_)+4*E/(1+H); A=JF[:,None]*CHI/(1+w_); r=linprog([0]*4+[-1],A_ub=np.c_[A[:3],np.ones(3)],b_ub=c[:3],A_eq=[[*A[3],0]],b_eq=[c[3]],bounds=[(0,None)]*4+[(None,None)]); return -r.fun
wg=brentq(grenzfall,.1,.3); p("im Grenzfall beliebig schwerer Partner: x = 0,317",abs(d(wg)-.317)<1e-3,f"Gewicht {wg:.4f}, x = {d(wg):.4f}")
p("die Rechnung zu Satz 2 traegt bis x = 0,22",.692*.22<.155 and .155/.692<.23,f"{.155/.692:.3f}")

print("== Teil 4: Was es bringt")
FM=.472/1.160; LE=[(3.405,1),(5.855,1),(4.894,5),(6.788,5),(5.276,1),(6.32,5),(6.065,3)]; TH=math.sqrt(3/(2*PI)); mg=np.linspace(6.81,45,1200); TC=.7457/1.160; FT=.472/.7457     # Massen und Tc in Einheiten der Strangenergie, 1/Tc in fm (Dok. 425)
trap=lambda y,x: float(((y[1:]+y[:-1])*np.diff(x)).sum()/2); VE=np.array([math.sqrt(a*a+b*b+c*c) for a,b,c in itertools.product(range(-4,5),repeat=3) if a or b or c]); Fv=lambda ms: float((2*ms/(4*PI*VE**2)*(1+1/(ms*VE))*np.exp(-ms*VE)).sum())
def Pd(T): return sum(g_*(m/T)**2/(2*PI**2)*sum(kn(2,j*m/T)/j**2 for j in range(1,4)) for m,g_ in LE)+1.6*trap((2*PI/3)**3*TH**3/mg**4*(mg/T)**2/(2*PI**2)*kn(2,mg/T)*np.exp(mg/TH),mg)
def E0(l): e=math.sqrt(l*l-2*PI/3)-2.21/l**7; return e-2.573*math.exp(-math.sqrt(3)*e*l)
xsp=lambda L: 16*Pd(FM/L)-Pd(FM/L/2)+2*Fv(2*L/FM*E0(L/FM)); xth=lambda L: 16*1.08*Pd(FT/L*TC)-Pd(FT/L*TC/2)+2*Fv(2*math.sqrt(5.90-5.62*(FT/L)**2)/(FT/L)**2); xm=lambda L: math.sqrt(xsp(L)*xth(L)); orte=[brentq(lambda L:xm(L)-s,.745,1.1) for s in (XS,.059,.2)]
p("Abschaetzung aus Dok. 425 (Mittel zweier Wege): x = 0,0231 / 0,059 / 0,2 bei L = 0,93 / 0,86 / 0,78 fm",all(abs(a-b)<.005 for a,b in zip(orte,(.93,.86,.78))),", ".join(f"{a:.3f}" for a in orte))
p("x = 0,14 bei 0,8 fm und 0,011 bei 1 fm; x faellt ungefaehr mit der elften Potenz von L",abs(xm(.8)-.14)<.005 and abs(xm(1.)-.011)<5e-4 and abs(ln(xm(1.)/xm(.8))/ln(1.25)+11)<.7,f"{xm(.8):.4f}, {xm(1.):.4f}, Potenz {ln(xm(1.)/xm(.8))/ln(1.25):.1f}")
p("die neue Schwelle liegt fast neunmal so hoch; bei 1 fm darf die Rechnung um das Achtzehnfache irren",8.5<.2/XS<9 and abs(.2/.011-18)<.5,f"{.2/XS:.2f}, {.2/.011:.1f}")
p("Zeitseite durch den Halbmesser des eigenen Torus des leichtesten Gluonsystems: 7,8 und 6,5",abs(orte[0]/FM*3.405-7.8)<.06 and abs(orte[2]/FM*3.405-6.5)<.06,f"{orte[0]/FM*3.405:.2f}, {orte[2]/FM*3.405:.2f}")
hc=.1973270; en=[ln(1/qx(s))*hc/L for s,L in ((XS,.93),(.2,.8))]; p("leichtester erlaubter Zustand in dem einen Kasten: rund 1 GeV, jetzt rund 0,5 GeV",abs(en[0]-1)<.1 and abs(en[1]-.5)<.06,f"{en[0]:.2f}, {en[1]:.2f} GeV")
p("gesicherte Luecke in jedem groesseren Raum nach Satz 2: 0,15 hbar c/L = 37 MeV bei L = 0,8 fm",abs(.15*hc/.8*1000-37)<.05,f"{.15*hc/.8*1000:.2f} MeV")
p("in Gewichten: 1,1 % genuegen immer fuer 0,0231, 10 % fuer 0,2; 11 % genuegen nicht immer",2*l1(.011)<XS and 2*l1(.10)<.2 and 2*l1(.11)-l1(1100*1e-8)>.2,f"{2*l1(.011):.4f}, {2*l1(.1):.4f}, {2*l1(.11)-l1(1100*1e-8):.4f}")
k3=(np.array(list(itertools.product(range(-9,10),repeat=3)))**2).sum(1); kn3=PI*np.sqrt(k3[k3>0]); t3=lambda t: sum(math.exp(-PI/137.035999*k*k*t) for k in range(-200,201))     # Licht: Wellen mit zwei Schwingungsrichtungen, E L/(hbar c) = pi |n|, und der elektrische Fluss um den Kasten wie in Dok. 425
xli=-4*np.log1p(-np.exp(-kn3)).sum()+2*np.log1p(-np.exp(-2*kn3)).sum()+3*(2*ln(t3(1))-ln(t3(2))); p("Licht hat in jedem Kasten x = 10,4, das 52-Fache der neuen Schwelle",abs(xli-10.4)<.05 and abs(xli/.2-52)<.5,f"{xli:.2f}, {xli/.2:.1f}")
L0=4/30000*1.616255e-35; p("Gitterabstaende von der kleinsten Laenge bis 0,8 fm: 4 10^23, mehr als 10^12; 99 Schritte der Dreiheit bis 0,93 fm",abs(.8e-15/L0/4e23-1)<.1 and round(ln(.93e-15/L0)/ln(3**.5))==99,f"{.8e-15/L0:.2e}, {ln(.93e-15/L0)/ln(3**.5):.2f}")
p("6/g^2 sinkt je Verdopplung der Laenge um 0,58",abs(12*11/(16*PI**2)*ln(2)-.58)<.002,f"{12*11/(16*PI**2)*ln(2):.4f}")

print("== Teil 5: Starke Kraft (Satz 3, Anhang C)")
sys.path.insert(0,HIER); sys.dont_write_bytecode=True
from fractions import Fraction as Fr
import json, beweis_schluss as bs, beweis_probe as s3
from beweis_grund import a as ar, c as cr, dim, mal
from beweis_ecken import ecken
BE=Fr(148,100); d0=json.load(open(os.path.join(HIER,"beweis_b148.json"))); xs=bs.schwelle(); u=cr((1,0),BE)
p("Schwelle aus Dok. 425 und Bedingung Spur A < 0,1078",abs(xs-XS)<1e-6 and abs(math.sqrt(math.expm1(xs/2))-.1078)<1e-4,f"{xs:.7f}, {math.sqrt(math.expm1(xs/2)):.5f}")
bes=lambda r_,b: sum(np.linalg.det([[iv([sum(r_),r_[1],0][j]-j+i+k,b/3) for j in range(3)] for i in range(3)]) for k in range(-12,13))
p("Durchlaesse: Reihe mit Bruechen gegen Bessel-Determinante; bei 1,48 gibt eine Flaeche 9 % der Quarkladung weiter, vier Kanten weniger als ein Zehntausendstel",max(abs(float(ar(r_,BE))/bes(r_,1.48)-1) for r_ in ((0,0),(1,0),(1,1),(2,1)))<1e-10 and abs(u-.09)<.003 and u<=.0920717 and u**4<1e-4,f"u = {u:.9f}")
p("Schritt 12: alle c_r wachsen bis 1,48, denn (ln c_r)' >= 1/b - u(b) > 0",1.48*u<1 and all(x<y for r_ in ((1,0),(2,0),(1,1),(3,0),(2,1),(4,1)) for x,y in itertools.pairwise([cr(r_,Fr(k,10)) for k in range(1,16)])),f"1,48 u = {1.48*u:.3f}")
o=[s3.alles(*g_,*w_,True) for g_ in (s3.THETA,s3.HANTEL) for w_ in ((.05,.2,.05,.2),(.1,.35,.3,.5))]
p("Schritte 1 bis 10 genau an der kleinsten nichtabelschen Gruppe: Zahl der Zustaende, R(t) <= (Spur A)^t, Spur A <= e^S - 1",all(x["Rang"]==x["Zustaende"] and all(x["R"][t-1]<=x["spurA"]**t+1e-12 for t in (1,2,3)) and x["spurA"]<=x["schranke"] for x in o),"; ".join(f"{x['spurA']:.3f} <= {x['schranke']:.3f}" for x in o))
fr=s3.alles(*s3.HANTEL[:2],[],.05,.2,0,0,True); p("Teile, die nur eine Kante verbindet, zaehlen mit (Schritt 9): ohne sie fehlt etwas",abs(fr["spurA"]-fr["frei_mit"])<1e-12 and fr["frei_ohne"]<fr["spurA"]-1e-3,f"{fr['spurA']:.4f}, ohne {fr['frei_ohne']:.4f}")
def haar(k): G=rng.normal(size=(k,3,3))+1j*rng.normal(size=(k,3,3)); U,R=np.linalg.qr(G); q=np.einsum('nii->ni',R); U=U*(q/abs(q))[:,None,:]; return U/np.linalg.det(U)[:,None,None]**(1/3)
U=haar(40000); w1=su=-9.
for k in range(30):                                               # Schritt 3 und das Gebiet in Schritt 4 an Zufallsnachbarn
    E=haar(4).sum(0) if k%2 else 4*np.eye(3)+0j; q=np.exp(1.48/3*np.einsum('nij,ji->n',U,E).real); q/=q.sum(); N=(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))) if k%3 else np.outer(rng.normal(size=3),rng.normal(size=3))+0j
    w1=max(w1,(q*abs(np.einsum('nij,ji->n',U,N))**2).sum()/(np.linalg.norm(N)**2/3*(1+9*.163))); su=max(su,np.linalg.svd(E,compute_uv=False).sum()-12*math.cos(abs(np.angle(np.linalg.det(E)))/3))
p("Schritt 3 und 4 an Zufallsnachbarn: Mittel von |tr NU|^2 unter (1+9F)|N|^2/3, Summe der t unter 2 beta cos(phi/3)",w1<1 and su<1e-6,f"groesstes Verhaeltnis {w1:.3f}")
F8=cr((1,1),4*BE); V8=float(ar((0,0),8*BE)/ar((0,0),4*BE)**2); p("F <= 0,163 und V <= 8,9 liegen ueber den Werten bei vier gleichgerichteten Nachbarn; m = 1 + 9F = 2,467",F8<.163 and V8<8.9 and abs(1+9*.163-2.467)<1e-12,f"{F8:.4f}, {V8:.3f}")
if shutil.which("gcc"):
    with tempfile.TemporaryDirectory() as tmp:
        for k in (26,36,44): subprocess.run([sys.executable,"-B",os.path.join(HIER,"beweis_koeff.py"),str(k),f"{tmp}/k{k}.txt"],check=True,capture_output=True)
        subprocess.run(["gcc","-O3","-march=native","-ffast-math","-o",tmp+"/fv",os.path.join(HIER,"beweis_fv.c"),"-lm"],check=True); r=subprocess.run(["./fv","1.48","0.163","8.9"],cwd=tmp,capture_output=True,text=True).stdout.strip().splitlines()[-1]
        p("Schritt 4 (Rechner): F <= 0,163 und V <= 8,9 fuer alle Nachbarn, 17 811 Kaestchen",r.startswith("BEWIESEN") and "17811" in r,r[:80])
        subprocess.run(["gcc","-O3","-march=native","-o",tmp+"/klein",os.path.join(HIER,"beweis_klein.c")],check=True); KL=[tuple(map(int,x.split())) for x in subprocess.run([tmp+"/klein","11"],capture_output=True,text=True).stdout.splitlines()]
        K={q[0]:q[5] for q in KL if sum(q[1:5])==0}; p("Kantenmengen mit genau zwei Kanten je Ecke, einzeln aufgezaehlt: 240 mit vier Kanten (192 Flaechen, 48 gerade Umlaeufe), 2560 mit sechs, 63 720 mit acht",K[4]==192+48 and K[6]==2560 and K[8]==63720)
        w_=d0["w"]; e_=d0["klein_e"]; di=sum(q[5]*e_**q[0]*w_[3]**q[1]*w_[4]**q[2]*w_[5]**q[3]*w_[6]**q[4] for q in KL); p("die Zaehlung bei u = 0,03 gegen die Aufzaehlung bis elf Kanten",0<d0["alle_klein"]-1-di<3e-9,f"{d0['alle_klein']-1:.10f} gegen {di:.10f}")
else: print("        (kein C-Uebersetzer: Schritt 4 und die direkte Aufzaehlung uebersprungen)")
import beweis_kappa8 as k8
p("Schritt 5: viertes Moment der Ladung 8 hoechstens 8, Kopplungszahlen 1/2, -3/10, -1/3, 1/5",max(k8.best)<8+1e-9 and max(k8.best)>8-1e-3 and np.allclose(k8.q,[(1,1),(.5,-.3),(-1/3,.2)]) and -.0205<k8.a(1)-1/20+1/54<-.02 and -.039<k8.a(2)-1/20+1/54<-.038,f"{max(k8.best):.6f}")
KA=[(x,x^1<<b) for x in range(64) for b in range(6) if not x>>b&1]; IE={q:k for k,q in enumerate(KA)}; IE.update({(y,x):k for (x,y),k in list(IE.items())}); ga=[0,0]+[.5-.75/h for h in range(2,7)]; w3=-9.     # die 192 Kanten des Raums 4x4x4 als Ecken 0..63 mit sechs Richtungsbits
FL=[{IE[x,x^1<<b],IE[x^1<<b,x^1<<b^1<<c_],IE[x^1<<c_,x^1<<b^1<<c_],IE[x,x^1<<c_]} for x in range(64) for b in range(6) for c_ in range(b) if not (x>>b&1 or x>>c_&1)]
for k in range(900):
    Q=sorted(set().union(*(FL[rng.integers(len(FL))] for _ in range(rng.integers(1,5+k%9))))) if k%3 else [q for q in range(192) if rng.random()<(.15,.3,.6,.95)[k%4]]; l={q:float(rng.choice((0,1,1.3,3.1))) for q in Q}; h=[0]*64; par=list(range(64)); s=0.
    for q in Q:
        if l[q]>0:
            for x in KA[q]: h[x]+=1
    def fi(x):
        while par[x]!=x: x=par[x]
        return x
    for q in sorted(Q,key=lambda q:-l[q]):
        x,y=map(fi,KA[q])
        if x!=y: par[x]=y
        else: s+=l[q]
    w3=max(w3,s-sum(l[q]*(ga[h[KA[q][0]]]+ga[h[KA[q][1]]]) for q in Q))
p("Schritt 8: die Wahl des Baums an 900 Zufallsbildern, Gleichheit am einzelnen Viereck",len(KA)==192 and abs(w3)<1e-9,f"groesste Differenz {w3:.0e}")
e=ecken(BE,Fr(163,1000),Fr(89,10)); y8=e["mr"]; p("Schritt 5 und 9: m_6 = 7,31, m_8 = 8,44; Eckengewichte w_3 bis w_6 hoechstens 2,819; 15,27; 67,64; 432,5; zwei Kreise an einer Ecke 8,009",abs(y8[(2,0)]-7.31)<.005 and abs(y8[(1,1)]-8.44)<.005 and all(x<=y for x,y in zip(e["w"][3:],(2.819,15.27,67.64,432.5))) and e["om"][(4,2)]<=8.009,", ".join(f"{x:.4f}" for x in e["w"][3:]))
p("gespeicherte Zaehlung: die 402 Teile gehoeren zu den Summen, auf- und abgerundet passen zusammen",all(len(d0[k+"_teile"])==402 for k in ("alle_auf","kreise_ab","kreise_auf","kreise_h_auf")) and 0<=d0["kreise_auf"]-d0["kreise_ab"]<1e-6 and d0["alle_auf"]-1<=.0264700 and .0191963<=d0["kreise_ab"]-1 and d0["kreise_auf"]-1<=.0191965 and d0["kreise_h_auf"]-1<=.0236410)
passt,s=bs.ergebnis(d0,e); p("Schritt 10 bis 12: S < 0,097761, Spur A <= 0,1027, x(2) <= 0,0210 < 0,0231 fuer 6/g^2 <= 1,48",passt and s[0]<=.0768070 and s[1]<=.0179443 and s[2]<=.0030093 and s[0]+s[1]+s[2]<.097761 and s[3]<=.1027 and s[4]<.0210<xs,f"{s[0]:.6f} + {s[1]:.6f} + {s[2]:.6f}, Spur A <= {s[3]:.5f}, x(2) <= {s[4]:.5f}")
u9=.0927566; k9,kh=[(z-1)*(u9/.0920717)**(ln((d0["kreise_h_auf"]-1)/(d0["kreise_ab"]-1))/ln(1.05)) for z in (d0["kreise_ab"],d0["kreise_h_auf"])]; s9=bs.S2(u9,u9,.1606,2.4454,.007,8.009,1.0304475436499634-1,k9,k9,kh,.05)     # Zaehlung wie beweis_lauf.py, hier nur das Ergebnis
p("bei 6/g^2 = 1,49 gibt derselbe Weg nur noch x(2) <= 0,026",cr((1,0),Fr(149,100))<=u9 and s9[4]>xs and abs(s9[4]-.026)<5e-4,f"{s9[4]:.4f}")
p("der wahre Wert liegt einige tausendmal tiefer: fuehrendes Glied 960 u^8",2000<s[4]/(960*u**8)<6000,f"x(2) rund {960*u**8:.1e}, Verhaeltnis {s[4]/(960*u**8):.0f}")
p("bekannte Werte umgerechnet: Shen, Zhu, Zhu 9/48 = 0,1875; Cao, Nissim, Sheffield 9/24 = 0,375",9/48==.1875 and 9/24==.375)

print("== Teil 6: Rechnung auf groben Gittern (Anhang D)")
DA=[l_.split() for l_ in open(os.path.join(HIER,"gitter_ergebnisse.txt"),encoding="utf-8") if l_.strip() and not l_.startswith("#")]
G5=np.array([[float(x) for x in l_] for l_ in DA if len(l_)==5]); Un={}
for l_ in DA:
    if len(l_)==8: Un.setdefault(int(l_[0]),{})[float(l_[3])]=(float(l_[6]),float(l_[7]))
    if len(l_)==6: Un.setdefault(int(l_[0]),{})[float(l_[1])]=(float(l_[4]),float(l_[5]))
B=G5[:,0]; bb=np.r_[4.3,B]; Yd=np.r_[.0109,2*G5[:,1]-G5[:,3]]; Er=np.r_[.0044,np.hypot(2*G5[:,2],G5[:,4])]; nB=len(bb); W=np.zeros((nB,nB))     # dx/dbeta = 2 S_n - S_2n; Anfang bei 4,3 aus der Entwicklung fuer starke Kraft
for i in range(1,nB): W[i]=W[i-1]; W[i,i]+=(bb[i]-bb[i-1])/2; W[i,i-1]+=(bb[i]-bb[i-1])/2
xt=.0032+W@Yd; et=np.sqrt((W**2)@Er**2); gl=np.polynomial.legendre.leggauss(30)
def fit(y,dg,bm): m=bb<=bm+1e-9; return least_squares(lambda q:(np.exp(np.clip(np.polyval(q,bb[m]-5),-30,9))-y[m])/Er[m],[0.]*(dg-1)+[3.5,-2.])
def xf(q,b,x0=.0032): z=(b-4.3)/2*gl[0]+(b+4.3)/2; return x0+(b-4.3)/2*float(gl[1]@np.exp(np.polyval(q,z-5)))
def uf(b): c_=lambda l:sum(np.linalg.det([[iv(l[j]-j+i+n_,b/3) for j in range(3)] for i in range(3)]) for n_ in range(-12,13)); return c_((1,0,0))/3/c_((0,0,0))
ls=lambda b:(lambda u:math.log(u)+4*u**4+12*u**5-18*u**6-36*u**7+109.5*u**8+179.1*u**9+162.21*u**10)(uf(b)); a1,a2=ls(2.703),2*ls(5.0933); NtS=lambda b:brentq(lambda N:N*ls(b)-math.log(math.exp(a1)+(N-1)*(math.exp(a2)-math.exp(a1))),.3,4)
sp=CubicSpline([5.0933,5.55,5.69275,5.89425,6.06239,6.20873],np.log([2,3,4,6,8,10]),bc_type=((1,(math.log(NtS(5.0933))-math.log(NtS(5.0733)))/.02),(2,0.))); aTc=lambda b:1/(NtS(b) if b<5.0933 else math.exp(sp(b)))     # a Tc aus den bekannten Uebergangsstellen, darunter nur formal
KUG=[(3.405,1),(5.855,1),(4.894,5),(6.788,5),(5.276,1),(7.29,1),(6.32,5),(6.065,3),(7.27,7),(7.60,9),(7.71,7),(7.82,3)]; TS=.6462
def En(n_,LT): a=LT/TS/n_; k=4*np.sin(PI*np.arange(2*n_)/(2*n_))**2; p2=(k[:,None]+k).ravel(); p3=(p2[:,None]+k).ravel(); D_=lambda m,q:2*np.arcsinh(np.sqrt(4*math.sinh(m/2)**2+q)/2); return [(g_,D_(a*m,p3)) for m,g_ in KUG]+[(6,D_(a*math.sqrt((2*n_*a)**2-2*PI/3),p2))]
def gas(n_,LT): z=lambda t:-sum(g_*float(np.log1p(-np.exp(-t*E)).sum()) for g_,E in En(n_,LT)); return 2*z(n_)-z(2*n_)
ft=fit(Yd,2,5.35); zu=[fit(Yd+Er*rng.normal(size=nB),2,5.35).x for _ in range(120)]; x0z=.0032*(1+.4*rng.normal(size=120)); STB=(4.6,4.8,5.0,5.2,5.3,5.4); xd={b:(xf(ft.x,b),float(np.std([xf(q,b,z) for q,z in zip(zu,x0z)]))) for b in STB}
print("        6/g^2  L Tc   direkt (Trapez)   direkt (glatt)   Schranke         Gas")
for b in STB: i=int(np.argmin(abs(bb-b))); print(f"        {b:.1f}   {3*aTc(b):.2f}   {xt[i]:.4f}({et[i]:.4f})   {xd[b][0]:.4f}({xd[b][1]:.4f})   {Un[3][b][0]:.4f}({Un[3][b][1]:.4f})   {gas(3,3*aTc(b)):.4f}")
p("Tabelle in Anhang D: direkter Weg 0,008 / 0,017 / 0,038 / 0,103 / 0,185 / 0,35; der glatte Verlauf passt zu den Punkten",all(abs(xd[b][0]-v_)<f_ for b,v_,f_ in zip(STB,(.008,.017,.038,.103,.185,.35),(6e-4,6e-4,6e-4,6e-4,6e-4,6e-3))) and all(abs(xd[b][1]/v_-1)<.3 for b,v_ in zip(STB,(.002,.0036,.0068,.012,.015,.018))) and 2*ft.cost<20,f"chi^2 = {2*ft.cost:.1f} bei {int((bb<=5.351).sum())-3} freien Zahlen")
p("Tabelle in Anhang D: Schranke und Gas",all(abs(Un[3][b][0]-v_)<6e-4 for b,v_ in zip(STB,(.010,.022,.043,.103,.162,.250))) and all(abs(gas(3,3*aTc(b))-v_)<6e-4 for b,v_ in zip(STB,(.021,.037,.067,.140,.239,.510))))
z=[(Un[3][b][0]-xt[int(np.argmin(abs(bb-b)))])/math.hypot(Un[3][b][1],et[int(np.argmin(abs(bb-b)))]) for b in STB]; z2=[abs(Un[3][b][0]-xd[b][0])/math.hypot(Un[3][b][1],xd[b][1]) for b in STB[:4]]
p("die Schranke liegt nirgends ueber dem direkten Wert; bis x = 0,1 stimmen beide im Rahmen der Fehler ueberein, bei 5,4 erfasst sie rund 70 %",max(z)<3 and max(z2)<2 and abs(Un[3][5.4][0]/xd[5.4][0]-.7)<.05,f"hoechstens {max(z):+.1f} sigma; {max(z2):.1f} sigma; {Un[3][5.4][0]/xd[5.4][0]:.2f}")
def ort(U_,bm,b0,bu=0): v=np.array([(b,*U_[b]) for b in U_ if bu<=b<=bm]); k=lambda y:least_squares(lambda q:(np.exp(q[0]+q[1]*(v[:,0]-b0))-y)/v[:,2],[-3.,4.]).x; o_=lambda q:b0+(ln(XS)-q[0])/q[1]; return o_(k(v[:,1])),float(np.std([o_(k(v[:,1]+v[:,2]*rng.normal(size=len(v)))) for _ in range(150)]))
o2,o3,o4,o5=ort(Un[2],4.5,3.8),ort(Un[3],5.25,5.),ort(Un[4],5.45,5.35),ort(Un[5],5.55,5.5); dz=brentq(lambda b:xf(ft.x,b)-XS,4.31,5.3)
p("Ort der Schwelle: 6/g^2 = 3,7 / 4,85 / 5,27 / 5,4 bei 2, 3, 4, 5 Abstaenden; direkt bei drei Abstaenden derselbe Wert",abs(o2[0]-3.73)<.06 and abs(o3[0]-4.85)<.02 and abs(dz-4.85)<.1 and abs(o4[0]-5.27)<.02 and abs(o5[0]-5.4)<.03,f"{o2[0]:.2f}({o2[1]:.2f}), {o3[0]:.3f}({o3[1]:.3f}), direkt {dz:.2f}, {o4[0]:.3f}({o4[1]:.3f}), {o5[0]:.2f}({o5[1]:.2f})")
LT=[2*aTc(o2[0]),3*aTc(o3[0]),4*aTc(o4[0]),5*aTc(o5[0]+o5[1]),5*aTc(o5[0])]; p("L Tc dort: 1,5 / 1,65 / mindestens 1,8 / mindestens 2,0; der Ort entfernt sich vom abgeschaetzten Wert 1,47",abs(LT[0]-1.5)<.05 and abs(LT[1]-1.65)<.02 and 1.8<LT[2]<1.86 and LT[3]>1.95 and LT[4]>2 and abs(orte[0]/FT-1.47)<.01 and LT[0]<LT[1]<LT[2]<LT[4],", ".join(f"{x:.2f}" for x in LT)+f"; {orte[0]/FT:.2f}")
go=[brentq(lambda t:gas(n_,t)-XS,1.2,2.5) for n_ in (2,3,4,5,16)]; p("dasselbe fuer ein Gas freier Zustaende: 1,64 / 1,77 / 1,77 / 1,71; bei 16 Abstaenden 1,47, nahe am stetigen Wert 1,45",all(abs(a-b)<.006 for a,b in zip(go,(1.64,1.77,1.77,1.71,1.47))),", ".join(f"{x:.3f}" for x in go))
b_=[xd[4.6][0]+k*xd[4.6][1] for k in (0,3)]; p("bei drei Abstaenden und 6/g^2 = 4,6 liegt x unter 0,0231, auch mit dem dreifachen Fehler",b_[1]<XS,f"{b_[0]:.4f}, mit dreifachem Fehler {b_[1]:.4f}")
# die Schranke r <= R genau: Z_2-Feld in drei Dimensionen, Raum 2 x 2, alle 256 Einstellungen
S8=np.array(list(itertools.product((1,-1),repeat=8))); ix=lambda x,y,i:(x%2)+2*(y%2)+4*i; ZW=(S8<0)@(1<<np.arange(8))
pl=np.array([S8[:,ix(x,y,0)]*S8[:,ix(x+1,y,1)]*S8[:,ix(x,y+1,0)]*S8[:,ix(x,y,1)] for x in range(2) for y in range(2)]); lo=np.array([S8[:,ix(0,y,0)]*S8[:,ix(1,y,0)] for y in range(2)]+[S8[:,ix(x,0,1)]*S8[:,ix(x,1,1)] for x in range(2)])
def Tm(b):
    V=np.exp(b/2*pl.sum(0)); K=np.exp(b*(S8@S8.T)); nr=np.empty(256,int); nr[ZW]=np.arange(256); P_=np.zeros((256,256))
    for g_ in itertools.product((1,-1),repeat=4):
        t=S8.copy()
        for x in range(2):
            for y in range(2): t[:,ix(x,y,0)]*=g_[x+2*y]*g_[(x+1)%2+2*y]; t[:,ix(x,y,1)]*=g_[x+2*y]*g_[x+2*((y+1)%2)]
        P_[np.arange(256),nr[(t<0)@(1<<np.arange(8))]]+=1/16
    T=V[:,None]*(K@P_)*V; return (T+T.T)/2
def r_ex(b,n_,voll):
    l,U=np.linalg.eigh(Tm(b)); l=np.clip(l[::-1]/l[-1],0,None); U=U[:,::-1]; O=list(pl)+list(lo)
    if voll: B_=[pl[0],pl[1],pl[2],lo[0],lo[2]]; O=[np.prod([B_[k] for k in range(5) if m>>k&1],0) for m in range(1,32)]
    O=np.array(O,float); A=np.einsum('ki,ok->oi',U,O*U[:,0]); G0=A@A.T; Gn=(A*l**n_)@A.T; m=A[:,0]; G0=G0-np.outer(m,m); Gn=Gn-np.outer(m,m); w,v=np.linalg.eigh(G0); k=w>1e-12*w.max(); return float(np.trace((v[:,k]/w[k]).T@Gn@v[:,k])),float((l[1:]**n_).sum())
u_=[r_ex(b,n_,v) for b in (.35,.5,.7) for n_ in (2,3) for v in (0,1)]; p("Anhang D: r <= R genau an einem kleinen Feld, Gleichheit bei allen Schleifen",all(r<=R+1e-9 for r,R in u_) and all(abs(u_[i][0]-u_[i][1])<1e-9 for i in range(1,12,2)) and any(r<R-1e-6 for r,R in u_),f"{len(u_)} Faelle")
v=-9.
for _ in range(20000): f=np.exp(-rng.exponential(rng.choice([.5,2,6]),rng.integers(1,12))); r=min(f[:rng.integers(1,len(f)+1)].sum(),1.); v=max(v,d(r)-2*l1(f.sum())+l1((f*f).sum()))
p("aus r <= R folgt x >= 2 ln(1+r) - ln(1+r^2), Zufallsspektren",v<1e-12,f"{v:.0e}")
E3=En(3,1.646); um=sum(g_*float(np.exp(-5*E).sum()) for g_,E in E3)/sum(g_*float(np.exp(-3*E).sum()) for g_,E in E3); p("Umlaeufe durch die endliche Zeitlaenge 8: rund 0,15 % an der Schwelle",abs(um-.0015)<3e-4,f"{100*um:.2f} %")

print("== Teil 7: Zwei Wege, die nicht genuegen (Anhang E)")
b=[]
for m_ in (9.,12.):                                               # Satz 4, Schritt 1 und 2 am freien Feld mit Masse
    m2=m_*m_; t=2; x2=D(2,(4,4,4),m2); k=4*np.sin(PI*np.arange(24)/24)**2; psi=-.5*float(np.mean(2*np.arcsinh(np.sqrt(k[:,None,None]+k[None,:,None]+k+m2)/2)))
    for _ in range(2):
        s=2*t; Z_=lambda *S: lnZ(S[0],S[1:],m2); q=16*Z_(s,s,s,s)-Z_(2*s,2*s,2*s,2*s); f=[8*(2*Z_(s,s,s,s)-Z_(2*s,s,s,s)),4*(2*Z_(2*s,s,s,s)-Z_(2*s,2*s,s,s)),2*(2*Z_(2*s,2*s,s,s)-Z_(2*s,2*s,2*s,s)),2*Z_(2*s,2*s,2*s,s)-Z_(2*s,2*s,2*s,2*s)]; xt_=D(t,(s,)*3,m2)
        b+=[abs(sum(f)-q)<1e-9*max(1,abs(16*Z_(s,s,s,s))),min(f)>-1e-9,all(v_/k_<=xt_**2/XS+1e-9 for v_,k_ in zip(f,(8,4,2,1))),0<=q+1e-9 and q<=15*xt_**2/XS+1e-9,-1e-12<=Z_(s,s,s,s)/s**4-psi<=XS*(x2/XS)**(2*t/2)/s**4+1e-12]; t*=2
p("Satz 4, Schritt 2: fuenfzehn Differenzen, jede hoechstens x^2/x*, und psi_n - psi hoechstens x* theta^(2^(n+1))/|Lambda_n| (freies Feld)",all(b) and 8+4+2+1==15 and abs(15/16*16/15-1)<1e-15,f"{len(b)} Pruefungen")
b=[]
for _ in range(300):                                              # Schritt 4: Knick Delta, zweite Ableitung hoechstens K; der engste glatte Verlauf darueber
    De,Kn=rng.uniform(.1,2),10**rng.uniform(0,6); h0=De/(2*Kn); eps=De**2/(8*Kn); g_=np.linspace(-3*h0,3*h0,601); o_=np.where(abs(g_)<h0,Kn*g_**2/2+eps,De*abs(g_)/2); hh=rng.uniform(0,3*h0,50); b+=[np.all(o_>=De*abs(g_)/2-1e-12*eps),abs((o_-De*abs(g_)/2).max()-eps)<1e-9*eps,np.all((De*hh-Kn*hh**2)/2<=eps*(1+1e-12))]
p("Satz 4, Schritt 4: ein Knick laesst sich nur mit Abstand Delta^2/(8K) glaetten, und K = 36 s_0^2 |Lambda| gibt 288",all(b) and 8*6**2==288)
th=.9; p("Satz 4, Schritt 5: x* theta^(2^(n+1)) unterschreitet jede feste Zahl",all(XS*th**(2**(n_+1))<g_ for g_,n_ in ((1e-6,6),(1e-12,7),(1e-30,9))))
class ZN3:                                                        # Z_N-Feld in drei Dimensionen genau, Zeit t, Raum s x s, im Bild der Flusslinien; tw: eingeschlossener Fluss in einer Ebene
    def __init__(s,N,L_=2):
        s.N=N; i=lambda x,y,m:2*((x%L_)+L_*(y%L_))+m; S=[(x,y) for y in range(L_) for x in range(L_)]; E=[e_ for e_ in itertools.product(range(N),repeat=2*L_*L_) if all((e_[i(x,y,0)]-e_[i(x-1,y,0)]+e_[i(x,y,1)]-e_[i(x,y-1,1)])%N==0 for x,y in S)]; s.E=np.array(E); key={e_:k for k,e_ in enumerate(E)}; s.w1=s.E[:,[i(0,y,0) for y in range(L_)]].sum(1)%N; s.w2=s.E[:,[i(x,0,1) for x in range(L_)]].sum(1)%N; s.sh=[]
        for x,y in S: v=np.zeros(2*L_*L_,int); v[i(x,y,0)]+=1; v[i(x+1,y,1)]+=1; v[i(x,y+1,0)]-=1; v[i(x,y,1)]-=1; s.sh.append([np.array([key[tuple((e_+n_*v)%N)] for e_ in s.E]) for n_ in range(N)])
    def lnZ(s,t,c,tw=None):
        n_=len(s.E); A=np.eye(n_,dtype=complex); ph=np.exp(2j*PI*np.arange(s.N)/s.N)
        for j,sh in enumerate(s.sh):
            Bm=np.zeros((n_,n_),complex)
            for q in range(s.N): Bm[np.arange(n_),sh[q]]+=c[2][q]*(ph[q] if tw=="12" and j==0 else 1)
            A=A@Bm
        la=np.sqrt(np.prod(c[0][s.E[:,::2]],1)*np.prod(c[1][s.E[:,1::2]],1)); dg=np.diag(np.linalg.matrix_power(la[:,None]*A*la[None],t)); return ln(np.real((dg*(ph[s.w1] if tw=="01" else ph[s.w2] if tw=="02" else 1)).sum()))
b=[]
for N in (2,3):
    fein,grob=ZN3(N),ZN3(N,1); co=lambda f: np.real(np.fft.fft(f))/N; sy=lambda c_: np.real(np.fft.fft(c_)); nm=lambda f: (co(f)/co(f)[0],ln(co(f)[0]))
    for be in (.3,1.,2.):
        f=np.exp(be*(np.cos(2*PI*np.arange(N)/N)-1)); c0,l0=nm(f); g2,lg=nm(f*f); alle=(g2**4,4*lg)                                                            # erst alle Verschiebungen (f -> f^2), dann alle Integrationen (c -> c^4)
        a_=sy(c0**4); p01=nm(a_*a_); p01=(p01[0],8*l0+p01[1]); a_=sy(c0**2); q_=nm(a_*a_); p02=(q_[0]**2,8*l0+2*q_[1])                                            # eine Richtung nach der anderen: Ebenen (01), (02); (12) wie oben
        for t in (2,4):
            for tw in (None,"01","02","12"): ex=12*t*l0+fein.lnZ(t,(c0,c0,c0),tw); b.append(min(3*(t//2)*alle[1]+grob.lnZ(t//2,(alle[0],)*3,tw),(t//2)*(p01[1]+p02[1]+alle[1])+grob.lnZ(t//2,(p01[0],p02[0],alle[0]),tw))-ex)
p("beide Reihenfolgen geben obere Schranken fuer die Zustandssumme, ohne und mit eingeschlossenem Fluss (Z_2 und Z_3 genau, drei Dimensionen)",min(b)>=-1e-9 and len(b)==48,f"{len(b)} Faelle, kleinster Abstand {min(b):.1e}")
EB=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; tempo=lambda w: sum(math.prod(2 if c_=="M" else .5 for c_ in w[i+1:]) for i,x in enumerate(w) if x=="M")*PI**2/(11*ln(2)); tz=tempo("MMCC"); tn=np.mean([tempo("".join("C" if k in e_ else "M" for k in range(4))) for e_ in EB])
p("Tempo bei schwacher Kraft: die Regel 0,97, eine Richtung nach der anderen 2,1 des richtigen",abs(tz-.97)<.005 and abs(tn-2.1)<.01,f"{tz:.3f}, {tn:.3f}")
class SU3:
    def __init__(s,N):
        s.N=N; w=2*PI/N; s.o=(.5*w,.23*w); a=np.arange(N)*w; e1,e2=np.exp(1j*(a[:,None]+s.o[0])),np.exp(1j*(a[None,:]+s.o[1])); e3=np.conj(e1*e2); s.D=(e1-e2)*(e1-e3)*(e2-e3)
        P_,R=np.array(sorted(((q,r_) for q in range(N//3-3) for r_ in range(N//3-3-q)),key=lambda t:t[0]**2+t[1]**2+t[0]*t[1]+3*(t[0]+t[1]))).T; s.C=(P_*P_+R*R+P_*R)/3+P_+R; s.dim=(P_+1)*(R+1)*(P_+R+2)/2; s.i=int(np.where((P_==1)&(R==0))[0][0]); l=[P_+R+2,R+1,0*P_]; s.t=[]
        for q in itertools.permutations(range(3)): m1,m2=l[q[0]]-l[q[2]],l[q[1]]-l[q[2]]; s.t.append((m1,m2,round(np.linalg.det(np.eye(3)[list(q)])),np.exp(1j*(m1*s.o[0]+m2*s.o[1]))))
    def k(s,f): F_=np.fft.fft2(f*s.D)/s.N**2; c_=sum(g_*np.real(F_[a%s.N,b%s.N]*np.conj(q)) for a,b,g_,q in s.t)/6/s.dim; c_=np.maximum(c_/c_[0],0); c_[c_<1e-15]=0; return c_
    def b(s,c_):
        G_=np.zeros((s.N,s.N),complex)
        for a,b,g_,q in s.t: np.add.at(G_,(a%s.N,b%s.N),g_*c_*s.dim*q)
        f=np.maximum(np.real(np.fft.ifft2(G_)*s.N**2/s.D),0); return f/f.max()
    def folge(s,f,w):
        for c_,g_ in itertools.groupby(w): n_=2**len(list(g_)); f=np.maximum(f/f.max(),0)**n_ if c_=="M" else s.b(s.k(f)**n_)
        return f
G=SU3(270); f0=G.b(np.exp(-6/50*G.C/2)); fs=dict(zip(EB,[f0]*6)); nv=0; P4=[(0,1,2,3),(2,3,0,1),(1,2,3,0),(3,0,1,2)]
while max(G.k(f)[G.i] for f in fs.values())>=.3 and nv<60: fs={e_:G.folge(f,"".join("C" if k in e_ else "M" for k in P4[nv%4])) for e_,f in fs.items()}; nv+=1
def lauf(y0,l,N=4000):                                            # richtiges Tempo, zwei Ordnungen
    b0,b1=11/(16*PI**2),102/(16*PI**2)**2; g_=math.sqrt(6/y0); H=l/N
    for _ in range(N): k1=b0*g_**3+b1*g_**5; g_+=H*(b0*(g_+H/2*k1)**3+b1*(g_+H/2*k1)**5)
    return 6/g_**2
yy=lauf(50.,nv*ln(2)); p("zweite Reihenfolge ab 6/g^2 = 50: stark nach 41 Verdopplungen, bei 5 10^-12 fm; richtig ist dort 6/g^2 = 26",nv==41 and abs(L0*1e15*2.**nv/4.7e-12-1)<.02 and abs(yy-26)<.6,f"{nv}, {L0*1e15*2.**nv:.2e} fm, {yy:.1f}")
print("== Teil 8: Was x misst, und wo der Weg aus Anhang C endet (Anhang F)")
b=[]; b2=[]                                                       # Satz 5 genau am Z_2-Feld aus Teil 6 (256 Einstellungen)
for be in (.2,.35,.5,.7,1.):
    l,U=np.linalg.eigh(Tm(be)); l=np.clip(l[::-1]/l[-1],0,None); U=U[:,::-1]
    for t in (1,2,3):
        z1,z2=(l**t).sum(),(l**(2*t)).sum(); x=2*ln(z1)-ln(z2); q_=l**t/z1; S_=-float((q_[q_>0]*np.log(q_[q_>0])).sum()); b+=[abs(x+ln(float((q_*q_).sum())))<1e-12,l1(z1-1)-1e-12<=x<=2*l1(z1-1)+1e-12,x<=S_+1e-12]
        for c in [np.ones(256)]+[abs(rng.normal(size=256)) for _ in range(6)]:
            w_=(U.T@c)**2; g_=[2*(ln(z1)+ln((w_*l**(2*a)).sum())-ln((w_*l**(t+2*a)).sum())) for a in (0,.5,1,2,4,40)]; b2+=[min(g_)>=x-1e-12,np.all(np.diff(g_)<=1e-12),g_[-1]>=2*ln(z1)-1e-12]
p("Satz 5: x = -ln Spur rho^2, x <= S, ln(1+R) <= x <= 2 ln(1+R) (Z_2-Feld genau)",all(b),f"{len(b)} Pruefungen")
p("Satz 5: jeder Zustand phi gibt eine obere Schranke; je naeher am Vakuum, desto besser, nie unter 2 ln(1+R) (Z_2-Feld genau)",all(b2),f"{len(b2)} Pruefungen")
def schnitte(R_,n_,be,Lz,ab,m_=16):                                # Satz 9 ohne Naeherung: Ring aus R_ Pfeilen mit n_ Richtungen, zwei Kopien, Lz Zeitschritte, Schnitte im Abstand ab
    w_=2*PI*np.arange(n_)/n_; W_=w_[np.array(list(itertools.product(range(n_),repeat=R_)))]; N_=len(W_)
    v_=np.exp(be*np.cos(W_-np.roll(W_,-1,axis=1)).sum(1)/2); K_=be*np.cos(W_[:,None]-W_[None]).sum(2); T_=v_[:,None]*np.exp(K_)*v_[None]
    sp=lambda M_,j_: float(np.trace(np.linalg.matrix_power(M_,j_))); xx=2*ln(sp(T_,Lz))-ln(sp(T_,2*Lz))
    gl=(K_[:,None,:,None]+K_[None,:,None,:]).reshape(N_*N_,-1); ta=(K_[:,None,None,:]+K_[None,:,:,None]).reshape(N_*N_,-1); vv=np.outer(v_,v_).ravel(); D_=ta-gl    # im eigenen Kasten, im anderen
    TT=np.kron(T_,T_); P1,P2=(np.linalg.matrix_power(TT,j_-1) for j_ in (ab,Lz-ab)); G_=lambda s_: vv[:,None]*np.exp((1-s_)*gl+s_*ta)*vv[None]; Zs=lambda A_,B_: float(np.einsum("ij,ji->",A_,P1@B_@P2))
    Z4=[[Zs(G_(a_),G_(b_)) for b_ in (0,1)] for a_ in (0,1)]; verh=(Z4[0][0]+Z4[1][1])/(Z4[0][1]+Z4[1][0]); z_,g_=np.polynomial.legendre.leggauss(m_); z_=(z_+1)/2; I_=0
    for a_,ga in zip(z_,g_/2):
        for b_,gb in zip(z_,g_/2): A_,B_=G_(a_),G_(b_); q0=Zs(A_,B_); I_+=ga*gb*(Zs(A_*D_,B_*D_)/q0-Zs(A_*D_,B_)*Zs(A_,B_*D_)/q0**2)
    return xx,ln(verh),I_/2
b=[schnitte(*q_) for q_ in ((1,8,1.,4,2),(1,8,2.5,4,2),(2,4,.8,4,2),(2,4,1.5,5,2))]
p("Satz 9: beide Schnitte entscheiden sich im Verhaeltnis e^x : 1 gleich (Ring aus Pfeilen, vier Faelle ohne Naeherung)",all(abs(x_-v_)<1e-9 for x_,v_,_ in b),"; ".join(f"{x_:.4f}" for x_,_,_ in b))
p("Satz 9: x ist der halbe Zusammenhang der beiden Schnitte, ueber beide Schalter gemittelt; e^10,4 = 33 000, e^0,0231 = 1,02",all(abs(x_-i_)<2e-6 for x_,_,i_ in b) and abs(math.exp(10.4)/33000-1)<.01 and round(math.exp(XS),2)==1.02,", ".join(f"{abs(x_-i_):.0e}" for x_,_,i_ in b))
def zm(S,m2): k=[4*np.sin(PI*(np.arange(s//2)+.5)/s)**2 for s in S]; return float(np.log(m2+np.add.outer(np.add.outer(np.add.outer(k[0],k[1]),k[2]),k[3])).sum())   # Feld aus Anhang B, mit Masse
b=[]; cs=[]
for m_ in (0.,.4,.8,1.2):
    psi=zm((128,)*4,m_*m_)/128**4-(0 if m_ else ln(2)/24/128**4)
    for L in (2,4,6,8,12,24)[:5+(m_==0)]:
        ZB,Z1,Z2=zm((L,2*L,2*L,2*L),m_*m_),zm((L,)*4,m_*m_),zm((2*L,)*4,m_*m_); x=2*ZB-Z2; c1,c2=Z1-L**4*psi,Z2-16*L**4*psi; b+=[abs(x+c2-2*(ZB-8*L**4*psi))<1e-9*Z2,c1>=0 and c2>=-1e-6,x<=16*c1-c2+1e-6,x>=XS or c2<=x*x/XS+1e-6]
        if not m_: cs.append((x,c1))
p("Satz 6: x(L) + c(2L) = 2(ln Z_B - 8 L^4 psi), x(L) <= 16 c(L) - c(2L), und aus x < x* folgt c(2L) <= x^2/x* (Feld aus Anhang B mit vier Massen)",all(b),f"{len(b)} Pruefungen")
r4=lambda n_: 8*sum(q for q in range(1,n_+1) if n_%q==0 and q%4); al=[(-1)**n_*r4(n_)/n_**2 for n_ in range(1,1501)]; al=np.cumsum(al); gl_=-float((al[-400:-1]+al[-399:]).mean()/2)/(16*PI**2)
p("ohne Luecke bleibt c stehen: im Gegenbeispiel aus Anhang B geht es gegen ln(2)/24 = 0,029, der Abstand faellt mit 1/L^2; dasselbe gibt die Summe ueber die Umlaeufe",all(x_>y_ for (_,x_),(_,y_) in itertools.pairwise(cs)) and abs(cs[-1][1]-ln(2)/24)<5e-4 and abs((cs[-2][1]-ln(2)/24)/(cs[-1][1]-ln(2)/24)-4)<.3 and abs(gl_-ln(2)/24)<2e-4,"c = "+", ".join(f"{c_:.4f}" for _,c_ in cs)+f"; Umlaeufe {gl_:.4f}")
N8=8*(.8e-15/L0)**4; p("an der kleinsten Laenge hat der Kasten 1,5 10^95 Plaetze; getrennt gerechnet muesste psi auf 7 10^-97 genau sein",abs(N8/1.5e95-1)<.03 and abs(.1/N8/7e-97-1)<.08 and N8>1e95,f"{N8:.1e}, {.1/N8:.1e}")
ub=lambda b_: float(cr((1,0),Fr(b_).limit_denominator(10**6))); g1=brentq(lambda b_:384*ub(b_)**4-math.sqrt(math.expm1(XS/2)),1,3); g2=brentq(lambda b_:(384*9*ub(b_)**6)**2-math.expm1(XS/2),1,4)
p("Spur A >= 384 u^4 erreicht 0,1078 bei 6/g^2 = 2,01; (384 mal 9 u^6)^2 erreicht 0,0116 bei rund 2,7",abs(g1-2.01)<.005 and abs(g2-2.7)<.06 and abs(math.expm1(XS/2)-.0116)<5e-5,f"{g1:.3f}, {g2:.3f}")
f8=lambda b_: (bes((1,1),b_)/8/bes((0,0),b_)); p("Spiegelungspositivitaet braucht c_r >= 0: Durchlaesse aller Ladungen bis (4,4) nicht negativ; einzelne Flaeche: |tr U|^2 im Mittel 1 + 8 c_8 >= 1",all(bes((q,r_),b_)>=-1e-13 for q in range(5) for r_ in range(5) for b_ in (.5,1.48,2.,2.7)) and 1+8*f8(2.)>1,f"1 + 8 c_8 = {1+8*f8(2.)*1:.3f} bei 2")
print("== Teil 9: Glattheit und der fehlende Satz (Saetze 10 und 11, Anhang H)")
Q9=lambda D_: 2*l1(qx(D_)**2); h9=lambda D_: 2*D_+Q9(D_); h3=lambda y: h9(h9(h9(y)))
p("Satz 11 (a): h(h(h(y))) < x* fuer y = 0,12 x*; die Grenze liegt bei 0,124 x*; theta <= 1/3 genuegt ab 2L; Q(h(h(h(x*)))) = x*",h3(.12*XS)<XS and abs(brentq(lambda c_:h3(c_*XS)-XS,.05,.2)-.1244)<2e-4 and (1/3)**2<.12 and abs(Q9(h3(XS))-XS)<2e-6)
def ising(M_,N_,K_):                                               # Gegenprobe: Pfeile auf dem Quadratgitter, Z(M,N) aus der Matrix von Zeile zu Zeile
    S_=np.array(list(itertools.product([1,-1],repeat=M_))); E_=K_*(S_*np.roll(S_,1,1)).sum(1); e_=np.linalg.eigvalsh(np.exp(E_/2)[:,None]*np.exp(K_*(S_@S_.T))*np.exp(E_/2)[None,:]); return N_*ln(e_.max())+ln(((e_/e_.max())**N_).sum())
xi_=lambda L_,K_: 2*ising(2*L_,L_,K_)-ising(2*L_,2*L_,K_); x1_=brentq(lambda x_:Q9(h9(x_))-x_,.05,.3); Kc_=.5*ln(1+math.sqrt(2)); g9=[]
for K_ in np.linspace(.05,.6,45):
    u_=[xi_(L_,K_)<x1_ for L_ in (1,2,3,4,5)]; i_=next((i for i,b_ in enumerate(u_) if b_),9); th_=xi_(i_+1,K_)/x1_ if i_<9 else 1
    if i_<9: m_9=next(k for k in range(9) if h9(x1_*th_**(2**k))<x1_); g9+=[u_[M_-1] for M_ in range(2**m_9*(i_+1),6)]
p("Gegenprobe am loesbaren Modell (Pfeile in zwei Richtungen, Schwelle 0,2236): einmal darunter, dann in jedem genuegend grossen Kasten; am Uebergang in keinem",abs(x1_-.2236)<1e-4 and len(g9)>=10 and all(g9) and min(xi_(L_,Kc_) for L_ in (1,2,3,4,5))>.7,f"{len(g9)} Faelle, x am Uebergang >= {min(xi_(L_,Kc_) for L_ in (1,2,3,4,5)):.3f}")
z9=np.exp(1j*np.linspace(0,2*PI,4001)); w9=0
for _ in range(3000):
    k_=rng.integers(2,7); s_9=rng.uniform(-1,1,k_); p_9=rng.dirichlet(np.ones(k_)*rng.uniform(.05,2)); w9=max(w9,abs(np.log((p_9[:,None]*np.exp(np.outer(s_9,z9[::40]))).sum(0))).max())
p("Satz 10, Schritt 2: |ln<e^(zS)>| <= 1 fuer |z| max|S| = 1; das Bild der Einheitskreisscheibe unter exp ist konvex: Re(1 + z) >= 0 am Rand",w9<=1+1e-12 and (1+z9).real.min()>-1e-12,f"groesster Wert {w9:.3f}")
v9=[]
for _ in range(400):                                              # g = Summe aus Schwingungen auf [0,1]; Schranken aus den Vorzahlen bzw. dichtem Gitter
    a_=rng.normal(size=4); w_=rng.uniform(1,30,4); f_=rng.uniform(0,7,4); u=np.linspace(0,1,1500); abl=lambda j_: abs((a_*w_**j_*np.sin(np.outer(u,w_)+f_+j_*PI/2)).sum(1)).max()
    for j_ in (1,2,3):
        de=rng.uniform(.01,1/j_); v9.append(abl(j_)<=(2/de)**j_*abl(0)*1.001+j_*de*abl(j_+1)*1.001)
p("Satz 10, Schritt 3: Ungleichung fuer die j-te Ableitung aus j-ten Differenzen, auch am Rand des Intervalls",all(v9),f"{len(v9)} Faelle")
lg=lambda n_,j_,th_=.9: j_*ln(2)+j_*(j_+1)*(n_+2)*ln(16)+ln(XS)+2**(n_+1)*ln(th_)
p("Satz 10, Schritt 4: 2^j |Lambda|^(j(j+1)) eps_n geht fuer jedes j gegen null, auch bei theta = 0,9 (j bis 6)",all(lg(n_,j_)<-1000 and lg(n_+1,j_)<lg(n_,j_) for j_ in range(1,7) for n_ in range(14,22)))
print(f"\n{ok}/{n} bestanden, {time.time()-T0:.0f} s"); sys.exit(ok<n)
