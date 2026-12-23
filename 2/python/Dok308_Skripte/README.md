# Dok. 308 — Skripte

Verifikationsskripte zu Dok. 308 *Der kosmische Sektor der FFGFT*.

P36-Programmstruktur A/B/C: geometrische Erklärung von Rotationskurven
und Gravitationslinsen ohne Teilchen-DM. Alle Eingaben deklariert,
keine freien Parameter, keine Fits.

---

## `ffgft_308_p36_stufeA_a0_anker.py`

**[K] Stufe A — a₀-Anker aus der ξ¹⁰-Kette (K6, Dok. 190)**

Leitet `a₀ = c·H₀/(2π)` aus der FFGFT-Kette
`H₀/c = (π/2)·ξ¹⁰/λ̄ₑ` (Dok. 279) her — ohne freie Parameter.
Zeigt: die MOND-Koinzidenz `a₀ ~ c·H₀` ist Konsequenz der
ξ¹⁰-Kette, keine Koinzidenz. Abweichung vom RAR-Wert: 14%.
Konsistenzfolge: baryonische Tully-Fisher `v⁴ = G·M_b·a₀` für
DDO 154, NGC 3198, Milchstraße.

Referenzen: Dok. 279 (H₀ als ξ-Potenz), K6 (Dok. 190);
externe Referenz: McGaugh, Lelli, Schombert 2016, PRL 117, 201101.

---

## `ffgft_308_p36_stufeB1_faktor2_fe.py`

**[K] Stufe B (1/2) — Faktor-2-Tor: FE-Ray-Tracing**

FE-Ray-Tracing (30001 log-Knoten, RK4) durch drei Konfigurationen:
Zeittakt allein / Kantenstreckung allein / Takt + Streckung.
Ergebnis: je exakt 0,875″ — zusammen exakt 1,750″.

Zwei-Hälften-Synthese: `T̃·m = 1` (Zeit-Hälfte, 1911) und fraktale
Wegverlängerung (Raum-Hälfte, 1911→1915) sind komplementär,
keine Alternativen.

Konvergenz gegen halbes Mesh und 1/b-Skalierung über b = 1,2,5 R☉
geprüft.

Referenzen: Dok. 026 (FE-Implementierung), Dok. 182 (Wegverlängerung).

---

## `ffgft_308_p36_stufeB2_kappa_herleitung.py`

**[K] Stufe B (2/2) — Auswahlrechnung: T⁴-Invarianzregel für κ_Raum**

Vier Kandidaten für die räumliche Mesh-Regel (Kantenmaß l(r)),
alle im selben FE-Aufbau:

| Regel | γ | α | Urteil |
|---|---|---|---|
| K1 konform (l = λ_C) | −1 | 0,000″ | ausgeschl. |
| K2 unimodular (4-Vol. inv.) | +1/3 | 1,167″ | ausgeschl. |
| K3 Fläche (Zeit-Raum-2-Zelle) | +1 | 1,750″ | **besteht** |
| K0 nur Takt (1911-Ref.) | 0 | 0,875″ | ausgeschl. |

K3 liefert γ_PPN = 1 exakt (Cassini mit unbegrentzem Spielraum).
Konforme Falle: Kantenmaß = Compton-Länge → α = 0, härter
ausgeschlossen als das Halbresultat.

Offener Satz: Vorwärtsbeweis, warum die Zeit-Raum-2-Zellen-Fläche
(nicht das 4-Volumen) die Invariante der T⁴-Metrik ist (P36-B).

---

## `ffgft_308_p36_stufeC1_bullet_cluster.py`

**[K] Stufe C (1/2) — Bullet Cluster: Linsenpeak**

Zwei-Klumpen-Projektion entlang der Sichtlinie (schwaches Linsen, K3) mit
den Werten aus Clowe et al. 2006. Zöge nur die gewöhnliche Materie, läge
der Peak am Gas, 240 kpc neben den Galaxien; er wechselt schon ab
Gas:Sterne ≈ 1,4 dorthin. Beobachtet ist er bei den Galaxien.

Zur Veranschaulichung rechnet das Skript auch mit der Ladung um die
Galaxien. Ihre Masse ist dort die Linsenmasse, also kein Test. Der Test
steht in Dok. 417 und 418.

Externe Referenz: Clowe et al. 2006, ApJ 648, L109.

---

## `ffgft_308_p36_stufeC2_rotationskurven.py`

**[K] Stufe C (2/2) — Rotationskurven mit a₀ aus Stufe A**

Gesetz der zwei Seiten `a = √(a_N² + a_N·a₀)` (Dok. 416), a₀ aus der
ξ¹⁰-Kette, kein freier Parameter. Ausgewertet bei r = 8 R_d.

| Galaxie | v_FFGFT | v_obs | ratio |
|---|---|---|---|
| DDO 154 (gas-dom.) | 47,1 km/s | 47,0 km/s | **1,001** |
| NGC 3198 (M_b nach SPARC) | 149,4 km/s | 150 km/s | **0,996** |
| Milchstraße | 180 km/s | 220 km/s | 0,82 |

Für die Milchstraße ist der Test offen. Ganze Kurven von 153 Galaxien
stehen in `Dok416_Skripte`.

Ausführen:

```
python3 ffgft_308_p36_stufeA_a0_anker.py
python3 ffgft_308_p36_stufeB1_faktor2_fe.py
python3 ffgft_308_p36_stufeB2_kappa_herleitung.py
python3 ffgft_308_p36_stufeC1_bullet_cluster.py
python3 ffgft_308_p36_stufeC2_rotationskurven.py
```

Keine externen Abhängigkeiten außer `numpy`.
