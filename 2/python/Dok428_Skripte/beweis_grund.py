# Dok. 428, Satz 3 (starke Kraft), Grundlagen fuer SU(3): Zahl der Farben dim(r), Durchlaesse c_r aus Reihen mit Bruechen, Zerlegung r x s.
# Ladungen r = (p,q): (1,0) = 3, (0,1) = 3quer, (1,1) = 8, (2,0) = 6.
from fractions import Fraction as Fr
import math, functools, itertools
def dim(r): p,q=r; return (p+1)*(q+1)*(p+q+2)//2
def mal3(r):  p,q=r; return [x for x in ((p+1,q),(p-1,q+1),(p,q-1)) if min(x)>=0]
def mal3b(r): p,q=r; return [x for x in ((p,q+1),(p+1,q-1),(p-1,q)) if min(x)>=0]
@functools.lru_cache(None)
def stufe(k):                                   # Vielfachheit von r in (3+3bar)^k
    if k==0: return {(0,0):1}
    o={}
    for r,m in stufe(k-1).items():
        for s in mal3(r)+mal3b(r): o[s]=o.get(s,0)+m
    return o
KM=70
def a(r,beta):                                  # Integral exp(beta/3 Re tr U) chi_r(U); Rest: mult<=6^k/d
    x=Fr(beta)/6; s=Fr(0); f=Fr(1)
    for k in range(KM):
        s+=f*stufe(k).get(r,0); f=f*x/(k+1)
    return s
def c(r,beta): return float(a(r,beta)/(dim(r)*a((0,0),beta)))
# Tensorprodukt ueber Gewichte (Klimyk)
@functools.lru_cache(None)
def gewichte(r):                                # Gewichte als (a1,a2,a3), Summe p+2q, aus halbstandardisierten Tafeln
    p,q=r; l=(p+q,q,0); W={}
    for x in range(l[1],l[0]+1):
        for y in range(l[2],l[1]+1):
            for z in range(y,x+1):
                w=(z,x+y-z,sum(l)-x-y); W[w]=W.get(w,0)+1
    return W
@functools.lru_cache(None)
def mal(r,s):                                   # r x s -> {t: Vielfachheit}
    p,q=r; b=(p+q+2,q+1,0); o={}
    for w,m in gewichte(s).items():
        v=[b[i]+w[i] for i in range(3)]
        if len(set(v))<3: continue
        idx=sorted(range(3),key=lambda i:-v[i]); sg=1
        for i in range(3):
            for j in range(i): 
                if idx[j]>idx[i]: sg=-sg
        v=sorted(v,reverse=True); t=(v[0]-v[1]-1,v[1]-v[2]-1); o[t]=o.get(t,0)+sg*m
    return {t:m for t,m in o.items() if m}
if __name__=="__main__":
    print(mal((1,1),(1,1)),mal((2,0),(2,0)),mal((3,0),(3,0)))
    for b in (1,Fr(135,100),Fr(148,100),Fr(150,100)):
        print(float(b),"u=%.9f"%c((1,0),b),"c6=%.7f c8=%.7f c10=%.8f c15=%.8f c27=%.9f"%tuple(c(r,b) for r in ((2,0),(1,1),(3,0),(2,1),(2,2))),
              "a0(4b)=%.9f c8(4b)=%.9f V=%.7f"%(float(a((0,0),4*b)),c((1,1),4*b),float(a((0,0),8*b)/a((0,0),4*b)**2)))
