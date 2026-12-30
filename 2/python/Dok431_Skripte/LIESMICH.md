# Skripte zu Dok. 431 (FFGFT pur)

| Datei | Zweck | Laufzeit |
|---|---|---|
| `pruef_431_ffgft_pur.py` | zählt die Sätze 1 bis 6, die Verhältnisse der Massen, α und G und alle Zahlen des Dokuments nach (96/96) | wenige Sekunden |

Benötigt wird nur Python, keine zusätzlichen Pakete.

```
python3 pruef_431_ffgft_pur.py
```

Gerechnet wird mit ganzen Zahlen und Brüchen. Gleitkommazahlen kommen nur in der Anzeige und beim Drehwinkel vor. Kein Messwert geht ein, und ξ = 4/30000 wird erst am Schluss zum Vergleich benutzt. Messwerte stehen nur am Ende von Teil 8, ebenfalls zum Vergleich.

Was das Prüfskript rechnet:

1. **Innen:** die Zahlenwelten mit 3 bis 729 Zahlen, Paare mit T·m = 1, der Takt x → x³, die Spur; warum es innen keine Drittelphase gibt (Satz 1).
2. **Grundgleichung z³ − z = T + m:** Phasensummen, Lösungszahlen, vom Takt abgesehen genau zwölf Symmetrien (alle Abbildungen der z-Geraden durchsucht), vier Richtungen, Dreiheit und Punktspiegelung (Satz 2).
3. **Innen zählen, außen messen:** mit x = z² − 1 und y = T − m liegt jede Lösung der Grundgleichung auf dem Ring E; Plätze auf E bis 729 Zahlen gegen das Quadrat der Lücke, eindeutige Gitterform, Drehwinkel (Satz 3).
4. **Das Gitter D4:** Dreiheit und Takt als Quaternionen (Satz 4); die Schar der verträglichen Maße; die 1152 längentreuen Abbildungen von D4 und das eine Maß, das alle zwölf Symmetrien erhält; neun Fixpunkte außen, drei innen.
5. **Vier Takte:** Summe −5 und der Beweis, dass keine andere Rundenlänge eine ganze Zahl gibt, dazu eine direkte Probe bis 5000 (Satz 5).
6. **75, 7500 und ξ:** 625 Punkte mit gleicher Rundensumme, im Allgemeinen 7500 mit den zwölf Symmetrien (Satz 6), für die Plätze der Viererrunde selbst weniger; Gegenproben mit T − m, mit T·m = a und mit anderen Rundenlängen.
7. **Massenformel, 2/3 und 2/9:** die drei Werte a + b·cos(φ + 2πk/3) aus der Dreiheit, eine Form, die für sich allein nichts sagt, weil je drei Zahlen hineinpassen; 2/3 als Anteil der Plätze ohne den Start bei einem Takt, wie 74/75 bei vier; drei der neun Fixpunkte lässt auch der Takt stehen, den Start und zwei, die zu den Enden T = 0 und m = 0 gehören (das Umkehren aller Vorzeichen lässt sie stehen, der Tausch vertauscht sie); Überschuss 3 − 1 = 2 der Händigkeit, je Fixpunkt 2/9; warum daraus kein Winkel im Bogenmaß wird.
8. **Verhältnisse der Massen, α und G:** 1 : 206,77 : 3477,5 aus der Massenformel und 207,85 aus der Leiter; 54 Zahlen mit sichtbarer Spur und 1/α = 3700/27; das Verhältnis der Kräfte zwischen zwei Elektronen, (74/75)·7500¹¹; Einheiten; Abstand von der Messung und wie leicht man so etwas zufällig trifft.

Die Sätze 1, 5 und 6, die Plätze bis sechs Ziffern und die Aussagen zu D4 sind zusätzlich in Lean bewiesen: `2/lean/Dok339_Pilot/FfgftPilot/Dok431Takt.lean`, `Dok431Innen.lean` und `Dok431Torus.lean`. Was davon nicht erfasst ist, steht dort jeweils am Anfang.
