#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pruef_DE_wegverlaengerung.py -- Warum die Wegverlängerung allein nicht reicht (Dok. 392, 404; R174, R179).

Teil 1: Lesarten W (nur Photon), T (+ Uhren), M (+ Uhren + Maßstäbe). Exponenten als Summe der
        Beiträge: Lichtkurve b = Uhren; T(z): beta = 1 - Uhren; Tolman k = Photonenenergie (1)
        + Ankunftsrate (Uhren) + Raumwinkel (2 x Maßstäbe). Messwerte aus Dok. 392 [Q].
Teil 2: Wegverlängerung als Entfernungsgesetz. In der Massenlesart ist die Verlängerungsrate je
        mitbewegtem Wegstück r = d ln(1+z)/dx = a H / c (konforme Hubble-Rate). Konstante Rate
        r = xi-Gesetz 1+z = e^{xi x} -> a ~ t, q0 = 0. Beschleunigung <=> r wächst zur Gegenwart hin.
        Für kappa = 2,10 (DESI): Verlauf r(z) mit Minimum beim Übergang z_t.
Teil 3: K_frak in der Projektion. Je Halbdrehung rückt die Windung nur um pi*K_frak vor (Dok. 295);
        der glatt gerechnete Lichtweg zum Antipoden ist daher pi/K_frak (Dok. 313: fraktaler Weg
        = K_frak x glatter Weg = pi). Das verschiebt kappa*.
Lean: FfgftPilot/DunkleEnergie.lean (Abschnitt 7), FfgftMathlib/DunkleEnergiePi.lean (Abschnitt 4).
"""
import math
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

ok = n = 0
def check(name, cond, info=""):
    global ok, n
    n += 1; ok += bool(cond)
    print(f"  [{'OK ' if cond else 'FAIL'}] {name}" + (f"  ({info})" if info else ""))

print("Teil 1: Lesarten W, T, M")
lesarten = {"W": (0, 0), "T": (1, 0), "M": (1, 1)}   # (Uhren, Maßstäbe)
mess_b, s_b = 1.003, 0.011
mess_beta, s_beta = -0.007, 0.027
mess_kR, s_kR = 2.59, 0.17
for L, (u, m) in lesarten.items():
    b, beta, k = u, 1 - u, 1 + u + 2*m
    print(f"     {L}: b = {b}, beta = {beta}, k = {k}   Zug b {(b-mess_b)/s_b:+.0f}, beta {(beta-mess_beta)/s_beta:+.0f}")
check("W scheitert an den Lichtkurven (> 80 sigma)", abs(0 - mess_b)/s_b > 80, f"{mess_b/s_b:.0f} sigma")
check("W scheitert an T(z) (> 30 sigma)", abs(1 - mess_beta)/s_beta > 30, f"{(1-mess_beta)/s_beta:.0f} sigma")
check("Tolman: gemessenes k liegt auch nach 3 sigma über 2 (W, T zu klein; M verträglich)",
      mess_kR - 3*s_kR > 2, f"{mess_kR-3*s_kR:.2f}")

print("\nTeil 2: Verlängerungsrate je Wegstück, r = aH/c (Einheiten H0/c)")
OR = 9.37e-5
def r_of_z(z, k):
    ol = k/3; om = 1 - ol - OR
    return math.sqrt(OR*(1+z)**4 + om*(1+z)**3 + ol)/(1+z)
print("     konstante Rate (Exponentialgesetz): r = 1 für alle z -> a ~ t, q0 = 0")
for k in (0.0, 1.0, 2.10):
    res = minimize_scalar(lambda z: r_of_z(z, k), bounds=(0, 5), method="bounded")
    zt = res.x if res.x > 1e-3 else 0.0
    print(f"     kappa = {k:4.2f}: r(0) = 1, r(0,5) = {r_of_z(0.5,k):.3f}, r(1) = {r_of_z(1,k):.3f}, "
          f"r(2,33) = {r_of_z(2.33,k):.3f}, Minimum bei z = {zt:.2f} (r = {r_of_z(zt,k):.3f})")
res = minimize_scalar(lambda z: r_of_z(z, 2.10), bounds=(0, 5), method="bounded")
check("kappa = 2,10: Rate fällt von heute bis z_t und steigt dann wieder (nicht monoton)",
      0.5 < res.x < 0.8 and r_of_z(res.x, 2.10) < 1 and r_of_z(3, 2.10) > 1, f"z_t = {res.x:.2f}")
check("kappa = 1 (Abschlussskala allein): Minimum bei z = 0, keine Beschleunigung heute",
      minimize_scalar(lambda z: r_of_z(z, 1.0), bounds=(0, 5), method="bounded").x < 0.01)
zt_ana = (2*(2.10/3)/(1-2.10/3-OR))**(1/3) - 1
check("Übergang analytisch z_t = (2 Omega_L/Omega_m)^(1/3) - 1", abs(zt_ana - res.x) < 0.01, f"{zt_ana:.3f}")
check("Rate heute um rund 15 % größer als am Minimum: Verlängerung je Wegstück wächst zur Gegenwart hin",
      0.10 < 1/r_of_z(res.x, 2.10) - 1 < 0.20, f"{(1/r_of_z(res.x,2.10)-1)*100:.0f} %")

hz = 1e-5
for k in (0.0, 1.0, 2.10):
    q0 = (1 - k/3 - OR)/2 + OR - k/3
    drdz = (r_of_z(hz, k) - r_of_z(0, k))/hz
    print(f"     kappa = {k:4.2f}: r'(0) = {drdz:+.4f}, q0 = {q0:+.4f}")
check("Richtung: r'(0) = q0 für kappa = 0, 1, 2,10 (Lean: rate_ableitung)",
      all(abs((r_of_z(hz,k)-r_of_z(0,k))/hz - ((1-k/3-OR)/2 + OR - k/3)) < 1e-3 for k in (0.0, 1.0, 2.10)))
check("Richtung: Beschleunigung heißt r fällt mit z (Rate heute größer), nicht umgekehrt",
      (r_of_z(hz,2.10) < r_of_z(0,2.10)) and (r_of_z(hz,0.0) > r_of_z(0,0.0)))

print("\nTeil 3: K_frak in der Projektion")
def eta0(om):
    ol = 1 - om - OR
    return quad(lambda a: 1/math.sqrt(OR + om*a + ol*a**4), 0, 1, limit=200)[0]
XI = 4/30000; KF = 1 - 100*XI
om_g = brentq(lambda om: eta0(om) - math.pi, 0.05, 0.99)
om_f = brentq(lambda om: eta0(om) - math.pi/KF, 0.05, 0.99)
kg, kf = 3*(1-om_g-OR), 3*(1-om_f-OR)
print(f"     glatt: Omega_m* = {om_g:.4f}, kappa* = {kg:.3f};  mit K_frak = {KF:.5f}: Omega_m* = {om_f:.4f}, kappa* = {kf:.3f}")
check("K_frak verschiebt kappa* zum DESI-Wert hin (2,03 -> 2,06)", kg < kf < 2.10 and abs(kf - 2.06) < 0.01, f"{kf:.3f}")
check("Ohne Lambda-Anteil ist auch pi/K_frak nicht erreichbar (eta0 H0/c < 2 < pi/K_frak)", eta0(1-OR) < 2 < math.pi/KF)
check("Falsche Richtung zur Kontrolle: Lichtweg pi*K_frak gäbe kappa* < 2 (weg von DESI)", 3*(1-brentq(lambda om: eta0(om) - math.pi*KF, 0.05, 0.99)-OR) < 2.0)
check("Übereinstimmung mit ffgft_313_fraktale_wegkorrektur.py (Omega_m* = 0,3139)", abs(om_f - 0.3139) < 0.002, f"{om_f:.4f}")
print(f"\n{ok}/{n} Prüfungen bestanden")
