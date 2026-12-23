# Mathematischer Prüfbericht

## Quellenstand

GitHub-HEAD und lokaler HEAD waren am 11. Dezember 2026 identisch (`a786cebf91a8ef73a91fffeacfb25a4301da3ab0`). Der letzte Commit datiert vom 9. Dezember. Der maschinenlesbare Korpusindex enthält jeden aus dem Commit erfassten Pfad samt Blob-ID, Zeilenzahl und thematischen Treffern.

| Quellgruppe | Dateien |
|---|---:|
| Deutsche oder sprachlich unmarkierte LaTeX-Quellen einschließlich Wrappern | 1127 |
| Python | 649 |
| Lean-4-Quellen und Toolchain-Angabe | 16 |
| Übrige Register und Chroniken | 26 |

Die Quelleninventur umfasst auch historische Fassungen und Kopien. Die Treffer dienen als Suchindex. Die Gleichungsprüfung konzentriert sich auf die unten aufgeführte Ableitungskette. Fachfremde Kapitel und Hilfsskripte wurden inventarisiert und durchsucht, aber nicht einzeln mathematisch auditiert.

## Maßgebliche Querverweise

| Gegenstand | Quellen und Korrekturen | Behandlung |
|---|---|---|
| Ausgangsrelation und Träger | Dok. 003, 159, 180, 181, 189, 365, 399, A015/A020/A030/A060, R147, R170, R173 | Reziprozität, Phase pro Radiant, Radius und Periode sowie Basisskalen getrennt |
| Spektrum und effektive Massen | A070/A075/A100/A110, Dok. 193, 320, 322, 327, 333, 334, 338–349, 367, 402, R163–R172 | Fourierkinematik, Operatordomäne, Ladungs- und Sektorbildung, Energiezuordnung |
| Projektionen | A090, Dok. 270, 330, 332, 333, 363, 399 | Pullback, Kontinuumslimes, Mittelung und unitärer Basiswechsel |
| QM und Quantenrechnung | Dok. 020, 023, 034, 147, 173–175, 230–232, 367, 395, 397, 398, 401, A160/A165, R142/R157/R159 | KG-Limes, Polarform, Norm, CHSH-Referenz und Quellenhypothese |
| Zeitfeld und Gravitation | Dok. 012, 020, 067, 078, 127, 163, 312, 383, 387, 389, 392, 398, A140/A142/A145/A263/A265/A266 | Variation, Einheiten, Quellenkonsistenz, Uhrenrate, ART und gravitative Stärke |
| Fraktale Korrektur | Dok. 133, 204, 275, 300, 311, 315, 333, 381, 394, A040, R139/R156/R158/R167 | Konstanter Faktor, lokaler Wegfaktor, Maß und UV-Wirkung |
| Grenzen | Dok. 141, 306, 312, 313, 325, 329, 350, 388, A060, R152/R153/R166/R173–R175 | Endlichkeit von Energie, Krümmung und Wärmespur getrennt untersucht |

Dok. 190 und seine Archiv- und Neufassungen wurden gegen die laufende Chronik und die A-Serie abgegrenzt. R141 ist für die letzte Stelle der Gravitationskonstante maßgeblich. R167 bewertet die 100 und den Exponenten 36 als motivierte Setzungen. R166 begrenzt die noch offene Dynamik auf die Herleitung der flachen Darstellung aus dem Träger. R174–R175 setzen die neuere Hubble-Strukturform durch und schließen die ältere Kette als Begründung aus.

## Prüfung der Gleichungen

| Gleichung oder Übergang | Verfahren und Ergebnis |
|---|---|
| `T E = ħ`, Kreisperioden, Torusimpuls | Dimensionen von Wirkung und inverse Periode. Fouriercharaktere liefern lineare Abhängigkeit von der Summe der Impulsquadrate. Für die verwendeten Basisskalen gilt `LT/L0 = 56 250 000`. |
| A075, Lagrange-Dichte und Modenoperator | Partielle Integration liefert eine quadratische Form auf gemeinsamer Domäne. Das Quadrat des ortsabhängigen Operators enthält die quadrierten Modenfunktionen. Der Tabellenwert `1,046141 × 10³² GeV²` ergibt sich mit `LT`. Der Elektronenanteil ist `2,496029 × 10⁻³⁹`. |
| A075, Klein-Gordon und Schrödinger | `Box φ = (−ω² + k²)φ`. Der KG-Restterm ist `∂t²ψ`. Die positive Dispersionswurzel stimmt in der Entwicklung bis zur vierten Ordnung. Die Polarform wurde symbolisch geprüft. |
| A142, lokale Lagrange-Dichten | Das Zeitfeldgefälle hat Energiedimension null, die 4D-Dichte Energiedimension vier. Der Vorfaktor braucht Dimension vier. Skalar- und Spinorkinetik tragen bei konformer Kopplung Potenzen zwei und drei. Der Higgs-Zeitfeldterm braucht Dimension zwei im Vorfaktor. |
| A142, normierte Schrödingerform | Bei symmetrischem `H` trägt die gewichtete Norm den Zeitableitungsterm mit Vorfaktor `1−2b` für `ib·∂t(a)Ψ`. Symbolisch geprüft. Bei statischem `a` und zusätzlichem konvektivem Term sind weitere Annahmen an den Generator erforderlich. |
| A142, Massenprofil und Quelle | Distributionelle Laplace-Ableitung ergibt `−8πGM μ∞ δ`. Das Produkt mit dem singulären Profil ist undefiniert. Die reziproke Variation stimmt symbolisch. Der kompakte Nullmodentest ist eine analytische Integrationsprobe. |
| A142/A265, Uhrenrate und Lichtweg | PPN-Entwicklung führt auf den bedingten Takt-Exponent `1/2` und für das unveränderte Profil auf `β_PPN = 2`. Optische Integration lässt zusätzlich den räumlichen Faktor prüfen. Die schwache statische ART liefert `β_PPN = γ = 1`. |
| A145/Dok. 383, Gravitationskopplung | Natürliche Dimension `E⁻²`. Unabhängig nachgerechnet `G(e)=6,4995411 × 10⁻¹¹`, `G(v)=6,6432772 × 10⁻¹¹` in SI. Elektronenanker `−2,6184 %`, Myonanker `−1,6005 %`, Tauanker `+0,4531 %`, v-Anker `−0,4648 %`. |
| Higgs-Matching nach R165 | Die algebraisch invertierte Beziehung ergibt mit `v=246,22 GeV` den bedingten Zahlenwert `126,650670 GeV`. |
| A040, Korrekturfaktor | Mit `ξ=1/7500` und 100 exakt `74/75`. Gleiche Skalierungsgewichte kürzen sich. Gleichmäßige metrische Vergleichbarkeit erhält die Hausdorff-Dimension. |
| Dok. 306/350, Singularitätsargument | Die Energieschranke setzt eine untere Zeitschranke voraus. Der Schwarzschild-Kretschmannskalar divergiert bei endlicher Gesamtmasse; eine Schranke kann daher nur an der Konzentration hängen, wie Dok. 306 sie formuliert („Skalen, nicht Summen“). Bei begrenzter Dichte ρ_max bleibt der Kretschmannskalar außen unter (256π²/3)·G²ρ_max². Ein homogener Kollaps mit Energieerhaltung muss an der Grenze H = 0 erreichen und kehrt dort um; innen höchstens 192π²G²ρ_max² (Staub). Grenze und Form folgen aus der kleinsten Zeit: ρ_max = 3/(8π)·ξ⁻² in Planck-Einheiten, f = 1 − ρ/ρ_max (Dok. 412). Die Misner-Sharp-Masse an der Oberfläche ist M·f(ρ) → 0: Ein Horizont bildet sich erst ab 4,5·10⁻¹² kg, und die Umkehr liegt innerhalb des äußeren Horizonts hinter einem inneren (Sonnenmasse: 1−ρ/ρ_max ≈ 8·10⁻²⁹). Nach der Umkehr löst eine Stoßwelle das Loch auf (Dok. 413). `pruef_403_kollaps_dichtegrenze.py` (18/18). |
| Dok. 141/327, UV | Für den glatten euklidischen Referenztorus liefert die Ableitung der Wärmespur numerisch `d_s=4` bei `s=0,008; 0,004; 0,002` in Einheitsperioden. Endliche Stufenzahl und Wärmespur-Endlichkeit sind unterschiedliche Eigenschaften. |

## Reproduzierbarkeit

Aus diesem Verzeichnis:

```powershell
py -B -X utf8 pruefung.py --inventar
py -B -X utf8 pruefung_symbolisch.py
```

Das erste Skript nutzt Python-Standardbibliothek und Git. Das zweite nutzt SymPy 1.13.1. Die Algebra im Kapitel gibt auch die Schritte an, für die keine numerische Stichprobe einen Beweis ersetzen kann.

Die folgenden versionierten Skripte wurden zusätzlich ausgeführt. Alle zehn Prozesse endeten mit Status 0. Die Sekundärprüfungen bestätigen den jeweiligen implementierten Prüfgegenstand, etwa bei A142 Konforminvarianz und bei Dok. 398 die Normalordnung im diskreten Modell. Die Grenzen der Modellannahmen und die Punktquellendiskrepanz wurden separat geprüft.

- A-Serie unter `A_Serie_Export/python/A_Serie_Skripte`: `a075_bruecke.py`, `a075_modefunktionen.py`, `a142_gravitation_lagrange.py` (18/18), `a145_gravitationskonstante.py`, `a265_rotverschiebung.py`.
- Altkorpus unter `2/python`: `327_selbstadjungiertheit_F_verify.py`, `pruef_350_schwarzes_loch.py`, `pruef_383_ein_anker.py` (20/20), `pruef_392c_gravitationswellen.py` (8/8), `pruef_398_dichte_selbstwechselwirkung.py` (18/18).

Das Lean-Projekt `2/lean/Dok339_Pilot` bindet Module für rationale Arithmetik, Galois-Sektoren, Chiralität, Koide und Quantenrechnen ein. Seine formalisierten Aussagen dienen als Quellen für diese Teilschritte.

## Korpus-Build und englische Fassung

Für den Satz gilt das Setup aus dem Repository-Root (`bash setup_build_env.sh` unter Ubuntu/WSL mit den dafür erforderlichen Rechten). Es installiert die in `fonts/` gebündelten Schriften Inter, JetBrains Mono und Libertinus Math sowie die für die Korpus-Präambeln nötigen TeX-Pakete. Beide Wrapper binden die jeweiligen A4-Standalone-Präambeln aus `2/Sources/pri-end/` und danach `T0_preamble_patches.tex` ein.

Beide Fassungen werden aus `2/Sources/wr_standalone_A4/` mit je drei LuaLaTeX-Läufen gesetzt:

```bash
cd 2/Sources/wr_standalone_A4
for lang in De En; do
  for run in 1 2 3; do
    lualatex -interaction=nonstopmode -halt-on-error "403_Quantengravitation_${lang}.tex" || exit 1
  done
done
```

Die Kapitelquellen liegen in `2/Sources/ch/403_Quantengravitation_*`; die englische Fassung hat eigene `_En_ch.tex`-Quelldateien. Sie verwendet englische Überschriften, Dezimalpunkte und die Übersetzung [STIPULATION] nach dem A-Serien-Workflow. Die offizielle englische Legende aus dem Korpus wird direkt eingebunden. Der Beitrag ist als Dok. 403 in den Korpus aufgenommen.

## Konstruktive Ergänzung

| Rechnung | Ergebnis und Prüfmethode |
|---|---|
| Statische A142-Gleichung | Variationsbeweis für Existenz und Eindeutigkeit der positiven Lösung bis auf Normierung. Das periodische Finite-Differenzen-Beispiel trifft bei 128 Punkten den exakten Wert `ΛT=−10` auf `3,94 × 10⁻⁵`. Die Fehlerquote beim Verdoppeln der Auflösung liegt nahe vier. |
| Inverser Modenoperator | Direkte Blockrechnung, zusätzlich numerisch für zwei verschiedene Zielmassen bei gleichen Projektoren geprüft. |
| Schwache Wirkung und Quellentscheidung | Symbolische Poisson- und Energieprüfung mit nichtverschwindendem Dichtemittel. Das Fourier-Nullmodenproblem wird durch mittelwertfreie Variation gelöst. Ein komplexes Zweiqubit-Beispiel prüft den Determinantentest für die Verschränkung. |
| Außenmetrik und Tensoranteil | Die Transformation vom arealen zum isotropen Radius und beide metrischen Faktoren wurden symbolisch geprüft. Der transversale Projektor liefert eine separate algebraische Nullbedingung für den isotropen Skalarbeitrag. |
| Glattes Innenmodell | Dichte, asymptotische Gesamtmasse, Minimum des metrischen Faktors und Grenzwert des Kretschmannskalars wurden symbolisch geprüft. Lokale Fortsetzbarkeit folgt aus glatten Metrikkomponenten am Zentrum und in den angegebenen Horizontkoordinaten. |
| UV-Referenzmodell | Kontinuumsquadratur des Wärmekerns für drei Diffusionszeiten. Für `s=10⁻⁹` und `M*=1` ergibt sich `d_s=2,000000849`. Der logarithmische Tadpol-Rest wurde separat geprüft. |

```powershell
py -B -X utf8 pruefung_komplettierung.py
```

Die Lean-Datei ist das Modul `FfgftPilot/Quantengravitation.lean` des Lean-Projekts `2/lean/Dok339_Pilot` und wird mit diesem von der GitHub-Action geprüft.

Die Ergänzungsrechnung verwendet NumPy, SymPy und SciPy. Der Lauf mit Lean 4.20.0 (Commit `77cfc4d1a4f6`) schloss für alle elf Sätze mit Status 0 ab. Die Axiomregister enthalten entweder keine Axiome oder die Standardgrundlagen `propext` und `Quot.sound`. `sorryAx` kommt im erfolgreichen Lauf nicht vor. Das Projekt braucht kein Mathlib.

| [L] Geprüftes Teilresultat | Lean-Sätze |
|---|---|
| Quadratischer Koeffizientenvergleich und zwei PPN-Koeffizientenpaare | `quotient2_unique`, `schwarzschild_lapse_coefficients`, `a142_power_lapse_coefficients` |
| Halbfaktor der gewichteten Norm | `unique_weighted_norm_coefficient` |
| Isotroper Anteil auf dem transversalen Schirm | `scalar_screen_has_zero_tt` |
| Gewichteter Divergenzgrad und Negativität bei mindestens zwei Vertizes | `weighted_degree`, `weighted_degree_negative` |
| Rationales Schließungskomma | `closing_factor` |
| Reziproke Kompression im Zweimodenfall | `compression_counterexample`, `two_mode_compression_gap`, `two_mode_compression_equality` |

Elliptische PDE, Operator- und Spektralsätze sowie die physikalischen Zuordnungen sind im Kapitel auf Papier begründet oder als Modellannahmen ausgewiesen.
