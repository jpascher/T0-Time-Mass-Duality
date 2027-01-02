# -*- coding: utf-8 -*-
# Pruefskript zu Dok. 437: Dirac-Propagator zwischen den drei Kopien; Masse statt Massenwurzel; Ueberlappung und Normierung.
# Laufzeit unter einer Minute.
import numpy as np
from math import *
from scipy.linalg import sqrtm,inv
ok=n_=0
def p(t,c):
  global ok,n_; n_+=1; ok+=bool(c); print('ok  ' if c else 'FEHLER',t)
def netz(M,d): g=np.arange(-M,M+1); Z=np.stack(np.meshgrid(*[g]*d,indexing='ij'),-1).reshape(-1,d); return Z
ts,ws=np.polynomial.legendre.leggauss(60)
def GG(x,Zg,k2,s=.08):          # freies Feld und sein Gefaelle, Nenner k^2 + k2, halb im Impuls-, halb im Ortsraum
  dim=len(x); la=Zg[Zg.sum(1)%2==0].astype(float); du=np.vstack([Zg,Zg+.5])*2*pi; e=(du**2).sum(1)+k2; r=x+la; d2=(r**2).sum(1); tt=s*(ts+1)/2
  w=np.exp(1j*(du@x))*np.exp(-s*e)/e/2; G=w.sum(); D=(1j*du*w[:,None]).sum(0)
  for ti,wi in zip(tt,ws*s/2): h=wi*(4*pi*ti)**(-dim/2)*np.exp(-k2*ti)*np.exp(-d2/(4*ti)); G+=h.sum(); D=D-(r*h[:,None]).sum(0)/(2*ti)
  return G.real,D.real
A=np.array([[-1,1,1,1],[-1,-1,-1,1],[-1,1,-1,-1],[-1,-1,1,-1]])/2
q4=np.array([1,-1/3,-1/3,-1/3]); q3=np.array([2/3,-1/3,-1/3]); n=np.ones(3)/sqrt(3); Z4,Z3=netz(5,4),netz(7,3)
d=A@q4-q4; p('A haelt p fest (bis auf einen Gittervektor) und keine Richtung ausser null',np.allclose(d,np.round(d)) and round(d.sum())%2==0 and abs(np.linalg.det(A-np.eye(4)))>1)
p('eingerollt: Gefaelle bei p null, fuer drei Massen; an einem anderen Punkt nicht',all(abs(GG(q4,Z4,(k*pi)**2)[1]).max()<1e-12 for k in(.1,1,3)) and abs(GG(np.array([.3,.1,-.2,.05]),Z4,pi**2)[1]).max()>.05)
G,D=GG(q3,Z3,pi**2); p('ausgerollt: Gefaelle genau laengs der Raumdiagonale, nicht null',np.allclose(D,(D@n)*n) and abs(D@n)>1e-3)
w={}
for e in(1,1.5): G,D=GG(q3,Z3,-(e*pi)**2); w[e]=180-degrees(abs(np.angle(e*pi*G-1j*(D@n))))
p('nur linke Zustaende: Abweichung von der reellen Kopplung 4,4 Grad bei hbar c/R, 18,6 Grad bei der 1,5-fachen Energie',round(w[1],1)==4.4 and round(w[1.5],1)==18.6)
X=np.roll(np.eye(3),1,axis=0); al=np.kron(np.diag([1,-1]),np.diag([1,-1])); be=np.kron(np.array([[0,1],[1,0]]),np.eye(2))
def sp(m,E,a0,g,b): M=np.kron(np.eye(3),(E*np.eye(4)+m*be)*a0)+np.kron(X+X.T,(E*np.eye(4)+m*be)*g)+np.kron(1j*(X-X.T),-al*b); return np.linalg.eigvalsh(M)
v0=np.unique(np.round(sp(0,1,1,.3,.1),9)); v=sp(.7,1,1,.3,.1); mi=np.unique(np.round(v,9),return_counts=True)
p('ohne Masse drei verschiedene Werte; mit Masse je zwei Kopienwellen gleich (4 + 2 + 4 + 2 Zustaende)',len(v0)==3 and sorted(mi[1])==[2,2,4,4])
p('Spin umgekehrt heisst Winkel umgekehrt: dieselben drei Werte',np.allclose(np.linalg.eigvalsh(np.eye(3)+.3*(X+X.T)+.1j*(X-X.T)),np.linalg.eigvalsh(np.eye(3)+.3*(X+X.T)-.1j*(X-X.T))))
# Masse statt Massenwurzel
t=2/9; K=np.eye(3)+(np.exp(1j*t)*X+np.exp(-1j*t)*X.T)/sqrt(2); K2=K@K; z=K2[1,0]
p('K^2 = 2 + z X + z* X^-1 mit z = wurzel2 e^(2i/9) + e^(-4i/9)/2; Staerke 0,9167, Winkel 3,02 Grad',np.allclose(K2,2*np.eye(3)+z*X+np.conj(z)*X.T) and np.isclose(z,sqrt(2)*np.exp(1j*t)+np.exp(-2j*t)/2) and round(abs(z)/2,4)==.9167 and round(degrees(np.angle(z)),2)==3.02)
me,mm,mt=.51099895,105.6583755,1776.93; l=np.array([mt,me,mm]); f=(l*np.exp(-2j*pi*np.arange(3)/3)).sum()/l.sum()
p('dasselbe aus den gemessenen Massen: 0,9167 und 3,02 Grad',round(abs(f),4)==.9167 and round(degrees(np.angle(f)),2)==3.02)
# Ueberlappung von Glocken der Breite wurzel(2 s) mit gerichtetem Glied a
def tab(x,nv): return np.round(x@nv*sqrt(3)).astype(int),(x**2).sum(1)
def suche(q,Z,nv):
  Z=Z[Z.sum(1)%2==0].astype(float); t1,t0=tab(q+Z,nv),tab(Z,nv); M=60; ms=np.arange(-M,M+1); AA=np.linspace(0,2*pi*sqrt(3),1441); E=np.exp(1j*np.outer(AA,ms)/sqrt(3)); W=[]
  for s in np.linspace(.03,.42,300): c=[np.bincount(m+M,np.exp(-d/(4*s)),2*M+1) for m,d in(t1,t0)]; W.append((E@c[0])/(E@c[1]))
  W=np.array(W); return abs(W),abs(np.degrees(np.angle(W)))
E=[suche(q4,netz(6,4),np.array([0,-1,-1,-1])/sqrt(3)),suche(q3,netz(9,3),-n)]
g=[[an[abs(st-y)<.01].max() for y in(.9167,.7071)] for st,an in E]; print('     groesster Winkel bei Staerke 0,917 und 0,707:',np.round(g,2).tolist())
p('verbreiterte Kopien: bei Staerke 0,917 hoechstens 2,5 statt 3,02 Grad, bei 0,707 hoechstens 5 statt 12,73 Grad',max(x[0] for x in g)<2.5 and max(x[1] for x in g)<5)
# Normierung der Bewegungsglieder
h=lambda b:np.eye(3)+.3*(np.exp(1j*b)*X+np.exp(-1j*b)*X.T); sv=lambda M:np.round(np.linalg.svd(M)[1],9)
p('Normierung links und rechts gespiegelt: zwei Massen gleich; nur links gerichtet: drei verschiedene',all(len(set(sv(inv(sqrtm(h(b)))@inv(sqrtm(h(-b))))))==2 and len(set(sv(inv(sqrtm(h(b))))))==3 for b in(.3,.9)))
print(f'{ok}/{n_}')
