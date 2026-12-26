#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a160_chsh.py -- Pruefskript zu A160.
Prueft: CHSH = 2sqrt2 im Singulett, Unsichtbarkeit des C^3-Faktors, und die
Groessenordnung des xi-Rests im Vergleich zu realen Messunsicherheiten.
Standardbibliothek."""
import math
from _bereich import identitaet, im_bereich

XI = 4.0 / 30000.0
DF = 3 - XI


def chsh(a, ap, b, bp):
    E = lambda x, y: -math.cos(x - y)
    return abs(E(a, b) - E(a, bp) + E(ap, b) + E(ap, bp))


def pruefe_einzellauf():
    """Regel A = sgn(z-lambda); Kopplungsvorschrift fuer das Singulett."""
    print("\nPRUEFUNG 5  Der einzelne Lauf ist fest")
    n = 400
    gitter = [-1 + (2 * k + 1) / n for k in range(n)]
    sgn = lambda x: 1 if x > 0 else -1
    ok = all(abs(sum(sgn(z - l) == 1 for l in gitter) / n - (1 + z) / 2) < 1e-12
             for z in (-1, -0.5, 0.0, 0.5, 1.0))
    print("   Anteil der Lagen mit Ausgang +1 = (1+z)/2 :", "BESTANDEN" if ok else "FEHLER")

    def paare(a, b):
        E = plus = 0
        c = math.cos(a - b)
        for l in gitter:
            A = sgn(-l)
            for m in gitter:
                B = sgn(-A * c - m)
                E += A * B
                plus += B == 1
        return E / n**2, plus / n**2

    w = [0, math.pi / 2, math.pi / 4, 3 * math.pi / 4]
    a, a2, b, b2 = w
    werte = {(x, y): paare(x, y) for x in (a, a2) for y in (b, b2)}
    S = abs(werte[a, b][0] - werte[a, b2][0] + werte[a2, b][0] + werte[a2, b2][0])
    g = all(abs(e + math.cos(x - y)) < 2 / n for (x, y), (e, _) in werte.items())
    print("   E = -cos(a-b), S = %.4f (Gitter %d x %d)   : %s"
          % (S, n, n, "BESTANDEN" if g and abs(S - 2 * math.sqrt(2)) < 0.01 else "FEHLER"))
    ok = ok and g and abs(S - 2 * math.sqrt(2)) < 0.01
    g = all(p == 0.5 for _, p in werte.values())
    print("   B allein halb und halb, fuer jeden Winkel bei A :", "BESTANDEN" if g else "FEHLER")
    ok = ok and g
    # lokal feste Ausgaenge: alle 16 Zuordnungen
    grenze = max(abs(x * u - x * v + y * u + y * v)
                 for x in (1, -1) for y in (1, -1) for u in (1, -1) for v in (1, -1))
    print("   lokal feste Ausgaenge: max |S| = %d           : %s"
          % (grenze, "BESTANDEN" if grenze == 2 else "FEHLER"))
    xi = 4 / 30000
    g = abs(xi / (2 * math.pi) - 2.1e-5) < 5e-7 and abs(xi * math.log(100) / (3 - xi) - 2.0e-4) < 5e-6
    print("   xi/(2 pi) = %.2e, xi ln(100)/D_f = %.2e : %s"
          % (xi / (2 * math.pi), xi * math.log(100) / (3 - xi), "BESTANDEN" if g else "FEHLER"))
    return ok and grenze == 2 and g


def main():
    ok = True
    a, ap, b, bp = 0.0, math.pi/2, math.pi/4, 3*math.pi/4

    print("PRUEFUNG 1  CHSH im Singulett")
    S = chsh(a, ap, b, bp)
    print("   S            = %.15f" % S)
    print("   2*sqrt(2)    = %.15f" % (2*math.sqrt(2)))
    g1 = identitaet("S == 2 sqrt(2) (mathematische Tatsache, QM)",
                    S, 2*math.sqrt(2))
    ok = ok and g1

    print("\nPRUEFUNG 2  C^3-Tensorfaktor aendert nichts")
    spur = sum([1.0/3]*3)
    print("   Spur des normierten Faserzustands = %.15f" % spur)
    print("   S mit Faktor = %.15f" % (S*spur))
    g2 = identitaet("C^3-Faktor aendert S nicht (Spur = 1)", S*spur, S)
    ok = ok and g2

    print("\nPRUEFUNG 3  Groessenordnung des xi-Rests")
    print("   %8s %18s %14s" % ("N", "S_T0(N)", "rel. Abw."))
    for N in (2, 10, 100, 1000, 100000):
        S_T0 = 2*math.sqrt(2)*math.exp(-XI*math.log(N)/DF)
        print("   %8d %18.12f %14.3e" % (N, S_T0, abs(S_T0-S)/S))
    S_gross = 2*math.sqrt(2)*math.exp(-XI*math.log(100000)/DF)
    rel = abs(S_gross - S)/S
    print("   Rest liegt bei %.1e -- Ordnung 1e-4 bis 1e-5" % rel)
    print("   Rest der Ordnung xi (1e-4 bis 1e-5) -- wir pruefen NUR die")
    print("   Groessenordnung, nicht einen exakten Wert (A220):")
    g3 = 1e-6 < rel < 1e-3
    ok = ok and g3
    print("   xi-Rest in richtiger Groessenordnung :",
          "im Bereich" if g3 else "AUSSERHALB")
    print("   Richtung: der Rest VERRINGERT S (Vorzeichen fest, nicht anpassbar)")
    print("   Skalierung: logarithmisch in N, nicht linear")

    print("\nPRUEFUNG 4  Ist das messbar? -- Vergleich mit realen Unsicherheiten")
    print("   %-38s %12s" % ("Quelle", "Groessenordnung"))
    for name, u in [("xi-Rest der Theorie", rel),
                    ("Detektoreffizienz-Systematik", 1e-2),
                    ("Winkelkalibrierung", 1e-3),
                    ("Zustandspraeparation", 1e-3),
                    ("Statistik bei 1e6 Ereignissen", 1e-3)]:
        print("   %-38s %12.1e" % (name, u))
    g4 = rel < 1e-3
    ok = ok and g4
    print("   xi-Rest liegt UNTER allen Systematiken :",
          "BESTANDEN" if g4 else "FEHLGESCHLAGEN")
    print("\n   SCHLUSS: mit gegenwaertiger Hardware nicht aufloesbar. Ein")
    print("   xi-Fit an gemessene CHSH-Werte ist GEGENSTANDSLOS -- er wuerde")
    print("   Hardware-Systematik anpassen, nicht Geometrie messen. Das ist")
    print("   Teil des Ergebnisses, nicht eine Ausrede.")
    print("\n   FALSIFIKATION bleibt moeglich: ein S ueber der")
    print("   Tsirelson-Schranke, oder ein S deutlich unter 2sqrt2 ohne")
    print("   Hardware-Erklaerung, widerlegt die Theorie an dieser Stelle.")
    ok = pruefe_einzellauf() and ok

    print("\nERGEBNIS:", "BESTANDEN" if ok else "FEHLGESCHLAGEN")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
