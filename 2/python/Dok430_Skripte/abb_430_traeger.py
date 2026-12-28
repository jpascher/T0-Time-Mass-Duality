#!/usr/bin/env python3
"""Abbildung zu Dok. 430 (De/En). Links: die Glieder von (R* u'/c)^2 im Gleichgewicht (Dok. 419), durchgezogen mit Traeger in der Wirkung, gestrichelt ohne.
Rechts: der glatte Teil (beide Spiegelbilder und das Glied ohne Partner) als Dichte gelesen, in Einheiten der heutigen Bilanz: rho_s und rho_s + p_s/c^2 gegen z.
Aufruf: python3 abb_430_traeger.py [Zielordner] [Endung]"""
import os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
xm,r,ast=.288,8.2e-5,1.0335; c2=.5-2*xm-r
T={"De":dict(x="Masse $m/m^*$",y=r"Beitrag zu $(R^*u'/c)^2$",a="Materie und\nZyklusladung",b="Spiegelbild\nder Materie",c="Spiegelbild\ndes Lichts",g="Glied ohne Partner $g$",x2="Rotverschiebung $z$",y2="Anteil an der heutigen Bilanz",d="Dichte",e="Dichte plus Druck",t1="durchgezogen: folgt, gestrichelt: gesetzt",t2="die gestrichelten Glieder als ein Stoff"),
   "En":dict(x="mass $m/m^*$",y=r"contribution to $(R^*u'/c)^2$",a="matter and\ncycle charge",b="mirror image\nof matter",c="mirror image\nof light",g="term without a partner $g$",x2="redshift $z$",y2="share of today's balance",d="density",e="density plus pressure",t1="solid: follows, dashed: posited",t2="the dashed terms as one substance")}
STIL={"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","font.size":7.5,"pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False}
F3=("#1f4e9c","#c8641b","#2e8b6f","#8a3a78"); GR="#5f5f5f"
def bild(l):
    t=T[l]; fig,(A,B)=plt.subplots(1,2,figsize=(6.3,2.6),layout="constrained"); y=np.linspace(.3,1.5,300); k=lambda v:f"{v:g}".replace(".","," if l=="De" else ".")
    for f,c,s in ((xm/y,F3[0],"-"),(xm*y,F3[1],"--"),(.5*y*y,F3[2],"--"),(0*y+c2,F3[3],"--")): A.plot(y,f,color=c,ls=s,lw=1.7)
    A.axhline(0,color=GR,lw=.6); A.axvline(1,color=GR,lw=.6,ls=(0,(1,2))); A.set(xlim=(.3,1.5),ylim=(-.2,1.15),xlabel=t["x"],ylabel=t["y"]); A.set_title(t["t1"],fontsize=7.8,color=GR)
    A.text(.42,.8,t["a"],color=F3[0]); A.text(.32,.235,t["b"],color=F3[1],fontsize=7); A.text(1.03,.86,t["c"],color=F3[2]); A.text(.34,-.155,t["g"],color=F3[3])
    z=np.linspace(0,5,400); q=1/(ast*(1+z)); q0=1/ast; F0=(r/q0**2+xm/q0+c2+xm*q0+.5*q0**2)/q0**2; d=(c2/q**2+xm/q+.5)/F0; e=(2*c2/q**2+xm/q)/3/F0
    B.plot(z,d,color=F3[2],lw=1.7); B.plot(z,e,color=F3[3],lw=1.7); B.axhline(0,color=GR,lw=.6); B.set(xlim=(0,5),xlabel=t["x2"],ylabel=t["y2"],ylim=(-1.3,1)); B.set_title(t["t2"],fontsize=7.8,color=GR)
    B.text(2.2,.72,t["d"],color=F3[2]); B.text(.45,-.62,t["e"],color=F3[3])
    for X in (A,B): X.set_xticks(X.get_xticks()); X.set_yticks(X.get_yticks()); X.set_xticklabels([k(round(v,2)) for v in X.get_xticks()]); X.set_yticklabels([k(round(v,2)).replace("-","−") for v in X.get_yticks()])
    A.set(xlim=(.3,1.5),ylim=(-.2,1.15)); B.set(xlim=(0,5),ylim=(-1.3,1))
    return fig
if __name__=="__main__":
    ziel=sys.argv[1] if len(sys.argv)>1 else "."; end=sys.argv[2] if len(sys.argv)>2 else "pdf"
    with plt.rc_context(STIL):
        for l in T: f=bild(l); f.savefig(os.path.join(ziel,f"430_traeger_{l}.{end}"),dpi=200); plt.close(f)
