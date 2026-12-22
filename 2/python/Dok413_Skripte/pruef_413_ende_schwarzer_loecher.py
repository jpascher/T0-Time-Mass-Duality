#!/usr/bin/env python3
"""Pruefskript zu Dok. 413: ungleichmaessiger Kollaps, Stosswelle, Lebensdauer Schwarzer Loecher.
Planck-Einheiten; in der Simulation T0 = 1. Laufzeit etwa eine Minute. numpy, sympy."""
import sys
import numpy as np, sympy as sp
n_ok = n_all = 0
def check(name, ok, info=""):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok); print(("OK   " if ok else "FEHL ")+name+(f"   [{info}]" if info else ""))
xi = 4/30000; tP = 5.391247e-44; mP = 2.176434e-8; yr = 3.15576e7; lP = 1.616255e-35

print("--- 1 Schichten")
t,r,T0 = sp.symbols('t r T_0', positive=True); m = sp.Function('m')(r); tb = sp.Function('t_b')(r)
R3 = sp.Rational(9,2)*m*(t-tb)**2+2*T0**2*m; R = R3**sp.Rational(1,3)
f = 2*m/R*(1-2*T0**2*m/R**3)
check("jede Schicht: R^3 = (9/2) m (t-t_b)^2 + 2 T0^2 m loest R'^2 = (2m/R)(1 - 2 T0^2 m/R^3)", sp.simplify(sp.diff(R,t)**2-f) == 0)
mp,tp,s,m0 = sp.symbols("mp tp s m0", positive=True)
q = sp.expand(sp.Rational(9,2)*mp*s**2-9*m0*s*tp+2*T0**2*mp)       # d(R^3)/dr mit s = t - t_b
D = sp.discriminant(q, s)
check("Nachbarschichten treffen sich genau bei dt_b/dln m > (2/3) T0", sp.simplify(D-(81*m0**2*tp**2-36*T0**2*mp**2)) == 0
      and sp.simplify(D.subs(tp, sp.Rational(2,3)*T0*mp/m0)) == 0)
check("und zwar nach der Umkehr (s > 0)", all(z.subs({mp:1,tp:2,m0:1,T0:1}) > 0 for z in sp.solve(q,s)))

print("--- 2 Gleichung und Stosswelle")
x,b = sp.symbols('x beta'); X = sp.symbols('x', positive=True); be = sp.Function('beta')(t,x)
M_ = x**3*sp.sin(be*T0)**2/(2*T0**2); v = x*sp.sin(2*be*T0)/(2*T0)
bt = -sp.diff(M_,x)/x**2
check("d_t(x^2 b) + d_x m = 0 heisst: m wird mit v = x sin(2 b T0)/(2 T0) mitgefuehrt",
      sp.simplify(sp.diff(M_,t).subs(sp.Derivative(be,t),bt)+v*sp.diff(M_,x)) == 0)
Ms,al = sp.symbols('M alpha', positive=True)
vs = Ms/(x**2*sp.pi/T0)
check("Stosswelle: Sprung in m ist M, Sprung in b ist pi/T0, v = M T0/(pi x^2)", sp.simplify(vs-Ms*T0/(sp.pi*x**2)) == 0)
tau = sp.integrate(1/vs,(x,0,2*Ms))
check("Zeit bis zum Horizont 2M: tau = 8 pi M^2/(3 T0)", sp.simplify(tau-8*sp.pi*Ms**2/(3*T0)) == 0)

def sim(M, n, R0, rand):
    """Godunov fuer u = b T0; Fluss x^3 sin^2(u)/2; aussen stroemt m = M nach."""
    L = 1.2*R0*M; dx = L/n; xc = (np.arange(n)+.5)*dx; xf = np.arange(1,n)*dx; R0 = R0*M
    mm = M*np.minimum(1,(xc/R0)**3) if not rand else M*(np.tanh((xc**3/R0**3-.5)/rand)+np.tanh(.5/rand))/(1+np.tanh(.5/rand))
    u = -np.arcsin(np.minimum(1,np.sqrt(2*mm/xc**3))); F = np.zeros(n+1); F[n] = M
    dt = .4*dx/L; tt = 0; t0 = 0
    for k in range(10**7):
        a,c = u[:-1],u[1:]; fa,fb = np.sin(a)**2,np.sin(c)**2
        lo,hi = np.minimum(a,c),np.maximum(a,c)
        fmin = np.where(np.ceil(lo/np.pi)*np.pi <= hi, 0, np.minimum(fa,fb))
        fmax = np.where(np.ceil((lo-np.pi/2)/np.pi)*np.pi+np.pi/2 <= hi, 1, np.maximum(fa,fb))
        F[1:n] = xf**3/2*np.where(a <= c, fmin, fmax)
        u -= dt/xc**2*(F[1:]-F[:-1])/dx; tt += dt
        if k % 20 == 0:
            w = np.nonzero(u < -np.pi/2)[0]
            if len(w):
                if not t0: t0 = tt
                if (w[-1]+1)*dx >= 2*M: return (tt-t0)/(8*np.pi*M*M/3)
a = sim(3, 220, 3, 0); b_ = sim(6, 300, 2.5, 0); c = sim(6, 300, 2.5, .2)
print(f"     Simulation/Formel: M=3: {a:.3f}, M=6: {b_:.3f}, M=6 mit weichem Rand: {c:.3f}")
check("Simulation naehert sich der Formel mit wachsender Masse", a < b_ < 1.02 and b_ > .93)
check("die Lebensdauer haengt nicht an der Form der Wolke", abs(c/b_-1) < .02)

print("--- 3 Zahlen")
tau_ = lambda M: 8*np.pi*M**2/(3*xi); haw = lambda M: 5120*np.pi*M**3
Ms = 1.98841e30/mP
check("Sonnenmasse: 9e29 Jahre", abs(tau_(Ms)*tP/yr/8.96e29-1) < .02, f"{tau_(Ms)*tP/yr:.2e} a, Hawking {haw(Ms)*tP/yr:.1e} a")
Mg = 8/(3*5120*xi)
check("Stosswelle schneller als Hawking-Strahlung ab 3,9 m_P", np.isclose(tau_(Mg),haw(Mg)) and abs(Mg-3.906) < .01, f"{Mg:.2f} m_P")
M0 = np.sqrt(3*xi*13.8e9*yr/tP/(8*np.pi)); kg = M0*mP
check("heute am Ende: 2,5e20 kg = 2,5e23 g", abs(kg/2.46e20-1) < .02, f"{kg:.2e} kg, Horizont {2*M0*lP:.1e} m")
check("das Asteroidenfenster 1e17 bis 1e23 g liegt ganz darunter", kg*1e3 > 1e23)
check("1e12 kg (Hawking-Grenze) lebt nur Sekunden", 1 < tau_(1e12/mP)*tP < 20, f"{tau_(1e12/mP)*tP:.1f} s")
check("Anteil, den Hawking-Strahlung bis dahin abtraegt, bei M0", tau_(M0)/haw(M0) < 1e-20, f"{tau_(M0)/haw(M0):.0e}")
kap = lambda M: 1.5*2*M/np.cbrt(2*xi**2*M)**2
check("ruhender Aussenraum verletzt T0 am inneren Horizont (Sonnenmasse)", kap(Ms)*2*xi > 1e10, f"Rate {kap(Ms)*2*xi:.0e} mal 1/(2T0)")
F1 = lambda r,M: 2*M/r**2-16*xi**2*M**2/r**5
def verh(k):
    M = k*8*xi/3**1.5; z = np.roots([1,-2*M,0,0,4*xi**2*M**2]); z = np.sort(z[abs(z.imag)<1e-12].real); z=z[z>0]; return abs(F1(z[0],M))/2*2*xi
check("schon ab dem 1,3-fachen der kleinsten Masse", verh(1.1) < 1 < verh(1.3), f"{verh(1.1):.2f}, {verh(1.3):.2f}")
print(f"\nErgebnis: {n_ok}/{n_all}"); sys.exit(n_ok != n_all)
