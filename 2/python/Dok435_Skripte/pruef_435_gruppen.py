#!/usr/bin/env python3
"""Dok. 435, Abschnitt "Die Phasen der Stränge": mehrere Gruppen von Strängen.
Satz 9 (gleiche Halbmesser), Satz 10 (Zusammenlegen senkt die Energie), Spinkraft für 2 bis 6 Stränge exakt,
Dreiergruppe gegen Zweiergruppe als Mulde. Braucht numpy, scipy; Laufzeit rund eine Minute.
Einheiten: MeV und fm. Alle Quarks sitzen in derselben tiefsten Welle; Paarvernichtung ist weggelassen."""
import numpy as np, itertools as it, warnings
from scipy.optimize import root, minimize, brentq
from scipy.integrate import solve_ivp
warnings.filterwarnings("ignore")
ok=[]
def check(t,b,w=""): ok.append(bool(b)); print("  [OK]  " if b else "  [FEHLER]",t,w)
hc=197.327; N=938.272; g=lambda K:N*(K/3)**.75
# lam
l=np.zeros((8,3,3),complex)
l[0][0,1]=l[0][1,0]=1; l[1][0,1]=-1j;l[1][1,0]=1j; l[2]=np.diag([1,-1,0]); l[3][0,2]=l[3][2,0]=1; l[4][0,2]=-1j;l[4][2,0]=1j
l[5][1,2]=l[5][2,1]=1; l[6][1,2]=-1j;l[6][2,1]=1j; l[7]=np.diag([1,1,-2])/3**.5
s=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex); e2,e3=np.eye(2),np.eye(3)
k3=lambda a,b,c:np.kron(a,np.kron(b,c))   # farbe, spin, sorte
def fock(n,m):
    st=[(a,b) for a in it.combinations(range(12),n) for b in it.combinations(range(12),m)]; return st
def run(n,m):
    st=fock(n,m)
    # sektor Sz,Iz fest, farbgewichte 0
    c3=np.diag(l[2]).real; c8=np.diag(l[7]).real
    def w(x,sg): c,r=divmod(x,4); sp,f=divmod(r,2); return np.array([sg*c3[c],sg*c8[c],sg*(1-2*sp),sg*(1-2*f)])
    W=[sum((w(x,1) for x in a),np.zeros(4))+sum((w(x,-1) for x in b),np.zeros(4)) for a,b in st]
    t=(n+m)%2; st=[x for x,v in zip(st,W) if abs(v[0])<1e-9 and abs(v[1])<1e-9 and abs(v[2]-t)<1e-9 and abs(v[3]-t)<1e-9]
    ix={x:i for i,x in enumerate(st)}; N=len(st)
    def two(ops):   # sum_a (sum_i O_a(i))^2 zerlegt: paare i<j
        qq=sum(np.einsum('ac,bd->abcd',o,o) for o in ops); qb=[-o.T for o in ops]
        aa=sum(np.einsum('ac,bd->abcd',o,o) for o in qb); qa=sum(np.einsum('ac,bd->abcd',o,p) for o,p in zip(ops,qb)); return qq,aa,qa
    def mat(T):
        qq,aa,qa=T; H=np.zeros((N,N),complex)
        def pair(occ,V):
            for i,j in it.combinations(range(len(occ)),2):
                rest=occ[:i]+occ[i+1:j]+occ[j+1:]; sg=(-1)**(i+j-1)
                nz=np.argwhere(abs(V[:,:,occ[i],occ[j]])>1e-12)
                for p,q in nz:
                    if p==q or p in rest or q in rest: continue
                    new=[p,q]+list(rest); srt=sorted(new); inv=sum(new[x]>new[y] for x in range(len(new)) for y in range(x+1,len(new)))
                    yield tuple(srt),sg*(-1)**inv*V[p,q,occ[i],occ[j]]
        for c,(a,b) in enumerate(st):
            for a2,v in pair(a,qq):
                r=ix.get((a2,b)); 
                if r is not None:H[r,c]+=v
            for b2,v in pair(b,aa):
                r=ix.get((a,b2)); 
                if r is not None:H[r,c]+=v
            for i,x in enumerate(a):
                for j,y in enumerate(b):
                    for p,q in np.argwhere(abs(qa[:,:,x,y])>1e-12):
                        ra=a[:i]+a[i+1:]; rb=b[:j]+b[j+1:]
                        if p in ra or q in rb: continue
                        na=[p]+list(ra); nb=[q]+list(rb)
                        sg=(-1)**(i+j+sum(p>z for z in ra)+sum(q>z for z in rb))
                        r=ix.get((tuple(sorted(na)),tuple(sorted(nb))))
                        if r is not None:H[r,c]+=sg*qa[p,q,x,y]
        return H
    lam=[k3(x,e2,e2) for x in l]; sig=[k3(e3,x,e2) for x in s]; tau=[k3(e3,e2,x) for x in s]
    ls=[k3(x,y,e2) for x in l for y in s]
    # antiquark: lambda->-lambda*, sigma->-sigma*; produkt -> +(lambda sigma)^* : vorzeichen gesondert
    qq=sum(np.einsum('ac,bd->abcd',o,o) for o in ls); aa=sum(np.einsum('ac,bd->abcd',o.T,o.T) for o in ls); qa=sum(np.einsum('ac,bd->abcd',o,o.T) for o in ls)
    CM=-mat((qq,aa,qa)); n_=n+m
    C=(2*mat(two(lam))+np.eye(N)*16/3*n_)/4; S=(2*mat(two(sig))+3*n_*np.eye(N))/4; I=(2*mat(two(tau))+3*n_*np.eye(N))/4
    for X in(C,S,I): assert np.abs(CM@X-X@CM).max()<1e-8
    ev,U=np.linalg.eigh(C*1000+S*31.7+I*7.13); 
    H=CM+1e3*C+37.0*np.pi*S+11.0*np.e*I; ev,U=np.linalg.eigh(H); out=set()
    for v in U.T:
        c,ss,ii,x=[(v.conj()@X@v).real for X in(C,S,I,CM)]
        if c<1e-6: out.add((round((4*ss+1)**.5-1)/2,round((4*ii+1)**.5-1)/2,round(x,3)))
    return sorted(out),N
mp=138.04
k=lambda E:np.sqrt(((E*E-(N+mp)**2)*(E*E-(N-mp)**2)+0j))/(2*E)/hc
def cond(E,V,A,L):
    q=k(E+V)*A; p=k(E)*A   # q innen
    if p.imag>0 and E.real>N+mp: pass
    j={0:np.sin(q)/q,1:np.sin(q)/q**2-np.cos(q)/q}; jd={0:-j[1],1:j[0]-2*j[1]/q}
    # zweites blatt: p -> re>0, im<0
    if p.real<0:p=-p
    h={0:-1j*np.exp(1j*p)/p}; h[1]=-np.exp(1j*p)*(p+1j)/p**2; hd={0:-h[1],1:h[0]-2*h[1]/p}
    return q*jd[L]*h[L]-p*hd[L]*j[L]
def poles(V,A,L):
    out=set()
    for x in np.linspace(1085,1800,24):
        for y in(-10,-60,-150,-250):
            s=root(lambda z:[(w:=cond(z[0]+1j*z[1],V,A,L)).real,w.imag],[x,y],tol=1e-10)
            if s.success and s.x[1]<-.01 and 1077<s.x[0]<2000 and abs(cond(s.x[0]+1j*s.x[1],V,A,L))<1e-7: out.add((round(s.x[0]),round(-2*s.x[1])))
    return sorted(out)

# --- Satz 9: gleiche Halbmesser sind am günstigsten
rng=np.random.default_rng(1)
V1=lambda R:np.prod(R)**.6
V2=lambda R:np.mean([R[i]*R[j]*R[k] for i,j,k in it.combinations(range(5),3)])
for name,V in(("Produkt hoch 3/5",V1),("Mittel aller Dreierprodukte",V2)):
    r=[minimize(lambda x:np.sum(np.exp(-x))+V(np.exp(x)),rng.normal(0,1,5),tol=1e-12) for _ in range(20)]
    check(f"Satz 9, Volumen {name}: 20 Startpunkte, immer derselbe Ort mit gleichen Halbmessern",all(np.ptp(x.x)<1e-4 and abs(x.fun-r[0].fun)<1e-9 for x in r))
    check("   Energie im Verhältnis zu drei Strängen (5/3)^(3/4)",abs(r[0].fun-4*(5/3)**.75)<1e-8,r[0].fun)
# --- Satz 10
check("Satz 10: Zusammenlegen senkt die Energie; 3+2: 254 MeV, 3+3: 299 MeV",abs(g(3)+g(2)-g(5)-254)<1 and abs(2*g(3)-g(6)-298.6)<1,(g(3)+g(2)-g(5),2*g(3)-g(6)))
# --- Spinkraft
O={x:run(*x)[0] for x in((3,0),(1,1),(4,1),(6,0))}
get=lambda x,S,I:min(v for a,b,v in O[x] if a==S and b==I)
check("Proton -8, Delta +8, Pion -16, rho 16/3",get((3,0),.5,.5)==-8 and get((3,0),1.5,1.5)==8 and get((1,1),0,1)==-16 and abs(get((1,1),1,1)-16/3)<1e-2)
check("fünf Stränge mit Spin 1/2 und Isospin 1/2: -56/3; sechs mit Spin 1 und Isospin 0: 8/3",abs(get((4,1),.5,.5)+56/3)<1e-2 and abs(get((6,0),1,0)-8/3)<1e-2)
def werte(D):
    c=(3*(D/N)**(4/3)-3)/16; a=(3+8*c)/3; f=lambda n,x:g(n*a+c*x)
    return [f(2,-16),f(5,-56/3),f(6,8/3),2*N-f(6,8/3),f(3,-8)+f(2,-16)-f(5,-56/3)]
w1,w2=werte(1210),werte(1232)
check("mit Spin (Delta 1210 oder 1232): Pion 470/449, fünf 1292/1285, sechs 1849/1871 MeV",np.allclose(w1[:3],(470,1292,1849),atol=1) and np.allclose(w2[:3],(449,1285,1871),atol=1),(w1,w2))
check("Gewinn beim Zusammenlegen: 3+3 nur noch 27 oder 5 MeV (gemessen 2,2 beim Deuteron), 3+2 116 oder 103 MeV",np.allclose((w1[3],w2[3]),(27,5),atol=1) and np.allclose((w1[4],w2[4]),(116,103),atol=1))
# --- zwei Nukleonen ohne Spin: Mulde 299 MeV
R3=4*hc/N; R=lambda K:R3*(K/3)**.25
def bind(V,A,m=N/2):
    F=lambda B:(lambda q,k:q*np.cos(q*A)+k*np.sin(q*A))(np.sqrt(2*m*(V-B))/hc,np.sqrt(2*m*B)/hc)
    x=np.linspace(V*.999,.01,4000); v=[F(y) for y in x]
    return [brentq(F,x[i],x[i+1]) for i in range(len(x)-1) if v[i]*v[i+1]<0]
b1,b2=bind(298.6,R(6)),bind(298.6,2*R3)
check("zwei Nukleonen ohne Spin tief gebunden",min(b1+b2)>0 and b1[0]>100,(b1,b2))
check("mit Spin (27 MeV) in derselben Mulde nicht gebunden",bind(27.4,R(6))==[] and bind(27.4,2*R3)==[])
# --- Nukleon und Pion in einer Mulde, L=1 und L=0
P={(V,round(A,2)):poles(V,A,1)[0] for V in(254,116) for A in(R(5),R3+R(2))}
for k_,v in P.items(): print("     Mulde",k_,"-> Pol, Breite:",v)
check("Pole mit L=1 zwischen 1128 und 1415 MeV, Breite 48 bis rund 800",min(v[0] for v in P.values())<1130 and 1400<max(v[0] for v in P.values())<1425 and P[(254,.96)][0]==1351 and abs(P[(254,.96)][1]-425)<3)
# unabhängige Probe: Radialgleichung bei komplexer Energie integrieren
E0=root(lambda z:[(w:=cond(z[0]+1j*z[1],254,R(5),1)).real,w.imag],[1351,-212],tol=1e-12).x; E0=E0[0]+1j*E0[1]
q2=k(E0+254)**2; p=k(E0); p=p if p.real>0 else -p
s_=solve_ivp(lambda r,y:[y[1],(2/r**2-q2)*y[0]],(1e-4,R(5)),[1e-8+0j,2e-4+0j],rtol=1e-11,atol=1e-20); A=R(5)
u=lambda r:np.exp(1j*p*r)*(1+1j/(p*r)); h_=1e-6
check("Probe durch Integrieren der Radialgleichung",abs(s_.y[1,-1]/s_.y[0,-1]-(u(A+h_)-u(A-h_))/(2*h_)/u(A))<1e-4)
def Fs(E,V,A):
    q=(k(E+V)*A).real; return q/np.tan(q)+abs(k(E+0j))*A
A=R3+R(2); x=np.linspace(900,1076,2000); v=[Fs(y,254,A) for y in x]; b=[x[i] for i in range(1999) if v[i]*v[i+1]<0 and abs(v[i]-v[i+1])<1]
check("dieselbe Mulde (254 MeV, 1,60 fm) bindet Nukleon und Pion mit L=0 bei 1001 MeV",len(b)==1 and abs(b[0]-1001)<2,b)
print(f"\n{sum(ok)}/{len(ok)}")
