# pruef_422_neutron.py -- Dok. 422: umlaufende und am Rand umkehrende Wellen im Proton. Pruefungen ohne freie Zahl.
# Nur numpy. Geeicht ist jedes Modell allein an der Protonmasse. Messwerte: PDG.
import numpy as np
from math import *
HC, MP, AL = 197.32698, 938.272, 1/137.036
MU, MD, MS = 2.16, 4.70, 93.5
ok = n_ = 0
def chk(name, cond, info=""):
    global ok, n_
    n_ += 1; ok += bool(cond); print(("  ok   " if cond else "  FEHLER ")+name+(f"   [{info}]" if info != "" else ""))
def nst(f, a, b, m=90):
    fa = f(a)
    for _ in range(m):
        c = (a+b)/2; fc = f(c)
        if fa*fc <= 0: b = c
        else: a, fa = c, fc
    return (a+b)/2
quad = lambda y, x: float(((y[1:]+y[:-1])/2*np.diff(x)).sum())
kum = lambda y, x: np.concatenate([[0], np.cumsum((y[1:]+y[:-1])/2*np.diff(x))])
# Welle in einer Kugel, die am Rand umkehrt (Dirac-Gleichung, kein Strom durch den Rand)
def ek(mr):
    x = nst(lambda x: sin(x)*(1-mr-sqrt(x*x+mr*mr))-x*cos(x), 1.6, pi-1e-9); return sqrt(x*x+mr*mr)
kreis = lambda mr: sqrt(1+mr*mr)
x0 = ek(0); r = np.linspace(1e-6, 1, 4001)
j0 = np.sin(x0*r)/(x0*r); j1 = np.sin(x0*r)/(x0*r)**2-np.cos(x0*r)/(x0*r)
d = (j0**2+j1**2)*r*r; N = quad(d, r); d /= N; rms = sqrt(quad(d*r*r, r)); ew = 2*quad(d*kum(d, r)/r, r)
t = (np.arange(1200)+.5)*2*pi/1200; s = t+pi/1200*.37
a_ = np.stack([np.cos(t), np.sin(t), 0*t], 1); b_ = np.stack([0*s, np.cos(s), np.sin(s)], 1)
ewk = float(np.mean([(1/np.linalg.norm(a_-z, axis=1)).mean() for z in b_]))       # zwei senkrechte Kreise
def modell(e, rm, w):
    def mini(ms, b):                                                                 # E = Summe e(mR)/R + b R^3
        f = lambda R: sum(e(m*R/HC) for m in ms)*HC/R+b*R**3
        lo, hi = .2, 6.; g = (sqrt(5)-1)/2
        for _ in range(90):
            c, q = hi-g*(hi-lo), lo+g*(hi-lo)
            if f(c) < f(q): hi = q
            else: lo = c
        return f(lo), lo
    P, Nn = (MU, MU, MD), (MU, MD, MD); b = nst(lambda b: mini(P, b)[0]-MP, .1, 5000); M, R = mini(P, b)
    el = lambda q: AL*HC/R*w*(q[0]*q[1]+q[0]*q[2]+q[1]*q[2])
    dm = mini(Nn, b)[0]-M; de = el((2/3, -1/3, -1/3))-el((2/3, 2/3, -1/3)); la = mini((MU, MD, MS), b)[0]-M-dm/2
    return R, rm*R, M*rm*R/HC, dm, de, la
K, B = modell(kreis, 1, ewk), modell(ek, rms, ew)
f = lambda m: "R %.3f, Radius %.3f fm, M*r %.2f, Masse %+.2f, elektr. %+.2f, Summe %+.2f MeV, Lambda-N %.0f MeV" % (*m[:5], m[3]+m[4], m[5])
chk("A1 umlaufend: M r = 4,0; Neutron minus Proton -0,48 MeV; Lambda minus Nukleon 18 MeV", abs(K[2]-4) < .01 and abs(K[3]+K[4]+.48) < .01 and abs(K[5]-18) < 1, f(K))
chk("A2 umkehrend: M r = 6,0; Neutron minus Proton +0,87 MeV; Lambda minus Nukleon 49 MeV", abs(B[2]-5.98) < .02 and abs(B[3]+B[4]-.87) < .01 and abs(B[5]-49) < 1, f(B))
chk("A3 gemessen: 4,00; +1,29; 177 MeV. Keines der beiden trifft Groesse und Vorzeichen zugleich", abs(MP*.8407/HC-4) < .01 and K[3]+K[4] < 0 < B[3]+B[4] and B[2] > 5)
sl = (ek(1e-4)-x0)/1e-4; ub = quad((j0**2-j1**2)*r*r, r)/N
chk("B1 Empfindlichkeit gegen die Quarkmasse: umlaufend 0, umkehrend 0,479, aus der Energie wie aus der Ueberlappung links/rechts", (kreis(1e-4)-1)/1e-4 < 1e-3 and abs(sl-.4795) < 1e-3 and abs(ub-1/(2*(x0-1))) < 1e-4, f"{sl:.4f} {ub:.4f}")
m = r**3*j0*j1*(2/3)/N; mu = kum(m, r); h = kum(m/r**3, r); h = h[-1]-h; a = 2*h+mu[-1]-mu/r**3; b = 3*mu/r**3; a[0], b[0] = a[1], b[1]
I = quad(r*r*(a*a+(2*a*b+b*b)/3), r)
chk("C1 magnetische Kopplung zweier Wellen: 0,177 (wie in der Literatur)", abs(I-.177) < 5e-4, round(I, 4))
delta = lambda al: MP*(((3*x0+2*al*I)/(3*x0-2*al*I))**.75-1)
al0 = 3*(4/30000)**.25; z = nst(lambda q: delta(q)-293.7, .1, 12)
chk("C2 Delta minus Nukleon mit alpha_s = 3 xi^(1/4) = 0,322: 27 MeV statt 294; noetig waere 3,1", abs(delta(al0)-27) < .6 and abs(z-3.11) < .02, f"{delta(al0):.1f} MeV; {z:.2f}")
chk("D1 Feld ~ R^n, drei umlaufende Wellen: M R = 6,0; 4,5; 4,0 fuer n = 1, 2, 3", [3*(1+1/n) for n in (1, 2, 3)] == [6, 4.5, 4])
print("TEIL E  Verhaeltnisse, in denen die Staerke der Kopplung herausfaellt")
# Spinsummen: a = zwei leichte Quarks, b = leicht und strange
import itertools
sg = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]; e2 = np.eye(2)
def ein(o, i): l = [e2]*3; l[i] = o; return np.kron(np.kron(l[0], l[1]), l[2])
def ss(i, j): return sum(ein(x, i)@ein(x, j) for x in sg)
S12, S3 = ss(0, 1), ss(0, 2)+ss(1, 2); tot = S12+S3; w, v = np.linalg.eigh(S12*10+tot)          # gemeinsame Eigenzustaende
sp = sorted({(round((v[:, i].conj()@S12@v[:, i]).real), round((v[:, i].conj()@S3@v[:, i]).real)) for i in range(8)})
chk("E1 Paar und Rest: (-3,0) Lambda, (1,-4) Sigma, (1,2) Sigma*; also Delta-N = 6a, Sigma*-Sigma = Xi*-Xi = 6b, Sigma-Lambda = 4(a-b)", sp == [(-3, 0), (1, -4), (1, 2)], sp)
NN, DD, LA, SI, SS, XI, XS = 938.92, 1232., 1115.68, 1193.15, 1384.6, 1318.29, 1533.4                # Mittel ueber die Ladungen, PDG
r1 = (SI-LA)/(2/3*((DD-NN)-(SS-SI))); r2 = (XS-XI)/(SS-SI); r3 = (2*SS+SI-3*LA)/(2*(DD-NN))
chk("E2 ohne Modell: Sigma-Lambda = 2/3 [(Delta-N)-(Sigma*-Sigma)]: 68 gegen 77 MeV; Xi*-Xi = Sigma*-Sigma: 191 gegen 215", abs(2/3*((DD-NN)-(SS-SI))-68) < 1 and abs(r1-1.14) < .02 and abs(r2-1.12) < .02, f"{r1:.3f} {r2:.3f} {r3:.3f}")
def mom(mr):
    E_ = ek(mr); k_ = sqrt(E_*E_-mr*mr); be = sqrt((E_-mr)/(E_+mr)); u = np.sin(k_*r)/(k_*r); l_ = be*(np.sin(k_*r)/(k_*r)**2-np.cos(k_*r)/(k_*r))
    q = r**3*u*l_*(2/3)/quad((u*u+l_*l_)*r*r, r); m_ = kum(q, r); h_ = kum(q/r**3, r); h_ = h_[-1]-h_; a__ = 2*h_+m_[-1]-m_/r**3; b__ = 3*m_/r**3; a__[0], b__[0] = a__[1], b__[1]; return a__, b__
def II(p, q): return quad(r*r*(p[0]*q[0]+(p[0]*q[1]+p[1]*q[0]+p[1]*q[1])/3), r)
L0 = mom(0); ba = lambda ms, R: II(L0, mom(ms*R/HC))/II(L0, L0)
g = {R: ba(MS, R) for R in (1.41, 1.73)}; ms_ = nst(lambda q: ba(q, 1.41)-(SS-SI)/(DD-NN), 50, 900)
chk("E3 am Rand umkehrende Wellen mit m_s = 93,5 MeV: b/a = 0,89 bis 0,91, gemessen 0,65; noetig waeren rund 370 MeV", .88 < min(g.values()) and max(g.values()) < .912 and abs((SS-SI)/(DD-NN)-.653) < .003 and 360 < ms_ < 385, f"{[round(x, 3) for x in g.values()]}; {ms_:.0f} MeV")
def mini3(ms, b):                                                                   # Ruhelage dreier umkehrender Wellen
    f_ = lambda R: sum(ek(m*R/HC) for m in ms)*HC/R+b*R**3; lo, hi = .3, 4.; g_ = (sqrt(5)-1)/2
    for _ in range(60):
        c, q = hi-g_*(hi-lo), lo+g_*(hi-lo)
        if f_(c) < f_(q): hi = q
        else: lo = c
    return lo
kop = lambda m1, m2, R: II(mom(m1*R/HC), mom(m2*R/HC))/R
erg = {}
for R0 in (1.72, 1.41):
    b_ = x0*HC/R0**4
    for m_s in (93.5, 279., 372.):
        R1, R2, R3 = [mini3(q, b_) for q in ((0, 0, 0), (0, 0, m_s), (0, m_s, m_s))]
        erg[R0, m_s] = (kop(0, m_s, R3)/kop(0, m_s, R2), kop(0, m_s, R2)/kop(0, 0, R1), 2/3*(kop(0, 0, R2)-kop(0, m_s, R2))/kop(0, 0, R1))
chk("E4 drittes Quark: der gemeinsame Raum schrumpft, b(Xi)/b(Sigma) steigt nur bis 1,03 statt 1,12", all(1 < v[0] < 1.035 for v in erg.values()), {k_: round(v[0], 3) for k_, v in erg.items()})
chk("E5 b/a = 0,65 und (Sigma-Lambda)/(Delta-N) = 0,26 kommen erst mit wirksamen 300 bis 370 MeV fuer strange heraus", all(erg[R0, 93.5][1] > .88 and erg[R0, 279.][1] > .65 and erg[R0, 372.][1] < .68 and erg[R0, 93.5][2] < .1 and .22 < erg[R0, 372.][2] < .28 for R0 in (1.72, 1.41)), {k_: (round(v[1], 2), round(v[2], 2)) for k_, v in erg.items()})
print(f"\nErgebnis: {ok}/{n_}")
