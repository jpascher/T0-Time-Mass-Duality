# FfgftMathlib – Lean-4-Prüfungen mit Mathlib

Ergänzung zum schlanken Pilotprojekt `../Dok339_Pilot` (ohne Mathlib). Hier stehen Aussagen,
die reelle Zahlen, π oder Ableitungen brauchen.

Toolchain: Lean 4.20.0, Mathlib `v4.20.0`.

## Einrichten (einmalig, etwa 6 GB)

```
lake update            # holt Mathlib und lädt die vorkompilierten Dateien (cache get)
lake build
```

Falls `lake update` den Cache nicht selbst lädt: `lake exe cache get`.

## Module

- `FfgftMathlib/DunkleEnergiePi.lean` – Dunkle Energie als Projektionsgröße
  - q₀ = (1 − κ)/2, Beschleunigung genau für κ > 1; ohne Λ-Term q₀ ≥ 0
  - Fall C der Schließungsgabelung: w₀ = −1 + 20/(450π), bewiesen −0,9860 < w₀ < −0,9858,
    |1 + w₀| < 0,015, Abstand zum DESI-Wert w₀ = −0,752 ± 0,057 über 4σ (nur w₀)
  - Wand/heute: (150/149)²⁰ zwischen 1,14 und 1,15
  - Halbzyklus: periodisch + spiegelsymmetrisch um die Wand ⇒ m′(0) = 0, also H = 0 am Beobachter

Kein `sorry`. Numerische Integrale (χ² gegen DESI, η∞) bleiben in
`2/python/DunkleEnergie_Skripte/`.
