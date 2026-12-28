#!/usr/bin/env python3
"""
pruef_385_higgs_weg_si.py -- Dok. 385: Der Higgs-Weg zu xi, volle Form in SI.

Geprueft wird
  A  die volle Form mit eps0, mu0, Z0 und h, jede Zeile mit Einheiten (kg, m, s, A);
  B  was beim Kuerzen verschwindet, und die Variante vom 18. April 2025;
  C  der Weg ueber die Phasensteifigkeit, delta = lambda/(16 pi^2);
  D  der Faktor 2 aus Dok. 097: F_V(0) = 0;
  E  der Rest zu 4/30000 mit der laufenden Selbstkopplung (drei Schleifen,
     Koeffizienten und Startwerte: Buttazzo et al., arXiv:1307.3536);
  F  Vakuumpolarisation: welchen Teil von eps0 die geladenen Massen geben;
  G  Gegenproben, die scheitern muessen.
Konstanten CODATA 2022, Massen PDG 2024. Benoetigt numpy, scipy, sympy, mpmath.
"""
from math import pi, log, sqrt
import mpmath as mp
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

ok = n = 0
def check(name, cond, info=""):
    global ok, n
    n += 1; ok += bool(cond)
    print(f"  [{'OK ' if cond else 'FAIL'}] {name}" + (f"  ({info})" if info else ""))

class Q:
    """Zahl mit Einheit, Exponenten von (kg, m, s, A)"""
    def __init__(s, w, d=(0, 0, 0, 0)): s.w = float(w); s.d = tuple(d)
    def __mul__(s, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(s.w*o.w, [a+b for a, b in zip(s.d, o.d)])
    __rmul__ = __mul__
    def __pow__(s, k): return Q(s.w**k, [a*k for a in s.d])
    def __truediv__(s, o): return s*(o if isinstance(o, Q) else Q(o))**-1
    def __rtruediv__(s, o): return Q(o)*s**-1
def gleich(a, b, rel=1e-8):
    b = b if isinstance(b, Q) else Q(b)
    return max(abs(x-y) for x, y in zip(a.d, b.d)) < 1e-9 and abs(a.w/b.w-1) < rel

xi = 4/30000
h = Q(6.62607015e-34, (1, 2, -1, 0)); hb = h/(2*pi); c = Q(299792458, (0, 1, -1, 0))
e = Q(1.602176634e-19, (0, 0, 1, 1))
eps = Q(8.8541878188e-12, (-1, -3, 4, 2)); mu = Q(1.25663706127e-6, (1, 1, -2, -2))
al = 1/137.035999177
MT, MH, AS, MW = 172.57, 125.20, .1180, 80.3692
v = (sqrt(2)*1.1663788e-5)**-.5                                   # GeV, aus G_F
GeV = Q(1.602176634e-10, (1, 2, -2, 0)); vE = v*GeV; mE = MH*GeV; m = mE/c**2
Z0 = (mu/eps)**.5
lam = MH**2/(2*v**2)
K = lam**2*vE**2/(m*c**2)**2
xiH = lam**2*v**2/(16*pi**3*MH**2)

print("A. Volle Form in SI")
check("eps0 mu0 = 1/c^2", gleich(eps*mu, 1/c**2))
check("alpha = Z0 e^2/(2h), reine Zahl", gleich(Z0*e**2/(2*h), al))
check("kappa_h = Z0/(h/e^2) = 2 alpha", gleich(Z0/(h/e**2), 2*al))
for t, a in (("K e^2/(64 pi^4 eps0 hbar c)", K*e**2/(64*pi**4*eps*hb*c)),
             ("K e^2/(32 pi^3 eps0 h c)", K*e**2/(32*pi**3*eps*h*c)),
             ("K Z0 e^2/(32 pi^3 h)", K*Z0*e**2/(32*pi**3*h))):
    check(t+" = xi_EFT alpha, reine Zahl", gleich(a, xiH*al), f"{a.w:.4e}")
check("Wert 9,508e-7", abs(xiH*al/9.508e-7-1) < 1e-4)
check("Kurzform xi_EFT = 1,303e-4 = m_h^2/(64 pi^3 v^2)", abs(xiH/1.303e-4-1) < 5e-4 and abs(xiH/(MH**2/(64*pi**3*v**2))-1) < 1e-12, f"{xiH:.4e}, Abstand {100*(xiH/xi-1):+.2f} %")

print("B. Was beim Kuerzen verschwindet")
check("nur eps0 = mu0 = 1: alpha bleibt als e^2/(2h) stehen", abs((Z0*e**2/(2*h)).w-al) < 1e-9 and al < .01)
x_ = sp.Symbol('x', positive=True)                                # x = e^2/(eps0 h c)
check("alpha = 1 heisst e^2/(eps0 h c) = 2: 1/(32 pi^3) wird 1/(16 pi^3)", sp.simplify((x_/(32*sp.pi**3)).subs(x_, 2)-1/(16*sp.pi**3)) == 0)
check("16 pi^3 = 8 pi^2 * 2 pi, 2 pi = h/hbar", abs(8*pi**2*(h/hb).w/(16*pi**3)-1) < 1e-12)
check("18. April, lambda_0 als Energie m_h c^2: 4 pi xi_EFT/alpha_0", abs(lam**2*v**2/(4*pi**2*MH**2)/(4*pi*xiH)-1) < 1e-12)
check("mit alpha_0 = 4 pi ist das der Higgs-Ausdruck", abs(lam**2*v**2/(4*pi**2*(4*pi)*MH**2)/xiH-1) < 1e-12)

print("C. Phasensteifigkeit, erste Ordnung")
L, V, M, p2, x = sp.symbols('lambda v M p2 x', positive=True); H, G = sp.symbols('h G', real=True)
U = sp.expand(L*(((V+H)**2+G**2)/2-V**2/2)**2); null = {H: 0, G: 0}
check("m_h^2 = 2 lambda v^2, m_G = 0, Kopplung hGG = 2 lambda v",
      sp.simplify(sp.diff(U, H, 2).subs(null)-2*L*V**2) == 0 and sp.diff(U, G, 2).subs(null) == 0
      and sp.simplify(sp.diff(U, H, G, G).subs(null)-2*L*V) == 0)
dB = sp.integrate(sp.simplify(sp.diff(-sp.log(x*M**2-x*(1-x)*p2), p2).subs(p2, 0)), (x, 0, 1))
delta = sp.simplify(((2*L*V)**2*dB/(16*sp.pi**2)).subs(M, sp.sqrt(2*L)*V))
check("delta = lambda/(16 pi^2)", sp.simplify(delta-L/(16*sp.pi**2)) == 0, str(delta))
check("xi_EFT = delta hbar/h = (m_h/v)^2/(4 pi)^3", abs(lam/(16*pi**2)*(hb/h).w/xiH-1) < 1e-12 and abs((MH/v)**2/(4*pi)**3/xiH-1) < 1e-12)

print("D. Faktor 2 aus Dok. 097")
def Ci(p1, p2_, pp, m2=.05):
    """Gewichte der beiden aeusseren Impulse im Vertex, Einheit m_h = 1"""
    D = lambda x, y: m2*(x+y)+(1-x-y)-x*(1-x)*p1-y*(1-y)*p2_+2*x*y*pp
    return [mp.quad(lambda x: mp.quad(lambda y: w(x, y)/D(x, y), [0, 1-x]), [0, 1]) for w in (lambda x, y: x, lambda x, y: y)]
a = Ci(.05, .05, .05)
check("Koeffizient von gamma^mu q_mu verschwindet auf der Massenschale", abs(a[0]) > .1 and abs(a[0]-a[1]) < 1e-10, mp.nstr(a[0]-a[1], 3))
a = Ci(.2, -.3, .01); b = Ci(-.3, .2, .01)
check("sonst ist er ungerade unter Tausch der Fermionen (Ladungsumkehr)", abs(a[0]-a[1]) > 1e-4 and abs(a[0]-a[1]+b[0]-b[1]) < 1e-10, mp.nstr(a[0]-a[1], 4))

print("E. Rest mit der laufenden Selbstkopplung")
L1 = 1/(16*pi**2)
def beta(t, x, nl=3):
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
def lauf(E, mt=MT, mh=MH, as_=AS, mw=MW, nl=3, dicht=False):                     # Startwerte bei m_t nach arXiv:1307.3536, Gl. 55-60
    a, b, c, e = mt-173.34, mh-125.15, (as_-.1184)/.0007, (mw-80.384)/.014
    x = [.35830+.00011*a-.00020*e, .64779+.00004*a+.00011*e, 1.1666+.00314*c-.00046*a, .93690+.00556*a-.00042*c, .12604+.00206*b-.00004*a]
    return solve_ivp(beta, (log(mt), log(E)), x, args=(nl,), method='DOP853', rtol=1e-10, atol=1e-13, dense_output=dicht)

P3 = 32*pi**3
def lauf_sm(**k):
    s1 = lauf(60., dicht=True, **k); s2 = lauf(2000., dicht=True, **k); mt = k.get('mt', MT)
    return lambda q: float((s1 if q <= mt else s2).sol(log(q))[4])
f = lauf_sm(); l0 = f(MH)
fehler = sqrt((lauf_sm(mh=MH+.11)(MH)-l0)**2+(lauf_sm(mt=MT+.30)(MH)-l0)**2+(lauf_sm(mt=MT+.70)(MH)-l0)**2+(lauf_sm(as_=AS+.0009)(MH)-l0)**2+.0003**2)
check("lambda(m_h) = 0,1328(4)", abs(l0-.1328) < 1e-4 and .0003 < fehler < .0005, f"{l0:.5f} +- {fehler:.5f}")
check("xi = lambda(m_h)/(32 pi^3) = 1,338(4)e-4, Abstand +0,35 +- 0,32 %", abs(l0/P3/1.338e-4-1) < 3e-4 and abs(100*(l0/P3/xi-1)-.35) < .02 and abs(100*fehler/l0-.32) < .02,
      f"{l0/P3:.4e}, {100*(l0/P3/xi-1):+.2f} +- {100*fehler/l0:.2f} %")
check("unabhaengiger Wert 0,1326(4) (arXiv:2009.04851, m_h = 125,10) vertraegt sich", abs(lauf_sm(mh=125.10)(125.10)-.13259) < .0005, f"{lauf_sm(mh=125.10)(125.10):.5f}")
q0 = brentq(lambda q: f(q)-P3*xi, 62, 1900); st = (f(q0*1.001)-f(q0/1.001))/(2*log(1.001))
check("4/30000 entsteht bei mu = 128 +- 3 GeV", abs(q0-128) < .5 and 2 < q0*fehler/abs(st) < 3.2, f"{q0:.1f} +- {q0*fehler/abs(st):.1f} GeV")
up, dn = 100*(f(MH/2)/l0-1), 100*(f(2*MH)/l0-1)
check("mu halbiert/verdoppelt: +12 und -10 %, groesser als der Rest", abs(up-12) < .6 and abs(dn+10) < .6 and min(up, -dn) > 100*abs(xiH/xi-1), f"{up:+.1f} %, {dn:+.1f} %")
mneed = v*sqrt(64*pi**3*xi)
check("ohne laufende Kopplung muesste m_h = 126,7 GeV sein (mehr als 10 Fehlerbreiten)", abs(mneed-126.7) < .05 and (mneed-MH)/.11 > 10, f"{mneed:.2f} GeV")
KF = 1-100*xi
check("Potenzen von K_frak mit halben Exponenten treffen jeden Rest auf 0,3 %", 100*-log(KF)/4 < .35, f"{100*-log(KF)/4:.2f} %")
check("7519 (Dok. 387) ist der Kehrwert von 1,33e-4", round(1/1.33e-4) == 7519)

print("F. Vakuumpolarisation: eps0 = eps_L + e^2/(6 pi^2 hbar c) Summe N Q^2 ln(L/m c^2)")
FERM = [(1, 1, m) for m in (.000511, .10566, 1.77693)]+[(3, 4/9, m) for m in (.3, 1.27, MT)]+[(3, 1/9, m) for m in (.3, .45, 4.18)]   # leichte Quarks mit Ersatzmasse
summe = lambda grenze, k=1.: sum(a*b*log(k*grenze/(k*q)) for a, b, q in FERM)
EP = 1.22089e19; vorf = e**2/(6*pi**2*hb*c)
check("Vorfaktor hat die Einheit von eps0; geteilt durch e^2/(4 pi hbar c) wird er 2/(3 pi)", gleich(vorf/eps, vorf.w/eps.w) and gleich(4*pi*vorf*hb*c/e**2, 2/(3*pi)))
f75 = 2/(3*pi)*summe(EP)
check("alle Massen und Grenze gemeinsam verschoben: nichts aendert sich", abs(summe(EP, 3.)-summe(EP)) < 1e-9 and abs(summe(3*EP)-summe(EP)) > 1)
check("Fermionen bis zur Planck-Energie: rund 75 von 137, W-Teilchen senken das", 73 < f75 < 77 and 25 < f75-7/(2*pi)*log(EP/MW) < 40, f"{f75:.1f}; mit W {f75-7/(2*pi)*log(EP/MW):.1f}")

print("G. Gegenproben")
check("lambda_0 als Laenge: der Ausdruck vom 18. April ist keine reine Zahl", max(abs(d) for d in (lam**2*vE**2/(hb/(m*c))**2).d) > .5)
check("1/(32 pi^3) vor xi allein trifft nicht (halber Wert)", abs(xiH/2/xi-1) > .5)
check("h statt hbar in der ersten Form trifft nicht", not gleich(K*e**2/(64*pi**4*eps*h*c), xiH*al, 1e-3))

print(f"\nErgebnis: {ok}/{n}")
raise SystemExit(ok != n)
