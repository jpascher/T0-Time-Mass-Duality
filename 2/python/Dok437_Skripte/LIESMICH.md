# Skripte zu Dok. 437 (Drei Massen aus einem Feld)

| Datei | Zweck | Laufzeit |
|---|---|---|
| `pruef_437_symmetrie.py` | Raumspiegelung und Zeitumkehr an der Kopplung der drei Kopien, Gittermodell ohne Verlust, die Richtung aus A und der Zeitachse; Wirkung, Rekursion, Randbedingung und Tausch von Masse und Zeit legen 2/9 nicht fest (19/19) | Sekunden |
| `pruef_437_masse.py` | Dirac-Propagator zwischen den drei Kopien; Masse statt Massenwurzel (0,9167 und 3,02° statt 0,7071 und 12,73°); überlappende Kopien und Normierung der Bewegungsglieder (10/10) | unter 1 Minute |
| `pruef_437_wurzel.py` | zwei mögliche Bedeutungen der Massenwurzel: zwei Schritte über einen schweren Zwischenzustand (mit Gegenprobe an der Tau-Masse) und Amplitude am Ort des Higgs-Felds; dieselben drei Werte aus einem gewöhnlichen Feld, das sich über den Torus ändert; die Wellen aus Dok. 433 geben dieses Profil nicht von selbst, und der Tausch von Masse und Zeit legt seine Phase nicht auf 2/9; welche Energien den Winkel sehen (Satz 1) und die Prüfung an drei Arbeitspunkten, mit Stabilität und freier Stärke (28/28) | Sekunden |
| `pruef_437_energie.py` | Satz 2 (Energie mit der sechsten Potenz, tiefster Zustand bei festem Mittelwert), die tauschgleichen Formen mit festem und freiem Bezugswert, der Vergleich mit dem tiefsten Zustand und die Schwelle davor, die Form aus Dok. 415 (24/24) | Sekunden |

Der Weg vom Verhältnis zum Winkel, der schwingende Halbmesser und die Ganghöhe werden in `2/python/Dok429_Skripte/pruef_429_gewicht.py` geprüft.

Benötigt werden Python mit numpy, scipy und mpmath.

```
python3 pruef_437_symmetrie.py
python3 pruef_437_masse.py
python3 pruef_437_wurzel.py
python3 pruef_437_energie.py
```
