#!/usr/bin/env python3
"""Rechenwerk zu Dok. 419, Teil 4: die groessten Winkel der Hintergrundstrahlung im geschlossenen Raum.
Der Raum ist flach und in jeder Richtung nach der Laenge L = 2 pi R* geschlossen (Dok. 312, 313, 418). Gemessen ist sie am Kammerton der Epoche mit H = c/R*;
mit dem von heute gemessen ist sie um dessen Aenderung seither kleiner, also 2 pi R*/a* (Dok. 419). Dann gibt es nur Wellen mit ganzer Zahl
von Laengen auf L, und aus dem Integral ueber alle Wellen wird eine Summe:  C_l = Summe_n P(k_n)/|n|^3 T_l(k_n)^2,  k_n = 2 pi n/L.
T_l(k) kommt aus camb; der spaete Beitrag der sich aendernden Potentiale (ab z = 20) ist darin durch den des Verlaufs im Gleichgewicht ersetzt."""
import sys, os, math, json, itertools
from types import SimpleNamespace
import numpy as np
from scipy.special import spherical_jn, eval_legendre
from scipy.interpolate import CubicSpline, interp1d
from scipy.optimize import brentq, minimize
from scipy.integrate import quad
from scipy.linalg import solve_triangular, cholesky
from scipy.linalg.blas import dtrmm, dtrsm, dsyrk
from scipy.linalg.lapack import dpotrf
HIER=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HIER,os.path.join(HIER,"..","Dok417_Skripte")]
import rechenwerk_417 as W
camb=W.camb; LM=60; ls=np.arange(2,LM+1); T0=2.7255e6; C100=2997.92458
# gemessen: D_l = l(l+1)C_l/2pi in muK^2, l = 2..30, Planck 2018 (COM_PowerSpect_CMB-TT-full_R3.01, IRSA); S_1/2 in muK^4: Planck 2018 VII, Tab. 11 (Commander, NILC, SEVEM, SMICA)
DMESS=np.array([225.9,936.9,692.2,1501.7,557.6,1152.6,615.8,697.8,803.7,869.6,764.1,599.0,808.1,1022.1,621.3,1035.4,674.6,951.6,659.9,601.9,605.3,748.5,850.5,814.3,823.8,1004.0,1149.9,979.6,1102.8])
SMESS=(1209.2,1156.6,1146.2,1142.4)
DFEHL=[(132.4,533.1),(450.5,1212.3),(294.1,666.5),(574.4,1155.8),(201.2,375.8),(381.6,670.8),(192.0,323.4),(214.6,349.6),(232.8,367.9),(240.3,371.0),(205.0,310.6),(158.6,235.6),(199.4,290.8),(243.5,349.7)]      # Fehler nach unten und oben, l = 2..15

def bezug(wb,wc,DMs):                                    # Lambda-Verlauf mit derselben Entfernung der Streuwand
    f=lambda q:C100/q*2*quad(lambda v:1/(v*math.sqrt(((wb+wc)/q**2)/v**2+W.OLh2/q**2/v**4+(1-(wb+wc)/q**2-W.OLh2/q**2)*v**4)),math.sqrt(1/1091),1,limit=400)[0]
    return brentq(lambda q:f(q)-DMs,.3,1.6)
def camb_T(h,wb,wc,As,ns):                               # Uebertragungsfunktionen T_l(q), Dichte bei z = 20, optische Tiefe
    def par():
        p=camb.CAMBparams(); p.set_cosmology(H0=100*h,ombh2=wb,omch2=wc,mnu=0,nnu=3.044,omk=0,tau=.054); p.InitPower.set_params(As=As,ns=ns); return p
    p=par(); p.set_for_lmax(300,lens_potential_accuracy=0); p.set_accuracy(AccuracyBoost=2.,lSampleBoost=50); p.WantTensors=False; p.DoLensing=False
    d=camb.get_transfer_functions(p); t=d.get_cmb_transfer_data('scalar'); T=t.delta_p_l_k[0,:LM-1].copy(); q=t.q.copy()
    zt=np.linspace(0,20,400); et=np.array([d.conformal_time(z) for z in zt]); bt=d.get_background_time_evolution(et[::-1],['opacity'],'dict')['opacity'][::-1]; tz=np.concatenate([[0],np.cumsum((bt[1:]+bt[:-1])/2*(et[:-1]-et[1:]))])
    p=par(); p.set_matter_power(redshifts=[20.],kmax=3.); p.NonLinear=camb.model.NonLinear_none; p.set_accuracy(AccuracyBoost=2.); r=camb.get_results(p); M=r.get_matter_transfer_data().transfer_data; k=M[0,:,0]*h
    i=int(np.argmin(np.abs(np.array(p.Transfer.PK_redshifts[:p.Transfer.PK_num_redshifts])-20.))); dm=(wb*M[camb.model.Transfer_b-1,:,i]+wc*M[camb.model.Transfer_cdm-1,:,i])/(wb+wc)*k**2
    return q,T,(k,dm),(zt,tz)
qs=np.geomspace(2e-5,.03,700)
def spaet(E,h,om,kd,tau,na=1500):                        # 2 Integral (dPhi/deta) j_l(k chi) e^-tau ab z = 20
    dm=np.exp(np.interp(np.log(qs),np.log(kd[0]),np.log(kd[1]))); G=W.wachstum(E,om); la=np.linspace(math.log(1/21),0,na); a=np.exp(la); g=CubicSpline(W.an,G[0]); dg=(g(la,1)-g(la))/a; H=100*h/299792.458
    f=1/(a*np.array([E(x) for x in a]))/H; eta=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(la))]); X=np.outer(qs,eta[-1]-eta); A=-1.5*om*H*H*dm/qs**2; e=np.exp(-np.interp(1/a-1,*tau))
    return np.array([2*A*np.trapezoid(spherical_jn(int(L),X)*(dg*e)[None],la,axis=1) for L in ls])
def uebertragung(E,h,wb,wc,lA,ns,ohne=False):            # T_l(q) im Verlauf E
    As=math.exp(lA)*1e-10; DMs=C100/h*W.weg(E); hr=bezug(wb,wc,DMs); q,T,kd,tau=camb_T(hr,wb,wc,As,ns); alt=spaet(W.Ev((wb+wc)/hr**2,0,0,hr),hr,(wb+wc)/hr**2,kd,tau); neu=0*alt if ohne else spaet(E,h,(wb+wc)/h**2,kd,tau)
    return q,T+interp1d(np.log(qs),neu-alt,axis=1,kind='cubic',bounds_error=False,fill_value=0.)(np.log(q)),(As,ns),DMs
D=lambda C:ls*(ls+1)/(2*math.pi)*C
def C_unendlich(q,T,P,qmin=0.): i=q>=qmin; return 4*math.pi*np.trapezoid(P[0]*(q[i]/.05)**(P[1]-1)*T[:,i]**2,np.log(q[i]),axis=1)*T0**2
KUB=np.eye(3); HEX=np.array([[1.,1/math.sqrt(3),0],[0,2/math.sqrt(3),0],[0,0,1.]])      # reziproke Gitter in Einheiten 2 pi/L: Wuerfel; Sechseck in zwei Richtungen (kuerzeste Wege alle L)
def gitter(nmax,B=KUB):
    r=int(nmax/np.min(np.linalg.svd(B)[1]))+1; g=np.arange(-r,r+1); N=np.stack(np.meshgrid(g,g,g,indexing='ij'),-1).reshape(-1,3)@B; m=np.sqrt((N**2).sum(1)); i=(m>1e-9)&(m<=nmax); return N[i],m[i]
def C_geschlossen(q,T,P,L,B=KUB,nmax=40.):               # Mittel ueber m; oberhalb nmax das Integral
    m=gitter(nmax,B)[1]; mu,c=np.unique(np.round(m,8),return_counts=True); k=2*math.pi/L*mu; F=CubicSpline(np.log(q),T,axis=1); V=abs(np.linalg.det(B)); qi=np.geomspace(2*math.pi/L*nmax,q[-1],4000)
    return ((c*V*P[0]*(k/.05)**(P[1]-1)/mu**3*F(np.log(k))**2).sum(1)+4*math.pi*np.trapezoid(P[0]*(qi/.05)**(P[1]-1)*F(np.log(qi))**2,np.log(qi),axis=1))*T0**2

# ---------------------------------------------------------------- Verteilung am Himmel
def S_lm(n,lmax):                                        # reelle Kugelfunktionen, Spalten l^2+l+m, l = 0..lmax
    ct=n[:,2]; ph=np.arctan2(n[:,1],n[:,0]); st=np.sqrt(np.maximum(1-ct**2,0)); Y=np.zeros((len(n),(lmax+1)**2)); pmm=np.full(len(n),math.sqrt(1/(4*math.pi)))
    for m in range(lmax+1):
        if m: pmm=pmm*st*math.sqrt((2*m+1)/(2*m))
        c,s=(np.cos(m*ph)*math.sqrt(2),np.sin(m*ph)*math.sqrt(2)) if m else (1.,0.); a,b=pmm,None
        for l in range(m,lmax+1):
            if l==m: p=pmm
            elif l==m+1: p=math.sqrt(2*m+3)*ct*a; a,b=p,a
            else: A=math.sqrt((4*l*l-1)/(l*l-m*m)); Bq=math.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1)); p=A*(ct*a-Bq*b); a,b=p,a
            Y[:,l*l+l+m]=p*c
            if m: Y[:,l*l+l-m]=p*s
    return Y
def kovarianz(q,T,P,L,lmax=30,B=KUB,R=np.eye(3),nmax=22.):       # <a_lm a_l'm'> in muK^2 fuer l = 2..lmax, Achsen des Raums um R gedreht; Wellen oberhalb nmax als gleichmaessig verteilt
    N,m=gitter(nmax,B); i=(N[:,2]>1e-9)|((abs(N[:,2])<1e-9)&((N[:,1]>1e-9)|((abs(N[:,1])<1e-9)&(N[:,0]>1e-9)))); N,m=N[i],m[i]; k=2*math.pi/L*m; F=CubicSpline(np.log(q),T[:lmax-1],axis=1); Tk=F(np.log(k))
    Y=S_lm(N@R.T/m[:,None],lmax)[:,4:]; el=np.concatenate([[l]*(2*l+1) for l in range(2,lmax+1)]); w=np.sqrt(8*math.pi*abs(np.linalg.det(B))*P[0]*(k/.05)**(P[1]-1)/m**3)*T0
    G=Y*w[:,None]*Tk[el-2].T*np.where(el//2%2==0,1.,-1.); C=np.zeros((len(el),)*2)
    for g in(0,1): j=np.where(el%2==g)[0]; C[np.ix_(j,j)]=G[:,j].T@G[:,j]
    qi=np.geomspace(2*math.pi/L*nmax,q[-1],4000); C[np.diag_indices(len(el))]+=(4*math.pi*np.trapezoid(P[0]*(qi/.05)**(P[1]-1)*F(np.log(qi))**2,np.log(qi),axis=1)*T0**2)[el-2]
    return C,el
def kovarianz_phase(q,T,P,L,lmax=30,phi=1/75,nmax=22.):    # wie kovarianz (Wuerfel), aber jede Welle bekommt je Umlauf die Phase 2 pi phi: k = 2 pi (n + phi)/L in allen drei Richtungen
    r=int(nmax)+2; g=np.arange(-r,r+1); N=np.stack(np.meshgrid(g,g,g,indexing='ij'),-1).reshape(-1,3)+phi; m=np.sqrt((N**2).sum(1)); i=(m>1e-9)&(m<=nmax); N,m=N[i],m[i]; k=2*math.pi/L*m
    F=CubicSpline(np.log(q),T[:lmax-1],axis=1); Tl=lambda k:F(np.log(np.maximum(k,q[0])))*(k/np.maximum(k,q[0]))[None]**np.arange(2,lmax+1)[:,None]; el=np.concatenate([[l]*(2*l+1) for l in range(2,lmax+1)]); C=np.zeros((len(el),)*2)
    for s in range(0,len(m),8000):
        n_,m_,k_=N[s:s+8000],m[s:s+8000],k[s:s+8000]; G=S_lm(n_/m_[:,None],lmax)[:,4:]*(np.sqrt(4*math.pi*P[0]*(k_/.05)**(P[1]-1)/m_**3)*T0)[:,None]*Tl(k_)[el-2].T*np.where(el//2%2==0,1.,-1.)
        for g_ in(0,1): j=np.where(el%2==g_)[0]; C[np.ix_(j,j)]+=G[:,j].T@G[:,j]
    qi=np.geomspace(2*math.pi/L*nmax,q[-1],4000); C[np.diag_indices(len(el))]+=(4*math.pi*np.trapezoid(P[0]*(qi/.05)**(P[1]-1)*Tl(qi)**2,np.log(qi),axis=1)*T0**2)[el-2]; return C,el
def drehung(z):                                          # zufaellige Drehung
    Q=z.normal(size=4); Q/=np.linalg.norm(Q); a,b,c,d=Q; return np.array([[1-2*(c*c+d*d),2*(b*c-a*d),2*(b*d+a*c)],[2*(b*c+a*d),1-2*(b*b+d*d),2*(c*d-a*b)],[2*(b*d-a*c),2*(c*d+a*b),1-2*(b*b+c*c)]])
def KL(C,Ci):                                            # erwarteter Unterschied der log. Wahrscheinlichkeit: wenn C stimmt, und wenn das gleichmaessige Ci stimmt
    s=1/np.sqrt(Ci); A=C*s[:,None]*s; e=np.linalg.eigvalsh(A); return .5*float(np.sum(e-1-np.log(e))),.5*float(np.sum(1/e-1+np.log(e)))
def S_halb_matrix(lmax):                                 # S_1/2 = c^T M c, c_l = C_l
    x,w=np.polynomial.legendre.leggauss(200); x=(x+1)*.75-1; w=w*.75; P=np.array([(2*l+1)/(4*math.pi)*eval_legendre(l,x) for l in range(lmax+1)]); return (P*w)@P.T
# ---------------------------------------------------------------- gemessener Himmel: WMAP, 7 Jahre, Baender V und W, HEALPix Nside 32, mit der Maske fuer die Temperatur
def pix2vec(ns=32):                                      # Mitten der HEALPix-Felder in Ringordnung, wie im Programm pix2ang_ring
    v=[]
    for i in range(1,4*ns):
        if i<ns: n=4*i; z=1-i*i/(3*ns*ns); ph=(np.arange(1,n+1)-.5)*math.pi/(2*i)
        elif i<=3*ns: n=4*ns; z=4/3-2*i/(3*ns); ph=(np.arange(1,n+1)-.5*(1+(i+ns)%2))*math.pi/(2*ns)
        else: k=4*ns-i; n=4*k; z=k*k/(3*ns*ns)-1; ph=(np.arange(1,n+1)-.5)*math.pi/(2*k)
        t=math.sqrt(1-z*z); v.append(np.c_[t*np.cos(ph),t*np.sin(ph),np.full(n,z)])
    return np.concatenate(v)
NV=pix2vec()
def karten():                                            # V, W in muK; Maske; Fensterfunktion der Felder bis l = 250
    Z=np.load(os.path.join(HIER,"wmap7_nside32.npz")); w=Z['fenster'].astype(float); l=np.arange(251); w=np.concatenate([w[:129],np.exp(np.log(w[128])*(l[129:]/128)**2)]); return Z['V']*1e3,Z['W']*1e3,Z['maske']>0,w
class Himmel:                                            # Wahrscheinlichkeit der Karte d fuer eine Kovarianz S der l = 2..lmax; hoehere l, Rauschen, Mittelwert, Dipol und Vorlagen stecken im Rest N
    def __init__(s,Dl,fenster,maske,vorlagen=(),lmax=30,sigma=5.,b0=0.,karte=None,rausch=0,z=None):
        s.p=np.where(maske&(np.degrees(np.arcsin(np.abs(NV[:,2])))>=b0))[0]; x=NV[s.p]; s.lmax=lmax; l=np.arange(251.); c=np.zeros(251); c[lmax+1:]=(2*math.pi*np.asarray(Dl)[:251]/np.maximum(l*(l+1),1)*fenster**2)[lmax+1:]
        t=np.linspace(0,1,40001); f=np.polynomial.legendre.legval(1-2*t*t,c*(2*l+1)/(4*math.pi)); N=np.interp(np.sqrt(np.maximum((1-x@x.T)/2,0)),t,f); N[np.diag_indices(len(x))]=f[0]+sigma**2; Y=S_lm(x,lmax); s.Y=Y[:,4:]*fenster[np.concatenate([[l]*(2*l+1) for l in range(2,lmax+1)])]
        U=np.column_stack([Y[:,:4]]+[v[s.p] for v in vorlagen]); c=cholesky(N,lower=True,overwrite_a=True,check_finite=False); lo=lambda M:solve_triangular(c,M,lower=True,check_finite=False); u=np.linalg.qr(lo(U))[0]; A=lo(s.Y); A-=u@(u.T@A); s.F=A.T@A; s.M=solve_triangular(c,A,lower=True,trans=1,check_finite=False).T; s.nU=U.shape[1]
        if karte is not None: t=lo(karte[s.p]); s.rest=float(t@t-np.sum((u.T@t)**2)); s.lndet=2*float(np.sum(np.log(np.diag(c))))
        s.rausch=c@z.normal(size=(len(x),rausch)) if rausch else None
    def b(s,d): return s.M@(d[s.p] if len(d)==len(NV) else d)
def _D(R,lmax):                                          # S_lm(R x) = Summe D_mm' S_lm'(x), durch Integration ueber die Kugel
    x,w=np.polynomial.legendre.leggauss(lmax+1); p=np.arange(2*lmax+2)*math.pi/(lmax+1); X=np.array([[math.sqrt(1-z*z)*math.cos(q),math.sqrt(1-z*z)*math.sin(q),z] for z in x for q in p]); Y=S_lm(X,lmax)*np.repeat(w*math.pi/(lmax+1),2*lmax+2)[:,None]
    a=S_lm(X@R.T,lmax); return [a[:,l*l:(l+1)**2].T@Y[:,l*l:(l+1)**2] for l in range(lmax+1)]
_J={}
def D_matrizen(R,lmax):                                  # dasselbe schnell: R = Rz(a) Ry(b) Rz(c), Ry(b) = A^T Rz(b) A mit festem A (y nach z)
    if lmax not in _J: _J[lmax]=_D(np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]),lmax)
    b=math.acos(max(-1.,min(1.,R[2,2]))); st=math.hypot(R[0,2],R[1,2]); a,c=(math.atan2(R[1,2],R[0,2]),math.atan2(R[2,1],-R[2,0])) if st>1e-9 else (math.atan2(R[1,0],R[0,0]) if R[2,2]>0 else math.atan2(-R[1,0],-R[0,0]),0.)
    m=np.arange(-lmax,lmax+1); cs=[(np.cos(m*w),np.sin(m*w)) for w in(a,b,c)]; o=[]
    def Z(M,k,l):                                        # Z(w) M, Zeilen drehen
        C,S=cs[k][0][lmax-l:lmax+l+1,None],cs[k][1][lmax-l:lmax+l+1,None]; return C*M-S*M[::-1]
    for l in range(2,lmax+1):
        J=_J[lmax][l]; X=Z(J.T@Z(J,1,l),0,l); C,S=cs[2][0][lmax-l:lmax+l+1],cs[2][1][lmax-l:lmax+l+1]; o.append(X*C+X[:,::-1]*S)
    return o
class Vergleich:                                         # ln W(geschlossen, Achsen R) - ln W(unendlich)
    def __init__(s,H,C,Ci,el):
        s.H=H; s.el=el; g=[np.where(el%2==k)[0] for k in(0,1)]; s.o=np.concatenate(g); s.n=len(g[0]); s.L=[np.asfortranarray(np.linalg.cholesky(C[np.ix_(j,j)])) for j in g]; s.w=np.sqrt(Ci[el-2]); s.ci=np.linalg.cholesky(np.eye(len(el))+s.w[:,None]*H.F*s.w)
        s.F=np.asfortranarray(H.F[np.ix_(s.o,s.o)]); s.ls=[l for k in(0,1) for l in range(2,H.lmax+1) if l%2==k]; s.bl=[]; a=0
        for l in s.ls: s.bl.append(slice(a,a+2*l+1)); a+=2*l+1
    def null(s,B): t=solve_triangular(s.ci,s.w[:,None]*B,lower=True); return .5*np.sum(t*t,0)-np.sum(np.log(np.diag(s.ci)))
    def __call__(s,R,B):
        D=D_matrizen(R,s.H.lmax); n=s.n; X=np.empty_like(s.F); F=np.empty_like(X); Br=np.empty((len(X),B.shape[1]),order='F'); B=B[s.o]
        for b,l in zip(s.bl,s.ls): X[:,b]=s.F[:,b]@D[l-2]
        for b,l in zip(s.bl,s.ls): F[b]=D[l-2].T@X[b]; Br[b]=D[l-2].T@B[b]
        t=dtrmm; ee=t(1.,s.L[0],t(1.,s.L[0],F[:n,:n],side=1,lower=1),side=0,lower=1,trans_a=1); oe=t(1.,s.L[1],t(1.,s.L[0],F[n:,:n],side=1,lower=1),side=0,lower=1,trans_a=1); oo=t(1.,s.L[1],t(1.,s.L[1],F[n:,n:],side=1,lower=1),side=0,lower=1,trans_a=1)
        ee[np.diag_indices(n)]+=1; oo[np.diag_indices(len(oo))]+=1; c0=dpotrf(ee,lower=1,overwrite_a=1)[0]; K=dtrsm(1.,c0,oe,side=1,lower=1,trans_a=1); c1=dpotrf(dsyrk(-1.,K,beta=1.,c=oo,lower=1),lower=1,overwrite_a=1)[0]
        y0=dtrsm(1.,c0,t(1.,s.L[0],Br[:n],side=0,lower=1,trans_a=1),side=0,lower=1); y1=dtrsm(1.,c1,t(1.,s.L[1],Br[n:],side=0,lower=1,trans_a=1)-K@y0,side=0,lower=1)
        return .5*(np.sum(y0*y0,0)+np.sum(y1*y1,0))-np.sum(np.log(np.diag(c0)))-np.sum(np.log(np.diag(c1)))
def achsen(n,z):                                         # gleichmaessig verteilte Drehungen (Super-Fibonacci-Spirale, Alexa 2022), zufaellig verdreht
    f=math.sqrt(2); y=1.533751168755204288118041; s=np.arange(n)+.5; t=s/n; d=2*math.pi*s; r=np.sqrt(t); R=np.sqrt(1-t); a=d/f; b=d/y; q=np.c_[r*np.sin(a),r*np.cos(a),R*np.sin(b),R*np.cos(b)]; R0=drehung(z); o=[]
    for a,b,c,d in q: o.append(np.array([[1-2*(c*c+d*d),2*(b*c-a*d),2*(b*d+a*c)],[2*(b*c+a*d),1-2*(b*b+d*d),2*(c*d-a*b)],[2*(b*d-a*c),2*(c*d+a*b),1-2*(b*b+c*c)]])@R0)
    return o
def maske_voll(maske,dif):                               # Loecher fuer Punktquellen (Stuecke bis 30 Felder) schliessen, wo V-W unauffaellig ist; Milchstrasse und Magellansche Wolken bleiben ausgeblendet
    idx=np.where(~maske)[0]; N=NV[idx]@NV[idx].T>math.cos(math.radians(2.75)); lab=-np.ones(len(idx),int); n=0
    for i in range(len(idx)):
        if lab[i]<0:
            st=[i]; lab[i]=n
            while st: w=np.where(N[st.pop()]&(lab<0))[0]; lab[w]=n; st+=list(w)
            n+=1
    g=np.bincount(lab); k=np.zeros(len(maske),bool); k[idx[g[lab]<=30]]=True; m=np.median(dif[maske]); return maske|(k&(np.abs(dif-m)<3*dif[maske].std())&(np.abs(NV[:,2])>math.sin(math.radians(10))))
HOCH=.90; SIGMA=3.                                       # hohe l mal 0,90 (Strahl, Fenster) und 3 muK Rauschen je Feld: so passt die Karte
def sicht(b0=0.): V,Wb,m,f=karten(); d=V-Wb; return Wb,maske_voll(m,d),f,(d,1/np.maximum(np.abs(NV[:,2]),.05))
def aufbau(Dl,q,T,P,L,lmax=20,B=KUB,b0=0.):              # Karte, Kovarianz und Vergleich fuer einen geschlossenen Raum
    Wb,m,f,v=sicht(); H=Himmel(np.asarray(Dl)*HOCH,f,m,vorlagen=v,lmax=lmax,sigma=SIGMA,b0=b0,karte=Wb); C,e=kovarianz(q,T,P,L,lmax,B); return H,C,Vergleich(H,C,C_unendlich(q,T,P),e),H.b(Wb)[:,None]
def kuenstlich(H,C,V,n,z,geschlossen):                   # n kuenstliche Himmel (b-Vektoren), dazu die wahren Achsen
    e=V.el; F=np.linalg.cholesky(H.F+1e-9*np.eye(len(e))); a=(np.linalg.cholesky(C) if geschlossen else np.diag(V.w))@z.normal(size=(len(e),n)); Rs=[]
    if geschlossen:
        for i in range(n):
            R=drehung(z); D=D_matrizen(R,H.lmax); a[:,i]=np.concatenate([D[l-2]@a[l*l-4:(l+1)**2-4,i] for l in range(2,H.lmax+1)]); Rs.append(R)
    return H.F@a+F@z.normal(size=(len(e),n)),Rs
class Winkel60:                                          # S_1/2 auf dem Himmel ausserhalb der Maske, Mittelwert und Dipol dort abgezogen
    def __init__(s,maske,fenster,lmax=40,Q=95):
        p=np.where(maske)[0]; Y=S_lm(NV[p],Q)*math.sqrt(4*math.pi/len(NV)); s.p=p; s.Yt=Y.T.astype(np.float32); s.U=np.linalg.qr(Y[:,:4])[0]; s.Q=Q; x,w=np.polynomial.legendre.leggauss(200); x=(x+1)*.75-1; s.w=w*.75; s.P=np.array([eval_legendre(l,x) for l in range(Q+1)]); m=(Y.sum(0)*math.sqrt(4*math.pi/len(NV)))**2; s.ix=[l*l for l in range(Q+1)]; s.N=np.add.reduceat(m,s.ix)@s.P
        s.Ys=(S_lm(NV[p],lmax)[:,4:]*fenster[np.concatenate([[l]*(2*l+1) for l in range(2,lmax+1)])]).astype(np.float32)
    def karte(s,d): t=d-s.U@(s.U.T@d); c=np.add.reduceat((s.Yt@t.astype(np.float32)*math.sqrt(4*math.pi/len(NV)))**2,s.ix,axis=0); return ((c.T@s.P/s.N)**2)@s.w, c

# ---------------------------------------------------------------- Suche nach den Achsen des geschlossenen Raums am Himmel, mit Eichung an kuenstlichen Himmeln
WUERFEL=[M for p in itertools.permutations(range(3)) for v in itertools.product((1.,-1.),repeat=3) for M in[np.eye(3)[list(p)]*np.array(v)[:,None]] if np.linalg.det(M)>0]      # 24 Drehungen, die den Wuerfel in sich ueberfuehren
def abstand(A,B): return math.degrees(math.acos(max(-1.,min(1.,(max(float(np.sum(A*(B@o))) for o in WUERFEL)-1)/2))))
def klein(v):                                            # kleine Drehung um den Vektor v (Grad)
    w=math.radians(float(np.linalg.norm(v)))
    if w<1e-12: return np.eye(3)
    k=np.asarray(v)/np.linalg.norm(v); K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return np.eye(3)+math.sin(w)*K+(1-math.cos(w))*K@K
def modell(name=W.MX):                                   # Verlauf im Gleichgewicht oder ein anderer aus Dok. 417 oder verlauf_419.py; L = 2 pi R*/a*, a* die Groesse in der Epoche mit H = c/R*
    if name in W.BEST: M,B=W.M,W.BEST
    else: import verlauf_419 as V; M,B={**V.M,"nichts vorgegeben":W.M["zwei Paare, alles frei"]},V.BEST
    E,h,wb,wc,wr,lA,ns=M[name](B[name]["x"]); q,T,P,DM=uebertragung(E,h,wb,wc,lA,ns); return q,T,P,DM,2*math.pi*C100/W.HX/brentq(lambda a:h*E(a)/W.HX-1,.4,4.),W.himmel(wb,wc,0.,DM,P[0],P[1],300)[0]
def richtung(v): return [round(math.degrees(math.atan2(v[1],v[0]))%360,1),round(math.degrees(math.asin(max(-1,min(1,v[2])))),1)]
def nachstellen(V,b,R,schritt,n):                        # beste Lage in der Naehe von R
    n0=V.null(b)[0]; f=lambda v:n0-V(klein(v)@R,b)[0]; r=minimize(f,np.zeros(3),method='Nelder-Mead',options=dict(initial_simplex=np.vstack([np.zeros(3),np.eye(3)*schritt]),maxfev=n,xatol=.03,fatol=.02)); return -float(r.fun),klein(r.x)@R
def spektrum(n=20000,lagen=200):                         # Mittelwerte, Zusammenhang jenseits von 60 Grad, Erkennbarkeit -> Teil von winkel_419.json
    z=np.random.default_rng(11); q,T,P,DM,L,Dl=modell(); ql,Tl,Pl,DMl,_,_=modell('Lambda'); Ci=C_unendlich(q,T,P); CL=C_unendlich(ql,Tl,Pl); r=dict(L=L,DM=DM,groesse=L/2/DM,gemessen=DMESS.tolist(),fehler=DFEHL,Lambda=D(CL)[:29].tolist(),unendlich=D(Ci)[:29].tolist(),wuerfel=D(C_geschlossen(q,T,P,L))[:29].tolist(),sechseck=D(C_geschlossen(q,T,P,L,HEX))[:29].tolist())
    r['faktor2']={f"{f:.2f}":float(C_geschlossen(q,T,P,L*f)[0]/Ci[0]) for f in(.6,.7,.8,.9,1.,1.1,1.2,1.5)}
    C,e=kovarianz(q,T,P,L,30); r['KL']=KL(C,Ci[e-2]); C2,_=kovarianz(q,T,P,L,30,HEX); r['KL_sechseck']=KL(C2,Ci[e-2]); r['KL_probe']={f"{f}":KL(kovarianz(ql,Tl,Pl,2*DMl*f,30)[0],CL[e-2]) for f in(1.05,1.1)}
    V,Wb,m,f=karten(); d=V-Wb; w=Winkel60(m,f,40); U=np.column_stack([np.ones(len(w.p)),NV[w.p],d[w.p],1/np.maximum(np.abs(NV[w.p,2]),.05)]); rein=lambda k:float(w.karte(k[w.p]-U@np.linalg.lstsq(U,k[w.p],rcond=None)[0])[0]); r['S60']=dict(planck=SMESS,W=float(w.karte(Wb[w.p])[0]),V=float(w.karte(V[w.p])[0]),mit_vorlagen=rein(Wb),felder=len(w.p))
    C4,e4=kovarianz(q,T,P,L,40); c4=np.linalg.cholesky(C4)
    for name,Cx in(('Lambda',CL),('unendlich',Ci),('geschlossen',None)):
        S=[];Q=[]
        for _ in range(lagen):
            g=z.normal(size=(len(e4),n//lagen))
            if Cx is None: a=c4@g; Dm=D_matrizen(drehung(z),40); a=np.concatenate([Dm[l-2]@a[l*l-4:(l+1)**2-4] for l in range(2,41)])
            else: a=g*np.sqrt(Cx[e4-2])[:,None]
            S.append(w.karte(w.Ys@a.astype(np.float32)+4*z.normal(size=(len(w.p),a.shape[1])).astype(np.float32))[0]); Q.append((a[:5]**2).mean(0)*3/math.pi)
        S,Q=np.concatenate(S),np.concatenate(Q); r['S60'][name]=dict(median=float(np.median(S)),bis_planck=float((S<=SMESS[0]).mean()),bis_W=float((S<=r['S60']['W']).mean()),D2_mittel=float(Q.mean()),D2_bis=float((Q<=DMESS[0]).mean())); print(name,r['S60'][name],flush=True)
    return r
FN=os.path.join(HIER,"winkel_419.json")
def merke(k,v): a=json.load(open(FN)) if os.path.exists(FN) else {}; a[k]=v; json.dump(a,open(FN,"w"))
if __name__=="__main__":                                 # python3 winkel_419.py eichung|raster|fein ORDNER ...  (siehe unten)
    was=sys.argv[1]; STUFEN=(20,30,40)
    if was=="spektrum": merke("spektrum",spektrum()); sys.exit(0)      # spektrum: Mittelwerte und Zusammenhang jenseits von 60 Grad
    if was=="groessen":                                  # groessen AUSGABE.json Lagen Faktor ... : dieselbe Karte, l <= 20, andere Laengen (Faktor auf 2 pi R*)
        q,T,P,DM,L,Dl=modell(); Wb,m,fe,v=sicht(); H=Himmel(np.asarray(Dl)*HOCH,fe,m,vorlagen=v,lmax=20,sigma=SIGMA); b=H.b(Wb)[:,None]; o={}; A=achsen(int(sys.argv[3]),np.random.default_rng(7))
        for x in sys.argv[4:]:
            C,e=kovarianz(q,T,P,L*float(x),20); Vg=Vergleich(H,C,C_unendlich(q,T,P),e); n0=Vg.null(b)[0]; d=np.array([Vg(R,b)[0] for R in A])-n0; o[x]=dict(groesse=L*float(x)/2/DM,mittel=float(np.log(np.mean(np.exp(d)))),hoechst=float(d.max()),KL=KL(C,C_unendlich(q,T,P)[e-2])); print(x,o[x],flush=True); json.dump(o,open(sys.argv[2],"w"))
        sys.exit(0)
    D_=sys.argv[2]; f=lambda n:os.path.join(D_,n)
    if was=="sammeln":                                   # sammeln ORDNER NAME: Ergebnisse der Feinsuche nach winkel_419.json
        R=sorted((x for q in sorted(os.listdir(D_)) if q.startswith("fein") and q.endswith(".json") for x in json.load(open(f(q)))),key=lambda x:x['j']); Z=np.load(f("eich.npz")); k=dict(groesse=float(Z['groesse']),felder=int(Z['felder']),himmel=float(Z['felder'])/len(NV),guete=[float(Z[f'guete{l}']) for l in STUFEN])
        for a in('Karte','unendlich','geschlossen'): k[a]={x:[round(r[x],3) for r in R if r['art']==a] for x in('raster','mittel','l20','l30','l40','l40n')}
        k['wahr']=[r['wahr'] for r in R if 'wahr' in r]; k['daneben']=[round(r['daneben'],2) for r in R if 'daneben' in r]; k['anderswo']=[r['anderswo'] for r in R if 'anderswo' in r and r['j']]; k['achsen']=[richtung(v) for v in np.array(R[0]['R']).T]; merke(sys.argv[3],k); sys.exit(0)
    if was=="eichung":                                   # eichung ORDNER unendliche geschlossene [Laenge/(2 pi R*)] [hex]: Karte und kuenstliche Himmel auf F und b zusammenziehen
        n0,n1=int(sys.argv[3]),int(sys.argv[4]); mehr=sys.argv[5:]; fL=float(mehr[0]) if mehr and mehr[0][0].isdigit() else 1.; B=HEX if 'hex' in mehr else KUB; q,T,P,DM,L,Dl=modell(); L*=fL; z=np.random.default_rng(4190); Wb,m,fe,v=sicht(); aus=dict(groesse=L/2/DM,n0=n0,n1=n1); X=None
        for lm in STUFEN[::-1]:
            H=Himmel(np.asarray(Dl)*HOCH,fe,m,vorlagen=v,lmax=lm,sigma=SIGMA,karte=Wb,rausch=(n0+n1) if X is None else 0,z=z); C,e=kovarianz(q,T,P,L,lm,B); Ci=C_unendlich(q,T,P)
            if X is None:                                # kuenstliche Himmel mit allen l bis 40, darueber Rauschen
                a=np.zeros((len(e),n0+n1)); a[:,:n0]=np.sqrt(Ci[e-2])[:,None]*z.normal(size=(len(e),n0)); g=np.linalg.cholesky(C)@z.normal(size=(len(e),n1)); R=[drehung(z) for _ in range(n1)]
                for i in range(n1): Dm=D_matrizen(R[i],lm); a[:,n0+i]=np.concatenate([Dm[l-2]@g[l*l-4:(l+1)**2-4,i] for l in range(2,lm+1)])
                X=H.Y@a+H.rausch; aus['wahr']=np.array(R)
            aus.update({f"F{lm}":H.F,f"C{lm}":C,f"b{lm}":np.column_stack([H.b(Wb)[:,None]]+([H.b(X)] if n0+n1 else [])),f"guete{lm}":H.rest,"felder":len(H.p)}); aus["Ci"]=Ci; del H
        np.savez(f("eich.npz"),**aus); sys.exit(0)
    Z=np.load(f("eich.npz")); t,k=int(sys.argv[3]),int(sys.argv[4]); N=int(sys.argv[5])
    def bau(lm): e=np.concatenate([[l]*(2*l+1) for l in range(2,lm+1)]); return Vergleich(SimpleNamespace(F=Z[f"F{lm}"],lmax=lm),Z[f"C{lm}"],Z["Ci"],e),Z[f"b{lm}"]
    AL=achsen(N,np.random.default_rng(7))
    if was=="raster":                                    # raster ORDNER Teil Teile Lagen: alle Lagen mit l <= 20
        V,B=bau(20); n0=V.null(B); E=np.empty((len(AL[t::k]),B.shape[1]),np.float32)
        for i,R in enumerate(AL[t::k]):
            E[i]=V(R,B)-n0
            if i%5000==4999: print(i+1,flush=True)
        np.save(f(f"raster{t}.npy"),E); sys.exit(0)
    if was=="fein":                                      # fein ORDNER Teil Teile Lagen RasterTeile: die sechs besten Lagen jedes Himmels nachstellen, erst mit l <= 20, dann mit l <= 30 und 40
        kr=int(sys.argv[6]); E=[np.load(f(f"raster{i}.npy"),mmap_mode='r') for i in range(kr)]; VB={lm:bau(lm) for lm in STUFEN}; n0=int(Z["n0"]); aus=[]
        for j in range(t,VB[20][1].shape[1],k):
            d=np.empty(N,np.float32)
            for i in range(kr): d[i::kr]=E[i][:,j]
            g=[]; mx=float(d.max()); lm_=float(np.log(np.mean(np.exp(d.astype(float))))); b={lm:VB[lm][1][:,j:j+1] for lm in STUFEN}; best=(-99.,None); L20=[]
            for i in np.argsort(-d)[:1500]:
                if all(abstand(AL[i],AL[q])>4 for q in g): g.append(int(i))
                if len(g)>=6: break
            for i in g:
                w,R=nachstellen(VB[20][0],b[20],AL[i],1.,50); L20.append(w); V=VB[30][0]; a=float((V(R,b[30])-V.null(b[30]))[0])
                if a>best[0]-5:
                    a2,R2=nachstellen(V,b[30],R,.6,45)
                    if a2>best[0]: best=(a2,R2)
            V=VB[40][0]; a40=float((V(best[1],b[40])-V.null(b[40]))[0]); a40n,R40=nachstellen(V,b[40],best[1],.4,25); r=dict(j=j,art='Karte' if j==0 else 'unendlich' if j<=n0 else 'geschlossen',raster=mx,mittel=lm_,l20=max(L20),l30=best[0],l40=a40,l40n=a40n,R=best[1].tolist())
            if j>n0: Rw=Z["wahr"][j-1-n0]; r['wahr']=[float((VB[lm][0](Rw,b[lm])-VB[lm][0].null(b[lm]))[0]) for lm in STUFEN]; r['daneben']=abstand(best[1],Rw)
            else: r['anderswo']=[float((VB[lm][0](AL[1234],b[lm])-VB[lm][0].null(b[lm]))[0]) for lm in STUFEN]
            aus.append(r); json.dump(aus,open(f(f"fein{t}.json"),"w")); print(j,r['art'],round(mx,2),round(r['l20'],2),round(r['l30'],2),round(a40,2),round(a40n,2),flush=True)
