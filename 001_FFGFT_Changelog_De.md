# FFGFT Changelog — laufend ab v1.3.4

**Grundlage:** Dok. 190 (Korrekturregister)  
**Archiv bis v1.3.3:** [`000_FFGFT_Changelog_De.md`](000_FFGFT_Changelog_De.md)

Neue Einträge werden am Dateiende angehängt.

---

## 15. September 2026 — v1.4.0: Quantenmechanik ist deterministisch (QMB-Buch)
### QMB — *Quantenmechanik ist deterministisch / Quantum Mechanics is Deterministic* (De 107 S. / En 105 S.)

Narrativ-Buch zur geometrischen Lesart der Quantenmechanik durch FFGFT.
4 Teile, 15 Kapitel, 3 Anhänge. DOI: https://doi.org/10.5281/zenodo.22739112

**Hauptergebnisse:**
- Deterministischer Einzeldurchlauf: Alle Quanten-Logikbausteine (Gatter, Deutsch, Grover,
  Bell, Periodenfindung) auf PC in einem einzigen deterministischen Lauf realisierbar **[K]**
- PC schneller als QC — Ausnahme: QFT in Superposition (theoretischer Vorteil O((log N)³)) **[K]**
- Bijektive Zustandsbrücke (z,r,θ)↔(α,β) vollständig verifiziert **[K]**
- Mathematik-Analogie für Instantanität: T̃·m=1 als lokale Zwangsbedingung, kein Signal **[K]**
- CHSH-Auflösungsboden Δ_CHSH = ξ/(2π) ≈ 2×10⁻⁵ pro Messung **[K/S]**

**Klarstellungen (keine Korrekturen an bestehenden Dokumenten):**
- Frühere 40×-Determinismus-Meldung zurückgezogen (Stichproben-Artefakt)
- CHSH-Auflösungsboden ≠ kumulative Formel Dok. 022/147 (nicht vergleichbar)
- Weyl-Obstruktion gilt nicht für Shors endliche Aufgabe
- IBM-Kingston-Test: Konsistenzprüfung, kein Nachweis

Prüfskripte: 10×`QMB_Skripte/pruef_*.py` — alle Assertions bestanden.
→ [DE](2/pdf/FFGFT_QM_Bell_QC_De.pdf) · [EN](2/pdf/FFGFT_QM_Bell_QC_En.pdf)

Register: kein Eintrag (neues Buch, keine Korrekturen zu bestehenden Dokumenten).

---

## 5. September 2026 — Dok. 006 Sprachkorrektur v (R112)

### Dok. 006 — v = 246 GeV präzisiert (De+En)

Zwei Stellen in Dok. 006 ergänzt (R112):

- Zeile „wobei v = 246 GeV der Higgs-Vakuumerwartungswert ist" →
  Zusatz: „(SM-Definition: v ≡ (√2·G_F)^(−1/2); kein unabhängiges Observable, Dok. 351/R112)"
- Zeile „Wir verwenden v = 246 GeV" →
  Zusatz: „(SM-Definition aus G_F, Dok. 351/R112)"

Keine Zahlenänderung. Dok. 231 und 344 waren bereits korrekt formuliert.


## 5. September 2026 — Dok. 351, R112, R113

### Dok. 351 — Modellabhängigkeit der PDG-Vergleichswerte (DE+EN, je ~8 S.)

Untersuchung wie die PDG-Vergleichswerte entstehen: Rohobservable, Theorieformeln,
irrationale Faktoren. Alle 21 Primärquellen am 5.9.2026 verifiziert.

**Hauptbefunde:**

- **mμ/mₑ** stammt allein aus der Myonium-HFS (LAMPF 1999, Liu et al.); Extraktion über
  ν_F ∝ α² — der Anker enthält α implizit. CODATA unterschätzt die Theorieunsicherheit
  laut Eides (2026) um Faktor 5–10 (271–515 Hz statt 51 Hz). Absolut: ±0,010 auf
  (mμ/mₑ)² = 42753 — das Residuum 447 bleibt 45 000σ.
- **α:** Rb (Morel 2020) und Cs (Parker 2018) widersprechen sich um >5σ;
  CODATA-Mittel 137,035 999 177 deckt keine der Messungen ab.
- **v = 246 GeV** wird nie gemessen: v ≡ (√2·G_F)^(−1/2) ist eine SM-Definition
  (Higgs-Mechanismus). Faktoren 192π³ und √2 in den Extraktionsformeln sind irrationale
  SM-Konventionen, nicht Messwerte.
- **G_F:** Δq = −0,44 % Theoriekorrektur; hadronische VP mit 4,7σ CMD-3-Spannung.
- **mτ:** zwei Methoden (Schwellenscan BESIII 1776,91; Pseudomasse Belle II 1777,09
  mit m_ντ = 0), PDG-Mittel 1776,93(9); FFGFT 1776,97 liegt 0,4σ — nicht entschieden.
- **Rest (mμ/mₑ)² = 446,9:** Exakte Rechnung zeigt 240 000σ der CODATA-Unsicherheit.
  Kein Messfehler erklärt ihn — er ist physikalisch (fraktal-rekursive Korrektur
  ~100ξ + Projektionsapproximation S¹_m→ℝ_t).
- **Fehlerakkumulation:** Schon bei mμ ergeben drei Rechenwege drei verschiedene Reste
  (+0,52 %, −0,15 %, +1,37 %). Buchführungsregel: jede Vorhersage nennt Anker, Schritte,
  Korrekturen, Extraktionsmethode.

Anhang: Tabelle aller betroffenen Ableitungsketten — kein Zahlenwert ändert sich.

### R112 [Q] — v = 246 GeV ist SM-Definition, keine Messung (5. Sept. 2026)

v ≡ (√2·G_F)^(−1/2) folgt aus dem SM-Higgs-Mechanismus. Gemessen ist nur τ_μ;
G_F wird daraus über τ_μ⁻¹ = G_F²mμ⁵/(192π³)·(1+Δq) mit Sirlin-Absorption
elektroschwacher Korrekturen extrahiert. Irrationale Faktoren 192π³ und √2 stammen
aus der SM-Formulierung.

**Sprachkorrektur korpusweit:** „v = 246 GeV (gemessen)" → „v = 246 GeV (SM-Definition aus G_F)"
Betrifft: Dok. 006, 319, R104.

**Neuer offener Punkt [S]:** τ_μ direkt aus FFGFT, ohne Umweg über G_F und v —
einziger konventionsfreier Test des schwachen Sektors.

### R113 [Q] — Anker mμ/mₑ QED-abhängig; Vergleichswerte nicht theoriefrei (5. Sept. 2026)

mμ/mₑ ist QED-abhängig (ν_F ∝ α²; Eides 2026: CODATA unterschätzt Theorieunsicherheit
5–10×). α hat keine eindeutigen Messwert unter 1 ppb (Rb/Cs 5σ-Spannung). mτ: zwei
Methoden, PDG-Mittel 1776,93(9), FFGFT 0,4σ. Exakte Rechnung: Rest (mμ/mₑ)² = 240 000σ
ist physikalisch. Sprachkorrektur: „modellunabhängig gemessen" → „modellärmster
verfügbarer Wert". Buchführungsregel für alle Vorhersagen.

Nächste freie Registernummer: R114.


## 1. September 2026 — Dok. 341, R105, Galois-Bündel v2

### Dok. 341 — GF(27) in GALG: algebraische Brücke FFGFT↔GALG (DE+EN)

Ergebnis des algebraischen Vergleichs mit Doug Matzkes GALG-Framework
(Austausch IPI, August 2026). Drei algebraisch bewiesene Sätze [B]:

**Satz A:** G(3) enthält keine GF(27)-Struktur weil 13 ∤ |GF(81)*| = 80.
Dougs „Attempted 6561 with 0 found" ist strukturell erzwungen, kein Suchfehler.

**Satz B:** In G(6) existieren Elemente der Ordnung 26 = |GF(27)*|.
Konstruktion via Begleitmatrix des irreduziblen Polynoms f(x)=x³+2x+1 über GF(3).
Konkretes 5-Blade-Element in GALG-Notation für direkte Verifikation angegeben.
Ordnung-26-Elemente treten bei ≥5 Blades auf (~18–37% der invertierbaren Elemente
mit ≥6 Blades).

**Satz C:** GF(27) bettet als Teilkörper in M_n(GF(9)) genau dann ein wenn 3|n.
G(3)→n=2 und G(6)→n=8 tragen daher kein GF(27) als Teilkörper.

**Vakuumstruktur:** GALG-Witt-Paar-Vakua unter ℤ₃ stimmen exakt mit der
FFGFT-Frobenius-Trennung (Dok. 339) überein: gerade Vakua [0,2,4] = ℤ₃-Fixpunkte,
ungerade [1,3,5] = ℤ₃-Dreier-Orbit; Bilaterale = Gluon-Sektorwechsler [B].

Prüfskripte:
- `pruef_341_gf27_in_galg.py` (6/6 [B] Assertionen)
- `pruef_341_vakuum_witt_z3.py` (7/7 [B] Assertionen)
- `pruef_342_vakuum_witt_z3.py` (7/7 [B] Assertionen, unabhängige Verifikation)

### R105 — Nachträgliche Marker-Zertifizierung (1. Sept. 2026)

Neun Dokumente vor dem Marker-System (A010) als Kettenglieder des Galois-Programms
nachträglich zertifiziert:

- **Dok. 006** Teilchenmassen, Wicklungszahlen r_i, p_i → **[K]**
- **Dok. 011** Feinstruktur α, E₀, Grundrelationen → **[K]**
- **Dok. 070** K_frak kürzt sich in Verhältnissen, Absolutwerte tragen Korrektur → **[B]**
- **Dok. 182** Maximale Universum-Skala aus ξ (Schwarzschild + Hubble) → **[K]**
- **Dok. 231** Hilbertraum-Erweiterung, L²-Struktur → **[B]**
- **Dok. 257** Informationseinheit, Bit-Energie-Skala → **[K]**
- **Dok. 285** FFGFT-HLV-Dimensionsbrücke → **[K]**
- **Dok. 306** Native Zeit-Energie-Reziprozität aus T̃·m=1 → **[K]**
- **Dok. 307** Zeit im Zustandsraum → **[K]**

Anlass: Prüfung der Ableitungskette für Galois-Kern (Dok. 336, 338, 339, 340, 341)
gemäß R103-Kettenschlussbedingung. Prüfskripte aus Mail-Anhängen an Doug Matzke
(28. Aug. 2026) ins Repo nachgepusht:
`Dok320_321_322_Skripte/pruef_324–329.py` und `Dok338_Skripte/pruef_330–332.py`.

### Galois-Bündel v2

Vollständig verifiziertes Bündel aller Galois-Dokumente und Prüfskripte:
- 21 PDFs (Galois-Kern + Abhängigkeitskette, En)
- 23 Prüfskripte — alle bestanden
- Bundle-SHA-256: `a946e9871ea5a38808b54b83dfcc8b250a1f75a1aba2d393cdcfef0219af0354`

---

## 27. August 2026 — Dok. 324 Korrektur · Register R97

### Dok. 324 — Vakuumoperator-Korrektur (De+En)

Nach Doug Matzkes Einwand (IPI-Mail 26. Aug. 2026) und numerischer Prüfung
durch `pruef_324_vakuum_involution.py` (22 Assertions):

Matzkes Vakuumoperator ist **R97 [B]:**

    V = N₁⁺N₂⁺N₃⁺N₁⁻N₂⁻N₃⁻ = −64 · (Pn1·Pn2·Pn3)

In ℤ₃ℂ-Arithmetik: −64 ≡ −1 (mod 3), also V² ≡ −V (Involution).

Dok. 324 hatte irrtümlich das Pp-Produkt Pp1·Pp2·Pp3 (komplementärer
Teilchen-Sektor, anderer Strahl: |⟨vac_V|vac_Pp⟩| = 0) als Matzkes V
behandelt. Korrekturen in De+En: Symboltabelle, Konstruktionsabschnitt,
Spektrumssektion, Vergleichstabelle, Gesamtstatus-Box.

Unverändert korrekt [B]: Trine-Theorem T_k³ = I · ξ kein Spektralwert.

---

## 26. August 2026 — v1.3.4: Dok. 328, 330, 332 · Register R93–R96

### Dok. 328 — Kopplungsregime, Resonanz und Synchronisation (DE+EN, je ~12 S.)

Nachrichtentechnische Dreiteilung (unterkritisch / kritisch / überkritisch,
relativ zu Systemdämpfungen) als strukturelles Ordnungsprinzip. Dieselbe
Struktur kehrt in Quantenoptik (strong coupling), Teilchenphysik (Mischung,
avoided crossing) und Synchronisationstheorie (Kuramoto-Schwelle, Arnold-Zungen)
wieder. Für FFGFT: natürliche Sprache für Teilchen als Resonanzzustände.

- **[B]** Wörterbuch Zweikreis ↔ 2×2-Mischung; Ausnahmepunkt g_EP = |γ₁−γ₂|/4
- **[B]** Dualität D²+V²=1 für alle reinen Zeiger; Messübergang κ = d/(2σ)
- **[K]** κ_mix(θ_W) ξ-abgeleitet über Komposition mit Dok. 323; Screening negativ
- **[B]** GST-Textur H₁₂=√(m₁m₂) symbolisch bewiesen (Dok.-041-Formeln)
- **[K]** K_eff = 2πξ ≈ 8,4×10⁻⁴; φ außerhalb aller Arnold-Zungen
- Vier Prüfpunkte in Dok. 041 identifiziert (Autorenentscheidung erforderlich)

**Neu:** Marker **[E]** eingeführt für etablierte externe Formalismen
(Zweikreis, Kuramoto) ohne Korpus-Freigabe als [K]/[B].  
Zehn Prüfskripte.

### Dok. 330 — Drei Operationen von T⁴ zum Beobachtraum (DE+EN, je ~14 S.)

Konsolidiert Typ-I/II/III-Klassifikation (Dok. 270); grenzt FFGFT von diskreten
Emergenzmodellen ab. HLV (Krüger, August 2026) als Fallstudie.

- **Typ I [B]:** S¹_m → ℝ_t via T̃·m=1; informationserhaltend (Pullback p*)
- **Typ II:** D3→D2→D1 geometrische Projektion; verlustbehaftet
- **Typ III [K]/[B]:** T⁴ ↔ H bijektiv, verlustfrei
- **T⁴ flach [K]:** K=0 punktweise via Metrik-Abstieg (R95)
- **D₄-Spezifitätstest [S]:** adversariell gegen angepasste Träger — offen

**R93 [B]:** S_BH(M_coll) = 2π nat = n_thresh(Matzke) in Bit  
**R94 [B]:** I_Sektor/I_thermisch = log₂3 für alle M  
**R95:** Vier Formulierungspräzisierungen nach externem Review (Krüger)

### Dok. 332 — Zwei Wege vom Diskreten zum Kontinuum (DE+EN, je ~16 S.)

Allgemeiner Vergleichsaufsatz (kein originärer FFGFT-Beweistext).
Referiert Krügers Preprint (Zenodo DOI 10.5281/zenodo.22105698).

**R96 [B]/[K]:** Per_{Rm}(ℝ_t) mit Pro-Periode-Norm ≅ L²(S¹_m) [B].

### Dok. 333 — K_frak, Ausrollen und die T̃·m-Dualität (DE+EN, je 5 S.)

**R98 [B]:** Zwei Ausroll-Bedeutungen + Rekursionsbindung

### Dok. 334 — Superposition ohne Zeit (DE+EN, 6/5 S.)

**R99 [B]/[K]:** Superposition ohne Zeit — Dok. 334

---

### R100 — ξ als Galois-Zahl [K] (28. August 2026)

**Kernidentität** (pruef_331):
$(r_\mu/r_e)^2/\xi = |\text{GF}(9)^*|^2\cdot5^2\cdot|\text{GF}(27)| = 43200$

### R101 — 1/α = 3700/27 aus Galois [K] (28. August 2026)

$1/\alpha = 3700/27 = 137{,}037$ (Abw. 7,6 ppm). Kein ξ, kein $v$, kein $m_e$.

### Dok. 339 — Frobenius-Trennung massiv/masselos in GF(27)* (DE+EN, 10 S.)

**R102 [B]:** Frobenius-Trennung massiv/masselos — Dok. 339

### Dok. 340 — Neutrino-Massenhierarchie aus GF(27)* (DE+EN, 9 S.)

**R103 [B]+[K]:** Neutrino-Massenhierarchie aus GF(27)* — Dok. 340

---

---

## 7. September 2026 — Dok. 190 Neufassung; Nachträge 006, 041, 309

### Dok. 190 — Reines Korrekturregister (Neufassung)

Das Korrekturregister wurde strukturell bereinigt. Die bisherige Fassung
(23. August 2026, Einträge R86–R114, K-041) ist als **Dok. 190-Archiv-2**
eingefroren (`190_T0_Korrekturen_Archiv2_De`). Das ältere Archiv-1 (bis R85)
bleibt unverändert.

**Neue Struktur Dok. 190:** Jeder Eintrag enthält genau zwei Informationen:
(1) die Korrektur/Präzisierung in Kurzform und (2) in welchem Dokument
die Korrektur bereits umgesetzt ist. Herleitungen, Prüfskript-Ergebnisse
und Statusmeldungen gehören in die Zieldokumente, nicht ins Register.

**Vollständige Einträge K1–K7, P1–P44, R41–R114, K-041-a/b/c** in der
Registertabelle mit 4 Spalten (Nr. / Betrifft / Gegenstand / Umgesetzt in).

**Neue Dateinamen:**
- `190_T0_Korrekturen_De_ch_NEU.tex` / `190_T0_Korrekturen_De_NEU.tex` — aktuelles Register
- `190_T0_Korrekturen_Archiv2_De_ch.tex` / `190_T0_Korrekturen_Archiv2_De.tex` — Archiv-2

### Nachträge in bestehende Dokumente (append-only, Originale unverändert)

**Dok. 006** — Nachträge R105 und R109:
- **R105** (Marker-Zertifizierung): Wicklungszahlen $r_i$, Exponenten $p_i$ und
  die Yukawa-Methode $m_i = r_i\xi^{p_i}v$ für geladene Leptonen und Quarks: **[K]**.
  Dok. 006 entstand vor Einführung des Marker-Systems.
- **R109** (Einschränkung): Neutrinoteil von Dok. 006 nicht tragfähig **[X]**.
  Die „direkte Methode" $E_i = 1/\xi_i$ ist keine Rechnung; Neutrinomassen
  folgen aus drei unverträglichen Vorschriften. R105-[K] gilt nur für $r_i$,
  $p_i$ und Yukawa — nicht für den Neutrinoteil. Maßgeblich für Neutrinos: Dok. 340.

**Dok. 041** — Nachträge K-041-a/b/c und R77:
- **K-041-a**: $\delta_\text{CKM} = \arcsin(2\sqrt{2}\cdot\sqrt{\xi}/3)$ ergibt
  0,011 rad; Tabellenwert 1,20 rad. Kandidat: $\arcsin(2\sqrt{2}/3) = 1,231$ rad
  (Faktor $\sqrt{\xi}$ vermutlich Satzfehler). Autorenkontrolle erforderlich.
- **K-041-b**: $\theta_{13} = \arcsin(\xi^{1/3})$ ergibt 2,93°; Tabellenwert 8,57°.
  Kandidat: Argument $1/300 = 25\xi$ ergibt 8,59°. Autorenkontrolle erforderlich.
- **K-041-c**: $|V_{us}|$-Formel ergibt 0,2124; Tabellenwert 0,22452 (Δ = 5,4 %).
  Mögliche Ursache: abweichende Massen oder $f_\text{Cab}$-Definition. Autorenkontrolle.
- **R77**: Frühe Kopplungskonstanten-Formeln in Dok. 041 als Vorstufen eingeordnet;
  maßgeblich sind Dok. 160, 318 und die Galois-Reihe (Dok. 336–348).

**Dok. 309** — Nachtrag R71:
- **R71** (Verschärfung Hubble-Spannung): Die Tabelleneintragung „strukturell absent"
  bedeutet nicht, dass FFGFT die Hubble-Spannung erklärt, sondern dass das Modell
  nur einen $H_0$-Wert kennt (den kalibrierten). FFGFT kann die Spannung weder
  reproduzieren noch auflösen — korrekte Einordnung: „nicht modellierbar",
  kein Erklärungsanspruch.

### PDFs neu erstellt

| Datei | Seiten | Anmerkung |
|---|---|---|
| `190_T0_Korrekturen_De.pdf` | 10 | Neues Register (ersetzt alte 21-S.-Fassung) |
| `190_T0_Korrekturen_Archiv2_De.pdf` | 21 | Archiv-2, eingefroren |
| `006_T0_Teilchenmassen_De.pdf` | 18 | Mit R105+R109-Nachtrag |
| `041_parameterherleitung_De.pdf` | 29 | Mit K-041+R77-Nachtrag |
| `309_Skalenanker_LCDM_FFGFT_De.pdf` | 9 | Mit R71-Nachtrag |

---

## 7. September 2026 — Nachträge R61, R91, P1, P17, P35

Weitere Nachträge in bestehende Dokumente (append-only, Originale unverändert).
Anlass: Korrekturen waren nur im Archiv deklariert, aber in keinem aktiven
Dokument des Korpus sichtbar.

**Dok. 174, 175 — R61: $\xi_\text{Higgs}$ zurückgezogen**
$\xi_\text{Higgs} \approx 1{,}038\times10^{-5}$ ist zurückgezogen.
Die Zwei-Räume-Doktrin ist Rationalisierung nach datengetriebener Auswahl,
keine unabhängige Begründung. Kanonisch gilt ausschließlich $\xi_0 = 4/30000$.

**Dok. 019, 201 — R91: $\lambda$ in $m_T = \lambda/\xi$ ist Basismasse**
Die Bezeichnung als „Higgs-Kopplungsparameter" ist irreführend: $\lambda$ muss
dimensional eine Masse sein; der Higgs-Quartic $\lambda_h$ ist dimensionslos
und RGE-abhängig. Korrekt: $m_T = M_\text{Basis}/\xi$, sektorabhängige Basismasse.

**Dok. 116, 158 — P1: Zwei Genauigkeitsangaben**
$\Delta Q < 0{,}00003\,\%$ (interne Rechnung) und $0{,}001\,\%$ (externe Darstellung
mit Messgenauigkeit der Eingangsmassen) beschreiben verschiedene Kontexte —
beide korrekt.

**Dok. 028 — P17: DE/DM-Relation zirkulär**
Die Relation ergibt für jeden Wert von $\xi$ das Verhältnis $2{,}5$ — algebraische
Identität, keine Vorhersage. MOND: $\xi^{1/4}$ hergeleitet, Konstante $K_M$ frei.
CMB-Relationen unberührt. Dokument für DE/DM-Teil vorgemerkt.

**Dok. 182, 250 — P35: $\xi^N$-Trivialität**
Ausdrücke „$X = \xi^N$" sind für sich allein aussagelos. Nicht-trivial ist
nur, was geometrisch vorwärts hergeleitet ist. Exponenten ohne Vorwärtsableitung
sind als **[S]** einzustufen, nicht als **[K]**.

---

## 7. September 2026 — Dok. 353: Koide-Amplitude $d/c = \sqrt{2}$ [B]

### Dok. 353 — Koide-Amplitude aus $T^4/Z_3$-Geometrie (De, 5 S.)

Die offene Brücke $d/c = \sqrt{2}$ aus Dok.~352 §8 und dem Register Dok.~190
ist auf Status **[B]** gehoben.

**Herleitung:** Die $Z_3$-Gleichverteilungsbedingung der $T^4/Z_3$-Geometrie
erzwingt, dass jedes Element eines Orbits an genau zwei von drei Elementen
des anderen Orbits koppelt. Die $\ell^2$-Normierung dieser Kopplung auf Eins
ergibt das Gewicht $1/\sqrt{2}$ pro Verbindung. Im $Z_3$-Zirkulant-Massenoperator
erscheint dieses Gewicht als $d/c = \sqrt{2}$.

**Verbindung:** Die Galois-Kopplungsmatrix $M^{(13)}$ aus Dok.~348 Satz~C
(Spur-Bilinearform GF$(27)^*$) hat normierte Einträge
$|M^{(13)}_{ij}|_{\rm norm} = 1/\sqrt{2}$ — dieselbe algebraische Aussage
in der Galois-Sprache **[B]**.

**Numerisch:** PDG erfüllt $d/c = \sqrt{2}$ auf $0{,}10\cdot\xi$; bare
FFGFT-Massen weichen um $+17\cdot\xi$ ab, vollständig erklärt durch
die $\varepsilon_i$-Korrekturen (Dok.~352 §9, $101\,\%$) **[K]**.

**Prüfskript:** `python/Dok353_Skripte/pruef_353_koide_amplitude.py`
(8/8 Assertions).

**Register 190:** Eintrag zu $d/c = \sqrt{2}$ von [S] auf [B] gehoben,
Verweis auf Dok.~353 eingetragen.

**Offen bleibt:** Dynamische Ableitung der fallenden $\varepsilon_i$-Struktur
(R113-Brücke) **[S]**.

---

## 7. September 2026 — Dok. 354, 355, 356, 357: Higgs/SSB und SM-Übersichtsblätter

### Dok. 354 — Higgs-Mechanismus und Zeit-Masse-Dualität (De/En, 9/8 S.)

Zusammenfassung: drei offene Punkte aus früheren Dokumenten werden
als **[K]** bzw. **[B]** geschlossen.

**[S1] Kopplungskonstanten $g_s$, $g_w$, $e$ aus $\xi$** → **[K]**:
$\alpha_s(m_\tau) = 3\cdot\xi^{1/4} = 0{,}3224$;
$\sin^2\theta_W(M_Z) = 0{,}2308$ (RGE, Dok.~323);
$\alpha_\text{EM} = \xi\cdot(E_0/\text{MeV})^2$ (Dok.~011, A130).

**[S2] SSB $SU(2)_L\times U(1)_Y\to U(1)_\text{EM}$** → **[B]** (Dok.~355):
drei Galois-Bausteine algebraisch erzwungen.

**[S3] CKM/PMNS-Winkel vollständig** bleibt **[S]**: Struktur belegt
(Dok.~348 Sätze B,C), Zahlenwerte offen.

**Neu in 354:** Verweis auf Dok.~356 (SM-Teilchendiagramm) und
Dok.~357 (Belegstatus) für den vollständigen Quantenzahl-Überblick.

**Register 190:** R116 (Dok.~356/357) eingetragen.

---

### Dok. 355 — SSB $SU(2)_L\times U(1)_Y\to U(1)_\text{EM}$ aus $T^4/Z_3$ (De/En, 6 S.)

Drei algebraisch belegte Bausteine schließen die SSB-Ableitung:

1. $\tilde{T}\cdot m=1$ erzwingt $\langle\Phi\rangle\neq 0$ **[B]**
2. $Z_3$-Galois-Struktur erzwingt $Q_\text{vak}=0$: QR $\iff$ elektrisch neutral (Dok.~346 Satz A) **[B]**
3. $Q=0$-Vakuum lässt $U(1)_\text{EM}$ überleben: Gell-Mann-Nishijima (Dok.~347 Satz C) **[B]**

**Prüfskript:** `python/Dok355_Skripte/pruef_355_ssb.py`.

**Offen bleibt [S]:** CKM/PMNS-Winkelwerte (Dok.~348 Satz D);
Kandidat GF$(3^6)$ = GF$(729)$, $728=8\times7\times13$ (R115).

---

### Dok. 356 — SM-Teilchendiagramm aus GF$(27)^*$ (Querformat A4, De/En)

Übersichtsblatt: alle 12 SM-Fermionen als konzentrische Ringdiagramme,
geordnet nach 3 Generationen und 4 Sektoren (Neutrinos, gel. Leptonen,
Up-Quarks, Down-Quarks).

**Ringstruktur von innen nach außen** (physikalisch motiviert):
weißer Innenkreis (Symbol, $Q$, $Y$);
Farbring $r/g/b$ nur Quarks (Confinement — Gluonen schließen Farbe ein) **[B]**;
Mittelring Chiralität (violett = $S_d$ = linkshändig, orange = $S_u$ = rechtshändig) **[B]**;
Außenring Galois-Orbit-Farbe (4 Orbits) **[B]**;
rot gestrichelt = SU$(2)_L$-Dublett;
schwarz gestrichelt = Generation 3.

**Erzeugung:** Python/ReportLab (`python/356_SM_Teilchen_GF27_De.py`,
`python/356_SM_Teilchen_GF27_En.py`).

---

### Dok. 357 — Belegstatus der SM-Quantenzahlen aus GF$(27)^*$ (Querformat A4, De/En)

Belegtabelle zu Dok.~356: alle 12 Quantenzahlen mit Status **[B]**/**[K]**/**[S]**/**[X]**
und Quellenangabe. Koide-Amplitude $d/c=\sqrt{2}$ als **[B]** eingetragen
(7.~September 2026, vormals **[S]**, Dok.~353).

**Offen [S]:** Generations-Zuordnung (Reihenfolge); CKM/PMNS-Winkel vollständig.

**Experimentell [X]:** Higgs-Boson $H^0$ (Mechanismus in FFGFT durch $\tilde{T}\cdot m=1$
ersetzt, Dok.~019).

---

## 8. September 2026 — Dok. 358: Harmonik und algebraische Struktur

### Dok. 358 — Harmonik und algebraische Struktur: warum dieselbe Mathematik (De 7 S./En 6 S.)

Brücken- und Synthesedokument zu Dok. 060, 159, 328, 333, 336, 341, 342, 343.
Keine Wiederholungen — nur Zitate und vier neue Ergebnisse.

**Satz A [B]:** Im endlichen Körper schließt jeder Umlauf exakt; ein Komma ist
strukturell unmöglich. Das pythagoreische Komma und $K_\text{frak}$ sind nicht
Eigenschaften der Galois-Struktur, sondern des Übergangs ins Kontinuum.
Liefert den algebraischen Grund für Dok. 333 (K_frak erst beim SI-Übergang sichtbar).

**Folgerung A' [K]:** Komma $\cdot K_\text{frak} \approx 1$ (Dok. 060) sind
zwei Messungen desselben Einbettungsfehlers, keine unabhängige Koinzidenz.

**Satz B [B]:** Alle neun Yukawa-Koeffizienten (Dok. 006) haben Primfaktoren
ausschließlich in $\{2,3,5,7,11,13\}$. Die zwei Ausnahmen der 5-Limit-Lesart
von Dok. 060 (Strange: 13, Top: 7) sind in der Galois-Lesart keine Ausnahmen —
sie tragen genau die harmonischen Primen der Tiefen $k=3$ und $k=6$ (Dok. 343 E).
Die Primzahl 11 ($k=5$) tritt in keinem Koeffizienten auf.
Falsifizierbare Konsequenz: jeder künftig hergeleitete Koeffizient muss im Raster liegen.

**Beobachtung C [S]:** Drei Größen der Ordnung 12 aus drei verschiedenen Mechanismen
(Tonnetz-Quotient $|\mathbb{Z}^2/\langle(4,-1),(0,-3)\rangle|=12$;
$|(\mathbb{Z}/13)^*|=12$; Farey-$Q_c \approx 11$–$12{,}5$) — ausdrücklich nur Beobachtung.

**Satz D [B]:** Die Warum-Antwort: $\tilde{T}\cdot m=1$ macht Massenverhältnisse
zu Periodenverhältnissen (Charakteren zyklischer Gruppen); die $Z_3$-Reduktion
bildet das Wicklungsgitter auf GF$(3^k)$ ab. Harmonik und Galois-Klassifikation
sind zwei Darstellungen desselben Objekts — des Charakterspektrums von $T^4/Z_3$.

**Prüfskript:** `2/python/Dok358_Skripte/pruef_358_harmonik_algebra.py` — 22/22.

**Register:** R117 eingetragen.

---

## 8. September 2026 — Dok. 359: KI-basierte Mustererkennung und algebraische Grenzen

### Dok. 359 — KI-basierte Mustererkennung und algebraische Grenzen der Frequenzanalyse (De 8 S./En 8 S.)

Anwendungsdokument: verbindet Dok. 328, 342, 343, 358 mit aktueller KI-Literatur.
Keine Wiederholungen — nur Zitate und neue Anwendungsresultate.

**Satz A [B]:** HRV-Bandgrenzen VLF/LF/HF (Task Force 1996) haben Primfaktoren nur
in $\{2,3,5\}$ — algebraisch erzwungen, nicht empirisch gewählt.
Aktuelle KI-Modelle lernen sie als freie Parameter (Verschwendung).

**Satz B [B/L]:** Auflösungsgrenze $100\xi\approx1{,}33\,\%$ erscheint empirisch in
KI-HRV-Analysen (Gupta et al. 2024, Villanueva et al. 2026) als Overfitting-Schwelle.
Praktische Folgerung: optimale Frequenzauflösung $\Delta f/f \geq 1{,}3\,\%$.

**Satz C [B/S]:** G-equivariante Netze für kontinuierliche Gruppen (E(3), SO(3)) sind
etabliert und reduzieren Parameter nachweislich. Für GF$(3^k)$ fehlt diese Architektur
vollständig — identifizierte Lücke in der Literatur.

**Satz D [B]:** Das Zulässigkeitskriterium aus Dok. 358 (Primfaktoren $\leq13$) ist nicht
PAC-lernbar aus endlichen Daten (Gold 1967). 100 Trainingsbeispiele decken $<7\,\%$
des Rasters ab. Hard constraint statt Regularisierung erforderlich.

**Architekturskizze [S]:** Galois-informiertes Netz mit Galois-Projektion als
Eingangsschicht, $(Z/13)^*$-equivarianten Mittelschichten (12 statt 144 Parameter),
$100\xi$-Auflösungsfilter, und Arnold-Zungenbreite als Stabilitätsbewertung.

**Neuer HRV-Biomarker [S]:** Orbit-Typ des dominanten Frequenzverhältnisses als
algebraischer Biomarker (Galois-Schicht $k=3,4,5,6$) — kein Äquivalent in Literatur.

**Literatur:** Raissi et al. 2024, Finzi 2022 (NYU), Gupta et al. 2024, Villanueva et al. 2026,
Task Force 1996, Gold 1967, ICLR Blog 2023, Lowet et al. 2022.

**Prüfskript:** `2/python/Dok359_Skripte/pruef_359_ki_grenzen.py` — 14/14.

**Register:** R118 eingetragen.

---

## 8. September 2026 — Dok. 360: Galois-HRV-Vorverarbeitungsfilter und Orbit-Experiment

### Dok. 360 — Galois-informierte HRV-Analyse: Implementierung und Experiment

Zwei Python-Module als direkte Anwendung von Dok. 358/359:

**galois_hrv_preprocess.py** — vollständiges Preprocessing-Modul:
- Galois-Raster (901 Verhältnisse bis 60/60, Primfaktoren ⊆ {2,3,5,7,11,13})
- Auflösungsfilter Δf/f ≥ 1,33% (aus $100\xi$, Dok. 343)
- HRV-Bandgrenzen als algebraische Konstanten (5-Limit, Dok. 359 Satz A)
- Galois-Projektion LF/HF → nächstes p/q im Raster
- Orbit-Typ-Klassifikation (k=1..6)
- Arnold-Zungenbreite als Stabilitätsbewertung (Dok. 328)
- Vollständige Pipeline inkl. Welch-Spektrum und Resampling

**orbit_experiment_synthetic.py** — Experiment mit synthetischen Daten
nach Task Force 1996 / Shaffer 2017:

**Schlüsselbefunde [S/K]:**
1. Galois-Stabilität (Arnold-Zungenbreite) trennt VES-schwere Rhythmen (LF/HF~5,5)
   von Normal-Ruhe (LF/HF~1,5) hochsignifikant ($p<0{,}001$)
2. Orbit-$k$ allein ist kein guter Diskriminator — Stabilität ist die stärkere Metrik
3. Physiologischer Normalbereich LF/HF < 4 liegt gut im Galois-Raster $k=1$..4
4. Schwere Arrhythmien (LF/HF >> 4) zeigen Bedarf nach GF(729), $k=6$ (R115-Kandidat)
5. PhysioNet MIT-BIH erfordert Registrierung — Validierung mit realen Daten offen

**Nächster Schritt [S]:** Validierung mit registriertem PhysioNet-Zugang.

**Register:** R119 eingetragen.

---

## 19. September 2026 — Dok. 366: Felder in der FFGFT: Energie, Fluss und Geometrie

### Dok. 366 — Felder in der FFGFT: Energie, Fluss und Geometrie (De, 9 Seiten)

Anlass: Goubau-Leitungsexperiment (Einzel-Draht-Energieübertragung) als Ausgangspunkt
für die FFGFT-Feldstruktur.

**Inhalt:**

**§1 Ausgangspunkt.** Strom braucht Rückpfad — konventionelles Bild. Das Goubau-Experiment
(G.~Goubau, 1950) widerlegt es auf der Feldebene: Energie fließt im Feld um den Draht,
nicht im Draht selbst. [Q/E]

**§2 Poynting-Vektor als primäre Beschreibung.** $\mathbf{S}=\mathbf{E}\times\mathbf{H}$;
über den Leitungsquerschnitt integriert ergibt sich exakt $P=V\cdot I$ (kein
Näherungsargument, Konsequenz der Maxwell-Gleichungen). [E]

**§3 Goubau-Leitung: Felder ohne Rückleiter.** Feldkonfiguration, Dielektrikum als
Brechungsmedium (hält Feldlinien am Draht), Kegelübergang als Impedanzanpassung
(50~Ω → ~300~Ω). Historische Verlustangabe: 6~dB/Meile → ~25~% Leistung.
$I^2R$-Verluste zeigen: Strom fließt im Draht; beide Bilder beschreiben dieselbe
Physik. [E/Q]

**§4 FFGFT-Einheiten.** Mit $c=\hbar=\alpha=1$ (Dok.~011, 365 Schicht~2):
$I=m$, $V=E$, $P=E\cdot m$ — exakt aus $\tilde{T}\cdot m=1$.
Maxwell-Gleichungen ohne Vorfaktoren. [K]

**§5 Feldlinien auf $T^4/\mathbb{Z}_3$.** Wicklungszahlen $(n_\theta,n_\varphi)$
als topologische Invarianten; klassifizieren Moden und bestimmen Massenskalen
über $\tilde{T}\cdot m=1$. Feldlinien-Umschnappen in der G-line als makroskopisches
Beispiel für lokale Energiefluss-Optimierung. [B/S]

**§6 Dualitätstabelle.** Feld-Sicht (Poynting) und Strom-Sicht (Ohm) sind
reziproke Projektionen — Analogon zur Zeit-Masse-Dualität. Reaktive Leistung
entspricht nicht-propagierenden Fourier-Moden unterhalb der Spektrallücke. [S]

**§7 Exakte Identität.** Poynting-Satz hergeleitet; in FFGFT-Einheiten:
$P=E\cdot m$ strukturell aus Grundformel. [K]

**Prüfskript:** `2/python/Dok366_Skripte/pruef_366_felder_ffgft.py` — 14/14.

**Register:** kein Eintrag (neues Dokument, keine Korrektur älterer Dokumente).

---

## 18. September 2026 — Populärwissenschaftliches Buch: Dunkle Materie — eine Illusion

### Buch De/En — Dunkle Materie — eine Illusion / Dark Matter — an Illusion (6×9 in, ~20/18 Seiten)

Populärwissenschaftliches Kindle/Taschenbuch-Format (6×9 in), 10 Kapitel De / En.
Dateien: `2/Sources/wr_narrativ/FFGFT_Dunkle_Materie_De/En.tex`,
PDFs unter `2/Sources/wr_narrativ/pdf/`.

**Kapitelstruktur (De):**
1. Das Rätsel der flachen Kurven (Vera Rubin, Rotationskurven)
2. Was Newton wirklich sagt — und wo er aufhört
3. Die Grundrelation: Zeit und Masse als Kehrwerte ($\tilde{T}\cdot m=1$)
4. Die Übergangsskala $a_0$ — eine Grenze aus erster Ableitung
5. Der Test: DDO 154 und die Milchstraße
6. Der Bullet Cluster — das scheinbar stärkste Argument
7. Dunkle Energie — ein Konstrukt der falschen Lesart
8. Was die Daten wirklich entscheiden können
9. Eine ehrliche Bilanz
10. Was weitergeht

**Kernposition:** Rotationskurven folgen aus $\tilde{T}\cdot m=1$ im Trägheitsregime
($a \ll a_0$) ohne dunkle Materie als Substanz; $a_0$ ist keine freie
Anpassungsgröße sondern folgt aus der FFGFT-Grundstruktur. Bullet Cluster
und Gravitationslinsen werden als Argumente für dunkle Materie kritisch
eingeordnet — kein schließender Beweis.

**Register:** kein Eintrag (neues Dokument, keine Korrektur älterer Dokumente).

---

## 19. September 2026 — Dok. 367: Warum θ = p₀ = 2/9

### Dok. 367 — Wahrscheinlichkeit und Phase als zwei Lesarten eines Quotienten (De/En, je 7 Seiten)

Schließt die in Dok. 293 offen gelassene Frage, *warum* der Koide-Winkel θ = 2/9
(Dok. 292) und die ikosaedrische Übergangswahrscheinlichkeit p₀ = |⟨v₀|R₅ vₑ⟩|² = 2/9
(Dok. 293) auf dieselbe rationale Zahl treffen.

**Kernaussage [B]/[K]:** Beide Größen sind derselbe Quotient
2/3² = (Anzahl nicht-trivialer ℤ₃-Moden) / (ℤ₃-Ordnung)².
p₀ liest ihn als Wahrscheinlichkeit (Betragsquadrat der normierten Amplitude
|⟨v₀|R₅ vₑ⟩| = √2/3), θ als Phase (Anteil des Operatorraums ℂ³⊗ℂ³ mit 3² = 9
Einträgen). Der Zusammenhang ist θ = |A|² = p₀ — nicht θ = |A| und nicht
θ = arg A — d. h. die Struktur der Born-Regel [E]. Damit ist der Konvergenzbefund
aus Dok. 293 erklärt: die Zahl gehört der ℤ₃-Struktur, nicht der Darstellung.

**Offen [S]:** der Mechanismus, der die Umverteilungsgewichte
(2/9, (5−3φ)/9, (2+3φ)/9) an die konkreten Massenverhältnisse m_μ/m_e, m_τ/m_e
bindet — bleibt die offene Kante von Dok. 293.

**Prüfskript:** `2/python/Dok367_Skripte/pruef_367_phase_wahrscheinlichkeit.py`
(mpmath, 40 Stellen) — 18/18 PASS.

**Register:** kein Eintrag (neues Dokument; Dok. 293 wird ergänzt, nicht korrigiert).

---

## 19. September 2026 — Dok. 368: Von p₀,p₁,p₂ zu Leptonmassen

### Dok. 368 — φ-Skelett und Galois-Korrekturfaktoren (De/En, je 8 Seiten)

Untersucht den direkten Weg von den ikosaedrischen Umverteilungsgewichten
(Dok. 293) zu den Leptonmassen-Verhältnissen, ohne explizit über θ oder die
Koide-Kosinus-Formel zu gehen.

**Exakte algebraische Identitäten [B] — neu gegenüber bisherigem Korpus:**
- p₁/p₂ = φ⁸ (in Dok. 293 nicht identifiziert)
- p₀/p₂ = 2φ⁴ (neu)
- p₁/p₀ = φ⁴/2 (neu)
- 3√pⱼ ∈ {√2, φ², 1/φ²} — das φ-Skelett der Massen, rein aus A₅-Geometrie

**Approximative Massenverbindungen [K] — erste Verbindung Dok. 293 ↔ Dok. 338:**
- m_τ/m_e ≈ 74 × φ⁸ = 74 × p₁/p₂ (0.03%)
- m_μ/m_e ≈ 30 × φ⁴ = 15 × p₀/p₂ (0.56%)
- ε ≈ 27ξ/12 (0.49%), alle Faktoren Galois-nativ aus Dok. 338
Beide Näherungen fundamental begrenzt: cos(2/9) transzendent.

**Grenze des analytischen Beweiswegs [S]:** Prüfversuch über FFGFT-Formel
(25/12)·ξ^(-5/6) ergibt c_bare − c_frak = 1.72 ≠ 27/12 = 2.25 (23% Diskrepanz).
Ursache: ξ^(-5/6) entwickelt sich in ξ^(1/6), nicht ξ. Status bleibt [S].

**Galois-Verbindung [S]:** Faktor 74 = 2×37 tritt in Dok. 338 als K_frak-Faktor
der Feinstrukturkonstante auf — dieselbe Galois-Schicht, verschiedene Rollen.

**Prüfskript:** `2/python/Dok368_Skripte/pruef_368_p_massen.py` — 18/18 PASS.

**Register:** kein Eintrag (neue Ergebnisse, keine Korrektur älterer Dokumente).

---

## 20. September 2026 — Dok. 367 (Nachtrag): Externe Parallele [E]

### Dok. 367 — Ergänzung „Externe Parallele" im Abschnitt „Zur Sprache" (De/En, weiterhin 9 Seiten)

Neuer Absatz nach dem Sprachhinweis: derselbe Quotient 2/3² tritt unabhängig in der
konformen Feldtheorie von ℤ₃-Orbifolds auf — die beiden Twist-Felder haben konforme
Gewichte h_k = k(3−k)/(2·3²) = 1/9, also h₁+h₂ = 2/9 (Dixon–Friedan–Martinec–Shenker 1987) [E].
Gleiches Zählmuster (nicht-triviale ℤ₃-Sektoren über |ℤ₃|²), aber ausdrücklich ein
*anderes* Objekt: Summe konformer Dimensionen statt Betragsquadrat einer Projektion;
zentrale ℤ₃-Wirkung ω·𝟙 statt zyklischer Permutation C₃ ∈ A₅. Die Parallele belegt
nur, dass 2/3² eine ℤ₃-strukturelle Zählgröße ist — keine Identifikation behauptet.

Hintergrund: der Befund ergab sich beim IPI-Audit einer vorgeschlagenen
A₅→SO(6)-Brücke (Prüfskripte unter `2/python/IPI_Audits/`). Dort zeigte sich zugleich,
dass A₅ (triviales Zentrum) in keiner treuen Darstellung auf das zentrale ω·𝟙 abgebildet
werden kann — die naive „gleiche ℤ₃"-Brücke ist strukturell geschlossen.

**Prüfskript:** unverändert (`pruef_367_phase_wahrscheinlichkeit.py`, 18/18 PASS).
**Register:** kein Eintrag (Ergänzung, keine Korrektur).

---

## 20. September 2026 — Dok. 369: Vier Wege zu den Leptonmassen

### Dok. 369 — Bestandsaufnahme (De/En, je 9 Seiten)

Stellt die vier im Korpus vorhandenen Zugänge zu den geladenen Leptonmassen nebeneinander:
Eingang, Ausgang, Genauigkeit gegen PDG 2024, epistemischer Status.

| Weg | Dok. | Ausgang | m_μ/m_e | m_τ/m_e |
|---|---|---|---|---|
| 1 T0-Leiter (r_i, p_i, ξ, v) | 006/338/352 | absolute Massen | 0.52 % | 1.56 % |
| 2 Koide, θ = |⟨v₀\|R₅\|vₑ⟩|² | 292/367 | Verhältnisse | 0.001 % | 0.003 % |
| 3 Galois GF(3ⁿ) | 338 | 2 Constraints | 0.52 % / 0.016 % | — |
| 4 φ-Skelett p₁/p₂ = φ⁸ | 368 | Verhältnisse | 0.55 % | 0.027 % (0.003 % mit ξ-Korr.) |

**Befunde:**
- Zwei Genauigkeitsklassen: Prozent (Wege 1, 3, 4a) und 10⁻³ % (Wege 2, 4b); letztere innerhalb PDG-Unsicherheit von m_τ.
- Weg 2 ist der einzige parameterfreie und präziseste; Weg 1 der einzige mit absoluten Massen.
- Weg 1 und Weg 3 geben für m_μ/m_e dieselbe Zahl 207.846 = √43200 — eine Route in zwei Sprachen.
- Gemeinsame offene Kante [S]: die fraktal-rekursive Korrektur (117ξ in Weg 1, 27ξ/12 in Weg 4, in cos(2/9) bei Weg 2) ist gemessen, nicht hergeleitet.
- Hinweis: Dok. 352 nutzt m_τ = 1776.86 (→ 117.4ξ); PDG 2024 gibt 1776.93 (→ 117.1ξ).

- Weg 5 (neu, Abschn. 4): Koide-Skala M = Σm/6 aus der T0-Leiter: M_bare = 314.82 MeV, Abw. 0.31 %, Korrektur +23.1ξ = gewichtete Summe der drei Einzelkorrekturen (τ-dominiert). M ist keine unabhängige Skala; keine Galois-native Einzelform M = c·ξ^p·v (Summe dreier ξ-Potenzen). Ausdrückliche Warnung vor Zahlenspielen (81√15 trifft 0.044 %, ist aber einer von zwölf Zufallstreffern ohne Korpus-Motivation).

- Nachtrag (20. Sept., Abschn. 4 „Zwei Lesarten der Korrektur"): Dok. 352 §10 (Lesart A: T0 fundamental, ε_i aus QED/SI-Projektion, R113-Brücke offen) neben Lesart B (Dok. 367: Koide fundamental, T0 = rationale Näherung, ε_i = Abstand Kosinus–Potenzgesetz ohne QED [K]). Beide geben dieselben Zahlen; B ist sparsamer, ihre offene Frage ist zahlentheoretisch (warum GF(3ⁿ)-Wicklungszahlen), nicht QED. → Register R121.

- Narrative Schlusssektion „Was der Korpus zeigt" (Abschn. 5): die zwei Genauigkeitsklassen sind keine Qualitätsstufen der Theorie, sondern die Grenze zwischen dem, was FFGFT aus sich heraus sagt (dimensionslose Verhältnisse, 10⁻³ %, parameterfrei) und dem, wofür sie einen externen Anker braucht (absolute Werte in MeV, Prozentniveau, ein deklarierter Anker v). FFGFT sagt die Form des Spektrums voraus, nicht seine Größe.

**Prüfskript:** `2/python/Dok369_Skripte/pruef_369_vier_wege.py` — 25/25 PASS.
**Register:** R121 (Dok. 352 §10: offener Punkt ε_i-Herkunft in Lesart B beantwortet, R113-Brücke nur noch in Lesart A nötig).

---

## 20. September 2026 — Dok. 370: Warum das Ikosaeder

### Dok. 370 — Drei, Fünf und das Nicht-Kommutieren (De 10 / En 9 Seiten)

Erklärungsdokument, rechnet nichts Neues. Erzählt, was Dok. 285, 293, 367, 368
zusammen bedeuten: FFGFT bringt eine ℤ₃ mit; φ ist die Zahl der Fünf; A₅ ist die
kleinste Gruppe, in der Drei und Fünf koexistieren ohne zu vertauschen. Die
FFGFT-ℤ₃ (Permutation C₃, Achse (1,1,1)) ist ohne Umdeutung eine 3-fach-Drehung
des Ikosaeders. Weil R₅ nicht mit C₃ vertauscht, mischt R₅ die Fourier-Moden;
die Mischungsgewichte haben eine rationale Komponente (2/9 = Koide-Phase) und zwei
φ-Komponenten (Skelett der Massenverhältnisse).

Einstieg über die Beobachtung (Koide-Formel, θ = 2/9 empirisch — warum?), dann Struktur.

**Neu gegenüber Korpus [K]:** die vollständige 3×3-Matrix |⟨v_j|R₅|v_k⟩|² (alle Zeilen/Spalten summieren zu 1); insbesondere die Zeile der symmetrischen Mode:
|⟨v₀|R₅|v_k⟩|² = (5, 2, 2)/9 — Amplituden (√5, √2, √2)/3, und 5+2+2 = 3².
Die Fünf des Ikosaeders und die Drei von FFGFT in einer Zeile. Spur R₅ = φ.

Neuer Abschnitt 5 „Wo das Ikosaeder wohnt: ausgerollt, nicht kompakt" (Verweise 285, 314, 364):
das Ikosaeder wirkt auf dem ausgerollten ℝ³ (T⁴ → ℝ³×S¹), nicht auf dem kompakten T⁴ mit D₄ —
dort ist A₅ unverträglich (5 ∤ 1152). Die Fünf tritt in FFGFT nicht als Gittersymmetrie ein,
sondern als Phase ζ₅ ∈ GF(81) (5 | 80); die Drei muss Gitter sein, weil in Charakteristik 3
keine primitive dritte Einheitswurzel existiert. Beide treffen sich im Körper, nicht in der
Geometrie. Die 364-Aussagen (φ⁴ = −1 in GF(9), 5 ∤ 1152, 5 | 80, x³−1 = (x−1)³ mod 3) in
Sitzung mit sympy verifiziert.

Schärfung aus dem IPI-Audit: ikosaedrische ℤ₃ (Spur 0, nicht-zentral) ≠
Orbifold-ℤ₃ (ω·𝟙, zentral). Nur die nicht-zentrale kann gemischt werden — das
Nicht-Vertauschen ist die Signatur, die FFGFT von einem Orbifold unterscheidet.

Abschnitt „Was offen bleibt" neu (20. Sept.): (1) Negatives Ergebnis: ζ₃₇ ∈ GF(3¹⁸), ζ₅ ∈ GF(81), und 4 ∤ 18 — die ikosaedrische Phase und die K_frak-Phase liegen in unverträglichen Erweiterungen; das Ikosaeder erklärt 37 nicht [B]. Grad 18 = 2·3² = Kompositum GF(9)·GF(3⁹); neue Primzahlen dort 19 und 37; warum 37 statt 19 offen [S]. (2) Fraktale Korrektur in Lesart B (Koide fundamental) hergeleitet als Abstand Kosinus–Potenzgesetz (R121). (3) Verbleibende offene Kante: Ikosaeder-Phasen (GF(81)) und Galois-Ordnungen (GF(3ⁿ)) berühren sich nur in GF(9) = φ; ob sie eine gemeinsame Wurzel haben, offen [S].

**Prüfskript:** keines (alle Zahlen aus 293/367/368 bereits geprüft; 5/9 und Spur φ
in Sitzung numerisch verifiziert).
**Register:** kein Eintrag (Erklärungsdokument).

---

## 20. September 2026 — IKO-Buch: Warum das Ikosaeder (populärwissenschaftlich)

### Buch — Drei, Fünf und das Geheimnis der Leptonmassen (De, 23 Seiten, 6×9 Zoll)

Populärwissenschaftliches Buch in 8 Kapiteln + Prolog + Anhang. Narrativ-Format,
Kindle-kompatibles 6×9-Zoll-Layout. Kein neues FFGFT-Ergebnis; Erzählung der
Befunde aus Dok. 285, 293, 338, 352, 364, 367, 368, 369, 370.

Kapitelstruktur: Prolog (die Zahl 2/9), Kap. 1 Das Rätsel (Koide 1981),
Kap. 2 Drei Teilchen (ℤ₃ / Trialität), Kap. 3 Das Ikosaeder (A₅, Drei und Fünf),
Kap. 4 Das Nicht-Vertauschen (Mischung, Tabelle (5,2,2)/9),
Kap. 5 Die eine Rechnung (Matrixelement, Koide-Formel),
Kap. 6 Zwei Welten (Torus kompakt vs. ausgerollt, Phasenkanal),
Kap. 7 Was die Theorie sagt — und was nicht (Verhältnisse vs. absolute Werte),
Kap. 8 Die offene Kante (GF(81) ⊄ GF(3¹⁸), φ als einzige Berührung),
Anhang (vollständige Formeln, Quellen).

**Quelldatei:** `2/Sources/ch/IKO_Buch_De_ch.tex` (Kapitel), `2/Sources/wr_narrativ/IKO_Buch_De.tex` (Wrapper).
**Prüfskript:** keines (alle Zahlen aus Prüfskripten der Quell-Dokumente).
**Register:** kein Eintrag.

---

## 21. September 2026 — Dok. 371: Der Faktor 4/3

### Dok. 371 — Kugelvolumen, Casimir-Operatoren, elektromagnetische Masse, das Tripel (3,4,5) und ξ (De/En, 9 Seiten)

Erweiterungsdokument zu den drei bestehenden Begründungen des Faktors 4/3 in
ξ = 4/3·10⁻⁴ (Dok. 006, 205, 324). Zwei neue Vorkommen:
- Der seit Abraham (1902)/Lorentz (1904) ungeklärte Faktor 4/3 der
  elektromagnetischen Elektronenmasse ist ein Dreidimensionalitäts-Effekt:
  4/3 = 2·(1 − 1/3), weil jede Feldkomponente ein Drittel der Energie trägt [E][B].
  Sitzt in derselben Größe, die in FFGFT als 1/ξ auftritt [S].
- C₂(SU(2)) = 3/4 und C₂(SU(3)) = 4/3 sind Kehrwerte; N = 2 ist der einzige
  Fall mit C₂(N)·C₂(N+1) = 1 [B]. Beide Werte sind Elektron-Invarianten
  (Spin, Masse) [S].
- Tripel (3,4,5): Berggren-Wurzel, einziges rechtwinkliges Dreieck in
  arithmetischer Folge, Inkreisradius 1, (2+i)² = 3+4i [B]; trägt das
  Kehrwertpaar als tan α = 4/3, cot α = 3/4.
- Enthalpiefaktor (u+p)/u = 4/3 bei p = u/3 (Photonengas, von Laue) als
  weiteres 3D-Vorkommen [E].
- Winkel arctan(4/3) = 53,13°: fehlt unter den kürzesten Vektoren von D₃/D₄ [X],
  tritt aber auf der Schale |v|² = 10 auf ((3,1,0,0), (1,3,0,0)), weil
  D₂ = (1+i)ℤ[i] und (1+i)(2±i) = 1+3i, 3+i [B]. Rolle dieser Schale in der
  FFGFT offen [S]. Berggren-Matrizen ∈ O(2,1;ℤ) [E].

**Prüfskript:** 2/python/Dok371_Skripte/ffgft_371_faktor_vier_drittel.py — 28/28 PASS
**Register:** kein Eintrag.

---

## 21. September 2026 — Dok. 372: Das Matrixelement-Prinzip

### Dok. 372 — Das Matrixelement-Prinzip und seine Reichweite (De/En, je 12 Seiten)

Was aus |⟨v₀|R₅|v₁⟩|² = 2/9 über die Leptonmassen hinaus folgt.
- Reichweitensatz [B]: A₅ erzeugt in der ℤ₃-Modenbasis genau acht
  Matrixelement-Betragsquadrate {0, (5−3φ)/9, 1/9, 2/9, 4/9, 5/9, (2+3φ)/9, 1};
  alle Nenner 9 = |ℤ₃|².
- Leptonen [B]: Koide-Phase, Gewichte, φ-Skelett (p₁/p₂=φ⁸, p₀/p₂=2φ⁴), 4/3=2Q.
- Weinberg-Winkel [K]: on-shell 1−M_W²/M_Z² = 2/9 auf 0,4 % (Weltmittel 3,8σ,
  CDF 1,4σ); Vorhersage M_W = M_Z·√(7/9) = 80,420 GeV. Ersetzt den Kandidaten
  1/4 (8 %) aus Dok. 336; das MS-bar-Ergebnis 0,2308 aus Dok. 323 bleibt als
  Skalenfluss-Beschreibung im anderen Schema bestehen; Identität beider
  Beschreibungen offen [S].
- Atmosphärische Mischung [K]: sin²θ₂₃ ∈ {4/9, 5/9}; Oktant-Ambiguität der
  Daten = Ambiguität 4/9 ↔ 5/9; Vorhersage |sin²θ₂₃ − 1/2| = 1/18, maximale
  Mischung ausgeschlossen; PDG 0,558 trifft 5/9 auf 0,1σ.
- Cabibbo [S]: λ auf 1,2 % (4,1σ) bei 2/9; nicht identifiziert (Dok. 041
  hat eigene Herleitung).
- Negativ [X]: sin²θ₁₂, sin²θ₁₃, α_s liegen nicht in der Achtermenge —
  durch ein einzelnes A₅-Matrixelement nicht erreichbar.
- Abgleich mit Dok. 340 [B]: cos²(10π/13) ≠ 5/9 (Grad 6 gegen rational,
  nur numerisch nah); die cos²(2πk/13)-Lesungen sind Größenordnungen
  (12 Werte zu dicht). Arbeitsteilung: GF(27)* trägt Massen und
  Dirac/Majorana, A₅ trägt θ₂₃ und mit ξ θ₁₃; θ₁₂ bleibt offen [S].
  Nachtrag in Dok. 340 De/En.
- Quarks [X]: kompakte Leiter mit hergeleiteten pᵢ (Dok. 189: p = d_akt/3,
  Top −1/3 inverse Windung) und ξ-/K_frak-Gewichtung (Dok. 133, 005),
  ~1,2 % ohne freie Parameter; rᵢ angesetzt (n_φ²/(n_θ·n_c), Dok. 189),
  im Galois-Raster [B]. Q_up 0,85–0,89, Q_down 0,72–0,75 auf allen Skalen
  (PDG, M_Z, m_t, GUT) — mit A₅-Ausrollen (Q = 2/3 exakt) unverträglich;
  drei strukturelle Gründe; GF(729) als Einstieg [S]. Higgs steht in der
  p-Leiter bei p = 0 (Dok. 189), Vorfaktor r_h = 0,508 fehlt.
- Eichbosonen: v, α, sin²θ_W vorhanden [K]; M_W, M_Z bis auf Δr; Photon und
  acht Gluonen masselos [B] (Dok. 320/321/339).
- Higgs-Masse nicht hergeleitet [X]: Dok. 041 v·ξ^(1/4) liefert 26 GeV, nicht
  125; Λ_QCD = v·ξ^(1/3) liefert 12,6 GeV, nicht 200 MeV; Dok. 005
  m_t·φ·(1+ξD_f) braucht D_f ≈ −4100 (Fit). Nicht in der Achtermenge.
  Systematische Suche (17 Verhältnisse × 268 Zahlen): Treffer auf
  Zufallsniveau [X]; einziger strukturierter Kandidat M_Z : m_h : m_t =
  1 : 11/8 : (11/8)², m_h ≈ √(m_t·M_Z) (0,2 %, 1,6σ), 11 und 8 Galois-Größen,
  nachträglich ausgewählt [S].
- Matrixelement-Prinzip als allgemeine Hypothese formuliert [S].

**Prüfskript:** 2/python/Dok372_Skripte/pruef_372_matrixelement.py — 45/45 PASS
- §4 Hadronen: Q·n=1 algebraische Identität für entartete Multipletts [B] —
  Leptonen brechen sie (Q=2/3 statt 1/3, Faktor 2 ist A₅-Signatur); GMO-
  Aufspaltung konsistent mit m_s(Galois) [K]; Λ_QCD nicht aus ξ-Leiter
  ableitbar (p≈0,79, kein Leiterbruch) [X]. Ehrliche Grenze benannt.
**Register:** R122 (Higgs-Masse und Λ_QCD in Dok. 041/005 nicht haltbar [X]; offene Brücke).

---

## 21. September 2026 — Dok. 373: Yukawa-Mechanismus

### Dok. 373 — Der Yukawa-Mechanismus als Konsequenz von T̃·m=1 (De/En, je 11 Seiten)

Die massenproportionale Kopplung aller Fermionen ans Higgs-Boson (experimenteller
Fingerabdruck der Higgs-Entdeckung) folgt aus der FFGFT-Grundrelation T̃·m=1
unter räumlicher Fluktuation der Gitterskala v→v+h(x):
- y_i = r_i·ξ^{p_i} ist direkte Umschreibung der Torus-Topologie, keine freie Annahme [B]
- m_i(x) = m₀·(1+h/v) → L ⊃ -(m_i/v)·ψ̄ψ·h für alle i simultan [B]
- Yukawa-Vertex mit y_i = m_i/v folgt als Konsequenz, nicht als Parameter [B]
- Das Higgs-Teilchen h(x) ist das Schwingungsquant der Gitterskala (nicht
  eigenständiges Skalarfeld); Higgs-Potential und m_h bleiben offen [S] (R122)
- Vergleichstabelle SM vs. FFGFT

- §5: 11/8-Kette M_Z:m_h:m_t = 1:11/8:(11/8)² [K]: m_h = M_Z·11/8 = 125,383 GeV
  (0,15 %), m_t = M_Z·(11/8)² (0,10 %), M_W = M_Z·√(7/9) (0,06 %); 11 ∈
  GF(27)*-Orbit {7,11,21}, 8 = |GF(9)*|, sin²θ_W = 2/9 — alle Galois-Größen;
  V(h) ausstehend [S], R122 bleibt offen.

- §6 Spurregel [K]: M_W² + M_Z² + m_h² = v²/2 auf 0,45 %; Higgs-Teilchen =
  Reststeifigkeit des Gitters, m_h = √(v²/2 − 16/9·M_Z²) = 124,6 GeV.
  Begründet [B]: Spur unter Kopplung erhalten (Weinberg-Mischung = Drehung),
  leeres Vakuum → keine Eigensteifigkeit, W± eine komplexe Mode (Dok. 042/053),
  Faktor 1/2 aus kanonischer Normierung der komplexen Gitteramplitude.
  Mit 2/9 und 11/8: M_Z²/v² = 288/2113 → M_Z, M_W, m_h allein aus v auf
  0,17–0,31 % (Baumgraphen-Niveau); λ durch 4g²/7 + 2λ = 1/2 festgelegt.
  Fermionseite: Spurregel gilt nur für Gittermoden (W, Z, h); y_t = 1
  verworfen [X] (unbegründet, +1,2 %; Top-Masse schemaabhängig, Pol/MS-bar
  5,8 %); Top über m_t = (11/8)²·M_Z [K]. Genauigkeitsordnung: v-freie
  Polmassen-Verhältnisse 0,06–0,15 %, Relationen mit v 0,45 %; Rest der
  Spurregel vermutlich aus der SM-Definition von v (R112) [S].

- §7 Bestandsaufnahme des Teilchenzoos (Stand 21. Sept. 2026): Tabelle aller
  Sektoren mit bester Herleitung, Quelldokument und Status; Ordnungsprinzip
  (freie Moden und Gittermoden genau, Eingeschlossenes schemaabhängig,
  Galois-Verhältnisse genauer als v-Relationen); Liste der offenen Punkte.

**Prüfskript:** 2/python/Dok373_Skripte/pruef_373_yukawa.py — 35/35 PASS
**Register:** R122 aktualisiert (Higgs-Masse: Kandidaten über Galois-Kette und Spurregel; Λ_QCD bleibt offen).

---

## 22. September 2026 — Dok. 374: Gemeinsamer Anker

### Dok. 374 — Brückengleichungen zu Observer Patch Holography und die elektroschwache Skala als Treffpunkt (De/En, 9/8 Seiten)

Anlass: OPH-Tracking-Eintrag #740 (Länge und Takt folgen nicht aus den OPH-Updates).
OPH-Größen als zitierte Eingänge eines Fremdrahmens [Q]; kosmischer Sektor ausgeklammert (P39).
- B1: OPH-Zellenenergie = FFGFT-Bitenergie E_bit = ħc/L an der Zellkante √P·ℓ_P [B]
- B2: Kollapsschwelle (Dok. 329) an der Zellkante n_thr = √(P/2), Grenze P = 2, OPH darunter [B];
  unabhängig vom offenen Hadronenteil
- B3: Zellentakt T̃ = √P·t_P aus T̃·m=1 [B]; Anbindung an Laboruhr möglich, auf OPH-Seite
  noch nicht ausgeführt [S] (in FFGFT folgt sie aus T̃ = 1/m)
- B4: L_cell/L_0 = √P/ξ ≈ 9578 [K]
- Treffpunkt v: OPH v/E_star [Q, bedingt] × FFGFT m_e/v = (4/3)ξ^(3/2) [K] ergibt m_e/E_P
  auf −0,93 %; ein einziger SI-Anker legt beide Rahmen fest
- Referenzenergie E_star: OPH-Energieeinheit (Planck-Energie = 1 im Code), physikalisch per Uhr
  festzulegen; nicht reduzierte E_P auf 0,16 % [K], reduzierte um √(8π) ausgeschlossen;
  Empfindlichkeit π/(2α_U²) ≈ 929 macht 0,16 % zu enger Bedingung an α_U [B]; Lesart E_star = E_P [S]
- Zwei Wege zu m_e/E_P: eigene FFGFT-Kette ξ → G → ℓ_P → E_P (Dok. 012/013/180) auf +0,002 % [K];
  Aufteilung C_dim·C_conv in Dok. 180 gleichwertig; Genauigkeit je Rechenweg verschieden,
  Abweichungen je einer bekannten Stelle zugeordnet (bare-Leptonrest, Lesart E_star = E_P)
- Länge und Takt absolut über die FFGFT-Kette: L_cell = √P·ℓ_P = 2,064·10⁻³⁵ m,
  T̃_cell = √P·t_P = 6,885·10⁻⁴⁴ s [K]; Koeffizient der Lesart auf OPH-Seite abgeleitet,
  Issue 740 als ganzer dort offen (nachgeführt am 22.9., siehe Dok. 376)

**Prüfskript:** 2/python/Dok374_Skripte/pruef_374_anker.py — 30/30 PASS
**Register:** kein Eintrag.

---

## 22. September 2026 — Dok. 375: Die Hierarchie v/E_P

### Dok. 375 — Zwei Herleitungen im Vergleich: FFGFT und Observer Patch Holography (De/En, je 6 Seiten)

Anlass: Dok. 374 kombinierte m_e/v (FFGFT) mit v/E_star (OPH); FFGFT leitet v aber selbst ab (R104)
und erreicht E_P über die eigene Kette — v/E_P ist damit eine zweite, unabhängige Herleitung.
- FFGFT: v = m_e/((4/3)ξ^(3/2)) = 248,93 GeV; E_P über G = ξ²/(4m_e)·C_conv·K_frak;
  v/E_P = 2,0389·10⁻¹⁷ (+1,10 % gegen SM-v aus G_F) [K]
- Abweichung vollständig der bare-Rest der Leptonleiter (Dok. 352); Planck-Kette < 10⁻⁴ [K]
- OPH Theorem A: v/E_star = 2,0200·10⁻¹⁷ (+0,16 %) [Q], bedingt; Abstand der Herleitungen 0,93 %
- Empfindlichkeit: FFGFT ∂ln v/∂ln ξ = −3/2 [B], OPH π/(2α_U²) ≈ 929 in α_U
- FFGFT-Eintrag für die gehashte Vergleichstabelle mit Weg und SHA-256 (84fac85f…)

**Prüfskript:** 2/python/Dok375_Skripte/pruef_375_hierarchie.py — 11/11 PASS
**Register:** kein Eintrag.

---

## 22. September 2026 — Dok. 376: Der Koeffizient 8π und der Status von Issue 740

### Dok. 376 — Ein abgeleiteter Koeffizient auf OPH-Seite und die Rücknahme einer Aussage aus Dok. 374 (De/En, je 6 Seiten)

Anlass: Der OPH-Autor hat auf Johanns Frage (G oder 8πG) ein Theorem vorgelegt und den Stand von
Issue 740 ausführlicher dargestellt.
- Theorem [Q]: zwei Beobachter mit verschiedener Spannung erzwingen κ = b·L²/q; mit b = 2π
  (modularer Fluss) und q = 1/4 (Flächengesetz) folgt κ = 8π·L² und G = L² [K]
- Folge: E_star = ħc/L ist die nicht reduzierte Planck-Energie [B]; reduzierte Lesart um √(8π)
  daneben, also andere Normierung, keine Einheitenwahl
- Rücknahme: Die Aussage in Dok. 374, Issue 740 sei unter der Lesart E_star = E_P geschlossen,
  ist zurückgenommen und in Dok. 374 direkt korrigiert [X]; Längenidentität, Takt und Matching-Faktor bleiben auf OPH-Seite offen [Q].
  Brückengleichungen B1–B4 und absolute Skala über die FFGFT-Kette bleiben gültig
- Matching-Faktoren beider Rahmen: OPH v_F/v_Quelle = 0,9984 (0,16 %, offen),
  FFGFT v_F/v(ξ) = 0,98912 (1,10 %, bare-Rest der Leiter, Dok. 352/375) [K]

**Prüfskript:** 2/python/Dok376_Skripte/pruef_376_koeffizient.py — 9/9 PASS
**Register:** R124 (Rücknahme der Issue-740-Aussage in Dok. 374).

---

## 23. September 2026 — Dok. 377: Schnittstellen der FFGFT zu anderen Rahmen

### Dok. 377 — Vergleichs- und Brückendokumente, Berührungspunkte und überschneidende Größen (De/En, je 6 Seiten)

Übersichtsdokument, rechnet nichts Neues; fasst die vorhandenen Vergleichs- und Brückenarbeiten
zusammen und dient als Vorlage für eine Vergleichstabelle nach außen.
- Elf Rahmen mit Dokumenten: HLV (271, 272, 276, 282, 283, 285, 294, 297), OPH (364, 374, 375, 376),
  Hyperbit/Z₃C (324, 326, 336), XYLATIC (252), RA/PMT (269), Vopson (251), Matsas (105),
  ΛCDM (309), Kagome (361), SM-Lagrangedichte (049), Literatur (345); UIFT nur in 013/257 berührt
- Sieben überschneidende Größen mit Weg und Abweichung: α⁻¹ = 3700/27 (+7,6 ppm), sin²θ_W = 2/9
  (−0,52 %), λ_CKM = ξ^(1/6) (+0,46 %), v/E_P (+1,10 %), E_bit = ħc/L, Dimension 3+1, kosmischer
  Sektor ausgeklammert [K]
- Nur α⁻¹ und v/E_P werden von mehr als einem Rahmen beziffert; der Hadronsektor kommt in keinem
  Vergleich vor
- Brückenkriterium aus Dok. 283 als Maßstab übernommen

**Prüfskript:** 2/python/Dok377_Skripte/pruef_377_schnittstellen.py — 20/20 PASS
**Register:** kein Eintrag.

---

## 28. September 2026 — Dok. 378: Begutachtung unter heutigen Bedingungen

### Dok. 378 — Was im IPI-Austausch, in der Dot-Theory-Governance und in der FFGFT-Buchführung bereits vorliegt und was davon für ein Regelwerk verwertbar ist (De/En, je 12 Seiten)

Anlass: Diskussion, wie ein Peer-Review-Regelwerk an heutige Verhältnisse anzupassen ist
(Korpusumfang, unabhängige Forscher, Sprachmodelle, Mustersuche-Verdacht, Vereinfachung und Vorurteil).
- Ausgangslage: vier stille Voraussetzungen des klassischen Verfahrens, keine trägt heute allgemein
- Bestand: FFGFT-Statusmarker, Dok. 190, Prüfskripte/Nulltests, Negativbefunde (342, 361, 276), P35;
  Dot-Theory-Governance (Dok. 272: Lexicon/OAP/Matrix/FAH, O0/O2); CIL (Prinzipien 3, 6, 7, 8;
  Geltungsbereich an der Stelle der Herleitung); F O R M v1.0 (R = Residual); FER-Rekursion;
  Audit-Praxis (Hash-Freeze, Status wird vergeben, Reihenfolge deklarieren→einfrieren→implementieren→
  prüfen, Invarianten aus Block II, Rollentrennung, versiegelte Vorab-Vorhersage); Untaugliches
- Vorschlag: zehn Bausteine B1–B10 und gestufte Prüftiefe (Einstieg / Objekt / Tiefe)
- Grenzen: Aufwand, knappe neutrale Prüfer, Anerkennung, Vorurteil, Deutungshoheit gegen Prüfbefund
- Keine physikalischen Aussagen; methodische Bestandsaufnahme mit Vorschlagscharakter

**Prüfskript:** 2/python/Dok378_Skripte/pruef_378_verweise.py — 25/25 PASS
**Register:** kein Eintrag.

---

## 29. September 2026 — Dok. 379: Das akustische Plenum und das Photon

### Dok. 379 — Lien (2026) im Licht von Dok. 267, 290, 340, A265 und R128 (De/En, je 8 Seiten)

Anlass: Zenodo-Arbeit von C. C. Lien („Electromagnetic Illusion“, DOI 10.5281/zenodo.21800087), die den Raum als kompressibles Superfluid deutet und Elektron, Myon, Tau, Neutrino und Photon daraus ableiten will. Fallstudie mit Prüfskript.
- Nachrechnung: alle sechs Zahlenangaben reproduzierbar [K]
- Elektron aus 2π·α⁻⁴·k_BT_CMB/h: +1,84 %, rund 88 σ neben dem Messwert; Nulltest: dieselbe Formelfamilie (546 Formeln) trifft 61 % zufälliger Zielwerte ebenso gut — nicht signifikant [X]
- Leptonformel ist Baruts Formel (PRL 42, 1251, 1979) unverändert [B]; n = 3 ergäbe ein geladenes Lepton bei 10,3 GeV, ausgeschlossen [X]
- Neutrino m_ν = k_BT_CMB = 0,235 meV unverträglich mit Δm²_atm [X]; Dok. 340 erfüllt die Bedingung [K]
- Rotverschiebung durch Dämpfung: Dämpfung ändert die Amplitude, nicht die Frequenz [K]; ∝ f² wäre chromatisch [X]; FFGFT: achromatische (1+z)-Dehnung aus T̃·m = 1 (Dok. 312, A265, R128)
- Photon als Längs- plus Querwelle ergäbe drei statt zwei Freiheitsgrade [X]; FFGFT-Photon exakt masselos, reiner Phasenanker (Dok. 290)
- Gemeinsamer Anker m_ec²/k_BT_CMB (A265): Liens Kandidat schließt P20 nicht [S]
- Übereinstimmung nur im Ausgangspunkt (stationärer Hintergrund, keine Singularitäten); ρ_E zirkulär über r_e

**Prüfskript:** 2/python/Dok379_Skripte/pruef_379_lien_photon.py — 20/20 PASS
**Register:** kein Eintrag.

---

## 29. September 2026 — Dok. 380: Warum D₄

### Dok. 380 — Spezifität des Trägers gegen angepasste Vergleichsgitter (R95) (De/En, je 7 Seiten)

Anlass: offene Brücke R95 (adversarieller D₄-Spezifitätstest nach GAE-Logik); Werkzeug: EpsteinLib (Buchheit, Busse, Gutendorf, arXiv:2412.16317).
- Vergleichsträger bei gleichem Volumen der Grundmasche: ℤ⁴ (Gewinner im HLV-Audit), A₄, A₂⊕A₂, D₄, Zufallsgitter
- K1 fixpunktfreie ℤ₃ mit 9 Fixpunkten (Korpusbedingung, Dok. 330): ℤ⁴ und A₄ ausgeschlossen, A₂⊕A₂ und D₄ verträglich [K]
- Klassifikation: |Aut(D₄)| = 1152, davon 80 der Ordnung 3 — 64 mit 2D-Fixraum (darunter die Dynkin-Trialität), 16 fixpunktfrei mit 9 Fixpunkten = die 16 Elemente aus Dok. 330 [K]
- K2 Kusszahl D₄ 24, A₄ 20, A₂⊕A₂ 12, ℤ⁴ 8 — nur Konsistenz, da 24 in Dok. 340 verwendet [K]
- K3 Gitterenergie (Epstein-Zeta, ν = 5, 6, 8), einziges FFGFT-unabhängiges Kriterium: D₄ jeweils minimal; keines von 600 Zufallsgittern darunter; 200/200 Störungen erhöhen die Energie [K]; bewiesen nur lokale Optimalität (Sarnak–Strömbergsson 2006) [Q], globale Minimalität in 4D offene Vermutung
- Ergebnis: D₄ als Träger besser motiviert, bleibt motivierte Setzung; R95 nicht geschlossen, Operatortest offen [S]

**Prüfskript:** 2/python/Dok380_Skripte/pruef_380_d4_spezifitaet.py — 13/13 PASS
**Register:** kein Eintrag.

---

## 29. September 2026 — Dok. 381: Die laufende Rekursion exakt aufsummiert

### Dok. 381 — Teleskopprodukt, zweite Ordnung und Ein-Schleifen-Lesart zu Dok. 295 und 333 (De/En, je 7 Seiten)

Anlass: Frage nach der gegenseitigen Beeinflussung von Rekursionen und fraktaler Korrektur, Vergleich mit Cluster-Entwicklungen (Buchheit, GZL/EpsteinLib).
- Teleskopprodukt ∏(1 − 100ξ_k) = ξ_n/ξ_0 exakt [B], in Bruchrechnung für n = 1..12 bestätigt [K]
- Kontinuum zweiter Ordnung 1/ξ_n ≈ 100(n+75) + 100·ln((n+75)/75): 50- bis 700-mal genauer als die erste Ordnung aus Dok. 295 (max. 0,49 % bei n ≈ 100) [K]
- Multiplikative minus additive Buchhaltung → ψ′(75)/2 = 0,00671 [K]
- Beschränkte Konstante ≈ 0,0134 zwischen Masse- und Zeitdefekt aus Dok. 295 = ψ′(75) = Σ(k+75)⁻² [K]
- Ein-Schleifen-Form dξ/dn = −100ξ² eindeutig, Koeffizient b = 100/ln s konventionsabhängig (e: 100, 2: 144, 3/2: 247, Dekade: 43) [S]
- Potenzform A040: D_f^eff = 2,973032 für exakt 74/75 [K]
- Offen: physikalische Schrittkonvention; Überschneidung gleichzeitig laufender Korrekturen (Inklusion–Exklusion) [S]
- Dok. 295 bleibt in allen Aussagen gültig

**Prüfskript:** 2/python/Dok381_Skripte/pruef_381_rekursion_ansaetze.py — 14/14 PASS
**Register:** kein Eintrag.

---

## 29. September 2026 — Dok. 382: Myon g−2: Stand 2025

### Dok. 382 — Fermilab-Endergebnis, White Paper 2025 und Einordnung der FFGFT-Aussagen (De/En, je 8 Seiten)

Nachfolgedokument zum Stand der Myon-g−2-Anomalie; die betroffenen älteren Dokumente verweisen darauf.
- Weltmittel 2025 (E821 + E989) 116 592 071,5(14,5)·10⁻¹¹, White Paper 2025 (HVP aus Gitter-QCD) 116 592 033(62)·10⁻¹¹; Differenz 38(63)·10⁻¹¹ ≈ 0,6σ statt 251(59)·10⁻¹¹ ≈ 4,2σ (2021); geändert hat sich die SM-Rechnung, der Messwert nur um ≈ 10·10⁻¹¹ [K]
- Typ (a), T0-Zusatzbeitrag Δa_μ = 251·10⁻¹¹ als Erklärung der Anomalie (Dok. 019, 030, 033, 049, 053, 059, 070, 081, 095; A138): überholt, läge heute ≈ 3,4σ über der Differenz [K]; Spielraum für einen Zusatzbeitrag bei 2σ etwa −88 bis +164·10⁻¹¹ [K]; ein T0-Beitrag dieser Größe ist nicht hergeleitet [S]
- Tragende Verhältnis-Linie (Dok. 018 Rev. 12, 158, A138) nicht betroffen: Δa(τ−μ)/Δa(μ−e) = f^{1/3} − 1 = 18,57, Brücke Δa(τ−e)/Δa(μ−e) = (144/125)·m_τ/m_μ = 19,37 [K]; Absolutwert durch Verankerung an gemessenem a_e, a_μ: a_τ = 1,2811·10⁻³ (Stand 2025), besser als die direkte Formel 1,2454·10⁻³ [K]; Anker a_μ − a_e seit 2021 praktisch unverändert [K]; 1,04·10⁻⁴ über dem SM-Wert, heutige Schranken rund 600-mal weiter, offen bis zur Messung [S]
- Direkte Absolutformeln (K_frak^{3/2}): a_e 0,014 %, a_μ −0,15 % – kein Präzisionsvergleich auf 10⁻⁹-Niveau; die direkte Differenz 4π/f^{5/3} liegt 30 % unter der gemessenen, was den verankerten Weg begründet [K]; der Vergleich mit der „Myon-Diskrepanz“ in A138 ist gegenstandslos
- Hinweis nach dem Abstract in Dok. 019, 030, 033, 049, 053, 059, 070, 081, 095 und A138 (De/En)

- Prüfskript angepasst (2. Okt. 2026): Die Schranken-Prüfung rechnete mit der älteren DELPHI-Schranke (−0,052 … 0,013, Faktor 626), der Text nennt CMS 2024 (−0,0042 < a_τ < 0,0046, 95 % CL); jetzt geprüft: Intervall 84,7-mal breiter als der Abstand zum SM-Wert, beide Werte darin

**Prüfskript:** 2/python/Dok382_Skripte/pruef_382_myon_g2_stand.py — 21/21 PASS
**Register:** kein Eintrag (Hinweise direkt in den betroffenen Dokumenten).

---

## 29. September 2026 — Dok. 383: Massen und Planck-Skala ohne v

### Dok. 383 — Eine Kette, ein Anker (De/En, je 8 Seiten)

Anlass: Frage, ob sich Planck-Länge und Massen aus ξ allein mit nur einem Anker herleiten lassen; v ist Zwischengröße und lässt sich auflösen.
- Beziehung aus Dok. 149: v = E_P/(f⁴·(π/2)·10) ⇔ v/E_P = ξ⁴/(5π) [B]; = 2,0120·10⁻¹⁷, −0,23 % gegen Messung, dimensionslos, ohne Anker [K]; Faktor 10 motivierte Setzung, nicht hergeleitet [S]
- Dok. 149 rechnet mit f = 7491,91 → 246,71 GeV; mit f = 7500 → 245,65 GeV [K]
- Massen ohne v: m_i = r_i/(5π)·ξ^{p_i+4}·E_P [B]; e 4/(15π)ξ^{11/2}E_P = 0,5043 MeV (−1,32 %), μ 16/(25π)ξ⁵E_P = 104,81 MeV (−0,80 %), τ 5/(9π)ξ^{14/3}E_P = 1780,9 MeV (+0,23 %) [K]
- Ein Anker m_e → E_P = 1,2372·10¹⁹ GeV (+1,34 %), G = ħc⁵/E_P² = 6,4995·10⁻¹¹ (−2,6 %), ℓ_P = 1,5950·10⁻³⁵ m, L₀ = ξℓ_P = 2,1266·10⁻³⁹ m [K]; Ankerwahl frei: μ → E_P +0,81 %, τ → −0,23 %, v → +0,23 % [K]; Streuung = bare-Rest der Leiter
- C_conv bleibt SI-Umrechnung von G (enthält den Messwert von G); die Ein-Anker-Kette entspricht C_conv = 7,58·10⁻³ statt 7,783·10⁻³ [K]; Weg von Dok. 375 (2,0389·10⁻¹⁷) und direkter Wert unterscheiden sich um genau den Elektronrest (Faktor 1,0134) [K]
- Vermerke (29. Sept. 2026) in Dok. 149 (Hinweis bei v; Tippfehler f⁴ = 3,155 → 3,150·10¹⁵, ρ_4D 3869 → 3875 GeV korrigiert), Dok. 150 (Formel für v in Tabelle und Gleichung korrigiert), Dok. 180 (ℓ_P-Wert ist Messwert als Anker; Ein-Anker-Wert), Dok. 375 (v/E_P direkt = ξ⁴/(5π)), jeweils De/En

**Prüfskript:** 2/python/Dok383_Skripte/pruef_383_ein_anker.py — 20/20 PASS
**Register:** kein Eintrag (Korrekturen und Hinweise direkt in den betroffenen Dokumenten).

---

## 1. Oktober 2026 — Dok. 384: FFGFT in Kurzfassung

### Dok. 384 — Grundlagen, Ergebnisse und Status nach der Rechenprüfung (De/En, je 23 Seiten)

Zusammenfassung des gesamten Korpus (Dok. 001–383, A-Serie) auf dem Stand nach der Nachrechnung vom 29. Sept. bis 1. Okt. 2026; jedes Ergebnis mit Formel, Zahlenwert, Vergleichswert, Status und tragenden Dokumenten.
- Architektur: drei Grundannahmen T̃·m = 1, T⁴, ℤ₃ (R56) und D₄ als motivierte Wahl [S]; einziger Parameter ξ = 4/30000 [S]; α = 1 mit angepasstem e [Q]; kosmischer Sektor ausgeklammert (P39)
- Grundlagen: K_frak = 74/75 Wert [K], Rest 1,7·10⁻⁴ und Form offen (R135, R139); E₀ = 7,348/7,397 MeV, α-Übereinstimmung Eigenschaft des Ankers (R135); Ein-Anker-Kette v/E_P = ξ⁴/(5π), m_i = r_i ξ^{p_i+4} E_P/(5π) [B], Ankertabelle [K]; L₀, T₀, Rekursion und Log-Spirale; F̂ selbstadjungiert auf P₀ (R145); Galois-Struktur
- Teilchen: Leptonleiter (+0,52 %, +1,03 %) [K], r_i, p_i [S]; Koide −0,017 ξ (PDG 2024); (√2, 2/9) für m_μ/m_e 442σ [X]; v-Wege 248,3/248,9/245,6/245,65 GeV; Quarktabelle als Kodierung [S]; Neutrinos Δm² −1,0 %/+0,46 %, m_ee 6,0/0,13/0 meV; a_τ = 1,2811·10⁻³; M_W 3,8σ; m_h, m_t Kandidaten; Ladungsquantisierung [B], Hyperladung geladener Leptonen offen (R146)
- Gravitation und Kosmos: G-Form [K], Präzision kein Beleg (R141); Schwarze Löcher (R144); Casimir-CMB Identität (R136); H₀/Λ bedingt auf P20; Galaxien
- QM: Bell-Verletzung bleibt, ξ-Effekt nicht auflösbar (R142, R143); IBM-Messung 28. Mai 2026
- Higgs-Geometrie als Konsistenzprüfung von ξ: ξ_EFT = m_h²/(64π³v²) = 1,30·10⁻⁴, rund −2,3 % mit PDG 2024 (−2,6 % nur mit gerundetem λ_h = 0,129; Dok. 354, A190, 385) [K]; die Verkürzung auf 1/(16π³) steht als Vermerk in Dok. 320
- Unabhängig gegengeprüft (rund 75 Aussagen); ν₃-Dirac-Zuordnung (R108) als Spannung zu Dok. 346 ausgewiesen
- Überarbeitet (1. Okt. 2026, abends): Schwerpunkt auf Verhältnisse und natürliche Einheiten. Neue Gliederung: Was FFGFT ist (zuerst „Verhältnisse in natürlichen Einheiten“) → Die Grundform (ħ = c = 1, α = 1, e = √(4π), α = r_e/λ_C, ξE₀² = 1; Dualität; ξ mit Higgs-Prüfung als Verhältnis m_h/v; Skalen als Verhältnisse L₀/ℓ_P = T₀/t_P = ξ, v/E_P = ξ⁴/(5π), m_i/E_P; Rekursion mit Rotationszahl 74/75) → Teilchen als Verhältnisse (Leiter m_i/v, Koide, Neutrino-Verhältnisse 1 : √(14/3) : 11 und Δm²_atm/Δm²_sol = 32,7 (−1,4 %), m_h/M_Z = 11/8, m_t/M_Z = (11/8)², Ladung) → Die Übersetzung in SI (ein Anker, v, K_frak nur hier, E₀ und α_SI mit Bezugsenergie, G); Tabelle der prüfbaren Aussagen getrennt nach Verhältnissen und Absolutwerten; Leseführer um A080/A085, A130/A267, 122, 385, 386 ergänzt
- Tabellen: prüfbare Aussagen, Statusbilanz, Leseführer; Abschnitte „Was nicht mehr gilt“ und „Offene Brücken“ (Stand R147)
- Erweitert (2. Okt. 2026): neuer Abschnitt „Ikosaeder und goldener Schnitt: das φ-Skelett“ aus den Dokumenten über 300, die in der A-Serie noch fehlen (Dok. 293, 364, 367, 368, 370). A₅-Gewichte p₀ = θ = 2/9, p₁/p₂ = φ⁸, p₀/p₂ = 2φ⁴ [B]; m_τ/m_e = (74 + 1/45)φ⁸ = 3477,469 gegen PDG 3477,37 ± 0,18 (+3,0·10⁻⁵, 0,6σ) [K], so genau wie Koide; 74φ⁸ allein −5,3σ; Faktoren 74 und 1/45 beobachtet [S]; 37 kommt nicht aus dem Ikosaeder [B]; für m_μ/m_e kein φ-Weg auf diesem Niveau (30φ⁴ −0,55 %). Abgrenzung zur widerlegten φ-Massenleiter; Kurzfassung, prüfbare Aussagen, Statusbilanz, offene Brücken, Leseführer und Fazit ergänzt

- Neu formatiert (2. Okt. 2026), Inhalt unverändert: farbige Statusmarker, Kernformeln in Kästen, Leitlinien, zurückgenommene Ansprüche, Lesarten von ξ, v-Wege, „Was nicht mehr gilt“ und Leitplanken als Listen bzw. Tabelle, Higgs-Prüfung und Grenzen des φ-Wegs als Kästen, Zeilenfarben in den Tabellen

- HTML-Fassung (2. Okt. 2026): 2/html/384_FFGFT_Kurzfassung_{De,En}.html (eigenständig, Formeln als MathML), erzeugt mit 2/python/Dok384_Skripte/mk_384_docx_html.py aus der LaTeX-Quelle; die Word-Fassung liegt nicht im Repo (Skript mit --docx erzeugt sie als Vorlage für Google Docs)
- Abschnitt „Verwendung von KI-Werkzeugen“ ergänzt (De/En)
- Erweitert (2. Okt. 2026, abends): neuer Abschnitt „Resonanz als Grundgedanke: das Eulersche Tonnetz“ (Dok. 060, 189, 310, 315, 316, 328, 343, 358): Teilchen als Schwingungsmoden, Massenverhältnisse als Periodenverhältnisse, Harmonik und Galois als zwei Darstellungen eines Objekts (358 Satz D) [B]; Messwert als Kammerton (310); 1/ξ = 7500 = 2²·3·5⁴ als Tonnetz-Punkt (−2, −1, −4) [K]; sieben von neun Yukawa-Vorfaktoren 5-Limit, Ausnahmen 13 und 7 als Galois-Primen (358 Satz B) [B]; Massenleiter als logarithmische Resonanzskala mit Terz ξ^(1/3); Komma als Einbettungsfehler, im endlichen Körper kein Komma (358 Satz A) [B], ξ-Zyklus schließt nach 75 Umläufen mit Rotationszahl 74/75 (315) [B]; Kopplungsregime (328); Grenzen der harmonischen Lesart (316, 343). Zusammenfassung, Leseführer und Fazit ergänzt; PDF und HTML neu erzeugt
- Quantenmechanik ausgebaut (2. Okt. 2026, abends): deterministische Lesart in drei Punkten — Messung als Polübergang A(z,λ) = sgn(z − λ) statt Kollaps (Dok. 230, 175), Born-Regel als geometrischer Quotient (1+z)/2 nach Archimedes [B], Zufall epistemisch, Hidden-Measurement-Modell von Aerts als nächster Verwandter [Q]; Rauschen als ungeordnete Phase, Vakuumrauschen als Überlagerung deterministischer Harmonischer [S], deterministisch, aber nicht nachrechenbar (Dok. 183); Bell und Kochen–Specker schließen nur lokale bzw. nicht-kontextuelle Modelle aus. Neuer Absatz „Shor in der deterministischen Lesart“: Aufbereitung O(n³) gegen Transformation O(n²) als Resonanz (Dok. 176), Quantenrechner als Analogrechner mit QM-Präzision, Schwellentheorem bei Skalierung [S] (Dok. 343, Satz G′); bisheriger Satz „ein von Shor unterscheidbares Verfahren existiert nicht“ präzisiert: zurückgezogen ist nur das eigene T0/ξ-Verfahren (R65), nicht die deterministische Deutung desselben Algorithmus; Leseführer um 176, 183, 343 ergänzt
- Präzisiert (2. Okt. 2026, abends): deterministisch und nachrechenbar bis zur Rauschgrenze (Phasenfehler erreicht sie nach etwa π/(2ε) Schritten, Dok. 183), darüber keine Unterscheidung; wiederholte Messungen braucht die deterministische Lesart nicht, die probabilistische Auswertung stößt an denselben Boden mit natürlicher Skala ξ (Dok. 343, G′). Shor: Vorteil sitzt allein in der Periodenfindung, Aufbereitung (fester Faktor) und Fehlerkorrektur kosten auf Quantenhardware mehr als klassisch; netto entscheidet die Fehlerkorrektur bei Skalierung [S]; im erreichbaren Bereich faktorisiert ein klassischer Rechner ebenso schnell; mit ξ als Boden N_max ≈ 1/ξ = 7500 (13 Bit), Zeitvorteil verschwindet strukturell [S]
- Casimir und CMB: Hinweis auf Dok. 388 (T_CMB/m_e = (8π)^(1/4)ξ^(5/2), 0,12σ; T⁴ = 16 H₀ m_e³; L_ξ ohne CMB) [S]; Korpusumfang 001–388; Leseführer ergänzt
- Ergänzt (2. Okt. 2026, abends): vierter Punkt der deterministischen Lesart „Gatter sind geometrische Drehungen“ — Pauli-Matrizen als Rotationen auf dem Bloch-Zylinder, CNOT als geometrische Konditionierung, mit {H, T, CNOT} universell, jedes Gatter deterministisch und ohne Wiederholung nachbildbar bis zur Rauschgrenze (Dok. 230, 175); Shor-Absatz: alternative Rechenoperationen (optische bzw. Resonator-FT Dok. 176, analoge Matrixfaltung und Resonator-Einrasten Dok. 186, BAW-Ising-Maschine Dok. 362), alle mit demselben Auflösungsboden, Standard-QM-Rechnungen bleiben verwendbar; R65 präzisiert (zurückgezogen nur die Behauptung von Shor unterscheidbarer Ergebnisse); [X] hinter verneinten Sätzen entfernt, Legende: hinter einem verneinten Satz gilt [X] der verneinten Behauptung
- Statusmarker im QM-Abschnitt nach Prüfung der Quellen (2. Okt. 2026, abends): Polübergang und Born-Quotient [K] (pruef_230_zylinder_born.py, 9/9), Gatter als Drehungen [K] (neu nachgerechnet: exp(−iθn·σ/2) = Drehung R_n(θ), Pauli, Hadamard, CNOT als konditionierte Drehung in einem Lauf), Rückrechnung eines Zufallsphasen-Spektrums mit bekannten Phasen [K], Nachrechenbarkeit bis N_krit = π/(2ε) und Mittelung am Boden [S], Bell/Kochen–Specker [Q], Shor-Ressourcen [K] (Shor_Skripte/s2_grenzen.py); „95 % der Gatterkosten“ (aus einer Wiki-Quelle in Dok. 176, dort als [K] geführt) ersetzt durch den gerechneten Anteil 1 − 1/(n+1) = 99,95 % bei 2048 Bit [K]. Tabelle „Prüfbare Aussagen“: Zeilen m_τ aus Koide und a_τ mit ausgeschriebenen Fußnoten unter der Tabelle („offen (Fußnote 1)“: Koide-Wert 1776,97 MeV, 0,4σ, aber BESIII-Schwellenscan und Belle-II-Pseudomasse streuen um 0,18 MeV, das Doppelte der Unsicherheit, R113; „offen (Fußnote 2)“ zu a_τ (noch nicht gemessen, CMS 2024 −0,0042 < a_τ < 0,0046, Intervall 85-mal breiter als der Abstand FFGFT–SM, Entscheidung mit etwa hundertfach genauerer Messung, Belle II), Faktor 85 im Prüfskript nachgerechnet. Vorgemerkt: Dok. 175 hat weder Marker noch Prüfskript, Dok. 183 nur [S], Dok. 176 führt die 95 % als [K] ohne Rechnung
- Einordnung „Erklärung statt Präzision“ (2. Okt. 2026, abends): neuer erster Punkt unter „Was der Korpus heute nicht mehr behauptet“ (FFGFT ist keine Präzisionserweiterung des Standardmodells; wo dieses rechnet, dieselben Werte oder gemessene Anker, kein messbarer genauerer ξ-Zusatz, R142, Dok. 382; bei freien Parametern Struktur auf Prozent- bis Promille-Niveau); fünfte Leitlinie „Erklärung vor Präzision“; Fazit eröffnet mit „liefert Erklärungen, keine größere Genauigkeit als das Standardmodell“
- Neuer Unterabschnitt „Feldtheorie: Lagrange-Dichte, Moden-Operator, Schrödinger-Limes“ (2. Okt. 2026, abends; A075, A070, A142, Dok. 019, 129): Lagrangian ½(∂δm)² + εξ[…], Funktionen f(ϑ), k^{μν} offen [S]; T̃·m = 1 folgt nicht aus einer Variation (Dok. 129); Brückenformel ∫½(∂δm)² = ½⟨ψ|Φ²|ψ⟩ [B], am Torus-Beispiel nachgerechnet [K] — Massen als Eigenwerte, nicht als Lagrangian-Parameter; Schrödinger als Niederenergielimit über die Madelung-Zerlegung [Q], nachgerechnet [K]; Dirac über Clifford-Algebra; Gravitation mit konformer Kopplung und Γ = −∂m/m [K]; drei Stellen aus A075/A142 mit Vermerk (SM-Grenzfall nur skalar [S], a_e-Zusatz ausgeschlossen [X]); modifizierte Schrödinger-Gleichung: mit 𝒯/𝒯₀ = 1/Ω homogen, Amplitude folgt der lokalen Energiedichte (keine Wahrscheinlichkeit, Dok. 230), Phase im lokalen Takt = gravitative Rotverschiebung (Dok. 078) — die Gravitation ist enthalten [B][K]; Leseführer um Zeile „Feldtheorie“ ergänzt
- Vermerke vom 2. Okt. 2026 in den älteren Dokumenten zur Schrödinger-Gleichung und zum Lagrangian (De/En, mit Korrekturkasten wo vorhanden): zeitfeldabhängige Schrödinger-Formen in Dok. 004, 020, 037, 067, 095, 129, 131 — mit dimensionsbehaftetem T inhomogen, mit T/T₀ Phase im lokalen Takt und Amplitude als Energiedichte (keine Wahrscheinlichkeit, Dok. 230), also die gravitative Rotverschiebung; kein zusätzliches Feld, kein Graviton, die Gravitation zeigt sich als Wirkung in der Rotverschiebung, gelesen als Raumkrümmung, Massenänderung (Dok. 078) oder fraktale Wegverlängerung (Dok. 041); zusätzlich Dok. 067 Dimensionsprüfung unzutreffend, Dok. 095/131 V_T0 keine Energie, Dok. 095 Myon-Anomalie überholt (Dok. 382), Dok. 037 fraktale Terme spekulativ; Dok. 129 |ψ|² als Energiedichte; Dok. 202 Hinweis bei den Parallelableitungen; Dok. 067 a_e-Zusatz: 2,34·10⁻¹⁰ nur mit α = 1, physikalisch 1,7·10⁻¹², gegen Messung minus QED (+3,4(1,6)·10⁻¹³ Rb, −10,1(2,7)·10⁻¹³ Cs) 8,6σ bzw. 10σ, ausgeschlossen; Dok. 354 „enthält den SM-Lagrangian als Grenzfall“ nur QED-Teil der Leptonen

**Prüfskript:** 2/python/Dok384_Skripte/pruef_384_zusammenfassung.py — 118/118 PASS
**Register:** kein Eintrag.

---

## 1. Oktober 2026 — Dok. 385: Der Higgs-Vakuum-Weg zu ξ

### Dok. 385 — Herkunft, Formeln und Status einer Konsistenzprüfung (De/En, je 8 Seiten)

Anlass: Der ursprüngliche Weg zu den Zusammenhängen der FFGFT lief über Vakuum und Higgs-Feld; die Formel mit ε₀ wird anhand der Versionsgeschichte (Feb. 2025 bis heute) verfolgt und nachgerechnet.
- Formelkette 2025: 31.3. Faktor 16π³ mit r₀; 5.4. ξ = λ_h²v²/(16π³m_h²) (genannt 1,33·10⁻⁴, richtig 1,30·10⁻⁴) [B]; 6.4. Vakuumformel λ_h²v²e²/(64π⁴ε₀ħc m_h²) = 1; 18.4. Variante mit μ₀/ε₀; 25.5. ε₀ eliminiert (64π⁴ → 16π³); ab 1.6. Ableger 64π⁴ mit 1,04·10⁻⁵; 22.8.2026 Verkürzung in Dok. 320
- Vakuumformel ausgeschrieben = ξ_EFT·α [B]; SI-Wert 9,5·10⁻⁷ [K]; mit α = 1 genau ξ_EFT [B]; 64π⁴ = 16π³·4π, das 4π aus 4πε₀
- Heutiger Stand: ξ_EFT = m_h²/(64π³v²) = λ_h/(32π³) = 1,30·10⁻⁴, rund −2,3 % mit PDG 2024, Spanne −2,2 bis −2,4 %, −2,6 % nur mit gerundetem λ_h = 0,129 [K]; Konsistenzprüfung, Abweichung strukturell gedeutet [S] (R59)
- Nicht tragfähig [X]: Gleichsetzung mit 1 (β_T = 0,977), μ₀/ε₀-Variante (Dimension GeV⁴, ~4·10⁵), 64π⁴-Form 1,04·10⁻⁵, Verkürzung λ_h = m_h/v auf 1/(16π³) mit Iteration (läuft gegen 0); Verwechslung y = λ_h schon in Dok. 097
- Angeglichene Stellen (Vermerke 1. Okt. 2026): Dok. 006, 046, 049, 054, 061, 067, 068, 073, 175, 189, 310, 320, 354, A142 (De/En), Dok. 186 (Herkunft 64π⁴), OntologischeAequivalenz (De/En), T0-test (De/En) rechnet λ_h aus m_h und v (T0-test_En zusätzlich a_rad mit Faktor 15 statt 30 wie in der De-Fassung); Dok. 384 auf rund 2,3 % und Verweis auf Dok. 385

**Prüfskript:** 2/python/Dok385_Skripte/pruef_385_higgs_vakuum.py — 17/17 PASS
**Register:** kein Eintrag.

---

## 1. Oktober 2026 — Dok. 386: Wo α steckt

### Dok. 386 — Ladungseinheit, zwei Kugeln und ξ als Fläche (De/En, je 8 Seiten)

Anlass: Die FFGFT ist in ihrer Grundform verhältnisbasiert (natürliche Einheiten, α = 1, umdefinierte Ladung, ohne fraktale Korrektur); gefragt war, wohin α bei der Umdefinition wandert und welche geometrische Bedeutung es dort hat.
- Umdefinition: ħ = c = ε₀ = 1 → e² = 4πα; mit α = 1 ist e = √(4π), die Ladung wird über die volle Kugeloberfläche gemessen [B]; α = (e_hist/e_geo)², e_geo/e_hist = 11,706 [B]; α = 1 als Recheneinheit [Q] (A267)
- Geometrisches Bild: α = r_e/λ_C, a₀/λ_C = 1/α; Coulomb- und Compton-Kugel des Elektrons, α = 1 lässt sie zusammenfallen [B]; dasselbe 4π wie im Faktor 64π⁴ der Vakuumformel (Dok. 385)
- Verhältnisform der Brücke: ξE₀² = 1, also E₀² = 1/ξ = 7500 in T0-Einheiten [B]; geometrisch ξ = λ_e·λ_μ = r_e·λ_μ, die Fläche der Compton-Kugeln von Elektron und Myon [B]; 7500 = 100·75 ist dieselbe Zahl wie in der Rekursion (ξ₀ = 1/7500, Rotationszahl 74/75) [B]; r : λ_C : a₀ = α : 1 : α⁻¹ für jedes geladene Teilchen [B]; T0-Energieeinheit √(ξ m_e m_μ) = 84,85 keV [K]; SI-Gegenstück r_e·λ_μ = (ξ/K)(ħc/MeV)² (+1,7·10⁻⁴) [K]
- Gliederung: Grundform (natürliche Einheiten, Verhältnisse) vorne und ausgebaut, Übersetzung in SI als ein zusammengefasster Abschnitt
- SI-Brücke α_SI = ξ(E₀/1 MeV)²: verlangt Bezugsenergie 0,99992 MeV (korrigiert) bzw. 0,99323 MeV = √K_frak·MeV (nackt) [K]; Eigenschaft des Ankers (R135)
- Wo das MeV herkommt: 1 MeV = 10⁶ · 1,602176634·10⁻¹⁹ J, Zahlenfaktor = Zahlenwert von e aus der alten Ampere-Definition (μ₀ = 4π·10⁻⁷), also dieselbe historische Ladungseinheit, in der α steckt [Q]; Messweg m_e c² = 2 Ry/α² [B]; die SI-Brücke ist gleichbedeutend mit m_e/MeV = √(αK/(ξ m_μ/m_e)) = 0,51104 (+8·10⁻⁵) [K]; Lesart der zwei Kugeln: Compton-Kugel (nur Masse) nackt, Korrektur auf der Seite der Coulomb-Kugel bzw. der Einheit, ergibt 1 MeV bis auf 8·10⁻⁵ [S]; der Rest bleibt offen
- Fraktale Korrektur: Der von α verlangte Faktor zwischen nacktem und korrigiertem Weg (A130) ist das Quadrat der nackten Bezugsenergie in MeV, K_α = ξ m_e m_μ α⁻¹ = 0,98650 [B], 1,7·10⁻⁴ neben 74/75 [K]; in der Grundform ξE₀² = 1 kein Korrekturfaktor; K_frak tritt im α-Sektor nur in der SI-Übersetzung auf [K] (vgl. Dok. 122), sein Wert 74/75 stammt aus der Geometrie (A040, Rotationszahl der Rekursion); dieselbe Gleichung wie A130, keine neue Messung
- Vermerke (1. Okt. 2026), die Korrekturen stehen nur dort: Dok. 005 (E₀ = 1/ξ = 7500 GeV; Parameter, zwei Tabellenzeilen, Korrekturkasten; bisher ohne Vermerk), Dok. 032, 133, 165 (bestehende Vermerke zu E₀ = 1/ξ um E₀² = 1/ξ ergänzt), Dok. 013 (S_T0 per Konstruktion; Korrekturkasten), A130 (Lücke der beiden Wege = Quadrat der Bezugsenergie), jeweils De/En; Dok. 384 stellt die Grundform α = 1, E₀² = 1/ξ voran und nennt die Bezugsenergie (Prüfskript 79/79)

**Prüfskript:** 2/python/Dok386_Skripte/pruef_386_alpha_geometrie.py — 25/25 PASS
**Register:** kein Eintrag (Vermerke direkt in den betroffenen Dokumenten).

---

## 2. Oktober 2026 — Dok. 387: Die Abweichungen im Überblick

### Dok. 387 — Verhältnisse, SI-Übersetzung und Korrekturgrößen (De/En, je 8 Seiten)

Anlass: Alle Restabweichungen an einer Stelle festhalten, getrennt nach Grundform (Verhältnisse in natürlichen Einheiten, α = 1) und SI-Übersetzung, jeweils mit Messwert und Unsicherheit; dazu die Korrekturgrößen und ihre Zusammenhänge.
- Verhältnisse: m_μ/m_e +0,52 %, m_τ/m_μ +1,03 % bei Messfehlern 10⁻⁸ und 10⁻⁵, also echte Reste der Leiter [K]; Koide −0,017 ξ (0,4σ); v/E_P −0,23 %; β_T = 0,977 (Messfehler 0,18 %); Δm²-Verhältnis −1,4 % (0,5σ); θ₁₃ 0,4σ; M_W 3,8σ; m_h 1,7σ; m_t 0,6σ; λ_CKM 1,5σ
- SI-Übersetzung: α⁻¹ +1,7·10⁻⁴ = Abstand m_e m_μ gegen 54 MeV² (Galois 3700/27 auf 7,6 ppm) [K]; Kette e −1,32 % (= K_frak − 1 bis auf 1,6·10⁻⁴), μ −0,80 %, τ +0,22 % [K]; v aus der Leiter nackt +1,10 %, mit K −0,25 %
- β_T: schon in den frühesten Dokumenten (März/April 2025) β_T = 1 neben α = 1 mit kleiner Abweichung (r₀ ≈ ℓ_P/7519); heute 0,977, mit FFGFT-eigenem v 0,982, mit nacktem v 0,956 [K]; Rest nicht hergeleitet [S]
- K_frak-Varianten: 74/75 einzige mit ganzer Umlaufzahl, Galois auf 7,6 ppm [K]; (1−ξ)¹⁰⁰, exp, 1/(1+100ξ) überall schlechter; 1 − ψ′(75) halbiert den α-Rest, verliert die ganze Umlaufzahl
- Faktor 10 in v/E_P: an den Messwert angepasst (Feb. 2026); 8πG-Lesart nicht tragfähig wegen Dok. 374/376 [X]; mit nacktem v der Leiter wird er zu 10 K_frak ≈ π² [S]
- Messgenauigkeit: für Leptonen, α, v/E_P und die SI-Kette nur minimaler Beitrag; begrenzend bei m_h, m_t, M_W, Neutrinos und Mischungswinkeln
- Vermerke (2. Okt. 2026): Faktor 10 in Dok. 149, 150, 383, 041, 372 (De/En) und Dok. 384 auf „angepasst, mit nacktem v 10 K_frak ≈ π²“ (Dok. 387)

**Prüfskript:** 2/python/Dok387_Skripte/pruef_387_abweichungen.py — 27/27 PASS
**Register:** kein Eintrag (Vermerke direkt in den betroffenen Dokumenten).

---

## 2. Oktober 2026 — Dok. 388: Die CMB-Temperatur in der Grundform

### Dok. 388 — eV-Relation, Verhältnis zur Elektronenmasse und die H₀-Formen (De/En, je 8 Seiten)

Anlass: Die Casimir-CMB-Verbindung ist eine Identität, weil L_ξ nur über T_CMB festgelegt ist (R136). Alle Wege, T_CMB ohne diese Zirkularität aus ξ zu gewinnen, werden in der Grundform (natürliche Einheiten, α = 1, ein Anker m_e) gegenübergestellt.
- eV-Relation (P11): (16/9) ξ (1 − 275ξ/4) eV trifft auf 2·10⁻⁶ [K], gilt aber nur in eV; in meV, K oder m_e liegt sie um Größenordnungen daneben; die Umdefinition von α ändert Energien nicht [B]; das eV ist gesetzt (Volt 1881, exakt seit 20. Mai 2019) [Q]; verlangter Koeffizient 68,766, 275/4 nächster Bruch mit Nenner 4; Einstufung nach R137 (i) bleibt [S]
- Andere Bezugsenergien: u = √ξ E₀ = 84,85 keV und α² m_e geben keinen glatten Vorfaktor
- Grundform: T_CMB/m_e = K ξ^(5/2), K = 2,23897 [K]; Kandidat K = (8π)^(1/4), +0,0025 %, 0,12σ FIRAS [S]; Zufallsprüfung über 3370 Ausdrücke: 3 Treffer, 1,6 erwartet; bei p, q ≤ 10 einziger Treffer, 0,2 erwartet
- Folgerungen: T_CMB⁴ = 16 H₀ m_e³ [B], daraus H₀ = 66,81 ± 0,06 km/s/Mpc (1,2σ zu Planck); Ω_γ = (4096/10125) ξ [B]; L_ξ = (15/8π³)^(1/4) ξ^(−9/4) λ̄_e = 100,24 μm ohne T_CMB [K]
- H₀-Formen: (π/2) ξ¹⁰ m_e passt (0,1σ in T), E₀ ξ^(41/4) liegt 11σ bzw. 20σ daneben [X], sofern der Kandidat gilt; keine unabhängige Bestätigung des Exponenten 10
- Offen: Vorfaktor (8π)^(1/4), Exponent 10 und π/2 (P20), warum Ω_γ ein fester Bruchteil von ξ ist

**Prüfskript:** 2/python/Dok388_Skripte/pruef_388_cmb_grundform.py — 27/27 PASS
**Register:** kein Eintrag.

---

## 6. Oktober 2026 — Dok. 389: Parabelflug, Trägheit und die Darstellungen der Gravitation

### Dok. 389 — Freier Fall, Gegenbahn, Licht und Horizont in der Zeit-Masse-Dualität (De/En, je 9 Seiten)

Anlass: die eingehende Frage zum Parabelflug — was das Gewicht ist, wenn es im freien Fall verschwindet — und die alternative Sicht der Gravitation als Massen- bzw. Taktänderung und fraktale Wegverlängerung statt Raumkrümmung.
- Uhr im Potential: ω = ω₀√g₀₀, m(x) = m₀√g₀₀ ist die Killing-Energie, g₀₀ = (m/m₀)² [B]; Trägheit als Gegenbahn a_Träg = −c²∇ln λ₄ = −a_Fall [B]; Poisson für das Massenfeld ∇²ln m = 4πGρ/c², außen c²∂²ᵣln m = −2GM/r³ [B]; isotrope ART g_ij = (1−2Φ/c²)δ_ij: ℓ_koord = ℓ(1+Φ/c²), λ₄,koord = λ₄(1−Φ/c²), räumlicher Brechungsanteil −Φ/c² [B]
- Freier Fall: L = −m(x)c²√(1−v²/c²) mit m = m₀ e^(Φ/c²) gibt a = −c²∇ln m = c²∇ln λ₄ = −∇Φ [B]; g/c² = 1,09·10⁻¹⁶ pro Meter = Uhrengang pro Meter [K]; Vorzeichen durch die Rotverschiebung festgelegt (Pound–Rebka 1,05 ± 0,10) [K]
- Gewicht als Gegenbahn: Die Ruhe-Weltlinie ist nicht stationär, der Rest −m g muss vom Boden ausgeglichen werden; im Parabelflug entfällt die Abweichung [B]
- Gezeiten: Hesse-Matrix von Φ, Eigenwerte (−2, 1, 1) GM/r³, nicht wegtransformierbar [B]
- Drei Darstellungen (Raumkrümmung, Massen-/Taktänderung, fraktale Wegverlängerung) als mathematische Modelle ohne ontologische Aussage, Mischformen zulässig; für Licht Takt und Weg komplementäre Hälften: konform flach 0, nur Takt 0,875″, beide 1,751″ und γ = 1 (Dok. 308) [K]; die konforme Kopplung der Materiefelder (A142) lässt Licht unberührt [B]
- Periheldrehung: logarithmische Form ergibt β = 1 und mit γ = 1 den ART-Wert 42,98″/Jh. [K]; lineare Form 7/6 (50,1″), Nordström −1/6; die logarithmische Form ist gesetzt [S]
- Horizont: statischer Beobachter E/√(1−r_s/r) divergiert, T₀ schneidet bei ρ_min = 2 r_s ξ E/E_P ab; frei fallend E/2, endlich [B]; T₀ betrifft den Vergleich, nicht den Durchgang (wie Dok. 306)
- Namensklärung M_coll = m_P/√2 gegen m_P/ξ; m_char·G = ξ²/4 (R58, A142) gegen mitlaufendes G (Dok. 350); keine eigene Quantisierung der Gravitation (R58, A142)
- Vermerk (6. Okt. 2026) in A142 (De/En): konforme Kopplung und Licht; Prüfskript a142_gravitation_lagrange.py 18/18
- Dok. 384 (De/En): Darstellungen mit Takt und Weg (Dok. 308, 389), m_char in m·G = ξ²/4, Lichtablenkung mit Mechanismus und Periheldrehung, konforme Kopplung und Licht; Prüfskript 121/121
- Prüfskript ffgft_308_p36_stufeB1_faktor2_fe.py lief unter Python 3.11 nicht (Backslash im f-String), behoben; Ergebnis unverändert 0,875″ / 0,875″ / 1,750″

**Prüfskript:** 2/python/Dok389_Skripte/pruef_389_parabelflug.py — 34/34 PASS
**Register:** kein Eintrag (Vermerke direkt in den betroffenen Dokumenten).

---

## 6. Oktober 2026 — Bereinigung, Block 1: Dok. 001–052

### Fassung ohne Korrekturvermerke (De/En)

Anlass: v1.4.4 ist die letzte Fassung mit datierten Korrekturvermerken (Vermerk in Dok. 190, Vorbemerkung). Ab jetzt enthalten die Dokumente nur noch die korrigierte letzte Fassung; Nachweis der Korrekturen sind Dok. 190 und v1.4.4.
- Bereinigt (je De/En, PDFs neu): Dok. 001, 001a, 002, 003, 004, 005, 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016, 018 (Rev. 10, 11, 12), 019, 020, 021, 022, 023, 023a (Teil 2, Video), 023b, 024, 025, 026, 028, 030, 032, 033, 034, 035, 036, 037, 039, 040, 041, 042, 043, 044, 046, 047, 049, 051, 052
- Korrekturkästen entfernt, Vermerke aufgelöst: Der Text trifft die korrigierte Aussage selbst; widerlegte Aussagen sind so umgeschrieben, dass nur noch steht, was gilt; Abstracts, Überschriften, Tabellen und Fazits angepasst; Registerverweise, die nur die Korrektur belegten, entfernt
- Ältere datierte Nachträge mit aufgelöst: 006 (Neutrinoteil gekürzt, maßgeblich Dok. 340), 007 (Anschluss an Dok. 340), 024 (Kryptographie-Behauptungen gestrichen), 025 und 041 (achromatische Rotverschiebung); Stellen ohne eigenen Vermerk, die einer belegten Korrektur widersprachen, angeglichen (u. a. 018 K_frak nicht in der Leiter, 023/023a/035 kein lokaler Realismus, 013 Anker für SI-Absolutwerte); Videoverweise 023a/023b (Veritasium) und 023a Teil 2 (Richard Behiel) richtiggestellt
- Korpusweite Prüfskripte unverändert (378: 26/26, 377: 20/20, 320/322 bestanden, Maxwell 6/8 wie vorher)

**Register:** kein Eintrag.

---

## 6. Oktober 2026 — Bereinigung, Block 2: Dok. 053–150

### Fassung ohne Korrekturvermerke (De/En)

- Bereinigt (je De/En, PDFs neu): Dok. 053, 054 (nur De-PDF), 055, 056, 057, 059, 060, 061, 062, 063, 064, 066, 067, 068, 070, 073, 074, 077, 078, 080, 081, 083, 086, 089, 091, 093, 095, 097, 101, 105, 114, 116, 122, 124, 127, 129, 131, 132, 133, 134, 137, 141, 143, 144, 145, 146, 147, 148, 149, 150
- Korrekturkästen, Vermerke, „Hinweis zum Korpusstand“ und ältere Nachträge aufgelöst; korpusweit gültige Korrekturen aus Dok. 190 auch dort angewandt, wo der Eintrag das Dokument nicht nennt: achromatische Rotverschiebung (K6; u. a. 053, 061, 063, 066, 067, 068, 081, 146), H₀ kalibriert, Form mit Exponent 10 (P39, R137, Dok. 388; 064), α als Eigenschaft des Ankers E₀ (R135; 056, 070, 086), Casimir-CMB-Verhältnis als Identität (R136; 061, 063, 086, 091), G-Präzision (R141), keine Lokalität durch die ξ-Dämpfung (R142; 074, 147), Ordnungssuche statt ξ-Resonanz (R65; 057, 147), g−2 nach Dok. 382 (u. a. 053, 059, 061, 070, 081, 095), Begründung des ewigen Universums nach Dok. 306 statt Heisenberg (R50; 061, 063)
- Korpusweite Prüfskripte unverändert

**Register:** kein Eintrag.

---

## 6. Oktober 2026 — Bereinigung, Block 3: Dok. 152–241

### Fassung ohne Korrekturvermerke (De/En)

- Bereinigt (je De/En, PDFs neu): Dok. 152, 153, 154, 155, 156, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 172, 173, 174, 175, 178, 180, 181, 182, 183, 184, 185 (Zeit-Einbettungspreis; Dialog nur De, ohne PDF), 186 (Photonik-Analyse; Korrekturen nur De, ohne PDF), 187, 188, 189, 191, 192, 193, 201, 202, 203, 204, 205, 206, 207, 210, 230, 231, 232, 241
- Korrekturkästen, Vermerke und datierte Nachträge aufgelöst; korpusweite Korrekturen aus Dok. 190 auch ohne eigenen Vermerk angewandt: α als Eigenschaft des Ankers E₀ (R135), G-Präzision (R141), H₀ und Exponent 10 bzw. 41/4 kalibriert (P39, R137), Casimir-CMB-Identität (R136), keine Lokalität durch die ξ-Dämpfung und QND kein Determinismusbeweis (R142), ξ_Higgs kein Zweitparameter (R61), r_i als Setzungen (R138), achromatische Rotverschiebung (K6), g−2 nach Dok. 382, kein eigenes ξ-Faktorisierungsverfahren (R65)
- Größere Umbauten: 159 (Vakuumenergie nicht durch ξ konvergent), 167 (Δn = √3 ξ^(1/2) gilt nicht; Dokument als Prüfung umformuliert, Wrapper-Untertitel angepasst), 175 (QND, IBM-Läufe, Zwei-ξ-Abschnitt), 182 (R_H als Hubble-Länge statt Größe des Universums, P36), 186/187 (f₀ = 1/t₀ statt ξ als Frequenz; B-Meson-Deutung gilt nicht)
- Offen gemeldet, nicht geändert: Wrapper-Titel 182 („Maximale Größe des Universums aus xi“), B-Meson-Vorhersage in 187, CHSH-Form QM-5 in 202, Δp = 1/3 in 158 und 192
- Korpusweite Prüfskripte unverändert (378: 26/26, 377: 20/20); 180: 16/16, 230: 9/9

**Register:** kein Eintrag.

---

## 6. Oktober 2026 — Bereinigung, Block 4: Dok. 243–310

### Fassung ohne Korrekturvermerke (De/En)

- Bereinigt (je De/En, PDFs neu): Dok. 243, 244, 245, 246, 247, 250, 251, 253, 257 (ohne PDF), 258, 259, 261, 262, 263, 267, 268, 270, 274, 276, 279, 281, 282, 284, 285, 286, 287, 288, 290, 291, 292, 293, 295, 296, 297, 299, 301, 304, 306, 307 (Quelle; PDF siehe unten), 308, 309, 310
- Korrekturkästen, Vermerke und datierte Nachträge aufgelöst; korpusweite Korrekturen aus Dok. 190 auch ohne eigenen Vermerk angewandt (R135, R136, R137/P39, R138, R139, R141, R142, R65, R71, Dok. 382)
- Größere Umbauten: 243 (Landauer-Vorhersage für Torus-Chips gilt nicht; Abschnitt als Analogie), 259 (Polynomabschnitt neu: Normprodukt vom Grad 72), 268 (Faktor 3 als Setzung, Retrodiktion), 291/293 (K_frak-Steigung und Leak (7−3φ)/9 nicht verträglich), 308 (Bullet Cluster offen, Spiralgalaxien offen; Lichtablenkung unverändert)
- Wrapper 308, 309, 310 binden jetzt die Quelldatei ein (vorher veraltete Volltextkopien); Wrapper 307 ist weiterhin eine eigenständige ältere Fassung mit Literaturverzeichnis und wurde nicht umgestellt
- Prüfskripte: 263 7/7, 267 14/14, 268 8/8, 276 3/3, 282 6/6, 285 19/19, 286 12/12, 288 5/5, 308 C1 3/3; übrige laufen fehlerfrei ohne Zählung

**Register:** kein Eintrag.


---

## 6. Oktober 2026 — Bereinigung, Block 5: Dok. 311–389

### Fassung ohne Korrekturvermerke (De/En)

- Bereinigt (je De/En, PDFs neu): Dok. 311, 312, 313, 314, 315, 316, 317, 318, 319, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 333, 334, 335, 336, 337, 338, 339, 340, 341, 342, 343, 344, 345, 346, 347, 348, 349, 350, 351, 352, 353, 354, 355, 356, 357, 358, 359, 360, 363, 364, 365, 366, 367, 368, 369, 370, 371, 372, 373, 374, 375, 376, 377, 378, 381, 382, 383, 384, 385, 386, 387, 388, 389
- Korrekturkästen, Vermerke und datierte Nachträge aufgelöst; korpusweite Korrekturen aus Dok. 190 auch ohne eigenen Vermerk angewandt (R135, R136, R137/P39, R138, R139, R141, R142, R65, R71, Dok. 382)
- Titelkorrekturen und strukturelle Fixes: Fehlende `\title`-Blöcke in Wrapper 016, 046, 116 ergänzt; fehlende `\documentclass`-Zeile in Wrapper 252 De/En ergänzt; „Revolution" aus Titeln/Überschriften entfernt (Dok. 046, 053, 062, 086, 122, 183); doppelter Titelblock und `\tableofcontents` aus Ch-Dateien 187, 188, 189 entfernt; Wrapper-Titel für 187, 188, 189 auf Volltitel gesetzt
- Größere Umbauten: 349 (SU(2)_L-Chiralität: Sätze A neu gefasst, Sätze B–E als ungestützt markiert); Wrapper 311/312/313 sind ältere eigenständige Fassungen ohne Literatur, wurden so gemeldet
- 384 De/En: datierter Inline-Vermerk zu $f = 1/\xi$ in Fließtext aufgelöst; Querverweise auf Vermerke in anderen Dokumenten auf normale Dokumentreferenzen umgestellt
- 389 De/En: Querverweise auf Vermerke in Dok. 143 und A142 auf Dokumentreferenzen umgestellt
- Vermerke zur KI-Assistenz (`\section*{Vermerk zur Verwendung von KI-Assistenz}`) bleiben als methodische Angaben erhalten — dies sind keine Korrekturschilder
- Prüfskripte: 384 121/121, 389 34/34; 341 Z₃-Skript 9/9; übrige laufen fehlerfrei

**Register:** kein Eintrag.

---

## 6. Oktober 2026 — Bereinigung, A-Serie: A010–A284

### Fassung ohne Korrekturvermerke (De/En)

- Bereinigt (je De/En, PDFs neu): A010, A015, A020, A030, A040, A050, A070, A075, A080, A110, A120, A130, A138, A142, A145, A150, A155, A165, A180, A220, A230, A250, A260, A261, A263, A264, A265, A266, A267, A270, A271, A272, A273, A280, A283, A284
- Datierte `\textit{(Vermerk vom …)}`- und `\textit{(Korrigiert am …)}`-Inline-Notizen aufgelöst; Inhalt der Vermerke als regulärer Text integriert, Datumszeile entfernt; keine tcolorbox-Korrekturkästen in der A-Serie vorhanden
- Inhaltliche Integrationen u. a.: A010 (E₀ als SI-Kalibrierwert, geometrisches Mittel ungeeignet), A015 (κ=7 als Zerlegungswahl, nicht erzwungen; Casimir-Bestätigung des Faktors 4/3 gestrichen), A020 (kristallographische Restriktion nur 2D/3D), A050 (Defektasymmetrie 1/75 vs. 1/74), A070 (f(k_t) als periodische Funktion der Zeitwicklung), A075 (l als Zählindex der transversalen Anregungsstufe, nicht geometrischer Betrag; ξ→0 gilt nur für Skalarfeld δm), A080 (K_frak wirkt auf α⁻¹, quadratisch im Skalenfaktor), A110 (Tabellenwerte schon korrekt im Haupttext), A120 (Leck (7−3φ)/9 ≈ 3,5σ inkompatibel mit δ*, als offener Punkt benannt), A130 (Weg-2-Formel aus A080 entfernt), A138 (f = 1/ξ = 7500 Grundwindungszahl, keine Frequenz), A142 (Maxwell konform invariant in 4D; T/T₀ statt T für Homogenität; g−2-Schleifenkorrektur durch Messung ausgeschlossen), A145 (E_char hebt sich in G auf; C_conv ist SI-Umrechnung der Ein-Anker-Kette), A150 (Up-Typ-Quarks folgen keiner rekursiven Formel; lineare Resonanzleiter mit Schrittweite 1/3), A155 (π⁰-Auswertung: Wahlabhängigkeit von n_eff als reguläre Anmerkung), A165 (6 Inline-Notizen zu Notation, Pisot/Weyl, k-Schranken, Δ-Spalte aufgelöst), A230 (κ=4 als Eintrittspunkt), A260 (3 Energiedichte-/Tabellen-Korrekturen), A261 (Skalenhierarchie, E₀, α-Kette, K_frak), A265 (H₀=ξc/ℓ integriert; Weg-2 gestrichen), A266 (G-Rückrechnung ×ℏc⁵; f als Grundwindungszahl), A283 (Ω_r 0,0096→0,0098), A284 (f(n,l,j)-Bezeichnung, Tsirelson-Klarstellung)
- Prüfskripte: a142 18/18, a271 10/10, a273 16/16, a150 BESTANDEN, a155 BESTANDEN, a165 BESTANDEN, a180 BESTANDEN, a220 BESTANDEN, a260 BESTANDEN, a261 BESTANDEN, a263 BESTANDEN, a264–a270 BESTANDEN; Dok. 190-Abgleich: 0 Abweichungen (144/144 Einträge)

**Register:** kein Eintrag.

---

## 8. Oktober 2026 — v1.4.5: HTML-Seiten, deterministischer Simulator und Gesamtausgabe in acht Bänden

### Release v1.4.5 — erste Fassung ohne Korrekturvermerke

Anlass: Mit den Bereinigungsblöcken vom 6. Oktober enthalten alle Dokumente nur noch die korrigierte letzte Fassung. v1.4.5 fasst das mit den seither erfolgten Arbeiten zusammen; Release Notes: [`RELEASE_NOTES_v1_4_5_De.md`](release_notes_sicherung/RELEASE_NOTES_v1_4_5_De.md) · [Release v1.4.5 auf GitHub](https://github.com/jpascher/T0-Time-Mass-Duality/releases/tag/v1.4.5).

- **Dok. 006, 073, 382** (De/En, PDFs neu): Korrekturen nach R149 — 382 mit k_geom aus Dok. 018 (Rev. 12), Verhältnis-Linie unberührt; 006 Quarkvergleich auf PDG 2024 umgestellt (wie Dok. 384), Quark-Vorfaktoren aus Messwerten **[S]**; 073 Simulationsparameter σ statt ξ_num. Prüfskript `2/python/Dok382_Skripte/pruef_382_myon_g2_stand.py` 21/21
- **Dok. 384** (De/En, PDF und HTML neu): Registerstand R149; Prüfskript 121/121
- **HTML-Seiten** unter `2/html/`, `rsa/`, `sig/`: auf den Korpusstand gebracht (Status wie Dok. 384, Statusmarker mit Legende, α = 1 als Heaviside-Lorentz-Einheiten); Startseite mit unveränderter Überschrift; Diagramme `rsa/diagrams/t0_framework_{de,en}.mmd` neu erzeugt
- **Quantensimulator** `2/html/quantum_simulator_deterministic.html` neu aufgebaut nach der Messregel A(z, λ) = sgn(z − λ) aus Dok. 230; neue Hilfeseite `quantum_help_guide.html`; `step_by_step_modules_bilingual.html` überarbeitet
- **Shor-/Faktorisierungswerkzeuge** ein zweites Mal geprüft: Rechen- und Programmfehler behoben, Beschreibung als klassische Simulation der Ordnungssuche (R65)
- **Gesamtausgabe** (KDP, Band 1–8, De/En, Paperback und Hardcover): Innenteile von Band 1, 2, 5, 6 und 8 unter `2/pdf/buecher/` neu gebaut; Dok. 190 nicht mehr in Band 5 abgedruckt, Einleitungen von Band 5 und 6 verweisen auf das laufende Register im Repository; Umschläge Band 5 (De/En) mit neuer Rückenbreite und angepasstem Rückseitentext
- Dok. 190-Abgleich: 0 Abweichungen (146/146 Einträge, Registerstand R149)

**Register:** R148 und R149 (in Dok. 190).

---

## 9. Oktober 2026 — Dok. 390: Lose Puzzleteile

### Dok. 390 — Kaluza-Klein und andere etablierte Bausteine der Zeit-Masse-Dualität (De/En, je 11 Seiten)

Anlass: die Frage im einführenden Gespräch der Website, ob $\tilde T\cdot m=1$ nicht nach Kaluza-Klein klinge, und die Frage, warum die bekannte Dualität von Masse und Zeit nicht zu Ende gedacht wurde. Das Dokument ordnet elf etablierte Bausteine ein und hält zu jedem fest, was er bereits enthielt, welches Stück fehlte und wo er sich im Korpus einfügt. Die Geschichte des Einstein-Falls steht in Dok. 312 und wird nur zitiert.

Kaluza-Klein liefert die kompakte Richtung mit $m_n\propto n/R$; im Korpus ist $\tilde T\cdot m=1$ die Kaluza-Klein-Relation der zeitartigen vierten Torusrichtung ohne freien Radius und ohne zusätzlichen Turm (Dok. 330, 270, 307, 231, 311, 318). De Broglies innere Uhr und die Compton-Uhr von 2013 stehen hinter $\lambda_4\cdot m=2\pi$ (Dok. 312, 314). Die Zitterbewegung (Schrödinger, Hestenes) wird als Parallele eingeordnet, ohne Identifikation mit $S^1_m$ **[S]**. Paulis Einwand trifft eine kompakte Zeit nicht (Dok. 307, 334); die relationalen Ansätze nehmen die Zeit heraus statt hinein (Dok. 307). Wigners Masse als Casimir-Label, der Casimir-Wert $4/3$ der $SU(3)$ mit $\xi=C_2/N_{\mathrm{Fourier}}$ (Dok. 324: Formel **[B]**, Modenzahl **[K]**) und die Heaviside-Lorentz-Einheiten mit $\alpha=1$ als Einheitenwahl (Dok. 365; Übereinstimmung von 137 am Anker $E_0$, Dok. 338) bilden die zweite Gruppe. Die dritte sind Orbifold-Kompaktifizierung (Dixon–Harvey–Vafa–Witten; $T^4/\mathbb{Z}_3$ auf $D_4$ als **[SETZUNG]**, R131), endliche Körper mit Frobenius (Dok. 336, 346, 348 **[B]**, 338 **[K]**; Hyperladung offen nach R146) und die Koide-Formel ($\theta=2/9$ **[B]**, Amplitude $\sqrt2$ **[S]** nach Dok. 353, exaktes Paar für $m_\mu/m_e$ ausgeschlossen nach Dok. 369).

Ergebnis: Die Teile lagen in verschiedenen Fächern, galten als Werkzeug oder Kuriosität, und zwei Weichen (Paulis Einwand, räumliche statt zeitliche Kompaktifizierung) standen falsch. Die Bausteine waren nicht Grundlage der FFGFT: Die Theorie entstand unabhängig aus $\tilde T\cdot m=1$, die Literaturstellen wurden erst nachträglich gefunden und fügen sich ein (Abschnitt „Zur Reihenfolge“). Die Abgrenzung aus Dok. 342/343 gilt: Herleitungsanspruch nur für einfache, konventionsfreie Verhältnisse; $\Lambda_{\mathrm{QCD}}$ und andere schemaabhängige Größen sind ausgenommen.

Koide-Abschnitt ergänzt um die 45°-Lesart nach Foot (1994) als nachträglich gefundenes Puzzleteil; im Korpus ist das die Gleichverteilung der Massensumme auf die symmetrische Mode und das nicht-triviale Paar (Dok. 353, **[B]**). Die Amplitude $\sqrt2$ ist nach R150 in Dok. 353 und 367 als Setzung mit richtigem Wert geführt **[S]**; der frühere Widerspruch zwischen Dok. 367 und 353 ist damit bereinigt.

**Prüfskript:** 2/python/Dok390_Skripte/pruef_390_puzzleteile.py — 59/59 PASS (48 Fundstellen-Prüfungen in den Kapiteldateien, 11 Zahlenwerte)
**Register:** kein Eintrag.

---

## 9. Oktober 2026 — Dok. 391: Lose Puzzleteile II: Kosmologie

### Dok. 391 — Rotverschiebung, Skalen und die Grenze des kosmischen Sektors (De 10 / En 9 Seiten)

Anlass: Fortsetzung von Dok. 390 für die Kosmologie. Acht etablierte Bausteine werden eingeordnet, jeweils mit dem, was sie enthielten, was fehlte und wo sie sich im Korpus einfügen. Wie in Dok. 390 waren die Bausteine nicht Grundlage der FFGFT; die Literaturstellen wurden nachträglich gefunden. Anders als in der Teilchenphysik liegt der kosmische Sektor außerhalb des Herleitungsanspruchs: $H_0$ ist kalibriert, der Exponent 10 ist **[SETZUNG]** (P20), das Standardmodell leitet den Sektor ebenso wenig her (P39). Die Bausteine zeigen deshalb Lesarten, keine Herleitungen.

Rotverschiebung ohne Expansion: Zwickys Ermüdung des Lichts scheiterte an der Zeitdehnung; mit $\tilde T\cdot m=1$ werden Wellenlänge und Uhrentakt gemeinsam gebucht, Zeitdehnung $(1+z)$ für alle $z$ **[B]** (R128, Dok. 312). Hoyle–Narlikar und Wetterichs Universum ohne Expansion: Äquivalenz von Expansion und Massenlauf **[K]** (Dok. 312, Entartung Dok. 267), mit der Grenze „möglich und beobachtungsgleich, nicht bewiesen richtig“. Einsteins statisches Universum und Steady State: Träger ohne Rand, „Anfang“ als Antipode des Zeitzyklus **[K]** mit P20-Kalibrierung (Dok. 313); offen bleibt die Periodizität als Randbedingung.

Skalen: Diracs große Zahlen als $\xi$-Verhältnis zweier Skalen (P20, P39), im Korpus bisher nicht genannt **[S]**; Hubble-Länge als Maximalskala, kein Expansionshorizont (Dok. 182, 365); Milgroms $a_0=cH_0/(2\pi)$ **[K]** (Dok. 365) mit Querverankerung (Dok. 309) und Interpolationsformel aus der Unruh-Kopplung **[K]/[S]** (Dok. 308).

Grenze: Vakuumenergie und $\Lambda$ passen bisher nicht (R136 **[S]**, R137 **[X]**; $\Lambda$ als Lesart-Artefakt nach Dok. 308). Die Hintergrundstrahlung fügt sich nur als Kandidat ein: $T_{\mathrm{CMB}}/m_e=(8\pi)^{1/4}\xi^{5/2}$ aus Dok. 388 **[S]**, Zufall nicht ausgeschlossen; $T(z)$ aus Dok. 039 **[X]**, Faktor 3 der Peak-Folge gesetzt (R139).

**Prüfskript:** 2/python/Dok391_Skripte/pruef_391_kosmologie.py — 51/51 PASS (37 Fundstellen-Prüfungen in den Kapiteldateien, 14 Konsistenzprüfungen der Zahlen)
**Register:** kein Eintrag.

---

## 11. Oktober 2026 — Dok. 392: Wo die Darstellungen der Gravitation sich trennen

### Dok. 392 — Massenlesart, Weyl-Anteil und die Grenzen der Gleichwertigkeit (De 13 / En 13 Seiten)

Anlass: die Frage, ob Raumkrümmung, Massen- bzw. Taktänderung und fraktale Wegverlängerung, die Dok. 389 als gleichwertige Darstellungen führt, über das statische Schwachfeld hinaus gleich gültig sind. Das Dokument rechnet beide Seiten: was eine Darstellung ausschließt und was für die Massenlesart spricht.

Die zeitliche Hälfte $g_{00}=(m/m_0)^2$ ist in jeder zugelassenen Darstellung enthalten und trägt allein Fall, Rotverschiebung und Uhrengang (Pound-Rebka, optische Uhren, GPS, Gravity Probe A, Galileo) **[K]**. Im Schwachfeld bleiben nur Raumkrümmung und Takt mit exponentieller Massenform plus Wegverlängerung ($\gamma=\beta=1$); die Massenänderung allein scheitert auch an der geodätischen Präzession von Gravity Probe B, also ohne Licht, die lineare Massenform an Merkur und unabhängig am Mondlaser **[X]**. Mischformen sind zulässig, wenn Krümmungs- und Weganteil der räumlichen Hälfte zusammen eins ergeben **[K]**.

Kernergebnis: Reine Massenvariation ist eine konforme Skalierung des flachen Raums, ihr Weyl-Tensor verschwindet **[B]**. Das flache Friedmann-Universum ist ebenfalls konform flach **[B]**; dort ist die Massenlesart exakt und besteht Lichtkurven, CMB-Temperatur und Tolman-Test, während reine Wegverlängerung am Photon an allen dreien scheitert **[K]**. Das Feld eines Sterns trägt Weyl-Krümmung, $C_{trtr}=-2GM/r^3$ = Gezeitenterm **[B]**, und verlangt Eigenmaßstäbe mit umgekehrtem Vorzeichen zur Compton-Länge **[B]**. Rotierende Massen verlangen in der flachen Darstellung ein mitgeführtes Vektorfeld $\vec u=\vec J\times\vec x/(2Mr^2)$ (Erde etwa 77 m/s am Äquator) **[B]/[K]**, Gravitationswellen einen Tensoranteil **[S]**. Die Massenlesart ist damit die vollständige Darstellung des konform flachen Anteils; der Weyl-Anteil ist das, was zusätzlich zu liefern ist. Die Grenze der Lichtgeschwindigkeit folgt aus dem Torusspektrum $E^2=p^2+m^2$ mit $m=k_4/R_4$ (Dok. 314): Gruppengeschwindigkeit $p/E=1$ genau ohne Wicklung, sonst kleiner **[B]**; konforme Skalierung lässt Lichtkegel, $\varepsilon_0$ und $\mu_0$ lokal unverändert, im Feld steigen $\varepsilon$ und $\mu$ gleich um $1+2U$ bei unveränderter Impedanz (räumliche Hälfte, R132) **[B]**. Der Alcock-Paczyński-Test trennt Expansion und Massenlesart nicht: In der Massenlesart gelten $d_A$, $d_L$ und das AP-Verhältnis wie im FRW-Modell, und die Reziprozität $d_L=(1+z)^2d_A$ ist dieselbe Aussage wie der Tolman-Exponent $k=4$ **[B]**. Er prüft aber das Entfernungsgesetz: Die reine Exponentialform $1+z=e^{\xi x}$ (Dok. 280, 308), als Koordinatenabstand der Massenlesart gelesen, ergibt $D_M/D_H=(1+z)\ln(1+z)$ ohne $H_0$ und ohne Schallhorizont; gegen DESI DR2 trifft sie bis $z\approx1{,}5$, verfehlt aber den Lyman-α-Wert bei $z=2{,}33$ um 5,3 Standardabweichungen ($\chi^2=37{,}3$ gegen 6,0 für ΛCDM) und ist in dieser Lesung ausgeschlossen **[X]**. Mitführung und Tensoranteil sind in der Krümmungsdarstellung über die übernommenen Feldgleichungen (Dok. 312) enthalten. Offen bleiben die Herkunft der räumlichen Hälfte aus dem Träger (K3-Vorwärtsbeweis, wie in Dok. 308 und 389), Mitführungsfeld und Tensoranteil in der flachen Darstellung sowie ein Entfernungsgesetz aus der Trägerstruktur, das den AP-Test besteht **[S]**. Das Dokument enthält eine Legende aller Formelzeichen.

**Prüfskript:** 2/python/Dok392_Skripte/run_all_392.sh — 81/81 PASS (392a Schwachfeld 14/14, 392b Mitführung 11/11, 392c Gravitationswellen 8/8, 392d Kosmos 9/9, 392e Massenlesart 11/11, 392f Lichtgrenze und Feldkonstanten 16/16, 392g Abstände 8/8, 392h DESI-AP 4/4)
**Register:** R152 (Dok. 389, Gleichwertigkeit der Darstellungen eingegrenzt), R153 (Dok. 312, 267, 308, vierter Diskriminator und Entfernungsgesetz).

---

## 13. Oktober 2026 — Dok. 393: Rauschgrenze und lernende Systeme

### Dok. 393 — Fragen und Antworten zu Mustererkennung, Sprache und Zahlen (De 13 / En 13 Seiten)

Anlass: die Frage, ob neuronale Netze und Sprachmodelle an dieselbe Rauschgrenze stoßen wie die Frequenzanalyse im Korpus (Dok. 343, Satz G′; $Q_c=\pi/\sqrt{6\varepsilon}$, 12,5 bei 1,05 %, 11,1 bei $100\xi$ **[K]**). Das Dokument ist als Folge von dreizehn Fragen und Antworten aufgebaut und schließt mit einem Bild des gemeinsamen Kerns und vier Kernsätzen.

Kernaussage: Die Rauschgrenze ist eine Eigenschaft der Daten, kein Verfahren überschreitet sie, auch kein Netz **[B]**. Sprachmodelle bilden lesbare Sätze, weil Grammatik dicht und vielfältig belegt ist; exakte Zahlen und seltene Fakten sind dünn belegt. Harmonische Muster sind in der Natur dicht im Vorkommen, aber nicht in der Vielfalt: Die Grundstruktur der FFGFT steckt in wenigen Zahlen. Sprache verzeiht Fehler, weil sie ein redundanter Code ist; eine Zahl hat keinen Abstand zum Nachbarwert. Zählen, Gruppenordnungen und Wicklungszahlen sind dagegen so fehlertolerant wie Sprache; die Rauschgrenze sitzt am Übergang vom Diskreten zum Kontinuum **[B]**. Weitere Antworten behandeln das gelernte Rahmenwerk eines Modells gegenüber dem gesetzten der FFGFT, die Schichten der Regeln eines KI-Assistenten, die Entscheidung nach einer Fehlermeldung, zwei Arten von Wahrscheinlichkeit (Nichtwissen und Born-Struktur, $2/9$ aus Dok. 367; Trennung von $1/5$ auf 3σ ab rund 3200 Ereignissen **[K]**) die Rauschgrenze in den Gewichten eines Netzes und die Frage, ob ohne gesetzten Rahmen überhaupt etwas funktioniert (No-Free-Lunch-Theorem: ohne Rahmen kein Lernen, aber ein Rahmen ist nur so gut wie seine Prüfung).

Nulltest: vollständige symbolische Suche über $c\cdot d^{1/k}\cdot\xi^{m/n}\cdot\pi^s$ (23 084 325 Ausdrücke) und über Brüche allein (3109). Mit den Formeln aus Dok. 387 als Vorgabe gegen gleich komplexe Alternativen: zusammen $p=0{,}41$; auffälligste Einzelwerte $v/E_P$ ($p=0{,}02$), $M_W/M_Z$ (0,09), $\lambda_{\mathrm{CKM}}$ (0,11); Leptonverhältnisse bei 0,5–1 % ohne numerische Beweiskraft; $\alpha^{-1}=3700/27$ mit 7,6 ppm erreicht ein Bruch mit Nenner ≤ 27 auch bei Zufallszahlen in etwa der Hälfte der Fälle **[K]**. Blinde Suche ohne Vorgabe für alle Primzahlmengen auf Zufallsniveau **[K]**. Positivkontrolle Balmer-Linien: mit Brüchen gefunden ($p=0{,}002$), mit voller Grammatik nicht ($p=0{,}47$) **[K]**. Folgerung: Die numerische Nähe trägt die FFGFT nicht, das muss die Ableitungskette tun; Struktur aus wenigen exakten Werten muss vorgegeben und geprüft werden **[S]**. Grenzen: Bit-Maß der Komplexität ist eine Wahl, nur neun Größen, Leptonreste ($K_{\mathrm{frak}}$) werden als Fehltreffer gewertet.

**Prüfskript:** 2/python/Dok393_Skripte/run_all_393.sh — 19/19 PASS (393a Nulltest 8/8 mit Ergebnisprotokoll pruef_393a_ergebnis.txt, 393b Zahlen 11/11)
**Register:** kein Eintrag.

---

## 23. Oktober 2026 — Dok. 394: Wie weit die fraktalen Korrekturen auseinanderliegen

### Dok. 394 — Ein Maßstab für alle Korrekturen und was nach Abzug von Folgen, Anpassungen und Leiterrest bleibt (De 10 / En 10 Seiten)

Anlass: die Frage, ob die fraktale Korrektur als einheitliche Rekursion durch den ganzen Korpus geht, wie es die Lesart verlangt, dass der Messende selbst innerhalb der Rekursion steht (R154). Das Dokument schreibt jede im Korpus vorkommende Korrektur als $n$ in $K=1-n\xi$ und vergleicht sie mit der Regel $n=100$ ($K_{\mathrm{frak}}=74/75$, Dok. 133, 300, 384).

Kernergebnis: Nach Herkunft sortiert bleibt eine Regel mit einem Test. Der Rest bei $G$ in der Ein-Anker-Kette ist algebraisch das Doppelte des $E_P$-Restes **[B]**, die $G$-Formel trifft CODATA nur über das angepasste $C_{\mathrm{conv}}$ (R141) **[K]**, der Elektronrest der Kette ($-99\xi$) hängt am angepassten Faktor 10 in $v/E_P$ **[S]**, der 1-MeV-Bezug ist dieselbe Zahl wie der von $\alpha$ verlangte Faktor **[B]**, $144/125=r_\mu/r_\tau$ ist ein Leiterkoeffizient (R140) **[B]**. Die Generationsunterschiede der Leptonreste ($+39{,}10\xi$ bei $m_\mu/m_e$, $+77{,}56\pm0{,}38\xi$ bei $m_\tau/m_\mu$) sind der Abstand der Leiter zur Koide-Form mit $\theta=2/9$, $d/c=\sqrt2$: Leiter gegen Koide ohne Messwert $39{,}02\xi$ und $77{,}40\xi$, Koide gegen Messung $0{,}07\xi$ und $0{,}16\pm0{,}38\xi$ **[K]**. Die Leptonreste sind damit Näherungsfehler der Leiter, keine Rekursion der Messung; das bestätigt Lesart B (R121). Das Verhältnis der beiden Reste ist $1{,}984$, nicht 2; ein ganzzahliges Schrittgesetz der Generationen ist ausgeschlossen **[X]**. Als unabhängiger Test der Regel bleibt allein $\alpha$: $K_\alpha=\xi m_em_\mu\alpha^{-1}=0{,}986501$, $n=101{,}25$, also $1{,}25\xi$ (168 ppm) neben der Regel bei einer Messunsicherheit unter $3\times10^{-8}$ **[K]**; die additive Form liegt näher als die multiplikative, trennt sie aber nicht; ein Glied zweiter Ordnung verfehlt um 12 ppm und wird nicht übernommen **[S]**. Folgerung: Die einheitliche Regel ist nicht widerlegt, aber bisher nur einmal geprüft; eine zweite Prüfung braucht eine Größe ohne angepassten Faktor, etwa $\tau_\mu$ (R112) **[S]**. Tau-Masse neu nach PDG (pdgLive 2026) 1776,93 ± 0,09 MeV; der bisherige Korpuswert 1776,86 MeV ist mitgeführt.

Präzisierung (23. Oktober 2026, Abschnitt „Richtung und Sitz des Restes“): Die Richtung des α-Restes ist eindeutig, die Regel liefert 98,8 % der verlangten Korrektur, der umgekehrt angesetzte Faktor ist ausgeschlossen **[X]**; die Messwerte aus Elektron-$g-2$ und Cs/Rb-Rückstoß stimmen auf etwa $10^{-9}$ überein, der Lauf von $\alpha$ vergrößert den Rest **[Q]/[K]**. Von den 168 ppm entfallen 161 ppm auf $m_em_\mu=53{,}9913$ MeV² gegen den Galois-Wert 54 und 7,6 ppm auf den Galois-Rest von $3700/27$ **[K]**; nach Bestandteilen gelesen ($3700/27=\tfrac{74}{75}\cdot7500/54$, neu ist nur die 54) liegt $7400/\alpha^{-1}$ 7,6 ppm neben der ganzen Zahl 54, zufällig mit rund $8\times10^{-4}$, zusammen mit der Nähe des Produkts zu 54 (1,7 %) rund $1{,}4\times10^{-5}$; die Reste von $K$ und Produkt sind auf 7,6 ppm gleich, wie die 54-Welt erwartet; die Galois-Zerlegung selbst schränkt kaum ein (24 von 31 Zahlen) **[K]**; in MeV ist das Produkt gemessen nicht 54, genau 54 kann es nur in einer strukturellen Energieeinheit 80 ppm unter dem MeV sein, die erst dann belastbar ist, wenn sie ohne $m_em_\mu$ aus der Grundform festgelegt wird (MeV aus den SI-Festlegungen, Dok. 386) **[S]**; ob der Rest in $K$ oder in der MeV-Verankerung sitzt, kann $\alpha$ allein nicht entscheiden, $\alpha$ prüft die Regel also zusammen mit dieser Verankerung. Die Nichtschließung der laufenden Rekursion (Dok. 295) erklärt den Rest nicht: vorwärts falsche Richtung, die stetige Spirale vorwärts fällt mit der multiplikativen Form zusammen, ein Schritt zurück ($K=73/74$) überschießt um $0{,}11\xi$ und ist nicht begründet **[S]**.

Neuer Abschnitt „Die 54-Welt“: Legt man die Energieeinheit so fest, dass $m_em_\mu=54\,E_u^2$ gilt **[S]**, ergeben die Koide-Massen für alle drei Leptonen dieselbe Einheit $E_u=0{,}99992$ MeV (Zeichen $E_u$ statt u, um die atomare Masseneinheit nicht zu überschreiben) auf etwa $10^{-5}$ **[K]**; $\alpha$ verlangt dann $n=100{,}06$ statt $101{,}25$, die additive Form liegt $0{,}06\xi$ daneben, die multiplikative $0{,}71\xi$ **[K]**, die Formfrage aus R139 ist in dieser Buchführung zugunsten der additiven Form entschieden. $E_P$ und $G$ bleiben unverändert; Regel und 54 zugleich exakt ist ausgeschlossen (7,6 ppm) **[X]**. Die 54-Welt ordnet den Rest anders zu, sagt aber nichts neu vorher **[S]**. Gilt die 54 exakt, folgt $K=9\alpha^{-1}/1250$ mit $n=100{,}056$; 74/75 bleibt führender Term auf 7,6 ppm, für den Rest von etwa $\xi/18$ gibt es keinen Mechanismus (zweite Ordnung wäre $1{,}33\xi$), ein Bruch wie 1/18 wird nicht übernommen **[K]/[S]**. Geometrisch gelesen ist das eine offene Bahn nach innen: $\rho=74{,}958$ statt 75, Vorlauf von rund 0,2° je 75 Umläufe; nach außen (Laufrichtung von Dok. 295) bliebe die Bahn zurück, nach innen eilt sie vor, was zur nach innen gehenden fraktalen Struktur passt **[S]**; der Betrag (0,042 eines Schritts) ist offen. Neuer Absatz „Was die Messung zulässt“: Die Messwerte schließen die exakte 54 nicht aus (in $E_u$ exakt), sondern nur 54 in MeV (7385 σ) und das Paar „54 und 74/75 zugleich exakt“ (7,6 ppm, rund 49 000 σ in α) **[K]**; in der Lesart mit exakter 54 passen α, die Koide-Verhältnisse und 74/75 bis auf 7,6 ppm zusammen, und dieser Rest lässt sich als offene Rekursion nach innen lesen **[S]**; $E_P$ und $G$ bleiben außen vor. Die Folgerung ist um diesen Punkt ergänzt.

**Prüfskript:** 2/python/Dok394_Skripte/pruef_394_korrekturabstaende.py — 72/72 PASS
**Register:** R155 (R154 eingegrenzt; einheitliche Regel bisher nur an $\alpha$ prüfbar).

---

## 24. Oktober 2026 — Dok. 395: Die Messkette als Kanal

### Dok. 395 — Was die Nachrichtentechnik über Rekursion, Reste und Zahlentreffer lehrt (De 12 / En 11 Seiten)

Anlass: die Frage aus Dok. 394, wie sich systematisch prüfen lässt, ob Rekursionen Teil der Messwerte sind. Die Nachrichtentechnik bekämpft Echos nicht, sondern misst sie mit Pilotsymbolen und nutzt sie (RAKE, OFDM, Maximum Ratio Combining), regeneriert diskrete Signale an jedem Knoten und bleibt dabei an die Shannon-Grenze gebunden **[Q]**. Das Dokument überträgt diese vier Verfahren auf die Messkette der FFGFT.

Kanalschätzung mit Pilot: Mit der Koide-Form ($\theta=2/9$, $d/c=\sqrt2$) als Pilot ist der Verhältnissektor flach, die Kanalfaktoren der Leptonverhältnisse liegen bei $-0{,}074\xi$ und $-0{,}16\pm0{,}38\xi$ **[K]**; mit der Leiter als Pilot verlangt jede Generation einen eigenen Faktor, der aber der Modellfehler des Piloten ist (Abstand Leiter–Koide ohne Messwert) **[K]**. Im SI-Sektor ist $\alpha$ der einzige Pilot ohne angepassten Faktor ($n=101{,}25$, in der Einheit $E_u$ $n=100{,}056$); ein zweiter Pilot zur Prüfung fehlt, Kandidat $\tau_\mu$ (R112) **[S]**. Eigenbasis: Ein modenabhängiger Kanalfaktor ist auf $|\kappa_\mu-\kappa_e|\le0{,}074\xi$ und $|\kappa_\tau-\kappa_\mu|\le0{,}92\xi$ (2σ) beschränkt, also auf rund 1 % des Korrekturschritts $100\xi$, unter der Annahme einer exakten Koide-Form **[K]**; frei angepasst ergeben sich $\theta$ und $d/c$ innerhalb einer Standardabweichung bei $2/9$ und $\sqrt2$ **[K]**. Regeneration: Nach Dok. 343 bleiben Brüche bis $Q_c=\pi/\sqrt{6\varepsilon}$ eindeutig; die SI-Korrektur von 1,33 % lässt nur Nenner bis etwa 11 zu, die Verhältnisse der Grundform dagegen sind genau genug für große Nenner — Argument für die Darstellung aus der Grundform **[K]/[S]**. Shannon-Bilanz: Ein Treffer zählt nur, wenn die Information der Messung $I=\log_2(\ln10/2\delta)$ die Komplexität der Formel (Bit-Maß aus Dok. 393) deutlich übersteigt; $3700/27$ hat als frei gesuchter Bruch +0,6 Bit, nach seinen Bestandteilen $7500\cdot(74/75)/54$ gerechnet über +11 Bit, die Nähe zu 54 +5,8 Bit, die Koide-Parameter +11 und +15 Bit **[K]**; $d/c=\sqrt2$ ist gleichbedeutend mit der Koide-Beziehung von 1982 **[Q]**.

Abschnitt „Was sich lösen lässt“: Einen zweiten Piloten im SI-Sektor gibt es nicht — die einzige Beziehung des Korpus mit einer SI-Einheit ist $\alpha_{\mathrm{SI}}=\xi(E_0/1\,\mathrm{MeV})^2$, alle übrigen Aussagen sind Verhältnisse; $K$ und die MeV-Verankerung sind ein Freiheitsgrad, den $\alpha$ festlegt **[B]**. Die Myon-Lebensdauer prüft nur $v/m_\mu$: Leiter ohne $K$ +43ξ, mit $K$ +145ξ, also ohne $K$ 3,4-mal näher; der Rest ist das Muster Leiter gegen Koide **[K]**. Die Schranke für den Modenfaktor braucht die Koide-Amplitude kaum: Mit nur $\theta=2/9$ (A110) bleibt Tau–Myon ≤ 0,91ξ, nur die Elektron-Myon-Schranke braucht $\sqrt2$ **[K]**. Dok. 394 ist an den Stellen zu τ_μ und zur Prüfbarkeit der 54-Welt direkt präzisiert.

Abschnitt „Folgen für Quantenrechner“: Die Pulskalibrierung wirkt als Pilot; ein für alle Gatter gemeinsamer Faktor wie die $\pi$-Gatter-Abweichung $100\xi$ wird vollständig aufgenommen und ist prinzipiell nicht messbar **[B]**; sichtbar wäre nur ein modenabhängiger Anteil, in Analogie zur Leptonschranke etwa $1{,}2\times10^{-4}$ **[S]**, rund 250- bis 300-mal kleiner als die heutige Lücke zur Tsirelson-Grenze **[K]**. Die deterministische Lesart wird gestützt: offene Bahn als deterministische Quelle scheinbaren Zufalls (Viertelumdrehung nach rund 450, volle nach rund 1800 Schließungszyklen) **[S]**, Regeneration diskreter Ausgänge, gleiche Shannon-Grenze für Einzelablauf und Mittelung; Bell-Verletzung unberührt.

Präzisierung der offenen Punkte: $74/75$ ist als Rotationszahl geometrisch gegeben (Dok. 300, 381); offen sind die Herkunft der Zahl 100, gleichbedeutend mit dem Exponenten 36 in $K^{-36}=16/\pi^2=1/\Delta(\mathrm{D}_4)$ (trifft $74/75$ auf 2,8 ppm, Dok. 315, P35), und der kleine Rest gegen $\alpha$ **[K]/[S]**.

**Prüfskript:** 2/python/Dok395_Skripte/pruef_395_messkette_kanal.py — 40/40 PASS
**Register:** R156 (R155 geschlossen: kein zweiter SI-Pilot; τ_μ prüft $v/m_\mu$, nicht $K$), R157 (R142 präzisiert: gemeinsamer Gatterfaktor prinzipiell nicht messbar), R158 (R139 eingegrenzt: drei bedingte Zeugen für die additive Form; Dok. 189 präzisiert).

---

## 28. Oktober 2026 — Dok. 396: Vorab-Festlegung zum LZ-Ereignis bei 248 keV

### Dok. 396 — Was die FFGFT für den Xenon-Detektor erwartet und was sie widerlegen würde (De/En, je 8 Seiten)

Anlass: Die LZ-Kollaboration hat im September 2026 ein einzelnes Ereignis veröffentlicht, das wie ein Kernrückstoß eines schweren Teilchens aussieht, mit $248\pm23\pm23$ keV bei einem erwarteten Untergrund von $0{,}0106$ Ereignissen, global $2{,}6\,\sigma$, lokal bis $3{,}4\,\sigma$, nach Angabe der Kollaboration nicht blind **[Q]**. Zufallswahrscheinlichkeiten, Untergrund-Poisson-Wert, Phase der Jahresmodulation und die elastische Mindestmasse von etwa 75 GeV sind nachgerechnet **[K]**.

In der FFGFT ist Dunkle Materie kein Stoff, sondern das Regime unterhalb $a_0$ (Dok. 308); belegt für DDO 154 **[K]**, für Spiralgalaxien und den Bullet Cluster offen **[S]**. Das Dokument legt vor Auswertung weiterer Daten fest: keine Häufung solcher Ereignisse, keine Jahresmodulation mit Maximum Anfang Juni, keine unabhängige Bestätigung in einem zweiten Detektor **[S]**. Eine bestätigte Häufung mit Junimaximum oder eine unabhängige Bestätigung mit mindestens $5\,\sigma$ widerlegt die Lesart. Der Ausweg, ein solches Teilchen könne existieren, ohne die Rotationskurven zu tragen, wird ausdrücklich nicht in Anspruch genommen.

**Prüfskript:** 2/python/Dok396_Skripte/pruef_396_lz_vorabfestlegung.py — 11/11 PASS
**Register:** kein Eintrag.

---

## 18. November 2026 — Dok. 397: Bell-Verletzung durch Synchronisation

### Dok. 397 — Was die Pilotwellen-Tröpfchen für die deterministische Lesart der FFGFT zeigen und was nicht (De/En, je 10 Seiten)

Anlass: López, Valani, Li und Bush (arXiv:2608.21915, August 2026) zeigen in einem reduzierten Lorenz-ähnlichen Modell zweier über ihr Wellenfeld gekoppelter Tröpfchen CHSH-Verletzungen, statisch mit $\langle S\rangle\approx3{,}15$ und in einem dynamischen Test mit abgeschalteter Kopplung bis $S\approx2{,}85$; Papatryfonos et al. (arXiv:2208.08940) fanden statisch $2{,}49$. Die Autoren begründen die Verletzung mit wellenvermittelter Synchronisation und mit der Abhängigkeit der Welle von den Messeinstellungen **[Q]**; das Dokument zitiert die Arbeiten wörtlich.

Nachgerechnet: Beide Werte des reduzierten Modells liegen über der Tsirelson-Grenze, $3{,}15$ um rund 214 Standardfehler, $2{,}85$ um $0{,}76\,\%$; ein messabhängiges deterministisches Modell erreicht $S=4$ **[K]**. Messabhängigkeit erklärt also, warum die Bell-Grenze fällt, nicht, warum die Natur bei $2\sqrt2$ aufhört. Der dynamische Test schließt Signale nach dem Abschalten aus, nicht die Abhängigkeit der verborgenen Größen von den Einstellungen **[S]**.

Einordnung: Die kontextuelle Festlegung des Ausgangs in Dok. 230 ($A=\operatorname{sgn}(z-\lambda)$, $\lambda$ in der Wechselwirkung mit der Messanordnung festgelegt) entspricht der Messabhängigkeit der Tröpfchen **[S]**. Die Born-Quotienten aus Dok. 230 ergeben $E=-\cos(a-b)$ mit Maximum genau $2\sqrt2$ **[K]**; das lokale sgn-Modell mit gemeinsamem $\lambda$ ergibt nur den Sägezahn mit $S\le2$ **[K]**. Dynamische Synchronisation scheidet als FFGFT-Mechanismus aus, weil $K_{\mathrm{eff}}=2\pi\xi$ rund 6000-fach unter der Tröpfchenkopplung liegt (Dok. 328) **[X]**; die Bell-Verbindung bleibt topologisch auf $T^4$. Offen: die Kosinusform aus der topologischen Verbindung selbst, ohne Rückgriff auf den Hilbertraum **[S]**. Erwartung: kein Schwingen der Korrelation mit der Wartezeit (Dok. 334) **[S]**.

**Prüfskript:** 2/python/Dok397_Skripte/pruef_397_bell_synchronisation.py — 18/18 PASS
**Register:** kein Eintrag.

---

## 18. November 2026 — Dok. 398: $|\psi|^2$ als Energiedichte und der Einwand der Selbstwechselwirkung

### Dok. 398 — Schrödingers Ladungswolke, Gaos Argument und die Lesart der FFGFT (De/En, je 9 Seiten)

Anlass: Die FFGFT liest $|\psi|^2$ als Energiedichte (Dok. 020, 129, 230). Vorläufer ist Schrödingers Ladungsdichte $-e|\psi|^2$ von 1926; die geschützte Messung (Aharonov, Anandan, Vaidman 1993) liefert $|\psi|^2$ am Einzelsystem **[Q]**. Gaos Einwand (arXiv:1108.1187): eine reale Dichte verlangt gravitative und elektrostatische Selbstwechselwirkung, die nicht beobachtet ist; er schließt auf eine effektive Dichte aus zufälliger, unstetiger Bewegung **[Q]**, wörtlich zitiert.

Nachgerechnet: Stärkemaße $(4\alpha)^2=8{,}5\times10^{-4}$ und $(4Gm_e^2/\hbar c)^2=4{,}9\times10^{-89}$; Coulomb-Selbstenergie $J_{1s}=5/8$ Hartree $=17{,}0$ eV, $J_{2s}=77/512$ Hartree, 1S–2S verschoben um 12,9 eV bei einem Übergang von 10,2 eV, gemessen auf etwa $4\times10^{-15}$ **[K]**. Eine selbstabstoßende Ladungswolke im Ortsraum ist ausgeschlossen **[X]**; die gravitative Selbstenergie des Elektrons liegt bei $4\times10^{-42}$ eV **[K]**.

Antwort der FFGFT: Der Einwand setzt eine Dichte als Kontinuum von Teilen im Ortsraum und jeden Teil als Quelle für die anderen voraus. Die FFGFT-Dichte ist die Energiedichte der inneren Konfiguration einer Mode, $r^2=4|\alpha|^2|\beta|^2$ auf der Achse (Dok. 230) **[B]**; eine Mode ist eine Quelle mit einer Zeitskala (Dok. 334), das Feld folgt der realisierten Lage (Dok. 020) **[S]**. In der Feldtheorie entspricht das dem normalgeordneten Term ${:}\hat\rho\hat\rho{:}$, der im Einteilchensektor verschwindet, für jede Überlagerung; exakte Gitterrechnung im Fock-Raum **[B]**/**[K]**. Offen: die Eigenschaft „eine Mode, eine Quelle“ aus der Struktur des Trägers und der Vielteilchenfall im Konfigurationsraum **[S]**. Prüfstein: keine Schrödinger-Newton-Selbstgravitation in den optomechanischen Vorschlägen (Yang et al. 2013, Großardt et al. 2016); ein gemessener Effekt widerspräche der Lesart **[S]**.

**Prüfskript:** 2/python/Dok398_Skripte/pruef_398_dichte_selbstwechselwirkung.py — 18/18 PASS
**Register:** kein Eintrag.

---

## 30. November 2026 — Dok. 399: Akkordräume als Orbifolds und der Orbifold $T^4/Z_3$

### Dok. 399 — Dreiklangtorus, übermäßiger Dreiklang, Diesis und die neun Fixpunkte (De 9 / En 8 Seiten)

Anlass: Die Musiktheorie beschreibt Akkorde aus $n$ Tönen als Orbifold $T^n/S_n$ (Tymoczko 2006; Callender, Quinn, Tymoczko 2008) **[Q]**. Der FFGFT-Träger ist ebenfalls ein Orbifold, $T^4/Z_3$, dessen $Z_3$-Wirkung in D4 liegt (Dok. 314). Das Dokument rechnet nach, wie weit die Übereinstimmung reicht.

Dreiklänge modulo Transposition bilden einen hexagonalen Torus, auf dem die zyklische Stimmvertauschung als Drehung um $120^\circ$ wirkt; ihre drei Fixpunkte sind das Unisono und die beiden Lagen des übermäßigen Dreiklangs **[B]**. Der Stimmtausch macht daraus Spiegelränder, die $T^4/Z_3$ nicht hat. Zwei Dreiklangtori ergeben neun Fixpunkte, und weil $\mathbb{Z}[\omega]$ ein Hauptidealring ist, sind sie äquivariant derselbe Orbifold wie der aus D4; eine explizite Basis $(v_1,Av_1,v_2,Av_2)$ ist gefunden **[B]**. Die Metrik ist verschieden: $A_2\oplus A_2$ ist kein Teilgitter endlichen Index von D4 **[B]**.

Kernaussage: Der übermäßige Dreiklang ist nur dann ein Fixpunkt, wenn die Stufenzahl durch 3 teilbar ist; in reiner Stimmung fehlt die Diesis $128/125$, der zweite Generator des Quotienten aus Dok. 358 **[B]**. Das ist das hörbare Gegenstück zu Satz A aus Dok. 358: exakte $Z_3$-Symmetrie und reine Stimmung schließen einander aus. Offen bzw. gewählt: zweiter Faktor als rhythmische Phase **[S]**, Stimmtausch als Entsprechung der Sektorpaarung (Dok. 336) **[S]**.

Wenn die Rekursion nicht schließt: Die Nicht-Schließung sitzt nur in der ausgerollten Beschreibung, Träger und neun Fixpunkte bleiben exakt (Dok. 314) **[B]**. Fall B (eingefrorenes $\xi$, Rotationszahl $74/75$) schließt nach genau 75 Umläufen; musikalisch entspricht das einem diskreten Torus, dessen Komma entweder verteilt (gleichstufig) oder als Wolfsquinte in einer Naht gesammelt ist **[B]**. Die reine Stimmung liegt dazwischen: konstanter, irrationaler Schritt, dichte und nie schließende Wicklung **[E]**/**[B]**. Fall C (laufende Rekursion) hat einen kumulierten Defekt, der wie $\ln n$ wächst, und wird zur Spirale (Dok. 333) **[B]**; die Zuordnung der musikalischen Fälle ist eine Lesart **[S]**.

**Prüfskript:** 2/python/Dok399_Skripte/pruef_399_akkord_orbifold.py — 23/23 PASS
**Register:** kein Eintrag.

---

## 8. Dezember 2026 — Dok. 400: Hyperladung aus Anomaliefreiheit

### Dok. 400 — Die Hyperladung der geladenen Leptonen, die Wicklungszahl $n_4$ und das Higgs-Dublett (De/En, je 8 Seiten)

Anlass: Dok. 347 beweist, auch formal in Lean, dass die Hyperladung durch das QR/NQR-Bit modulo 13 allein nicht festgelegt ist; die Hyperladung der geladenen Leptonen stand deshalb als offene Brücke im Register (R146).

Das Dokument bestimmt sie auf anderem Weg. Eingänge sind der Darstellungsinhalt des Trägers mit Farbklasse (Dok. 321, 346) **[B]**, die Freiheit von Eichanomalien mit der chiralen Zuordnung der Dubletts **[E]** und die Neutralität aller Neutrinozustände aus der QR-Eigenschaft (Dok. 346) **[B]**. Die vier Anomaliegleichungen haben bis auf einen gemeinsamen Faktor eine Lösung und eine triviale Familie; die Neutralität schließt die triviale Familie aus und legt den Faktor fest. Es folgt $Y=-1$ für das Leptondublett und $Y=-2$ für das rechtshändige geladene Lepton **[B]**.

Die daraus folgenden Ladungen reproduzieren die Klassifikation von Dok. 346, ohne sie als Eingang zu benutzen **[B]**. Die vierte Wicklungszahl aus Dok. 321 ist $n_4=3Y$, für das Leptondublett $-3$, und trägt modulo 3 genau die Farbklasse $N \bmod 3$ **[B]**. Antiteilchen tragen $-Y$, ein rechtshändiges Neutrino ist durch seine Neutralität festgelegt, und die Yukawa-Invarianz gibt dem Higgs-Dublett $Y=+1$ **[B]**.

**Prüfskript:** 2/python/Dok400_Skripte/pruef_400_hyperladung_anomalie.py — 23/23 PASS
**Register:** R168 (schließt R146; Dok. 347, 355, 356, 357, 345, 354, 384, 390 nachgezogen).


---

## 8. Dezember 2026 — Dok. 401: Deterministischer Einzellauf und Quantenrechnen

### Dok. 401 — Was ohne Mittelwert geht, wo der Mittelwert in der Definition steckt, und warum überlagerte Phasen gekoppelt sein müssen (De/En, je 12 Seiten)

Anlass: Die Frage, ob sich in der FFGFT Quantenrechnungen ohne Mittelwertbildung durchführen lassen, wenn Phasenlagen überlagert werden. Grundlage ist die Messregel von Dok. 230, nach der jeder Lauf einen festen Ausgang hat, $A=\operatorname{sgn}(z-\lambda)$, und der Born-Wert $(1+z)/2$ ein geometrischer Anteil ist **[B]**, diskret in Lean geprüft **[L]**.

Ohne Mittelwert geht die gesamte Rechnung: Die Gatter sind deterministisch, die korrigierte T0-Hadamard ist eine Drehung, und die ξ-Dämpfung ist ein zulässiger eigener Schritt **[L]**. Algorithmen, deren Endzustand auf einer Antwort sitzt, liefern sie in einem Lauf; für Bernstein-Vazirani ist das für jedes Geheimwort mit drei und vier Bits bewiesen **[L]**. Photonisch ist der Algorithmus eine Überlagerung von Phasen; weil das Orakel in Einzel-Bit-Phasen zerfällt, genügen $n$ getrennte Interferometer mit klassischem Licht ($2n$ Wege, nicht $2^n$) **[L]**. Erst nicht zerfallende Orakel wie bei Shor brauchen gekoppelte Träger oder $2^n$ Wege. Der Mittelwert bleibt dort, wo er in der Definition steckt, etwa beim CHSH-Wert, den das Rechnen selbst nicht braucht **[B]**.

Kernaussage zu überlagerten Phasen: Lokal überlagert erreichen sie mit festem Ausgang je Lauf höchstens $S=2$ **[L]**, als Feldwert ausgelesen $\sqrt2$ **[K]**; gekoppelt erreichen sie $2\sqrt2$ bei festem Ausgang in jedem Lauf **[K]**. Das ist die Kopplung, die Dok. 230 der geschlossenen T⁴-Geometrie zuschreibt. Folgerungen: Die Auslese in Dok. 147 folgt jetzt der Regel von Dok. 230, und die Feldnormierung in Dok. 074 ist für Bell-Tests unzulässig ($|E|>1$) **[K]**. Die Kopplungsvorschrift: Der erste Polübergang legt die gemeinsame Konfiguration fest, jeder weitere folgt derselben Regel aus Dok. 230; das ergibt für das Singulett exakt $E=-\cos(a-b)$, überträgt nichts und ist unabhängig von der Reihenfolge **[L]**, und für beliebige Zustände mit $n$ Qubits die volle Quantenstatistik **[B]**/**[K]**. Damit ist auch beantwortet, wie die Verschränkung für Shor getragen und ausgelesen wird. Einen eigenen Träger braucht die gemeinsame Konfiguration nicht, weil die Übersetzung T⁴ ↔ Hilbertraum bijektiv ist (Dok. 270) **[B]**; gesetzt ist nur, dass der erste Polübergang die Konfiguration festlegt, wie die Zustandsreduktion der QM **[SETZUNG]**; die ξ-Dämpfung bräuchte etwa $10^{11}$ Läufe und Kalibrierfehler unter $10^{-5}$. Vergleich mit der probabilistischen Deutung: gleiche Vorhersagen **[B]**; die Born-Regel entspricht der Gleichverteilung der Apparatlage, die unsteuerbar sein muss, sonst entstünde ein Signal **[K]**; damit steht die FFGFT in derselben Klasse wie de Broglie–Bohm **[Q]**. Die Deutung allein und die ξ-Dämpfung sparen keine Fehlerkorrektur; natürliche Unterdrückung leistet das Einrasten in entartete Minima mit wachsender Energiebarriere (Dok. 393, 188, 178), die erst in vier Dimensionen mit der Größe wächst, wie beim 4D-Toruscode **[Q]**; auf T⁴ gibt es $b_2=6$ geschützte Sektoren, auf T⁴/Z₃ vier **[K]**; ob Labor-Qubits diese Energetik erben, ist offen **[S]**. Ising-Maschinen (Dok. 161, 362) rasten klassische Bits ohne Fehlerkorrektur ein und stoßen bei exakten Lösungen an die Rauschgrenze von Dok. 393; daraus folgt eine Rangfolge: klassische Bits, eine Fehlerart beim Qubit (Cat-Qubits), volle Quantenspeicherung erst in vier Dimensionen. Die ξ-Dämpfung unterdrückt kein Rauschen, und die Zahl der Wiederholungen ist dieselbe, weil eine direkte Feldwert-Auslese ein Signal übertrüge **[B]**/**[K]**; Dok. 147 trägt dazu einen Vermerk am Korollar zur Dekohärenzunterdrückung.

**Prüfskript:** 2/python/Dok401_Skripte/pruef_401_einzellauf.py — 26/26 PASS; Lean: 2/lean/Dok339_Pilot/FfgftPilot/Quantenrechner.lean (Q1–Q9)
**Register:** kein Eintrag für Dok. 401; die Korrekturen in Dok. 147, 074 und A165 laufen über R171.

---

## 8. Dezember 2026 — Dok. 402: Die Koide-Amplitude als Gleichverteilung je reellem Sektor

### Dok. 402 — Welche Zählweise $Q=2/3$ ergibt, warum die Massenart zählt, und wo $\sqrt2$ im Gitter liegt (De/En, je 8 Seiten)

Anlass: Dok. 353 hatte die Koide-Bedingung auf gleiche Anteile von symmetrischer Mode und nicht-trivialem Paar zurückgeführt; offen blieb, warum je zur Hälfte (R148, R150).

Die Koide-Größe ist $Q=1/(3p_{\mathrm{sym}})$ mit dem Anteil $p_{\mathrm{sym}}$ des $Z_3$-symmetrischen Sektors; $Q=2/3$ heißt $p_{\mathrm{sym}}=1/2$ **[B]**/**[L]**. Von vier naheliegenden Zählweisen einer Gleichverteilung geben nur gleiches Gewicht je reellem Sektor, also je Bahn der Sektorpaarung $k\mapsto-k$ (Dok. 336), und gleiches Gewicht je freier Amplitude bei festgelegter Phase (Dok. 367) die Koide-Bedingung; je komplexem Charakter oder je reellem Freiheitsgrad ergibt sich $Q=1$ **[B]**/**[L]**. Für $Z_N$ gibt dieselbe Regel $Q=r/N$ mit $r=\lfloor N/2\rfloor+1$ **[L]**. Mit den Polmassen nach PDG 2024 ist $p_{\mathrm{sym}}=1/2$ bis auf $0{,}012\,\xi$ **[K]**.

Die Regel wird als motivierte Setzung für die Polmassen freier Teilchen geführt **[SETZUNG]**, ausdrücklich als Wahl aus wenigen Zählweisen und ohne Vorwärtsherleitung von $\sqrt2$. Die Massenart ist begründet: Die geladenen Leptonen erfüllen $Q=2/3$ mit Polmassen, mit laufenden Massen bei $M_Z$ dagegen nur bis auf $9\,\xi$; Quarks haben keine Polmasse, ihre Tripletts gleicher Ladung bleiben in allen geprüften Schemata weit von $2/3$, und die bekannten Koide-nahen gemischten Quark-Tripletts hängen am Schema **[K]**. Wie die QCD-Verkleidung eine Sektor-Gleichverteilung bei Quarks verschieben würde, ist offen **[S]**. Zusätzlich: $\sqrt2$ liegt nicht in der Eisenstein-Arithmetik von $Z_3$ (2 ist keine Norm in $\mathbb Z[\omega]$), wohl aber im Gitter D4, dessen Schalen der Norm 1 und 2 durch Multiplikation mit $1+i$ verbunden sind **[B]**/**[L]**; die Koide-Amplitude als Verhältnis dieser Schalen zu lesen, bleibt eine Lesart **[S]**.

**Prüfskript:** 2/python/Dok353_Skripte/pruef_353b_sektoren.py — 13/13 PASS; Lean: 2/lean/Dok339_Pilot/FfgftPilot/Koide.lean (K1–K5)
**Register:** R172 (Brückenliste: Koide-Amplitude auf die Sektor-Setzung zurückgeführt, Geltungsbereich Polmassen; Dok. 353 unverändert).

---

## 11. Dezember 2026 — Forschungsbeitrag zur Quantengravitation

Das neue Kapitel untersucht, welche quantenmechanischen und gravitativen
Grenzfälle aus der Zeit-Masse-Dualität und der kompakten Torusgeometrie folgen.
Es erscheint als eigenständiger Beitrag ohne Dokumentnummer.
Dok. 401 bleibt unverändert.

- **[B] Statische Gleichung aus A142.** Bei vorgegebener glatter Dichte auf dem
  kompakten Torus bestimmt der positive Grundzustand von `−Δ + 4πGρ` das
  Massenprofil bis auf die Normierung und den Ausgleich `ΛT = −λ₀`.
- **Reichweite.** Das reduzierte Wirkungsmodell enthält zusätzliche Annahmen.
  Die gemeinsame Herleitung von Modenspektrum, Quellenregel, Tensorsektor
  und UV-Dynamik aus einer einzigen FFGFT-Wirkung bleibt offen.

[PDF Deutsch](2/pdf/403_Quantengravitation_De.pdf) ·
[PDF Englisch](2/pdf/403_Quantengravitation_En.pdf) ·
[Neue Erkenntnisse](2/python/Dok403_Skripte/Neue_Erkenntnisse.md) ·
[Prüfbericht](2/python/Dok403_Skripte/README.md) ·
[Quellenprüfung](2/python/Dok403_Skripte/Quellenpruefung.md) ·
[Prüfskripte](2/python/Dok403_Skripte/) ·
[Lean 4](2/lean/Dok339_Pilot/FfgftPilot/Quantengravitation.lean)

---

## 11. Dezember 2026 — Quantengravitation: Realisierung zusammengefasst, A075 und A142 angeglichen

Der Forschungsbeitrag zur Quantengravitation erhält einen neuen Abschnitt
„Wie die FFGFT Quantengravitation realisiert“ (De/En). Er setzt die Kette
vom Träger bis zu den Grenzfällen zusammen und benennt die drei Stellen,
an denen ein Quantenzustand eine gravitative Größe festlegen muss: den Takt
einer Überlagerung (`⟨M⟩⟨M⁻¹⟩ ≥ 1`), die Quelle einer Überlagerung
(operatorwertig verschränkt, Erwartungswertkopplung nicht) und den
gemeinsamen Raumoperator (`a₆ = b₆`). Keine neue Rechnung; jede Aussage
verweist auf ihren Abschnitt.

- **A075 [K]/[B]/[S].** Alle Moden auf `L_T`; `|k|² = (2π/L_T)² n` linear in `n`;
  Tabelle Myon/Tau korrigiert. `Φ(x)² = Σ mᵢ² φᵢ(x)² Pᵢ`. Tetraeder-Lesart
  der Folge `2/3` zurückgenommen. Bindungsbild: Minimax-Schranke, Wasserstoff-
  Analogie und „V̂ eindeutig bestimmt“ zurückgenommen. Begründung des
  Nichtabschluss-Theorems aus der Orthogonalität zurückgenommen.
- **A142 [B].** Punktquellenprofil, Uhrenrate (Exponent `1/2`, `β_PPN = 2`;
  exakte Zuordnung `β = γ = 1`), `Λ_T = −λ₀` auf dem Torus, konforme Potenzen,
  Dimensionsbilanz, Dirac-Verbindung und Normfaktor `1/2` nachgetragen.
- **Buch.** `book.py` bindet den neuen Abschnitt ein.

**Prüfskripte:** `pruefung.py`, `pruefung_symbolisch.py`, `pruefung_komplettierung.py`,
`a075_bruecke.py`, `a075_modefunktionen.py`, `a130_alpha_kette.py`,
`a142_gravitation_lagrange.py` (18/18) — alle Status 0.
**Register:** R176.

---

## 12. Dezember 2026 — Quantengravitation: lesbare Fassung

Der Forschungsbeitrag zur Quantengravitation (De/En) ist sprachlich überarbeitet.
Jeder Abschnitt beginnt mit einer Einführung in Worten; zwischen den markierten
Aussagen erläutern unmarkierte Absätze, was die Aussage bedeutet und warum sie
gebraucht wird. Die Leseregel in Abschnitt 1 hält fest, dass solche Absätze keine
eigene Behauptung hinzufügen. „Antwort auf die Leitfrage“ ist neu gegliedert
(Annahmen, Nachgerechnetes, Fehlendes, Kurzfassung).

Inhalt und Formeln sind unverändert: Alle Formeln (De 517, En 425), alle
markierten Aussagen und alle Statusmarker des bisherigen Texts sind wörtlich
erhalten, maschinell geprüft. Buch neu gesetzt: De 132, En 121 Seiten;
Umschlagmaße in `Druckpruefung.md` nachgeführt.

---

## 12. Dezember 2026 — Dok. 403: Quantengravitation in der FFGFT

### Dok. 403 — Gemeinsamer geometrischer Träger, effektive Dynamik und mathematische Konsistenz (De 33 / En 29 Seiten)

Der Forschungsbeitrag zur Quantengravitation (De/En) geht jetzt von der Sicht der
FFGFT aus statt von der üblichen Sicht. Neu: eine Gegenüberstellung „übliche Sicht –
FFGFT“ im Leseeinstieg, eine Liste dessen, was der Beitrag eindeutig zeigt, und die
drei Antworten der FFGFT auf die Kernfragen der Quantengravitation (Abschnitt 10):
jede Mode hat ihren eigenen Takt (Dok. 333/334); eine Mode ist eine Quelle ohne
Selbstgravitation, das Feld folgt der realisierten Lage (Dok. 020/398), woraus für zwei
Massen gravitativ erzeugte Verschränkung folgt; gleicher UV-Koeffizient `a₆ = b₆`. Zum UV:
Ohne quantisierte Gravitation entfällt deren Renormierungsproblem (A140). „Antwort auf
die Leitfrage“ führt das Eindeutige, die prüfbaren Aussagen und die nächsten Schritte.
Zwei Punkte sind aus dem Korpus geschlossen: (1) Auswahl der Moden — der Torus lässt nur
ganzzahlige Wicklungen zu, die Leptonen sind die einfachsten Resonanzen, `rᵢ = n_φ²/n_θ`
(A110); die in R176 in A075 eingetragene Aussage, die `rᵢ` seien Eingabe, ist berichtigt.
(2) Quellenregel aus dem Träger hergeleitet (Dok. 403, Abschnitt 8): Weil die Masse einer
Mode durch ihre Wicklungszahlen festliegt und der flache Torus verschiebungsinvariant ist,
ist der Selbstanteil der operatorwertigen Quelle konstant und steckt in der Masse; übrig
bleibt die normalgeordnete Form; die Erwartungswertkopplung ist konfigurationsabhängig und
ausgeschlossen. Dok. 398 nachgetragen; Gitterprobe in `pruefung_komplettierung.py`.

**Nummer:** Der Forschungsbeitrag ist jetzt **Dok. 403** (Rahmen
`2/Sources/wr_standalone_A4/403_Quantengravitation_{De,En}.tex`, PDF in `2/pdf/`);
Verweise in A075, A142, Dok. 190, README und Buch nachgeführt. Die Lücke 266 bleibt frei,
weil Dok. 266 laut Changelog existiert und im Repository fehlt.

**Gravitationswellen in der flachen Darstellung:** Die Verformung des
Periodengitters, h_ab = 2ε_ab, hat zwei transversal-spurlose Polarisationen
und ändert jede Mode nach δω² = −h^ab k_a k_b (universelle Kopplung). Die
Welle ist eine Schwingung der Torusform, keine neue Mode (Nichtschließung,
kein Graviton). Die Wellengleichung übernimmt die Einstein-Hilbert-Form
[SETZUNG]; ihre Ableitung aus der Gitterdynamik ist der nächste Schritt.

**UV-Skala:** M_* = E_P/ξ = 1/L_0 [SETZUNG] nach Dok. 180. Das
Impulsintegral endet an der kleinsten Länge, der Tadpol wird endlich;
Korrektur bei 14 TeV etwa 10⁻⁷⁵. Beide Punkte in `pruefung_komplettierung.py`
nachgerechnet; Brückenliste in Dok. 190 angepasst.

**Einordnung für den Leser:** Neuer Abschnitt „Zwei Ebenen: Torus und Bild“
vor Abschnitt 1. Er erklärt, dass Moden Muster des ganzen T⁴ sind, die
Zeitrichtung eingeschlossen; dass Takt und Ausbreitung erst im Bild entstehen;
was im Bild instantan wirkt (Verschränkung, statischer Teil der Gravitation)
und was mit c läuft. Dazu ein Wegweiser und vor jedem Rechenabschnitt ein
Kasten „Einordnung“ mit Ebene, Frage und Verwendung des Ergebnisses.
Abschnittsnummern unverändert.

Alle Formeln erhalten (maschinell geprüft).

**Prüfskript:** `2/python/Dok403_Skripte/pruefung.py`, `pruefung_symbolisch.py`, `pruefung_komplettierung.py` — alle bestanden (Status 0); Lean: `2/lean/Dok339_Pilot/FfgftPilot/Quantengravitation.lean` (11 Sätze)
**Register:** R178.

---

## 12. Dezember 2026 — Bücher-Überarbeitung (KDP), A-Serie und Gesamtausgabe angeglichen

Alle Amazon-Bücher wurden vollständig (nicht nur ab einem Stichtag) gegen Dok. 190
(R1–R178) und gegen den aktuellen Stand der Korpusdokumente geprüft; Quelldokumente
wurden mit angepasst. Grundsatz der Formulierung: Einschränkungen moderat
(„im ausgerollten Zustand noch nicht vollständig“, „Lesart“, „noch offen“).

**α = 1 als Umdefinition der Ladung (Dok. 365, 366, R127, Dok. 386):** In
Heaviside-Lorentz-Einheiten gilt `α = e²/(4π)` mit der historischen Ladung
`e_hist = √(4πα_SI) ≈ 0,3028`, also α ≈ 1/137. FFGFT normiert die Ladung
geometrisch, `e_geo = √(4π)`, damit `α_geo = 1`; der SI-Wert ist das Verhältnis
`α_SI = (e_hist/e_geo)²`. Übernommen in 365, 366 (auch Kindle), A130, A267 und den
betroffenen Büchern.

**Statisches Universum** bleibt als Lesart stehen (nicht „überholt“). Die
Exponentialform `1+z = e^{ξx}` ist als globales Entfernungsgesetz durch den
Alcock–Paczyński-Test ausgeschlossen (R153); das Entfernungsgesetz aus der Struktur
des Trägers ist offen. Vermerke in Dok. 156, A265, A283.

**α-Formel aus ξ (Dok. 149 u. a.):** Die geschlossene Form ist im ausgerollten
Zustand noch nicht vollständig (0,53 %); der energiebasierte Pfad trifft den Messwert
über den Anker E₀ (R135).

**Weitere Korpusvermerke (Dez. 2026):** 028, 029, 030, 036, 037, 038, 039 (Koide,
K_SI/G, MOND/DE-DM als Lesart, T_CMB R70, Casimir R136, v/G_F-Kreis, Peratt
R153/R174, Atominterferometrie), 146, 152 (R138).

**Bücher neu gebaut (Druck + eBook, De/En):** Jenseits der Matrix (u. a. GF(9)⊄GF(27)
R148, 3700 = 2²·5²·37, Weinberg R160, Higgs R165, G R141); Ikosaeder-Leptonmassen
(exaktes Koide-Paar ausgeschlossen R121, √2-Setzung R150/R172); Felder in der FFGFT
(366); Sieben Rätsel (T0_Anwendungen); Kosmisches Gehirn (157); Gott würfelt nicht
(Xi_Narrative_Master, neuer Abschnitt „Zur überarbeiteten Fassung“); Von α=1 zur
vollständigen Physik (Neutrinosumme ~64 meV Dok. 340, R178/R138, R141, CHSH);
zuvor bereits QM deterministisch, Kein Anfang, Dunkle Materie, Teil 5. Altbestand
(T0-Theorie Teil 1–3, FFGFT Band 4/5) erhält nur einen Hinweis auf die neuen Fassungen.

**Gesamtausgabe:** Teil 3 (enthält 028–039, 146, 149, 152, 156) und Teil 8 (365, 366)
in allen Formaten neu gebaut; Druckumschläge Teil 3 an die neue Seitenzahl angepasst.

**A-Serie:** A130, A265, A267, A283 überarbeitet; Einzel-PDFs und Gesamtbuch (Kindle)
neu gebaut.

---

## 12. Dezember 2026 — v1.5.4 Release

Release Notes: [RELEASE_NOTES_v1_5_4_De.md](RELEASE_NOTES_v1_5_4_De.md). Umfasst Dok. 403 (Quantengravitation), R172–R178 und die Bücher-Überarbeitung (Eintrag oben).

---

## 13. Dezember 2026 — Kosmisches Gehirn überarbeitet, alle KDP-Ausgaben eingereicht

**Das Kosmische Gehirn / The Cosmic Brain** (`2/narrative/FFGFT_Narrative_Master_{De,En}`) gegen
Dok. 190 und den Korpus geprüft: neues Kapitel „Zur überarbeiteten Fassung (Dezember 2026)“
(statisches Universum als Lesart in Form der Massenlesart; Hubble-Spannung und Ersatz der
Dunklen Energie im ausgerollten Zustand noch nicht gedeckt, R174; Form ξ^{41/4} ausgeschlossen,
R175; ξ fest, R162; ρ_vac = ξ²ρ_crit gibt nicht 0,7 ρ_crit; α_geo = 1 als Umdefinition der Ladung;
„löst“ als vorgeschlagener Mechanismus [S]). Kapitel 1, 3, 4, 6, 7, 9, 11, 12, 13, 16, 19, 20, 26,
30, 34, 36, 38, 42, 43 mit Vermerk; Stellen zu 41/4 und Hubble-Spannung in Kap. 7, 12, 16
umformuliert; Kopfzeile FFGFT. Neu gebaut: De 254, En 256 Seiten.

**Dok. 150:** Formelzeile (7500^{1/3}−1) auf zwei Zeilen umgebrochen (Randüberlauf);
„Gott würfelt nicht“ En neu gebaut.

**Von α=1:** Für den KDP-Upload Bilder verlustarm komprimiert (4,8 → 3,1 MB),
abgelegt in `2/pdf/kdp_komprimiert/`.

Alle KDP-Ausgaben (eBook, Taschenbuch, Hardcover, De/En) sind eingereicht.

---

## 13. Dezember 2026 — Dok. 404: Dunkle Energie als Projektion

### Dok. 404 — Was die Lesart ändert, was nicht, und wie es sich prüfen lässt (De/En, je 11 Seiten)

Die Größe des Dunkle-Energie-Terms ist lesartunabhängig: q₀ hängt nur an
a(t), in der Massenlesart dieselbe Funktion (Dok. 392); ohne Anteil mit w < −1/3 keine
Beschleunigung; flach q₀ = (1 − κ)/2 [B]. DESI DR2 (D_M/D_H) verlangt κ = 2,10 ± 0,05; Abschlussskala
allein (κ = 1) und exponentielles Gesetz geben q₀ = 0 und sind ausgeschlossen. Die Halbzyklus-Bedingung
(Dok. 313) gibt κ* = 2,03 bzw. 2,06 mit K_frak [K]. Lesart: Dunkle Energie ist im ausgerollten System
real und gemessen, eingerollt entspricht ihr die Abschlussskala, keine eigenständige Energieform [S].
Flachheit aus der Torus-Topologie [B, Voraussetzung S]; Halbzyklus nicht aus Symmetrie herleitbar [B],
Bezugsskala über Epochen offen (P20). Prüfstein: |1 + w₀| < 0,015 in allen Fällen der
Schließungsgabelung; die DESI-Bevorzugung veränderlicher Dunkler Energie ist nicht entschieden.

Neues Lean-Projekt `2/lean/FfgftMathlib/` mit Mathlib (Modul `DunkleEnergiePi.lean`: w₀-Schranken
mit π, Halbzyklus mit Ableitung); GitHub-Action „Lean-Prüfung“ um den Job `ffgft-mathlib` erweitert
(Lauf #32 erfolgreich).

**Prüfskript:** `2/python/DunkleEnergie_Skripte/` — 28/28 PASS (Wegverlängerung: Lesarten W/T/M, Rate r′(0) = q₀, K_frak-Richtung π/K_frak); Lean: `2/lean/Dok339_Pilot/FfgftPilot/DunkleEnergie.lean`, `2/lean/FfgftMathlib/FfgftMathlib/DunkleEnergiePi.lean`
**Register:** R179 (offene Brücken Stand R179).

---

## 14. Dezember 2026 — Dok. 405: Massenlauf, Galaxienrotation und kosmologische Projektion

### Dok. 405 — Prüfungen und neue Zusammenhänge in der FFGFT (De 13 / En 12 Seiten)

Dok. 405 bündelt Tests der Zeit-Masse-Rekursion, der A142-Vorwärtsgleichung
bei vorgegebener Quelle, rückwärts rekonstruierter Galaxienprofile sowie der
NGC-3198-H-I-Neuprojektion und des SPARC-Vollkurvenfits. Der feste stellare
Profilfit bestimmt überwiegend das Produkt aus M/L-Normierung und
Projektionsfaktor. Die geprüfte einfache Exponential-/Log-Spiral-Abbildung
verfehlt den DESI-AP-Vergleich; daraus folgt keine Widerlegung anderer
Projektionsregeln. Die Auswahl der galaktischen und kosmologischen Quellen,
die Torus-zu-Raum-Abbildung und die vollständige Beobachterprojektion bleiben
offen.

**Prüfskript:** `2/python/Dok405_Skripte/` (24 Skripte mit Dossier und Rechenjournal; alle Status 0, Ausgaben ohne n/n-Zählung); Quellenprüfung in `2/python/Dok403_Skripte/Quellenpruefung.md`
**Register:** kein Eintrag.

---

## 20. Dezember 2026 — Dok. 406: Nichtschließung und Perioden

### Dok. 406 — Die FFGFT-Spirale im Licht des Schanuel-Beweises (De 12 / En 11 Seiten)

Der im Dezember 2026 vorgelegte Beweis der Schanuel-Vermutung liest jede komplexe Zahl als Periode,
als Integral von du/u längs eines Weges um den Nullpunkt [Q]. Dok. 406 zeigt, dass die logarithmische
Spirale der FFGFT (A050, Dok. 295) genau ein solcher Weg ist: Eine Präzessionsrunde ist die Periode
1 + 2πi, die aufgerollte 75-Windung und die entrollte Spirale sind die Ansicht auf ℂ* bzw. auf seiner
Überlagerung, und der kumulierte Defekt D(k) ist die Riemann-Summe des Periodenintegrals [B].

Das Dokument trennt drei Begriffe von Nichtschließung (dynamisch nach A050, arithmetisch nach Schanuel,
tabellarisch nach Dok. 193) und ordnet weitere Stellen des Korpus ein. Folgerung für Feinwerte: Hält
der Beweis, kann ein Bruch aus ξ mit einem Ausdruck in π und e nur genähert, nicht exakt
übereinstimmen [B, bedingt]. Zu den Setzungen 75, ξ und Faktor 100 sagt der Beweis nichts.

**Prüfskript:** `2/python/Dok406_Skripte/pruef_406_spirale_periodenweg.py` (15/15)
**Lean:** `2/lean/FfgftMathlib/FfgftMathlib/Periodenweg.lean` (mit Mathlib, ohne offene Beweislücken; Schanuel-Satz selbst nicht formalisiert)
**Register:** kein Eintrag.

---

## 22. Dezember 2026 — Neulektüre mit Lean: Präzisierungen R180–R186

### Korpus neu gelesen, Mathematik in Lean nachgeprüft, Befunde eingearbeitet (De+En)

Grundlage sind 21 neue Lean-Module (329 Sätze) in `2/lean/FfgftMathlib/` und
`2/lean/Dok339_Pilot/`, eine Zahlenprüfung über 3011 Gleichungsketten und ein Lauf aller
Prüfskripte. Die Rechnungen des algebraischen Kerns stimmen; präzisiert sind Stellen, an denen
eine Lesart oder eine Setzung als Beweis geführt war.

- **Eich- und Orbifoldsektor (R180):** Die $\mathfrak{su}(2)$ der Paarung in Dok. 321 liegt in
  $\mathfrak{su}(3)$; $SU(2)_L$ als eigener Faktor ist noch nicht vollständig hergeleitet [S],
  Dok. 400 führt ihn im Eingang (i) als übernommen. $N_c = 3$ folgt aus der Wahl von $\mathbb{Z}_3$.
  Zwei nicht konjugierte $\mathbb{Z}_3$-Wirkungen ($\tau$, Spur 1; $A$, Spur −2) sind benannt; die
  Neutrino-Fixpunkte in Dok. 320, 322, 330 sind eine Lesart.
- **Einzelne Sätze (R181):** Dok. 343 Satz C ($k \in \mathbb{Z}$, auch $s = 0$), Dok. 344 Satz B
  (Beweisweg) und F (Vorzeichen in $P$), Dok. 363 (komplexe Kodimension 2, Lefschetz [E]),
  Dok. 368 (Zwischenzeile $7+3\sqrt5$), Dok. 372 ($Q\cdot n = 1$ exakt nur bei gleichen Massen).
- **Herleitungsansprüche (R182):** A165 Lemma/Hauptsatz [X]; A040 und Dok. 133 an R167 angeglichen
  (Faktor 100 als Setzung, die zwei Wege zu $m_e/m_\mu$ sind einer); Dok. 357 $d/c = \sqrt2$ [S];
  Dok. 354/355 $\langle\Phi\rangle \neq 0$ bedingt durch die Setzung einer endlichen Vakuum-Eigenzeit.
- **Spannungen (R183):** Neutrinomassen nach Dok. 340, selbstinverse Orbits 1 und 3, Majorana als
  Lesart, diskrete Achsenwahl für 2/9, [Q] in Dok. 359, Bezugsmasse in Dok. 350,
  $K^{-36} \approx 16/\pi^2$, Phase von $R_5$.
- **Statusmarker auf Lesarten (R184):** Dok. 182, 337, 344, 354; A160, A192, A230, A260.
- **Zahlen (R185):** Dok. 073, 149, 155, 168, 175, 351.
- **Form (R186):** Statusmarker-Legenden, [SETZUNG] in Dok. 403/405 (En), Dok. 390 an R127,
  A-Serie-Formprüfung (Verweise nach „Ersetzt“, Pflichtabschnitte, A280-Wrapper).

**Prüfskripte:** `pruef_344_furey_galg.py` rechnet jetzt in Cl(6)/GF(9) (17/17);
`pruef_statusmarker.py` 0 Befunde, `pruef_390_puzzleteile.py` 59/59,
`pruef_maxwell_status_korpus.py` 8/8, `pruef_a_serie.py` bestanden, `audit_a_serie.py` ohne Befund,
`pruef_190_de_en_abgleich.py` synchron (R186). Angepasste Prüfregeln sind im Skript kommentiert (R186).
**Bücher:** Teil 2–5 und das A-Serie-Gesamtbuch enthalten geänderte Kapitel; KDP-Fassungen bei
Gelegenheit neu bauen.
**Register:** R180–R186 (offene Brücken Stand R186).

---

## 22. Dezember 2026 — Dok. 407: Eine Dreiheit, zwei Händigkeiten

### Dok. 407 — Was aus dem D4-Gitter der FFGFT allein folgt (De 9 / En 9 Seiten)

Dok. 407 geht nur vom Träger T⁴ mit dem D4-Gitter und der Z₃-Wirkung aus, ohne Messwerte. Jede Wirkung
vom Typ τ ist auf genau eine Weise das Produkt einer linken und einer rechten Hälfte vom Typ A [B].
Die zweite Hälfte ordnet die neun Fixpunkte der ersten zu drei gemeinsamen Punkten (Ursprung und ein
Paar) und zwei Dreiergruppen [B]; die Lesart als Neutrino-Orte ist [S].

Die 24 Wurzeln und vier Richtungen bilden mit einem Vorzeichen, das vorausgesetzt ist [SETZUNG], eine
Algebra der Dimension 28. Unter A bleibt davon genau su(3), für jede Phasenwahl [B]; von den sechs
Drehungen des Trägers bleibt su(2)+u(1) [B]. Die gemeinsame Lesart ist [S], SU(2)_L ist damit nicht
hergeleitet.

**Prüfskript:** `2/python/Dok407_Skripte/pruef_407_zwei_haelften.py` (31/31)
**Lean:** `2/lean/Dok339_Pilot/FfgftPilot/ZweiHaelften.lean`, Lean-Prüfung grün (Lauf zu 3a0504cf); in Dok. 407 tragen die dort erfassten Sätze jetzt zusätzlich [L].
**Register:** kein Eintrag.

---

## 22. Dezember 2026 — Dok. 408: Vom Eingerollten zum Ausgerollten

### Dok. 408 — Drei Wege der Übersetzung und die Schließungsphase (De/En, je 13 Seiten)

Dok. 408 gibt eine Übersetzung an, die die ganze ausgerollte Zeit erfasst und umkehrbar ist: Lässt man zum
Kreis eine Schließungsphase φ zu, sind alle Phasen zusammen genau die ausgerollte Linie (Bloch, Zak) [E].
Eine Frequenz trägt Modenzahl und Phase zugleich [B]. Verloren geht beim Messakt nur die nicht
aufgezeichnete Phase; damit passen Dok. 270/330 und Dok. 285/333 zusammen.

Der eingerollte Zustand hat Phase 0 und ganze Windungen, wie Dok. 314 verlangt. Der Defekt d = 1/75 entsteht erst
am durchlaufenen Weg und gibt der Grundmode die Frequenz 74/75 = K_frak. Auf der 75-fachen Überlagerung ist das
wieder eine ganze Windung, 74 [B]; die Zuordnung zur Masse ist [S]. Der Faktor 100 ist die motivierte Setzung aus
R167 [SETZUNG]. Abrollen lässt sich nur eine Richtung, die die Dreiheit festhält: mit τ der Massenkreis, mit A keine [B].

F̂ ist auf dem ganzen Raum genau bei reellen Sektorwerten selbstadjungiert. Für reelle Felder ist der Realteil
erzwungen und keine Setzung mehr [B]. Der Defekt steckt nicht in den Phasen θ von F̂; deren Werte bleiben frei [S].

Der Halbzyklus ist der Rand der eindeutigen Karte [B] und gilt in einer Epoche. In jeder Epoche kann er nicht gelten,
das verlangte q₀ = 1/π und ist durch DESI ausgeschlossen [X]. Die Bezugsskala ist die Abschlusslänge
R* = (2/π)ξ⁻¹⁰λ̄_e, fest zum mitlaufenden Kammerton [K]; fest im statischen Rahmen ist sie ausgeschlossen [X]. Mit dem
gemessenen Verlauf statt der Friedmann-Form ergibt sich η₀H₀/c = 3,12 ± 0,05 bzw. 2,98 ± 0,12, verträglich mit π [K].
Die beobachtete Zeit ist linear; der Logarithmus gehört zur Rekursionstiefe [B]. Gesetzt bleibt der kosmische Anker
(P20, P39). Dok. 327 und 404 sind angeglichen.

**Prüfskript:** `2/python/Dok408_Skripte/pruef_408_einrollen_ausrollen.py` (66/66)
**Register:** kein Eintrag (Brückenliste in Dok. 190 angepasst).

## 22. Dezember 2026 — Dok. 409: Offene Brücken schließen

### Dok. 409 — Gaußsches Gesetz, Vorzeichen der Verschiebungen und SU(2)_L aus Dualität und Dreiheit (De/En, je 10 Seiten)

Dok. 409 löst Punkte aus der Brückenliste in Dok. 190. Das exakte Gaußsche Gesetz für die Fallbeschleunigung folgt aus
der Dualität: Eine lokale Gleichung zweiter Ordnung, die nur von Massenverhältnissen abhängt und m und T̃ gleich behandelt,
lautet ∇² ln m = 0, also β = 1 [B]. Zusammen mit Dok. 408 ist damit das kosmische Entfernungsgesetz angegeben [K].

Das Vorzeichen der Verschiebungen aus Dok. 407 liefert die Dreiheit selbst, ε(α,β) = (−1)^(α·Aβ), ohne Wahl [B]. Unter A
bleiben su(3) ⊕ su(2)_L ⊕ u(1) als direkte Summe [B]. Die su(2) liegt im Spinorindex der Seite, die A frei lässt; das erklärt
die linke Händigkeit [B]. Das Kraftfeld und das Verhältnis zur Raumzeitdrehung bleiben offen [S].

Die Masserichtung bestimmt den Partner B eindeutig, und die drei Neutrinos passen bis auf ein Vorzeichen auf genau eine
Weise zu den gemeinsamen Fixpunkten [B], die Deutung ist [S]. Der Kosinus der Phasen von F̂ ist 1 oder −1/2 [B], sofern sie
Gitterphasen sind [S]. Mit zwei Schleifen und Schwelle wird α_s(M_Z) = 0,1192 statt 0,1265 [K]. Graukörper-Leistungen sind
gerechnet [K], die neun Fixpunkte überstehen die Rückreaktion [B].

Nachgezogen sind Dok. 320, 321, 323, 325, 349, 389, 407 und 408, dazu die ausstehenden Vermerke aus R159 bis R162 in
Dok. 078, 336, 340, 372, 373, 384 und 393.

**Prüfskript:** `2/python/Dok409_Skripte/pruef_409_offene_bruecken.py` (41/41)
**Register:** R187 (Brücken geschlossen).

## 22. Dezember 2026 — Dok. 410: Farbe, Kraftfeld und Wirkung

### Dok. 410 — Farbtripletts aus den Fixpunkten, schwache Drehung und statische Wirkung aus der Dualität (De/En, je 11 Seiten)

Dok. 410 löst die Punkte, die Dok. 409 offen gelassen hat. Die acht Bahnen der Wurzeln unter A entsprechen genau den acht
von null verschiedenen Klassen der neun Fixpunkte. Damit sind die Algebren aus Dok. 321 und 407 dieselbe, und die
Verschiebungen zwischen den Fixpunkten tragen das Farbtriplett [B]. Die Werte an den neun Fixpunkten bilden drei Kopien des
Tripletts [B]; ob das die drei Generationen sind, ist offen [S].

Die schwache Drehung wirkt auf den zweiten Spinorindex der Mode und vertauscht mit Wellengleichung und Raumdrehung [B]. Für
gerade Formen sind schwache Ladung und Händigkeit gekoppelt [B]. Örtlich verlangt [SETZUNG], entsteht das Kraftfeld; die
Kopplungsstärke bleibt offen [S].

Für ruhende Massen ist die eigene Wirkung angegeben. Sie folgt aus der Dualität, die freie Zahl κ = 2 aus der endlichen
Horizontfläche, und sie stimmt mit der statischen Einstein-Hilbert-Wirkung überein [B]; der Rahmen ist [SETZUNG]. Der
übliche kosmologische Term ist nicht dualitätstreu [B], seine Form bleibt offen [S].

Bei gleichen Skalenschritten [SETZUNG] folgen die Phasen von F̂ einem Dreiertakt. Im Vorfaktor der Hintergrundtemperatur
bleibt eine 2 offen, T = 2 (H₀ m_e³)^(1/4) [B]/[S].

Nachgezogen sind Dok. 321, 349, 384, 388, 389, 403, 408 und 409.

**Prüfskript:** `2/python/Dok410_Skripte/pruef_410_farbe_wirkung.py` (49/49)
**Register:** R188 (Brücken geschlossen).

## 22. Dezember 2026 — Dok. 411: Drei Generationen und ihre Mischung

### Dok. 411 — Koide-Form und Neutrinomischung aus den drei gemeinsamen Fixpunkten (De/En, je 10 Seiten)

Dok. 411 prüft, ob die drei Kopien des Farbtripletts aus Dok. 410 die drei Generationen sind. Unter der Verschiebung zwischen
den drei gemeinsamen Fixpunkten tragen sie dieselbe Darstellung wie die Frobenius-Orbits aus Dok. 348 [B]; die Zuordnung zu
den Generationen ist [SETZUNG]. Ein Massenoperator aus solchen Verschiebungen hat die Koide-Form [B].

Quarks und geladene Leptonen mischen in der Grundform nicht [B]. Sitzen die Neutrinos an den Orten [SETZUNG], folgt
sin²θ₁₂ = 1/3, sin²θ₂₃ = 1/2, θ₁₃ = 0 [B]. Mit θ₁₃ aus Dok. 340 wird sin²θ₁₂ = 0,3181, +1,0 σ gegen JUNO [K]; mit θ₂₃ aus
Dok. 372 folgt δ = 104°/256° oder 76°/284° [K]. Die Art der Brechung wählt die Messung, sie ist nicht hergeleitet [S].

Berichtigt: ν₃ im Ursprung aus Dok. 409 ist ausgeschlossen [X]; ein gemeinsamer Punkt aller drei Kopplungen aus Dok. 323 ist
um 15 % verfehlt [X]; eine reine Konstante in der statischen Wirkung aus Dok. 410 ist ausgeschlossen [X].

Nachgezogen sind Dok. 320, 323, 340, 348, 372, 384, 407, 409 und 410.

**Prüfskript:** `2/python/Dok411_Skripte/pruef_411_generationen.py` (38/38)
**Register:** R189 (Brücken geschlossen, zwei Aussagen berichtigt).

## 22. Dezember 2026 — Dok. 412: Kollaps mit kleinster Zeit und Treffpunkt der Kopplungen

### Dok. 412 — Bremsgesetz, kleinste Masse mit Horizont und die Rolle der rechten Drehung (De/En, je 9 Seiten)

Dok. 412 leitet die in Dok. 403 offene Bremsfunktion aus der kleinsten Zeit T₀ = ξ·t_P ab: f = 1 − ρ/ρ_max mit
ρ_max = 3/(8π ξ²) Planckdichten [B]; gesetzt ist, dass die Rate nur über ihre Phase je Schritt T₀ zählt [SETZUNG]. Der
Außenraum erhält einen Zusatzterm 4T₀²G²M²/r⁴ [B], ein Horizont entsteht ab M_min = 8ξ/(3√3) m_P = 4,5·10⁻¹² kg [B].

Die drei Kopplungen treffen sich bei 5·10¹⁶ GeV, wenn die rechte Drehung oberhalb von M_R ≈ 10⁹ bis 10¹¹ GeV frei ist [K];
M_R ist nicht aus ξ abgeleitet [S].

Ausgeschlossen sind die Dichtegrenze ξ⁻⁴ aus Dok. 403, ein Anteil der Verschiebung X bei den Neutrinos und eine gleichmäßige
Verschiebung Z als Ursache der Quarkmischung [X].

Nachgezogen sind Dok. 323, 350, 403, 410 und 411.

**Prüfskript:** `2/python/Dok412_Skripte/pruef_412_kollaps_kopplungen.py` (25/25)
**Register:** R190 (Brücken geschlossen, Dichtegrenze berichtigt).

## 22. Dezember 2026 — Dok. 413: Wie Schwarze Löcher enden

### Dok. 413 — Stoßwelle, Lebensdauer und eine Vorhersage für kleine Löcher (De/En, je 9 Seiten)

Dok. 413 rechnet den ungleichmäßigen Kollaps, den Dok. 412 offen gelassen hat. Nachbarschichten stoßen nach der Umkehr zusammen, sobald
dt_b/d ln m > (2/3) T₀ ist [B], also bei jedem wirklichen Körper. Die Stoßwelle erreicht den Horizont nach τ = 8π/(3ξ)·(M/m_P)²·t_P [B];
gesetzt ist der Erhaltungssatz für x²b über den Stoß hinweg [SETZUNG]. Eine Simulation nähert sich dem Wert an [K].

Schwarze Löcher aus der Frühzeit unter 2,5·10²⁰ kg wären heute verschwunden, das Asteroidenfenster als dunkle Materie entfällt [K], prüfbar.

Berichtigt an Dok. 412: das weitere Außengebiet und der kalte Rest nach der Verdampfung [X].

Nachgezogen sind Dok. 313, 350 und 412.

**Prüfskript:** `2/python/Dok413_Skripte/pruef_413_ende_schwarzer_loecher.py` (16/16)
**Register:** R191 (Brücke geschlossen, zwei Aussagen aus Dok. 412 ersetzt).

## 22. Dezember 2026 — Dok. 414: Dunkle Materie als Ladung des Zeitzyklus

### Dok. 414 — Übergang bei a₀, zwei Berichtigungen und ein Träger für den fehlenden Anteil (De 10, En 9 Seiten)

Das Kraftgesetz a = √(a_N² + a_N a₀) aus Dok. 308 gibt jedem Planeten den Zusatz a₀/2 und ist durch die Bahn des Saturn ausgeschlossen [X].
Eine Summe über Umläufe des Zeitzyklus, a = a_N/(1 − e^(−√(a_N/a₀))), ersetzt den Übergang; das Gewicht je Umlauf ist gesetzt [SETZUNG].
Als alleinige Erklärung scheitert auch sie: als örtliches Feldgesetz am Quadrupol im Sonnensystem (18 σ), als reine Trägheit an der
Lichtablenkung um Galaxien [X].

Aus der Drehsymmetrie des Zeitzyklus folgt eine Erhaltungsgröße, die sich wie Materie verdünnt [B]. Den konstanten Term gibt sie nicht (Dok. 418).
Gesetzt ist, dass die Position auf dem Zyklus ein Feld mit einem Minimum von P(X) ist [SETZUNG]. Der Halbzyklus gibt zusammen mit der
gemessenen gewöhnlichen Materie den Anteil 0,276 [K]. Ohne die Ladung ergäbe sich ein voller Umlauf bei Ω_b = 0,0501; ein Grund dafür fehlt [S].

Berichtigt an Dok. 409: Satz A gilt nur ohne eigene Länge in der Gleichung.

Nachgezogen sind Dok. 308, 313, 396, 405 und 409.

**Prüfskript:** `2/python/Dok414_Skripte/pruef_414_dunkle_materie.py` (23/23)
**Register:** R192 (zwei Berichtigungen, Träger des kosmischen Anteils).

## 22. Dezember 2026 — Dok. 415: Massenlauf ohne dunkle Bestandteile

### Dok. 415 — Wo das Λ-Modell hereinkam, und was Dualität und geschlossener Raum stattdessen geben (De 11, En 10 Seiten)

Im geschlossenen Raum treibt eine gleichmäßige Dichte nach dem Gaußschen Gesetz nichts [B]; die Friedmann-Gleichung aus Dok. 408 und 409 folgt
dort nicht [X]. An ihre Stelle tritt u'' = B sinh u mit u = ln(m/m*), unverändert unter m ↔ 1/m [SETZUNG]. Dazu kommt das Licht im geschlossenen
Raum, das den Anfang bestimmt [SETZUNG]; die Hintergrundstrahlung braucht deshalb keinen eigenen Ursprung. Der gleichmäßige Verlauf weicht darin von
Dok. 312 ab, die Abweichungen vom Mittel nicht.

Mit dem Halbzyklus hat der Verlauf eine freie Zahl wie das Λ-Modell und liegt in χ² um −1,2 (DESI DR2 und Pantheon+), +1,7 (dazu der Winkel der
Hintergrundstrahlung als Maßstab) und +1,9 (dazu die berechnete Schallstrecke) daneben [K]. Ohne die Bedingung kommt der Halbzyklus auf 0,4 % heraus
[K]. Eine Beimischung des Λ-Bezugsmodells in den Daten verschöbe den Vergleich zugunsten des Massenlaufs [K].

Ausgeschlossen: der Winkel der Dreiheit als Integrationskonstante, sobald die Hintergrundstrahlung dazukommt [X]. Offen: H₀ aus ξ liegt 2,4 % unter
der Anpassung; das Wachstum der Strukturen (11-fach statt 755-fach), die Höhen der Schwingungen in der Hintergrundstrahlung und die Galaxien [S].

Nachgezogen sind Dok. 025, 313, 404, 408, 409 und 414.

**Prüfskript:** `2/python/Dok415_Skripte/pruef_415_massenlauf_dual.py` (18/18)
**Register:** R193 (Ableitung der Friedmann-Gleichung berichtigt, Aussagen zu dunklen Bestandteilen eingeschränkt).

## 22. Dezember 2026 — Dok. 416: Galaxien im Gleichgewicht (überarbeitet am 23. Dezember 2026)

### Dok. 416 — Masseseite und Zeitseite halten sich die Waage (De/En, je 11 Seiten)

Die erste Fassung beschrieb das Gleichgewicht als ein Medium mit eigener Masse. Das war nicht nötig und ist ersetzt. An jedem Ort ziehen zwei Seiten, die Masse
und der geschlossene Raum um sie. Gesetzt ist, dass ihr Produkt fest ist wie in T̃·m = 1 und dass die sichtbare Masse ihren Mittelwert um Newtons Wert hebt
[SETZUNG]. Dann ist die halbe Differenz a = √(a_N² + a_N a₀) mit a₀ = 2 a_bg, also das Gesetz aus Dok. 308 samt dem Faktor 2 [B]. Die Feldgleichung dazu hat zu jeder
Massenverteilung genau eine Lösung [B], und in der Rechnung stellt sie sich von vier verschiedenen Anfängen her ein [K].

147 Galaxien aus SPARC, a_bg aus ξ, nichts angepasst: gemessene Beschleunigung im Mittel um 4 % (M/L = 0,6) oder 15 % (M/L = 0,5) größer als gerechnet, Streuung
0,14 oder 0,13 dex; der Hintergrund hängt über vier Zehnerpotenzen nicht von der Masse ab [K]. Milchstraße bei der Sonne 203 statt 229 km/s [K].

Planeten und Sternhaufen folgen Newton, wenn eine Masse für die Zeitseite nur geglättet zählt [SETZUNG]. Pal 4, Pal 14 und die Zwerggalaxien verlangen dafür eine Länge
von etwa 50 bis 250 pc [K]; ξ²R_H = 80 pc liegt darin, ist aber nicht hergeleitet [S]. Für das Wachstum einzelner Kugeln genügt die sichtbare Materie [K], für das
wirkliche Universum nicht (Dok. 417) [X].

Hier nicht gelöst (siehe Dok. 417): Galaxienhaufen (3,7- statt 6,7-fach), der Bullet Cluster (Linsenbild am falschen Ort), nahe Begleiter der Milchstraße sowie DF2, DF4 und DF9 [K]. Die Aussage
der ersten Fassung, der Ort des Linsenbilds passe, war falsch.

Nachgezogen sind Dok. 308, 414 und 415.

**Prüfskript:** `2/python/Dok416_Skripte/pruef_416_gleichgewicht.py` (26/26), Simulation `sim_416.c`, Abbildung `abb_416.py`
**Register:** R194 (Kraftgesetz aus Dok. 308 folgt aus dem Gleichgewicht von Masse und Zeit; Aussagen in Dok. 308 und 414 berichtigt).

## 23. Dezember 2026 — Dok. 417: Die Ladung des Zeitzyklus am Himmel

### Dok. 417 — Gipfel der Hintergrundstrahlung, Massenlauf in zwei Paaren, Haufen und Galaxien (De/En, je 14 Seiten)

Zum ersten Mal sind die Höhen der Gipfel in der Hintergrundstrahlung gerechnet. Zöge nur die gewöhnliche Materie, wäre der erste Gipfel 15 920 statt 5733 µK² hoch und
läge an der falschen Stelle [K]; dass sie genügt, ist ausgeschlossen [X]. Mit der Ladung des Zeitzyklus aus Dok. 414 stimmen die vier Gipfel auf 1,3 % [K]. Ihr Anteil
kommt bei 0,268 bis 0,273 heraus, Dok. 414 gab 0,276.

Mit dem Zeitteil des Gaußschen Gesetzes kann eine gleichmäßige Dichte im geschlossenen Raum nicht ruhen; sie treibt den Massenlauf [B]. Was sich zusammenzieht und was den
Verlauf treibt, ist dieselbe Menge, Verhältnis 0,997 ± 0,005 [K]. Der Verlauf besteht aus zwei Paaren, Materie und Licht mit ihren Spiegelbildern unter m ↔ T̃, jedes mit
eigenem Umkehrpunkt [SETZUNG]. Das Spiegelbild des Lichts ist die Abschlussskala aus Dok. 312. Der dort offene Faktor κ kommt mit dem Halbzyklus auf 1,05 ± 0,17 [K].

Vergleich mit Hintergrundstrahlung, DESI DR2, Pantheon+ und Linsenstärke (ACT): mit κ = 1 und H₀ aus ξ χ² = 37,6, im Λ-Modell 44,3, bei je fünf freien Zahlen [K]. Der
Lichtweg kommt dann auf 1,005 ± 0,002 πR_H. Alle drei Bedingungen aus Dok. 309, 312 und 313 zugleich: 44,9 bei vier freien Zahlen [K].

Wachstum und Lichtablenkung stimmen mit der Ladung, mit den zwei Seiten aus Dok. 416 allein nicht [K]. In Galaxienhaufen sind 15,8 % der Masse sichtbar, gemessen sind 15,9 % [K]. Im
Bullet Cluster liegt das Linsenbild bei den Galaxien; die Stärke seiner Kerne behandelt Dok. 418 [K]. In Galaxien trifft die Ladung die Rotationskurven etwa so gut wie
das Gesetz aus Dok. 416; dieses ist keine eigene Kraft [X].

Offen: die Abweichung von 0,5 % zwischen den drei Bedingungen und die gemeinsame Wirkung [S]. Umkehrpunkt, Integrationskonstante und der Wert von a₀ stehen in Dok. 418.

Am selben Tag berichtigt: Beim großen Haufen des Bullet Clusters war die Masse in einem Kreis mit einem Messwert für zwei Kreise verglichen, und bei den Zwerggalaxien stand der am
Himmel gesehene Radius statt des räumlichen (4- bis 140-fache statt 3- bis 105-fache Masse). Das Prüfskript brach ohne camb ab; das ist behoben, das Rechenwerk steht jetzt in
`rechenwerk_417.py`.

Nachgezogen sind Dok. 308, 312, 313, 404, 408, 409, 414, 415 und 416. Zurückgenommen ist die Aussage in Dok. 415 und 416, das Wachstum der Strukturen komme mit der sichtbaren
Materie aus.

**Prüfskript:** `2/python/Dok417_Skripte/pruef_417_ladung.py` (36/36, braucht camb), Abbildungen `abb_417.py`
**Register:** R195 (Höhen der Gipfel aus Dok. 415 und Faktor κ aus Dok. 312 geschlossen; Aussagen in Dok. 415 und 416 berichtigt).

## 23. Dezember 2026 — Dok. 418: Wie sich die Ladung bewegt

### Dok. 418 — Ströme, der Durchflug im Bullet Cluster, Zwerggalaxien und die Größe von a₀ (De/En, je 11 Seiten)

Dok. 418 bearbeitet die in Dok. 414 und 417 offenen Punkte. Treffen sich zwei Ströme der Ladung, reicht die Phase allein nicht aus. Mit Betrag und Phase, dem Feld aus Dok. 201 [SETZUNG],
gehen sie durcheinander hindurch wie stoßfreie Materie [B], und das in Dok. 414 gesetzte Minimum von P folgt [B]. Der Umlauf dauert weniger als vier Stunden [Q]; der kosmische
Umlauf scheidet als Takt der Ladung aus [X].

Der Durchflug im Bullet Cluster ist als Simulation mit 345 000 Teilchen gerechnet, dazu vier Läufe mit anderen Massen, anderem Versatz und anderer Schärfe. Er verdichtet den kleinen Hof
auf das 1,6- bis 1,7-Fache und den großen auf das 1,2- bis 1,3-Fache. Danach liegen in den Kreisen von 150 kpc 1,48 und 0,65 × 10¹⁴ Sonnenmassen, gemessen sind 1,37 ± 0,12 und
0,58 ± 0,07 [K].

Für acht Begleiter der Milchstraße folgt die Masse aus Höfen, die unabhängig bestimmt sind, im Mittel auf 14 %; Fornax und Sextans sind um das 2,5-Fache zu schwer gerechnet [K]. Draco
verlangt einen Hof, der um zwei Standardabweichungen schärfer ist als der Durchschnitt [K].

a₀ ist die doppelte Anziehung in der Mitte der Höfe: 2 × 4,98 statt 2 × 5,17 × 10⁻¹¹ m/s² aus ξ [K]. Als Naturgesetz gilt a₀ = cH₀/2π damit nicht [S]. Vorhersage: in Haufen
fünfmal so groß, in Galaxien bei z = 2 das 1,6-Fache von heute.

Von Umkehrpunkt und Integrationskonstante des Massenlaufs bleibt mit den drei Bedingungen nur die Menge der Materie als offene Zahl [B]. Als Krümmung des Raums ist die Konstante
ausgeschlossen, χ² = 155 statt 37,6 [X].

Offen: welche Masse den Takt der Ladung vorgibt, die gemeinsame Wirkung, die 0,5 % zwischen den drei Bedingungen, die zwei Regeln für leichte und schwere Galaxien, Sextans [S].

Nachgezogen sind Dok. 308, 414, 416 und 417.

**Prüfskript:** `2/python/Dok418_Skripte/pruef_418_bewegung.py` (24/24, braucht für einen Teil camb), Simulation `durchflug_418.py` und `durchflug_418.c`, Abbildung `abb_418.py`
**Register:** R196 (offene Punkte aus Dok. 414, 416 und 417 geschlossen).

## 23. Dezember 2026 — Dok. 419: Der Massenlauf im Gleichgewicht

### Dok. 419 — Die Bedingungen des Verlaufs in ihrer Epoche, schwache Linsen und der geschlossene Raum am Himmel (De/En, je 12 Seiten)

Die drei Bedingungen aus Dok. 309, 312 und 313 gingen in Dok. 417 um 0,5 % nicht auf. Sie waren dort für heute verlangt. Nach Dok. 408 gelten sie in der einen Epoche mit H = c/R*, und der
Lichtweg ist am Maßstab dieser Epoche zu messen (η·aH/c = π) [B]. Ohne jede Vorgabe kommt er auf 1,045 ± 0,025 πR*, der Halbzyklus stimmt also auf rund 3 % [K].

In derselben Epoche sind Materie und ihr Spiegelbild gleich groß [SETZUNG], und das Spiegelbild des Lichts trägt die Hälfte: Faktor κ = 3/2 statt 1, wie in Einsteins statischer Lösung für einen
Raum voller Licht [S]. Damit liegt die Integrationskonstante fest [B]; frei bleiben die Menge der Materie und wann wir leben. Vergleich mit Hintergrundstrahlung, DESI DR2, Pantheon+ und ACT:
χ² = 33,6 bei fünf freien Zahlen, im Λ-Modell 44,3 bei fünf [K]. Halbzyklus und Gleichgewicht zugleich genau verlangt geben 253,9 [X]; eines von beiden gilt nur ungefähr, am besten passt
der Halbzyklus auf 3,5 % [S]. Vorhersagen: H₀ = 67,96 ± 0,06, in der üblichen Beschreibung w₀ ≈ −0,86 und wₐ ≈ −0,28.

Schwache Linsen (KiDS-Legacy, DES Y6, HSC Y3) sehen 2,0 Standardabweichungen weniger Struktur, als der Verlauf verlangt; mit ihnen steht es 37,6 gegen 45,0 [K]. Das gilt für alle Verläufe aus
zwei Paaren. Alle drei Bedingungen für heute verlangt sind widerlegt [X].

Der geschlossene Raum senkt den Quadrupol der Hintergrundstrahlung um 14 %, nicht auf ein Sechstel, wie Dok. 313 erwartet hatte [X]. Am Maßstab der Epoche ist der Umlauf das 0,983-Fache des
Durchmessers der Streuwand, mit dem Defekt im Weg das 0,996-Fache; die Streuwand schneidet sich bei genauer Schließung also selbst, und gleiche Kreise hätten 10,7° bzw. 5,2° Radius. Gesucht ist ab 10°, ohne Fund; das spricht eher dagegen, als dass es entscheidet [S]. Die Suche an der WMAP-Karte (120 000 Lagen, 371 künstliche Himmel) führt zum selben Schluss: Die beste Lage erreicht 3,9, Himmel ohne Abschluss
7,2 ± 2,8, mit Abschluss 17 ± 6; von 220 geschlossenen Himmeln bleiben drei so tief wie die Karte [K]. Die Karte spricht damit gegen einen Raum, der sich nach einem Umlauf genau schließt [K].

Der Defekt 1/75 allein ändert daran wenig: Eine gemeinsame kleine Phase je Umlauf lässt die Bilder zu 99,6 % gleich [B]. Der Raum ist nach Dok. 270 und 314 endlich ohne Rand, ausgerollt wird nur
die Zeit; der Ort schließt sich genau, die Nichtschließung steckt im Weg [S]. Entspricht der halbe Raumkreis dem Lichtweg des Halbzyklus [SETZUNG], misst er 1,031 Durchmesser; dort passt die Karte (10,6 gegen 11,2 ± 3,0 mit und
9,0 ± 1,8 ohne Abschluss), entscheidet aber nicht [K]. Das Urteil hängt am Wert von H₀, der zirkulär bestimmt ist (Dok. 267, 309); in Einheiten von c/H ist der Lichtweg heute je nach Daten 0,99 bis 1,04 π [K].

Der Maßstab ist im geschlossenen Raum überall gleich: Ein Torus aus drei vertauschbaren Umläufen lässt keinen Maßstabssprung je Umlauf zu [B], eine Verdrehung um 1/75 auch nicht [E]. Ein glatter
Verlauf des Maßstabs mit dem Ort gäbe eine gemeinsame Strömung von rund 600 km/s, gemessen sind unter 254 km/s; ausgeschlossen unter der Annahme einer anfangs gleichmäßigen Strahlung [X].

Offen: eine Herleitung des Faktors 3/2 für den flachen Torus, welche der Angaben nur ungefähr gilt, die gemeinsame Wirkung [S].

Nachgezogen sind Dok. 312, 313, 404, 415, 417 und 418.

**Prüfskript:** `2/python/Dok419_Skripte/pruef_419_gleichgewicht.py` (52/52, braucht für einen Teil camb), Rechnungen `verlauf_419.py`, `linsen_419.py`, `winkel_419.py`, Abbildungen `abb_419.py`
**Register:** R197 (Unstimmigkeit der drei Bedingungen aus Dok. 417 geschlossen, Prüfung C3 aus Dok. 312 ausgeführt, Aussagen in Dok. 313 und 415 berichtigt).

## 23. Dezember 2026 — Dok. 420: Gas und Galaxien

### Dok. 420 — Der Durchflug im Bullet Cluster mit Gas, und eine Regel für alle Scheibengalaxien (De/En, je 10 Seiten)

Das Gas im Bullet Cluster, in Dok. 418 nur eingesetzt, ist mitgerechnet: 230 000 Teilchen, eigenes SPH-Programm. Es bleibt von selbst zurück, beide Gipfel auf rund 35 kpc genau, und die Stoßfront
kommt mit Machzahl 2,6 heraus, gemessen sind 3,0 ± 0,4 [K]. Zu kalt ist es um ein Drittel, mit der größeren Haufenmasse aus den Linsen um ein Fünftel [K]; der Grund ist offen [S].

Berichtigt ist eine Auslassung in Dok. 418: Die dort benutzte Linsenmessung gibt für den großen Haufen 15,1 × 10¹⁴ Sonnenmassen, angesetzt waren 10 × 10¹⁴. Aus der sichtbaren Materie folgt die Masse
nicht eindeutig, je nach Reichweite des Gases sind es 10 bis 25 × 10¹⁴ [K].

Für Scheibengalaxien genügt eine Regel statt der zwei aus Dok. 417: die Höfe, die um sternbildende Galaxien gemessen sind [Q]. Sie trifft die Drehkurven ab 3 × 10⁸ Sonnenmassen auf 6 bis 13 %, ohne
Anpassung [K]. Das Gesetz aus Dok. 416 folgt auch aus ihr, mit a₀ = 0,85 bis 0,95 × 10⁻¹⁰ m/s² [K].

Nachgezogen sind Dok. 417 und 418.

**Prüfskript:** `2/python/Dok420_Skripte/pruef_420_gas_galaxien.py` (20/20), Simulation `gas_420.py` und `gas_420.c`, Rechnung `galaxien_420.py`, Abbildungen `abb_420.py`
**Register:** R198 (Gas aus Dok. 418 und die zwei Regeln aus Dok. 417 geschlossen).

## 23. Dezember 2026 — Lean-Beweise zu Dok. 408–419

### Fünf neue Module, Marker [L] in zwölf Dokumenten (De+En)

Die mathematischen Schritte aus Dok. 408 bis 419 sind in Lean 4 formal bewiesen: 149 Sätze in fünf Modulen, ohne offene Lücken und ohne eigene Axiome. Lean prüft, ob aus den Voraussetzungen wirklich folgt, was im Dokument steht. Die Setzungen selbst, die Simulationen und die Vergleiche mit Messungen gehören nicht dazu; dafür bleiben die Python-Prüfskripte. An 90 Stellen je Sprache steht jetzt [B][L] statt [B], und jedes Dokument nennt seine Module.

Ein Fehler kam dabei nicht heraus, aber drei Aussagen sind genauer geworden. In Dok. 408 ist die Verschiebung um einen Umlauf nicht nur bei φ = 0 selbstadjungiert, sondern auch bei φ = π. In Dok. 410 gilt für fallende Gewichte sogar |σ_k| ≤ r_k statt 2r_k/√3. In Dok. 413 liegt die Schwelle, ab der eine Störung am inneren Horizont zu schnell wächst, genau bei GM/c³ = 2T₀, dem 1,30-Fachen der kleinsten Masse.

Noch ohne Lean-Beweis sind unter anderem die Eindeutigkeit der statischen Wirkung und Satz C in Dok. 410, die Schrödinger-Gleichung als Grenzfall in Dok. 418 und alle Zahlenwerte, die aus einer Anpassung kommen.

**Lean:** `2/lean/FfgftMathlib/FfgftMathlib/` mit `Massenlauf.lean`, `Kollaps.lean`, `ZweiSeiten.lean`, `Ausrollen.lean` (127 Sätze); `2/lean/Dok339_Pilot/FfgftPilot/FarbeFixpunkte.lean` (22 Sätze). Geprüft mit Lean 4.20.0 und Mathlib v4.20.0; 14 absichtlich falsche Varianten hat der Prüfkern abgelehnt. Die GitHub-Action „Lean-Prüfung“ wiederholt das bei jedem Push.
**Register:** kein Eintrag.

## 23. Dezember 2026 — Dok. 186, 187, 055, 023b: Speicherzeiten in TFLN und Bell-Schranke

### Dok. 186, 187 — Takt statt Speicherzeit (De/En)

Die Angabe, Photonen hielten in TFLN Millisekunden bis Sekunden und atomare Qubits nur Mikrosekunden, ist ersetzt. Ein Photon lebt im Ring 0,8 ns bei der Güte 10⁶, 24,5 ns bei der gemessenen
Güte 2,9·10⁷ und 0,13 µs an der Materialgrenze; Hyperfein-Zustände von Atomen halten 12,6 s und länger. Der Vorteil der Photonik ist der Takt. Die Folgerung in Dok. 187, Abschnitt 7.3, entfällt.

### Dok. 055, 023b — Zeitfeld und Bell-Ungleichung (De/En)

2 + ε ist die Schranke lokaler Modelle, keine Aussage über die Natur: ε liegt für 810/1550 nm bei 9·10⁻³² und ist für gleiche Frequenzen null, gemessen sind Werte bis 2,828. Die Lesart der FFGFT ist
nichtlokal gekoppelt (Dok. 230, 401) mit der Schranke 2√2, vermindert um die Dämpfung aus Dok. 147 und 175.

**Prüfskript:** `2/python/Dok186_Skripte/pruef_186_055_kohaerenz_bell.py` (17/17), Abbildungen `abb_186_055.py`
**Register:** kein Eintrag.

## 23. Dezember 2026 — Bücher neu gebaut

### Gesamtserie, A-Serie und Einzelbücher (De/En)

Alle Bücher, die Texte aus dem Korpus enthalten, sind auf dem heutigen Stand der Dokumente neu gesetzt: die acht Teile der Gesamtserie (Paperback, Hardcover, eBook), das Gesamtbuch der A-Serie, „Quanten, Bell und Quantenrechner“, das Hyperbit-Buch und „Quantengravitation in der FFGFT“ (Dok. 403). Beim Ikosaeder-Buch und bei „Felder in der FFGFT“ (Dok. 366) hat sich kein Satz geändert; ihre Dateien bleiben.

In drei Büchern mit eigenem Text ist auch der Text nachgeführt. „Kein Anfang“: Der halbe Umlauf gilt heute auf einige Prozent [K]; der geschlossene Raum senkt den Quadrupol nur um 14 % und erklärt seine Schwäche nicht [X]; ob es gleiche Kreise am Himmel gibt, hängt an der offenen Länge des Raumkreises [S] (Dok. 408, 419). „Dunkle Materie“: Träger ist die Ladung des Zeitzyklus; das Kraftgesetz ist eine Regel für Galaxien und kein Grundgesetz; der Bullet Cluster und die Prüfgröße der Dunklen Energie stehen auf dem Stand von Dok. 414 bis 420. „FFGFT-Narrativ“: Die Bell-Korrelation trägt eine Dämpfung, die Kopplung ist nichtlokal, die Schranke ist 2√2 (Dok. 055, 147, 230, 401).

Umschläge der Gesamtserie und des Buchs zur Quantengravitation sind an die neuen Seitenzahlen angepasst (`2/kdp/Gesamtserie/README_KDP.md`). Die KPF-Dateien für Kindle sind am 24. Dezember 2026 für alle neu gebauten Bücher neu erzeugt.

Register: kein Eintrag.

## 23. Dezember 2026 — Gesamtserie: Teil 9

### Teil 9 — Quantengravitation, Zeitzyklus und Dunkle Materie (De/En, 235/219 Seiten im Paperback)

Der neunte Band der Gesamtserie enthält die Dokumente 396 bis 420 in fünf Teilen: Vorab-Festlegung, Bell, Einzellauf und Hyperladung; Quantengravitation, Dunkle Energie und Galaxienrotation; Nichtschließung, Dreiheit und Generationen; Kollaps und das Ende Schwarzer Löcher; die Ladung des Zeitzyklus. Er liegt als Paperback, Hardcover und eBook vor, mit Einleitung, Umschlägen und Kindle-Cover.

In allen Bänden zeigen Verweise und Zitatnummern jetzt auf das eigene Dokument. Bisher nahm LaTeX bei gleichen Schlüsseln in mehreren Dokumenten den letzten, und einzelne Nummern zeigten auf eine falsche Quelle oder Gleichung. Die Regel steht in `2/Sources/pri-end/T0_preamble_book_schluessel.tex`; Teil 1 bis 8 sind damit neu gesetzt. In Dok. 093 (De) ist das Literaturverzeichnis ergänzt, in Dok. 085 eine Quelle.

Register: kein Eintrag.

## 24. Dezember 2026 — Neutrinos in zwei Büchern

### „Quanten, Bell und Quantenrechner“ und „FFGFT-Narrativ“ (De/En)

Beide Bücher trennen jetzt, was die Algebra festlegt und was Lesart ist. Bewiesen ist die Selbstinversheit der Orbits von ν₁ und ν₂ [B]; dass diese Neutrinos deshalb physikalisch ihre eigenen Antiteilchen sind, ist eine Lesart [S] (Dok. 344). Das Narrativ nennt dazu die zweite Lesart mit drei Dirac-Neutrinos, die Werte für den neutrinolosen doppelten Betazerfall und die aktuelle Spanne der KamLAND-Zen-Grenze.

Register: kein Eintrag, der Punkt steht in R183.

## 24. Dezember 2026 — Webseiten, READMEs und Kurzfassung auf dem Stand R198

### Dok. 384 — FFGFT in Kurzfassung (De/En, je 24 Seiten)

Die Kurzfassung reicht jetzt bis Dok. 420. Neu gefasst sind der kosmische Sektor (Verlauf der Massen, Dok. 415 bis 419) und die Dunkle Materie als Ladung des Zeitzyklus (Dok. 414, 417, 418, 420). Im elektroschwachen Sektor gelten 2/9 und 11/8 als Näherungen. Die zweite, abweichende Statuslegende ist entfallen. Die HTML-Fassung zeigt jetzt auch die verbindliche Legende. Prüfskript `2/python/Dok384_Skripte/pruef_384_zusammenfassung.py` 121/121. Teil 8 der Gesamtserie enthält noch die Fassung davor.

### Webseiten und Textdateien

Die Seiten unter `2/html/` und die Startseite zeigen H₀ in der Form mit Exponent 10 statt 41/4, 2/9 und 11/8 als Näherungen und den Verlauf der Massen statt eines ausgeklammerten kosmischen Sektors. Die Einordnung in README De/En ist nachgezogen, `CITATION.cff` nennt v1.5.4. Frühe Textdateien in `2/` und `rsa/` tragen oben den Hinweis „Historischer Stand“ mit Verweis auf die gültigen Dokumente; `rsa/harmonic_eulerEn.md` ist jetzt englisch.

Register: kein Eintrag, die Punkte stehen in R153, R160, R161, R174 und R192 bis R198.

## 24. Dezember 2026 — Dunkle Materie: „Zyklusladung“ statt „Ladung“

### Dok. 025, 267, 280, 308, 313, 384, 396, 404, 405, 414 bis 420 (De/En)

Die Erhaltungsgröße des Zeitzyklus heißt jetzt durchgehend Zyklusladung, englisch cycle charge. Das Wort Ladung allein ist für die elektrische Ladung vergeben. Am Inhalt ändert sich nichts: Dunkle Materie ist in der FFGFT kein Teilchen, sondern diese Erhaltungsgröße; am Himmel wirkt sie wie kalte Dunkle Materie. Dateinamen und Skriptnamen bleiben. Webseiten, READMEs und Register sind angeglichen. Teil 9 der Gesamtserie und die eigenen Texte der Einzelbücher folgen beim nächsten Satz.

Register: kein Eintrag.

## 24. Dezember 2026 — Dok. 268 neu gefasst: Woher die Gipfel der Hintergrundstrahlung kommen

### Dok. 268 — Die Gipfel der Hintergrundstrahlung und das T⁴-Gitter (De/En, je 12 Seiten)

Die Lage der Gipfel folgt aus der Schwingung von Licht und gewöhnlicher Materie, bevor der Raum durchsichtig wurde. Mit dem Verlauf der Massen aus Dok. 419 kommen die ersten vier Gipfel auf 0,5 % der Planck-Ablesung von 2015 heraus [K]; die Mengen von gewöhnlicher Materie und Zyklusladung sind dabei an den Messungen bestimmt. Moden eines T⁴-Gitters und einer schwingenden Fläche scheiden als Ursache aus [X]. Das Verhältnis √6 : √14 : √26 bleibt als Zahlenvergleich. Die Abschnitte zur Skala R_H und zum Schwarzschild-Radius sind inhaltlich unverändert. Prüfskript `2/python/Dok267_268_Skripte/pruef_268_gipfel.py` 9/9.

Angeglichen sind Dok. 267, 277, 183, 384, 392, 409, 269, 271 und 272, dazu die Aussagen über Hintergrundstrahlung und Strukturbildung in Dok. 061, 063, 067, 069, 078, 086 und 156. Dok. 277 nennt jetzt die Erhaltungsgröße des Massenverlaufs [B].

Register: R200.

### Bücher — Neubau

Neu gesetzt sind Teil 1 bis 9 der Gesamtserie (Paperback, Hardcover, eBook, De/En), das Gesamtbuch der A-Serie, „Dunkle Materie“, „Kein Anfang“ und das Narrativ. Sie enthalten die Änderungen zur Ursache der Rotverschiebung (R199), zur Zyklusladung und zu den Gipfeln (R200). Umschläge sind dort neu erzeugt, wo sich Seitenzahl oder Rückseitentext geändert haben. Die KPF-Dateien der eBooks müssen neu erzeugt werden.

Register: kein Eintrag.

## 24. Dezember 2026 — Zwölf Klärungen aus dem Quellenvergleich zu den Erklärvideos

### Dok. 165, 243, 247, 255, 290, 306, 338, 340, 346, 348, 356, 384, 388, 398, 410, 419 (De/En)

Beim Erstellen der Videos wurden die Quelldokumente nebeneinander gelesen. An einigen Stellen sagten zwei Dokumente Verschiedenes, oder ein Vergleichswert war veraltet. Diese Stellen sind jetzt angeglichen.

**Welche Rate in Dok. 388 gemeint ist.** Mit H₀ = (π/2) ξ¹⁰ mₑ ist die feste Rate c/R* zur Abschlusslänge gemeint, 66,82 km/s/Mpc; die heutige Rate ist nach Dok. 419 67,96. Nachgerechnet sind die drei möglichen Lesarten von T⁴ = 16 H₀ mₑ³: Mit den heutigen Werten geht die Beziehung nicht auf [X], in der Epoche mit H = c/R* auch nicht [X], mit der heutigen Temperatur und der festen Länge R* trifft sie auf 0,12 σ [K]. Weil die Massen wachsen, ist sie kein Gesetz für alle Epochen; ob hinter dem Treffer mehr steckt, ist offen [S]. Dok. 165, 384 und 410 nennen das jetzt ebenso. Prüfskript `2/python/Dok388_Skripte/pruef_388b_epoche.py` 10/10.

**Neutrinosumme und Dunkle Energie.** Dok. 340 nennt die neuen Grenzen aus DESI DR2: 59,2 meV im üblichen Modell, 166 meV mit veränderlicher Dunkler Energie, 128 meV mit Supernovae [Q]. Der Wert der FFGFT, 64,3 meV, liegt damit im üblichen Modell über der Grenze und bleibt mit veränderlicher Dunkler Energie erlaubt. Die Grenze, die sich mit dem Verlauf der Massen aus Dok. 419 selbst ergibt, ist noch nicht gerechnet [S]. Dok. 419 nennt die neue Auswertung mit den Supernovae des Dark Energy Survey.

**Zuordnung der Orbits.** Dok. 348 ordnet Quarks und geladene Leptonen jetzt so zu wie Dok. 346, 347, 356 und 357: f₃ für die Quarks, f₄ für die geladenen Leptonen [SETZUNG]. Die Kopplungsmatrizen hängen davon nicht ab, es dreht sich nur ein Vorzeichen um [B]. Prüfskript `2/python/Dok348_Skripte/pruef_348_ckm.py`, alle Prüfungen bestanden. Bewiesen ist der Dreierzyklus der Orbits [B]; dass seine drei Elemente die drei Generationen sind, ist gesetzt [SETZUNG] (Dok. 346, 348, 356, wie in Dok. 411). Dass es kein neutrales farbiges Teilchen gibt, steht in Dok. 346 jetzt als Zuordnung nach dem Standardmodell.

**Status von ξ und der kleinsten Zeit.** Dok. 338 führt ξ aus den Galois-Gruppenordnungen als Übereinstimmung innerhalb der Struktur; ξ selbst ist gesetzt (Dok. 384). In Dok. 306 sind die Zahlenwerte am dichten Pol gerechnet, die Existenz einer kleinsten Zeit ist eine eigene Voraussetzung (Dok. 403). Dok. 398 nennt die Herleitung aus Dok. 403 (R178) jetzt schon in der Zusammenfassung.

**Information und Träger.** Dok. 255 liest Landauers und Vopsons Gleichung jetzt über den Träger: Ein Bit hat keine eigene Masse, und k_BT ln 2 ist der thermische Sonderfall von ħc/L (Dok. 247, 257, 326). In Dok. 247 und 290 steht dazu, dass die Wärme beim Löschen am Träger entsteht. Dok. 243 nennt ξ/(2π) Auflösungsboden statt Landauer-Kosten, denn es ist eine reine Zahl.

Die Bücher enthalten noch die Fassungen davor.

Register: kein Eintrag. Die Punkte sind in den Dokumenten selbst geklärt.

## 25. Dezember 2026 — Dok. 045: G aus ξ in natürlichen Einheiten

### Dok. 045 — Die Grundform, der Umrechnungsfaktor und die Herkunft von π² (De/En, 7 Seiten)

Die Nummer 045 war frei; unter ihr stand bis 2025 ein früheres Dokument zum selben Thema. In natürlichen Einheiten ist G = 1. Zu berechnen ist, wie schwer ein Teilchen in Planck-Massen ist: ξᵢ = 2√mᵢ und ξᵢ = fᵢ·ξ [B]. Der Faktor fᵢ wurde im August 2025 aus der Messung zurückgerechnet, jetzt liefert ihn die Leptonleiter aus ξ [B].

**Umrechnung nach SI.** Sie steckt im Verhältnis der Elektronmasse zur Planck-Masse. C_conv aus Dok. 012 ist dieselbe Umrechnung und keine eigene Eingabe [B].

**Herkunft von π².** Dok. 149 enthält eine an den Messwert angepasste 10. Zählt man statt der Zellen eines Würfels die Punkte des D₄-Gitters in einer Kugel mit dem Radius von f kürzesten Schritten, wird daraus π² [B]. Die Kugel ist gesetzt, und die Lesart wurde gefunden, als der Zahlenwert schon bekannt war [SETZUNG]. Mit dem Elektron als Anker ist G = 64/(9π⁶)·ξ¹¹·ħc/m_e² = 6,672·10⁻¹¹, das sind −0,03 % gegen den Messwert [K]. Mit Myon und Tau als Anker bleiben +1,0 % und +3,1 %, die Reste der Leiter [S].

Dok. 012, 149, 383 und 387 verweisen darauf, Dok. 013 (En) nennt jetzt den richtigen Dateinamen. Prüfskript: `2/python/Dok045_Skripte/pruef_045_G_natuerlich.py` (39/39).

Register: R201 (Rest der Ein-Anker-Kette aus R141 mit dem Elektron als Anker erklärt; Brückenliste angepasst).

---

## 25. Dezember 2026 — Bücher neu gebaut; Zeitaussage in Dok. 063, 068, 081, 095

**Dok. 063, 068, 081, 095 (De/En).** Das Universum heißt dort nicht mehr „ewig“, sondern wie in
Dok. 025: geschlossener Raum ohne Expansion, kein erster Augenblick, die Massen wachsen. Dok. 081
nennt dazu die ausgerollte Dauer von rund 13,7 Milliarden Jahren; wie sich der Zeitkreis schließt,
ist offen [S].

**ξ-Form in den Buchtexten.** ξ = 2√G·m und G = ξ²/(4m²) stehen jetzt auch in „Gott würfelt nicht“
(Kap. 2, 6, 7), „Das Kosmische Gehirn“ (Kap. 13) und „Von α=1“ (Kap. 6), jeweils De und En. Die
SI-Zahlenformel mit m_e und C_conv bleibt.

**Satz.** Dok. 149: Erläuterung aus der Formelzeile in den Text gezogen (Überlauf bei 6 × 9 Zoll).
Dok. 346 En: Einleitungssatz im Theorem B wie in der deutschen Fassung. Das Häkchen ✓ fehlte in
„Sieben Rätsel“, „Gott würfelt nicht“ und Buch 157 und wird jetzt gedruckt.

**Neu gebaut.** Gesamtserie Teil 1 bis 9 (eBook, Paperback, Hardcover), A-Serie, Dunkle Materie,
Kein Anfang, Narrativ, QM/Bell/QC, Quantengravitation (155/143 Seiten, unverändert), Sieben Rätsel,
Gott würfelt nicht, Buch 157, Das Kosmische Gehirn, Von α=1. Seitenzahlen und Umschläge der
Gesamtserie: `2/kdp/Gesamtserie/README_KDP.md`. Ränder und Satzprotokolle geprüft.

**Buch 157 entfernt.** Die zehn Kapitel von „Die T0-Theorie“ stehen auch in „Gott würfelt nicht“
und in Teil 3 der Gesamtserie. Dok. 157 (Zeitpfeil) ist davon nicht betroffen.

**Das Kosmische Gehirn (De/En).** Die Titelseite nennt 42 Kapitel. Neuer Umschlag für Paperback,
Hardcover und Kindle: `2/kdp/KG_Kosmisches_Gehirn/`.

---

## 25. Dezember 2026 — Dok. 421: Die Massenlücke der starken Kraft

### Dok. 421 — Was die Sicht der FFGFT an der Frage ändert (De/En)

Gluonen haben keine Masse, und trotzdem ist jeder Zustand aus reinem Gluonfeld schwer. Ein Beweis dafür fehlt (Millennium-Problem). Das Dokument prüft, was die FFGFT an der Frage ändert.

**Von außen gesehen.** Gluonen sind nicht im Proton eingesperrt. Jedes System trägt seinen eigenen Torus mit dem Halbmesser ħ/(mc) (Dok. 182), und dem des Protons stehen wir von außen gegenüber (Dok. 319). Zu fragen ist dann nicht, warum die Lücke stehen bleibt, wenn unser Raum wächst, sondern warum reines Gluonfeld einen größten eigenen Torus hat. Beides ist gleichwertig [B]. Dass die Lücke 42 Größenordnungen über der kleinsten Energie des Lichts liegt, ist der Abstand zweier Tori [K].

**Was Rechnungen zeigen.** In jedem geschlossenen Raum mit kleinster Länge gibt es eine Lücke [B]; das Gluonfeld ist dafür als Gitterfeld angesetzt [SETZUNG]. Der Raum bestimmt die Masse nur, solange er kleiner ist als der eigene Torus des Gluonsystems [Q].

**Photon und Gluon.** Von Fixpunkt zu Fixpunkt bekommt jedes der acht Gluonen eine eigene Phase, das Photon keine. Trägt das ganze Feld diese Phase [SETZUNG], gibt es auf dem geschlossenen Torus kein überall gleiches Gluonfeld [B]. Nach dem Ausrollen der Zeit behalten sechs der acht Gluonen ihre Phase [B].

**Die Größe.** Aus α_s(m_τ) = 3 ξ^(1/4) (Dok. 160) folgt Λ_QCD = 349 MeV gegen 338 ± 10 MeV aus Gitterrechnungen, und damit eine Lücke von 1,70 ± 0,05 GeV gegen 1,65 ± 0,02 GeV [K]. Der größte eigene Torus hat 0,12 fm Halbmesser. Λ_QCD hängt exponentiell von ξ^(−1/4) ab und steht deshalb nicht auf der ξ-Leiter [B].

**Was offen bleibt.** Der Beweis, dass es diese Grenze gibt. ξ kann ihn nicht liefern, denn in der reinen Zahl kommt es nicht vor [S].

Prüfskript: `2/python/Dok421_Skripte/pruef_421_massenluecke.py` (41/41).

### Dok. 319 und 372 (De/En) — Innen im Ganzen, außen gegenüber dem einzelnen Torus

Dok. 319 trennt beides ausdrücklich: Auf das Ganze gibt es keine Außenperspektive, dem Torus des Protons stehen wir von außen gegenüber. Im Abschnitt zu Λ_QCD steht dazu, dass 1 fm die Ausdehnung des Protons ist und 0,21 fm sein Zyklus. Dok. 372 beschreibt die Gluonen als Wellen auf dem Torus des Protons, die uns gebunden erscheinen, und Confinement als Auswahlregel.

### Dok. 318, 322 und 372 — Λ_QCD und der Lauf der Kopplung

Die drei Dokumente führen beides wie Dok. 421 als hergeleitet [K]: Aus α_s(m_τ) = 3 ξ^(1/4) folgen α_s(M_Z) = 0,119 und Λ_QCD = 349 MeV für drei, 222 MeV für fünf Quarksorten. Offen bleibt das Verhältnis der Hadronmassen zu Λ_QCD [S]. Dok. 318 beschreibt Gluonen wie Dok. 319 und 421 als stehende Wellen auf dem Torus ihres Systems. Dok. 318 und 372 sind in beiden Sprachen angeglichen, Dok. 322 in der deutschen Fassung; die englische hat die Tabelle der offenen Punkte nicht.

### Dok. 319, 321, 324 (De/En) — Reichweite der Confinement-Aussage

Confinement als T_R = 0 ist dort jetzt als Auswahlregel für farblose Zustände geführt. Flächengesetz und Massenlücke gehören zur Dynamik und folgen daraus noch nicht [S]. Dok. 321 nennt auch, dass T_R = 0 allein nicht genügt: Ein einzelnes Gluon erfüllt es und trägt doch Farbe. In Dok. 319 sind die offenen Fragen zu Photon und Gluon, zu Λ_QCD und zum Lauf von α_s auf den Stand von Dok. 409 und 421 gebracht. Die Tabelle in Dok. 321 En entspricht jetzt der deutschen.

Register: R203 (neu); R122 und R163 ergänzt, Brückenliste angepasst.

## 26. Dezember 2026 — Dok. 320, 322, 373 und 384 nachgeführt

### Dok. 373 und 384 (De/En) — Starke Kopplung und Λ_QCD

Beide Dokumente führen den Lauf der starken Kopplung und Λ_QCD wie Dok. 421 als hergeleitet [K]. Offen bleiben das Verhältnis der Hadronmassen zu Λ_QCD, das Flächengesetz und die Massenlücke [S]. In der Bestandsaufnahme von Dok. 373 steht Confinement als Auswahlregel. Dok. 384 nennt α_s(M_Z) = 0,1191 und Λ_QCD = 349 MeV im Abschnitt zu den Quarks und in der Tabelle der prüfbaren Aussagen. Das Prüfskript `2/python/Dok384_Skripte/pruef_384_zusammenfassung.py` rechnet beide nach und fragt m²G = ξ²/4 in der Form von R202 ab (125/125). Die HTML-Fassung ist neu erzeugt.

### Dok. 320 und 322 (De/En) — Neutrinomassen und Selbstadjungiertheit

Dok. 320 stellt im Kasten zur atmosphärischen Massendifferenz die gültige Ableitung aus Dok. 340 voran (1,0 % und 0,5 %) und zeigt daneben, wie weit die Fixpunkte allein führen (+16,0 %). Dok. 322 und 384 führen die Selbstadjungiertheit von F̂ auf dem Stand von Dok. 408: Auf dem ganzen Raum gilt sie genau bei reellen Sektorwerten, und für reelle Felder ist der Realteil erzwungen [B].

### Dok. 318 bis 324, 372, 373 und 384 (De/En) — Wo die Rechnungen stehen

Direkt unter den Statusmarkern steht jetzt ein Absatz „Wo die Rechnungen stehen“. Er nennt für jedes Ergebnis das Skript mit vollem Pfad und, wo nötig, den Teil darin; die Pfade sind Links auf das Repository. Die Skripte liegen zum Teil in Ordnern mit anderer Nummer, zum Beispiel `pruef_319_proton_torus.py` in `2/python/Dok332_Skripte/` und `323_verify.py` in `2/python/Dok320_321_322_Skripte/`.

**Skripte.** `320_verify.py` und `320_322_verify.py` rechnen m_ν3 = 54,11 meV und Δm²₃₂ = 2,845·10⁻³ eV² wie in Dok. 320 (R87). `320_dm32_neutrino_verify.py` vergleicht zusätzlich mit der gültigen Ableitung aus Dok. 340 (Teil 5). Die Ausgabe von `327_selbstadjungiertheit_F_verify.py` gibt zum ganzen Raum den Stand von Dok. 408 wieder.

Teil 7 und Teil 8 der Gesamtserie enthalten noch die Fassungen vor Dok. 421 (Dok. 318 bis 324, 372, 373, 384).

Register: R203 ergänzt.

## 26. Dezember 2026 — Dok. 422: Vom Quark zum Proton

### Dok. 422 — Was aus der Dreiheit folgt und was offen bleibt (De/En)

Ein Quark ist ein Drittel eines Umlaufs. Erst drei schließen sich, und erst das Geschlossene hat einen eigenen Torus und eine eigene Masse. Das Dokument rechnet aus, was daraus für Masse und Größe folgt.

**Die Regel.** Für Quarks zählt von den Leptonen nur, was beim Wechsel der Farbe gleich bleibt: das Gewicht 3M = (m_e + m_μ + m_τ)/2 = 941,55 MeV und die dreifache Phase 3·2/9 = 2/3 [SETZUNG]. Dass die beiden Faktoren drei zu strange, charm und bottom passen, hat Rivero 2011 bemerkt [Q]. Die Farbe liefert einen Grund dafür, eine Herleitung aus dem Torus steht noch aus [S].

**Massen.** Ohne Anpassung kommen heraus: strange −1,3 %, charm +6,8 %, bottom +0,3 %, Top +0,4 % und das Proton +0,35 % [K]. Strange und Top sind die beiden Lösungen einer Gleichung zu charm und bottom [B]; das beantwortet, warum in Dok. 189 gerade diese beiden aus der Reihe fallen. Die Protonmasse ist das 2,70-Fache von Λ_QCD, Gitterrechnungen geben 2,78 ± 0,08 [K].

**Größe und Flächengesetz.** Drei Stränge [SETZUNG] und ein Viertel für das Feld [B] geben für das Proton das Vierfache seines Torus, 0,841 fm; das ist eine Abschätzung auf 10 bis 20 % [K]. Das Flächengesetz folgt aus der Massenlücke, wenn sie für jeden Rand besteht (Chatterjee 2021) [E].

**Was offen bleibt.** Eine Herleitung der Regel, der Abstand bei charm, welche Quarkmasse gemeint ist, up und down, die übrigen Hadronen und der Beweis der Massenlücke [S].

Prüfskript: `2/python/Dok422_Skripte/pruef_422_quark_proton.py` (39/39).

### Dok. 319 (De/En) — Wie die Quarks zusammenpassen

Ein eigener Abschnitt mit Bild stellt den Zusammenhang im Ganzen dar: Ein Quark allein bleibt offen, drei Quarks schließen sich, ein Quark und ein Antiquark auch. Er sagt dazu, woher das Gewicht des Protons kommt und was die Gluonen tun.

### Lean — Quarks.lean

Das Modul `2/lean/FfgftMathlib/FfgftMathlib/Quarks.lean` enthält 47 Sätze ohne `sorry` und ohne eigene Axiome [L]. Bewiesen sind: wann sich Quarks und Antiquarks schließen, was beim Farbwechsel gleich bleibt und dass es nicht mehr ist, die Massen aus der Regel als Schranken, die beiden Lösungen zu charm und bottom, das Viertel für das Feld und dass Λ_QCD keine Potenz von ξ ist. Festgehalten ist auch, was nicht geht: Der Ansatz n²/(3m) aus Dok. 189 legt keinen Wert fest, und Quarks gleicher Ladung erfüllen die Koide-Beziehung nicht. Die Regel selbst kann Lean nicht beweisen. Beide READMEs im Lean-Ordner sind angepasst.

### Dok. 006, 189, 289, 318, 321, 324, 372, 373, 384, 402 und 421 (De/En) — auf den Stand von Dok. 422 gebracht

Die Stellen zu den Quark-Vorfaktoren, zur Protonmasse, zur Größe des Protons und zum Flächengesetz verweisen auf Dok. 422. Dok. 189 nennt die Genauigkeit der Quarkmassen nach PDG 2024.

### 70 weitere Dokumente (De/En) — Wo die Rechnungen stehen

Der Absatz „Wo die Rechnungen stehen“ steht jetzt auch in Dok. 005, 016, 020, 022, 023, 023a, 023b, 025, 076, 091, 127, 176, 180, 186 (nur De), 189, 230, 253, 263, 267, 271, 274, 275, 282 bis 286, 288 bis 291, 293 bis 295, 304, 305, 308, 310, 312 bis 317, 326 bis 330, 332, 335, 336, 338 bis 341, 344, 346 bis 348, 350 bis 352, 356, 361 bis 363, 366, 369 und 403. In Dok. 016 und 336 nennt auch der Text die gültigen Skriptnamen. Anhang A zu Dok. 312 verweist auf den Abschnitt statt auf Zeilennummern.

**Dok. 330** steht auf dem Stand von Dok. 408 und 409: F̂ ist auf dem ganzen Raum genau bei reellen Sektorwerten selbstadjungiert [B], und die neun Fixpunkte bleiben bei der Verdampfung eines Schwarzen Lochs erhalten [B]. Prüfskript `2/python/Dok330_Skripte/pruef_330_2_fixpunkte_rn.py` 9/9.

### Webseiten

`2/html/narrativ.html` nennt Λ_QCD und den Hadronsektor auf dem Stand von Dok. 421 und 422. Dort und in `2/html/ffgft_lagrangian_mehrwert.html` steht m²G = ξ²/4 in der Form von R202.

Die Gesamtserie enthält noch die Fassungen davor. Inhaltlich betrifft das Teil 7 (Dok. 318, 319, 321, 322, 324, 330) und Teil 8 (Dok. 372, 373, 384), mit einzelnen Sätzen auch Teil 1, 5, 6 und 9 (Dok. 006, 189, 289, 402).

Register: R204 (neu); R203 ergänzt, Brückenliste angepasst.

## 26. Dezember 2026 — Dok. 423: Wo die Neutrinos sitzen

### Dok. 423 — Vier Orbits, vier Teilchensorten (De/En, je 11 S.)

Dok. 340 verteilt die drei Neutrinos auf drei Orbits von GF(27)*, und einen davon führt Dok. 346 als Orbit von Elektron, Myon und Tau. Das Dokument löst den Widerspruch auf.

**Der Sitz der Neutrinos.** Von den vier Orbits liegt nur O₁ auf den neun Fixpunkten des Trägers, denn nur seine drei Elemente haben die Spur null und liegen auf einer Geraden. Das gilt für jeden der zwölf Erzeuger [B][L]. Dass Neutrinos an Fixpunkten sitzen, ist gesetzt (Dok. 320, 411) [SETZUNG]. Also gehören alle drei zu O₁, wie es Dok. 354 und die erste Fassung von Dok. 346 schon hatten. Die Massen aus Dok. 340 bleiben unverändert [K]; O₃ und O₄ liefern dort nur die Zahlen.

**Vier Sorten.** Jeder Orbit hat eine Stufe N von 0 bis 3, den Logarithmus des Exponenten zur Basis 2 modulo 4. Spur mal Stufe, durch drei geteilt, gibt genau die Ladungen 0, ±1/3, ±2/3 und ±1 [B][L]. Von 24 möglichen Zuordnungen sind nur zwei mit der Multiplikation verträglich [B][L]. Gesetzt ist diejenige, in der die geladenen Leptonen in O₄ bleiben; dann sitzen die Down-Quarks in O₂ und die Up-Quarks in O₃ [SETZUNG]. Isospin, Hyperladung und Farbklasse folgen aus derselben Stufe [B][L].

**Was sich ändert.** Der quadratische Rest modulo 13 steht für den schwachen Isospin und nicht für elektrische Neutralität; neutral ist, was Spur null hat. Weil auch das Einselement Spur null hat, ist Schritt 4 der Kette in Dok. 355 geschlossen. In der zweiten Lesart (Majorana) tragen alle drei Neutrinos zum Doppelbetazerfall bei, zusammen 7,1 meV statt 6,0 meV [S]; Hauptlesart bleibt Dirac.

**Was offen bleibt.** Warum die Ladung der Stufe folgt, und die Wahl zwischen den beiden verträglichen Zuordnungen [S].

Prüfskript: `2/python/Dok423_Skripte/pruef_423_neutrino_orbit.py` (45/45). Lean: `2/lean/Dok339_Pilot/FfgftPilot/Dok423.lean` (22 Sätze ohne `sorry`) [L].

### Dok. 007, 022, 320, 330, 340, 342 bis 348, 353 bis 357, 363, 372, 373, 384, 390, 400 und 411 (De/En) — auf den Stand von Dok. 423 gebracht

Neu gefasst sind Satz A, B, C und E von Dok. 346, Satz A und D von Dok. 347 und Satz B von Dok. 348, dazu die Belegtabelle in Dok. 357. Dok. 400 enthält eine berichtigte Formel: Die vierte Wicklungszahl ist modulo 3 gleich −3Q und nicht gleich N [B]. Dok. 411 beantwortet die offene Frage, warum f₁ als einziger Orbit keine Basis bildet.

Prüfskripte angepasst: `pruef_340_neutrino_galois.py` (13/13), `pruef_343f_zweite_schicht.py`, `pruef_346_ladungsquantisierung.py`, `pruef_347_gell_mann.py` (22/22), `pruef_348_ckm.py`, `pruef_353_koide_amplitude.py` (11/11), `pruef_355_ssb.py` (24/24), `pruef_400_hyperladung_anomalie.py` (24/24). Das Teilchenbild zu Dok. 356 ist mit den neuen Orbits gezeichnet.

README, DOCUMENTS und `2/lean/README.md` sind angepasst. Die Bücher (Narrativ, QMB) und die Webseiten enthalten noch die alte Zuordnung.

Register: R206 (neu); Verweise bei R108, R110, R111, R164 und R183, Brückenliste angepasst.


## 26. Dezember 2026 — Dok. 364: Reduktion modulo 5; PDFs und Bücher neu gebaut

### Dok. 364 (De/En) — Warum 5³ in 1/ξ steht

Neuer Abschnitt „Reduktion modulo 5“. Das D₄-Gitter der Hurwitz-Quaternionen modulo 5 ist der Matrixring M₂(F₅) mit 625 Punkten. Die Elemente der Norm 1 bilden SL(2,5), das binäre Ikosaeder mit 120 Elementen; die 24 Einheiten des Gitters haben darin den Index 5. Daraus folgt die Zählung 1/ξ = 12·5⁴ = 60·5³ = 7500 [B]; die Gleichsetzung mit 1/ξ ist gesetzt [SETZUNG]. Nur die Primzahlen 3 und 5 geben dabei Drehgruppen. 60 = 12·5 ist die Zahl der Drehungen des Ikosaeders.

**Zwei Wege mit verschiedener Wurzel.** Der Higgs-Weg geht vom Vakuum und von gemessenen Größen aus und bleibt die ursprüngliche Begründung von ξ. Die Geometrie zählt nur, Messwerte kennt sie nicht. Keiner der beiden Wege benutzt den anderen, darum ist ihr Treffen auf rund 2,3 % eine Aussage und kein Rechenfehler.

**Nur ganze Zahlen.** In der Rechnung kommt keine Gleitkommazahl vor. Nichts wird gerundet, das Ergebnis ist exakt, und die Schritte lassen sich beweisen und nicht nur nachrechnen. Das gilt auch für (m_μ/m_e)² = 43200. Exakt ist die Rechnung innerhalb der FFGFT; der Abstand zu den Messwerten bleibt (0,5 % bei m_μ/m_e).

Verweise darauf in Dok. 009, 149, 340, 384 und 385 (De/En).

Prüfskript: `2/python/Dok364_Skripte/d4_mod5_ikosaeder.py` (27/27).

### Satz (De/En)

Dok. 095: umrahmte Formel zweizeilig, sie lief im Hardcover über den Rand. Dok. 076 und 176: Bilanz- und Aufwandstabellen auf Satzbreite gesetzt (Überlauf in Teil 2 und 4). Dok. 023: zwei Literaturverweise zeigten auf das Verzeichnis von Dok. 023a und blieben im Einzeldokument leer; sie stehen jetzt als Angabe im Text. Dok. 320 En: fehlende Sprungmarke zum Abschnitt über die Eichstruktur. Dok. 242: Tabellen ohne eigenes `\adjustbox`, das im A4-Satz einen Fehler gab. Dok. 252: im A4-Rahmen fehlte `\documentclass`. A160: in der CHSH-Formel waren die Striche bei a′ und b′ als Akzent gesetzt. Narrativ De/En/Ja: Pfad zum Teilchenbild von Dok. 356 berichtigt.

Im Satzspiegel 6 × 9 Zoll liefen einzelne Formeln und Tabellen über den Rand; sie sind jetzt umbrochen: A060, A075, A142, A150, A266, A267 En und A283, die Qubit-Tabelle im Buch „Quanten, Bell und Quantenrechner“, Felder in der FFGFT En, Hyperbits De, Gott würfelt nicht En und die Tabellen im Narrativ Ja. Im A-Serie-Gesamtbuch beginnt ein Kapitel auf der nächsten freien Seite und nicht mehr immer rechts. Das spart rund 45 Leerseiten: 527 Seiten De, 506 En. KDP erlaubt beim Hardcover höchstens 550.

### Neu gebaut

Alle Einzel-PDFs, deren Quellen neuer waren als das PDF (673 der Hauptreihe, 104 der A-Serie, dazu Dok. 423). Gesamtserie Teil 1 bis 9 in allen Formaten, mit neuen Druckumschlägen. A-Serie-Gesamtbuch (Druck und Kindle). Quantengravitation (160/151 Seiten, mit Umschlägen). Narrativ De/En/Ja, Dunkle Materie, Kein Anfang, QM/Bell/QC, Hyperbits, Felder in der FFGFT En, Ikosaeder, Das Kosmische Gehirn (266/255 Seiten, mit neuen Umschlägen), Gott würfelt nicht, Sieben Rätsel, Von α=1. Ränder der Druckausgaben geprüft. Seitenzahlen: `2/kdp/Gesamtserie/README_KDP.md`. Die KPF-Dateien der eBooks sind noch aus den alten PDFs.

Register: kein Eintrag.


## 27. Dezember 2026 — Umbruch und Sprache aller Dokumente geprüft

### Einzeldokumente (De/En)

Alle Einzeldokumente und die A-Serie sind Seite für Seite auf Umbruchfehler durchgesehen und neu gebaut. Drei Fehler kamen vielfach vor und sind im Vorspann (`T0_preamble_standalone_A4_De/En`) behoben: Ohne nummeriertes Kapitel hießen Abschnitte und Gleichungen .1, .2 statt 1, 2. Der Abstract bekam eine eigene Seite, sodass der Titel allein stand. Jedes weitere Kapitel und das Literaturverzeichnis begannen auf einer neuen Seite. Anhänge zählen jetzt A, B, C, und in den deutschen Dokumenten heißt der Abstract „Kurzfassung“.

Einzeln behoben sind Überschriften, die allein am Seitenende standen, doppelte Überschriften und Verzeichnisse, Tabellen, Formeln und Skriptpfade über dem Rand, Box-Titel und Sternchen, die als Quelltext gedruckt wurden (Dok. 049, 052, 074, 095, 127, 145, 248 bis 250, 254, 270 und weitere), sowie Titelblätter mit dem Dateinamen statt des Titels (Dok. 203 bis 207).

**Dok. 091.** Abbildung 2 hatte nur eine Bildunterschrift. Das Bild ist aus der Gleichung im Text berechnet: `2/python/Dok091_Skripte/abb_091_xi_beta.py`. Für β < −0,413 gibt es keine Lösung, knapp darüber zwei. Abbildung 1 fehlt weiterhin.

**Dok. 122.** Zwei Dialogfloskeln sind durch sachliche Sätze ersetzt. **Dok. 354 De.** Der Titel nennt jetzt zwölf Erkenntnisse wie der Text. **A260 bis A264 De.** Die Titel trugen alte Nummern; der Titel von A264 passt jetzt zum Inhalt.

### Sprache

Alle LaTeX-Quellen sind Absatz für Absatz auf fremdsprachige Reste geprüft. In englischen Dokumenten standen noch „Dok.“, eine deutsche Tabellenzeile (Dok. 027) und ein deutscher PDF-Titel (Dok. 184), im Rahmen von Dok. 173 De englischer Text. Das ist behoben. Der Marker heißt in den englischen Fassungen einheitlich [SETZUNG]. Fremdsprachig bleiben Zitate und Buchtitel.

### Bücher

Alle Bücher sind mit diesen Quellen neu gebaut, Ränder und KDP-Seitengrenzen geprüft. Seitenzahlen: `2/kdp/Gesamtserie/README_KDP.md`.

Register: kein Eintrag.


## 27. Dezember 2026 — Dok. 354: einfache Erklärung zum Higgs, Dok. 091: Abbildung 1, Doppel entfernt

### Dok. 354 — Einfach erklärt (De/En)

Neuer Abschnitt nach der Kurzfassung. Er erklärt ohne Formeln, wie Higgs-Feld, Vakuum und Higgs-Teilchen in der FFGFT zusammenhängen: Das Higgs-Feld ist das Zeitfeld, umgekehrt gelesen, das Vakuum sein Grundzustand und das Higgs-Teilchen eine Schwankung der Masse. Der ausgerollte Raum ist das Bild, der Torus das Original (Dok. 285). Gemessen ist die Resonanz bei 125 GeV [E]; dass sie als eigenes Teilchen erscheint, ist eine Lesart [S].

### Dok. 091 — Abbildung 1 (De/En)

Die Abbildung fehlte, und die Bildunterschrift kündigte ein Unsicherheitsband über den Cutoff-Faktor α an. Ein solches Band gibt es nicht: α steckt über ξ = A₃α⁴ bereits in ξ und wählt nur den Punkt auf der Kurve ξ(γ). Zu ξ = 4/30000 gehören α ≈ 0,38 und γ ≈ −7,95 mit L_ξ ≈ 100 µm. Skript: `2/python/Dok091_Skripte/abb_091_xi_gamma.py`. Der Satz, die CMB-Temperatur fixiere ξ fast vollständig, ist berichtigt: Sie legt die Kurve fest.

### A271, A272, A280, A281 — Belege geprüft (De/En)

Die als rekonstruiert oder unvollständig markierten Einträge sind bibliographisch geprüft, die Vermerke entfernt. Zwei Belege waren falsch oder ungenau: Der Titel der Arbeit von Lairez existierte so nicht, gemeint ist arXiv:2409.15085 (2024). Für T₂ von rund 100 µs stand Arute et al. (2019); dafür ist jetzt Kim et al. (2023) mit Median 127 µs angegeben. Wiener hat die Seitenangabe erhalten.

### Doppelte Dokumente

Gelöscht sind Dok. 018 in der Fassung g2-10 (gleicher Inhalt wie g2-12), 060a (gleich mit `060_musical-spiral-137-`), 186a (gleich mit `186_FFGFT_Photonik`) und die leere Hülle 144a (Inhalt in Dok. 143 und 144). Verweise auf g2-10 in `DOCUMENTS` und im Buch „Von Alpha = 1“ zeigen auf g2-12.

**170a (Das Gehör) ist kein Doppel.** Das Dokument war am 1. Juni durch eine leere Seite ersetzt und am 3. September mit den übrigen gelöscht worden. Es ist aus der Git-Historie wiederhergestellt (16 Seiten, De/En). 006a ist eine ältere Fassung von Dok. 006 und 046 und bleibt gelöscht.

Dok. 187 En trägt jetzt den eigenen Titel statt den von Dok. 186. Neu gebaut sind die Bücher Teil 3 und Teil 8 mit Umschlägen, der A-Serie-Gesamtband und „Von Alpha = 1“.

Register: kein Eintrag.


## 27. Dezember 2026 — Dok. 205, 384: was „Torus“ heißt, Dok. 320: Status von T·m = 1

### Dok. 205 und 384 — Der Torus als mathematische Struktur (De/En)

Beide Einstiegstexte sagen jetzt ausdrücklich, dass der Torus eine mathematische Struktur ist und kein Gegenstand mit fester Größe. Dieselbe Struktur wird mehrfach angewendet und ist je nach Skala zu lesen: für jedes System mit eigenem Halbmesser ħ/(mc) (Dok. 182 [SETZUNG]), für das Ganze mit der Abschlusslänge (Dok. 312). Gleich bleibt die Art der Schließung, nicht das Maß (Dok. 262). Der Torus legt fest, welche Schwingungen erlaubt sind; er ist nicht die Gestalt des Feldes im Raum (Dok. 366).

### Dok. 320 — T·m = 1 (De/En)

Der Text nannte die Relation „keine Annahme“, die Tabelle führte sie als [SETZUNG]. Beides steht jetzt getrennt wie in Dok. 354: Für jedes Teilchen ist sie hergeleitet [B], als Zeitfeld auch im Vakuum ist sie eine [SETZUNG].

### Dok. 241 — Der Torus beschreibt die Natur (De/En)

Der Satz, die Modenstruktur des Torus sei „die Natur selbst“, ist angepasst: Sie beschreibt, wie die Natur gebaut ist. Das passt zum folgenden Abschnitt desselben Dokuments, der Geometrie und Maßstäbe Sprachen nennt, und zu Dok. 095, 261 und 262.

Gelöscht sind die vier Rahmendateien von Dok. 018 in den Fassungen g2-11 und Rev10, deren Kapiteldateien es nicht mehr gibt. Neu gebaut sind die Bücher Teil 5, 7 und 8, dazu die Umschläge von Teil 5.

Register: kein Eintrag.

## 27. Dezember 2026 — Dok. 424: Warum das Vakuum nicht leer ist

### Dok. 424 — Das Higgs-Feld als ausgezeichnete Richtung (De/En, je 8 S.)

Dok. 354 und 355 setzten eine endliche Eigenzeit des Vakuums und schlossen daraus, dass das Higgs-Feld nicht null ist. Diese Setzung entfällt. Linke Zustände treten als Paar auf, rechte einzeln (Dok. 409, 410 [SETZUNG]). Die Masse eines Quarks oder geladenen Leptons verbindet beide, und dafür muss das Vakuum eine Richtung auszeichnen; diese Richtung ist das Higgs-Feld. Hat auch nur eines dieser Teilchen eine Masse, so ist es nicht null [B]. Von den vier elektroschwachen Drehungen lässt jede Richtung genau eine übrig, deshalb bleibt das Licht masselos [B]. Aus der Geschlossenheit des Torus oder dem Defekt je Umlauf folgt das Higgs-Feld nicht [X]. Offen bleiben seine Größe, die Form des Potentials und wie die Richtung auf dem eingerollten Träger verteilt ist [S].

Prüfskript: `2/python/Dok424_Skripte/pruef_424_vakuum_richtung.py` (23/23). Angepasst sind Dok. 320, 354, 355, 356, 357, 384, A190, A192, „Jenseits der Matrix“ (De/En/Ja) und das README des Lean-Pakets. Register: R207.

### Dok. 165 und 387 — Woher die Zehn kommt (De/En)

Der Exponent 10 bei H₀ zählt, wie oft ξ vorkommt; in einem anderen Zahlensystem verschwindet er nicht [B]. Auf die Planck-Energie bezogen fällt das π weg: ħH₀/E_P = (2/15)·ξ^(31/2). Das Ikosaeder, aus dem die 60 in 1/ξ kommt, hat zehn dreizählige Achsen; das ist ein Kandidat, mehr nicht [S]. Bei v/E_P in Dok. 387 ist die Zehn keine Zehnerpotenz: 10·π/2 = 5π [B].

Prüfskript: `2/python/Dok165_Skripte/pruef_165_zehn.py` (9/9). Register: kein Eintrag.

### Dok. 230 — Der Messvorgang, einfach erklärt, und beliebig viele Ausgänge (De/En)

Zwei neue Unterabschnitte. Der erste erklärt die Messung als Grat zwischen zwei Tälern: Auf welcher Seite der Zustand liegt, entscheidet, wohin er rollt. Der zweite gibt die Regel für beliebig viele Ausgänge und beweist: Bevorzugt der Messapparat innen keine Richtung [SETZUNG], so kommt jeder Ausgang genau im Anteil |ψ|² [B]. Dok. 270, 285, 401, A090, A230 und A284 sind angeglichen.

Prüfskript: `2/python/Dok230_Skripte/pruef_230_zylinder_born.py` (14/14). Register: R208.

### Dok. 357 En

Der Rahmen enthielt eine alte eigene Tabelle und bindet jetzt das Kapitel ein. De und En sind gleich.


## 27. Dezember 2026 — Dok. 425: Ein Kasten genügt

### Dok. 425 — Die Massenlücke, zurückgeführt auf eine einzige Ungleichung (De/En, 13/12 S.)

Dok. 421 führte als offen, warum die Massenlücke bestehen bleibt, wenn der Raum wächst. Dafür genügt ein einziger Kasten: Wiegen darin alle übrigen Zustände zusammen höchstens 1,1 % des Vakuums, so bleibt die Lücke in jedem größeren Raum stehen [B], Gitterfeld [SETZUNG]. Der Beweis benutzt nur, dass ein eingerolltes Feld in allen vier Richtungen derselben Regel folgt; in dieser kurzen Form steht er in einem Vorabdruck vom Herbst 2026 [Q] und ist hier vollständig ausgeführt. Aus derselben Bedingung folgt das Flächengesetz: In reinem Gluonfeld wächst die Energie zwischen zwei Quarks mit dem Abstand immer weiter [B]. Licht erfüllt die Bedingung in keinem Kasten [B], reines Gluonfeld nach einer Abschätzung mit Zahlen aus Gitterrechnungen in einem Kasten, dessen Raum knapp 2 fm weit ist [S]. Bewiesen ist diese eine Ungleichung noch nicht.

Die Fixpunkte der Dreiheit sind die Plätze eines feineren Gitters derselben Gestalt [B]. Das gibt einen immer gleichen Schritt, der alle Längen um √3 vergrößert: 99 Schritte bis zu dem Kasten, 272 bis zur Größe unseres Raums [K]. Folgt jeder Schritt der einfachsten Regel [SETZUNG], so dringt vom Gluonfeld nach höchstens 98 Schritten fast nichts mehr durch, vom Licht auf allen 272 gleich viel [B].

Prüfskripte: `2/python/Dok425_Skripte/pruef_425_ein_kasten.py` (48/48), `beweis_425_schritte.py` (abgesicherte Rechnung zu Satz 4, Ausgabe in `beweis_425_schritte.txt`). Register: R209.

### Dok. 421, 422 und Folgestellen (De/En)

Berichtigt ist die Phase nach dem Ausrollen: Sie lässt sich wegdrehen, der Unterschied zwischen „sechs“ und „zwei“ Gluonen entfällt. Der Beleg zur Konstruktion vom Herbst 2026 ist auf die Bewertung vom 10. November umgestellt. Dok. 422 braucht für das Flächengesetz nicht mehr, dass der Einfluss des Rands immer abklingt; diese Forderung ist bei schwacher Kraft für flache Bereiche falsch und für Würfel offen. Nachgezogen sind Dok. 319, 321, 324, 372, 373, 384, A230, A250, A270, „Jenseits der Matrix“ (De/En/Ja) und die Übersichtsseite der fünf Säulen.

### Dok. 339, 306, 332, A283 — Masselos heißt masselos (De/En)

Die Ruhemasse des Lichts ist genau null [B] (Dok. 424). Die 1,4·10⁻³³ eV sind die kleinste Energie einer Welle in unserem Raum und keine Ruhemasse. Register: R209.

### Kleinere Unstimmigkeiten zwischen Dokumenten (De/En)

Dok. 180: Der Wert von L₀ folgt aus ξ; dass es keine kürzere Länge gibt, ist eine eigene Voraussetzung. Dok. 182: Die Formel für den eigenen Torus gilt je Anregung; Wasserstoff und Galaxie in der Tabelle sind Ausdehnungen. Dok. 202 und A075: Compton-Wellenlänge und eigener Torus sind dieselbe Länge, der Torus ist eine Struktur. Dok. 285 und 333: Die Periode ln 7500 zeigt sich in der Zeitwindung nicht (Dok. 295). Dok. 286: Das Anheben der Nullmode beruht auf einem Ansatz. Dok. 301: Die Leiter der Längen endet bei L₀. Dok. 320: Das Gitter ist keine Körnung des Raums (A030). Dok. 410: Gleich ist die Regel des Schritts, die Gewichte laufen.

Register: kein Eintrag.


## 27. Dezember 2026 — Dok. 426: Zwei Geräte, eine Tafel

### Dok. 426 — Woher |ψ|² kommt und wie verschränkte Teilchen zusammenhängen (De/En, 24/23 S.)

Dok. 230 und 401 führen den Ausgang einer Messung auf das Messgerät zurück: Nicht das Teilchen entscheidet, sondern das Gerät kippt, je nach seiner inneren Lage. Dok. 426 klärt die beiden Fragen, die dabei offen waren. Die Häufigkeit |ψ|² kommt genau dann heraus, wenn jede innere Lage gleich oft vorkommt, für jede Zahl von Ausgängen [B]. Eine Vorliebe, die nur regellos wechselt, genügt nicht [B].

Verschränkte Teilchen haben jedes ihr eigenes Gerät, gemeinsam ist ihnen eine Tafel der Anteile. Der erste Abschluss legt darin eine Zeile fest [SETZUNG], das zweite Gerät entscheidet innerhalb dieser Zeile. Der Hauptsatz: Am zweiten Teilchen ist genau dann nie zu merken, ob am ersten gemessen wurde, wenn die Lagen der Geräte gleichmäßig verteilt und voneinander unabhängig sind [B]. Eine der beiden Aussagen ist gesetzt [SETZUNG], und mit ihr kommen alle Häufigkeiten der Quantenmechanik heraus, für jede Zahl von Teilchen. Das voll verschränkte Paar allein genügt als Prüfung nicht, jedes teilweise verschränkte schon [B].

Die Häufigkeiten hängen nicht daran, wer zuerst misst, der einzelne Lauf schon [B]. Gesetzt ist dafür die durchgehende Zeit des geschlossenen Raums [SETZUNG]. Eine Laufzeit hat die Verbindung nach dieser Regel nicht. Dass ihre Stärke bei 2√2 endet, folgt aus der runden Kugel der Zustände [B]. Diese Kugel braucht keine Quantenmechanik, jede Welle mit zwei Schwingungsarten hat sie; beim Licht ist sie seit 1892 bekannt [B]. Für das voll verschränkte Paar folgt daraus mit der Tafelregel und gleichmäßig verteilten Lagen [SETZUNG] genau die Kosinusform [B], und Dok. 397 ist angepasst. Offen ist, wie auf einem einzigen T⁴ eine Welle entsteht, die von zwei Orten zugleich abhängt [S]. Offen ist auch der Vorgang, der die Lagen gleichmäßig verteilt; Rauschen an den Zeigern ist eine mögliche Lesart [S]. Zufall braucht es dafür nicht: Viele Wellen mit eigenen Frequenzen laufen um wie ein Uhrwerk, und nach einem Satz von Weyl kommt über lange Zeit jede Stellung ihrer Phasen gleich oft vor, bei jedem Anfang [E]; für Wellen mit Masse im geschlossenen Raum ist die Voraussetzung bis auf abzählbar viele Massen erfüllt [B]. Hundert Wellen, die alle bei der Phase null beginnen, geben ohne eine einzige Zufallszahl S = 2,83 [K]. Auch stillstehen muss ein Gerät beim Entscheiden nicht. Wird es so stark gerüttelt, wie es von selbst kippt, so kommen dieselben Häufigkeiten heraus, und Messungen dürfen sich überlappen (Satz 8) [B]. Das passt zu Versuchen an supraleitenden Schaltkreisen, in denen der Zustand während einer langsamen Messung verfolgt wurde [Q]; warum das Rütteln gerade diese Stärke hat, ist offen [S].

Prüfskript: `2/python/Dok426_Skripte/pruef_426_zwei_geraete.py` (68/68). Abbildungen: `2/python/Dok426_Skripte/abb_426_bilder.py`. Angepasst sind Dok. 055, 175, 230, 384 (mit HTML), 397, 401, A160, A230, A284, „Quanten, Bell und Quantenrechner“ (Kapitel Algorithmen), „Jenseits der Matrix“ (De/En/Ja), „Von α=1“ (Kap. 11, De/En) und das Prüfskript zu Dok. 230 (weiter 14/14). Register: R210, R214.


## 27. Dezember 2026 — Dok. 427: Überall dieselbe Richtung

### Dok. 427 — Das Higgs-Feld auf dem Träger: was die Dreiheit ihm lässt, und was über seine Größe und Masse feststeht (De/En, 17/17 S.)

Nach Dok. 424 ist das Higgs-Feld eine Richtung, die das Vakuum auszeichnet. Offen war, wie diese Richtung auf dem eingerollten Träger verteilt ist, wo die Dreiheit jede Richtung um 120° dreht. Sie darf dort überall gleich sein [B]. Was die Dreiheit dabei mit ihr tut, hängt daran, ob ein gedrehter Ort derselbe Ort ist oder ein anderer. Gesetzt ist: ein anderer [SETZUNG]. Die Dreiheit führt Orte dann nur ineinander über, sie stört die Richtung nicht, und jedes Quark und Lepton hat seine Masse mit beiden Spinrichtungen [B]. Nur so behält eine Welle auf dem Träger ihre vier Windungszahlen; gälten gedrehte Orte als derselbe, so blieben höchstens zwei [B]. Die beiden anderen Lesarten sind zum Vergleich durchgerechnet. Das Zeichen T⁴/Z₃ bleibt als Kurzform für den Torus mit seiner Dreiheit, und Rechnungen auf dem Quotienten zählen die Moden, die sich bei der Drehung nicht ändern.

Der rechten Seite nimmt die Dreiheit die schwache Kraft nicht. Bewiesen bleibt, welche Drehungen mit der Dreiheit vertauschen [B]; dass nur sie bei kleinen Energien Kräfte sind, ist gesetzt [SETZUNG]. Die Dreiheit erklärt auch nicht, warum ein rechtes W so schwer ist [X]; nötig ist ein zweites Vakuumfeld [B], seine Herkunft ist offen [S]. Mit zwei Schleifen liegt die Schwelle bei 6,5·10¹⁰ GeV (rechtes Dublett) oder 3,0·10⁹ GeV (rechtes Triplett) und der Treffpunkt der drei Kräfte bei 1,5 bis 1,8·10¹⁶ GeV [K]. Beide Felder heben das Verbot von Majorana-Neutrinos auf, das die Dreiheit sonst gibt [B]. Das kleinste Feld, das es stehen lässt, gäbe ein viel zu leichtes rechtes W [K]; das genaue Verbot und die freie rechte Drehung gehen mit den einfachsten Feldern also nicht zusammen [S].

Zur Größe des Felds: v/E_P = ξ⁴/(5π) trifft auf 0,23 %. Die Teilung durch die Zahl der Gitterpunkte folgt nicht aus einem örtlichen Potential in geraden Potenzen des Felds [B] und bleibt gesetzt [SETZUNG]. Der Higgs-Weg zu ξ ist davon unberührt; er ist die ursprüngliche Begründung von ξ und bindet die Masse des Higgs-Teilchens an v. Mit je einem eigenen Higgs-Feld links und rechts [SETZUNG] ergibt sich diese Masse aus den gemessenen Kopplungen zu 124,2 ± 1,7 GeV [K]; das ist aus der Literatur bekannt [Q].

Prüfskript: `2/python/Dok427_Skripte/pruef_427_higgs_richtung.py` (57/57). Abbildung: `2/python/Dok427_Skripte/abb_427_lesarten.py`. Angepasst sind Dok. 045, 149, 314, 320, 321, 322, 323, 340, 344, 349, 354, 355, 363, 365, 366, 371, 373, 383, 384 (mit HTML), 387, 390, 399, 409, 410, 411, 412, 423, 424, A010, A020, A030, A165, A190, A192, A230, A264, „Jenseits der Matrix“ (De/En/Ja) und das Prüfskript zu Dok. 412 (jetzt auch mit zwei Schleifen, 33/33). Register: R212, R213.


## 27. Dezember 2026 — Dok. 428: Ein Zehntel genügt

### Dok. 428 — Eine schwächere Bedingung für die Massenlücke, und wo sie schon bewiesen ist (De/En, 22/21 S.)

Dok. 425 führt die Massenlücke auf einen einzigen Kasten zurück: Wiegen darin alle übrigen Zustände zusammen höchstens rund ein Hundertstel des Vakuums, so bleibt sie in jedem größeren Raum bestehen. Dok. 428 zeigt, dass auf einem so feinen Gitter wie dem der kleinsten Länge schon ein Zehntel genügt [B], Gitterfeld [SETZUNG]. Der Kasten wächst dafür in kleinen Schritten; dieser Weg und seine Schwelle stehen in einem Vorabdruck vom Herbst 2026 [Q] und sind hier vollständig bewiesen. Neu dazu kommen Kästen, die sich erst nach einer Verschiebung um halbe Seiten schließen. In ihnen führen 24 gleich lange kürzeste Wege zum Anfang zurück, sie haben die Gestalt des Gitters D₄, und Zeit und Raum zählen gleich. Ein einzelner ruhender Zustand kann deshalb neben dem Vakuum nicht übrig bleiben.

Der Kasten wird etwas kleiner, rund 0,8 statt 0,93 fm in der Zeitseite [S]. Mehr zählt der Spielraum: Die Schwelle liegt fast neunmal so hoch, und so viel mehr Fehler verträgt der Weg zu dem Kasten. Für eine starke Kraft ist die Bedingung bewiesen, auf dem gewöhnlichen Gitter bis 6/g² = 1,48 [B]; der Beweis ist zum Teil gerechnet, jeder Rundungsfehler ist eingerechnet. An der kleinsten Länge ist 6/g² = 50. Offen ist der Weg von der einen Kraft zur anderen [S]. Zwei Abkürzungen genügen nicht: obere Schranken aus der einfachsten Regel [B]/[K] und Gewichte, bei denen die Energie springt [B]. Eine erste Rechnung auf groben Gittern kommt ohne Annahme über die Zustände aus [K]; über den stetigen Raum sagt sie noch wenig.

Die Bedingung lässt sich auf zwei weitere Arten lesen. Die Zahl x, an der sie hängt, ist eine Entropie [B]: Es genügt, dass Gluonfeld im Kasten bei der Temperatur ħc/(k_B·L) weniger als 0,2 k_B Entropie hat. Zugleich misst x den Überschuss, den ein geschlossener Kasten über ein gleich großes Stück des unendlichen Raums hat, eine Größe von der Art der Casimir-Energie [B]. An der kleinsten Länge müssen sich dafür zwei Zahlen über 10⁹⁵ bis auf ein Zehntel aufheben [K]; deshalb muss man den Überschuss von Anfang an selbst verfolgen. Der Beweisweg für die starke Kraft endet aus einem genauen Grund bei 6/g² ≈ 2 [B], Zahl [K].

Prüfskript: `2/python/Dok428_Skripte/pruef_428_ein_zehntel.py` (83/83). Im selben Ordner liegen der Rechenbeweis zur starken Kraft (`beweis_*`), die Zellrechnung (`zelle_428.c`), die Gitterprogramme mit ihren Ergebnissen (`gitter_*`), die Abbildungen und eine `LIESMICH.md`. Register: kein Eintrag.

### Dok. 425, 421 und A230 (De/En)

Dok. 425: Die Abschätzung für reines Gluonfeld zählt jetzt alle Zustände, auch die schweren und die angeregten Stränge, und ist auf zwei Wegen gerechnet; der Kasten hat 0,93 statt 0,92 fm Zeitseite, der Raum darin 1,86 fm [K], Annahme [S]. Tabelle und Bild sind neu, die 99 Schritte bleiben. Ergänzt ist, dass die Regel mit dem Schritt 3 zu langsam läuft. Was zum Beweis fehlt, steht kürzer und verweist auf Dok. 428. Prüfskript 54/54. Dok. 421 und A230 nennen die schwächere Bedingung und den Beweis für eine starke Kraft.


## 27. Dezember 2026 — Deutsche und englische Fassungen auf gleichen Inhalt gebracht

### 32 Dokumente (De/En)

Ein Zählvergleich aller 430 Dokumentpaare (Formeln, Abschnitte, Tabellen, Aufzählungen, Statusmarker) zeigte 48, in denen eine Fassung weniger enthielt als die andere. Wo wirklich etwas fehlte, sind beide Fassungen gelesen und ergänzt worden; gekürzt wurde nichts. Am meisten fehlte im Englischen: in Dok. 259 rund 19 Formeln, in Dok. 403 rund 40 gekürzte Absätze, dazu größere Stücke in Dok. 322, 344, 348 und 349. Im Deutschen fehlten Teile von Dok. 172 und 176 und in Dok. 068 alle Literaturverweise im Text. Ergänzt sind Dok. 011, 014, 030, 039, 057, 068, 101, 132, 145, 172, 176, 202, 206, 252, 259, 321, 322, 324, 330, 340, 343, 344, 346, 347, 348, 349, 354, 356, 357, 371, 403 und die Brückenliste in Dok. 190. Unterschiede bleiben nur dort, wo das Englische den Marker [SETZUNG] erklärt.

### Dabei berichtigt (De/En)

Zahlen: In Dok. 259 sind die Kreuzterme halb so groß wie die reinen Terme, nicht fast so groß. In Dok. 252 gibt die Bedingung √5·φ⁻²ⁿ ≈ ξ rund 10 Stufen und nicht 8,4, wie schon in Dok. 172. Dok. 101 nennt jetzt neben 1/α = 137,035 aus dem gerundeten E₀ auch 137,06 aus dem ungerundeten (Dok. 011). Kleinere Werte sind in Dok. 172, 206, 343, 345, 347 und 348 richtiggestellt.

Aussagen: In Dok. 321 steht im 5-Plet das Antiteilchen des d-Quarks, damit die Ladungen null ergeben; der Weinberg-Winkel 3/8 bleibt. Dass gerade Z₃ passt, liegt dort jetzt an der Zahl der Fixpunkte in der Ebene: drei bei Z₃, zwei bei Z₄, einer bei Z₆. In Dok. 322 ist die fraktale Dimension als Exponent des Spektrums geschrieben und als Skizze [S] geführt, weil sie für den Operator noch nicht ausgerechnet ist. In Dok. 340 gehört die Summe 1+0+0+0 zur dritten Darstellung. In Dok. 344 stehen die Witt-Paare ohne den Faktor −i, passend zum Prüfskript. In Dok. 403 ist der Verlust beim Vergessen einer Richtung vom Ausrollen getrennt, bei dem nichts verloren geht. In Dok. 176 ist ein Produkt zweier Zustände nicht mehr als Verschränkung bezeichnet. Der Untertitel von Dok. 356 lautet jetzt „Quantenzahlen aus der Algebra, Zuordnung gesetzt“.

Die Dreiheit heißt im Englischen jetzt überall „triad“, wie in Dok. 407.

Register: kein Eintrag.


## 27. Dezember 2026 — Gesamtserie: Dok. 421 bis 428 in Teil 9, Bände neu gebaut

### Teil 9 — neuer Abschnitt VI (De/En, 358/349 Seiten im Paperback)

Der neunte Band enthält jetzt auch die Dokumente 421 bis 428, als sechsten Teil: Massenlücke, Proton, Neutrinos, Higgs-Feld und Messung. Einleitung und Rückseitentexte sind ergänzt, Titel und Untertitel bleiben. Bis zur Grenze von KDP (Hardcover 550 Seiten) ist noch Platz für weitere Dokumente.

### Neu gebaut (De/En)

Alle neun Teile der Gesamtserie in allen Formaten, „Quantengravitation“, „Quanten, Bell und Quantenrechner“, „Jenseits der Matrix“ (auch Japanisch), das Ikosaeder-Buch, „Von α=1“, das Gesamtbuch der A-Serie und alle Einzel-PDFs der heute geänderten Dokumente. Druckumschläge sind neu, wo sich die Seitenzahl geändert hat. Ränder der Druckausgaben geprüft; Seitenzahlen in `2/kdp/Gesamtserie/README_KDP.md`. Die KPF-Dateien der eBooks und der Upload auf KDP stehen aus.

Register: kein Eintrag.

---

## 27. Dezember 2026 — „Das Kosmische Gehirn“: Kapitel 7 und 14

### Zwei Vorhersagen gestrichen, Front ohne Zahl (De/En, 264/254 Seiten)

Kapitel 7 nennt keine Abweichungen beim Schatten und beim Nachhall Schwarzer Löcher mehr. Außerhalb des Kerns gilt genau die Metrik Einsteins (Dok. 403), beide bleiben also die bekannten. Es bleiben drei Vorhersagen: Muster im CMB, feste Konstanten bei laufenden Massen, Verschränkung durch Gravitation.

In Kapitel 14 bleibt die Front, die den Raum weckt, als Bild stehen. Die Geschwindigkeit knapp über c ist entfallen, weil sie nicht hergeleitet war.

Druckumschläge an die neue Seitenzahl angepasst; auf der Rückseite steht jetzt „Dunkle Materie und Dunkle Energie als zwei Seiten des Zeitzyklus“ statt „Keine Dunkle Materie/Energie“: `2/kdp/KG_Kosmisches_Gehirn/`.

Register: kein Eintrag.

---

## 28. Dezember 2026 — Dok. 385: Higgs-Weg in voller Form; Dok. 133: Begründung der Zahl 100; R167, R215

### Dok. 385 — Der Higgs-Vakuum-Weg zu ξ: volle Form mit ε₀, μ₀ und h (De/En)

Die Kurzform ξ = λ_h²v²/(16π³m_h²) gilt nur mit ħ = c = 1 und α = 1. In ihr sieht man nicht mehr, wo die Feldkonstanten und h stehen. Dok. 385 enthält jetzt die volle Form in SI als Kasten: ξ·α = λ_h²v²/(m_hc²)² · Z₀e²/(32π³h) = 9,508·10⁻⁷, mit dem Widerstand des Vakuums Z₀ = √(μ₀/ε₀) **[B]**. Wiederhergestellt ist auch der Gedanke vom 6. April 2025, Z₀ mit dem Quantenwiderstand h/e² zu vergleichen; das Verhältnis ist genau 2α **[B]**. Die Einheitenprüfung ist um die SI-Zeilen erweitert.

Der Faktor 2 gegenüber Dok. 097 ist kein Widerspruch. Die ½ dort ist angesetzt und nicht gerechnet, und die Größe, zu der sie gehört, ist null **[B]**. Der Rest von 2,3 % liegt in der Unschärfe der Formel: Mit der laufenden Selbstkopplung bei μ = m_h sind es +0,35 ± 0,32 % **[K]**. Ein genauer Treffer ist das nicht, denn der Wert hängt von der gewählten Energie ab **[S]**.

Neu ist der Abschnitt, wie die FFGFT Higgs-Vakuum und elektrisches Vakuum liest: als zwei Seiten eines Vakuums **[S]**. Einen Teil der Verbindung gibt die bekannte Vakuumpolarisation **[E]**. Die geladenen Fermionen liefern bis zur Planck-Energie rund 75 von 1/α = 137 **[K]**; woher der übrige Teil kommt, ist offen **[S]**.

Prüfskript: `2/python/Dok385_Skripte/pruef_385_higgs_weg_si.py` — 32/32.

### Dok. 097, 006, 046, 073, 310, 354, 384, 387; A015, A190, A230 — Faktor 2 und Rest berichtigt (De/En)

Faktor 2 und Rest sind nicht mehr als offen geführt, mit Verweis auf Dok. 385. A190 schrieb den Wert 1,303·10⁻⁴ einem Fermion zu; er gehört zur Selbstkopplung des Higgs-Felds. Dok. 387 las die Zahl 7519 als frühe Abweichung; sie ist nur der Kehrwert des gerundeten 1,33·10⁻⁴.

### Verweis auf die volle Form (De/En)

Dok. 001a, 003, 009, 019, 041, 042, 049, 053, 054, 061, 067, 068, 070, 081, 180, 189, 202, 230, 232, 255, 262, 320, 373, 403; A020, A142, A240 verweisen bei der Kurzform auf Dok. 385. Dok. 010, 051, 055, 129, 388 und A145 sagen, was α = 1 in SI bedeutet: e² = 4πε₀ħc.

### Dok. 133 — Zahl 100: neue Ordnung der Begründung (De/En)

An erster Stelle stehen jetzt die zwei Wege zu α. Eingerollt ist 1/(ξ·m_e·m_μ) = 138,91, gemessen sind 137,036; das legt Größe und Richtung der Korrektur fest und verlangt 101,2 statt 100 **[K]**. An zweiter Stelle steht die Packungsdichte des D₄-Gitters, die über den Exponenten 36 auf 99,98 führt **[K]**. Die Zerlegung 1/ξ = 100·75 und die Rekursionstiefe sind dazu passende Bilder; die Tiefe setzt die 100 schon voraus. Ob 99,98 oder 100 der eigentliche Wert ist, bleibt offen **[S]**. Gerechnet wird mit 100, weil der Bruch 74/75 genau ist und nach 75 Schritten schließt **[SETZUNG]**. Angepasst sind auch Dok. 189, 311, 315, 384, 394, 395, 408, A040 und A270.

### Dok. 384 und 190 — Offene Punkte bei den Teilchen genauer gefasst (De/En)

Spin 1, zweites Vakuumfeld und Spiegelung bei den Neutrinos sind enger formuliert; geschlossen ist davon nichts.

Register: R215 neu; R59, R66, R167 und R213 ergänzt, Brückenliste auf Stand R215.

---

## 28. Dezember 2026 — Dok. 427: Drei Skalen und das zweite Vakuumfeld, dazu Dok. 339, 402, 410, 411, 412

### Dok. 427 — Überall dieselbe Richtung (De 21, En 20 Seiten)

Zwei neue Abschnitte. Der erste fragt, ob das zweite Vakuumfeld aus den Moden bestehen kann. Eine farblose Verbindung mit ungeradem B−L hat immer eine ungerade Zahl von Teilchen [B] (als Materieparität bekannt [Q]); das Viererfeld mit B−L = 3 scheidet als Verbindung damit aus [X]. Eine Verbindung aller sechs rechten Neutrinos wäre mit dem genauen Verbot des Majorana-Terms und der freien rechten Drehung verträglich [B]. Ob es sie gibt, ist offen [S].

Der zweite Abschnitt prüft, ob die Schwelle der rechten Drehung bei ξ²E_P liegt. Die elektroschwachen Kopplungen kommen damit auf 0,5 % und 1,5 % heraus [K]. Gezählt ist, wie viele Skalen derselben Bauart ebenso gut träfen: je nach Bauart sind es 4 bis 83 % Zufall, also ein schwacher Hinweis [S]. Die Masse des Higgs-Teilchens bestätigt die Skala nicht mit, denn ihre Rechnung braucht andere Felder [X]. Die Einheitenprüfung zeigt h, ε₀ und μ₀ ausdrücklich.

Prüfskript: `2/python/Dok427_Skripte/pruef_427_skalen_und_verbindung.py` (29/29).

### Dok. 410 und 339 — Spin des Kraftfelds (De/En)

Das masselose Kraftfeld aus Dok. 410 hat Helizität ±1 [B], weil es benachbarte Orte vergleicht. Für die Frobenius-Orbits aus Dok. 339 ist das nicht gezeigt, dort bleibt die Frage offen [S].

### Dok. 411 — Vier Fälle bei den Neutrinos (De/En)

Welcher Neutrinozustand unberührt bleibt, hängt daran, welche von zwei Spiegelungen gilt [B], aus der Literatur bekannt [Q]. Gemessen ist der Fall, in dem nur ihr Produkt gilt; warum, ist offen [S].

### Dok. 402 und 412 — Ergänzungen (De/En)

Dok. 402 nennt eine weitere Lesart der Koide-Setzung: Aus einer Tauschsymmetrie der beiden Sektoren folgt sie, umgekehrt nicht [S]. Dok. 412 verweist auf die neuen Abschnitte in Dok. 427.

Register: kein neuer Eintrag; R213 (iii) und die Brückenliste sind ergänzt.

---

## 28. Dezember 2026 — Dok. 428: Hilft ein verdrehter Rand?

### Dok. 428 — Ein Zehntel genügt (De 24, En 24 Seiten)

Ein neuer Abschnitt fragt, ob ein Kasten, der sich erst nach einer Farbdrehung schließt, die Bedingung für die Massenlücke leichter macht. Die Antwort ist nein. Bei schwacher Kraft laufen die Gluonen fast frei, und ein freies Feld ohne Masse kennt keine feste Länge; seine Lücke sinkt wie 1/L. Freie Gluonen geben mit Fluss x = 24,9 bis 27,1, ihre Wellen ohne Fluss 15,5, gebraucht wird weniger als 0,2 [K].

Anhang G enthält die Beweise. Keine Bedingung fester Gestalt lässt sich an freien Gluonen ablesen (Satz 7) [B], das Verhalten bei schwacher Kraft ist dabei als bekannt vorausgesetzt [E]. Aus dem Vergleich der Kästen mit und ohne Fluss allein folgt keine Lücke (Satz 8) [B]. Verdoppeln aller Seiten erhält den Fluss, Verdreifachen löscht ihn [B].

Der offene Bereich der Schwelle ist genauer angegeben: 0,22 bis 0,317 statt 0,22 bis 0,32 [S]. Anhang B sagt jetzt auch, warum der Beweis von Satz 2 mit dem Größten von drei Zahlen arbeitet: Eine einzelne Summe reicht nur bis 0,177 [K]. Offen bleiben sehr lange, schmale Kästen, deren Gestalt von der Kraft abhängt [S].

Prüfskript: `2/python/Dok428_Skripte/pruef_428_verdrehter_rand.py` (14/14).

Register: kein Eintrag.

---

## 28. Dezember 2026 — Dok. 421, 422: Was das Proton und den Atomkern zusammenhält

### Dok. 421 — Die Massenlücke der starken Kraft (De 12, En 12 Seiten)

Neuer Abschnitt „Was hält das System zusammen?“. Fast die ganze Protonmasse ist Energie der Bewegung und des Gluonfelds. Laufende Wellen drücken nach außen [B]; zusammen hält die Wirkung der Gluonen aufeinander [E]. Im einfachsten Bild, einer festen Feldenergie je Volumen [SETZUNG], trägt die Bewegung drei Viertel und das Feld ein Viertel [B]. Die Feldenergie ist dabei 0,094 GeV/fm³ [K], aus der Protonmasse bestimmt und nicht aus ξ hergeleitet [S].

Die Lichtgeschwindigkeit legt fest, welche Energie zu welcher Größe gehört und wie lange ein Umlauf dauert; sie treibt nach außen und hält nichts zusammen. Die Verformung des Raums durch die Masse reicht nicht: GM/(Rc²) ist beim Proton 6·10⁻³⁹ [K]. Verformt ist die Verbindung der Farben von Ort zu Ort, eine bekannte Verwandtschaft mit der Schwerkraft, keine Gleichheit [E].

Die Lückenfrage ist schärfer gefasst: Mit der kleinsten Energie z(R)·ħc/R gibt es eine Lücke genau dann, wenn z(R)/R in allen großen Räumen über einer festen Grenze bleibt [B]. Dass z an einer Stelle so schnell wächst wie R, genügt nicht [B]. Hinreichend ist ein Überschuss unter 0,0125 in einem einzigen Kasten (Dok. 428, Satz 2 und 6) [B]. Eine Tabelle nennt vier eigene Wege, die nicht tragen [X]. Der Beweis der Lücke bleibt offen [S].

Prüfskript: `2/python/Dok421_Skripte/pruef_421_massenluecke.py` (51/51, neu Teil 7).

### Dok. 422 — Vom Quark zum Proton (De 17, En 16 Seiten)

Neuer Abschnitt „Vom Proton zum Atomkern“. Zwischen farblosen Nukleonen bleibt ein Rest der starken Kraft; seine Reichweite ist ħ/(m_π c) = 1,4 fm (Yukawa 1935) [E]. Das ist zugleich der Halbmesser des eigenen Torus des Pions; dass sich zwei Nukleonen einen Pion-Torus teilen, ist eine Lesart [S]. Bekannt sind die Abstoßung bei kleinem Abstand und die Bindung von rund 8 MeV je Nukleon [E]; berechnet ist davon nichts [S]. Im Innern des Kerns läuft das Pion nicht frei, und schwerere Mesonen tragen bei [E].

Prüfskript: `2/python/Dok422_Skripte/pruef_422_quark_proton.py` (78/78, neu Teil 12).

Register: kein Eintrag.

---

## 28. Dezember 2026 — Dok. 429: Farbe als Phase

### Dok. 429 — Was Masse, Verdrehung und 2/9 verbindet (De 13, En 13 Seiten)

Ausgangspunkt ist der Gedanke, dass Farbe nichts Neues neben Energie ist, sondern ein anderer Name für eine Phase. Er trägt in dieser Form: Farbe ist die Regel, nach der zwei Verschiebungen derselben Phase nur bis auf ein Drittel Umlauf vertauschen. Aus ihr folgt die Algebra der acht Gluonen (Satz 1) [B], als Mathematik bekannt [Q]; dass das Gluonfeld ihr folgt, bleibt gesetzt [SETZUNG]. Auf einem Torus mit verdrehtem Rand lassen sich die acht Gluonfelder als ein einziges Feld auf der dreifachen Länge schreiben, ohne Ersparnis und nicht für den Raum außen [B]. Quarks schließen sich dort erst in Kopien, und genau drei sind es genau dann, wenn das Quark auf dem großen Torus ein einziges Feld ist [B]; dass es eines ist, bleibt gesetzt [SETZUNG]. Das ist dieselbe Zerlegung wie an den neun Fixpunkten in Dok. 410 und keine zweite Erklärung der Drei. Als Index kommt sie hier nicht heraus, mit diesem Rand wären die drei Kopien gleich schwer, und auch ein Feld der Hyperladung könnte die Phase ausgleichen [B]. Ob die Kopien die drei Generationen sind, bleibt offen [S].

Bei Leptonen erzwingt das Schließen nichts. Aus der Aufhebung der Anomalien folgen mit den Quarkladungen aus Dok. 346 [SETZUNG] aber gleich viele Generationen von Leptonen wie von Quarks; ohne diese Ladungen hätte das Proton die Ladung (r+1)/(2r)·e, mit r als Verhältnis der beiden Zahlen [B].

Bleibt die Farbe ungebrochen und ändert die Verschiebung um p den Massenoperator nicht [SETZUNG], so enthält er nur Kopienschritte, und die Form der Massenformel aus Dok. 411 folgt (Satz 2) [B]. Eine Masse sagt der Satz nicht voraus.

Drei Stränge, die reihum ineinander übergehen, liegen in ihrer Grundenergie um genau (2/9)·hc/L über drei einzeln geschlossenen (Satz 3) [B]. Das gehört zur Vertauschung dreier Richtungen und nicht zur Farbe. Auf den Halbmesser bezogen ist es der Drehimpuls (2/9)·ħ, und der Schritt von h (je Umlauf) zu ħ (je Bogenmaß) zeigt, wie 2/9 im Bogenmaß stehen kann [B]. Als Winkel der Leptonen kann 2/9 erst nach dem Ausrollen erscheinen. Eingerollt führt A jeden Schritt vorwärts längs x₄ in einen Schritt rückwärts über, die Phasen heben sich auf, und der Winkel wäre 0° [B]. Ausgerollt bleibt nur τ, das beide Richtungen stehen lässt. In der Zeit addieren sich die Laufrichtungen zu 1/9 + 1/9, ein Umlauf des Zuschlags ist nicht nötig; der Drehimpuls bleibt eine Lesart. Auf dem Träger gehört ein Umlauf längs x₄ zu einem Schritt von 0 nach p, einer rückwärts zum Schritt nach −p [B]. Gesetzt bleibt, dass ein Schritt zwischen den Generationen mit einem Schritt T̃ der ausgerollten Zeit geht [SETZUNG]. Die Dauer liefert der Träger nicht: Er kennt nur halbe und ganze Umläufe, also 40° und 80°, und das ist durch die Massen ausgeschlossen [X]. Die Nichtschließung um 1/75 je Umlauf macht Vorlauf und Rücklauf verschieden [B]. Eine Richtung hat sie nur bei laufendem ξ, in der Rekursionstiefe und nicht in der Zeit eines stabilen Teilchens, und den Wert 2/9 gibt sie nicht [X]; er wird durch sie auch nicht verschoben [B].

Der Winkel 2/3 der Quarks folgt nicht [B]. Acht Zahlentreffer sind geprüft und verworfen [X]. Am Anfang des Dokuments erzählt der Abschnitt „Einfach erklärt“ alles ohne Formeln am Bild des Seils.

Prüfskript: `2/python/Dok429_Skripte/pruef_429_farbe_als_phase.py` (68/68). Abbildung: `abb_429_straenge.py`.

### Dok. 411, 367 und 157 — Vermerke (De/En)

Dok. 411: Die Annahme, dass im Massenoperator der Quarks nur der Kopienschritt steht, folgt aus ungebrochener Farbe und der Verschiebung um p (Dok. 429, Satz 2) [B], die Verschiebung gesetzt [SETZUNG]. Dok. 367: Das Gewicht 1/9 + 1/9 gehört auch zur zyklischen Vertauschung dreier Richtungen (Dok. 429, Satz 3) [B]. Dok. 157: Ein Satz verweist auf die Folge der Zeitrichtung für den Winkel der Leptonen.

### Dok. 428 — Nichtschließung und Massenlücke (De/En)

Der Fehlbetrag 1/75 je Umlauf berührt die Massenlücke nicht: Eine gemeinsame Phase kann das Gluonfeld nicht tragen, eine Farbdrehung ohne Fluss lässt sich am Rand wegdrehen, und eine Spirale im Maßstab spräche gegen eine Lücke [B]. Verwandt ist der verschobene Kasten aus Satz 2, der sich erst nach zwei Umläufen schließt. Prüfskript: `2/python/Dok428_Skripte/pruef_428_verdrehter_rand.py` (17/17).

### Dok. 291 — Beide Umlaufsinne gleichwertig (De/En)

Die Zweige χ = π/2 und 3π/2 sind Spiegelbilder und geben dieselben drei Massen. Vorher stand dort, sie seien nicht äquivalent. Der Vermerk im Dokument genügt.

### A-Serie, Gesamtbuch (De/En)

In A267 (De) und A165 (En) ragte je eine Zeile in den Innenrand; sie ist umbrochen. Der Inhalt ist gleich.

### Jenseits der Matrix (De 116, En 111 Seiten)

Die Kapitel über Gluonen und Leptonen sind um das Bild vom Seil ergänzt: warum sich Quarks erst zu dritt schließen und wie aus 2/9 als Energie ein Winkel werden kann.

### Teil 9 der Gesamtserie

Dok. 429 ist aufgenommen; Einleitung, Rückseitentext und KDP-README nennen jetzt Dok. 396–429. Seiten De/En: eBook 383/370, Paperback 389/376, Hardcover 400/384. Die Umschläge sind an die neuen Seitenzahlen angepasst.

Register: kein Eintrag.

## 28. Dezember 2026 — Dok. 430: Die gemeinsame Wirkung

### Dok. 430 — Was folgt und was gesetzt bleibt (De/En, je 11 Seiten)

Gaußsches Gesetz, Zeitteil des Massenlaufs, Abweichungen vom Mittel, Zyklusladung und Gravitationswellen folgen aus einer einzigen Wirkung in Massenverhältnissen (Sätze 1 bis 3) [B]. Der Rahmen ist der von Dok. 410 [SETZUNG]; als Mathematik ist es die Wirkung von Einstein und Hilbert mit einem Feld aus Betrag und Phase [E]. Dieselbe Menge treibt den Verlauf und hält Galaxien zusammen, jetzt als notwendige Folge und nicht nur als Messung [B].

Das feste Glied g im Verlauf ist keine freie Anfangsbedingung (Satz 4) [B]. Es ist dieselbe Konstante, die Dok. 408 mit null angibt; ein Wert ungleich null verlangt einen Inhalt mit w = −1/3. Der Tausch von Masse und Zeit ist im laufenden Teil keine Symmetrie der Wirkung (Satz 5) [B], die Spiegelbilder bleiben deshalb gesetzt [SETZUNG]. Neun Kandidaten für einen Träger von g und vom Spiegelbild der Materie sind geprüft, darunter Krümmung, Windungen, der Defekt 1/75, die Gitterform und die Nullpunktsenergie; keiner trägt [X]. Ein einzelnes gewöhnliches Feld kann die gesetzten Glieder nicht tragen (Satz 6) [B]. Negativ ist g im Gleichgewicht wegen des gemischten Glieds −2x [B]. Offen bleiben der Träger, der Grund für das Gleichgewicht, der Faktor 3/2 und der Takt der Zyklusladung [S]. Am Anfang steht der Abschnitt „Einfach erklärt“ mit dem Bild des Haushaltsbuchs.

Prüfskript: `2/python/Dok430_Skripte/pruef_430_gemeinsame_wirkung.py` (53/53). Abbildung: `abb_430_traeger.py`.

### Dok. 415 bis 419, dazu 277, 384, 404 und 408 (De/En)

Der offene Punkt „gemeinsame Wirkung“ ist geteilt: Was aus der Wirkung folgt, verweist auf Dok. 430, offen bleibt der Träger der Spiegelbilder und des festen Glieds. Das Glied g heißt nicht mehr Integrationskonstante.

### Teil 9 der Gesamtserie

Dok. 430 ist aufgenommen; Einleitung und Rückseitentext nennen Dok. 396–430. Seiten De/En: eBook 395/382, Paperback 401/388, Hardcover 413/396. Die Umschläge sind an die neuen Seitenzahlen angepasst. Teil 6, Teil 8 und „Dunkle Materie“ enthalten die kleinen Änderungen in Dok. 277, 384 und 404 noch nicht; sie folgen beim nächsten Neubau.

Register: R216.

## 28. Dezember 2026 — v1.5.5 Release

Release Notes: [RELEASE_NOTES_v1_5_5_De.md](RELEASE_NOTES_v1_5_5_De.md). Umfasst Dok. 404 bis 430, das neu gefasste Dok. 045, R179 bis R216 und Teil 9 der Gesamtserie. Die Webseiten „Kosmische Beziehungen“, „Teilchenphysik“, die Kaskade und die Startseite verweisen jetzt auch auf die neuen Dokumente bis 430.

Register: kein Eintrag.

## 29. Dezember 2026 — Dok. 431: FFGFT pur

### Dok. 431 — Was allein aus T·m = 1 entsteht (De/En, je 12 Seiten)

Ein Experiment neben dem Korpus: Aufbau nur aus T̃·m = 1 und den Ziffern 0, +1, −1 [SETZUNG], ohne Messwerte, ohne Vergleiche und ohne ξ als Eingang. Keine Abbildung nach außen erhält Plus und Mal zugleich, Massenwerte gibt es innen nicht (Satz 1) [B]. Gibt man von jedem Paar nur T̃+m als Drittelphase nach außen [SETZUNG], so entsteht die Grundgleichung z³−z = T̃+m, die vom Takt abgesehen genau zwölf Symmetrien hat; zu ihr gehört T⁴ mit der Dreiheit aus Dok. 407 (Satz 2) [B]. Die Zahl der Plätze innen ist das Quadrat der Lücke außen (Satz 3) [E], bis sechs Ziffern abgezählt [B]. ℝ⁴/D₄ trägt Dreiheit und Takt zugleich (Satz 4) [B], ausgewählt wird D₄ weiter durch die dichteste Packung [SETZUNG]. Das Umkehren aller Vorzeichen ändert im Maß von D₄ Längen; das einzige Maß mit allen zwölf Symmetrien ist ein anderes [B].

Nur bei vier Takten ist die Summe über die Runde eine ganze Zahl, nämlich −5 (Satz 5) [B]. Dazu gehören 75 Plätze, daher 74/75. Von außen sehen im Allgemeinen 12·5⁴ = 7500 = 1/ξ Punkte gleich aus (Satz 6) [B], und zwölf, fünf und vier kommen aus den drei Ziffern. Das gilt für den Torus außen; für die Plätze der Viererrunde selbst sind es nur 625, 1250 oder 3750 [B]. Dieselbe Zählung steht in Dok. 009 und 364; der Faktor 5⁴ ist dort nicht hergeleitet (P33), hier hat er einen Grund. Dass 75 und 7500 dasselbe bedeuten wie im Korpus, ist eine Lesart [S], das Ziel war beim Zählen bekannt. Offen bleiben die Bedeutung von ξ als Anteil eines einzelnen Punktes, der Zusammenhang mit dem Fehlbetrag je Umlauf und die Wahl des Maßes [S].

Zur Massenformel der Leptonen (Abschnitt 10): Ihre Form, drei Werte a + b·cos(φ + 2πk/3), sagt für sich allein nichts, denn je drei Zahlen lassen sich so schreiben. Ihre beiden Zahlen kommen aber vor [B]. Die Koide-Zahl 2/3 = (3 − 1)/3 ist der Anteil der Plätze ohne den Start bei einem Takt, dieselbe Regel wie 74/75 bei vier Takten. Die 2/9 = (3 − 1)/9 steht an zwei Stellen: Drei der neun Fixpunkte der Dreiheit lässt auch der Takt stehen, den Start und zwei, die zu den Enden T̃ = 0 und m = 0 gehören, und der Überschuss 3 − 1 = 2 der Händigkeit (Dok. 349) gibt 2/9 je Fixpunkt. Dass es dieselben Zahlen sind wie in der Massenformel, ist eine Lesart [S]. Der Winkel 2/9 im Bogenmaß folgt nicht. Alle Phasen des Aufbaus lösen Gleichungen mit ganzen Zahlen, e^(2i/9) löst nach Lindemann keine [B]. Ein Bogenmaß kommt erst herein, wenn man T̃·m = 1 außen als Phase liest [S]; warum es zwei Neuntel davon sind, bleibt offen. Mit √2, 2/9 und dem Bogenmaß an diesen Stellen [SETZUNG] stehen die Massen wie 1 : 206,77 : 3477,5; auch die Zuordnung zu Elektron, Myon und Tau ist gesetzt. Der zweite Weg ist die Leiter, (12/5)·√7500 = 207,85 mit gesetzten Exponenten.

Zu α und G (Abschnitt 11): Von den 81 Zahlen mit vier Ziffern haben 27 die Spur null, 54 zeigen nach außen etwas [B]. Damit ist 1/α = (74/75)·7500/54 = 3700/27 = 137,037 [SETZUNG]. Dok. 338 hat dieselbe Rechnung mit 54 als m_e·m_μ in MeV²; als Anzahl gelesen braucht sie kein MeV. Für G steht die reine Zahl αħc/(G·m_e²), das Verhältnis der elektrischen Kraft zur Schwerkraft zwischen zwei Elektronen: (74/75)·7500¹¹ = 4,167·10⁴² [SETZUNG], 0,04 % neben der Messung [K]. Zusammen ist α = 54·ξ/K_frak und G·m_e²/(ħc) = 54·ξ¹²/K_frak². Dass 11 = 12 − 1 die Symmetrien ohne die Ruhe zählt, ist eine Lesart [S]. Exakt ist keine der Formeln. Das Verhältnis der Kräfte trifft man mit Potenzen von 7500 und 74/75 zufällig etwa einmal in hundert Fällen so gut, mit weiteren Zahlen von dort als Faktor schnell einmal in zehn [K]. Massenwerte und der SI-Wert von G brauchen einen gemessenen Anker.

Berichtigt gegenüber der ersten Fassung vom selben Tag: Dort stand, G und die Feinstrukturkonstante kämen nicht heraus, und Massenwerte und Verhältnisse waren nicht getrennt. Dort stand auch, die Zahl 11 komme im Korpus nicht vor. Sie ist in Dok. 045 der Exponent von ξ in G und steht in Dok. 340 bei den Neutrinos.

Neu sind auch eine Tabelle mit den Rechnungen zum Nachrechnen (Abschnitt 14) und mehr Zeilen in der Einheitenprüfung (Abschnitt 15).

In Lean bewiesen [L]: Satz 5 für jede Rundenlänge, Satz 1 für jede Zahl von Ziffern, die Platzzahlen 3, 15, 36, 75, 213, 720, D₄ mit Dreiheit und Takt und Satz 6 für Punkte mit Brüchen als Koordinaten. Die drei Module `Dok431Takt`, `Dok431Innen` und `Dok431Torus` in `2/lean/Dok339_Pilot/FfgftPilot/` haben zusammen 124 Sätze. Nicht in Lean steht der Übergang von der Grundgleichung zum Torus [E].

Beim Formalisieren genauer gefasst: „Genau zwölf Symmetrien“ gilt nur, wenn man den Takt nicht mitzählt. Satz 3 ist für alle n ein bekannter Satz [E] und nur bis sechs Ziffern hier gezählt [B]. Im Prüfskript hieß eine Matrix „alle Vorzeichen umkehren“, war aber Umkehren und Tausch zusammen; am Ergebnis ändert das nichts. Neu ist die Verbindung zum Ring E: Mit x = z² − 1 und y = T̃ − m liegt jede Lösung der Grundgleichung auf ihm [B].

Prüfskript: `2/python/Dok431_Skripte/pruef_431_ffgft_pur.py` (95/95).

### Dok. 045 — Einheitenprüfung für G (De/En, je 6 Seiten)

Dok. 045 hatte noch keine Einheitenprüfung. Sie steht jetzt in Abschnitt 6, dazu die Rechnung Schritt für Schritt: ξ¹¹ mal 64/(9π⁶) ist eine reine Zahl, ħc/m_e² trägt die Einheit m³ kg⁻¹ s⁻², das Produkt ist 6,672·10⁻¹¹ [K]. An den Ergebnissen ändert sich nichts. Prüfskript: `2/python/Dok045_Skripte/pruef_045_G_natuerlich.py` (45/45).

### Dok. 341 — Polynom des 5-Blade-Elements (De/En)

Das charakteristische Polynom (x³+2x+1)²(x+1)² gehört zur Konstruktion aus zwei Companion-Matrizen und nicht zum 5-Blade-Element. Dessen eigenes Polynom (x²−1)(x⁶−x²−1) steht jetzt dabei [B]; auch seine Eigenwerte liegen in GF(27), die Aussage von Satz C bleibt. Prüfskript: `2/python/Dok341_Skripte/pruef_341_5blade_polynom.py` (5/5). Der Vermerk im Dokument genügt.

Register: kein Eintrag.

## 29. Dezember 2026 — Dok. 432: Der Teilchenzoo

### Dok. 432 — Welche Sorten und Ladungen aus T·m = 1 entstehen (De 21, En 20 Seiten)

Fortsetzung von Dok. 431 mit derselben Regel: nur T̃·m = 1, die Ziffern 0, +1, −1 und die Summe T̃+m nach außen, kein Messwert und kein etabliertes Teilchenmodell als Eingabe. Ein Ding ist eine Runde unter dem Takt [SETZUNG]. Nach außen zeigt eine Runde nur ein Vorzeichen, das Produkt ihrer Massen, und ein Drittel (Satz 1) [B]. Mit vier Ziffern gibt es 23 Runden: zwei Ziffern und 21 Runden in acht Sorten, jede Runde mit einer eigenen Gleichung (Satz 2) [B]. Frei stehen L, E, N und K, gebunden sind D, X, S und P. Sie treten nur zu zweit oder zu dritt auf, und jede gibt es in drei Kopien (Satz 3) [B]. Auf der Fläche z³−z = T̃+m bleiben genau die Zahl der Paare, das Produkt und zwei Ladungen q und k erhalten (Satz 4) [B]. Die Kopien von N gehen von selbst ineinander über, die von E nie.

Der zweite halbe Weg nach außen aus Dok. 431, der über das Malnehmen, wird hier zum ersten Mal gebraucht. Bei vier Takten ist die Summe der T̃+m außen genau dann null, wenn die Runde frei ist (Satz 5) [B]. Bei drei, fünf, sechs, sieben und acht Takten stimmt das nicht. Zu jeder Runde gehören zwei kleinste ganze Zahlen a und b (Satz 6) [B]. Gesetzt wird zweierlei: Außen wird eine Ladung ganz gezählt und bleibt genau erhalten, und innen zählen die Zähler von T̃ und von m jeder für sich [SETZUNG]. Daraus folgt, dass sich a+b nur um Vielfache von neun ändert (Satz 6 b) [B]. Ein Dreier aus D und X kann sich dann nicht in freie Dinge auflösen.

Dürfen sich Kopien überlagern [SETZUNG], so gibt es neben den drei Kopien drei Wellen mit r = 0, +1 und −1. Geladenes hat nie zugleich ein festes k und ein festes r. Ein geladenes Kraftteilchen, das alle drei Kopien gleich behandelt, muss alle drei enthalten (Satz 7) [B]. Drei Kopien gibt es, weil 1+1+1 = 0 ist; darum kann k nur ein Rest sein. Beim Dreier ist es umgekehrt, er ist nur bei ganzem Zählen geschützt. Die Wurzel jedes Dings mit Produkt − ist frei, mit ΣT̃ = Σm = 0; bei E ist sie ein N, und zwar das mit k_N = q_E (Satz 8) [B].

Der Vergleich mit den bekannten Teilchen steht getrennt am Schluss. N, E und D haben mit der gewählten Formel Q = (2b−a)/3 [SETZUNG] die Ladungen der Neutrinos, der geladenen Leptonen und der Quarks, zusammen 24 Zustände wie in Dok. 423. Die Drittelladungen sind damit keine Vorhersage. Aus ihnen folgt aber, dass das Proton nicht zerfallen kann; mit ganzen Quarkladungen gälte das nicht [B]. Die Baryonenzahl kann sich nur um Vielfache von drei ändern, wie im bekannten Modell [E]. Eine der drei Fragen, nach denen die Sorten geordnet sind, Σ(T̃−m), ist der Rest von B−2Q [B]; in der Literatur heißt eine solche Ladung Baryon-Trialität [E]. Die Generationen sind wie in Dok. 411 die drei Wellen und nicht die Kopien [SETZUNG]. Die Wellen r = 0 von L und K lassen sich als Photon, W⁺ und W⁻ lesen [S], und der Zerfall des Myons geht damit auf [B]. Sollen die Vermittler unter sich bleiben [SETZUNG], so verlangen das W und die Drittelladungen der Quarks ein zweites neutrales Kraftteilchen (Satz 9) [B]. Zwei Messungen entscheiden den Rest: Neutrinos spüren es, und das W zerfällt in jedes der drei Leptonen zu rund 10,8 % [Q]. Damit gibt es eine Leptonenzahl und die Formel Q = I_W + (B−ℓ)/2 aus Dok. 427. Mit den acht Farbschritten aus Dok. 429 sind es zwölf Vermittler. Eine zweite Welle von K als Vermittler würde alle drei verlangen und zehn statt vier [B]. Bei den Quarks verbindet das W die Welle r des einen D nur mit der Welle −r des anderen, wenn es das Weiterrücken auf beiden Zählern achtet [B]; die kleine gemessene Mischung folgt daraus nicht.

Achteten die Massen auch den Tausch von T̃ und m, so hätten u, c, t dieselben Massen wie d, s, b (Satz 10) [B]. In der Natur ist es nicht so. Die Massen unterscheiden also Zeit und Masse, das Zählen tut es nicht, und in der Innenwelt bricht nichts den Tausch von selbst [B]. Für Elektron, Myon und Tau folgt nur dann etwas, wenn der Tausch bei Überlagerungen die Phasen stehen lässt. Als Lage kleinster Energie kann der Winkel θ aus Dok. 411 nicht genau 2/9 im Bogenmaß sein, solange nur endlich viele Potenzen der Massen eingehen [B].

Als unbekannt eingetragen sind X (Ladungen 5/3 und −4/3), S, P und die Wellen r = ±1 von L und K [S]. Bleibt r erhalten, so sind von den Zerfällen des Tau in drei geladene Leptonen nur zwei erlaubt, τ⁻→μ⁻μ⁻e⁺ und τ⁻→e⁻e⁻μ⁺ [B]; dieselbe Auswahl ist als Lepton-Flavour-Triality bekannt.

Was nicht herauskommt: ein eigener Platz für Z und Higgs, Massen, die Größe der Kräfte, Spin und Händigkeit. Geprüft und verworfen sind vier Lesarten [X]: die Generationen als Kopien, das W als einzelne Kopie von K, K und L als zweite Hälfte von E und N, und die drei Schritte und der eine auf dem zweiten Zähler als schwache Kraft. Die Zuordnung ist eine andere als in Dok. 346 und 423, wo mit drei Ziffern und nur nach m geordnet wird; beide zugleich können nicht stimmen [S].

Prüfskript: `2/python/Dok432_Skripte/pruef_432_teilchenzoo.py` (118/118).

Register: kein Eintrag.

## 29. Dezember 2026 — Dok. 421: Warum Licht allein läuft und ein Gluon nicht

### Dok. 421 — Die Massenlücke der starken Kraft (De 13, En 12 Seiten)

Dok. 421 erklärt jetzt auch mit dem Zählen aus Dok. 432, woher die Lücke kommt. Licht ist in der Innenwelt ein eigenes Ding, eine geschlossene Runde [S]. Ein Gluon ist nur ein Schritt in den Farben, und nach einem einzelnen Schritt ist nichts geschlossen [B]. Es braucht mindestens zwei, die sich aufheben und beisammen bleiben, und das kostet eine kleinste Energie [E]. Ein Beweis ist das nicht. Im Zählen kommen keine Massen vor, und warum die Schritte nicht beliebig weit auseinandergehen, bleibt die offene Frage aus Dok. 425.

Zwei weitere Wege sind geprüft und verworfen [X]. Die Dreierstruktur gibt jeder Zelle eine eigene Lücke, in einer Kette gekoppelter Zellen schließt sie sich aber bei einer bestimmten Stärke der Kopplung. Der Takt aus Dok. 431 hat feste Stufen, sie sinken aber mit der Zahl der Takte wie beim Licht. Eine Lücke in jeder einzelnen Zelle genügt also nicht.

Prüfskript: `2/python/Dok421_Skripte/pruef_421_massenluecke.py` (54/54).

Register: kein Eintrag.

## 29. Dezember 2026 — Dok. 421: Mit Quarks steht eine Mindestmasse fest

### Dok. 421 — Die Massenlücke der starken Kraft (De 16, En 15 Seiten)

Neu ist Abschnitt 9 mit Satz B. Das Gluonfeld sitzt auf einem Gitter mit dem Abstand L₀ und der Wirkung von Wilson, die Quarks haben eine Masse größer als null und springen nur zum Nachbarplatz, und es wirkt nur die starke Kraft, ohne einen Zusatz, der Bild und Spiegelbild unterscheidet [SETZUNG]. Dann liegt jeder Zustand, der von einer Sorte mehr Quarks als Gegenstücke hat oder umgekehrt, um mindestens die Summe dieser Quarkmassen über dem Vakuum, gleich wie groß der Raum ist und wie stark die Kraft [B]. Der Gedanke stammt von Vafa und Witten (1984) und ist auf dem Gitter bekannt [E]. Für das Pion sind das 1,2 MeV, für das Proton 1,6 MeV [K]. Gemessen sind 140 und 938 MeV. Von den 42 Größenordnungen zwischen Licht und Proton sind damit 39 bewiesen; schärfer geht es mit diesem Satz nicht [B]. Ohne kleinste Länge gäbe er nichts, denn die Quarkmasse im Gitter ginge dann gegen null [E].

Bei Gluonen geht der Beweis nicht. Ein Gluon bringt keine eigene Masse mit, und das magnetische Moment seines Spins kann die Summe unter null drücken [E]. Offen ist die Massenlücke deshalb nur noch für Zustände, in denen sich Quarks und Gegenstücke Sorte für Sorte aufheben, vor allem für reines Gluonfeld.

Ein siebter Weg ist geprüft und verworfen [X]: Farbige Bosonen wie S und P aus Dok. 432, die alle Farben festlegen, geben zwar eine beweisbare Lücke, aber die Gluonen wären dann selbst schwer. Gemessen sind für sie höchstens rund 1 MeV [Q]. Unbekannte farbige Teilchen verkürzen den Weg von der kleinsten Länge zum einen Kasten kaum [K].

Am Anfang steht jetzt der Abschnitt „Einfach erklärt“: Eine Massenlücke ist eine Lücke in der Liste der Massen und keine Lücke in der Rechnung. Was fehlt, ist ein Beweis für jeden noch so großen Raum.

Prüfskripte: `2/python/Dok421_Skripte/pruef_421_massenluecke.py` (54/54), neu `2/python/Dok421_Skripte/pruef_421_satz_b.py` (21/21). Das neue Skript prüft die drei Schritte des Beweises an Zufallsfeldern, rechnet den Satz mit einer Raumrichtung in 60 Fällen ohne Näherung nach und zeigt an Beispielen, dass er ohne zwei seiner Voraussetzungen falsch wäre.

### Dok. 422 — Quark und Proton (De 17, En 16 Seiten)

Bei der Masse des Protons steht jetzt, was bewiesen ist (Mindestmasse 1,6 MeV aus Satz B) und was Setzung bleibt (die Regel mit 941,55 MeV). Beim Halbmesser steht dabei, dass 0,841 fm mit der gemessenen Masse gerechnet ist; mit der Masse aus der Regel sind es 0,838 fm, vier Messfehler unter dem gemessenen Wert [K]. Prüfskript: `2/python/Dok422_Skripte/pruef_422_quark_proton.py` (79/79).

### Dok. 429 — Farbe als Phase (De 15, En 14 Seiten)

Neuer Abschnitt 2 „Was von den Gluonen gesichert ist“. Eine Tabelle stellt Messung und Herkunft nebeneinander. Drei Farben, acht Gluonen und ihre Wirkung aufeinander folgen aus der Phasenregel [B], Spin 1 und Masse null daraus, dass jeder Ort seine Farbe für sich drehen darf [SETZUNG], [B]. Drei Farben und Spin 1 sind gemessen, die Masse null nur bis rund 1 MeV [Q]. Die Stärke folgt nicht. Dazu steht jetzt, woher die hohe Energie eines masselosen Gluons kommt (vom engen Raum, nicht vom Gluon) und in welchem Sinn sein Feld ein eigenes ist: Es ist kein eigener Stoff, hat aber eine eigene Regel und kann allein Energie forttragen. Prüfskript: `2/python/Dok429_Skripte/pruef_429_farbe_als_phase.py` (72/72).

### Dok. 432 — Der Teilchenzoo: die leeren Plätze (De 23, En 23 Seiten)

Vier neue Absätze in Abschnitt 8.

Die kleinste Länge: Die Quarks X mit den Ladungen 5/3 und −4/3 ließen die Hyperladungskraft unendlich werden, bei 2 TeV Masse schon bei rund 3·10⁷ GeV [K]. Ihre Plätze bleiben deshalb wohl leer [S]. Mit S und P vom Spin 1 ginge es, dann fehlt den X aber ein Partner ohne Farbe [B]. S und P selbst stören nicht.

S mit der Ladung 2/3 als vierte Farbe: Es macht aus N ein u und aus E ein d, beide Male mit demselben Schritt. Nimmt man es zu den acht Farbschritten dazu, so sind es fünfzehn, und der eine neue ungeladene Schritt ist B−ℓ [B]. Als Gedanke ist das von Pati und Salam bekannt [E]. Es gäbe dem zweiten ungeladenen Kraftteilchen aus Satz 9 eine Herkunft [S]; das Z selbst ist damit nicht erklärt.

Alle vier Kraftsorten zusammen: Behandelt das W beide Händigkeiten gleich, so bleiben L, K, S und P genau unter sich, mit 39 Schritten, und B und ℓ bleiben einzeln erhalten [B]. In der Natur wirkt das W nur auf eine Hälfte. Dann verlangt es mit dem S mit −1/3 einen Schritt mit der Ladung −4/3, den der Zoo nicht hat [B]; als Vermittler passt also nur das S mit 2/3 [S].

Das Proton: P und das Gegenstück von S mit −1/3 haben dieselbe Ladung und zeigen dasselbe Drittel. Gingen sie ineinander über, so lebte das Proton bei 2 TeV nur rund 10⁻¹¹ Sekunden [K]. Die Ziffer ΣT̃+Q trennt sie, unter den 39 Schritten auch die Farbe [B]. An der Masse des Protons ändern sie weniger als ein Tausendstel MeV [E].

Prüfskript: `2/python/Dok432_Skripte/pruef_432_teilchenzoo.py` (134/134).

Register: kein Eintrag.

## 29. Dezember 2026 — Dok. 421: Warum die Massenlücke nicht mit dem Raum sinkt

### Dok. 421 — Die Massenlücke der starken Kraft (De 21, En 20 Seiten)

Neu ist Abschnitt 8 „Warum die Stufe stehen bleibt“. Beim Licht sinkt die kleinste Energie, wenn der Raum wächst, bei reinem Gluonfeld nicht. Eine Stufe, die nicht mit dem Raum sinkt, braucht eine eigene Länge [B]. Licht hat keine, das Gluonfeld hat eine, und der Grund dafür liegt in einem Winkel.

Satz C [B]: Zwei Schritte auf n Zuständen, die sich in umgekehrter Reihenfolge nur um eine Phase unterscheiden, lassen dafür nur Vielfache von 360°/n zu. Mit einem Zustand, wie beim Licht, ist es null. Mit drei Farben ist es null oder ein Drittel Umlauf, dazwischen gibt es nichts. Beim Drittel entstehen acht Farbschritte, jeder vertauscht mit genau sechs anderen nicht, und das ergibt die Stärke C_A = 3, mit der Gluonen aufeinander wirken. Gemessen sind 2,89 ± 0,21 [Q].

Dürfen außerdem alle Orte ihre Farbe für sich drehen [SETZUNG], so wächst die Kraft in vier Richtungen mit dem Abstand, solange sie schwach ist [E]. Nach dieser Rechnung wird sie in reinem Gluonfeld bei rund 0,7 fm stark [K]. Vier Richtungen sind der Grenzfall: Bei drei gerät das Feld von selbst in Unordnung, bei fünf bleibt es steif, und nur bei vier entscheidet der Winkel. Eine Rechnung mit Pfeilen auf einem Ring zeigt dasselbe im Kleinen: Drehen sie sich in einer Ebene, so halbiert sich die Stufe mit jeder Verdopplung; drehen sie sich im Raum, so bleibt sie ab rund 100 Plätzen stehen [K].

Die Kette vom Winkel bis zur Lücke hat sechs Glieder. Nicht bewiesen sind das vierte (die Kraft wächst weiter, bis sie stark ist) und das fünfte (ein Kasten von knapp 2 fm ist fast leer). Für den Beweis der Lücke zählt nur das fünfte. Was außer dem Winkel gelten muss, steht dabei: keine masselosen Quarks, und nichts darf eine Farbe auszeichnen.

Neu ist auch ein zweites Bild für reines Gluonfeld, ein Ring aus einem Strang: 2,4 GeV mit einer Welle, also zu schwer [K]; mit den eigenen Schwingungen des Rings sind in der Literatur 1,5 GeV gerechnet [Q]. Ein achter Weg ist geprüft und verworfen [X]: Dass der billigste Zustand ein Klumpen fester Größe ist, ist schon die Lücke mit anderen Worten.

Prüfskripte: neu `2/python/Dok421_Skripte/pruef_421_grund.py` (28/28), dazu die Ringrechnung `2/python/Dok421_Skripte/pfeile_421.c` mit den Ergebnissen in `2/python/Dok421_Skripte/pfeile_421.txt`; unverändert `2/python/Dok421_Skripte/pruef_421_massenluecke.py` (54/54) und `2/python/Dok421_Skripte/pruef_421_satz_b.py` (21/21).

### Dok. 428 — Ein Zehntel genügt (De 24, En 24 Seiten)

Neu ist Satz 9 in Anhang F [B]. Er sagt anschaulich, was die Bedingung verlangt. Man legt durch zwei gleiche Kästen an denselben zwei Zeitpunkten je einen Schnitt. An jedem Schnitt gehen beide Felder im eigenen Kasten weiter oder wechseln in den anderen. Ob sich beide Schnitte gleich oder verschieden entscheiden, steht im Verhältnis e^x zu 1. Beim Licht sind das in jedem Kasten rund 33 000 zu 1, beim Gluonfeld nach der Abschätzung aus Dok. 425 in einem Kasten von 0,93 fm nur noch 1,02 zu 1 [K]: Die Schnitte wissen dann fast nichts mehr voneinander. In dieser Form kommen die riesigen Zahlen aus Satz 6 nicht mehr vor. Die Ungleichung selbst bleibt offen [S]. Prüfskript: `2/python/Dok428_Skripte/pruef_428_ein_zehntel.py` (85/85).

### Dok. 429 — Farbe als Phase (De 15, En 14 Seiten)

Neuer Absatz „Warum gerade ein Drittel“ mit Verweis auf Satz C in Dok. 421. Prüfskript: `2/python/Dok429_Skripte/pruef_429_farbe_als_phase.py` (72/72).

Register: kein Eintrag.

## 29. Dezember 2026 — Dok. 422: Die Masse des Protons auch ohne die Regel

### Dok. 422 — Vom Quark zum Proton (De 17, En 17 Seiten)

Zur Masse des Protons führen jetzt zwei Wege. Der neue geht über die starke Kraft und braucht die Setzung „das Proton wiegt 3M“ nicht. Das Verhältnis der Protonmasse zur Skala Λ legt die starke Kraft selbst fest, nur die Massen von up, down und strange gehen noch ein. Zwei Gitterrechnungen zusammen geben 2,76 ± 0,08 [Q], ohne die gemessene Protonmasse einzusetzen. Mit Λ = 349 MeV aus ξ und der Tau-Masse sind das 964 ± 26 MeV [K]. Gemessen sind 938,27. Eine Formel für die 2,76 ist nicht bekannt.

Der Weg über die Leptonen bleibt daneben stehen: 941,55 MeV [SETZUNG], [K]. Neu eingeordnet ist, wie genau er sein kann. Auf die Massen der Quarks entfallen rund 85 MeV der Protonmasse [Q], und in der Regel kommen sie nicht vor. Dass nur gut 3 MeV fehlen, kann deshalb zum Teil Zufall sein [S]. Prüfskript: `2/python/Dok422_Skripte/pruef_422_quark_proton.py` (86/86).

### Dok. 421 — Die Massenlücke der starken Kraft (De 21, En 20 Seiten)

Eine genauere Gitterrechnung vom April 2026 (Nature 652, 328) gibt Λ = 344 ± 9 MeV und α_s(M_Z) = 0,1188 ± 0,0006 [Q]. Beide Werte liegen näher an denen aus ξ (349 MeV und 0,1191) als das Mittel von 2024. Rückwärts gelesen verlangt die starke Kraft damit ξ = (1,29 ± 0,08)·10⁻⁴, gesetzt sind 1,33·10⁻⁴ [K]. Auch der Vorfaktor in α_s(m_τ) = 3 ξ^(1/4) lässt sich so prüfen: Zurückgerechnet sind es 2,98 ± 0,04. Die 3 passt, die in Dok. 160 genannte Alternative π liegt fast vier Standardabweichungen daneben [K]. Prüfskript: `2/python/Dok421_Skripte/pruef_421_massenluecke.py` (57/57).

### Dok. 160, 318, 384 und A155 — Nachträge (De und En)

Der neue Gitterwert und der zweite Weg zur Protonmasse sind auch hier eingetragen, in Dok. 160 als vierter Grund für die 3 statt π.

Register: kein Eintrag.

## 29. Dezember 2026 — Lean-Vermerke [L] in älteren Dokumenten

### Dok. 003 bis 405 (54 Dokumente, De und En)

Viele Aussagen aus älteren Dokumenten sind in den Lean-Modulen des Repos längst formal bewiesen, in den Dokumenten selbst stand das aber nicht. In 54 Dokumenten steht jetzt [L] an der bewiesenen Aussage, beim ersten Mal mit dem Namen des Moduls. Wo Lean nur einen Teil beweist, steht dabei, welchen. Ohne Vermerk bleiben Dok. 124, 182 und 376, denn aus ihnen ist keine Aussage bewiesen.

### A015 bis A284 (29 Dokumente der A-Serie, De und En)

Dasselbe gilt jetzt für die A-Serie. An jeder Stelle steht dabei, was bewiesen ist: eine ganze Aussage, nur eine Gleichung daraus oder dass ein Zahlenwert zwischen zwei Schranken liegt. A010 erklärt [L] jetzt auch als Zusatz zu [K].

### Berichtigt (De und En)

Beim Vergleich mit den Beweisen sind Fehler in den Texten aufgefallen. Sie sind an Ort und Stelle berichtigt.

Dok. 008: Die erweiterte Euler-Beziehung heißt jetzt e^(iπ(1−100ξ)) + 1 = 1 − e^(−iπ/75) [L]; vorher stand dort ein Ausdruck ohne Wert. Dok. 011: Der Vorfaktor im Massenverhältnis von Elektron und Myon ist 5/12, das Verhältnis der Vorfaktoren aus Dok. 006, und das Ergebnis 5√3/18·10⁻² folgt daraus ohne Näherung [L]. Die alte Herleitung verfehlte es um den Faktor 1,44. Dok. 175: Das Hadamard-Gatter bildet (x, y, z) auf (z, −y, x) ab; ein Tausch von z und r allein wäre nicht umkehrbar [L]. Dok. 398: |α|² ist der Anteil der Achse unterhalb des Punkts, nicht oberhalb.

Dok. 341 und 363: Bewiesen ist, dass die Drehung σ die drei geraden Vakua festhält und die drei ungeraden vertauscht. Dass dies dieselbe Trennung wie beim Frobenius ist, ist eine Lesart [S] (Dok. 344). Mit den neun Fixpunkten des Torus haben die sechs Vakua nichts zu tun. Dok. 399: Zwei der drei Punkte, die Dok. 320 den Neutrinos zuordnet, sind keine Fixpunkte der Dreiheit [L].

Dok. 313: Die einfachste glatte Schließung ist nur am Antipoden geprüft; beim Beobachter hat sie einen Knick, und das ist offen [S]. Dok. 308: Ein Term, der wie eine Konstante wirkt, ist in jeder Lesart nötig [L]; ein Stoff muss er nicht sein. Dok. 312: Die vier Prüfungen der Massen-Lesart sind kein offenes Programm mehr, Dok. 392 rechnet sie nach. Dok. 392: Die exponentielle Form folgt aus der Dualität (Dok. 389, 409) und ist keine Setzung.

Kleinere Stellen: Dok. 328 (Ausnahmepunkt nur bei gleicher Lage), 333 (Binomialterm in führender Ordnung), 367 (0,0403 statt 0,0404), 371 ((3,4,5) ist bis auf Vielfache einzig), 394 (−2,62 %, nur ungefähr das Doppelte). In Dok. 003, 116, 124 und 137 steht jetzt dabei, dass 1/α = 137,04 vom gerundeten Anker 7,398 MeV kommt; ohne Rundung sind es 137,06.

A150 und A190: GF(27)* hat acht Orbits zu je drei Elementen [L]. Vier sind es nur, wenn man vom Vorzeichen absieht; die anderen vier gehören zu den Antiteilchen. Vorher stand dort „genau vier“. A125: Die Form 1/α = 3700/27 steht in Dok. 338, nicht in A130. A165: Der Vermerk [L] steht jetzt nur noch an den Teilen, die Lean wirklich prüft.

Register: kein Eintrag.

## 29. Dezember 2026 — Lean-Beweise zu Dok. 421 und 424 bis 432

### Dok. 421, 424 bis 430 und 432 (De und En)

Die Sätze dieser Dokumente sind jetzt auch in Lean bewiesen, soweit das ging. Zwölf neue Module in `2/lean/Dok339_Pilot/FfgftPilot/` enthalten zusammen 739 Sätze. Keiner benutzt `sorry` oder ein eigenes Axiom, 74 kommen ganz ohne Axiom aus. 82 absichtlich falsche Varianten hat Lean abgelehnt. In den Dokumenten steht [L] an jeder bewiesenen Stelle, und am Anfang steht, was dabei vorausgesetzt ist. Was die Module im Einzelnen zeigen, steht in `2/lean/README.md`.

Ganz bewiesen sind Satz C in Dok. 421 (Winkel und Farbfaktor), die drei Sätze in Dok. 424, Satz 1 und 3 in Dok. 425 (ein Kasten genügt), die Sätze 2, 5, 6 und 7 in Dok. 426, Satz 4 und 7 in Dok. 427, die Sätze 1 und 5 bis 8 in Dok. 428, die drei Sätze in Dok. 429, die Sätze 5 und 6 in Dok. 430 und alle Sätze außer Satz 4 in Dok. 432. Satz 1 und der Hauptsatz in Dok. 426 sind es für Messungen mit zwei Ausgängen. Satz 4 in Dok. 428 ist für endlich viele Einstellungen des Felds bewiesen.

Offen bleibt, was vorher offen war. Für die Massenlücke fehlt weiter der Beweis, dass es den fast leeren Kasten an der kleinsten Länge gibt [S].

### Beim Beweisen berichtigt (De und En)

Dok. 426 (23 Seiten): Satz 7 ist schärfer geworden. Ein Signal der Größe ε lässt bei B nur Abweichungen bis 2ε zu, bei A und bei Paaren bis 3ε [B] [L]. Vorher standen dort 4ε und 5ε, und für A reichte der Beweis nicht. Im Beweis von Satz 1 steht jetzt, warum die richtige Häufigkeit bei jedem Ausgang verlangt sein muss. Satz 5 hat einen zweiten, kürzeren Beweis mit nur zwei Tafeln. Für die Kurve E = −cos θ braucht man nicht, dass das Paar keine Richtung bevorzugt. Prüfskript: `2/python/Dok426_Skripte/pruef_426_zwei_geraete.py` (68/68).

Dok. 428 (De 25, En 24 Seiten): Die Formel für die Lücke in Satz 1 enthält jetzt 0,03042 statt der zu stark gerundeten 0,0304. In Satz 7 fehlte die Bedingung, dass es die gemeinten Würfel in beliebiger Größe gibt. Bei zwei gleich schweren Vakua ist x mindestens ln 2, genau ln 2 nur, wenn sonst nichts übrig bleibt. Prüfskript: `2/python/Dok428_Skripte/pruef_428_ein_zehntel.py` (85/85).

Dok. 430: Satz 6 gilt nur, wenn auch c₃ positiv ist; das steht jetzt dabei.

Register: kein Eintrag.

## 29. Dezember 2026 — Dok. 432: Berichtigungen nach einer Gegenprüfung

### Dok. 432 — Der Teilchenzoo (De 24, En 23 Seiten)

Eine getrennte Gegenprüfung hat alle 23 Runden, die acht Sorten und die Tabellen nachgerechnet und keinen Zahlenfehler gefunden. Zehn Stellen sagten aber mehr, als bewiesen ist, oder ließen eine Annahme weg. Sie sind berichtigt.

Satz 4: Der Beweis zeigt jetzt auch, dass keine Umwandlung die beiden Ladungen q und k ändert [B]; vorher stand das nur da. Satz 6: Gemessen wird das kleinste Paar (a, b) an a² + b².

Warum das Proton hält: Die ganz gezählte Ladung allein genügt nicht, auch die Ziffer ΣT̃ muss erhalten bleiben. Drei Quarks u, u, d und das Positron haben dieselbe Ladung, aber verschiedene Ziffern. Beides ist gesetzt.

Neutrinos: Sind sie in den drei Kopien verschieden schwer, wie Dok. 411 es setzt, so achten ihre Massen das Weiterrücken nicht. Die Setzung zu den Generationen gilt dann nur für die geladenen Teilchen. Warum die Neutrinos eine Ausnahme machen, ist offen.

Kleinere Stellen: Das W erreicht die X nicht, weil es als Welle r = 0 alle Generationen gleich behandelt. B und ℓ bleiben bei den 39 Schritten einzeln erhalten, wenn man mitzählt, was die Schritte selbst tragen. Die Grenze von CMS für Quarks mit 5/3 gilt bei paarweiser Entstehung und Zerfall nur in Top-Quark und W. Bei der Hyperladung stehen die Annahmen dabei: eine Schleife, gemessene Stärken, keine weiteren Kräfte. Rechnungen mit gemessenen Werten ohne ξ tragen jetzt [E] statt [K].

Prüfskript: `2/python/Dok432_Skripte/pruef_432_teilchenzoo.py` (137/137, drei Prüfungen neu).

Register: kein Eintrag.

## 29. Dezember 2026 — Nachträge in Dok. 045, 189, 338, 391 und 392

### Dok. 045, 189, 338, 391 und 392 (De und En)

Dok. 189 nannte die Bestimmung von K_frak durch zwei Herleitungen einen Beweis der Einzigkeit. Eindeutig wird K_frak dadurch erst, wenn die Funktion f(ξ) ausgeschrieben ist; ohne sie passt zu jedem Wert eine solche Funktion [L]. Dok. 391 und 392: Zur kosmologischen Konstante gehört in der Massenlesart kein eigener Stoff, ein Glied, das wie eine Konstante wirkt, braucht der Lauf der Massen aber auch dort. Seine Größe folgt nicht (Dok. 430). Dok. 045 und 338 verweisen jetzt auf Dok. 431, das die Zahl für G und die 54 ohne Anker und ohne MeV zählt.

Register: kein Eintrag.

## 29. Dezember 2026 — Bücher, Teil 9 mit Dok. 431 und 432, Kindle-Skripte

### Bücher (De und En)

Neu gebaut sind alle Bücher, in denen sich seit dem 28. Dezember ein Kapitel geändert hat: Teil 1 und 3 bis 9 der Gesamtserie in allen drei Formaten, das Gesamtbuch der A-Serie, „Dunkle Materie“, „Bits, Hyperbits und Landauer“, „Quantenmechanik ist deterministisch“ und „Gott würfelt nicht“. Auf der Titelseite von „Gott würfelt nicht“ lagen zwei Zeilen übereinander; das ist behoben. Teil 9 umfasst jetzt die Dokumente 396 bis 432. Neu ist Teil VII mit Dok. 431 („FFGFT pur“) und Dok. 432 („Der Teilchenzoo“); Einleitung und Rückseitentext sind angepasst. Seitenzahlen und Umschläge: `2/kdp/Gesamtserie/README_KDP.md`.

### Kindle-Skripte

`2/kdp/Kindle_Umwandeln/Kindle_Umwandeln.bat` läuft jetzt ohne Auswahl und ohne weiteren Klick durch. Es startet Kindle Create selbst, versucht es bei einem Fehler bis zu dreimal und kann vorher auf neue PDFs warten. Das frühere Menü liegt als `Kindle_Einzelschritte.bat` daneben. Neu in der Bücherliste sind „Gott würfelt nicht“ und „Von α = 1“. Beschreibung: `2/kdp/Kindle_Umwandeln/ANLEITUNG.md`.

Register: kein Eintrag.

## 30. Dezember 2026 — Dok. 427, 428, 431 und 432: Higgs, Händigkeit und der fehlende Satz zur Massenlücke

### Dok. 432 — Der Teilchenzoo (De 25, En 24 Seiten)

Bisher stand hier, für das Higgs gebe es weder Platz noch Grund. Das ist jetzt genauer. Das Higgs-Feld aus Dok. 424 hat vier Teile, und die haben die Zahlen von K, seinem Gegenstück und zweimal L, alle mit r = 0 [B]. Einen eigenen Platz hat es also nicht. Einen Grund für ein Feld im Vakuum geben die Massen, aber ohne Händigkeit wäre es das mittlere Glied einer Leiter aus drei. Dann hätte das W eine Masse und das Z keine [X]. Verworfen ist auch, dass das Higgs ein Schritt zwischen den Sorten ist oder L und K mit r = ±1: Sie passen zwar zu einem Kraftfeld längs der eingerollten Richtungen [B], sind unter dem W aber Leitern aus drei [B].

Den Tausch von T̃ und m bricht außen schon die Ladung. Er macht aus +2/3 nicht −2/3, sondern −1/3, und keine zulässige Ladung achtet ihn [B]. Wie verschieden die Massen sind, folgt daraus nicht.

Händigkeit: Die Wurzel legt die Leptonenzahl fest, keine Händigkeit [B]. Zählt man auf dem Torus nur, was unter der Dreiheit fest bleibt, so haben die drei Wellen den Überschuss 2, −1, −1, zusammen null [B]. Links und rechts bleiben gesetzt.

Prüfskript: `2/python/Dok432_Skripte/pruef_432_teilchenzoo.py` (147/147, zehn Prüfungen neu).

### Dok. 428 — Ein Zehntel genügt (De 26, En 26 Seiten)

Neu sind Satz 10 und Satz 11 mit Beweisen in Anhang H [B]. Satz 10: Wo die Bedingung in irgendeinem Kasten erfüllt ist, lässt sich die freie Energie beliebig oft ableiten. Wo irgendeine Ableitung springt, ist sie also nie erfüllt; Satz 4 sagte das nur für die Energie selbst. Satz 11: Ist die Bedingung in einem Kasten erfüllt, so in jedem genügend großen. Und sie gilt genau dann auf dem ganzen Weg von starker Kraft bis 6/g² = 50, wenn der nötige Kasten dabei nirgends über alle Grenzen wächst. Damit ist der Satz, der zur Massenlücke fehlt, genau benannt. Bewiesen ist er nicht [S].

Prüfskript: `2/python/Dok428_Skripte/pruef_428_ein_zehntel.py` (90/90, fünf Prüfungen neu).

### Dok. 427 und 431

Dok. 427: Ein weiterer Grund, warum ein gedrehter Ort ein anderer ist. Sonst behielte jede Generation andere Zustände, eine zwei linke und einen rechten, eine nur einen rechten und eine keinen [B]. Dok. 431: Von den sechs Drehungen vertauschen vier mit der Dreiheit, vier mit dem Takt und nur zwei mit beiden [B]. Dass für die Kräfte nur die Dreiheit zählt, ist gesetzt. Prüfskript: `2/python/Dok431_Skripte/pruef_431_ffgft_pur.py` (96/96).

Register: kein Eintrag.

## 30. Dezember 2026 — Bücher: drei Dokumente aufgenommen, Zählung der Kapitel

### Gesamtserie, Teil 1 bis 9 (De und En)

Drei Dokumente standen in keinem Band und sind aufgenommen: Dok. 045 (G aus ξ in natürlichen Einheiten) in Teil 1, Dok. 186 (FFGFT-Analytik) und Dok. 254 (Zwei Ordnungsprinzipien) in Teil 5. Nach Kapitel Z zählen die Kapitel jetzt mit AA, AB weiter; vorher stand dort aa, ab. Auf den Teilseiten stand die Teilnummer doppelt, das ist behoben. Alle neun Teile sind in den drei Formaten neu gebaut.

### Dok. 201 und „Gott würfelt nicht“ (De und En)

Im Literaturverzeichnis stand ein Absatz einer Zusammenfassung als eigener Eintrag. Er ist entfernt; die Einträge danach haben jetzt eine um eins kleinere Nummer.

### Dokumentlisten

`DOCUMENTS.md` und `DOCUMENTS_de.md` verwiesen noch auf Dok. 186a, das am 27. Dezember als Doppel gelöscht wurde. Die Zeilen sind entfernt.

Register: kein Eintrag.

## 30. Dezember 2026 — Higgs als zweite Schwingung des Zeitfelds, Spin und zwei Umrundungen

### Dok. 424, 427 und 354 (De und En)

Dok. 424: Die vier Teile des Higgs-Felds sind eine Länge und drei Verhältnisse [B]. Die Länge ist der gemeinsame Maßstab der Eigenzeiten und schwingt als Higgs-Teilchen, getrennt vom Zeitfeld der Schwerkraft, das alle Energien gemeinsam verstellt [S]. Eine einzige gemeinsame Änderung schließen die gemessenen Gluonenkopplungen aus [X]. Berichtigt: Mit dem Higgs ändern sich nicht alle Massen gleich, sondern nur die der Form y·v; das Proton folgt zu rund 30 %. Dok. 427: Eine Form mit linearem Glied hätte keine Selbstkopplung, der Higgs-Weg zu ξ verlangt die übliche; gemessen ist bisher nur −0,71 < κ_λ < 6,1 [Q]. Dok. 354 sagt jetzt, welcher Anteil des Zeitfelds gemeint ist.

Prüfskript: `2/python/Dok424_Skripte/pruef_424_zeitfeld_moden.py` (43/43).

### Dok. 432, dazu 051, 145 und 189 (De und En)

Dok. 432: Ob ein Ding Materie oder Kraft ist, folgt aus der Zählung; das ist dieselbe Aussage wie die zwei Umrundungen am Torus in Dok. 051 und 210. Der Spinwert folgt nicht, weil Photon, Z und Higgs denselben Platz haben [B]. Auch die 16 Möglichkeiten für den Vorzeichenwechsel am Torus geben ohne ein Feld keinen gemeinsamen Überschuss der Händigkeit [B]. In Dok. 051 heißt es jetzt „längs der Wicklung (1,1)“ statt „um den poloidalen Kreis“. Dok. 145 erklärt, warum dort das Verhältnis ½ steht und in Dok. 051 das Verhältnis 1. Dok. 189 verweist für die Trennung von Spin- und Massen-Wicklung auf Dok. 210.

Prüfskript: `2/python/Dok432_Skripte/pruef_432_spin_umlauf.py` (71/71).

### Dok. 432 und 429 — Ein Feld auf dem Torus (De und En)

Mit einem Fluss der Stärke 1, der Dreiheit und Takt achtet, bekommt jede der drei Wellen genau einen Zustand, wenn die Dreiheit seine Lage nicht fest lässt [B]. Alle drei Generationen hätten dann dieselbe Händigkeit. Dafür müsste jede Sorte gleich stark an das Feld koppeln. Die Zahl der Zustände wächst mit dem Quadrat der Ladung, und keine Ladung, die sich mit der linken Drehung verträgt, ist bei allen Sorten gleich groß [X]. Ein gemeinsames Feld ohne eigene Ladung wäre eine neue Setzung. Dok. 429: Die Regel mit dem Drittel ist ein Fluss ohne Feldstärke, und auch ein Feld der Hyperladung gibt keine drei gleichen Generationen [B].

Prüfskript: `2/python/Dok432_Skripte/pruef_432_torus_feld.py` (54/54).

Die Bände der Gesamtserie enthalten diese Änderungen noch nicht; sie folgen beim nächsten Neubau.

Register: kein Eintrag.

## 30. Dezember 2026 — Dok. 433: Das Feld des Torus

### Dok. 433 — Ein gemeinsames Feld ohne eigene Ladung als neue Setzung (De 12, En 12 Seiten)

Aufgenommen sind drei Setzungen [SETZUNG]: Die Schnittzahl der Schleifen der Fläche aus Dok. 431 wirkt auf dem inneren Torus als Feld, jede Sorte Materie koppelt gleich stark daran, und das Feld hat drei Lagen, die die Dreiheit reihum führt. Daraus folgt: Die Stärke 1 kommt, bis auf Abbildungen, die mit Dreiheit und Takt vertauschen, nur in einer Klasse vor, die Stärke −1 gar nicht [B]. Jede Sorte hat an jeder Lage genau einen Zustand ohne Masse, immer in der Hälfte, die die Dreiheit in Ruhe lässt, und in jeder der drei Wellen einen [B]. Damit hätten alle drei Generationen dieselbe Händigkeit. Farbe, die acht Gluonen und das überall gleiche Higgs-Feld bleiben [B].

Was es kostet: Die drei Wellen einer Sorte bleiben gleich schwer. In der Lesart aus Dok. 349 hat ein leichter Zustand nur noch eine Spinrichtung [S]. Links als Paar und rechts einzeln erklärt das Feld nicht. Das Feld kann den Tausch von T̃ und m achten oder die Verschiebung um p, nie beides [B]. Tragen die Verschiebungen Farbe wie in Dok. 410, so bleibt nur die zweite Möglichkeit, denn sonst hätte ein Quark neun Zustände je Farbe statt drei (Satz 5) [B]. Der Takt lässt davon zwei spiegelbildliche Dreiergruppen fest [B]. Der Majorana-Term der Neutrinos ist verboten, solange kein geladenes Feld im Vakuum steht [B]; das folgt schon aus Dok. 427.

Prüfskripte: `2/python/Dok433_Skripte/pruef_433_feld_des_torus.py` (50/50) und `pruef_433_lage.py` (42/42).

### Verweise in Dok. 349, 409, 411, 427, 429, 431 und 432 (De und En)

Die Stellen, die ein Feld auf dem Torus ausschließen oder offen lassen, nennen jetzt Dok. 433.

Register: kein Eintrag.

## 30. Dezember 2026 — Lean-Beweise zu Dok. 429, 432 und 433

Zwei neue Module, 92 Sätze, ohne `sorry` und ohne eigene Axiome [L]. `Dok433Feld.lean`: Satz 1, 4 und 5 aus Dok. 433, dazu die Rechnungen aus Satz 2 und 3 und zur gemeinsamen Ladung. Der Ausschluss in Satz 5 gilt für jeden Punkt des Torus, nicht nur für die ausgezählten. Dass alle ganzzahligen Felder der Stärke 1 aus einem einzigen entstehen, ist jetzt ohne Schranke bewiesen. `Dok432Spin.lean`: die eine Regel für Materie und Kraft, der nicht herleitbare Spinwert, die 16 Vorzeichenwahlen und die Zustandszahlen aus Dok. 429. Vorausgesetzt ist, dass die Zahl der Zustände ohne Masse Ladung zum Quadrat mal Stärke ist. In Dok. 433, Satz 1 sind zwei Angaben ergänzt: wann das Feld ganzzahlig ist und auf welche Orientierung sich das Vorzeichen der Stärke bezieht.

Register: kein Eintrag.

## 30. Dezember 2026 — Dok. 434: Die leeren Plätze

### Dok. 434 — Welches unbekannte Teilchen alles ändern würde (De 24, En 23 Seiten)

Der Platz im Teilchenzoo legt Ladung, Farbe und Art eines unbekannten Teilchens fest [B], [L]. Von den 36 leeren Plätzen kann nur einer im Vakuum stehen: L mit r = ±1, neutral, ohne Farbe, die Generation wechselnd [B]. Ohne etwas mit r ≠ 0 im Vakuum mischen die Generationen nicht, solange die Massen das Weiterrücken achten [B], Weiterrücken [SETZUNG]. Behandelt das Feld alle Kopien gleich und lässt es die Kopie stehen [SETZUNG], so wiegt das leichteste Neutrino mindestens 29,2 meV und alle drei zusammen mindestens rund 118 meV; im einfachsten Fall sind es 33,0, 34,2 und 60,0 meV, zusammen 127 meV [K]. Das verträgt sich nicht mit Dok. 340 [X]. Bei den Quarks genügt diese Form nicht: Die Mischung mit der dritten Generation wäre höchstens 0,024, gemessen sind 0,042 [B], [X]. Mit Kopienwechsel im Verhältnis 1 : 1 : R passen Quarks und die Neutrinomassen aus Dok. 340 zugleich, für R von rund 4,5 bis 5,8, aber ohne Vorhersage [K]; R folgt nicht aus dem Träger [S]. Liegen die Kopien wie in Dok. 433, so kann ein gewöhnliches Feld die Kopie nicht wechseln, und spüren Quarks und Leptonen dasselbe Feld gleich, so mischt es die Leptonen nicht, wenn es die Farbe achtet [B], [L], Lagen [SETZUNG]. Für die Quarks allein gibt es ein Feld mit eigener Phase beim Umlauf, das die Farbe achtet und die Leptonen nicht berührt [B]; seine einfachste Form reicht nicht [X]. Für die Leptonen ist keines gefunden [S]. Durch die leichten Wellen allein baut sich ein solches Feld nicht auf [K]. Aus einzelnen Schritten und Phasen lassen sich Farbe und Generation nicht so trennen, dass Dreiheit und Takt es achten [B], [L]. Nimmt man die Dreiheit in den Generationsteil, so bleibt genau eine gemeinsame Farbe übrig; ohne Bruch der Dreiheit gibt sie keine Mischung [B]. Gradient und Potential allein wählen kein Feld aus, das die gemessene Mischung ergibt: Das Feld kleinster Energie ist immer konstant [B]. Unter den farbtreuen, nicht konstanten Feldern [SETZUNG] kommt aber von selbst die Form 1:1:R heraus, mit R zwischen 1,7 und 9,5 je nach einer freien Zahl [K]. Felder mit Umlaufphase umgehen diesen Ausschluss; auch bei ihnen führen Gradient, Potential und Rückwirkung der Materie auf gleich starke Verbindungen, die für die Quarks nicht passen [B], Voraussetzungen [SETZUNG]. Mit einer gemeinsamen Kopplung für beide Quarksorten und eigener Normierung der Wellen [SETZUNG] genügt ein einziges reelles Feld für Massen, Mischung und CP-Verletzung; das ist mit zehn Zahlen für zehn Messwerte keine Vorhersage [K]. Die Koide-Werte aus Dok. 411 als Feld scheiden aus, ebenso dasselbe Feld für die Leptonen, soweit gesucht [K]. Ohne linke Normierung ist der Fall durch zwei Bedingungen ohne freie Zahl ausgeschlossen [B], [X]. Berichtigt am 30. Dezember: Der Bereich für R bei den Quarks ist 4,5 bis 20 statt 3,1 bis 22, weil vorher nur J und nicht der CP-Winkel verglichen war; R = 4 liegt knapp darunter. Bilanz: Ein weiteres Teilchen ist als Lösung für Massen und Mischung unwahrscheinlich, aber nicht ausgeschlossen [S]. Es spart keine Zahl ein, stellt sich nicht von selbst ein und verlangt linke Gewichte, die sich schon vorher um mindestens das 9,86-Fache unterscheiden (Satz 21, Intervallrechnung in `pruef_434_intervall.py`) [K]. Die Suche nach weiteren Teilchen ist damit abgeschlossen; offen ist, warum die Generationen verschieden viel zählen. Eine vierte Farbe mit nur einem Higgs-Feld trifft die Massen nicht [X]. Ob es das Teilchen gibt, ist offen [S].

Prüfskript: `2/python/Dok434_Skripte/pruef_434_leere_plaetze.py` (81/81), `2/python/Dok434_Skripte/pruef_434_energie.py` (16/16), `2/python/Dok434_Skripte/pruef_434_normierung.py` (16/16). Lean: `2/lean/Dok339_Pilot/FfgftPilot/Dok434Leer.lean` (20 Sätze, ohne `sorry` und ohne eigene Axiome); ganz bewiesen sind die Sätze 1, 4 und 7, von den Sätzen 2, 3, 5 und 6 der algebraische Kern. Dazu `Dok434Produkte.lean` (22 Sätze): ganz die Sätze 8, 11 und 13, von 9, 10 und 12 der Kern. Dazu `Dok434Auswahl.lean` (31 Sätze, 31. Dezember): ganz die Sätze 14 und 19, von 15 bis 18 und 20 der Kern; Satz 21 steht nur im Prüfskript.

### Verweise in Dok. 340, 411, 412 und 432 (De und En)

Dok. 340 nennt den Gegenentwurf zu seinen Neutrinomassen, Dok. 411 und 412 den Beweis zu den Quarks, Dok. 432 das neue Dokument bei den leeren Plätzen.

Die Bände der Gesamtserie enthalten diese Änderungen noch nicht; sie folgen beim nächsten Neubau.

Register: kein Eintrag.

## 31. Dezember 2026 — Dok. 435: Das schwingende Proton

### Dok. 435 — Woher seine schwereren Verwandten kommen könnten (De/En, 19/19 Seiten)

Entstehen die schwereren Verwandten des Protons als Schwingungen seiner drei Stränge, so wie zwei gekoppelte Schwingkreise zwei Höcker zeigen? Die Rückstellkraft gegen gemeinsames Aufweiten folgt aus der Energie in Dok. 422 ohne freie Zahl, die gegen Gegenbewegungen nicht [B], [L]. Mit drei umlaufenden Wellen als Trägheit [SETZUNG] kostet das Atmen √2/4 der Ruheenergie, der Zustand läge bei 1270 MeV [B], [K]. Zwischen 1270 und 1407 MeV hat ein Proton, das ohne Verlust und nur für sich schwingt, keinen Zustand, gleich welche Trägheit die Halbmesser haben (Satz 4) [B], [L]. Das Δ⁺ ist keine solche Schwingung, weil sich der Spin beim Atmen nicht ändert [X]. Beim N(1440) passen Spin und Parität, sein Pol liegt aber in der Lücke; ohne Verluste geht das nur, wenn etwas tiefer Liegendes mitschwingt, und Proton mit Pion ab 1073 MeV kommt dafür in Frage [S]. Seine Lage ist nicht hergeleitet. Beim Δ(1600) liegt das Atmen mit 1515 bis 1542 MeV im gemessenen Bereich, wenn man die Masse des Δ(1232) einsetzt [K]. Die Zahl der Höcker ist nicht die Zahl der Schwingungen [K]. Eine Gegenprobe mit eigenem Impuls je Strang scheidet an der Größe des Protons aus [X].

Prüfskript: `2/python/Dok435_Skripte/pruef_435_schwingung.py` (37/37). Lean: `2/lean/Dok339_Pilot/FfgftPilot/Dok435Schwingung.lean` (22 Sätze, ohne `sorry` und ohne eigene Axiome); ganz bewiesen ist Satz 4, von den anderen der rechnerische Teil.

Die Bände der Gesamtserie enthalten Dok. 435 noch nicht.

Register: kein Eintrag.

### Dok. 421 — Satz D: Woher die Kraft kommt, die das Gluonfeld zurückholt (De/En)

Bei einer Kette gleicher Schwingkreise trägt die Kopplung im Gleichtakt nichts bei, die tiefste Frequenz sinkt ohne eigene Rückstellkraft auf null [B], [L]. Beim überall gleichen Gluonfeld in einem Kasten [SETZUNG] holt die Nullpunktsbewegung quer zum Feld jede Komponente mit der festen Kraft g·√(C_A/2) zurück [B], Kern [L]. Die Energien bilden getrennte Stufen und wachsen wie g^(2/3)·ħc/L; beim Licht ist C_A = 0, und die Kraft fehlt. Die tiefste Energie liegt zwischen 10,1 und 13,0 in Einheiten von g^(2/3)·ħc/L [K]. Ein Beweis der Massenlücke ist das nicht, denn die Stufen sinken mit 1/L, solange g gleich bleibt. Für den Kastentest aus Dok. 425 ist notwendig, dass die erste Stufe ΔE·L/(ħc) mindestens 4,45 erreicht [B]. Dok. 435 unterscheidet seine Lücke jetzt ausdrücklich von der Massenlücke.

Prüfskript: `2/python/Dok421_Skripte/pruef_421_rueckstell.py` (16/16). Lean: `2/lean/Dok339_Pilot/FfgftPilot/Dok421Rueckstell.lean` (4 Sätze).

Register: kein Eintrag.

### Dok. 428 — Satz 3 reicht jetzt bis 6/g² = 1,50 (De/En)

Bei starker Kraft ist die Bedingung für die Lücke bis 6/g² = 1,50 bewiesen, vorher bis 1,48; x(2) ≤ 0,0184 [B] (Rechenbeweis). Neu ist Schritt 13 in Anhang C: Der Faktor je Kante ist 1 + 8F statt 1 + 9F, der Rand einer Fläche zählt höchstens 1,29-fach, und die Dreiheit trennt die Linien, die um den ganzen Raum laufen. Viel weiter trägt der Weg nicht: Bei 1,54 ist die Summe über verzweigte Bilder neunzigmal so groß wie bei 1,48 [K]. Das Ziel an der kleinsten Länge ist 50. Dok. 421 und 425 nennen die neue Grenze.

Prüfskript: `2/python/Dok428_Skripte/beweis_b150.py`.

### Dok. 435 — Was das Pion dazu tut (De/En)

Neuer Abschnitt 5. Eine einzelne Kopplungszahl legt Lage und Breite einer Resonanz nicht zugleich fest [B]. Atmet nur die Größe der Quelle, so ist die Kopplung höchstens 0,20 g_A und die Breite für Nukleon und Pion höchstens 36 MeV statt rund 124 MeV [X]. Eine Quelle proportional zur Amplitude der Wellen gibt 98 MeV, ohne Anpassung, aber aus vier Versuchen ausgewählt [K]. Bei schwacher Kopplung ist die Verschiebung in allen 16 gerechneten Fällen negativ, gebraucht würde eine nach oben [K]. Mit voller Rückwirkung trifft ein Modell aus nur zwei Zuständen die Lage (1374 MeV), aber nicht die Breite (2,5 MeV), und mit weiteren Stufen hält beides nicht [X]. Ein festes Ergebnis gibt es nur für die Quellen VA² und 1/A: 1200 bis 1270 MeV, zu tief und zu schmal, auch mit Δ und Pion als zweitem Kanal [K]. Ein Pionenpaar, an die Rückstellkraft gekoppelt [SETZUNG], gibt genug Breite, hebt den Zustand mit drei bis fünf Stufen aber bei keiner gerechneten Stärke über 1330 MeV [K]. Hängen die Abgabeorte der beiden Pionen zusammen, bleibt es unter 1350 MeV; aus genau demselben Punkt abgegeben, gibt die Rechnung ohne weitere Annahme kein Ergebnis [K]. Satz 6: Aus der Wirkung in Dok. 403 und 430 folgt keine Pionenquelle, weil sie weder Pion noch Quarks mit Spin enthält; die naheliegende Quelle, der Spinstrom der drei Stränge, hat bei jedem Halbmesser dieselbe Gesamtstärke [B] und ist mit höchstens 36 MeV zu schwach [X]. Ein atmendes N(1440) ist damit weder gezeigt noch ausgeschlossen. Zwei Zustände an einem einzigen Zerfallskanal haben immer eine Überlagerung ohne Verlust [B]. Mit dem Pion allein ist das N(1440) damit nicht als atmendes Proton erklärt. Die Vermutung vom Morgen, das Pion könne die Lage erklären, ist zurückgenommen.

Prüfskript: `2/python/Dok435_Skripte/pruef_435_pion.py` (17/17), `2/python/Dok435_Skripte/pruef_435_pol.py` (18/18), `2/python/Dok435_Skripte/pruef_435_zweipion.py` (11/11), `2/python/Dok435_Skripte/pruef_435_orte.py` (8/8).

### Dok. 421 — Satz D genauer gefasst (De/En)

g·√(C_A/2) ist die Kraft im Vergleichsfeld, das die Energie nach unten abschätzt, nicht die wahre Kraft an jeder Stelle. Der Wert bei 0,93 fm ist 0,944 GeV.

Register: kein Eintrag.

### Dok. 435 — Die Phasen der Stränge (De/En)

Neuer Abschnitt 6. Nimmt man die Phasen der drei Wellen wieder auf [SETZUNG], so lassen sie sich bei gleichen Halbmessern beliebig ineinander drehen, aber nur die drei einzelnen Wirkungen bleiben dabei fest (Satz 7) [B]. Aus Wellen gleicher Parität lässt sich kein Strom bilden, an den ein einzelnes Pion koppelt [B]; die Phasen allein geben die Pionenquelle also nicht [X]. Mit z Strängen wächst die Energie wie (z/3)^(3/4) [B]. Fünf Stränge, drei Quarks und ein Paar [SETZUNG], liegen ohne freie Zahl bei 1376 MeV, der gemessene Pol des N(1440) bei 1360 bis 1380 [K]. Satz 8 [B][L]: Fünf Stränge auf einem Kreis mit der Parität des Protons tragen mindestens sechs Einheiten Wirkung; umordnen genügt nicht. Auf einem Torus gibt es Wellen beider Paritäten mit gleicher Energie [B], dann hätte aber auch das Proton einen solchen Partner bei 938 oder 1034 MeV, den es nicht gibt [X]. Mit dem Drehimpuls, den die Parität verlangt, werden daraus 1407 bis 1578 MeV [K]. Dieselbe Rechnung gibt beim Proton selbst einen Zustand bei 997 bis 1164 MeV, den es nicht gibt; das leichteste gemessene Gegenstück liegt bei 1500 bis 1520 [X]. Die Spur ist damit unwahrscheinlich [S]. Eine Quelle für das Pion verlangt sechs Ladungen, drei für links und drei für rechts; behandelt die starke Kraft up und down und beide Händigkeiten gleich, so sind sie da [B], Voraussetzung [SETZUNG].

Neuer Abschnitt 7, zwei Gruppen von Strängen. Gleiche Halbmesser sind für jede Zahl von Strängen am günstigsten (Satz 9) [B]. Zusammenlegen senkt die Energie, vor der Berührung wirkt keine Kraft (Satz 10) [B]. Ohne Spin würden zwei Nukleonen mit 299 MeV verschmelzen [X], mit der Spinkraft bleiben 27 oder 5 MeV [K]. Nukleon und Pion ergeben in der Mulde aus der Feldenergie Resonanzen zwischen 1128 und 1415 MeV, aber nicht zugleich mit der gemessenen Breite [K].

Neuer Abschnitt 8, warum das Pion so leicht ist. Sind die sechs Ladungen erhalten und lässt der leere Raum sie gelten, so hätte das Proton einen gleich schweren Partner umgekehrter Parität (Satz 11) [B]; den gibt es nicht, also müssen die Pionen fast masselos sein [E]. Mit den Quarkmassen aus Dok. 006 folgt aus dem Pion ein Kaon von 517 MeV, gemessen 496 [K]. Bilden sich im leeren Raum Paare aus linken und rechten Quarks, so ist das Pion ohne Quarkmassen genau masselos (Satz 12) [B]. Für starke Kopplung auf dem Gitter ist die Paarbildung bei U(2) bis U(4) bewiesen (Salmhofer und Seiler 1991) [Q]; für SU(3) und kleine Längen ist sie offen. In der niedrigsten Ordnung bei starker Kopplung bilden sich die Paare auch mit drei Farben; mit den Quarkmassen aus Dok. 006 und dem ρ als Maßstab wiegt das Pion dort 93 MeV, gemessen 138 [K]. Ohne die Näherung sind es 82 MeV, und F_π kommt mit 193 statt 92 MeV heraus; die unendlich starke Kopplung gibt also den Mechanismus, aber nicht die Zahl [X]. Bei endlicher Kopplung (β = 5) sind es 103 und 157 MeV, beides rückt in die richtige Richtung [K]. Die Zeit-Masse-Dualität allein erzwingt kein masseloses Pion [B].

Prüfskript: `2/python/Dok435_Skripte/pruef_435_phasen.py` (20/20), `2/python/Dok435_Skripte/pruef_435_gruppen.py` (14/14), `2/python/Dok435_Skripte/pruef_435_pionmasse.py` (19/19), `2/python/Dok435_Skripte/pruef_435_paare.py` (7/7).

Register: kein Eintrag.

## 31. Dezember 2026 — Dok. 412: Warum die Kräfte verschieden stark sind

### Dok. 412 — Ergänzung zum Treffpunkt der Kopplungen (De/En, 15/14 Seiten)

Am Treffpunkt sind alle Kräfte gleich stark. Die Unterschiede entstehen auf dem Weg zu kleinen Energien. Die Materie schwächt alle gleich [B], den Unterschied macht die Wirkung der Kraftfelder auf sich selbst, und die hängt daran, wie viele Richtungen einer Kraft nicht vertauschen: drei bei der Farbe, zwei bei der schwachen Kraft, keine beim Licht [K]. Die gemeinsame Stärke 1/α ≈ 46 folgt nicht aus der Algebra allein [B]; woher sie kommt, ist offen [S]. Vier Wege dorthin sind ausgeschlossen: Aus der Metrik des Trägers kommt kein Kraftfeld, das die Dreiheit übersteht (Satz B) [B], und die Moden zwischen kleinster Länge und erster Welle geben mit drei Generationen nur 10 statt 46 [K]; die abgezählte Zahl 1/(162 ξ) = 46,3 gibt mit zwei Schleifen eine um 13 % zu schwache starke Kraft [X]; und bei den höheren Wellen des Trägers trifft die Dreiheit keine Auswahl, in jeder Schale kommt jede ihrer drei Phasen gleich oft vor (Satz C) [B]. Auch die leeren Plätze des Teilchenzoos ergänzen die Kraftfelder in keiner der 600 Besetzungen so, dass die drei Kräfte oberhalb des Treffpunkts gleich bleiben [K]; der Treffpunkt ist dort ein Schnittpunkt und nicht der Anfang einer gemeinsamen Kraft [S]. Drei gleiche, reihum getauschte Kräfte scheitern an den bekannten Quarks (Satz D) [B]. Zum Zoo passt die vierte Farbe mit links und rechts; ihre zwei Stärken müssen sich nicht treffen. Bei den Massen fehlt ihr noch eine Quelle: Ein weiteres Higgs-Feld hat keinen Platz im Zoo [B], der Austausch von S ist zehnmal zu schwach [K], eine Verbindung aus zwei S bleibt offen [S].

Neu ist auch eine Beziehung für die Quarkmischung: Bricht etwas das Weiterrücken der Kopien und behandelt die Wellen +1 und −1 gleich, so ist die Welle 0 mit beiden gleich stark verbunden (Satz E) [B]. Mit der ersten Generation als Welle 0 folgt |V_ub| = 0,00373 ± 0,00002, gemessen 0,00376 ± 0,00009 [K]; bei freier Wahl der Vorzeichen träfe ein beliebiger Wert in 8 % der Fälle ebenso gut.

Prüfskript: `2/python/Dok412_Skripte/pruef_412_kollaps_kopplungen.py` (63/63).

Register: kein Eintrag.

## 31. Dezember 2026 — Dok. 340, 372, 411, 412: Zweite Gesamtauswertung der Neutrinos

### Dok. 340, 372, 411, 412 — NuFIT 7.0 ergänzt (De/En)

Neben der bisher angeführten Auswertung vom Dezember 2026 steht jetzt NuFIT 7.0. Die beiden sind sich beim Winkel θ23 nicht einig (0,546 gegen 0,480) [Q]. Dok. 411 vergleicht außerdem mit der Regel der unteren Quarks aus Dok. 412, Satz E: Auf die Neutrinos übertragen verlangt sie sin²θ23 = 1/2 und δ = ±90° und verträgt sich nicht mit 4/9 oder 5/9 aus Dok. 372 [K]; die Übertragung ist gesetzt. Gleiche Anteile von Myon und Tau an der ersten Neutrinowelle genügen dafür schon; gibt man sie auf, sind 4/9 und 5/9 wieder möglich, mit δ = 260° und 280° [K].

Dok. 412 zeigt dazu, was die Anteile von Myon und Tau verschieden machen kann: nur ein Glied, das die beiden Umlaufrichtungen der Kopien unterscheidet [B]. Die Zeit-Masse-Dualität liefert es nicht [B].

Prüfskript: `2/python/Dok411_Skripte/pruef_411_generationen.py` (45/45), `2/python/Dok412_Skripte/pruef_412_spiegelung.py`.

Register: kein Eintrag.

## 31. Dezember 2026 — Dok. 412, 423, 433: CP-Phase der Quarks und Umlaufsinn der Generationen

### Dok. 412 — Drei Kreise in einer Kette, zwei versetzte Spiegelungen (De/En, 15/14 Seiten)

Sind zwei Verbindungen gleich stark, so bilden die drei Generationen eine Kette aus drei Kreisen mit einer einzigen freien Phase (Satz F) [B]. Quarks und Neutrinos sind zwei Grenzfälle davon, umlaufende und stehende Wellen [K]. Wirken bei den unteren Quarks zwei um eine Kopie versetzte Beiträge [SETZUNG], so folgt aus den Massen, |V_us| und |V_cb| eine CP-Phase von 64,6° ± 0,1°, gemessen 65,7° ± 1,5° [K]. Eine von vier Vorzeichenwahlen träfe auch zufällig in rund 5 % der Fälle so gut. Vertauschungen der Kopien allein geben keinen Cabibbo-Winkel (Satz G) [B]. Die Stärke der beiden Beiträge und ihr Ursprung sind offen [S]. Bei den Neutrinos geht die Konstruktion mit einem Beitrag auf nur einem Platz nicht [X].

Einfacher als stehende Welle: Der starke Austausch ist eine Welle aus +1 und −1 mit einem Knoten [B], und ein Maß, das Masse und Zeit gleich behandelt [SETZUNG], bevorzugt genau diese Form [K]. Ihr schweres Ende gibt den lokalen Beitrag, der Versatz folgt von selbst; die Welle muss dafür kräftig sein, ε ≈ 4 oder mehr [K]. Mit einer schwächeren Welle passen auch die Neutrinos, dann mit sin²θ23 = 1/2 und δ = ±90° [K]. Was die Welle anregt, steht nicht in der vorhandenen Wirkung [X]; sie ist gesetzt.

### Dok. 423 — Das Volumen der drei Generationen (De/En, 10/10 Seiten)

Das orientierte Volumen aus y, φy und φ²y ist die Spur, also das Vorzeichen der Ladung (Satz D) [B][L]; bei den Neutrinos ist es null. Der Kehrwert ist zweimal verdoppeln und eine Generation weiter (Satz E) [B][L], und daraus entstehen auf dem Orbit des Down-Quarks zwei um eine Kopie versetzte Spiegelungen [B].

### Dok. 433 — Was ein neutrales Feld zwischen den Lagen kann (De/En, 13/13 Seiten)

Ein neutrales Feld, das nach jedem Umlauf unverändert zurückkommt, wirkt nur auf jeder Lage für sich (Satz 6) [B]. Es gibt Punkte, an denen nur einer der drei Zustände lebt [K]. Zwei gleich starke Quellen geben die in Dok. 412 nötigen Stärken nicht: höchstens 5,3 statt 7,7 [X].

Prüfskript: `2/python/Dok412_Skripte/pruef_412_kette.py` (17/17), `2/python/Dok423_Skripte/pruef_423_volumen.py` (5/5), `2/python/Dok433_Skripte/pruef_433_neutral.py` (8/8). Lean: `2/lean/Dok339_Pilot/FfgftPilot/Dok423Volumen.lean` (6 Sätze).

Register: kein Eintrag.

## 31. Dezember 2026 — Dok. 428: In welchem Schritt die Schwierigkeit sitzt

### Dok. 428 — Ein Schritt statt neunundneunzig, und ein Ausschluss (De/En, 28/27 Seiten)

Mit Druckwerten aus Gitterrechnungen abgeschätzt, fällt x fast ganz auf dem letzten Schritt der Dreiheit, von 0,54 auf 0,93 fm: von 6,4 auf 0,023. Die ersten 95 Schritte senken es zusammen nur um ein Zehntel [K]. Es ist ein starker Übergang; dass er in einem endlichen Kasten ein Sprung wäre, folgt daraus nicht.

Satz 12: Jeder Farbfluss, der die Dreiheit achtet, ist nach einem Schritt der Dreiheit null [B]. Der Schutz, den er im kleinsten Kasten gibt, hält also nicht bis zu dem entscheidenden Schritt [X]. Das stetige Feld aus Dok. 433 ist davon nicht betroffen. Die Massenlücke bleibt unbewiesen; das Thema ist vorläufig abgeschlossen.

Prüfskript: `2/python/Dok428_Skripte/pruef_428_schritt.py` (12/12).

Register: kein Eintrag.

### Dok. 421 — Die übrigen Wellen, und was der Umfang des Torus nicht zeigt (De/En, 22/21 Seiten)

Alle Wellen des Gluonfelds zusammen heben die flachen Richtungen in der Ein-Schleifen-Näherung um höchstens 11,5 ħc/L an [K]; für die volle Theorie ist das keine Schranke. Bei festgehaltener Kopplung sinkt jede Energie mit 1/L, weil der Kasten die einzige Länge ist [B]; erst die mit der Länge wachsende Kopplung bringt ein eigenes Maß [E]. Der Umfang des Torus ist aus der Masse der Lücke berechnet und bestätigt sie deshalb nicht; seine Nähe zu ħc/Λ gilt außerdem nur in einem Rechenschema [B].

Prüfskript: `2/python/Dok421_Skripte/pruef_421_wellen.py` (6/6).

Register: kein Eintrag.

## 31. Dezember 2026 — Dok. 422: Das Proton am Neutron geprüft

### Dok. 422 — Wo das Bild der drei umlaufenden Wellen versagt (De/En, 18/18 Seiten)

Drei umlaufende Wellen und das Feld geben Masse mal Ladungsradius = 4, wie gemessen. Dasselbe Bild macht das Neutron aber um 0,48 MeV leichter als das Proton, gemessen ist es um 1,29 MeV schwerer [X]. Kehren die Wellen am Rand um, so geht die Quarkmasse unmittelbar ein [B], und das Vorzeichen stimmt (+0,87 MeV); dafür wird das Proton anderthalbmal zu groß [K]. Die Vier ist deshalb kein Beleg für das Bild [S]. Die Kopplung der Spins gibt mit α_s = 3 ξ^(1/4) nur 27 statt 294 MeV zum Δ [K]. In Verhältnissen, in denen die Stärke herausfällt, stimmt die Form der Kopplung auf rund 15 % [K]. Beim strange-Quark passt sie erst mit einer wirksamen Masse von 300 bis 370 MeV [K]; der gemeinsame Raum erklärt nur 3 der 12 % Unterschied zwischen Ξ und Σ [K]. Der Einschluss der Quarks und der Rand sind vorausgesetzt, nicht hergeleitet [SETZUNG].

Prüfskript: `2/python/Dok422_Skripte/pruef_422_neutron.py` (12/12).

Register: kein Eintrag.

## 31. Dezember 2026 — Dok. 421 und 435, Bücher mit Dok. 433 bis 435

### Dok. 421 — Wem die Masse gehört (De/En, 23/21 Seiten)

Die Massenlücke ist keine Masse des Gluons, sondern die Ruheenergie des geschlossenen Musters, dessen Wellen bei E = pc bleiben [B] für das Beispiel zweier Lichtwellen. Was in manchen Rechnungen dynamische Gluonmasse heißt, beschreibt die Ausbreitung des Feldes und hängt vom Rechenverfahren ab [E]; das Dokument braucht sie nicht. Bewiesen ist die Lücke damit nicht.

### Dok. 435 — Wie weit die Spinkraft beim Pion reicht (De/En, 20/19 Seiten)

Aus dem Mittel von Pion und ρ (616 MeV) und der Spinkraft des Protons, umgerechnet mit dem Farbfaktor 4/3, folgt ein Pion bei rund 323 MeV [K], gemessen sind 138 MeV. Den Rest erklärt erst die gebrochene Symmetrie (Satz 11).

Prüfskript: `2/python/Dok435_Skripte/pruef_435_pionmasse.py` (20/20).

### Bücher (De und En)

Neu gebaut sind Teil 1, 3, 5, 7, 8 und 9 der Gesamtserie in allen drei Formaten, mit passenden Umschlägen. Teil 9 umfasst jetzt die Dokumente 396 bis 435. Seitenzahlen: `2/kdp/Gesamtserie/README_KDP.md`.

Register: kein Eintrag.

## 31. Dezember 2026 — Dok. 421: Der Vergleich mit dem Magneten

### Dok. 421 — Gleiches Feldgesetz, anderer leerer Raum (De/En, 23/22 Seiten)

Magnet und starke Kraft haben dasselbe Gesetz für die Feldenergie, Φ²/2A je Länge [E]. Beim Magneten wächst der Querschnitt mit dem Abstand, und die Kraft fällt ab. Kostet auch der Raum, den das Feld einnimmt, Energie [SETZUNG], so stellt sich ein fester Querschnitt ein, und die Kraft bleibt gleich [B]. Warum der leere Raum das Feld zusammendrückt, bleibt offen. Mit der Energiedichte aus der Protonmasse wäre der Strang dicker als das Proton [X].

Prüfskript: `2/python/Dok421_Skripte/pruef_421_wellen.py` (8/8).

Register: kein Eintrag.

## 31. Dezember 2026 — Dok. 422: Warum Baryonen je Quark schwerer sind als Mesonen

### Dok. 422 — Zwei Quarks und drei Quarks (De/En, 19/19 Seiten)

Die Farbkopplung je Quark ist in jedem farblosen Zustand gleich [B]. Ohne Spinkraft sind Baryonen je Quark trotzdem um 54 bis 61 MeV schwerer als Mesonen gleicher Zusammensetzung, und ein strange-Quark macht beide fast gleich viel schwerer, 168 und 175 MeV [K]. Die Größenordnung kommt aus der Bewegung zu dritt: 45 bis 50 MeV bei halber Paarstärke, 76 bis 85 mit Knoten; mit der Anziehung bei kleinem Abstand in der Stärke α_s = 3 ξ^(1/4) sind es 56 und 88 MeV [K]. Eine besondere Verstärkung bei drei Quarks und eine Gluonmasse braucht es dafür nicht. Die Energie selbst liegt um rund 290 MeV je Quark zu hoch, und eine stärkere Kopplung behebt das nicht [X]. Nimmt man die Wirkung des schwankenden Vakuumfelds auf das magnetische Moment der Quarks dazu (Simonov 2001, übernommen [E], nicht aus ξ hergeleitet [S]), so sind es 288 statt 584 MeV, aus den Massen folgen 308 [K]; der Überschuss der Baryonen wird dabei schlechter (72 MeV), der Halbmesser bleibt zu klein [X]. Eine Masse des Gluons braucht die Protonmasse nicht; die Massenlücke bleibt trotzdem offen.

Prüfskript: `2/python/Dok422_Skripte/pruef_422_mesonen.py` (14/14).

Register: kein Eintrag.

## 31. Dezember 2026 — Dok. 421: Warum die Feldlinien nach innen biegen, und ob das Feld Quarks braucht

### Dok. 421 — Zwei Ergänzungen (De/En, 23/23 Seiten)

Anders als beim Magneten biegen die Linien des Farbfelds nach innen, weil der leere Raum es schlecht leitet. Der Grund dafür liegt im Gluonfeld: Sein Spin zählt +12, seine Bewegung −1 [E]. Dass keine Linie entkommt, folgt daraus nicht; es ist der eine Schritt aus Dok. 428.

Neu ist eine Setzung, die neben der bisherigen Sicht steht: Farbfeld gibt es nur in einer Anordnung, zu der Quarks gehören [SETZUNG]. Sie widerspricht den Gitterrechnungen, aber bisher keiner eindeutigen Messung, und sie sagt voraus, dass es kein Teilchen allein aus Gluonfeld gibt. Die übrigen Abschnitte benutzen sie nicht.

Prüfskript: `2/python/Dok421_Skripte/pruef_421_wellen.py` (9/9).

Register: kein Eintrag.

## 31. Dezember 2026 — Dok. 421: Der umgedrehte Magnet, durchgerechnet

### Dok. 421 — Wie weit der Vergleich trägt, und bis wohin E = pc gilt (De/En, 24/23 Seiten)

Ein Supraleiter mit vertauschten Rollen von elektrischem und magnetischem Feld verdrängt das Farbfeld [E]. Zwei Farbpole darin verhalten sich bis 0,1 fm wie gewöhnliche Pole (92 % Magnetkraft), ab etwa 0,3 fm biegen die Linien um, beim Proton sind es noch 12 % [K]. Die Zahl r₀√σ kommt im Grenzfall mit 1,160 heraus wie am Gitter; die Eindringtiefe passt nicht (0,31 statt 0,175 fm) [X].

E = pc gilt für ein einzelnes Gluon nur weit unter 0,3 fm. Der Satz vom selben Tag, die Wellen im geschlossenen Muster blieben bei E = pc, ist im Dokument berichtigt. Als Grund für die Verdrängung scheiden das Zeitfeld allein, das Vertauschen der Farbschritte allein und eine Verdrehung auf dem inneren Torus aus [B], [E].

Prüfskript: `2/python/Dok421_Skripte/pruef_421_magnet.py` (6/6).

Register: kein Eintrag.

## 31. Dezember 2026 — Dok. 421 und 422: Abschluss

### Dok. 421 — Zwei Längen, Kurzfassung und Ergebnis (De/En, 24/24 Seiten)

Die Eindringtiefe des Farbfelds ist nicht die kleinste Länge L₀ = ξ·ℓ_P, sondern eine Reichweite; dazwischen liegen 23 Größenordnungen oder rund 96 Schritte der Dreiheit [K]. Aus L₀ und der Stärke der Kraft dort folgt ihre Größenordnung [E]; dass der leere Raum das Feld verdrängt, folgt daraus nicht [S]. „Einfach erklärt“, Ergebnistabelle und offene Punkte nennen jetzt den umgedrehten Magneten, die Grenze von E = pc und die Setzung zum Gluonfeld ohne Quarks.

Prüfskript: `2/python/Dok421_Skripte/pruef_421_wellen.py` (10/10).

### Dok. 422 — Ergebnis und offene Punkte (De/En, 19/19 Seiten)

Ergebnistabelle und offene Punkte enthalten jetzt den Vergleich von Baryonen und Mesonen je Quark und den Satz, dass das Proton keine Gluonmasse braucht.

Register: kein Eintrag.

## 31. Dezember 2026 — Bücher, Teil 9 mit dem Abendstand

### Teil 9 der Gesamtserie (De und En)

Neu gebaut in allen drei Formaten mit den Ergänzungen in Dok. 421 und 422, dazu die vier Druckumschläge. Seiten De/En: eBook 529/518, Paperback 536/525, Hardcover 549/530. Das deutsche Hardcover ist damit voll.

Register: kein Eintrag.

## 31. Dezember 2026 — v1.5.6 Release

Release Notes: [RELEASE_NOTES_v1_5_6_De.md](RELEASE_NOTES_v1_5_6_De.md). Umfasst Dok. 431 bis 435, die Ergänzungen in Dok. 412, 421, 422, 424 und 427 bis 429, die Lean-Beweise seit dem 28. Dezember und die Gesamtserie bis Dok. 435.

Register: kein Eintrag.

## 1. Januar 2027 — Dok. 436: Was daran schon bekannt war

### Dok. 436 — Die Vorläufer der Rechnungen in Dok. 339, 431 und 432 (De/En, 9/9 Seiten)

Geschichtliche Einordnung: endliche Körper (Gauß, Galois, Moore), Takt (Galois, Frobenius), Rundenzahl (Gauß), Grundgleichung (Artin und Schreier 1927), Plätze und Lücke (Hasse), D₄ (Korkine und Zolotareff), Schalen (Jacobi), Zählen und Schwingen (Langlands 1967) [E]. Dazu endliche Körper in der Quantenphysik seit 2004 [Q]. Die Zahlen 8, 23, 36 und 75 folgen aus den drei Ziffern und zählen nicht als Bestätigung.

Gerechnet: geschlossene Zeta-Funktion des Gitters D₄, 24·2^(−s)·(1−2^(1−s))·ζ(s)·ζ(s−1) [B], die in Dok. 316 fehlt; die Gleichung z³−z=1 und ihre Welle; die Welle zum Ring aus Dok. 431 auf demselben Gitter ℤ+λℤ [E], beide an 77 Primzahlen nachgezählt. Ein Abschnitt benennt den Einfluss der KI auf den Weg. Ältere Dokumente sind nicht geändert, die Bände der Gesamtserie enthalten Dok. 436 noch nicht.

Prüfskript: `2/python/Dok436_Skripte/pruef_436_vorlaeufer.py` (16/16).

Register: kein Eintrag.

## 1. Januar 2027 — Dok. 432: Was in Lean wirklich bewiesen ist

### Dok. 432 — Lean-Angabe berichtigt (De/En, 25/25 Seiten)

Die Angabe „alle Sätze außer Satz 4“ ging zu weit. Eine Rückübersetzung der 34 Lean-Aussagen, ohne Kenntnis des Dokuments, und der Vergleich mit dem Text haben gezeigt, dass bei den Sätzen 1 (b), 7 (b), 9 (a) und 10 (b) je ein Stück fehlte; widersprochen hat kein Lean-Satz. Zwei Lücken sind jetzt bewiesen [L]: dass die Welle r = 0 von K zu jeder Kopie die passende Änderung von k mitbringt (Satz 7 b), und dass für E nichts folgt, wenn der Tausch die Phasen umkehrt (Satz 10 b). Vier Stücke sind nicht in Lean bewiesen und im Dokument benannt: Satz 1 (b) und 6 (a) je eine bekannte Tatsache [E], Satz 4 die Erhaltung, Satz 9 (a) der Schluss auf ein weiteres Kraftteilchen. Die Sätze selbst sind nicht geändert.

Lean: `2/lean/Dok339_Pilot/FfgftPilot/Dok432Schritte.lean`, sieben Sätze mehr. Neu ist `2/lean/pruefung/Axiome.lean`: Alle 1569 Sätze des Pilotpakets stützen sich nur auf die drei Standardaxiome. In die GitHub-Action ist diese Prüfung noch nicht eingebaut.

Register: kein Eintrag.

## 1. Januar 2027 — Alle [L]-Stellen mit Lean verglichen

### Lean-Vermerke in 27 Dokumenten berichtigt, sechs Beweise erweitert (De/En)

Alle 1446 Lean-Sätze zu den Dokumenten außer 431 und 432 sind ohne Kenntnis der Dokumente in Klartext zurückübersetzt und mit den deutschen Texten verglichen worden. Von 692 Stellen mit [L] deckten sich 643 mit Lean. An 10 Stellen sagte der Text mehr, als bewiesen war, an 39 war er ungenau; eine falsche Aussage war nicht darunter.

Neu bewiesen [L]: Cauchy–Schwarz mit Gleichheitsfall für jedes n (Dok. 372); Dämpfung vertauscht mit jeder Drehung und ist für jedes d zwischen 0 und 1 zulässig (Dok. 147, 190, 401); Zahl der Bahnen von Z_N für jedes N, Q = 2/3 nur bei N = 3 und 6, und a² = 2·N(b) ohne Lösung für alle ganzen Zahlen (Dok. 402); zwei Vakua und ein Rest geben x streng über ln 2 (Dok. 428); die Form des Zusatzes in Satz 4 und Satz 13 (b) für alle Ebenen (Dok. 434). In Dok. 428 und 434 war deshalb am Text nichts zu ändern.

Im Text berichtigt: Dok. 147, 189, 190, 321, 325, 330, 333, 345, 347, 349, 355, 356, 357, 363, 372, 400, 401, 402, 406, 408, 411, 413, 414, 415, 417, 418, 419. Dass die Händigkeit beim Ausrollen erhalten bleibt, ist jetzt überall [B]; [L] gilt für die Wirkung auf dem Träger. In Dok. 414 steht die Schallgeschwindigkeit genau, c_s² = ε/(2+3ε) ≈ ε/2.

Berichtigt in Lean: Das Friedmann-Integral (Dok. 408) verlangte die Bewegungsgleichung für alle Zeiten, was bei Anziehung nie erfüllt ist. Der Satz in `Ausrollen.lean` gilt jetzt auf einem Zeitabschnitt, und der Lauf auf GitHub hat ihn bestätigt [L].

Lean: neu `2/lean/Dok339_Pilot/FfgftPilot/Allgemein.lean`, erweitert `Koide.lean`, `Dok428.lean`, `Dok434Leer.lean`, `Dok434Produkte.lean`, `2/lean/FfgftMathlib/FfgftMathlib/Ausrollen.lean`. Pilotpaket: 49 Module, 1590 Sätze, nur die drei Standardaxiome.

Register: kein Eintrag.

## 1. Januar 2027 — Dok. 421: Woher die Elf kommt

### Dok. 421 — Zerlegung 11 = 12 − 1 begründet (De/En)

Die Zerlegung stand schon in Dok. 421, jetzt steht dort auch, woher sie kommt. In einem gleichmäßigen Farbfeld gibt die Summe über die Stufen einer kleinen Welle 12σ² − 1: −1 von der Bewegung, 12 vom Spin der Gluonen [B][L]. Eingegangen sind C_A = 3 aus den 120° [B][L], der Spin 1 aus der Setzung, dass jeder Ort seine Farbe für sich drehen darf [SETZUNG], das Nichtvertauschen der Farbschritte in der Welle selbst, das die zweite Hälfte des magnetischen Moments gibt [B], und die vier Richtungen. Der Spin ist nicht von Hand eingesetzt: Die Gitterwirkung gibt ihn von selbst, und die Summe trifft die Formel auf besser als 1 %. Die Zahl 1/12 ist dieselbe wie in 2/9 aus Dok. 429; ein Zusammenhang der beiden Größen folgt daraus nicht. Die Elf ist seit 1973 bekannt und keine Vorhersage.

Prüfskript: `2/python/Dok421_Skripte/pruef_421_elf.py` (18/18).

Lean: `2/lean/Dok339_Pilot/FfgftPilot/Dok421Winkel.lean`, fünf Sätze mehr. Pilotpaket: 49 Module, 1595 Sätze.

Register: kein Eintrag.

## 2. Januar 2027 — Dok. 429: Warum gerade 2/9

### Dok. 429 — Die drei Stränge als Phasen von 120° (De/En)

Drei reihum verbundene Stränge lassen sich so mischen, dass jede Mischung nur noch eine feste Phase bekommt, −1/3, 0 oder +1/3 Umlauf. Die Summe der Quadrate ist (1/3)² + 0 + (1/3)² = 2/9 [B][L]. Das 2/9 aus Satz 3 kommt damit unmittelbar aus den 120°, ohne Differenz von Grundenergien. Für jede Zahl n von Strängen ist es (n² − 1)/(12n), und n² − 1 ist die Zahl der Schritte ohne die Eins; daher steht dieselbe 8/3 auch in C_F = 4/3 [B][L]. Auf einem Dreiecksgitter passender Größe stimmen alle Stufen überein [Q], nachgezählt bis zur Energie 20 [B], in Lean bis 10 [L]. Das Gitter steckt in D₄, seine Größe ist angenommen [S].

Verworfen [X]: die Lesart 2/9 = (1/2)² − (1/6)² als Spin ½ und die Verbindung zum Gluonspin in Dok. 421. Bei zwei Strängen versagt sie.

Offen bleibt, warum die Energie 2/9 als Winkel im Bogenmaß in der Massenformel der Leptonen steht.

Prüfskript: `2/python/Dok429_Skripte/pruef_429_straenge.py` (14/14).

Lean: `2/lean/Dok339_Pilot/FfgftPilot/Dok429.lean`, zwölf Sätze mehr. Pilotpaket: 49 Module, 1607 Sätze. (mit den folgenden Abschnitten)

Register: kein Eintrag.

### Dok. 429 — Die Massenformel als drei gekoppelte Kreise (De/En)

Die Massenformel der Leptonen ist dieselbe Rechnung wie bei drei reihum gekoppelten Schwingkreisen. Nur die Phase des ganzen Rundgangs zählt, 3θ = 2/3 [B][L]. Gewöhnliche Kopplung macht Elektron und Myon gleich schwer, nötig ist eine gerichtete [B][L]; eine Laufzeit auf gewöhnlichen Leitungen hilft nicht [B]. Energieunterschiede zwischen den Generationen heben sich auf, der Zuschlag muss bei jedem Schritt gleich dazukommen [B][L]. Als Bild: Der Pfeil der Massenwurzeln dreht sich um 2/9 im Bogenmaß um die Raumdiagonale, die Achse von τ [B].

Das Minus beim Schritt zurück ist keine eigene Annahme: Er ist die Umkehrung des Schritts vorwärts, und nur so sind die Massenwurzeln reell [B]. Verworfen [X] als Herkunft des Winkels: Impuls der Saite (1/9), Drehimpuls um die Raumdiagonale (1/6) und die Schraube mit 120° je Umlauf (1/3); sie geben m_μ/m_e = 7, 26 und 113 statt 207. Ebenso verworfen ist ein rotierender Ring (Sagnac-Effekt): Er gibt eine gerichtete Kopplung, aber mit 1/9, 2/9 oder 1/3 ħ nicht den Winkel. Die Regel aus Dok. 402 für √2 (gleiches Gewicht je reellem Sektor) wird gestützt, weil beide Vertauschungen als ein Schritt zählen [S]; aus T̃·m = 1 folgt √2 nicht. Der Vergleich mit dem Ikosaeder (Dok. 367) steht jetzt dabei: 2/9 und 5/9 sind dort und bei den Strängen nicht dieselbe Größe [X]. Offen bleibt, warum die Hauptschwingung nicht mitzählt. Der Zuschlag 2/9 ist für alle drei Generationen gleich, weil die Verschiebung um p die Unterschiede der Stränge nicht ändert [B]; die Werte 5/9 sind Anregungen und keine Generationen.

Prüfskript: `2/python/Dok429_Skripte/pruef_429_kopplung.py` (30/30, mit dem folgenden Abschnitt).

Register: kein Eintrag.

### Dok. 429 — Dasselbe Drittel bei Strängen und Gluonen (De/En)

Der Zuschlag 2/9 der drei Stränge und die Farbstärke C_A = 3 kommen aus demselben Quadrat des Phasenunterschieds bei einem Drittel Umlauf. Das Gluon zählt es einmal, der Strang über alle Umläufe mit 1/u². Für jede Zahl n gilt ΔE/(hc/L) = C_A/12·(1 − 1/n²) = (n² − 1)/(12n) = C_F/6 [B], die Umformungen auch [L]. Ob die Natur beides verbindet, bleibt offen [S].

Dazu kommen: Der Platz schließt sich nach drei Schritten, die Phase nicht, und das ist nach Dok. 408 zulässig [B]; der Winkel 2/3 und der Defekt 1/75 sind verschiedene Nichtschließungen. 2/9 zählt im Maß T̃·m = 1, nicht in Umläufen [SETZUNG]. Der Winkel verlangt eine Händigkeit, denn die Spiegelung des Raums macht aus A den Partner B [B][L]. Beim Gluonfeld kann 2/9 kein Winkel sein [B].

Register: kein Eintrag.

### Dok. 429 — Probe an Gluonensträngen auf dem Gitter (De/En)

Der Zuschlag aus Satz 3 ist gegen veröffentlichte Gitterrechnungen geschlossener Gluonenstränge geprüft (Athenodorou, Bringoltz, Teper; zwei und drei Raumdimensionen) [Q]. Das Gitter nähert sich ihm mit wachsender Länge; die Abweichung bei kurzen Strängen erklärt weitgehend die volle Saitenformel, ohne angepasste Zahl [K]. Das bestätigt die bekannte Saitentheorie, nicht die FFGFT im Besonderen. Zwei Gruppen von Strängen zu verbinden kostet bei gleicher Länge immer Energie [B][L]; der Zuschlag allein erklärt deshalb keine Bindung, auch nicht das Deuteron [X].

Prüfskript: `2/python/Dok429_Skripte/pruef_429_gitter.py` (11/11, mit dem späteren Abschnitt).

Register: kein Eintrag.

### Dok. 353 und 402 — Koide-Amplitude: zwei Schritte statt des Kehrwerts (De/En)

Dok. 353 ließ offen, ob das Kopplungsgewicht 1/√2 aus Dok. 348 selbst oder als Kehrwert in die Amplitude d/c eingeht. Keines von beiden: Der Kosinus besteht aus einem Schritt vorwärts und einem rückwärts, und mit 1/√2 je Schritt ist d/c = √2 [B][L]. Die Übertragung dieses Gewichts auf die Leptonen untereinander bleibt offen [S]; der Umweg über die Neutrinos gibt zwei gleiche Eigenwerte [X].

Dok. 402 enthält dazu: Bleiben und Wechseln sind beide auf eins normiert, ihre gleiche Stärke bleibt gesetzt [SETZUNG]. Ist das Produkt der beiden Gewichte fest, so liegt die Ruhelage ohne weitere Annahme beim gleichen Gewicht [B][L]. Das Elektron ist leicht, weil sich seine Wellen fast auslöschen. Die 15° sind kein eigener Ausgangszustand [X].

Prüfskript: `2/python/Dok353_Skripte/pruef_353c_zwei_schritte.py` (12/12, mit dem folgenden Abschnitt). Lean: `2/lean/Dok339_Pilot/FfgftPilot/Koide.lean`, zwei Sätze mehr. Pilotpaket: 49 Module, 1609 Sätze.

Register: R217.

### Dok. 402 — Mögliche dynamische Begründung der Gleichverteilung (De/En)

Der Tausch von Masse und Zeit allein erzwingt das gleiche Gewicht nicht; Gegenbeispiel sind die Wurzeln (2, 1, 1/2) [B], und die Leptonen gehen beim Tausch nicht in sich über [X]. Wächst ein Anteil mit der Größe eines Kreises wie R^n und fällt der andere wie 1/R, so ist das Verhältnis in der Ruhelage n [B]. Gemessen ist 1, der Wert eines Strangs [K]. Das Gleichgewicht steht in Dok. 312, der Tausch von Takt und Weg in Dok. 410; die Zuordnung zu Bleiben und Wechseln ist neu und nicht begründet [S]. Zwei direkte Wege zu ihr sind geprüft und tragen nicht.

Register: kein Eintrag.

### Dok. 429 — Eine Ebene, zwei Ebenen; neue Gitterdaten (De/En)

Im betrachteten Saitenmodell trägt jede um ein Drittel gedrehte Ebene 2/9 bei. Die Leptonen haben eine, die Farbdrehung A hat zwei, daher 2/9 und 4/9 [B]. Neuer Satz 4: Drei Stränge mit zwei Querrichtungen sind in anderen Koordinaten dieselbe Drehung wie A mit zwei festen Richtungen, für alle Umläufe und bei freien Wellen für alle Stufen [B][L]. Dass die Farbe aus solchen Strängen besteht, folgt daraus nicht [S].

Die Probe am Gitter benutzt jetzt für drei Raumdimensionen die neuere Arbeit von Athenodorou, Dubovsky, Luo und Teper, mit drei verbundenen Strängen [Q]. Strangzahl und Farbzahl sind getrennt: Im Rahmen der Genauigkeit hängt der Zuschlag nicht merklich von der Farbzahl ab, und die Zahl der Querrichtungen kommt als 2,05 ± 0,05 heraus [K]. C_F/6 ist eine richtige Gleichung, aber kein Gesetz für Gluonenstränge.

Prüfskript: `2/python/Dok429_Skripte/pruef_429_gitter.py` (11/11). Lean: `Dok429.lean`, ein Satz mehr. Pilotpaket: 49 Module, 1610 Sätze.

Register: kein Eintrag.

### Dok. 429 — Ein eigenes 2/9 der Farbe; vom Verhältnis zum Winkel; Arbeiten anderer (De/En)

Unter A bleibt von den 28 Moden aus Dok. 407 die su(3) der Farbe auf Stufe 3 übrig. Das Gewicht eines Farbtripletts ist damit 2/9 je Laufrichtung, und die um A verdrehten Schwingungen haben genau die zugehörigen Zustandszahlen [B]. Vorausgesetzt ist die Torusgröße, bei der alle 28 Moden auftreten [SETZUNG]. Für die Leptonen folgt daraus nichts.

Ein Verhältnis 2/9 wird auf den geprüften Wegen nur als reine Laufzeit zum passenden Winkel; Arcustangens, Allpass, Mischungswinkel und ganze Periode scheiden aus [K][X]. Ist 2/9 genau, so kann keine endliche Kopplungsmatrix aus Brüchen und Wurzeln die Drehung genau erzeugen (Dok. 282, 367) [E][B]. Warum ein Schritt die Zeit T̃ dauert, bleibt offen.

Auch ein schwingender Halbmesser zeichnet T̃ nicht aus, und ausgerollt ist jede Ganghöhe des Schritts möglich; die Geometrie lässt ein Bogenmaß zu, wählt es aber nicht aus [B][X].

Genannt sind jetzt Brannen (2006) für die Form der Massenformel, auch in Dok. 292 und 367, und Ndiaye (2026) für die Verbindung von 2/9 mit C_F/6.

Prüfskript: `2/python/Dok429_Skripte/pruef_429_gewicht.py` (15/15).

Register: kein Eintrag.

### Dok. 429 — Händigkeit und Zeitrichtung; was den Wert nicht festlegt (De/En)

Achten die Massen das Weiterrücken der Kopien, so verlangen drei verschiedene Massen, dass die Spiegelung des Raums und die Umkehr der Zeit je für sich gebrochen sind; beide zusammen dürfen gelten [B]. Die Händigkeit von A und die Zeitrichtung geben zusammen eine Richtung, die Raumdiagonale [B]. Ob die Feldgleichung ein solches gerichtetes Glied enthält, ist offen [S]; ein freies Feld gibt damit höchstens 3,6° statt 12,7° [K][X].

Die Wirkung aus Dok. 410, die Rekursion, eine Randbedingung und der Tausch von Masse und Zeit legen den Wert 2/9 nicht fest [B][X]. Die Setzung, dass ein Schritt mit T̃·m = 1 gemessen wird, bleibt.

Prüfskript: `2/python/Dok437_Skripte/pruef_437_symmetrie.py` (früher bei Dok. 429) (19/19).

Register: kein Eintrag.

### Dok. 429 — Dirac-Gleichung; Masse und Massenwurzel (De/En)

Der gerichtete Teil der Dirac-Gleichung ist eingerollt am Ort p genau null; ausgerollt bleibt er klein und steht nicht im Massenglied [B]. Das Higgs-Feld erzeugt Massen, die Massenformel gibt ihre Wurzeln: Für die Massen selbst lauten die Zielzahlen 0,9167 und 3,02° statt 0,7071 und 12,73° [B][K]. Ein überall gleiches Higgs-Feld koppelt die Kopien nicht [B], überlappende Kopien erreichen beide Zahlen nicht zugleich [K][X]. Die Aussage zu den höchstens 3,6° ist als Suche und nicht als Beweis gekennzeichnet.

Prüfskript: `2/python/Dok437_Skripte/pruef_437_masse.py` (früher bei Dok. 429) (10/10).

Register: kein Eintrag.

### Dok. 429 — Was die Massenwurzel bedeuten könnte (De/En)

Zwei Bedeutungen sind geprüft. Zwei Schritte über einen schweren Zwischenzustand geben K² [B], das Zeitfeld kann dabei aber nicht vermitteln, wenn es überall gleich ist (Dok. 434, Satz 10) [B]. Mit √2 und 2/9 genau verlangt m_μ/m_e 10,7 TeV, und m_τ läge 2,7 Standardabweichungen zu tief [K]. Als Amplitude am Ort des Higgs-Felds entsteht K†K nur, wenn das Higgs-Feld nicht überall gleich ist [B]. Auch verschiedene Wellenformen links und rechts geben mit dem Feld aus Dok. 433 drei gleiche Massen [B]. Keine der beiden gibt 1/√2 oder 2/9. Genannt sind Koide (2005), Haba und Koide (2008), Sumino (2009) und Koide und Nishiura (2014).

Als zentrale offene Frage ist festgehalten: Das Feld aus Dok. 433 gibt drei gleichwertige Lagen und mit überall gleichem Higgs-Feld auch drei gleiche Massen. Es gibt zwei Auswege, einen Übergang zwischen den Lagen oder ein Vakuum, das sie verschieden behandelt. Im zweiten Fall ergibt schon ein gewöhnliches, über den Torus veränderliches Feld die Form der Massenwurzeln (Dok. 434, Satz 4) [B]; Stärke und Phase bleiben frei [S]. √2 heißt dann gleiche mittlere Leistung von Gleichanteil und Welle [B]. Die Wellen aus Dok. 433 geben dieses Profil nicht von selbst [B][X]. Der Tausch von Masse und Zeit legt die Phase nicht auf 2/9, und aus einer Energie mit endlich vielen Gliedern aus Brüchen und Wurzeln kann genau 2/9 nicht kommen [B]. Summe und Quadratsumme der drei Werte hängen vom Winkel nicht ab; Energien bis zur fünften Potenz haben ihre Ruhelage bei 0° oder 60° [B]. Neuer Satz 5: Ohne Vorzeichenwechsel der dritten Ableitung hat keine Summe gleicher örtlicher Energien ein Minimum dazwischen [B]; ob 2/9 eine Ruhelage ist und ob sie stabil ist, zeigt sich an drei Arbeitspunkten [B]. Bei festem Mittelwert kann eine Energie mit Potenzen nur bis zur fünften Stärke und Winkel nicht zusammen festhalten (Folgesatz) [B]. Sind auch Stärke und Mittelwert frei, so liegt eine Energie aus gleichen örtlichen Beiträgen mit drei gleichen Werten am tiefsten [B]; drei verschiedene Massen brauchen also etwas, das die Lagen verbindet [S]; auch von den geprüften Formen aus dem Korpus hat keine eine bei 2/9 [K][X].

Die Suche nach dem Winkel ist damit vorerst abgeschlossen; 1/√2 und die Ablesung von 2/9 als Winkel bleiben gesetzt.

Prüfskript: `2/python/Dok437_Skripte/pruef_437_wurzel.py` (früher bei Dok. 429) (28/28).

Register: kein Eintrag.

### Dok. 116, 028 — Literaturangaben berichtigt (De/En)

Brannens Arbeiten sind Manuskripte ohne arXiv-Nummer; die angegebenen Nummern gehörten nicht dazu. „The strange formula of Dr. Koide“ ist von Rivero und Gsponer (Dok. 028).

Register: kein Eintrag.


## 2. Januar 2027 — Dok. 437: Drei Massen aus einem Feld

### Dok. 437 — Was 2/9 als Winkel verlangt (De/En, 20 Seiten)

Die Zahl 2/9 entsteht in Dok. 429 ohne Anpassung als Schwingungsenergie dreier Stränge [B]. In der Massenformel der Leptonen steht sie als Winkel. Dafür braucht es die Setzung, dass ein Schritt zur nächsten Generation die Zeit T̃ dauert [SETZUNG]. Dok. 437 übernimmt aus Dok. 429 alles, was über andere Wege zum Winkel, über Händigkeit und Zeitrichtung, über Masse und Massenwurzel und über die Energie geprüft ist; kein anderer Weg trifft [K][X].

Neu ist Satz 2: Mit gewöhnlichen Potenzen kann erst eine Energie ab der sechsten √2 und 2/9 gemeinsam festhalten. Mit dem Quadrat des Polynoms der drei Werte sind die Leptonen bei festem Mittelwert sogar der einzige tiefste Zustand [B], aber beide Zahlen stecken darin schon [K]. Energien, die den Tausch von Masse und Zeit achten, brauchen bei freiem Bezugswert nur das Quadrat; der Bezugswert 33,9 MeV und die zweite Zahl sind zurückgerechnet, und ein Zustand mit zwei gleichen kleinen Massen liegt 25-mal tiefer [K][X]. Im Korpus steht eine solche Energie nicht.

Das Dokument ist in der neuen Lesefassung geschrieben: eine Frage je Abschnitt, Formeln in eigener Zeile, danach „Was heißt das?“, Status am Ende, Beweise gesammelt in Abschnitt 7.

Die Suche nach weiteren Energieformen endet hier. Offen bleibt die Übersetzung von der Energie 2/9 zum Winkel 2/9 im Bogenmaß [S].

Prüfskripte: `2/python/Dok437_Skripte/` mit `pruef_437_symmetrie.py` (19/19), `pruef_437_masse.py` (10/10), `pruef_437_wurzel.py` (28/28) und `pruef_437_energie.py` (24/24).

Register: kein Eintrag.


### Dok. 429 — Aufgeteilt und in Lesefassung (De/En, 31 und 30 Seiten)

Die nach Dok. 437 übernommenen Abschnitte sind durch eine kurze Zusammenfassung mit Verweis ersetzt. Zu Farbe und Strängen ist am Inhalt nichts geändert. Der Text steht jetzt in der Lesefassung wie Dok. 437: eine Frage je Abschnitt, Formeln in eigener Zeile, „Was heißt das?“, Status am Ende, Beweise gesammelt in Abschnitt 13. Der frühere Satz 5 heißt jetzt Satz 1 in Dok. 437.

Register: kein Eintrag.


## 2. Januar 2027 — Dok. 438: Die Verschachtelung physikalischer Systeme

### Dok. 438 — Eigenstrukturen, Resonanzen und Übergänge in der FFGFT (De/En, 47 und 46 Seiten)

Verbindungsdokument zu Dok. 182, 242, 319, 366, 395, 410, 411 und 427–437, gegliedert nach Entstehung, Kopplung und Umwandlung. Am Anfang steht, was die FFGFT setzt, was daraus folgt und was übernommen ist. Geprüft wird die Vermutung, dass Größe, Symmetrie und Resonanz die Natur ordnen [S].

**Voraussetzungen.** Ändert man je eine Annahme aus Dok. 431, so entsteht etwas anderes: keine folgt aus den übrigen [B][K]. D₄ wird für 7500 nicht gebraucht [B]. Ein Maß zählt, wie viele gleich einfache Formeln einen Messwert ebenso gut träfen [K]: Am stärksten ist die Leptonformel (√2, 2/9), von 8281 Paaren trifft nur dieses. α und das Verhältnis der Kräfte sind nur dann auffällig, wenn 74/75 als fertiger Baustein zählt. Die Leiterformeln und α_s zählen nicht als Beleg.

**Entstehung.** Bei zwei gebundenen Ladungen addieren sich die Einzellängen und die Einzelzeiten: a = (R₁+R₂)/α und T̃_B = 2(T̃₁+T̃₂)/α² [B], die Rechnung dahinter ist bekannt [E]. Satz 1 kommt ohne Kopplung aus: T̃_B·(T̃₁+T̃₂) = 2(a/c)² gilt für die elektrische Kraft, die Kernkraft (Deuteron) und zwei Heliumatome [B]; auf Kreisbahnen kommt der Drehimpuls dazu [E]. Satz 2: Bei mehr als zwei Ladungen ist das Ganze mindestens so langsam wie die Summe der Beiträge [B], bei zwei Elektronen und einem Positron um 7,4 % langsamer [K]. Im Wasserstoffmolekül gehen die Kernzeiten als Summe unter einer Wurzel ein; mit zwei an H₂ und T₂ angepassten Zahlen folgen HD, HT, D₂ und DT auf besser als 2·10⁻⁷ Hartree [Q][K]. Beim Proton versagt die Regel, passend zu Dok. 319. Daraus folgt ein Vorschlag, lose, steife und geschlossene Systeme zu unterscheiden [S].

**Resonanz.** Sie gilt beim Austausch zwischen gleich schweren Zuständen und beim Entstehen kurzlebiger Teilchen [E][Q]. Satz 3: Drei gleich schwere Kopien mischen immer zu gleichen Teilen, ganz übergeben sie aber nur bei passender Phase; ohne Phase bleibt mindestens ein Neuntel zurück [B].

**Zerfall.** Die Zerfälle ordnet Resonanz nicht [X]. Satz 4: Die Rate geht mit der fünften Potenz der übrig bleibenden Energie [B]; Myon und Tau haben dabei auf 0,2 bis 0,4 % dieselbe Stärke [Q][K]. In Zeiten: τ_μ/T̃_μ = 384π³(T̃_μ/T̃_v)⁴. Mit v/E_P = ξ⁴/(5π) weicht die Lebensdauer um −0,9 % ab; das ist derselbe Vergleich wie −0,23 % bei v, keine zweite Bestätigung [K].

**Gegenproben.** Summen und ganzzahlige Verhältnisse unter 25 Massen sind nicht häufiger als bei Zufall [K]; als Ordnung der Massen durch einfache Resonanz [X]. Satz 5: Für die Bindung addieren sich die Zeiten, für das Ganze ihre Kehrwerte [B].

**Feld.** Satz 6: Auf jeder Schale des D₄-Torus kommen die drei Wellen gleich oft vor; ein einfaches Feld macht die Generationen gleich schwer [B]. Satz 7: Ein lineares Feld bindet zwei Anregungen nicht [B]. Satz 8: Ist die Wirkung von der Größe unabhängig, so ist keine Größe ausgezeichnet [B]. Satz 9: Nur bei einer Kraft mit 1/r fallen die Massen aus der Regel der Bindung heraus [B]. Für das Deuteron müsste die Stärke der Kernkraft auf besser als ein Prozent bekannt sein [K].

**Nichtschließung.** Satz 10: Mit laufendem ξ hat die Summe der Versätze den Nenner 75^(2^(N−1)) und wird nie ganz [B].

**Drei Kopien.** Satz 11: Mit der Phase 2/9 geben die Leptonen ihre Schwingung nie ganz weiter, aber beliebig nahe daran [B]. Satz 12: g = 1/√2, Q = 2/3 und gleich viel Selbstanteil wie Kopplung sind dieselbe Aussage [B]; bei Quarks und Neutrinos gilt das nicht [X]. Satz 13: Ein Glied dritter Potenz, das die Reihenfolge der Kopien spürt, macht drei verschiedene Massen zum tiefsten Zustand; der Winkel ist ein Drittel seiner Phase δ [B]. Gebraucht wird δ = 2/3, hergeleitet ist das nicht [S]. Ein einzelner Rundweg mit einer Phase aus einem einfachen Bruch von π scheidet aus [X].

**Gesamtbewertung.** Verschachtelung ist durchgängig als Art, wie aus Teilen ein Ganzes wird [B][E], nicht als fester Schritt, als ein Gesetz für Masse und Größe oder als Leiter von Resonanzen [X]. Die Werte der Neutrinos liegen 2,3 und 2,7 Standardfehler neben der Messung [K].

**Offene Fragen, vier Runden.** Satz 14: Die drei Lagen aus Dok. 433 sind unter einer Spiegelung gleich, sie haben keinen Umlaufsinn [B]; der Weg aus Satz 13 scheidet damit dort aus [X]. Satz 15: Ein einzelnes gewöhnliches Feld bleibt auf dem Torus nur stabil, wenn es überall gleich ist [B]. Satz 16: Ein Umlaufsinn braucht mindestens den dritten Grad [B]. Sätze 17 und 18: Dualität, Dreiheit und gleichwertige Kopien legen weder 1/√2 noch 2/9 fest [B]. Satz 19: Stoßen sich die Massenwurzeln logarithmisch ab, so ist Q = 2/N genau, bei drei Kopien 2/3, aber das Elektron bleibt masselos [B]. Satz 20: Mit der gemessenen Masse des Elektrons wäre auf diesem Weg höchstens Q = 0,64 möglich [B]; als Erklärung scheidet er aus [X]. Satz 21: Wirkt das Zeitfeld auf die Massen, so folgt die Anziehung −G·m₁·m₂/r; Feldenergie und G sind Eingabe [B][SETZUNG]. Eine Zuordnung der Rekursionsschritte zu Stufen der Natur sagt ohne Regel für n nichts [B].

Die Rechnungen zu Bindung und Zerfall benutzen bekannte Physik und sind keine neue Vorhersage. Offen bleiben die Kopplungen aller Stufen aus ξ, der Vorgang hinter v und die kleine Kopplung aus Dok. 242 [S].

Prüfskripte: `2/python/Dok438_Skripte/pruef_438_verschachtelung.py` (25/25), `2/python/Dok438_Skripte/pruef_438_umwandlung.py` (30/30), `2/python/Dok438_Skripte/pruef_438_voraussetzungen.py` (17/17), `2/python/Dok438_Skripte/pruef_438_ebenen.py` (30/30), `2/python/Dok438_Skripte/pruef_438_offen.py` (21/21).

Register: kein Eintrag.
