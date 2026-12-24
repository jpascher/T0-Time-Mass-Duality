# Dok280_Skripte — Rotverschiebung, Umrechnung von z in Zeit, Sternentstehung

Begleitskripte zu **Dok. 280** (Rotverschiebung in der FFGFT: wachsende Massen,
achromatisch, Umrechnung von z in Zeit). Gemessen wird allein z; welche Zeit dazu
gehört, hängt davon ab, mit welchen Uhren man zählt.

## z_time_ffgft.py
Erzeugt **`280_z_time_ffgft_De.png`** und **`280_z_time_ffgft.png`** (Abbildung in
Dok. 280, De/En) in `2/Sources/fig/`: Lichtweg mit heutigen Maßstäben und Zeit
mitlaufender Uhren für den Verlauf aus Dok. 419, dazu die Rückblickzeit im Λ-Modell.
Die Werte stehen in `verlauf_419_tafel.json` (aus `Dok419_Skripte/verlauf_419.py`).

## z_time_mapping.py
Allgemeinere Fassung: ΛCDM-Lookback vs. generischer statischer Benchmark
τ=ln(1+z)/H₀ (tired-light, ausdrücklich „illustrativ, nicht FFGFT"). Zeigt, dass
die z→Zeit-Abbildung modellabhängig ist. Erzeugt `z_time_mapping.png`.

## lilly_madau_v4.py
Lilly–Madau kosmische Sternentstehungsgeschichte (SFRD) auf der ΛCDM-Zeitachse
(„Time (G-yr)"), Madau–Dickinson-2014-Fit + JWST-Hoch-z-Punkte; für J. Nicholson
(IPI). Die Zeitachse gilt für das Λ-Modell. Erzeugt
`lilly_madau_v4_timeaxis.png`.

Lauf: `python3 <skript>.py` (numpy + matplotlib).
