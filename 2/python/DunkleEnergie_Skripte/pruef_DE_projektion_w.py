#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pruef_DE_projektion_w.py -- Zeitliche Änderung der Dunklen Energie als Projektionsgröße.

Lesart [S]: Die Dunkle Energie ist die ausgerollte Erscheinung der Abschlussskala
Lambda* (Dok. 312), kein eigenes Feld. Eine zeitliche Änderung (w != -1) kann dann nur
aus der Projektion kommen, also aus der Schließungsgabelung (Dok. 295/313/314):
  Fall A/B: xi fest -> Lambda* * lambda_e^2 = (pi/2)^2 xi^20 konstant -> w = -1 exakt.
            K_frak = 1 - 100 xi verschiebt nur kappa (Halbzyklus pi*K_frak), statisch.
  Fall C:   xi läuft, ein Rekursionsschritt je Umlauf (Dok. 295: 1/xi_n = 100 n + 7500,
            n = 0 heute, weil xi_0 = 1/7500). Mit theta = H0 (eta - eta0):
            rho_DE / rho_DE,0 = (xi/xi_0)^20 = (1 + theta/(150 pi))^(-20).
            Minimaler Ansatz: nur die Abschlussskala läuft, sonst flach, Materie + Strahlung.
Kein Parameter angepasst: Omega_m aus der Antipoden-Bedingung theta(a->0) = -pi.
Vergleich: DESI DR2 D_M/D_H (Tab. IV) und DESI+CMB+DESY5 w0 = -0,752 +- 0,057,
wa = -0,86 (+0,23/-0,20), Bevorzugung von w0wa gegenüber LambdaCDM 2,8-4,2 sigma
je nach SN-Satz (Abdul Karim u.a., arXiv:2503.14738, Gl. 26-28) [Q].
"""
import math
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, least_squares

OR = 9.37e-5
desi = [(0.510, 0.622, 0.017), (0.706, 0.892, 0.021), (0.934, 1.223, 0.019),
        (1.321, 1.948, 0.045), (1.484, 2.386, 0.136), (2.330, 4.518, 0.097)]

def model(om, f):
    ol = 1 - om - OR
    E = lambda a, d: math.sqrt(OR/a**4 + om/a**3 + ol*f(d))
    sol = solve_ivp(lambda lna, y: [1/(math.exp(lna)*E(math.exp(lna), y[0]))],
                    [0, math.log(1e-8)], [0.0], dense_output=True, rtol=1e-10, atol=1e-12)
    th = lambda a: sol.sol(math.log(a))[0]
    return th, (lambda z: E(1/(1+z), th(1/(1+z))))

def ap(Ez, z):
    return quad(lambda x: 1/Ez(x), 0, z, limit=200)[0]*Ez(z)

ok = n = 0
def check(name, cond, info=""):
    global ok, n
    n += 1; ok += bool(cond)
    print(f"  [{'OK ' if cond else 'FAIL'}] {name}" + (f"  ({info})" if info else ""))

faelle = {"A/B": lambda d: 1.0,
          "C":   lambda d: (1 + d/(150*math.pi))**-20}
res = {}
for name, f in faelle.items():
    om = brentq(lambda om: model(om, f)[0](1e-8) + math.pi, 0.2, 0.45)
    th, Ez = model(om, f)
    chi = sum(((ap(Ez, z) - v)/s)**2 for z, v, s in desi)
    a = np.linspace(0.3, 1.0, 71)
    lnr = np.array([math.log(f(th(x))) for x in a])
    w = -1 - np.gradient(lnr, np.log(a))/3
    w0, wa = least_squares(lambda p: p[0] + p[1]*(1 - a) - w, [-1, 0]).x
    res[name] = (om, chi, w0, wa)
    print(f"  Fall {name:4s}: Omega_m* = {om:.4f}, kappa* = {3*(1-om-OR):.3f}, chi2(DESI) = {chi:.1f}, "
          f"w0 = {w0:+.4f}, wa = {wa:+.4f}, rho_DE(Wand)/rho_DE(heute) = {f(-math.pi):.3f}")

check("Fall A/B: w = -1 exakt", abs(res["A/B"][2] + 1) < 1e-6 and abs(res["A/B"][3]) < 1e-6)
check("Fall C: analytisch w0 = -1 + 20/(450 pi) = -0,9859 (bis auf 1/(aE)-Faktor)",
      abs(res["C"][2] - (-1 + 20/(450*math.pi))) < 0.003, f"{res['C'][2]:+.4f}")
check("Beide Fälle tragen die DESI-BAO-Formdaten (chi2 < 12)", max(res["A/B"][1], res["C"][1]) < 12)
check("Fall C weicht in w0 weniger als 0,5 sigma(DESI) von -1 ab: von LambdaCDM nicht trennbar",
      abs(res["C"][2] + 1)/0.057 < 0.5, f"{abs(res['C'][2]+1)/0.057:.2f} sigma")
check("Vorzeichen: Fall C liefert w0 > -1 wie DESI, aber wa ~ 0 statt -0,86", res["C"][2] > -1 and abs(res["C"][3]) < 0.05)
print("  Folgerung [S]: Die Projektionslesart sagt in allen drei Fällen w ~ -1 voraus (|1+w0| <= 0,015).")
print("  Bestätigt sich die DESI-Bevorzugung von w0 ~ -0,75, wa ~ -0,9, ist diese Lesart in ihrer")
print("  jetzigen Form nicht ausreichend; bleibt LambdaCDM verträglich, ist sie bestätigt, aber nicht")
print("  von LambdaCDM unterscheidbar. Fall C wäre erst bei sigma(w0) ~ 0,005 trennbar.")
print(f"\n{ok}/{n} Prüfungen bestanden")
