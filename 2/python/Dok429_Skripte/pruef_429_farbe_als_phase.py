#!/usr/bin/env python3
"""Pruefskript zu Dok. 429 (Farbe als Phase).
Teil 1  Satz 1: Algebra aus einer Phase.            Teil 2  Acht Felder als eines, volle klassische Wirkung; Quarks und drei Kopien; Index; Leptonen.
Teil 3  Satz 2: Massenoperator.                     Teil 4  Zelle h/3, umlaufendes Seil.
Teil 5  Satz 3: 2/9 auf vier Wegen; Drehimpuls und Winkel; Zufall; Wege von 0 nach p, Schrauben, Zeitpfeil, Defekt 1/75.   Teil 6  Widerstand Z_F.   Teil 7  verworfene Treffer.
Messwerte (Leptonmassen) dienen dem Vergleich. Aufruf: python3 pruef_429_farbe_als_phase.py   (numpy, scipy, mpmath, sympy; unter einer Minute)"""
import itertools, math, sys, time
from fractions import Fraction as Fr
import numpy as np, mpmath as mp, sympy as sp
from scipy.integrate import quad
T0=time.time(); PI=math.pi; ok=n=0
def p(name,b,info=""):
    global ok,n; n+=1; ok+=bool(b); print(("[ok]  " if b else "[FEHLER]  ")+name+(": "+info if info else ""),flush=True)
def XZ(N): w=np.exp(2j*PI/N); return w,np.roll(np.eye(N),1,axis=0).astype(complex),np.diag(w**np.arange(N))
w,X,Z=XZ(3); pw=np.linalg.matrix_power; kreuz=lambda a,b:a[0]*b[1]-a[1]*b[0]
W=lambda a:w**(2*(a[0]%3)*(a[1]%3))*pw(X,a[0]%3)@pw(Z,a[1]%3)
E9=list(itertools.product(range(3),repeat=2)); E8=E9[1:]
def komm(gs):                                                       # Dimension aller Matrizen, die mit gs vertauschen
    d=len(gs[0]); return d*d-np.linalg.matrix_rank(np.vstack([np.kron(g,np.eye(d))-np.kron(np.eye(d),g.T) for g in gs]),tol=1e-9)

print("== Teil 1: Satz 1")
p("ZX = w XZ, X^3 = Z^3 = 1, und nur Vielfache der Eins vertauschen mit beiden",np.allclose(Z@X,w*X@Z) and np.allclose(pw(X,3),np.eye(3)) and np.allclose(pw(Z,3),np.eye(3)) and komm([X,Z])==1)
p("die neun Produkte sind eine Basis, die acht ohne die Eins sind spurlos",np.linalg.matrix_rank(np.array([W(a).ravel() for a in E9]))==9 and all(abs(np.trace(W(a)))<1e-12 for a in E8))
s=lambda a,b:((a[0]+b[0])%3,(a[1]+b[1])%3)
p("W_a W_b = w^(a x b) W_(a+b) und W_a^+ = W_(-a)",all(np.allclose(W(a)@W(b),w**kreuz(a,b)*W(s(a,b))) for a in E9 for b in E9) and all(np.allclose(W(a).conj().T,W((-a[0],-a[1]))) for a in E9))
p("alle Kommutatoren folgen aus w: Betrag 0 oder Wurzel 3",all(np.allclose(W(a)@W(b)-W(b)@W(a),(w**kreuz(a,b)-w**-kreuz(a,b))*W(s(a,b))) for a in E8 for b in E8) and all(min(abs(abs(w**k-w**-k)-q) for q in (0,3**.5))<1e-12 for k in range(3)))

print("== Teil 2: acht Felder als eines")
rng=np.random.default_rng(5); K=lambda q,m:2*PI*(q[m]/3 if m<2 else q[m])
def feld(spur):
    f={}
    for q in itertools.product((-1,0,1),(-1,0,1),(-1,0,1),(0,)):
        if spur or q[0]%3 or q[1]%3: f[q]=rng.normal()+1j*rng.normal()
    return {q:(f.get(q,0)+np.conj(f.get(tuple(-x for x in q),0)))/2 for q in f}
def lin(*t):
    o={}
    for c,f in t:
        for q,v in f.items(): o[q]=o.get(q,0)+c*v
    return o
def stern(f,g):
    o={}
    for a,x in f.items():
        for b,y in g.items(): q=tuple(i+j for i,j in zip(a,b)); o[q]=o.get(q,0)+w**kreuz(a,b)*x*y
    return o
abl=lambda f,m:{q:1j*K(q,m)*c for q,c in f.items()}
ev=lambda f,x:sum(c*W(q)*np.exp(1j*sum(K(q,m)*x[m] for m in range(4))) for q,c in f.items())
A0=feld(False); x0=(.37,.81,.2,0.); sh=lambda i:tuple(x0[k]+(k==i) for k in range(4))
p("der Rand ist verdreht: A(x+s) = O A(x) O^+ mit O = Z und X^-1, und nach 3s schliesst sich das Feld",np.allclose(ev(A0,sh(0)),Z@ev(A0,x0)@Z.conj().T) and np.allclose(ev(A0,sh(1)),X.conj().T@ev(A0,x0)@X) and np.allclose(ev(A0,(x0[0]+3,)+x0[1:]),ev(A0,x0)))
for spur in (True,False):
    A=[feld(spur) for _ in range(4)]; Sf=Sm=0; rest=0
    pts=[(a/5,b/5,c/9,0.) for a in range(5) for b in range(5) for c in range(9)]
    Am=[[ev(a,x) for a in A] for x in pts]; dA=[[[ev(abl(A[j],m),x) for j in range(4)] for m in range(3)] for x in pts]
    for m,j in itertools.combinations(range(4),2):
        F=lin((1,abl(A[j],m)),(-1,abl(A[m],j)),(-1j,stern(A[m],A[j])),(1j,stern(A[j],A[m])))
        rest=max([rest]+[abs(c) for q,c in F.items() if q[0]%3==0==q[1]%3]); Sf+=sum(c*F.get(tuple(-x for x in q),0) for q,c in F.items()).real
        for i in range(len(pts)):
            G=dA[i][m][j]-(dA[i][j][m] if j<3 else 0)-1j*(Am[i][m]@Am[i][j]-Am[i][j]@Am[i][m]); Sm+=np.trace(G@G).real/len(pts)
    p("Wirkung der Matrixfelder = Wirkung des einen Felds, "+("mit" if spur else "ohne")+" farblosen Teil",abs(Sm/3/Sf-1)<1e-10,f"{Sm/3:.6f} = {Sf:.6f}")
p("ohne farblosen Teil entsteht auch keiner: er entkoppelt",rest<1e-12,f"{rest:.0e}")
p("Zaehlung: acht von neun Resten sind farbig, acht Felder auf s^2 sind 8/9 eines Felds auf (3s)^2",len(E8)==8 and Fr(8,9)*9==8)
O1,O2=Z,X.conj().T; c=np.kron
p("ein Triplett allein schliesst sich nicht, mit drei Kopien in der Gegenphase schon",not np.allclose(O1@O2,O2@O1) and np.allclose(c(O1,O1.conj())@c(O2,O2.conj()),c(O2,O2.conj())@c(O1,O1.conj())))
p("weniger als drei Kopien genuegen nicht: aus K1 K2 = w^-1 K2 K1 folgt w^d = 1 fuer die Determinante, also d durch 3 teilbar",[d for d in range(1,7) if abs(w**d-1)<1e-12]==[3,6])

def rand(m):                                                        # m-fache Kopien in beliebiger Basis: Haeufigkeit der neun Schliessungsphasen, erlaubte Massenmatrizen
    U=np.linalg.qr(rng.normal(size=(3*m,3*m))+1j*rng.normal(size=(3*m,3*m)))[0]; K1,K2=[U@c(np.eye(m),o.conj())@U.conj().T for o in (O1,O2)]
    pr=lambda B,a:sum(w**(-a*k)*pw(B,k) for k in range(3))/3
    return {round(np.trace(pr(c(O1,K1),a)@pr(c(O2,K2),b)).real) for a,b in E9},komm([K1,K2]),komm([K1])
rd={m:rand(m) for m in (1,2,3)}
p("drei Kopien sind ein Feld auf (3s)^2, sechs zwei, neun drei: jede der neun Schliessungsphasen kommt m-mal vor",all(rd[m][0]=={m} for m in rd))
p("dieselbe Zerlegung wie an den neun Fixpunkten (Dok. 410): jede Verschiebung hat dort die Spur von Farbschritt mal Kopienschritt",all(abs(np.trace(pw(c(O1,O1.conj()),a)@pw(c(O2,O2.conj()),b))-9*(a==b==0))<1e-9 for a,b in E9))
p("verdrehter Rand mit zwei Kopienschritten: eine Masse fuer alle drei Kopien; mit einem Schritt drei",rd[1][1:]==(1,3))
hami=lambda a,b:np.array([a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]])
D4=np.array([[1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[0,0,1,1.]]).T; Ag=np.rint(np.linalg.solve(D4,np.array([hami(q,[-.5]*4) for q in np.eye(4)]).T@D4)).astype(int); Eg=np.eye(4,dtype=int)
fx=[f for f in itertools.product(range(3),repeat=4) if not ((Eg-Ag)@f%3).any()]; ch=[q for q in itertools.product(range(3),repeat=4) if not (np.array(q)@(Eg-Ag)%3).any()]
def index(a,q): return sum(w**(a*g)*w**(np.array(q)@((Eg-pw(Ag,g))@f//3))*(2-(w**g+w**-g)) for g in (1,2) for f in fx)/27      # Fixpunktformel, Hebung w^a, Schliessungsphase q
ix=[[index(a,q) for q in ch] for a in range(3)]
p("Index: nur die Komponente ohne Phase traegt bei, zusammen 2, -1, -1 wie ohne Farbe (Dok. 349)",len(fx)==len(ch)==9 and all(np.allclose(ix[a][1:],0) and abs(sum(ix[a])-(2,-1,-1)[a])<1e-9 for a in range(3)))
Y3={"q":1,"u":4,"d":-2,"l":-3,"e":-6}; p("3Y mod 3: Quarks 1, Leptonen 0; ein Fluss der Hyperladung kann die Phase w ausgleichen",[v%3 for v in Y3.values()]==[1,1,1,0,0])
r,yq,yu,yd,yl,ye=sp.symbols("r yq yu yd yl ye"); AN=[2*yq-yu-yd,3*r*yq+yl,r*(6*yq-3*yu-3*yd)+2*yl-ye,r*(6*yq**3-3*yu**3-3*yd**3)+2*yl**3-ye**3]
L=sp.solve([a.subs(yl,-1) for a in AN],[yq,yu,yd,ye],dict=True); L=[l for l in L if l[yu].subs(r,1)>0]
p("Anomalien null, Neutrino neutral: Proton hat die Ladung (r+1)/(2r), gleich 1 nur bei r = 1",len(L)==1 and sp.simplify(L[0][yu]+L[0][yd]/2-(r+1)/(2*r))==0 and sp.solve((r+1)/(2*r)-1,r)==[1])
L=sp.solve([a.subs({yq:sp.Rational(1,3),yu:sp.Rational(4,3),yd:-sp.Rational(2,3)}) for a in AN],[r,yl,ye],dict=True); p("Quarkladungen 2/3 und -1/3: r = 1 ist die einzige positive Loesung",[l[r] for l in L if l[r]>0]==[1])

print("== Teil 3: Satz 2")
C=[c(X,np.eye(3)),c(Z,np.eye(3))]; Tp,Tq=c(X,X),c(Z,Z.conj())
p("die neun Verschiebungen vertauschen untereinander und sind Farbschritt mal Kopienschritt",np.allclose(Tp@Tq,Tq@Tp))
p("erlaubte Massenoperatoren: Farbe ungebrochen 9 Zahlen, dazu die Verschiebung um p 3, alle neun Verschiebungen 1",[komm(C),komm(C+[Tp]),komm(C+[Tp,Tq])]==[9,3,1])
cc,d,th=1.3,.7,.4; H=cc*np.eye(3)+d/2*(np.exp(1j*th)*X+np.exp(-1j*th)*X.conj().T)
p("die drei Zahlen sind c, d, theta: Eigenwerte c + d cos(theta + k 120 Grad)",np.allclose(np.sort(np.linalg.eigvalsh(H)),np.sort(cc+d*np.cos(th+2*PI*np.arange(3)/3))))
me,mm,mt=.51099895,105.6583755,1776.93
def anpass(m): z=np.fft.fft(np.sqrt(m))/3; return z[0].real,2*abs(z[1]),np.angle(z[1])
mb=[3.,50.,700.]; a_,b_,t_=anpass(mb)
p("drei Zahlen passen auf drei beliebige Massen: keine Vorhersage",np.allclose(np.sort((a_+b_*np.cos(t_+2*PI*np.arange(3)/3))**2),mb))

print("== Teil 4: h/3 und das umlaufende Seil")
h,cl,e=6.62607015e-34,299792458.,1.602176634e-19; hq=h/(2*PI); al=7.2973525643e-3; m_e=9.1093837139e-31
p("h/3 = 2,21e-34 Js; Phase exp(i a b/hbar) mit a b = h/3 ist w, fuer jedes L",abs(h/3-2.21e-34)<1e-36 and all(abs(np.exp(1j*(L/3)*(h/L)/hq)-w)<1e-12 for L in (1e-15,1.,7e9)),f"{h/3:.4e}")
def seil(sig,l): v=lambda r:2*r/l; return sig*quad(lambda t:l/2,-PI/2,PI/2)[0],sig*quad(lambda t:(l/2)**2*math.sin(t)**2,-PI/2,PI/2)[0]   # r = l/2 sin t, c = 1
p("umlaufendes Seil: m c l/2 = 2J fuer jede Spannung",all(abs(m*l/2/J-2)<1e-10 for q,l in ((.2,3.),(5.,.1)) for m,J in [seil(q,l)]))
p("Halbmesser / eigener Torus = 2J/hbar: 1 bei J = 1/2, 3 bei J = 3/2",[2*Fr(1,2),2*Fr(3,2)]==[1,3])

print("== Teil 5: Satz 3")
mp.mp.dps=30; dr=mp.mpf(1)/3
zeta=lambda y:2*mp.zeta(-1) if y==0 else mp.zeta(-1,y)+mp.zeta(-1,1-y)      # eine Ebene, beide Laufrichtungen, Einheit hc/L
def glatt(y,ep): return mp.nsum(lambda k:(k+y)*mp.exp(-ep*(k+y)),[0,mp.inf])+mp.nsum(lambda k:(k-y)*mp.exp(-ep*(k-y)),[1,mp.inf])
uml=lambda y:-mp.re(mp.polylog(2,mp.expjpi(2*y)))/mp.pi**2
def perlen(y,P): k=np.arange(P); return np.sum(np.abs(2*np.sin(PI*(k+y)/P)))*P/(2*PI)
z29=mp.mpf(2)/9
p("Zeta-Funktion: -1/6 ohne, +1/18 mit Verdrehung, Unterschied 2/9",abs(zeta(0)+mp.mpf(1)/6)<1e-25 and abs(zeta(dr)-mp.mpf(1)/18)<1e-25 and abs(zeta(dr)-zeta(0)-z29)<1e-25)
gl=glatt(dr,mp.mpf(1)/200)-glatt(0,mp.mpf(1)/200); p("glattes Abschneiden",abs(gl-z29)<1e-5,mp.nstr(gl,8))
p("Summe ueber Umlaeufe",abs(uml(dr)-uml(mp.mpf(0))-z29)<1e-20)
pk=perlen(1/3,3000)-perlen(0,3000); p("Perlenkette mit 3000 Perlen, ohne Abschneiden",abs(pk-2/9)<1e-7,f"{pk:.9f}")
P=600; k=np.arange(3*P); ring=np.sum(np.abs(np.sin(PI*k/(3*P))))*P/(2*PI); drei=3*np.sum(np.abs(np.sin(PI*np.arange(P)/P)))*P/(2*PI)
p("Satz 3 direkt an Perlen: ein Ring mit 3P Perlen gegen drei mit P",abs(ring-drei-2/9)<2e-6,f"{ring-drei:.7f}")
p("Bruchrechnung: -1/36 + 3/12 = (3 - 1/3)/12 = 2/9; je Laufrichtung 1/2*1/3*2/3 = 1/9",Fr(3,12)-Fr(1,36)==Fr(1,12)*(3-Fr(1,3))==Fr(2,9)==2*Fr(1,2)*Fr(1,3)*Fr(2,3))
tau=np.array([[0,1,0,0],[0,0,1,0],[1,0,0,0],[0,0,0,1.]]); A4=-.5*np.eye(4)+3**.5/2*c(np.eye(2),np.array([[0,-1],[1,0]]))
def zuschlag(M): y=np.angle(np.linalg.eigvals(M))/(2*PI)%1; return sum(q*(1-q)/2 for q in y)   # je reelle Auslenkung, beide Laufrichtungen
p("tau verdreht eine Ebene: 2/9; A verdreht zwei: 4/9; je eine Laufrichtung die Haelfte",np.allclose(pw(A4,3),np.eye(4)) and abs(zuschlag(tau)-2/9)<1e-9 and abs(zuschlag(A4)-4/9)<1e-9)
p("drei Verdrehungen um ein Drittel: Zuschlag 0, nicht 2/3",min(zuschlag(pw(tau,3)),1)<1e-9)
Lt=2*PI*hq/(m_e*cl); dE=2/9*h*cl/Lt; Tt=hq/(m_e*cl**2)
p("eigener Torus: dE = 2/9 mc^2, dE T/hbar = 2/9; ein Umlauf gibt 80 Grad, je Schritt 26,7 statt 12,7",abs(dE/(m_e*cl**2)-2/9)<1e-12 and abs(dE*Tt/hq-2/9)<1e-12 and abs(math.degrees(dE*2*PI*Tt/hq)-80)<1e-9 and round(80/3,1)==26.7 and round(math.degrees(2/9),1)==12.7)
Rt=Lt/(2*PI); J=dE*Rt/cl
p("dE L = 2/9 hc, dE R = 2/9 hbar c, J = dE R/c = 2/9 hbar = 2,34e-35 Js; ein Bogenmass dauert R/c = T",abs(dE*Lt/(h*cl)-2/9)<1e-12 and abs(dE*Rt/(hq*cl)-2/9)<1e-12 and abs(J/hq-2/9)<1e-12 and round(J*1e35,2)==2.34 and abs(Rt/cl/Tt-1)<1e-12,f"{J:.3e} Js")
p("Phase J phi/hbar: 2/9 bei einem Bogenmass, 80 Grad bei einem Umlauf",abs(J*1/hq-2/9)<1e-12 and abs(math.degrees(J*2*PI/hq)-80)<1e-9)
halb=lambda n,sg:np.sum(np.abs(np.sin(PI*(sg*np.arange(1,(n+1)//2))/n)))      # Wellenzahlen nur einer Laufrichtung, n ungerade
Pu=1201; lr_w=[(halb(3*Pu,sg)-3*halb(Pu,sg))*Pu/(2*PI) for sg in (1,-1)]
p("jede Laufrichtung traegt 1/9 bei, der Impuls des Grundzustands ist null",all(abs(q-1/9)<1e-6 for q in lr_w) and abs(lr_w[0]-lr_w[1])<1e-9,", ".join(f"{q:.7f}" for q in lr_w))
sek=[Fr(2,9)+min(Fr(abs(k),3) for k in range(-6,7) if k%3==j) for j in range(3)]; z=np.fft.fft([float(q) for q in sek])/3
p("Zustaende der verbundenen Straenge: 2/9, 5/9, 5/9; zwei gleich, Winkel 0 oder 60 Grad",sek==[Fr(2,9),Fr(5,9),Fr(5,9)] and abs(math.sin(3*np.angle(z[1])))<1e-9)
p("2/9 im Bogenmass sind 1/(9 pi) eines Umlaufs (pi irrational: kein Bruch ganzer Zahlen)",sp.Rational(2,9)/(2*sp.pi)==1/(9*sp.pi) and sp.pi.is_irrational)
M=(me+mm+mt)/6; mk=lambda t:np.sort(M*(1+2**.5*np.cos(t+2*PI*np.arange(3)/3))**2)
p("Leptonmassen mit diesem Schritt: 10, 264, 1608 MeV, ausgeschlossen",list(np.round(mk(2*PI*2/27)))==[10,264,1608],f"M = {M:.2f} MeV")
t=anpass([mt,me,mm])[2]; t=min(t%(2*PI/3),2*PI/3-t%(2*PI/3)); p("gemessener Winkel 0,22222, nahe 2/9",abs(t-.22222)<1e-5,f"{t:.6f}")
q=lambda t:(lambda m:m[1]/m[0])(mk(t)); p("genaues Paar (Wurzel 2, 2/9): m_mu/m_e verfehlt den Messwert 206,7682827(46) um viele Standardabweichungen (Dok. 369)",abs(q(2/9)-206.7682827)>100*4.6e-6,f"{q(2/9):.5f}")
neu=[Fr(k,9) for k in range(1,20) if k/9<=PI/3]; p("im Bereich 0 bis 60 Grad liegen neun Neuntel, getroffen werden 1/9, 2/9, 4/9: ein Drittel",len(neu)==9 and len({Fr(1,9)*b*r for b in (1,2) for r in (1,2)}&set(neu))==3)

print("== Teil 5b: erst ausgerollt eindeutig")
Q=lambda v:sp.Matrix(v); Hs=sp.Rational(1,2)
def quat(q,links): cols=[hami(q,e) if links else hami(e,q) for e in ([int(i==j) for j in range(4)] for i in range(4))]; return Q([[sp.nsimplify(x) for x in c_] for c_ in cols]).T
As=quat([-Hs]*4,False); I4=sp.eye(4); e4=Q([0,0,0,1]); um=2*e4                    # um: ein Umlauf laengs x4, kuerzester Gittervektor in dieser Richtung
Bs=[b for q in itertools.product((-Hs,Hs),repeat=4) if q[0]<0 for b in [quat(list(q),True)] if As*b*e4==e4]; Bq=Bs[0]; ts=As*Bq; gi=lambda v:all(x.is_integer for x in v) and sum(v)%2==0
f=(I4-As).inv()*um; kl=lambda v:0 if gi(v) else 1 if gi(v-f) else -1 if gi(v+f) else None
p("ein Umlauf laengs x4 nach A ist eine Drehung um einen der Punkte p, -p; rueckwaerts um den anderen; k Umlaeufe zaehlen modulo drei",len(Bs)==1 and gi(Bq*f-f) and not gi(f) and [kl((I4-As).inv()*(k*um)) for k in range(-3,4)]==[0,1,-1,0,1,-1,0])
p("umgekehrter Drehsinn A^2 oder der Partner B: p und -p tauschen",kl((I4-As**2).inv()*um)==-1 and kl((I4-Bq).inv()*um)==-1)
wege=[Q(f)+Q(m) for m in itertools.product(range(-3,4),repeat=4) if sum(m)%2==0]; nq=lambda v:v.dot(v); sch=sorted({nq(v) for v in wege})[:5]; nah=[v for v in wege if nq(v)<=sch[-1]]
z=lambda i:[v for v in nah if nq(v)==sch[i]]
p("Wege von 0 nach p: die drei kuerzesten (Laenge^2 2/3) liegen im Raum, danach (4/3) zwei Schrauben mit einem halben Umlauf vor oder zurueck",sch[:2]==[sp.Rational(2,3),sp.Rational(4,3)] and [v[3] for v in z(0)]==[0,0,0] and sorted(v[3] for v in z(1))==[-1,0,1])
p("jeder Weg hat laengs x4 eine ganze Zahl halber Umlaeufe, und jedes Laengenquadrat ist rational (ein Bogenmass ist 1/(2 pi) eines Umlaufs)",all(v[3].is_integer and nq(v).is_rational for v in wege))
s1=[v for v in z(1) if v[3]==1][0]; s2=[v for v in z(1) if v[3]==-1][0]
p("Schraube: ein Drittel der Raumdiagonale; A fuehrt vor in zurueck ueber, tau laesst beide stehen",[abs(x) for x in s1[:3]]==[sp.Rational(1,3)]*3 and s1[:3]==s2[:3] and As*s1==s2 and ts*s1==s1 and ts*s2==s2)
GB=sp.Matrix([[1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[0,0,1,1]]).T
def erzwungen(g,v,N=9):                                               # hat jede mit g vertraegliche Phase (dritte Wurzeln und stetige Teile) auf v den Wert 1? <=> v in (1-g)D4
    M=np.array((GB.inv()*(I4-g)*GB).tolist(),int); y=np.array(list(GB.inv()*v),int)
    return any((M@np.array(k)==y).all() for k in itertools.product(range(-4,5),repeat=4))
p("dreimal derselbe Weg ist geschlossen; eine mit A vertraegliche Phase ist darauf 1 fuer jeden Weg, mit tau fuer die Wege im Raum, fuer die Schraube nicht",all(erzwungen(As,3*v) for v in z(0)+[s1,s2]) and all(erzwungen(ts,3*v) for v in z(0)) and not erzwungen(ts,3*s1))
vor,zur=np.exp(.7j),np.exp(-.7j); p("beide Schrauben gleich stark: keine Phase; nur eine: Phase bleibt",abs(np.angle(vor+zur))<1e-12 and abs(np.angle(vor)-.7)<1e-12)
wM=lambda t:np.eye(3)+2**-.5*(np.exp(1j*t)*X+np.exp(-1j*t)*X.conj().T); Pk=np.eye(3)[[0,2,1]]; rund=lambda m:m[1,0]*m[2,1]*m[0,2]; m0=wM(2/9)
p("Wurzel M: Reihenfolge umkehren oder Zeit umkehren aendert sie, beides zusammen nicht; Massen bei theta und -theta gleich",abs(rund(Pk@m0@Pk)-rund(m0))>.1 and abs(rund(m0.conj())-rund(m0))>.1 and np.allclose(Pk@m0.conj()@Pk,m0) and np.allclose(np.linalg.eigvalsh(wM(-2/9)),np.linalg.eigvalsh(m0)))
p("als Phase in der Zeit 1/9 + 1/9 = 2/9 je Bogenmass, als Verschiebung laengs der Saite 1/9 - 1/9 = 0; L = 2 pi c T",abs(sum(lr_w)-2/9)<2e-6 and abs(lr_w[0]-lr_w[1])<1e-9 and abs(Lt/(2*PI*cl*Tt)-1)<1e-12)
p("halber Umlauf 40 Grad, ganzer 80 Grad: beide Male 34, 487, 1362 MeV, ausgeschlossen; keine Phase: zwei gleich",all(list(np.round(mk(math.radians(g))))==[34,487,1362] for g in (40,80)) and abs(mk(0)[0]-mk(0)[1])<1e-9)

d75=Fr(100*4,30000); wl=np.exp(2j*PI*float(d75))
p("Defekt 100 xi = 1/75 fest: der Weg schliesst erst nach 75 Umlaeufen; Gegenlauf hat die Gegenphase und gleiche Massen",d75==Fr(1,75) and [k for k in range(1,151) if (k*d75).denominator==1]==[75,150] and all(np.allclose(np.sort(mk(2*PI*k/75)),np.sort(mk(-2*PI*k/75))) for k in range(1,75)))
c8=[Fr(round(N/(9*PI)),N) for N in (225,450,675,1350)]; v=mk(2*PI*8/225)
p("Defekt und Dreiheit: naechster Bruch 8/225 Umlauf = 12,8 Grad, m_mu/m_e = 221 statt 207, ausgeschlossen",set(c8)=={Fr(8,225)} and round(360*8/225,1)==12.8 and round(v[1]/v[0])==221,f"{v[1]/v[0]:.1f}")
x_,D_,br=Fr(1,7500),Fr(0),True
for k in range(12): D_+=100*x_; x_*=1-100*x_; br&=isinstance(D_,Fr) and abs(float(D_)-1/(9*PI))>1e-3
p("laufendes xi: angesammelter Defekt bleibt nach jedem Umlauf ein Bruch ganzer Zahlen, also nie genau 1/(9 pi)",br)
y_,rk=1/7500,0
while y_<=1/400: y_=(1-math.sqrt(1-400*y_))/200; rk+=1
x_=1/7500; mono=True
for k in range(10**5): z_=x_*(1-100*x_); mono&=0<z_<x_; x_=z_
p("laufendes xi hat eine Richtung: vorwaerts ohne Ende fallend, rueckwaerts nach 68 Schritten kein Vorgaenger mehr (100 x (1 - 100 x) <= 1/4)",mono and rk==68)
x_,D2,k=1/7500,0.,0; rn=[]
while len(rn)<8:
    D2+=100*x_; x_*=1-100*x_; k+=1
    if D2>=len(rn)+1: rn.append(math.log((k+75)/75)-(D2-len(rn)-1))
st=np.diff(rn); p("Spirale aus der Rekursion: ln rho waechst je Runde um 1 (Faktor e), je Bogenmass nur um 1/(2 pi)",abs(st[-1]-1)<1e-3 and abs(st[-1]/(2*PI)-1/(2*PI))<1e-3,f"{st[-1]:.5f}")
K75=74/75; Tk,Lk=Tt/K75,Lt/K75; v=mk(2/9*K75)
p("der Defekt kuerzt sich aus dE T/hbar, weil T und L denselben Kreis meinen; 2/9 mal 74/75 gaebe m_e = 0,59 MeV",abs(2/9*h*cl/Lk*Tk/hq-2/9)<1e-12 and round(v[0],2)==.59,f"{v[0]:.3f} MeV")
def e3(t,ch,de=.2389): t=np.asarray(t); return np.prod([1+2**.5*np.cos(t+2*PI*k/3)+de*np.cos(2*(t+2*PI*k/3)+ch) for k in range(3)],axis=0)
tg=np.linspace(0,2*PI/3,120001); y=e3(tg,PI/2); ex=[tg[i+1] for i in range(len(y)-2) if (y[i+1]-y[i])*(y[i+2]-y[i+1])<0]
p("Dok. 291: Extremum bei 2/9 fuer chi = pi/2; der umgekehrte Umlaufsinn ist das Spiegelbild bei -2/9",min(abs(q-2/9) for q in ex)<1e-3 and np.allclose(e3(tg,PI/2),e3(-tg,-PI/2)),", ".join(f"{q:.3f}" for q in ex))

print("== Teil 6: Widerstand")
mu0=2*al*h/(cl*e**2); ep0=1/(mu0*cl**2); Z0=math.sqrt(mu0/ep0); xi=4/30000; as_=3*xi**.25; ZF=2*as_*h/e**2
p("alpha = Z0 e^2/(2h); Z_F = Z0 alpha_s/alpha = 2 alpha_s h/e^2 = 16,64 kOhm",abs(Z0*e**2/(2*h)/al-1)<1e-12 and abs(Z0*as_/al/ZF-1)<1e-12 and round(ZF/1e3,2)==16.64,f"{ZF:.1f} Ohm")

print("== Teil 7: verworfene Treffer")
def staerke(N):
    _,x,z=XZ(N); G=[pw(x,a)@pw(z,b)/math.sqrt(2*N) for a in range(N) for b in range(N) if a or b]; f=[2*np.sum(abs(G[0]@g-g@G[0])**2) for g in G]; return sum(q>1e-9 for q in f),sum(f)
r={N:staerke(N) for N in (2,3,5,7)}
p("Farbstaerke N gegen halbe Partnerzahl: gleich nur bei N = 3",all(abs(v[1]-N)<1e-9 and (abs(v[0]/2-N)<1e-9)==(N==3) for N,v in r.items()) and r[3][0]==6 and r[5][0]==20,str({N:(v[0],round(v[1])) for N,v in r.items()}))
def seile(N): t=np.array([1.]*(N-1)+[1.-N])/math.sqrt(2*N*(N-1)); f=2*PI/N*math.sqrt(2*N*(N-1)); assert np.allclose(np.exp(1j*f*t),np.exp(2j*PI/N)); return math.sqrt((N-1)/(2*N))*f/2/(2*PI)
p("Seilprodukt in hc: (N-1)/(2N), gleich 1/N nur bei N = 3",all(abs(seile(N)-(N-1)/(2*N))<1e-12 and (abs(seile(N)-1/N)<1e-12)==(N==3) for N in range(2,9)),f"N = 3: {seile(3):.4f}")
ziel=np.array(sorted({a/b for a in range(1,13) for b in (1,2,3)})+[2**.5,3**.5,PI,2*PI/3,math.e]); y=np.exp(np.linspace(math.log(.8),math.log(6),200001)); an=np.mean(np.min(abs(ziel/y[:,None]-1),axis=1)<.01)
p("31 einfache Ziele, sechs Groessen: gut ein Treffer auf 1 % zu erwarten; Wurzel(sigma)/M und Lambda/M liegen dabei",len(ziel)==31 and 1<6*an<1.6 and abs(440/M/2**.5-1)<.01 and abs(349/M/(10/9)-1)<.01,f"{6*an:.2f}")
v=mk(math.radians(80)); p("Index 2 durch neun Fixpunkte = 2/9, als Phase 80 Grad: Massen 1 : 14 : 40",abs(ix[0][0]/9-2/9)<1e-12 and [round(q/v[0]) for q in v]==[1,14,40])
nf=3; z3=1.2020569
be=[(11-2*nf/3)/(4*PI),(102-38*nf/3)/(16*PI**2),(2857/2-5033*nf/18+325*nf**2/54)/(64*PI**3),((149753/6+3564*z3)-(1078361/162+6508*z3/27)*nf+(50065/162+6472*z3/81)*nf**2+1093*nf**3/729)/(256*PI**4)]
mu=[1.77693*math.exp(quad(lambda a:-1/(2*sum(b*a**(i+2) for i,b in enumerate(be[:l]))),as_,.5)[0]) for l in (1,2,3,4)]
p("alpha_s = 1/2 zwischen 0,8 und 1,0 GeV, je nach Naeherung",round(min(mu),1)==.8 and round(max(mu),1)==1.,", ".join(f"{m:.2f}" for m in mu))
ws=[math.sqrt(8*PI/3/f)*m for m in (mu[0],mu[3]) for f in (PI,4*PI**2,1)]
p("Wurzel(sigma) mit dem Querschnitt des eigenen Torus 0,46 GeV; andere Querschnitte 0,4 bis 2,9 GeV",round(ws[4],2)==.46 and round(min(ws),1)==.4 and round(max(ws),1)==2.9,", ".join(f"{q:.2f}" for q in ws))
p("6/g^2 bei m_tau = 1,481",round(6/(4*PI*as_),3)==1.481)
print("== Teil 8: was von den Gluonen gesichert ist")
G=[]                                                                # acht hermitesche Erzeuger aus den Produkten X^m Z^n, Spur 1/2
for q in E8:
    for g in (W(q)+W(q).conj().T,1j*(W(q)-W(q).conj().T)):
        if np.linalg.norm(g)>1e-9 and (not G or np.linalg.matrix_rank(np.array([x.ravel() for x in G]+[g.ravel()]),tol=1e-9)>len(G)): G.append(g/math.sqrt(2*np.trace(g@g).real))
CF=sum(g@g for g in G); f3=np.array([[[-2j*np.trace((a@b-b@a)@c) for c in G] for b in G] for a in G]); CA=np.einsum("acd,bcd->ab",f3,f3)
p("aus den acht Produkten: C_F = 4/3 und C_A = 3; gemessen 1,30(9) und 2,89(21)",len(G)==8 and np.allclose([[np.trace(a@b) for a in G] for b in G],np.eye(8)/2) and np.allclose(CF,4/3*np.eye(3)) and np.allclose(CA,3*np.eye(8)) and abs(4/3-1.30)<.09 and abs(3-2.89)<.21)
eta=np.diag([1.,-1,-1,-1]); m0=lambda k:(k@eta@k)*np.eye(4)-np.outer(k,k@eta)          # k^2 eps_mu - k_mu (k.eps), eps mit unterem Index
def kern(k): u,s_,v=np.linalg.svd(m0(k)); return v[s_<1e-9]
km=np.array([5.,1,2,3]); k0=np.array([3.,1,2,2]); F=lambda k,e_:np.outer(k,e_)-np.outer(e_,k); N1,N0=kern(km),kern(k0)
p("schwache Welle mit Masse: nur Loesungen in Richtung von k, ohne Feldstaerke, also nur eine andere Wahl der Farben",abs(km@eta@km)>1 and len(N1)==1 and np.allclose(F(km,N1[0]),0))
p("ohne Masse: drei Loesungen, davon zwei mit Feldstaerke, quer zur Bewegung",abs(k0@eta@k0)<1e-12 and len(N0)==3 and np.linalg.matrix_rank(np.array([F(k0,e_).ravel() for e_ in N0]),tol=1e-9)==2)
hc=197.3269804; Rp=4*hc/938.272                                       # MeV fm; Dok. 422: vier gleiche Teile, drei Wellen und das Feld
p("drei Wellen auf 0,84 fm mit je 235 MeV und einmal so viel fuer das Feld sind 938 MeV; hbar c/Lambda = 0,57 fm",round(Rp,2)==.84 and round(hc/Rp)==235 and round(4*hc/Rp)==938 and round(hc/349,2)==.57)
print(f"\n{ok}/{n} bestanden, {time.time()-T0:.0f} s"); sys.exit(ok<n)
