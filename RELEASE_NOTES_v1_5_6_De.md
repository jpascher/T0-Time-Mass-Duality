# Release Notes — v1.5.6 (31. Dezember 2026)

**DOI:** alle Versionen [DOI 10.5281/zenodo.17390357](https://doi.org/10.5281/zenodo.17390357) — ersetzt v1.5.5 ([DOI 10.5281/zenodo.25721710](https://doi.org/10.5281/zenodo.25721710))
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

v1.5.6 bringt die Dokumente 431 bis 435, größere Ergänzungen zur starken Kraft (Dok. 421, 422,
428, 429) und zur Mischung der Quarks (Dok. 412), Lean-Beweise zu fast allen Dokumenten seit 421
und die neu gebaute Gesamtserie. ξ und T̃·m = 1 sind unverändert. Welche Aussage bewiesen,
gerechnet, gesetzt oder offen ist, zeigen die Statusmarker.

## FFGFT pur: allein aus T̃·m = 1 (Dok. 431)

Ein Experiment neben dem Korpus, aufgebaut nur aus T̃·m = 1 und den Ziffern 0, +1, −1
[SETZUNG], ohne Messwerte als Eingang. Bei vier Takten bleiben von 75 Plätzen 74, und von außen
sehen im Allgemeinen 7500 = 1/ξ Punkte gleich aus [B]. Dass diese Zahlen dasselbe bedeuten wie im
Korpus, ist eine Lesart [S]; das Ziel war beim Zählen bekannt. Massenwerte entstehen innen
nicht [B].

## Der Teilchenzoo und seine leeren Plätze (Dok. 432, 434)

Mit vier Ziffern gibt es 23 geschlossene Runden in acht Sorten; vier stehen frei, vier sind nur
gebunden möglich, und jede kommt in drei Kopien vor [B]. Mit einer gesetzten Formel für die Ladung
[SETZUNG] passen drei Sorten zu Neutrinos, geladenen Leptonen und Quarks. Die Drittelladungen sind
damit keine Vorhersage; aus ihnen folgt aber, dass das Proton nicht zerfallen kann [B]. Von den
36 leeren Plätzen kann nur einer im Vakuum stehen [B].

## Das Feld des Torus und die Händigkeit (Dok. 433, dazu 424, 427)

Ein gemeinsames Feld auf dem inneren Torus [SETZUNG] gibt jeder Sorte in jeder der drei Wellen
genau einen Zustand ohne Masse [B]. Alle drei Generationen hätten dann dieselbe Händigkeit. Warum
links als Paar und rechts einzeln vorkommt, erklärt das Feld nicht. In Dok. 424 ist das
Higgs-Teilchen als eigene Schwingung des gemeinsamen Maßstabs der Eigenzeiten gelesen [S].

## Das Proton (Dok. 422, 435)

Zur Protonmasse führen jetzt zwei Wege: über die Regel mit den Leptonen 941,55 MeV [SETZUNG], [K]
und über die starke Kraft 964 ± 26 MeV [K]; gemessen sind 938,27 MeV. Baryonen sind je Quark
schwerer als Mesonen, weil sich drei Quarks zugleich bewegen; eine eigene Masse des Gluons braucht
es dafür nicht [K]. Das einfache Bild dreier umlaufender Wellen versagt beim Neutron, es bekommt
das falsche Vorzeichen [X].

Dok. 435 fragt, ob schwerere Verwandte des Protons Schwingungen seiner drei Stränge sind.
Einfaches Atmen läge bei 1270 MeV [B], [K]. Fünf Stränge liegen ohne freie Zahl bei 1376 MeV, der
gemessene Zustand N(1440) bei 1360 bis 1380 MeV [K]. Die Breiten sind damit nicht erklärt.

## Die Massenlücke (Dok. 421, 425, 428, 429)

Mit massiven Quarks ist eine Mindestmasse für Zustände wie Pion und Proton bewiesen [B], unter den
genannten Annahmen über das Gitter [SETZUNG]; sie liegt bei 1 bis 2 MeV, weit unter den gemessenen
Massen. Für reines Gluonfeld bleibt die Massenlücke unbewiesen, das Millennium-Problem ist nicht
gelöst. Der fehlende Satz ist jetzt genau benannt: Er sitzt fast ganz in einem einzigen Schritt
der Dreiheit, von 0,54 auf 0,93 fm [K]. Bei starker Kraft ist die Bedingung bis 6/g² = 1,50
bewiesen [B]. Neu ist der Vergleich mit dem Magneten: Das Farbfeld verhält sich wie in einem
umgedrehten Supraleiter, dessen Eindringtiefe nicht herauskommt [X].

## Quarks und Neutrinos: Mischung und CP-Phase (Dok. 340, 372, 411, 412, 423)

Behandelt etwas zwei der drei Wellen gleich, so folgt |V_ub| = 0,00373, gemessen 0,00376 ± 0,00009
[K]. Aus zwei versetzten Beiträgen [SETZUNG] folgt eine CP-Phase von 64,6°, gemessen 65,7° ± 1,5°
[K]. Beides träfe bei freier Wahl der Vorzeichen auch zufällig in 5 bis 8 % der Fälle so gut. Bei
den Neutrinos sind zwei Gesamtauswertungen verglichen, die sich beim Winkel θ₂₃ nicht einig sind.

## Prüfung

Rund 1060 neue Sätze sind in Lean 4 bewiesen, ohne offene Lücken und ohne eigene Axiome [L]. In
54 älteren Dokumenten und 29 der A-Serie steht jetzt [L] an jeder bewiesenen Stelle. Setzungen,
Simulationen und Vergleiche mit Messungen prüft Lean nicht, dafür gibt es die Python-Skripte unter
`2/python/`.

## Bücher

Teil 9 der Gesamtserie enthält jetzt Dok. 396 bis 435. In Teil 1 und 5 sind Dok. 045, 186 und 254
aufgenommen. Teil 1, 3, 5, 7, 8 und 9 sind auf dem Stand vom 31. Dezember (eBook, Paperback,
Hardcover, De/En).

## Was zurückgenommen oder berichtigt ist

- Dok. 340: Dass 11 = 13 − 2 bewegte Elemente zählt, stimmt nicht; an den Massen ändert das nichts.
- Dok. 011: Der Vorfaktor im Massenverhältnis von Elektron und Myon ist 5/12; die alte Herleitung
  verfehlte es um den Faktor 1,44.
- Dok. 421: E = pc gilt für ein einzelnes Gluon nur bei Abständen weit unter 0,3 fm.
- Dok. 426: Satz 7 gilt mit schärferen Grenzen, für A reichte der frühere Beweis nicht.

## Was sich nicht geändert hat

ξ und T̃·m = 1 sind unverändert. H₀ ist nicht aus ξ hergeleitet (P20, P39).
