# Dok. 434 — Die leeren Plätze

`pruef_434_leere_plaetze.py` (81/81, braucht numpy und scipy, rund drei Minuten) und `pruef_434_energie.py` (16/16, numpy und scipy, Sekunden; Sätze 15 bis 17: Energie der farbtreuen Kopplungen) und `pruef_434_normierung.py` (16/16, numpy und scipy, Sekunden; Sätze 18 bis 20: verschiedene Energien der Generationen, eine Kopplung für beide Quarksorten) und `pruef_434_intervall.py` (braucht mpmath, rund eine Minute, ohne `-O` starten; Satz 21: Mindestunterschied der linken Gewichte mit Intervallrechnung).

Es zählt die 36 leeren Plätze aus GF(81) nach, prüft, was im Vakuum stehen darf, und rechnet, was ein Feld mit r = ±1 für Neutrinos und Quarks bedeutet: die eindeutige Lösung im einfachsten Fall, die Untergrenze der Neutrinomassen, die Schranke für die Quarkmischung (Satz 6), die Auswahlregeln die Folgen einer vierten Farbe und die Sätze 8 bis 14 zum Kopienwechsel. Teil 8 benutzt `../Dok432_Skripte/lib_torus_feld.py`. Messwerte dienen nur dem Vergleich.
