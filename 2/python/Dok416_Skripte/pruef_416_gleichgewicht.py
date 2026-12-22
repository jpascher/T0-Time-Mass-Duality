#!/usr/bin/env python3
"""Pruefskript zu Dok. 416: Galaxien im Gleichgewicht.
Messwerte dienen nur dem Vergleich: Rotationskurven aus SPARC (Lelli, McGaugh, Schombert 2016, arXiv:1606.09251; hier die
153 Galaxien mit Guete < 3 und Neigung >= 30 Grad, sparc_153.json: Radius, v, Fehler, v_Gas, v_Scheibe, v_Bulge, Flaechenhelligkeit).
numpy, scipy, sympy; rund eine Minute. Mit --gross rechnet es die Tabelle der Simulationen mit sim_416.c nach (gcc noetig,
einige Minuten)."""
import json, math, os, subprocess, sys
import numpy as np, sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.special import i0, i1, k0, k1
HIER=os.path.dirname(os.path.abspath(__file__)); n_ok=n_all=0
def check(name, ok, info=""):
    global n_ok,n_all
    n_all+=1; n_ok+=bool(ok); print(("OK   " if ok else "FEHL ")+name+(f"   [{info}]" if info else ""))

print("--- 1 Gleiche Kraft auf jede Kugel")
r,M,G,F,g0,th=sp.symbols("r M G F g0 theta",positive=True)
w=sp.sqrt((G*M)**2+2*G*F*r**2); a=w/r**2; p=F/(4*sp.pi*r**2); rho=-sp.diff(p,r)/a
check("Druck p = F/(4 pi r^2) im Gleichgewicht mit der eigenen Schwerkraft des Mediums loest die Feldgleichung", sp.simplify(sp.diff(w,r)-4*sp.pi*G*r**2*rho)==0)
aN=G*M/r**2
check("daraus folgt a^2 = a_N^2 + a_N a0 mit a0 = 2F/M", sp.simplify(a**2-aN**2-aN*2*F/M)==0)
check("Streuung der Geschwindigkeiten: p/rho = r a/2; aussen konstant, also ueberall gleich warm", sp.simplify(p/rho-r*a/2)==0 and sp.limit(r*a,r,sp.oo)==sp.sqrt(2*G*F))
# Kraft eines aeusseren Feldes g0 auf die Masse: Spannungen des Schwerefeldes durch jede Kugel (gemischter Anteil)
gr=-G*M/r**2; gz=g0; c=sp.cos(th)
Tzr=(gr*c*(gz*c)+gz*gr-c*(gr*gz*c))/(4*sp.pi*G)          # T_zr = (g_z g_r - n_z g.g/2)/(4 pi G), nur Glieder mit M*g0
kr=sp.integrate(Tzr*2*sp.pi*r**2*sp.sin(th),(th,0,sp.pi))
check("ein aeusseres Feld zieht mit M g0 an der Masse; diese Kraft geht unveraendert durch jede Kugel", sp.simplify(sp.Abs(kr)-M*g0)==0 and sp.diff(sp.simplify(kr),r)==0)
wN,wb,x=sp.symbols("w_N w_b x",positive=True); ab=sp.symbols("a_b",positive=True)
P=2*sp.sqrt(wN*wb)
check("p = a_N a_bg/(4 pi G) ist das gemischte Glied der Feldenergie: (Wurzel w_N + Wurzel w_bg)^2 = w_N + w_bg + p", sp.expand((sp.sqrt(wN)+sp.sqrt(wb))**2)-wN-wb-P==0 and sp.simplify(P.subs({wN:aN**2/(8*sp.pi*G),wb:ab**2/(8*sp.pi*G)})-aN*ab/(4*sp.pi*G))==0)
check("p bleibt beim Tausch von Masse- und Zeitseite gleich", sp.simplify(P-P.subs({wN:wb,wb:wN},simultaneous=True))==0)

print("--- 2 Simulation: Stellt sich das Gleichgewicht ein? (Einheiten G = M = a0 = 1)")
b=.5; rmax=40.; rt=np.geomspace(.02,rmax,1600); Mb=lambda r:r**3/(r*r+b*b)**1.5; rho_b=lambda r:3/(4*np.pi*b**3)*(1+r*r/b**2)**-2.5
def psoll(r):                                             # jede Masse drueckt mit F = m a0/2; Summe ueber alle
    f=lambda s:(lambda y:4*np.pi*y**3*rho_b(y)*math.log((r+y)/abs(r-y))/(2*r*y))(math.exp(s)); L=math.log(r)
    return sum(quad(f,u,v,limit=200)[0] for u,v in((-14,L),(L,L+3),(L+3,9)))/(8*np.pi)
rc=np.geomspace(.02,rmax,160); lp=PchipInterpolator(np.log(rc),np.log([psoll(q) for q in rc])); pt=np.exp(lp(np.log(rt))); dp=lp(np.log(rt),1)*pt/rt
q_=4*np.pi/3; kk=-dp[0]/rt[0]; r0_=(-q_*rho_b(0)+math.sqrt((q_*rho_b(0))**2+4*q_*kk))/(2*q_)
s=solve_ivp(lambda r,w:[4*np.pi*r*r*rho_b(r)-4*np.pi*r**4*np.interp(r,rt,dp)/w[0]],[rt[0],rmax],[q_*(rho_b(0)+r0_)*rt[0]**3],t_eval=rt,rtol=1e-9,atol=1e-14).y[0]
at=s/rt**2; rhot=-dp/at; sig2=pt/rhot; Mm=s-Mb(rt); vsoll=lambda r:float(np.interp(r,rt,np.sqrt(at*rt)))
check("fuer eine ausgedehnte sichtbare Masse gibt es ein Gleichgewicht mit ueberall positiver Dichte", bool(np.all(rhot>0)))
def lauf(fM,fS=1.,mode=0,tau=10.,te=60.,mb0=1.,tw=1.,N=6000,dt=.02,seed=1):
    g=np.random.default_rng(seed); lr=np.log(rt); R=np.exp(g.uniform(np.log(.02),np.log(rmax),N)); L=np.log(R)
    m=fM*4*np.pi*R**3*np.interp(L,lr,rhot)*np.log(rmax/.02)/N; sd=np.sqrt(np.interp(L,lr,sig2)*fS); vr=sd*g.normal(size=N); vt=sd*np.hypot(g.normal(size=N),g.normal(size=N))
    nb=160; l0=np.log(.02); dl=(np.log(rmax)-l0)/nb; nq=30; lq=np.log(.1); ql=(np.log(rmax)-lq)/nq; eq=np.exp(lq+ql*np.arange(nq+1)); V=4*np.pi/3*np.diff(eq**3); pe=np.interp(np.log(np.sqrt(eq[1:]*eq[:-1])),lr,pt)
    mbt=Mb(rt); t=0.; fb=mb0; Q=np.zeros(nq); rs=np.array([1.,4.,10.]); aus=[]
    def innen(R,m):
        k=np.clip(((np.log(np.maximum(R,.02))-l0)/dl),0,nb-1e-9); H=np.bincount(k.astype(int),m,nb); C=np.concatenate([[0],np.cumsum(H)]); return k,C
    for st in range(int(round(te/dt))):
        for h in (0,1):
            X=R+vr*dt/2; Y=vt*dt/2; q=np.hypot(X,Y); vr,vt=(vr*X+vt*Y)/q,np.abs(vt*X-vr*Y)/q; R=q; i=R>rmax; R[i]=2*rmax-R[i]; vr[i]=-np.abs(vr[i])
            if h==0:
                k,C=innen(R,m); ki=k.astype(int); vr-=(C[ki]+(k-ki)*(C[ki+1]-C[ki])+fb*np.interp(np.log(np.maximum(R,.02)),lr,mbt))/R**2*dt
        if mode:
            if st%5==0:
                k=((np.log(np.maximum(R,.1))-lq)/ql).astype(int); j=(R>.1)&(k<nq); Pm=np.bincount(k[j],(m*(vr**2+vt**2)/3)[j],nq)/V; Q=np.clip(np.log(Pm/(fb*pe)+1e-9),-2,2)
            z=np.sinh(np.interp((np.log(R)-lq)/ql-.5,np.arange(nq),Q))*dt/tau
            if mode==1: m=m*np.exp(-z)
            else: f=np.exp((-.5 if mode==2 else .5)*z); vr=vr*f; vt=vt*f
        t+=dt; fb=mb0+(1-mb0)*t/tw if t<tw else 1.
        if t>te-20:                                       # Mittel ueber die letzten 20 t0
            k,C=innen(R,m); y=(np.log(rs)-l0)/dl; yi=y.astype(int); aus.append(np.sqrt((C[yi]+(y-yi)*(C[yi+1]-C[yi])+fb*Mb(rs))/rs))
    return np.mean(aus,0)
S=np.array([vsoll(q) for q in(1,4,10)]); fmt=lambda v:" ".join(f"{x:.2f}" for x in v)
print(f"     Soll v bei r = 1, 4, 10:                            {fmt(S)}")
E={"Gleichgewicht, ungestoert":dict(fM=1),"drittel Menge, ohne Austausch":dict(fM=.3),"dreifache Menge, ohne Austausch":dict(fM=3),
   "zehntel Menge, mit Austausch":dict(fM=.1,mode=1),"vierfache Menge, mit Austausch":dict(fM=4,mode=1),"Galaxie waechst von 0,2 auf 1, mit Austausch":dict(fM=.2,mode=1,mb0=.2,tw=30.),
   "nur Waerme, 10 % zu warm":dict(fM=1,fS=1.1,mode=2,te=100.),"nur Waerme, 10 % zu kalt":dict(fM=1,fS=.9,mode=2,te=100.)}
V={k:lauf(**e) for k,e in E.items()}
for k,v in V.items(): print(f"     {k:<50s} {fmt(v)}")
ab_=lambda k:np.max(np.abs(V[k]/S-1))
check("das Gleichgewicht bleibt ohne Eingriff bestehen", ab_("Gleichgewicht, ungestoert")<.06)
check("ohne Austausch bleibt jede andere Menge liegen: die Schwerkraft allein legt die Menge nicht fest", ab_("drittel Menge, ohne Austausch")>.3 and ab_("dreifache Menge, ohne Austausch")>.5)
check("mit Austausch stellt es sich von zu wenig und von zu viel her ein, auch um eine wachsende Galaxie", max(ab_(k) for k in V if "mit Austausch" in k)<.13)
check("Waerme allein genuegt nicht: kleine Fehler wachsen", min(ab_("nur Waerme, 10 % zu warm"),ab_("nur Waerme, 10 % zu kalt"))>.12)

print("--- 3 Galaxien (a0 = 1,033e-10 m/s^2 aus xi, nichts angepasst)")
Gk=4.30091e-6; A0=1.033e-10*3.0856776e19/1e6; D=json.load(open(os.path.join(HIER,"sparc_153.json")))
def medium(R,Mv,a0=A0,n=400,ext=30.):                     # sichtbare Masse kugelgemittelt
    r=np.geomspace(R[0]/20,R[-1]*ext,n); Mr=np.maximum.accumulate(np.where(r<R[0],Mv[0]*(r/R[0])**3,np.interp(r,R,Mv))); dM=np.diff(Mr); P=np.zeros(n)
    for f in(.125,.375,.625,.875): y=r[:-1]*(r[1:]/r[:-1])**f; P+=(np.log((r[:,None]+y)/np.abs(r[:,None]-y))/(2*r[:,None]*y))@dM/4
    p=a0*P/(8*np.pi); q=-4*np.pi*Gk*r**3*p*np.gradient(np.log(p),np.log(r)); W=np.empty(n); W[0]=Gk*Mr[0]
    for i in range(n-1): W[i+1]=math.sqrt(max(W[i]**2+(q[i]+q[i+1])*(r[i+1]-r[i]),0))+Gk*dM[i]
    return r,W/Gk-Mr,p
def galaxien(Ld):
    o=[]
    for g,d in D.items():
        R,Vo,eV,Vg,Vd,Vb,Sd=np.array(d["d"]).T; Lb=1.4*Ld; VN=Vg*abs(Vg)+Ld*Vd**2+Lb*Vb**2; Rx=np.append(0,R); Sx=np.append(Sd[0],Sd)
        Mv=Ld*np.cumsum(np.pi*np.diff(Rx**2)*(Sx[1:]+Sx[:-1])/2*1e6)+np.maximum.accumulate(np.maximum(Lb*Vb**2*R/Gk,0))+np.minimum(np.maximum.accumulate(np.maximum(Vg*abs(Vg)*R/Gk,0)),1.33e9*d["MHI"])
        rr,Mx,_=medium(R,Mv); Vm=np.maximum(np.interp(R,rr,Mx),0)*Gk/R
        o+=[(g,R[i],Vo[i]**2/R[i],VN[i]/R[i],(VN[i]+Vm[i])/R[i]) for i in range(len(R)) if eV[i]/Vo[i]<.1 and VN[i]>0]
    return o
def werte(o):
    go,n,m=[np.array([x[k] for x in o]) for k in(2,3,4)]; z=lambda f:np.log10(go/f); f308=np.sqrt(n*n+n*A0); um=n/(1-np.exp(-np.sqrt(n/A0))); K=[]
    for g in sorted({x[0] for x in o}):                   # Kraft je Masse aus den drei aeussersten Punkten
        q=sorted((x for x in o if x[0]==g),key=lambda x:x[1])[-3:]; K.append((q[-1][3]*q[-1][1]**2/Gk,np.median([(x[2]**2-x[3]**2)/(2*x[3]) for x in q])/(A0/2)))
    K=np.array(K); K=K[K[:,1]>0]; lM,lF=np.log10(K).T; rg=np.random.default_rng(1); st=np.polyfit(lM,lF,1)[0]; es=np.std([np.polyfit(lM[i],lF[i],1)[0] for i in(rg.integers(0,len(lM),len(lM)) for _ in range(1000))])
    return dict(n=len(o),gal=len({x[0] for x in o}),N=(z(n).mean(),z(n).std()),F=(z(f308).mean(),z(f308).std()),U=(z(um).mean(),z(um).std()),M=(z(m).mean(),z(m).std()),K=10**np.median(lF),Ks=lF.std(),st=st,es=es,lo=lM.min(),hi=lM.max())
W={L:werte(galaxien(L)) for L in(.5,.6)}
for L,e in W.items():
    print(f"     M/L = {L}: {e['n']} Punkte, {e['gal']} Galaxien; gemessen/gerechnet in dex, Mittel und Streuung: Newton {e['N'][0]:+.2f} {e['N'][1]:.2f}; Medium {e['M'][0]:+.3f} {e['M'][1]:.3f}; Formel aus Dok. 308 {e['F'][0]:+.3f} {e['F'][1]:.3f}; Umlaufsumme aus Dok. 414 {e['U'][0]:+.3f} {e['U'][1]:.3f}")
    print(f"       Kraft je Masse aussen: {e['K']:.2f} a_bg, Streuung {e['Ks']:.2f} dex, Massen 10^{e['lo']:.1f} bis 10^{e['hi']:.1f}; Steigung mit der Masse {e['st']:+.3f} +- {e['es']:.3f}; v^3-Gesetz (+0,333) {(1/3-e['st'])/e['es']:.0f} Sigma entfernt")
check("mit M/L = 0,6 trifft das Gleichgewicht die Beschleunigungen im Mittel auf 5 %, mit 0,5 auf 16 %", abs(W[.6]['M'][0])<math.log10(1.05) and abs(W[.5]['M'][0])<math.log10(1.16))
check("die Streuung halbiert sich gegenueber Newton", all(e['M'][1]<.52*e['N'][1] for e in W.values()))
check("die Umlaufsumme aus Dok. 414 passt etwa gleich gut: die Galaxien unterscheiden beide nicht", all(abs(e['U'][0])<.06 and abs(e['U'][1]-e['M'][1])<.01 for e in W.values()))
check("die Kraft je Masse haengt ueber vier Zehnerpotenzen nicht von der Masse ab", all(abs(e['st'])<2*e['es'] for e in W.values()) and W[.5]['hi']-W[.5]['lo']>=3.9)
check("faellt das Medium nur ein, folgt v^3 ~ M: ausgeschlossen", all((1/3-e['st'])/e['es']>7 for e in W.values()))

print("--- 4 Milchstrasse und Sonnensystem")
sch=[(3.5e10,2.5),(1.05e10,3.0),(1.1e10,7.0),(.12e10,1.5)]; Bu=.92e10   # nach McMillan 2017: Scheiben (Masse, Laenge in kpc), Bulge
vN2=lambda R:Gk*Bu/R+sum(2*Gk*m/h*(R/2/h)**2*(i0(R/2/h)*k0(R/2/h)-i1(R/2/h)*k1(R/2/h)) for m,h in sch)
Rg=np.geomspace(.1,40,120); Mg=Bu*Rg**3/(Rg*Rg+.25)**1.5+sum(m*(1-np.exp(-Rg/h)*(1+Rg/h)) for m,h in sch); rr,Mx,pp=medium(Rg,Mg,n=800,ext=25); rh=np.gradient(Mx,rr)/(4*np.pi*rr**2)
v0=math.sqrt(vN2(8.2)+Gk*np.interp(8.2,rr,Mx)/8.2); d0=np.interp(8.2,rr,rh); sg=math.sqrt(np.interp(8.2,rr,pp)/d0); GeV=d0/1e9*37.96
print(f"     am Ort der Sonne: v = {v0:.0f} km/s (sichtbare Materie allein {math.sqrt(vN2(8.2)):.0f}); Medium {GeV:.2f} GeV/cm^3; seine Geschwindigkeiten streuen um {sg:.0f} km/s")
check("die Sonne bewegt sich schneller, als die Geschwindigkeiten des Mediums streuen: es kann keinem einzelnen Stern folgen", v0>1.3*sg)
Ms=1.98847e30; AU=1.495978707e11; rs=9.58*AU; mi=4/3*math.pi*rs**3*d0*Ms/3.0856776e19**3; zs=6.6743e-11*mi/rs**2
print(f"     Medium innerhalb der Saturnbahn {mi:.0e} kg, Zusatz {zs:.0e} m/s^2; als Kraftgesetz waeren es a0/2 = 5,2e-11")
check("Saturn merkt davon nichts (Messgrenze 1e-12 m/s^2 in Dok. 414)", zs<1e-15)

print("--- 5 Zeit, Haufen, Wachstum")
t0=lambda M:(6.6743e-11*M*Ms/1.033e-10**3)**.25/3.15576e13; print("     Zeitmass t0 in Mio. Jahren: "+", ".join(f"{m:.0e} Sonnenmassen {t0(m):.0f}" for m in(2e8,6.7e10,1e14)))
Mb_=.15*6e14; Rc=1250.; y=Gk*Mb_/Rc**2/A0; v=math.sqrt(1+1/y); print(f"     Haufen mit 15 % sichtbarer Masse (6e14 Sonnenmassen in 1,25 Mpc): gesamt/sichtbar {v:.1f} statt {1/.15:.1f}; Medium fehlt um den Faktor {(1/.15-1)/(v-1):.1f}, das braechten {((1/.15-1)/(v-1))**6:.0f} gleiche Teile mit")
check("in Haufen reicht das Gleichgewicht nicht", v<.7/.15)
Nn,Rr,a0s=sp.symbols("N R a_0",positive=True); med=lambda M,R:R*sp.sqrt(M*a0s/G)   # Medium innerhalb R im aeusseren Teil
check("N gleiche Massen, deren Medium zusammen denselben Raum fuellte, haben N^(1/6)-mal so viel davon wie die vereinigte", sp.simplify(Nn*med(M/Nn,Rr/Nn**sp.Rational(1,3))/med(M,Rr)-Nn**sp.Rational(1,6))==0)
def wachs(K,o):
    def f(x,Y): a=math.exp(x); e=1e-4; dl=(math.log(K(a*(1+e)))-math.log(K(a*(1-e))))/(2*e); return [Y[1],1.5*o/(a*K(a))*Y[0]-(dl/2+1)*Y[1]]
    return solve_ivp(f,[math.log(1/1091),0],[1,1],rtol=1e-8).y[0,-1]
h=.684; OL=4.15e-5/h**2; A,g=.582,-.60; n=(A+1/A+g)/(1-OL*(1+A**-4)); c=OL*n/A**2; K=lambda a:((A/a)+(a/A)+g+c*((A/a)**2+(a/A)**2))/n; o=.02237/h**2
L=wachs(lambda a:.298/a+OL/a**2+(.702-OL)*a*a,.298); print("     Wachstum der Unterschiede im Verlauf von Dok. 415: "+", ".join(f"Medium {f}-fach der sichtbaren Materie {wachs(K,o*(1+f)):.0f}" for f in(0,2,5,6))+f"; Lambda-Modell {L:.0f}")
check("erst rund die sechsfache Menge gaebe dasselbe Wachstum wie im Lambda-Modell", wachs(K,6*o)<L<wachs(K,7*o))

if "--gross" in sys.argv:
    print("--- Simulationen mit sim_416.c"); np.savetxt("tab_416.txt",np.c_[rt,Mb(rt),pt,rhot,sig2,Mm]); subprocess.run(["gcc","-O3","-march=native","-ffast-math",os.path.join(HIER,"sim_416.c"),"-o","sim_416","-lm"],check=True)
    T=[("Gleichgewicht, ungestoert",1,1,0,10,0,1,1),("0,3-fache Menge, ohne Austausch",.3,1,0,10,0,1,1),("3-fache Menge, ohne Austausch",3,1,0,10,0,1,1),("0,03-fache Menge, tau = 10",.03,1,1,10,0,1,1),("0,03-fache Menge, tau = 30",.03,1,1,30,0,1,1),("4-fache Menge, tau = 10",4,1,1,10,0,1,1),
       ("gleichmaessig verteilt, tau = 10",.3,1,1,10,1,1,1),("Galaxie waechst von 0,2 auf 1 in 60 t0, tau = 10",.2,1,1,10,0,.2,60),("nur Waerme, 10 % zu warm",1,1.1,2,10,0,1,1),("nur Waerme, 10 % zu kalt",1,.9,2,10,0,1,1)]
    from concurrent.futures import ThreadPoolExecutor
    def go(e): return [[float(x) for x in l.split()] for l in subprocess.run(["./sim_416","tab_416.txt","40000","100",".01",*map(str,e[1:6]),"1",*map(str,e[6:]),"20"],capture_output=True,text=True,check=True).stdout.splitlines()]
    with ThreadPoolExecutor(os.cpu_count()) as ex: Z=list(ex.map(go,T))
    print(f"     {'v bei r = 1, 4, 10; Mittel ueber t = 80 bis 100':<52s} Soll {fmt(S)}")
    for e,z in zip(T,Z):
        z=np.array(z); mw=z[z[:,0]>79,:][:,[3,5,6]].mean(0); ein=[q[0] for i,q in enumerate(z) if np.all(np.abs(z[i:i+3,[3,5,6]].mean(0)/S-1)<.1)]
        print(f"     {e[0]:<52s} Anfang {fmt(z[0,[3,5,6]])}  Ende {fmt(mw)}"+(f"  auf 10 % ab t = {ein[0]:.0f}" if ein and e[3]==1 else ""))
print(f"\n{n_ok}/{n_all} bestanden"); sys.exit(n_ok!=n_all)
