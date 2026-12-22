/-
  Z₃-Zirkulant und Koide-Größe – allgemein für alle Phasen und Amplituden
  Dok. 352, 353, 367, 369, 372 (Koide-Quotient der Multipletts), 402, A110, A120

  Bewiesen wird:
  1. Summe und Quadratsumme der Amplituden c + d·cos(θ + 2πk/3).
  2. Q = 1/3 + d²/(6c²), also unabhängig von θ; Q = 2/3 genau für d² = 2c².
  3. Q ist unabhängig von einem gemeinsamen Faktor (v, K_frak, SI-Projektion).
  4. Die Zirkulantform legt nichts fest: JEDES reelle Tripel hat diese Form.
     Aussagekraft haben erst d/c und θ, nicht die Form selbst.
  5. 1/3 ≤ Q ≤ 1 für nichtnegative Wurzeln; damit liegt 2/9 nicht im Bild von Q.
  6. n Massen: Q·n ≥ 1, und Q·n = 1 genau bei gleichen Massen (für n = 3 ausgeführt).
     "Nahezu entartet" gibt also nur näherungsweise 1.
  7. "Drei Wege zu 2/3" treffen sich genau bei D = 3.

  Nicht Gegenstand: warum d/c = √2 und θ = 2/9 sein sollen.
-/
import Mathlib

open Real

namespace FfgftMathlib.ZirkulantKoide

/-- Amplitude √m_k = c + d·cos(θ + 2πk/3). -/
noncomputable def amp (c d θ : ℝ) (k : ℕ) : ℝ := c + d * cos (θ + 2 * π * k / 3)

/-- Koide-Größe als Funktion der Wurzeln x_k = √m_k. -/
noncomputable def Q (x y z : ℝ) : ℝ := (x ^ 2 + y ^ 2 + z ^ 2) / (x + y + z) ^ 2

lemma cos_zwei_pi_drittel : cos (2 * π / 3) = -(1 / 2) := by
  have h : 2 * π / 3 = π - π / 3 := by ring
  rw [h, cos_pi_sub, cos_pi_div_three]

lemma sin_zwei_pi_drittel : sin (2 * π / 3) = √3 / 2 := by
  have h : 2 * π / 3 = π - π / 3 := by ring
  rw [h, sin_pi_sub, sin_pi_div_three]

lemma cos_vier_pi_drittel : cos (4 * π / 3) = -(1 / 2) := by
  have h : 4 * π / 3 = π / 3 + π := by ring
  rw [h, cos_add_pi, cos_pi_div_three]

lemma sin_vier_pi_drittel : sin (4 * π / 3) = -(√3 / 2) := by
  have h : 4 * π / 3 = π / 3 + π := by ring
  rw [h, sin_add_pi, sin_pi_div_three]

lemma amp0 (c d θ : ℝ) : amp c d θ 0 = c + d * cos θ := by simp [amp]

lemma amp1 (c d θ : ℝ) :
    amp c d θ 1 = c + d * (-(1 / 2) * cos θ - √3 / 2 * sin θ) := by
  have h : θ + 2 * π * ((1 : ℕ) : ℝ) / 3 = θ + 2 * π / 3 := by push_cast; ring
  rw [amp, h, cos_add, cos_zwei_pi_drittel, sin_zwei_pi_drittel]; ring

lemma amp2 (c d θ : ℝ) :
    amp c d θ 2 = c + d * (-(1 / 2) * cos θ + √3 / 2 * sin θ) := by
  have h : θ + 2 * π * ((2 : ℕ) : ℝ) / 3 = θ + 4 * π / 3 := by push_cast; ring
  rw [amp, h, cos_add, cos_vier_pi_drittel, sin_vier_pi_drittel]; ring

/-! ## 1. Summen -/

theorem summe (c d θ : ℝ) : amp c d θ 0 + amp c d θ 1 + amp c d θ 2 = 3 * c := by
  rw [amp0, amp1, amp2]; ring

theorem quadratsumme (c d θ : ℝ) :
    amp c d θ 0 ^ 2 + amp c d θ 1 ^ 2 + amp c d θ 2 ^ 2 = 3 * c ^ 2 + 3 / 2 * d ^ 2 := by
  have h3 : √3 ^ 2 = 3 := sq_sqrt (by norm_num)
  have hs := sin_sq_add_cos_sq θ
  rw [amp0, amp1, amp2]
  linear_combination (d ^ 2 / 2 * sin θ ^ 2) * h3 + (3 / 2 * d ^ 2) * hs

/-! ## 2. Die Koide-Größe -/

/-- Dok. 352/353: Q = 1/3 + d²/(6c²). -/
theorem Q_zirkulant (c d θ : ℝ) (hc : c ≠ 0) :
    Q (amp c d θ 0) (amp c d θ 1) (amp c d θ 2) = 1 / 3 + d ^ 2 / (6 * c ^ 2) := by
  rw [Q, summe, quadratsumme]; field_simp; ring

/-- Q hängt nicht von der Phase ab ("Betragskanal ist blind", A120). -/
theorem Q_phasenblind (c d θ θ' : ℝ) (hc : c ≠ 0) :
    Q (amp c d θ 0) (amp c d θ 1) (amp c d θ 2)
      = Q (amp c d θ' 0) (amp c d θ' 1) (amp c d θ' 2) := by
  rw [Q_zirkulant c d θ hc, Q_zirkulant c d θ' hc]

/-- Q = 2/3 genau dann, wenn d² = 2c². -/
theorem Q_zwei_drittel_gdw (c d θ : ℝ) (hc : c ≠ 0) :
    Q (amp c d θ 0) (amp c d θ 1) (amp c d θ 2) = 2 / 3 ↔ d ^ 2 = 2 * c ^ 2 := by
  rw [Q_zirkulant c d θ hc]
  have h6 : (6 * c ^ 2) ≠ 0 := by positivity
  constructor
  · intro h
    have h1 : d ^ 2 / (6 * c ^ 2) = 1 / 3 := by linarith
    rw [div_eq_iff h6] at h1; linarith
  · intro h; rw [h]; field_simp; ring

/-- Für positives c und d: Q = 2/3 genau für d = √2·c. -/
theorem Q_zwei_drittel_gdw_wurzel (c d θ : ℝ) (hc : 0 < c) (hd : 0 ≤ d) :
    Q (amp c d θ 0) (amp c d θ 1) (amp c d θ 2) = 2 / 3 ↔ d = √2 * c := by
  rw [Q_zwei_drittel_gdw c d θ hc.ne']
  have h2 : √2 ^ 2 = 2 := sq_sqrt (by norm_num)
  constructor
  · intro h
    have h3 : d ^ 2 = (√2 * c) ^ 2 := by rw [mul_pow, h2]; exact h
    exact (pow_left_inj₀ hd (by positivity) (by norm_num)).mp h3
  · intro h; rw [h, mul_pow, h2]

/-- Normierung (Dok. 369): Σ(1 + √2 cos)² = 6, also M = (m₀ + m₁ + m₂)/6. -/
theorem normierung_sechs (θ : ℝ) :
    amp 1 √2 θ 0 ^ 2 + amp 1 √2 θ 1 ^ 2 + amp 1 √2 θ 2 ^ 2 = 6 := by
  rw [quadratsumme, sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]; norm_num

/-! ## 3. Gemeinsame Faktoren -/

/-- Ein gemeinsamer Faktor der Massen (hier μ² auf √m-Ebene μ) ändert Q nicht. -/
theorem Q_skaleninvariant (μ x y z : ℝ) (hμ : μ ≠ 0) :
    Q (μ * x) (μ * y) (μ * z) = Q x y z := by
  unfold Q
  have h1 : (μ * x) ^ 2 + (μ * y) ^ 2 + (μ * z) ^ 2 = μ ^ 2 * (x ^ 2 + y ^ 2 + z ^ 2) := by ring
  have h2 : (μ * x + μ * y + μ * z) ^ 2 = μ ^ 2 * (x + y + z) ^ 2 := by ring
  rw [h1, h2, mul_div_mul_left _ _ (pow_ne_zero 2 hμ)]

/-! ## 4. Die Form allein sagt nichts -/

/-- Jedes reelle Tripel lässt sich als Z₃-Zirkulant schreiben (drei Zahlen, drei Parameter). -/
theorem jedes_tripel (x y z : ℝ) :
    ∃ c d θ : ℝ, 0 ≤ d ∧ x = amp c d θ 0 ∧ y = amp c d θ 1 ∧ z = amp c d θ 2 := by
  set c := (x + y + z) / 3 with hc
  set w : ℂ := ⟨x - c, (z - y) / √3⟩ with hw
  have h3 : √3 ^ 2 = 3 := sq_sqrt (by norm_num)
  have h30 : √3 ≠ 0 := by positivity
  have hre : ‖w‖ * cos w.arg = x - c := Complex.norm_mul_cos_arg w
  have him : ‖w‖ * sin w.arg = (z - y) / √3 := Complex.norm_mul_sin_arg w
  have hs : √3 * ((z - y) / √3) = z - y := by field_simp
  refine ⟨c, ‖w‖, w.arg, norm_nonneg _, ?_, ?_, ?_⟩
  · rw [amp0, hre]; ring
  · rw [amp1]
    have : ‖w‖ * (-(1 / 2) * cos w.arg - √3 / 2 * sin w.arg)
        = -(1 / 2) * (‖w‖ * cos w.arg) - 1 / 2 * (√3 * (‖w‖ * sin w.arg)) := by ring
    rw [this, hre, him, hs, hc]; ring
  · rw [amp2]
    have : ‖w‖ * (-(1 / 2) * cos w.arg + √3 / 2 * sin w.arg)
        = -(1 / 2) * (‖w‖ * cos w.arg) + 1 / 2 * (√3 * (‖w‖ * sin w.arg)) := by ring
    rw [this, hre, him, hs, hc]; ring

/-! ## 5. Wertebereich -/

theorem Q_untere_schranke (x y z : ℝ) (h : x + y + z ≠ 0) : 1 / 3 ≤ Q x y z := by
  rw [Q, le_div_iff₀ (by positivity)]
  nlinarith [sq_nonneg (x - y), sq_nonneg (y - z), sq_nonneg (z - x)]

theorem Q_obere_schranke (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (h : x + y + z ≠ 0) : Q x y z ≤ 1 := by
  rw [Q, div_le_one (by positivity)]
  nlinarith [mul_nonneg hx hy, mul_nonneg hy hz, mul_nonneg hz hx]

/-- 2/9 kann kein Wert der Koide-Größe sein (A120). -/
theorem zwei_neuntel_nicht_im_bild (x y z : ℝ) (h : x + y + z ≠ 0) : Q x y z ≠ 2 / 9 := by
  have := Q_untere_schranke x y z h
  intro h2; rw [h2] at this; norm_num at this

/-! ## 6. Entartete Multipletts (Dok. 372) -/

/-- Allgemein: n·Σx² ≥ (Σx)², also Q·n ≥ 1. -/
theorem multiplett_mindestens_eins {n : ℕ} (x : Fin n → ℝ) (h : 0 < ∑ i, x i) :
    1 ≤ (∑ i, x i ^ 2) / (∑ i, x i) ^ 2 * n := by
  have hcs := sq_sum_le_card_mul_sum_sq (s := (Finset.univ : Finset (Fin n))) (f := x)
  simp only [Finset.card_univ, Fintype.card_fin] at hcs
  rw [div_mul_eq_mul_div, le_div_iff₀ (by positivity)]
  linarith

/-- Q·3 = 1 genau dann, wenn alle drei Massen gleich sind. -/
theorem triplett_eins_gdw_gleich (x y z : ℝ) (h : x + y + z ≠ 0) :
    Q x y z * 3 = 1 ↔ x = y ∧ y = z := by
  have hp : (x + y + z) ^ 2 ≠ 0 := pow_ne_zero 2 h
  rw [Q, div_mul_eq_mul_div, div_eq_one_iff_eq hp]
  constructor
  · intro h1
    have h2 : (x - y) ^ 2 + (y - z) ^ 2 + (z - x) ^ 2 = 0 := by nlinarith
    have a1 : (x - y) ^ 2 = 0 := by nlinarith [sq_nonneg (x - y), sq_nonneg (y - z), sq_nonneg (z - x)]
    have a2 : (y - z) ^ 2 = 0 := by nlinarith [sq_nonneg (x - y), sq_nonneg (y - z), sq_nonneg (z - x)]
    exact ⟨by linarith [pow_eq_zero_iff (two_ne_zero) |>.mp a1],
           by linarith [pow_eq_zero_iff (two_ne_zero) |>.mp a2]⟩
  · rintro ⟨rfl, rfl⟩; ring

/-! ## 7. Drei Wege zu 2/3 (A110) -/

theorem drei_wege_gdw_D3 (D : ℝ) (hD : 0 < D) :
    (1 - 1 / D = 2 / D ↔ D = 3) ∧ (1 / 2 * (1 + 1 / D) = 2 / D ↔ D = 3) := by
  have h0 : D ≠ 0 := hD.ne'
  constructor
  · constructor
    · intro h; field_simp at h; linarith
    · rintro rfl; norm_num
  · constructor
    · intro h; field_simp at h
      have h4 : D + 1 = 4 := mul_right_cancel₀ h0 (h.trans (by ring))
      linarith
    · rintro rfl; norm_num

end FfgftMathlib.ZirkulantKoide
