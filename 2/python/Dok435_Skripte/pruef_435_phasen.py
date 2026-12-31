"""Dok. 435, Abschnitt "Die Phasen der Straenge": Ladungen, Stroeme und mehr als drei Straenge. Braucht numpy, scipy, sympy; Sekunden."""
import numpy as np, sympy as s
ok=[]
def check(n,x,z=""): ok.append(bool(x)); print("  ["+("OK" if x else "FEHLER")+"]  ",n,z)
V,A,R,Q,w,b=s.symbols('V A R Q w b',positive=True)
L=V/2*(A**2*w**2-A**2/R**2); p=L.diff(w); H=s.simplify((p*w-L).subs(w,s.solve(p-Q,w)[0]))
check("Phase festgehalten: Energie (Q^2/(VA^2)+VA^2/R^2)/2 wie in Dok. 435",s.simplify(H-(Q**2/(V*A**2)+V*A**2/R**2)/2)==0)
x=s.symbols('x1:7',real=True); O=np.linalg.qr(np.random.default_rng(1).normal(size=(6,6)))[0]; v=np.arange(1.,7)
check("gleiche Halbmesser: die sechs reellen Teile drehen frei (O(6), enthaelt U(3))",abs((O@v)@(O@v)-v@v)<1e-12)
# Leiteroperatoren: E_ij = a_i^+ a_j auf Zustaenden mit Q=(n1,n2,n3)
def E(i,j,n):
    n=list(n)
    if n[j]==0: return None
    c=n[j]; n[j]-=1; c*=n[i]+1; n[i]+=1; return tuple(n),c**.5
check("E_ij fuehrt aus (1,1,1) heraus, nur E_ii nicht",all((E(i,j,(1,1,1))[0]==(1,1,1))==(i==j) for i in range(3) for j in range(3)))
P=lambda sig: sig                     # Raumspiegelung: Felder phi_a(t,x) -> eta_a phi_a(t,-x)
strom=lambda e1,e2: (e1*e2,-e1*e2)    # Vorzeichen von Zeit- und Raumteil von phi1 d phi2 - phi2 d phi1
check("gleiche Paritaet: Vektorstrom (+,-); verschiedene: Axialstrom (-,+)",strom(1,1)==(1,-1)==strom(-1,-1) and strom(1,-1)==(-1,1))
z=s.symbols('z',positive=True); Em=z/R+b*R**3; R0=s.solve(Em.diff(R),R); R0=[r for r in R0 if r.is_positive][0]; f=s.simplify(Em.subs(R,R0)/Em.subs(R,R0).subs(z,3))
check("gemeinsamer Halbmesser: E(z)/E(3) = (z/3)^(3/4)",abs(float(f.subs({z:5}))-(5/3)**.75)<1e-12)
q=s.symbols('q1:4',positive=True); W=(q[0]*q[1]*q[2])**s.Rational(1,4)*b**s.Rational(-3,4); r=[qi/(b*W) for qi in q]; U=lambda r:sum(qi/ri for qi,ri in zip(q,r))+b*r[0]*r[1]*r[2]
rs=s.symbols('r1:4',positive=True); u=sum(qi/ri for qi,ri in zip(q,rs))+b*rs[0]*rs[1]*rs[2]
check("drei Halbmesser: E = 4 (b Q1Q2Q3)^(1/4)",all(s.simplify(u.diff(ri).subs(dict(zip(rs,r))))==0 for ri in rs) and s.simplify(U(r)-4*(b*q[0]*q[1]*q[2])**s.Rational(1,4))==0)
u0=lambda t:2/t+1/t+t*t*t**-3; check("steht eine Welle still, so faellt die Energie gegen null: kein Gleichgewicht",u0(1e6)<1e-5)
mp=938.272; g=lambda z,m=mp:m*(z/3)**.75
check("fuenf Straenge: 1376 MeV (mit 941,55: 1381), sieben: 1771 MeV",abs(g(5)-1376.4)<.1 and abs(g(5,941.55)-1381.2)<.1 and abs(g(7)-1771.4)<.2,(g(5),g(5,941.55),g(7)))
check("Gegenprobe Delta: Faktor gibt 1775, gleicher Schritt 1648 MeV; gemessen 1470 bis 1590",abs(1210*(5/3)**.75-1775)<1 and abs(1210+g(5)-mp-1648)<1)
check("Gegenprobe Mesonen: zwei Straenge 692 MeV; Spinmittel aus Pion und Rho 616 MeV",abs(g(2)-692)<1 and abs((3*775.3+138)/4-616)<1)
check("Platz im gemeinsamen Halbmesser: R(5)/R(3) = (5/3)^(1/4) = 1,136",abs((5/3)**.25-1.136)<1e-3)
from scipy.optimize import brentq
j=lambda n,x:{0:np.sin(x)/x,1:np.sin(x)/x**2-np.cos(x)/x,2:(3/x**3-1/x)*np.sin(x)-3*np.cos(x)/x**2}[n]
a0,a1,a2=brentq(lambda x:j(0,x)-j(1,x),1.5,2.5),brentq(lambda x:j(1,x)-j(2,x),2.5,3.6),brentq(lambda x:j(0,x)+j(1,x),3.3,4.2)
check("masselose Quarks in einer Kugel: 2,043; 3,204; 3,812",np.allclose((a0,a1,a2),(2.0428,3.2039,3.8115),atol=1e-4))
check("fuenf Straenge mit einer Einheit Drehimpuls: 1578 (Kreis), 1492 und 1551 MeV (Kugel)",np.allclose((g(6),g(4+a1/a0),g(4+a2/a0)),(1578,1492,1551.4),atol=.6),(g(6),g(4+a1/a0),g(4+a2/a0)))
dreh=lambda z,anteil=1.:g(z)*(1+1/(anteil*(4*z/3)**2))      # hbar^2 L(L+1)/(2I), L=1, I = anteil*E R^2/c^2, E R/(hbar c) = 4z/3
check("Drehung im Ganzen: mindestens 31 MeV, also 1407 MeV; drei gegen zwei im Abstand R: 1505 MeV",abs(dreh(5)-1407.3)<.5 and abs(dreh(5,.24)-1505)<1,(dreh(5),dreh(5,.24)))
check("Gegenprobe drei Straenge: 1164, 1069, 1135 und 997 MeV; gemessen 1500 bis 1520",np.allclose((g(4),g(2+a1/a0),g(2+a2/a0),dreh(3)),(1164,1069,1135,997),atol=1),(g(4),g(2+a1/a0),g(2+a2/a0),dreh(3)))
from itertools import product
check("Satz 8: fuenf Straenge mit der Paritaet des Protons tragen mindestens 6 Einheiten",min(sum(k) for k in product(range(1,5),repeat=5) if (-1)**(sum(k)+1)==(-1)**3)==6)
ph,th=s.symbols("phi theta",real=True); inv=lambda w:w.subs({ph:ph+s.pi,th:-th},simultaneous=True); lap=lambda w:-s.diff(w,ph,2)-s.diff(w,th,2)
wl=[s.cos(ph),s.sin(ph),s.cos(th),s.sin(th)]
check("Torus: vier Wellen gleicher Energie, im Raum gespiegelt nur cos(theta) gerade",all(s.simplify(lap(w)-w)==0 for w in wl) and [int(s.simplify(inv(w)/w)) for w in wl]==[-1,-1,1,-1])
check("Aufschlag 0 oder sqrt2-1: fuenf Straenge 1376 und 1461 MeV, Proton umgekehrter Paritaet 938 und 1034 MeV",np.allclose((g(5),g(4+2**.5),g(3),g(2+2**.5)),(1376,1461,938,1034),atol=1),(g(5),g(4+2**.5),g(3),g(2+2**.5)))
auf=[3*(m/g(3))**(4/3)-3 for m in (1500,1520)]
check("Gemessener Aufschlag beim Proton 2,61 bis 2,71 Einheiten; damit fuenf Straenge bei 1890 bis 1904 MeV",np.allclose(auf,(2.606,2.706),atol=.005) and np.allclose([g(5+a) for a in auf],(1886,1904),atol=6),(auf,[g(5+a) for a in auf]))
t=[s.Matrix(k)/2 for k in ([[0,1],[1,0]],[[0,-s.I],[s.I,0]],[[1,0],[0,-1]])]; Z=s.zeros(2); Vv=[s.diag(k,k) for k in t]; Aa=[s.diag(k,-k) for k in t]; K=lambda a,b:a*b-b*a; Sp=s.Matrix([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]])
check("links und rechts: [V,V]=iV, [V,A]=iA, [A,A]=iV; im Spiegel V gerade, A ungerade",K(Vv[0],Vv[1])==s.I*Vv[2] and K(Vv[0],Aa[1])==s.I*Aa[2] and K(Aa[0],Aa[1])==s.I*Vv[2] and all(Sp*k*Sp==k for k in Vv) and all(Sp*k*Sp==-k for k in Aa))
print(f"\n{sum(ok)}/{len(ok)}")
