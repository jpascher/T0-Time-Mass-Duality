"""Dok. 434, Saetze 18 und 19: verschiedene Energien der Generationen und gemeinsame Kopplung mit eigener Normierung.

Messwerte (Quarkmassen bei der Z-Masse, Mischung) dienen nur dem Vergleich. Die Startwerte unten stammen
aus Suchlaeufen mit vielen Zufallsstarts; hier wird von ihnen aus neu angepasst.
"""
import numpy as np
from scipy.optimize import least_squares
om=np.exp(2j*np.pi/3);ok=[]
def check(n,b,z=""):
    ok.append(bool(b));print("  ["+("OK" if b else "FEHLER")+"]  ",n,z)
# Satz 18: Gewichte der Verbindungen
g=np.array([.5318,.3880,.2060]);W=np.array([[om**(a*j) for a in (0,1,-1)] for j in range(3)])
f=lambda t,D:t/2/np.sqrt(D*D+t)
def einzeln(mi,mj,x,D):
    s=np.linalg.svd(np.array([[mi,x],[0,mj]]))[1];return (np.sqrt(D*D+s**2).sum()-np.sqrt(D*D+mi**2)-np.sqrt(D*D+mj**2))/x**2
gut=ordn=stark=True;mx=0
for D in 10.**np.arange(-4,4,.25):
    for m in ([.0027,.0535,2.85],[.00124,.62,168],[.0005,.1,1.75],[1e-6,1,1e6],[.5,1,2]):
        t=np.array(m)**2;c=lambda i,j:(f(t[i],D)-f(t[j],D))/(t[i]-t[j]);cc=np.array([c(0,1),c(1,2),c(2,0)])
        ordn&=cc[0]>=cc[2]>=cc[1]-1e-15;cc=cc/cc[0]
        for lam in (0,.03,.1,.3,1):
            v=np.linalg.eigh(-(W*g).conj().T@np.diag(cc)@(W*g)+lam*np.diag([1/3,2/3,2/3]))[1][:,0];x=abs(W@(g*v))
            stark&=x.argmax()==0;mx=max(mx,x[0]/x[1:].min())
for D,mi,mj in ((1.,.5,1.3),(.3,.2,2.),(2.,1.,3.)):
    gut&=abs(einzeln(mi,mj,1e-3,D)-(f(mi*mi,D)-f(mj*mj,D))/(mi*mi-mj*mj))<1e-5
check("Gewicht einer Verbindung wie in Satz 18",gut)
check("Reihenfolge 1-2 vor 1-3 vor 2-3",ordn)
gr=(g**2).sum()/abs((g**2*om**np.array([0,1,-1])).sum())
check("guenstigste Ueberlagerung: 1-2 am staerksten, Verhaeltnis hoechstens 2,28",stark and mx<=gr+1e-9 and abs(gr-2.28)<.005,f"({mx:.3f})")
# Satz 19
X=np.zeros((3,3));X[0,1]=X[1,2]=X[2,0]=1;I=np.eye(3);rg=np.random.default_rng(1)
Kh=lambda u:I+u*X+np.conj(u)*X.T
a1=a2=a3=True
for _ in range(200):
    u=complex(*rg.normal(size=2));Q,nu,nd=rg.uniform(.3,2,(3,3));H=lambda n,K:np.diag(Q)@K@np.diag(n**2)@K.conj().T@np.diag(Q)
    K=Kh(u);de=np.linalg.det(H(nu,K)@H(nd,K)-H(nd,K)@H(nu,K));a,b,c=Q;d=1+2*np.real(u**3)-3*abs(u)**2
    p=lambda i,j:nd[j]**2*nu[i]**2-nd[i]**2*nu[j]**2
    s=abs(u)**2-1;P=s*(a**4*b**2+a**4*c**2+a**2*b**4+a**2*c**4+b**4*c**2+b**2*c**4)+a*a*b*b*c*c*(2*np.real(u**3)-2)
    a1&=abs(np.linalg.det(K)-d)<1e-9*(1+abs(d));a2&=np.isclose(de,(a*b*c)**2*2j*np.imag(u**3)*p(0,1)*p(0,2)*p(1,2)*d*d*P,rtol=1e-6,atol=1e-9)
    K1=I+u*X;d1=np.linalg.det(H(nu,K1)@H(nd,K1)-H(nd,K1)@H(nu,K1));a3&=np.isclose(d1,-(a*b*c)**4*abs(1+u**3)**2*2j*np.imag(u**3)*p(0,1)*p(0,2)*p(1,2),rtol=1e-6,atol=1e-9)
check("det K = 1 + 2 Re u^3 - 3 |u|^2",a1);check("CP-Groesse, ein reelles Feld",a2);check("CP-Groesse, Feld nur in einer Richtung: nicht null",a3)
ph=.7;aa=-1/(2*np.cos(ph));K=Kh(aa*np.exp(1j*ph));Q,nu,nd=rg.uniform(.3,2,(3,3));f0=np.ones(3)
nul=np.linalg.svd(np.diag(Q)@K@np.diag(nu))[0][:,2];nul2=np.linalg.svd(np.diag(Q)@K@np.diag(nd))[0][:,2]
check("ein Kopienwert null: beide leichtesten Massen null, gleiche Richtung, keine Mischung",abs(np.linalg.det(K))<1e-9 and abs(abs(np.vdot(nul,nul2))-1)<1e-9)
# Anpassungen
mu=np.array([1.25e-3,.62,168.]);md=np.array([2.66e-3,.0535,2.85]);J0=3.1e-5
def obs(K,L,Ru,Rd,ret=False):
    U=[];S=[]
    for Lk,Rk in ((L[0],Ru),(L[1],Rd)):
        w,s,_=np.linalg.svd(K*np.outer(Lk,Rk));U.append(w[:,::-1]);S+=list(s[::-1])
    C=U[0].conj().T@U[1];J=np.imag(C[0,1]*C[1,2]*np.conj(C[0,2])*np.conj(C[1,1]))
    if ret:return abs(C),J,S
    return np.array([np.log(S[1]/.62)/.03,np.log(S[2]/168)/.01,np.log(S[4]/.0535)/.06,np.log(S[5]/2.85)/.01,np.log(S[4]/S[3]/20.1)/.03,np.log(S[0]/S[3]/.47)/.06,
        (abs(C[0,1])-.225)/.001,(abs(C[1,2])-.0418)/.0008,(abs(C[0,2])-.00373)/.0001,(abs(C[2,0])-.0086)/.0002,(abs(J)-J0)/1.2e-6])
q0=np.sqrt(mu**.5*md**.5)/np.sqrt(168*2.85)**.5
def gemL(K,z,ret=False):
    L=np.exp(np.r_[z[6:8],0])*q0;return obs(K,(L,L),mu/q0*np.exp(z[:3]),md/q0*np.exp(z[3:6]),ret)
def glR(z,ret=False):
    su=np.sqrt(mu)*np.exp(z[4:7]);sd=np.sqrt(md)*np.exp(z[7:10]);return obs(I+(z[0]+1j*z[1])*X+(z[2]+1j*z[3])*X.T,(su,sd),su,sd,ret)
z_ex=[-0.555362,0.9164,4.5724,-4.0271,-0.129726,1.81391,0.987473,-2.38597,2.4106,1.67576]
z_lr=[0.509993,0.69773,0.0528287,0.137109,0.135643,-0.0131557,-0.00305523,0.167866,-0.217526,0.00164835]
z_ko=[-3.09909,-2.3275,-2.83036,-0.671155,-2.34264,-5.34598,4.69702,5.56415]
z_ei=[0.185851,-0.982983,0.0011425,0.892348,-4.2894e-05,2.01303,-0.677826,-0.441835,1.37777,-2.29137]
r=least_squares(lambda z:gemL(Kh(z[0]+1j*z[1]),z[2:]),z_ex);uu=r.x[0]+1j*r.x[1]
check("ein reelles Feld, gemeinsame linke Normierung: Massen, Mischung mit V_td und CP-Groesse passen mit 10 Zahlen",2*r.cost<.05,f"(|u| = {abs(uu):.3f}, chi2 = {2*r.cost:.1e})")
r=least_squares(glR,z_lr);check("links und rechts gleich normiert: chi2 = 32",abs(2*r.cost-32.4)<.2,f"({2*r.cost:.2f})")
r=least_squares(lambda z:gemL(I+(z[0]+1j*z[1])*X,z[2:]),z_ei,max_nfev=200);check("Feld nur in einer Richtung: chi2 rund 1500",2*r.cost>1000,f"({2*r.cost:.0f})")
Kk=Kh(2**-.5*np.exp(2j/9));r=least_squares(lambda z:gemL(Kk,z),z_ko);r2=least_squares(lambda z:gemL(Kh(2**-.5*np.exp(-2j/9)),z),z_ko)
b=r if r.cost<r2.cost else r2;C,J,S=gemL(Kk if b is r else Kk.conj(),b.x,True)
check("Koide-Werte als Feld: V_us nur 0,12",2*b.cost>1e4 and abs(C[0,1]-.121)<.002,f"({C[0,1]:.3f}, kleinster Kopienwert {np.linalg.eigvalsh(Kk)[0]:.3f})")
# dasselbe Feld fuer Leptonen (Dirac): 19 Messwerte, 18 Zahlen
me=np.array([.000487,.1027,1.746])
def lep(uc,z,ret=False):
    K=Kh(uc);L=np.exp(np.r_[z[0:2],0.])[:,None];a,sa,_=np.linalg.svd(L*K*(np.sqrt(me)*np.exp(z[2:5])));b,m,_=np.linalg.svd(L*K*np.exp(z[5:8]))
    U=a[:,::-1].conj().T@b[:,::-1];sa=sa[::-1];m=m[::-1];s13=abs(U[0,2])**2;s12=abs(U[0,1])**2/(1-s13);s23=abs(U[1,2])**2/(1-s13)
    J=np.imag(U[0,0]*U[1,1]*np.conj(U[0,1])*np.conj(U[1,0]));sd=J/(np.sqrt((1-s12)*s12*(1-s23)*s23*s13)*(1-s13))
    if ret:return m,s23
    return np.r_[np.log(sa/me)/.01,np.log((m[1]**2-m[0]**2)/74.2)/.01,np.log((m[2]**2-m[0]**2)/2506.)/.01,(s12-.3033)/.006,(s13-.02212)/.0006,(s23-.546)/.03,max(0,sd-.43)*10]
z_al=[-0.0251095, 1.45064, -0.3413, 2.83269, -2.72884, 1.69149, -1.79773, -0.497922, 1.2835, -3.02522, 0.499501, -1.44474, -3.03505, 0.659969, -2.96165, 2.95668, -69.1616, 2.34683]
r=least_squares(lambda z:np.r_[gemL(Kh(z[0]+1j*z[1]),z[2:10]),lep(z[0]+1j*z[1],z[10:])],z_al,max_nfev=100);m,s23=lep(r.x[0]+1j*r.x[1],r.x[10:],True)
check("dasselbe Feld fuer Quarks und Leptonen: keine passende Loesung, chi2 ueber 80",2*r.cost>80,f"({2*r.cost:.1f}, Summe {m.sum():.1f} meV, sin^2 theta23 = {s23:.2f})")
# Satz 20: zwei Bedingungen ohne freie Zahl fuer M_u = K N_u, M_d = K N_d
def ckm(x,y,z,d):
    c=np.sqrt(1-z*z);a,b=x/c,y/c;e,g_=np.sqrt(1-a*a),np.sqrt(1-b*b);p=np.exp(1j*d)
    return np.array([[e*c,x,z/p],[-a*g_-e*b*z*p,e*g_-a*b*z*p,y],[a*b-e*g_*z*p,-e*b-a*g_*z*p,g_*c]])
def drei(V,A,B):
    w=np.linalg.svd(V*B/A[:,None])[0];C=A[:,None]*w;C=C/np.linalg.norm(C,axis=0);G=C.conj().T@C;return 1-abs(G[[0,1,2],[1,2,0]])**2
gut=True
for _ in range(50):
    K=I+complex(*rg.normal(size=2))*X+complex(*rg.normal(size=2))*X.T;a_,A,_v=np.linalg.svd(K*rg.uniform(.3,2,3));b_,B,_v=np.linalg.svd(K*rg.uniform(.3,2,3))
    h=drei(a_.conj().T@b_,A,B);gut&=h.max()/h.min()-1<1e-6
check("Satz 20: fuer jedes zirkulante K sind die drei Groessen gleich",gut)
h=drei(ckm(.22501,.04183,.003732,1.147),mu,md);check("aus den Messwerten: Verhaeltnis 2,18 statt 1",abs(h.max()/h.min()-2.18)<.02,f"({h.max()/h.min():.3f})")
rr=[drei(ckm(.22501*(1+.003*a),.04183*(1+.02*b),.003732*(1+.025*c),1.147+.026*d),mu*np.exp([.2*x1,.03*x2,.01*x3]),md*np.exp([.08*x4,.08*x4+.02*x5,.01*x3])) for a,b,c,d,x1,x2,x3,x4,x5 in rg.normal(size=(4000,9))]
rr=np.array([x.max()/x.min() for x in rr]);check("mit den Messfehlern verwuerfelt bleibt es ueber 1,6",rr.min()>1.6,f"(kleinster Wert {rr.min():.2f} von 4000)")
# laufende Massen und Mischungen bei 10^3, 10^9 und 10^16 GeV (arXiv:2510.01312, Tabelle 2)
rs=[]
for a,b,c,i_,j_,k_,x,y,z in ((6.15,3.11,.8616,1.35,2.68,1.401,.22704,4.275,3.77),(3.90,1.98,.5838,.87,1.72,.844,.22706,4.560,4.03),(2.87,1.45,.4454,.65,1.29,.606,.22708,4.743,4.19)):
    h=drei(ckm(np.sin(x),np.sin(y*.01),np.sin(z*.001),1.139),np.array([a*1e-6,b*1e-3,c]),np.array([i_*1e-5,j_*1e-4,k_*1e-2]));rs.append(h.max()/h.min())
check("bei hoeheren Energien bleibt das Verhaeltnis bei 2,2",all(2.1<x<2.3 for x in rs),str(np.round(rs,2)))
print(f"\nErgebnis: {sum(ok)}/{len(ok)}")
