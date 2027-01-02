# -*- coding: utf-8 -*-
# Pruefskript zu Dok. 429: das Gewicht 2/9 des Farbtripletts und der Weg vom Verhaeltnis zum Winkel.
#  - so(8) aus den 24 Wurzeln von D4 mit Vorzeichen (Dok. 407), die Wirkung A darauf, der Rest su(3) und seine Stufe
#  - die um A verdrehten Schwingungen gegen die Charaktere von su(3) auf Stufe 3
#  - Winkel aus dem Verhaeltnis 2/9: Arcustangens, Allpass, Mischungswinkel, Periode, Laufzeit
# Laufzeit wenige Sekunden.
import numpy as np, itertools
from math import *
from fractions import Fraction as F
from collections import Counter
ok=n_=0
def p(t,c):
  global ok,n_; n_+=1; ok+=bool(c); print('ok  ' if c else 'FEHLER',t)
A=np.array([[-1,1,1,1],[-1,-1,-1,1],[-1,1,-1,-1],[-1,-1,1,-1]])/2
H=[np.array(v,float)*s for v in np.eye(4) for s in(1,-1)]+[np.array(v)/2. for v in itertools.product((1,-1),repeat=4)]
C=[]
for i,j in itertools.combinations(range(4),2):
  for a in(1,-1):
    for b in(1,-1):
      v=np.zeros(4);v[i]=a;v[j]=b;C.append(v)
def basis(R,n):  # Basis
  for c in itertools.combinations(R,4):
    G=np.array(c)@np.array(c).T*n
    if abs(np.linalg.det(G)-4)<1e-6: return np.array(c)
def alg(R,n,g):
  key=lambda v:tuple(np.round(2*v).astype(int)); ix={key(v):i for i,v in enumerate(R)}
  if any(key(g@v) not in ix for v in R): return 'bildet die Wurzeln nicht auf sich ab'
  B=basis(R,n); co=lambda v:np.round(np.linalg.solve(B.T,v)).astype(int); G=np.round(n*B@B.T).astype(int)
  E=np.tril(G,-1)+np.diag(np.diag(G)//2)
  eps=lambda a,b:(-1)**(int(co(a)@E@co(b))%2)
  N=28; f=np.zeros((N,N,N)) # [x_i,x_j]=f[i,j,k]x_k ; 0..3 Cartan (Orthonormalbasis * sqrt n), 4.. Wurzeln
  s=np.sqrt(n)
  for i,a in enumerate(R):
    for m in range(4): f[m,4+i,4+i]=s*a[m]; f[4+i,m,4+i]=-s*a[m]
    for j,b in enumerate(R):
      ip=round(n*a@b)
      if ip==-2: f[4+i,4+j,:4]+=eps(a,b)*s*a
      elif ip==-1: f[4+i,4+j,4+ix[key(a+b)]]=eps(a,b)
  # Hebung: e_a -> u(a) e_{ga}, u(a+b)=u(a)u(b)eps(a,b)/eps(ga,gb)
  u={key(b):1 for b in B}
  for b in B:u[key(-b)]=eps(b,-b)*eps(g@b,-(g@b))
  while len(u)<24:
    for a in R:
      for b in R:
        if key(a) in u and key(b) in u and round(n*a@b)==-1 and key(a+b) not in u: u[key(a+b)]=u[key(a)]*u[key(b)]*eps(a,b)*eps(g@a,g@b)
  S=np.zeros((N,N)); S[:4,:4]=g
  for i,a in enumerate(R): S[4+ix[key(g@a)],4+i]=u[key(a)]
  err=max(abs(S@f[i,j]-np.einsum('p,q,pqk',S[:,i],S[:,j],f)).max() for i in range(N) for j in range(N))
  o3=np.allclose(S@S@S,np.eye(N))
  P=(np.eye(N)+S+S@S)/3 if o3 else None
  if P is None: return 'Ordnung nicht 3'
  U,sv,_=np.linalg.svd(P); d=int(round(np.trace(P))); U=np.linalg.svd(P)[0][:,:d]
  ad=lambda x:np.einsum('p,pqk->kq',x,f)
  ads=[ad(U[:,i]) for i in range(d)]; Ui=np.linalg.pinv(U); sub=[Ui@a@U for a in ads]
  K8=np.array([[np.trace(a@b) for b in ads] for a in ads]); Ks=np.array([[np.trace(a@b) for b in sub] for a in sub])
  rk=np.linalg.matrix_rank(Ks,tol=1e-8); r=(np.trace(K8@np.linalg.pinv(Ks))/d)
  prop=np.allclose(K8,r*Ks)
  rng=np.random.default_rng(1);x=sum(c*a for c,a in zip(rng.normal(size=d),sub)); rang=sum(abs(np.linalg.eigvals(x))<1e-3)
  return dict(homfehler=round(err,9),dim=d,killingrang=rk,proportional=prop,K_verh=round(r,4),rang=rang,wurzeln_fest=sum(np.allclose(g@v,v) for v in R))

def dim(a,b): return (a+1)*(b+1)*(a+b+2)//2
def h(a,b): return F(a*a+b*b+a*b+3*a+3*b,3)/6
def chi(a,b,L): # spezialisiert: Summe dim(w)q^.. / prod(1-q^n)^8
  num=Counter()
  for m in range(-6,7):
    for n in range(-6,7):
      # lam+rho + 6*(m a1+n a2), Koordinaten Dynkin
      x=a+1+6*(2*m-n); y=b+1+6*(2*n-m)
      e=F(x*x+y*y+x*y,3)/6-F((a+1)**2+(b+1)**2+(a+1)*(b+1),3)/6
      if e<=L: num[e]+=x*y*(x+y)//2
  q=[num.get(F(i),0) for i in range(L+1)]
  assert all(e.denominator==1 for e in num)
  for n in range(1,L+1):
    for _ in range(8):
      for m in range(n,L+1): q[m]+=q[m-n]
  return q

d=alg(H,2,A)
p('A laesst von 28 Moden acht uebrig, Rang 2, Killing-Form nicht entartet: su(3)',d['dim']==8 and d['rang']==2 and d['killingrang']==8 and d['homfehler']<1e-9 and d['proportional'])
# Killing-Form = 2 h (x,x): so(8) h = 6, su(3) h = 3, (x,x)_so8 = Stufe * (x,x)_su3 -> Verhaeltnis 2 * Stufe
p('Stufe der su(3) in so(8) ist 3',abs(d['K_verh']/2-3)<1e-9)
p('Gewicht des Tripletts 2/9, des Sextetts 5/9',h(1,0)==F(2,9) and h(0,2)==F(5,9))
M=14; q=[1]+[0]*M
for k in range(1,M+1):
  if k%3:
    for _ in range(2):
      for m in range(k,M+1): q[m]+=q[m-k]
fix=abs(np.linalg.det(np.eye(4)-A)); tw=[round(sqrt(fix))*x for x in q]; ser=Counter()
for r in((1,0),(0,2),(2,1)):
  for i,c in enumerate(chi(*r,5)): ser[3*(h(*r)+i-F(2,9))]+=c
p(f'verdrehte Schwingungen je Laufrichtung {tw[:5]} ... = su(3) auf Stufe 3, 15 Stufen',[ser[F(i)] for i in range(15)]==tw and tw[:5]==[3,6,15,24,48])
p('tiefste Energie 2/9 je Laufrichtung, zusammen 4/9 und neun Zustaende = neun Fixpunkte',2*F(1,2)*F(1,3)*F(2,3)==F(2,9) and round(fix)==9)
t=2/9
def R(x): m=sorted((1+sqrt(2)*np.cos(x+2*pi*np.arange(3)/3))**2); return m[1]/m[0]
w=[atan(t),2*atan(t/2),atan(2*t)/2,2*pi*t,t]; p('Winkel 12,53 12,68 11,98 80 12,73 Grad',[round(degrees(x),2) for x in w]==[12.53,12.68,11.98,80,12.73])
v=[float(R(x)) for x in w]; p('m_mu/m_e 170,7 196,6 108,3 14,3 206,770',[round(x,1) for x in v[:4]]==[170.7,196.6,108.3,14.3] and round(v[4],3)==206.770)
g=105.6583755/.51099895; p('gemessen 206,768; nur die Laufzeit liegt naeher als ein Hunderttausendstel',round(g,3)==206.768 and [abs(x/g-1)<1e-5 for x in v]==[False]*4+[True])
p('40 Grad gibt dasselbe wie 80 Grad',abs(R(pi*t)-R(2*pi*t))<1e-9)
# Umrechnung h * (2 pi/N) * (k+N)/(2 pi) / 2 bei Ndiaye: k kuerzt sich
p('C_F/(k+N) mal (k+N)/(2N) = C_F/(2N) fuer jede Stufe k, bei N = 3 gleich 2/9',all(F(N*N-1,2*N)/(k+N)*F(k+N,2*N)==F(N*N-1,4*N*N) for N in(2,3,4,5) for k in range(1,9)) and F(8,36)==F(2,9))
P=np.roll(np.eye(3),1,axis=0); Y=np.eye(3)+(np.exp(1j*t)*P+np.exp(-1j*t)*P.T)/sqrt(2); c=np.trace(Y@Y@P.T)/3
p('Y^2 am Vorwaertsschritt: wurzel2 e^(i t) + e^(-2 i t)/2, halber Winkel 0,026 statt 0,222',abs(c-(sqrt(2)*np.exp(1j*t)+np.exp(-2j*t)/2))<1e-12 and round(np.angle(c)/2,3)==.026)
import sympy as sp
W=sp.Matrix([[0,0,1],[1,0,0],[0,1,0]]); Y0=sp.eye(3)+(W+W.T)/sp.sqrt(2); E=sp.eye(3); a,b=1+sp.sqrt(2),1-1/sp.sqrt(2)
p('Gegenprobe ohne Drehung: Eigenwerte 1 + wurzel2 und zweimal 1 - 1/wurzel2, also algebraisch und zwei gleich',sp.simplify((Y0-a*E)*(Y0-b*E))==sp.zeros(3) and sp.simplify(Y0.trace()-a-2*b)==0)
from scipy.integrate import solve_ivp
s=solve_ivp(lambda u,y:[y[1],-(1-y[1]**2)/y[0]],(0,1.5),[1,0],rtol=1e-10,atol=1e-12,dense_output=True)   # Energie 2 pi s R/wurzel(1-R'^2) erhalten
p('Ring unter Spannung: R = cos(t); bis zur Mitte pi/2, Winkel 20 Grad, m_mu/m_e 82',max(abs(s.sol(u)[0]-cos(u)) for u in np.linspace(0,1.5,50))<1e-7 and round(degrees(t*pi/2),9)==20 and round(float(R(t*pi/2)))==82)
rng=np.random.default_rng(3); u=np.linspace(0,1,200001); gut=[]
for _ in range(5):                                  # Halbmesser R(u) beliebig, N = Integral du/R, Phase = Integral (2/9)/R du
  a,b,f=rng.uniform(.1,.6),rng.uniform(0,6),rng.uniform(1,9); Rv=np.exp(a*np.cos(f*u+b)); N=np.trapezoid(1/Rv,u) if hasattr(np,'trapezoid') else np.trapz(1/Rv,u)
  w1=solve_ivp(lambda x,y:[t/np.exp(a*np.cos(f*x+b))],(0,1),[0],rtol=1e-11,atol=1e-13).y[0,-1]; gut.append(abs(w1-t*N)<1e-8)
p('veraenderlicher Halbmesser: Winkel = 2/9 mal Zahl der oertlichen Zeiteinheiten',all(gut))
p('Ganghoehe: N = pi und 2 pi geben 14,3, N = 1 gibt 206,77; 3 k N trifft fuer N = 1 bis k = 5000 nie ein Vielfaches von 2 pi',[round(float(R(t*N)),2) for N in(pi,2*pi,1)]==[14.34,14.34,206.77] and min(abs(3*k/(2*pi)-round(3*k/(2*pi))) for k in range(1,5001))>1e-6)
print(f'{ok}/{n_}')
