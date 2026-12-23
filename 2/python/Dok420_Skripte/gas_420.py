#!/usr/bin/env python3
"""Durchflug der beiden Haufen im Bullet Cluster mit Gas, zu Dok. 420. Die Hoefe aus Ladung (dazu die Sterne) sind stossfrei wie in Dok. 418, das Gas stoesst.
Ansatz: Hoefe nach Navarro, Frenk und White, darin Gas im Druckgleichgewicht (Beta-Profil, Exponent 0,7), sein Anteil ist der mittlere Anteil der gewoehnlichen Materie ohne die
Sterne. Jeder Haufen ruht zuerst fuer sich, dann fallen beide wie in Dok. 418 aufeinander zu. Verglichen wird, wenn die Hoefe am Himmel so weit auseinander sind wie heute.
Aufruf:  python3 gas_420.py ARBEITSORDNER [Laufnamen]       rechnen und auswerten (je Lauf auf zwei Kernen rund 20 Minuten)
         python3 gas_420.py ARBEITSORDNER --auswerten       nur auswerten"""
import json, math, os, struct, subprocess, sys
import numpy as np
from scipy.ndimage import gaussian_filter
HIER=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HIER,"..","Dok417_Skripte"))
from rechenwerk_417 import Gk,O,SUED,c200,fc,rhoz
KEV=.6*1.67262e-27*1e6/1.602177e-16                      # P/rho in (km/s)^2 -> keV, 0,6 Protonenmassen je Teilchen
STERNE=.015; FG=1-fc-STERNE                              # Anteil des Gases an der ganzen Masse
o0,o1,o2,o3=[np.array(q) for q in O]; D0=float(np.hypot(*(o2-o0))); u_=(o2-o0)/D0; n_=np.array([-u_[1],u_[0]])
SU=[float(np.array(SUED)@u_),float(np.array(SUED)@n_)]      # zweite Hauptgalaxie des grossen Haufens, laengs und quer
BEOB=dict(abstand=D0,gas_gross=[float((o1-o0)@u_),float((o1-o0)@n_)],gas_klein=[float((o3-o2)@u_),float((o3-o2)@n_)])      # Lage der Gasgipfel gegen die Galaxien, laengs und quer (Clowe et al. 2006, Tab. 2)
#        Name, grosser, kleiner Haufen, Versatz, Kernradius des Gases gross und klein (kpc)
LAEUFE=dict(G1=(1.0e15,1.5e14,150.,150.,50.),L1=(1.51e15,1.49e14,150.,150.,50.),L2=(1.51e15,1.49e14,150.,150.,25.))      # G: grosser Haufen wie in Dok. 418; L: Massen aus den Linsen, Cho et al. 2025, in L2 mit dichterem Gas im Kern der Kugel
class HofGas:
    def __init__(s,M,c,rc,beta=.7,rand=1.2,n=6000):
        r2=(3*M/(4*math.pi*200*rhoz))**(1/3); rs=r2/c; s.r=r=np.geomspace(1e-4*rs,40*r2,n); s.r2=r2; S=np.exp(-(r/(rand*r2))**4)
        K=lambda rho:np.concatenate([[0],np.cumsum((rho[1:]*r[1:]**3+rho[:-1]*r[:-1]**3)/2*np.diff(np.log(r)))])*4*math.pi+4/3*math.pi*rho[0]*r[0]**3
        a=1/((r/rs)*(1+r/rs)**2)*S+1e-300; b=(1+(r/rc)**2)**(-1.5*beta)*S+1e-300; ma,mb=K(a),K(b); k=M/np.interp(r2,r,ma); ges=ma[-1]*k; s.rho=a*k*(1-FG); s.m=ma*k*(1-FG); s.rg=b*ges*FG/mb[-1]; s.mg=mb*ges*FG/mb[-1]; mt=s.m+s.mg; g=Gk*mt/r**2
        ln=np.log(r); s.psi=np.concatenate([np.cumsum(((g[1:]*r[1:]+g[:-1]*r[:-1])/2*np.diff(ln))[::-1])[::-1],[0]])+Gk*mt[-1]/r[-1]; q=s.rg*g*r; s.P=np.concatenate([np.cumsum(((q[1:]+q[:-1])/2*np.diff(ln))[::-1])[::-1],[0]])+1e-300; s.T=s.P/s.rg*KEV; s.ges=ges
        d1=np.gradient(np.log(s.rho),ln)*s.rho/r/(-g); d2=np.gradient(d1,ln)/r/(-g); d2=np.clip(np.where(s.rho>1e-15*s.rho[0],d2,0),0,None)[::-1]; p=s.psi[::-1]
        u=(np.arange(400)+.5)/400; s.E=np.geomspace(s.psi[-1]*1.0001,s.psi[0]*.9999,700); s.f=np.array([2*math.sqrt(e)*np.interp(e*(1-u*u),p,d2,left=0).mean() for e in s.E])/(math.sqrt(8)*math.pi**2)
    def zieh(s,mp,mg,rng):                               # Teilchen: Ort, Geschwindigkeit, Masse, Entropie (0 = stossfrei), Glaettung
        def radien(m,N): return np.exp(np.interp(np.clip((rng.permutation(N)+rng.random(N))/N*m[-1],m[0],m[-1]*(1-1e-9)),m,np.log(s.r)))
        def richtung(N): c=rng.uniform(-1,1,N); p=rng.uniform(0,2*np.pi,N); q=np.sqrt(1-c*c); return np.array([q*np.cos(p),q*np.sin(p),c]).T
        N=int(round(s.m[-1]/mp)); r=radien(s.m,N); Rg=np.geomspace(max(r.min(),s.r[0]),r.max(),500); x=(np.arange(600)+.5)/600
        C=np.cumsum(np.array([x*x*np.interp(p*(1-x*x),s.E,s.f,left=0) for p in np.interp(np.log(Rg),np.log(s.r),s.psi)]),axis=1); C/=C[:,-1:]
        i=np.clip(np.searchsorted(Rg,r)-1,0,498); w=(np.log(r)-np.log(Rg[i]))/(np.log(Rg[i+1])-np.log(Rg[i])); i=i+(rng.random(N)<w); y=rng.random(N); v=np.empty(N)
        for j in np.unique(i): k=i==j; v[k]=np.interp(y[k],np.concatenate([[0],C[j]]),np.concatenate([[0],x+.5/600]))
        v*=np.sqrt(2*np.interp(np.log(r),np.log(s.r),s.psi)); Ng=int(round(s.mg[-1]/mg)); q=radien(s.mg,Ng); d=np.exp(np.interp(np.log(q),np.log(s.r),np.log(s.rg))); P=np.exp(np.interp(np.log(q),np.log(s.r),np.log(s.P)))
        return np.r_[richtung(N)*r[:,None],richtung(Ng)*q[:,None]],np.r_[richtung(N)*v[:,None],np.zeros((Ng,3))],np.r_[np.full(N,s.m[-1]/N),np.full(Ng,s.mg[-1]/Ng)],np.r_[np.zeros(N),P/d**(5/3)],np.r_[np.zeros(N),(48/math.pi*s.mg[-1]/Ng/d)**(1/3)]
def schreibe(f,X,V,m,A,h):
    with open(f,"wb") as q: q.write(struct.pack("i",len(X))); [q.write(np.ascontiguousarray(z,dtype="f8").tobytes()) for z in(*X.T,*V.T,m,A,h)]
def lies(f): b=open(f,"rb").read(); return struct.unpack("d",b[:8])[0],np.frombuffer(b[8:],dtype="f4").reshape(-1,9).astype(float)
def gas(W,a,D,dt,S,je,ab,tau):                          # Aufruf des Programms; Bericht nach D/bericht.txt
    F=os.path.join(D,"bericht.txt"); subprocess.run([os.path.join(W,"gas"),a,D,str(dt),str(S),"5",".8",str(je),str(ab),str(tau)],check=True,stdout=open(F,"w")); return open(F).read()
def lauf(W,name,N=100000,Ng=100000,d0=2500.,dreh=7000.,dt=.002,T=1.26,ab=.80,ruhe=.4):
    M1,M2,b,rc1,rc2=LAEUFE[name]; D=os.path.join(W,name); os.makedirs(D,exist_ok=True); [os.remove(os.path.join(D,q)) for q in os.listdir(D)]; rng=np.random.default_rng(1); H=[HofGas(M1,c200(M1,.296),rc1),HofGas(M2,c200(M2,.296),rc2)]; mp,mg=H[0].m[-1]/N,H[0].mg[-1]/Ng; Z=[]
    for i,h in enumerate(H):                             # jeder Haufen fuer sich, Gas gedaempft, bis er ruht
        X,V,m,A,hs=h.zieh(mp,mg,rng); X-=np.average(X,axis=0,weights=m); V-=np.average(V,axis=0,weights=m); R=os.path.join(D,f"ruhe{i}"); os.makedirs(R,exist_ok=True); [os.remove(os.path.join(R,q)) for q in os.listdir(R)]; schreibe(os.path.join(R,"a.bin"),X,V,m,A,hs); n=int(round(ruhe/.002)); gas(W,os.path.join(R,"a.bin"),R,.002,n,n,0,.05); Z.append((lies(os.path.join(R,f"s{n:05d}.bin"))[1],m,A))
    v0=math.sqrt(2*Gk*(H[0].ges+H[1].ges)*(1/d0-1/dreh)); X=[];V=[];m=[];A=[];hs=[]
    for i,(q,mm,a) in enumerate(Z): X.append(q[:,:3]-np.average(q[:,:3],axis=0,weights=mm)+(np.array([-math.sqrt(d0*d0-b*b),b,0]) if i else 0)); V.append(q[:,3:6]-np.average(q[:,3:6],axis=0,weights=mm)+(np.array([v0,0,0]) if i else 0)); m.append(mm); A.append(np.where(a>0,q[:,6],0)); hs.append(q[:,8])
    wer=np.concatenate([np.where(A[i]>0,2,0)+i for i in(0,1)]); X,V,m,A,hs=[np.concatenate(q) for q in(X,V,m,A,hs)]; X-=np.average(X,axis=0,weights=m); V-=np.average(V,axis=0,weights=m); schreibe(os.path.join(D,"a.bin"),X,V,m,A,hs); np.savez(os.path.join(D,"wer.npz"),wer=wer,m=m)
    json.dump(dict(name=name,M1=M1,M2=M2,b=b,rc1=rc1,rc2=rc2,N=int((wer==0).sum()),N2=int((wer==1).sum()),Ng=int((wer==2).sum()),Ng2=int((wer==3).sum()),v0=v0,dt=dt,T1=float(np.interp(100,H[0].r,H[0].T)),T2=float(np.interp(50,H[1].r,H[1].T)),FG=FG),open(os.path.join(D,"info.json"),"w"))
    print(gas(W,os.path.join(D,"a.bin"),D,dt,int(round(T/dt)),5,int(round(ab/dt)),0).splitlines()[-1],flush=True)
def mitte(X,r=400.,r1=25.):                              # Dichtemitte: Schwerpunkt in einer schrumpfenden Kugel
    c=np.median(X,axis=0)
    while r>r1:
        for _ in range(4): c=X[np.linalg.norm(X-c,axis=1)<r].mean(axis=0)
        r*=.8
    return c
def lage(W,name,q): Z=np.load(os.path.join(W,name,"wer.npz")); t,X=lies(os.path.join(W,name,q)); return t,X,Z["wer"],Z["m"],mitte(X[Z["wer"]==0,:3]),mitte(X[Z["wer"]==1,:3],300.)
GX=np.arange(-1500.,2200.1,10.); GY=np.arange(-1500.,1500.1,10.); MX=(GX[1:]+GX[:-1])/2; MY=(GY[1:]+GY[:-1])/2
def bild(X,m,a,e,w,gew): x,y=(X[:,:3]-a)@e,(X[:,:3]-a)@w; return gaussian_filter(np.histogram2d(x,y,bins=(GX,GY),weights=gew)[0],2.)/100.      # auf 20 kpc geglaettet, je kpc^2
def auswerten(W,name,n=8):
    D=os.path.join(W,name); I=json.load(open(os.path.join(D,"info.json"))); fs=sorted(q for q in os.listdir(D) if q.startswith("s") and q.endswith(".bin")); Z=[]
    for q in fs: t,X,wer,m,a,b=lage(W,name,q); Z.append((t,float(np.linalg.norm(a-b)),float(np.linalg.norm(np.average(X[wer==1,3:6],axis=0)-np.average(X[wer==0,3:6],axis=0)))))
    d=np.array([z[1] for z in Z]); i0=int(np.argmin(d)); j=i0+int(np.argmin(abs(d[i0:]-D0))); t,X,wer,m,a,b=lage(W,name,fs[j]); e=(b-a)/np.linalg.norm(b-a); h=np.cross(e,[0,0,1.]); h/=np.linalg.norm(h); k=np.cross(e,h); g=wer>1; T=X[:,6]*np.maximum(X[:,7],1e-30)**(2/3)*KEV; T[~g]=0; dd=float(np.linalg.norm(b-a))
    r=dict(I,seit=1000*(t-Z[i0][0]),engster=float(d[i0]),abstand=dd,verlauf=[(1000*(z[0]-Z[i0][0]),z[1]) for z in Z]); P=[]
    for p in np.arange(n)*np.pi/n:                       # Blickrichtungen quer zur Verbindungslinie
        w=h*math.cos(p)+k*math.sin(p); L=bild(X[g],m[g],a,e,w,m[g]*X[g,7]*np.sqrt(T[g])); K3=bild(X[wer==3],m,a,e,w,m[wer==3]*X[wer==3,7]*np.sqrt(T[wer==3])); K2=bild(X[wer==2],m,a,e,w,m[wer==2]*X[wer==2,7]*np.sqrt(T[wer==2])); S=bild(X,m,a,e,w,m); SG=bild(X[g],m,a,e,w,m[g]); XX,YY=np.meshgrid(MX,MY,indexing='ij')
        def gipfel(K,ok=None): q=np.where(ok,K,0) if ok is not None else K; u=np.unravel_index(int(np.argmax(q)),q.shape); return [float(MX[u[0]]),float(MY[u[1]])]
        g3,g2=gipfel(K3),gipfel(K2); kreis=lambda F,x0,y0,R:float(F[np.hypot(XX-x0,YY-y0)<R].sum()*100); P.append(dict(klein=g3,gross=g2,alles=gipfel(L),gas=[kreis(SG,x0,y0,250.)/kreis(S,x0,y0,250.) for x0,y0 in((0,0),SU,(dd,0),g2,g3)],m150=[float(S[(np.hypot(XX,YY)<150)|(np.hypot(XX-SU[0],YY-SU[1])<150)].sum()*100/1e14),kreis(S,dd,0,150.)/1e14],m250=[kreis(S,x0,y0,250.)/1e14 for x0,y0 in((0,0),SU,(dd,0))]))
        if p==0: r['karte_gas']=[[round(float(v),2) for v in z] for z in np.log10(np.maximum(L[90:290:2,80:220:2]/L.max(),1e-6))]; r['karte_masse']=[[round(float(v),3) for v in z] for z in S[90:290:2,80:220:2]/3e9]
    r['gas_klein']=[float(np.mean([q['klein'][0] for q in P])-dd),float(np.mean([abs(q['klein'][1]) for q in P]))]; r['gas_gross']=[float(np.mean([q['gross'][0] for q in P])),float(np.mean([abs(q['gross'][1]) for q in P]))]; r['anteil']=np.mean([q['gas'] for q in P],axis=0).tolist(); r['m150']=np.mean([q['m150'] for q in P],axis=0).tolist(); r['m250']=np.mean([q['m250'] for q in P],axis=0).tolist()
    Y=X[g]; mg,Tg=m[g],T[g]; x=(Y[:,:3]-a)@e; q=np.linalg.norm(Y[:,:3]-a-np.outer(x,e),axis=1); mit=a+e*.4*dd; f=np.linalg.norm(Y[:,:3]-mit,axis=1)<700; sl=lambda o:float(np.sum(mg[o]*Y[o,7]*Tg[o]**.25)/np.sum(mg[o]*Y[o,7]*Tg[o]**-.75)); em=mg*Y[:,7]*np.sqrt(Tg); r['T']=float(np.sum(em[f]*Tg[f])/np.sum(em[f])); r['T_spektral']=sl(f); dichte=np.argsort(-Y[:,7]*(wer[g]==3))[:200]; ku=np.average(Y[dichte,:3],axis=0,weights=mg[dichte]); r['T_kugel']=sl(np.linalg.norm(Y[:,:3]-ku,axis=1)<60); r['kugel']=float((ku-a)@e)
    xs=np.arange(-600,2001,25.); prof=[]                 # Schnitt laengs der Verbindungslinie, 75 kpc um die Achse durch die Kugel
    q2=np.linalg.norm(Y[:,:3]-ku-np.outer((Y[:,:3]-ku)@e,e),axis=1)<75
    for x0,x1 in zip(xs[:-1],xs[1:]):
        o=q2&(x>=x0)&(x<x1)
        prof.append([(x0+x1)/2,int(o.sum())]+([float(np.average(Y[o,7],weights=mg[o])),float(np.average(Tg[o],weights=mg[o])),float(np.average(Y[o,3:6]@e,weights=mg[o]))] if o.sum()>5 else [0,0,0]))
    o=np.linalg.norm(Y[:,:3]-ku-np.outer((Y[:,:3]-ku)@e,e),axis=1)<150; xx,TT,vv=x[o],Tg[o],Y[o,3:6]@e; h_=[(z,float(np.median(TT[(xx>=z)&(xx<z+25)])),float(np.median(vv[(xx>=z)&(xx<z+25)]))) for z in np.arange(r['kugel'],r['kugel']+900,25.) if ((xx>=z)&(xx<z+25)).sum()>4]
    j=int(np.argmax([q[1] for q in h_])); vor=[q for q in h_[j:] if q[0]>h_[j][0]+75][:5]; T1,T2=float(np.median([q[1] for q in vor])),h_[j][1]; q_=T2/T1; Ma=float(np.sqrt((lambda b:(b+math.sqrt(b*b+60))/10)(16*q_-14))); r['stoss']=dict(ort=h_[j][0],T_vor=T1,T_nach=T2,mach=Ma,tempo=Ma*math.sqrt(5/3*T1/KEV),v_vor=float(np.median([q[2] for q in vor])),v_nach=h_[j][2])      # T2/T1 = (5M^2-1)(M^2+3)/(16 M^2)
    r['schnitt']=prof; print(name,{q:np.round(r[q],2).tolist() for q in('seit','abstand','gas_gross','gas_klein','anteil','m150','m250','T','T_spektral','T_kugel','kugel')},{q:round(v,1) for q,v in r['stoss'].items()},flush=True); return r
def probe(W,N=30000):                                    # Probe: kalte Gaskugel (Dichte 1/r) faellt unter ihrer Schwerkraft zusammen und heizt sich im Stoss auf (Evrard 1988); Vergleich mit einer eindimensionalen Rechnung in Kugelschalen
    M,R=1e14,1000.; v=math.sqrt(Gk*M/R); te=R/v; u0=.05*v*v; rng=np.random.default_rng(1); D=os.path.join(W,"probe"); os.makedirs(D,exist_ok=True); [os.remove(os.path.join(D,q)) for q in os.listdir(D)]
    r=R*np.sqrt((rng.permutation(N)+.5)/N); c=1-2*(np.arange(N)+.5)/N; p=np.arange(N)*math.pi*(3-math.sqrt(5)); s=np.sqrt(1-c*c); X=np.array([s*np.cos(p),s*np.sin(p),c]).T*r[:,None]; rho=M/(2*math.pi*R*R*r); schreibe(os.path.join(D,"a.bin"),X,np.zeros((N,3)),np.full(N,M/N),2/3*u0/rho**(2/3),(48/math.pi*M/N/rho)**(1/3))
    n=300; dt=2.4*te*.9777922/n; o=gas(W,os.path.join(D,"a.bin"),D,dt,n,n,n,0); Z=np.array([[float(q.split()[1])/.9777922/te,float(q.split()[7])/(M*v*v),float(q.split()[5])/(M*v*v)] for q in o.splitlines() if "Waerme" in q])
    K=400; m=np.linspace(0,1,K+1); x=np.sqrt(m); w=np.zeros(K+1); dm=1/K; vol=lambda x:4/3*math.pi*np.diff(x**3); e=np.full(K,.05); d=dm/vol(x); t=0.; q=np.zeros(K); E=[]
    while t<2.4:                                         # Schalen mit fester Masse, kuenstliche Zaehigkeit nach von Neumann und Richtmyer
        P=2/3*d*e; cs=np.sqrt(5/3*P/d); h=min(.2*float(np.min(np.diff(x)/(cs+2*np.abs(np.diff(w))+1e-9))),.002); a=np.zeros(K+1); mk=np.r_[.5*dm+dm*np.arange(K-1),0]; a[1:K]=-4*math.pi*x[1:K]**2*np.diff(P+q)/dm-m[1:K]/x[1:K]**2; a[K]=4*math.pi*x[K]**2*(P[-1]+q[-1])/(dm/2)-1/x[K]**2; w=w+h*a; w[0]=0; x=x+h*w; d2=dm/vol(x); dv=np.diff(w); q2=np.where(dv<0,d2*(2.*dv*dv+.5*cs*np.abs(dv)),0.); V0,V1=1/d,1/d2; e=(e-(P/2+q2)*(V1-V0))/(1+1/3*d2*(V1-V0)); d=d2; q=q2; t+=h; E.append((t,float(np.sum(e)*dm),float(.5*np.sum(w[1:]**2)*dm)))
    E=np.array(E); ref=np.interp(Z[:,0],E[:,0],E[:,1]); print("Zeit, Waerme SPH, Waerme in Schalen:"); print(np.c_[Z[:,0],Z[:,1],ref].round(3)); r=dict(zeit=Z[:,0].tolist(),sph=Z[:,1].tolist(),schalen=ref.tolist(),hoechst=[float(Z[:,1].max()),float(E[:,1].max())]); return r
if __name__=="__main__":
    W=os.path.abspath(sys.argv[1]); os.makedirs(W,exist_ok=True); namen=[q for q in sys.argv[2:] if not q.startswith("--")] or ["G1"]
    subprocess.run(["gcc","-O3","-march=native","-ffast-math","-fopenmp","-o",os.path.join(W,"gas"),os.path.join(HIER,"gas_420.c"),"-lm"],check=True)
    FN=os.path.join(HIER,"gas_420.json"); alt=json.load(open(FN)) if os.path.exists(FN) else {}; alt["beobachtet"]=dict(BEOB,sued=SU,Mach=(3.0,.4),tempo=(4740,710,550),T=(14.,15.),T_kugel=(6.,7.),m150=((1.37,.12),(.58,.07)))
    if "--probe" in sys.argv: alt["probe"]=probe(W); json.dump(alt,open(FN,"w")); sys.exit(0)
    for q in namen:
        if "--auswerten" not in sys.argv: lauf(W,q)
        alt[q]=auswerten(W,q); json.dump(alt,open(FN,"w"))
