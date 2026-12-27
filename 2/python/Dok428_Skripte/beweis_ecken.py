# Dok. 428, Satz 3, Schritt 5, 8, 9: obere Schranken der Eckengewichte w_d = omega_d m^(d/2-1), alle Ladungen, mit Restabschaetzung; aufgerundet
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import ctypes, math, functools
import numpy as np
from fractions import Fraction as Fr
from beweis_grund import a, dim, mal
libm=ctypes.CDLL("libm.so.6")
FU=((1,0),(0,1)); G=[0,0,.25,.75,1.25,1.75,2.25]
def irr(K): return [(p,s-p) for s in range(K+1) for p in range(s+1)]
def auf(x): return math.nextafter(float(x),math.inf) if Fr(float(x))<x else float(x)     # Fraction -> double, aufgerundet
def ab(x): return math.nextafter(float(x),-math.inf) if Fr(float(x))>x else float(x)
def crs(beta,n=20):
    """obere Schranken c_r fuer 0<p+q<=n als Brueche; Reihenrest: Summe_{k>=70} beta^k/(k! d) < 1e-80"""
    eps=Fr(1,10**80); a0=a((0,0),beta); return {r:(a(r,beta)+eps)/(dim(r)*a0) for r in irr(n)[1:]},a0
def kappa(r):
    if r==(1,1): return Fr(8)
    P=mal(r,r); d=dim(r); return (1 if (0,0) in P else 0)+d*d*max(Fr(m,dim(s)) for s,m in P.items() if s!=(0,0))
@functools.lru_cache(None)
def fusion(K,Ko):
    I=irr(Ko); ix={r:i for i,r in enumerate(I)}; N={}
    for r in irr(K)[1:]:
        M=np.zeros((len(I),)*2)
        for s in I:
            for t,m in mal(s,r).items():
                if t in ix: M[ix[t],ix[s]]=m
        N[r]=M
    return N
def ecken(beta,F,V,K=8,crfn=None):
    C,a0=crs(beta) if crfn is None else crfn(beta); u=C[(1,0)]; m=1+9*F
    libm.fesetround(0x800)                                    # aufrunden; unten nur Summen/Produkte nicht negativer Zahlen
    try:
        y={r:auf(C[r]/u) for r in C}; mu=1+9*float(F); mr={r:min(float(dim(r)**2),math.sqrt(auf(kappa(r))*float(V))*(1+1e-15)) for r in C if r not in FU}
        M={r:max(1.,mr[r]/float(m)*(1+4e-16)) for r in mr}; assert all(y[r]*M[r]**.25<=1 for r in M)
        pw=lambda x,e: x**e*(1+1e-15)
        gg={r:(y[r] if r in FU else y[r]*pw(M[r],.75)) for r in C}
        n=20; rest=sum((k+1)*float(beta)**k*math.exp(beta)/math.factorial(k)/float(u)*1.01 for k in range(n+1,80))     # Summe_{p+q>20} d^2 g <= Summe beta^k e^beta/k!/u d^(3/2-0): grob
        rest2=sum((k+1)*float(beta)**k*math.exp(beta)/math.factorial(k)/float(u)*(k+2.)**4.5 for k in range(n+1,120))
        s1=sum(gg[r]/dim(r)**2 for r in C if sum(r)>K)+rest; s2=sum(gg[r]*dim(r)**2 for r in C)+rest2
        om={}; H=[r for r in irr(K)[1:] if r not in FU]
        for d in range(3,7):
            N=fusion(K,(d//2)*K); n0=next(iter(N.values())).shape[0]
            def T(v,L): 
                o=np.zeros_like(v)
                for r,g in L: o+=g*(N[r]@v@N[r].T)
                return o
            v0=np.zeros((n0,n0)); v0[0,0]=1; f=[v0]
            for _ in range(d): f.append(T(f[-1],[(r,1.) for r in FU]))
            tot=0.
            for dH in range(d+1):
                L=[(r,y[r]*(pw(M[r],2*G[dH]/dH) if dH>=2 else 1.)) for r in H]; v=f[d-dH]
                for _ in range(dH): v=T(v,L)
                tot+=math.comb(d,dH)*v[0,0]
            R=d*s1*s2**(d-1); om[(d,0)]=math.sqrt(tot+R)*(1+1e-15); om[(d,"rest")]=R/tot
            for j in range(1,d//2+1):                           # j Schlingen, d-2j offene Beine; d-2j=1 ist eine Bruecke und bei SU(3) erlaubt
                w=np.zeros(n0); w[0]=1.
                for _ in range(j): w=sum((1. if r in FU else pw(y[r],4)*pw(M[r],1.5))*(N[r]@(N[(r[1],r[0])]@w)) for r in N)
                if d==2*j: om[(d,j)]=w[0]*(1+1e-9)+2.01**j*R*1e-6; continue
                v=np.outer(w,w); L=[(r,gg[r]) for r in N]
                for _ in range(d-2*j): v=T(v,L)
                om[(d,j)]=math.sqrt(v[0,0]+2.01**j*R)*(1+1e-15)
        rho=sum(pw(y[r],4)*dim(r)**2 for r in C if r not in FU)+1e-20
        wd=[1.,0.,1.]+[max(om[k] for k in om if k[0]==d and k[1]!="rest" and k!=(4,2))*pw(mu,d/2-1) for d in range(3,7)]
    finally: libm.fesetround(0)
    return dict(u_oben=auf(u),u_unten=ab((a((1,0),beta))/(3*(a0+Fr(1,10**80)))) if crfn is None else ab(u),m=mu,om=om,w=wd,rho=rho,s1=s1,s2=s2,mr=mr,M=M,y=y)
if __name__=="__main__":
    for be,F,V in ((Fr(148,100),Fr(163,1000),Fr(89,10)),(Fr(1),Fr(745,10000),Fr(32,10)),(Fr(135,100),Fr(1385,10000),Fr(69,10))):
        e=ecken(be,F,V); print(float(be),"u",e["u_unten"],e["u_oben"],"m",e["m"],"rho %.6g s1 %.2e s2 %.1f"%(e["rho"],e["s1"],e["s2"]))
        print("   omega",{k:(round(v,5) if k[1]!="rest" else float("%.1e"%v)) for k,v in e["om"].items()}); print("   w",[repr(float(x)) for x in e["w"][3:]])
