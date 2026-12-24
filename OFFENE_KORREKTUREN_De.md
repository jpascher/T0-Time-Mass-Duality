# Offene Korrekturen am FFGFT-Korpus

Stand: 24. Dezember 2026, geprüft am Commit `1a4854a`. In diesem Commit ist R200 berücksichtigt.

**Wofür diese Liste da ist.** Beim Erstellen der Erklärvideos 14 bis 26 wurden die Quelldokumente nebeneinander gelesen. Dabei fielen Stellen auf, an denen zwei Dokumente Verschiedenes sagen oder ein Vergleichswert veraltet ist. An den Dokumenten selbst wurde nichts geändert. Die Liste ist so geschrieben, dass man ohne den damaligen Chat weiterarbeiten kann.

**Wie man sie benutzt.** Zeilennummern beziehen sich auf `2/Sources/ch/…_De_ch.tex` im genannten Commit und können sich verschieben. Die englischen Fassungen (`…_En_ch.tex`) sind jeweils mitzuziehen. Die Vorschläge sind Vorschläge; über den Inhalt entscheidet der Autor.

## Übersicht

| Nr. | Dokumente | Worum es geht | Art | Erledigt |
|---|---|---|---|---|
| 1 | 340 | Neue DESI-Grenze für die Neutrinosumme | Zahl aktualisieren | [ ] |
| 2 | 388, 419 | H₀ heute: 66,8 oder 68,0? | inhaltlich klären | [ ] |
| 3 | 346, 348 (356) | Leptonen und Quarks liegen in vertauschten Gruppen | inhaltlich klären | [ ] |
| 4 | 346, 348, 356, 411 | Drei Generationen: bewiesen, Lesart oder gesetzt? | Status angleichen | [ ] |
| 5 | 338, 384 | ξ: „folgt zwingend" oder gesetzt? | Wortlaut angleichen | [ ] |
| 6 | 306, 403 | Kleinste Zeit: „proven" oder eigene Voraussetzung? | Status angleichen | [ ] |
| 7 | 255, 247, 326 | Hat ein Bit eine Masse? | inhaltlich klären | [ ] |
| 8 | 255, 257 | Energie des Windungsquants | Vermerk nach vorn holen | [ ] |
| 9 | 247, 290, 326 | Woher kommt die Löschwärme? | Wortlaut angleichen | [ ] |
| 10 | 243 | „Landauer-Kosten" als reine Zahl | Bezeichnung ändern | [ ] |
| 11 | 346 | „Neutral und farbig ist verboten" | Begründung ergänzen | [ ] |
| 12 | 398 | Herleitung noch als offen geführt | mit R178 abgleichen | [ ] |

Am dringendsten sind 1 bis 3, weil sie Zahlen oder Zuordnungen betreffen.

## Die Punkte im Einzelnen

### 1. Dok. 340: neue DESI-Grenze für die Neutrinosumme

**Dort steht** (Z. 128–131): Die FFGFT-Summe 64,3 meV liege gerade an der DESI-Grenze von rund 64 meV; mit veränderlicher Dunkler Energie steige die Grenze auf rund 160 meV.

**Neuer Stand:** DESI DR2 (arXiv:2607.27410, Gl. 33 und Tab. III) gibt, jeweils bei 95 %:

| Annahme | Grenze |
|---|---|
| übliches Modell (ΛCDM), DESI + CMB | 59,2 meV |
| veränderliche Dunkle Energie, DESI + CMB | 166 meV |
| dasselbe mit Supernovae | 128 meV |

Der FFGFT-Wert liegt damit im üblichen Modell **über** der Grenze, nicht mehr an ihr. Mit veränderlicher Dunkler Energie, die auch Dok. 419 erwartet, bleibt er erlaubt. Der Hinweis auf die Modellabhängigkeit (R160) gilt weiter.

**Vorschlag:** Zahlen ersetzen und den Satz anpassen. Offen ist außerdem, welche Grenze mit dem Massenverlauf aus Dok. 419 selbst herauskäme; das ist nicht gerechnet.

**Dazu passend in Dok. 419** (Z. 151): Dort steht als Messung w₀ = −0,84 ± 0,06. Dieselbe neue Arbeit nennt mit DES-Supernovae w₀ = −0,821 ± 0,054 und wₐ = −0,65 ± 0,20. Die FFGFT-Werte sind −0,86 und −0,28.

### 2. Dok. 388 und 419: Welcher Hubble-Wert gilt heute?

**Dok. 388** (Z. 153, 239) bestimmt aus der heutigen Temperatur der Hintergrundstrahlung H₀ = 66,81 ± 0,06 km/s/Mpc und verlangt, dass eine genaue Messung diesen Wert findet.

**Dok. 419** (Z. 38, 150) ordnet 66,82 der Epoche mit H = c/R* zu, die erst in 0,48 Milliarden Jahren kommt. Für heute nennt es 67,96 ± 0,06.

Bei den angegebenen Unsicherheiten passen beide Aussagen nicht zugleich auf heute. Dok. 388 erwähnt Dok. 419 nicht, und im Register (R197) steht dazu nichts.

**Zu klären:** Gilt T⁴ = 16 H₀ mₑ³ mit den heutigen Werten oder nur in der Abschluss-Epoche? Im zweiten Fall ist die gute Übereinstimmung mit der heute gemessenen Temperatur neu zu begründen.

### 3. Dok. 346 und 348: Leptonen und Quarks vertauscht

| Gruppe | Dok. 346 (Z. 151–152) | Dok. 348 (Z. 49–50) |
|---|---|---|
| {7, 8, 11} mod 13 = {7, 11, 21} mod 26 (f₄) | geladene Leptonen | Quarks |
| {2, 5, 6} mod 13 = {5, 15, 19} mod 26 (f₃) | Quarks (up-artig) | geladene Leptonen, auch ν₃ |

Nachgerechnet: 5, 15, 19 ergeben modulo 13 die Zahlen 5, 2, 6. Und 7, 11, 21 ergeben 7, 11, 8. Es sind also dieselben Gruppen mit umgekehrter Zuordnung.

Dok. 356 folgt der Zuordnung aus Dok. 346. Dok. 348 erklärt zwar den Unterschied zwischen modulo 13 und modulo 26 (Z. 32–42), aber nicht die vertauschten Teilchen.

**Zu klären:** Welche Zuordnung gilt? R164 hält fest, dass nur die Aufteilung in die Schichten {f₁, f₂} und {f₃, f₄} unabhängig vom gewählten Erzeuger ist. Die Vertauschung innerhalb der Schicht {f₃, f₄} sollte trotzdem in beiden Dokumenten gleich gesetzt sein. Zu prüfen ist auch, ob die Kopplungsmatrix f₃ × f₄ in Dok. 348 davon abhängt.

### 4. Drei Generationen: welcher Status?

- **Dok. 348** (Z. 55 ff.) führt „Die drei Elemente entsprechen den drei Generationen" innerhalb eines Satzes mit [B].
- **Dok. 356** (Z. 41) übernimmt [B].
- **Dok. 346** (Z. 76–78) sagt, dass die Zuordnung zu Teilchen in Satz B und D nicht Gegenstand des Beweises ist.
- **Dok. 411 und R189:** Der Dreierzyklus ist bewiesen, die Gleichsetzung mit den Generationen ist gesetzt.

**Vorschlag:** überall wie R189 trennen: Zyklus [B], Zuordnung zu den Generationen [SETZUNG].

### 5. Dok. 338 und 384: Status von ξ

**Dok. 338** (Z. 180): „ξ ist keine freie Konstante — sie folgt zwingend aus den Galois-Gruppenordnungen und den Wicklungszahlen."

**Dok. 384** (Z. 155): ξ ist gesetzt.

Die Rechnung in Dok. 338 benutzt (12/5)² geteilt durch 43 200. Die Vorfaktoren hinter 12/5 sind selbst gesetzt (R138).

**Vorschlag für Dok. 338:** „Mit den gesetzten Vorfaktoren ergibt sich ξ = 4/30000 auch aus den Galois-Gruppenordnungen. Das ist eine Übereinstimmung innerhalb der Struktur, keine unabhängige Herleitung."

### 6. Dok. 306 und 403: die kleinste Zeit

**Dok. 306** führt die Grenze T₀ = ξ t_P unter „Beziffert (proven)" (Z. 318). An anderer Stelle (Z. 311) heißt die Skala dort selbst „von ξ gesetzt".

**Dok. 403** (Z. 983–984, neuer): Eine kleinste Zeit begrenzt die Energie nur, wenn sie eigens vorausgesetzt wird. Aus dem Torus allein folgt sie nicht.

**Vorschlag:** in Dok. 306 trennen: Der Zahlenwert ist gerechnet [K], die Existenz der Grenze ist gesetzt. Verweis auf Dok. 403.

### 7. Dok. 255 gegen 247 und 326: Hat ein Bit eine Masse?

- **Dok. 255** (Z. 226 ff., Abschnitt „Vopsons Masse-Information-Äquivalenz als Konsequenz") leitet eine Masse je Bit ab, k_B T ln 2 / c².
- **Dok. 247** (Z. 130 ff.): Durch Information entsteht keine Masse. Masse hat der Speicher selbst.
- **Dok. 326** (Z. 261, mit A272): Einem Informationsbit kann keine Energie zugeordnet werden, nur seinem Träger.

**Zu klären:** Dok. 247 und 326 passen zum Leitgedanken „Information und Träger". Dann wäre der Abschnitt in Dok. 255 als Lesart über den Träger umzuformulieren. Video 26 folgt Dok. 247 und 326.

### 8. Dok. 255 und 257: Energie des Windungsquants

**Dok. 255** (Z. 219): Die Topologie erzwinge ε₀ = k_B T ln 2, also eine von der Temperatur abhängige Energie.

**Dok. 257** (Z. 18–28): Das ist nur ein Spezialfall; allgemein gilt E = ħc/L.

Dok. 255 verweist erst am Ende (Z. 354 ff.) auf diese Präzisierung. Wer nur die Zusammenfassung liest, bekommt die alte Aussage.

**Vorschlag:** den Hinweis in die Zusammenfassung und an die Stelle bei Z. 219 setzen, „erzwingt" abschwächen.

### 9. Dok. 247, 290 und 326: Woher kommt die Löschwärme?

- **Dok. 247** (Z. 98–102) und **Dok. 290** (Z. 180) begründen sie mit der logischen Unumkehrbarkeit.
- **Dok. 326** (Z. 194 ff., mit A271) begründet sie mit den Phasenraumgebieten des thermischen Trägers, nicht mit der abstrakten Information.

Das muss kein Widerspruch sein, denn logisches Löschen drängt die Gebiete des Trägers zusammen.

**Vorschlag:** in Dok. 247 und 290 je einen Satz ergänzen: „Die Wärme entsteht am Träger; die logische Unumkehrbarkeit ist der Anlass, nicht die Quelle."

### 10. Dok. 243: „Landauer-Kosten pro Messung"

In der Tabelle (Z. 185) heißt ξ/(2π) ≈ 2·10⁻⁵ „Landauer-Kosten pro Messung". Das ist eine reine Zahl, Kosten nach Landauer sind eine Energie.

**Vorschlag:** umbenennen, zum Beispiel in „Auflösungsboden pro Messung", wie im Changelog zum QMB-Buch.

### 11. Dok. 346: „Neutral und farbig ist verboten"

Der Text (Z. 114–116) nennt das algebraisch erzwungen, begründet es aber mit dem Standardmodell. Dasselbe Dokument hält fest (Z. 77 und 180), dass die Farbzahl k mod 3 in keiner der vier Gruppen konstant ist. In {1, 3, 9} sind die Werte 1, 0, 0.

**Zu klären:** Worauf bezieht sich „farblos" für eine ganze Gruppe? Bis dahin wäre „Zuordnung nach dem Standardmodell" die vorsichtigere Formulierung.

### 12. Dok. 398: Stand vor R178

Die Zusammenfassung (Z. 30) nennt offen, ob die Eigenschaft „eine Mode, eine Quelle" aus der Struktur des Trägers folgt. R178 und Dok. 403, Abschnitt 8, führen sie als hergeleitet, unter der Setzung, dass die Masse durch Wicklungszahlen festliegt.

**Vorschlag:** Zusammenfassung angleichen oder Verweis ergänzen. Dok. 398 nennt R178 bisher nur an einer späteren Stelle (Z. 214).

## Bereits erledigt, nicht noch einmal anfassen

**Hyperladung, Dok. 347 und 356.** Beim ersten Lesen sah das nach einem Widerspruch aus. Es ist aber geklärt: Aus Dok. 347, Satz A, folgt sie nicht, sie folgt aus Dok. 400 (R146, R168). Dok. 356 sagt das ausdrücklich (Z. 26 und 35–38). Höchstens der Kernsatz in Z. 23–25, der Y noch unter „folgt algebraisch aus GF(27)*" aufzählt, könnte sprachlich angepasst werden.

## Worauf bei allen Korrekturen zu achten ist

- **Torus:** Er ist kein Körper im dreidimensionalen Raum, und die Zeit ist nicht die vierte Dimension. Die vier Kreise sind auf der Trägerebene gleichwertig; Raum und Zeit werden erst abgelesen (Dok. 270, 384).
- **Dunkle Materie:** heißt „Zyklusladung", englisch „cycle charge".
- **Ton:** Einschränkungen moderat formulieren, zum Beispiel „Lesart" oder „noch nicht vollständig".
- **Lesbarkeit:** erst sagen, worum es geht und wofür es gebraucht wird, dann die Formel.
- **Register:** Jede inhaltliche Änderung in Dok. 190 eintragen, dazu ein Eintrag am Ende von `001_FFGFT_Changelog_De.md`. Der letzte vergebene Eintrag beim Schreiben dieser Liste war R200.

## Stand der Videoreihe

| Teile | Deutsch | Englisch |
|---|---|---|
| 1–13 | fertig | fehlt; Bildvorlagen nicht mehr vorhanden, müssten neu gebaut werden |
| 14–26 | fertig | fertig |

Die Filme liegen in `C:\Users\johann\Videos\FFGFT-Videos`, die englischen im Unterordner `English`. Texte, Szenen und Programme für 14 bis 26 stehen in `FFGFT_Video_Werkzeug.zip` im selben Ordner; `teile/belege_NN.md` nennt für die Teile 17 bis 23, 25 und 26 die Quellen je Szene.

Wird Punkt 2, 3 oder 7 anders entschieden als in den Videos angenommen, sind die Teile 23, 25 und 26 kurz gegenzulesen.
