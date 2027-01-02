#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dok. 438: Wie aus Einzelzeiten eine gemeinsame Zeit entsteht.

Teil 1 bis 3, 5 und 6 rechnen in Sekunden. Teil 4 (drei Ladungen) braucht
rund eine Minute. Nur numpy und scipy noetig.
"""
import numpy as np, scipy.linalg as sl
ok = n = 0
def pruef(text, wahr):
    global ok, n
    n += 1; ok += bool(wahr); print(f"[{'OK' if wahr else 'FEHLER'}] {text}")
hc, hq, c = 197.3269804, 6.582119569e-22, 2.99792458e23        # MeV fm, MeV s, fm/s
al = 7.2973525643e-3
M = dict(e=.51099895069, mu=105.6583755, p=938.27208943, n=939.56542194, d=1875.612945, He=3728.401)
R = lambda x: hc / M[x]                                         # fm
T = lambda x: hq / M[x]                                         # s

print("1. Zwei Ladungen: a = (R1+R2)/alpha, T_B = 2 (T1+T2)/alpha^2")
soll = dict(H=('e','p',52.9465,13.59829), D=('e','d',52.9321,13.60199), Ps=('e','e',105.835,6.80285),
            Mu=('e','mu',53.1736,13.54021), muH=('mu','p',.284748,2528.49))
for k, (x, y, a0, E0) in soll.items():
    mu = M[x]*M[y]/(M[x]+M[y]); a = hc/(mu*al); E = mu*al**2/2
    pruef(f"{k:3s}: a = {a/1e3:.5f} pm, E = {E*1e6:.5f} eV; Summenformeln und E a = alpha hbar c/2",
          abs(a/((R(x)+R(y))/al)-1) < 1e-12 and abs(hq/E/(2*(T(x)+T(y))/al**2)-1) < 1e-12
          and abs(E*a/(al*hc/2)-1) < 1e-12 and abs(a/1e3/a0-1) < 2e-5 and abs(E*1e6/E0-1) < 2e-6)
pruef("alpha = xi (E0/MeV)^2 mit E0 = 7,398 MeV: 137,04", abs(7500/7.398**2-137.04) < .01)
pruef("mit dem nackten E0 = Wurzel(m_e m_mu) = 7,348 MeV und K_frak = 0,98667: 137,06",
      abs(7500*.98667/(M['e']*M['mu'])-137.06) < .01)

mu = M['e']*3727.3794118/(M['e']+3727.3794118); a = hc/(mu*2*al)/1e3; E = mu*(2*al)**2/2*1e6
pruef(f"Heliumion mit g = 2 alpha: {a:.3f} pm, {E:.3f} eV", abs(a-26.462) < .001 and abs(E-54.415) < .001)
print("\n2. Satz 1: T_B (T1+T2) = 2 (a/c)^2, a = Abklinglaenge")
def satz1(x, y, B):                                             # B in MeV -> a in fm, Verhaeltnis
    S = T(x)+T(y); a = c*np.sqrt(hq/B*S/2); return a, a/(R(x)+R(y))
mu = M['e']*M['p']/(M['e']+M['p'])
a, v = satz1('e', 'p', mu*al**2/2); pruef(f"Wasserstoff: a = {a/1e3:.3f} pm, a/(R1+R2) = {v:.3f} = 1/alpha", abs(v*al-1) < 1e-9)
a, v = satz1('p', 'n', 2.224575); pruef(f"Deuteron: a = {a:.3f} fm, a/(R1+R2) = {v:.2f}", abs(a-4.318) < .002 and abs(v-10.27) < .01)
pruef("Deuteron gegen den Literaturwert 1/gamma = 1/0,2316 fm", abs(1/a-.2316) < 1e-4)
a, v = satz1('He', 'He', 151.9e-15); pruef(f"zwei Heliumatome: a = {a/1e5:.1f} Angstroem, a/(R1+R2) = {v:.2e}", abs(a/1e5-82.9) < .2)
mu = M['e']*M['p']/(M['e']+M['p'])
pruef("(R1+R2)/a ist die Geschwindigkeit hbar/(mu a) geteilt durch c", abs((R('e')+R('p'))/(hc/(mu*al)) - al) < 1e-15)

print("\n3. Kreisbahn mit Drehimpuls N hbar")
G, ms, me, AU, hJ, cS = 6.67430e-11, 1.98841e30, 5.9722e24, 1.495979e11, 1.054571817e-34, 299792458.
mr = ms*me/(ms+me); L = mr*np.sqrt(G*(ms+me)*AU); N = L/hJ; aG = G*ms*me/(hJ*cS); SR = hJ/(mr*cS)
B = G*ms*me/(2*AU); TB = hJ/B; ST = SR/cS
pruef(f"Erde und Sonne: N = {N:.2e}, a = N^2 (R1+R2)/alpha_G", abs(N**2*SR/aG/AU-1) < 1e-9)
pruef("Erde und Sonne: T_B (T1+T2) = 2 (a/c)^2 / N^2", abs(TB*ST/(2*(AU/cS)**2/N**2)-1) < 1e-9)

print("\n4. Satz 2: drei Ladungen (zwei gleiche mit T_a, eine entgegengesetzte mit T_b)")
W = [np.array(w, float) for w in ((1,-1),(1,0),(0,1))]; Q = [1,-1,-1]; P = np.array([[0,1],[1,0.]])
def drei(Ta, Tb, lo, hi, nb=60, vers=50, seed=1):
    """Variationsrechnung mit korrelierten Gaussfunktionen; Bindungsenergie in Hartree, T in Einheiten T_e"""
    rng = np.random.default_rng(seed); K = np.array([[Ta+Tb,Tb],[Tb,Ta+Tb]])/2
    def el(A, B):
        C = A+B; Ci = np.linalg.inv(C); S = np.linalg.det(C)**-1.5
        return np.array([S, 6*np.trace(A@Ci@B@K)*S + sum(q*2/np.sqrt(np.pi)*S/np.sqrt(w@Ci@w) for q, w in zip(Q, W))])
    sy = lambda A, B: el(A, B) + el(A, P@B@P)
    Bs, no = [], []; S = H = np.zeros((0, 0))
    for k in range(nb):
        best = None
        for _ in range(vers):
            A = sum(x*np.outer(w, w) for x, w in zip(10**(-2*rng.uniform(lo, hi, 3)), W)); d = sy(A, A); nA = d[0]**-.5
            r = np.array([sy(B, A)*b*nA for B, b in zip(Bs, no)]).reshape(-1, 2)
            if k and abs(r[:,0]).max() > .99: continue
            S2 = np.block([[S, r[:,:1]], [r[:,:1].T, np.ones((1,1))]]); H2 = np.block([[H, r[:,1:]], [r[:,1:].T, np.array([[d[1]*nA**2]])]])
            e = sl.eigh(H2, S2, eigvals_only=True, subset_by_index=[0,0])[0]
            if best is None or e < best[0]: best = (e, A, nA, S2, H2)
        E, A, nA, S, H = best; Bs.append(A); no.append(nA)
    return -E
xs, gs = [], []
for t, lo, hi in ((0,-1.5,1.3), (.1,-1.5,1.3), (.3,-1.5,1.4), (1,-1.5,1.6), (3,-1,1.9), (10,-.6,2.3)):
    B = drei(1, t, lo, hi); xs.append(t/(1+t)); gs.append(1/B/(1+t)); print(f"   T_b/T_a = {t:5}: B = {B:.5f}, 1/B je Zeiteinheit {gs[-1]:.5f}")
st = np.diff(gs)/np.diff(xs)
pruef("die Bindungszeit ist konkav: die Steigungen fallen", np.all(np.diff(st) < 0))
g10, g01 = gs[0], 1/.6026342                                    # feste schwere Kerne: H-minus und H2-plus
pruef(f"Positronium-Ion: T_B = {2*gs[3]:.3f} liegt ueber der Summe {g10+g01:.3f}, um {100*(2*gs[3]/(g10+g01)-1):.1f} %", .06 < 2*gs[3]/(g10+g01)-1 < .09)

print("\n5. Wasserstoffmolekuel: Kernzeiten unter der Wurzel")
mk = dict(H=M['p'], D=M['d'], T=2808.92113668)
E = dict(HH=1.1640250232, DD=1.16716878, TT=1.16853565, HD=1.165471906, HT=1.166002033, DT=1.167819642); E0 = 1.174475931
s = {k: M['e']/mk[k[0]] + M['e']/mk[k[1]] for k in E}
c1, c2 = np.linalg.solve([[np.sqrt(s[k]), s[k]] for k in ('HH','TT')], [E0-E[k] for k in ('HH','TT')])
print(f"   c1 = {c1:.4f}, c2 = {c2:.4f} Hartree, aus H2 und T2")
ab = {k: E0-c1*np.sqrt(s[k])-c2*s[k]-E[k] for k in ('DD','HD','HT','DT')}
for k in ab: print(f"   {k}: s = {s[k]:.4e}, Abweichung {ab[k]:+.1e}")
pruef("die vier anderen auf besser als 2e-7 Hartree", max(map(abs, ab.values())) < 2e-7)
Eh = 219474.63; mol = dict(H2=(4401.213,60.853), HD=(3813.15,45.655), D2=(3115.5,30.4436)); q = {k: w*w/(Eh*b) for k, (w, b) in mol.items()}
print("   E_schwing^2/(E_el E_dreh):", {k: round(float(x),4) for k, x in q.items()})
pruef("Schwingung ist das geometrische Mittel von Elektronen- und Drehstufe, Faktor 1,45 bei allen dreien", max(q.values())-min(q.values()) < .003 and abs(q['H2']-1.45) < .003)
f = dict(H2=4161.166, HD=3632.161, D2=2993.617); w = np.sqrt(s['DD']/s['HH'])
pruef(f"Grundschwingung D2 gegen H2: gemessen {100*(f['D2']/f['H2']-1):.1f} %, aus Wurzel s {100*(w-1):.1f} %",
      abs(f['D2']/f['H2']-.7194) < 1e-4 and abs(w-.7073) < 1e-4)
mr = lambda k: M['e']*mk[k]/(M['e']+mk[k])
pruef("Atom H zu D +0,027 %, Drehung H2 zu D2 -50,0 %", abs(mr('D')/mr('H')-1-.000272) < 2e-6 and abs(30.4436/60.853-.5003) < 1e-4)
aK = hc/np.sqrt(938.783*4.478e-6); pruef(f"Kerne im H2: Abklinglaenge {aK/1e3:.2f} pm gegen Abstand 74,1 pm", abs(aK/1e3-3.04) < .02)

print("\n6. Proton")
S = 2*hc/2.16 + hc/4.70; pruef(f"Einzellaengen der Quarks zusammen {S:.0f} fm, das {S/.84:.0f}-Fache des Protonradius", abs(S-224.7) < .2)
pruef("aus Satz 1 waere die Geschwindigkeit groesser als c", S/.84 > 1)
pruef("Halbmesser hbar/(m_p c) = 0,210 fm", abs(R('p')-.2103) < 1e-4)
print(f"\n{ok}/{n} bestanden"); raise SystemExit(ok != n)
