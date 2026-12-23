#!/usr/bin/env python3
"""Abbildungen zu Dok. 420 (De/En); Daten aus gas_420.json und galaxien_420.json.
420_gas: links Roentgenlicht des Gases und Masse im Bullet Cluster nach dem gerechneten Durchflug mit den beobachteten Orten des Gases, rechts die Temperatur laengs der Verbindungslinie.
420_galaxien: links Hof gegen Sterne, rechts gemessene durch gerechnete Beschleunigung nach drei Regeln.
Aufruf: python3 abb_420.py [Zielordner] [Endung] [Name]. numpy, matplotlib."""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__)); lade=lambda n:json.load(open(os.path.join(H,n)))
T={"De":dict(ga="Galaxien",gs="Gas, beobachtet",xa="kpc längs der Verbindungslinie",te="Temperatur in keV",st="Sterne in Sonnenmassen",ho="Hof in Sonnenmassen",al="alle Galaxien, gezählt",sb="sternbildende, gemessen",ku="Kurve durch die Punkte",r1="alle Galaxien",r2="mittlerer Anteil",r3="sternbildende",ve="gemessen/gerechnet",mb=["unter\n$3\\times10^8$","bis\n$3\\times10^{10}$","bis\n$10^{11}$","darüber"],sm="sichtbare Masse in Sonnenmassen",sf="Stoßfront",kg="Kugel",gr="großer\nHaufen",kl="kleiner\nHaufen"),
   "En":dict(ga="galaxies",gs="gas, observed",xa="kpc along the connecting line",te="Temperature in keV",st="Stars in solar masses",ho="Halo in solar masses",al="all galaxies, counted",sb="star-forming, measured",ku="curve through the points",r1="all galaxies",r2="average share",r3="star-forming",ve="measured/calculated",mb=["below\n$3\\times10^8$","up to\n$3\\times10^{10}$","up to\n$10^{11}$","above"],sm="visible mass in solar masses",sf="shock front",kg="bullet",gr="large\ncluster",kl="small\ncluster")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"axes.labelsize":8,"xtick.labelsize":7,"ytick.labelsize":7,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42,"axes.linewidth":.7}
BL,OR,GR,GN="#1f4e9c","#c8641b","#6B6B6B","#2f7d4f"
def buchstaben(p): [ax.text(dx,1.02,s,transform=ax.transAxes,fontweight="bold",fontsize=10) for ax,s,dx in p]
def gas(l):
    t=T[l]; D=lade("gas_420.json"); G=D["G1"]; B=D["beobachtet"]; fig,(a,b)=plt.subplots(1,2,figsize=(6.3,2.6),layout="constrained",gridspec_kw=dict(width_ratios=[1.45,1])); L=np.array(G["karte_gas"]); K=np.array(G["karte_masse"]); x=-1495+20*np.arange(L.shape[0])+900; y=-1495+20*np.arange(L.shape[1])+800
    a.pcolormesh(x,y,L.T,cmap="Oranges",vmin=-2.6,vmax=0,shading="gouraud",rasterized=True); a.contour(x,y,K.T,levels=[.1,.15,.2,.3,.4,.6,.9],colors="#1f3d73",linewidths=.7); d=G["abstand"]; a.plot([0,d],[0,0],"*",ms=9,color="#111111",mec="white",mew=.7,label=t["ga"]); a.plot([B["gas_gross"][0],d+B["gas_klein"][0]],[B["gas_gross"][1],B["gas_klein"][1]],"o",ms=7,mfc="none",mec="#111111",mew=1.3,label=t["gs"]); a.set(xlabel="kpc",ylabel="kpc",xlim=(-450,1300),ylim=(-550,550),aspect="equal",xticks=[0,500,1000],yticks=[-400,0,400]); a.spines[["top","right"]].set_visible(True); a.legend(loc="lower left",fontsize=7,labelspacing=.35,borderpad=.3,framealpha=.85,edgecolor="none",handletextpad=.4)
    s=np.array([q for q in G["schnitt"] if q[1]>5]); b.plot(s[:,0],s[:,3],color=OR,lw=1.6); o=np.max(s[:,3]); k,f=G["kugel"],G["stoss"]["ort"]; w=lambda q:float(np.interp(q,s[:,0],s[:,3])); [b.axvline(q,color="#c9c9c9",lw=.8,zorder=0) for q in(0,d)]; b.text(-25,1.19*o,t["gr"],ha="right",va="top",fontsize=7,color=GR,linespacing=1.1); b.text(d+25,1.19*o,t["kl"],ha="left",va="top",fontsize=7,color=GR,linespacing=1.1)
    b.annotate(t["kg"],(k,w(k)),xytext=(k-120,.6),ha="right",va="bottom",arrowprops=dict(arrowstyle="-",color=GR,lw=.7,shrinkB=2)); j=int(np.argmax(np.where(s[:,0]>k,s[:,3],0))); b.annotate(t["sf"],(s[j,0],s[j,3]),xytext=(560,1.06*o),ha="right",va="center",arrowprops=dict(arrowstyle="-",color=GR,lw=.7,shrinkB=3)); b.set(xlabel=t["xa"],ylabel=t["te"],xlim=(-450,1060),ylim=(0,1.2*o),xticks=[0,500,1000]); buchstaben([(a,"a",-.12),(b,"b",-.2)]); return fig
def galaxien(l):
    t=T[l]; G=lade("galaxien_420.json"); fig,(a,b)=plt.subplots(1,2,figsize=(6.3,2.65),layout="constrained"); A=G["alle Galaxien"]; x=np.array([float(k) for k in A]); a.plot(10**x,10**np.array(list(A.values())),color=OR,lw=1.5,ls=(0,(4,1.6)),label=t["al"]); R=G["regeln"]["Begleiter"]; xx=np.linspace(8,11.7,50); a.plot(10**xx,10**(R["a"]+R["b"]*(xx-10.5)),color=BL,lw=1.5,label=t["ku"])
    p=np.array(G["begleiter"]); y=10**np.array(R["hof200c"]); a.errorbar(10**p[:,0],y,yerr=[y*(1-10**-p[:,3]),y*(10**p[:,2]-1)],fmt="o",ms=4,color=BL,mec="white",mew=.5,lw=.9,label=t["sb"],zorder=3); a.set(xscale="log",yscale="log",xlabel=t["st"],ylabel=t["ho"],xlim=(1e8,5e11),ylim=(1e10,3e14)); a.legend(loc="upper left",frameon=False,fontsize=7,handlelength=2.3,labelspacing=.35,borderaxespad=0)
    for j,(k,c,mk,n) in enumerate(((G["vergleich"]["Zahl der Sterne"],OR,"^",t["r1"]),(G["vergleich"]["mittlerer Anteil"],GN,"s",t["r2"]),(R["kurven"],BL,"o",t["r3"]))):
        q=np.array(k[1:]); xp=np.arange(4)+(j-1)*.22; b.errorbar(xp,q[:,0],yerr=[q[:,0]*(1-10**-q[:,1]),q[:,0]*(10**q[:,1]-1)],fmt=mk,ms=4.6,color=c,lw=1.,label=n)
    b.axhline(1,color="#b5b5b5",lw=.8,zorder=0); b.set(xticks=range(4),xticklabels=t["mb"],xlabel=t["sm"],ylabel=t["ve"],ylim=(.25,2.9),yticks=[.5,1,1.5,2,2.5]); b.legend(loc="upper right",frameon=False,fontsize=7,labelspacing=.35,borderaxespad=0); b.yaxis.set_major_formatter(lambda v,_:f"{v:g}".replace(".",",") if l=="De" else f"{v:g}"); buchstaben([(a,"a",-.2),(b,"b",-.17)]); return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"; was=[gas,galaxien] if len(sys.argv)<4 else [globals()[sys.argv[3]]]
    with plt.rc_context(STIL):
        for f in was:
            for l in T: g=f(l); g.savefig(os.path.join(ziel,f"420_{f.__name__}_{l}.{end}"),dpi=300); plt.close(g)
