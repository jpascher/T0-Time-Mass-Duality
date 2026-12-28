# Skripte zu Dok. 430 (Die gemeinsame Wirkung)

| Datei | Zweck | Laufzeit |
|---|---|---|
| `pruef_430_gemeinsame_wirkung.py` | rechnet die Sätze 1 bis 6, die Kandidaten für einen Träger und alle Zahlen nach (53/53) | unter einer Minute |
| `abb_430_traeger.py` | Abbildung (De/En): die Glieder des Verlaufs mit und ohne Träger, dazu die gesetzten Glieder als ein Stoff gelesen | Sekunden |

Benötigt werden Python mit sympy und scipy, für die Abbildung numpy und matplotlib.

```
python3 pruef_430_gemeinsame_wirkung.py
python3 abb_430_traeger.py ../../Sources/figures
```

Was das Prüfskript rechnet:

1. **Satz 1:** Krümmung der Metrik aus Lauf u und Delle U mit sympy; die Differenz zur Formel im Dokument gibt bei der Variation nach u, U und (ruhend) h null, auch bei gekrümmtem h.
2. **Satz 2:** Gaußsches Gesetz, Zeitteil, Bewegungsgleichung und Abweichungen aus der Wirkung und aus den Einsteinschen Gleichungen; Gravitationswellen im laufenden Hintergrund.
3. **Satz 3:** Zyklusladung nach Noether, Funktion P(X), Dichte und Schallgeschwindigkeit.
4. **Satz 4:** Das feste Glied g ist die Konstante aus Dok. 408 (mal zwei); welche Konstante bei einer festgehaltenen Uhr übrig bliebe.
5. **Satz 5:** Zwei Paare und g als Polynom vierten Grades, Tausch von Masse und Zeit, keine Symmetrie der Wirkung.
6. **Satz 6 und Kandidaten:** Größe und Vorzeichen von g, Dichte plus Druck des glatten Teils, Krümmung auf dem Torus, Defekt 1/75, Windungen mit der Spannung aus Dok. 312, Nullpunktsenergie, Dellen, Gitterform, Wände.
7. **Mischglied und 3/2:** Quadrat aus Materie und Spiegelbild, Feder, Einsteins ruhender Raum voller Licht.
8. **Zahlen:** c/R* aus ξ, heutige Werte, Zeitpunkt der Epoche; die Bewegungsgleichung hält den Zeitteil ein.

Gemessene Eingaben sind nur der Materieanteil x = 0,288 ± 0,003 und der Maßstab der Epoche a* = 1,0335 aus Dok. 419, dazu der Anteil des Lichts aus der Temperatur der Hintergrundstrahlung.
