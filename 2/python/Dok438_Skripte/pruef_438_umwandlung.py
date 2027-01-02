#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dok. 438: Skalenordnung, Resonanz, Zerfall, Gegenproben.

Massen in MeV, Zeiten in Sekunden. Nur numpy und scipy noetig, rund eine Minute.
"""
import itertools
import numpy as np
from scipy.integrate import quad
ok = n = 0
def pruef(text, wahr):
    global ok, n
    n += 1; ok += bool(wahr); print(f"[{'OK' if wahr else 'FEHLER'}] {text}")
hq, h = 6.582119569e-22, 4.135667696e-21
xi, EP = 4/3e4, 1.220890e22
q = dict(e=.51099895, u=2.16, d=4.70, s=93.5, mu=105.6583755, c=1273., tau=1776.93, b=4183., W=80362.5, Z=91188., H=125130., t=172560.)

print("1. Skalenordnung")
for k, m in q.items(): print(f"   {k:3s} {m:12.3f} MeV  T = {hq/m:.3e} s  f = {m/h:.3e} Hz")
nam = sorted(q, key=q.get); v = np.array([q[k] for k in nam]); r = v[1:]/v[:-1]
print("   Abstaende:", ", ".join(f"{a}-{b} {x:.2f}" for a, b, x in zip(nam, nam[1:], r)))
pruef("drei Stufen groesser als zehn: d-s 19,9, mu-c 12,0, b-W 19,2", np.allclose(r[r > 10], (19.894, 12.048, 19.212), atol=.01))
pruef("Massen in Elektronmassen wie in der Tabelle", np.allclose(v/v[0], (1, 4.2, 9.2, 183.0, 206.8, 2491, 3477, 8186, 157266, 178450, 244873, 337691), rtol=7e-3) and abs(v[4]/v[0]-206.768) < .001)
pruef("Anteil des Protons an den Zeiten im Wasserstoff: 1/1837", abs((q['e']+938.27208943)/q['e']-1837.15) < .01)
ant = np.sort(np.log(r))[::-1][:3].sum()/np.log(r).sum()
rng = np.random.default_rng(1); Z = np.sort(rng.random((200000, 10)), 1)
Z = np.diff(np.hstack([np.zeros((len(Z), 1)), Z, np.ones((len(Z), 1))]), axis=1); z = np.sort(Z, 1)[:, -3:].sum(1)
p = np.mean(z >= ant); pruef(f"ihr Anteil {ant:.3f}; bei Zufall {z.mean():.3f}, so gross oder groesser in {100*p:.0f} %", abs(p-.21) < .01)

print("\n2. Austausch zwischen zwei Zustaenden")
def zwei(g, D):
    w, V = np.linalg.eigh(np.array([[D/2, g], [g, -D/2]])); t = np.linspace(0, 40/g, 400001)
    return max(abs((V[1]*V[0]) @ np.exp(-1j*np.outer(w, t)))**2)
for D in (0, 1, 2, 10, 100): print(f"   Abstand {D:3d} g: hoechstens {100*4/(4+D*D):.3g} %")
pruef("4g^2/(4g^2+D^2) gegen die geloeste Gleichung", all(abs(zwei(1, D)-4/(4+D*D)) < 1e-4 for D in (0, 1, 2, 10, 100)))
t = np.arange(200000)/200000; x = np.cos(2*np.pi*300*t)+np.cos(2*np.pi*170*t)
sp = lambda y: {int(k) for k in np.nonzero(abs(np.fft.rfft(y)) > 1000)[0]}
pruef("lineare Antwort: nur 170 und 300", sp(x) == {170, 300})
pruef("Antwort mit Quadrat: dazu 0, 130, 340, 470, 600", sp(x+x*x) == {0, 130, 170, 300, 340, 470, 600})

print("\n3. Satz 3: drei gleich schwere Kopien")
S = np.roll(np.eye(3), 1, 0)
def drei(ph):
    H = np.exp(1j*ph)*S + np.exp(-1j*ph)*S.T
    w = np.array([2*np.cos(ph+2*np.pi*k/3) for k in range(3)]); F = np.array([[np.exp(-2j*np.pi*j*k/3) for k in range(3)] for j in range(3)])/np.sqrt(3)
    global fehl; fehl = max(abs(H @ F - F*w).max(), abs(abs(F)**2-1/3).max())
    tt = np.linspace(0, 4, 400001); return tt, abs((F*F[0].conj()) @ np.exp(-1j*np.outer(w, tt)))**2
pruef("Wellen sind Eigenzustaende mit 2g cos(phi+2 pi r/3) und liegen zu je 1/3 auf den Kopien", drei(.3) is not None and fehl < 1e-12)
tt, P = drei(0); pruef(f"phi = 0: es bleibt mindestens {P[0].min():.4f} = 1/9 zurueck", abs(P[0].min()-1/9) < 1e-6)
tt, P = drei(np.pi/2); a, b = tt[P[1].argmax()], tt[P[2].argmax()]
pruef(f"phi = 90 Grad: volle Uebergabe an die naechste ({a:.4f}) und die uebernaechste ({b:.4f})", min(P[1].max(), P[2].max()) > 1-1e-8 and abs(b/a-2) < 1e-3 and abs(a-2*np.pi/(3*np.sqrt(3))) < 1e-4)
w = np.exp(2j*np.pi/3); pruef("1 + w + w^2 = 0", abs(1+w+w*w) < 1e-12)

print("\n4. Mesonen und ihr Gegenstueck")
for k, M, dm, ta, s0, x0 in (('K0', 497.611, .5293e10, 8.954e-11, 7.0e-15, .47), ('B0', 5279.72, .5069e12, 1.517e-12, 6.3e-14, .77), ('Bs', 5366.93, 17.765e12, 1.520e-12, 2.2e-12, 27.0)):
    pruef(f"{k}: Aufspaltung/Masse {dm*hq/M:.1e}, Drehwinkel je Lebensdauer {dm*ta:.2f}", abs(dm*hq/M/s0-1) < .02 and abs(dm*ta/x0-1) < .01)

print("\n5. Zahl N = tau/T = m c^2/Gamma")
leb = dict(Neutron=(939.56542, 878.3, 1.3e27), Myon=(105.6583755, 2.1969811e-6, 3.5e17), Kaon=(493.677, 1.238e-8, 9.3e15), Pion=(139.57039, 2.6033e-8, 5.5e15),
           Lambda=(1115.683, 2.617e-10, 4.4e14), Tau=(1776.93, 2.903e-13, 7.8e11), Pi0=(134.9768, 8.43e-17, 1.7e7), W=(80362.5, hq/2140, 38), Z=(91188, hq/2495.5, 37), Delta=(1232, hq/117, 11))
for k, (m, ta, s0) in leb.items(): print(f"   {k:8s} T = {hq/m:.2e} s, tau = {ta:.3e} s, N = {ta*m/hq:.3g}")
pruef("N wie im Text", all(abs(ta*m/hq/s0-1) < .05 for m, ta, s0 in leb.values()))
pruef("Elektron: N groesser als 1,6e57", abs(6.6e28*3.15576e7*q['e']/hq/1.6e57-1) < .02)

print("\n6. Satz 4: Rate durch Abstand hoch fuenf")
mu, me, ta = q['mu'], q['e'], q['tau']; D = 939.56542194-938.27208943
f = lambda a: 1-8*a+8*a**3-a**4-12*a*a*np.log(a)
k0 = 1/2.1969811e-6/mu**5/f((me/mu)**2)
for B in (.1782, .1785):
    x = B/2.903e-13/ta**5/f((me/ta)**2)/k0; pruef(f"Tau ins Elektron, Anteil {100*B:.2f} %: {x:.4f}", 1.001 < x < 1.005)
x = .1737/2.903e-13/ta**5/f((mu/ta)**2)/k0; pruef(f"Tau ins Myon, Anteil 17,37 %, mit Spielraum fuer die Myonmasse: {x:.4f}", abs(x-1.0) < .006)
x = 1/878.3/D**5/(1/2.1969811e-6/mu**5); pruef(f"Neutron: {x:.2f}", abs(x-9.1) < .05)
F = quad(lambda E: E*np.sqrt(E*E-me*me)*(D-E)**2, me, D)[0]/D**5
pruef(f"Neutron gerechnet ohne Korrekturen {96*F*(1+3*1.2753**2)*.9737**2:.2f}; Elektronmasse laesst {30*F:.2f} vom Spielraum", abs(96*F*(1+3*1.2753**2)*.9737**2-8.43) < .01 and abs(30*F-.473) < .001)
N = 384*np.pi**3*(246219.65/mu)**4; kor = f((me/mu)**2)*(1-.0042)
pruef(f"N_mu = 384 pi^3 (v/m)^4 = {N:.3e}; mit Korrektur {N/kor*hq/mu:.4e} s", abs(N/kor*hq/mu/2.1969811e-6-1) < 1e-4)
va = xi**4/(5*np.pi)*EP; d1 = (va/246219.65)**4-1; d2 = (5/(16*xi)/(246219.65/mu))**4-1
pruef(f"v aus xi^4/(5 pi): {100*(va/246219.65-1):+.2f} %, Lebensdauer {100*d1:+.2f} %; Leiter 5/(16 xi): {100*d2:+.1f} %", abs(d1+.0093) < 1e-4 and abs(d2-.023) < .001)

print("\n7. Auswahl durch die Welle r")
rr = dict(e=0, mu=1, tau=-1); erl = []
for a, b, c_, d in itertools.product(('mu', 'tau'), ('e', 'mu'), ('e', 'mu'), ('e', 'mu')):
    if b <= c_ and not (a == 'mu' and 'mu' in (b, c_, d)) and (rr[a]-rr[b]-rr[c_]+rr[d]) % 3 == 0: erl.append((a, b, c_, d))
pruef(f"erlaubte Zerfaelle in drei geladene Leptonen: {erl}", erl == [('tau', 'e', 'e', 'mu'), ('tau', 'mu', 'mu', 'e')])
pruef("ein Lepton und Licht: keiner", all((rr[a]-rr[b]) % 3 for a, b in (('mu', 'e'), ('tau', 'e'), ('tau', 'mu'))))

print("\n8. Zufallsprobe mit 25 Massen")
m = np.array([me, mu, 139.57039, 493.677, 547.862, 775.26, 782.66, 957.78, 1019.461, 938.27209, 1115.683, 1189.37, 1232., 1314.86, 1672.45, ta, 1864.84, 1968.35, 2286.46, 3096.9, 5279.72, 9460.4, 80369., 91188., 125200.])
def summen(v, t):
    v = np.sort(v); z = 0
    for i in range(len(v)):
        for j in range(i+1):
            s = v[i]+v[j]
            if v[j] >= 5*t*s: z += np.sum(abs(v/s-1) < t)
    return z
def ganz(v, t):
    r = v[:, None]/v[None, :]; r = r[(r > 1.5) & (r < 12)]; return np.sum(abs(r/np.round(r)-1) < t)
rng = np.random.default_rng(0)
for t, s0, g0 in ((.002, 8, 3), (.005, 10, 5), (.01, 23, 10)):
    a, b = summen(m, t), ganz(m, t); Z = np.array([(summen(w, t), ganz(w, t)) for w in m*np.exp(rng.uniform(-.06, .06, (3000, 25)))])
    pa, pb = np.mean(Z >= (a, b), 0)
    pruef(f"Toleranz {100*t:.1f} %: Summen {a} gegen {Z[:,0].mean():.1f}+-{Z[:,0].std():.1f} (p = {pa:.2f}); ganze Verhaeltnisse {b} gegen {Z[:,1].mean():.1f}+-{Z[:,1].std():.1f} (p = {pb:.2f})", (a, b) == (s0, g0) and min(pa, pb) > .05)

print("\n9. Satz 5: zwei Rechenregeln")
T1, T2, B = hq/me, hq/938.27208943, 13.59829e-6; TG = hq/(me+938.27208943-B)
pruef("1/T_G = 1/T_1 + 1/T_2 - 1/T_B beim Wasserstoff", abs(TG*(1/T1+1/T2-B/hq)-1) < 1e-12)
pruef("ohne Bindung: T_G (T_1+T_2) = T_1 T_2, Abweichung durch die Bindung 1,4e-8", abs(TG*(T1+T2)/(T1*T2)-1-1.448e-8) < 1e-10)
print(f"\n{ok}/{n} bestanden"); raise SystemExit(ok != n)
