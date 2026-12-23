#!/usr/bin/env python3
"""Abbildungen zu Dok. 419 (De/En); Daten aus anpassung_419.json, ../Dok417_Skripte/anpassung_417.json und winkel_419.json.
419_gleichgewicht: links die Beitraege zum Massenlauf nach Gl. (3), rechts chi^2 aller Messungen gegen die Anzahl der freien Zahlen.
419_winkel: links die Staerke der Flecken auf den groessten Winkeln, rechts die beste Lage des geschlossenen Raums am Himmel gegen kuenstliche Himmel.
Aufruf: python3 abb_419.py [Zielordner] [Endung] [Name]. numpy, matplotlib."""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__)); lade=lambda n:json.load(open(os.path.join(H,n)))
T={"De":dict(l="Winkelstufe $\\ell$",d="$D_\\ell$ in $\\mu$K$^2$",m="gemessen",L="Λ-Modell",u="Raum unendlich",g="Raum geschlossen",x="beste Lage: Logarithmus der Wahrscheinlichkeit",n="Anteil der künstlichen Himmel",h="Himmel",
     y="Masse $y=m/m^*$",up="$(u')^2$ in $(c/R^*)^2$",su="Summe",ma="Materie und\nihr Spiegelbild",li="Licht und\nAbschluss",he="heute",gl="Gleichgewicht",fz="freie Zahlen",c2="$\\chi^2$ aller Messungen",w="$w_0$, $w_a$ frei",fr="nichts vorgegeben",d3="Halbzyklus,\n$H$ und $\\Lambda$\nheute",d2="Halbzyklus\nin seiner Epoche"),
   "En":dict(l="Angular step $\\ell$",d="$D_\\ell$ in $\\mu$K$^2$",m="measured",L="Λ model",u="space infinite",g="space closed",x="best orientation: logarithm of the probability",n="Share of artificial skies",h="sky",
     y="Mass $y=m/m^*$",up="$(u')^2$ in $(c/R^*)^2$",su="sum",ma="matter and\nits mirror image",li="light and\nclosure",he="today",gl="equilibrium",fz="Free numbers",c2="$\\chi^2$ of all measurements",w="$w_0$, $w_a$ free",fr="nothing given",d3="half cycle,\n$H$ and $\\Lambda$\ntoday",d2="half cycle\nin its epoch")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"axes.labelsize":8,"xtick.labelsize":7,"ytick.labelsize":7,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42,"axes.linewidth":.7}
BL,OR,GR="#1f4e9c","#c8641b","#6B6B6B"
def buchstaben(p): [ax.text(dx,1.02,s,transform=ax.transAxes,fontweight="bold",fontsize=10) for ax,s,dx in p]
def gleichgewicht(l):
    t=T[l]; B=lade("anpassung_419.json"); C=lade(os.path.join("..","Dok417_Skripte","anpassung_417.json")); w=B["Gleichgewicht"]["werte"]; x=w["materie"][0]; ys=1/w["a_epoche"][0]; r=4.15e-5/.6682**2*ys**4; fig,(a,b)=plt.subplots(1,2,figsize=(6.3,2.7),layout="constrained")
    y=np.linspace(.1,1.6,400); M=x*(1-y)**2/y; A=(1+y*y)/2; S=M+A+r*(1-y*y)/y**2; a.plot(y,S,color="#111111",lw=1.7); a.plot(y,M,color=BL,lw=1.6); a.plot(y,A,color=OR,lw=1.5,ls=(0,(4,1.6))); f=lambda q:x*(1-q)**2/q+(1+q*q)/2; a.plot([ys],[f(ys)],"o",ms=5,color="#111111",mec="white",mew=.7,zorder=4); a.axvline(1,color="#b5b5b5",lw=.8,zorder=0)
    a.annotate(t["he"],(ys,f(ys)),xytext=(.8,1.42),ha="center",arrowprops=dict(arrowstyle="-",color=GR,lw=.7,shrinkB=3)); a.text(.215,1.78,t["su"],color="#111111"); a.text(.49,.18,t["ma"],color=BL,ha="left",va="bottom",linespacing=1.15); a.text(1.2,.98,t["li"],color="#a04c10",ha="left",va="top",linespacing=1.15); a.text(1.02,2.4,"$m=m^*$",color=GR,ha="left",va="center"); a.set(xlabel=t["y"],ylabel=t["up"],xlim=(.1,1.6),ylim=(0,2.6),xticks=[.25,.5,.75,1,1.25,1.5],yticks=[0,.5,1,1.5,2,2.5])
    P=[(5,44.3,t["L"],(7,0),"left","center",GR,"s"),(7,35.4,t["w"],(-7,0),"right","center",GR,"D"),(7,sum(B["nichts vorgegeben"]["chi"]),t["fr"],(6,-7),"right","top",OR,"^"),(5,sum(B["R* fest, Halbzyklus mit Defekt"]["chi"]),t["d2"],(7,0),"left","center",OR,"^"),(4,44.9,t["d3"],(-4,6),"left","bottom",OR,"^"),(5,sum(B["Gleichgewicht"]["chi"]),t["gl"],(8,0),"left","center",BL,"o")]
    for n,c,s,o,ha,va,f_,mk in P: b.plot([n],[c],mk,ms=7 if mk=="o" else 5.5,color=f_,mec="white",mew=.6,zorder=3); b.annotate(s,(n,c),xytext=o,textcoords="offset points",ha=ha,va=va,color={GR:"#555555",OR:"#a04c10",BL:BL}[f_],fontweight="bold" if mk=="o" else "normal",linespacing=1.15)
    b.set(xlabel=t["fz"],ylabel=t["c2"],xlim=(3.6,7.4),ylim=(30,49),xticks=[4,5,6,7],yticks=[30,35,40,45]); nk=lambda v,_:f"{v:g}".replace(".",",") if l=="De" else f"{v:g}"; a.xaxis.set_major_formatter(nk); a.yaxis.set_major_formatter(nk); buchstaben([(a,"a",-.17),(b,"b",-.16)]); return fig
def winkel(l):
    t=T[l]; W=lade("winkel_419.json"); S,Q=W["spektrum"],W["suche"]; fig,(a,b)=plt.subplots(1,2,figsize=(6.3,2.6),layout="constrained"); el=np.arange(2,16); n=len(el)
    a.errorbar(el,S["gemessen"][:n],yerr=np.array(S["fehler"]).T,fmt="o",ms=3.6,color="#111111",lw=.8,label=t["m"],zorder=3); a.plot(el,S["Lambda"][:n],color=GR,lw=1.3,ls=(0,(1,1.3)),label=t["L"]); a.plot(el,S["unendlich"][:n],color=OR,lw=1.5,ls=(0,(4,1.6)),label=t["u"]); a.plot(el,S["wuerfel"][:n],"s-",ms=2.8,color=BL,lw=1.5,label=t["g"]); a.set(xlabel=t["l"],ylabel=t["d"],xlim=(1.4,15.6),ylim=(0,2700),xticks=[2,4,6,8,10,12,14]); a.legend(loc="upper right",frameon=False,fontsize=7,handlelength=2.3,labelspacing=.35,borderaxespad=0)
    e=np.arange(0,31,2.); w=lambda v:np.ones(len(v))/len(v); u,g=Q["unendlich"]["l40n"],Q["geschlossen"]["l40n"]; b.hist(u,e,weights=w(u),histtype="stepfilled",color="#f1c7a6",ec=OR,lw=1.2,label=t["u"]); b.hist(g,e,weights=w(g),histtype="step",color=BL,lw=1.6,hatch="////",label=t["g"]); x=Q["Karte"]["l40n"][0]; b.plot([x,x],[0,.292],color="#111111",lw=1.4); b.text(x-.5,.283,t["h"],fontsize=7.5,va="center",ha="right"); b.set(xlabel=t["x"],ylabel=t["n"],xlim=(0,30),ylim=(0,.33),xticks=[0,10,20,30],yticks=[0,.1,.2,.3]); b.legend(loc="upper right",frameon=False,fontsize=7,labelspacing=.35,borderaxespad=0)
    b.yaxis.set_major_formatter(lambda v,_:f"{100*v:.0f} %"); buchstaben([(a,"a",-.2),(b,"b",-.2)]); return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"; was=[gleichgewicht,winkel] if len(sys.argv)<4 else [globals()[sys.argv[3]]]
    with plt.rc_context(STIL):
        for f in was:
            for l in T: g=f(l); g.savefig(os.path.join(ziel,f"419_{f.__name__}_{l}.{end}"),dpi=300); plt.close(g)
