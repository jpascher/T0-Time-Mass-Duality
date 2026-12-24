#!/usr/bin/env python3
"""Pruefskript zu Dok. 268: Woher die Gipfel der Hintergrundstrahlung kommen, und wie weit der Vergleich mit einem T^4-Gitter reicht.
Gemessen: Planck 2018 I, Tab. 5 (arXiv:1807.06205) und Planck 2015 XI, Tab. E.2 (arXiv:1507.02704). Beide lesen den vierten Gipfel verschieden ab (1147,8 und 1120,9); deshalb stehen hier beide.
Gerechnet: Spektrum im Verlauf 'Gleichgewicht' aus Dok. 419, gespeichert in gipfel_268.json (mit --neu und camb neu gerechnet ueber ../Dok417_Skripte/rechenwerk_417.py). Braucht numpy und scipy."""
import json, math, os, sys
import numpy as np
from scipy.integrate import quad
from scipy.special import jn_zeros
HIER=os.path.dirname(os.path.abspath(__file__)); DAT=os.path.join(HIER,"gipfel_268.json"); n_ok=n_all=0
def check(name, ok, info=""):
    global n_ok,n_all
    n_all+=1; n_ok+=bool(ok); print(("OK   " if ok else "FEHL ")+name+(f"   [{info}]" if info else ""))
c0=299792.458
if "--neu" in sys.argv:
    sys.path.insert(0,os.path.join(HIER,"..","Dok419_Skripte")); import verlauf_419 as V
    W=V.W; P=V.M['Gleichgewicht'](V.BEST['Gleichgewicht']['x']); r=W.rechne(*P,voll=True); E,h,wb,wc=P[:4]
    json.dump(dict(D=r['D'],h=h,wb=wb,wc=wc,weg=float(W.weg(E))*c0/100/h),open(DAT,"w"))
d=json.load(open(DAT)); D=np.array(d["D"]); l=np.arange(len(D))
P18=np.array([[220.6,.6],[538.1,1.3],[809.8,1.0],[1147.8,2.3],[1446.8,1.6]]); P15=np.array([[220.0,.5],[537.5,.7],[810.8,.7],[1120.9,1.0],[1444.2,1.1]])

print("--- 1 Schwingung von Licht und gewoehnlicher Materie, im Verlauf aus Dok. 419")
g=[]
for a,b in((180,260),(480,600),(740,880),(1050,1200),(1380,1520)):
    i=a+int(np.argmax(D[a:b])); q=np.polyfit(l[i-15:i+16]-i,D[i-15:i+16],2); g.append(i-q[1]/(2*q[0]))
g=np.array(g); print("     gerechnete Gipfel: "+", ".join("%.1f"%x for x in g))
check("die ersten vier Gipfel liegen auf 0,5 % bei der Ablesung von 2015, der flache fuenfte auf 1,6 % (Planck legt Glockenkurven an, hier steht das Maximum)", np.all(abs(g/P15[:,0]-1)<[.005,.005,.005,.005,.017]), ", ".join("%+.2f %%"%(100*x) for x in g/P15[:,0]-1))
check("die ersten drei ebenso bei der von 2018; der vierte ist dort 1,9 % hoeher abgelesen", np.all(abs(g/P18[:,0]-1)[:3]<.005) and .015<P18[3,0]/g[3]-1<.025, ", ".join("%+.2f %%"%(100*x) for x in g/P18[:,0]-1))
# Schallweite bis zum Durchsichtigwerden: Integral c_s da/(a^2 H); Licht 2,473e-5 h^-2, Neutrinos 3,044
wg=2.4728e-5; wr=wg*(1+3.044*7/8*(4/11)**(4/3)); wm=d["wb"]+d["wc"]; zs=1089.9
rs=quad(lambda a:1/math.sqrt(3*(1+.75*d["wb"]/wg*a))/math.sqrt(wm*a+wr),0,1/(1+zs))[0]*c0/100; lA=math.pi*d["weg"]/rs
check("Schallweite 144,5 Mpc, Weg zur Streuwand 13 880 Mpc: Schritt l_A = pi D/r_s = 302", abs(rs-144.5)<.7 and abs(d["weg"]-13880)<25 and abs(lA-302)<1.5, "r_s %.1f, D %.0f, l_A %.1f"%(rs,d["weg"],lA))
phi=[m-x/lA for m,x in zip(range(1,6),P15[:,0])]; check("die Gipfel liegen bei l_A (m - phi) mit phi zwischen 0,2 und 0,33", all(.2<x<.33 for x in phi), ", ".join("%.3f"%x for x in phi))
A=np.polyfit(np.arange(1,6),P15[:,0],1); check("Gerade durch die gemessenen Gipfel: Steigung 303,2, Achsenabschnitt -82,8, also phi = 0,27; die Steigung ist l_A", abs(A[0]-303.2)<.5 and abs(A[1]+82.8)<1.5 and abs(A[0]/lA-1)<.01, "%.1f und %.1f, phi %.3f"%(A[0],A[1],-A[1]/A[0]))

print("--- 2 Vergleich mit dem Gitter: sqrt(6), sqrt(14), sqrt(26)")
G=np.sqrt([6,14,26])
for n,P in(("2015",P15),("2018",P18)):
    v=P[1:4,0]/P[0,0]; e=v*np.hypot(P[1:4,1]/P[1:4,0],P[0,1]/P[0,0]); s=(G-v)/e; J=jn_zeros(0,4); j=(J[1:]/J[0]-v)/e
    print("     %s: gemessen %s; Gitter %s, Abstand in Standardabweichungen %s; Membran %s, Abstand %s"%(n,np.round(v,3),np.round(G,3),np.round(s,1),np.round(J[1:]/J[0],3),np.round(j,1)))
    check(f"{n}: der dritte Gipfel liegt mindestens 5 Standardabweichungen neben dem Gitter, die Membran bei jedem Gipfel mehr als 6", abs(s[1])>5 and np.all(abs(j)>6))
check("auf 2 % stimmen die drei Zahlen mit beiden Ablesungen", np.all(abs(G/(P15[1:4,0]/P15[0,0])-1)<.02) and np.all(abs(G/(P18[1:4,0]/P18[0,0])-1)<.021))
rng=np.random.default_rng(1); ziel=P15[1:4,0]/P15[0,0]; N=[min(abs(math.sqrt(k)/v-1) for k in range(1,60)) for v in ziel]
R=np.sort(rng.uniform([1.6,2.8,4.2],[2.8,4.2,6.],(200000,3)),axis=1); k=np.sqrt(np.arange(1,60)); t=np.array([np.abs(k[None,:]/R[:,i:i+1]-1).min(1) for i in range(3)]).max(0); p=(t<=max(N)).mean()
check("Zufall: fuer drei beliebige Verhaeltnisse findet sich rund jedes fuenfte Mal eine ebenso gute Folge ganzer Zahlen unter 60", .15<p<.3, "Anteil %.2f, groesste Abweichung %.2f %%"%(p,100*max(N)))
print(f"\n{n_ok}/{n_all} bestanden"); sys.exit(n_ok!=n_all)
