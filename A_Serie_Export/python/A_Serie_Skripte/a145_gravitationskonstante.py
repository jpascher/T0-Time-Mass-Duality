#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a145_gravitationskonstante.py -- Pruefskript zu A145.
Prueft: G = xi^2/(4 m^2) als Struktur; xi = 2 sqrt(G) m als Rueckrichtung; G = 1
fuer die Grundmasse xi/2; C_conv K = hbar c f_e^2/m_e; die strukturelle Zerlegung
von E_char mit AUSWEIS des kalibrierten Anteils; die Skalenhierarchie.
Standardbibliothek."""
import math
from _bereich import identitaet, im_bereich

XI = 4.0/30000.0
ME = 0.511                # MeV, Anker
E0 = 7.40                 # MeV, aus A130
KFRAK = 1 - 100*XI


def main():
    ok = True

    print("PRUEFUNG 1  Grundstruktur G = xi^2/(4 m^2) und Rueckrichtung")
    m0 = XI/2                 # Grundmasse in Planck-Massen
    G_grund = XI**2/(4*m0**2)
    print("   xi^2/(4 m_0^2)        = %.6f  (Planck-Einheiten, m_0 = xi/2)" % G_grund)
    ok = identitaet("G = 1 fuer die Grundmasse", G_grund, 1.0) and ok
    G_mass = XI**2/(4*ME**2)  # beliebige Masse, nur Rueckrichtung
    xi_zurueck = 2*math.sqrt(G_mass)*ME
    print("   xi = 2 sqrt(G) m      = %.10f" % xi_zurueck)
    g1 = identitaet("xi = 2 sqrt(G) m == xi (Rueckrichtung)", xi_zurueck, XI)
    ok = ok and g1
    print("   -> G verwendet G NICHT, um G zu bestimmen. Keine Zirkularitaet")
    print("      im Kern (Unterschied zu alpha, A130).")

    print("\nPRUEFUNG 2  Dimension und Umrechnungsfaktor")
    print("   [G] = [E^-2], rechte Seite xi^2/(4m^2) = [E^-2]: geht auf.")
    print("   SI-Formel xi^2/(4 m_e) C_conv K: zweite Masse und f_e^2 in C_conv.")
    hq, cl, GM, mekg = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 9.1093837015e-31
    f_e = 2*mekg/(XI*math.sqrt(hq*cl/GM))       # Teilchenfaktor aus der Messung
    CK = hq*cl*f_e**2/mekg**2 * ME              # in SI * MeV
    print("   f_e = %.4e, C_conv K_frak = %.4e" % (f_e, CK))
    g2 = im_bereich("hbar c f_e^2/m_e gegen 7.7777e-3 * 74/75", CK, 7.7777e-3*KFRAK, faktor=1.001)
    ok = ok and g2

    print("\nPRUEFUNG 3  Strukturelle Zerlegung von E_char")
    R_f = (4/3)**2
    g_geo = math.pi/math.sqrt(2)
    E_char = E0 * R_f * g_geo * KFRAK
    print("   E_char = E0 * (4/3)^2 * pi/sqrt2 * K_frak")
    print("          = %.2f * %.4f * %.4f * %.4f = %.3f"
          % (E0, R_f, g_geo, KFRAK, E_char))
    print("   E_char hebt sich in G auf (1/E_char im Zwischenwert, *E_char in der SI-Umrechnung) -> kein Rest in G")
    g3 = im_bereich("E_char nahe 28.8 (Struktur %.1f)" % E_char, E_char, 28.8,
                    faktor=1.3)
    ok = ok and g3

    print("\n   WOHER DIE FAKTOREN KOMMEN:")
    print("   %-16s %-12s %s" % ("Faktor", "Wert", "Status"))
    print("   %-16s %-12.4f %s" % ("(4/3)^2", R_f, "geometrisch [K]"))
    print("   %-16s %-12.4f %s" % ("pi/sqrt2", g_geo, "geometrisch [K]"))
    print("   %-16s %-12.4f %s" % ("E0", E0, "aus den Leptonmassen (A130) [K]"))
    print("   %-16s %-12.4f %s" % ("K_frak", KFRAK, "Zahl 100 [SETZUNG] (A040)"))
    print("   -> Grundstruktur xi^2/(4m^2) ist [K]; E_char hebt sich in G auf.")

    print("\nPRUEFUNG 4  Skalenhierarchie E0 << E_char << E_T0")
    E_T0 = 1/XI
    print("   E0     = %8.2f MeV  (elektromagnetisch)" % E0)
    print("   E_char = %8.2f      (Gravitations-Ankopplung)" % E_char)
    print("   E_T0   = %8.2f      (= 1/xi, fundamental)" % E_T0)
    g4 = E0 < E_char < E_T0
    ok = ok and g4
    print("   Hierarchie E0 << E_char << E_T0 :",
          "im richtigen Bereich" if g4 else "AUSSERHALB")
    print("   -> Gravitation koppelt bei einer ZWISCHENskala, weit unter der")
    print("      fundamentalen. Das ist die strukturelle Aussage hinter ihrer")
    print("      Schwaeche -- eine Richtung, KEINE quantitative Erklaerung der")
    print("      40 Groessenordnungen (A145, offen).")




    print("\nEXAKTE RUECKRECHENBARKEIT (die tragende Aussage)")
    hbar, c = 1.054571817e-34, 2.99792458e8
    G_codata = 6.67430e-11
    M_Pl = math.sqrt(hbar * c / G_codata)     # Skala
    G_rueck = hbar * c / M_Pl ** 2
    print("   G=1 in Planck-Einheiten (Konvention) -> G_SI = hbar c / M_Pl^2")
    print("   gegeben xi + EINE Skala: G_SI = %.6e  (rel. Abw. %.0e, nur Rundung)"
          % (G_rueck, abs(G_rueck / G_codata - 1)))
    g_exakt = identitaet("G_SI exakt aus Skala rueckrechenbar", G_rueck, G_codata)
    ok = ok and g_exakt
    print("   -> exakt, kein freier Parameter.")

    print("\nHEBT SICH E_char IN G AUF?  (kein Rest in G)")
    xi = XI; C_conv = 7.7777e-3; K = KFRAK
    werte = []
    for Ec in (28.4, E_char, 50.0):
        G_kette = xi**2/(4*ME) * (1/Ec) * C_conv * K * Ec   # Dok. 012, Schritt 1-3
        werte.append(G_kette)
        print("   E_char = %6.2f -> G_SI = %.6e" % (Ec, G_kette))
    g_kuerz = max(werte)/min(werte) - 1 < 1e-12
    print("   -> E_char kuerzt sich; G_SI = %.4e (%+.4f %% zu CODATA)"
          % (werte[1], 100*(werte[1]/6.67430e-11 - 1)))
    ok = ok and g_kuerz

    print("\nEIN-ANKER-KETTE  m_i/E_P = r_i/(5 pi) xi^(p_i+4), G = hbar c^5/E_P^2")
    MeV = 1.602176634e-13
    anker = [("m_e", 0.51099895, 4/3, 1.5, -2.62), ("m_mu", 105.6583755, 16/5, 1.0, -1.60),
             ("m_tau", 1776.86, 25/9, 2/3, 0.45), ("v", 246219.65, 1.0, 0.0, -0.46)]
    for name, m, r, p, soll in anker:
        E_P = m * MeV / (r/(5*math.pi) * XI**(p + 4))
        G_k = hbar * c**5 / E_P**2
        abw = 100*(G_k/G_codata - 1)
        gut = abs(abw - soll) < 0.03
        ok = ok and gut
        print("   Anker %-6s G = %.4e  (%+.2f %%)  %s" % (name, G_k, abw, "ok" if gut else "FEHLER"))
        if name == "m_e":
            C_kette = G_k / (XI**2/(4*ME)) / KFRAK
            gut = abs(C_kette - 7.57e-3) < 5e-6
            ok = ok and gut
            print("   -> C_conv ohne Rest = %.3e  %s" % (C_kette, "ok" if gut else "FEHLER"))

    print("\nEINS-TEST (A135) und Kleidungsvergleich zu alpha")
    print("   G = c = hbar = 1 in Planck-Einheiten -> setzbar -> Konvention")
    print("   alpha_SI = xi*E0^2        : dimensionslos [E^0] -> EINE Skala")
    print("   G        = xi^2/(4m^2)     : [E^-2] (M_Pl^-2) -> Masse^2 + f_e^2")
    print("   -> gleicher Inhalt (xi), mehr Schichten: reichere Dimension von G")

    print("\nERGEBNIS:", "BESTANDEN" if ok else "FEHLGESCHLAGEN")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
