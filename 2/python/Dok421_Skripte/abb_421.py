#!/usr/bin/env python3
"""Abbildungen zu Dok. 421 (De/En).
421_luecke: kleinste Energie in einem geschlossenen Raum mit dem Halbmesser R, fuer Licht und fuer reines Gluonfeld.
Licht: hbar c/R. Gluonen: Wurzel aus (1,4 hbar c/R)^2 + m^2 mit der Luecke m = 1,70 GeV aus pruef_421_massenluecke.py; der Uebergang ist schematisch.
Eigener Torus des Gluonsystems: Halbmesser hbar/(m c) = 0,12 fm (Dok. 182). Durchgezogen bis zu einem Umfang von 2 fm, so weit reichen die
Gitterrechnungen; gestrichelt ist, was erwartet, aber nicht bewiesen ist.
421_pfeile: erste Stufe eines Rings aus Pfeilen gegen die Zahl der Plaetze, Werte aus pfeile_421.txt (gerechnet mit pfeile_421.c).
Aufruf: python3 abb_421.py [Zielordner] [Endung]. numpy, matplotlib."""
import os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HC, M, RS, LG = 1.973269804e8, 1.704e9, 1.3844e41, 2/(2*np.pi)     # eV fm; eV; Abschlusslaenge in fm; Halbmesser zum Umfang 2 fm
RG = HC/M                                                          # eigener Torus des leichtesten Gluonzustands in fm
T={"De":dict(x="Halbmesser $R$ des geschlossenen Raums in fm",y="kleinste Energie in eV",li="Licht: $\\hbar c/R$",gl="Gluonen: 1,7 GeV",er="erwartet, nicht bewiesen",
             et="eigener Torus\ndes Gluonsystems:\n0,12 fm",ra="unser\nRaum: $R^*$",go="42 Größenordnungen zwischen beiden"),
   "En":dict(x="Radius $R$ of the closed space in fm",y="lowest energy in eV",li="Light: $\\hbar c/R$",gl="Gluons: 1.7 GeV",er="expected, not proven",
             et="the gluon system's\nown torus:\n0.12 fm",ra="our\nspace: $R^*$",go="42 orders of magnitude between them")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"axes.labelsize":8,"xtick.labelsize":7,"ytick.labelsize":7,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42,"axes.linewidth":.7}
BL,OR,GR="#1f4e9c","#c8641b","#5f5f5f"
def luecke(l):
    t=T[l]; fig,ax=plt.subplots(figsize=(6.3,2.6),layout="constrained")
    r=np.logspace(-3,np.log10(RS),600); ax.plot(r,HC/r,color=BL,lw=1.8,solid_capstyle="butt")
    g=lambda s: np.sqrt((2**.5*HC/s)**2+M**2); a=np.logspace(-3,np.log10(LG),200); b=np.logspace(np.log10(LG),np.log10(RS),300)
    ax.plot(a,g(a),color=OR,lw=2.2,solid_capstyle="butt"); ax.plot(b,g(b),color=OR,lw=1.6,ls=(0,(4,2)))
    ax.set(xscale="log",yscale="log",xlim=(1e-3,1e49),ylim=(1e-38,1e17),xlabel=t["x"],ylabel=t["y"],xticks=[1,1e10,1e20,1e30,1e40],yticks=[1e-30,1e-20,1e-10,1,1e10]); ax.minorticks_off()
    ax.text(1e7,6e11,t["gl"],color=OR,ha="left",va="bottom",fontsize=8); ax.text(1e20,2e7,t["er"],color=GR,ha="left",va="top")
    ax.text(3e18,1e-8,t["li"],color=BL,ha="left",va="bottom",fontsize=8)
    unten=HC/RS                                                    # Hoehe des Pfeils: die Energie des Lichts bei R*
    ax.plot([RG,RG],[g(RG),unten],color=OR,lw=.9,ls=(0,(1,2)))
    ax.annotate("",(RS/20,unten),xytext=(RG,unten),arrowprops=dict(arrowstyle="<->",color=GR,lw=.8,shrinkA=0,shrinkB=0))
    ax.text(np.sqrt(RG*RS)/1e3,unten*30,t["go"],color=GR,ha="center",va="bottom")
    ax.plot([RG],[g(RG)],"o",ms=4.5,color=OR); ax.plot([RS],[unten],"o",ms=4.5,color=BL)
    ax.text(RG*8,1e-7,t["et"],color=OR,ha="left",va="top",linespacing=1.15); ax.text(RS*8,unten,t["ra"],color=BL,ha="left",va="center",linespacing=1.15)
    return fig
TP={"De":dict(x="Zahl der Plätze im Ring",y="Höhe der ersten Stufe",a="halbiert sich mit\njeder Verdopplung",b="bleibt stehen",fa="Pfeile in der Ebene:\nDrehungen vertauschen,\nwie beim Licht",
              fb="Pfeile im Raum:\nDrehungen vertauschen nicht,\nwie bei den Farben"),
    "En":dict(x="number of sites in the ring",y="height of the first step",a="halves with\nevery doubling",b="stays where it is",fa="arrows in a plane:\nrotations commute,\nas for light",
              fb="arrows in space:\nrotations do not commute,\nas for the colours")}
def pfeile(l):
    t=TP[l]; W={2:[],3:[]}
    for z in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"pfeile_421.txt"),encoding="utf-8"):
        if z[0]!="#" and z.strip(): a=z.split(); W[int(a[0])].append((float(a[2]),float(a[4])))
    fig,ax=plt.subplots(figsize=(6.3,2.7),layout="constrained")
    a,b=(np.array([w for w in sorted(W[n]) if w[0]>=4]) for n in (2,3))
    ax.plot(a[:,0],a[:,1],color=BL,lw=1.6,marker="o",ms=4.5); ax.plot(b[:,0],b[:,1],color=OR,lw=1.6,marker="o",ms=4.5)
    x=[4,8,16,32,64,128,256,512]; x=[v for v in x if v<=max(a[-1,0],b[-1,0])]
    ax.set(xscale="log",yscale="log",xlim=(3.4,1900),ylim=(6e-4,.4),xlabel=t["x"],ylabel=t["y"],xticks=x,yticks=[.001,.01,.1]); ax.set_xticklabels([str(v) for v in x]); ax.set_yticklabels(["0,001","0,01","0,1"] if l=="De" else ["0.001","0.01","0.1"]); ax.minorticks_off()
    for k,c,h,f in ((b,OR,t["b"],t["fb"]),(a,BL,t["a"],t["fa"])):
        ax.annotate(h,k[-1],xytext=(10,0),textcoords="offset points",color=c,ha="left",va="center",fontsize=8,linespacing=1.15)
    ax.text(40,.3,t["fb"],color=OR,ha="left",va="top",linespacing=1.2); ax.text(4,.0068,t["fa"],color=BL,ha="left",va="top",linespacing=1.2)
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"
    with plt.rc_context(STIL):
        for l in T:
            for n,b in (("luecke",luecke),("pfeile",pfeile)): f=b(l); f.savefig(os.path.join(ziel,f"421_{n}_{l}.{end}"),dpi=300); plt.close(f)
