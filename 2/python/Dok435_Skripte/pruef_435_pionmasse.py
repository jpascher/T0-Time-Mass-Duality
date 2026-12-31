#!/usr/bin/env python3
"""Dok. 435, Abschnitt "Warum das Pion so leicht ist". Braucht numpy, scipy, sympy; Laufzeit Sekunden. MeV, fm."""
import numpy as np
from scipy.optimize import brentq
ok=[]
def check(t,b,w=""): ok.append(bool(b)); print("  [OK]  " if b else "  [FEHLER]",t,w)
N=938.272; hc=197.327
# Satz 11 an der kleinsten Darstellung: Isospin 1/2, Partner umgekehrter Parität; V = T*1, A = T*sigma_x, P = 1*sigma_z
T=[np.array(m,complex)/2 for m in([[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]])]; e=np.eye(2); sx=2*T[0]; sz=2*T[2]
V=[np.kron(sz*0+e,t) for t in T]; A=[np.kron(sx,t) for t in T]; P=np.kron(sz,e); K=lambda a,b:a@b-b@a
check("Satz 11: [A1,A2]=iV3, A ungerade, V gerade",np.allclose(K(A[0],A[1]),1j*V[2]) and all(np.allclose(P@a@P,-a) for a in A) and all(np.allclose(P@v@P,v) for v in V))
p=np.array([1,0,0,0],complex); x=A[0]@p
check("A1 auf das Proton: nicht null, umgekehrte Parität",np.linalg.norm(x)>0 and np.allclose(P@x,-x) and np.allclose(P@p,p))
rng=np.random.default_rng(2); h=rng.normal(size=(2,2)); h=h+h.T; H0=np.kron(h,e)
S=sum(K(H0,a)@K(H0,a).conj().T for a in A).trace().real
lam=np.linalg.eigvalsh(h@np.eye(2)); check("Vertauscht die Energie mit den A, so sind beide Massen gleich (sonst Kommutator ungleich null)",S>1e-6 and np.allclose(K(np.kron(3*e,e),A[0]),0))
# Eigenbewegung des Ganzen abziehen: M^2 = E^2 - n (hbar c/R)^2 am Minimum der Energie
M=lambda n,k:np.sqrt((4*k/3)**2-n)*(k/3)**-.25
for D,soll in((1210,(314,853,1952)),(1232,(265,870,1976))):
    c=brentq(lambda c:M(3,3+8*c)/M(3,3-8*c)-D/N,.001,.12); s=N/M(3,3-8*c)
    w=[s*M(n,n+c*y) for n,y in((2,-16),(2,16/3),(6,8/3))]
    check(f"Delta {D}: Pion, rho, sechs Stränge",np.allclose(w,soll,atol=1),w)
    k=3-8*c; R=hc*np.sqrt((4*k/3)**2-3)/N; check("   Halbmesser des Protons rund 0,63 fm",.625<R<.64,R)
    check("   Masse über alle R: beim Pion K^2<2, also Absturz; beim Proton K^2>3",(2-16*c)**2<2 and k*k>3,((2-16*c)**2,k*k))
# Kaon gegen Pion
pi,ka=138.04,((497.611**2+493.677**2)/2)**.5
for name,u,d,st in(("FFGFT, Dok. 006",2.272,4.734,94.76),("gemessen",2.20,4.69,92.74)):
    v=(st+(u+d)/2)/(u+d); check(f"Kaon aus dem Pion, Quarkmassen {name}: 516 bis 517 MeV, gemessen 496",515<pi*v**.5<519 and abs(ka-495.6)<.1,(v,pi*v**.5,(ka/pi)**2))
import sympy as sy
a,b_,h,x=sy.symbols("a b h x",positive=True); p1,p2,p3=sy.symbols("p1:4",real=True); r=sy.sqrt(x**2+p1**2+p2**2+p3**2)
for name,W in(("s^4-s^2",lambda s:b_*s**4-a*s**2),("s^2 ln s",lambda s:b_*s**2*sy.log(s)-a*s)):
    st=sy.diff(W(r),p1,2).subs({p1:0,p2:0,p3:0}); check(f"Satz 12, W={name}: Steifigkeit quer = W'(x)/x, im Minimum h/x",sy.simplify(st-sy.diff(W(x),x)/x)==0)
m=139.57; k=3*(m/941.55)**(4/3); check("Pion mit einer Kopplung: K=0,2354 (88,23 % weniger), kappa=0,9596",abs(k-.23535)<1e-4 and abs(1-k/2-.8823)<1e-4 and abs(1-(m/694.66)**2-.9596)<1e-4)
print(f"\n{sum(ok)}/{len(ok)}")
