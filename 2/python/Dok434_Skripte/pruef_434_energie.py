"""Dok. 434, Saetze 15 bis 17: Energie der farbtreuen Kopplungen im Feld 3F.

Die neun Zustaende liegen im Feld 3F. Eine Welle exp(2 pi i k x) wirkt auf sie als
f(k) W_k mit f(k) = exp(-pi/6 k G^-1 k), G = sqrt(-F^2). Je Klasse k mod 3 ist die
kleinste Energie 1/Summe f^2/(4 pi^2 k^2). Gerechnet wird in der Algebra der 81 W_k.
"""
import numpy as np, itertools
om=np.exp(2j*np.pi/3)
B=np.array([[1,1,0,0],[1,-1,0,0],[0,1,-1,0],[0,0,1,-1]],float).T
L=np.array([[0,-1,-1,-1],[1,0,-1,1],[1,1,0,-1],[1,-1,1,0]]);R=np.array([[0,-3,-1,-1],[3,0,1,-1],[1,-1,0,3],[1,1,-3,0]])
F=(R-L)/4;H=(R+np.eye(4))/2;A=(L-np.eye(4))/2;Q=np.rint(B.T@F@B)
Bi=np.linalg.inv(B); C=np.linalg.inv(3*Q)            # Phase n^T C m
AN=np.rint(B.T@A@Bi.T).astype(int)                    # k=Bi^T n -> A k
C9=np.rint(9*C).astype(int)
e,u=np.linalg.eigh(-F@F);G=(u*np.sqrt(e))@u.T
V=list(itertools.product(range(3),repeat=4)); ix={v:i for i,v in enumerate(V)}
N=9;n=np.array(list(itertools.product(range(-N,N+1),repeat=4)));n=n[np.any(n,axis=1)];k=n@Bi
w=np.exp(-np.pi/3*np.einsum('ni,ij,nj->n',k,np.linalg.inv(G),k))/(4*np.pi**2*(k*k).sum(1))
E=1/np.bincount((n%3)@[27,9,3,1],weights=w,minlength=81);E[0]=0
ok=[]
def check(n_,b_,z_=""):
    ok.append(bool(b_)); print("  ["+("OK" if b_ else "FEHLER")+"]  ",n_,z_)
check("80 Klassen, Energie 138,78 bis 17635,5",abs(E[1:].min()-138.7832)<1e-3 and abs(E.max()-17635.52)<.1)
lagen=[]; alle=True
sg=lambda m:sum(C9[i,j]*m[i]*m[j] for i in range(4) for j in range(i+1,4))
def red(v,t):       # W_v = Phase * W_r
    r=np.mod(v,3);m=(v-r)//3
    return ix[tuple(r)],np.exp(1j*np.pi*sg(m)+2j*np.pi*(t@m)-1j*np.pi*(r@C@(3*m)))
def mul(a,b,t):
    c=np.zeros(81,complex)
    for i in np.flatnonzero(abs(a)>1e-10):
        for j in np.flatnonzero(abs(b)>1e-10):
            vi,vj=np.array(V[i]),np.array(V[j]);r,p=red(vi+vj,t);c[r]+=a[i]*b[j]*np.exp(1j*np.pi*(vi@C@vj))*p
    return c
def eins(i):
    x=np.zeros(81,complex);x[i]=1;return x
def Ad(a,t):
    c=np.zeros(81,complex)
    for i in range(81):
        if abs(a[i])>1e-12: r,p=red(AN@np.array(V[i]),t);c[r]+=a[i]*p
    return c
HL=np.rint(Bi@H@B).astype(int)
lab=lambda v:np.mod(np.rint(3*C@np.array(v)).astype(int),3)      # 3*(3F)^-1 k in Gitterbasis
for hh,tt in itertools.product(itertools.product(range(2),repeat=4),V):
    t=np.array(tt)/3+np.array(hh)/2
    # Vertraeglichkeit: eta(AN m)=eta(m)
    if not all(abs(np.exp(1j*np.pi*(sg(AN@np.array(m))-sg(np.array(m)))+2j*np.pi*(t@(AN@np.array(m)-np.array(m))))-1)<1e-9 for m in itertools.product(range(2),repeat=4)): continue
    # A als Element
    rows=[]
    for g in range(4):
        v=[0]*4;v[g]=1;Wg=eins(ix[tuple(v)]);r,p=red(AN@np.array(v),t)
        rows.append(np.array([mul(eins(i),Wg,t)-p*mul(eins(r),eins(i),t) for i in range(81)]).T)
    U,s,Vh=np.linalg.svd(np.vstack(rows));D=Vh[-1].conj();assert s[-1]<1e-9<s[-2]
    D3=mul(mul(D,D,t),D,t);D=D/D3[0]**(1/3);D2=mul(D,D,t)
    fest=[]
    for i in range(1,81):
        r,p=red(AN@np.array(V[i]),t)
        if r==i: fest.append((i,p,np.array_equal(np.mod(HL@lab(V[i]),3),lab(V[i]))))
    S=[i for i,p,h in fest if h and abs(p-om)<1e-6]
    s1=[i for i,p,h in fest if h and abs(p-om)<1e-6]
    if not s1: continue
    s1=eins(s1[0]);s2=mul(s1,s1,t);D0=eins(0);en=[]
    for sb in (D0,s1,s2):
        X=np.array([mul(d,sb,t) for d in (D0,D,D2)])
        K=np.einsum('ai,i,bi->ab',X.conj(),E,X)
        alle&=np.allclose(np.einsum('ai,bi->ab',X.conj(),X),np.eye(3)) and np.allclose(K,np.diag(np.diag(K)),atol=1e-6*E.max())
        en+=list(np.real(np.diag(K)))
    lagen.append(np.array(en))
check("sechs Lagen mit D S = w S D",len(lagen)==6)
check("Energie ist in den neun D^a S^b diagonal",alle)
st=sorted({round(min(x[1:]),1) for x in lagen})
check("kleinste Energie je Lage 1049,5 / 1108,6 / 1744,9",np.allclose(st,[1049.5,1108.6,1744.9]),str(st))
check("sie ist immer mehrfach entartet oder gehoert zu S",all((abs(x[1:]-min(x[1:]))<1e-6*E.max()).sum() in (2,6) for x in lagen))

# Satz 16: Potential -mu^2 phi^2 + phi^4 mit den Feldprofilen kleinster Gradientenenergie
from scipy.optimize import minimize
M=14;nn=np.array(list(itertools.product(range(-6,7),repeat=4)));nn=nn[np.any(nn,axis=1)]
kk=nn@Bi;k2=(kk*kk).sum(1);ff=np.exp(-np.pi/6*np.einsum('ni,ij,nj->n',kk,np.linalg.inv(G),kk))
t=np.array([1,1,1,0])/3+np.array([0,0,1,0])/2          # eine der beiden Lagen, die der Takt festhaelt
rows=[]
for g in range(4):
    v=[0]*4;v[g]=1;Wg=eins(ix[tuple(v)]);r,p=red(AN@np.array(v),t)
    rows.append(np.array([mul(eins(i),Wg,t)-p*mul(eins(r),eins(i),t) for i in range(81)]).T)
D=np.linalg.svd(np.vstack(rows))[2][-1].conj();D=D/mul(mul(D,D,t),D,t)[0]**(1/3);D2=mul(D,D,t)
si=next(i for i in range(1,81) if (lambda q:q[0]==i and abs(q[1]-om)<1e-6)(red(AN@np.array(V[i]),t)) and np.array_equal(np.mod(HL@lab(V[i]),3),lab(V[i])))
s1=eins(si);ops=[s1,mul(D,s1,t),mul(D2,s1,t),D]
kl=(nn%3)@[27,9,3,1]
S2=[ix[tuple((-np.array(V[si]))%3)],si]
kmin=k2.min();ks=min(k2[kl==j].min() for j in S2)
check("kuerzeste Welle |k|^2 = 1, kuerzeste farbtreue Einzelwelle laenger",abs(kmin-1)<1e-9 and ks>kmin+.1,f"({ks:.3f})")
P=[]
for o in ops:
    g=np.zeros((M,)*4,complex)
    for j,v in enumerate(nn):
        r,p=red(v,t)
        if abs(o[r])>1e-9: g[tuple(v%M)]+=o[r]*np.conj(p)*E[r]*ff[j]/(4*np.pi**2*k2[j])
    P.append((np.fft.ifftn(g)*M**4).ravel())
def minimum(nf,fac):
    Ee=[np.real(np.vdot(o,E*o)) for o in ops[:nf]]
    bas=np.array([2*np.real(p) for p in P[:nf]]+[-2*np.imag(p) for p in P[:nf]]);G2=bas@bas.T/M**4
    Dg=2*np.array(Ee+Ee);mc=min(Dg[a]/G2[a,a] for a in range(nf));m2=fac*mc
    def fu(z):
        ph=z@bas;p2=ph*ph
        return (z@(Dg*z)-m2*z@G2@z+(p2*p2).mean())/mc,(2*Dg*z-2*m2*G2@z+4*(bas@(p2*ph))/M**4)/mc
    rng=np.random.default_rng(3)
    best=min((minimize(fu,rng.normal(size=2*nf)*np.sqrt(m2/G2[0,0])*.3,jac=True,method="BFGS") for _ in range(6)),key=lambda a:a.fun)
    u=best.x[:nf]+1j*best.x[nf:];x=np.sort(abs(np.array([sum(u[a]*om**(a*r) for a in range(3)) for r in range(3)])))
    return best.fun*mc,x[1]/x[0],x[2]/x[0],m2
form=True;tief=True;Rs=[]
for nf in (3,4):
    for fac in (1.7,2,2.5,4,1000):
        en,a_,b_,m2=minimum(nf,fac);form&=abs(a_-1)<2e-3;Rs.append((nf,fac,round(b_,2)))
        tief&=-m2**2/4<en and -(m2-4*np.pi**2*kmin)**2/6<en
        print("       Felder",nf,"mu^2/Schwelle",fac,"Verhaeltnis 1 : %.3f : %.3f"%(a_,b_))
check("farbtreue Felder allein: zwei Uebergaenge gleich, einer R-mal so stark, R faellt mit mu^2 bis 1,7 oder 2,2",form and abs(Rs[4][2]-1.72)<.01 and abs(Rs[9][2]-2.15)<.01)
check("das konstante Feld und die kuerzeste Einzelwelle liegen immer tiefer",tief)
w2=ff**2;e1=abs(k2-1)<1e-9;e3=abs(k2-3)<1e-9
check("Gewinn aus der Materie: |k|^2 = 3 hoechstens so gross wie |k|^2 = 1 im schlechtesten Fall",w2[e3].max()<=w2[e1].min()+1e-9 and abs(w2[e1].min()-.07998)<1e-4,f"({w2[e3].max():.4f}, {w2[e1].min():.4f})")
# Felder mit Umlaufphase zum Schritt a p + q (Satz 12)
pp=np.array([2,-1,0,1])/3;qq=np.array([2,1,-1,0])/3;gz=lambda x:abs(x-np.rint(x))<1e-8
erg=[]
for a in (0,1,-1):
    kx=np.vstack([kk,np.zeros(4)])+F@(a*pp+qq);n2=(kx**2).sum(1);far=gz(kx@pp-1/3)&gz(kx@qq+a/3)
    erg.append((round(n2.min(),4),int((abs(n2-n2.min())<1e-6).sum()),round(n2[far].min(),4)))
check("je Sektor drei laengste Wellen |k|^2 = 1/3, farbtreu ab 1/3, 2/3, 2/3",erg==[(.3333,3,.3333),(.3333,3,.6667),(.3333,3,.6667)])
# Vierte Ordnung in den drei Sektoren (farbtreue Wellen)
ks={}
for a in (0,1,-1):
    kx=np.vstack([kk,np.zeros(4)])+F@(a*pp+qq);far=gz(kx@pp-1/3)&gz(kx@qq+a/3);kx=kx[far];ks[a]=kx[(kx**2).sum(1).argmin()]
nul=lambda x:np.allclose(x,0,atol=1e-9)
check("2 k0 = k+ + k-; kein kubisches Glied",nul(2*ks[0]-ks[1]-ks[-1]) and not nul(ks[0]+ks[1]+ks[-1]) and not any(nul(3*ks[a]) for a in ks)
      and not nul(2*ks[1]-ks[0]-ks[-1]) and not nul(2*ks[-1]-ks[0]-ks[1]))
gk={a:np.exp(-np.pi/2*ks[a]@np.linalg.inv(G)@ks[a]) for a in ks}
def ueber(tt,ph):
    x=np.sort([abs(np.exp(1j*ph)*gk[0]+tt*(gk[1]*om**j+gk[-1]*om**(-j))) for j in range(3)]);return x/x[0]
gl=[ueber(x,0) for x in np.linspace(.01,1,100)];gr=next(x for x,y in zip(np.linspace(.01,1,100),gl) if y[2]>=3.1)
check("gleichphasig immer 1:1:R, R = 3,1 ab |psi+-|/|psi0| = 0,79, 3,98 bei gleicher Staerke",all(abs(y[1]-1)<1e-9 for y in gl) and abs(gr-.79)<.011 and abs(gl[-1][2]-3.98)<.01,f"({gr:.2f})")
z_=ueber(1,np.pi/2)
check("um eine Viertelperiode verschoben: 1 : 1,57 : 1,67",np.allclose(z_,[1,1.57,1.67],atol=.02),str(np.round(z_,3)))
# Satz 17: Materie gewinnt am meisten bei gleichen Uebergaengen
X3=np.roll(np.eye(3),1,axis=0);Z3=np.diag(om**np.arange(3));rg=np.random.default_rng(5)
def mat(ps): return sum(gk[a]*ps[a]*np.linalg.matrix_power(Z3,a%3)@X3 for a in gk)
gut=True;koe=[]
for _ in range(300):
    ps={a:complex(*rg.normal(size=2)) for a in gk};MM=mat(ps);sv=np.linalg.svd(MM)[1]
    s2=(sv**2).sum();gut&=np.isclose(s2,3*sum(gk[a]**2*abs(ps[a])**2 for a in gk))
    gut&=np.sqrt(1+sv**2).sum()<=3*np.sqrt(1+s2/3)+1e-12
check("Summe |x|^2 = 3 Summe g^2 |psi|^2; Gewinn hoechstens wie bei drei gleichen Uebergaengen",gut)
T4=lambda th:np.real(np.trace(np.linalg.matrix_power((lambda q:q.conj().T@q)(mat({0:np.exp(1j*th),1:1,-1:1})),2)))
check("gemeinsames Glied vierter Ordnung aus der Materie ist positiv",T4(0)>T4(np.pi/2)+.01,f"({T4(0):.3f} > {T4(np.pi/2):.3f})")
check("Sektor q hat die staerkste Kopplung und die kleinste Gradientenenergie",gk[0]>max(gk[1],gk[-1]) and (ks[0]**2).sum()<min((ks[1]**2).sum(),(ks[-1]**2).sum())-.1)
print(f"\nErgebnis: {sum(ok)}/{len(ok)}")
