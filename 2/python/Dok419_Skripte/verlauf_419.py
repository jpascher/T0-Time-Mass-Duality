#!/usr/bin/env python3
"""Rechenwerk zu Dok. 419, Teil 1 und 2: die drei Bedingungen des Verlaufs: c/R* aus xi (Dok. 309), Abschlussskala Lambda = kappa/R*^2
(Dok. 312), Lichtweg seit dem Anfang pi R* (Dok. 313). Fest ist nur R*, am mitlaufenden Kammerton gemessen, H laeuft (Dok. 408). H = c/R* gilt in genau einer
Epoche. Fuer sie verlangt der Halbzyklus eta a H/c = pi, also einen Lichtweg pi R* am Massstab dieser Epoche; mit dem Defekt K = 1 - 100 xi = 74/75 liegt der Rand
glatt gerechnet bei pi/K (Dok. 313, 404, 408). Das Gleichgewicht verlangt ihn nicht, er wird an ihm geprueft. H0 von heute ist
eine freie Zahl: sie sagt, wie weit wir von dieser Epoche entfernt sind. Zur Probe sind die Bedingungen auch fuer heute gerechnet.
Der Faktor vor der Abschlussskala: Einsteins statische Loesung gibt Lambda R^2 = (1 + 3w)/(1 + w), also 1 fuer Staub und 3/2 fuer einen Raum voller Licht.
Aufruf: python3 verlauf_419.py [--neu]    alle fehlenden (oder alle) Anpassungen, rund eine halbe Stunde, braucht camb; schreibt anpassung_419.json
        python3 verlauf_419.py --zeigen   gespeicherte Werte; --werte rechnet nur die abgeleiteten Groessen neu"""
import sys, os, math, json
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, least_squares
HIER=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HIER,"..","Dok417_Skripte"))
import rechenwerk_417 as W
K=74/75; HX=W.HX; GYR=9.7779                             # 1/(100 km/s/Mpc) in Milliarden Jahren
def lichtweg(E,a): return 2*quad(lambda v:1/(v**3*E(v*v)),1e-6,math.sqrt(a),limit=400)[0]/math.pi      # vom Anfang bis zur Groesse a, in pi c/H0
def epoche(E,h): return brentq(lambda a:h*E(a)/HX-1,.4,4.,xtol=1e-9)      # a*, bei dem H = c/R* ist
def weg_e(E,h): a=epoche(E,h); return a*lichtweg(E,a)*HX/h      # Lichtweg bis zu dieser Epoche in pi R*, gemessen mit dem Massstab dieser Epoche: eta a H/c (Dok. 408)
def zeit(E,h,a): return GYR/h*quad(lambda v:1/(v*E(v)),1.,a)[0]      # Milliarden Jahre von heute bis a
def rest(om,k1,h,L): return 1-om-k1-(W.OLh2+W.NU)/h**2-L      # Integrationskonstante g aus der Summe eins
def loese(f,lo,hi,n=9):                                  # Nullstelle, auch wenn f an den Raendern nicht erklaert ist
    x=np.linspace(lo,hi,n); y=[]
    for q in x:
        try: y.append(f(q))
        except ValueError: y.append(math.nan)
    i=next(i for i in range(n-1) if y[i]*y[i+1]<0); return brentq(f,x[i],x[i+1],xtol=1e-8)
def k1_epoche(om,h,ziel,kap=1.): L=kap*(HX/h)**2/3; return loese(lambda k:weg_e(W.Ev(om,k,rest(om,k,h,L),h,L),h)-ziel,-.6,2.)
def k1_heute(om,h,ziel): return loese(lambda k:W.phase(W.Ev(om,k,rest(om,k,h,1/3),h,1/3))-ziel,-.6,2.)
def aus(om,k1,h,L,wb,lA,ns): g=rest(om,k1,h,L); return W.Ev(om,k1,g,h,L),h,wb,om*h*h-wb,0.,lA,ns
def g_epoche(om,k1,h,ziel): return loese(lambda g:weg_e(W.Ev(om,k1,g,h),h)-ziel,-.6,.6)
def a_gleich(om,h,kap):                                  # Epoche H = c/R*, wenn in ihr auch Materie und Spiegelbild gleich gross sind: k1 = om/a*^2
    L=kap*(HX/h)**2/3; return loese(lambda a:h*W.Ev(om,om/a**2,rest(om,om/a**2,h,L),h,L)(a)/HX-1,.8,1.3,11)
def weg_gleich(om,h,kap): a=a_gleich(om,h,kap); L=kap*(HX/h)**2/3; return a*lichtweg(W.Ev(om,om/a**2,rest(om,om/a**2,h,L),h,L),a)*HX/h
def om_halb(h,kap): return loese(lambda om:weg_gleich(om,h,kap)-1/K,.25,.46,8)      # Menge der Materie, wenn auch der Halbzyklus gelten soll
def gleich(om,h,kap,*q): return aus(om,om/a_gleich(om,h,kap)**2,h,kap*(HX/h)**2/3,*q)
def mit_R(hx,f):                                         # dasselbe mit einer anderen Laenge R* = c/(100 hx km/s/Mpc)
    global HX; alt=HX; HX=hx
    try: return f()
    finally: HX=alt
stern=lambda h,kap=1.:kap*(HX/h)**2/3                    # konstantes Glied zur festen Laenge R*, Lambda = kap/R*^2
M={ # Verlauf: Funktion der freien Zahlen, Rueckgabe wie in rechenwerk_417.M
 'R* fest, Halbzyklus glatt':lambda p:aus(p[0],k1_epoche(p[0],p[1],1.),p[1],stern(p[1]),*p[2:]),
 'R* fest, Halbzyklus mit Defekt':lambda p:aus(p[0],k1_epoche(p[0],p[1],1/K),p[1],stern(p[1]),*p[2:]),
 'R* fest, ohne Halbzyklus':lambda p:aus(p[0],p[1],p[2],stern(p[2]),*p[3:]),
 'R* fest, Faktor 3/2, Halbzyklus mit Defekt':lambda p:aus(p[0],k1_epoche(p[0],p[1],1/K,1.5),p[1],stern(p[1],1.5),*p[2:]),
 'R* fest, Faktor 3/2, ohne Halbzyklus':lambda p:aus(p[0],p[1],p[2],stern(p[2],1.5),*p[3:]),
 'Gleichgewicht':lambda p:gleich(p[0],p[1],1.5,*p[2:]),
 'Gleichgewicht, R* frei':lambda p:mit_R(p[2],lambda:gleich(p[0],p[1],1.5,*p[3:])),
 'Gleichgewicht, Faktor frei':lambda p:gleich(p[0],p[1],p[2],*p[3:]),
 'Gleichgewicht und Halbzyklus':lambda p:gleich(om_halb(p[0],1.5),p[0],1.5,*p[1:]),
 'Gleichgewicht und Halbzyklus, Faktor frei':lambda p:gleich(p[0],p[1],loese(lambda q:weg_gleich(p[0],p[1],q)-1/K,1.,2.,5),*p[2:]),
 'Halbzyklus mit Defekt, Abschluss frei':lambda p:(lambda g:(W.Ev(p[0],p[1],g,p[2]),p[2],p[3],p[0]*p[2]**2-p[3],0.,p[4],p[5]))(g_epoche(p[0],p[1],p[2],1/K)),
 'heute, Abschluss, Halbzyklus mit Defekt':lambda p:aus(p[0],k1_heute(p[0],p[1],1/K),p[1],1/3,*p[2:]),
 'heute, alle drei, mit Defekt':lambda p:aus(p[0],k1_heute(p[0],HX,1/K),HX,1/3,*p[1:]),
 'Lambda, Halbzyklus mit Defekt':lambda p:(lambda o:(W.Ev(o,0,0,p[0]),p[0],p[1],o*p[0]**2-p[1],0.,p[2],p[3]))(brentq(lambda o:W.phase(W.Ev(o,0,0,p[0]))-1/K,.2,.6))}
NAMEN=dict(hx=('hR',.003),om=('Om',.004),k1=('k1',.02),h=('h',.003),wb=('wb',.0002),lA=('lnA',.005),ns=('ns',.004),kap=('kappa',.03)); f5=['om','h','wb','lA','ns']
FREI={'R* fest, Halbzyklus glatt':f5,'R* fest, Halbzyklus mit Defekt':f5,'R* fest, ohne Halbzyklus':['om','k1','h','wb','lA','ns'],'R* fest, Faktor 3/2, Halbzyklus mit Defekt':f5,'R* fest, Faktor 3/2, ohne Halbzyklus':['om','k1','h','wb','lA','ns'],'Gleichgewicht':f5,'Gleichgewicht, R* frei':['om','h','hx','wb','lA','ns'],'Gleichgewicht, Faktor frei':['om','h','kap','wb','lA','ns'],'Gleichgewicht und Halbzyklus':['h','wb','lA','ns'],'Gleichgewicht und Halbzyklus, Faktor frei':f5,'Halbzyklus mit Defekt, Abschluss frei':['om','k1','h','wb','lA','ns'],
 'heute, Abschluss, Halbzyklus mit Defekt':f5,'heute, alle drei, mit Defekt':['om','wb','lA','ns'],'Lambda, Halbzyklus mit Defekt':['h','wb','lA','ns']}
def glieder(E):                                          # konstantes Glied, Spiegelbild der Materie, g und Materie aus dem Verlauf selbst: Reihe von E^2 in 1/a bei grossen a
    a=np.array([20.,40.,80.,160.]); return np.linalg.solve(np.vander(1/a,4,increasing=True),np.array([E(q)**2 for q in a]))
GR=('H0','weg_heute','weg_heute_R*','a_epoche','zeit_epoche','weg_epoche','kappa_stern','umkehr','materie','spiegel','g_epoche')
def werte(n,x,C):                                        # abgeleitete Groessen mit Fehler: H0; Lichtweg heute in pi c/H0 und in pi R*; Epoche H = c/R*, ihre Zeit, Lichtweg bis dahin in pi R*; Faktor vor 1/R*^2;
    def alles(p):                                        # Umkehrpunkt der Materie durch die Masse in dieser Epoche; Anteile von Materie (ohne Neutrinos), Spiegelbild und g an H^2 in ihr
        E,h=M[n](p)[:2]; a=epoche(E,h); L,k,g,m=glieder(E); m-=W.r1*W.yn/h**2; f=(h/HX)**2; w=W.phase(E); return np.array([100*h,w,w*HX/h,a,zeit(E,h,a),weg_e(E,h),3*L*f,math.sqrt(m/k)/a if k>0 else 9.,m*f/a**3,k*f/a,g*f/a**2])
    e=np.sqrt(np.diag(C)); G=np.array([(alles(x+d)-alles(x-d))/(2*d.max()) for d in np.eye(len(x))*e*.3]); return {k:(float(a),float(math.sqrt(g@C@g))) for k,a,g in zip(GR,alles(x),G.T)}
def start(n):                                            # Anfangswerte aus der freien Anpassung in Dok. 417, linear auf die Bedingungen gezogen
    b=W.BEST['zwei Paare, alles frei']; x=np.array(b['x']); C=np.array(b['C']); e=np.sqrt(np.diag(C)); kon=lambda p:1-p[0]-p[1]-p[2]-(W.OLh2+W.NU)/p[3]**2; Ep=lambda p:W.Ev(*p[:4])
    k={'stern':lambda p:3*kon(p)*(p[3]/HX)**2-1,'stern3':lambda p:3*kon(p)*(p[3]/HX)**2-1.5,'drittel':lambda p:3*kon(p)-1,'epg':lambda p:weg_e(Ep(p),p[3])-1,'epd':lambda p:weg_e(Ep(p),p[3])-1/K,'hed':lambda p:W.phase(Ep(p))-1/K,'h0':lambda p:p[3]/HX-1,'bal':lambda p:math.sqrt(p[0]/p[1])/epoche(Ep(p),p[3])-1}
    z={'R* fest, Halbzyklus glatt':('stern','epg'),'R* fest, Halbzyklus mit Defekt':('stern','epd'),'R* fest, ohne Halbzyklus':('stern',),'R* fest, Faktor 3/2, Halbzyklus mit Defekt':('stern3','epd'),'R* fest, Faktor 3/2, ohne Halbzyklus':('stern3',),'Gleichgewicht':('stern3','bal'),'Gleichgewicht, R* frei':('stern3','bal'),'Gleichgewicht, Faktor frei':('stern3','bal'),'Gleichgewicht und Halbzyklus':('stern3','bal'),'Gleichgewicht und Halbzyklus, Faktor frei':('epd','bal'),'Halbzyklus mit Defekt, Abschluss frei':('epd',),'heute, Abschluss, Halbzyklus mit Defekt':('drittel','hed'),'heute, alle drei, mit Defekt':('drittel','hed','h0')}.get(n)
    if z is None: return np.array([.6766,.0223,3.045,.9665])
    for _ in range(3): J=np.array([[(k[q](x+d)-k[q](x-d))/(2*d.max()) for d in np.eye(7)*e*.3] for q in z]); x=x-C@J.T@np.linalg.solve(J@C@J.T,np.array([k[q](x) for q in z]))
    w=dict(hx=HX,kap=1.5,om=x[0],k1=x[1],h=x[3],wb=x[4],lA=x[5],ns=x[6]); return np.array([w[q] for q in FREI[n]])
def anpassen(n):
    x0=start(n); st=np.array([NAMEN[q][1] for q in FREI[n]]); f=lambda v:W.rechne(*M[n](x0+v*st))
    s=least_squares(f,np.zeros(len(x0)),x_scale=1.,method='trf',jac=lambda v:np.array([(f(v+e)-f(v-e))/(2*np.max(e)) for e in np.eye(len(x0))*.5]).T,max_nfev=6,ftol=1e-5,xtol=1e-4)
    x=x0+s.x*st; C=np.linalg.inv(s.jac.T@s.jac)*np.outer(st,st); r=W.rechne(*M[n](x),voll=True); return dict(namen=[NAMEN[q][0] for q in FREI[n]],x=x.tolist(),C=C.tolist(),chi=r['chi'],s8=r['s8'],A=r['A'],werte=werte(n,x,C))
DATEI=os.path.join(HIER,"anpassung_419.json"); BEST=json.load(open(DATEI)) if os.path.exists(DATEI) else {}
def zeige(n,b): w=b['werte']; print(f"{n:<42s} {len(b['x'])} Zahlen, chi^2 {sum(b['chi']):.1f} ({', '.join('%.1f'%q for q in b['chi'])}); H0 {w['H0'][0]:.2f}+-{w['H0'][1]:.2f}; H = c/R* in {w['zeit_epoche'][0]:+.2f}+-{w['zeit_epoche'][1]:.2f} Mrd. Jahren; Lichtweg bis dahin {w['weg_epoche'][0]:.4f}+-{w['weg_epoche'][1]:.4f} pi R*, heute {w['weg_heute'][0]:.4f} pi c/H0; Abschluss mal R*^2 {w['kappa_stern'][0]:.2f}+-{w['kappa_stern'][1]:.2f}; "+", ".join(f"{q}={v:.4f}" for q,v in zip(b['namen'],b['x'])),flush=True)
if __name__=="__main__":
    if "--zeigen" in sys.argv: [zeige(n,b) for n,b in BEST.items()]; sys.exit(0)
    if "--werte" in sys.argv:                            # abgeleitete Groessen neu (ohne camb)
        M['nichts vorgegeben']=W.M['zwei Paare, alles frei']
        for n,b in BEST.items(): b['werte']=werte(n,np.array(b['x']),np.array(b['C'])); zeige(n,b)
        json.dump(BEST,open(DATEI,"w"),indent=0); sys.exit(0)
    if "--neu" in sys.argv: BEST.clear()
    n='nichts vorgegeben'
    if n not in BEST: b0=W.BEST['zwei Paare, alles frei']; M[n]=W.M['zwei Paare, alles frei']; x,C=np.array(b0['x']),np.array(b0['C']); r=W.rechne(*M[n](x),voll=True); BEST[n]=dict(namen=b0['namen'],x=x.tolist(),C=C.tolist(),chi=r['chi'],s8=r['s8'],A=r['A'],werte=werte(n,x,C)); zeige(n,BEST[n])
    for n in FREI:
        if n in BEST: continue
        b=anpassen(n); BEST=json.load(open(DATEI)) if os.path.exists(DATEI) and "--neu" not in sys.argv else BEST; BEST[n]=b; zeige(n,b); json.dump(BEST,open(DATEI,"w"),indent=0)
