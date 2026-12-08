# Release Notes — v1.5.3 (8. Dezember 2026)

**DOI:** [10.5281/zenodo.24984823](https://doi.org/10.5281/zenodo.24984823) — ersetzt v1.5.2 ([DOI 10.5281/zenodo.24561587](https://doi.org/10.5281/zenodo.24561587))
Laufende Korrekturen: **[2/pdf/190_T0_Korrekturen_De.pdf](2/pdf/190_T0_Korrekturen_De.pdf)**
Änderungsprotokoll: **[001_FFGFT_Changelog_De.md](001_FFGFT_Changelog_De.md)**
Kurzfassung des Korpus: **[2/pdf/384_FFGFT_Kurzfassung_De.pdf](2/pdf/384_FFGFT_Kurzfassung_De.pdf)** (auch als [HTML](2/html/384_FFGFT_Kurzfassung_De.html))

**FFGFT — Fundamentale Fraktale Geometrische Feldtheorie** ist in erster Linie eine
verhältnisbasierte Theorie. In natürlichen Einheiten (Heaviside-Lorentz, ħ = c = ε₀ = 1)
mit α = 1 gibt es einen einzigen dimensionslosen Parameter **ξ = 4/30000** auf einem
kompakten 4D-Torus T⁴/ℤ₃; die Grundrelation lautet **T̃·m = 1** — intrinsische Zeit und
Masse sind invers gekoppelt. Erst die Übersetzung in SI braucht einen Messwert als Anker.

**Autor:** Johann Pascher · ORCID 0009-0000-6518-4064

---

## Überblick

v1.5.3 bringt drei neue Dokumente (Dok. 399, 400, 401), sieben Einträge im
Korrekturregister (R165–R171) und zehn neue Lean-Module. Zwei Linien prägen den Stand:
Die Händigkeit der Fermionen ist jetzt über die Wirkung von ℤ₃ auf dem Träger festgelegt
und formal geprüft, und der Quantenrechner-Sektor ist durchgerechnet, korrigiert und um
eine ausführliche Darstellung des deterministischen Einzellaufs ergänzt. ξ und
T̃·m = 1 sind unverändert. Alle Lean-Beweise laufen in der GitHub-Action grün.

---

## Neue Dokumente

**Dok. 399 — Akkordräume als Orbifolds und der Orbifold T⁴/Z₃.** Die Musiktheorie
beschreibt Akkorde als Orbifolds. Dreiklänge modulo Transposition bilden einen
hexagonalen Torus mit drei Fixpunkten; zwei solche Tori ergeben äquivariant denselben
Orbifold wie T⁴/Z₃ aus D4, mit anderer Metrik [B]. Der übermäßige Dreiklang ist nur bei
durch 3 teilbarer Stufenzahl ein Fixpunkt; in reiner Stimmung fehlt die Diesis 128/125.
Das ist das hörbare Gegenstück zu Dok. 358: exakte ℤ₃-Symmetrie und reine Stimmung
schließen einander aus [B].

**Dok. 400 — Hyperladung aus Anomaliefreiheit.** Aus dem Darstellungsinhalt des Trägers,
der Freiheit von Eichanomalien und der Neutralität der Neutrinozustände folgt Y = −1 für
das Leptondublett und Y = −2 für das rechtshändige geladene Lepton [B]. Die vierte
Wicklungszahl ist n₄ = 3Y und trägt modulo 3 die Farbklasse; das Higgs-Dublett erhält
Y = +1 [B]. Damit ist die offene Brücke R146 geschlossen (R168).

**Dok. 401 — Deterministischer Einzellauf und Quantenrechnen.** Ausgehend von der
Messregel A = sgn(z − λ) aus Dok. 230 zeigt das Dokument, dass die Rechnung durch die
Gatter ohne Mittelwert auskommt und Algorithmen mit scharfem Ausgang ihre Antwort in einem
Lauf liefern; für Bernstein–Vazirani ist das in Lean bewiesen. Photonisch genügen dafür
n getrennte Interferometer. Lokal überlagerte Phasen erreichen höchstens S = 2,
gekoppelte 2√2. Die Kopplungsvorschrift (der erste Polübergang legt die gemeinsame
Konfiguration fest) ergibt exakt die Quantenstatistik für jede Zahl von Qubits [L]/[B];
einen eigenen Träger braucht die gemeinsame Konfiguration nicht, weil die Übersetzung
zwischen T⁴ und Hilbertraum bijektiv ist (Dok. 270) [B]. Gegenüber der probabilistischen
Deutung ändern sich die Vorhersagen nicht; die Born-Regel entspricht der Gleichverteilung
der Apparatlage. Fehlerkorrektur und Wiederholungen spart die Deutung allein nicht. Eine
natürliche Fehlerunterdrückung leistet das Einrasten in entartete Minima mit wachsender
Energiebarriere, wie es erst ein vierdimensionaler Träger bietet; auf T⁴/Z₃ gibt es vier
solche geschützten Sektoren [K]. Ob Qubits im Labor diese Energetik erben, ist offen [S].

## Korrekturregister R165–R171

R165 ergänzt die Einstufung der Higgs-Masse um den Higgs-Weg über ξ [K]. R166 bereinigt
die Brückenliste: Myon-Lebensdauer und fallende Leptonreste sind geschlossen, die
Gravitation ist präzisiert. R167 führt die Zahl 100 in K_frak = 1 − 100ξ (gleichbedeutend
mit dem Exponenten 36) als motivierte Setzung [SETZUNG]. R168 schließt die Hyperladung der
geladenen Leptonen mit Dok. 400 [B]. R169 und R170 betreffen die Chiralität: R169 gleicht
den Status in Dok. 345 und 354–357 an Dok. 349 an, R170 hält den neuen Satz F in Dok. 349
fest, nach dem ℤ₃ isoklin wirkt und auf genau einer Chiralität trivial ist; welche, legt
die Orientierung des Trägers fest [L]. R171 korrigiert den Quantenrechner-Sektor in
Dok. 147, 074 und A165: Die frühere T0-Hadamard war nicht umkehrbar und ist durch die
Bloch-Drehung ersetzt, die Auslese folgt der Regel von Dok. 230, und die Feldnormierung
von Dok. 074 ist für Bell-Tests unzulässig [L].

Dok. 147 trägt außerdem einen Vermerk zur behaupteten Dekohärenzunterdrückung: Die
ξ-Dämpfung ist ein Kontraktionskanal und fügt Rauschen hinzu, statt es zu unterdrücken;
der Mechanismus einer natürlichen Unterdrückung ist in Dok. 401 beschrieben.

## Neue Lean-Module

Das Hilfsmodul `Bruch.lean` führt exakte Bruchrechnung im Prüfkern. Darauf aufbauend
sichern `Dok338.lean`, `Dok317.lean`, `Dok158.lean`, `Dok348.lean` und `Dok346.lean` die
Kernidentität 43200 und ξ = 4/30000, die Wicklungszahlen der Leptonen, die Exponentenleiter
mit q = 2/3, die Spur-Bilinearform in GF(27) und die Arithmetik in ℤ₁₃ samt dem
Unmöglichkeitsbeweis von Dok. 347. `Z3Chiralitaet.lean`, `Chiralitaet3.lean` und
`Chiralitaet4.lean` prüfen die Wirkung von ℤ₃ auf Spinoren, die Hyperladungen des
16-zähligen Spinors und die Lesart von T⁴ (Gittererhaltung, Hodge-Daten, Anomalien).
`Quantenrechner.lean` rechnet den Quantenrechner-Sektor von Dok. 147, 175, 074 und 401
nach, einschließlich der Kopplungsvorschrift am Singulett. Was jedes Modul beweist und was
nicht, beschreibt `2/lean/README.md`.

## Buch „Quantenmechanik ist deterministisch"

Die Kapitel 8 und 9 sind an die korrigierte T0-Hadamard, die photonische Lesart mit n
Interferometern und die Kopplungsvorschrift angepasst; die Legende führt jetzt auch [L].

## Was sich nicht geändert hat

ξ und T̃·m = 1 sind unverändert. Die Korrekturen im Quantenrechner-Sektor betreffen
Darstellung und Auslese, keine Vorhersage aus ξ; die charakteristische ξ-Abweichung der
CHSH-Größe bleibt mit heutiger Hardware nicht auflösbar.
