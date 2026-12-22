/-
  Leptonleiter und Ein-Anker-Kette: Dok. 006, 122, 133, 338, 351, 352, 369, 383, 388, A040, A100

  m_i = r_i·ξ^{p_i}·v·K mit (r, p) = (4/3, 3/2), (16/5, 1), (25/9, 2/3), ξ = 4/30000.
  Bewiesen wird, was aus diesen Eingaben folgt; die Wahl der r_i und p_i ist nicht Gegenstand.

  1. Verhältnisse: v und K kürzen sich heraus; m_μ/m_e = (12/5)·ξ^{−1/2} = 120√3,
     (m_μ/m_e)² = 43200, (m_τ/m_μ)³ = (125/144)³·7500.
  2. Zahlen: 207,846 < m_μ/m_e < 207,847 und 16,991 < m_τ/m_μ < 16,992.
  3. A040/Dok. 133: der „geometrische“ Wert 5√3/18·10⁻² ist genau (5/12)·√ξ. Gleichsetzen
     mit (c_e/c_μ)·√ξ gibt c_e/c_μ = 5/12 und keine Bedingung an D_f, solange die
     Funktion f(D_f) = c_e/c_μ nicht angegeben ist.
  4. 1/α = K/(ξ·54) = 3700/27; in 43200 und 54 steckt |GF(27)| = 27.
  5. Ein Anker (Dok. 383): v = ξ⁴E_P/(5π) eingesetzt gibt m_i = r_i/(5π)·ξ^{p_i+4}·E_P.
  6. Dok. 388: H₀E_P/m_e² = (15π²/8)·ξ^{9/2}, T⁴ = 16H₀m_e³, Ω_γ = (4096/10125)·ξ.
-/
import Mathlib

open Real

namespace FfgftMathlib.Leptonleiter

noncomputable def ξ : ℝ := 4 / 30000

lemma xi_pos : 0 < ξ := by unfold ξ; norm_num
lemma xi_wert : ξ = 1 / 7500 := by unfold ξ; norm_num

/-- Bare Masse mit Skala v und uniformem Faktor K. -/
noncomputable def m (r p v K : ℝ) : ℝ := r * ξ ^ p * v * K

/-! ## 1. Verhältnisse -/

/-- v und K kürzen sich in jedem Verhältnis heraus. -/
theorem verhaeltnis (r₁ p₁ r₂ p₂ v K : ℝ) (hv : v ≠ 0) (hK : K ≠ 0) (h1 : r₁ ≠ 0) :
    m r₂ p₂ v K / m r₁ p₁ v K = r₂ / r₁ * ξ ^ (p₂ - p₁) := by
  have hx := (rpow_pos_of_pos xi_pos p₁).ne'
  unfold m
  rw [rpow_sub xi_pos]
  field_simp
  ring

lemma sqrt_7500 : √7500 = 50 * √3 := by
  rw [show (7500 : ℝ) = 50 ^ 2 * 3 by norm_num, sqrt_mul (by norm_num), sqrt_sq (by norm_num)]

/-- ξ^{−1/2} = 50√3. -/
lemma xi_minus_halb : ξ ^ (1 - 3 / 2 : ℝ) = 50 * √3 := by
  rw [show (1 - 3 / 2 : ℝ) = -(1 / 2) by norm_num, rpow_neg xi_pos.le, ← sqrt_eq_rpow, xi_wert,
    ← sqrt_inv, show ((1 : ℝ) / 7500)⁻¹ = 7500 by norm_num, sqrt_7500]

/-- m_μ/m_e = 120√3. -/
theorem myon_elektron (v K : ℝ) (hv : v ≠ 0) (hK : K ≠ 0) :
    m (16/5) 1 v K / m (4/3) (3/2) v K = 120 * √3 := by
  rw [verhaeltnis _ _ _ _ v K hv hK (by norm_num), xi_minus_halb]; ring

/-- (m_μ/m_e)² = 43200 = 8²·5²·27. -/
theorem quadrat_43200 (v K : ℝ) (hv : v ≠ 0) (hK : K ≠ 0) :
    (m (16/5) 1 v K / m (4/3) (3/2) v K) ^ 2 = 43200 ∧ (43200 : ℝ) = 8 ^ 2 * 5 ^ 2 * 27 := by
  rw [myon_elektron v K hv hK, mul_pow, sq_sqrt (by norm_num)]; norm_num

/-- (m_τ/m_μ)³ = (125/144)³·7500. -/
theorem tau_myon_kubisch (v K : ℝ) (hv : v ≠ 0) (hK : K ≠ 0) :
    (m (25/9) (2/3) v K / m (16/5) 1 v K) ^ 3 = (125 / 144) ^ 3 * 7500 := by
  rw [verhaeltnis _ _ _ _ v K hv hK (by norm_num), mul_pow, ← rpow_natCast (ξ ^ _) 3,
    ← rpow_mul xi_pos.le, show ((2 / 3 - 1 : ℝ) * ((3 : ℕ) : ℝ)) = -1 by norm_num, rpow_neg_one,
    xi_wert]
  norm_num

/-! ## 2. Zahlenwerte -/

theorem myon_elektron_zahl : (207.846 : ℝ) < 120 * √3 ∧ 120 * √3 < 207.847 := by
  have h1 : (1.73205 : ℝ) < √3 := by rw [lt_sqrt (by norm_num)]; norm_num
  have h2 : √3 < 1.732051 := by rw [sqrt_lt' (by norm_num)]; norm_num
  constructor <;> linarith

/-- Abstand zum gemessenen 206,7683: zwischen 0,52 % und 0,53 %. -/
theorem abstand_messung :
    (0.0052 : ℝ) < 120 * √3 / 206.7683 - 1 ∧ 120 * √3 / 206.7683 - 1 < 0.0053 := by
  obtain ⟨h1, h2⟩ := myon_elektron_zahl
  constructor
  · rw [lt_sub_iff_add_lt, lt_div_iff₀ (by norm_num)]; linarith
  · rw [sub_lt_iff_lt_add, div_lt_iff₀ (by norm_num)]; linarith

/-- Ist x³ = (125/144)³·7500 und x > 0, so liegt x zwischen 16,991 und 16,992. -/
theorem tau_myon_zahl (x : ℝ) (hx : 0 < x) (h : x ^ 3 = (125 / 144) ^ 3 * 7500) :
    16.991 < x ∧ x < 16.992 := by
  constructor
  · by_contra hc
    have : x ^ 3 ≤ 16.991 ^ 3 := pow_le_pow_left₀ hx.le (not_lt.mp hc) 3
    rw [h] at this; norm_num at this
  · by_contra hc
    have : (16.992 : ℝ) ^ 3 ≤ x ^ 3 := pow_le_pow_left₀ (by norm_num) (not_lt.mp hc) 3
    rw [h] at this; norm_num at this

/-! ## 3. Die beiden Wege aus Dok. 133 und A040 -/

/-- Der geometrische Wert 5√3/18·10⁻² ist der Leiterwert (5/12)·√ξ. -/
theorem zwei_wege : 5 * √3 / 18 * (1 / 100) = 5 / 12 * √ξ := by
  have h : √ξ = √3 / 150 := by
    rw [show ξ = 3 / 150 ^ 2 by unfold ξ; norm_num, sqrt_div (by norm_num), sqrt_sq (by norm_num)]
  rw [h]; ring

/-- Die Konsistenzbedingung legt c_e/c_μ = 5/12 fest, mehr nicht. -/
theorem konsistenzbedingung (c : ℝ) : c * √ξ = 5 * √3 / 18 * (1 / 100) ↔ c = 5 / 12 := by
  rw [zwei_wege]
  have h : √ξ ≠ 0 := (sqrt_pos.mpr xi_pos).ne'
  exact mul_left_inj' h

/-- Für jede Zahl D gibt es Funktionen f mit f(D) = 5/12; ohne Angabe von f folgt kein D. -/
theorem kein_D_ohne_f (D : ℝ) : ∃ f : ℝ → ℝ, StrictMono f ∧ f D * √ξ = 5 * √3 / 18 * (1 / 100) :=
  ⟨fun x => x - D + 5 / 12, fun _ _ h => by simpa using h,
    (konsistenzbedingung _).mpr (by simp)⟩

/-! ## 4. Feinstruktur -/

theorem alpha_bruch : (74 / 75 : ℚ) / ((4 / 30000) * 54) = 3700 / 27 ∧ (54 : ℚ) = 2 * 27 := by
  norm_num

/-- 3700/27 gegen 137,035999: relativ zwischen 7,5·10⁻⁶ und 7,6·10⁻⁶. -/
theorem alpha_abstand : (7.5 / 10 ^ 6 : ℚ) < 3700 / 27 / 137.035999 - 1 ∧
    (3700 / 27 / 137.035999 - 1 : ℚ) < 7.6 / 10 ^ 6 := by norm_num

/-! ## 5. Ein Anker ohne v (Dok. 383) -/

/-- v = E_P/(f⁴·(π/2)·10) mit f = 1/ξ ist ξ⁴E_P/(5π); eingesetzt fällt v heraus. -/
theorem v_faellt_heraus (r p EP : ℝ) :
    EP / ((1 / ξ) ^ 4 * (π / 2) * 10) = ξ ^ 4 * EP / (5 * π) ∧
    m r p (ξ ^ 4 * EP / (5 * π)) 1 = r / (5 * π) * ξ ^ (p + 4) * EP := by
  have hx := xi_pos.ne'
  have hp := pi_ne_zero
  constructor
  · field_simp; ring
  · unfold m
    rw [rpow_add xi_pos, show (4 : ℝ) = ((4 : ℕ) : ℝ) by norm_num, rpow_natCast]
    field_simp
    ring

/-- Empfindlichkeit: aus v = m_e/(r·ξ^{3/2}) folgt d ln v/d ln x = −3/2. -/
theorem empfindlichkeit (me r : ℝ) (hm : 0 < me) (hr : 0 < r) (t : ℝ) :
    HasDerivAt (fun t : ℝ => log (me / (r * (exp t) ^ (3 / 2 : ℝ)))) (-(3 / 2)) t := by
  have h : (fun t : ℝ => log (me / (r * (exp t) ^ (3 / 2 : ℝ)))) =
      fun t => log me - log r - t * (3 / 2) := by
    funext t
    rw [log_div hm.ne' (by positivity), log_mul hr.ne' (by positivity), ← exp_mul, log_exp]
    ring
  rw [h]
  simpa using ((hasDerivAt_id t).mul_const (3 / 2 : ℝ)).const_sub (log me - log r)

/-! ## 6. H₀, T_CMB und Ω_γ (Dok. 388) -/

/-- Mit H₀ = (π/2)ξ¹⁰m und m = (4/3)/(5π)·s¹¹·E_P, s = √ξ, ist H₀E_P/m² = (15π²/8)·s⁹. -/
theorem hubble_planck (s EP : ℝ) (hs : 0 < s) (hE : 0 < EP) :
    let me := 4 / 3 / (5 * π) * s ^ 11 * EP
    let H := π / 2 * (s ^ 2) ^ 10 * me
    H * EP / me ^ 2 = 15 * π ^ 2 / 8 * s ^ 9 := by
  have h1 := hs.ne'
  have h2 := hE.ne'
  have h3 := pi_ne_zero
  intro me H
  simp only [me, H]
  field_simp
  ring

/-- T⁴ = 8πx¹⁰m⁴ und H₀ = (π/2)x¹⁰m geben T⁴ = 16H₀m³: ξ fällt heraus. -/
theorem cmb_hubble (T x me H : ℝ) (hT : T ^ 4 = 8 * π * x ^ 10 * me ^ 4)
    (hH : H = π / 2 * x ^ 10 * me) : T ^ 4 = 16 * H * me ^ 3 := by
  rw [hT, hH]; ring

/-- Ω_γ = (π²/15)T⁴ / (3H²E_P²/(8π)) = (4096/10125)·ξ mit den Formen von oben (x = s²). -/
theorem omega_gamma (s EP : ℝ) (hs : 0 < s) (hE : 0 < EP) :
    let me := 4 / 3 / (5 * π) * s ^ 11 * EP
    let H := π / 2 * (s ^ 2) ^ 10 * me
    (π ^ 2 / 15 * (8 * π * (s ^ 2) ^ 10 * me ^ 4)) / (3 * H ^ 2 * EP ^ 2 / (8 * π)) =
      4096 / 10125 * s ^ 2 := by
  have h1 := hs.ne'
  have h2 := hE.ne'
  have h3 := pi_ne_zero
  intro me H
  simp only [me, H]
  field_simp
  ring

end FfgftMathlib.Leptonleiter
