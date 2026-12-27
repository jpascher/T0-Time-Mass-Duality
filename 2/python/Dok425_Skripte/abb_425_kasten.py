#!/usr/bin/env python3
"""Abbildung zu Dok. 425 (De/En): x(L) fuer Licht und fuer reines Gluonfeld, dazu die Schwelle aus Satz 1.
Zahlen aus pruef_425_ein_kasten.py (Gluonen: Massen aus Athenodorou/Teper, verduenntes Gas). Aufruf: python3 abb_425_kasten.py [Zielordner] [Endung]"""
import os, sys, math, itertools
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HC=0.1973269804; WS=1.160*HC/0.472; XS=0.023126; XL=10.36
KUG=[(3.405,1),(5.855,1),(4.894,5),(6.788,5),(5.276,1),(7.29,1),(6.32,5),(6.065,3),(7.27,7),(7.60,9),(7.71,7),(7.82,3)]
def gluon(L,K=5):
    s=2*L; e=[]; P=np.array([(2*math.pi*HC/s)**2*(a*a+b*b+c*c) for a,b,c in itertools.product(range(-K,K+1),repeat=3)]); q=np.array([(2*math.pi*HC/s)**2*(a*a+b*b) for a,b in itertools.product(range(-K,K+1),repeat=2)])
    E2=(WS*WS*s/HC)**2-2*math.pi*WS**2/3; T=[(np.sqrt((m*WS)**2+P)*L/HC,k) for m,k in KUG]+[(np.sqrt(E2+q)*L/HC,6)]
    Z=lambda f: -sum(k*np.log1p(-np.exp(-f*u)).sum() for u,k in T); return 2*Z(1)-Z(2)
T={"De":dict(x="Größe $L$ des Kastens in fm",y="$x(L)$",g="Gluonen",l="Licht: in jedem Kasten gleich",s="Schwelle",w="hier genügt\nein Kasten",k=","),
   "En":dict(x="size $L$ of the box in fm",y="$x(L)$",g="Gluons",l="Light: the same in every box",s="threshold",w="here one box\nis enough",k=".")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"axes.labelsize":8,"xtick.labelsize":7,"ytick.labelsize":7,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42,"axes.linewidth":.7}
BL,OR,GR="#1f4e9c","#c8641b","#5f5f5f"
def bild(l,r,v):
    t=T[l]; fig,ax=plt.subplots(figsize=(6.3,2.4),layout="constrained")
    ax.axhspan(1e-4,XS,color=OR,alpha=.09,lw=0); ax.plot([r[0],1.42],[XS,XS],color=GR,lw=.9,ls=(0,(4,2)))
    ax.plot([r[0],1.42],[XL,XL],color=BL,lw=2,solid_capstyle="butt"); ax.plot(r,v,color=OR,lw=2)
    ax.set(yscale="log",xlim=(r[0],1.42),ylim=(3e-4,25),xlabel=t["x"],ylabel=t["y"],xticks=[.7,.8,.9,1.,1.1,1.2,1.3,1.4],yticks=[1e-3,1e-2,1e-1,1,10])
    ax.set_xticklabels([f"{a:.1f}".replace(".",t["k"]) for a in (.7,.8,.9,1.,1.1,1.2,1.3,1.4)]); ax.set_yticklabels([a.replace(".",t["k"]) for a in ("0.001","0.01","0.1","1","10")]); ax.minorticks_off()
    ax.text(1.02,6.8,t["l"],color=BL,fontsize=8.5,va="top"); ax.text(.79,.16,t["g"],color=OR,fontsize=8.5,ha="left",va="bottom"); ax.text(1.41,XS*1.12,t["s"],color=GR,ha="right",va="bottom")
    k=.915; ax.plot([k],[XS],"o",ms=4.5,color=OR); ax.text(1.29,.0105,t["w"],color=OR,ha="center",va="center",linespacing=1.2)
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"; r=np.linspace(.68,1.42,120); v=np.array([gluon(a) for a in r])
    with plt.rc_context(STIL):
        for l in T: f=bild(l,r,v); f.savefig(os.path.join(ziel,f"425_kasten_{l}.{end}"),dpi=200); plt.close(f)
