#!/usr/bin/env python3
"""Pruefskript zu Dok. 416: Galaxien im Gleichgewicht. Masseseite und Zeitseite, T*m = 1, ohne zusaetzlichen Stoff.
Messwerte dienen nur dem Vergleich: Rotationskurven aus SPARC (Lelli, McGaugh, Schombert 2016, arXiv:1606.09251; hier die
153 Galaxien mit Guete < 3 und Neigung >= 30 Grad, sparc_153.json: Radius, v, Fehler, v_Gas, v_Scheibe, v_Bulge, Flaechenhelligkeit);
Sternhaufen Pal 4 und Pal 14 nach Frank et al. 2012 (arXiv:1205.2693) und Jordi et al. 2009 (arXiv:0903.4448), Zwerggalaxien nach
Wolf et al. 2010 (arXiv:0908.2995, Tab. 1), DF2, DF4, DF9 nach Keim et al. 2026 (arXiv:2603.15860) und Haghi et al. 2019
(arXiv:1906.03268); Bullet Cluster nach Clowe et al. 2006 (astro-ph/0608407, Tab. 2). numpy, scipy, sympy; ein bis zwei Minuten.
Mit --gross rechnet es die Simulationen zu Abschnitt 6 mit sim_416.c nach (gcc noetig, einige Minuten)."""
import json, math, os, subprocess, sys
import numpy as np, sympy as sp, scipy.fft as sf
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import PchipInterpolator
HIER=os.path.dirname(os.path.abspath(__file__)); n_ok=n_all=0
def check(name, ok, info=""):
    global n_ok,n_all
    n_all+=1; n_ok+=bool(ok); print(("OK   " if ok else "FEHL ")+name+(f"   [{info}]" if info else ""),flush=True)

print("--- 1 Zwei Seiten, ein Produkt")
aN,ab,a,chi,r,G,M,F=sp.symbols("a_N a_bg a chi r G M F",positive=True); p1,p2=sp.symbols("a_plus a_minus",positive=True)
L=sp.solve([p1*p2-ab**2,(p1+p2)/2-(ab+aN)],[p1,p2],dict=True)
check("Produkt a_bg^2 (T*m = 1), Mittelwert a_bg + a_N: die halbe Differenz ist a = Wurzel(a_N^2 + 2 a_bg a_N)", all(sp.simplify(((l[p1]-l[p2])/2)**2-aN**2-2*ab*aN)==0 for l in L))
A,N=ab*sp.sinh(chi),ab*(sp.cosh(chi)-1)
check("mit a = a_bg sinh(chi) sind die Seiten a_bg e^(+-chi), und a_N = a_bg (cosh chi - 1)", sp.simplify(A**2-N**2-2*N*ab)==0 and sp.simplify((ab+N+A)-ab*sp.exp(chi)).rewrite(sp.exp).simplify()==0)
check("schwache Felder: a geht gegen Wurzel(2 a_bg a_N), starke: a_N + a_bg", sp.limit(sp.sqrt(aN**2+2*ab*aN)/sp.sqrt(2*ab*aN),aN,0)==1 and sp.limit(sp.sqrt(aN**2+2*ab*aN)-aN,aN,sp.oo)==ab)
print("--- 2 Energie")
w=lambda q:q**2/(8*sp.pi*G); p=2*sp.sqrt(w(aN)*w(ab))
check("Feldenergie: a^2/8 pi G ist die Energie des Massenfelds plus das gemischte Glied mit dem Hintergrund", sp.simplify(w(sp.sqrt(aN**2+2*ab*aN))-w(aN)-p)==0 and sp.simplify((sp.sqrt(w(aN))+sp.sqrt(w(ab)))**2-w(aN)-w(ab)-p)==0)
print("--- 3 Eindeutig und stabil")
check("Feldgleichung div(mu a) = -4 pi G rho mit mu = a_N/a = tanh(chi/2); fuer a_bg -> 0 das Gausssche Gesetz", sp.simplify((N/A-sp.tanh(chi/2)).rewrite(sp.exp))==0 and sp.limit((sp.sqrt(a**2+ab**2)-ab)/a,ab,0)==1)
check("beide Steigungen der Energie sind positiv (tanh chi laengs, tanh chi/2 quer): genau eine Loesung", sp.simplify(sp.diff(N,chi)/sp.diff(A,chi)-sp.tanh(chi))==0)
check("Energiedichte dazu: (a_bg^2/4 pi G)(chi/2 - sinh chi + sinh(2 chi)/4), ihre Ableitung nach a ist a_N/4 pi G", sp.simplify((sp.diff(ab**2*(chi/2-sp.sinh(chi)+sp.sinh(2*chi)/4),chi)-N*sp.diff(A,chi)).rewrite(sp.exp))==0)
Gk=4.30091e-6; A0=1.033e-10*3.0856776e19/1e6; AB=A0/2     # kpc, km/s, Sonnenmassen
n=96; h=1.; x=(np.arange(n)-n/2+.5)*h; X,Y,Z=x[:,None,None],x[None,:,None],x[None,None,:]; ft=lambda q:sf.rfftn(q,workers=2); it=lambda q:sf.irfftn(q,(n,n,n),workers=2)
k1,k3=2*np.pi*sf.fftfreq(n,h),2*np.pi*sf.rfftfreq(n,h); K=(k1[:,None,None],k1[None,:,None],k3[None,None,:]); K2=K[0]**2+K[1]**2+K[2]**2; K2[0,0,0]=1
q=np.exp(-np.sqrt(X**2+Y**2)/3)/np.cosh(Z/.8)**2; ph=-4*np.pi*Gk*ft(5e10*q/(q.sum()*h**3))/K2; ph[0,0,0]=0; gN=[it(-1j*k*ph) for k in K]; j=n//2; Ra=np.arange(j)*h+h/2
kurve=lambda g:np.sqrt(np.maximum(-g[0][j:,j-1:j+1,j-1:j+1].mean((1,2))*Ra,0)); R3=[int(q) for q in(5,15,30)]
def einstellen(g,om=.5,T=60):
    qN=[ft(q) for q in gN]; aus={0:kurve(g)[R3]}
    for s in range(1,int(T/om)+1):
        b=np.sqrt(sum(q*q for q in g))+1e-9; mu=(np.sqrt(b*b+AB*AB)-AB)/b; d=sum(k*(ft(mu*q)-z) for k,q,z in zip(K,g,qN))/K2; d[0,0,0]=0; g=[q-om*it(k*d) for q,k in zip(g,K)]
        if s*om in(3,10,30,60): aus[int(s*om)]=kurve(g)[R3]
    return aus
E={k:einstellen([f*q for q in gN]) for k,f in(("kein Feld",0.),("verkehrtes Feld",-1.),("Newton",1.),("fuenffaches Newton",5.))}
vN=kurve(gN); vF=np.sqrt(Ra*np.sqrt((vN**2/Ra)**2+2*AB*vN**2/Ra))[R3]; f0=lambda v:" ".join(f"{q:4.0f}" for q in v)
print(f"     Scheibe mit 5e10 Sonnenmassen, v bei 5,5, 15,5 und 30,5 kpc in km/s: Newton {f0(vN[R3])}; Formel {f0(vF)}")
for k,e in E.items(): print(f"     Anfang {k:<19s}"+"".join(f" | {t:2d} tau {f0(v)}" for t,v in e.items()))
end=np.array([e[60] for e in E.values()])
check("aus jedem Anfang stellt sich dieselbe Kurve ein", np.max(np.abs(end/end[2]-1))<.02, f"Unterschied hoechstens {100*np.max(np.abs(end/end[2]-1)):.1f} %")
check("fuer eine Scheibe weicht die Formel von der Feldgleichung nur wenig ab", np.max(np.abs(end[2]/vF-1))<.08, f"hoechstens {100*np.max(np.abs(end[2]/vF-1)):.0f} % in v")

print("--- 4 Galaxien (a_bg aus xi, nichts angepasst)")
D=json.load(open(os.path.join(HIER,"sparc_153.json")))
def galaxien(Ld):
    o=[]
    for g,d in D.items():
        R,Vo,eV,Vg,Vd,Vb,Sd=np.array(d["d"]).T; VN=Vg*abs(Vg)+Ld*Vd**2+1.4*Ld*Vb**2
        o+=[(g,R[i],Vo[i]**2/R[i],VN[i]/R[i]) for i in range(len(R)) if eV[i]/Vo[i]<.1 and VN[i]>0]
    return o
def werte(o):
    go,n_=[np.array([x[k] for x in o]) for k in(2,3)]; z=lambda f:np.log10(go/f); K_=[]
    for g in sorted({x[0] for x in o}):                   # a_bg aus den drei aeussersten Punkten: (a^2 - a_N^2)/(2 a_N)
        q=sorted((x for x in o if x[0]==g),key=lambda x:x[1])[-3:]; K_.append((q[-1][3]*q[-1][1]**2/Gk,np.median([(x[2]**2-x[3]**2)/(2*x[3]) for x in q])/AB))
    K_=np.array(K_); K_=K_[K_[:,1]>0]; lM,lF=np.log10(K_).T; rg=np.random.default_rng(1); st=np.polyfit(lM,lF,1)[0]; es=np.std([np.polyfit(lM[i],lF[i],1)[0] for i in(rg.integers(0,len(lM),len(lM)) for _ in range(1000))])
    f=np.sqrt(n_*n_+n_*A0); u=n_/(1-np.exp(-np.sqrt(n_/A0))); i=n_<A0; rk=min(x[1] for x in o if x[3]<A0 and x[2]>1.3*x[3])
    return dict(n=len(o),gal=len({x[0] for x in o}),N=(z(n_).mean(),z(n_).std()),F=(z(f).mean(),z(f).std()),U=(z(u).mean(),z(u).std()),K=10**np.median(lF),Ks=lF.std(),st=st,es=es,lo=lM.min(),hi=lM.max(),rk=rk)
W={L:werte(galaxien(L)) for L in(.5,.6)}
for L,e in W.items():
    print(f"     M/L = {L}: {e['n']} Punkte, {e['gal']} Galaxien; gemessen/gerechnet als Faktor (Streuung in dex): Newton {10**e['N'][0]:.2f} ({e['N'][1]:.2f}), zwei Seiten {10**e['F'][0]:.2f} ({e['F'][1]:.2f}), Umlaufsumme aus Dok. 414 {10**e['U'][0]:.2f} ({e['U'][1]:.2f})")
    print(f"       Hintergrund aus dem Rand der Kurven: {e['K']:.2f} a_bg, Streuung {e['Ks']:.2f} dex, Massen 10^{e['lo']:.1f} bis 10^{e['hi']:.1f}; Aenderung je Zehnerpotenz der Masse {e['st']:+.3f} +- {e['es']:.3f} dex; kleinster Radius mit Zusatz {1000*e['rk']:.0f} pc")
check("mit M/L = 0,6 trifft das Gesetz die Beschleunigungen im Mittel auf 5 %, mit 0,5 auf 16 %", abs(W[.6]['F'][0])<math.log10(1.05) and abs(W[.5]['F'][0])<math.log10(1.16))
check("die Streuung halbiert sich gegenueber Newton", all(e['F'][1]<.5*e['N'][1] for e in W.values()))
check("der Hintergrund ist in allen Galaxien derselbe, ueber vier Zehnerpotenzen der Masse", all(abs(e['st'])<2*e['es'] for e in W.values()) and W[.5]['hi']-W[.5]['lo']>=3.9)

print("--- 5 Planeten, Sternhaufen, Zwerggalaxien: die Zeitseite sieht Massen nur geglaettet ueber die Laenge L")
Gs,Ms,pc,AE,yr=6.6743e-11,1.98847e30,3.0856776e16,1.495978707e11,3.15576e7; b0=1.033e-10/2; gM=(184e3)**2/(8200*pc); Zu=math.sqrt(gM**2+2*gM*b0)-gM
check("haette die Sonne ihr eigenes Gleichgewicht, bekaeme Saturn den Zusatz a_bg: ausgeschlossen (hoechstens 1e-12 m/s^2, Dok. 414)", b0>1e-12)
J=abs((gM+b0)/math.sqrt(gM**2+2*gM*b0)-1-Zu/gM); gl=((Gs*Ms/(2*math.pi)**1.5*4*math.pi/3*J)/(1.6e-27+2*1.8e-27))**(1/3)
print(f"     Saturn (Bahn und Quadrupol) verlangt L ab {gl/pc:.2f} pc ({gl/AE:.0f} AE); kleinster Radius mit Zusatz in SPARC {1000*W[.6]['rk']:.0f} pc")
def streuung(M,Re,ge,L=0.,n=64,f=4.):                     # Plummer-Kugel im aeusseren Feld ge, Virialsatz; Zusatz aus der ueber L geglaetteten Masse (Gauss); kpc, km/s, Sonnenmassen
    h=Re/f; x=(np.arange(n)-n/2+.5)*h; X=(x[:,None,None],x[None,:,None],x[None,None,:]); rho=(1+sum(q*q for q in X)/Re**2)**-2.5; rho=rho*M/(rho.sum()*h**3); ft=lambda q:sf.rfftn(q,workers=2); it=lambda q:sf.irfftn(q,(n,n,n),workers=2)
    k1,k3=2*np.pi*sf.fftfreq(n,h),2*np.pi*sf.rfftfreq(n,h); K=(k1[:,None,None],k1[None,:,None],k3[None,None,:]); K2=K[0]**2+K[1]**2+K[2]**2; K2[0,0,0]=1; ph=-4*np.pi*Gk*ft(rho)/K2; ph[0,0,0]=0; Vi=lambda a:np.sum(rho*sum(q*u for q,u in zip(X,a)))*h**3
    wN=Vi([it(-1j*k*ph) for k in K]); qL=[-1j*k*ph*np.exp(-K2*L*L/2) for k in K]; g=[it(q) for q in qL]; wL=Vi(g); g[2]=g[2]+ge; alt=0
    for s in range(400):
        b=np.sqrt(sum(q*q for q in g))+1e-9; w_=np.sqrt(b*b+AB*AB); mu=(w_-AB)/b; d=sum(k*(ft(mu*q)-z) for k,q,z in zip(K,g,qL))/K2; d[0,0,0]=0; om=1.6/max((b/w_).max(),.05); g=[q-om*it(k*d) for q,k in zip(g,K)]
        if s%5==4:
            v=math.sqrt(-(wN+Vi(g)-wL)/(3*M))
            if abs(v-alt)<1e-5*v: break
            alt=v
    return math.sqrt(-wN/(3*M)),v
feld=lambda M,D:(lambda q:math.sqrt(q*q+A0*q))(Gk*M/D**2); LX=(4/3e4)**2*299792458.**2/(4*math.pi*b0)/pc/1000     # xi^2 R_H in kpc, R_H aus a_bg
Ob={"Sternhaufen Pal 4":(29800,.0184,102.8,.87,.18),"Sternhaufen Pal 14":(12040,.026,71,.38,.12),"Leo II":(2*7.8e5,.177,233,6.6,.5),"Leo I":(2*5.0e6,.295,254,9.0,.4),"Fornax":(2*1.7e7,.714,147,10.7,.2),
    "Sculptor":(2*2.5e6,.282,86,9.0,.2),"Carina":(2*4.3e5,.254,105,6.4,.2),"Sextans":(2*5.9e5,.768,96,7.1,.3),"Draco":(2*2.2e5,.220,76,10.1,.5),"Ursa Minor":(2*3.9e5,.445,77,11.5,.6)}     # Masse, Halbmesser, Abstand (kpc), Streuung gemessen
St={k:(lambda z:(z[0][0],*[q[1] for q in z]))([streuung(M,Re,feld(6.69e10,D),L) for L in(0,LX,.25)]) for k,(M,Re,D,_,_) in Ob.items()}
print(f"     Geschwindigkeitsstreuung in km/s: Newton | zwei Seiten mit L = 0, {1000*LX:.0f} (xi^2 R_H), 250 pc | gemessen")
for k,v in St.items(): print(f"       {k:<19s}{v[0]:6.2f} | {v[1]:5.2f} {v[2]:5.2f} {v[3]:5.2f} | {Ob[k][3]} +- {Ob[k][4]}")
sg=lambda k,i:(St[k][i]-Ob[k][3])/Ob[k][4]
check("ohne Glaettung waeren die Sterne in beiden Sternhaufen viel zu schnell", all(sg(k,1)>5 for k in list(St)[:2]), ", ".join(f"{sg(k,1):.0f} Standardabweichungen" for k in list(St)[:2]))
check("mit L = xi^2 R_H stimmen beide Sternhaufen, und die drei fernen Zwerggalaxien auf 20 %", all(abs(sg(k,2))<2 for k in list(St)[:2]) and all(abs(St[k][2]/Ob[k][3]-1)<.21 for k in list(St)[2:5]))
unt=max((lambda lo,hi:[(lo:=(lo+hi)/2) if streuung(*Ob[k][:2],feld(6.69e10,Ob[k][2]),(lo+hi)/2)[1]>Ob[k][3]+2*Ob[k][4] else (hi:=(lo+hi)/2) for _ in range(7)][-1])(0,.2) for k in list(St)[:2]); print(f"     die Sternhaufen verlangen L ab {1000*unt:.0f} pc (zwei Standardabweichungen); Abstand zweier Potenzen von xi {math.log10(7500):.2f} dex, Bereich 50 bis 250 pc {math.log10(5):.2f} dex: Zufallstreffer {math.log10(5)/math.log10(7500):.2f}")
check("fuenf nahe Begleiter der Milchstrasse sind schneller, als das Gesetz erlaubt (nicht erklaert)", all(Ob[k][3]>1.3*St[k][1] for k in list(St)[5:]))
DF={"DF2, 80 kpc von NGC 1052":(2.0e8,2.2,80,1e11),"DF4, 167 kpc von NGC 1052":(1.5e8,1.6,167,1e11),"DF4, 21 kpc von NGC 1035":(1.5e8,1.6,21,1.9e10),"DF9, 80 kpc von NGC 1052":(1.4e8,1.1,80,1e11)}; Df={k:streuung(M,Re,feld(MH,D),LX) for k,(M,Re,D,MH) in DF.items()}
print("     "+"; ".join(f"{k}: Newton {u:.1f}, zwei Seiten {v:.1f}" for k,(u,v) in Df.items())+" km/s; gemessen 6,1 (+3,7 -3,1), 7,7 (+2,0 -2,4), 6,4 (+4,0 -4,3)")
check("DF2, DF4 und DF9 bewegen sich langsamer als nach dem Gesetz, etwa wie bei Newton (nicht erklaert)", all(v>11 for u,v in Df.values()) and all(6<u<7.6 for u,v in Df.values()))
check("Saturn und die kleinsten Radien mit Zusatz lassen zusammen eine Laenge zu", 1000*W[.6]['rk']>1000*gl/pc)
def brems(m,rh,tau,V=370e3):                              # Zeitseite folgt im ruhenden Raum erst nach tau: Kraft gegen die Bewegung
    f=lambda s:(lambda q:math.sqrt(q*q+2*q*b0)-q)(Gs*m*Ms*s/(s*s+(rh*pc)**2)**1.5); return quad(lambda s:math.exp(-s/(V*tau*yr))*f(s),0,3*math.sqrt(Gs*m*Ms/gM),limit=400)[0]/(V*tau*yr)*1e8*yr/1e3
B={t:(brems(1,1e-4,t),brems(1e3,2.,t)) for t in(1e4,1e5)}; print("     Folgte die Zeitseite im ruhenden Raum erst nach tau: Bremsung in 100 Mio. Jahren, Stern / Haufen mit 1000 Sonnenmassen: "+", ".join(f"tau = {t:.0e} Jahre {s:.0f} / {c:.0f} km/s" for t,(s,c) in B.items()))
check("blosse Verzoegerung im ruhenden Raum trennte Haufen und Sterne", all(c>3*s and c>4 for s,c in B.values()))

n=160; h=.4; x=(np.arange(n)-n/2+.5)*h; X,Y,Z=x[:,None,None],x[None,:,None],x[None,None,:]; Rz=np.sqrt(X**2+Y**2); rho=0
for m_,Rd,zd,lo in((3.5e10,2.5,.3,0),(1.05e10,3.0,.9,0),(1.1e10,7.0,.255,4.0),(.12e10,1.5,.15,12.0),(.92e10,0,.6,0)):   # Milchstrasse nach McMillan 2017: duenne und dicke Scheibe, HI, H2, Bulge
    q=np.exp(-Rz/Rd-lo/np.maximum(Rz,.1))/np.cosh(Z/zd)**2 if Rd else (1+(X**2+Y**2+Z**2)/zd**2)**-2.5; rho=rho+m_*q/(q.sum()*h**3)
k1,k3=2*np.pi*sf.fftfreq(n,h),2*np.pi*sf.rfftfreq(n,h); K=(k1[:,None,None],k1[None,:,None],k3[None,None,:]); K2=K[0]**2+K[1]**2+K[2]**2; K2[0,0,0]=1; ft=lambda q:sf.rfftn(q,workers=2); it=lambda q:sf.irfftn(q,(n,n,n),workers=2)
ph=-4*np.pi*Gk*ft(rho)/K2; ph[0,0,0]=0; gN=[it(-1j*k*ph) for k in K]; qN=[ft(q) for q in gN]; g=[q.copy() for q in gN]; j=n//2; i=int(np.argmin(abs(x-8.2)))
for _ in range(30): b=np.sqrt(sum(q*q for q in g))+1e-9; mu=(np.sqrt(b*b+AB*AB)-AB)/b; d=sum(k*(ft(mu*q)-z) for k,q,z in zip(K,g,qN))/K2; d[0,0,0]=0; g=[q-it(k*d) for q,k in zip(g,K)]
vo,vN_=[np.interp(8.2,x[j:],np.sqrt(np.maximum(-q[0][j:,j-1:j+1,j-1:j+1].mean((1,2))*x[j:],0))) for q in(g,gN)]; zu=[u-v for u,v in zip(g,gN)]; di=-sum(np.gradient(q,h,axis=e) for e,q in enumerate(zu))/(4*np.pi*Gk); sl=di[i-1:i+2,j-2:j+2,:].mean((0,1)); De={Z0:sl[abs(x)<Z0].mean()/1e9*37.96 for Z0 in(1.2,2.4)}
print(f"     Milchstrasse mit der Feldgleichung: bei der Sonne {vo:.0f} km/s, Newton allein {vN_:.0f}; der Zusatz sieht dort aus wie eine Dichte von "+", ".join(f"{v:.2f} GeV/cm^3 (|z| < {k} kpc)" for k,v in De.items()))
check("die scheinbare Dichte bei der Sonne liegt im gemessenen Bereich 0,3 bis 0,6 GeV/cm^3", all(.3<v<.6 for v in De.values()))

print("--- 6 Als Stoff gerechnet (Einheiten G = M = a0 = 1)")
wg=sp.sqrt((G*M)**2+2*G*F*r**2); ag=wg/r**2; pr=F/(4*sp.pi*r**2)
check("ein Stoff, dessen Druck das gemischte Glied ist (Kraft M a_bg auf jede Kugel), gibt im Gleichgewicht dasselbe Gesetz", sp.simplify(sp.diff(wg,r)-4*sp.pi*G*r**2*(-sp.diff(pr,r)/ag))==0 and sp.simplify(ag**2-(G*M/r**2)**2-G*M/r**2*2*F/M)==0 and sp.simplify(pr.subs(F,M*ab)-p.subs(aN,G*M/r**2))==0)
bb=.5; rmax=40.; rt=np.geomspace(.02,rmax,1600); Mb=lambda r:r**3/(r*r+bb*bb)**1.5; rho_b=lambda r:3/(4*np.pi*bb**3)*(1+r*r/bb**2)**-2.5
def psoll(r):
    f=lambda s:(lambda y:4*np.pi*y**3*rho_b(y)*math.log((r+y)/abs(r-y))/(2*r*y))(math.exp(s)); L=math.log(r); return sum(quad(f,u,v,limit=200)[0] for u,v in((-14,L),(L,L+3),(L+3,9)))/(8*np.pi)
rc=np.geomspace(.02,rmax,160); lp=PchipInterpolator(np.log(rc),np.log([psoll(q) for q in rc])); pt=np.exp(lp(np.log(rt))); dp=lp(np.log(rt),1)*pt/rt
q_=4*np.pi/3; kk=-dp[0]/rt[0]; r0_=(-q_*rho_b(0)+math.sqrt((q_*rho_b(0))**2+4*q_*kk))/(2*q_)
s=solve_ivp(lambda r,w:[4*np.pi*r*r*rho_b(r)-4*np.pi*r**4*np.interp(r,rt,dp)/w[0]],[rt[0],rmax],[q_*(rho_b(0)+r0_)*rt[0]**3],t_eval=rt,rtol=1e-9,atol=1e-14).y[0]
at=s/rt**2; rhot=-dp/at; sig2=pt/rhot; Mm=s-Mb(rt); vsoll=lambda r:float(np.interp(r,rt,np.sqrt(at*rt)))
def lauf(fM,mode=0,tau=10.,te=60.,N=6000,dt=.02):
    g=np.random.default_rng(1); lr=np.log(rt); R=np.exp(g.uniform(np.log(.02),np.log(rmax),N)); L=np.log(R)
    m=fM*4*np.pi*R**3*np.interp(L,lr,rhot)*np.log(rmax/.02)/N; sd=np.sqrt(np.interp(L,lr,sig2)); vr=sd*g.normal(size=N); vt=sd*np.hypot(g.normal(size=N),g.normal(size=N))
    nb=160; l0=np.log(.02); dl=(np.log(rmax)-l0)/nb; nq=30; lq=np.log(.1); ql=(np.log(rmax)-lq)/nq; eq=np.exp(lq+ql*np.arange(nq+1)); V=4*np.pi/3*np.diff(eq**3); pe=np.interp(np.log(np.sqrt(eq[1:]*eq[:-1])),lr,pt); mbt=Mb(rt); Q=np.zeros(nq); rs=np.array([1.,4.,10.]); aus=[]
    def innen(R,m): k=np.clip(((np.log(np.maximum(R,.02))-l0)/dl),0,nb-1e-9); return k,np.concatenate([[0],np.cumsum(np.bincount(k.astype(int),m,nb))])
    for st in range(int(round(te/dt))):
        for i_ in (0,1):
            X_=R+vr*dt/2; Y_=vt*dt/2; q=np.hypot(X_,Y_); vr,vt=(vr*X_+vt*Y_)/q,np.abs(vt*X_-vr*Y_)/q; R=q; i=R>rmax; R[i]=2*rmax-R[i]; vr[i]=-np.abs(vr[i])
            if i_==0: k,C=innen(R,m); ki=k.astype(int); vr-=(C[ki]+(k-ki)*(C[ki+1]-C[ki])+np.interp(np.log(np.maximum(R,.02)),lr,mbt))/R**2*dt
        if mode:
            if st%5==0: k=((np.log(np.maximum(R,.1))-lq)/ql).astype(int); j_=(R>.1)&(k<nq); Q=np.clip(np.log(np.bincount(k[j_],(m*(vr**2+vt**2)/3)[j_],nq)/V/pe+1e-9),-2,2)
            m=m*np.exp(-np.sinh(np.interp((np.log(R)-lq)/ql-.5,np.arange(nq),Q))*dt/tau)
        if (st+1)*dt>te-20: k,C=innen(R,m); y=(np.log(rs)-l0)/dl; yi=y.astype(int); aus.append(np.sqrt((C[yi]+(y-yi)*(C[yi+1]-C[yi])+Mb(rs))/rs))
    return np.mean(aus,0)
S=np.array([vsoll(q) for q in(1,4,10)]); fmt=lambda v:" ".join(f"{x:.2f}" for x in v); V={k:lauf(*e) for k,e in {"drittel Menge, fest":(.3,),"dreifache Menge, fest":(3,),"zehntel Menge, kann entstehen und vergehen":(.1,1),"vierfache Menge, kann entstehen und vergehen":(4,1)}.items()}
print(f"     v bei r = 1, 4, 10; Soll {fmt(S)}; "+"; ".join(f"{k}: {fmt(v)}" for k,v in V.items())); ab_=lambda k:np.max(np.abs(V[k]/S-1))
check("ein Stoff mit fester Menge findet nicht ins Gleichgewicht, nur einer, der entstehen und vergehen kann", all((ab_(k)>.3) if "fest" in k else (ab_(k)<.13) for k in V))

print("--- 7 Wachstum einzelner Kugeln, nur sichtbare Materie, Verlauf aus Dok. 415 (fuer die wirklichen Anfaenge siehe Dok. 417: dort reicht sie nicht)")
hh=.684; Mpc=pc*1e6; H0=100*hh*1e3/Mpc; OL=4.15e-5/hh**2; Aq,gq=.582,-.60; nq_=(Aq+1/Aq+gq)/(1-OL*(1+Aq**-4)); cq=OL*nq_/Aq**2; Hh=lambda a:H0*math.sqrt(((Aq/a)+(a/Aq)+gq+cq*((Aq/a)**2+(a/Aq)**2))/nq_)/a; rb0=.02237/hh**2*3*H0**2/(8*math.pi*Gs)
def wachs(x,d0,zwei=True):
    def f(la,y):
        a=math.exp(la); H=Hh(a); e=1e-4; dlH=(math.log(Hh(a*(1+e)))-math.log(Hh(a*(1-e))))/(2*e); q=4*math.pi*Gs/3*rb0*a**-3*max(y[0],0)*x*Mpc*a; return [y[1],3*q*(math.sqrt(1+2*b0/q) if zwei else 1)/(x*Mpc*a*H*H)-(2+dlH)*y[1]]
    s=solve_ivp(f,[math.log(1/1091),0],[d0,d0],rtol=1e-7,atol=1e-12,events=lambda la,y:y[0]-1); t=s.t_events[0]; return s.y[0,-1],(math.exp(-t[0])-1 if len(t) else None)
Wx={x:(wachs(x,3e-5),wachs(x,1e-4)) for x in(1,12,30,100)}; print(f"     Newton: {wachs(12,1e-4,False)[0]/1e-4:.0f}-fach. Zwei Seiten, Anfang 3e-5 / 1e-4: "+"; ".join(f"{x} Mpc: "+(f"Unterschied 1 bei z = {u[1]:.1f} / {v[1]:.1f}" if v[1] else f"heute {u[0]:.2f} / {v[0]:.2f}") for x,(u,v) in Wx.items()))
check("einzelne Kugeln mit gleichem Anfang wachsen mit den zwei Seiten genug, fast unabhaengig vom Anfang", Wx[12][1][1]>.5 and abs(Wx[12][0][0]/Wx[12][1][0]-1)<.1)

print("--- 8 Haufen und Bullet Cluster")
y=Gk*.15*6e14/1250.**2/A0; v=math.sqrt(1+1/y); print(f"     Haufen mit 15 % sichtbarer Masse (6e14 Sonnenmassen in 1,25 Mpc): gesamt/sichtbar {v:.1f} statt {1/.15:.1f}")
check("in Haufen reicht das Gleichgewicht nicht", v<.7/.15)
sk=4.41; cd=math.cos(math.radians(55.945)); O=[((35.3-u)*15*cd*sk,(w_+56.3)*sk) for u,w_ in((35.3,-56.3),(30.2,-35.9),(16.0,-35.1),(21.2,-30.0))]   # Hauptgalaxien, Hauptgas, kleine Galaxien, kleines Gas; kpc
Mg,Mst=np.array([5.5,6.6,2.7,5.8])*1e12,np.array([.54,.23,.58,.12])*1e12; n=192; h=24.; x=(np.arange(n)-n/2)*h; X,Y,Z=x[:,None,None]+360,x[None,:,None]+50,x[None,None,:]
beta=lambda o,rc_,b_,rt_:(lambda r2:(1+r2/rc_**2)**(-1.5*b_)*np.exp(-(r2/rt_**2)**2))((X-o[0])**2+(Y-o[1])**2+Z**2)
kreis=lambda q,o:(q.sum(2)*h)[((x+360-o[0])[:,None]**2+(x+50-o[1])[None,:]**2)<=1e4].mean()*np.pi*1e4
Fm=[beta(O[1],200.,.7,1200.),beta(O[3],60.,.7,300.),beta(O[0],120.,.8,900.),beta(O[2],80.,.8,500.)]; lg=lambda f,b_:np.linalg.lstsq(np.array([[kreis(q,o) for q in f] for o in O]),b_,rcond=None)[0]; ww=[*lg(Fm[:2],Mg),*lg(Fm[2:],Mst)]; rho=sum(u*q for u,q in zip(ww,Fm))
k1,k3=2*np.pi*sf.fftfreq(n,h),2*np.pi*sf.rfftfreq(n,h); K=(k1[:,None,None],k1[None,:,None],k3[None,None,:]); K2=K[0]**2+K[1]**2+K[2]**2; K2[0,0,0]=1; ft=lambda q:sf.rfftn(q,workers=2); it=lambda q:sf.irfftn(q,(n,n,n),workers=2)
ph=-4*np.pi*Gk*ft(rho)/K2; ph[0,0,0]=0; g=[it(-1j*k*ph) for k in K]; b=np.sqrt(sum(q*q for q in g))+1e-9; nu=np.sqrt(1+2*AB/b); sch=it(-sum(1j*k*ft(nu*q) for k,q in zip(K,g))/(4*np.pi*Gk))+rho.mean(); Sc=3.0e9; ka=sch.sum(2)*h/Sc
c=ka[1:-1,1:-1]; i=np.argwhere((c>ka[:-2,1:-1])&(c>ka[2:,1:-1])&(c>ka[1:-1,:-2])&(c>ka[1:-1,2:]))+1; sp_=sorted(((ka[u,v_],x[u]+360,x[v_]+50) for u,v_ in i),reverse=True)[:2]; ab2=lambda s,o:math.hypot(s[1]-o[0],s[2]-o[1])
k4=[kreis(sch,o)/(np.pi*1e4)/Sc for o in O]; print("     Bullet Cluster, zwei Seiten und sichtbare Materie: Spitzen des Linsenbilds "+", ".join(f"{min(ab2(s,O[1]),ab2(s,O[3])):.0f} kpc vom Gas und {min(ab2(s,O[0]),ab2(s,O[2])):.0f} kpc von den Galaxien" for s in sp_)+f"; Staerke bei den Galaxien {k4[0]:.2f} und {k4[2]:.2f}, gemessen 0,36 +- 0,06 und 0,20 +- 0,05")
check("Bullet Cluster nicht erklaert: das Linsenbild laege beim Gas statt bei den Galaxien", all(min(ab2(s,O[1]),ab2(s,O[3]))<min(ab2(s,O[0]),ab2(s,O[2])) for s in sp_))
rr=np.geomspace(.5,3000,3000)
def masse(teile):
    def f(R):
        t=0
        for m_,rc_,b_,rt_ in teile: d=(1+rr**2/rc_**2)**(-1.5*b_)*np.exp(-(rr**2/rt_**2)**2); c_=np.concatenate([[0],np.cumsum(4*np.pi*(rr[1:]**2*d[1:]+rr[:-1]**2*d[:-1])/2*np.diff(rr))]); t=t+m_*np.interp(R,rr,c_/c_[-1])
        return t
    return f
def stoff(R,Mv,n_=700,ext=2.):                            # Menge des Stoffs im Gleichgewicht um eine kugelgemittelte Masse
    r=np.geomspace(R[0]/20,R[-1]*ext,n_); Mr=np.maximum.accumulate(np.where(r<R[0],Mv[0]*(r/R[0])**3,np.interp(r,R,Mv))); dM=np.diff(Mr); P=np.zeros(n_)
    for f in(.125,.375,.625,.875): y=r[:-1]*(r[1:]/r[:-1])**f; P+=(np.log((r[:,None]+y)/np.abs(r[:,None]-y))/(2*r[:,None]*y))@dM/4
    p_=A0*P/(8*np.pi); q=-4*np.pi*Gk*r**3*p_*np.gradient(np.log(p_),np.log(r)); W_=np.empty(n_); W_[0]=Gk*Mr[0]
    for i in range(n_-1): W_[i+1]=math.sqrt(max(W_[i]**2+(q[i]+q[i+1])*(r[i+1]-r[i]),0))+Gk*dM[i]
    return r,W_/Gk-Mr
tot=[u*q.sum()*h**3 for u,q in zip(ww,Fm)]; eig=[]
for t,o,i in(([(tot[0],200.,.7,1200.),(tot[2],120.,.8,900.)],O[0],2),([(tot[1],60.,.7,300.),(tot[3],80.,.8,500.)],O[2],3)):
    R=np.geomspace(2,2500,220); r_,MT=stoff(R,np.maximum(masse(t)(R),1e3)); de=np.gradient(MT,r_)/(4*np.pi*r_**2); q=np.interp(np.sqrt((X-o[0])**2+(Y-o[1])**2+Z**2+(h/3)**2),r_,np.maximum(de,0)); eig.append(kreis(q+ww[i]*Fm[i],o)/(np.pi*1e4)/Sc)
print(f"     als mitfliegender Stoff im Gleichgewicht: Staerke der eigenen Spitze {eig[0]:.2f} und {eig[1]:.2f}, also das {eig[0]/.36:.2f}- und {eig[1]/.20:.2f}-fache der gemessenen")
check("auch als mitfliegender Stoff reicht die Menge im Gleichgewicht nicht", eig[0]<.18 and eig[1]<.12)

if "--gross" in sys.argv:
    print("--- Simulationen mit sim_416.c"); np.savetxt("tab_416.txt",np.c_[rt,Mb(rt),pt,rhot,sig2,Mm]); subprocess.run(["gcc","-O3","-march=native","-ffast-math",os.path.join(HIER,"sim_416.c"),"-o","sim_416","-lm"],check=True)
    T=[("Gleichgewicht, ungestoert",1,1,0,10,0,1,1),("0,3-fache Menge, fest",.3,1,0,10,0,1,1),("3-fache Menge, fest",3,1,0,10,0,1,1),("0,03-fache Menge, tau = 10",.03,1,1,10,0,1,1),("0,03-fache Menge, tau = 30",.03,1,1,30,0,1,1),("4-fache Menge, tau = 10",4,1,1,10,0,1,1),
       ("gleichmaessig verteilt, tau = 10",.3,1,1,10,1,1,1),("Galaxie waechst von 0,2 auf 1 in 60 t0, tau = 10",.2,1,1,10,0,.2,60),("nur Waerme, 10 % zu warm",1,1.1,2,10,0,1,1),("nur Waerme, 10 % zu kalt",1,.9,2,10,0,1,1)]
    from concurrent.futures import ThreadPoolExecutor
    def go(e): return [[float(x) for x in l.split()] for l in subprocess.run(["./sim_416","tab_416.txt","40000","100",".01",*map(str,e[1:6]),"1",*map(str,e[6:]),"20"],capture_output=True,text=True,check=True).stdout.splitlines()]
    with ThreadPoolExecutor(os.cpu_count()) as ex: Zr=list(ex.map(go,T))
    print(f"     {'v bei r = 1, 4, 10; Mittel ueber t = 80 bis 100':<52s} Soll {fmt(S)}")
    for e,z in zip(T,Zr): z=np.array(z); print(f"     {e[0]:<52s} Anfang {fmt(z[0,[3,5,6]])}  Ende {fmt(z[z[:,0]>79,:][:,[3,5,6]].mean(0))}")
print(f"\n{n_ok}/{n_all} bestanden"); sys.exit(n_ok!=n_all)
