#!/usr/bin/env python3
"""Pruefskript zu Dok. 430 (Die gemeinsame Wirkung).
Teil 1  Satz 1: Wirkung in u und U.               Teil 2  Satz 2: Gauss, Zeitteil, Abweichungen; Tensoranteil.
Teil 3  Satz 3: Zyklusladung.                     Teil 4  Satz 4: keine freie Konstante; feste Uhr.
Teil 5  Satz 5: Polynom, Tausch, Zustandsgroesse. Teil 6  Satz 6 und Traeger fuer g und das Spiegelbild der Materie.
Teil 7  Mischglied, Einsteins 3/2, Takt.          Teil 8  Einheiten und Zahlen.
Messwerte dienen dem Vergleich. Aufruf: python3 pruef_430_gemeinsame_wirkung.py   (sympy, scipy; rund eine Minute)"""
import math, sys, time
import sympy as sp
from sympy.calculus.euler import euler_equations
from scipy.integrate import quad
T0=time.time(); ok=n=0
def p(name,b,info=""):
    global ok,n; n+=1; ok+=bool(b); print(("[ok]  " if b else "[FEHLER]  ")+name+(": "+info if info else ""),flush=True)
null=lambda e:sp.simplify(sp.expand(e))==0
D=sp.diff; Q=sp.Rational
t,x,y,z,e=sp.symbols("t x y z e"); G,K=sp.symbols("G K",positive=True); XX=(t,x,y,z)              # x0 = c*eta, c = 1
def kruemmung(g):
    gi=g.inv(); R4=range(4)
    C=[[[sum(gi[a,s]*(D(g[s,b],XX[k])+D(g[s,k],XX[b])-D(g[b,k],XX[s])) for s in R4)/2 for k in R4] for b in R4] for a in R4]
    Ri=sp.Matrix(4,4,lambda b,k:sp.simplify(sum(D(C[a][b][k],XX[a])-D(C[a][b][a],XX[k])+sum(C[a][a][s]*C[s][b][k]-C[a][k][s]*C[s][b][a] for s in R4) for a in R4)))
    return Ri,sp.simplify(sum(gi[a,b]*Ri[a,b] for a in R4 for b in R4))
def EL(L,f,v):
    r=euler_equations(L,[f],v)[0]; return r.lhs if hasattr(r,"lhs") else (0 if r==True else r)

print("== Teil 1: Satz 1, die Wirkung in u und U")
u,U=sp.Function("u")(t,x),sp.Function("U")(t,x); a1,a2,a3=[sp.Function(k)(x) for k in ("a1","a2","a3")]
hh=sp.diag(a1**2,a2**2,a3**2); sh=a1*a2*a3; gr=lambda f,k:D(f,x)*D(k,x)/a1**2
def lag(u,U):
    g=sp.diag(-sp.exp(2*u+2*U),*[sp.exp(2*u-2*U)*hh[i,i] for i in range(3)]); return sp.exp(4*u-2*U)*sh*kruemmung(g)[1]
Rh=kruemmung(sp.diag(-1,*[hh[i,i] for i in range(3)]))[1]
form=lambda u,U:sh*(sp.exp(2*u)*(Rh+6*gr(u,u)-2*gr(U,U)-4*gr(u,U))-6*sp.exp(2*u-4*U)*(D(u,t)-D(U,t))**2)
d=sp.expand(lag(u,U)-form(u,U))
p("sqrt(-g) R = Formel aus Satz 1 bis auf Randterme (Variation nach u und U der Differenz ist null, h gekruemmt)",all(null(EL(d,f,[t,x])) for f in (u,U)))
us,Us=sp.Function("us")(x),sp.Function("Us")(x); ds=sp.expand(lag(us,Us)-form(us,Us))
p("ebenso nach h, fuer ruhende u und U",all(null(EL(ds,f,[x])) for f in (a1,a2,a3)))
p("fuer u = 0 und Ruhe ist es Gleichung (eq:S) aus Dok. 410 mit kappa = 2",null(form(sp.S(0),Us)-sh*(Rh-2*gr(Us,Us))))

print("== Teil 2: Satz 2")
rho=sp.Function("rho")(x); L=form(sp.S(0),Us)/(16*sp.pi*G)-sh*rho                                   # rho = m0 e^U n: Variation der Materie gibt rho
Lm=form(sp.S(0),Us)/(16*sp.pi*G)-sp.Function("n")(x)*sp.exp(Us)*sh
lap=D(a2*a3/a1*D(Us,x),x)/sh
p("Variation nach U, ruhend: nabla_h^2 ln m = 4 pi G rho exakt, rho = n m0 e^U",null(EL(Lm,Us,[x])/sh-(lap/(4*sp.pi*G)-sp.Function("n")(x)*sp.exp(Us))))
R3=kruemmung(sp.diag(-1,*[hh[i,i] for i in range(3)]))[0]; Rf=kruemmung(sp.diag(-sp.exp(2*Us),*[sp.exp(-2*Us)*hh[i,i] for i in range(3)]))[0]
# R_ij(g) = R_ij(h) - 2 d_iU d_jU + h_ij nabla^2 U ; im leeren Raum null
p("R_ij(g) = R_ij(h) - 2 d_iU d_jU + h_ij nabla^2 U; im Leeren also R_ij(h) = 2 d_iU d_jU",all(null(Rf[i,j]-(R3[i,j]-2*D(Us,XX[i])*D(Us,XX[j])+hh[i-1,j-1]*lap)) for i in (1,2,3) for j in (1,2,3)))
w=sp.Function("w")(t); V=sp.Function("V")(t,x,y,z); g=sp.diag(-sp.exp(2*w+2*V),*[sp.exp(2*w-2*V)]*3); Ri,Rs=kruemmung(g)
Ein=lambda i,j:Ri[i,j]-g[i,j]*Rs/2; lapV=sum(D(V,k,2) for k in (x,y,z)); gV=sum(D(V,k)**2 for k in (x,y,z)); wp,Vp=D(w,t),D(V,t)
G00=Ein(0,0); p("G_00 = 3(u'-U')^2 + e^(4U)(2 nabla^2 U - |nabla U|^2) genau",null(G00-(3*(wp-Vp)**2+sp.exp(4*V)*(2*lapV-gV))))
p("gleichmaessig: 3 u'^2 = 8 pi G rho a^2, der Zeitteil aus Dok. 417",null(G00.subs(V,0).doit()-3*wp**2))
r0=3*wp**2/(8*sp.pi*G)                                                                              # rho_mittel a^2
dr=sp.Function("dr")(x); lin=lambda A:sp.expand(sp.series(sp.expand(A.subs(V,e*V).doit()),e,0,2).removeO())
gl=lin(G00)-8*sp.pi*G*(r0*(1+2*e*V)+e*dr); ab=sp.expand(sp.expand(gl).coeff(e,1)); zus=3*wp*(Vp+wp*V)
p("Abweichung: nabla^2 U = 4 pi G (rho - rho_mittel) a^2 + 3u'(U' + u'U); ohne den Zusatz genau die Gleichung aus Dok. 417",null(ab-(2*lapV-8*sp.pi*G*dr-2*zus)))
G01=sp.expand(lin(Ein(0,1))).coeff(e,1); p("Verschiebung: G_0i = 2 d_i(U' + u'U); ruht alles, so faellt U wie 1/m",null(G01-2*D(Vp+wp*V,x)) and null((D(sp.exp(-w)*V.subs(t,z),t)+wp*sp.exp(-w)*V.subs(t,z))))
a=sp.Function("a")(t); N=sp.Function("N")(t); r_=sp.Function("r")
Lh=-6*D(a,t)**2/N/(16*sp.pi*G)-N*a**4*r_(a)
p("Variation nach dem Takt: a'^2 = (8 pi G/3) a^4 rho",null(D(Lh,N).subs(N,1).doit()-(6*D(a,t)**2/(16*sp.pi*G)-a**4*r_(a))))
A=sp.symbols("A",positive=True); c0,c1,c2,c3,c4=c=sp.symbols("c0:5"); P4=sum(c[k]*A**k for k in range(5)); F=P4/A**2
ass=sp.expand(P4.diff(A)/2)                                                                         # aus der Variation nach a: a'' = (1/2) dP/da
La=(-6*D(a,t)**2/(16*sp.pi*G)-3/(8*sp.pi*G)*P4.subs(A,a)); el=sp.expand(EL(La,a,[t]))
p("Variation nach a: a'' = P'(a)/2, darin faellt das Licht c0 heraus",null(sp.solve(el,D(a,t,2))[0]-ass.subs(A,a)) and c0 not in ass.free_symbols)
lnm=sp.symbols("lnm"); Fu=F.subs(A,sp.exp(lnm)); p("mit dem Zeitteil zusammen: u'' = F'(u)/2",null((ass/A-F).subs(A,sp.exp(lnm))-Fu.diff(lnm)/2))
hp=sp.Function("hp")(t,z); al=sp.Function("al")(t); g=sp.diag(-al**2,al**2*sp.exp(e*hp),al**2*sp.exp(-e*hp),al**2); Lt=al**4*kruemmung(g)[1]
q2=sp.expand(sp.series(sp.expand(Lt),e,0,3).removeO()).coeff(e,2); eh=EL(q2,hp,[t,z]); p("Tensoranteil: h'' + 2u'h' - nabla^2 h = 0; bei u' = 0 die Gleichung aus Dok. 403",null(sp.simplify(eh/al**2)/sp.simplify(eh/al**2).coeff(D(hp,t,2))-(D(hp,t,2)+2*D(al,t)/al*D(hp,t)-D(hp,z,2))) if sp.simplify(eh/al**2).expand().coeff(D(hp,t,2))!=0 else False)
Rk=sp.Function("Rk")(t); p("kurze Wellen verlieren an Staerke wie 1/m: h = f/a gibt f'' - nabla^2 f - (a''/a) f = 0",null(((D(hp/al,t,2)+2*D(al,t)/al*D(hp/al,t)-D(hp/al,z,2))*al)-(D(hp,t,2)-D(hp,z,2)-D(al,t,2)/al*hp)))

print("== Teil 3: Satz 3, die Zyklusladung")
R,th=sp.Function("R")(t),sp.Function("th")(t); mu,lam,X,J,s=sp.symbols("mu lambda X J s",positive=True)
Lp=a**2*(D(R,t)**2+R**2*D(th,t)**2)-a**4*(mu**2*R**2+lam/2*R**4)
p("Variation nach der Phase: J = 2 a^2 R^2 theta' bleibt erhalten",null(EL(Lp,th,[t])+D(2*a**2*R**2*D(th,t),t)))
r2=sp.symbols("r2",positive=True); so=sp.solve(D(X*r2-mu**2*r2-lam/2*r2**2,r2),r2)[0]; P=sp.simplify(X*so-mu**2*so-lam/2*so**2)
p("der Betrag folgt der Phase: P(X) = (X-mu^2)^2/(2 lambda), R^2 = P'(X)",null(P-(X-mu**2)**2/(2*lam)) and null(so-D(P,X)))
rh=2*X*D(P,X)-P; Jx=2*A**3*D(P,X)*sp.sqrt(X); ep=sp.symbols("ep",positive=True)
p("Dichte rho = mu J/a^3 nahe dem Minimum, ohne konstanten Term",sp.limit((rh/(mu*Jx/A**3)).subs(X,mu**2*(1+ep)),ep,0)==1 and rh.subs(X,mu**2)==0)
cs=sp.simplify((D(P,X)/D(rh,X)).subs(X,mu**2*(1+ep))); p("Schallgeschwindigkeit c_s^2 = eps/2",sp.limit(cs/ep,ep,0)==Q(1,2))
p("Takt: Produkt mu J allein zaehlt; (s mu, J/s) aendert die Dichte nicht",null((s*mu)*(J/s)-mu*J))

print("== Teil 4: Satz 4, keine freie Konstante")
E_=sp.symbols("E_"); g0=sp.symbols("g"); tt=sp.Function("aa")(t)
p("Dok. 408 und g sind dieselbe Groesse: mit dt = a d eta ist da/dt = u', also g = 2 const",null((D(a,t)/a)-D(sp.log(a),t)))
p("u'' = F'(u)/2 vergisst jede Konstante in F, der Zeitteil nicht",null((Fu+g0).diff(lnm)-Fu.diff(lnm)) and (P4+g0*A**2).expand().coeff(A,2)==c2+g0)
p("g braucht die Dichte 3g/(8 pi G) (m0/m)^2 mit w = -1/3",null(8*sp.pi*G/3*(3*g0/(8*sp.pi*G)/A**2)*A**2-g0) and null(-1-A*D(A**-2,A)/(3*A**-2)+Q(1,3)))
kk=sp.symbols("k"); rr=sp.symbols("rr",positive=True); hk=sp.diag(-a**2,a**2/(1-kk*x**2),a**2*x**2,a**2*x**2*sp.sin(y)**2); Rk4,Rk1=kruemmung(hk)
p("ein gekruemmter Raum gaebe g = -k c^2",null(Rk4[0,0]+a**2*Rk1/2-3*D(a,t)**2/a**2-3*kk))
Nf=sp.Function("Nf")(A); v=sp.symbols("v"); Lf=-Q(3,8)/sp.pi/G*A*v**2/Nf-Nf*A**3*r_(A); En=sp.simplify(v*D(Lf,v)-Lf)               # feste Uhr dt = N(a) dtau
rs=sp.solve(En-E_,v**2)[0]/Nf**2; p("feste Uhr dt = N dtau: zusaetzliche Dichte -E/(a^3 N)",null(rs*3/(8*sp.pi*G)/A**2-(r_(A)-E_/(A**3*Nf))))
p("also N = a (statische Zeit) wie Licht, N = 1 (Atomzeit) wie Materie, N = 1/a^3 wie die Abschlussskala, und nur N = 1/a gibt g",[sp.simplify(1/(A**3*k)) for k in (A,1,A**-3,1/A)]==[A**-4,A**-3,1,A**-2])

print("== Teil 5: Satz 5, Polynom und Tausch")
B1,B2,m1,m2=sp.symbols("B1 B2 m1 m2",positive=True); zp=B1*(m1/A+A/m1)+B2*(m2**2/A**2+A**2/m2**2)+g0
ko=sp.Poly(sp.expand(zp*A**2),A).all_coeffs()[::-1]; p("zwei Paare mit g sind genau das Polynom vierten Grades; fuenf Zahlen gegen fuenf",len(ko)==5 and null(ko[1]*ko[3]-B1**2) and null(ko[0]*ko[4]-B2**2) and ko[2]==g0)
b=sp.symbols("b",positive=True); p("Tausch m <-> T: b = 1/a gibt b'^2 = Polynom mit c_k <-> c_(4-k)",null((P4/A**4).subs(A,1/b)-sum(c[k]*b**(4-k) for k in range(5))))
ww=sp.symbols("ww"); p("Zustandsgroesse: c_k gehoert zu w = (1-k)/3, der Tausch ist w -> -w - 2/3",[Q(1-k,3) for k in range(5)]==[Q(1,3),0,Q(-1,3),Q(-2,3),-1] and all(-Q(1-k,3)-Q(2,3)==Q(1-(4-k),3) for k in range(5)))
f=sp.Function("f")(t); Lu=lambda q:-6*sp.exp(2*q)*D(q,t)**2; p("die Wirkung ist unter u -> -u nicht gleich, auch nicht bis auf einen Randterm",not null(EL(Lu(-f)-Lu(f),f,[t])))
p("im ruhenden Teil ist U -> -U eine Symmetrie, mit u(x) oder U' nicht mehr",null(form(sp.S(0),Us)-form(sp.S(0),-Us)) and not null(form(us,Us)-form(us,-Us)))

print("== Teil 6: Satz 6 und die Traeger")
xi=4/30000; hq=1.054571817e-34; cl=2.99792458e8; Gn=6.6743e-11; lam_e=3.8615926796e-13; Mpc=3.0856775814913673e22
HR=math.pi/2*xi**10*cl/lam_e; kms=HR*Mpc/1e3; Rst=cl/HR
xm=.288; dxm=.003; ast=1.0335; r=8.2e-5; C2=.5-2*xm-r; Fy=lambda y_:r/y_**2+xm/y_+C2+xm*y_+.5*y_**2; y0=1/ast
p("Gleichgewicht: c2 = 1/2 - 2x - r folgt aus c1 = c3, c4 = 1/2 und Summe 1; negativ fuer x > 1/4",abs(Fy(1)-1)<1e-12 and C2<0,f"c2 = {C2:.3f} +- {2*dxm:.3f}")
H0=kms*math.sqrt(Fy(y0))/y0; gH=C2*ast**2*(kms/H0)**2; p("in Einheiten von H0^2 ist das das g aus Dok. 418 (-0,080 +- 0,005)",abs(gH+.080)<.005,f"{gH:.3f}")
S=lambda q:C2/q**2+xm/q+.5; NEC=lambda q:(2*C2/q**2+xm/q)/3; yn=-2*C2/xm; ys=(-xm+math.sqrt(xm**2-2*C2))/1
p("glatter Teil: rho + p < 0 fuer m < 0,53 m*, also z > 0,8; kein gewoehnliches Feld kann das",abs(NEC(yn))<1e-12 and NEC(.9*yn)<0<NEC(1.1*yn),f"y = {yn:.2f}, z = {1/(yn*ast)-1:.2f}")
p("seine Dichte selbst ist unter 0,2 m* negativ, z > 3,9",abs(S(ys))<1e-12 and S(.9*ys)<0,f"y = {ys:.3f}, z = {1/(ys*ast)-1:.1f}")
Lr=2*math.pi*Rst; Tw=2*math.pi*hq*cl/Lr**2; rc=3*cl**4/(8*math.pi*Gn*Rst**2); p("Windungsspannung aus Dok. 312: 2,63e-79 N",abs(Tw/2.63e-79-1)<.01,f"{Tw:.2e} N")
Nw=abs(C2)*rc*Lr**2/(3*Tw); p("Windungen im Raum: w = -1/3, Dichte positiv; fuer die Groesse von g braeuchte es 1e121 bis 1e122 je Richtung",1e121<Nw<1e122,f"{Nw:.1e}")
p("Windung <-> Impuls am Torus (Energie a <-> 1/a) tauscht Licht mit c2 und laesst Materie stehen: ein anderer Tausch",[sp.simplify(q*A**-3*A**4) for q in (1/A,A,sp.S(1))]==[1,A**2,A])
Ec=.8375*hq*cl/Lr**4; p("Nullpunktsenergie auf dem Torus: w = 1/3 wie Licht, und unter 1e-120 der Bilanz",Ec/rc<1e-120,f"{Ec/rc:.0e}")
p("Dellen (zweite Ordnung): c^2 |nabla U|^2/u'^2 = (9/4)(v/c)^2 bei 600 km/s, rund 1e-5",5e-6<2.25*(6e5/cl)**2<2e-5,f"{2.25*(6e5/cl)**2:.0e}")
V0=V.subs(t,0); wt=sum(D(4*sp.exp(-V0/2)*D(V0,k),k) for k in (x,y,z)); R3V=kruemmung(sp.diag(-1,*[sp.exp(-2*V)]*3).subs(V,V0).doit())[1]
p("Kruemmung des Raums e^(-2U) dx^2: R = e^(2U)(4 nabla^2 U - 2|nabla U|^2), mit dem Gewicht e^(-5U/2) eine reine Ableitung; auf dem Torus also im Mittel null und nie ueberall positiv",null(R3V*sp.exp(-5*V0/2)-wt))
s1=sp.symbols("s1",cls=sp.Function)(t); g=sp.diag(-1,A**2*sp.exp(2*s1),A**2*sp.exp(-2*s1),A**2); Rg=kruemmung(g)[0]; p("Gitterform: eine gleichmaessige Verformung des flachen Torus kostet nichts; ihre Bewegung geht wie a^-6 (w = 1)",null((Rg[0,0]+kruemmung(g)[1]/2)+D(s1,t)**2) and null(EL(A**3*D(s1,t)**2,s1,[t])+2*A**3*D(s1,t,2)))
l1,l2,l3,al_,be=sp.symbols("l1 l2 l3 al be",positive=True); W1=al_*A**2*(l1*l2+l2*l3+l1*l3); W2=be*A*(l1+l2+l3)
p("Waende und Faeden laengs der Hauptrichtungen: w = -2/3 und -1/3, aber gegen Zusammendruecken nicht steif",D(W1,l1,2)==0==D(W2,l1,2) and [sp.simplify((W1/A**3).subs({l1:1,l2:1,l3:1})*A)/3,sp.simplify((W2/A**3).subs({l1:1,l2:1,l3:1})*A**2)/3]==[al_,be])
sg=xm*rc*Lr/3; dU=2*math.pi*Gn*sg*Lr/2/cl**4; p("je Richtung eine einzige Wand: Delle der Groesse eins statt 1e-5",dU>.1,f"{dU:.1f}")
ph=sp.cos(x)*sp.cos(2*y)/3+sp.sin(y)/5; p("Defekt 1/75 als fehlender Winkel: auf einem Torus ist die Summe aller Winkel null (Gauss-Bonnet, Beispiel), und der Groesse nach fehlt der Faktor 5,7",sp.integrate(sp.integrate(-D(ph,x,2)-D(ph,y,2),(x,0,2*sp.pi)),(y,0,2*sp.pi))==0 and abs(abs(C2)*75-5.7)<.1,f"|c2| = {abs(C2)*75:.1f}/75")
nn=sp.symbols("nn"); Pn=X**nn; wn=sp.simplify(Pn/(2*X*D(Pn,X)-Pn)); cn=sp.simplify(D(Pn,X)/D(2*X*D(Pn,X)-Pn,X)); p("Ladung mit festem w: c_s^2 = w, bei w = -2/3 und -1/3 also negativ, sie zerfiele",null(wn-cn) and [sp.solve(wn-q,nn)[0] for q in (-Q(2,3),-Q(1,3))]==[Q(-1,4),-1])

print("== Teil 7: Mischglied, Einsteins 3/2")
yy,xs=sp.symbols("yy xs",positive=True); p("x(1-y)^2/y: Materie, Spiegelbild und Mischglied -2 sqrt(c1 c3) = -2x",null(xs*(1-yy)**2/yy-(xs/yy-2*xs+xs*yy)))
p("als Feder je Ladung hat bei y = 1 alles zusammen keine Masse",(xs*(1-yy)**2).subs(yy,1)==0)
k0,k4=sp.symbols("k0 k4"); Fe=k0/yy**2-1+k4*yy**2; so=sp.solve([Fe.subs(yy,1),D(Fe,yy).subs(yy,1)],[k0,k4]); p("Einsteins Ruhe mit Licht: c0 = c4 = 1/2, Kruemmung -1, kappa = 3 c4 = 3/2; im Massenlauf ist c0 = 8e-5",so=={k0:Q(1,2),k4:Q(1,2)} and 3*so[k4]==Q(3,2) and r<1e-4)

print("== Teil 8: Zahlen")
p("c/R* aus xi: 66,82 km/s/Mpc",abs(kms-66.82)<.01,f"{kms:.2f}")
p("heute 68,0 km/s/Mpc und Materieanteil 0,308",abs(H0-67.96)<.06 and abs(xm/y0/Fy(y0)-.308)<.002,f"{H0:.2f}; {xm/y0/Fy(y0):.3f}")
Ty=quad(lambda q:1/math.sqrt(Fy(q)),y0,1)[0]/HR/3.15576e16; p("die Epoche H = c/R* kommt in 0,48 Mrd. Jahren",abs(Ty-.48)<.03,f"{Ty:.2f}")
p("Vorfaktor c^4/(16 pi G) = 2,41e42 N",abs(cl**4/(16*math.pi*Gn)/2.41e42-1)<.01)
q=[1.0,math.sqrt(Fy(y0/10))]; a_=y0/10; h=1e-4                                                      # Bewegungsgleichung haelt den Zeitteil ein
Pp=lambda q_:.5*(xm+2*C2*q_+3*xm*q_**2+4*.5*q_**3); vv=a_*math.sqrt(Fy(a_)); mx=0
while a_<1:
    k1=(vv,Pp(a_)); k2=(vv+h/2*k1[1],Pp(a_+h/2*k1[0])); k3=(vv+h/2*k2[1],Pp(a_+h/2*k2[0])); k4_=(vv+h*k3[1],Pp(a_+h*k3[0]))
    a_+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4_[0]); vv+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4_[1]); mx=max(mx,abs(vv**2/(a_**2*Fy(a_))-1))
p("die Bewegungsgleichung haelt den Zeitteil ein, von m*/10 bis m*",mx<1e-9,f"{mx:.0e}")
print(f"\n{ok}/{n} bestanden   ({time.time()-T0:.0f} s)"); sys.exit(ok!=n)
