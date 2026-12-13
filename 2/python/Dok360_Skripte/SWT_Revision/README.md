# SWT #12080 – Revision (Oktober 2026)

Dieser Ordner enthält die Skripte und Ergebnisse, mit denen die Revision des SWT-Manuskripts „Galois-Informed HRV Preprocessing" (Submission #12080) gerechnet wurde. `pruef_swt_revision.py` rechnet jede im revidierten Manuskript neu verwendete Zahl aus den Rohdaten im übergeordneten Ordner nach und meldet 25/25 bestandene Assertions; die Prüfung R7 (SDNN und LF-Peak-Stabilität der Spontanaufnahme) liefert zusätzlich Zahlen für Dok. 360. Release v1.4.6 enthält die Fassung mit 24 Assertions, auf die sich das SWT-Manuskript bezieht. `swt_revision_figures.py` erzeugt daraus die Abbildungen 1–3. Benötigt werden numpy, scipy und neurokit2 (`pip install neurokit2`). Beide Skripte werden aus diesem Ordner heraus aufgerufen, zuerst das Prüfskript, dann das Abbildungsskript.

Der wichtigste Befund der Revision betrifft die Polar-H10-Aufnahmen vom 10. September 2026. Der R-Zacken-Detektor in `polar_h10_atemfrequenz_scan.py` hat in jeder Aufnahme mit Atemvorgabe 35–47 % der Herzschläge verpasst. Weil die verbleibenden RR-Intervalle danach aneinandergehängt wurden, schrumpfte die Zeitachse auf 49–61 % der echten Aufnahmedauer, und alle Spektralfrequenzen wurden um den Faktor 1,6–2,0 nach oben verschoben. Mit einem validierten Detektor (NeuroKit2) und erhaltener Zeitachse liegt der dominante Spektralpeak bei 4, 5 und 6 Atemzügen/min innerhalb einer Frequenzstufe genau bei der Metronomfrequenz, und der HF-Peak ist deren zweite Harmonische. Die Galois-Treffer der Erstfassung (88/35, 39/35) sind damit hinfällig; nahe Gittertreffer von LF/HF treten nur so häufig auf, wie das Nullmodell für reinen Zufall vorhersagt.

Auch die Spontanaufnahme ist betroffen: Ein einzelner verpasster Schlag (1741 ms) hatte RMSSD von 19,0 ms auf 36,3 ms angehoben. Die Dateien `PolarH10_4min_A1_ECG.jsonl` und `PolarH10_4min_A2_ECG.jsonl` sind byte-identisch, es gibt also nur eine Aufnahme mit 4/min.

Das Originalskript und die Ergebnisdateien vom September (`ERGEBNIS_PolarH10_Johann_20260910.md`, `ERGEBNIS_Atemfrequenz_Scan_20260910.md`) bleiben zur Nachvollziehbarkeit unverändert. Ihre Polar-Zahlen sind aber durch die Werte in `pruef_swt_revision_ergebnis.json` ersetzt.

## Druckfahne (Dezember 2026)

`swt_revision_figures.py` erzeugt die Abbildungen 1–3 der Druckfahne neu (Abb. 1 mit (a)/(b), Legende von (b) unter dem Diagramm). Ergebnis: `Fig1_detection.pdf`, `Fig2_spectra.pdf`, `Fig3_null.pdf` (Vektor); die 600-dpi-TIFFs für den Verlag liegen nicht im Repository.
