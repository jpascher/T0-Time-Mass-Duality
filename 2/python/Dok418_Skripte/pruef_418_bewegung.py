#!/usr/bin/env python3
"""Pruefskript zu Dok. 418: Wie sich die Ladung bewegt. Messwerte dienen nur dem Vergleich.
Quellen: Bullet Cluster nach Cha et al. 2025 (arXiv:2503.21870), Cho et al. 2025 (arXiv:2512.03150) und Rihtarsic et al. 2026 (arXiv:2601.22245, Tab. 3); Zwerggalaxien
nach Wolf et al. 2010 (arXiv:0908.2995, Tab. 1); ihre Hoefe vor dem Einfall nach Read & Erkal 2019 (arXiv:1807.07093, Tab. 1); Schaerfe der Hoefe nach Dutton & Maccio 2014
(arXiv:1402.7073); untere Grenze fuer den Takt nach Dalal & Kravtsov 2022 (arXiv:2203.05750); Rotationskurven aus SPARC (../Dok416_Skripte/sparc_153.json).
Der Durchflug selbst steht in durchflug_418.py und durchflug_418.c; hier wird nur sein Ergebnis gelesen (durchflug_418.json).
Braucht numpy, scipy, sympy und fuer Teil 6 camb; ohne camb nimmt es die gespeicherten Werte. Eine halbe Minute. --gross passt die Verlaeufe von Teil 6 neu an (rund eine Viertelstunde)."""
import json, math, os, sys
import numpy as np, sympy as sp
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import brentq, least_squares
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","Dok417_Skripte"))
import rechenwerk_417 as rw
from rechenwerk_417 import *
HIER=os.path.dirname(os.path.abspath(__file__)); n_ok=n_all=0; hier=lambda *p:os.path.join(HIER,*p)
def check(name, ok, info=""):
    global n_ok,n_all
    n_all+=1; n_ok+=bool(ok); print(("OK   " if ok else "FEHL ")+name+(f"   [{info}]" if info else ""),flush=True)

print("--- 1 Ein Feld aus Betrag und Phase")
X,R,mu_,la_,J_,eps=sp.symbols("X R mu lambda J epsilon",positive=True); L=R**2*(X-mu_**2)-la_*R**4/2
R2=sp.solve(sp.diff(L,R),R)[0]**2; P=sp.simplify(L.subs(R,sp.sqrt(R2))); check("folgt der Betrag der Phase, bleibt P(X) = (X - mu^2)^2/(2 lambda): ein Minimum bei X0 = mu^2 mit dem Wert null", sp.simplify(P-(X-mu_**2)**2/(2*la_))==0 and sp.diff(P,X).subs(X,mu_**2)==0 and P.subs(X,mu_**2)==0 and sp.diff(P,X,2).is_positive)
rho=sp.simplify((2*X*sp.diff(P,X)-P).subs(X,mu_**2*(1+eps))); q=sp.simplify((2*sp.diff(P,X)*sp.sqrt(X)).subs(X,mu_**2*(1+eps))); check("nahe dem Minimum ist die Dichte Takt mal Ladung, rho = mu J, wie Satz B in Dok. 414", sp.limit(rho/(mu_*q),eps,0)==1)
t,x=sp.symbols("t x",real=True); psi=sp.Function("psi")(x,t); ph=sp.Function("phi")(x); F=psi*sp.exp(-sp.I*mu_*t); kg=sp.expand((sp.diff(F,t,2)-sp.diff(F,x,2)+mu_**2*(1+2*ph)*F)*sp.exp(sp.I*mu_*t)); sg=-2*mu_*(sp.I*sp.diff(psi,t)+sp.diff(psi,x,2)/(2*mu_)-mu_*ph*psi)
check("bei kleinen Geschwindigkeiten gilt die Schroedinger-Gleichung im Schwerefeld (vernachlaessigt ist nur die zweite Zeitableitung)", sp.simplify(kg-sg-sp.diff(psi,t,2))==0)
a,b,v1,v2=sp.symbols("a b v_1 v_2",positive=True); d=sp.symbols("d",positive=True); I2=a**2+b**2+2*a*b*sp.cos(mu_*d*x); check("zwei Stroeme: die Summe zweier Loesungen ist wieder eine, und im Mittel ueber die Streifen 2 pi/(mu |v1 - v2|) addieren sich die Dichten", sp.simplify(sp.integrate(I2,(x,0,2*sp.pi/(mu_*d)))/(2*sp.pi/(mu_*d))-a**2-b**2)==0)
s0=sp.symbols("s",positive=True); y=sp.Function("y")(t); check("mit der Phase allein: das Gefaelle der Geschwindigkeit laeuft wie v'/(1 + v' t), wird bei zulaufenden Stroemen nach der Zeit 1/|v'| unendlich", sp.simplify(sp.dsolve(sp.Eq(sp.diff(y,t),-y**2),y,ics={y.subs(t,0):-s0}).rhs+s0/(1-s0*t))==0)
m=sp.Function("m",positive=True)(t); c1,c2=[sp.Function(n)(t) for n in("c1","c2")]; w2=mu_**2*m**2-sp.diff(m,t,2)/m; J=c1*sp.diff(c2,t)-c2*sp.diff(c1,t); check("im Massenlauf laeuft der Takt mit den Massen, und die Ladung bleibt erhalten", sp.simplify(sp.diff(J,t).subs({sp.diff(c1,t,2):-w2*c1,sp.diff(c2,t,2):-w2*c2}))==0)

print("--- 2 Welle gegen Schwarm: zwei Klumpen fallen durcheinander (eine Dimension, Kasten der Laenge 1)")
ms,mi,v0,sx,sv,vier=(.6,.4),(.3,.7),1.,.03,.12,8.; ZT=(0,.2,.4,.6)
def welle(hb,N,dt,seed):                                  # hb = hquer/mu; Klumpen aus vielen Geschwindigkeiten mit zufaelligen Phasen
    x=np.arange(N)/N; k=2*np.pi*np.fft.fftfreq(N,1/N); k2=np.where(k==0,1,k*k); rng=np.random.default_rng(seed); psi=np.zeros(N,complex); o={}
    for m_,c_,v_ in zip(ms,mi,(v0,-v0)):
        d=(x-c_+.5)%1-.5; r=m_*np.exp(-d*d/(2*sx*sx)); r/=r.mean()/m_; n=np.arange(int((v_-4*sv)/(2*np.pi*hb)),int((v_+4*sv)/(2*np.pi*hb))+1); w=np.exp(-(2*np.pi*hb*n-v_)**2/(2*sv*sv)); w/=w.sum(); psi+=np.sqrt(r)*(np.sqrt(w)*np.exp(1j*rng.uniform(0,2*np.pi,len(n)))@np.exp(2j*np.pi*np.outer(n,x)))
    psi/=np.sqrt(np.mean(abs(psi)**2)); K=np.exp(-.5j*hb*k*k*dt); fk=-vier/k2*(k!=0); phi=lambda p:np.fft.ifft(fk*np.fft.fft(abs(p)**2-1)).real
    for s in range(int(round(ZT[-1]/dt))+1):
        for z in ZT:
            if abs(s*dt-z)<dt/2: o[z]=abs(psi)**2
        psi=psi*np.exp(-.5j*phi(psi)*dt/hb); psi=np.fft.ifft(K*np.fft.fft(psi)); psi*=np.exp(-.5j*phi(psi)*dt/hb)
    return o
def schwarm(N=4096,n=400000,dt=2e-3):                     # stossfreie Teilchen, dieselbe Schwerkraft
    rng=np.random.default_rng(4); a=int(n*ms[0]); X=np.concatenate([rng.normal(mi[0],sx,a),rng.normal(mi[1],sx,n-a)])%1; V=np.concatenate([rng.normal(v0,sv,a),rng.normal(-v0,sv,n-a)]); lab=np.arange(n)<a; k=2*np.pi*np.fft.fftfreq(N,1/N); k2=np.where(k==0,1,k*k); o={}; M={}
    def acc(X): u=X*N; i=u.astype(int)%N; f=u-np.floor(u); r=(np.bincount(i,1-f,N)+np.bincount((i+1)%N,f,N))*N/n; g=np.fft.ifft(1j*k*vier*np.fft.fft(r-1)/k2*(k!=0)).real; return g[i]*(1-f)+g[(i+1)%N]*f,r
    A,r=acc(X); c=lambda q:float(np.angle(np.exp(2j*np.pi*q).sum())/(2*np.pi)%1)
    for s in range(int(round(ZT[-1]/dt))+1):
        for z in ZT:
            if abs(s*dt-z)<dt/2: o[z]=r.copy(); M[z]=(c(X[lab]),c(X[~lab]))
        V+=.5*dt*A; X=(X+dt*V)%1; A,r=acc(X); V+=.5*dt*A
    return o,M
gl=lambda r:gaussian_filter1d(r,.012*len(r),mode="wrap"); So,Mo=schwarm(); ab_={}
for hb,N,dt in((1e-3,2048,4e-4),(2.5e-4,2048,4e-4)):
    W_=[welle(hb,N,dt,s) for s in range(10)]; ab_[hb]=[float(np.mean(abs(gl(np.mean([w[z] for w in W_],axis=0))-gl(So[z])[::4096//N]))) for z in ZT]; print(f"     Wellenlaenge {2*np.pi*hb:.1e}: Abweichung der geglaetteten Dichte vom Schwarm zu vier Zeiten "+", ".join(f"{q:.2f}" for q in ab_[hb])+" (mittlere Dichte 1)")
print("     Mitten der Klumpen im Schwarm: "+"; ".join(f"t = {z}: {q[0]:.2f} und {q[1]:.2f}" for z,q in Mo.items()))
check("die Klumpen gehen durcheinander hindurch, und die Welle folgt dem Schwarm umso genauer, je kuerzer sie ist", Mo[.6][0]>.85 and Mo[.6][1]<.15 and ab_[2.5e-4][3]<.15 and ab_[2.5e-4][3]<.7*ab_[1e-3][3])
hP,hq=4.135667696e-15,6.582119569e-16; T_=hP/3e-19/3600; kosm=hq*H0*1e5/3.0856776e22; lB=1.239841984e-6/(3e-19*4/299792.458)/3.0856776e16
print(f"     Takt ueber 3e-19 eV: Umlauf unter {T_:.1f} Stunden, Streifen bei 4 km/s hoechstens {lB:.0f} pc; Takt des kosmischen Umlaufs hquer H0 = {kosm:.1e} eV; Umlauf der Elektronmasse {hP/510998.95:.0e} s")
check("der kosmische Umlauf ist als Takt der Ladung um mehr als 14 Zehnerpotenzen zu langsam", kosm*1e14<3e-19)

print("--- 3 Durchflug im Bullet Cluster")
D=json.load(open(hier("durchflug_418.json"))); LA=D["laeufe"]; WE={}
for l in LA:                                              # Ladung aus der Rechnung, sichtbare Materie wie beobachtet
    q=l["ladung"]; v=[masse(sicht,o,250.)/1e14 for o in(O[0],SUED,O[2],O[1],O[3])]; ga=[masse(gas,o,250.)/1e14 for o in(O[0],SUED,O[2],O[1],O[3])]; WE[l["name"]]=dict(m250=[p+r for p,r in zip(q["m250"],v)],m150=[q["m150"][0]+masse(sicht,[O[0],SUED],150.)/1e14,q["m150"][1]+masse(sicht,O[2],150.)/1e14],gas=[g_/(p+r) for g_,p,r in zip(ga,q["gas"],v)])
S0,_,_=ruhend(1.5e14); w0=werte(S0); kom=lambda v:"  ".join(f"{q:.2f}" for q in v)
print("     Lauf (Massen in 1e14, Versatz)       verdichtet klein/gross   Masse in 150 kpc: gross, klein    Gasanteil in 250 kpc: Nord  Sued  klein  grosses Gas  kleines Gas    Masse in 250 kpc: Nord  Sued  klein")
print(f"     gemessen                                                        1.37+-0.12  0.58+-0.07            {kom(MESS['gas'])}                                              1.59+-0.14  1.67+-0.14  0.87+-0.13"); print(f"     ruhend, 1,5 im kleinen Haufen                                   {kom(w0['m150'])}                        {kom(w0['gas'])}                                              {kom(w0['m250'])}")
RU=[q for _,q in D["probe"]["ruhe"]]; print("     Probe: "+D["probe"]["kraft"].split(";")[0]); check("ein Hof allein bleibt eine Milliarde Jahre lang gleich dicht, auf 2 %", max(abs(q/RU[0]-1) for q in RU)<.02, f"{100*max(abs(q/RU[0]-1) for q in RU):.1f} %")
V1=[l["klein"][2]/l["klein_ruhe"][2] for l in LA]; V2=[l["gross"][2]/l["gross_ruhe"][2] for l in LA]
for l,p,q in zip(LA,V1,V2): w=WE[l["name"]]; print(f"     {l['name']}: {l['Mh']/1e14:4.1f} und {l['Mk']/1e14:.1f}, {l['b']:.0f} kpc, Schaerfe {l['ch']:.1f}/{l['ck']:.1f}      {p:.2f}  {q:.2f}               {kom(w['m150'])}                        {kom(w['gas'])}                                              {kom(w['m250'])}")
print(f"     heutiger Abstand {min(l['seit'] for l in LA):.0f} bis {max(l['seit'] for l in LA):.0f} Mio. Jahre nach dem Durchgang; engster Abstand {min(l['engster'] for l in LA):.0f} bis {max(l['engster'] for l in LA):.0f} kpc; Lauf A: {LA[0]['N']+LA[0]['Nk']} Teilchen")
check("der Durchflug verdichtet beide Hoefe: im Kreis von 150 kpc den kleinen auf das 1,55- bis 1,75-Fache, den grossen auf das 1,15- bis 1,3-Fache", all(1.55<q<1.75 for q in V1) and all(1.15<q<1.3 for q in V2))
A_=WE["A"]; check("danach stimmen die Kerne beider Haufen im Rahmen der Messfehler", abs(A_["m150"][0]-1.37)<.12 and abs(A_["m150"][1]-.58)<.07 and all(abs(w["m150"][0]-1.37)<.14 and abs(w["m150"][1]-.58)<.15 for w in WE.values()), kom(A_["m150"]))
ab2=lambda w:max(abs(p-q) for p,q in zip(w["gas"],MESS["gas"])); check("der Gasanteil stimmt an allen fuenf Orten auf 0,04; mit ruhenden Hoefen weicht er bis 0,09 ab", ab2(A_)<.045 and ab2(w0)>.08, f"{ab2(A_):.3f} statt {ab2(w0):.3f}")

print("--- 4 Zwerggalaxien")
ZW={"Leo II":(7.8e5,.233,7.25e6,1.1e6,1.6e9,.7e9),"Leo I":(5.0e6,.388,2.21e7,.24e7,5.6e9,2.2e9),"Fornax":(1.7e7,.944,7.39e7,.39e7,21.9e9,7.4e9),"Sculptor":(2.5e6,.375,2.25e7,.16e7,5.7e9,2.3e9),
    "Carina":(4.3e5,.334,9.56e6,.92e6,.8e9,.3e9),"Sextans":(5.9e5,1.019,3.49e7,.52e7,2.0e9,.8e9),"Draco":(2.2e5,.291,2.11e7,.31e7,1.8e9,.7e9),"Ursa Minor":(3.9e5,.588,5.56e7,.75e7,2.8e9,1.1e9)}      # Leuchtkraft, raeumlicher Halbmesser (kpc), Masse darin mit Fehler, Hof vor dem Einfall mit Fehler
Li=[]
for n,(Lv,r,Mi,eM,Mh,eH) in ZW.items():                    # zwei Sonnenmassen je Sonnenleuchtkraft wie in Dok. 416, die Haelfte davon innerhalb des Halbmessers
    st=Lv; ger=st+float(ladung(Mh,r)); f=brentq(lambda f:float(ladung(Mh,r,f))+st-Mi,.05,50); si=math.hypot(eM/Mi,math.log(float(ladung(Mh,r,10**.11))/float(ladung(Mh,r))),math.log(float(ladung(Mh+eH,r))/float(ladung(Mh,r))))/math.log(10); Li.append((math.log10(Mi/ger),si,math.log10(f)/.11,Mi/st))
    print(f"     {n:<11s} ganze durch sichtbare Masse {Mi/st:4.0f}; gemessen/gerechnet {Mi/ger:.2f}, erwartete Streuung {si:.2f} dex; noetige Schaerfe {math.log10(f)/.11:+.1f} Standardabweichungen; Hof aus der Bewegung allein 10^{math.log10(umkehr(Mi-st,r)):.1f}, bei hoeherer Schaerfe (+1) 10^{math.log10(umkehr(Mi-st,r,10**.11)):.1f}")
Li=np.array(Li); c2_=float(np.sum((Li[:,0]/Li[:,1])**2)); print(f"     im Mittel {10**Li[:,0].mean():.2f}, Median {10**np.median(Li[:,0]):.2f}, Streuung {Li[:,0].std(ddof=1):.2f} dex; chi2 = {c2_:.1f} bei 8 Galaxien")
check("aus unabhaengig bestimmten Hoefen folgt die Masse der acht Begleiter im Mittel auf 20 %, ohne Anpassung", abs(Li[:,0].mean())<.08 and Li[:,0].std(ddof=1)<.27)
check("fuenf der acht stimmen auf 40 %, Fornax und Sextans sind zu schwer gerechnet, Draco verlangt eine um zwei Standardabweichungen hoehere Schaerfe", (abs(Li[:,0])<math.log10(1.4)).sum()==5 and all(-.45<Li[i,0]<-.35 for i in(2,5)) and 1.8<Li[6,2]<2.4)

print("--- 5 Woher a0 kommt")
def zentral(Mh,z=0,f=1.): c=f*c200(Mh,z); r2=(3*Mh/(4*math.pi*200*rhoc*EX(1/(1+z))**2))**(1/3); return fc*Gk*Mh*c*c/(2*float(mu(c))*r2*r2)*ein      # Anziehung der Ladung in der Mitte eines Hofs, 2 pi G rho_s r_s
rs_=sp.symbols("r",positive=True); ms_=sp.log(1+rs_)-rs_/(1+rs_); check("in der Mitte eines Hofs ist die Anziehung der Ladung endlich und nicht null (m(x)/x^2 geht gegen 1/2)", sp.limit(ms_/rs_**2,rs_,0)==sp.Rational(1,2))
print("     Anziehung in der Hofmitte in m/s^2: "+", ".join(f"{q:.0e}: {zentral(q):.1e}" for q in(1e10,1e11,1e12,1e13,1e15))+f"; a0/2 aus xi {1.033e-10/2:.2e}")
sys.path.insert(0,hier("..","Dok420_Skripte")); import galaxien_420 as E4; Z,G=sparc(); aN=Z[1]
def a0fit(a): f=lambda l:np.mean(np.log10(a/np.sqrt(aN**2+10**l*aN))); l=brentq(f,1.,6.); return 10**l*ein,float(np.std(np.log10(a/np.sqrt(aN**2+10**l*aN))))
am=a0fit(Z[0]); al,z0=[],[]; print(f"     a0 aus den gemessenen Kurven {am[0]:.2e} (Streuung {am[1]:.2f} dex); aus xi 1,03e-10")
for n,D_4 in(("Tempo der Begleiter",E4.BEGLEITER),("Linsen",E4.LINSEN)):      # Hoefe, wie sie um sternbildende Galaxien gemessen sind (Dok. 420), zwei Auswertungen
    a4,b4=E4.gerade(D_4)[:2]; H_=[]; hof4=lambda Ms:(H_.append(10**(a4+b4*(math.log10(Ms)-10.5))),H_[-1])[1]; o4=E4.kurven(hof4); al.append(a0fit(o4[1])); g4=np.array([zentral(q) for q in H_]); z0.append(np.median(g4))
    print(f"     Hoefe nach {n}: Median {np.median(H_):.1e} Sonnenmassen, Anziehung in ihrer Mitte {np.median(g4):.2e}, zwei Drittel zwischen {np.percentile(g4,16):.1e} und {np.percentile(g4,84):.1e}; a0 aus der Ladung allein {al[-1][0]:.2e} ({al[-1][1]:.2f} dex)")
st_=math.log10(zentral(1e12)/zentral(1e11)); print(f"     sie waechst nur wie die {st_:.2f}-te Potenz der Masse; Haufen (1e15) gegen Galaxie (2e11): {zentral(1e15)/zentral(2e11):.1f}-fach; bei z = 1 und 2, gleiche Masse 2e11: {zentral(2e11,1)/zentral(2e11):.2f}- und {zentral(2e11,2)/zentral(2e11):.2f}-fach")
check("die Ladung gibt von selbst ein Gesetz mit einer Beschleunigung, a0 = 0,87 bis 0,97e-10 m/s^2 bei 0,06 dex Streuung", abs(al[0][0]-.87e-10)<.01e-10 and abs(al[1][0]-.97e-10)<.01e-10 and max(q[1] for q in al)<.065)
check("die Anziehung in der Hofmitte ist im Mittel a0/2, auf 5 bis 9 %, und haengt kaum von der Masse ab", all(.04<1-q/(1.033e-10/2)<.095 for q in z0) and st_<.2)

print("--- 6 Was die Integrationskonstante g nicht ist")
FN=hier("anpassung_418.json"); BE=json.load(open(FN)) if os.path.exists(FN) else {}; W_G=json.load(open(hier("..","Dok419_Skripte","anpassung_419.json")))["Gleichgewicht"]
def fk(p):                                                # der Verlauf im Gleichgewicht, g aber als Kruemmung gelesen: k = -g, Entfernungen R sin(chi/R); p = Om, h, wb, lnA, ns
    om,k,g_=gleichgewicht(p[0],p[1]); E=Ev(om,k,g_,p[1]); E.k=-g_; return E,p[1],p[2],om*p[1]**2-p[2],0.,p[3],p[4]
def ff(p):                                                # nichts vorgegeben, g als Kruemmung; p = Om, k1, g, h, wb, lnA, ns
    E=Ev(*p[:4]); E.k=-p[2]; return E,p[3],p[4],p[0]*p[3]**2-p[4],0.,p[5],p[6]
def fg(p): om,k,g_=gleichgewicht(p[0],p[1]); return Ev(om,k,g_,p[1]),p[1],p[2],om*p[1]**2-p[2],0.,p[3],p[4]      # Gleichgewicht im flachen Raum
y0,N0=rw.yn,rw.NU
def neutrino(s): rw.yn=y0*s/.06; rw.NU=r1*(math.sqrt(1+rw.yn**2)-1)
xg=[Om,H0,wb0,lA0,ns0]; FA={"Kruemmung im Gleichgewicht":(fk,xg,[.004,.003,2e-4,.003,.003],.06),"Kruemmung, nichts vorgegeben":(ff,[.305,.05,.001,.68,wb0,lA0,ns0],[.004,.05,.002,.004,2e-4,.004,.004],.06),"Neutrinos 64,3 meV":(fg,xg,[.004,.003,2e-4,.003,.003],.0643)}
teile=lambda r:[float(np.sum(r[:1971]**2)),float(np.sum(r[1971:1984]**2)),float(np.sum(r[1984:-1]**2)),float(r[-1]**2)]
if "--gross" in sys.argv and camb:
    for n,(f,x0,st,s) in FA.items():
        neutrino(s); x0=np.array(x0,float); st=np.array(st); h_=lambda v:rechne(*f(x0+v*st)); q=least_squares(h_,np.zeros(len(x0)),jac=lambda v:np.array([(h_(v+e)-h_(v-e))/(2*np.max(e)) for e in np.eye(len(x0))*.5]).T,max_nfev=14,ftol=1e-4,xtol=1e-3); BE[n]=dict(x=(x0+q.x*st).tolist(),chi=teile(q.fun)); neutrino(.06); print("    ",n,round(2*q.cost,1),flush=True)
    json.dump(BE,open(FN,"w"),indent=0)
if camb:
    for n,(f,_,_,s) in FA.items(): neutrino(s); q=teile(rechne(*f(BE[n]["x"]))); check(f"gespeicherte Anpassung nachgerechnet: {n}", abs(sum(q)-sum(BE[n]["chi"]))<.3, f"chi2 {sum(q):.1f}"); neutrino(.06)
g0,g1=abl(MX,lambda x:x[2]); xa,xb,xn=[BE[q] for q in FA]; c0_=sum(W_G["chi"])
print(f"     g = {g0:.3f} +- {g1:.3f} im flachen Raum (chi2 {c0_:.1f}); als Kruemmung waere das ein Radius von {1/math.sqrt(-g0):.1f} R_H: chi2 {sum(xa['chi']):.1f}; nichts vorgegeben, g als Kruemmung: chi2 {sum(xb['chi']):.1f}, g {xb['x'][2]:+.4f}, Spiegelbild {xb['x'][1]:.2f}, kappa {3*(1-xb['x'][0]-xb['x'][1]-xb['x'][2]-(OLh2+NU)/xb['x'][3]**2)*(xb['x'][3]/HX)**2:.2f}")
check("als Kruemmung des Raums ist g ausgeschlossen", sum(xa["chi"])>c0_+50 and abs(xb["x"][2])<.02)
print(f"     mit den Neutrinomassen aus Dok. 340 (4,54 + 9,81 + 49,96 = 64,3 meV): chi2 {sum(xn['chi']):.1f} statt {c0_:.1f}"); check("die Neutrinomassen aus Dok. 340 aendern nichts", abs(sum(xn["chi"])-c0_)<.5)
u=sp.symbols("u",real=True); gl_=[sp.exp(-2*u),sp.exp(-u),1,sp.exp(u),sp.exp(2*u)]; check("beim Tausch von Masse und Zeit gehen die fuenf Glieder ineinander ueber, und g ist sein eigenes Spiegelbild", [sp.simplify(q.subs(u,-u)) if q!=1 else 1 for q in gl_]==gl_[::-1])
print(f"\n{n_ok}/{n_all} bestanden"); sys.exit(n_ok!=n_all)
