# Skripte zu Dok. 429 (Farbe als Phase)

| Datei | Zweck | Laufzeit |
|---|---|---|
| `pruef_429_farbe_als_phase.py` | prüft alle Zahlen und die Sätze 1 bis 3 an Beispielen, dazu die Wege von 0 nach p und die verworfenen Treffer (72/72) | wenige Sekunden |
| `pruef_429_straenge.py` | warum gerade 2/9: getauschte Stränge als Phasen −1/3, 0, +1/3, Gegenprobe mit 2 bis 7 Strängen, alle Stufen bis zur Energie 20, das Dreiecksgitter in D₄ und die verworfene Lesart über den Spin (14/14) | Sekunden |
| `pruef_429_kopplung.py` | die Massenformel als drei reihum gekoppelte Kreise: nur der ganze Rundgang zählt, gewöhnliche Kopplung reicht nicht, Drehung um die Raumdiagonale, Laufzeit zwischen den Kreisen, der Schritt zurück als Umkehrung, rotierender Ring, Summe über die Umläufe (2/9 und C_A = 3), Spiegelung des Raums, verworfene Wege (30/30) | Sekunden |
| `pruef_429_gitter.py` | der Zuschlag aus Satz 3 gegen veröffentlichte Gitterrechnungen geschlossener Gluonenstränge, in zwei und drei Raumdimensionen; Zahl der Querrichtungen und der Farben; drei Stränge mit zwei Querrichtungen sind dieselbe Drehung wie A (Satz 4); Verbinden kostet immer Energie (11/11) | Sekunden |
| `pruef_429_gewicht.py` | die Farbe als su(3) auf Stufe 3 in so(8), das Gewicht 2/9 des Farbtripletts gegen die um A verdrehten Schwingungen; fünf Wege vom Verhältnis 2/9 zum Winkel; zwei Schritte aus einer fremden Herleitung; schwingender Halbmesser und freie Ganghöhe (15/15) | Sekunden |
| `pruef_429_symmetrie.py` | Raumspiegelung und Zeitumkehr an der Kopplung der drei Kopien, Gittermodell ohne Verlust, die Richtung aus A und der Zeitachse; Wirkung, Rekursion, Randbedingung und Tausch von Masse und Zeit legen 2/9 nicht fest (19/19) | Sekunden |
| `abb_429_straenge.py` | Abbildung zu Satz 3 (De/En): drei einzelne Ringe gegen einen dreimal so langen, dazu die Grundenergien | Sekunden |

Benötigt werden Python mit numpy, scipy, mpmath und sympy, für die Abbildung matplotlib.

```
python3 pruef_429_farbe_als_phase.py
python3 pruef_429_straenge.py
python3 pruef_429_kopplung.py
python3 pruef_429_gitter.py
python3 pruef_429_gewicht.py
python3 pruef_429_symmetrie.py
python3 abb_429_straenge.py ../../Sources/figures
```

Was das Prüfskript rechnet:

1. **Satz 1:** Aus ZX = ωXZ folgen alle Produkte und Kommutatoren der acht Gluon-Matrizen.
2. **Acht Felder als eines:** Zufallsfelder in vier Richtungen; die Wirkung der Matrixfelder mit verdrehtem Rand ist gleich der Wirkung des einen Felds auf der dreifachen Länge, mit und ohne farblosen Teil. Quarks: Drei Kopien sind genau ein Feld auf dem großen Torus, sechs zwei, neun drei. Dazu gleiche Massen bei verdrehtem Rand, der Index 2, −1, −1 und die Reste von 3Y.
   **Leptonen:** Lösung der Anomaliegleichungen für ungleiche Zahlen von Quark- und Leptongenerationen, Protonladung (r+1)/(2r).
3. **Satz 2:** Wie viele Zahlen ein Massenoperator haben darf: neun bei ungebrochener Farbe, drei mit der Verschiebung um p, eine mit allen neun Verschiebungen.
4. **Satz 3:** 2/9 mit Zeta-Funktion, glattem Abschneiden, Summe über Umläufe und Perlenkette; dazu der Drehimpuls (2/9)ħ in SI, der Anteil je Laufrichtung, die drei Zustände der verbundenen Stränge, die Umrechnung in den Winkel und die Zählung der Neuntel.
5. **Erst ausgerollt eindeutig:** exakt auf dem D₄-Gitter die Wege von 0 nach p und ihr Anteil längs x₄, die beiden Schrauben unter A und τ, die Phase auf dem geschlossenen Weg 3p, der Umlauf längs x₄ als Drehung um p, Umkehr von Reihenfolge und Zeit, dazu die Massen bei 0°, 40° und 80°. **Nichtschließung:** Defekt 1/75 bei festem und laufendem ξ, seine Richtung, die erreichbaren Winkel und warum er sich aus 2/9 kürzt; Vergleich mit Dok. 291.
6. **Verworfene Treffer:** Rechnung für mehrere Farbzahlen und mehrere Näherungen der Kopplung.
7. **Was von den Gluonen gesichert ist:** die Farbfaktoren 4/3 und 3 aus den acht Produkten; schwache Wellen mit Masse sind nur eine andere Wahl der Farben, ohne Masse bleiben zwei quer zur Bewegung; die Energie von drei Wellen auf 0,84 fm und des Felds.

Der Lauf der Kopplung ist mit drei Quarksorten und ein bis vier Schleifen im üblichen Schema gerechnet.
