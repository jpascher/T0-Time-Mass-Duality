# Dok. 435 — Das schwingende Proton

`pruef_435_schwingung.py` (37/37, braucht numpy, scipy und sympy, wenige Sekunden).

`pruef_435_pion.py` (17/17, numpy und scipy, wenige Sekunden): Breite und Verschiebung des N(1440) durch die Kopplung an Proton und Pion, für vier Quellen; g_A, F_π und die Massen sind eingesetzt.

`pruef_435_pol.py` (18/18, numpy und scipy, wenige Sekunden): Lage des Pols mit voller Rückwirkung und einer wachsenden Zahl von Atemstufen.

`pruef_435_zweipion.py` (11/11, numpy, scipy und sympy, rund eine Minute): unmittelbarer Zerfall in zwei Pionen mit wachsender Stärke.

`pruef_435_orte.py` (8/8, rund drei Minuten): Einfluss des Abstands der beiden Abgabeorte.

`pruef_435_phasen.py` (20/20, numpy, scipy und sympy, Sekunden): Phasen der Stränge, ihre Ladungen und Ströme, mehr als drei Stränge.

`pruef_435_gruppen.py` (14/14, numpy und scipy, rund eine Minute): Volumen bei ungleichen Halbmessern, Zusammenlegen zweier Gruppen, Spinkraft für zwei bis sechs Stränge, Nukleon und Pion in einer Mulde.

`pruef_435_pionmasse.py` (19/19, numpy, scipy und sympy, Sekunden): Partner umgekehrter Parität, Kaon aus dem Pion, Abzug der Eigenbewegung, Paarbildung und Pion bei starker Kopplung.

`pruef_435_paare.py` (7/7, numpy, scipy und gcc, rund eine Minute; mit `lang` rund 20 Minuten), `wurm_435.c` und `gitter_435.c`: Paarbildung, Pion, ρ und F_π ohne Näherung, erst U(3) bei unendlich starker, dann SU(3) bei endlicher Kopplung. Die Mittelwerte der langen Läufe stehen in `gitter_435_messwerte.txt`.

Teil 1 bis 5 von `pruef_435_schwingung.py` rechnen ohne Messwerte: Rückstellkraft aus der Energie von Dok. 422, Trägheit dreier umlaufender Wellen, die Lücke 2 < λ < 4 mit zufälligen Trägheiten und angehängten Kreisen, Dämpfung und Zahl der Höcker, Gegenprobe mit eigenem Impuls je Strang. Teil 6 vergleicht mit den Werten der Particle Data Group (2026).
