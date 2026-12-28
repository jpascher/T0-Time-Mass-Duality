# Skripte zu Dok. 429 (Farbe als Phase)

| Datei | Zweck | Laufzeit |
|---|---|---|
| `pruef_429_farbe_als_phase.py` | prüft alle Zahlen und die Sätze 1 bis 3 an Beispielen, dazu die verworfenen Treffer (51/51) | wenige Sekunden |
| `abb_429_straenge.py` | Abbildung zu Satz 3 (De/En): drei einzelne Ringe gegen einen dreimal so langen, dazu die Grundenergien | Sekunden |

Benötigt werden Python mit numpy, scipy, mpmath und sympy, für die Abbildung matplotlib.

```
python3 pruef_429_farbe_als_phase.py
python3 abb_429_straenge.py ../../Sources/figures
```

Was das Prüfskript rechnet:

1. **Satz 1:** Aus ZX = ωXZ folgen alle Produkte und Kommutatoren der acht Gluon-Matrizen.
2. **Acht Felder als eines:** Zufallsfelder in vier Richtungen; die Wirkung der Matrixfelder mit verdrehtem Rand ist gleich der Wirkung des einen Felds auf der dreifachen Länge, mit und ohne farblosen Teil. Quarks: Drei Kopien sind genau ein Feld auf dem großen Torus, sechs zwei, neun drei. Dazu gleiche Massen bei verdrehtem Rand, der Index 2, −1, −1 und die Reste von 3Y.
   **Leptonen:** Lösung der Anomaliegleichungen für ungleiche Zahlen von Quark- und Leptongenerationen, Protonladung (r+1)/(2r).
3. **Satz 2:** Wie viele Zahlen ein Massenoperator haben darf: neun bei ungebrochener Farbe, drei mit der Verschiebung um p, eine mit allen neun Verschiebungen.
4. **Satz 3:** 2/9 mit Zeta-Funktion, glattem Abschneiden, Summe über Umläufe und Perlenkette; dazu der Drehimpuls (2/9)ħ in SI, der Anteil je Laufrichtung, die drei Zustände der verbundenen Stränge, die Umrechnung in den Winkel und die Zählung der Neuntel.
5. **Verworfene Treffer:** Rechnung für mehrere Farbzahlen und mehrere Näherungen der Kopplung.

Der Lauf der Kopplung ist mit drei Quarksorten und ein bis vier Schleifen im üblichen Schema gerechnet.
