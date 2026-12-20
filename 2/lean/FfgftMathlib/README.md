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
- `FfgftMathlib/Periodenweg.lean` – Dok. 406, Nichtschließung und Perioden
  - exp(1 + 2πi) = exp(1): der Endpunkt unterscheidet die Stockwerke nicht
  - Periodenweg u(s) = exp(s(1 + 2πi)): Polarform eˢ·exp(2πis), ‖u(s)‖ = eˢ, u(0) = 1, u(1) = e
  - FFGFT-Spirale ρ = 75·e^{β/2π}: je Runde Faktor e
  - exp(2πi·74/75) primitive 75-te Einheitswurzel: Schließung nach 75 Umläufen, nicht früher
  - verkürzte Halbdrehung exp(iπ·74/75) + 1 = 1 − exp(−iπ/75)
  - nicht geprüft: der Schanuel-Satz selbst und die daraus bedingten Folgerungen (bleiben [B])

Kein `sorry`. Numerische Integrale (χ² gegen DESI, η∞) bleiben in
`2/python/DunkleEnergie_Skripte/`.
