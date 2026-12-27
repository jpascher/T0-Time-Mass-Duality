#!/usr/bin/env python3
"""Abbildung zu Dok. 428 (De/En): zwei Arten, einen Kasten zu schliessen, gezeichnet fuer eine Raumrichtung (Raumseite s = 2L, Laufzeit L).
Jeder Punkt ist derselbe Ort zur selben Zeit. Links schliesst sich der Kasten gerade: Punkte (m s, n L). Rechts ist er vor dem Schliessen um s/2 verschoben:
Punkte (m s + n s/2, n L); die vier kuerzesten Wege sind gleich lang, und eine Vierteldrehung laesst das Muster gleich.
Mit drei verschobenen Raumrichtungen sind es 24 Wege, und die Punkte bilden das Gitter D4 (geprueft in pruef_428_ein_zehntel.py).
Aufruf: python3 abb_428_kasten.py [Zielordner] [Endung]"""
import os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
T={"De":dict(a="gerade geschlossen",b="um eine halbe Seite verschoben",u="zwei kürzeste Wege,\nbeide nur durch die Zeit",v="vier gleich lange kürzeste Wege,\nhalb durch die Zeit, halb durch den Raum",x="Raum",t="Zeit",k="Kasten"),
   "En":dict(a="closed straight",b="shifted by half a side",u="two shortest ways,\nboth through time only",v="four shortest ways of equal length,\nhalf through time, half through space",x="space",t="time",k="box")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"pdf.fonttype":42}
BL,OR,GR,HE="#1f4e9c","#c8641b","#5f5f5f","#b9c6dd"
def punkte(schub):                                                # Einheit: L = 1, s = 2
    return np.array([(2*m+(n%2)*schub,n) for m in range(-6,7) for n in range(-6,7)],float)
def wege(P): r=np.hypot(P[:,0],P[:,1]); k=r[r>0].min(); return P[abs(r-k)<1e-9],k
def bild(l):
    t=T[l]; fig,ax=plt.subplots(1,2,figsize=(6.3,2.75),layout="constrained")
    for X,schub,ti,un,c in ((ax[0],0.,t["a"],t["u"],BL),(ax[1],1.,t["b"],t["v"],OR)):
        P=punkte(schub); W,k=wege(P); X.set_aspect("equal"); X.axis("off"); X.set(xlim=(-4.75,3.35),ylim=(-2.62,2.45))
        X.fill([0,2,2+schub,schub],[0,0,1,1],color=HE,alpha=.55,lw=0,zorder=0)
        w=np.linspace(0,2*np.pi,200); X.plot(k*np.cos(w),k*np.sin(w),color=c,lw=.7,ls=(0,(2,2)),zorder=1)
        for p in W: X.annotate("",p,(0,0),arrowprops=dict(arrowstyle="-|>",color=c,lw=1.6,shrinkA=3,shrinkB=3.5,mutation_scale=9),zorder=3)
        i=(abs(P[:,0])<3.2)&(abs(P[:,1])<2.3); X.plot(P[i,0],P[i,1],"o",ms=4.2,color=GR,zorder=4); X.plot([0],[0],"o",ms=6,color=c,zorder=5)
        X.set_title(ti,fontsize=8.2,color=c); X.text(0,-2.5,un,ha="center",va="top",fontsize=7.2,color=c,linespacing=1.2)
        X.text(1.46 if schub==0 else 1.98,.5,t["k"],ha="center",va="center",fontsize=7,color=GR)
        X.annotate("",(-4.4,-.75),(-4.4,-2.05),arrowprops=dict(arrowstyle="-|>",color=GR,lw=.8,mutation_scale=7)); X.annotate("",(-3.1,-2.05),(-4.4,-2.05),arrowprops=dict(arrowstyle="-|>",color=GR,lw=.8,mutation_scale=7))
        X.text(-4.4,-.67,t["t"],ha="center",va="bottom",fontsize=7,color=GR); X.text(-3.75,-2.15,t["x"],ha="center",va="top",fontsize=7,color=GR)
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"
    with plt.rc_context(STIL):
        for l in T: f=bild(l); f.savefig(os.path.join(ziel,f"428_kasten_{l}.{end}"),dpi=200); plt.close(f)
