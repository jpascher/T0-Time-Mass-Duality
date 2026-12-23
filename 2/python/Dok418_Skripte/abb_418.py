#!/usr/bin/env python3
"""Abbildung zu Dok. 418 (De/En), Daten aus durchflug_418.json (geschrieben von durchflug_418.py).
418_durchflug: links das Linsenbild des Bullet Clusters nach dem Durchflug (Lauf A, dazu die sichtbare Materie, wo sie beobachtet ist), rechts die Masse im
Kreis von 150 kpc um die Mitte jedes Hofs, geteilt durch den Wert des ruhenden Hofs, gegen die Zeit seit dem Durchgang.
Aufruf: python3 abb_418.py [Zielordner] [Endung]. numpy, matplotlib."""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"durchflug_418.json"))); LA=D["laeufe"][0]; VL=LA["verlauf"]
T={"De":dict(kl="Linsenstärke $\\kappa$",ga="Galaxien",gs="Gas",x="Mio. Jahre nach dem Durchgang",y="Masse in 150 kpc, ruhend = 1",k="kleiner Haufen",g="großer Haufen",h="heute"),
   "En":dict(kl="Lens strength $\\kappa$",ga="galaxies",gs="gas",x="Myr after the passage",y="Mass within 150 kpc, at rest = 1",k="small cluster",g="large cluster",h="today")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"axes.labelsize":8,"xtick.labelsize":7,"ytick.labelsize":7,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42,"axes.linewidth":.7}
BL,OR,GR="#1f4e9c","#c8641b","#6B6B6B"
def bild(l):
    t=T[l]; ko=lambda v,_=None:f"{v:g}".replace(".",",") if l=="De" else f"{v:g}"
    fig,(a,b)=plt.subplots(1,2,figsize=(6.3,2.55),layout="constrained",gridspec_kw=dict(width_ratios=[1.6,1])); x,y,K,O=[np.array(D[k]) for k in("x","y","karte","O")]
    im=a.pcolormesh(x,y,K.T,cmap="Blues",vmin=0,vmax=1.,shading="gouraud",rasterized=True); a.contour(x,y,K.T,levels=[.15,.2,.25,.3,.4,.6,.9],colors="#1f3d73",linewidths=.6)
    a.plot(*O[[0,2]].T,"*",ms=9,color="#111111",mec="white",mew=.7); a.plot(*O[[1,3]].T,"o",ms=7,mfc="none",mec=OR,mew=1.6)
    for (xx,yy),s,c,dx,dy in((O[0],t["ga"],"#111111",0,-95),(O[1],t["gs"],"#a34f12",0,75),(O[2],t["ga"],"#111111",0,-90),(O[3],t["gs"],"#a34f12",-20,80)): a.text(xx+dx,yy+dy,s,color=c,fontsize=7.5,ha="center",va="center",bbox=dict(boxstyle="round,pad=.12",fc="white",ec="none",alpha=.75))
    a.set(xlabel="kpc",ylabel="kpc",xlim=(-300,1045),ylim=(-330,480),aspect="equal",xticks=[0,500,1000],yticks=[-200,0,200,400]); a.spines[["top","right"]].set_visible(True); c=fig.colorbar(im,ax=a,shrink=.85,ticks=[0,.25,.5,.75,1],extend="max"); c.set_label(t["kl"]); c.ax.yaxis.set_major_formatter(ko); c.outline.set_linewidth(.5)
    z,k,g=[np.array(VL[q]) for q in("t","klein","gross")]; b.plot([LA["seit"]]*2,[.9,1.8],color="#b5b5b5",lw=.9,zorder=0); b.axhline(1,color="#b5b5b5",lw=.7,zorder=0); b.plot(z,k,color=BL,lw=1.7,label=t["k"]); b.plot(z,g,color=OR,lw=1.7,ls=(0,(4,1.6)),label=t["g"]); b.legend(loc="upper left",fontsize=7,frameon=False,handlelength=2.1,labelspacing=.4,borderaxespad=0,bbox_to_anchor=(0,1.0))
    b.text(LA["seit"]+12,1.76,t["h"],color=GR,fontsize=7,ha="left",va="center")
    b.set_xlabel(t["x"],x=.42); b.set(ylabel=t["y"],xlim=(-255,490),ylim=(.9,2.05),xticks=[-200,0,200,400],yticks=[1,1.25,1.5,1.75,2]); b.yaxis.set_major_formatter(ko)
    for ax,s,dx in((a,"a",-.13),(b,"b",-.27)): ax.text(dx,1.02,s,transform=ax.transAxes,fontweight="bold",fontsize=10)
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"
    with plt.rc_context(STIL):
        for l in T: f=bild(l); f.savefig(os.path.join(ziel,f"418_durchflug_{l}.{end}"),dpi=300); plt.close(f)
