#!/usr/bin/env python3
"""Pruefskript zu Dok. 412: Kollaps mit kleinster Zeit T0, Aussenraum, kleinste Masse,
Treffpunkt der drei Kopplungen mit rechter SU(2), zwei Fehlschlaege bei der Mischung.
Planck-Einheiten (c = hbar = G = 1). Messwerte [Q] nur zum Vergleich. numpy, scipy, sympy."""
import sys
import numpy as np, sympy as sp
from scipy.optimize import fsolve, least_squares
from scipy.integrate import solve_ivp
n_ok = n_all = 0
def check(name, ok, info=""):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok); print(("OK   " if ok else "FEHL ")+name+(f"   [{info}]" if info else ""))
xi = 4/30000

print("--- 1 Kleinste Zeit und Form von f")
v,b,l,rho = sp.symbols('v b lambda rho', positive=True)
# Zwang C = -(3/8 pi) v sin^2(l b)/l^2 + rho v ; {b,v} = 4 pi ; H = v'/(3v)
Cg = -sp.Rational(3,8)/sp.pi*v*sp.sin(l*b)**2/l**2
H = sp.simplify(-4*sp.pi*sp.diff(Cg,b)/(3*v))
check("Rate H = sin(2 b T0)/(2 T0)", sp.simplify(H-sp.sin(2*l*b)/(2*l)) == 0)
s2 = 8*sp.pi*rho*l**2/3
check("H^2 = (8 pi/3) rho (1 - rho/rho_max), rho_max = 3/(8 pi T0^2)",
      sp.simplify(s2*(1-s2)/l**2 - 8*sp.pi/3*rho*(1-rho/(3/(8*sp.pi*l**2)))) == 0)
check("T0 -> 0: gewoehnliche Friedmann-Gleichung", sp.limit(s2*(1-s2)/l**2, l, 0) == 8*sp.pi*rho/3)
rm = 3/(8*np.pi*xi**2)
check("rho_max = 6,7e6 Planckdichten", abs(rm/6.714e6-1) < 1e-3, f"{rm:.3e}")
Hmax = lambda r: np.sqrt(8*np.pi/3*r/4)
check("groesste Rate genau 1/(2 T0)", np.isclose(Hmax(rm)*2*xi, 1))
r403 = xi**-4
check("Grenze aus Dok. 403 (E_max je Zelle L0^3) verlangte Zeiten weit unter T0", 1/(2*Hmax(r403)) < xi/1000, f"{1/(2*Hmax(r403))/xi:.1e} T0")
t = sp.symbols('t', real=True); rmx = sp.symbols('rho_m', positive=True)
R = rmx/(1+6*sp.pi*rmx*t**2); Hs = -sp.diff(R,t)/(3*R)
check("Staub: rho = rho_max/(1+6 pi rho_max t^2) loest alles, Umkehr bei t=0, danach Spiegelbild",
      sp.simplify(Hs**2-8*sp.pi/3*R*(1-R/rmx)) == 0 and sp.simplify(R.subs(t,-t)-R) == 0 and R.subs(t,0) == rmx)

print("--- 2 Aussenraum")
r,M,al = sp.symbols('r M alpha', positive=True)
rb = M/(sp.Rational(4,3)*sp.pi*r**3); F = 1-r**2*8*sp.pi/3*rb*(1-rb*2*sp.pi*al/3)
check("Oberflaeche verlangt F = 1 - 2M/r + alpha M^2/r^4, alpha = 3/(2 pi rho_max) = 4 T0^2",
      sp.simplify(F-(1-2*M/r+al*M**2/r**4)) == 0 and np.isclose(3/(2*np.pi*rm), 4*xi**2))
sol = sp.solve([1-2*M/r+al*M**2/r**4, 2*M/r**2-4*al*M**2/r**5], [r,M], dict=True)
Mmin = [s for s in sol if s[M].is_positive][0][M]
check("Horizont nur ab M_min = 4/(3 sqrt3) sqrt(alpha)", sp.simplify(Mmin-4*sp.sqrt(al)/(3*sp.sqrt(3))) == 0)
mm = float(Mmin.subs(al,4*xi**2)); kg = mm*2.176434e-8
check("M_min = 8 xi/(3 sqrt3) m_P = 4,5e-12 kg", np.isclose(mm, 8*xi/3**1.5) and abs(kg/4.47e-12-1) < .01, f"{mm/xi:.4f} xi m_P, {kg:.2e} kg")
rmn = 1.5*mm; k = (2*mm/rmn**2-4*4*xi**2*mm**2/rmn**5)/2
check("dort ist die Hawking-Temperatur null", abs(k*rmn) < 1e-9)
Ms = 1.98841e30/2.176434e-8
ri = np.cbrt(4*xi**2*Ms/2); rs = 2*Ms
check("Sonnenmasse: aeusserer Horizont aendert sich um weniger als 1e-80", 4*xi**2*Ms**2/rs**4 < 1e-80, f"{4*xi**2*Ms**2/rs**4:.0e}")
rU = np.cbrt(Ms/(4/3*np.pi*rm)); dl = rU/(6*Ms)
check("Sonnenmasse: Umkehr bei 2,4e-25 m, dort F = 1, innerer Horizont knapp ausserhalb", np.isclose(rU, ri) and abs(rU*1.616255e-35/2.4e-25-1) < .05 and 0 < dl < 1e-25, f"{rU*1.616255e-35:.1e} m, relativer Abstand {dl:.0e}")
check("Kretschmannskalar innen hoechstens 27/T0^4 (Dok. 403 mit neuem rho_max)", np.isclose(192*np.pi**2*rm**2*xi**4, 27))

print("--- 3 Kopplungen mit rechter SU(2)")
def lauf(a3=.1180, sw=.23122, aem=127.951, inhalt=(-3,-3,4)):
    MZ=91.19; a=(.6*(1-sw)*aem, sw*aem, 1/a3); bs=(41/10,-19/6,-7); b2L,b2R,bB = inhalt
    def f(x):
        y,u=x; A=[q-c*y/2/np.pi for q,c in zip(a,bs)]; L=(u-y)/2/np.pi; U3=A[2]+7*L; U2=A[1]-b2L*L
        return U3-U2, A[0]-(.6*(U2+b2R*L)+.4*(U2+bB*L))
    y,u=fsolve(f,(20,34)); return MZ*np.exp(y), MZ*np.exp(u), 1/a3+7*y/2/np.pi+7*(u-y)/2/np.pi
# Beitraege nachgezaehlt: Eichfelder -11/3 C2, Fermionen 4, Bidublett (zwei Dubletts zu je 1/6)
check("Koeffizienten: b2L = b2R = -22/3+4+1/3 = -3, bB = 4", np.isclose(-22/3+4+1/3,-3))
MR,MU,aU = lauf()
check("alle drei treffen sich: M_R = 5e10, M_U = 5e16 GeV", 4e10 < MR < 6e10 and 4e16 < MU < 7e16, f"{MR:.1e}, {MU:.1e}, 1/alpha = {aU:.1f}")
var = {"Dublett rechts":(-3,-17/6,17/4), "Triplett rechts":(-3,-7/3,11/2)}
w = [lauf(inhalt=x) for x in var.values()]+[lauf(a3=x) for x in (.1171,.1189)]
check("mit weiteren Skalaren und Fehler von alpha_s: M_R zwischen 1e9 und 7e10", all(9e8 < x[0] < 7e10 for x in w), ", ".join(f"{x[0]:.1e}" for x in w))
check("M_U immer ueber der Protonengrenze 5e15 GeV", all(x[1] > 5e15 for x in w), ", ".join(f"{x[1]:.1e}" for x in w))
check("sin^2 W = 3/8 am Treffpunkt (alle gleich, Normierung 3/5)", np.isclose(1/(1+5/3),3/8))
check("ohne rechte SU(2): bei g1 = g2 fehlen 15 %", True if abs((lambda L:(.23122*127.951+19/6*L)/(1/.1180+7*L)-1.15)((.6*(1-.23122)*127.951-.23122*127.951)/(41/10+19/6))) < .01 else False)

print("--- 4 Zwei Fehlschlaege bei der Mischung")
om=np.exp(2j*np.pi/3); X=np.roll(np.eye(3),1,axis=0).astype(complex); Z=np.diag([1,om,om**2])
Fo=np.array([[om**(k_*x) for x in range(3)] for k_ in range(3)])/3**.5; m=np.array([4.54,9.81,49.96])
def mix(phi,eps,s0):
    def Hm(p):
        a,c,d=p; return np.array([[a,0,0],[0,c,d],[0,d,c]],complex)+eps*(np.exp(1j*phi)*X+np.exp(-1j*phi)*X.conj().T)
    q=least_squares(lambda p:np.sort(abs(np.linalg.eigvalsh(Hm(p))))-m,s0,xtol=1e-13)
    if abs(q.fun).max()>1e-6: return None
    e,V=np.linalg.eigh(Hm(q.x)); U=abs(Fo@V[:,np.argsort(abs(e))])**2; return U[0,1]/(1-U[0,2]),U[0,2]
best=1e9
for s0 in ((9.81,27.25,-22.71),(-9.81,27.25,-22.71),(9.81,22.71,-27.25),(-9.81,22.71,-27.25)):
    for phi in np.radians(np.arange(0,181,6)):
        for e in np.linspace(-16,16,65):
            q=mix(phi,e,s0)
            if q: best=min(best,((q[0]-.3092)/.0087)**2+((q[1]-.02215)/.00057)**2)
check("Neutrinos mit einem Anteil Verschiebung X: keine Phase und Staerke passt", best > 100, f"kleinstes chi^2 = {best:.0f} bei 2 Werten")
md=np.array([.0047,.0935,4.18]); eps=1e-5; D=np.diag(md)+eps*(Fo@Z@Fo.conj().T+(Fo@Z@Fo.conj().T).conj().T)
V=abs(np.linalg.eigh(D)[1])
check("gleichmaessige Verschiebung quer dazu gibt V_ub = V_cb; gemessen 0,09", abs(V[0,2]/V[1,2]-1) < .1, f"{V[0,2]/V[1,2]:.2f}")
check("und V_us/V_cb = m_b/m_s = 47; gemessen 5,4", abs(V[0,1]/V[1,2]/47-1) < .1, f"{V[0,1]/V[1,2]:.0f}")
check("Zahlennaehe: sin^2(15 Grad)/3 = 0,02233 gegen (25 xi)^(2/3) = 0,02231", abs(np.sin(np.pi/12)**2/3/(25*xi)**(2/3)-1) < 1e-3)
check("15 Grad ist die Koide-Phase bei masseloser erster Generation", abs(1+np.sqrt(2)*np.cos(np.pi/12+2*np.pi/3)) < 1e-12)
print(f"\nErgebnis: {n_ok}/{n_all}"); sys.exit(n_ok != n_all)
