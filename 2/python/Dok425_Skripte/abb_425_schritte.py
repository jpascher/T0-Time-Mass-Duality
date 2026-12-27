#!/usr/bin/env python3
"""Abbildung zu Dok. 425 (De/En): Durchlass einer Flaeche nach n Schritten der Dreiheit (Faktor Wurzel 3), fuer reines Gluonfeld und fuer Licht.
Rechnet die Regel f -> f^3 (punktweise), c_r -> c_r^3 mit Gleitkommazahlen; die abgesicherte Rechnung steht in beweis_425_schritte.py.
Aufruf: python3 abb_425_schritte.py [Zielordner] [Endung]. numpy, matplotlib."""
import os, sys, itertools
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
L0=2.155e-39; RS=1.384e26                                   # m
def gluon(beta=50., n=600, steps=104):
    h=2*np.pi/n; t=np.arange(n)*h; u,v=.5+.21,.5-.17
    t1,t2=np.meshgrid(t+u*h,t+v*h,indexing="ij"); z1,z2=np.exp(1j*t1),np.exp(1j*t2); z3=1/(z1*z2); D=(z1-z2)*(z1-z3)*(z2-z3)
    K=n//3; P,Q=np.meshgrid(np.arange(K),np.arange(K),indexing="ij"); ok=(P+Q)<K-2; P,Q=P[ok],Q[ok]; l1,l2=P+Q+2,Q+1; d=(P+1)*(Q+1)*(P+Q+2)/2
    ph=lambda a,b: np.exp(-1j*h*(a*u+b*v)); L=np.stack([l1,l2,0*l1])
    co=lambda f: np.real((np.fft.fft2(f*D)/n**2)[l1%n,l2%n]*ph(l1,l2))
    def sy(a):
        G=np.zeros((n,n),complex)
        for p in itertools.permutations(range(3)):
            a1=L[p[0]]-L[p[2]]; a2=L[p[1]]-L[p[2]]; np.add.at(G,(a1%n,a2%n),np.linalg.det(np.eye(3)[list(p)])*a*np.conj(ph(a1,a2)))
        return np.real(np.fft.ifft2(G)*n**2/D)
    c=co(np.exp(beta/3*(np.real(z1+z2+z3)-3)))/d; c/=c[0]; i=np.where((P==1)&(Q==0))[0][0]; o=[c[i]]
    for k in range(steps):
        if c[i]<1e-30: o.append(0.); continue
        f=sy(c*d); f=np.clip(f/f.max(),0,None); c=co(f**3)/d; c/=c[0]; c=np.where(np.abs(c)<1e-18,0,c)**3; o.append(c[i])
    return np.array(o)
T={"De":dict(x="Schritte der Dreiheit von der kleinsten Länge aus",y="Durchlass einer Fläche",g="Gluonen",l="Licht",p="Schritt 98:\n0,5 fm",r="so groß ist\nunser Raum"),
   "En":dict(x="steps of the threeness, starting from the smallest length",y="transmission of a surface",g="Gluons",l="Light",p="step 98:\n0.5 fm",r="size of\nour space")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"axes.labelsize":8,"xtick.labelsize":7,"ytick.labelsize":7,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42,"axes.linewidth":.7}
BL,OR,GR="#1f4e9c","#c8641b","#5f5f5f"
def bild(l,c):
    t=T[l]; fig,ax=plt.subplots(figsize=(6.3,2.3),layout="constrained"); N=np.log(RS/L0)/np.log(3**.5)
    ax.plot([0,N],[np.exp(-1/(2*10.905))]*2,color=BL,lw=2,solid_capstyle="butt")
    ax.plot(np.arange(len(c)),c,color=OR,lw=2); ax.plot([len(c)-1,N],[0,0],color=OR,lw=2,solid_capstyle="butt")
    ax.set(xlim=(0,N+34),ylim=(-.03,1.05),xlabel=t["x"],ylabel=t["y"],xticks=[0,50,100,150,200,250],yticks=[0,.5,1])
    ax.set_yticklabels(["0","0,5" if l=="De" else "0.5","1"])
    ax.text(185,.92,t["l"],color=BL,fontsize=8.5,va="top"); ax.text(60,.74,t["g"],color=OR,fontsize=8.5,va="top",ha="right")
    ax.annotate(t["p"],(98,0),(112,.30),color=OR,va="center",arrowprops=dict(arrowstyle="-",color=OR,lw=.7,shrinkB=2)); ax.plot([98],[c[98]],"o",ms=4,color=OR)
    ax.plot([N,N],[-.03,1.0],color=GR,lw=.8,ls=(0,(3,2))); ax.text(N+3,.5,t["r"],color=GR,va="center")
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"; c=gluon()
    print("Durchlass c_3 bei Schritt 0, 40, 80, 90, 95..99:",[float(f"{c[k]:.4g}") for k in (0,40,80,90,95,96,97,98,99)])
    with plt.rc_context(STIL):
        for l in T: f=bild(l,c); f.savefig(os.path.join(ziel,f"425_schritte_{l}.{end}"),dpi=200); plt.close(f)
