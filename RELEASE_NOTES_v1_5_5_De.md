# Release Notes — v1.5.5 (28. Dezember 2026)

**DOI:** [DOI 10.5281/zenodo.25721710](https://doi.org/10.5281/zenodo.25721710) — ersetzt v1.5.4 ([DOI 10.5281/zenodo.25137925](https://doi.org/10.5281/zenodo.25137925))
Laufende Korrekturen: **[2/pdf/190_T0_Korrekturen_De.pdf](2/pdf/190_T0_Korrekturen_De.pdf)**
Änderungsprotokoll: **[001_FFGFT_Changelog_De.md](001_FFGFT_Changelog_De.md)**
Kurzfassung des Korpus: **[2/pdf/384_FFGFT_Kurzfassung_De.pdf](2/pdf/384_FFGFT_Kurzfassung_De.pdf)** (auch als [HTML](2/html/384_FFGFT_Kurzfassung_De.html))

**FFGFT — Fundamentale Fraktale Geometrische Feldtheorie** ist in erster Linie eine
verhältnisbasierte Theorie. In natürlichen Einheiten (ħ = c = ε₀ = 1) mit geometrisch
normierter Ladung e_geo = √(4π), also α_geo = 1, gibt es einen einzigen dimensionslosen
Parameter **ξ = 4/30000** auf einem kompakten 4D-Torus T⁴/ℤ₃; die Grundrelation lautet
**T̃·m = 1** — intrinsische Zeit und Masse sind invers gekoppelt. Erst die Übersetzung in
SI braucht einen Messwert als Anker.

**Autor:** Johann Pascher · ORCID 0009-0000-6518-4064

---

## Überblick

v1.5.5 bringt die Dokumente 404 bis 430, das neu gefasste Dok. 045, die Registereinträge
R179 bis R216 und den neunten Band der Gesamtserie. Schwerpunkte sind der kosmische
Verlauf der Massen, die Dunkle Materie als Zyklusladung, die Dreiheit des Trägers, das
Higgs-Feld, die starke Kraft und der Messvorgang. ξ und T̃·m = 1 sind unverändert.
Welche Aussage bewiesen, gerechnet, gesetzt oder offen ist, zeigen die Statusmarker.

## Weltall: Massenlauf, Zyklusladung und gemeinsame Wirkung (Dok. 404, 405, 408, 409, 414–420, 430)

In einem ruhenden, geschlossenen Raum wachsen die Massen. Behandelt das Gesetz Masse und
Zeit gleich, gehört zu Materie und Licht je ein Spiegelbild [SETZUNG]; Dunkle Energie ist
der Name für diese Glieder. Der Verlauf passt zu Hintergrundstrahlung, DESI und Supernovae
besser als das Λ-Modell, bei gleich vielen freien Zahlen [K]; schwache Linsen verkleinern
den Vorsprung (Dok. 419). Die Dunkle Materie ist die Erhaltungsgröße des Zeitzyklus, die
Zyklusladung [SETZUNG], kein Teilchen. Gerechnet sind damit die Gipfel der
Hintergrundstrahlung, Galaxien und der Bullet Cluster samt Gas [K]; das Gas kommt zu kalt
heraus, der Grund ist offen [S].

Dok. 430 fasst Gaußsches Gesetz, Zeitteil, Zyklusladung und Gravitationswellen in einer
Wirkung zusammen [B]. Als Mathematik ist es die von Einstein und Hilbert mit einem Feld
aus Betrag und Phase [E]. Dass dieselbe Menge den Verlauf treibt und Galaxien
zusammenhält, ist damit eine Folge. Die Spiegelbilder folgen aus ihr nicht, ihr Träger
ist offen; neun Kandidaten sind geprüft und ausgeschieden.

## Schwarze Löcher (Dok. 412, 413)

Die Bremsfunktion des Kollapses folgt aus der kleinsten Zeit T₀ = ξ·t_P [B], unter der
Setzung, dass die Rate nur über ihre Phase je Schritt zählt. Daraus ergeben sich eine
kleinste Masse mit Horizont und eine Lebensdauer. Schwarze Löcher aus der Frühzeit unter
2,5·10²⁰ kg wären heute verschwunden [K], ein einziger Fund würde das widerlegen.

## Dreiheit, Generationen und Neutrinos (Dok. 406, 407, 410, 411, 423)

Aus dem D₄-Gitter mit der ℤ₃-Wirkung folgt unter der Dreiheit genau su(3) [B]. Die neun
Fixpunkte tragen drei Kopien des Farbtripletts [B]; dass sie die drei Generationen sind,
ist gesetzt. Ein Massenoperator aus den Verschiebungen hat die Koide-Form [B]. Dok. 423
klärt, auf welchem Orbit die Neutrinos sitzen.

## Higgs-Feld (Dok. 424, 427, dazu 133, 354, 385)

Hat auch nur ein Quark oder geladenes Lepton eine Masse, so muss das Vakuum eine Richtung
auszeichnen; diese Richtung ist das Higgs-Feld [B], unter der Setzung über linke und rechte
Zustände. Dok. 385 führt den Higgs-Weg zu ξ in der vollen SI-Form: ξ_Higgs = 1,30·10⁻⁴, der
Rest zu 4/30000 beträgt rund 2,3 %.

## Starke Kraft (Dok. 421, 422, 425, 428, 429)

Die Massenlücke ist auf eine Ungleichung in einem einzigen Kasten zurückgeführt [B], für das
Gitterfeld [SETZUNG]. Ob sie erfüllt ist, bleibt offen; das Millennium-Problem ist damit
nicht gelöst. Dok. 422 leitet aus der Dreiheit Beziehungen für Quarks und Proton ab, Dok. 429
liest die Farbe als Phase: Drei Drittel ergeben einen geschlossenen Umlauf.

## Messung (Dok. 426)

|ψ|² kommt genau dann heraus, wenn jede innere Lage des Messgeräts gleich oft vorkommt [B].
Verschränkte Teilchen haben eigene Geräte und eine gemeinsame Tafel der Anteile. Warum jede
Lage gleich oft vorkommt, ist offen [S].

## Prüfung

Zu Dok. 408 bis 419 sind 149 Sätze in Lean 4 bewiesen, ohne offene Lücken und ohne eigene
Axiome [L]; weitere Module begleiten die Neulektüre des Korpus (R180–R186). Setzungen,
Simulationen und Vergleiche mit Messungen prüft Lean nicht, dafür gibt es die
Python-Skripte unter `2/python/`.

## Bücher und Webseiten

Teil 9 der Gesamtserie enthält Dok. 396 bis 430 (eBook, Paperback, Hardcover, De/En). Die
übrigen Bände, die Einzelbücher und das Gesamtbuch der A-Serie sind nachgeführt und neu
gesetzt, alle Einzeldokumente auf Umbruch und Sprache geprüft. Teil 6, Teil 8 und „Dunkle
Materie“ enthalten die letzten kleinen Änderungen aus Dok. 277, 384 und 404 noch nicht. Die
Webseiten und die Kurzfassung sind auf dem Stand R216.

## Was zurückgenommen oder berichtigt ist

- Das Kraftgesetz a = √(a_N² + a_N·a₀) ist als eigenes Naturgesetz durch die Bahn des
  Saturn ausgeschlossen [X] (Dok. 414).
- Die Friedmann-Gleichung aus einer frühen Fassung von Dok. 408 und 409 folgt im
  geschlossenen Raum nicht [X] (Dok. 415).
- Das feste Glied g im Massenlauf ist keine freie Anfangsbedingung (Dok. 430, R216).

## Was sich nicht geändert hat

ξ und T̃·m = 1 sind unverändert. H₀ ist nicht aus ξ hergeleitet (P20, P39).
