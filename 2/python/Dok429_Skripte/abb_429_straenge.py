#!/usr/bin/env python3
"""Abbildung zu Dok. 429 (De/En), Satz 3: drei einzeln geschlossene Straenge gegen drei reihum verbundene, dazu die Grundenergien.
Mitte: unten wechselt jeder Strang glatt auf die naechste Bahn, der aeussere auf die innerste und dabei ueber die beiden anderen; nach drei Umlaeufen ist die Kurve geschlossen.
Schematisch: Die Ringe sind verschieden gross gezeichnet, gemeint ist dieselbe Laenge L. Grundenergien: -3/12 und -1/36 in Einheiten von hc/L.
Aufruf: python3 abb_429_straenge.py [Zielordner] [Endung]"""
import os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
T={"De":dict(a="jeder für sich geschlossen",b="reihum verbunden",c="Grundenergie",u="drei Ringe,\njeder mit der Länge $L$",v="ein Ring\nmit der Länge $3L$",e="drei\nRinge",f="ein\nRing",n="0"),
   "En":dict(a="each closed for itself",b="joined in turn",c="ground energy",u="three rings,\neach of length $L$",v="one ring\nof length $3L$",e="three\nrings",f="one\nring",n="0")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"pdf.fonttype":42}
F3=("#1f4e9c","#c8641b","#2e8b6f"); GR="#5f5f5f"; B3=(.78,1.,1.22)
def strang(X,r,ph,z,c):                                            # kurze Stuecke mit weissem Saum, nach Hoehe geordnet
    n=len(ph)-1; x,y=r*np.cos(ph),r*np.sin(ph)
    for i in range(0,n,4):
        s=slice(i,min(i+6,n+1)); h=10+5*z[i]
        X.plot(x[s],y[s],color="white",lw=4.4,zorder=h,solid_capstyle="butt"); X.plot(x[s],y[s],color=c,lw=2.1,zorder=h+.4,solid_capstyle="round")
def bild(l):
    t=T[l]; fig,ax=plt.subplots(1,3,figsize=(6.3,2.55),layout="constrained",width_ratios=[1,1,.82]); ph=np.linspace(0,2*np.pi,481)
    for X in ax[:2]: X.set_aspect("equal"); X.axis("off"); X.set(xlim=(-1.42,1.42),ylim=(-1.42,1.42))
    for j,c in enumerate(F3):
        strang(ax[0],np.full_like(ph,B3[j]),ph,np.zeros_like(ph),c)
        b=np.radians(84); u=np.clip((ph-(2*np.pi-b))/b,0,1); g=u*u*(3-2*u); k=(j+1)%3        # Wechsel auf den letzten 84 Grad, Mitte unten
        strang(ax[1],B3[j]+(B3[k]-B3[j])*g,ph-np.pi/2+b/2,np.where(u>0,1.*(j==2),0),c)
    ax[0].set_title(t["a"],fontsize=8.2,color=GR); ax[1].set_title(t["b"],fontsize=8.2,color=GR)
    ax[0].text(0,0,t["u"],ha="center",va="center",fontsize=7,color=GR,linespacing=1.3); ax[1].text(0,0,t["v"],ha="center",va="center",fontsize=7,color=GR,linespacing=1.3)
    X=ax[2]; X.axis("off"); X.set(xlim=(0,3.5),ylim=(-.315,.045)); X.set_title(t["c"],fontsize=8.2,color=GR)
    X.plot([.25,3.2],[0,0],color=GR,lw=.8,ls=(0,(3,2))); X.text(.17,0,t["n"],ha="right",va="center",color=GR)
    for x,E,s,k in ((.35,-3/12,r"$-\frac{3}{12}$",t["e"]),(1.55,-1/36,r"$-\frac{1}{36}$",t["f"])):
        X.plot([x,x+.95],[E,E],color=GR,lw=3,solid_capstyle="butt")
        X.text(x+.47,E-.012,s,ha="center",va="top",fontsize=9); X.text(x+.47,E+.012 if x<1 else E-.062,k,ha="center",va="bottom" if x<1 else "top",fontsize=7,color=GR,linespacing=1.15)
    X.plot([1.3,2.95],[-3/12]*2,color=GR,lw=.6,ls=(0,(1,1.5))); X.plot([2.5,2.95],[-1/36]*2,color=GR,lw=.6,ls=(0,(1,1.5)))
    X.annotate("",(2.8,-1/36),(2.8,-3/12),arrowprops=dict(arrowstyle="<|-|>",color="black",lw=.9,shrinkA=0,shrinkB=0,mutation_scale=7)); X.text(2.88,-.139,r"$\frac{2}{9}\,\frac{hc}{L}$",ha="left",va="center",fontsize=10)
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"
    with plt.rc_context(STIL):
        for l in T: f=bild(l); f.savefig(os.path.join(ziel,f"429_straenge_{l}.{end}"),dpi=200); plt.close(f)
