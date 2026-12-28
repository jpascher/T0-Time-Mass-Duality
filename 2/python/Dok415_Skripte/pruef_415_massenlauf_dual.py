#!/usr/bin/env python3
"""Pruefskript zu Dok. 415: dualitaetstreuer Massenlauf im geschlossenen Raum, ohne Dunkle Energie.
Messwerte dienen nur dem Vergleich: DESI DR2 (arXiv:2503.14738, Tab. IV); Pantheon+ (arXiv:2202.04077; volle Kovarianz,
z > 0,01, auf 16 Stuetzstellen komprimiert in sn_pantheonplus_komprimiert.json); Winkel der Hintergrundstrahlung
(arXiv:1807.06209). Stufe II benutzt den Winkel nur als Massstab, Stufe III rechnet die Schallstrecke nach der ueblichen
Formel. numpy, scipy, sympy; einige Sekunden."""
import math, json, os, sys
import numpy as np, sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize, minimize_scalar as ms, brentq
n_ok=n_all=0
def check(name, ok, info=""):
    global n_ok,n_all
    n_all+=1; n_ok+=bool(ok); print(("OK   " if ok else "FEHL ")+name+(f"   [{info}]" if info else ""))

print("--- 1 Gesetz")
u,B,C_,g,ph,x=sp.symbols("u B C g phi x",real=True); X=sp.symbols("X",positive=True)
check("(u')^2 = B(2 cosh u + g) + 2 C cosh 2u gibt u'' = B sinh u + 2 C sinh 2u, g faellt beim Ableiten heraus (kein freier Wert: Dok. 430)", sp.simplify(sp.diff(B*(2*sp.cosh(u)+g)+2*C_*sp.cosh(2*u),u)/2-B*sp.sinh(u)-2*C_*sp.sinh(2*u))==0)
rs_=B*sp.sinh(u)+2*C_*sp.sinh(2*u)
check("das Gesetz bleibt unter m <-> 1/m (u -> -u) gleich", sp.simplify(rs_+rs_.subs(u,-u))==0)
check("bei g = -2 (ohne Licht) kommt das Wachstum am Umkehrpunkt zum Stillstand", (2*sp.cosh(u)-2).subs(u,0)==0)
om,ol=sp.symbols("om ol",positive=True); fr=sp.diff(om*sp.exp(-u)+ol*sp.exp(2*u),u)/2
check("die Friedmann-Form aus Materie und Lambda hat diese Eigenschaft nicht", sp.simplify(fr+fr.subs(u,-u))!=0)
check("Anfang: m'^2 geht fuer m -> 0 gegen die Konstante C, das Licht gibt die Anfangsrate", sp.limit(X**2*(B*(X+1/X+g)+C_*(X**2+1/X**2)),X,0)==C_)
check("geschlossener Raum: das Integral ueber die zweite Ableitung ist null; mit Zeitteil bleibt (u')^2 = 8 pi G rho (m/m0)^2/3", (lambda G,q,M,Y:sp.solve(4*sp.pi*G*q*M**2-sp.Rational(3,2)*Y,Y)[0]==sp.Rational(8,3)*sp.pi*G*q*M**2)(*sp.symbols("G rho M Y",positive=True)) and all(sp.integrate(sp.diff(sp.cos(j*x)+sp.sin(j*x),x,2),(x,0,2*sp.pi))==0 for j in (1,2,3)))

print("--- 2 Der Raum voller Licht")
hR=.6682; h0=.68; RS=299792.458/(100*hR)*3.0856776e22; Lr=2*math.pi*RS; nb=.02237*1.87834e-26/1.67262e-27; ell=1/(.88*nb*6.6524587e-29)
print(f"     freier Weg des Lichts heute {ell/Lr:.0f} Umlaeufe; bei m = m0/1090 {ell/1090**2/Lr:.1e} Umlaeufe (Streuung ~ 1/m^2, Gas ionisiert)")
check("heute durchsichtig, bei kleinen Massen undurchsichtig", ell/Lr>10 and ell/1090**2/Lr<1e-3)
kB=8.617333e-5; T0=2.72548; me=510998.95; hc=1.973269804e-7
def ion(z): T=kB*T0*(1+z); nH=.76*nb*(1+z)**3; S=(me*T/(2*math.pi))**1.5/hc**3*math.exp(-13.605693/T)/nH; return (-S+math.sqrt(S*S+4*S))/2
zi=brentq(lambda z:ion(z)-.5,900,2500); print(f"     halb ionisiert im Gleichgewicht bei m0/m = {zi+1:.0f}")
check("Atome halten erst zusammen, wenn die Massen mehr als etwa ein Tausendstel der heutigen erreichen", 1200<zi<1500)

print("--- 3 Vergleich mit den Messungen (Unterschied in chi^2 zum Lambda-Modell)")
D=[(.510,13.588,.167,21.863,.425,-.459),(.706,17.351,.177,19.455,.330,-.404),(.934,21.576,.152,17.641,.193,-.416),(1.321,27.601,.318,14.176,.221,-.434),(1.484,30.512,.760,12.817,.516,-.500),(2.330,38.988,.531,8.632,.101,-.431)]
TH=.010411; Dreq=1/(1.0184*TH)                 # Winkel; 1,0184 = Verhaeltnis der beiden Schallstrecken
C=np.zeros((14,14)); dv=[]
for i,(_,a,sa,b,sb,r) in enumerate(D):
    C[2*i,2*i]=sa**2; C[2*i+1,2*i+1]=sb**2; C[2*i,2*i+1]=C[2*i+1,2*i]=r*sa*sb; dv+=[a,b]
C[12,12]=.075**2; dv=np.array(dv+[7.942,Dreq]); zb=np.array([d[0] for d in D]); P13=np.linalg.inv(C[:13,:13])
def P14(e): Q=C.copy(); Q[13,13]=(e*Dreq)**2; return np.linalg.inv(Q)
PM=P14(.0015); Q3=C.copy(); Q3[13,13]=(.001/TH)**2; P3=np.linalg.inv(Q3); d3=dv.copy(); d3[13]=1/TH
S=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"sn_pantheonplus_komprimiert.json")))
zn=np.array(S["z"]); mn=np.array(S["m"]); F=np.array(S["F"]); one=np.ones(len(zn)); zg=np.linspace(0,2.4,2401)
wr,wg,wb=4.15e-5,2.473e-5,.02237; OL=wr/h0**2   # Licht und Neutrinos; Licht allein; gewoehnliche Materie
def LM(o,w=-1.,O=OL): return lambda a:o/a+O/a**2+(1-o-O)*a**(-1-3*w)
def du(A,g,k=1.,O=OL):
    n=(A**k+A**-k+g)/(1-O*(1+A**-4)); c=O*n/A**2; return lambda a:((A/a)**k+(a/A)**k+g+c*((A/a)**2+(a/A)**2))/n
def DM(K): f=1/(np.sqrt(K(1/(1+zg)))*(1+zg)); return np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(zg))])
def Dz(K,z=1090.): return 2*quad(lambda v:1/(v*np.sqrt(K(v*v))),math.sqrt(1/(1+z)),1,limit=800)[0]
et=lambda K:2*quad(lambda v:1/(v*np.sqrt(K(v*v))),1e-7,1,limit=800)[0]/math.pi
def bvec(K):
    M=DM(K); H=lambda z:np.sqrt(K(1/(1+z)))*(1+z); m=np.empty(13); m[:12:2]=np.interp(zb,zg,M); m[1:12:2]=1/H(zb); q=np.interp(.295,zg,M); m[12]=(.295*q*q/H(.295))**(1/3); return m
def bf(m,d,Q): s=(m@Q@d)/(m@Q@m); R=d-s*m; return R@Q@R,s
snm=lambda K:5*np.log10((1+zn)*np.interp(zn,zg,DM(K)))
def snf(m): r=mn-m; return r@F@r-(r@F@one)**2/(one@F@one)
def rs(K,z): return quad(lambda v:2/(v*math.sqrt(3*(1+.75*wb/wg*v*v))*math.sqrt(K(v*v))),1e-7,math.sqrt(1/(1+z)),limit=500)[0]
I=lambda K:bf(bvec(K),dv[:13],P13)[0]+snf(snm(K))
II=lambda K,Q=PM:bf(np.append(bvec(K),Dz(K)),dv,Q)[0]+snf(snm(K))
def III(f,h): K=f(wr/h**2); R=d3-np.append(bvec(K)/rs(K,1060),Dz(K)/rs(K,1090)); return R@P3@R+snf(snm(K))
m1=lambda f,b:ms(f,bounds=b,method="bounded")
def mn2(f,st): return min((minimize(f,s,method="Nelder-Mead",options=dict(maxiter=4000,xatol=1e-6,fatol=1e-7)) for s in st),key=lambda r:r.fun)
L1=m1(lambda o:I(LM(o)),(.2,.5)); L2=m1(lambda o:II(LM(o)),(.2,.5)); L3=mn2(lambda p:III(lambda O:LM(p[0],-1.,O),p[1]),[[.3,.68]])
f1=mn2(lambda p:I(du(*p)),[[.58,-.9]]); f2=mn2(lambda p:II(du(*p)),[[.58,-.6],[.6,-.8]]); f3=mn2(lambda p:III(lambda O:du(p[0],p[1],1.,O),p[2]),[[.575,-.62,.68]])
t1=m1(lambda A:I(du(A,-1)),(.4,.9)); t2=m1(lambda A:II(du(A,-1)),(.4,.9))
q1=mn2(lambda p:I(du(p[0],p[1],2.)),[[.58,2.5]]); q2=mn2(lambda p:II(du(p[0],p[1],2.)),[[.55,15.],[.58,3.]])
print("     I: DESI und Supernovae; II: dazu der Winkel als Massstab; III: dazu die gerechnete Schallstrecke (H0 frei)")
print("     Verlauf                          I       II      III")
print(f"     Masse und Zeit               {f1.fun-L1.fun:+6.1f}  {f2.fun-L2.fun:+6.1f}  {f3.fun-L3.fun:+6.1f}   (eine freie Zahl mehr als das Lambda-Modell)")
print(f"     g = -1 (120 Grad)            {t1.fun-L1.fun:+6.1f}  {t2.fun-L2.fun:+6.1f}")
print(f"     Quadrate                     {q1.fun-L1.fun:+6.1f}  {q2.fun-L2.fun:+6.1f}")
A,G,hB=f3.x; O3=wr/hB**2
def profil(f,x0,st):                                      # Bereich, in dem chi^2 um hoechstens 1 waechst
    v=[(x,f(x)-f3.fun) for x in x0+st*np.arange(-12,13)]; k=[x for x,q in v if q<1]; return min(k),max(k)
pg=profil(lambda y:minimize(lambda p:III(lambda O:du(p[0],y,1.,O),p[1]),[A,hB],method="Nelder-Mead").fun,G,.01); ph_=profil(lambda h:minimize(lambda p:III(lambda O:du(p[0],p[1],1.,O),h),[A,G],method="Nelder-Mead").fun,hB,.0008)
print(f"     III: g = {G:.2f} ({pg[0]:.2f} bis {pg[1]:.2f}), m* = {A:.3f}, Umkehrpunkt z = {1/A-1:.2f}, H0 = {100*hB:.1f} ({100*ph_[0]:.1f} bis {100*ph_[1]:.1f}); Lambda-Modell Om = {L3.x[0]:.3f}, H0 = {100*L3.x[1]:.1f}; g = 2 cos phi: phi = {math.degrees(math.acos(G/2)):.0f} Grad")
w=mn2(lambda p:II(LM(*p)),[[.3,-1.]]); kf=mn2(lambda p:II(du(*p)),[[.58,-1.,.85],[.58,-.6,1.]])
print(f"     zum Vergleich in II: Lambda-Modell mit freiem w {w.fun-L2.fun:+.1f}; hier mit freiem Exponenten {kf.x[2]:.2f}: {kf.fun-L2.fun:+.1f}, das sind {kf.fun-f2.fun:+.1f} gegen Exponent 1")
check("Masse und Zeit: so gut wie das Lambda-Modell, mit einer freien Zahl mehr (III)", f3.fun-L3.fun<4, f"{f3.fun-L3.fun:+.1f}")
check("auch ohne gerechnete Schallstrecke (II)", f2.fun-L2.fun<4, f"{f2.fun-L2.fun:+.1f}")
check("Quadrate von Masse und Zeit sind ausgeschlossen", q2.fun-L2.fun>25, f"{q2.fun-L2.fun:+.0f}")
check("120 Grad passen bis z = 2,3, nicht aber bis z = 1090, auch bei vierfachem Fehler des Massstabs", t1.fun<=L1.fun and min(t2.fun-L2.fun, m1(lambda A:II(du(A,-1),P14(.006)),(.4,.9)).fun-m1(lambda o:II(LM(o),P14(.006)),(.2,.5)).fun)>25)

print("--- 4 Licht, H0")
A2,G2=f2.x; sl=lambda O:(lambda K:rs(K,1060)*bf(bvec(K),dv[:13],P13)[1])(du(A2,G2,1.,O))
print(f"     Schallstrecke gerechnet/gemessen bei H0 = 68,0: ohne Licht {sl(1e-12):.2f}, nur Licht {sl(wg/h0**2):.2f}, Licht und Neutrinos {sl(OL):.3f}")
check("mit Licht und Neutrinos stimmt die Schallstrecke auf 2 %, ohne liegt sie weit daneben", abs(sl(OL)-1)<.02 and sl(1e-12)>1.5)
Kb=du(A,G,1.,O3); aE=brentq(lambda a:hB*math.sqrt(Kb(a))/a/hR-1,.9,2.5); wE=2*quad(lambda v:1/(v*math.sqrt(Kb(v*v))),1e-7,math.sqrt(aE),limit=800)[0]*hR/hB/math.pi; tE=9.7779/hB*quad(lambda a:1/math.sqrt(Kb(a)),1,aE)[0]
print(f"     H = c/R* = 66,82 km/s/Mpc wird bei m/m0 = {aE:.3f} erreicht, in {tE:.1f} Milliarden Jahren; Lichtweg bis dahin {wE:.4f} pi R*")
check("H laeuft: den Wert c/R* aus xi hat es nicht heute, sondern spaeter", aE>1)
z=np.linspace(0,2.3,60); Hd=np.sqrt(Kb(1/(1+z)))*(1+z); cpl=lambda p:p[0]*(1+z)**3+(1-p[0])*(1+z)**(3*(1+p[1]+p[2]))*np.exp(-3*p[2]*z/(1+z))
c=minimize(lambda p:((np.sqrt(np.abs(cpl(p)))/Hd-1)**2).sum(),[.31,-.85,-.4],method="Nelder-Mead",options=dict(maxiter=9000,maxfev=9000,xatol=1e-7,fatol=1e-12)).x
n=(A+1/A+G)/(1-O3*(1+A**-4)); print(f"     in der Sprache des Lambda-Modells: w0 = {c[1]:.2f}, wa = {c[2]:.2f}; Zerlegung a^-3 (Materie): {A/n:.3f}, a^-1 (ihr Spiegelbild): {1/A/n:.2f}, a^-2: {G/n:.2f}; gewoehnliche Materie {wb/hB**2:.3f}; Spiegelbild des Lichts {O3/A**4:.1e}")
check("im Lambda-Modell saehe das wie eine veraenderliche Dunkle Energie aus: w0 > -1, wa < 0", c[1]>-1 and c[2]<0)
check("der Materieteil ist weit groesser als die gewoehnliche Materie", A/n>5*wb/hB**2, f"{A/n:.2f} gegen {wb/hB**2:.3f}")

print("--- 5 Einfluss des Lambda-Modells auf die Daten")
fid=LM(.315); fb=bvec(fid); fs=snm(fid); ff=bf(fb,dv[:13],P13)[1]
def mix(K,e):
    b=bvec(K); s=bf(np.append(b,Dz(K)),dv,PM)[1]; m=np.append((1-e)*s*b+e*ff*fb,s*Dz(K)); return bf(m,dv,PM)[0]+snf((1-e)*snm(K)+e*fs)
aus=[]
for e in (0,.1,.2,.3):
    l=m1(lambda o:mix(LM(o),e),(.15,.6)); q=mn2(lambda p:mix(du(*p),e),[[A2,G2]]); aus.append(q.fun-l.fun); print(f"     Beimischung {100*e:.0f} %: Masse und Zeit gegen Lambda-Modell {q.fun-l.fun:+.1f}, g = {q.x[1]:.2f}")
check("steckt das Bezugsmodell in den Daten, verschiebt das den Vergleich nicht zu Ungunsten des Massenlaufs", max(aus)<=aus[0]+.5, f"{aus[0]:+.1f} bis {aus[-1]:+.1f}")

print("--- 6 Wachstum der Strukturen")
def wachs(K,o):
    def f(x,y): a=math.exp(x); e=1e-4; dl=(math.log(K(a*(1+e)))-math.log(K(a*(1-e))))/(2*e); return [y[1],1.5*o/(a*K(a))*y[0]-(dl/2+1)*y[1]]
    return solve_ivp(f,[math.log(1/1091),0],[1,1],rtol=1e-8).y[0,-1]
wd,wl=wachs(Kb,wb/hB**2),wachs(LM(L3.x[0],-1.,wr/L3.x[1]**2),L3.x[0]); print(f"     Wachstum der Unterschiede seit der Hintergrundstrahlung: gewoehnliche Materie allein {wd:.0f}-fach, Lambda-Modell {wl:.0f}-fach")
check("gewoehnliche Materie allein laesst Strukturen viel zu langsam wachsen; das leistet erst die Ladung (Dok. 417)", wd<wl/20)
print(f"\n{n_ok}/{n_all} bestanden"); sys.exit(n_ok!=n_all)
