"""Dok. 435, Abschnitt "Die Phasen der Straenge": Ladungen, Stroeme und mehr als drei Straenge. Braucht numpy, sympy; Sekunden."""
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
print(f"\n{sum(ok)}/{len(ok)}")
