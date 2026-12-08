#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a165_chsh_skalierung.py -- Pruefskript zu A165.
Prueft: die Tabelle der CHSH-Skalierung, die Monte-Carlo-Schleife mit den
richtigen Winkeln fuer E = -cos(a-b), den Hardware-Korrelator cos 2(a-b) und
die Schranke S <= 2 sqrt2 d fuer alle Winkel nach der Bell-Daempfung.
Standardbibliothek."""
import math, random
from _bereich import identitaet, im_bereich

XI = 4.0 / 30000.0
DF = 3 - XI
R2 = 2 * math.sqrt(2)
deg = math.radians


def d(n):
    return math.exp(-XI * math.log(n) / DF)


def main():
    ok = True
    print("PRUEFUNG 1  Tabelle der CHSH-Skalierung (A165, Dok. 147)")
    tab = {10: (2.828138, 2.89e-4), 20: (2.828051, 3.77e-4), 50: (2.827935, 4.92e-4),
           73: (2.827888, 5.39e-4), 100: (2.827848, 5.79e-4)}
    for n, (s, delta) in tab.items():
        S = R2 * d(n)
        print("   n=%4d  S_T0=%.6f  Delta=%.3e" % (n, S, R2 - S))
        ok = identitaet("Tabellenwert n=%d" % n, round(S, 6), s, eps=1e-12) and ok
        ok = identitaet("Delta n=%d" % n, round(R2 - S, 6), round(delta, 6), eps=1e-12) and ok

    print("\nPRUEFUNG 2  Monte-Carlo-Schleife, E = -cos(a-b) * d")
    n, shots = 73, 10**6
    rnd = random.Random(1)
    def mc(a, ap, b, bp):
        E = lambda x, y: -math.cos(deg(x - y)) * d(n) + rnd.gauss(0, 1 / math.sqrt(shots))
        return abs(E(a, b) - E(a, bp) + E(ap, b) + E(ap, bp))
    S_richtig = sum(mc(0, 90, 45, 135) for _ in range(200)) / 200
    S_alt = sum(mc(0, 45, 22.5, 67.5) for _ in range(200)) / 200
    print("   Winkel 0/90/45/135 :  S = %.6f   (2 sqrt2 d = %.6f)" % (S_richtig, R2 * d(n)))
    print("   Winkel 0/45/22,5/67,5 (alt): S = %.6f   (2,389 d = %.6f)" % (S_alt, 2.3889551651687704 * d(n)))
    ok = identitaet("richtige Winkel geben 2 sqrt2 d", S_richtig, R2 * d(n), eps=1e-4) and ok
    ok = identitaet("alte Winkel geben nur 2,389 d", S_alt, 2.3889551651687704 * d(n), eps=1e-4) and ok

    print("\nPRUEFUNG 3  Hardware-Korrelator cos 2(a-b) mit 0/45 und 22,5/-22,5")
    E = lambda x, y: math.cos(2 * deg(x - y))
    S_hw = E(0, 22.5) + E(0, -22.5) + E(45, 22.5) - E(45, -22.5)
    ok = identitaet("S = 2 sqrt2 fuer den Hardware-Aufbau", S_hw, R2) and ok

    print("\nPRUEFUNG 4  Nach der Bell-Daempfung: S <= 2 sqrt2 d fuer jede Winkelwahl")
    best = 0.0
    for a in range(0, 180, 15):
        for ap in range(0, 180, 15):
            for b in range(0, 180, 15):
                for bp in range(0, 180, 15):
                    Ed = lambda x, y: -math.cos(deg(x - y)) * d(n)
                    best = max(best, abs(Ed(a, b) - Ed(a, bp) + Ed(ap, b) + Ed(ap, bp)))
    print("   Maximum ueber das Winkelgitter: %.9f" % best)
    ok = identitaet("Maximum = 2 sqrt2 d", best, R2 * d(n)) and ok
    ok = im_bereich("Abstand zu 2 sqrt2 (Ordnung xi)", R2 - best, 5e-4) and ok

    print("\nERGEBNIS:", "BESTANDEN" if ok else "FEHLGESCHLAGEN")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
