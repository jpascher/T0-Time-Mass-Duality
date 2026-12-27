#!/usr/bin/env python3
"""Abbildung zu Dok. 425 (De/En): Der Skalenschritt der Dreiheit in einer der Ebenen, die sie dreht.
A dreht um 120 Grad. Fixpunkte von A sind alle x, fuer die (1-A)x ein Gitterpunkt ist; sie bilden ein Gitter derselben Gestalt, um Wurzel 3 feiner.
(1-A) = Wurzel 3 mal Drehung um -30 Grad, (1-A)^2 = -3A. Aufruf: python3 abb_425_dreieck.py [Zielordner] [Endung]"""
import os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
T={"De":dict(a="Gitter",b="Fixpunkte der Dreiheit:\nein feineres Gitter",c="noch ein Schritt:\ngenau dreimal so fein",s="Abstand 1",t="$1/\\sqrt{3}$, um 30° gedreht",u="$1/3$, wieder gleich gerichtet"),
   "En":dict(a="Lattice",b="Fixed points of the threeness:\na finer lattice",c="one more step:\nexactly three times finer",s="spacing 1",t="$1/\\sqrt{3}$, turned by 30°",u="$1/3$, same orientation again")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"pdf.fonttype":42}
BL,OR,GR,HE="#1f4e9c","#c8641b","#5f5f5f","#b9c6dd"
W=np.exp(2j*np.pi/3)
def gitter(s,n=14):
    m=np.arange(-n,n+1); a,b=np.meshgrid(m,m); return (s*(a+b*np.exp(1j*np.pi/3))).ravel()
def bild(l):
    t=T[l]; fig,ax=plt.subplots(1,3,figsize=(6.3,2.45),layout="constrained")
    g0=gitter(1); g1=gitter(1/(1-W)); g2=gitter(1/(1-W)**2,20)
    drei=np.array([0,1,np.exp(1j*np.pi/3),0])
    for k,(x,ti,un) in enumerate(((None,t["a"],t["s"]),(g1,t["b"],t["t"]),(g2,t["c"],t["u"]))):
        X=ax[k]; X.set_aspect("equal"); X.axis("off"); X.set(xlim=(-.75,1.75),ylim=(-.62,1.36))
        # Dreiecksnetz des Ausgangsgitters
        for z in g0:
            if abs(z-.5-.4j)<3:
                for d in (1,np.exp(1j*np.pi/3),np.exp(2j*np.pi/3)): X.plot([z.real,(z+d).real],[z.imag,(z+d).imag],color=HE,lw=.7,zorder=1)
        X.fill(drei.real,drei.imag,color=HE,alpha=.45,zorder=0,lw=0)
        if k>=1: X.plot(g1.real,g1.imag,"o",ms=4.6 if k==1 else 3.6,color=OR,zorder=3)
        if k==2: X.plot(g2.real,g2.imag,"o",ms=2.0,color=GR,zorder=2)
        X.plot(g0.real,g0.imag,"o",ms=6,color=BL,zorder=4)
        X.set_title(ti,fontsize=7.8,color=(BL,OR,GR)[k],linespacing=1.2); X.text(.5,-.70,un,ha="center",va="top",fontsize=7.2,color=(BL,OR,GR)[k])
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"
    with plt.rc_context(STIL):
        for l in T: f=bild(l); f.savefig(os.path.join(ziel,f"425_dreieck_{l}.{end}"),dpi=200); plt.close(f)
