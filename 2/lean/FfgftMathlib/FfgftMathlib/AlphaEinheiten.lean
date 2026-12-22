/-
  α, Einheiten und der SI-Anschluss: Dok. 011, 370, 383, 385, 386, 394, 395, A130, A190

  Bewiesen wird:
  1. e² = 4πα; mit α = 1 ist e = √(4π), und α = (e_hist/e_geo)².
  2. r_e : λ_C : a₀ = α : 1 : α⁻¹ für jede Masse; α unterscheidet die Teilchen nicht.
  3. Grundform: ξE₀² = 1 ⟺ E₀² = 7500, und ξ = λ_e·λ_μ.
  4. Vakuumformel aus Dok. 385: λ_h²v²e²/(64π⁴ε₀ħc·m_h²) = ξ_EFT·α, und mit m_h² = 2λ_h v²
     ist ξ_EFT = λ_h/(32π³) = m_h²/(64π³v²). Für m_h ∈ [125,0; 125,3] GeV und v = 246,22 GeV
     liegt ξ_EFT zwischen 2 % und 3 % unter 4/30000. Es ist also eine Konsistenzprüfung und
     keine exakte Herleitung.
  5. m_e c² = 2Ry/α².
  6. K_α = ξ·m_e·m_μ/α liegt zwischen 0,98649 und 0,98651, relativ 1,6 bis 1,7·10⁻⁴ unter
     74/75; davon stammen rund 161 ppm aus m_e m_μ gegen 54 und 7,6 ppm aus 3700/27.
  7. Ein Freiheitsgrad: verhältnisbildende Größen (homogen vom Grad 0) ändern sich unter einem
     gemeinsamen Faktor nicht; eine einzige Größe vom Grad k ≠ 0 legt den Faktor fest.
-/
import Mathlib

open Real

namespace FfgftMathlib.AlphaEinheiten

/-! ## 1. Ladungseinheit -/

theorem ladung (e α : ℝ) (hα : 0 ≤ α) (he : 0 ≤ e) (h : e ^ 2 = 4 * π * α) :
    e = √(4 * π * α) ∧ (e / √(4 * π)) ^ 2 = α := by
  constructor
  · rw [← h, sqrt_sq he]
  · rw [div_pow, sq_sqrt (by positivity), h]; field_simp

/-! ## 2. Zwei Kugeln -/

/-- r_e = αħ/(mc), λ_C = ħ/(mc), a₀ = ħ/(αmc): die Verhältnisse enthalten die Masse nicht. -/
theorem zwei_kugeln (h c m α : ℝ) (hh : h ≠ 0) (hc : c ≠ 0) (hm : m ≠ 0) (hα : α ≠ 0) :
    (α * h / (m * c)) / (h / (m * c)) = α ∧ (h / (α * m * c)) / (h / (m * c)) = α⁻¹ := by
  constructor
  · field_simp
  · field_simp; ring

/-- Coulomb-Energie zu Quantenenergie auf derselben Kugel ist α für jeden Radius. -/
theorem jede_kugel (h c α r : ℝ) (hh : h ≠ 0) (hc : c ≠ 0) (hr : r ≠ 0) :
    (α * h * c / r) / (h * c / r) = α := by field_simp; ring

/-! ## 3. Grundform -/

theorem grundform (E : ℝ) : 4 / 30000 * E ^ 2 = 1 ↔ E ^ 2 = 7500 := by
  constructor <;> intro h <;> linarith

theorem flaeche (ξ me mμ : ℝ) (h1 : me ≠ 0) (h2 : mμ ≠ 0) :
    ξ * (me * mμ) = 1 ↔ ξ = 1 / me * (1 / mμ) := by
  constructor
  · intro h; field_simp; linarith
  · intro h; rw [h]; field_simp

/-! ## 4. Higgs-Ausdruck -/

theorem vakuumformel (l v e ε h c m : ℝ) :
    l ^ 2 * v ^ 2 * e ^ 2 / (64 * π ^ 4 * ε * h * c * m ^ 2) =
      l ^ 2 * v ^ 2 / (16 * π ^ 3 * m ^ 2) * (e ^ 2 / (4 * π * ε * h * c)) := by
  rw [div_mul_div_comm]; congr 1; ring

theorem xi_eft (l v m : ℝ) (hv : v ≠ 0) (hl : l ≠ 0) (h : m ^ 2 = 2 * l * v ^ 2) :
    l ^ 2 * v ^ 2 / (16 * π ^ 3 * m ^ 2) = l / (32 * π ^ 3) ∧
      l / (32 * π ^ 3) = m ^ 2 / (64 * π ^ 3 * v ^ 2) := by
  have := pi_ne_zero
  rw [h]
  constructor <;> field_simp <;> ring

/-- Zahlenwert: 2 bis 3 Prozent unter 4/30000. -/
theorem xi_eft_abstand (m : ℝ) (h1 : 125.0 ≤ m) (h2 : m ≤ 125.3) :
    0.97 * (4 / 30000) < m ^ 2 / (64 * π ^ 3 * 246.22 ^ 2) ∧
      m ^ 2 / (64 * π ^ 3 * 246.22 ^ 2) < 0.98 * (4 / 30000) := by
  have b1 := pi_gt_d6
  have b2 := pi_lt_d6
  have p1 : (3.141592 : ℝ) ^ 3 < π ^ 3 := pow_lt_pow_left₀ b1 (by norm_num) (by norm_num)
  have p2 : π ^ 3 < 3.141593 ^ 3 := pow_lt_pow_left₀ b2 pi_pos.le (by norm_num)
  have m1 : (125.0 : ℝ) ^ 2 ≤ m ^ 2 := pow_le_pow_left₀ (by norm_num) h1 2
  have m2 : m ^ 2 ≤ 125.3 ^ 2 := pow_le_pow_left₀ (by linarith) h2 2
  have hpos : 0 < 64 * π ^ 3 * (246.22 : ℝ) ^ 2 := by positivity
  norm_num at p1 p2 m1 m2
  constructor
  · rw [lt_div_iff₀ hpos]; norm_num; nlinarith
  · rw [div_lt_iff₀ hpos]; norm_num; nlinarith

/-! ## 5. Rydberg -/

theorem rydberg (Ry mc2 α : ℝ) (hα : α ≠ 0) : Ry = α ^ 2 * mc2 / 2 ↔ mc2 = 2 * Ry / α ^ 2 := by
  have : α ^ 2 ≠ 0 := pow_ne_zero 2 hα
  constructor
  · intro h; rw [h]; field_simp
  · intro h; rw [h]; field_simp

/-! ## 6. Der von α verlangte Faktor -/

/-- m_e = 0,51099895 MeV, m_μ = 105,6583755 MeV, α⁻¹ = 137,035999. -/
theorem K_alpha :
    let K : ℚ := 4 / 30000 * (0.51099895 * 105.6583755) * 137.035999
    0.98649 < K ∧ K < 0.98651 ∧ 1.6 / 10 ^ 4 < 1 - K / (74 / 75) ∧ 1 - K / (74 / 75) < 1.7 / 10 ^ 4 := by
  norm_num

/-- Aufteilung: 160 bis 162 ppm im Massenprodukt gegen 54, 7,5 bis 7,6 ppm in 3700/27. -/
theorem aufteilung :
    160 / 10 ^ 6 < (1 - 0.51099895 * 105.6583755 / 54 : ℚ) ∧
      (1 - 0.51099895 * 105.6583755 / 54 : ℚ) < 162 / 10 ^ 6 ∧
    7.5 / 10 ^ 6 < (3700 / 27 / 137.035999 - 1 : ℚ) ∧ (3700 / 27 / 137.035999 - 1 : ℚ) < 7.6 / 10 ^ 6 ∧
    (4 / 30000 * (0.51099895 * 105.6583755) * 137.035999 / (74 / 75) : ℚ) =
      (0.51099895 * 105.6583755 / 54) / (3700 / 27 / 137.035999) := by
  norm_num

/-- G ~ 1/E_P²: +1,34 % in E_P sind zwischen −2,63 % und −2,62 % in G (Dok. 394). -/
theorem G_exponent : (-0.0263 : ℚ) < 1 / 1.0134 ^ 2 - 1 ∧ (1 / 1.0134 ^ 2 - 1 : ℚ) < -0.0262 := by
  norm_num

/-! ## 7. Ein Freiheitsgrad im SI-Sektor -/

/-- Verhältnisse sehen einen gemeinsamen Faktor nicht. -/
theorem verhaeltnis_blind (a b K : ℝ) (hK : K ≠ 0) : (K * a) / (K * b) = a / b :=
  mul_div_mul_left a b hK

/-- Eine Größe vom Grad k ≠ 0 mit einem Messwert legt den Faktor K > 0 eindeutig fest. -/
theorem ein_pilot (k a b : ℝ) (hk : k ≠ 0) (ha : 0 < a) (hb : 0 < b) :
    ∃! K : ℝ, 0 < K ∧ K ^ k * a = b := by
  refine ⟨(b / a) ^ (1 / k), ⟨by positivity, ?_⟩, ?_⟩
  · dsimp only
    rw [← rpow_mul (by positivity), one_div_mul_cancel hk, rpow_one]
    field_simp
  · rintro K ⟨h0, h1⟩
    have : K ^ k = b / a := by rw [eq_div_iff ha.ne']; exact h1
    rw [← this, ← rpow_mul h0.le, mul_one_div_cancel hk, rpow_one]

end FfgftMathlib.AlphaEinheiten
