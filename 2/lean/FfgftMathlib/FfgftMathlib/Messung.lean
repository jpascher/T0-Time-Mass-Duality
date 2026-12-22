/-
  Messung, Dualität und Korrelation: Dok. 230, 328, 398, 401, 312 (Anhang)

  Bewiesen wird:
  1. Polübergang A = sgn(z − λ): für λ gleichverteilt auf [−1, 1] ist der Anteil mit λ < z
     genau (1+z)/2, für jedes z (Dok. 230; die Lean-Fassung im Piloten hatte zwölf Lagen).
     Dazu r² = 1 − z² = 4|α|²|β|².
  2. Kopplungsvorschrift am Singulett (Dok. 401) für alle Winkel: E(a, b) = −cos(a − b),
     Ausgänge bei B halb und halb unabhängig von a, und die Reihenfolge ist gleichgültig.
  3. |S| ≤ 2 für jede lokale Vorschrift mit Werten in [−1, 1], punktweise je Lauf;
     für E = −cos(a − b) gilt S² ≤ 8 für alle Winkel, und 2√2 wird erreicht.
  4. D² + V² = 1 für V = e^{−κ²/2}, D = √(1 − e^{−κ²}) (Dok. 328).
  5. Nicht-hermitesche 2×2-Mischung: Eigenwerte und Ausnahmepunkt |g| = |γ₁ − γ₂|/4.
  6. GST-Textur: Eigenwerte −m₁, m₂ und sin²θ = m₁/(m₁ + m₂).
  7. Altermagnet (Dok. 312, Anhang): E_dn nach C₄ ist E_up, ∫ΔE = 0, Knotenlinien.
-/
import Mathlib

open Real MeasureTheory

namespace FfgftMathlib.Messung

/-! ## 1. Polübergang -/

/-- Länge der Apparatlagen λ ∈ [−1, 1] mit λ < z, geteilt durch die Gesamtlänge 2. -/
theorem anteil (z : ℝ) (h1 : -1 ≤ z) (h2 : z ≤ 1) :
    (volume (Set.Icc (-1 : ℝ) 1 ∩ Set.Iio z)).toReal / (volume (Set.Icc (-1 : ℝ) 1)).toReal =
      (1 + z) / 2 := by
  have h : Set.Icc (-1 : ℝ) 1 ∩ Set.Iio z = Set.Ico (-1) z := by
    ext x; simp only [Set.mem_inter_iff, Set.mem_Icc, Set.mem_Iio, Set.mem_Ico]
    constructor
    · rintro ⟨⟨a, _⟩, c⟩; exact ⟨a, c⟩
    · rintro ⟨a, c⟩; exact ⟨⟨a, by linarith⟩, c⟩
  rw [h, volume_Ico, volume_Icc, ENNReal.toReal_ofReal (by linarith),
    ENNReal.toReal_ofReal (by norm_num)]
  norm_num; ring

/-- r² = 1 − z² = 4·((1+z)/2)·((1−z)/2). -/
theorem radial (z : ℝ) : 1 - z ^ 2 = 4 * ((1 + z) / 2) * ((1 - z) / 2) := by ring

/-! ## 2. Kopplungsvorschrift -/

/-- Wahrscheinlichkeit des Ausgangspaars (A, B) ∈ {±1}²: A mit Anteil 1/2, dann B mit der
    durch A festgelegten Lage z_B = −A·cos(a − b), also Anteil (1 + B·z_B)/2. -/
noncomputable def P (a b A B : ℝ) : ℝ := 1 / 2 * ((1 + B * (-A * cos (a - b))) / 2)

/-- Korrelation, exakt für alle Winkel. -/
theorem korrelation (a b : ℝ) :
    1 * 1 * P a b 1 1 + 1 * (-1) * P a b 1 (-1) + (-1) * 1 * P a b (-1) 1 +
      (-1) * (-1) * P a b (-1) (-1) = -cos (a - b) := by unfold P; ring

/-- Anteile sind nicht negativ und summieren sich zu 1. -/
theorem verteilung (a b : ℝ) : 0 ≤ P a b 1 1 ∧ 0 ≤ P a b 1 (-1) ∧ 0 ≤ P a b (-1) 1 ∧
    0 ≤ P a b (-1) (-1) ∧ P a b 1 1 + P a b 1 (-1) + P a b (-1) 1 + P a b (-1) (-1) = 1 := by
  have h1 := neg_one_le_cos (a - b)
  have h2 := cos_le_one (a - b)
  unfold P
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> [linarith; linarith; linarith; linarith; ring]

/-- Kein Signal: B ist für jede Einstellung a halb und halb. -/
theorem kein_signal (a b B : ℝ) : P a b 1 B + P a b (-1) B = 1 / 2 := by unfold P; ring

/-- Reihenfolge: geht B zuerst über, entsteht dieselbe Paarstatistik. -/
theorem reihenfolge (a b A B : ℝ) : P a b A B = P b a B A := by
  unfold P; rw [← cos_neg (a - b), neg_sub]; ring

/-! ## 3. CHSH -/

/-- Je Lauf: lokale Werte in [−1, 1] geben |AB + AB' + A'B − A'B'| ≤ 2. -/
theorem lokal (A A' B B' : ℝ) (hA : |A| ≤ 1) (hA' : |A'| ≤ 1) (hB : |B| ≤ 1) (hB' : |B'| ≤ 1) :
    |A * B + A * B' + A' * B - A' * B'| ≤ 2 := by
  have h1 : |A * B + A * B' + A' * B - A' * B'| ≤ |A| * |B + B'| + |A'| * |B - B'| := by
    rw [show A * B + A * B' + A' * B - A' * B' = A * (B + B') + A' * (B - B') by ring,
      ← abs_mul, ← abs_mul]
    exact abs_add _ _
  have h2 : |B + B'| + |B - B'| ≤ 2 := by
    rw [abs_le] at hB hB'
    rcases abs_cases (B + B') with ⟨h, _⟩ | ⟨h, _⟩ <;>
      rcases abs_cases (B - B') with ⟨h', _⟩ | ⟨h', _⟩ <;> rw [h, h'] <;> linarith
  have h3 : |A| * |B + B'| ≤ 1 * |B + B'| := mul_le_mul_of_nonneg_right hA (abs_nonneg _)
  have h4 : |A'| * |B - B'| ≤ 1 * |B - B'| := mul_le_mul_of_nonneg_right hA' (abs_nonneg _)
  linarith

/-- Gemittelt über beliebige Gewichte bleibt |S| ≤ 2. -/
theorem lokal_gemittelt {ι : Type*} (s : Finset ι) (w A A' B B' : ι → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (h1 : ∑ i ∈ s, w i = 1) (hA : ∀ i, |A i| ≤ 1) (hA' : ∀ i, |A' i| ≤ 1) (hB : ∀ i, |B i| ≤ 1)
    (hB' : ∀ i, |B' i| ≤ 1) :
    |∑ i ∈ s, w i * (A i * B i + A i * B' i + A' i * B i - A' i * B' i)| ≤ 2 := by
  calc _ ≤ ∑ i ∈ s, |w i * (A i * B i + A i * B' i + A' i * B i - A' i * B' i)| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ s, w i * 2 := by
        refine Finset.sum_le_sum fun i hi => ?_
        rw [abs_mul, abs_of_nonneg (hw i hi)]
        exact mul_le_mul_of_nonneg_left (lokal _ _ _ _ (hA i) (hA' i) (hB i) (hB' i)) (hw i hi)
    _ = 2 := by rw [← Finset.sum_mul, h1, one_mul]

/-- Tsirelson-Schranke für E = −cos: S² ≤ 8 für alle vier Winkel. -/
theorem tsirelson (a a' b b' : ℝ) :
    (cos (a - b) + cos (a - b') + cos (a' - b) - cos (a' - b')) ^ 2 ≤ 8 := by
  rw [cos_sub, cos_sub, cos_sub, cos_sub]
  have ha := sin_sq_add_cos_sq a
  have ha' := sin_sq_add_cos_sq a'
  have hb := sin_sq_add_cos_sq b
  have hb' := sin_sq_add_cos_sq b'
  set x1 := cos b + cos b'
  set x2 := sin b + sin b'
  set y1 := cos b - cos b'
  set y2 := sin b - sin b'
  have hxy : x1 ^ 2 + x2 ^ 2 + (y1 ^ 2 + y2 ^ 2) = 4 := by
    simp only [x1, x2, y1, y2]; linear_combination 2 * hb + 2 * hb'
  have hp : (cos a * x1 + sin a * x2) ^ 2 ≤ x1 ^ 2 + x2 ^ 2 := by
    nlinarith [sq_nonneg (cos a * x2 - sin a * x1)]
  have hq : (cos a' * y1 + sin a' * y2) ^ 2 ≤ y1 ^ 2 + y2 ^ 2 := by
    nlinarith [sq_nonneg (cos a' * y2 - sin a' * y1)]
  have hs : cos a * cos b + sin a * sin b + (cos a * cos b' + sin a * sin b') +
      (cos a' * cos b + sin a' * sin b) - (cos a' * cos b' + sin a' * sin b') =
      (cos a * x1 + sin a * x2) + (cos a' * y1 + sin a' * y2) := by
    simp only [x1, x2, y1, y2]; ring
  rw [hs]
  nlinarith [sq_nonneg ((cos a * x1 + sin a * x2) - (cos a' * y1 + sin a' * y2))]

/-- Bei a = 0, a' = π/2, b = π/4, b' = −π/4 wird 2√2 erreicht. -/
theorem tsirelson_erreicht :
    cos (0 - π / 4) + cos (0 - -(π / 4)) + cos (π / 2 - π / 4) - cos (π / 2 - -(π / 4)) = 2 * √2 := by
  have h1 : cos (π / 2 - -(π / 4)) = -(√2 / 2) := by
    rw [show π / 2 - -(π / 4) = π - π / 4 by ring, cos_pi_sub, cos_pi_div_four]
  have h2 : cos (π / 2 - π / 4) = √2 / 2 := by
    rw [show π / 2 - π / 4 = π / 4 by ring, cos_pi_div_four]
  rw [h1, h2, zero_sub, cos_neg, zero_sub, neg_neg, cos_pi_div_four]; ring

/-! ## 4. Dualität -/

theorem dualitaet (κ : ℝ) : √(1 - exp (-κ ^ 2)) ^ 2 + exp (-κ ^ 2 / 2) ^ 2 = 1 := by
  have h : exp (-κ ^ 2) ≤ 1 := by rw [exp_le_one_iff]; nlinarith [sq_nonneg κ]
  rw [sq_sqrt (by linarith), ← exp_nat_mul]
  rw [show ((2 : ℕ) : ℝ) * (-κ ^ 2 / 2) = -κ ^ 2 by push_cast; ring]; ring

/-! ## 5. Ausnahmepunkt -/

/-- det(H − x) = 0 für H = [[E − iγ₁/2, g], [g, E − iγ₂/2]] genau dann, wenn
    (x − E + i(γ₁+γ₂)/4)² = g² − ((γ₁−γ₂)/4)². -/
theorem ausnahmepunkt (E γ₁ γ₂ g : ℝ) (x : ℂ) :
    (!![(E : ℂ) - Complex.I * γ₁ / 2 - x, (g : ℂ); (g : ℂ), (E : ℂ) - Complex.I * γ₂ / 2 - x]).det = 0 ↔
      (x - E + Complex.I * (γ₁ + γ₂) / 4) ^ 2 = ((g ^ 2 - ((γ₁ - γ₂) / 4) ^ 2 : ℝ) : ℂ) := by
  rw [Matrix.det_fin_two_of]
  have hI := Complex.I_sq
  push_cast
  constructor
  · intro h; linear_combination h + ((γ₁ - γ₂) ^ 2 / 16 : ℂ) * hI
  · intro h; linear_combination h - ((γ₁ - γ₂) ^ 2 / 16 : ℂ) * hI

/-- Die Aufspaltung verschwindet genau bei |g| = |γ₁ − γ₂|/4. -/
theorem ep_bedingung (g γ₁ γ₂ : ℝ) :
    g ^ 2 - ((γ₁ - γ₂) / 4) ^ 2 = 0 ↔ |g| = |γ₁ - γ₂| / 4 := by
  rw [sub_eq_zero, sq_eq_sq_iff_abs_eq_abs, abs_div, abs_of_pos (by norm_num : (0:ℝ) < 4)]

/-! ## 6. GST-Textur -/

/-- [[0, √(m₁m₂)], [√(m₁m₂), m₂ − m₁]] hat Eigenwerte −m₁ und m₂. -/
theorem gst (m₁ m₂ : ℝ) (h1 : 0 ≤ m₁) (h2 : 0 ≤ m₂) (x : ℝ) :
    (!![0 - x, √(m₁ * m₂); √(m₁ * m₂), (m₂ - m₁) - x]).det = (x + m₁) * (x - m₂) := by
  rw [Matrix.det_fin_two_of]
  have h := mul_self_sqrt (mul_nonneg h1 h2)
  linear_combination -h

/-- tan θ = √(m₁/m₂) gibt sin²θ = m₁/(m₁+m₂). -/
theorem gst_winkel (m₁ m₂ : ℝ) (h1 : 0 < m₁) (h2 : 0 < m₂) :
    sin (arctan √(m₁ / m₂)) ^ 2 = m₁ / (m₁ + m₂) := by
  have h : 0 ≤ m₁ / m₂ := by positivity
  rw [sin_arctan, div_pow, sq_sqrt h, sq_sqrt (by positivity : (0 : ℝ) ≤ 1 + m₁ / m₂), div_div,
    mul_add, mul_one, mul_div_cancel₀ _ h2.ne', add_comm]

/-! ## 7. Altermagnet -/

noncomputable def Eup (t J kx ky : ℝ) : ℝ := 2 * t * cos kx * cos ky + 2 * J * sin kx * sin ky
noncomputable def Edn (t J kx ky : ℝ) : ℝ := 2 * t * cos kx * cos ky - 2 * J * sin kx * sin ky

/-- C₄: (kx, ky) ↦ (−ky, kx) führt E_dn in E_up über. -/
theorem c4 (t J kx ky : ℝ) : Edn t J (-ky) kx = Eup t J kx ky := by
  unfold Edn Eup; rw [cos_neg, sin_neg]; ring

theorem knoten (t J kx ky : ℝ) (hJ : J ≠ 0) :
    Eup t J kx ky - Edn t J kx ky = 0 ↔ sin kx = 0 ∨ sin ky = 0 := by
  have h : Eup t J kx ky - Edn t J kx ky = 4 * J * (sin kx * sin ky) := by unfold Eup Edn; ring
  rw [h, mul_eq_zero, mul_eq_zero, mul_eq_zero]; simp [hJ]

/-- Keine Nettomagnetisierung: schon das Integral über kx verschwindet. -/
theorem kompensation (t J ky : ℝ) : ∫ kx in (-π)..π, (Eup t J kx ky - Edn t J kx ky) = 0 := by
  have h : (fun kx => Eup t J kx ky - Edn t J kx ky) = fun kx => sin kx * (4 * J * sin ky) := by
    funext kx; unfold Eup Edn; ring
  rw [h, intervalIntegral.integral_mul_const, integral_sin]; simp

end FfgftMathlib.Messung
