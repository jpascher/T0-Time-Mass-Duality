#!/usr/bin/env python3
"""Durchflug der beiden Haufen im Bullet Cluster, zu Dok. 418. Zwei Hoefe aus stossfreier Ladung fallen aufeinander zu und durcheinander;
gemessen wird, wie viel Masse danach in den Kreisen liegt, in denen das Linsenbild ausgewertet ist.
Ansatz: Hoefe nach Navarro, Frenk und White mit glattem Rand bei 1,2 r_200, mittlere Schaerfe nach Dutton & Maccio 2014 bei z = 0,296, Geschwindigkeiten aus der
isotropen Verteilungsfunktion (Eddington); Fall aus der Ruhe in 7 Mpc Abstand, gerechnet ab 2,5 Mpc. Die Teilchen stehen fuer die ganze Masse; in der Auswertung
zaehlt davon der Anteil der Ladung, dazu kommt die sichtbare Materie dort, wo sie beobachtet ist (rechenwerk_417.py). Das Gas wird also nicht mitgerechnet.
Aufruf:  python3 durchflug_418.py ARBEITSORDNER               fuenf Laeufe, auf zwei Kernen rund 20 Minuten, 1 GB Platz; braucht gcc, numpy, scipy
         python3 durchflug_418.py ARBEITSORDNER --auswerten   nur auswerten, was dort schon liegt
         python3 durchflug_418.py ARBEITSORDNER --probe       Genauigkeit der Schwerkraft gegen die direkte Summe, und ein Hof allein ueber eine Milliarde Jahre
Schreibt durchflug_418.json neben dieses Skript."""
import json, math, os, struct, subprocess, sys
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import gaussian_filter
HIER=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HIER,"..","Dok417_Skripte"))
from rechenwerk_417 import Gk,HX,O,SUED,Sc,BX,BY,bx,by,c200,fc,masse,rhoz,sicht,werte
W=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 and not sys.argv[1].startswith("--") else sys.exit(__doc__)
D0=float(np.hypot(*(np.array(O[2])-np.array(O[0]))))                      # heutiger Abstand der beiden Hauptgalaxien am Himmel, 721 kpc
KREISE=(50,100,150,250,400)
#        Name, grosser, kleiner Haufen (Sonnenmassen in r_200), seitlicher Versatz (kpc), Faktor auf die Schaerfe, Teilchen im grossen Hof, Dauer, erste Ausgabe (Mrd. Jahre)
LAEUFE=[("A",1.0e15,1.5e14,150.,1.,300000,1.45,.70),("B",1.05e15,1.0e14,150.,1.,200000,1.25,.88),("C",.95e15,2.0e14,150.,1.,200000,1.25,.88),
        ("D",1.0e15,1.5e14,400.,1.,200000,1.25,.88),("E",1.0e15,1.5e14,150.,10**-.11,200000,1.25,.88)]

class Hof:
    """Kugel mit NFW-Dichte und glattem Rand, M innerhalb r_200, Verteilungsfunktion f(E)"""
    def __init__(s,M,c,rand=1.2,n=6000):
        s.M,s.c=M,c; r2=(3*M/(4*math.pi*200*rhoz))**(1/3); rs=r2/c; s.r=r=np.geomspace(1e-4*rs,40*r2,n)
        rho=1/((r/rs)*(1+r/rs)**2)*np.exp(-(r/(rand*r2))**4)+1e-300; m=np.concatenate([[0],np.cumsum((rho[1:]*r[1:]**3+rho[:-1]*r[:-1]**3)/2*np.diff(np.log(r)))])*4*math.pi+2*math.pi*rho[0]*r[0]**3
        k=M/np.interp(r2,r,m); s.rho,s.m=rho*k,m*k; g=Gk*s.m/r**2; s.psi=np.concatenate([np.cumsum(((g[1:]*r[1:]+g[:-1]*r[:-1])/2*np.diff(np.log(r)))[::-1])[::-1],[0]])+Gk*s.m[-1]/r[-1]
        ln=np.log(r); d1=np.gradient(np.log(s.rho),ln)*s.rho/r/(-g); d2=np.gradient(d1,ln)/r/(-g); d2=np.clip(np.where(s.rho>1e-15*s.rho[0],d2,0),0,None)[::-1]; P=s.psi[::-1]
        u=(np.arange(400)+.5)/400; s.E=np.geomspace(s.psi[-1]*1.0001,s.psi[0]*.9999,700); s.f=np.array([2*math.sqrt(e)*np.interp(e*(1-u*u),P,d2,left=0).mean() for e in s.E])/(math.sqrt(8)*math.pi**2)
    def zieh(s,N,rng):                                                     # N Teilchen: Orte, Geschwindigkeiten, Masse je Teilchen
        q=np.clip((rng.permutation(N)+rng.random(N))/N*s.m[-1],s.m[0],s.m[-1]*(1-1e-12)); r=np.exp(np.interp(q,s.m,np.log(s.r))); Rg=np.geomspace(max(r.min(),s.r[0]),r.max(),500); x=(np.arange(600)+.5)/600
        C=np.cumsum(np.array([x*x*np.interp(p*(1-x*x),s.E,s.f,left=0) for p in np.interp(np.log(Rg),np.log(s.r),s.psi)]),axis=1); C/=C[:,-1:]
        i=np.clip(np.searchsorted(Rg,r)-1,0,498); w=(np.log(r)-np.log(Rg[i]))/(np.log(Rg[i+1])-np.log(Rg[i])); i=i+(rng.random(N)<w); y=rng.random(N); v=np.empty(N)
        for j in np.unique(i): k=i==j; v[k]=np.interp(y[k],np.concatenate([[0],C[j]]),np.concatenate([[0],x+.5/600]))
        v*=np.sqrt(2*np.interp(np.log(r),np.log(s.r),s.psi))
        def richtung(): c=rng.uniform(-1,1,N); p=rng.uniform(0,2*np.pi,N); q=np.sqrt(1-c*c); return np.array([q*np.cos(p),q*np.sin(p),c]).T
        return richtung()*r[:,None],richtung()*v[:,None],s.m[-1]/N
    def ruhend(s):                                                         # projizierte Masse in den Kreisen, solange der Hof ungestoert ist
        R=np.geomspace(.5,3000,500); t=np.linspace(0,1,3000)**2*6000; S=np.array([2*np.trapezoid(np.interp(np.sqrt(q*q+t*t),s.r,s.rho,right=0),t) for q in R]); m=np.concatenate([[0],np.cumsum((S[1:]*R[1:]+S[:-1]*R[:-1])/2*np.diff(R))])*2*np.pi+np.pi*S[0]*R[0]**2; return [float(np.interp(q,R,m)) for q in KREISE]

def lauf(name,Mh,Mk,b,f,N,T,ab,d0=2500.,dreh=7000.,dt=.0025,eps=5.):
    rng=np.random.default_rng(1); hg,hk=Hof(Mh,f*c200(Mh,.296)),Hof(Mk,f*c200(Mk,.296)); mp=hg.m[-1]/N; Nk=int(round(hk.m[-1]/mp)); a,c=hg.zieh(N,rng),hk.zieh(Nk,rng)
    v0=math.sqrt(2*Gk*(hg.m[-1]+hk.m[-1])*(1/d0-1/dreh)); D=os.path.join(W,name); os.makedirs(D,exist_ok=True); [os.remove(os.path.join(D,q)) for q in os.listdir(D)]
    X=np.concatenate([a[0],c[0]+[-math.sqrt(d0*d0-b*b),b,0]]); V=np.concatenate([a[1],c[1]+[v0,0,0]]); m=np.concatenate([np.full(N,a[2]),np.full(Nk,c[2])]); X-=np.average(X,axis=0,weights=m); V-=np.average(V,axis=0,weights=m)
    with open(os.path.join(D,"a.bin"),"wb") as q: q.write(struct.pack("i",len(X))); [q.write(np.ascontiguousarray(z,dtype="f8").tobytes()) for z in(*X.T,*V.T,m)]
    json.dump(dict(N=N,Nk=Nk,mp=mp,Mh=Mh,Mk=Mk,ch=hg.c,ck=hk.c,b=b,v0=v0,d0=d0,eps=eps,dt=dt),open(os.path.join(D,"info.json"),"w"))
    print(f"Lauf {name}: {N}+{Nk} Teilchen, Anfangsgeschwindigkeit {v0:.0f} km/s",flush=True)
    subprocess.run([os.path.join(W,"baum"),os.path.join(D,"a.bin"),D,str(dt),str(int(round(T/dt))),str(eps),".8","4",str(int(ab/dt))],check=True,stdout=subprocess.DEVNULL)

def probe():                                                               # Kraftfehler; ein Hof allein: bleibt die Masse in 150 kpc gleich?
    D=os.path.join(W,"probe"); os.makedirs(D,exist_ok=True); [os.remove(os.path.join(D,q)) for q in os.listdir(D)]; h=Hof(1.5e14,c200(1.5e14,.296)); X,V,m=h.zieh(44582,np.random.default_rng(1)); X=X-X.mean(axis=0); V=V-V.mean(axis=0); a=os.path.join(D,"a.bin")
    with open(a,"wb") as q: q.write(struct.pack("i",len(X))); [q.write(np.ascontiguousarray(z,dtype="f8").tobytes()) for z in(*X.T,*V.T,np.full(len(X),m))]
    b=os.path.join(W,"baum"); t=subprocess.run([b,a,D,".0025","0","5",".8","1","0","probe"],check=True,capture_output=True,text=True).stdout.strip(); subprocess.run([b,a,D,".0025","400","5",".8","80","0"],check=True,stdout=subprocess.DEVNULL); M=[]
    for f in sorted(q for q in os.listdir(D) if q.startswith("s")): z,X=lies(os.path.join(D,f),len(V)); c=mitte(X,300.); M.append((z,float(np.mean([(np.hypot(X[:,i]-c[i],X[:,j]-c[j])<150).sum()*m for i,j in((0,1),(0,2),(1,2))]))))
    print(t); print("ein Hof allein, Masse in 150 kpc: "+", ".join(f"{z:.1f}: {q:.3e}" for z,q in M)); return dict(kraft=t,ruhe=M)

def lies(f,N): b=open(f,"rb").read(); return struct.unpack("d",b[:8])[0],np.frombuffer(b[8:],dtype="f4").reshape(N,3).astype(float)
def mitte(X,r=400.,r1=25.):                                                # Dichtemitte: Schwerpunkt in einer schrumpfenden Kugel
    c=np.median(X,axis=0)
    while r>r1:
        for _ in range(4): c=X[np.linalg.norm(X-c,axis=1)<r].mean(axis=0)
        r*=.8
    return c
def achsen(a,b): e=(b-a)/np.linalg.norm(b-a); h=np.cross(e,[0,0,1.]); h/=np.linalg.norm(h); return e,h,np.cross(e,h)
def auswerten(name,verlauf=False,phi=16):
    D=os.path.join(W,name); I=json.load(open(os.path.join(D,"info.json"))); N,Nk,mp=I["N"],I["Nk"],I["mp"]; Z=[]; fs=sorted(q for q in os.listdir(D) if q.startswith("s")); r0=[Hof(I["Mk"],I["ck"]).ruhend(),Hof(I["Mh"],I["ch"]).ruhend()]
    def eigen(X,a,b,n):                                                    # Masse beider Hoefe in Kreisen um ihre Mitte, gemittelt ueber Blickrichtungen quer zur Verbindungslinie
        e,h,k=achsen(a,b); o=[]
        for p in np.arange(n)*np.pi/n: w=h*math.cos(p)+k*math.sin(p); o.append([[float((np.hypot((Y-c)@e,(Y-c)@w)<R).sum()*mp) for R in KREISE] for Y,c in((X[N:],b),(X[:N],a))])
        return np.mean(o,axis=0)
    for q in fs:
        t,X=lies(os.path.join(D,q),N+Nk); a,b=mitte(X[:N]),mitte(X[N:],300.); Z.append((t,float(np.linalg.norm(a-b)),a,b,q,(eigen(X,a,b,6)[:,2]/np.array(r0)[:,2]).tolist() if verlauf else None))
    d=np.array([z[1] for z in Z]); i0=int(np.argmin(d)); j=next(i for i in range(i0,len(Z)) if d[i]>=D0); w=(D0-d[j-1])/(d[j]-d[j-1]); M=[]
    for i in(j-1,j): _,X=lies(os.path.join(D,Z[i][4]),N+Nk); M.append(eigen(X,Z[i][2],Z[i][3],phi))
    M=M[0]*(1-w)+M[1]*w; jn=i0+int(np.argmin(abs(d[i0:]-D0))); t,dd,a,b,q,_=Z[jn]; _,X=lies(os.path.join(D,q),N+Nk); e,h,k=achsen(a,b)
    # Karte: x laengs der Verbindungslinie, Ursprung im grossen Hof, gemittelt ueber Drehungen um diese Linie
    xe=np.arange(-2000,2700.1,10.); ye=np.arange(-2000,2000.1,10.); H=[np.zeros((len(xe)-1,len(ye)-1)) for _ in(0,1)]
    for p in np.arange(phi)*2*np.pi/phi:
        w2=h*math.cos(p)+k*math.sin(p)
        for i,Y in enumerate((X[:N],X[N:])): H[i]+=np.histogram2d((Y-a)@e,(Y-a)@w2,bins=(xe,ye))[0]
    H=[gaussian_filter(q,1.)*mp/phi/100. for q in H]; o0,o2=np.array(O[0]),np.array(O[2]); u=(o2-o0)/D0; n=np.array([-u[1],u[0]])
    def lege(K,o): P=np.stack([(BX-o[0])*u[0]+(BY-o[1])*u[1],(BX-o[0])*n[0]+(BY-o[1])*n[1]],-1); return RegularGridInterpolator(((xe[1:]+xe[:-1])/2,(ye[1:]+ye[:-1])/2),K,bounds_error=False,fill_value=0.)(P)
    S=fc*(lege(H[0],o0)+lege(H[1],o2-u*dd)); L=dict(m250=[masse(S,o,250.)/1e14 for o in(O[0],SUED,O[2])],m150=[masse(S,[O[0],SUED],150.)/1e14,masse(S,O[2],150.)/1e14],gas=[masse(S,o,250.)/1e14 for o in(O[0],SUED,O[2],O[1],O[3])])
    r=dict(name=name,**I,engster=d[i0],t_engster=Z[i0][0],seit=1000*((Z[j-1][0]*(1-w)+Z[j][0]*w)-Z[i0][0]),kreise=KREISE,klein=M[0].tolist(),gross=M[1].tolist(),klein_ruhe=r0[0],gross_ruhe=r0[1],ladung=L)
    if verlauf: r["verlauf"]=dict(t=[1000*(z[0]-Z[i0][0]) for z in Z],abstand=d.tolist(),klein=[z[5][0] for z in Z],gross=[z[5][1] for z in Z])
    print(f"{name}: engster Abstand {d[i0]:.0f} kpc, heutiger Abstand {r['seit']:.0f} Mio. Jahre danach; Masse in 150 kpc gegen ruhend: klein {M[0][2]/r0[0][2]:.2f}, gross {M[1][2]/r0[1][2]:.2f}; mit sichtbarer Materie {werte(S+sicht)}",flush=True)
    return r,S+sicht
if __name__=="__main__":
    os.makedirs(W,exist_ok=True); FN=os.path.join(HIER,"durchflug_418.json"); alt=json.load(open(FN)) if os.path.exists(FN) else {}
    if "--auswerten" not in sys.argv: subprocess.run(["gcc","-O3","-march=native","-ffast-math","-fopenmp","-o",os.path.join(W,"baum"),os.path.join(HIER,"durchflug_418.c"),"-lm"],check=True)
    if "--probe" in sys.argv: alt["probe"]=probe(); json.dump(alt,open(FN,"w")); sys.exit(0)
    if "--auswerten" not in sys.argv: [lauf(*q) for q in LAEUFE]
    E=[auswerten(q[0],verlauf=q[0]=="A") for q in LAEUFE]; K=E[0][1]/Sc
    json.dump(dict(probe=alt.get("probe"),laeufe=[q[0] for q in E],karte=[[round(float(v),3) for v in z] for z in K[80:350:2,74:256:2]],x=[float(v) for v in bx[80:350:2]],y=[float(v) for v in by[74:256:2]],O=O,SUED=SUED),open(FN,"w"))
