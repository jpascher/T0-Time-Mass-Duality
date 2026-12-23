"""Rechnung zu Dok. 419, Fall C der Nichtschliessung: Wiederholt sich die Form im Massstab f, so schwankt die Staerke der ersten Wellen mit
P(k) = P0(k) [1 + C cos(w ln k/k*) + S sin(w ln k/k*)], w = 2 pi / ln f, k* = 0,05/Mpc. Fuer die Log-Spirale (Dok. 408) ist f = e, also w = 2 pi.
Aufruf: python3 wellen_419.py ORDNER   (ORDNER: https://github.com/heatherprince/planck-lite-py mit den Planck-Daten 2018, plik_lite, und dem Quellprogramm)
Verglichen wird mit den Spektren TT, TE, EE (l = 30 bis 2508, 1996) und zwei Feldern TT unter l = 30; 615 Zahlen mit ihrer Kovarianz. Mit angepasst werden
Omega_b h^2, Omega_c h^2, H0, ln A und n_s; die optische Tiefe steht auf 0,0544. Der spaete Verlauf ist der des Lambda-Modells und legt nur den Winkelmassstab fest.
Ergebnis: wellen_419.json"""
import sys, os, math, json, numpy as np, camb
P=sys.argv[1]; sys.path.insert(0,P); from planck_lite_py import PlanckLitePy
L=PlanckLitePy(data_directory=P+'/data',year=2018,spectra='TTTEEE',use_low_ell_bins=True); kk=np.geomspace(1e-6,20,6000)
def D(p,f=math.e):
    w=2*math.pi/math.log(f); x=np.log(kk/.05); q=camb.CAMBparams(); q.set_cosmology(H0=p[2],ombh2=p[0],omch2=p[1],mnu=.06,omk=0,tau=.0544); q.set_for_lmax(2600,lens_potential_accuracy=1)
    q.set_initial_power_table(kk,math.exp(p[3])*1e-10*np.exp((p[4]-1)*x)*(1+p[5]*np.cos(w*x)+p[6]*np.sin(w*x)),effective_ns_for_nonlinear=.965)
    t=camb.get_results(q).get_cmb_power_spectra(q,CMB_unit='muK',spectra=['total'])['total'][:2509]; return t[2:,0],t[2:,3],t[2:,1]
def felder(d):
    l=np.arange(2,2509); fac=l*(l+1)/(2*np.pi); n=L.nbintt; o=[]
    for X,lo,hi,off,bw in [(d[0]/fac,L.blmin_TT[:n],L.blmax_TT[:n],2,L.bin_w_TT),(d[1]/fac,L.blmin[:199],L.blmax[:199],30,L.bin_w),(d[2]/fac,L.blmin[:199],L.blmax[:199],30,L.bin_w)]:
        o+=[float(np.dot(X[a+off-2:b+off-1],bw[a:b+1])) for a,b in zip(lo,hi)]
    return np.array(o)
chi=lambda r:float(r@L.fisher@r)
def passe(J,r): C=np.linalg.inv(J.T@L.fisher@J); d=C@(J.T@L.fisher@r); return d,C,chi(r-J@d)
p0=np.array([.02237,.1200,67.36,3.044,.9649,0,0]); st=np.array([2e-4,2e-3,.8,.01,.005,.02,.02]); d0=D(p0); m0=felder(d0); r0=L.X_data-m0
assert abs(chi(r0)+2*L.loglike(*d0,2))<1e-6                 # eigene Mittelung gegen das Quellprogramm
J=[]
for i in range(7):
    a,b=p0.copy(),p0.copy(); a[i]+=st[i]; b[i]-=st[i]; J.append((felder(D(a))-felder(D(b)))/(2*st[i]))
J=np.array(J).T; d5,_,c5=passe(J[:,:5],r0); d7,_,c7=passe(J,r0); p1=p0+d7; r1=L.X_data-felder(D(p1)); dd,C,_=passe(J,r1); p1=p1+dd
q=p0.copy(); q[:5]+=d5; X=np.random.default_rng(1).multivariate_normal(p1[5:],C[5:,5:],400000); inj=p0.copy(); inj[5]=.05
E=dict(zahl=len(m0),chi2_ohne=chi(L.X_data-felder(D(q))),chi2_mit=chi(r1),C=p1[5],S=p1[6],fehler=[math.sqrt(C[5,5]),math.sqrt(C[6,6])],grenze95=float(np.quantile(np.hypot(*X.T),.95)),ns=p1[4],probe=float(passe(J,felder(D(inj))-m0)[0][5]),andere={})
for f in (1.3,1.5,2.,2.3,3.,3.5,4.,5.,7.,10.):
    K=J.copy()
    for i in (5,6): a=p0.copy(); a[i]=st[i]; K[:,i]=(felder(D(a,f))-m0)/st[i]
    d,_,c=passe(K,r0); E["andere"][str(f)]=[math.hypot(*d[5:]),c5-c]
json.dump({k:(float(v) if isinstance(v,np.floating) else v) for k,v in E.items()},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"wellen_419.json"),"w"),indent=1); print(E)
