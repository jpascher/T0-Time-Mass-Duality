# pruef_429_straenge.py -- Dok. 429, Satz 3: warum drei reihum verbundene Straenge 2/9 geben.
# Der Tausch wird in Phasen zerlegt; Summe ihrer Quadrate, Zahl der Schritte, volles Spektrum, Gitter in D4. numpy; Laufzeit Sekunden.
import itertools, numpy as np
from fractions import Fraction as F
ok=n_=0
def p(t,b):
    global ok,n_; n_+=1; ok+=bool(b); print('ok  ' if b else 'FEHL',t)
straenge=lambda n:F(1,12)*(n-F(1,n)); phasen=lambda n:[F(2*j+1-n,2*n) for j in range(n)]
p('drei Straenge: (1/3)^2 + 0 + (1/3)^2 = 2/9',phasen(3)==[F(-1,3),0,F(1,3)] and sum(x*x for x in phasen(3))==F(2,9)==straenge(3))
for n in(2,4,5): p(f'Gegenprobe n = {n}: {[str(x) for x in phasen(n)]}, Summe der Quadrate {sum(x*x for x in phasen(n))}',sum(x*x for x in phasen(n))==straenge(n))
p('fuer n = 2 bis 200 gleich (n^2-1)/(12n)',all(sum(x*x for x in phasen(n))==straenge(n)==F(n*n-1,12*n) for n in range(2,201)))
def XZ(n): w=np.exp(2j*np.pi/n); return np.roll(np.eye(n),1,0),np.diag(w**np.arange(n)),np.array([[w**(i*k) for k in range(n)] for i in range(n)])/n**.5
def tausch(n): X,Z,U=XZ(n); return np.allclose(U.conj().T@X@U,Z.conj())
p('Mischen macht aus dem Tausch X die Phasen von Z (n = 2 bis 7)',all(map(tausch,range(2,8))))
X,Z,U=XZ(3); d=np.angle(np.diag(U.conj().T@X@U))/(2*np.pi); p('drei Straenge: Phasen -1/3, 0, 1/3 Umlauf',np.allclose(sorted(d),[-1/3,0,1/3]))
def CF(n):
    X,Z,_=XZ(n); mp=np.linalg.matrix_power; T=[mp(X,a)@mp(Z,b)/(2*n)**.5 for a in range(n) for b in range(n) if a or b]; return len(T),sum(t@t.conj().T for t in T)[0,0].real
p('acht Schritte; C_F = 1/2 * 8/3 = 4/3 und 1/12 * 8/3 = 2/9',CF(3)[0]==8 and abs(CF(3)[1]-4/3)<1e-12 and F(1,12)*F(8,3)==F(2,9))
# Spektrum je Laufrichtung in Dritteln: getauscht (Schwingungen in allen nicht ganzen Dritteln) gegen Phasen auf dem Dreiecksgitter
M=60; t=[1]+[0]*M
for h in range(1,M+1):
    if h%3:
        for i in range(h,M+1): t[i]+=t[i-h]
def gitter(r,m=1):   # r: Groesse des Gitters (1 = Quadratlaenge 2); m: Phase 1/3 mal m
    g=[0]*(M+1)
    for a in range(-12,13):
        for b in range(-12,13):
            v=(a*r+F(m,3),(b-a)*r,-b*r-F(m,3)); e=3*(sum(x*x for x in v)/2-F(m*m,9))
            if e.denominator==1 and 0<=e<=M: g[int(e)]+=1
            elif e.denominator!=1: return None
    for _ in range(2):
        for h in range(3,M+1,3):
            for i in range(h,M+1): g[i]+=g[i-h]
    return g
p(f'alle {M+1} Stufen bis Energie {M//3} gleich besetzt: {t[:10]} ...',gitter(1)==t)
p('mit falscher Gittergroesse (doppelt) nicht',gitter(2)!=t)
p('ohne die Phasen nicht',gitter(1,0)!=t)
D4=[v for v in itertools.product((-1,0,1),repeat=4) if sum(c*c for c in v)==2]
s=[v for v in D4 if v[3]==0 and sum(v[:3])==0]; w={round(np.degrees(np.arccos(np.dot(a,b)/2))) for a in s for b in s}
p('in D4 liegen die sechs Unterschiede von x1, x2, x3 im Abstand von 60 Grad',len(s)==6 and w=={0,60,120,180})
B2=lambda x:x*x-x+F(1,6)
p('verworfene Lesart: 1/2 und 1/6 sind Abstaende zur Mitte, B2(0)-B2(1/3) = 1/4-1/36 = 2/9',all(B2(x)==(x-F(1,2))**2-F(1,12) for x in(F(0),F(1,3),F(3,2))) and B2(0)-B2(F(1,3))==F(1,4)-F(1,36)==F(2,9))
p('sie kennt die Zahl der Straenge nicht: 2/9 gegen 1/8 bei zweien',F(1,4)-F(1,36)!=straenge(2)==F(1,8))
print(f'{ok}/{n_}')
