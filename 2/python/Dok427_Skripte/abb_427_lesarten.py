#!/usr/bin/env python3
"""Abbildung zu Dok. 427 (De/En): Drei Lesarten der Dreiheit und was die Richtung des Vakuums darin darf.
Bild 1: A fuehrt drei Orte ineinander ueber.  Bild 2 und 3: Orte gleichgesetzt, ein Drittel der Scheibe, Raender verklebt; dreht die Richtung mit,
so gilt n(Ax) = A n(x), hier n(z) = z, und an der Spitze ist sie null.  Bild 4: A und B zusammen, x4 steht still.
Aufruf: python3 abb_427_lesarten.py [Zielordner] [Endung]"""
import os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle, Ellipse, Polygon, FancyArrowPatch
T={"De":dict(a="Orte ineinander\nüberführen",b="$A$ setzt Orte gleich,\nRichtung dreht mit",c="$A$ setzt Orte gleich,\nRichtung dreht nicht mit",d="$A$ und $B$ setzen\nOrte gleich",
             a2="drei Orte,\neine Richtung",b2="an der Spitze null",c2="überall gleich",d2="$x_4$ steht still",k="kleben"),
   "En":dict(a="carrying places\ninto one another",b="$A$ identifies places,\ndirection turns along",c="$A$ identifies places,\ndirection does not turn",d="$A$ and $B$ identify\nplaces",
             a2="three places,\none direction",b2="zero at the tip",c2="the same everywhere",d2="$x_4$ stays in place",k="glue")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"pdf.fonttype":42}
BL,OR,GR,HE="#1f4e9c","#c8641b","#5f5f5f","#dfe6f2"
W=np.exp(2j*np.pi/3)
def pfeil(X,p,v,f,lw=1.6,ms=9): X.add_patch(FancyArrowPatch((p.real-v.real/2,p.imag-v.imag/2),(p.real+v.real/2,p.imag+v.imag/2),arrowstyle="-|>",mutation_scale=ms,color=f,lw=lw,shrinkA=0,shrinkB=0,zorder=5))
def bogen(X,a,b,f=GR,rad=.28,**k): X.add_patch(FancyArrowPatch((a.real,a.imag),(b.real,b.imag),connectionstyle=f"arc3,rad={rad}",arrowstyle="-|>",mutation_scale=7,color=f,lw=.9,zorder=3,**k))
def sektor(X,t):                                          # ein Drittel der Scheibe, Raender verklebt, Spitze unten
    X.add_patch(Wedge((0,0),1.12,30,150,fc=HE,ec="none",zorder=0))
    for g in (30,150): e=1.12*np.exp(1j*np.radians(g)); X.plot([0,e.real],[0,e.imag],color=GR,lw=1.1,ls=(0,(3,2)),zorder=2)
    X.add_patch(FancyArrowPatch((1.06,.52),(-1.06,.52),connectionstyle="arc3,rad=-.62",arrowstyle="<|-|>",mutation_scale=7,color=GR,lw=.8,ls=(0,(1,1.5)),shrinkA=1,shrinkB=1,zorder=1,clip_on=False))
    X.text(0,-.30,t["k"],ha="center",va="top",color=GR,fontsize=7.2); X.plot([0],[0],"o",ms=3.6,color=GR,zorder=6)
def bild(l):
    t=T[l]; fig,ax=plt.subplots(1,4,figsize=(6.3,2.55),layout="constrained")
    for X,ti,un,f in zip(ax,(t["a"],t["b"],t["c"],t["d"]),(t["a2"],t["b2"],t["c2"],t["d2"]),(BL,OR,BL,BL)):
        X.set_aspect("equal"); X.axis("off"); X.set(xlim=(-1.3,1.3),ylim=(-1.28,1.5)); X.set_title(ti,fontsize=7.8,linespacing=1.2); X.text(0,-1.36,un,ha="center",va="top",color=f,linespacing=1.2)
    X=ax[0]; X.add_patch(Circle((0,.0),1.12,fc=HE,ec="none",zorder=0)); X.plot([0],[0],"o",ms=3.6,color=GR,zorder=6); o=.74*np.exp(1j*np.radians(90))
    for j in range(3):
        a,b=1.0*np.exp(1j*np.radians(90+120*j+24)),1.0*np.exp(1j*np.radians(90+120*j+96)); bogen(X,a,b,rad=.30)
        pfeil(X,o*W**j,.52j,BL)
    X.text(-1.02,.92,"$A$",color=GR,ha="center",va="center",fontsize=8)
    X=ax[1]; X.set_ylim(-.90,1.88); sektor(X,t)
    for g in (40,90,140):
        for r in (.34,.66,.98): z=r*np.exp(1j*np.radians(g)); pfeil(X,z*.93,.30*r*np.exp(1j*np.radians(g))*1.1,OR,lw=1.3,ms=3+6*r)
    X=ax[2]; X.set_ylim(-.90,1.88); sektor(X,t)
    for g in (40,90,140):
        for r in (.34,.66,.98): z=r*np.exp(1j*np.radians(g)); pfeil(X,z*.9+.03j,.25j,BL,lw=1.3,ms=7)
    ax[1].texts[0].set_position((0,-.98)); ax[2].texts[0].set_position((0,-.98))
    X=ax[3]; ec=lambda g,r=1.: np.array([1.08*r*np.cos(np.radians(g)),-.42+.40*r*np.sin(np.radians(g))])
    X.add_patch(Ellipse((0,-.42),2.16,.80,fc="none",ec=GR,lw=.9,ls=(0,(3,2)),zorder=1)); w=[ec(g) for g in np.linspace(210,330,50)]; X.add_patch(Polygon([(0,-.42)]+[tuple(v) for v in w],fc=HE,ec=GR,lw=.9,zorder=0))
    X.plot([0,0],[-.42,1.34],color=GR,lw=.8,zorder=1); X.text(.12,1.30,"$x_4$",color=GR,fontsize=8,va="center"); pfeil(X,0+.42j,1.05j,BL,lw=2.2,ms=11)
    for g,n in ((270,"$x_1$"),(30,"$x_2$"),(150,"$x_3$")): p=ec(g,.80); X.plot(*p,"o",ms=4,color=GR,zorder=4); q=ec(g,1.0); X.text(q[0]*1.0+(.14 if g==30 else -.14 if g==150 else 0),q[1]+(.16 if g!=270 else -.17),n,color=GR,ha="center",va="center",fontsize=8)
    for a,b in ((288,372),(50,130),(170,252)): p,q=ec(a,.80),ec(b%360,.80); X.add_patch(FancyArrowPatch(tuple(p),tuple(q),connectionstyle="arc3,rad=.32",arrowstyle="-|>",mutation_scale=7,color=GR,lw=.9,zorder=3))
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"
    with plt.rc_context(STIL):
        for l in T: f=bild(l); f.savefig(os.path.join(ziel,f"427_lesarten_{l}.{end}"),dpi=200); plt.close(f)
