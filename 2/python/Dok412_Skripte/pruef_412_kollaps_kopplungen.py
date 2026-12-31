#!/usr/bin/env python3
"""Pruefskript zu Dok. 412: Kollaps mit kleinster Zeit T0, Aussenraum, kleinste Masse,
Treffpunkt der drei Kopplungen mit rechter SU(2) (eine und zwei Schleifen), zwei Fehlschlaege bei der Mischung.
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

print("--- 3 Kopplungen mit rechter SU(2), eine Schleife")
def lauf(a3=.1180, sw=.23122, aem=127.951, inhalt=(-3,-3,4)):
    MZ=91.19; a=(.6*(1-sw)*aem, sw*aem, 1/a3); bs=(41/10,-19/6,-7); b2L,b2R,bB = inhalt
    def f(x):
        y,u=x; A=[q-c*y/2/np.pi for q,c in zip(a,bs)]; L=(u-y)/2/np.pi; U3=A[2]+7*L; U2=A[1]-b2L*L
        return U3-U2, A[0]-(.6*(U2+b2R*L)+.4*(U2+bB*L))
    y,u=fsolve(f,(20,34)); return MZ*np.exp(y), MZ*np.exp(u), 1/a3+7*y/2/np.pi+7*(u-y)/2/np.pi
# Beitraege nachgezaehlt: Eichfelder -11/3 C2, Fermionen 4, Bidublett (zwei Dubletts zu je 1/6)
check("Koeffizienten: b2L = b2R = -22/3+4+1/3 = -3, bB = 4", np.isclose(-22/3+4+1/3,-3))
MR,MU,aU = lauf()
check("eine Schleife: alle drei treffen sich, M_R = 5e10, M_U = 5e16 GeV", 4e10 < MR < 6e10 and 4e16 < MU < 7e16, f"{MR:.1e}, {MU:.1e}, 1/alpha = {aU:.1f}")
var = {"Dublett rechts":(-3,-17/6,17/4), "Triplett rechts":(-3,-7/3,11/2)}
w = [lauf(inhalt=x) for x in var.values()]+[lauf(a3=x) for x in (.1171,.1189)]
check("eine Schleife, mit weiteren Skalaren und Fehler von alpha_s: M_R zwischen 1e9 und 7e10", all(9e8 < x[0] < 7e10 for x in w), ", ".join(f"{x[0]:.1e}" for x in w))
check("eine Schleife: M_U immer ueber der Protonengrenze 5e15 GeV", all(x[1] > 5e15 for x in w), ", ".join(f"{x[1]:.1e}" for x in w))
check("sin^2 W = 3/8 am Treffpunkt (alle gleich, Normierung 3/5)", np.isclose(1/(1+5/3),3/8))
check("ohne rechte SU(2): bei g1 = g2 fehlen 15 %", True if abs((lambda L:(.23122*127.951+19/6*L)/(1/.1180+7*L)-1.15)((.6*(1-.23122)*127.951-.23122*127.951)/(41/10+19/6))) < .01 else False)

print("--- 3b Dasselbe mit zwei Schleifen, zweites Vakuumfeld, Traeger")
pi, log = np.pi, np.log; L1 = 1/(16*pi**2)
def beta_sm(t, x, nl=3):
    """Standardmodell, d/d ln mu von (g', g, g_s, y_t, lambda), V = lambda |H|^4; drei Schleifen nach arXiv:1307.3536, Anhang B"""
    gp, g, c, y, l = x; p, w_, r, z = gp*gp, g*g, c*c, y*y; a = 5/3*p; K2, K3 = L1*L1, L1**3
    dp = L1*gp*p*41/6; dg = -L1*g*w_*19/6; dc = -7*L1*c*r; dy = L1*y*(4.5*z-17/12*p-9/4*w_-8*r)
    dl = L1*(24*l*l+12*l*z-6*z*z-3*l*(3*w_+p)+3/8*(2*w_*w_+(w_+p)**2))
    if nl > 1:
        dp += K2*gp*p*(199/18*p+9/2*w_+44/3*r-17/6*z); dg += K2*g*w_*(3/2*p+35/6*w_+12*r-3/2*z); dc += K2*c*r*(11/6*p+9/2*w_-26*r-2*z)
        dy += K2*y*(-12*z*z+z*(131/16*p+225/16*w_+36*r-12*l)+1187/216*p*p-3/4*p*w_+19/9*p*r-23/4*w_*w_+9*w_*r-108*r*r+6*l*l)
        dl += K2*(-312*l**3-144*l*l*z-3*l*z*z+30*z**3+80*l*z*r+45/2*l*z*w_+85/6*l*z*p-32*z*z*r-8/3*z*z*p-9/4*z*w_*w_+21/2*z*w_*p-19/4*z*p*p
              +l*l*(108*w_+36*p)-73/8*l*w_*w_+39/4*l*w_*p+629/24*l*p*p+305/16*w_**3-289/48*w_*w_*p-559/48*w_*p*p-379/48*p**3)
    if nl > 2:
        dp += gp*a*K3*(z*(189*z/16-29*r/5-471*w_/32-2827*a/800)+l*(-9*l/5+9*w_/10+27*a/50)+297*r*r/5+789*w_*w_/64-388613*a*a/24000-3*r*w_/5-137*r*a/75+123*w_*a/160)
        dg += g*w_*K3*(z*(147*z/16-7*r-729*w_/32-593*a/160)+l*(-3*l+1.5*w_+.3*a)+81*r*r+324953*w_*w_/1728-5597*a*a/1600+39*r*w_-r*a/5+873*w_*a/160)
        dc += c*r*K3*(z*(15*z-40*r-93*w_/8-101*a/40)+65*r*r/2+109*w_*w_/8-523*a*a/120+21*r*w_+77*r*a/15-3*w_*a/40)-2472.28*c*r**4*L1**4
        dy += y*K3*(z*z*(58.6028*z+198*l-157*r-1593*w_/16-2437*a/80)+l*z*(15*l/4+16*r-135*w_/2-127*a/10)+z*(363.764*r*r+16.990*w_*w_-24.422*a*a+48.370*r*w_+18.074*r*a+34.829*a*w_)
              +l*l*(-36*l+45*w_+9*a)+l*(-171*w_*w_/16-1089*a*a/400+117*a*w_/40)-619.35*r**3+169.829*w_**3+16.099*a**3+73.654*r*r*w_-15.096*r*r*a-21.072*r*w_*w_-22.319*r*a*a
              -321*r*w_*a/20-4.743*w_*w_*a-4.442*w_*a*a)
        dl += 2*K3*(l**3*(6011.35*l+873*z-387.452*w_-77.490*a)+l*l*z*(1768.26*z+160.77*r-359.539*w_-63.869*a)+l*l*(-790.28*w_*w_-185.532*a*a-316.64*w_*a)
              +l*z*z*(-223.382*z-662.866*r-5.470*w_-21.015*a)+l*z*(356.968*r*r-319.664*w_*w_-74.8599*a*a+15.1443*r*w_+17.454*r*a+5.615*w_*a)
              +l*w_*w_*(-57.144*r+865.483*w_+79.638*a)+l*a*a*(-8.381*r+61.753*w_+28.168*a)+z**3*(-243.149*z+250.494*r+74.138*w_+33.930*a)
              +z*z*(-50.201*r*r+15.884*w_*w_+15.948*a*a+13.349*r*w_+17.570*r*a-70.356*w_*a)+z*r*(16.464*w_*w_+1.016*a*a+11.386*w_*a)+z*w_*w_*(62.5*w_+13.041*a)
              +z*a*a*(10.627*w_+11.117*a)+r*(7.536*w_**3+.663*a**3+1.507*w_*w_*a+1.105*w_*a*a)-114.091*w_**4-1.508*a**4-37.889*w_**3*a+6.5*w_*w_*a*a-1.543*w_*a**3)
    return [dp, dg, dc, dy, dl]
def sm_lauf(E, mt=172.57, mh=125.20, as_=.1180, mw=80.3692):                     # Startwerte bei m_t nach arXiv:1307.3536, Gl. 55-60
    a, b, c, e = mt-173.34, mh-125.15, (as_-.1184)/.0007, (mw-80.384)/.014
    x = [.35830+.00011*a-.00020*e, .64779+.00004*a+.00011*e, 1.1666+.00314*c-.00046*a, .93690+.00556*a-.00042*c, .12604+.00206*b-.00004*a]
    return solve_ivp(beta_sm, (log(mt), log(E)), x, method='DOP853', rtol=1e-10, atol=1e-13, dense_output=True)
x_ = sm_lauf(1.2209e19, 173.34, 125.15, .1184, 80.384).y[:, -1]
check("Lauf im Standardmodell trifft die Werte der Quelle bei der Planck-Energie", np.allclose([x_[0]*(5/3)**.5, *x_[1:]], [.6154, .5055, .4873, .3825, -.0143], atol=2e-4), " ".join("%.4f" % z for z in x_))
def koeff(FE, SK, u1q):                                                          # Felder (Farbe, links, rechts, U(1)): Weyl-Fermionen, komplexe Skalare; ein und zwei Schleifen
    C3 = {1: 0, 3: 4/3}; C2 = lambda D: (D*D-1)/4
    cas = lambda f: np.array([C3[f[0]], C2(f[1]), C2(f[2]), u1q(f[3])]); ind = lambda f: cas(f)*f[0]*f[1]*f[2]/np.array([8, 3, 3, 1]); CG = np.array([3, 2, 2, 0.])
    b1 = -11/3*CG; b2 = np.diag(-34/3*CG**2)
    for f in FE: b1 = b1+2/3*ind(f); b2 = b2+np.outer(ind(f), 2*cas(f))+np.diag(10/3*CG*ind(f))
    for f in SK: b1 = b1+1/3*ind(f); b2 = b2+np.outer(ind(f), 4*cas(f))+np.diag(2/3*CG*ind(f))
    return b1, b2
b1_, b2_ = koeff([(3, 2, 1, 1/6), (3, 1, 1, 2/3), (3, 1, 1, 1/3), (1, 2, 1, 1/2), (1, 1, 1, 1)]*3, [(1, 2, 1, 1/2)], lambda z: .6*z*z); i3 = [3, 1, 0]
GEN = [(3, 2, 1, 1/3), (3, 1, 2, 1/3), (1, 2, 1, 1), (1, 1, 2, 1)]*3; PAAR = (1, 2, 2, 0)   # Generationen; Higgs-Feld mit zwei Paaren
SKA = {"ohne": [PAAR], "Dublett rechts": [PAAR, (1, 1, 2, 1)], "Triplett rechts": [PAAR, (1, 1, 3, 2)]}
check("Beiwerte: Standardmodell (ein und zwei Schleifen) und oberhalb von M_R", np.allclose(b1_[i3], [4.1, -19/6, -7]) and np.allclose(b2_[np.ix_(i3, i3)], [[3.98, 2.7, 8.8], [.9, 35/6, 12], [1.1, 4.5, -26]])
      and all(np.allclose(koeff(GEN, SKA[k_], lambda z: 3/8*z*z)[0], [-7, *y_]) for k_, y_ in (("ohne", (-3, -3, 4)), *var.items())))
def oben(sk, sm, lnMR, lnE, aR=None):                                            # 1/alpha (Farbe, links, rechts, B-L) bei lnE
    b1, b2 = koeff(GEN, SKA[sk], lambda z: 3/8*z*z); x = sm.sol(lnMR); a1, a2, a3 = [4*pi/z for z in (5/3*x[0]**2, x[1]**2, x[2]**2)]; aR = a2 if aR is None else aR
    return solve_ivp(lambda t, u: -(b1/(2*pi)+(b2@(1/u))/(8*pi*pi)), (lnMR, lnE), [a3, a2, aR, (a1-.6*aR)/.4], rtol=1e-10, atol=1e-10).y[:, -1]
def treff(sk):                                                                   # alle vier gleich am Treffpunkt
    def f(z): u = oben(sk, SM, z[0], z[1], z[2]); return [u[0]-u[1], u[2]-u[1], u[3]-u[1]]
    for st in ((24.5, 37.5, 38.), (22., 37.5, 37.)):
        z, _, ier, _ = fsolve(f, st, full_output=True)
        if ier == 1 and max(map(abs, f(z))) < 1e-6: return np.exp(z[0]), np.exp(z[1])
    return np.nan, np.nan
SM = sm_lauf(3e18); TR = {k_: treff(k_) for k_ in SKA}
check("zwei Schleifen: M_R = 1,1e11 ohne zweites Vakuumfeld, 6,5e10 mit rechtem Dublett, 3,0e9 GeV mit rechtem Triplett", all(abs(TR[k_][0]/z_-1) < .03 for k_, z_ in zip(SKA, (1.1e11, 6.5e10, 3.0e9))), ", ".join("%.2e" % z_[0] for z_ in TR.values()))
check("zwei Schleifen: M_U = 1,5 bis 1,8e16 GeV, ueber der Protonengrenze 5e15", all(1.45e16 < z_[1] < 1.80e16 for z_ in TR.values()), ", ".join("%.2e" % z_[1] for z_ in TR.values()))
E1 = 2*pi*xi*1.220890e19; lo_, hi_ = log(E1), log(1e19)
for _ in range(60):                                                              # M_R = E1: wo Farbe und linke Drehung gleich stark sind
    mi_ = (lo_+hi_)/2; u_ = oben("ohne", SM, log(E1), mi_); lo_, hi_ = (mi_, hi_) if (u_[0]-u_[1])*(lambda w_: w_[0]-w_[1])(oben("ohne", SM, log(E1), lo_)) > 0 else (lo_, mi_)
check("Traeger: erste Welle 2 pi/L_T = 2 pi xi E_P = 1,0e16 GeV; waere die rechte Drehung erst dort frei, fehlten der Hyperladung rund acht Einheiten in 1/alpha",
      abs(E1/1.023e16-1) < .005 and 7.8 < .4*(u_[1]-u_[3]) < 8.8 and abs(u_[0]-u_[1]) < 1e-6, "%.2e GeV, %.1f von %.0f" % (E1, .4*(u_[1]-u_[3]), u_[1]))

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
# Glieder der unteren Massenmatrix aus Massen und Mischung [Q: PDG 2026], alle Massen bei 2 GeV, obere Quarks als reine Wellen
s12_,A_,rb_,eb_=.22517,.826,.1576,.3556; mu_=np.array([2.16,92.9*11.761,92.9*11.761*271]); md_=np.array([4.70,92.9,92.9*11.761*4.580])   # MeV; m_t/m_c = 271
s23_=A_*s12_**2; w_=rb_+1j*eb_; z_=A_*s12_**3*w_*np.sqrt(1-s23_**2)/(np.sqrt(1-s12_**2)*(1-s23_**2*w_)); s13_,ei_=abs(z_),z_/abs(z_)
c12_,c23_,c13_=(np.sqrt(1-x*x) for x in (s12_,s23_,s13_))
CKM=np.array([[c12_*c13_,s12_*c13_,s13_/ei_],[-s12_*c23_-c12_*s23_*s13_*ei_,c12_*c23_-s12_*s23_*s13_*ei_,s23_*c13_],[s12_*s23_-c12_*c23_*s13_*ei_,-c12_*s23_-s12_*c23_*s13_*ei_,c23_*c13_]])
gl=np.array([[abs(M_[0,1]),abs(M_[0,2]),abs(M_[1,2])] for v_ in ((1,-1),(-1,1),(1,1),(-1,-1)) for M_ in [CKM@np.diag([v_[0]*md_[0],v_[1]*md_[1],md_[2]])@CKM.conj().T]])
check("Glieder 1-2, 1-3, 2-3 der unteren Quarks: rund 20, 19 und 210 MeV, bei jeder Wahl der Vorzeichen", np.all(abs(gl/[20,19,210]-1) < .09)
      and np.allclose(gl[:,2]/gl[:,:2].mean(1),10.5,atol=1) and np.allclose(gl[:,1]/gl[:,2],abs(CKM[0,2]/CKM[1,2]),rtol=.05), ", ".join("%.0f/%.0f/%.0f"%tuple(x) for x in gl))
def reihe(l,eps):                                       # offene Reihe: 1-3 null, erste Generation ohne eigene Masse, Eigenwerte l
    d=(1-eps)*l[2]; b=sum(l)-d; a2=-l[0]*l[1]*l[2]/d; c2=b*d-a2-l[0]*l[1]-l[0]*l[2]-l[1]*l[2]
    if a2 < 0 or c2 < 0: return None
    H_=np.array([[0,a2**.5,0],[a2**.5,b,c2**.5],[0,c2**.5,d]]); e_,U_=np.linalg.eigh(H_); return U_[:,np.argsort(abs(e_))]
def misch(p,vz):
    Uu=reihe(mu_*[vz[0],-vz[0],1],np.exp(p[0])); Ud=reihe(md_*[vz[1],-vz[1],1],np.exp(p[1]))
    return None if Uu is None or Ud is None else abs(Uu.T@(np.exp(1j*np.array([0,p[2],p[3]]))[:,None]*Ud))
zuf=np.random.default_rng(412); ziel=np.array([.22517,.04189,abs(CKM[0,2]/CKM[1,2])]); feh=np.array([.00068,.00075,.0022])
def anpass(grad,n,zahl):                                # Verdrehung 2-3 in jeder Sorte hoechstens grad; die ersten zahl Messgroessen anpassen
    g_=np.log(np.sin(np.radians(grad))**2); erg=[]
    for k_ in range(n):
        vz=zuf.choice([-1,1],2); st=[zuf.uniform(-9,g_),zuf.uniform(-9,g_),*zuf.uniform(0,2*np.pi,2)]
        def ab(p):
            V_=misch(p,vz); return [9e3]*zahl if V_ is None else ((np.array([V_[0,1],V_[1,2],V_[0,2]/V_[1,2]])-ziel)/feh)[:zahl]
        q=least_squares(ab,st,bounds=([-12,-12,-20,-20],[g_,g_,20,20]))
        if misch(q.x,vz) is not None: erg.append((abs(q.fun).max(),(lambda V_:V_[0,2]/V_[1,2])(misch(q.x,vz))))
    return erg
kl=[v_ for r_,v_ in anpass(6,60,2) if r_ < .1]
check("offene Reihe, Verdrehung 2-3 unter 6 Grad: V_ub/V_cb = 0,035 bis 0,055 um Wurzel(m_u/m_c) = 0,044; gemessen 0,09",
      len(kl) >= 15 and .034 < min(kl) and max(kl) < .056 and abs(np.median(kl)-np.sqrt(mu_[0]/mu_[1])) < .003 and abs(ziel[2]-.09) < .001, f"{len(kl)} Loesungen, {min(kl):.3f} bis {max(kl):.3f}")
eng,weit=min(anpass(20,60,3))[0],min(anpass(30,60,3))[0]
check("bis 20 Grad erreicht sie den Messwert nicht, mit groesserer Verdrehung schon; V_cb entspricht 2,4 Grad",
      eng > 3 and weit < .1 and round(np.degrees(np.arcsin(ziel[1])),1) == 2.4, f"groesste Abweichung {eng:.1f} gegen {weit:.2f} sigma")
check("Zahlennaehe: sin^2(15 Grad)/3 = 0,02233 gegen (25 xi)^(2/3) = 0,02231", abs(np.sin(np.pi/12)**2/3/(25*xi)**(2/3)-1) < 1e-3)
check("15 Grad ist die Koide-Phase bei masseloser erster Generation", abs(1+np.sqrt(2)*np.cos(np.pi/12+2*np.pi/3)) < 1e-12)

print("--- 5 Warum die Kraefte verschieden stark sind (eine Schleife)")
from scipy.optimize import brentq as bq
mz=mz_=91.188; ia=np.array([1/.1180,127.93*.23122,127.93*(1-.23122)*.6]); p2=2*np.pi
def g5(z):
    R,U,a=z; t1,t2=R-log(mz),U-R; r=ia[1]+19/6/p2*t1; return [ia[0]+7/p2*(t1+t2)-a, r+3/p2*t2-a, (ia[2]-4.1/p2*t1-.6*r)/.4-4/p2*t2-a]
R5,U5,a5=fsolve(g5,(24,38,46)); t1,t2=R5-log(mz),U5-R5
eig=-11/3/p2*np.array([3*(t1+t2),2*(t1+t2),.6*2*t2]); mat=4/p2*(t1+t2); hig=np.array([0,t1/6+t2/3,.1*t1+.2*t2])/p2
check("Zerlegung von 1/alpha bei M_Z: 46,3; Materie 21,6; Eigenwirkung -59,5/-39,7/-9,7; Higgs 0/1,3/0,8", np.allclose(a5+mat+eig+hig,ia,atol=1e-6) and abs(a5-46.3)<.1 and abs(mat-21.6)<.1 and np.allclose(eig,(-59.5,-39.7,-9.7),atol=.1) and np.allclose(hig,(0,1.3,.8),atol=.05), f"{a5:.2f}")
# Materie: 2/3 * Summe der Ladungsquadrate je Generation (Weyl-Felder), normiert wie die Spur
check("Materie gleich fuer alle drei: 4/3 je Generation", all(abs(2/3*x-4/3)<1e-12 for x in (.5*(2+1+1), .5*(3+1), .6*(6/36+3*4/9+3/9+2/4+1))))
Hm_=np.random.default_rng(1).normal(size=(3,3)); Hm_=Hm_@Hm_.T; Xm=np.roll(np.eye(3),1,axis=0); Zm=np.diag(np.exp(2j*np.pi/3*np.arange(3)))
mit=sum(np.linalg.matrix_power(Zm,b).conj().T@np.linalg.matrix_power(Xm,a).T@Hm_@np.linalg.matrix_power(Xm,a)@np.linalg.matrix_power(Zm,b) for a in range(3) for b in range(3))/9
check("Mass im Farbraum, vertraeglich mit X und Z: ein Vielfaches der Eins", np.allclose(mit,np.trace(Hm_)/3*np.eye(3)))
def as_(E): return solve_ivp(lambda t,y:[-y[0]**2*((33-2*(4 if np.exp(t)<4.18 else 5))/6/np.pi+(153-19*(4 if np.exp(t)<4.18 else 5))/12/np.pi**2*y[0])],(log(1.777),log(E)),[3*xi**.25],rtol=1e-9,max_step=.05).y[0,-1]
E5=bq(lambda E:as_(E)-np.pi/18,3,80); check("alpha_s = pi/18 bei 12 GeV", abs(E5-11.6)<.2, f"{E5:.1f}")

print("--- 6 Vier Wege zur gemeinsamen Staerke")
# Dreiheit auf dem D4-Gitter: ganzzahlige Matrix der Ordnung 3 (Hurwitz-Einheit w=(-1+i+j+k)/2 von links), in der Basis 1,i,j,k orthogonal
Aq=.5*np.array([[-1,-1,-1,-1],[1,-1,-1,1],[1,1,-1,-1],[1,-1,1,-1]])
check("Dreiheit: A^3=1, det(1-A)=9, keine feste Richtung", np.allclose(np.linalg.matrix_power(Aq,3),np.eye(4)) and abs(np.linalg.det(np.eye(4)-Aq)-9)<1e-9 and np.linalg.matrix_rank(np.eye(4)-Aq)==4)
check("Kreis mit R = l_P/xi: 1/alpha = 1/(4 xi^2) = 1,4e7; noetig waeren 13,6 l_P", abs(1/(4*xi**2)/1.406e7-1)<1e-3 and abs((4*46.34)**.5-13.6)<.05)
ind=2/np.pi*log(1/(2*np.pi*xi**2)); check("aus drei Generationen Materie: 1/alpha_U = 10,2; noetig 14 Generationen", abs(ind-10.19)<.02 and 13.5<3*46.34/ind<13.8, f"{ind:.2f}, {3*46.34/ind:.1f}")
check("mit Eigenwirkung der Farbe negativ", (4-11)/(2*np.pi)*log(1/(2*np.pi*xi**2))<0)
def runter(aU):                                                                  # von oben: 1/alpha_U, M_U = 2 pi xi E_P, M_R = xi^2 E_P; Ergebnis 1/alpha (Farbe, schwach, Hyperladung) bei m_t
    MU_,MR_=2*pi*xi*1.220890e19,xi**2*1.220890e19; b1,b2=koeff(GEN,SKA["ohne"],lambda z:3/8*z*z)
    u=solve_ivp(lambda t,u:-(b1/(2*pi)+(b2@(1/u))/(8*pi*pi)),(log(MU_),log(MR_)),[aU]*4,rtol=1e-10,atol=1e-10).y[:,-1]; ziel=np.array([.6*u[2]+.4*u[3],u[1],u[0]])
    inv_=lambda x:4*pi/np.array([5/3*x[0]**2,x[1]**2,x[2]**2]); x0=SM.sol(log(172.57))
    k=fsolve(lambda k:inv_(solve_ivp(beta_sm,(log(172.57),log(MR_)),[*k,x0[3],x0[4]],rtol=1e-9,atol=1e-11).y[:,-1])-ziel,x0[:3]); return inv_(k)[::-1],inv_(x0)[::-1]
v1,ms=runter(1/(162*xi)); v2,_=runter(74/75/(162*xi))
check("1/(162 xi) = 46,30 von oben gerechnet: 10,58/30,88/59,84 gegen 9,26/29,96/58,69", np.allclose(v1,(10.58,30.88,59.84),atol=.02) and np.allclose(ms,(9.26,29.96,58.69),atol=.02))
check("mit 74/75: 9,95/30,27/59,23", np.allclose(v2,(9.95,30.27,59.23),atol=.02))
aus=[]
for sk in SKA:
    z=fsolve(lambda z:(lambda u:[u[0]-u[1],u[2]-u[1],u[3]-u[1]])(oben(sk,SM,z[0],z[1],z[2])),(log(TR[sk][0]),log(TR[sk][1]),38.)); aus.append(oben(sk,SM,z[0],z[1],z[2])[0])
gl_=np.sort([log(2**a*3**b) for a in range(12) for b in range(8)]); zi=np.linspace(log(100),log(300),20001); quo=np.mean([min(abs(gl_-x))<.015 for x in zi])
check("zwei Schleifen: 1/alpha_U = 45,4 bis 45,6; Zahlen 2^a 3^b treffen jedes vierte Ziel auf 1,5 %", 45.4<min(aus) and max(aus)<45.62 and .2<quo<.3, ", ".join("%.2f"%x for x in aus)+f"; {quo:.2f}")
import itertools as it
w2=[v for r in (range(-6,7,2),range(-5,6,2)) for v in it.product(r,repeat=4) if 0<sum(x*x for x in v)<=24]     # doppelte Vektoren von D4*
sch={}
for v in w2: sch.setdefault(sum(x*x for x in v)//4,[]).append(v)
check("Schalen des dualen Gitters: 24, 24, 96, 24, 144, 96", [len(sch[q]) for q in range(1,7)]==[24,24,96,24,144,96])
omg=np.exp(2j*pi/3); gut=True
for q in sch:
    ix={v:i for i,v in enumerate(sch[q])}; Pm=np.zeros((len(ix),)*2)
    for v,i in ix.items(): Pm[ix[tuple(int(round(x)) for x in Aq@np.array(v))],i]=1
    P2=Pm@Pm; gut&=np.allclose([sum(np.trace(M_)*omg**(-r*j) for j,M_ in enumerate((np.eye(len(ix)),Pm,P2)))/3 for r in range(3)],len(ix)/3)
check("Satz C: in jeder Schale jede Phase genau ein Drittel", gut)
bo=koeff(GEN,SKA["ohne"],lambda z:3/8*z*z)[0]; ab=(bo[1]-bo[0])*sum(len(sch[q])/3/(2*pi)*log(q)/2 for q in (1,2,3))
check("Abstand Farbe gegen schwach bis zur dritten Schale rund 13", 12.5<ab<13.4, f"{ab:.1f}")
from mpmath import mp, zeta as mz, diff as mdiff
mp.dps=20; Zf=lambda s:24*mz(s)*mz(s-1)*(1-2**(1-s)); N10=[sum(d for d in range(1,q+1,2) if q%d==0)*24 for q in range(1,7)]; S0=float(-mdiff(Zf,0))
check("alle Schalen: N_q = 24 mal Summe der ungeraden Teiler; fester Teil von Summe N ln q = 2,44; Farbe +0,45, schwach +0,19", N10==[24,24,96,24,144,96] and abs(S0-2.4366)<1e-3 and np.allclose(-bo[:2]*S0/(12*pi),(.45,.19),atol=.01), f"{S0:.4f}")
nt=log(1/(2*pi*xi**2))/log(3**.5); check("29 Takte zwischen M_U und E_max; noetig 1,56 je Takt, Materie 0,35", abs(nt-29.1)<.1 and abs(45.5/nt-1.56)<.01 and abs(2/pi*log(3**.5)-.35)<.001)
# Beitraege zur Eigenwirkung je komplexem Spin-1-Feld (Farbe, schwach, Hyperladung): S-Paar (3,2)1/6, S (3,1)2/3, S und P (3,1)1/3, K (1,1)1, Paar K-L (1,2)1/2
be_=[]
for a_,s_,s1_,p_,k_,c_ in it.product(range(4),range(4),range(4),range(4),range(3),range(2)):
    if a_+s_<=3 and a_+s1_<=3 and k_+c_<=2: t_=(3+2*a_+s_+s1_+p_, 2+3*a_+c_, .2*a_+1.6*s_+.4*(s1_+p_)+1.2*k_+.6*c_); be_.append(max(t_)-min(t_))
check("Teilchenzoo: 600 Besetzungen, keine mit gleichen Betraegen, kleinster Abstand 1", len(be_)==600 and abs(min(be_)-1)<1e-9)
check("mit (3,2)5/6 (Ladung 4/3): 8, 8, 8; mit zwei K und einem Paar K-L: 3, 3, 3", np.allclose((3+2+2+1,2+3+3,.2+5+1.6+1.2),8) and np.allclose((3,2+1,2*1.2+.6),3))
from collections import Counter
def zerl(gew):                                                                   # Zerlegung unter SU(2) aus den Gewichten 2*T3
    c_=Counter(gew); o_=[]
    while any(c_.values()): m_=max(x for x in c_ if c_[x]); o_.append(m_+1); c_.subtract({m_-2*i:1 for i in range(m_+1)})
    return sorted(o_)
ein={"Paar":(1,-1,0),"gerade":(2,0,-2)}; pa=lambda t: [t[i]+t[j] for i in range(3) for j in range(i,3)]
alle6=[zerl(list(t)*2) for t in ein.values()]+[zerl(list(t)+[0]*3) for t in ein.values()]+[zerl(pa(t)) for t in ein.values()]
check("Satz D: keine sechsdimensionale SU(3)-Darstellung zerfaellt in drei Paare", [2,2,2] not in alle6, str(alle6))
# SO(10): Vektor 10 = Farbe (3) und zwei weitere komplexe Richtungen; Ladungen von 5 = (-1/3)^3, 1, 0
from fractions import Fraction as Fr
q5=[(Fr(-1,3),1)]*3+[(Fr(1),0),(Fr(0),0)]; w10=[(s*q,i) for i,(q,_) in enumerate(q5) for s in (1,-1)]
wur=[a[0]+b[0] for a,b in it.combinations(w10,2) if a[1]!=b[1]]; c10=Counter(abs(x) for x in wur)
check("SO(10): 40 Wurzeln und 5 neutrale, sechs mit Ladung 4/3", len(wur)==40 and c10[Fr(4,3)]==6, str({str(k):v for k,v in c10.items()}))
# ohne die sechs: Kommutator zweier Wurzeln des Rests (6,2,2) fuehrt auf 4/3 zurueck
v5=[np.eye(5)[i] for i in range(5)]; W_=[s*v5[i]+t*v5[j] for i,j in it.combinations(range(5),2) for s in(1,-1) for t in(1,-1)]
la=lambda r: float(sum(x*float(q[0]) for x,q in zip(r,q5))); mix=[r for r in W_ if np.count_nonzero(r[:3])==1]; rest=[r for r in W_ if abs(abs(la(r))-4/3)>1e-9]
offen=any(any(np.array_equal(a+b,r) for r in W_) and abs(abs(la(a+b))-4/3)<1e-9 for a in rest for b in rest)
check("von den 24 gemischten haben 6 die Ladung 4/3; ohne sie schliesst sich der Rest nicht", len(mix)==24 and sum(abs(abs(la(r))-4/3)<1e-9 for r in mix)==6 and offen)
lp=(ia[2]-.6*ia[1]-.4*ia[0])/((4.1+.6*19/6+.4*7)/p2); check("vierte Farbe mit links und rechts: 5e13 GeV, 1/alpha 38,6 und 43,2", abs(mz_*np.exp(lp)/5.1e13-1)<.03 and abs(ia[0]+7/p2*lp-38.6)<.1 and abs(ia[1]+19/6/p2*lp-43.2)<.1, f"{mz_*np.exp(lp):.2e}")
from scipy.integrate import quad
E4=np.zeros((4,4)); E4=sum((lambda a,b:a@b-b@a)(np.outer(np.eye(4)[i],np.eye(4)[3]),np.outer(np.eye(4)[3],np.eye(4)[i])) for i in range(3)); check("Summe der Kommutatoren von S und Gegenstueck = diag(1,1,1,-3)", np.allclose(E4,np.diag([1,1,1,-3])))
def fq(t,b=0): s_=SM.sol(t); return (-8*s_[2]**2+10/3*s_[0]**2-1.5*b*s_[3]**2)/(16*pi**2)     # Lauf von m_q/m_l, eine Schleife; b: Top-Beitrag
R_=np.array([3.6,.34,1.])*np.exp([quad(fq,log(1e6),log(5e13),args=(b,))[0] for b in (0,0,1)]); check("5e13 GeV: Quark/Lepton 2,6/0,24/0,67, b/a = +0,18/-0,44/-0,11", np.allclose(R_,(2.55,.241,.674),atol=.02) and np.allclose((R_-1)/(3*R_+1),(.18,-.44,-.11),atol=.01), str(R_.round(3)))
mu5,ta5=102.5,1743.; ms5,mb5=mu5*R_[1],ta5*R_[2]; wn=sorted(abs(mu5+v*ms5)/(3*mb5-ta5) for v in (1,-1)); wS=6*.5*(4*pi/38.6)/(16*pi**2)
check("S-Austausch: noetig 4 bis 7 %, vorhanden rund 0,6 %; Ladung von (15,2,2) bis 5/3", .04<wn[0]<wn[1]<.075 and .005<wS<.007 and Fr(1,2)+Fr(1,2)+Fr(4,3)/2==Fr(5,3), f"{wn[0]:.3f} bis {wn[1]:.3f}; {wS:.4f}")
ke=(206.77-1)**2/206.77/9; vh=bq(lambda x:(x-1)**2/x-ke,2,100); check("Zusatz nur bei der zweiten Generation: m_s/m_d = 24,7, gemessen 19,8", abs(vh-24.7)<.05 and abs(92.74/4.69-19.8)<.05)

print("--- 7 Satz E: V_ub aus den Massen")
F3=np.array([[np.exp(2j*pi*r*k/3) for r in (0,1,-1)] for k in range(3)])/3**.5; rg=np.random.default_rng(5); gutE=True
for _ in range(50):
    Dr=rg.normal(size=(3,3)); M_=F3.conj().T@(Dr+Dr.T)@F3+np.diag(rg.normal(size=3)); gutE&=abs(abs(M_[0,1])-abs(M_[0,2]))<1e-12 and abs(abs(M_[0,1])-abs(M_[1,2]))>1e-6
check("Satz E: Welle 0 gleich stark mit +1 und -1 verbunden, +1 mit -1 frei", gutE)
def ckm(a_,b_,c_,d_):
    x_,y_,z_=[np.sqrt(1-v*v) for v in (a_,b_,c_)]; e_=np.exp(1j*d_); return np.array([[x_*z_,a_*z_,c_/e_],[-a_*y_-x_*b_*c_*e_,x_*y_-a_*b_*c_*e_,b_*z_],[a_*b_-x_*y_*c_*e_,-x_*b_-a_*y_*c_*e_,y_*z_]])
dl_=np.angle(rb_+1j*eb_)
def vub(vz,a_=.22517,b_=.04189,d_=dl_,q_=11.761*4.580,p_=19.774):
    mm_=np.diag([vz[0]/p_,vz[1],q_]); return bq(lambda x:(lambda M:abs(M[0,1])-abs(M[0,2]))(ckm(a_,b_,x,d_)@mm_@ckm(a_,b_,x,d_).conj().T),.002,.006)
wa=[vub(v) for v in ((-1,-1),(1,1),(1,-1),(-1,1))]; st=np.std([vub((-1,-1),rg.normal(.22517,.00068),rg.normal(.04189,.00075),rg.normal(dl_,.02),rg.normal(11.761,.029)*rg.normal(4.58,.007),rg.normal(19.77,.3)) for _ in range(400)])
check("V_ub = 0,00373 +- 0,00002; andere Vorzeichen 0,00401, 0,00414, 0,00443", np.allclose(wa,(.00373,.00401,.00414,.00443),atol=6e-6) and st<2.5e-5, str(np.round(wa,5)))
ab_=[(x-.003763)/np.hypot(st,.000086) for x in wa]; check("Abstand zur Gesamtauswertung: -0,4, 2,8, 4,2, 7,5 sigma", np.allclose(ab_,(-.4,2.8,4.2,7.5),atol=.25), str(np.round(ab_,1)))
xz=np.exp(rg.uniform(log(.001),log(.01),200000)); zu=np.mean(np.min([abs(xz/w_-1) for w_ in wa],0)<.024); check("beliebiges V_ub trifft eine der vier Wahlen in rund 8 %", .065<zu<.09, f"{zu:.3f}; V_cb/V_ub = {.04189/.003763:.1f}")
print(f"\nErgebnis: {n_ok}/{n_all}"); sys.exit(n_ok != n_all)
