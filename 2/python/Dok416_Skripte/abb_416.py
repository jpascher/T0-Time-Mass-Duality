#!/usr/bin/env python3
"""Abbildung zu Dok. 416 (De/En). Daten: abb_416_daten.json, erzeugt mit sim_416.c und pruef_416_gleichgewicht.py:
v bei r = 4 (Einheiten G = M = a0 = 1) gegen die Zeit; je Galaxie log10 der sichtbaren Masse und Kraft je Masse in a_bg (M/L = 0,6).
Aufruf: python3 abb_416.py [Zielordner]; schreibt 416_gleichgewicht_De.pdf und 416_gleichgewicht_En.pdf. numpy, matplotlib."""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"abb_416_daten.json")))
T={"De":dict(x="Zeit in $t_0$",y="Umlaufgeschwindigkeit / Sollwert",viel="4-fache Menge",wenig="0,03-fache Menge",wachs="wachsende Galaxie",mit="mit Austausch:",o3="3-fache Menge, ohne Austausch",o03="0,3-fache Menge, ohne Austausch",
             mx="sichtbare Masse in Sonnenmassen",my="Kraft je Masse in $a_{\\mathrm{bg}}$",g="einzelne Galaxie",md="Median mit Fehler",xi="Wert aus $\\xi$",v3="Medium, das nur einfällt"),
   "En":dict(x="Time in $t_0$",y="Orbital velocity / target value",viel="4 times the amount",wenig="0.03 times the amount",wachs="growing galaxy",mit="with exchange:",o3="3 times the amount, no exchange",o03="0.3 times the amount, no exchange",
             mx="Visible mass in solar masses",my="Force per mass in $a_{\\mathrm{bg}}$",g="single galaxy",md="median with error",xi="value from $\\xi$",v3="medium that only falls in")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"axes.labelsize":8,"xtick.labelsize":7,"ytick.labelsize":7,"legend.fontsize":7,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42,"legend.frameon":False,"axes.linewidth":.7}
def bild(l):
    t=T[l]; fig,(a,b)=plt.subplots(1,2,figsize=(6.3,2.75),layout="constrained"); z=np.array(D["t"]); v=lambda k:np.array(D["v4"][k])/D["v4_soll"]
    a.axhline(1,color="#9a9a9a",lw=.8,zorder=0)
    for k,c,ls,n in(("4","#1f4e9c","-",t["viel"]),("0,03","#1f4e9c",(0,(4,1.6)),t["wenig"]),("wachsend","#c8641b",(0,(1.2,1.2)),t["wachs"])): a.plot(z,v(k),color=c,ls=ls,lw=1.5,label=n)
    for k,n,y in(("3 ohne",t["o3"],2.42),("0,3 ohne",t["o03"],.40)): a.plot(z,v(k),color="#6B6B6B",lw=1.1); a.text(99,y,n,ha="right",va="center",fontsize=7,color="#555555")
    a.legend(title=t["mit"],title_fontsize=7,loc="center right",bbox_to_anchor=(1.0,.60),alignment="left",handlelength=2.6,labelspacing=.3); a.set(xlabel=t["x"],ylabel=t["y"],xlim=(-2,102),ylim=(.25,2.6),yticks=[.5,1,1.5,2,2.5])
    M,F=np.array(D["galaxien"]).T; b.plot(10**M,F,"o",ms=2.8,mfc="#9db4d6",mec="none",label=t["g"],zorder=2)
    rg=np.random.default_rng(1); gr=np.quantile(M,np.linspace(0,1,7)); xs=[];ys=[];e=[]
    for i in range(6):
        j=(M>=gr[i])&(M<=gr[i+1]); q=[np.median(F[j][rg.integers(0,j.sum(),j.sum())]) for _ in range(1000)]; xs.append(10**np.median(M[j])); ys.append(np.median(F[j])); e.append(np.percentile(q,[16,84]))
    e=np.array(e).T; b.errorbar(xs,ys,yerr=[ys-e[0],e[1]-ys],fmt="D",ms=4,color="#1f4e9c",capsize=2,lw=1.1,label=t["md"],zorder=4)
    x=np.array([7.4,11.8]); b.axhline(1,color="#222222",lw=1,zorder=1,label=t["xi"]); b.plot(10**x,np.median(F)*10**((x-np.median(M))/3),color="#c8641b",ls=(0,(4,1.6)),lw=1.2,zorder=1,label=t["v3"])
    b.set(xscale="log",yscale="log",xlabel=t["mx"],ylabel=t["my"],xlim=(10**7.35,10**11.85),ylim=(.05,40),yticks=[.1,.3,1,3,10],yticklabels=["0,1","0,3","1","3","10"] if l=="De" else ["0.1","0.3","1","3","10"]); b.minorticks_off()
    b.legend(loc="upper left",ncols=2,columnspacing=1.,handlelength=2.2,labelspacing=.3,borderaxespad=0)
    for ax,k in((a,"a"),(b,"b")): ax.text(-.17,1.02,k,transform=ax.transAxes,fontweight="bold",fontsize=10)
    if l=="De": a.yaxis.set_major_formatter(lambda y,_:f"{y:.1f}".replace(".",","))
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."
    with plt.rc_context(STIL):
        for l in T: f=bild(l); f.savefig(os.path.join(ziel,f"416_gleichgewicht_{l}.pdf")); plt.close(f)
