# pruef_353c_zwei_schritte.py -- Dok. 353 und 402: Koide-Amplitude aus zwei Schritten, Umweg ueber die Neutrinos,
# Ruhelage, Ausloeschung beim Elektron und der Fall 15 Grad. Nur numpy; Laufzeit wenige Sekunden.
import itertools
import numpy as np
from math import *
ok=n_=0
def p(t,b):
    global ok,n_; n_+=1; ok+=bool(b); print('ok  ' if b else 'FEHL',t)
T=2/9; k=2*pi*np.arange(3)/3; x=lambda r,t=T: 1+r*np.cos(t+k)
def q(y): return y@y/abs(y).sum()**2
def v(y): m=np.sort(y*y); return m[1]/m[0]
f=np.linspace(0,7,50); p('1/sqrt2 vorwaerts und rueckwaerts gibt sqrt2 cos',np.allclose(np.exp(1j*f)/sqrt(2)+np.exp(-1j*f)/sqrt(2),sqrt(2)*np.cos(f)))
t=[(round(float(q(x(2*g))),3),round(float(v(x(2*g))),2)) for g in(.5,1/sqrt(2),1)]; p(f'Gewicht je Schritt 1/2, 1/sqrt2, 1: {t}; mit Vorzeichen waere die letzte Koide-Zahl 1',t==[(.5,4.79),(.667,206.77),(.652,1.29)] and abs(x(2)@x(2)/x(2).sum()**2-1)<1e-12)
M=np.array([[1,0,-1],[-1,1,0],[0,-1,1]])/sqrt(2); p('Umweg ueber die Neutrinos: Eigenwerte 0, 3/2, 3/2',np.allclose(np.linalg.eigvalsh(M.T@M),[0,1.5,1.5]))
a=np.linspace(.2,5,200001); s=a+1/a; p('Ruhelage: bei festem Produkt ist die Summe bei gleichen Gewichten am kleinsten',abs(a[s.argmin()]-1)<1e-4)
w=lambda m: 3*sum(m)/sum(map(sqrt,m))**2-1; W=[w(m) for m in((.51099895,105.6583755,1776.93),(2.67,53.16,2839),(1.23,620,168260))]; p('Wechseln gegen Bleiben: e mu tau %.5f, d s b %.2f, u c t %.2f (Quarks bei M_Z)'%tuple(W),abs(W[0]-1)<1e-5 and round(W[1],2)==1.24 and round(W[2],2)==1.66)
c2=sum((.51099895,105.6583755,1776.93))/6; e=sqrt(2)*cos(T+2*pi/3); p(f'Elektron: 1 {e:+.3f} = {1+e:.3f}; mal c^2 = {c2:.1f} MeV gibt {c2*(1+e)**2:.3f} MeV',round(e,3)==-.960 and round(c2*(1+e)**2,3)==.511)
g=pi/12; y=x(sqrt(2),g); r=lambda d:-1/cos(radians(d)+2*pi/3); p('15 Grad: Masse null genau bei sqrt2, andere Winkel bei anderer Amplitude; Myon dort 126 MeV',abs(y.min())<1e-12 and abs(r(15)-sqrt(2))<1e-12 and [round(r(d),3) for d in(0,10,30)]==[2,1.556,1.155] and round(np.sort(y*y)[1]*c2)==126)
p('keine ganzzahlige Richtung (bis 30) unter 45 Grad zur Raumdiagonale',not any(2*sum(u)**2==3*sum(z*z for z in u) for u in itertools.product(range(-30,31),repeat=3) if any(u)))
# Tausch von Masse und Zeit, Ruhelage von A/R + B R^n, Windung und Impuls
P=lambda y: sum(y)**2/(3*sum(z*z for z in y)); L=(.51099895,105.6583755,1776.93)
p('Tausch allein reicht nicht: (2, 1, 1/2) geht in sich ueber, Bleiben 7/9; Myon muesste 30,1 MeV wiegen',sorted(1/z for z in(2,1,.5))==[.5,1,2] and abs(P((2,1,.5))-7/9)<1e-12 and round(sqrt(L[0]*L[2]),1)==30.1)
R=np.linspace(.05,20,2000001); V=[]
for A,B in((1,1),(3,.2)):
    for m in(1,2,3): i=(A/R+B*R**m).argmin(); V.append(round(float(A/R[i]/(B*R[i]**m)),3))
p(f'Ruhelage von A/R + B R^n: Verhaeltnis {V}, unabhaengig von A und B',V==[1,2,3]*2)
W=[w((L[0],L[1],t_)) for t_ in(1776.84,1776.93,1777.02)]; p(f'gemessen {W[1]:.6f} +- {(W[2]-W[0])/2:.6f}',abs(W[1]-1)<(W[2]-W[0])/2 and round((W[2]-W[0])/2,6)==.000015)
pv=np.array([1/3,1/3,1/3,1]); K=[z for z in itertools.product((-1,-.5,0,.5,1),repeat=4) if abs(sum(u*u for u in z)-1)<1e-12 and (all(u%1==0 for u in z) or all(u%1==.5 for u in z))]
ph=[round(3*float(np.dot(z,pv)))%3 for z in K]; p(f'24 kuerzeste Impulsmoden: Phase 1, w, w^2 bei {[ph.count(j) for j in range(3)]}; die groesste Wurzel (Tau) gehoert zur Phase 1, und m_tau ist nicht m_e + m_mu',len(K)==24 and [ph.count(j) for j in range(3)]==[6,9,9] and x(sqrt(2)).argmax()==0 and L[2]>10*(L[0]+L[1]))
print(f'{ok}/{n_}')
