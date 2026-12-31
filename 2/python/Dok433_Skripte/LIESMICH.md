# Dok. 433 — Das Feld des Torus

`pruef_433_feld_des_torus.py` (50/50, braucht numpy und sympy, rund 85 Sekunden, dazu `../Dok432_Skripte/lib_torus_feld.py`).

Gerechnet wird ohne Messwert: welche ganzzahligen Felder Dreiheit und Takt achten, ihre Stärke, die Zahl der Zustände ohne Masse je Lage als Gittersumme, die Spinorhälfte mit Gamma-Matrizen, welche Lagen den Tausch von T̃ und m und welche die Verschiebung um p achten, und welche Glieder in der gemeinsamen Ladung aufgehen.

`pruef_433_lage.py` (42/42, braucht numpy, unter einer Sekunde). Es zählt alle 1296 Sechstelpunkte durch und prüft, welche Lagen des Felds mit der Farbe aus Dok. 410, mit dem Takt, mit den Ladungsklassen aus Dok. 432 und mit den zwei Umrundungen zusammenpassen.

`pruef_433_neutral.py` (8/8, braucht numpy, wenige Sekunden). Zu Satz 6: Ein periodisches neutrales Feld verbindet verschiedene Lagen nicht. Dazu die Punkte, an denen nur einer der drei Zustände lebt, und die Stärke zweier gleich starker Quellen.
