# eBooks mit Kindle Create umwandeln

Kindle Create hat keine Kommandozeile. Das Skript in diesem Ordner bedient das Programm deshalb selbst: Es lädt ein PDF nach dem anderen als „Print Replica“, exportiert es und speichert die KPF-Datei unter demselben Namen. Ein Buch dauert rund 25 Sekunden, alle 36 zusammen eine gute Viertelstunde. Erprobt am 28. Dezember 2026 unter Windows 10 mit der deutschen Oberfläche von Kindle Create; der Ablauf ohne Rückfragen kam am 29. Dezember dazu.

## Ablauf nach einer Änderung

Zuerst müssen die neuen eBook-PDFs im Repo liegen. Dann `Kindle_Umwandeln.bat` doppelklicken. Mehr ist nicht zu tun, es fragt nichts und erledigt der Reihe nach:

1. **Geänderte PDFs holen.** Kopiert nur die Bücher, deren PDF sich seit der letzten Umwandlung geändert hat, nach `Downloads\eBooks_zum_Umwandeln`.
2. **Umwandeln.** Läuft Kindle Create noch nicht, startet das Skript es. Ist es schon offen, muss die Startseite oder ein gespeichertes Projekt zu sehen sein. Hält es an, versucht es das noch zweimal. Maus und Tastatur dabei nicht benutzen. Der Bildschirm bleibt an, solange das Skript läuft; sperren darf er sich nicht.
3. **KPF ablegen.** Prüft, ob in jeder KPF-Datei genau das PDF aus dem Repo steckt, und legt sie an die richtige Stelle.

Man kann es auch starten, bevor die neuen PDFs fertig sind. Steht in `Downloads\eBooks_zum_Umwandeln\stand.txt` in der ersten Zeile `warten`, wartet das Skript, bis dort `bereit` steht. Fehlt die Datei, geht es sofort los.

Danach pushen. Das Fenster zeigt am Ende, wie viele Bücher abgelegt sind, und schließt sich nach zehn Minuten von selbst.

Wer einen Schritt allein oder nur einen Probelauf mit zwei Büchern machen will, nimmt `Kindle_Einzelschritte.bat`.

Die KPF-Dateien lädt man anschließend bei KDP hoch, siehe `2/kdp/Gesamtserie/README_KDP.md`.

## Wenn es anhält

Abbrechen geht jederzeit: Esc gedrückt halten. Beim nächsten Start macht das Skript dort weiter, fertige Bücher überspringt es.

Es klickt nur, wenn an der Stelle wirklich Kindle Create liegt. Kommt eine unbekannte Meldung oder ein Fenster nicht, hält es an, schreibt den Grund in `umwandeln_log.txt` und speichert meist ein Bild in `umwandeln_fehler.png`. Beide liegen in `Downloads\eBooks_zum_Umwandeln`. Nach drei vergeblichen Versuchen legt es ab, was fertig ist, und hört auf. Dann Kindle Create schließen und noch einmal starten.

## Neues Buch aufnehmen

In `buecher.csv` eine Zeile ergänzen: das PDF im Repo, der Unterordner im Arbeitsordner und der Ordner für die KPF-Datei. Mehrere Ablagen werden mit `|` getrennt.

    2/pdf/buecher/Teil10_ebook_De.pdf;1_Gesamtserie;2/pdf/buecher

## Wenn Kindle Create nach einem Update anders aussieht

Das Skript erkennt die Seiten des Startfensters an der Farbe der Knöpfe unten und klickt an festen Stellen, gemessen in einem Fenster von 1028 × 647 Bildpunkten (`Umwandeln.ps1`, Funktionen `Seite` und `Klick-Start`). Die Angaben, die Kindle Create selbst über sichtbare Knöpfe macht, sind falsch, es meldet auch verdeckte. Fenster und Knöpfe danach findet das Skript über ihre Namen, zum Beispiel „Exportieren“ und „Aus Datei importieren“.

Passt etwas nicht mehr, einen Durchgang von Hand mit der Windows-Schrittaufzeichnung (`psr`) aufnehmen. Darin stehen zu jedem Klick das Bild und der Name des Knopfs, und danach lässt sich das Skript anpassen.

## Dateien

| Datei | Aufgabe |
|---|---|
| `Kindle_Umwandeln.bat` | erledigt alles mit einem Doppelklick |
| `Kindle_Einzelschritte.bat` | Menü für einzelne Schritte und den Probelauf |
| `Warten.ps1` | wartet, bis die neuen PDFs da sind |
| `Umwandeln.ps1` | bedient Kindle Create |
| `Buecher.ps1` | holt die PDFs und legt die KPF-Dateien ab |
| `buecher.csv` | Liste der Bücher |
