#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a138_g2.py -- Pruefskript zu A138 (anomale magnetische Momente).
Rechnet die idealen und korrigierten Absolutwerte, das Verhaeltnis f^(1/3)-1,
die Brueckenformel mit Messwerten, die drei Wege zu a_tau und den zweiten Weg
zu alpha nach. Standardbibliothek."""
import math

XI = 4.0 / 30000.0
F = 1.0 / XI
PHI = (1 + math.sqrt(5)) / 2
K = 1 - 100 * XI
S3 = 2 * math.pi ** 2
A_E, A_MU = 1.15965218e-3, 1.165920715e-3     # Messwerte (A_MU: Weltmittel 2025)
A_MU_SM, S_EXP_SM = 1.16592033e-3, 63e-11     # White Paper 2025
A_TAU_SM = 1.1772e-3
M_E, M_MU, M_TAU = 0.51099895, 105.6583755, 1776.86
ALPHA_INV = 137.035999

fehler = 0


def pruefe(name, wert, soll, tol):
    """Vergleicht den gerechneten Wert mit der im Dokument stehenden Zahl."""
    global fehler
    ok = abs(wert - soll) <= tol
    fehler += not ok
    print("   [%s] %-46s %.6g (Dokument %.6g)"
          % ("OK" if ok else "FEHLER", name, wert, soll))


def main():
    print("PRUEFUNG 1  Absolutwerte, ideal und korrigiert")
    k_geom = 2 / math.sqrt(PHI) * math.sqrt(2)
    k_eff = k_geom / K ** 1.5
    a_id, a_ko = S3 / F / k_geom, S3 / F / k_eff
    d_mu, d_tau = 4 * math.pi / F ** (5 / 3), 4 * math.pi / F ** (4 / 3)
    pruefe("k_geom", k_geom, 2.2236, 5e-5)
    pruefe("K_frak^(3/2)", K ** 1.5, 0.98007, 5e-6)
    pruefe("k_eff", k_eff, 2.2688, 5e-5)
    k_rek = S3 / (F * A_E)
    pruefe("k_rek aus a_e", k_rek, 2.2696, 5e-5)
    pruefe("k_eff gegen k_rek [%]", 100 * abs(k_eff / k_rek - 1), 0.033, 5e-4)
    pruefe("a_e ideal [1e-3]", 1e3 * a_id, 1.184, 5e-4)
    pruefe("a_e ideal, Abweichung [%]", 100 * (a_id / A_E - 1), 2.07, 5e-3)
    pruefe("a_e korrigiert [1e-3]", 1e3 * a_ko, 1.1600, 5e-5)
    pruefe("Delta a (mu-e) geometrisch [1e-6]", 1e6 * d_mu, 4.373, 5e-4)
    pruefe("a_mu ideal [1e-3]", 1e3 * (a_id + d_mu), 1.188, 5e-4)
    pruefe("a_mu ideal, Abweichung [%]", 100 * ((a_id + d_mu) / A_MU - 1), 1.89, 5e-3)
    pruefe("a_mu korrigiert [1e-3]", 1e3 * (a_ko + d_mu), 1.1644, 5e-5)
    pruefe("a_mu korrigiert, Abweichung [%]",
           100 * ((a_ko + d_mu) / A_MU - 1), -0.13, 5e-3)
    pruefe("a_tau ideal [1e-3]", 1e3 * (a_id + d_tau), 1.269, 5e-4)
    pruefe("a_tau korrigiert [1e-3]", 1e3 * (a_ko + d_tau), 1.2456, 5e-5)
    pruefe("geometrische gegen gemessene Differenz [%]",
           100 * (d_mu / (A_MU - A_E) - 1), -30, 0.5)

    print("\nPRUEFUNG 2  Verhaeltnis der Differenzen")
    pruefe("Delta(tau-mu)/Delta(mu-e) - (f^(1/3)-1)",
           (d_tau - d_mu) / d_mu - (F ** (1 / 3) - 1), 0, 1e-10)
    pruefe("f^(1/3) - 1", F ** (1 / 3) - 1, 18.57, 5e-3)

    print("\nPRUEFUNG 3  Brueckenformel und die drei Wege zu a_tau")
    r_mu, r_tau = 16 / 5, 25 / 9
    pruefe("r_mu/r_tau", r_mu / r_tau, 144 / 125, 1e-12)
    d_exp = A_MU - A_E
    bruecke = 144 / 125 * M_TAU / M_MU
    pruefe("gemessene Differenz [1e-6]", 1e6 * d_exp, 6.269, 1e-3)
    pruefe("Brueckenverhaeltnis", bruecke, 19.37, 5e-3)
    pruefe("a_tau, Brueckenformel [1e-3]", 1e3 * (A_E + bruecke * d_exp), 1.281, 5e-4)
    pruefe("a_tau, f^(1/3)-Weg [1e-3]",
           1e3 * (A_E + F ** (1 / 3) * d_exp), 1.282, 5e-4)
    pruefe("a_tau, rein geometrisch [1e-3]", 1e3 * (a_ko + d_tau), 1.246, 5e-4)
    pruefe("SM-Verhaeltnis", (A_TAU_SM - A_E) / d_exp, 2.80, 5e-3)
    pruefe("Unterschied zum SM [%]",
           100 * ((A_E + bruecke * d_exp) / A_TAU_SM - 1), 9, 0.5)

    print("\nPRUEFUNG 4  Zwei Wege zu alpha")
    pruefe("1/alpha aus Schwinger-Term", 1 / (2 * math.pi * a_ko), 137.20, 5e-3)
    pruefe("Abweichung [%]",
           100 * (1 / (2 * math.pi * a_ko) / ALPHA_INV - 1), 0.12, 5e-3)
    pruefe("1/alpha aus E0", K / (XI * M_E * M_MU), 137.06, 5e-3)

    print("\nPRUEFUNG 5  Messstand Myon 2025")
    pruefe("Messwert minus SM [1e-11]", 1e11 * (A_MU - A_MU_SM), 38, 1)
    pruefe("in sigma", (A_MU - A_MU_SM) / S_EXP_SM, 0.6, 0.05)

    print("\nERGEBNIS:", "BESTANDEN" if not fehler else "%d FEHLER" % fehler)
    return 1 if fehler else 0


if __name__ == "__main__":
    raise SystemExit(main())
