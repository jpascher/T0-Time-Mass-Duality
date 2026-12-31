"""Dok. 435: Haengt das Ergebnis fuer zwei Pionen davon ab, wie ihre Abgabeorte zusammenhaengen?

Form exp(-R^2/6 (k1^2+k2^2+2 rho k1.k2)): rho = 0 unabhaengige Orte, rho = 1 derselbe Ort. Teil 1: Breite ohne Rueckwirkung
bei hoher Energie. Teil 2: Lage des Pols bei wachsender Staerke. Braucht numpy, scipy, sympy; rund drei Minuten.
"""
from pruef_435_zweipion import *
class ZR(ZP):
    def __init__(s,N,q,rho,K2=3000.,nseg=12):
        Mod.__init__(s,W,N,N,D,'gauss',q,K=6000.,h=100.,order=16); M=(E-E[0])*D/(E[1]-E[0]); R=r*4/m; idx=np.arange(0,len(r),2)
        a,b=roots_legendre(4);p=np.concatenate([[0],np.linspace(60,1200,nseg-3),[1700,2400,K2]])
        k=(p[:-1,None]+np.diff(p)[:,None]*(1+a)/2).ravel();dk=(np.diff(p)[:,None]*b/2).ravel();off=130.
        dk=dk*(1-1j*off*(np.exp(-k/150)/150*(1-k/K2)-(1-np.exp(-k/150))/K2));k=k-1j*off*(1-np.exp(-k/150))*(1-k/K2)
        i,j=np.triu_indices(len(k)); w=np.sqrt(mu*mu+k*k); g=np.where(i==j,1.,2.); c,wc=roots_legendre(8); B=O['UM-UT']
        s.C2=[0]*N; s.E2=[m+M[jj]+w[i]+w[j] for jj in range(N)]; VV=[[V[idx,a_]*V[idx,b_]*B[idx]*2 for b_ in range(N)] for a_ in range(N)]; VV=np.array(VV).reshape(N*N,-1); R2=(R*R)[idx]
        for x,wx in zip(c,wc):
            q2=k[i]**2+k[j]**2+2*rho*k[i]*k[j]*x
            WW=g*dk[i]*dk[j]*k[i]**2*k[j]**2/(4*w[i]*w[j])*(w[i]*w[j]-k[i]*k[j]*x)**2*wx/2*(4*pi)**2/(2*pi)**6*6/F**4
            G=np.hstack([VV@np.exp(-np.outer(R2,q2[t:t+400])/6) for t in range(0,len(q2),400)]).reshape(N,N,-1)
            for jj in range(N): s.C2[jj]=s.C2[jj]+np.einsum('ak,bk,k->abk',G[:,jj],G[:,jj],WW)
        s.lam=0.
if __name__=='__main__':
    ok=[]
    def check(n,x,z=""): ok.append(bool(x)); print("  ["+("OK" if x else "FEHLER")+"]  ",n,z)
    R=r*4/m; h=lambda q2:(V[:,0]*V[:,1]*O['UM-UT'])@np.exp(-np.outer(R*R,q2)/6); x,w=roots_legendre(64); c,wc=roots_legendre(32)
    def breite(M):
        a,b=4*mu*mu,(M-m)**2; s=a+(b-a)*(x+1)/2; K=np.sqrt((M*M-m*m-s)**2-4*m*m*s); p=K/(2*M); v=np.sqrt(1-a/s); e=np.sqrt(s+p*p)
        e1=e[:,None]/2+(p*v)[:,None]*c/2; su=e1**2+(e[:,None]-e1)**2-2*mu*mu
        g=1.5*w*K*v/(128*pi**3*M*M)*((M+m)**2-s)*((s-2*mu*mu)/F**2)**2*(b-a)/2/(2*M)*1e-4
        return g@h(p*p)**2,g@(h(su.ravel()).reshape(su.shape)**2@wc/2)
    B={M:breite(M) for M in (1370,3000,5000,8000)}
    check("1370 MeV: derselbe Ort 52,8, unabhaengige Orte 46,4 MeV",abs(B[1370][0]-52.8)<.2 and abs(B[1370][1]-46.4)<.2,B[1370])
    check("derselbe Ort: waechst bis 8 GeV wie E^4 oder schneller; unabhaengige Orte: faellt",np.log(B[8000][0]/B[5000][0])/np.log(1.6)>4 and B[8000][1]<B[5000][1]<B[3000][1],B)
    for q,rho,N in (('VA2',0.,4),('VA2',.5,4),('VA2',-.5,4),('VA2',.9,3),('VA2',.9,4),('1/A',.9,3)):
        M=ZR(N,q,rho); s0=abs(M.C2[0][1,1]@(1/(1370-M.E2[0]))); z=np.array([t[1] for t in M.pfad(np.geomspace(.3,400,250)/s0)]); d=abs(np.diff(z)); j=np.argmax(d>30) if (d>30).any() else len(d)
        check("%s, rho = %.1f, %d Stufen: hoechste Lage %.0f MeV"%(q,rho,N,z[:j+1].real.max()),z[:j+1].real.max()<1350)
    print(f"\n{sum(ok)}/{len(ok)}")
