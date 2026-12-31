# pruef_421_wellen.py -- Dok. 421, Zusatz zu Satz D: alle Wellen des Gluonfelds im Kasten (eine Schleife), und C = M/Lambda in zwei Schemata.
# Nur numpy. Energien in hbar c/L; th = Umlaufphase einer Wurzel in den drei Raumrichtungen.
import numpy as np
from math import pi, sqrt, log
ok = n_ = 0
def chk(name, cond, info=""):
    global ok, n_
    n_ += 1; ok += bool(cond); print(("  ok   " if cond else "  FEHLER ")+name+(f"   [{info}]" if info != "" else ""))
def gitter(N):
    r = np.arange(-N, N+1); g = np.stack(np.meshgrid(r, r, r, indexing='ij'), -1).reshape(-1, 3); q = (g**2).sum(1); m = q > 0
    return g[m], 1/q[m].astype(float)**2
G = {N: gitter(N) for N in (10, 20, 40)}
def V(th, N): g, w = G[N]; return 2/pi**2*(w*(1-np.cos(g@th))).sum()          # eine Wurzel, V(0) = 0
def ges(c, N): return V(c[:3], N)+V(c[3:], N)+V(c[:3]-c[3:], N)                # drei positive Wurzeln
def grenz(f): a, b = f(20), f(40); return 2*b-a                                # Rest faellt wie 1/N
t = 2*pi/3
chk("A1 Phasen (-120,0,120) in einer Richtung: 8,5", abs(grenz(lambda N: ges(np.array([t, 0, 0, -t, 0, 0]), N))-8.53) < .03, round(grenz(lambda N: ges(np.array([t, 0, 0, -t, 0, 0]), N)), 3))
rng = np.random.default_rng(0); best = (0, None)
for s in range(12):                                                             # Suche: Koordinatenschritte
    c = rng.uniform(-pi, pi, 6); h = .8; f = ges(c, 10)
    while h > .004:
        besser = False
        for k in range(6):
            for v in (h, -h):
                d = c.copy(); d[k] += v; g_ = ges(d, 10)
                if g_ > f: c, f, besser = d, g_, True
        if not besser: h /= 2
    if f > best[0]: best = (f, c)
mx = grenz(lambda N: ges(best[1], N))
chk("A2 groesste Anhebung ueber alle Phasen: rund 11,5 hbar c/L", abs(mx-11.5) < .15, f"{mx:.3f} bei {np.round(np.degrees(best[1]) % 360)}")
chk("A3 jeder Summand 1-cos ist mindestens null und hoechstens zwei: die Anhebung ist beschraenkt, gleich wie viele Wellen", mx < 3*2/pi**2*2*16.6)
b0, b1 = 11/(2*pi), 102/(8*pi**2)
a1 = 3/b0; a2 = (-b0/3+sqrt((b0/3)**2+4*b1/3))/(2*b1/3)
chk("B1 E ~ alpha^(1/3)/L: Stillstand bei alpha = 1,71 in erster, 0,99 in zweiter Ordnung", abs(a1-1.7136) < 1e-3 and abs(a2-.990) < 1e-3, f"{a1:.4f} {a2:.4f}")
M = 3.405*1.160                                                                 # M r0, Athenodorou/Teper 2020
chk("C1 reines Gluonfeld, MS-quer: M/Lambda = 6,0 bis 6,5; 2 pi liegt darin", [round(M/x, 1) for x in (.660, .647, .605)] == [6.0, 6.1, 6.5], [round(M/x, 2) for x in (.660, .647, .605)])
chk("C2 im Schema des Gradientenflusses ist Lambda 1,87-mal so gross, M/Lambda = 3,2", abs(1.164/.6227-1.87) < .01 and abs(M/.660/(1.164/.6227)-3.2) < .05, round(M/.660/(1.164/.6227), 2))
phi, eps = 1.7, .094                                                              # beliebiger Fluss; eps in GeV/fm^3 aus der Protonmasse
A = np.linspace(.05, 30, 2000001); e = phi**2/(2*A)+eps*A; i = e.argmin()
chk("D1 Strang: A = Phi/sqrt(2 eps), sigma = Phi sqrt(2 eps) = 2 eps A", abs(A[i]-phi/sqrt(2*eps)) < 1e-3 and abs(e[i]-phi*sqrt(2*eps)) < 1e-9 and abs(e[i]-2*eps*phi/sqrt(2*eps)) < 1e-9)
chk("D2 sigma = 1,2 GeV/fm mit eps aus dem Proton: Halbmesser 1,4 fm, dicker als das Proton (0,84 fm)", abs(sqrt(1.2/(2*eps)/pi)-1.43) < .01, round(sqrt(1.2/(2*eps)/pi), 2))
b = lambda s: (-1)**round(2*s)*((2*s)**2-1/3)                                     # Spin- und Bahnbeitrag je Sorte (Nielsen 1981)
chk("D3 Gluonen: 3*(4 - 1/3) = 12 - 1 = 11; drei Quarksorten -2", abs(3*b(1)-11) < 1e-12 and abs(3*b(.5)+2) < 1e-12)
L0 = 4/30000*1.616255e-35
chk("D4 L0 = 2,2e-39 m; bis 0,175 fm 23 Groessenordnungen und rund 96 Schritte um Wurzel 3", abs(L0/2.2e-39-1) < .03 and 22.8 < log(.175e-15/L0)/log(10) < 23.1 and abs(log(.175e-15/L0)/log(sqrt(3))-96) < .5, round(log(.175e-15/L0)/log(sqrt(3)), 1))
print(f"\nErgebnis: {ok}/{n_}")
