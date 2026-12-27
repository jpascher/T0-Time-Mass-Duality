#!/usr/bin/env python3
"""Abbildung zu Dok. 428 (De/En): die drei Schwellen fuer x(L) und die Abschaetzung fuer reines Gluonfeld aus Dok. 425.
Die Kurve ist wie in abb_425_kasten.py das Mittel zweier Wege: aus den Massen und Strangenergien und aus der Energie von heissem Gluonfeld [Q/S]; x selbst ist nicht gemessen.
Aufruf: python3 abb_428_schwellen.py [Zielordner] [Endung]"""
import os, sys, math, itertools
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
FM=.472/1.160; TT=np.linspace(0,5,3001)                           # 1/sqrt(sigma) in fm
trap=lambda y,x: float(((y[1:]+y[:-1])*np.diff(x)).sum()/2)
K2=lambda z: trap(np.exp(-z*np.cosh(TT))*np.cosh(2*TT),TT)
LEICHT=[(3.405,1),(5.855,1),(4.894,5),(6.788,5),(5.276,1),(6.32,5),(6.065,3)]; MG=np.linspace(6.81,45,1200); TH=math.sqrt(3/(2*math.pi))
VEK=np.array([math.sqrt(a*a+b*b+c*c) for a,b,c in itertools.product(range(-4,5),repeat=3) if a or b or c])
def P(T):                                                         # Druck durch T^4 im grossen Raum
    s=sum(g*(m/T)**2/(2*math.pi**2)*sum(K2(j*m/T)/j**2 for j in range(1,4)) for m,g in LEICHT); z=MG/T; k2=np.sqrt(math.pi/(2*z))*(1+15/(8*z)+105/(128*z*z))
    return s+1.6*trap((2*math.pi/3)**3*TH**3/MG**4*z*z/(2*math.pi**2)*k2*np.exp(MG/TH-z),MG)
def E0(l): e=math.sqrt(l*l-2*math.pi/3)-2.21/l**7; return e-2.573*math.exp(-math.sqrt(3)*e*l)     # Energie eines kurzen Strangs
F=lambda ms: float((2*ms/(4*math.pi*VEK**2)*(1+1/(ms*VEK))*np.exp(-ms*VEK)).sum())
TC=.7457/1.160; FT=.472/.7457                                     # Tc/sqrt(sigma); 1/Tc in fm
def x_spektrum(Lf): l=Lf/FM; return 16*P(1/l)-P(1/(2*l))+2*F(2*l*E0(l))
def x_thermo(Lf): t=FT/Lf; return 16*1.08*P(t*TC)-P(t*TC/2)+2*F(2*math.sqrt(5.90-5.62*t*t)/t**2)
def x_mittel(Lf): return math.sqrt(x_spektrum(Lf)*x_thermo(Lf))
XS=((.0231,"a"),(.059,"b"),(.2,"c"))
T={"De":dict(x="Zeitseite $L$ des Kastens in fm",y="$x(L)$",g="Gluonen, abgeschätzt",a="verdoppeln (Dok. 425): 0,0231",b="kleine Schritte: 0,059",c="verschobene Kästen: 0,2",o="höher kann keine Schwelle liegen",k=","),
   "En":dict(x="time side $L$ of the box in fm",y="$x(L)$",g="Gluons, estimated",a="doubling (Doc. 425): 0.0231",b="small steps: 0.059",c="shifted boxes: 0.2",o="no threshold can lie higher",k=".")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"axes.labelsize":8,"xtick.labelsize":7,"ytick.labelsize":7,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42,"axes.linewidth":.7}
BL,OR,GR="#1f4e9c","#c8641b","#5f5f5f"
def ort(s,a=.74,b=1.1):
    for _ in range(40): m=(a+b)/2; a,b=(m,b) if x_mittel(m)>s else (a,m)
    return a
def bild(l,r,v,o):
    t=T[l]; fig,ax=plt.subplots(figsize=(6.3,2.5),layout="constrained"); x0,x1=.74,1.1
    ax.axhspan(math.log(2),2,color=GR,alpha=.16,lw=0); ax.plot(r,v,color=OR,lw=2,zorder=3)
    for (s,n),q in zip(XS,o):
        ax.plot([x0,x1],[s,s],color=BL,lw=1,ls=(0,(4,2)),zorder=2); ax.plot([q],[s],"o",ms=4.8,color=OR,zorder=4); ax.text(x1-.004,s*1.09,t[n],color=BL,ha="right",va="bottom")
        ax.annotate(f"{q:.2f}".replace(".",t["k"])+" fm",(q,s),(q-.006,s*.80),color=OR,ha="right",va="top")
    ax.text(x1-.004,1.17,t["o"],color=GR,ha="right",va="center"); ax.text(1.005,.0142,t["g"],color=OR,fontsize=8.5,ha="left",va="center")
    ax.set(yscale="log",xlim=(x0,x1),ylim=(.0045,2),xlabel=t["x"],ylabel=t["y"],xticks=[.8,.9,1.,1.1],yticks=[.01,.1,1]); ax.minorticks_off()
    ax.set_xticklabels([f"{a:.1f}".replace(".",t["k"]) for a in (.8,.9,1.,1.1)]); ax.set_yticklabels([a.replace(".",t["k"]) for a in ("0.01","0.1","1")])
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"; r=np.linspace(.745,1.1,72); v=np.array([x_mittel(a) for a in r]); o=[ort(s) for s,_ in XS]
    print("Schwellen bei "+", ".join(f"{q:.4f} fm" for q in o))
    with plt.rc_context(STIL):
        for l in T: f=bild(l,r,v,o); f.savefig(os.path.join(ziel,f"428_schwellen_{l}.{end}"),dpi=200); plt.close(f)
