# FfgftMathlib – Lean-4-Prüfungen mit Mathlib

Ergänzung zum schlanken Pilotprojekt `../Dok339_Pilot` (ohne Mathlib). Hier stehen Aussagen,
die reelle Zahlen, π, Grenzwerte, Ableitungen, Integrale oder Hilberträume brauchen.

Toolchain: Lean 4.20.0, Mathlib `v4.20.0`.

## Einrichten (einmalig, etwa 6 GB)

```
lake update            # holt Mathlib und lädt die vorkompilierten Dateien (cache get)
lake build
```

Falls `lake update` den Cache nicht selbst lädt: `lake exe cache get`.

## Was ein Beweis hier bedeutet

Lean prüft die Mathematik einer Aussage, nicht ihre physikalische Zuordnung. Wo ein Dokument
eine Rechnung als [B] führt, zeigt das Modul, ob die Rechnung stimmt und unter welchen
Bedingungen. Ob etwa ein Eigenwert eine Teilchenmasse ist oder eine Gruppe die Farbe trägt,
bleibt außerhalb des Beweises und behält seinen Status im Dokument. Mehrere Module halten
deshalb ausdrücklich fest, was aus einer Rechnung nicht folgt.

## Module

- `DunkleEnergiePi.lean` – Dunkle Energie als Projektionsgröße
  - q₀ = (1 − κ)/2, Beschleunigung genau für κ > 1; ohne Λ-Term q₀ ≥ 0
  - Fall C der Schließungsgabelung: w₀ = −1 + 20/(450π), bewiesen −0,9860 < w₀ < −0,9858,
    |1 + w₀| < 0,015, Abstand zum DESI-Wert w₀ = −0,752 ± 0,057 über 4σ (nur w₀)
  - Wand/heute: (150/149)²⁰ zwischen 1,14 und 1,15
  - Halbzyklus: periodisch + spiegelsymmetrisch um die Wand ⇒ m′(0) = 0, also H = 0 am Beobachter
- `Periodenweg.lean` – Dok. 406, Nichtschließung und Perioden
  - exp(1 + 2πi) = exp(1); Periodenweg u(s) = exp(s(1 + 2πi)) mit ‖u(s)‖ = eˢ
  - FFGFT-Spirale ρ = 75·e^{β/2π}: je Runde Faktor e
  - exp(2πi·74/75) primitive 75-te Einheitswurzel; verkürzte Halbdrehung
  - nicht geprüft: der Schanuel-Satz selbst und die daraus bedingten Folgerungen
- `ZirkulantKoide.lean` – Dok. 352, 353, 367, 369, 372, 402, A110, A120
  - Q = 1/3 + d²/(6c²) für √m_k = c + d·cos(θ + 2πk/3); Q hängt nicht von θ ab
  - Q = 2/3 genau für d = c√2; Q ist skaleninvariant und liegt zwischen 1/3 und 1
  - jedes reelle Tripel hat diese Form: die Zirkulantform allein ist keine Einschränkung,
    der Inhalt liegt in d/c und θ
  - Multipletts: Q·n ≥ 1 mit Gleichheit genau bei gleichen Massen
- `Anomaliefreiheit.lean` – Dok. 400: vollständige Lösungsmenge der Anomaliegleichungen,
  Hyperladungen aus der Neutralität des Neutrinos, triviale Lösung ausgeschlossen,
  B − L-Familie, Higgs-Ladung 3y_q, n₄ = 3Y mod 3 (Sätze A und B vollständig)
- `Rekursion.lean` – A050, Dok. 295, 333, 381, 399, 405, 406
  - ξ_{n+1} = ξ_n(1 − 100ξ_n): fallend, injektiv, einziger Fixpunkt 0, Grenzwert 0
  - 7500 + 100n ≤ 1/ξ_n ≤ 7500 + (100 + 50/37)n; Teleskopprodukt Π(1 − 100ξ_k) = ξ_n/ξ_0
  - aufsummierter Defekt unbeschränkt; 75(1 − ε) = 74 ⇔ ε = 1/75; Schließung genau für 75 ∣ n
- `Dirichlet3.lean` – Dok. 341–343
  - L(s, χ₀) = (1 − 3^{−s})ζ(s); 3^{−s} = 1 genau für s = 2πik/ln 3 mit allen k ∈ ℤ, auch k = 0
  - L(0, χ₀) = 0 (wegen ζ(0) = −1/2); Eintrittsregel, Satz E′
  - in Charakteristik 3 keine primitive dritte Einheitswurzel; Unipotenz (1 + N)³ = 1
- `Fixpunkte.lean` – Dok. 314, 320–322, 330, 349, 399
  - ‖x − Ax‖² = 3‖x‖² für jede Isometrie mit A² + A + 1 = 0
  - die Punkte F₇ und F₂ aus Dok. 320/322/330 sind keine Fixpunkte einer solchen Wirkung auf D4
  - A (Spur −2, det(1 − A) = 9) und τ (Spur 1, Fixebene) sind nicht konjugiert
  - n-stufige Stimmung: drei Fixpunkte genau für 3 ∣ n (für alle n)
- `SU3Sektoren.lean` – Dok. 321, 324, 336
  - Sektorprojektoren, die acht Operatoren T_a = λ_a/2, Kommutatoren, tr(T_aT_b) = δ_ab/2,
    Casimir 4/3, Kommutant = Skalare
  - die su(2) der Paarung H₁ ↔ H₂ liegt in su(3) (S₃ = (√3T₈ − T₃)/2) und vertauscht nicht mit
    der Farbe ([T₁, T₆] = (i/2)T₅); für ein direktes Produkt SU(3) × SU(2) braucht es einen
    weiteren Faktor
  - Trine-Satz (1 + (ω − 1)P)³ = 1 in jeder ℂ-Algebra; sin²θ_W = 3/8, für N Farben N/(2(N + 1))
- `Quarks.lean` – Dok. 006, 189, 289, 319, 321, 372, 402, 421, 422
  - q Quarks und p Antiquarks schließen sich genau für 3 ∣ q − p; das ist dasselbe wie eine
    ganzzahlige Ladung. Ein Quark bleibt offen, auch mit beliebig vielen Paaren
  - beim Farbwechsel θ → θ + 2π/3 bleibt cos nθ genau für 3 ∣ n gleich, ebenso das Gewicht 3c² des
    neutralen Anteils; für N Farben steht N an der Stelle der 3
  - mehr ist nicht farblos: Jede Größe aus den drei Amplituden, die beim Farbwechsel gleich bleibt, ist
    bei festem c und d durch die dreifache Phase festgelegt
  - Grundwert 3M und Phase 2/3 mit den Leptonmassen der PDG: 92,2 < m_s < 92,3, 1359 < m_c < 1360,
    4197 < m_b < 4198 MeV, Wurzel zu strange negativ; 3M liegt 0,34 bis 0,35 % über der Protonmasse
  - zu charm und bottom hat die Koide-Bedingung genau zwei Lösungen, strange und das Top
    (173,2 < m_t < 173,3 GeV); mit den Vorfaktoren 2 und 3/2 der Leiter 171,2 bis 171,3 GeV
  - was nicht geht: charm liegt über zehn Standardabweichungen neben dem Messwert, das up-Quark kommt
    nicht heraus, Q > 0,71 für (d, s, b) und Q > 0,83 für (u, c, t), jede positive rationale Zahl hat
    die Form n²/(3m)
  - Gleichgewicht von A/r und B·r³: ein Viertel für das Feld, mit drei Strängen das Vierfache von ħ/(mc)
  - exp(−k·x^{−1/4}) ist keine Potenz von x, Λ_QCD steht also nicht auf der Leiter
  - nicht bewiesen: die Regel selbst, die Zuordnung des Protons zum neutralen Anteil und ħc/R je Strang
- `Schliessung.lean` – Dok. 315, 316, 333, 339, 358, 399, A040
  - 1 − 100ξ = 74/75; (1 − ξ)¹⁰⁰ liegt 8,76·10⁻⁵ darüber; 4950ξ² = 8,8·10⁻⁵
  - Dichotomie: dichte Bahn genau bei irrationalem Schritt; 74/75 hat Ordnung 75
  - 3^a = 2^b nur für a = b = 0; log₂(3/2) irrational, Quintenfolge dicht
  - K^{−36} gegen 16/π²: relativer Abstand zwischen 9,97·10⁻⁵ und 9,98·10⁻⁵, also eine
    Näherung und keine Gleichung
- `Massenfeld.lean` – Dok. 389, 392, 403, 405, A142
  - (ln m)″ + ((ln m)′)² = m″/m: die beiden Feldgleichungen stimmen nur für konstantes m überein
  - PPN: e^{−2U} gibt β = 1, (1 − U)² gibt β = 1/2; Nordtvedt- und Periheltabelle
  - Außenlösung, Gezeiten mit Spur 0, Gruppengeschwindigkeit < 1 für m ≠ 0
  - Horizont E/2, lineare Masse bei flacher Rotationskurve, tiefer MOND-Grenzfall v⁴ = GMa₀
- `GoldeneGewichte.lean` – Dok. 292, 293, 367–370, A120, A125
  - p₀, p₁, p₂ mit Summe 1, p₁ = φ⁸p₂, p₀ = 2φ⁴p₂, 3√p_j ∈ {√2, φ², φ⁻²}
  - Σa_k = 3, Σa_k² = 6 für jedes θ: Q = 2/3 und M = Σm/6 sind Normierung
  - cos(2/9) und sin(2/9) auf 10⁻¹⁶; für das exakte Paar (√2, 2/9) gilt
    206,7702 < m_μ/m_e < 206,7704 und 3477,4 < m_τ/m_e < 3477,5; der CODATA-Wert liegt außerhalb
  - 3476,4 < 74φ⁸ < 3476,5 und 205,6 < 30φ⁴ < 205,7
- `Leptonleiter.lean` – Dok. 006, 122, 133, 338, 351, 352, 369, 383, 388, A040, A100
  - v und K kürzen sich in Verhältnissen; m_μ/m_e = 120√3, (m_μ/m_e)² = 43200
  - (m_τ/m_μ)³ = (125/144)³·7500, also 16,991 < m_τ/m_μ < 16,992
  - der „geometrische“ Wert 5√3/18·10⁻² ist (5/12)·√ξ; gleichgesetzt mit (c_e/c_μ)·√ξ legt er nur
    c_e/c_μ = 5/12 fest und ohne angegebene Funktion f(D_f) keinen Wert von D_f
  - 1/α = 3700/27 bei gegebenem E₀² = 54; Ein-Anker-Kette m_i = r_i/(5π)·ξ^{p_i+4}E_P;
    T⁴ = 16H₀m³ und Ω_γ = (4096/10125)ξ
- `Planckskala.lean` – Dok. 012, 045, 325, 329, 350, 374, 376
  - Compton = Schwarzschild ⇔ m² = m_P²/2, r_s² = 2l_P², Endentropie 2π
  - n(L) = L/(√2 l_P); Matzkes Wert √2π/ln 2 zwischen 6,40 und 6,42; ln 3 als Verhältnis
  - OPH-Zelle: n = √(P/2), Grenze P = 2
  - ξ = 2√G·m ⇔ G = ξ²/(4m²); bei festem G genau eine positive Bezugsmasse m = ξ/(2√G); ξ/2 gibt G = 1
  - T·m = 1 ⇒ G = (ξ²/4)·T², m²G = ξ²/4
  - Umrechnung mit einem Anker: ħc/m_P² = ξ²/(4m)·(ħc·f²/m) für f = 2m/(ξ·m_P)
- `Messung.lean` – Dok. 230, 312 (Anhang), 328, 398, 401
  - Polübergang: Anteil (1 + z)/2 für gleichverteiltes λ, für jedes z
  - Kopplungsvorschrift: E = −cos(a − b) für alle Winkel, kein Signal, Reihenfolge gleichgültig
  - lokale Werte in [−1, 1]: |S| ≤ 2 je Lauf und gemittelt; S² ≤ 8 für −cos, 2√2 erreicht
  - D² + V² = 1, Ausnahmepunkt |g| = |γ₁ − γ₂|/4, GST-Textur, Altermagnet-Symmetrien
- `Operator.lean` – Dok. 322, 327, 330
  - Filtrierung P_K P_L = P_K = P_L P_K für K ≤ L; ‖Σ r_n S_n‖ ≤ Σ r_n
  - für selbstadjungiertes A: ‖(A − i)x‖² = ‖Ax‖² + ‖x‖², also ker(A − i) = 0
  - Spiegelung der Phasen gibt den konjugierten Sektorskalar, Realteil = Kosinusform
  - nicht bewiesen: dass ξ der kleinste Eigenwert von F̂_{D4} ist (im Prüfskript eingesetzt)
- `AlphaEinheiten.lean` – Dok. 011, 383, 385, 386, 394, 395, A130
  - e² = 4πα, α = (e_hist/e_geo)², r_e : λ_C : a₀ = α : 1 : α⁻¹ für jede Masse
  - Vakuumformel = ξ_EFT·α; ξ_EFT = λ_h/(32π³) liegt 2 bis 3 % unter 4/30000
  - K_α = ξm_em_μα⁻¹ zwischen 0,98649 und 0,98651, Aufteilung 161 ppm + 7,6 ppm
  - ein Freiheitsgrad: Verhältnisse sehen einen gemeinsamen Faktor nicht, eine Größe vom Grad
    k ≠ 0 legt ihn fest
- `VierDrittel.lean` – Dok. 371: C₂(N)·C₂(N + 1) = 1 nur für N = 2; (3, 4, 5) als einziges
  Tripel in arithmetischer Folge, (2 + i)² = 3 + 4i, D₂ = (1 + i)ℤ[i], der Winkel arccos(3/5)
  fehlt unter Vektoren der Norm 2 und tritt auf der Schale 10 auf
- `Grundrelation.lean` – Dok. 003, 306, 339, 350, 354, 355, 372
  - aus T·m = 1: m ≠ 0, T = 1/m, Zeitverhältnisse = umgekehrte Massenverhältnisse,
    T ≥ T₀ ⇒ m ≤ 1/T₀
  - gilt die Relation für jede Mode, ist auch das Photon nicht masselos; für ⟨Φ⟩ ≠ 0 braucht man
    auf diesem Weg zusätzlich, dass das Vakuum eine endliche Eigenzeit hat (Dok. 424 kommt ohne
    diese Setzung aus: Die Masse eines einzigen Quarks oder geladenen Leptons genügt; dort mit Python geprüft)
  - Higgs-Potential: Minimum bei |Φ|² > 0 genau für μ² < 0; Restgruppe von Q
  - sin²θ_W = 2/9 gibt 80,41 < M_W < 80,43 GeV
- `Massenlauf.lean` – Dok. 408, 415, 417, 418, 419
  - ΛR² = (1 + 3w)/(1 + w): Staub 1, Licht 3/2, und 3/2 nur für w = 1/3
  - der Verlauf aus Dok. 419, Gl. (3), folgt aus drei Bedingungen in einer Epoche; der Beitrag der
    Materie ist das Quadrat (√y − 1/√y)², gleich unter y ↔ 1/y, bei y = 1 mit Wert und Steigung null
  - H = c/R* genau einmal; der Lauf steht nie still; der Lichtweg (am Maßstab der Epoche) fällt streng mit x, ein vorgegebener Lichtweg
    lässt also höchstens ein x zu
  - erstes Integral von u″ = B₁ sinh(u − u₁) + 2B₂ sinh 2(u − u₂) und Umkehrung; ∫∇² ln m = 0 im
    geschlossenen Raum; mit dem Zeitteil (u′)² = (8πG/3)ρ̄(m/m₀)²; Wellen k = 2πn/L
  - nicht bewiesen: der Zahlenwert x = 0,288 und der Vergleich mit Messungen (Prüfskript)
- `Kollaps.lean` – Dok. 412, 413
  - H² = (8πG/3)ρ(1 − ρ/ρ_max) aus b → sin(bT₀)/T₀, |H| ≤ 1/(2T₀); Lösung für Staub; Außenraum F
  - Horizont genau für 27(GM)² ≥ 64T₀², M_min = (8/(3√3))ξm_P, dort Temperatur null
  - am inneren Horizont ist die erlaubte Rate genau ab GM = 2T₀ überschritten, dem 3√3/4 ≈ 1,299-Fachen
    der kleinsten Masse
  - Schichten treffen sich genau für dt_b/d ln m > (2/3)T₀; Stoß v = MT₀/(πx²); Lebensdauer 8πM²/(3T₀)
- `ZweiSeiten.lean` – Dok. 414, 416, 417, 418
  - zwei Seiten mit festem Produkt: a = √(a_N² + a_N a₀) mit a₀ = 2a_bg; v⁴ → GMa₀; Newton nahe der Masse
  - der Fluss ist streng monoton, also höchstens ein Gleichgewicht je Verteilung der Masse
  - Summe über Umläufe a_N/(1 − e^{−s}) mit Schranken; ρ = −P + √X·J/a³ exakt; c_s² = ε/(2 + 3ε)
  - P = (X − μ²)²/(2λ) aus Betrag und Phase; ein einziger zusammenlaufender Strom endet nach endlicher
    Zeit; über einen Streifen addieren sich die Dichten; Gipfel gleich groß oder abwechselnd
- `Ausrollen.lean` – Dok. 408, 409, 410, 411, 412
  - ν = n + φ/2π; Schließen genau nach Vielfachen von q; Rand der Karte bei π; q₀ = 1/π für einen
    Halbzyklus in jeder Epoche
  - Verschiebung um einen Umlauf selbstadjungiert genau für φ = 0 und φ = π (in Dok. 408 ergänzt)
  - Gleichbehandlung von m und T̃ erzwingt c = 0, β = 1 − c/2; Welle und Windung geben (−1)^⟨β,Aα⟩
  - |σ_k| ≤ r_k für fallende Gewichte, schärfer als die Schranke 2r_k/√3 (in Dok. 410 ergänzt)
  - Einzelmasse für beliebiges κ, endliche Horizontfläche nur für κ = 2; tri-bimaximale Mischung;
    sin²θ_W = 3/8

## Prüfung der Prüfung

Kein `sorry`, keine eigenen Axiome. `#print axioms` zeigt für alle 463 Sätze der Module nur die
Standardaxiome von Mathlib (`propext`, `Classical.choice`, `Quot.sound`). Sechs absichtlich
falsche Varianten (etwa sin²θ_W = 3/8 für vier Farben oder m_μ/m_e = 206 aus der Leiter) hat
der Prüfkern mit denselben Taktiken abgelehnt. Für die vier Module zu Dok. 408–419 (127 Sätze) waren
es zehn weitere, etwa der Faktor 4/3 statt 3/2 für Licht oder 63 statt 64 in der Horizontbedingung. Für
`Quarks.lean` (47 Sätze) waren es noch einmal zehn, etwa ein Drittel statt eines Viertels für das Feld
oder das Gewicht c² statt 3c².

Numerische Integrale (χ² gegen DESI, η∞) bleiben in `2/python/DunkleEnergie_Skripte/`.
