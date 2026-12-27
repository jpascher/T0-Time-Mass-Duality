#!/usr/bin/env python3
"""Abbildung zu Dok. 425 (De/En): x(L) fuer Licht und fuer reines Gluonfeld, dazu die Schwelle aus Satz 1.
Zahlen wie in pruef_425_ein_kasten.py, Teil 3 (Gluonen: Mittel zweier Wege, aus Massen und Strangenergien und aus der Energie von heissem Gluonfeld). Aufruf: python3 abb_425_kasten.py [Zielordner] [Endung]"""
import os, sys, math, itertools
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
XS=0.0231257; XL=10.36; FM=.472/1.160; TC=.7457/1.160; FT=.472/.7457; TH=math.sqrt(3/(2*math.pi))
LEICHT=[(3.405,1),(5.855,1),(4.894,5),(6.788,5),(5.276,1),(6.32,5),(6.065,3)]; TT=np.linspace(0,5,3001); MG=np.linspace(6.81,45,1200)
VEK=np.array([math.sqrt(a*a+b*b+c*c) for a,b,c in itertools.product(range(-4,5),repeat=3) if a or b or c])
trap=lambda y,x: float(((y[1:]+y[:-1])*np.diff(x)).sum()/2); K2=lambda z: trap(np.exp(-z*np.cosh(TT))*np.cosh(2*TT),TT)
def P(T): z=MG/T; k2=np.sqrt(math.pi/(2*z))*(1+15/(8*z)+105/(128*z*z)); return sum(g*(m/T)**2/(2*math.pi**2)*sum(K2(j*m/T)/j**2 for j in range(1,4)) for m,g in LEICHT)+1.6*trap((2*math.pi/3)**3*TH**3/MG**4*z*z/(2*math.pi**2)*k2*np.exp(MG/TH-z),MG)
def E0(l): e=math.sqrt(l*l-2*math.pi/3)-2.21/l**7; return e-2.573*math.exp(-math.sqrt(3)*e*l)
F=lambda ms: float((2*ms/(4*math.pi*VEK**2)*(1+1/(ms*VEK))*np.exp(-ms*VEK)).sum())
def gluon(L):
    l=L/FM; t=FT/L; a=16*P(1/l)-P(1/(2*l))+2*F(2*l*E0(l)); b=16*1.08*P(t*TC)-P(t*TC/2)+2*F(2*math.sqrt(5.90-5.62*t*t)/t**2); return math.sqrt(a*b)
T={"De":dict(x="Größe $L$ des Kastens in fm",y="$x(L)$",g="Gluonen",l="Licht: in jedem Kasten gleich",s="Schwelle",w="hier genügt\nein Kasten",k=","),
   "En":dict(x="size $L$ of the box in fm",y="$x(L)$",g="Gluons",l="Light: the same in every box",s="threshold",w="here one box\nis enough",k=".")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"axes.labelsize":8,"xtick.labelsize":7,"ytick.labelsize":7,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42,"axes.linewidth":.7}
BL,OR,GR="#1f4e9c","#c8641b","#5f5f5f"
def bild(l,r,v,k):
    t=T[l]; fig,ax=plt.subplots(figsize=(6.3,2.4),layout="constrained")
    ax.axhspan(1e-4,XS,color=OR,alpha=.09,lw=0); ax.plot([.74,1.42],[XS,XS],color=GR,lw=.9,ls=(0,(4,2)))
    ax.plot([.74,1.42],[XL,XL],color=BL,lw=2,solid_capstyle="butt"); ax.plot(r,v,color=OR,lw=2)
    ax.set(yscale="log",xlim=(.74,1.42),ylim=(3e-4,25),xlabel=t["x"],ylabel=t["y"],xticks=[.8,.9,1.,1.1,1.2,1.3,1.4],yticks=[1e-3,1e-2,1e-1,1,10])
    ax.set_xticklabels([f"{a:.1f}".replace(".",t["k"]) for a in (.8,.9,1.,1.1,1.2,1.3,1.4)]); ax.set_yticklabels([a.replace(".",t["k"]) for a in ("0.001","0.01","0.1","1","10")]); ax.minorticks_off()
    ax.text(1.02,6.8,t["l"],color=BL,fontsize=8.5,va="top"); ax.text(.83,.13,t["g"],color=OR,fontsize=8.5,ha="left",va="bottom"); ax.text(1.41,XS*1.12,t["s"],color=GR,ha="right",va="bottom")
    ax.plot([k],[XS],"o",ms=4.5,color=OR); ax.text(1.29,.0105,t["w"],color=OR,ha="center",va="center",linespacing=1.2)
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"; r=np.linspace(.745,1.42,110); v=np.array([gluon(a) for a in r]); a,b=.8,1.1
    for _ in range(40): m=(a+b)/2; a,b=(m,b) if gluon(m)>XS else (a,m)
    print(f"Schwelle bei {a:.3f} fm")
    with plt.rc_context(STIL):
        for l in T: f=bild(l,r,v,a); f.savefig(os.path.join(ziel,f"425_kasten_{l}.{end}"),dpi=200); plt.close(f)
