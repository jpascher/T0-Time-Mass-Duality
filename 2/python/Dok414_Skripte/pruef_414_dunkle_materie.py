#!/usr/bin/env python3
"""Pruefskript zu Dok. 414: Uebergang bei a0, Satz A aus Dok. 409, Ladung des Zeitzyklus.
Messwerte dienen nur dem Vergleich. numpy, scipy, sympy; Laufzeit einige Sekunden."""
import math, sys
import numpy as np, sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq
n_ok = n_all = 0
def check(name, ok, info=""):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok); print(("OK   " if ok else "FEHL ")+name+(f"   [{info}]" if info else ""))
xi=4/30000; c=2.99792458e8; G=6.6743e-11; lamb=3.8615927e-13; Msun=1.98847e30; GMs=1.32712440e20; AU=1.495978707e11; kpc=3.0856776e19
a0=c**2*xi**10/(4*lamb)
print(f"a0 = {a0:.4e} m/s^2")

print("--- 1 Satz A und eine eigene Laenge")
r,k,C=sp.symbols('r k C',positive=True); L=sp.Function('L')(r)
def mond(u):                      # radial: d/dr( r^2 mu(k|u'|) u' ), mu zur Form a^2 = aN^2 + aN a0
    g=sp.diff(u,r); s=k*sp.sqrt(g**2); return sp.diff(r**2*(sp.sqrt(1+4*s**2)-1)/(2*s)*g, r)
def cform(u): return sp.diff(r**2*sp.diff(u,r),r)/r**2+C*sp.diff(u,r)**2
check("a0-Gleichung ist unter ln m -> -ln m ungerade, also dualitaetstreu", sp.simplify((mond(L)+mond(-L)).doit())==0)
check("sie haengt nur von Massenverhaeltnissen ab (ln m -> ln m + const)", sp.simplify((mond(L+C)-mond(L)).doit())==0)
check("ohne eigene Laenge: der Zusatz C|grad ln m|^2 ist gerade und faellt nur mit C = 0 weg", sp.simplify((cform(L)+cform(-L)).doit()-2*C*sp.diff(L,r)**2)==0)

print("--- 2 Uebergang")
nu308=lambda y: math.sqrt(1+1/y)
nuW=lambda y: -1/math.expm1(-math.sqrt(y))
for n,R in (("Merkur",.387),("Erde",1),("Saturn",9.58)):
    aN=GMs/(R*AU)**2; y=aN/a0
    print(f"     {n:7s} y = {y:.2e}: Zusatz Dok. 308 {aN*(nu308(y)-1):.2e}, Windungssumme 10^{(math.log(aN)-math.sqrt(y))/math.log(10):.0f} m/s^2")
aN=GMs/(9.58*AU)**2; zus=aN*(nu308(aN/a0)-1)
check("Dok. 308 gibt im Sonnensystem den festen Zusatz a0/2", abs(zus/(a0/2)-1)<1e-3, f"{zus:.2e}")
check("das ist mehr als das 50-Fache der Schranke 1e-12 fuer Saturn", zus/1e-12>50, f"{zus/1e-12:.0f}")
q=sp.symbols('q',positive=True); n=sp.symbols('n',integer=True,nonnegative=True)
check("Summe ueber Windungen: sum e^{-n s} = 1/(1-e^{-s})", abs(sum(math.exp(-j*.7) for j in range(200))-1/(1-math.exp(-.7)))<1e-12)
s=sp.symbols('s',positive=True)
ser=sp.series(1/(1-sp.exp(-s)),s,0,2).removeO()
check("kleine s: 1/s + 1/2, also a -> sqrt(aN a0) + aN/2", sp.simplify(ser-(1/s+sp.Rational(1,2)+s/12))==0)
check("Saturn: Windungssumme gibt einen Zusatz unter 1e-300", (math.log(aN)-math.sqrt(aN/a0))/math.log(10)<-300)
v=lambda M: (G*M*Msun*a0)**.25/1e3
print(f"     Grenzwerte: DDO 154 {v(3.5e8):.1f} km/s (47), NGC 3198 mit 1,5e10: {v(1.5e10):.0f}, mit 3,4e10: {v(3.4e10):.0f} km/s (150)")
check("aeusserer Grenzfall unveraendert, DDO 154", abs(v(3.5e8)/47-1)<.01)
check("NGC 3198 mit der SPARC-Masse 3,4e10 (M/L = 0,5, Dok. 405) passt auf 3 %", abs(v(3.4e10)/150-1)<.03)

import importlib.util, os
sq=importlib.util.spec_from_file_location("sq",os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","Dok405_Skripte","sparc_dok308_quadratur.py"))
import io, contextlib; S=importlib.util.module_from_spec(sq)
with contextlib.redirect_stdout(io.StringIO()): sq.loader.exec_module(S)
def kurve(D,nu,ml):
    out=[]
    for r_,vo,ev,vg,vd in D:
        vb=vg*abs(vg)+ml*vd**2; y=vb*1e6/(r_*kpc)/a0; out.append((r_,vo,math.sqrt(vb*nu(y))))
    return out
def rms(D,nu,ml): k_=kurve(D,nu,ml); return math.sqrt(sum((p-o)**2 for _,o,p in k_)/len(k_))
for nam,D in (("DDO 154",S.DDO154),("NGC 3198",S.NGC3198)):
    print(f"     {nam}, ganze Kurve, M/L = 0,5: mittlere Abweichung Windungssumme {rms(D,nuW,.5):.1f}, Dok. 308 {rms(D,nu308,.5):.1f} km/s; aeusserster Punkt {kurve(D,nuW,.5)[-1][2]:.0f} gegen {D[-1][1]:.0f}")
check("beide ganzen Kurven: mittlere Abweichung unter 10 km/s ohne Anpassung", max(rms(S.DDO154,nuW,.5),rms(S.NGC3198,nuW,.5))<10)

print("--- 3 Feldgesetz im aeusseren Feld der Milchstrasse: Quadrupol Q2")
ge=2.32e-10; rM=math.sqrt(GMs/a0)
xg,wg=np.polynomial.legendre.leggauss(400)
def Q2(nu,a=a0):
    rM=math.sqrt(GMs/a); e=brentq(lambda y:y*nu(y)-ge/a,1e-4,50); nv=np.vectorize(nu)
    lr=np.linspace(math.log(.02),math.log(3000),3000); R=np.exp(lr)[:,None]; mu=xg[None,:]; sn=np.sqrt(1-mu**2)
    gr=-1/R**2+e*mu; gt=-e*sn; y=np.hypot(gr,gt)
    P2=1.5*mu**2-.5; dP=-3*mu*sn
    f=((nv(y)-1)*(-3*P2*gr+dP*gt)/R**2*R)@wg
    return 1.5*np.trapezoid(f,lr)*a/rM
qW=Q2(nuW); lim,sig=1.6e-27,1.8e-27
print(f"     r_M = {rM/AU:.0f} AE; Q2(Windungssumme) = {qW:.2e} s^-2; Messung (1,6 +- 1,8)e-27")
check("als oertliches Feldgesetz widerspricht die Windungssumme der Cassini-Messung um mehr als 5 sigma", (qW-lim)/sig>5, f"{(qW-lim)/sig:.0f} sigma")
fam=lambda d:(lambda y:(-1/math.expm1(-y**(d/2)))**(1/d))
for d in (1,2,3,4,6): print(f"     schaerferer Uebergang delta = {d}: Q2 = {Q2(fam(d)):.2e}, nu(1) = {fam(d)(1):.3f}")
dm=brentq(lambda d:Q2(fam(d))-(lim+2*sig),1,8)
check("vertraeglich (2 sigma) erst bei viel schaerferem Uebergang", dm>2, f"delta = {dm:.1f}, nu(1) = {fam(dm)(1):.2f} statt {nuW(1):.2f}")

print("--- 4 Ladung des Zeitzyklus")
X,X0,P0,P2,Qc,a_,ep=sp.symbols('X X_0 P_0 P_2 Q a epsilon',positive=True)
P=-P0+P2*(X-X0)**2; PX=sp.diff(P,X); rho=2*X*PX-P
t=sp.symbols('t'); A=sp.Function('A')(t); th=sp.Function('theta')(t); PF=sp.Function('P')
Lag=A**3*(-P0+P2*(sp.diff(th,t)**2-X0)**2)
J=sp.diff(Lag,sp.diff(th,t))
check("Lagrangedichte haengt nicht von theta ab: J = 2 a^3 P_X theta' ist erhalten", sp.diff(Lag,th)==0 and sp.simplify(J-2*A**3*sp.diff(th,t)*PX.subs(X,sp.diff(th,t)**2))==0)
re=sp.expand(sp.series(rho.subs(X,X0*(1+ep)),ep,0,2).removeO())
check("nahe dem Minimum: rho = P0 + 4 P2 X0^2 eps", sp.simplify(re-P0-4*P2*X0**2*ep)==0)
Je=sp.series((2*sp.sqrt(X)*PX).subs(X,X0*(1+ep)),ep,0,2).removeO()
check("J/a^3 = 4 P2 X0^{3/2} eps, also eps ~ a^-3: Konstante plus Staub", sp.simplify(Je-4*P2*X0**sp.Rational(3,2)*ep)==0)
cs=PX/(PX+2*X*sp.diff(P,X,2)); ce=sp.series(cs.subs(X,X0*(1+ep)),ep,0,2).removeO()
check("Schallgeschwindigkeit^2 = eps/2", sp.simplify(ce-ep/2)==0)
# volle Loesung numerisch
eps0=1e-6
def voll(a):
    J0=2*math.sqrt(1+eps0)*2*eps0
    x=brentq(lambda x:2*math.sqrt(x)*2*(x-1)-J0/a**3,1,50); return 2*x*2*(x-1)-(x-1)**2
v1=voll(1); ab=[voll(a)*a**3/v1-1 for a in (.5,.2,.1)]
check("volle Loesung faellt wie a^-3 (Abweichung < 1e-3 bis a = 0,1)", max(map(abs,ab))<1e-3, f"{max(map(abs,ab)):.1e}")
H0=math.pi/2*c*xi**10/lamb; rc=3*H0**2/(8*math.pi*G); rmax=3/(8*math.pi*xi**2)*5.155e96
e0=.276*rc/(4*rmax)
print(f"     Steifigkeit P2 X0^2 = rho_max: eps heute {e0:.1e}, c_s^2 bei a = 1/1100: {e0*1100**3/2:.1e}")
check("mit der Dichtegrenze aus Dok. 412 als Steifigkeit ist c_s^2 bei der Hintergrundstrahlung < 1e-100", e0*1100**3/2<1e-100)

print("--- 5 Anteil im kosmischen Hintergrund")
desi=[(.510,.622,.017),(.706,.892,.021),(.934,1.223,.019),(1.321,1.948,.045),(1.484,2.386,.136),(2.330,4.518,.097)]
def chi2(om):
    E=lambda z:math.sqrt(om*(1+z)**3+1-om)
    return sum(((quad(lambda x:1/E(x),0,z)[0]*E(z)-w)/s_)**2 for z,w,s_ in desi)
OR=9.37e-5
eta=lambda om:quad(lambda a:1/math.sqrt(OR+om*a+(1-om-OR)*a**4),0,1,limit=200)[0]
oms=brentq(lambda o:eta(o)-math.pi,.05,.99); ob=.049
print(f"     nur Baryonen: chi2 = {chi2(ob):.0f}, eta0 H0/c = {eta(ob):.2f}; Halbzyklus: Om = {oms:.3f}, chi2 = {chi2(oms):.1f}, Ladung {oms-ob:.3f}, Verhaeltnis {(oms-ob)/ob:.1f}")
check("gewoehnliche Materie allein ist durch DESI ausgeschlossen", chi2(ob)>100)
check("und erfuellt den Halbzyklus nicht", eta(ob)>1.3*math.pi, f"{eta(ob)/math.pi:.2f} pi")
check("Halbzyklus minus gewoehnliche Materie: 0,276", abs(oms-ob-.276)<.002, f"{oms-ob:.3f}")
obv=brentq(lambda o:eta(o)-2*math.pi,.01,.3); h=H0*3.0856776e22/1e5; obm=.02237/h**2; dob=.00015/h**2
print(f"     voller Umlauf nur mit gewoehnlicher Materie: Om = {obv:.4f}; gemessen omega_b = 0,02237(15) mit h = {h:.3f}: {obm:.4f} +- {dob:.4f}; Verhaeltnis Ladung/gewoehnlich {(oms-obv)/obv:.2f}, Planck {.1200/.02237:.2f}")
check("gewoehnliche Materie allein gaebe fast genau einen vollen Umlauf (Beobachtung, keine Herleitung)", abs(obv/obm-1)<.03, f"{100*(obv/obm-1):+.1f} %")
print(f"\n{n_ok}/{n_all} bestanden"); sys.exit(n_ok!=n_all)
