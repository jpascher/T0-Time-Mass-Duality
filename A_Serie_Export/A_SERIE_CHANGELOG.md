# CHANGELOG — FFGFT A-Serie

Alle wesentlichen Änderungen dieser Serie. Format: Datum · Dokument · Inhalt.

---

## 2027-01-02

- **A060** (De + En) Zeit: „langsamste Zeit“ am Horizont berichtigt. `τ₀` ist die **kürzeste**
  Zeit; langsamer geht nur eine Uhr am Horizont, von weit weg gesehen. Vermerk im Dokument.
- Gesamtbuch (De + En) neu gebaut.

## 2026-12-26

Alle 52 Dokumente (De + En) sind ganz gelesen, nachgerechnet und an den heutigen Stand des
Korpus angeglichen. PDFs und Gesamtbuch sind noch nicht neu gebaut.

- **Durchgehend:** Einheitenprüfung in jedem Dokument außer den Übersichten; Status `[SETZUNG]`
  heißt auch im Englischen so; De und En inhaltsgleich (A070 und A090 waren im Englischen gekürzt).
- **A015, A020:** Der Higgs-Mechanismus steht als ursprüngliche Begründung von ξ (1,30·10⁻⁴, Rest
  2,3 %); gesetzt ist nur der genaue Wert 4/30000.
- **A030, A150, A190:** Orbits nach Dok. 423: Neutrinos O₁, Down-Quarks O₂, Up-Quarks O₃, geladene
  Leptonen O₄; Quarkregel und Proton nach Dok. 422.
- **A075, A263:** Kopplung `g_T = √π·ξ·m/m_char`; die Lagrange-Dichte geht in den Einheiten auf.
- **A138:** neues Prüfskript `a138_g2.py`; Verhältnisse ohne Bezug auf eine Myon-Diskrepanz.
- **A145, A220:** K_frak = 74/75, C_conv = 7,778·10⁻³.
- **A160, A165, A284:** Stand von Dok. 401 (Einzellauf fest, Kopplung nichtlokal, kein Signal). Die
  Verzögerung ξd/c ist keine Vorhersage. Die IBM-Messungen vom 28. Mai 2026 sind aus den Rohdaten
  nachgerechnet; sie zeigen Verschränkung auf dem Chip, schließen aber allein keinen lokalen
  Mechanismus aus.
- **A192:** Vorzeichen im Feldstärketensor berichtigt. **A230, A250:** offene Punkte und
  Verweistabelle auf heutigem Stand.

## 2026-12-24

- **A265** (De + En) Rotverschiebung: neu gefasst. Ursache ist das Wachstum der
  Massen, `1+z = m_heute/m_damals`; Energieverlust am Photon und Wegverlängerung
  als alleinige Ursache sind ausgeschlossen (R199). `c/R*` steht mit Exponent 10
  statt `ξ^{41/4}` (R174), einziger SI-Anker ist `m_e`. Prüfskript
  `python/A_Serie_Skripte/a265_rotverschiebung.py` 10/10.
- **A283** (De + En): Rotverschiebung der Hintergrundstrahlung ebenso (R199).

## v1.5.1 — 2026-12-12

- **A130** Feinstruktur: α = 1 als Umdefinition der Ladung formuliert —
  `e_geo = √(4π)`, `α_geo = 1`; in Heaviside-Lorentz mit `e_hist ≈ 0,3028`
  bleibt α ≈ 1/137; `α_SI = (e_hist/e_geo)²` (Dok. 386). Vorher hieß es, in
  HL-Einheiten sei α = 1 „per Konstruktion“.
- **A267** Alpha = 1: Absatz mit e_geo/e_hist-Terminologie ergänzt.
- **A265** Rotverschiebung: Vermerk — `1+z = e^{ξx}` als globales
  Entfernungsgesetz ausgeschlossen (R153, Dok. 156), nur Kleinz-Näherung
  `z ≈ ξx`; Entfernungsgesetz aus der Trägerstruktur noch offen; statische
  Lesart und Achromatizität unberührt.
- **A283** Thermodynamik: Verweis auf R153 an beiden Stellen der Exponentialform.
- Einzel-PDFs und Gesamtbuch (Kindle, De/En) neu gebaut.

---

## v1.5 — 2026-10-02

### Neu: A125 φ-Skelett (De + En)

- **A125** φ-Skelett: von den Gewichten zu den Massenverhältnissen / The φ Skeleton:
  from the Weights to the Mass Ratios. Schließt die in A120 („Drittens“) offene
  Kante, soweit der Korpus sie heute schließt; nimmt Dok. 364, 367, 368, 369, 370 auf.
  - Warum das Ikosaeder: A₅ kleinste Gruppe mit nicht vertauschender Drei und Fünf;
    5 ∤ 1152 = |Aut(D₄)|, Drei als Gitter, Fünf als Phase, Begegnung in GF(81) [B]
  - Ein Matrixelement A = ⟨v₀|R₅v_e⟩ trägt Koide: 3|A| = √2, |A|² = 2/9 [B];
    m_τ/m_e auf 3·10⁻⁵ (0,6σ) [K]; exaktes Paar (√2, 2/9) für m_μ/m_e 442σ daneben, ausgeschlossen
  - φ-Skelett p₁/p₂ = φ⁸, p₀/p₂ = 2φ⁴, 3√p_j ∈ {√2, φ², φ⁻²} [B]
  - m_τ/m_e = (74 + 1/45)φ⁸ = 3477,469 gegen 3477,37 ± 0,18 (0,6σ) [K]; Faktoren 74, 1/45
    beobachtet [S]; 37 nicht aus dem Ikosaeder (GF(81) ⊄ GF(3¹⁸)) [B]
  - Zwei Lesarten (R121); kein φ-Weg für m_μ/m_e auf diesem Niveau (30φ⁴: −0,55 %);
    Abgrenzung zur widerlegten φ-Massenleiter
  - Prüfskript `python/A_Serie_Skripte/a125_phi_skelett.py` — 32/32 BESTANDEN

### Angepasst

- **A120** (De + En): Vermerke vom 2. Okt. 2026 — der Leak (7−3φ)/9 ist mit δ* nicht
  verträglich (≈ 3,5σ, R139), Kandidat statt Wert; Verweis auf A125 bei der offenen Kante
- **A010** Block-1-Liste, **A230** neuer Residuenpunkt (Faktoren des φ-Skeletts),
  **A250** Zuordnung A125 → 364, 367, 368, 369, 370 (jeweils De + En)
- Gesamtbuch De/En: Kapitel A125 nach A120; README auf 49 Dokumente
- **A075** (De + En): Vermerk vom 2. Okt. 2026 — „FFGFT enthält den SM-Lagrangian als Grenzfall“ ist nur für das Skalarfeld δm gezeigt; [K] → [S]
- **A142** (De + En): Vermerke vom 2. Okt. 2026 — modifizierte Schrödinger-Gleichung i𝒯∂ₜΨ + … = ĤΨ: mit dimensionsbehaftetem 𝒯 = 1/m inhomogen (i∂ₜΨ = mĤΨ), mit 𝒯/𝒯₀ = 1/Ω homogen, Standardform für Ω = 1; Amplitude ∝ Ω folgt der lokalen Energiedichte (keine Wahrscheinlichkeit), Phasenrate E·Ω ist der lokale Takt, also die gravitative Rotverschiebung — die Gravitation ist enthalten, ohne zusätzliches Feld und ohne Graviton (Rotverschiebung als Raumkrümmung, Massenänderung oder fraktale Wegverlängerung, A265), nichts über die ART hinaus; Status [B] bleibt. Zusatz a_e ≈ 2,34·10⁻¹⁰ (entsteht mit 1/(2π), also α = 1, und I = 1/12) und mit physikalischer Kopplung 1,7·10⁻¹² beide durch die Messung ausgeschlossen (Messung minus QED +3,4(1,6)·10⁻¹³ Rb bzw. −10,1(2,7)·10⁻¹³ Cs: 8,6σ bzw. 10σ). Das im Text genannte Prüfskript `python/A_Serie_Skripte/a142_gravitation_lagrange.py` fehlte und ist ergänzt — 16/16 BESTANDEN
- **A142** (De + En): Vermerk vom 6. Okt. 2026 — die konforme Kopplung g → Ω²g lässt das Maxwell-Feld unberührt (in 4D konform invariant): für Licht γ = −1, keine Ablenkung; sie liefert den Takt, die zeitliche Hälfte, die räumliche kommt aus der fraktalen Wegverlängerung (A265), erst beide zusammen geben γ = 1. Prüfskript `a142_gravitation_lagrange.py` erweitert — 18/18 BESTANDEN

---

## v1.4 — 2026-07-27

### Dokumentenzählung korrigiert: 47 → 48

- **A155 (Meson-Sektor)** war in der Blockstruktur des README nicht gelistet,
  obwohl PDF, Quelltexte (De + En) und Prüfskript (`a155_meson.py`) vorhanden
  und vollwertiger Teil von Block 1 sind. A155 ist jetzt in der Blockstruktur
  (nach A150) ergänzt; die kanonische Zählung steht auf **48 Dokumenten**
  (96 PDFs De + En, 48 Prüfskripte).
- Keine inhaltliche Änderung an den Dokumenten selbst — reine Korrektur einer
  Zählungs- und Listungslücke im README.

### Ausgeschlossen aus dem kanonischen Stand

- **A280 / A281 / A282** (Doppel-Nummerierung der Thermodynamik-Trilogie
  Landauer / Träger und Information / Rechenkugel) sind Altstände der unter
  A271 / A272 / A273 kanonisch geführten Trilogie. Sie besitzen keine eigenen
  Quelltexte (nur PDFs) und sind nicht Teil des kanonischen Objekts. Ebenso
  entfällt das verirrte `a282_rechenkugel.py` (Dublette von `a273_rechenkugel.py`).

### Release

- v1.4 wird als eigenständiges Zenodo-Release deponiert (eigene Versions-DOI
  unter der Konzept-DOI 10.5281/zenodo.20117635). Das eingefrorene Objekt umfasst
  die 48 kanonischen Dokumente A010–A273, README, CHANGELOG, WORKFLOW und die
  48 Prüfskripte.

---

## v1.3 — 2026-07-25

### Neu: A272 Träger und Information (De + En, je 12/11 S.)

- **A272** Träger und Information / Carrier and Information — Textkritik zu A271.
  Was Landauer 1961 beweist, ist eine untere Schranke für Träger-Operationen an
  einem thermischen Gleichgewichts-Ensemble, keine universelle Aussage über
  abstrakte Information. Satz 1 (Mehrfachrealisierung): einem Informationsbit kann
  keine Energie zugeordnet werden, nur seinem Träger. Satz 2: eine rein
  interpretative Löschung verkleinert den Träger-Zustandsraum nicht. Ausdrücklich
  als Zuständigkeitsbefund gefasst, nicht als Widerlegung. Landauers eigener
  Ensemble-Vorbehalt dokumentiert; Rezeptionsgeschichte (Lairez, Norton,
  Earman/Norton, Hemmo/Shenker); Sprachkritik der Digitaltechnik; Hypostasierung
  als Deutungsrahmen [S]. Rückkopplungsschranke Q_min = kT(ln2 − I) mit I
  dimensionslos in nat. Verbindliches Wörterbuch A271 ↔ A272 (Gebiet = Träger,
  Beschreibung = Information). Kein eigenes Prüfskript.

### Neu: A273 Die Rechenkugel (De + En, je 10/9 S.)

- **A273** Die Rechenkugel / The Reckoning Bead — Token-Rechnen (Abakus, Muscheln,
  Münzen) als Grenzfall, an dem Landauers Argument in zwei unabhängige Hälften
  zerfällt. Die Buchhaltung gilt exakt und trägerunabhängig (ΔS/k_B = N·ln2); die
  thermische Umrechnung ΔS → Q = T·ΔS gilt dort nicht (Kugelverschiebung
  5,1·10¹⁵ × Landauer, Positions-Bit 3,8·10⁻²³ der Eigenentropie, Barriere
  3,6·10¹⁵ k_B·T). Der Token-Rechner fällt unter Landauers eigenen
  Ensemble-Vorbehalt. Zwei Böden: thermisch k_B·T und quantengeometrisch ħc/L,
  maßgeblich ist der größere (Schnitt bei 7,6 µm bei 300 K; Qubit hf/k_B·T = 24).
  Sichtbarkeit der Struktur und Bindekraft der Zahl laufen gegenläufig.
  Markenvorrat als eigene Kostenkategorie [S]. Prüfskript a273_rechenkugel.py
  (Checks 1–14, alle BESTANDEN).

### Geändert

- **A271** überarbeitet: hinreichend für die Wärmeproduktion ist die
  Nicht-Bijektivität der Gebietsabbildung, nicht die logische Irreversibilität
  (Realisierungsannahme ausgewiesen, Bennett-Bezug ergänzt); numerische Angaben
  vereinheitlicht; Quellenapparat vervollständigt; Prüfskript-Verweis auf
  a271_landauer.py korrigiert.
- Neuer Schichtmarker **[Q] — Quelle: korpusexterne Primärquelle oder Messwert**.
  [K] (Kern, aus ξ hergeleitet) kommt in A271–A273 nicht vor, da diese Dokumente
  FFGFT-Berührung: keine deklarieren.
- Blockstruktur: Block 3 jetzt A260–A273; Serie auf 47 Dokumente.

---

## v1.2 — 2026-07-25

### Neu: A271 Landauer und die Phasenraum-Buchhaltung (De + En, je 18 S.)

- **A271** Landauer und die Phasenraum-Buchhaltung / Landauer and the Phase-Space Accounting —
  Fehlinterpretation als Fragestellung, Landauers Originaltext als Antwort;
  Kernsatz §1: „circuit connections", nicht Daten, bestimmen Thermodynamik;
  Energie gehört dem Hardware-Element (nicht dem Bit); Dynamik als Vehikel;
  Realisierungsabhängigkeit (Spin / DRAM / Magnetdomäne) mit Landauer-Beleg;
  Qubit-Untergrenze als offene Frage [H]; drei wörtliche Zitate aus
  Landauer 1961 mit §-Nachweis. Prüfskript a271_landauer.py (Checks 1–10).

### Korrekturen

- Doppelnummerierung behoben: A270 = Z₃-Sektor (Altstand), A271 = Landauer (neu)

---

## v1.0 — 2026-07-22

### Neu: Vollständige A-Serie (43 Dokumente)

**Block 0 — Grundlage**
- A010 Zweck, Aufbau, Lesart der A-Serie (KI-Abschnitt vorne; neuer Abschnitt: eigenständige Altbestand-Dokumente)
- A015 Ursprung von ξ: 5 Plausibilitätsgründe; kein Beweis möglich/nötig (R-Entscheid diese Session)
- A020 Die drei Setzungen
- A030 Kompakte Geometrie T⁴/Z₃
- A040 Fraktale Korrektur K_frak = 74/75
- A050 Rekursion und Nichtschließung
- A060 Zeit: kompakte Richtung, native Reziprozität T·E = 1 (ersetzt Heisenberg-Begründung, R50)
- A070 Hilbertraum-Brücke H = L²(T⁴)⊗ℂ³
- A075 Feldtheorie: Modefunktionen, Lagrangian, Brückenformel
- A080 Einheiten und Buchhaltung
- A085 Natürliche Einheiten: der fundamentale Grund
- A090 Projektionskette T⁴→T⁰: drei Operationen (Typ I/II/III)
- A095 Torus-Chiralität (umbenannt aus A268)

**Block 1 — Sektoren**
- A100 Leptonleiter: ξ-Formel, Verhältnisse korrekturfrei
- A105 Leiter-Grundeinheit N₀
- A110 Zirkulant und Koide: Q = 2/3, θ = 2/9
- A120 θ = 2/9: Ort, Status, Grenze
- A130 Feinstrukturkonstante α = ξ·E₀² (Higgs-EFT 2.3%-Abweichung erklärt)
- A135 Was auf Eins gesetzt werden kann, ist nicht grundlegend
- A138 Anomale magnetische Momente: g−2 Verhältnisse exakt
- A140 Gravitation: G als Brücke, QG-Problem nicht gestellt
- A142 Gravitationsdynamik: Zeitfeld-Lagrange
- A145 Gravitationskonstante G = ξ²/(4m_char)
- A150 Quarks und Neutrinos: Stand und Spekulationsanteil
- A160 Quantenmechanik auf T⁴: Bell als Topologie (CHSH-Vorfaktor ξ/(2π) geometrisch begründet)
- A165 Bell-Tests und Hardware: IBM Heron r2 Mai 2026
- A180 Information: Windungsquant Δw = 1
- A190 Standardmodell als dekompaktifizierte Projektion (3 Eichsektor-Argumente)
- A192 Eichsektor: Torus-Topologie und kovariante Ableitungen (neu diese Session)

**Block 2 — Methodik**
- A200 Ordnung ohne Rangordnung: vier Schichten
- A210 Falsifizierbarkeit: vier Prognosegrößen
- A220 Toleranzmaßstab: vier Genauigkeitsklassen
- A230 Offene Punkte: Residuen der Serie
- A240 Abgrenzung: Standardmodell, Relativität, externe Rahmen
- A250 Verweistabelle: A-Serie und Altbestand

**Block 3 — Erweiterungen**
- A260 Casimir-Effekt: Vakuumstruktur, Bestätigung 4/3
- A261 Skalenhierarchie: ξ → Massen → α → E₀
- A262 c-Konvention: E = mc² = E = m
- A263 Dirac-Gleichung vollständig: Clifford-Algebra, Spin, Massenelimination
- A264 Strukturelle Asymmetrien: Chiralität, Gravitation, Monopole
- A265 Rotverschiebung: statisch, achromatisch, ohne Expansion
- A266 Einheitenprüfung und SI-Rückrechnung
- A267 Stipulation α = 1: Ladungsumdefinition, 137-Leiter

### Korrekturen und Entscheide (diese Session)

| Ref | Dok | Inhalt |
|-----|-----|--------|
| R-Entscheid | A015 | ξ-Beweis nicht möglich/nötig; 5 Plausibilitätsgründe statt Forderung geometrischer Ableitung |
| R-Entscheid | A142 | Gravitationsquantisierung nicht gefordert; G intrinsisch aus ξ |
| R50 | A060 | T·E = 1 nativ; Heisenberg-Begründung ersetzt (Konklusion unverändert) |
| R54 | A060 | Kein N₀ als Grundeinheit; Moden sind kommensurable Vielfache von d₁ = 1/75 |
| R52 | A210 | L₀-Zahlenwert am Standard-Anker korrigiert; 5.39×10⁻³⁹ m als Übertragungsfehler verworfen |
| neu | A190 | Higgs-EFT 2.3%-Abweichung strukturell erklärt (SI-Werte schemaabhängig + K_frak in v nicht trennbar) |
| neu | A192 | Eichsektor: U(1) aus Flussquantisierung, SU(3) aus Verschlingungszahl (beide [B]) |
| neu | A095 | g_R = 0 auf [B] angehoben: Kern-Argument Torus-Projektor P₊ |
| neu | A160 | CHSH-Vorfaktor ξ/(2π) geometrisch begründet: Kreisumfang als Konversionsfaktor |

### Technisch

- 43 × De-PDF, 43 × En-PDF (je 3 LaTeX-Läufe, TOC korrekt)
- 45+ Prüfskripte in python/A_Serie_Skripte/
- Alle En-Wrapper-Titel auf Englisch
- KI-Abschnitt in A010 vorne (alle anderen am Ende)
- A268 → A095 umbenannt; Altdateien entfernt

---

## Vorgeschichte (Altbestand, nicht A-Serie)

| Version | Datum | Inhalt |
|---------|-------|--------|
| v1.2.3 | 2026-07 | Korpus-Restrukturierung; Skripte in DokNNN_Skripte/; README DE+EN |
| v1.2.2 | 2026-06 | Korrekturregister R54–R56; Dok 306 (native Zeit-Energie-Reziprozität) |
| v1.1.0 | 2026-05 | Hilbertraum-Brücke (Dok 230/231/232); Zenodo-Release 10.5281/zenodo.20117635 |
| v1.0.x | 2025–2026 | Aufbau des Altbestands (300+ Dokumente) |

---

*Verantwortung für Inhalt und Fehler liegt vollständig beim Autor.*
