# Skripte zu Dok. 428 (Ein Zehntel genügt)

| Datei | Zweck | Laufzeit |
|---|---|---|
| `pruef_428_ein_zehntel.py` | prüft alle Zahlen und die Beweisschritte an Beispielen, dazu die Zellrechnung zu Satz 2 und das gespeicherte Ergebnis zu Satz 3 | unter 2 Minuten |
| `pruef_428_verdrehter_rand.py` | prüft Abschnitt 9 und Anhang G: Fluss, freie Felder im verdrehten Kasten, Stillstand der Schwelle | gut 1 Minute |
| `pruef_428_schritt.py` | verteilt den Abfall von x auf die 99 Schritte und prüft Satz 12 (Farbfluss beim Schritt der Dreiheit) | Sekunden |
| `zelle_428.c` | Zellrechnung zu Satz 2 noch einmal mit Intervallen, jede Rundung nach außen; wird vom Prüfskript übersetzt und aufgerufen | 1 Sekunde |
| `beweis_*` | Rechenbeweis zu Satz 3 (starke Kraft), siehe unten | rund 20 Minuten |
| `gitter_su3.cu`, `gitter_zwei.cu`, `gitter_zwei.py` | Gitterrechnung aus Anhang D: direkter Weg, untere Schranke, Auswertung (Grafikkarte, CUDA) | Stunden |
| `gitter_ergebnisse.txt` | alle Ergebnisse der Gitterrechnung; das Prüfskript wertet sie aus | |
| `abb_428_kasten.py`, `abb_428_schwellen.py` | die beiden Abbildungen (De/En) | Sekunden |

## Der Rechenbeweis zu Satz 3

Satz 3: Für reines Gluonfeld auf dem gewöhnlichen Gitter mit dem üblichen Gewicht ist x(2) < 0,0231 für alle 0 ≤ 6/g² ≤ 1,50. Der Beweis steht in Dok. 428, Anhang C. Vier seiner Schritte sind gerechnet. Benötigt werden Python mit numpy, ein C-Übersetzer und für die Zählung rund 700 MB Speicher. Alle Befehle in diesem Ordner ausführen.

1. **Schritt 4, die Zahlen F und V** (rund 10 Sekunden):
   ```
   python3 beweis_koeff.py 26 k26.txt
   python3 beweis_koeff.py 36 k36.txt
   python3 beweis_koeff.py 44 k44.txt
   gcc -O3 -march=native -ffast-math -o beweis_fv beweis_fv.c -lm
   ./beweis_fv 1.48 0.163 8.9
   ```
   Erwartet: `BEWIESEN beta=1.48: F<=0.163 V<=8.9; Kaesten 17811`. Rundung und abgebrochene Reihen sind mit einem Abstand von 2·10⁻⁶ gedeckt.
2. **Schritt 5, viertes Moment der Ladung 8** (3 Sekunden): `python3 beweis_kappa8.py`
3. **Schritt 9, die Eckengewichte w₃ bis w₆** (5 Sekunden je Kraft, aufgerundet): `python3 beweis_ecken.py`
4. **Schritt 11, die Zählung** (vier Läufe zu je rund 5 Minuten; in dreien geht jede Rundung nach oben, in einem nach unten):
   ```
   python3 beweis_lauf.py beweis_b148.json 0.0920717 0.0920716 0.05 2.819 15.27 67.64 432.5
   ```
   Das Ergebnis liegt in `beweis_b148.json`. Wer neu rechnet, gibt eine andere Zieldatei an und vergleicht.
5. **Schritt 10 bis 12, der Schluss** (5 Sekunden): `python3 beweis_schluss.py`
   Erwartet: `Spur A <= 0.10270 (erlaubt 0.10784), x(2) <= 0.02098` und `BEWIESEN`.

6. **Schritt 13, von 1,48 bis 1,50** (30 Sekunden): `python3 beweis_b150.py`
   Erwartet: `BEWIESEN: x(2) < 0,0184 < 0,0231 fuer 0 <= 6/g^2 <= 1,50`. Benutzt die gespeicherte Zählung bei 1,48.

Gegenprobe zur Reichweite: `python3 beweis_lauf.py b154.json 0.0961924 0.0961923 0.05 2.7983 14.868 68.27 456.2 alle_auf` gibt bei 1,54 den Wert 1,6796, also eine Summe über verzweigte Bilder von 0,66 statt 0,0073.

`beweis_grund.py` enthält die gemeinsamen Grundlagen (Farbzahlen, Durchlässe, Zerlegung von Produkten). Zwei Gegenproben gehören dazu: `beweis_klein.c` zählt alle Kantenmengen mit wenigen Kanten einzeln auf (`./beweis_klein 11`), und `beweis_probe.py` rechnet die ganze Schlusskette an der kleinsten nichtabelschen Gruppe genau nach.
