#!/usr/bin/env python3
"""Abbildungen zu Dok. 417 (De/En), Daten aus abb_417_daten.json (geschrieben von pruef_417_ladung.py --schreiben).
417_paare_gipfel: links die vier Glieder des Verlaufs gegen die Masse (Koeffizienten des Verlaufs im Gleichgewicht), rechts
die Hintergrundstrahlung: derselbe Verlauf, einmal zieht nur die gewoehnliche Materie, einmal auch die Zyklusladung; Punkte: gemessene Gipfel und Taeler
(Planck 2018 I, Tab. 5). 417_bullet: berechnetes Linsenbild des Bullet Clusters mit sichtbarer Materie und Ladung um die Galaxien.
Aufruf: python3 abb_417.py [Zielordner]. numpy, matplotlib."""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"abb_417_daten.json"))); Om,k1,g,Or,Lk=D["koeff"]
TAL=[(416.3,1713,20),(675.5,1799,14),(1001.1,1049,9)]
T={"De":dict(x="Masse $m/m_0$",y="Beitrag zu $(u')^2$ in $H_0^2$",m="Materie",mm="ihr Spie-\ngelbild",l="Licht",lm="sein Spiegelbild:\nAbschluss",h="heute",c="Hintergrundstrahlung",x2="Winkelmaß $\\ell$",y2="Schwankung $D_\\ell$ in $\\mu$K$^2$",n="nur gewöhnliche Materie zieht",q="auch die Zyklusladung zieht",p="gemessen",kx="kpc",kl="Linsenstärke $\\kappa$",ga="Galaxien",gs="Gas"),
   "En":dict(x="Mass $m/m_0$",y="Contribution to $(u')^2$ in $H_0^2$",m="matter",mm="its mirror\nimage",l="light",lm="its mirror image:\nclosure",h="today",c="background radiation",x2="Multipole $\\ell$",y2="Fluctuation $D_\\ell$ in $\\mu$K$^2$",n="only ordinary matter attracts",q="the cycle charge attracts too",p="measured",kx="kpc",kl="Lens strength $\\kappa$",ga="galaxies",gs="gas")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"axes.labelsize":8,"xtick.labelsize":7,"ytick.labelsize":7,"legend.fontsize":7,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42,"legend.frameon":False,"axes.linewidth":.7}
BL,OR,GR="#1f4e9c","#c8641b","#6B6B6B"
def paare(l):
    t=T[l]; fig,(a,b)=plt.subplots(1,2,figsize=(6.3,2.95),layout="constrained"); x=np.geomspace(2e-4,30,300); ko=lambda v,_:f"{v:g}".replace(".",",") if l=="De" else f"{v:g}"
    for y,c,s in((Om/x,BL,"-"),(k1*x,BL,(0,(4,1.6))),(Or/x**2,OR,"-"),(Lk*x**2,OR,(0,(4,1.6)))): a.plot(x,y,color=c,ls=s,lw=1.6)
    for xx,s,yy in((1,t["h"],2.2e3),(1/1091,t["c"],2.2e3)): a.axvline(xx,color="#b5b5b5",lw=.8,zorder=0); a.text(xx*1.18,yy,s,color=GR,fontsize=7,ha="left",va="center")
    for xx,yy,c in((np.sqrt(Om/k1),np.sqrt(Om*k1),BL),((Or/Lk)**.25,np.sqrt(Or*Lk),OR)): a.plot(xx,yy,"o",ms=4.5,color=c,mec="white",mew=.7,zorder=5)
    for xx,yy,s,c,ha in((.0105,75,t["m"],BL,"left"),(3.7,.36,t["mm"],BL,"left"),(1.35e-3,2.6,t["l"],"#a34f12","left"),(.33,3.6e-3,t["lm"],"#a34f12","left")): a.text(xx,yy,s,color=c,fontsize=7.5,ha=ha,va="center",linespacing=1.15)
    a.set(xscale="log",yscale="log",xlabel=t["x"],ylabel=t["y"],xlim=(2e-4,30),ylim=(8e-4,5e3),xticks=[1e-3,1e-2,.1,1,10],yticks=[1e-2,1,1e2]); a.xaxis.set_major_formatter(ko); a.yaxis.set_major_formatter(ko); a.minorticks_off()
    L=np.array(D["l"]); K=list(D["D"]); N,M=[np.array(D["D"][k]) for k in(K[1],K[2])]; i=L>=30
    b.plot(L[i],N[i],color=OR,lw=1.4,ls=(0,(4,1.6)),label=t["n"]); b.plot(L[i],M[i],color="#222222",lw=1.5,label=t["q"]); P=np.array(D["mess"]+[list(q) for q in TAL]); b.plot(P[:,0],P[:,1],"D",ms=4,color=BL,mec="white",mew=.5,zorder=5,label=t["p"])
    b.legend(loc="upper right",handlelength=2.4,labelspacing=.45,borderaxespad=.2)
    b.set(xlabel=t["x2"],ylabel=t["y2"],xlim=(0,1500),ylim=(0,17500),xticks=[0,500,1000,1500],yticks=[0,5000,10000,15000]); b.yaxis.set_major_formatter(lambda v,_:"0" if v==0 else f"{v/1000:g}k")
    for ax,s in((a,"a"),(b,"b")): ax.text(-.17,1.02,s,transform=ax.transAxes,fontweight="bold",fontsize=10)
    return fig
def bullet(l):
    t=T[l]; fig,a=plt.subplots(figsize=(4.3,2.75),layout="constrained"); x,y,K,O=[np.array(D[k]) for k in("x","y","karte","O")]
    im=a.pcolormesh(x,y,K.T,cmap="Blues",vmin=0,vmax=1.,shading="gouraud",rasterized=True); a.contour(x,y,K.T,levels=[.15,.2,.25,.3,.4,.6,.9],colors="#1f3d73",linewidths=.6)
    a.plot(*O[[0,2]].T,"*",ms=9,color="#111111",mec="white",mew=.7); a.plot(*O[[1,3]].T,"o",ms=7,mfc="none",mec=OR,mew=1.6)
    for (xx,yy),s,c,dx,dy in((O[0],t["ga"],"#111111",0,-95),(O[1],t["gs"],"#a34f12",0,70),(O[2],t["ga"],"#111111",0,-80),(O[3],t["gs"],"#a34f12",-20,70)): a.text(xx+dx,yy+dy,s,color=c,fontsize=7.5,ha="center",va="center",bbox=dict(boxstyle="round,pad=.12",fc="white",ec="none",alpha=.75))
    a.set(xlabel=t["kx"],ylabel=t["kx"],xlim=(-300,1050),ylim=(-330,480),aspect="equal",xticks=[0,500,1000],yticks=[-200,0,200,400]); a.spines[["top","right"]].set_visible(True); c=fig.colorbar(im,ax=a,shrink=.85,ticks=[0,.25,.5,.75,1],extend="max"); c.set_label(t["kl"]); c.ax.yaxis.set_major_formatter(lambda v,_:f"{v:g}".replace(".",",") if l=="De" else f"{v:g}"); c.outline.set_linewidth(.5)
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."
    with plt.rc_context(STIL):
        for l in T:
            for n,f in(("417_paare_gipfel",paare(l)),("417_bullet",bullet(l))): f.savefig(os.path.join(ziel,f"{n}_{l}.pdf"),dpi=300); plt.close(f)
