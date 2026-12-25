/-
  Planckskala und Schwellen: Dok. 012, 045, 325, 329, 350, 374, 376, A140, A150

  Planckeinheiten über ħ, c, G > 0: m_P² = ħc/G, l_P² = ħG/c³.
  Bewiesen wird:
  1. Compton = Schwarzschild: ħ/(mc) = 2Gm/c² ⟺ m² = m_P²/2; kein Bitwert geht ein.
     Radius am Endpunkt: r_s² = 2 l_P².
  2. Entropie am Endpunkt: S = 4πr_s²/(4l_P²) = 2π (nat).
  3. Bitschwelle n(L) = M_coll/(ħ/(cL)) = L/(√2 l_P), linear in L; bei L = 2πl_P/ln 2 ist es
     Matzkes Wert √2·π/ln 2 (zwischen 6,40 und 6,42).
  4. Sektorinformation zu thermischer Information: log₂3 · ln 2 = ln 3.
  5. Clausius und Bekenstein: dS = 1 entspricht |dA| = 4 l_P².
  6. OPH-Zelle L = √P l_P: E_bit = E_P/√P, n = √(P/2), r_s/L = 2/P; Grenze P = 2.
  7. ξ = 2√G·m, also G = ξ²/(4m²): bei festem G gehört dazu genau eine positive Masse,
     m = ξ/(2√G). Die Grundmasse ξ/2 (in Planck-Massen) ergibt G = 1. Mit T·m = 1 ist
     G = (ξ²/4)·T² und m²G = ξ²/4 (Dok. 012, 045, 350).
  8. Umrechnung mit einem Anker: ħc/m_P² = ξ²/(4m)·(ħc·f²/m) für f = 2m/(ξ·m_P)
     (Dok. 012, 045; C_conv·K_frak = ħc·f_e²/m_e).
-/
import Mathlib

open Real

namespace FfgftMathlib.Planckskala

variable (h c G : ℝ)

/-- m_P² und l_P². -/
noncomputable def mP2 : ℝ := h * c / G
noncomputable def lP2 : ℝ := h * G / c ^ 3

/-! ## 1. Kollapsgrenze -/

/-- Compton-Länge = Schwarzschild-Radius genau bei m² = m_P²/2. -/
theorem kollaps (hh : 0 < h) (hc : 0 < c) (hG : 0 < G) (m : ℝ) (hm : 0 < m) :
    h / (m * c) = 2 * G * m / c ^ 2 ↔ m ^ 2 = mP2 h c G / 2 := by
  unfold mP2
  have h1 := hm.ne'; have h2 := hc.ne'; have h3 := hG.ne'
  rw [div_eq_div_iff (by positivity) (by positivity), eq_div_iff two_ne_zero, eq_div_iff h3]
  constructor
  · intro e
    have : c * (m ^ 2 * 2 * G) = c * (h * c) := by linear_combination -e
    exact mul_left_cancel₀ h2 this
  · intro e; linear_combination (-c) * e

/-- Schwarzschild-Radius am Endpunkt: r_s² = 2 l_P². -/
theorem endradius (hc : 0 < c) (hG : 0 < G) (m : ℝ) (hm : m ^ 2 = mP2 h c G / 2) :
    (2 * G * m / c ^ 2) ^ 2 = 2 * lP2 h c G := by
  unfold mP2 at hm; unfold lP2
  have h2 := hc.ne'; have h3 := hG.ne'
  rw [div_pow, mul_pow, mul_pow, hm]
  field_simp; ring

/-- Entropie am Endpunkt: 4πr²/(4l²) = 2π, wenn r² = 2l². -/
theorem endentropie (r l : ℝ) (hl : l ≠ 0) (hr : r ^ 2 = 2 * l ^ 2) :
    4 * π * r ^ 2 / (4 * l ^ 2) = 2 * π := by rw [hr]; field_simp; ring

/-! ## 3. Bitschwelle -/

/-- n(L) = M_coll·cL/ħ = L/(√2·l_P), hier quadriert: n² = L²/(2 l_P²). -/
theorem schwelle (hh : 0 < h) (hc : 0 < c) (hG : 0 < G) (M L : ℝ) (hM : M ^ 2 = mP2 h c G / 2) :
    (M / (h / (c * L))) ^ 2 = L ^ 2 / (2 * lP2 h c G) := by
  unfold mP2 at hM; unfold lP2
  have h1 := hh.ne'; have h2 := hc.ne'; have h3 := hG.ne'
  by_cases hL : L = 0
  · simp [hL]
  · rw [div_pow, hM]; field_simp; ring

/-- Matzkes Wert: L = 2πl/ln 2 gibt n = √2·π/ln 2, zwischen 6,40 und 6,42. -/
theorem matzke (l : ℝ) (hl : 0 < l) :
    (2 * π * l / log 2) / (√2 * l) = √2 * π / log 2 ∧
      6.40 < √2 * π / log 2 ∧ √2 * π / log 2 < 6.42 := by
  have h2 : √2 * √2 = 2 := mul_self_sqrt (by norm_num)
  have hs : √2 ≠ 0 := by positivity
  have hlog : 0 < log 2 := log_pos (by norm_num)
  have a1 := log_two_gt_d9
  have a2 := log_two_lt_d9
  have b1 := pi_gt_d6
  have b2 := pi_lt_d6
  have s1 : (1.4142 : ℝ) < √2 := by rw [lt_sqrt (by norm_num)]; norm_num
  have s2 : √2 < 1.4143 := by rw [sqrt_lt' (by norm_num)]; norm_num
  refine ⟨?_, ?_, ?_⟩
  · rw [div_div, div_eq_div_iff (by positivity) hlog.ne']
    linear_combination (-(π * l * log 2)) * h2
  · rw [lt_div_iff₀ hlog]; nlinarith
  · rw [div_lt_iff₀ hlog]; nlinarith

/-- log₂3 Bit gegen 1 nat = 1/ln 2 Bit: Verhältnis ln 3. -/
theorem sektorinformation : logb 2 3 / (1 / log 2) = log 3 := by
  have : log 2 ≠ 0 := (log_pos (by norm_num)).ne'
  rw [logb]; field_simp

/-- S = A/(4l²): eine Änderung um 1 nat ist eine Flächenänderung um 4l². -/
theorem flaechenquant (A dA l : ℝ) (hl : l ≠ 0) :
    (A + dA) / (4 * l ^ 2) - A / (4 * l ^ 2) = -1 ↔ dA = -(4 * l ^ 2) := by
  have : 4 * l ^ 2 ≠ 0 := by positivity
  rw [← sub_div, div_eq_iff this]; constructor <;> intro h <;> linarith

/-! ## 6. OPH-Zelle -/

theorem oph_zelle (P l E : ℝ) (hP : 0 < P) (hl : 0 < l) :
    E * l / (√P * l) = E / √P ∧ √P * l / (√2 * l) = √(P / 2) ∧
      2 * (l ^ 2 / (√P * l)) / (√P * l) = 2 / P ∧ (√(P / 2) < 1 ↔ P < 2) := by
  have hs : 0 < √P := sqrt_pos.mpr hP
  have h2 : √P * √P = P := mul_self_sqrt hP.le
  refine ⟨mul_div_mul_right _ _ hl.ne', ?_, ?_, ?_⟩
  · rw [mul_div_mul_right _ _ hl.ne', sqrt_div hP.le]
  · rw [div_eq_div_iff (by positivity) hP.ne']
    field_simp
    linear_combination (-(2 * l ^ 2)) * h2
  · rw [sqrt_lt' one_pos, one_pow, div_lt_one two_pos]

/-! ## 7. G und die Bezugsmasse -/

/-- ξ = 2√G·m ist genau die Umkehrung von G = ξ²/(4m²). -/
theorem xi_aus_G (ξ G m : ℝ) (hξ : 0 < ξ) (hm : 0 < m) (hG : 0 < G) :
    G = ξ ^ 2 / (4 * m ^ 2) ↔ ξ = 2 * √G * m := by
  have hs : √G ^ 2 = G := sq_sqrt hG.le
  have hm2 : 4 * m ^ 2 ≠ 0 := by positivity
  rw [eq_div_iff hm2]
  constructor
  · intro h
    have h2 : (2 * √G * m) ^ 2 = ξ ^ 2 := by rw [mul_pow, mul_pow, hs]; linear_combination h
    exact ((pow_left_inj₀ (by positivity) hξ.le two_ne_zero).mp h2).symm
  · intro h
    rw [h, mul_pow, mul_pow, hs]; ring

/-- ξ²/(4m₁²) = ξ²/(4m₂²) für positive Massen nur bei m₁ = m₂: G legt eine Bezugsmasse fest. -/
theorem bezugsmasse (ξ m₁ m₂ : ℝ) (hξ : ξ ≠ 0) (h1 : 0 < m₁) (h2 : 0 < m₂) :
    ξ ^ 2 / (4 * m₁ ^ 2) = ξ ^ 2 / (4 * m₂ ^ 2) ↔ m₁ = m₂ := by
  constructor
  · intro h
    rw [div_eq_div_iff (by positivity) (by positivity)] at h
    have h3 : ξ ^ 2 * (m₂ ^ 2 - m₁ ^ 2) = 0 := by linear_combination h / 4
    rcases mul_eq_zero.mp h3 with h' | h'
    · exact absurd h' (pow_ne_zero 2 hξ)
    · exact (pow_left_inj₀ h1.le h2.le two_ne_zero).mp (by linarith)
  · rintro rfl; rfl

/-- Die Bezugsmasse zu festem G ist m = ξ/(2√G). -/
theorem bezugsmasse_wert (ξ G m : ℝ) (hξ : 0 < ξ) (hm : 0 < m) (hG : 0 < G) :
    G = ξ ^ 2 / (4 * m ^ 2) ↔ m = ξ / (2 * √G) := by
  have hs : 0 < √G := sqrt_pos.mpr hG
  rw [xi_aus_G ξ G m hξ hm hG, eq_div_iff (by positivity)]
  constructor <;> intro h <;> linarith

/-- Grundmasse m₀ = ξ/2 in Planck-Massen: G = 1. -/
theorem grundmasse (ξ : ℝ) (hξ : ξ ≠ 0) : ξ ^ 2 / (4 * (ξ / 2) ^ 2) = 1 := by
  rw [div_eq_one_iff_eq (by positivity)]; ring

/-- Dok. 350, Satz A: aus T·m = 1 folgt G = (ξ²/4)·T², und m²G = ξ²/4 ist konstant. -/
theorem kovarianz (ξ T m : ℝ) (hm : m ≠ 0) (hT : T * m = 1) :
    ξ ^ 2 / (4 * m ^ 2) = ξ ^ 2 / 4 * T ^ 2 ∧ m ^ 2 * (ξ ^ 2 / (4 * m ^ 2)) = ξ ^ 2 / 4 := by
  have h : T = 1 / m := by rw [eq_div_iff hm]; exact hT
  constructor
  · rw [h]; field_simp
  · field_simp; ring

/-! ## 8. Umrechnung mit einem Anker -/

/-- Mit dem Teilchenfaktor f = 2m/(ξ·m_P) gilt ħc/m_P² = ξ²/(4m)·(ħc·f²/m). -/
theorem anker_umrechnung (ξ m mP hc : ℝ) (hξ : ξ ≠ 0) (hm : m ≠ 0) (hP : mP ≠ 0) :
    hc / mP ^ 2 = ξ ^ 2 / (4 * m) * (hc * (2 * m / (ξ * mP)) ^ 2 / m) := by
  field_simp; ring

end FfgftMathlib.Planckskala
