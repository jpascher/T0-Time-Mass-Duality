"""Dok. 435, Abschnitt "Was das Pion dazu tut": die Lage des Pols, wenn Proton und Atemstufen gemeinsam an das Pion koppeln.

Zustaende 0..Na-1 der gemeinsamen Bewegung, Zwischenstufen (Stufe j) + Pion mit j < Nj. Der tiefste Pol wird bei
m = 941,55 MeV (Dok. 422) festgehalten. Der Pol wird von schwacher Kopplung aus verfolgt; der Impulsweg ist in die
untere Halbebene gebogen. Braucht numpy und scipy; rund eine Minute.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np
from numpy import pi,sqrt
from scipy.linalg import eigh_tridiagonal
from scipy.special import roots_legendre
m,mu,F,gA=941.55,139.,92.2,1.27
def wellen(n=2000,lo=.02,hi=5.,K=16):
    y=np.linspace(lo,hi,n);dy=y[1]-y[0];r=np.full(n,10.)
    for _ in range(50): r-=(2*r**6*y**2+r**4*y**4-3)/(12*r**5*y**2+4*r**3*y**4)
    k=1/(3*(r[1:]**3+r[:-1]**3)*dy**2);d=r**3+1.5*(1/(r**3*y*y)+r*y*y);d[1:]+=k;d[:-1]+=k
    E,V=eigh_tridiagonal(d,-k,select='i',select_range=(0,K-1));return y,r,E,V
class Mod:
    """a,b: Zustaende 0..Na-1; Zwischenstufen N_j + pi mit j=0..Nj-1"""
    def __init__(s,W,Na,Nj,D=None,form='gauss',quelle='A',K=8000.,h=80.,order=20,off=210.,skala=None,delta=0.):
        y,r,E,V=W; skala=skala or m/4; M=(E-E[0])*skala
        if D: M=M*D/M[1]
        s.M=M[:Na]; R=r*4/m
        B={'1':np.ones_like(y),'A':y,'A2':y*y,'VA2':r**3*y*y,'1/A':1/y}[quelle]; n=V[:,0]**2@B
        a,b=roots_legendre(order);p=np.linspace(0,K,round(K/h)+1)
        k=(p[:-1,None]+np.diff(p)[:,None]*(1+a)/2).ravel();dk=(np.diff(p)[:,None]*b/2).ravel()
        dk=dk*(1-1j*off*(np.exp(-k/150)/150*(1-k/K)-(1-np.exp(-k/150))/K));k=k-1j*off*(1-np.exp(-k/150))*(1-k/K)
        G=np.empty((Na,Nj,len(k)),complex)
        for i in range(0,len(k),100):
            x=np.outer(R,k[i:i+100])
            f={'gauss':lambda:np.exp(-x*x/6),'kugel':lambda:3*(np.sinc(x/pi)-np.cos(x))/x**2,'schale':lambda:np.sinc(x/pi)}[form]()
            for q in range(f.shape[1]): G[:,:,i+q]=V[:,:Na].T@((B*f[:,q])[:,None]*V[:,:Nj])*gA/n
        s.e=[];s.c=[]
        for j in range(Nj):
            mj=m+M[j];A,Bb=sqrt(mj**2+k*k),sqrt(mu**2+k*k);e=A+Bb
            w=dk*k*(1/A+1/Bb)*3*k**3/(8*pi*F**2)*(e+mj)**2/((e+mj)**2-mu**2)/(2*pi)
            s.e.append(e);s.c.append(np.einsum('ak,bk,k->abk',G[:,j],G[:,j],w))
            if delta:                         # dieselbe Quelle, Zwischenstufe Delta + Pion; Staerke 32/25 aus dem Zaehlen der Quarkspins
                mj+=delta;A=sqrt(mj**2+k*k);e=A+Bb
                w=dk*k*(1/A+1/Bb)*3*k**3/(8*pi*F**2)*(e+mj)**2/((e+mj)**2-mu**2)/(2*pi)*32/25
                s.e.append(e);s.c.append(np.einsum('ak,bk,k->abk',G[:,j],G[:,j],w))
    def S(s,z): return sum(c@(1/(z-e)) for c,e in zip(s.c,s.e))
    def pol(s,t1=1.,n=60):
        H=np.diag(s.M).astype(complex);S0=s.S(m).real;z=complex(m+s.M[1]);N=len(s.M);weg=[]
        vec=np.zeros(N,complex);vec[1]=1
        for t in np.linspace(t1/n,t1,n):
            C=-np.linalg.eigvalsh(H.real+t*S0)[0]
            for _ in range(200):            # Fixpunkt/Newton auf Eigenwert mit groesster Aehnlichkeit
                X=H+t*s.S(z)+(m+C)*np.eye(N);w,U=np.linalg.eig(X);i=np.argmax(abs((U/ sqrt((abs(U)**2).sum(0))).conj().T@vec));zn=w[i]
                dz=1e-2;X2=H+t*s.S(z+dz)+(m+C)*np.eye(N);w2=np.linalg.eigvals(X2);sl=(w2[np.argmin(abs(w2-zn))]-zn)/dz
                st=(zn-z)/(1-sl)
                z+=st*min(1,20/max(abs(st),1e-9))
                if abs(st)<1e-7: break
            vec=U[:,i];weg.append((t,z))
        return z,C,weg
if __name__=='__main__':
    ok=[]
    def check(n,x,z=""): ok.append(bool(x)); print("  ["+("OK" if x else "FEHLER")+"]  ",n,z)
    W=wellen(5000,.02,12.); D=m*sqrt(2)/4
    def lauf(q,f,Na,Nj,W=W,**kw):
        z,C,weg=Mod(W,Na,Nj,D,f,q,**{**dict(K=6000.,h=100.,order=16),**kw}).pol(n=100); return z.real,-2*z.imag,C
    print("1  Nur Proton und erste Stufe, Zwischenstufe nur Proton + Pion, Quelle A")
    for f,l,b in (("schale",1296.7,1.55),("kugel",1449.1,.32),("gauss",1374.1,2.46)):
        r=lauf("A",f,2,1,W=wellen(),K=8000.,h=80.,order=20); check(f"{f}: Lage {l}, Breite {b}",abs(r[0]-l)<.2 and abs(r[1]-b)<.05,r)
    print("2  Ein Kanal daempft nur eine Ueberlagerung")
    rng=np.random.default_rng(435); g,h=rng.normal(size=(2,2)); d=np.linalg.det
    check("det(gg^T) = 0, det(gg^T+hh^T) = (g0h1-g1h0)^2",abs(d(np.outer(g,g)))<1e-15 and abs(d(np.outer(g,g)+np.outer(h,h))-(g[0]*h[1]-g[1]*h[0])**2)<1e-14)
    print("3  Mehr Stufen, Quelle A: das Ergebnis haelt nicht")
    for f in ("gauss","kugel","schale"):
        r=[lauf("A",f,n,j) for n,j in ((2,1),(2,2),(3,3))]; check(f"{f}: Breite waechst von unter 3 auf ueber 300 MeV, gemeinsamer Zusatz auf mehr als das Vierfache",r[0][1]<3 and r[2][1]>300 and r[2][2]>4*r[0][2]," | ".join("%.0f/%.1f/%.0f"%x for x in r))
    print("4  Quelle VA^2, Glockenkurve: das Ergebnis haelt")
    r=[lauf("VA2","gauss",n,n) for n in (2,3,4,6,8,10)]; print("     ","  ".join("%.0f/%.1f"%x[:2] for x in r))
    check("Lage 1232 MeV, Breite 9 MeV, ab sechs Stufen fest",abs(r[-1][0]-r[-3][0])<2.5 and abs(r[-1][0]-1232)<2 and abs(r[-1][1]-9.4)<.5,r[-1])
    r2=lauf("VA2","gauss",8,8,W=wellen(9000,.01,16.),K=9000.,h=90.,order=20); check("feineres Netz, groesserer Bereich: gleich auf 1 MeV",abs(r2[0]-r[-2][0])<1,r2)
    check("das liegt unter dem Atmen ohne Pion (1274 MeV) und ausserhalb von 1360 bis 1380",r[-1][0]<m+D)
    r=[lauf("VA2","kugel",n,n) for n in (4,6,8,10)]; check("volle Kugel: rund 1220 MeV, Breite unter 30 MeV, naehert sich langsam",r[0][0]>r[1][0]>r[2][0]>r[3][0]>1210 and r[2][0]-r[3][0]<5 and r[3][1]<30,"  ".join("%.0f/%.1f"%x[:2] for x in r))
    print("5  Zusaetzlich Delta + Pion (Delta 272 MeV ueber dem Proton, wie der gemessene Pol)")
    r=[lauf("VA2","gauss",n,n,delta=1210-938.3) for n in (2,4,6,8,10)]; print("     ","  ".join("%.0f/%.1f"%x[:2] for x in r))
    check("zwei Stufen treffen 1369 MeV, zehn geben 1202 MeV und 27 MeV Breite",abs(r[0][0]-1369)<2 and abs(r[-1][0]-1202)<3 and abs(r[-1][1]-27)<1.5)
    print("6  Spiegelung A/A0 -> A0/A und Quelle 1/A")
    q=np.linspace(0,3,3001)
    def tal(y):
        r=np.full_like(y,10.)
        for _ in range(200): r-=(2*r**6*y**2+r**4*y**4-3)/(12*r**5*y**2+4*r**3*y**4)
        return r**3+1.5*(1/(r**3*y*y)+r*y*y),3*r**3*y*y
    a,b=tal(np.exp(q)),tal(np.exp(-q)); check("Energie aendert sich hoechstens um 7,5 %, die Traegheit um bis zu 86 %",abs(a[0]/b[0]-1).max()<.075 and .8<abs(a[1]/b[1]-1).max()<.87)
    y,r_,E_,V_=W; g=lambda o: np.array([(V_[:,0]*V_[:,i])@o for i in (0,1)]); g1,g2=g(y-1/y),g(y+1/y)
    check("A-1/A trifft fast nur den Uebergang, A+1/A fast nur die Ruhe",abs(g1[0])<.005 and abs(abs(g1[1])-.718)<2e-3 and abs(g2[1])<.006 and abs(g2[0]-2.12)<5e-3,(g1,g2))
    r=[lauf("1/A","gauss",n,n) for n in (2,3,4,6,8)]; r2=lauf("1/A","gauss",8,8,delta=1210-938.3); check("Quelle 1/A: fest bei 1265 MeV, Breite 9; mit Delta 1258 MeV",abs(r[-1][0]-r[1][0])<1 and abs(r[-1][0]-1265)<1.5 and abs(r[-1][1]-9.3)<.3 and abs(r2[0]-1258)<1.5,"  ".join("%.0f/%.1f"%x[:2] for x in r+[r2]))
    print("7  Mit 8, 12 und 16 Stufen")
    W16=wellen(8000,.01,20.,K=18)
    for q,l,b in (("VA2",1232,9.4),("1/A",1265,9.3)):
        r=[lauf(q,"gauss",n,n,W=W16) for n in (8,12,16)]; check(f"Quelle {q}: unveraendert {l} MeV und {b} MeV Breite",all(abs(x[0]-l)<1 and abs(x[1]-b)<.2 for x in r),"  ".join("%.1f/%.2f"%x[:2] for x in r))
    r=[lauf("1","gauss",n,n,W=W16) for n in (4,6,8,12,16)]; check("Quelle 1 (feste Staerke): kein festes Ergebnis",max(x[0] for x in r)-min(x[0] for x in r)>200,"  ".join("%.0f/%.0f"%x[:2] for x in r))
    print(f"\n{sum(ok)}/{len(ok)}")
