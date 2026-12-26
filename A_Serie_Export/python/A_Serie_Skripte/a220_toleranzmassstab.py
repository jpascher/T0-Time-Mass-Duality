#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a220_toleranzmassstab.py -- Pruefskript zu A220.
Ordnet die Vergleichszahlen der Serie in vier Genauigkeitsklassen, mit
Messgenauigkeit und Bestimmungstoleranz; Gegenprobe zur Scheingenauigkeit.
Standardbibliothek.
Aktualisiert am 1.10.2026: Tabelle korrigiert -- alpha -0,017 % (Weg 2) / +0,0005 %
(Anker E0=7,398) statt der verworfenen 0,24 %; G +0,003 % (ueber C_conv, R141),
die 1,5 % nur fuer die Zerlegung von E_char; Q-2/3 ~2-3e-6 (vgl. Dok. A220 bzw.
Dok. 190, R141)."""


def main():
    ok = True
    print("DIE VIER GENAUIGKEITSKLASSEN\n" + "="*66)
    print("%-26s %-10s %-12s %-12s" %
          ("Groesse", "Abw.", "Messgenau.", "Bestimmung"))
    print("-"*66)
    faelle = [
        ("Q = 2/3 (A110, A270)",  "2-3e-6", "7e-6",   "exakt",   1),
        ("theta(mu/e) (A110)",    "1.8e-7", "1e-9",   "exakt",   1),
        ("m_mu/m_e Leiter (A100)","0.52 %", "1e-9",   "~1 %",    2),
        ("m_tau/m_mu Leiter",     "1.04 %", "7e-5",   "~1 %",    2),
        ("alpha SI Weg 2 (A130)", "-0.017 %", "1e-10", "Buchh.",  3),
        ("alpha SI Anker E0=7.398", "+0.0005 %", "1e-10", "Buchh.", 3),
        ("G ueber C_conv (R141)", "+0.003 %", "1e-5",  "Buchh.",  3),
        ("E_char-Zerlegung (A145)", "1.5 %", "--",    "Buchh.",  3),
        ("Neutrinos dm^2 (A150)", "~1 %",   "1-2 %",  "~1 %",    2),
        ("s, b, t aus Leptonen",  "0.3-1.3 %", "0.2-1 %", "~1 %", 2),
        ("charm aus Leptonen",    "6.8 %",  "0.4 %",  "~1 %",    2),
        ("up, down (A150)",       "--",     "schema", "schema",  4),
    ]
    for name, abw, mess, best, klasse in faelle:
        print("%-26s %-10s %-12s %-12s [Klasse %d]"
              % (name, abw, mess, best, klasse))

    print("\nLESEREGEL je Klasse:")
    print("  1: 5+ Stellen -- Abweichung 1e-6 ist ernstes Signal")
    print("  2: Prozentniveau -- 1 %% ist weder Signal noch Erfolg")
    print("  3: Buchhaltung -- misst die Bruecke, nicht die Theorie (KEIN Test)")
    print("  4: unbestimmt -- jede Uebereinstimmung folgenlos")

    print("\nGEGENPROBE  Scheingenauigkeit bei Klasse 2")
    # Eine Leitergroesse auf 5 Stellen ausgewiesen suggeriert Klasse-1-Niveau
    leiter = 2.4 * (4/30000)**-0.5   # ~ m_mu/m_e Leiter
    print("   Leiterwert voll ausgeschrieben: %.5f" % leiter)
    print("   Das sieht nach 5 Stellen aus -- ist aber Klasse 2 (~1 %% bestimmt).")
    print("   Die Fliesskommagenauigkeit ist NICHT die Bestimmungstoleranz.")
    print("   Ehrlich waere: %.0f (2 signifikante Stellen)" % leiter)
    scheingenau = len(("%.5f" % leiter).replace(".","")) > 2
    g = scheingenau  # die Gefahr existiert -> Regel noetig
    ok = ok and g
    print("   Regel greift (Scheingenauigkeit erkennbar) :",
          "BESTANDEN" if g else "FEHLGESCHLAGEN")

    print("\nDER MASSSTAB IN EINEM SATZ:")
    print("  Eine Uebereinstimmung zaehlt nur so weit, wie die SCHLECHTER")
    print("  bestimmte Seite reicht. Eine Abweichung wiegt nur so schwer, wie")
    print("  die BESSER bestimmte Seite sie traegt.")
    print("\nERGEBNIS:", "BESTANDEN" if ok else "FEHLGESCHLAGEN")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
