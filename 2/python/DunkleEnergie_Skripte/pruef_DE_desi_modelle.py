#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pruef_DE_desi_modelle.py -- Kann die FFGFT auf den Dunkle-Energie-Term verzichten?
Alcock-Paczynski-Test D_M/D_H gegen DESI DR2 (Abdul Karim u.a., arXiv:2503.14738, Tab. IV) [Q]
für Modelle mit und ohne Lambda-artigen Term. D_M/D_H ist unabhängig von H0 und r_d (Dok. 392).
In der Massenlesart (a = m/m0) gilt dieselbe Rechnung exakt (Dok. 392, konform flach).
Formale Gegenstücke: 2/lean/Dok339_Pilot/FfgftPilot/DunkleEnergie.lean
"""
import math
from scipy.integrate import quad

desi = [("LRG1", 0.510, 0.622, 0.017), ("LRG2", 0.706, 0.892, 0.021),
        ("LRG3+ELG1", 0.934, 1.223, 0.019), ("ELG2", 1.321, 1.948, 0.045),
        ("QSO", 1.484, 2.386, 0.136), ("Lya", 2.330, 4.518, 0.097)]

def f_frw(z, om, ol):
    ok = 1 - om - ol
    E = lambda x: math.sqrt(om*(1+x)**3 + ol + ok*(1+x)**2)
    I = quad(lambda x: 1/E(x), 0, z)[0]
    if abs(ok) < 1e-12: dm = I
    elif ok > 0: dm = math.sinh(math.sqrt(ok)*I)/math.sqrt(ok)
    else: dm = math.sin(math.sqrt(-ok)*I)/math.sqrt(-ok)
    return dm*E(z)

def chi2(f): return sum(((f(z)-v)/s)**2 for _, z, v, s in desi)

ok = n = 0
def check(name, cond, info=""):
    global ok, n
    n += 1; ok += bool(cond)
    print(f"  [{'OK ' if cond else 'FAIL'}] {name}" + (f"  ({info})" if info else ""))

modelle = {
    "exp. Gesetz 1+z=e^(xi x), a~t (q0=0)": lambda z: (1+z)*math.log(1+z),
    "nur Materie, flach (q0=+1/2)":          lambda z: f_frw(z, 1, 0),
    "Lambda*=1/R_H^2, kappa=1 (q0=0)":       lambda z: f_frw(z, 2/3, 1/3),
    "leer, offen (Milne)":                   lambda z: f_frw(z, 0, 0),
    "LCDM Om=0,2975 (q0=-0,55)":             lambda z: f_frw(z, 0.2975, 0.7025)}
c = {k: chi2(f) for k, f in modelle.items()}
for k, v in c.items(): print(f"     {k:42s} chi2 = {v:6.1f}")

ks = [0.5 + 0.01*i for i in range(251)]
cs = [chi2(lambda z, k=k: f_frw(z, 1-k/3, k/3)) for k in ks]
i = min(range(len(cs)), key=cs.__getitem__)
ein = [k for k, x in zip(ks, cs) if x <= cs[i] + 1]
print(f"     bester kappa = {ks[i]:.2f} (Omega_L = {ks[i]/3:.3f}), 1 sigma [{min(ein):.2f}, {max(ein):.2f}], q0 = {(1-ks[i])/2:+.3f}")

check("LCDM trägt DESI (chi2 < 12)", c["LCDM Om=0,2975 (q0=-0,55)"] < 12)
check("Ohne Lambda-Term (nur Materie) ausgeschlossen (chi2 > 100)", c["nur Materie, flach (q0=+1/2)"] > 100)
check("Abschlussskala mit kappa = 1 ausgeschlossen (chi2 > 100)", c["Lambda*=1/R_H^2, kappa=1 (q0=0)"] > 100)
check("Exponentielles Gesetz ausgeschlossen (chi2 > 30)", c["exp. Gesetz 1+z=e^(xi x), a~t (q0=0)"] > 30)
check("Bester kappa liegt bei 2,1 +- 0,1", abs(ks[i] - 2.1) < 0.1, f"{ks[i]:.2f}")
check("kappa = 2,12 aus Dok. 312 im 1-sigma-Band", min(ein) <= 2.12 <= max(ein))
c15 = chi2(lambda z: f_frw(z, 0.5, 0.5))
check("Abschlussskala allein mit kappa = 3/2 ausgeschlossen (chi2 = 92, q0 = -1/4)", abs(c15 - 92) < 1, f"{c15:.1f}")

# --- Abschlussskala und Spiegelbild der Materie (Dok. 419, Verlauf im Gleichgewicht), y = m/m* ---
from scipy.optimize import brentq
X, R_ = 0.288, 1.17e-4                                   # Anteile von Materie und Licht in der Epoche mit H = c/R*
h2 = lambda y: X*(1-y)**2/y**3 + (1+y*y)/(2*y*y) + R_*(1-y*y)/y**4
y0 = brentq(lambda y: math.sqrt(h2(y)) - 67.96/66.82, 0.9, 1.0)      # heute, H0 = 67,96 km/s/Mpc
Eg = lambda z: math.sqrt(h2(y0/(1+z))/h2(y0))
cg = chi2(lambda z: quad(lambda q: 1/Eg(q), 0, z)[0]*Eg(z))
qg = -1 - (math.log(h2(y0*1.0001)) - math.log(h2(y0*0.9999)))/2/0.0002
print(f"     Anteile heute: Materie {X/y0**3/h2(y0):.3f}, ihr Spiegelbild {X/y0/h2(y0):.3f}, Abschlussskala {0.5/h2(y0):.3f}, Integrationskonstante {(0.5-2*X)/y0**2/h2(y0):+.3f}; q0 = {qg:+.2f}, chi2 = {cg:.1f}")
check("Abschlussskala und Spiegelbild der Materie zusammen tragen DESI (chi2 < 6) mit q0 = -0,47", cg < 6 and abs(qg + 0.47) < 0.01, f"{cg:.1f}; {qg:+.2f}")

# --- Antipoden-Bedingung (Dok. 313, R5): eta0*H0/c = pi, flach, Omega_r aus T_CMB ---
from scipy.optimize import brentq
OR = 9.37e-5
def eta0(om):
    ol = 1 - om - OR
    return quad(lambda a: 1/math.sqrt(OR + om*a + ol*a**4), 0, 1, limit=200)[0]
om_s = brentq(lambda om: eta0(om) - math.pi, 0.05, 0.99)
k_s = 3*(1 - om_s - OR)
chi_s = chi2(lambda z: f_frw(z, 1 - k_s/3, k_s/3))
print(f"     Antipoden-Bedingung: Omega_m* = {om_s:.4f}, kappa* = {k_s:.3f}, chi2(DESI) = {chi_s:.1f}")
print(f"     ohne Lambda-Term: eta0*H0/c = {eta0(1-OR):.3f} (statt pi = 3.142)")
check("Glatter Wert stimmt mit ffgft_313_zeitzyklus_geschichte.py (0,325)", abs(om_s - 0.325) < 0.002, f"{om_s:.4f}")
check("Ohne Lambda-Term ist die Antipoden-Bedingung unerfüllbar (eta0 H0/c < 2,1)", eta0(1-OR) < 2.1)
check("kappa* innerhalb 2 sigma des DESI-Werts", chi_s - cs[i] < 4, f"Delta chi2 = {chi_s-cs[i]:.1f}")
eta_inf = quad(lambda a: 1/math.sqrt(OR + om_s*a + (1-om_s-OR)*a**4), 0, math.inf, limit=400)[0]
print(f"     Lambda-förmiger Verlauf in die Zukunft extrapoliert: eta_inf*H0/c = {eta_inf:.3f} = {eta_inf/math.pi:.3f} pi")
# Hinweis: Die Zukunft ist Extrapolation, keine Messung. Exakte Schließung (Fall A) ist nach
# Dok. 295/313/314 eine Idealisierung (Defekt d = 100 xi je Umlauf); die Zahl zeigt nur, dass ein
# zeitlich konstanter Lambda-Term auf Dauer keinen weiteren Umlauf trägt, in keinem der Fälle A/B/C.
check("Extrapolierter Lambda-Verlauf trägt weniger als einen Umlauf (eta_inf < 2 pi R_H)", eta_inf < 2*math.pi)

print(f"\n{ok}/{n} Prüfungen bestanden")
