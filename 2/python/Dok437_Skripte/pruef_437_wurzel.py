# -*- coding: utf-8 -*-
# Pruefskript zu Dok. 437: zwei moegliche Bedeutungen der Massenwurzel.
#  (a) zwei Schritte ueber einen schweren Zwischenzustand, (b) Amplitude der Wellen am Ort des Higgs-Felds.
# Nur Baumniveau: Strahlungskorrekturen sind nicht enthalten. Laufzeit Sekunden.
import numpy as np
from math import *
from scipy.linalg import sqrtm,inv
from scipy.optimize import brentq
ok=n_=0
def p(t,c):
  global ok,n_; n_+=1; ok+=bool(c); print('ok  ' if c else 'FEHLER',t)
X=np.roll(np.eye(3),1,axis=0); K=lambda t:np.eye(3)+(np.exp(1j*t)*X+np.exp(-1j*t)*X.T)/sqrt(2); t=2/9; ev=lambda M:np.sort(abs(np.linalg.eigvals(M)))
me,mm,mt,dt=.51099895069,105.6583755,1776.93,.09            # MeV
p('zwei gleichsinnige Schritte geben drei Massen, gegensinnige zwei gleiche',len(set(ev(K(t)@K(t)).round(9)))==3 and len(set(ev(K(t)@K(-t)).round(9)))==2)
L=1e4; M=np.block([[np.zeros((3,3)),K(t)],[K(t),L*np.eye(3)]]); p('schwerer Zwischenzustand: leichte Massen = K^2/Lambda',np.allclose(np.sort(abs(np.linalg.eigvalsh(M)))[:3]*L,ev(K(t)@K(t)),rtol=2e-3))
def Q(m,L): k=np.sqrt(m*(1+m/L)); return (k**2).sum()/k.sum()**2
m=np.array([me,mm,mt]); s=(Q(np.array([me,mm,mt+dt]),1e99)-Q(np.array([me,mm,mt-dt]),1e99))/2; a=lambda L:(Q(m,L)-2/3)/s
l2=brentq(lambda l:a(l)-2,1e6,1e9)/1e6; p(f'2/3 innerhalb von zwei Standardabweichungen erst ab {l2:.1f} TeV',13<l2<14 and round(a(1e7),2)==2.88)
k=np.sort((1+sqrt(2)*np.cos(t+2*pi*np.arange(3)/3))**2); lei=lambda s,M:2*s*k/(M+np.sqrt(M*M+4*s*k))
fit=lambda M:lei(brentq(lambda s:lei(s,M)[0]-me,1e-6*M,1e6*M,xtol=1e-18,rtol=1e-15),M)
Mz=brentq(lambda M:fit(M)[1]/me-mm/me,1e6,1e9,rtol=1e-12); ta=fit(Mz)[2]
p(f'genau wurzel2 und 2/9: m_mu/m_e verlangt {Mz/1e6:.2f} TeV, dann m_tau = {ta:.2f} MeV, {(ta-mt)/dt:.1f} Standardabweichungen',round(Mz/1e6,2)==10.69 and round(ta,2)==1776.69 and round((ta-mt)/dt,1)==-2.7)
S=K(t).conj().T@K(t); Z=inv(sqrtm(S)); p('ueberall gleiches Higgs-Feld: Ueberlappung und Normierung heben sich auf, drei gleiche Massen',np.allclose(np.linalg.eigvalsh(Z@S@Z),1))
def phys(KL,KR): return np.sort(np.linalg.svd(inv(sqrtm(KL.conj().T@KL))@KL.conj().T@KR@inv(sqrtm(KR.conj().T@KR)))[1])
r0=np.random.default_rng(4); z=lambda *a:r0.normal(size=a)+1j*r0.normal(size=a); l,r=z(8),z(8); fl,fr=np.zeros((24,3),complex),np.zeros((24,3),complex)
for j in range(3): fl[8*j:8*j+8,j]=l; fr[8*j:8*j+8,j]=r          # jede Lage eigener Teilraum (Dok. 434, Satz 10), Verschiebung um p fuehrt sie reihum
a=phys(fl,fr); b=phys(z(24,3),z(24,3)); p('links und rechts verschieden geformt: mit getrennten Lagen drei gleiche Massen, ohne diese Trennung im Allgemeinen nicht',np.allclose(a,a[0]) and a[0]<.99 and len(set(b.round(6)))==3)
# Ring mit drei Kopien, Umfang 3; Obertoene n, Klasse n mod 3; auf gleiche Leistung je Klasse normiert
n=np.arange(-40,41)
def orth(c): c=c.astype(complex).copy(); [c.__setitem__(n%3==q,c[n%3==q]/sqrt(3*(abs(c[n%3==q])**2).sum())) for q in range(3)]; return c
rng=np.random.default_rng(1); gut=True
for _ in range(5):
  c=orth((rng.normal(size=81)+1j*rng.normal(size=81))*np.exp(-.02*n**2)); w=lambda x:(c*np.exp(2j*pi*n*x/3)).sum(); A=np.array([[w(x-j) for j in range(3)] for x in range(3)])
  xs=np.arange(600)/200; W=np.array([(c[:,None]*np.exp(2j*pi*np.outer(n,xs-j)/3)).sum(0) for j in range(3)]); O=W.conj()@W.T/600
  gut&=np.allclose(O,np.eye(3)) and np.allclose(np.linalg.eigvalsh(A.conj().T@A),np.sort([9*abs(c[n%3==q].sum())**2 for q in range(3)]))
p('Higgs-Feld nur an den drei Orten: normierte Wellen, Masse = Amplitudensumme der Obertoene je Klasse zum Quadrat',gut)
z=lambda b,a:(lambda c:(c*np.exp(2j*pi*n/3)).sum()/c.sum())(orth(np.exp(-b*(n-a)**2))); g=max(abs(z(b,a)) for b in np.geomspace(.01,20,120) for a in np.linspace(0,1.5,61))
p(f'glockenfoermige Wellen auf dem Ring: Staerke hoechstens {g:.2f} statt 0,71',round(g,2)==.12)
# gleiche Lagen und die beiden Auswege
W=np.exp(2j*pi/3); Fo=np.array([[W**(i*j) for j in range(3)] for i in range(3)])/sqrt(3); X1=np.roll(np.eye(3),1,axis=0)
v=rng.normal(size=3); dg=np.diag(v); p('achtet ein Massenglied ohne Uebergang das Weiterruecken, so ist es ein Vielfaches der Eins',not np.allclose(X1@dg,dg@X1) and np.allclose(X1@(v.mean()*np.eye(3)),v.mean()*np.eye(3)@X1) and np.allclose(sum(np.linalg.matrix_power(X1,j)@dg@np.linalg.matrix_power(X1,j).T for j in range(3))/3,v.mean()*np.eye(3)))
Dj=np.diag([1+sqrt(2)*cos(t+2*pi*j/3) for j in range(3)]); p('gewoehnliches Feld in den Lagen: dieselben drei Werte wie K, nur in anderer Schreibweise',np.allclose(np.sort(np.diag(Dj)),np.linalg.eigvalsh(K(t))) and (np.allclose(Fo@Dj@Fo.conj().T,K(t)) or np.allclose(Fo.conj().T@Dj@Fo,K(t))))
th=np.radians(np.arange(0,120,.01)); mi=lambda a,b:degrees(th[np.argmin(-a*np.cos(3*th)+b*np.cos(6*th))]); p('einfachste Energie: Phase 0 oder 60 Grad; mit cos(6 theta) dazu auch 12,73 Grad, mit passend gewaehlter Zahl',round(mi(1,0),2)==0 and round(mi(-1,0),2)==60 and round(mi(1,1/(4*cos(2/3))),2)==12.73)
k0=np.diag(Dj); p('Gleichanteil 1 und Welle haben gleiche mittlere Leistung, fuer jede Phase',all(abs(((sqrt(2)*np.cos(a+2*pi*np.arange(3)/3))**2).mean()-1)<1e-12 for a in(0,t,1.1)))
u_=lambda D:(np.asarray(D)*np.exp(-2j*pi*np.arange(3)/3)).sum()/np.sum(D); ue=.7912; Oe=np.full((3,3),ue)+(1-ue)*np.eye(3); we=k0**2       # Ueberdeckung der Dichten aus Dok. 434, Punktwerte aus Dok. 433
p('Profil aus den Dichten: Phase wie in der Besetzung, Staerke kleiner; eine Lage besetzt: 0,08 (ganze Dichten) und 0,44 (Punkte), Phase null',abs(np.angle(u_(Oe@we))-np.angle(u_(we)))<1e-12 and abs(u_(Oe@we))<abs(u_(we)) and round(abs(u_([1,ue,ue])),2)==.08 and round(abs(u_([1.9473,.5842,.5842])),2)==.44 and abs(np.angle(u_([1,ue,ue])))<1e-12)
import sympy as sy
a1,a2,a3,la,o0,o1=sy.symbols('a1 a2 a3 la o0 o1'); g=lambda i,j,k:la*i-o0*i**2-o1*(j**2+k**2); d12=sy.cancel((g(a1,a2,a3)-g(a2,a1,a3))/(a1-a2)); d13=sy.cancel((g(a1,a3,a2)-g(a3,a1,a2))/(a1-a3))
p('Rueckwirkung mit Quadraten: aus K1 != K2 und K1 != K3 folgt K2 = K3',sy.factor(d12-d13)==sy.factor((o1-o0)*(a2-a3)))
Sw=np.eye(3)[[0,2,1]]; rt=np.diag(k0); in_wellen=Fo.conj().T@rt@Fo; Ut=Fo.conj().T@Fo.conj()
p('Zeitumkehr: reelles Feld in den Lagen; in den Wellen vertauscht sie k und -k und konjugiert, die Kopplung bleibt',np.allclose(Ut,Sw) and np.allclose(Ut@in_wellen.conj()@Ut.conj().T,in_wellen) and abs(in_wellen.imag).max()>.05)
W3=lambda q:np.sort((1+sqrt(2)*np.cos(np.radians(q)+2*pi*np.arange(3)/3))**2); m30=W3(30)
p('Punktspiegelung: theta -> -theta; bei 0 und 60 Grad zwei Massen gleich, bei 30 Grad m_mu/m_e = 19,8',np.allclose(W3(12.7),W3(-12.7)) and all(min(np.diff(W3(q)))<1e-12 for q in(0,60)) and round(m30[1]/m30[0],1)==19.8)
AA=lambda x:1+sqrt(2)*np.cos(np.asarray(x)[...,None]+2*pi*np.arange(3)/3); tt=np.radians(np.arange(0,60.001,.01)); aa=AA(tt); co=np.cos(3*tt)
p('Summen 3, 6 und 12 + (3/2) wurzel2 cos 3 theta; bis zur fuenften Potenz nur cos 3 theta, ab der sechsten mehr',np.allclose(aa.sum(1),3) and np.allclose((aa**2).sum(1),6) and np.allclose((aa**3).sum(1),12+1.5*sqrt(2)*co) and [np.allclose((aa**k).sum(1),np.polyval(np.polyfit(co,(aa**k).sum(1),1),co)) for k in(4,5,6)]==[True,True,False])
LL=lambda x:np.log(AA(x)**2); en={'cosh':lambda x:np.cosh(LL(x)-LL(x).mean(-1,keepdims=True)).sum(-1),'cosh, Bezug frei':lambda x:np.sqrt(6*(1/AA(x)**2).sum(-1)),'Unterschiede':lambda x:((LL(x)-LL(x).mean(-1,keepdims=True))**2).sum(-1),'m ln m':lambda x:(AA(x)**2*LL(x)).sum(-1),'ln m':lambda x:LL(x).sum(-1),'(ln m)^2':lambda x:(LL(x)**2).sum(-1)}
xr=np.radians(np.arange(.5,14.5,.01)); mono=all(len(set(np.sign(np.diff(f(xr)))))==1 for f in en.values()); x7=AA(t); gg=lambda x:7*x**6
dd=sum(gg(x7[i])/np.prod([x7[i]-x7[j] for j in range(3) if j!=i]) for i in range(3)); e_=1e-6; nu=((AA(t+e_)**7).sum()-(AA(t-e_)**7).sum())/(AA(t+e_).prod()-AA(t-e_).prod())
p('Formen aus dem Korpus: zwischen 0 und 15 Grad keine Ruhelage; Ableitung nach dem Produkt = zweite dividierte Differenz von g\'',mono and abs(nu/dd-1)<1e-6)
ma_=lambda x,l:(AA(x)**8*(np.log(AA(x)**4)-l)).sum(-1); l_=brentq(lambda l:ma_(t+1e-5,l)-ma_(t-1e-5,l),-10,10); kw=np.sort(1/AA(t)); p('Rueckwirkung der Materie braucht die Bezugsmasse 1,28 m_tau; Kehrwerte erfuellen Summe^2 = (3/2) Quadratsumme nicht',round(exp(l_/2)/AA(t).max()**2,2)==1.28 and abs(kw.sum()**2/(kw**2).sum()-1.5)>.1)
q_=-4*cos(2/3); xx=np.linspace(0,pi/3,400001); m_=xx[np.argmin(q_*np.cos(3*xx)+np.cos(6*xx))]; vp=np.sort(AA(acos(pi/4)/3)**2)
p('a cos 3 theta + b cos 6 theta: Minimum bei 2/9 fuer a/b = -3,1435; mit -pi waere m_mu/m_e = 210',round(q_,4)==-3.1435 and abs(m_-t)<1e-5 and round(vp[1]/vp[0])==210)
Fs=[(lambda x:x**3,lambda x:6+0*x),(lambda x:x**7,lambda x:210*x**4),(lambda x:1/x,lambda x:-6/x**4),(lambda x:x+1/x,lambda x:-6/x**4),(lambda x:x**2+x**-2,lambda x:-24/x**5),(np.exp,np.exp),(lambda x:np.sin(3*x),lambda x:-27*np.cos(3*x))]; gs=True; PP=lambda x,th_:(x-1)**3-1.5*(x-1)-cos(3*th_)/sqrt(2); Ps=lambda x:3*(x-1)**2-1.5
gs&=all(np.allclose(PP(AA(x),x),0) and np.allclose((AA(x+1e-6)-AA(x-1e-6))/2e-6,-3*sin(3*x)/(sqrt(2)*Ps(AA(x))),rtol=1e-6) for x in(.05,t,.5))
for F_,F3 in Fs:
  for x in(.05,.12,t,.25):
    ab=(F_(AA(x+1e-5)).sum()-F_(AA(x-1e-5)).sum())/2e-5; zi=ab/(-.75*sqrt(2)*sin(3*x)); z3=F3(np.linspace(AA(x).min(),AA(x).max(),20001)); gs&=z3.min()-1e-4*abs(zi)<=zi<=z3.max()+1e-4*abs(zi)
p("Satz 1: E' = -(3/4) wurzel2 sin(3 theta) F'''(zeta) mit zeta zwischen den A_j, an sieben Funktionen und vier Winkeln",gs and np.allclose(AA(tt).prod(1),-.5+co/sqrt(2)))
Fn=lambda x:(x-1)**5; en5=Fn(AA(tt)).sum(1); gs2=len(set(np.sign(np.diff(en5)[10:-10])))==1          # F''' = 60 (x-1)^2 >= 0 mit Nullstelle bei 1
fz=lambda x:np.cos(4*x); ez=fz(AA(tt)).sum(1); p("Satz 1, Zusatz: F''' >= 0 mit einzelner Nullstelle gibt kein Minimum im Inneren; mit Vorzeichenwechsel kann es eines geben",gs2 and len(set(np.sign(np.diff(ez)[10:-10])))==2)
Aj=AA(t); p("bei 2/9 alle A_j positiv; F''' ohne Vorzeichenwechsel fuer A^3, A^7, 1/A, A+1/A, A^2+1/A^2",Aj.min()>0 and all(len(set(np.sign(F3(np.linspace(Aj.min(),Aj.max(),2001)))))==1 for _,F3 in Fs[:5]))
a_,b_,c_=np.sort(AA(t)); sk=lambda g:((g(b_)-g(a_))/(b_-a_),(g(c_)-g(b_))/(c_-b_)); E6=lambda x:AA(x)**6; 
al=-sum(6*v**5/np.prod([v-w for w in(a_,b_,c_) if w!=v]) for v in(a_,b_,c_))/sum(3*v**2/np.prod([v-w for w in(a_,b_,c_) if w!=v]) for v in(a_,b_,c_)); g6=lambda x:6*x**5+3*al*x**2
E_=lambda x:(AA(x)**6+al*AA(x)**3).sum(); s1,s2=sk(g6)
p('drei Arbeitspunkte 0,0403 0,5802 2,3794: gleiche Sekantensteigung genau bei einer Ruhelage (Probe mit A^6 + alpha A^3, alpha eingestellt); Formen aus dem Korpus: ungleich',[round(float(v),4) for v in(a_,b_,c_)]==[.0403,.5802,2.3794] and abs(s1/s2-1)<1e-9 and abs(E_(t+1e-4)-E_(t-1e-4))<1e-9 and all(abs(u/v-1)>.5 for u,v in(sk(lambda x:3*x**2),sk(lambda x:-1/x**2),sk(lambda x:2*x-2/x**3),sk(lambda x:2*x*(2*log(x)+1)),sk(lambda x:2/x))))
gut=True; vz=[]
for m1,m2 in((6,3),(8,4),(-2,4),(7,-1)):                       # F = A^m1 + al A^m2, al so eingestellt, dass 2/9 eine Ruhelage ist
  dq=lambda g:sum(g(v)/np.prod([v-w for w in(a_,b_,c_) if w!=v]) for v in(a_,b_,c_)); al=-dq(lambda x:m1*x**(m1-1))/dq(lambda x:m2*x**(m2-1))
  f0=lambda x:(AA(x)**float(m1)+al*AA(x)**float(m2)).sum(); f1=lambda x:m1*x**(m1-1)+al*m2*x**(m2-1); f2=lambda x:m1*(m1-1)*x**(m1-2)+al*m2*(m2-1)*x**(m2-2)
  s_=sk(f1)[1]; e2=sum((2-(x-1)**2)*(f2(x)-s_) for x in(a_,b_,c_)); h_=2e-4; nu=(f0(t+h_)-2*f0(t)+f0(t-h_))/h_**2; gut&=abs(nu/e2-1)<2e-3; vz.append(float(np.sign(e2)))
p('Stabilitaet aus drei Stellen: E\'\' = Summe (2-(x-1)^2)(F\'\'(x)-s), an vier Energien gegen die direkte zweite Ableitung',gut); print('     Vorzeichen von E\'\':',vz)
AR=lambda r_,x,m_=1.:m_+r_*np.cos(x+2*pi*np.arange(3)/3); gut=True
for m1,m2 in((6,3),(8,4),(7,-1)):
  for r_ in(sqrt(2),1.1):
    v3=np.sort(AR(r_,t)); dq=lambda g:sum(g(v)/np.prod([v-w for w in v3 if w!=v]) for v in v3); al=-dq(lambda x:m1*x**(m1-1))/dq(lambda x:m2*x**(m2-1)); f1=lambda x:m1*x**(m1-1)+al*m2*x**(m2-1)
    s_=(f1(v3[1])-f1(v3[0]))/(v3[1]-v3[0]); E_=lambda q_:(AR(q_,t)**float(m1)+al*AR(q_,t)**float(m2)).sum(); gut&=abs((E_(r_+1e-5)-E_(r_-1e-5))/2e-5/(1.5*r_*s_)-1)<1e-5
p('freie Staerke: dE/dr = (3/2) r s an jeder Ruhelage des Winkels',gut)
jac=np.linalg.det(np.array([[1,cos(t+2*pi*j/3),-sqrt(2)*sin(t+2*pi*j/3)] for j in range(3)])); xg=np.linspace(-.5,3,141); gut=True
for _ in range(20): Fw=np.interp(xg,np.linspace(-.5,3,12),rng.normal(size=12)); S3=Fw[:,None,None]+Fw[None,:,None]+Fw[None,None,:]; gut&=abs(S3.min()-3*Fw.min())<1e-12
p('Mittelwert, Staerke und Winkel frei: die drei Werte sind unabhaengig, und drei gleiche Werte erreichen immer das Minimum',abs(jac)>.1 and gut)
from numpy.polynomial import polynomial as Po
P3=Po.polyfromroots([a_,b_,c_]); hs=[]; gut=True                 # F' - mu = P3 * q: an a, b, c derselbe Wert
for q_ in([1.],[2.,1.],[(b_)**2+.05,-2*b_,1.],[3.,0.,1.]):        # F vom Grad 4, 5, 6, 6
  F1=Po.polymul(P3,q_); F0=Po.polyint(F1); F2=Po.polyder(F1); fv=[Po.polyval(v,F2) for v in(a_,b_,c_)]; E_=lambda r_,x:Po.polyval(AR(r_,x),F0).sum(); e_=1e-3; r_=sqrt(2)
  Hrr=(E_(r_+e_,t)-2*E_(r_,t)+E_(r_-e_,t))/e_**2; Htt=(E_(r_,t+e_)-2*E_(r_,t)+E_(r_,t-e_))/e_**2; Hrt=(E_(r_+e_,t+e_)-E_(r_+e_,t-e_)-E_(r_-e_,t+e_)+E_(r_-e_,t-e_))/(4*e_**2)
  d1=Hrr*Htt-Hrt**2; d2=1.5*(fv[0]*fv[1]+fv[1]*fv[2]+fv[2]*fv[0]); gut&=abs(d1-d2)<1e-3*(1+abs(Hrr*Htt)+Hrt**2); hs.append((d2>1e-9 and sum(fv)>0))
p('Folgesatz: det H = (3/4) r^2 (fa fb + fb fc + fc fa); Grad 4 und 5 nicht stabil, Grad 6 kann es sein',gut and hs[:2]==[False,False] and hs[2])
print(f'{ok}/{n_}')
