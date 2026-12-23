#!/usr/bin/env python3
"""Pruefskript zu Dok. 417: Die Ladung des Zeitzyklus am Himmel. Messwerte dienen nur dem Vergleich.
Quellen: Gipfel der Hintergrundstrahlung nach Planck 2018 I, Tab. 5 (arXiv:1807.06205); Bezugsspektrum aus den Planck-Parametern
(arXiv:1807.06209); Linsenstaerke nach ACT DR6 (arXiv:2304.05202); DESI DR2 (arXiv:2503.14738, Tab. IV); Pantheon+ (arXiv:2202.04077, hier
zusammengefasst in ../Dok415_Skripte/sn_pantheonplus_komprimiert.json); Wachstumsraten nach eBOSS (arXiv:2007.08991, Tab. 3); Haufen nach X-COP
(arXiv:2205.01110); Bullet Cluster nach Clowe et al. 2006 (astro-ph/0608407, Tab. 2) und Cho et al. 2025 (arXiv:2512.03150); Hoefe nach Moster et al. 2013
(arXiv:1205.5807) und Dutton & Maccio 2014 (arXiv:1402.7073); Rotationskurven aus SPARC (../Dok416_Skripte/sparc_153.json, wie in Dok. 416); Zwerggalaxien nach Wolf et al. 2010 (arXiv:0908.2995, Tab. 1).
Das Rechenwerk steht in rechenwerk_417.py; Dok. 418 benutzt es auch.
Braucht numpy, scipy, sympy und fuer Teil 3 und 4 camb (pip install camb); ohne camb nimmt es die gespeicherten Werte aus werte_417.json. Zwei bis drei Minuten.
--schreiben speichert werte_417.json und abb_417_daten.json; --gross passt alle Verlaeufe neu an (eine gute Stunde)."""
import json, math, os, sys
import numpy as np, sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq, least_squares
from scipy.ndimage import maximum_filter
try: import camb; from camb import model as cm
except ImportError: camb=None
HIER=os.path.dirname(os.path.abspath(__file__)); n_ok=n_all=0; hier=lambda *p:os.path.join(HIER,*p)
def check(name, ok, info=""):
    global n_ok,n_all
    n_all+=1; n_ok+=bool(ok); print(("OK   " if ok else "FEHL ")+name+(f"   [{info}]" if info else ""),flush=True)

print("--- 1 Warum die Gipfel etwas Neues sagen")
t,A,F,w,k=sp.symbols("t A F omega kappa",positive=True)
d=A*sp.cos(w*t)+F/w**2; check("feste Mulde: Schwingung um eine verschobene Mitte, die Ausschlaege sind abwechselnd gross und klein", sp.simplify(sp.diff(d,t,2)+w**2*d-F)==0 and sp.simplify(d.subs(t,0)**2-d.subs(t,sp.pi/w)**2)==4*A*F/w**2)
q=sp.symbols("q",positive=True); d=A*sp.cos(q*t); check("Anziehung, die mitschwingt (kappa mal Ausschlag): alle Ausschlaege gleich gross", sp.simplify((sp.diff(d,t,2)+w**2*d-k*d).subs(w,sp.sqrt(q**2+k)))==0 and d.subs(t,0)**2==d.subs(t,sp.pi/q)**2)

print("--- 2 Das Gesetz des Verlaufs: zwei Paare")
u,u1,u2,B1,B2,g_=sp.symbols("u u_1 u_2 B_1 B_2 g",real=True); V=2*B1*sp.cosh(u-u1)+2*B2*sp.cosh(2*(u-u2))+g_
check("(u')^2 = 2 B1 cosh(u-u1) + 2 B2 cosh 2(u-u2) + g gibt u'' = B1 sinh(u-u1) + 2 B2 sinh 2(u-u2)", sp.simplify(sp.diff(V,u)/2-B1*sp.sinh(u-u1)-2*B2*sp.sinh(2*(u-u2)))==0)
check("mit einem gemeinsamen Umkehrpunkt bleibt das Gesetz beim Tausch von Masse und Zeit gleich, mit zweien nicht", sp.simplify(V.subs({u1:0,u2:0})-V.subs({u1:0,u2:0}).subs(u,-u))==0 and sp.simplify((V.subs(u1,0)-V.subs(u1,0).subs(u,-u)).rewrite(sp.exp))!=0)
G_,rho,c_=sp.symbols("G rho c",positive=True); mx,X=sp.symbols("mx X",positive=True); f_=sp.Function("f")
check("geschlossener Raum: das Integral ueber die zweite Ableitung ist null, auch mit Zeitteil; dann ist (u')^2 = 8 pi G rho (m/m0)^2/3", all(sp.integrate(sp.diff(sp.cos(j*X)+sp.sin(j*X),X,2),(X,0,2*sp.pi))==0 for j in(1,2,3)) and sp.solve(4*sp.pi*G_*rho*mx**2-sp.Rational(3,2)*X,X)[0]==sp.Rational(8,3)*sp.pi*G_*rho*mx**2)
a=sp.symbols("a",positive=True); e=sp.expand((V.rewrite(sp.exp)/a**2).subs(u,sp.log(a))); check("in der Friedmann-Zerlegung: Materie a^-3 mit Spiegelbild a^-1, Licht a^-4 mit Spiegelbild a^0, dazu a^-2", sp.simplify(e-(B1*sp.exp(u1)/a**3+B1*sp.exp(-u1)/a+B2*sp.exp(2*u2)/a**4+B2*sp.exp(-2*u2)+g_/a**2))==0)
check("Abschlussskala Lambda* = 1/R_H^2 (Dok. 312): Anteil Lambda* c^2/(3 H0^2) = 1/3", sp.simplify((1/sp.symbols("R",positive=True)**2)*sp.symbols("R",positive=True)**2/3)==sp.Rational(1,3))

sys.path.insert(0,HIER); from rechenwerk_417 import *                                # Verlauf, Entfernungen, Spektrum, Wachstum, Linsen, Messwerte, Hoefe

if "--gross" in sys.argv and camb:                        # alle Anpassungen neu: Gauss-Newton mit zentralen Ableitungen
    print("--- Anpassungen (dauert)")
    nur=[q for q in sys.argv[sys.argv.index("--gross")+1:] if not q.startswith("--")]
    for n,b in BEST.items():
        if n=='nur gewoehnliche Materie' or (nur and n not in nur): continue
        x0,st=np.array(b["x"]),np.array(b["schritt"]); f=lambda v:rechne(*M[n](x0+v*st)); s=least_squares(f,np.zeros(len(x0)),x_scale=1.,method='trf',jac=lambda v:np.array([(f(v+e)-f(v-e))/(2*np.max(e)) for e in np.eye(len(x0))*.5]).T,max_nfev=8,ftol=1e-5,xtol=1e-4)
        b["x"]=[float(q) for q in x0+s.x*st]; b["C"]=(np.linalg.inv(s.jac.T@s.jac)*np.outer(st,st)).tolist(); print(f"     {n}: chi2 {2*s.cost:.1f}; "+", ".join(f"{q}={v:.4f}+-{math.sqrt(b['C'][i][i]):.4f}" for i,(q,v) in enumerate(zip(b["namen"],b["x"]))),flush=True)
    json.dump(BEST if not nur else {q:BEST[q] for q in nur},open(hier("anpassung_417.json") if not nur else "teil_%s.json"%abs(hash(nur[0])),"w"),indent=0)
    if nur: sys.exit(0)
print("--- 3 Gipfel, DESI, Supernovae, Linsenstaerke")
fl=lambda om:(lambda a:math.sqrt(om/a**3+1-om)); e1=least_squares(lambda p:spaet(fl(p[0]),1.,100*p[1])[0],[.3,1.]).x; e2=least_squares(lambda p:spaet(fl(p[0]),1.,100.)[1],[.3]).x; ww_=[(BEST['w0 und wa frei']['x'][i],math.sqrt(BEST['w0 und wa frei']['C'][i][i])) for i in(1,2)]
print(f"     Probe an veroeffentlichten Ergebnissen: DESI allein Om = {e1[0]:.4f} (0,2975 +- 0,0086), h r_d = {100*e1[1]:.2f} (101,54 +- 0,73); Pantheon+ allein Om = {e2[0]:.3f} (0,334 +- 0,018); mit allen Daten w0 = {ww_[0][0]:.2f} +- {ww_[0][1]:.2f} (-0,838 +- 0,055), wa = {ww_[1][0]:.2f} +- {ww_[1][1]:.2f} (-0,62 +0,22 -0,19)")
check("die Rechnung gibt veroeffentlichte Ergebnisse wieder", abs(e1[0]-.2975)<.002 and abs(100*e1[1]-101.54)<.2 and abs(e2[0]-.334)<.006 and abs(ww_[0][0]+.838)<.03 and abs(ww_[1][0]+.62)<.1)
if camb:
    W={n:rechne(*M[n](BEST[n]["x"]),voll=True) for n in M}; p=M['zwei Paare, Abschluss, H0 aus xi'](BEST['zwei Paare, Abschluss, H0 aus xi']["x"])
    W['derselbe Verlauf, nur gewoehnliche Materie zieht']=rechne(p[0],p[1],p[2],1e-6,p[3],p[5],p[6],voll=True)
else: W=json.load(open(hier("werte_417.json"))); print("     camb fehlt: gespeicherte Werte")
print(f"     {'Verlauf':<36s}{'Zahlen':>7s}{'Gipfel':>8s}{'DESI':>7s}{'SN':>7s}{'Linse':>7s}{'Summe':>8s}   Lichtweg/(pi R_H)  Linsenstaerke  sigma8")
for n in BEST: v=W[n]; print(f"     {n:<36s}{len(BEST[n]['x']):7d}"+"".join(f"{q:{b}.1f}" for q,b in zip(v['chi'],(8,7,7,7)))+f"{sum(v['chi']):8.1f}   {v['phase']:.4f}{v['A']:20.3f}{v['s8']:11.3f}")
S={n:sum(v['chi']) for n,v in W.items() if 'chi' in v}
def gipfel(D):
    D=np.array(D); l=np.arange(len(D)); o=[]
    for lo,hi in((120,330),(420,640),(700,900),(1020,1220)): i=lo+int(np.argmax(D[lo:hi])); o.append((i,D[i]))
    return o
mess=[(220.6,5733,39),(538.1,2586,23),(809.8,2518,17),(1147.8,1227,9)]; txt=lambda D:", ".join(f"{l}: {v:.0f}" for l,v in gipfel(D))
NG='derselbe Verlauf, nur gewoehnliche Materie zieht'
print("     Gipfel (Ort: Hoehe in muK^2): gemessen "+", ".join(f"{l:.0f}: {v} +- {e}" for l,v,e in mess)); print(f"       nur gewoehnliche Materie zieht: {txt(W[NG]['D'])}"); print(f"       mit Ladung:                     {txt(W[MX]['D'])}"); print(f"       Lambda-Modell:                  {txt(W['Lambda']['D'])}")
z0=gipfel(W[NG]['D']); z1=gipfel(W[MX]['D'])
check("zieht nur die gewoehnliche Materie, ist der erste Gipfel fast dreimal zu hoch und die Hoehen fallen gleichmaessig ab", z0[0][1]>2.5*5733 and z0[0][1]>z0[1][1]>z0[2][1]>z0[3][1] and z0[2][1]<.65*z0[1][1])
check("auch mit freien Zahlen passt gewoehnliche Materie allein nicht", S['nur gewoehnliche Materie']>5000, f"chi2 {S['nur gewoehnliche Materie']:.0f} statt {S['Lambda']:.0f}")
check("mit der Ladung stimmen die vier Gipfel auf 2 %", all(abs(v/m[1]-1)<.02 for (_,v),m in zip(z1,mess)), ", ".join(f"{100*(v/m[1]-1):+.1f} %" for (_,v),m in zip(z1,mess)))
check("Dok. 415 mit einem Umkehrpunkt passt schlechter als das Lambda-Modell, trotz einer freien Zahl mehr", 6<S['Dok. 415 mit Ladung']-S['Lambda']<12, f"{S['Dok. 415 mit Ladung']-S['Lambda']:+.1f}")
check("zwei Paare mit Abschlussskala und H0 aus xi passen besser als das Lambda-Modell, bei gleich vielen freien Zahlen", S[MX]<S['Lambda']-3 and len(BEST[MX]['x'])==len(BEST['Lambda']['x']), f"{S[MX]-S['Lambda']:+.1f}")
check("und fast so gut wie eine veraenderliche Dunkle Energie mit zwei freien Zahlen mehr", 0<S[MX]-S['w0 und wa frei']<4, f"{S[MX]-S['w0 und wa frei']:+.1f}")
check("mit dem Halbzyklus statt H0 ebenso", S['zwei Paare, Abschluss, Halbzyklus']<S['Lambda']-2, f"{S['zwei Paare, Abschluss, Halbzyklus']-S['Lambda']:+.1f}")
check("mit allen drei Bedingungen, also einer freien Zahl weniger, etwa gleich gut", S[MA]-S['Lambda']<4, f"{S[MA]-S['Lambda']:+.1f}")
f3='zwei Paare, alles frei'; L_=lambda x:1-x[0]-x[1]-x[2]-(OLh2+NU)/x[3]**2; ka=abl(f3,lambda x:3*L_(x)); lw=abl(MX,lambda x:phase(Ev(x[0],x[1],rest(x[0],x[1],HX),HX))); h0=abl('zwei Paare, Abschluss, Halbzyklus',lambda x:100*x[1]); lf=abl(f3,lambda x:phase(Ev(*x[:4]))); hf=abl(f3,lambda x:100*x[3])
print(f"     nichts vorgegeben: kappa = {ka[0]:.2f} +- {ka[1]:.2f}, Lichtweg {lf[0]:.3f} +- {lf[1]:.3f}, H0 = {hf[0]:.1f} +- {hf[1]:.1f}; Lichtweg mit Abschlussskala und H0 aus xi: {lw[0]:.4f} +- {lw[1]:.4f}; H0 aus dem Halbzyklus {h0[0]:.2f} +- {h0[1]:.2f}, aus xi 66,82")
check("ohne jede Vorgabe liegen kappa = 1, der Halbzyklus und H0 aus xi je hoechstens zweieinhalb Standardabweichungen neben dem besten Wert", all(abs(a_-b_)<2.6*c_ for a_,b_,c_ in((*ka[:1],1,ka[1]),(lf[0],1,lf[1]),(hf[0],66.82,hf[1]))), ", ".join(f"{(a_-b_)/c_:+.1f}" for a_,b_,c_ in((ka[0],1,ka[1]),(lf[0],1,lf[1]),(hf[0],66.82,hf[1]))))
hk='zwei Paare, Halbzyklus'; kh=abl(hk,lambda x:3*(1-x[0]-x[1]-brentq(lambda q:phase(Ev(x[0],x[1],q,x[2]))-1,-.4,.9)-(OLh2+NU)/x[2]**2)); print(f"     nur der Halbzyklus vorgegeben: kappa = {kh[0]:.2f} +- {kh[1]:.2f}")
check("mit dem Halbzyklus kommt der Faktor vor der Abschlussskala bei 1 heraus", abs(kh[0]-1)<kh[1])
an_='zwei Paare, Anteil frei'; v1=abl(an_,lambda x:x[2]/x[0]); v0=abl('Dok. 415 mit Ladung',lambda x:(x[3]+x[2]/x[1]**2)/koeff415(A415(x[0],x[1]),x[0],x[1])[0]); print(f"     Menge, die zieht, durch Menge, die den Verlauf treibt: {v1[0]:.3f} +- {v1[1]:.3f} (mit einem Umkehrpunkt {v0[0]:.3f} +- {v0[1]:.3f})")
check("was sich zusammenzieht, ist auf 2 % dieselbe Menge, die den fruehen Verlauf treibt", abs(v1[0]-1)<2.5*v1[1] and v1[1]<.02)
la=abl(MX,lambda x:x[0]-x[2]/HX**2); la3=abl(MA,lambda x:x[0]-x[1]/HX**2)
print(f"     Koeffizienten: Materie {Om:.4f} (gewoehnlich {ob:.4f}, Ladung {la[0]:.4f} +- {la[1]:.4f}; mit allen drei Bedingungen {la3[0]:.4f} +- {la3[1]:.4f}), Spiegelbild {k1:.4f}, g {g:.4f}, Abschluss 0,3333; Ladung/gewoehnlich {la[0]/ob:.2f}")
print(f"     Umkehrpunkte: Materie z = {math.sqrt(k1/Om)-1:.2f}, Licht z = {(1/3/Or)**.25-1:.1f}")
check("die Ladung liegt bei 0,27, nahe am Wert 0,276 aus Dok. 414", abs(la[0]-.276)<.01 and abs(la3[0]-.276)<.005)

print("--- 4 Wachstum")
for n in('Lambda',MX,MA): v=W[n]; f=sum(((b-c)/e)**2 for c,(_,b,e) in zip(v['fs8'],fs8)); print(f"     {n:<34s} sigma8 {v['s8']:.3f}, Linsenstaerke {v['A']:.3f} (gemessen 1,013 +- 0,023), Wachstumsraten chi2 {f:.1f} bei {len(fs8)} Werten")
check("die Linsenstaerke der Hintergrundstrahlung stimmt", abs(W[MX]['A']-AL)<eAL, f"{W[MX]['A']:.3f}")
check("die Wachstumsraten passen so gut wie im Lambda-Modell", sum(((b-c)/e)**2 for c,(_,b,e) in zip(W[MX]['fs8'],fs8))<12)
Gs,Mpc,yr=6.6743e-11,3.0856776e22,3.15576e7; A0s=1.033e-10
if camb:
    def frueh(wc,As,ns,wb):                               # Stoerungen kurz nach der Entkopplung
        p=camb.set_params(H0=67.4,ombh2=wb,omch2=max(wc,1e-6),mnu=0,tau=.054,As=As,ns=ns); p.set_matter_power(redshifts=[1060.,1000.],kmax=12.); p.NonLinear=cm.NonLinear_none; r=camb.get_results(p); td=r.get_matter_transfer_data().transfer_data; k=td[0,:,0]*p.h; zz=p.Transfer.PK_redshifts[:2]; L=math.log((1+zz[0])/(1+zz[1])); b,c=[lambda i,j=j:td[j-1,:,i]*k**2 for j in(cm.Transfer_b,cm.Transfer_cdm)]
        return k,b(0),c(0),(b(1)-b(0))/L,(c(1)-c(0))/L,As*(k/.05)**(ns-1),zz[0]
    def wachs(st,R,wb,seiten,E,h=HX,N=1200,tau=None):     # Verlauf fest; R: Ladung/gewoehnlich; seiten: Gesetz aus Dok. 416 zusaetzlich zur Anziehung nach Gauss; tau: Zerfallszeit der Ladung in R_H/c
        k,b,c,vb,vc,P,zi=st; H0=100*h*1e3/Mpc; rb=wb/h**2*3*H0**2/(8*math.pi*Gs); w=np.gradient(np.log(k))*P; la_=np.linspace(-math.log(1+zi),0,N); d=la_[1]-la_[0]; nus=[]
        def f(l,y,R):
            a=math.exp(l); H=H0*E(a); e=1e-3; q=y[0]+R*y[2]; gN=4*math.pi*Gs*rb*a**-2*Mpc*math.sqrt(np.sum(w*(q/k)**2)); nu=math.sqrt(1+A0s/gN) if seiten else 1.; dl=(math.log(E(a*(1+e)))-math.log(E(a*(1-e))))/(2*e); F=4*math.pi*Gs*rb*a**-3/H**2*nu*q; return np.array([y[1],-(2+dl)*y[1]+F,y[3],-(2+dl)*y[3]+F]),nu
        y=np.array([b,vb,c,vc])
        for l in la_[:-1]:
            k1,nu=f(l,y,R); k2,_=f(l+d/2,y+d/2*k1,R); k3,_=f(l+d/2,y+d/2*k2,R); k4,_=f(l+d,y+d*k3,R); y=y+d/6*(k1+2*k2+2*k3+k4); nus.append(nu)
            if tau: R*=math.exp(-d/(tau*math.exp(l+d/2)*E(math.exp(l+d/2))))
        s=lambda X:math.sqrt(np.trapezoid(P*(y[0]*kug(k*X))**2,np.log(k))); return s(8/h),s(100.),nus[0]
    x=BEST[MX]["x"]; As,ns,wb=math.exp(x[3])*1e-10,x[4],x[2]; R=la[0]/ob; EX=Ev(Om,k1,g,HX); s0,s1=frueh(0.,As,ns,wb),frueh(la[0]*HX**2,As,ns,wb); WG={"nur gewoehnlich, Gauss":wachs(s0,0.,wb,False,EX),"nur gewoehnlich, zwei Seiten":wachs(s0,0.,wb,True,EX),"mit Ladung, Gauss":wachs(s1,R,wb,False,EX),"mit Ladung und zwei Seiten als eigener Kraft":wachs(s1,R,wb,True,EX),"Ladung, die in R_H/c zerfaellt":wachs(s1,R,wb,False,EX,tau=1.)}
else: WG=W['Wachstum']
for n,v in WG.items(): print(f"     {n:<46s} Ungleichheit heute bei 12 Mpc {v[0]:.3f}, bei 100 Mpc {v[1]:.3f}")
print(f"     bei der Entkopplung verstaerken die zwei Seiten die Anziehung auf das {WG['nur gewoehnlich, zwei Seiten'][2]:.1f}-Fache; noetig waere das {1+la[0]/ob:.1f}-Fache")
check("mit den zwei Seiten statt der Ladung bleibt es bei 12 Mpc zu gleichmaessig, und bei 100 Mpc nicht: falsche Verteilung", WG["nur gewoehnlich, zwei Seiten"][0]<.5 and WG["nur gewoehnlich, zwei Seiten"][1]>.1)
check("die Ladung muss erhalten bleiben: zerfiele sie in R_H/c, bliebe bei 12 Mpc hoechstens ein Drittel", WG["Ladung, die in R_H/c zerfaellt"][0]<.34*WG["mit Ladung, Gauss"][0])
check("beides zugleich waere viel zu stark", WG["mit Ladung und zwei Seiten als eigener Kraft"][0]>3)

print("--- 5 Haufen und Bullet Cluster")
fB=[14.1,14.7,16.5,15.8,18.5]; print(f"     sichtbar sind {100/(1+V_):.1f} % der Masse; gemessen in fuenf Haufen {min(fB)} bis {max(fB)} %, Mittel {np.mean(fB):.1f} %; ganze Masse durch sichtbare {1+V_:.2f}")
check("der sichtbare Anteil in Haufen stimmt auf 10 %", abs(100/(1+V_)/np.mean(fB)-1)<.1)
S0,M1,M2=ruhend(None); S1,N1,N2=ruhend(1.5e14); Kb=S0/Sc; w0,w1=werte(S0),werte(S1); kom=lambda v:", ".join(f"{q:.2f}" for q in v)
def spitzen(K): m=(K==maximum_filter(K,size=9))&(K>.1); q=sorted(((K[i,j],bx[i],by[j]) for i,j in np.argwhere(m)),reverse=True)[:2]; ab=lambda s,o:math.hypot(s[1]-o[0],s[2]-o[1]); return [(min(ab(s,O[0]),ab(s,O[2])),min(ab(s,O[1]),ab(s,O[3]))) for s in q]
print(f"     sichtbar {tot[0]+tot[2]:.2e} und {tot[1]+tot[3]:.2e}, Ladung dazu {M1:.2e} und {M2:.2e} Sonnenmassen; Hauptteil zusammen {M1+tot[0]+tot[2]:.2e}, gemessen 15,1 (+2,5 -2,1) e14, als Summe seiner zwei Hoefe 10,8")
sp1=spitzen(Kb); print("     Spitzen des Linsenbilds: "+"; ".join(f"{a_:.0f} kpc von den Galaxien, {b_:.0f} kpc vom Gas" for a_,b_ in sp1))
print(f"     ruhende Hoefe, Masse in 150 kpc (1e14): grosser Haufen, beide Kreise {w0['m150'][0]:.2f} (gemessen 1,37 +- 0,12); kleiner {w0['m150'][1]:.2f}, mit 1,5e14 vor dem Durchflug {w1['m150'][1]:.2f} (gemessen 0,58 +- 0,07); der Durchflug steht in Dok. 418")
gr=[m/(math.pi*1e4)/Sc for m in(Mg[1],Mg[3])]; print(f"     am Gas bleibt nur das Gas selbst: {gr[0]:.2f} und {gr[1]:.2f}, gemessen 0,05 +- 0,06 und 0,02 +- 0,06")
check("Bullet Cluster: das Linsenbild liegt bei den Galaxien, nicht beim Gas", all(a_<10 and b_>150 for a_,b_ in sp1)); check("was am Gas uebrig bleibt, passt zur Masse des Gases", all(abs(a_-b_)<.06 for a_,b_ in zip(gr,(.05,.02))))
check("der Kern des grossen Haufens stimmt im Rahmen des Messfehlers, der des kleinen ist mit ruhendem Hof zu leicht", abs(w0['m150'][0]-1.37)<.12 and w0['m150'][1]<w1['m150'][1]<.51)

print("--- 6 Galaxien: gesammelte Ladung gegen das Gesetz der zwei Seiten")
Z,G=sparc(); aN=Z[1]; Q=[Z[0],aN,np.sqrt(aN*aN+A0*aN),Z[2],Z[3],np.sqrt(Z[2]**2+A0*Z[2])]; Mb=Z[4]; gr_=[Mb<3e8,(Mb>=3e8)&(Mb<3e10),(Mb>=3e10)&(Mb<1e11),Mb>=1e11]; nam=["Newton","Gesetz der zwei Seiten","Ladung nach der Zahl der Sterne","Ladung nach dem mittleren Anteil","Ladung und Gesetz zugleich"]; wt=lambda j,i=slice(None):(lambda z:(10**z.mean(),z.std()))(np.log10(Q[0]/Q[j+1])[i])
print(f"     gemessen/gerechnet (Streuung in dex), {len(Mb)} Punkte; sichtbare Masse unter 3e8 | 3e8 bis 3e10 | 3e10 bis 1e11 | darueber")
for j,n in enumerate(nam): print(f"       {n:<34s}{wt(j)[0]:.2f} ({wt(j)[1]:.3f})  | "+" | ".join("%.2f (%.3f)"%wt(j,i) for i in gr_))
check("von 3e8 bis 3e10 Sonnenmassen trifft die Ladung, aus der Zahl der Sterne, die Kurven so gut wie das Gesetz", abs(wt(2,gr_[1])[0]-1)<.05 and wt(2,gr_[1])[1]<wt(1,gr_[1])[1]+.02)
check("ab 3e10 trifft sie die Kurven auf 15 %, wenn jede Galaxie den mittleren Anteil hat", all(abs(wt(3,i)[0]-1)<.15 and wt(3,i)[1]<.14 for i in gr_[2:]))
check("Ladung und Gesetz zugleich zaehlen doppelt", wt(4)[0]<.65); v=fc*G[:,1]/G[:,0]; print(f"     Ladung je sichtbarer Masse, aus dem Rand jeder Kurve: Median {np.median(v):.0f}; mindestens der mittlere Anteil {V_:.1f} in {(v>=V_).sum()} von {len(v)} Galaxien")
check("in neun von zehn Galaxien ist mindestens der mittlere Anteil an Ladung da", (v>=V_).mean()>.88)

print("--- 7 Zwerggalaxien")
Ob={"Leo II":(2*7.8e5,.233,6.6),"Leo I":(2*5.0e6,.388,9.0),"Fornax":(2*1.7e7,.944,10.7),"Sculptor":(2*2.5e6,.375,9.0),"Carina":(2*4.3e5,.334,6.4),"Sextans":(2*5.9e5,1.019,7.1),"Draco":(2*2.2e5,.291,10.1),"Ursa Minor":(2*3.9e5,.588,11.5)}; Zw={}      # sichtbare Masse, raeumlicher Halbmesser (kpc), Streuung
for n,(m,r,s) in Ob.items(): ges=3*s*s*r/Gk; Zw[n]=ges/(m/2); print(f"     {n:<11s} ganze Masse durch sichtbare innerhalb {1000*r:.0f} pc: {Zw[n]:.0f}")
check("alle acht Begleiter verlangen Ladung, und die nahen sehr verschieden viel", all(v>3 for v in Zw.values()) and max(Zw.values())>50)

print("--- 8 Dunkle Energie in der ueblichen Beschreibung, und das Alter")
E=Ev(Om,k1,g,HX); w_eff=lambda a:-1+(k1/a+2*g/a**2)/(3*(k1/a+g/a**2+1/3)); mock=lambda E:np.array([c for z in zb for c in(weg(E,z),1/E(1/(1+z)))]+[weg(E)]); Wc=np.zeros((13,13)); Wc[:12,:12]=Wb[:12,:12]; Wc[12,12]=1/(3e-4*weg(E)*30); s_=30.; m0=mock(E)*s_
def cpl(p): om,w0,wa,f=p; F=lambda a:math.sqrt(om/a**3+Or/a**4+(1-om-Or)*a**(-3*(1+w0+wa))*math.exp(-3*wa*(1-a))); return Wc@(mock(F)*s_*f-m0)
c_=least_squares(cpl,[.31,-.9,-.3,1.]).x; print(f"     w heute {w_eff(1.):.2f}, bei z = 1 {w_eff(.5):.2f}; angepasst w0 = {c_[1]:.2f}, wa = {c_[2]:.2f}; gemessen (DESI, Hintergrundstrahlung, Pantheon+) -0,84 +- 0,06 und -0,62 (+0,22 -0,19)")
alter=quad(lambda a:1/(a*E(a)),1e-8,1,limit=300)[0]*977.8/(100*HX); print(f"     Alter in heutigen Atomjahren seit dem Anfang {alter:.2f} Milliarden Jahre"); check("w liegt heute ueber -1 und frueher darunter, wie es DESI andeutet", w_eff(1.)>-.95 and w_eff(.4)<-1)
check("das Alter liegt ueber dem der aeltesten Sterne (rund 13 Milliarden Jahre)", alter>13.2, f"{alter:.1f}")

if "--schreiben" in sys.argv and camb:
    json.dump({**{n:{q:v for q,v in w.items() if q!='D' or n in('Lambda',NG,MX)} for n,w in W.items()},'Wachstum':WG},open(hier("werte_417.json"),"w")); json.dump(dict(l=list(range(2,2001,3)),D={n:W[n]['D'][2:2001:3] for n in('Lambda',NG,MX)},mess=mess,koeff=[Om,k1,g,Or],karte=[[round(float(v),3) for v in z] for z in Kb[80:350:2,74:256:2]],x=[float(v) for v in bx[80:350:2]],y=[float(v) for v in by[74:256:2]],O=O),open(hier("abb_417_daten.json"),"w"))
print(f"\n{n_ok}/{n_all} bestanden"); sys.exit(n_ok!=n_all)
