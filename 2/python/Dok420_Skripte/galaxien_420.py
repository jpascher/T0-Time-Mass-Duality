#!/usr/bin/env python3
"""Rechenwerk zu Dok. 420, Teil 2: eine Regel fuer alle Scheibengalaxien. Dok. 417 brauchte zwei: leichte Galaxien nach der Zahl der Sterne (Zaehlung aller
Galaxien), schwere nach dem mittleren Anteil. Hier steht an ihrer Stelle die Masse, die um sternbildende Galaxien gemessen ist: aus schwachen Linsen und aus der
Bewegung der Begleiter (Zhang et al. 2022, arXiv:2112.04777, Tab. 1; zum Vergleich Mandelbaum et al. 2016, arXiv:1509.06762, Tab. B1, blaue Galaxien).
Diese Messung weiss nichts von Drehkurven. Durch die Messpunkte geht eine Gerade in log-log, Hof = 10^a (Sterne/10^10,5)^b; an den Drehkurven wird nichts angepasst.
Aufruf: python3 galaxien_420.py, schreibt galaxien_420.json (unter einer Minute)."""
import sys, os, math, json
import numpy as np
from scipy.optimize import least_squares, brentq
HIER=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HIER,"..","Dok417_Skripte"))
import rechenwerk_417 as W
# log10 Sternmasse, log10 Masse des Hofs (200-fache mittlere Dichte), Fehler nach oben und unten
BEGLEITER=[(9.14,11.27,.37,.32),(9.64,11.13,.11,.11),(10.13,11.56,.06,.07),(10.61,11.89,.04,.04),(11.03,12.01,.05,.04),(11.43,12.47,.35,.25)]      # Bewegung der Begleiter, an Linsen geeicht
LINSEN=[(9.14,10.99,.43,.51),(9.64,11.44,.31,.35),(10.13,11.57,.11,.14),(10.61,11.92,.06,.07),(11.03,12.03,.08,.09),(11.43,12.45,.22,.35)]
BLAU=[(q[0],q[1]-math.log10(.673),q[2],q[3]) for q in[(10.29,11.80,.16,.20),(10.63,11.73,.13,.17),(10.94,12.15,.08,.10),(11.18,12.61,.10,.11),(11.35,12.69,.19,.25)]]      # Sternmassen MPA/JHU; Hof in Sonnenmassen
def m200c(M200m,om=.307):                                # auf die 200-fache kritische Dichte umrechnen, Profil NFW; Ergebnis ln(Masse)
    def f(Mc): c=float(W.c200(Mc)); x=brentq(lambda y:W.mu(y)/W.mu(c)*(c/y)**3-om,c,20*c); return Mc*W.mu(x)/W.mu(c)
    return brentq(lambda l:math.log(f(math.exp(l))/M200m),math.log(M200m/3),math.log(M200m))
def gerade(D):                                           # a, b, Fehler, chi^2 und die umgerechneten Hofmassen (log10)
    x=np.array([q[0] for q in D]); y=np.array([m200c(10**q[1])/math.log(10) for q in D]); eo=np.array([q[2] for q in D]); eu=np.array([q[3] for q in D])
    r=lambda p:(lambda d:np.where(d>0,d/eo,d/eu))(p[0]+p[1]*(x-10.5)-y); f=least_squares(r,[11.7,.5]); return *map(float,f.x),np.sqrt(np.diag(np.linalg.inv(f.jac.T@f.jac))).tolist(),float(2*f.cost),y.tolist()
def kurven(H):                                           # je Messpunkt: gemessene Beschleunigung, gerechnete mit dem Hof H(Sterne), nur sichtbare Materie, sichtbare Masse der Galaxie
    o=[]
    for q in json.load(open(os.path.join(HIER,"..","Dok416_Skripte","sparc_153.json"))).values():
        R,Vo,eV,Vg,Vd,Vb,Sd=np.array(q['d']).T; VN=Vg*abs(Vg)+.6*Vd**2+.84*Vb**2; i=len(R)-1; Ms=max((.6*Vd[i]**2+.84*Vb[i]**2)*R[i]/W.Gk,1e5); Mb=max(VN[i],1e-9)*R[i]/W.Gk; Mh=H(Ms)
        o+=[(v*v/r,n/r+W.Gk*float(W.ladung(Mh,r))/r**2,n/r,Mb) for r,v,e,n in zip(R,Vo,eV,VN) if e/v<.1 and n>0]
    return np.array(o).T
def gruppen(Mb): return [slice(None),Mb<3e8,(Mb>=3e8)&(Mb<3e10),(Mb>=3e10)&(Mb<1e11),Mb>=1e11]
def treffer(o,p,Mb): return [(float(10**np.mean(np.log10(o[i]/p[i]))),float(np.std(np.log10(o[i]/p[i])))) for i in gruppen(Mb)]      # gemessen durch gerechnet, Streuung in dex: alle, dann vier Klassen
def a0(g,gN,ein):                                        # Gesetz der zwei Seiten an Beschleunigungen g angepasst: a0 in m/s^2, Streuung in dex
    d=lambda l:np.log10(g/np.sqrt(gN**2+10**l*gN)); l=brentq(lambda l:d(l).mean(),1.,6.); return float(10**l*ein),float(d(l).std())
if __name__=="__main__":
    aus=dict(begleiter=BEGLEITER,linsen=LINSEN,blau=BLAU,regeln={}); Z=W.sparc()[0]; ein=1e6/3.0857e19      # (km/s)^2/kpc -> m/s^2
    for name,D in(('Begleiter',BEGLEITER),('Linsen',LINSEN),('alle',BEGLEITER+LINSEN+BLAU)):
        a,b,e,chi,y=gerade(D); H=lambda Ms:10**(a+b*(math.log10(Ms)-10.5)); o=kurven(H); Mb=o[3]
        aus['regeln'][name]=dict(a=a,b=b,fehler=e,chi2=chi,punkte=len(D),hof200c=y,kurven=treffer(o[0],o[1],Mb),a0=a0(o[1],o[2],ein),ausbeute={str(l):10**l/(W.ob/W.Om*H(10**l)) for l in(9.,10.,11.)})
        if name=='Begleiter':
            aus['vergleich']={'Gesetz':treffer(o[0],np.sqrt(Z[1]**2+W.A0*Z[1]),Mb),'Zahl der Sterne':treffer(o[0],Z[2],Mb),'mittlerer Anteil':treffer(o[0],Z[3],Mb)}; aus['punkte']=[int(len(Mb))]+[int(i.sum()) for i in gruppen(Mb)[1:]]
            aus['a0 gemessen']=a0(o[0],o[2],ein); aus['alle Galaxien']={str(l):math.log10(W.Mhof(10**l)) for l in np.arange(8,11.7,.1).round(1)}
        print(name,{k:v for k,v in aus['regeln'][name].items() if k!='hof200c'})
    print('a0 aus den gemessenen Kurven',aus['a0 gemessen']); json.dump(aus,open(os.path.join(HIER,"galaxien_420.json"),"w"))
