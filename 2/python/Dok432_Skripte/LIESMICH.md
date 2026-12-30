# Skripte zu Dok. 432 (Der Teilchenzoo)

| Datei | Zweck | Laufzeit |
|---|---|---|
| `pruef_432_teilchenzoo.py` | zählt und rechnet die Sätze 1 bis 10, die Knoten, den Vergleich mit den bekannten Teilchen, die leeren Plätze und die Gegenproben nach (147/147) | unter einer Minute |

Benötigt wird nur Python, keine zusätzlichen Pakete.

```
python3 pruef_432_teilchenzoo.py
```

In den Teilen 1 bis 6 geht weder ein Messwert noch ein etabliertes Teilchenmodell ein. Gerechnet wird in endlichen Zahlenwelten, mit ganzen Zahlen und mit Brüchen. Die Summen außen sind exakt gerechnet, als ganzzahlige Kombinationen von 80. Einheitswurzeln. Gleitkommazahlen stehen nur in der Anzeige, bei der Gegenprobe mit anderen Rundenlängen und bei Satz 9 für kleine ganze komplexe Zahlen, wo sie exakt sind.

Was das Prüfskript rechnet:

1. **Nach außen:** welche Phasen der Takt nicht ändert (Satz 1): das Vorzeichen und die Drittel; die Wurzel aus m kommt nach einer oder erst nach zwei Runden zurück.
2. **Runden und Sorten:** 23 Runden mit vier Ziffern, drei Fragen, acht Sorten, zu jeder Runde eine eigene Gleichung, drei Fächer mit je sieben (Satz 2).
3. **Frei und gebunden:** Paare und Dreier, die vier Zähler, drei Kopien und woran man sie unterscheidet (Satz 3).
4. **Umwandlungen:** die 21 geschlossenen freien Runden auf der Fläche, zwei Ladungen q und k, 18 Klassen; mit zwei und vier Paaren unmittelbar über Funktionen, ohne die Ladungen zu benutzen; welche Kopien ineinander übergehen (Satz 4).
5. **Ganz zählen:** Summe außen genau null bei den freien Runden und nur bei ihnen, auch für andere Rundenlängen bis acht; die kleinsten ganzen Zahlen und warum sie mit den Summen außen verträglich sind; der Schutz des Dreiers (Sätze 5 und 6).
6. **Knoten, Wellen und Wurzeln:** welche Kraftart welche Materiesorten verbindet; die Regeln k → k+q, k → −k und k → k an 1408 Runden mit zwei bis acht Ziffern; Kopie oder Welle (Satz 7); die Wurzel jedes Dings mit Produkt − ist frei, die von E ist ein N mit k_N = q_E (Satz 8); die Schritte auf dem zweiten Zähler bewegen nur die Kopien.
7. **Vergleich:** die Ladungsformel, ihre kleinste Fassung und wie der Tausch sie zerlegt, 24 Zustände mit denselben Ladungen wie in Dok. 423, Dreier und Paare, Zerfall des Neutrons, der zweite neutrale Vermittler (Satz 9), eine oder mehrere Wellen von K als Vermittler, welche Wellen der beiden D das W verbindet, was der Tausch für die Massen der drei Wellen heißt (Satz 10), die Anteile des W. Die gemessenen Werte stehen nur im Dokument.
8. **Gegenproben:** T − m statt T + m, zwei und drei Ziffern, die verworfene Lesart „zwei Hälften“.
9. **Was den Dreier schützt, die strengere Regel, der Tausch:** warum die Reste von ΣT und Σm nur dann einzeln bleiben, wenn jedes Ende für sich geprüft wird, mit Gegenbeispiel; eine Ladung ganz gezählt gibt a+b bis auf Vielfache von neun (Satz 6 b); ΣT + Q bei Elektron, Proton und Paaren; bekannte erlaubte und verbotene Zerfälle; ab wie vielen Teilnehmern ein Unterschied zu „a und b ganz“ entsteht; die Summe außen genau erhalten; der Tausch verträgt sich mit allen Bewegungen der Innenwelt (Satz 10); die Summen der Massenpotenzen.
10. **Die leeren Plätze:** S mit 2/3 führt N in u und E in d mit demselben Schritt über; acht Farbschritte und dieses S geben zusammen 15 Schritte, der neue ist 3(B−ℓ), und alle vertragen sich mit dem W; mit drei Kopien von S sind es 45. Alle vier Kraftsorten zusammen geben 39 Schritte, wenn das W beide Händigkeiten gleich behandelt, und dabei bleiben B und ℓ einzeln erhalten; wirkt das W nur auf eine Hälfte, so verlangt es mit dem S mit −1/3 einen Schritt mit der Ladung −4/3. Wie S die Kopien mitnehmen muss. Lauf der starken Kraft und der Hyperladung mit X, S und P in einer Schleife bis zur kleinsten Länge, zum Vergleich mit zwei Schleifen, mit den gemessenen Stärken als Eingabe. P und das Gegenstück von S unterscheiden sich nur durch die Ziffer; Lebensdauer des Protons, wenn sie sich mischten.
12. **Higgs-Feld, Händigkeit, der Tausch außen:** keine zulässige Ladung achtet den Tausch; die Zahlen des Higgs-Felds; Leitern aus drei bei K mit r = 0 und ±1; kein Schritt bildet unter dem W ein Paar; die Phasen der eingerollten Richtungen; Überschuss 2, −1, −1 der drei Wellen; die drei festen Paare (q,k); warum ein gemeinsames Verhältnis nicht zu den Quarkmassen passt.

Zweites Programm: `pruef_432_spin_umlauf.py` (71/71, braucht numpy). Es rechnet, was „zwei Umrundungen“ heißt, vergleicht die Zählungen aus Dok. 051/189/210 und 145, prüft die Regeln für Materie und Kraft an den acht Sorten und zählt die Spinstrukturen des Torus unter der Dreiheit mit Überschuss, ohne und mit Fluss.

Drittes Programm: `pruef_432_torus_feld.py` (54/54, braucht numpy und sympy, rund 80 Sekunden, dazu `lib_torus_feld.py` im selben Ordner). Es sucht die Flüsse auf ℝ⁴/D₄, die Dreiheit und Takt achten, zählt den Überschuss je Welle mit der Fixpunktformel und direkt mit Gittersummen und prüft, ob eine Ladung alle Sorten gleich ansprechen kann.
