# -*- coding: utf-8 -*-
# Pruefskript zu Dok. 429: welche Symmetrien der Winkel bricht, woher der gerichtete Teil der Kopplung kommen kann
# und was den Wert 2/9 nicht festlegt. Laufzeit unter einer Minute.
import numpy as np, itertools
from math import *
from fractions import Fraction as F
from scipy.special import k1
ok=n_=0
def p(t,c):
  global ok,n_; n_+=1; ok+=bool(c); print('ok  ' if c else 'FEHLER',t)
X=np.roll(np.eye(3),1,axis=0); K=lambda g,t:np.eye(3)+g*(np.exp(1j*t)*X+np.exp(-1j*t)*X.T)
def verh(t): m=sorted((1+sqrt(2)*np.cos(t+2*pi*np.arange(3)/3))**2); return float(m[1]/m[0])
g,t=1/sqrt(2),2/9
p('Welle ueber die drei Kopien: Eigenwert 1 + 2 g cos(theta + 2 pi k/3)',all(np.allclose(K(.3,.7)@v,(1+.6*cos(.7+2*pi*k/3))*v) for k in range(3) for v in [np.exp(-2j*pi*k*np.arange(3)/3)]))
S=np.eye(3)[[0,2,1]]
p('Raumspiegelung (p <-> -p) und Zeitumkehr (komplex konjugiert) kehren theta um, beide zusammen lassen K, wie es ist',np.allclose(S@K(g,t)@S,K(g,-t)) and np.allclose(K(g,t).conj(),K(g,-t)) and np.allclose(S@K(g,t).conj()@S,K(g,t)))
p('gerichteter Teil: K = 1 + a(X+X^-1) + i b(X-X^-1), a^2 + b^2 = 1/2',np.allclose(K(g,t),np.eye(3)+g*cos(t)*(X+X.T)+1j*g*sin(t)*(X-X.T)))
# Gittermodell ohne Verlust: 9 x 9 Plaetze, Fluss m, zufaelliges Potential
rng=np.random.default_rng(5); N=9; ix=lambda x,y:(x%N)*N+(y%N)
def H(m,V):
  f=2*pi*m/N**2; h=np.diag(V.ravel()).astype(complex)
  for x in range(N):
    for y in range(N):
      a=np.exp(-1j*f*y); b=np.exp(1j*f*N*x) if y==N-1 else 1
      h[ix(x+1,y),ix(x,y)]-=a; h[ix(x,y),ix(x+1,y)]-=np.conj(a); h[ix(x,y+1),ix(x,y)]-=b; h[ix(x,y),ix(x,y+1)]-=np.conj(b)
  return h
pt=[ix(0,0),ix(3,3),ix(-3,-3)]
def rund(h,E): G=np.linalg.inv(E*np.eye(N*N)-h)[np.ix_(pt,pt)]; z=G[1,0]*G[2,1]*G[0,2]; return abs(z.imag/abs(z)),np.allclose(G,G.conj().T)
def fall(sym,ms):
  o=[]
  for m in ms:
    V=rng.normal(size=(N,N)); V=(V+V[np.ix_(-np.arange(N)%N,-np.arange(N)%N)])/2 if sym else V
    o+=[rund(H(m,V),E) for E in(-6.3,-7.1,.37)]
  return o
a,b,c=fall(1,(0,1,3,5)),fall(0,(0,)),fall(0,(1,3,5))
p('Spiegelung gilt, auch mit Fluss: Rundgang reell, zwei Massen gleich',all(x<1e-9 and h for x,h in a))
p('Zeitumkehr gilt, Spiegelung gebrochen: Rundgang reell',all(x<1e-9 and h for x,h in b))
p('beide gebrochen: Rundgang komplex, ohne Verlust',all(x>1e-3 and h for x,h in c))
# A und die Zeitrichtung, Reihenfolge x4,x1,x2,x3
A=np.array([[-1,1,1,1],[-1,-1,-1,1],[-1,1,-1,-1],[-1,-1,1,-1]])/2; T=np.array([[1,0,0,0],[0,0,0,1],[0,1,0,0],[0,0,1,0]],float)
J=(2*A+np.eye(4))/sqrt(3); u=np.eye(4)[0]; n=J@u; P=np.diag([1.,-1,-1,-1]); Z=-P
p('A = -1/2 + (wurzel3/2) J mit J^2 = -1; J dreht x4 auf die Raumdiagonale',np.allclose(J@J,-np.eye(4)) and np.allclose(n*sqrt(3),[0,-1,-1,-1]))
p('tau haelt x4 und die Diagonale fest, A nicht; B gibt die Gegenrichtung',np.allclose(T@u,u) and np.allclose(T@n,n) and not np.allclose(A@n,n) and np.allclose(P@J@P@u,-n))
p('Raumspiegelung und Zeitumkehr kehren die Richtung um, die volle Spiegelung -1 laesst J, wie es ist',np.allclose(P@n,-n) and np.allclose(J@(Z@u),-n) and np.allclose((-np.eye(4))@J@(-np.eye(4)),J))
M=7; z=np.array([v for v in itertools.product(range(-M,M+1),repeat=4) if sum(v)%2==0],float); q=np.array([1,-1/3,-1/3,-1/3])
def G(x,a,kp): r=x+z; d=np.linalg.norm(r,axis=1); return (kp*k1(kp*d)/(4*pi**2*d)*np.exp(1j*a*(r@n))).sum()
r=q+z; d=np.linalg.norm(r,axis=1); s=r[d<d.min()+1e-9]; e=r[abs(d-np.unique(np.round(d,9))[1])<1e-6]
p('die drei kuerzesten Wege von 0 nach p stehen quer zur Diagonale; die naechsten drei, zwei Schrauben und ein Weg im Raum, heben sich laengs der Diagonale auf',len(s)==3 and np.allclose(s@n,0) and len(e)==3 and abs((e@n).sum())<1e-12 and np.allclose(sorted(e[:,0]),[-1,0,1]))
R=1/pi                                  # kuerzester Gittervektor laengs x4 hat die Laenge 2 = 2 pi R
p('freies Feld mit gerichtetem Glied: Kopplung hermitesch und komplex, ohne das Glied reell',all(np.isclose(G(-q,a,pi),np.conj(G(q,a,pi))) for a in(.5,pi)) and abs(G(q,pi,pi).imag)>0 and abs(G(q,0,pi).imag)<1e-15)
mx={kp:max(degrees(abs(np.angle(G(q,a,kp/R)))) for a in np.linspace(0,2*pi*sqrt(3),60)) for kp in(.5,1,2)}
print('     groesster Winkel bei Masse 1/2, 1, 2 (in 1/R):',{k:round(v,1) for k,v in mx.items()})
p('der groesste Winkel bleibt unter 12,7 Grad',max(mx.values())<12.7)
zr=np.array([(0,)+v for v in itertools.product(range(-20,21),repeat=3) if sum(v)%2==0],float); qr=np.array([0,2/3,-1/3,-1/3])
def Gr(x,a,kp): r=x+zr; d=np.linalg.norm(r,axis=1); return (np.exp(-kp*d)/(4*pi*d)*np.exp(1j*a*(r@n))).sum()     # ausgerollt: Wege nur im Raum, ruhendes Feld
ar=np.linspace(0,pi*sqrt(3),200); mr={kp:[degrees(np.angle(Gr(qr,a,kp/R))) for a in ar] for kp in(.5,1,2)}
print('     ausgerollt, groesster Winkel:',{k:round(max(map(abs,v)),1) for k,v in mr.items()})
p('Masse 1/R: hoechstens 3,4 Grad eingerollt und 1,0 Grad ausgerollt',round(mx[1],1)==3.4 and round(max(map(abs,mr[1])),1)==1.0)
# dasselbe fuer jede Masse: Summe halb im Impulsraum, halb im Ortsraum (Ewald)
g6=np.arange(-6,7); Z4=np.stack(np.meshgrid(g6,g6,g6,g6,indexing='ij'),-1).reshape(-1,4); Z3=np.stack(np.meshgrid(g6,g6,g6,indexing='ij'),-1).reshape(-1,3); ts,ws=np.polynomial.legendre.leggauss(60)
def ew(x,Zg,kp,a,nv,s=.08):
  dim=len(x); la=Zg[Zg.sum(1)%2==0].astype(float); du=np.vstack([Zg,Zg+.5])*2*pi; e=((du-a*nv)**2).sum(1)+kp**2; r=x+la; d2=(r**2).sum(1); ph=np.exp(1j*a*(r@nv)); tt=s*(ts+1)/2
  return (np.exp(1j*(du@x))*np.exp(-s*e)/e).sum()/2+sum(wi*s/2*(4*pi*ti)**(-dim/2)*np.exp(-kp**2*ti)*(np.exp(-d2/(4*ti))*ph).sum() for ti,wi in zip(tt,ws))
ma=(.03,.2,.5,1,1.5,2,3); wi=lambda *k:degrees(abs(np.angle(ew(*k))))
p('Probe der Summe: beide Verfahren geben dieselbe Zahl',abs(ew(q,Z4,pi,1.3,n)-G(q,1.3,pi))<1e-9 and abs(ew(q,Z4,pi,1.3,n,.05)-G(q,1.3,pi))<1e-9)
e4=max(wi(q,Z4,kp/R,a,n) for kp in ma for a in np.linspace(0,2*pi*sqrt(3),41)); e3=max(wi(qr[1:],Z3,kp/R,a,n[1:]) for kp in ma for a in np.linspace(0,pi*sqrt(3),81))
print(f'     groesster Winkel ueber alle Massen: eingerollt {e4:.2f}, ausgerollt {e3:.2f} Grad')
p('fuer jede Masse hoechstens 3,6 Grad eingerollt und 1,1 Grad ausgerollt',e4<3.6 and e3<1.1)
# was den Wert nicht festlegt
p('Randbedingung: 2/9 t = 2 pi q/3 gibt t = 3 pi, 6 pi, 9 pi',np.allclose([2*pi*k/3*9/2/pi for k in(1,2,3)],[3,6,9]))
x=F(4,30000); gut=True
for _ in range(6): y=x*(1-100*x); a,b=1/(100*x),1/(100*y); gut&=b==a+1+1/(a-1); x=y
p('Rekursion: rho waechst um 1 + 1/(rho-1); auf der Spirale rho = 75 exp(beta/2 pi) ist rho mal Winkelschritt -> 2 pi',gut and abs(1e6*2*pi*log(1e6/(1e6-1))-2*pi)<1e-5)
def lg(m): l=np.log(np.array(m,float)); l-=l.mean(); a=sqrt((l**2).sum()/6); return degrees(acos(l.prod()/(2*a**3)))/3
me,mm,mt=.51099895,105.6583755,1776.93
p('Logarithmen der Leptonmassen: Winkel 40,07 Grad; 40 Grad verlangt m_tau = 1803 MeV; 30 Grad gibt m_mu = 30 MeV',round(lg((me,mm,mt)),2)==40.07 and abs(lg((me,mm,1802.8))-40)<1e-3 and round(sqrt(me*mt))==30)
phi=np.radians(np.arange(0,60.01,.01)); kl=lambda s:np.degrees(phi[np.argmin(s*np.cos(6*phi))])
p('Glied niedrigster Ordnung cos(6 phi): Minima nur bei 30 oder bei 0 und 60 Grad; Tausch m <-> 1/m fuehrt phi in 60 - phi ueber',round(kl(1),2)==30 and round(kl(-1),2) in(0,60) and abs(lg((me,mm,mt))+lg((1/me,1/mm,1/mt))-60)<1e-9)
print(f'{ok}/{n_}')
