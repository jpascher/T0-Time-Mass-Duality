/-
  Goldene Gewichte und Koide-Phase: Dok. 292, 293, 367, 368, 369, 370, A120, A125

  Bewiesen wird:
  1. p₀ = 2/9, p₁ = (2+3φ)/9, p₂ = (5−3φ)/9: Summe 1, p₁ = φ⁸p₂, p₀ = 2φ⁴p₂,
     3√p₀ = √2, 3√p₁ = φ², 3√p₂ = φ⁻².
  2. cos 72° = (φ−1)/2; die Spur der 72°-Drehung ist φ.
  3. a_k = 1 + √2·cos(θ + 2πk/3) hat Σa_k = 3 und Σa_k² = 6 für jedes θ. Q = 2/3 und
     M = (Σm)/6 sind damit Normierung und hängen nicht von der Phase ab.
  4. Zahlenwerte mit Beweis: cos(2/9) und sin(2/9) auf 10⁻¹⁵. Daraus folgt für das exakte
     Paar (√2, 2/9)
        206,7702 < m_μ/m_e < 206,7704   und   3477,4 < m_τ/m_e < 3477,5.
     Der CODATA-Wert 206,7682827(46) liegt außerhalb. Das Paar trifft m_μ/m_e also auf rund
     10⁻⁵ relativ, aber nicht innerhalb der Messgenauigkeit (Dok. 369).
  5. φ-Skelett: 3476,4 < 74φ⁸ < 3476,5 und 205,6 < 30φ⁴ < 205,7.
-/
import Mathlib

open Real

namespace FfgftMathlib.GoldeneGewichte

local notation "φ" => goldenRatio

/-! ## 1. Algebra der Gewichte -/

/-- Rechenregeln für jede Zahl g mit g² = g + 1. -/
lemma pot (g : ℝ) (h : g ^ 2 = g + 1) :
    g ^ 4 = 3 * g + 2 ∧ g ^ 8 = 21 * g + 13 ∧ (5 - 3 * g) * g ^ 4 = 1 := by
  have h4 : g ^ 4 = 3 * g + 2 := by linear_combination (g ^ 2 + g + 2) * h
  refine ⟨h4, ?_, ?_⟩
  · linear_combination (g ^ 4 + 3 * g + 2) * h4 + 9 * h
  · linear_combination (5 - 3 * g) * h4 - 9 * h

theorem phi4 : φ ^ 4 = 3 * φ + 2 := (pot φ gold_sq).1
theorem phi8 : φ ^ 8 = 21 * φ + 13 := (pot φ gold_sq).2.1
/-- (5 − 3φ)·φ⁴ = 1, also 9p₂ = φ⁻⁴ und 9p₁ = φ⁴. -/
theorem p2_phi4 : (5 - 3 * φ) * φ ^ 4 = 1 := (pot φ gold_sq).2.2

noncomputable def p0 : ℝ := 2 / 9
noncomputable def p1 : ℝ := (2 + 3 * φ) / 9
noncomputable def p2 : ℝ := (5 - 3 * φ) / 9

theorem summe_eins : p0 + p1 + p2 = 1 := by unfold p0 p1 p2; ring

lemma verh (g : ℝ) (h : g ^ 2 = g + 1) :
    (2 + 3 * g) / 9 = g ^ 8 * ((5 - 3 * g) / 9) ∧ (2 : ℝ) / 9 = 2 * g ^ 4 * ((5 - 3 * g) / 9) ∧
      9 * ((2 + 3 * g) / 9) = (g ^ 2) ^ 2 ∧ (9 * ((5 - 3 * g) / 9)) * (g ^ 2) ^ 2 = 1 := by
  obtain ⟨h4, h8, h1⟩ := pot g h
  refine ⟨?_, ?_, ?_, ?_⟩
  · linear_combination (-(g ^ 4) / 9) * h1 - (1 / 9) * h4
  · linear_combination (-2 / 9) * h1
  · linear_combination -h4
  · linear_combination h1

theorem p1_durch_p2 : p1 = φ ^ 8 * p2 := (verh φ gold_sq).1
theorem p0_durch_p2 : p0 = 2 * φ ^ 4 * p2 := (verh φ gold_sq).2.1

/-- Die Amplituden: 3√p₀ = √2, 3√p₁ = φ², 3√p₂ = 1/φ². -/
theorem amplituden : 3 * √p0 = √2 ∧ 3 * √p1 = φ ^ 2 ∧ 3 * √p2 = 1 / φ ^ 2 := by
  have hpos : 0 < φ ^ 2 := pow_pos gold_pos 2
  obtain ⟨-, -, h1, h2⟩ := verh φ gold_sq
  have h9 : (3 : ℝ) = √9 := by rw [show (9 : ℝ) = 3 ^ 2 by norm_num, sqrt_sq (by norm_num)]
  refine ⟨?_, ?_, ?_⟩
  · rw [h9, ← sqrt_mul (by norm_num), p0]; norm_num
  · rw [h9, ← sqrt_mul (by norm_num), p1, h1, sqrt_sq hpos.le]
  · have h3 : 9 * ((5 - 3 * φ) / 9) = (1 / φ ^ 2) ^ 2 := by
      rw [div_pow, one_pow, eq_div_iff (pow_pos hpos 2).ne']; exact h2
    rw [h9, ← sqrt_mul (by norm_num), p2, h3, sqrt_sq (one_div_pos.mpr hpos).le]

/-! ## 2. Die 72°-Drehung -/

theorem cos72 : cos (2 * (π / 5)) = (φ - 1) / 2 := by
  rw [cos_two_mul, cos_pi_div_five, goldenRatio]
  have h5 : √5 ^ 2 = 5 := sq_sqrt (by norm_num)
  linear_combination (1 / 8) * h5

/-- Spur einer Drehung um α ist 1 + 2cos α; für 72° ist das φ. -/
theorem spur72 : 1 + 2 * cos (2 * (π / 5)) = φ := by rw [cos72]; ring

/-! ## 3. Koide-Parametrisierung -/

noncomputable def a (θ : ℝ) (k : ℕ) : ℝ := 1 + √2 * cos (θ + 2 * π * k / 3)

lemma cos_plus1 (θ : ℝ) : cos (θ + 2 * π * (1 : ℕ) / 3) = -cos θ / 2 - √3 / 2 * sin θ := by
  have h1 : θ + 2 * π * (1 : ℕ) / 3 = θ + (π - π / 3) := by push_cast; ring
  rw [h1, cos_add, cos_pi_sub, sin_pi_sub, cos_pi_div_three, sin_pi_div_three]; ring

lemma cos_plus2 (θ : ℝ) : cos (θ + 2 * π * (2 : ℕ) / 3) = -cos θ / 2 + √3 / 2 * sin θ := by
  have h1 : θ + 2 * π * (2 : ℕ) / 3 = θ + (π / 3 + π) := by push_cast; ring
  rw [h1, cos_add, cos_add_pi, sin_add_pi, cos_pi_div_three, sin_pi_div_three]; ring

lemma cos_plus0 (θ : ℝ) : cos (θ + 2 * π * (0 : ℕ) / 3) = cos θ := by simp

theorem summe_a (θ : ℝ) : a θ 0 + a θ 1 + a θ 2 = 3 := by
  simp only [a, cos_plus0, cos_plus1, cos_plus2]; ring

/-- Σa_k² = 6 für jedes θ, also Q = 6/9 = 2/3 und M = (Σm)/6. -/
theorem summe_a_quadrat (θ : ℝ) : a θ 0 ^ 2 + a θ 1 ^ 2 + a θ 2 ^ 2 = 6 := by
  simp only [a, cos_plus0, cos_plus1, cos_plus2]
  have h2 : √2 ^ 2 = 2 := sq_sqrt (by norm_num)
  have h3 : √3 ^ 2 = 3 := sq_sqrt (by norm_num)
  have hcs := sin_sq_add_cos_sq θ
  linear_combination (cos θ ^ 2 * 3 / 2 + √3 ^ 2 * sin θ ^ 2 / 2) * h2 + sin θ ^ 2 * h3 + 3 * hcs

/-- „Born-Struktur“: mit |A| = √2/3 ist 3|A| = √2 und |A|² = 2/9. -/
theorem ein_matrixelement : 3 * (√2 / 3) = √2 ∧ (√2 / 3) ^ 2 = 2 / 9 := by
  constructor
  · ring
  · rw [div_pow, sq_sqrt (by norm_num)]; norm_num

/-! ## 4. Zahlenwerte für θ = 2/9 -/

lemma exp_nah :
    ‖Complex.exp ((2 / 9 : ℝ) * Complex.I) -
      ∑ m ∈ Finset.range 12, ((2 / 9 : ℝ) * Complex.I) ^ m / (m.factorial : ℂ)‖ ≤ 1 / 10 ^ 16 := by
  have hn : ‖((2 / 9 : ℝ) : ℂ) * Complex.I‖ = 2 / 9 := by
    rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real]; norm_num
  refine (Complex.exp_bound (by rw [hn]; norm_num) (by norm_num : 0 < 12)).trans ?_
  rw [hn]; norm_num [Nat.factorial]

/-- Kosinus- und Sinusreihe bis zur elften Potenz. -/
noncomputable def C : ℝ := 1 - (2/9)^2/2 + (2/9)^4/24 - (2/9)^6/720 + (2/9)^8/40320 - (2/9)^10/3628800
noncomputable def S : ℝ :=
  (2/9) - (2/9)^3/6 + (2/9)^5/120 - (2/9)^7/5040 + (2/9)^9/362880 - (2/9)^11/39916800

lemma reihe : ∑ m ∈ Finset.range 12, ((2 / 9 : ℝ) * Complex.I) ^ m / (m.factorial : ℂ)
    = (C : ℂ) + (S : ℂ) * Complex.I := by
  have h2 : Complex.I ^ 2 = -1 := Complex.I_sq
  have h3 : Complex.I ^ 3 = -Complex.I := by rw [pow_succ, h2]; ring
  have h4 : Complex.I ^ 4 = 1 := Complex.I_pow_four
  have h5 : Complex.I ^ 5 = Complex.I := by rw [pow_succ, h4]; ring
  have h6 : Complex.I ^ 6 = -1 := by rw [pow_succ, h5]; simp
  have h7 : Complex.I ^ 7 = -Complex.I := by rw [pow_succ, h6]; ring
  have h8 : Complex.I ^ 8 = 1 := by rw [show 8 = 4 * 2 by norm_num, pow_mul, h4]; norm_num
  have h9 : Complex.I ^ 9 = Complex.I := by rw [pow_succ, h8]; ring
  have h10 : Complex.I ^ 10 = -1 := by rw [pow_succ, h9]; simp
  have h11 : Complex.I ^ 11 = -Complex.I := by rw [pow_succ, h10]; ring
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, mul_pow, h2, h3, h4, h5, h6, h7, h8, h9,
    h10, h11, C, S, Nat.factorial]
  push_cast
  ring

theorem cos_wert : |cos (2 / 9) - C| ≤ 1 / 10 ^ 16 := by
  have h := (Complex.abs_re_le_norm _).trans exp_nah
  rw [reihe, Complex.sub_re, Complex.exp_ofReal_mul_I_re] at h
  simpa using h

theorem sin_wert : |sin (2 / 9) - S| ≤ 1 / 10 ^ 16 := by
  have h := (Complex.abs_im_le_norm _).trans exp_nah
  rw [reihe, Complex.sub_im, Complex.exp_ofReal_mul_I_im] at h
  simpa using h

lemma sqrt2_schranken : (1.41421356237 : ℝ) < √2 ∧ √2 < 1.41421356238 := by
  constructor
  · rw [lt_sqrt (by norm_num)]; norm_num
  · rw [sqrt_lt' (by norm_num)]; norm_num

lemma sqrt3_schranken : (1.73205080756 : ℝ) < √3 ∧ √3 < 1.73205080757 := by
  constructor
  · rw [lt_sqrt (by norm_num)]; norm_num
  · rw [sqrt_lt' (by norm_num)]; norm_num

lemma cos_schranken : (0.975410085389 : ℝ) < cos (2/9) ∧ cos (2/9) < 0.975410085390 := by
  have h := abs_le.mp cos_wert
  have h1 : (0.9754100853892 : ℝ) < C := by unfold C; norm_num
  have h2 : C < 0.9754100853898 := by unfold C; norm_num
  have h3 : (1 : ℝ) / 10 ^ 16 < 1 / 10 ^ 13 := by norm_num
  constructor
  · linarith [h.1]
  · linarith [h.2]

lemma sin_schranken : (0.220397743456 : ℝ) < sin (2/9) ∧ sin (2/9) < 0.220397743457 := by
  have h := abs_le.mp sin_wert
  have h1 : (0.2203977434560 : ℝ) + 1 / 10 ^ 13 < S := by unfold S; norm_num
  have h2 : S < 0.2203977434565 := by unfold S; norm_num
  have h3 : (1 : ℝ) / 10 ^ 16 < 1 / 10 ^ 13 := by norm_num
  constructor
  · linarith [h.1]
  · linarith [h.2]

/-- Schranken für a₀ (Tau), a₁ (Elektron), a₂ (Myon) bei θ = 2/9. -/
lemma a_schranken :
    (0.0403499082 : ℝ) < a (2/9) 1 ∧ a (2/9) 1 < 0.0403499083 ∧
    (0.5802119201 : ℝ) < a (2/9) 2 ∧ a (2/9) 2 < 0.5802119202 ∧
    (2.3794381716 : ℝ) < a (2/9) 0 ∧ a (2/9) 0 < 2.3794381717 := by
  obtain ⟨c1, c2⟩ := cos_schranken
  obtain ⟨s1, s2⟩ := sin_schranken
  obtain ⟨u1, u2⟩ := sqrt2_schranken
  obtain ⟨v1, v2⟩ := sqrt3_schranken
  -- Produkte √2·cos und √2·√3·sin einschließen
  have p1 : (1.41421356237 * 0.975410085389 : ℝ) < √2 * cos (2/9) :=
    mul_lt_mul'' u1 c1 (by norm_num) (by norm_num)
  have p2 : √2 * cos (2/9) < 1.41421356238 * 0.975410085390 :=
    mul_lt_mul'' u2 c2 (by positivity) (by linarith)
  have q1 : (1.41421356237 * 1.73205080756 : ℝ) < √2 * √3 :=
    mul_lt_mul'' u1 v1 (by norm_num) (by norm_num)
  have q2 : √2 * √3 < 1.41421356238 * 1.73205080757 :=
    mul_lt_mul'' u2 v2 (by positivity) (by positivity)
  have r1 : (1.41421356237 * 1.73205080756 * 0.220397743456 : ℝ) < √2 * √3 * sin (2/9) :=
    mul_lt_mul'' q1 s1 (by norm_num) (by norm_num)
  have r2 : √2 * √3 * sin (2/9) < 1.41421356238 * 1.73205080757 * 0.220397743457 :=
    mul_lt_mul'' q2 s2 (by positivity) (by linarith)
  have e0 : a (2/9) 0 = 1 + √2 * cos (2/9) := by simp only [a, cos_plus0]
  have e1 : a (2/9) 1 = 1 - √2 * cos (2/9) / 2 - √2 * √3 * sin (2/9) / 2 := by
    simp only [a, cos_plus1]; ring
  have e2 : a (2/9) 2 = 1 - √2 * cos (2/9) / 2 + √2 * √3 * sin (2/9) / 2 := by
    simp only [a, cos_plus2]; ring
  rw [e0, e1, e2]
  norm_num at p1 p2 r1 r2
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- Das exakte Paar (√2, 2/9): 206,7702 < m_μ/m_e < 206,7704. -/
theorem myon_elektron :
    (206.7702 : ℝ) < (a (2/9) 2 / a (2/9) 1) ^ 2 ∧ (a (2/9) 2 / a (2/9) 1) ^ 2 < 206.7704 := by
  obtain ⟨e1, e2, m1, m2, -, -⟩ := a_schranken
  have he : (0 : ℝ) < a (2/9) 1 := by linarith
  rw [div_pow, lt_div_iff₀ (by positivity), div_lt_iff₀ (by positivity)]
  constructor <;> nlinarith

/-- Der CODATA-Wert 206,7682827 mit Unsicherheit 0,0000046 liegt nicht in diesem Bereich. -/
theorem codata_ausserhalb :
    (206.7682827 : ℝ) + 100 * 0.0000046 < (a (2/9) 2 / a (2/9) 1) ^ 2 := by
  have := myon_elektron.1; norm_num at this ⊢; linarith

/-- 3477,4 < m_τ/m_e < 3477,5. -/
theorem tau_elektron :
    (3477.4 : ℝ) < (a (2/9) 0 / a (2/9) 1) ^ 2 ∧ (a (2/9) 0 / a (2/9) 1) ^ 2 < 3477.5 := by
  obtain ⟨e1, e2, -, -, t1, t2⟩ := a_schranken
  have he : (0 : ℝ) < a (2/9) 1 := by linarith
  rw [div_pow, lt_div_iff₀ (by positivity), div_lt_iff₀ (by positivity)]
  constructor <;> nlinarith

/-! ## 5. φ-Skelett in Zahlen -/

theorem skelett_werte :
    (3476.4 : ℝ) < 74 * φ ^ 8 ∧ 74 * φ ^ 8 < 3476.5 ∧ (205.6 : ℝ) < 30 * φ ^ 4 ∧ 30 * φ ^ 4 < 205.7 := by
  have h1 : (2.2360679 : ℝ) < √5 := by rw [lt_sqrt (by norm_num)]; norm_num
  have h2 : √5 < 2.2360680 := by rw [sqrt_lt' (by norm_num)]; norm_num
  rw [phi8, phi4]
  unfold goldenRatio
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

end FfgftMathlib.GoldeneGewichte
