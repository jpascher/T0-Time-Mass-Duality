"""Dok. 435, Abschnitt "Was das Pion dazu tut": unmittelbarer Zerfall in zwei Pionen mit freier Staerke.

Quelle: Unterschied der beiden Wellenenergien, O = ry^2 - 1/(r^3y^2) = (1/3) dU/dq mit q = ln(A/A0), an das Skalarprodukt der
Ableitungen zweier Pionen gekoppelt [Setzung]. Form exp(-(k1^2+k2^2)R^2/6). Das Nukleon steht im Dreikoerperteil still.
Dazu ein Pion mit der Quelle VA^2 oder 1/A aus pruef_435_pol.py. Braucht numpy, scipy, sympy; rund eine Minute.
"""
from pruef_435_pol import *
from scipy.integrate import quad
import sympy as sp
W=wellen(5000,.02,12.); y,r,E,V=W; D=m*sqrt(2)/4
O={'UM-UT':r*y*y-1/(r**3*y*y)}
class ZP(Mod):
    def __init__(s,N,q,form,op,delta=0.,K2=3000.,nseg=14):
        super().__init__(W,N,N,D,form,q,K=6000.,h=100.,order=16,delta=delta)
        s.n1=len(s.e); M=(E-E[0])*D/(E[1]-E[0]); R=r*4/m
        a,b=roots_legendre(4);p=np.concatenate([[0],np.linspace(60,1200,nseg-3),[1700,2400,K2]])
        k=(p[:-1,None]+np.diff(p)[:,None]*(1+a)/2).ravel();dk=(np.diff(p)[:,None]*b/2).ravel();off=130.
        dk=dk*(1-1j*off*(np.exp(-k/150)/150*(1-k/K2)-(1-np.exp(-k/150))/K2));k=k-1j*off*(1-np.exp(-k/150))*(1-k/K2)
        i,j=np.triu_indices(len(k)); w=np.sqrt(mu*mu+k*k); g=np.where(i==j,1.,2.)
        k2=k[i]**2+k[j]**2; WW=g*dk[i]*dk[j]*k[i]**2*k[j]**2/(4*w[i]*w[j])*((w[i]*w[j])**2+(k[i]*k[j])**2/3)*(4*pi)**2/(2*pi)**6*6/F**4   # 3 Isospin, 2 Zuordnungen
        G=np.empty((N,N,len(k2)),complex); B=O[op]
        for c in range(0,len(k2),200):
            ff=np.exp(-np.outer(R*R,k2[c:c+200])/6)
            for q_ in range(ff.shape[1]): G[:,:,c+q_]=V[:,:N].T@((B*ff[:,q_])[:,None]*V[:,:N])
        s.C2=[np.einsum('ak,bk,k->abk',G[:,jj],G[:,jj],WW) for jj in range(N)]; s.E2=[m+M[jj]+w[i]+w[j] for jj in range(N)]
        s.lam=0.
    def S(s,z): return sum(c@(1/(z-e)) for c,e in zip(s.c,s.e))+s.lam*sum(c@(1/(z-e)) for c,e in zip(s.C2,s.E2))
    def pfad(s,L):
        z,C,_=s.pol(n=60); H=np.diag(s.M).astype(complex); aus=[(0,z,C)]; X=H+s.S(z)+(m+C)*np.eye(len(H)); w,U=np.linalg.eig(X); vec=U[:,np.argmin(abs(w-z))]
        for l in L:
            s.lam=l; C=-np.linalg.eigvalsh(H.real+s.S(m).real)[0]
            for _ in range(200):
                A=lambda x:np.linalg.eig(H+s.S(x)+(m+C)*np.eye(len(H)))
                w,U=A(z); i=np.argmax(abs(U.conj().T@vec)); w2=A(z+.01)[0]; sl=(w2[np.argmin(abs(w2-w[i]))]-w[i])/.01; st=(w[i]-z)/(1-sl); z+=st*min(1,10/max(abs(st),1e-9))
                if abs(st)<1e-6: break
            vec=U[:,i]; aus.append((l,z,C))
        return aus
if __name__=='__main__':
    ok=[]
    def check(n,x,z=""): ok.append(bool(x)); print("  ["+("OK" if x else "FEHLER")+"]  ",n,z)
    q_,r_=sp.symbols('q r',positive=True); U=r_**3+sp.Rational(3,2)*(sp.exp(-2*q_)/r_**3+r_*sp.exp(2*q_))
    check("Unterschied der Wellenenergien = (1/3) dU/dq",sp.simplify(U.diff(q_)/3-(r_*sp.exp(2*q_)-sp.exp(-2*q_)/r_**3))==0)
    o=[abs((V[:,0]*V[:,i])@O['UM-UT']) for i in (0,1)]; check("in Ruhe 0,019, Uebergang 0,695",abs(o[0]-.0187)<5e-4 and abs(o[1]-.695)<1e-3,o)
    la=lambda a,b,c:a*a+b*b+c*c-2*(a*b+b*c+c*a)
    g=lambda M:1.5/(2*M)*quad(lambda s:(s-2*mu*mu)**2*((M+m)**2-s)*np.sqrt(la(M*M,s,m*m))/(8*pi*M*M)*np.sqrt(1-4*mu*mu/s)/(16*pi*pi),4*mu*mu,(M-m)**2)[0]*(.01*.695/F**2)**2
    check("Breite ohne Form bei 1370 MeV und Staerke 10/GeV: 62,8 MeV",abs(g(1370)-62.8)<.2,g(1370))
    for q in ('VA2','1/A'):
        for N in (2,3,4,5):
            M=ZP(N,q,'gauss','UM-UT'); s0=abs(M.C2[0][1,1]@(1/(1370-M.E2[0]))); a=M.pfad(np.geomspace(.3,400,400)/s0); z=np.array([t[1] for t in a]); sp_=abs(np.diff(z)); j=np.argmax(sp_>25) if (sp_>25).any() else len(sp_); z=z[:j+1]
            i=np.argmin(abs(z-(1370-96.25j))); t="%s, %d Stufen: am naechsten %.0f MeV mit %.0f MeV Breite, hoechste Lage %.0f MeV, gemeinsamer Zusatz %.0f MeV"%(q,N,z[i].real,-2*z[i].imag,z.real.max(),a[i][2])
            check(t,(abs(z[i]-(1388-71.5j))<3) if (q,N)==('VA2',2) else z.real.max()<1330)
    print(f"\n{sum(ok)}/{len(ok)}")
