#!/usr/bin/env python3
"""Abbildung zu Dok. 416 (De/En). Links die zwei Seiten um eine Galaxie nach dem Satz in Abschnitt 1 (sichtbare Masse als
Plummer-Kugel mit Halbmesser 0,5 r_M, r_M^2 = GM/a0); rechts gemessene Beschleunigung gegen die nach Newton aus SPARC
(abb_416_daten.json: log10 von a_N und a in m/s^2, M/L = 0,6, 2696 Punkte aus 147 Galaxien).
Aufruf: python3 abb_416.py [Zielordner]; schreibt 416_gleichgewicht_De.pdf und 416_gleichgewicht_En.pdf. numpy, matplotlib."""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
AB=1.033e-10/2; D=np.array(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"abb_416_daten.json")))["log_aN_a"])
T={"De":dict(x="Abstand in $r_M$",y="Beschleunigung in $a_{\\mathrm{bg}}$",m="Masseseite $a_+$",t="Zeitseite $a_-$",a="Anziehung $a$",n="Newton $a_N$",x2="nach Newton $a_N$ in m/s$^2$",y2="gemessen $a$ in m/s$^2$",p="Messpunkt",md="Median, 16 bis 84 %",z="zwei Seiten",nn="Newton"),
   "En":dict(x="Distance in $r_M$",y="Acceleration in $a_{\\mathrm{bg}}$",m="mass side $a_+$",t="time side $a_-$",a="attraction $a$",n="Newton $a_N$",x2="Newton $a_N$ in m/s$^2$",y2="measured $a$ in m/s$^2$",p="data point",md="median, 16 to 84 %",z="two sides",nn="Newton")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"axes.labelsize":8,"xtick.labelsize":7,"ytick.labelsize":7,"legend.fontsize":7,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42,"legend.frameon":False,"axes.linewidth":.7}
def bild(l):
    t=T[l]; fig,(a,b)=plt.subplots(1,2,figsize=(6.3,2.85),layout="constrained")
    r=np.geomspace(.12,40,400); aN=2*r/(r*r+.25)**1.5; g=np.sqrt(aN**2+2*aN); mi=1+aN     # Einheiten a_bg; a0 = 2 a_bg
    a.axhline(1,color="#9a9a9a",lw=.8,zorder=0)
    a.plot(r,mi+g,color="#1f4e9c",lw=1.6); a.plot(r,mi-g,color="#c8641b",lw=1.6,ls=(0,(4,1.6))); a.plot(r,g,color="#222222",lw=1.6); a.plot(r,aN,color="#6B6B6B",lw=1.2,ls=(0,(1.2,1.2)))
    for x,y,s,c,ha in((3.,2.75,t["m"],"#1f4e9c","left"),(.16,.33,t["t"],"#a34f12","left"),(12.5,.235,t["a"],"#222222","left"),(4.4,.05,t["n"],"#555555","right")): a.text(x,y,s,color=c,fontsize=7.5,ha=ha,va="center")
    a.set(xscale="log",yscale="log",xlabel=t["x"],ylabel=t["y"],xlim=(.12,42),ylim=(.02,20),xticks=[.2,1,5,20],yticks=[.03,.1,.3,1,3,10]); f=(lambda v,_:f"{v:g}".replace(".",",")) if l=="De" else (lambda v,_:f"{v:g}")
    a.xaxis.set_major_formatter(f); a.yaxis.set_major_formatter(f); a.minorticks_off()
    x,y=D.T; b.plot(10**x,10**y,".",ms=1.8,color="#9db4d6",mew=0,zorder=1,label=t["p"]); q=np.logspace(-12.3,-8,200)
    b.plot(q,q,color="#6B6B6B",lw=1.2,ls=(0,(1.2,1.2)),zorder=2,label=t["nn"]); b.plot(q,np.sqrt(q*q+2*AB*q),color="#222222",lw=1.5,zorder=3,label=t["z"])
    gr=np.quantile(x,np.linspace(0,1,11)); xs,ys,lo,hi=[],[],[],[]
    for i in range(10):
        j=(x>=gr[i])&(x<=gr[i+1]); xs.append(np.median(x[j])); m,u,o=np.percentile(y[j]-x[j],[50,16,84]); ys.append(xs[-1]+m); lo.append(xs[-1]+u); hi.append(xs[-1]+o)
    X,Y,L,H=(10**np.array(v) for v in(xs,ys,lo,hi)); b.errorbar(X,Y,yerr=[Y-L,H-Y],fmt="D",ms=3.4,color="#1f4e9c",capsize=1.8,lw=1,zorder=4,label=t["md"])
    b.set(xscale="log",yscale="log",xlabel=t["x2"],ylabel=t["y2"],xlim=(3e-13,1.2e-8),ylim=(2e-12,1.2e-8),xticks=[1e-12,1e-11,1e-10,1e-9],yticks=[1e-11,1e-10,1e-9]); b.minorticks_off()
    h,k=b.get_legend_handles_labels(); o=[k.index(s) for s in(t["p"],t["md"],t["z"],t["nn"])]; b.legend([h[i] for i in o],[k[i] for i in o],loc="upper left",handlelength=2.2,labelspacing=.3,borderaxespad=0,markerscale=1.3)
    for ax,s in((a,"a"),(b,"b")): ax.text(-.17,1.02,s,transform=ax.transAxes,fontweight="bold",fontsize=10)
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."
    with plt.rc_context(STIL):
        for l in T: f=bild(l); f.savefig(os.path.join(ziel,f"416_gleichgewicht_{l}.pdf")); plt.close(f)
