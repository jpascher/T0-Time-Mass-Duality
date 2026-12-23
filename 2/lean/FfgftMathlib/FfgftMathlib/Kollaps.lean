/-
  Kollaps, Umkehr und Stoßwelle: Dok. 412 und 413

  Bewiesen wird (reine Mathematik, ohne die Setzungen T₀ = ξt_P und b → sin(bT₀)/T₀):
  1. Satz A (Dok. 412): H² = (8πG/3)ρ(1 − ρ/ρ_max) mit ρ_max = 3/(8πGT₀²) = 3/(8πξ²)·ρ_P,
     und |H| ≤ 1/(2T₀).
  2. Die Lösung für Staub: ρ(t) = ρ_max/(1 + 6πGρ_max t²) erfüllt beide Gleichungen, bleibt
     endlich und ist zeitlich spiegelbildlich.
  3. Außenraum: Aus der Bewegung der Oberfläche folgt F = 1 − 2GM/r + 4T₀²G²M²/r⁴; am
     Umkehrpunkt r³ = 2T₀²GM ist F = 1.
  4. Einen Horizont gibt es genau für 27(GM)² ≥ 64T₀², also M ≥ (8/(3√3))·ξ·m_P. Der äußere
     liegt dann zwischen (3/2)GM und 2GM. An der Grenze sind F und F' zugleich null
     (Temperatur null).
  5. Dok. 413: Am inneren Horizont ist die erlaubte Rate genau ab GM = 2T₀ überschritten, dem
     3√3/4-Fachen der kleinsten Masse. Bahn einer Schicht; benachbarte Schichten treffen sich genau für
     dt_b/d ln m > (2/3)T₀; Geschwindigkeit der Mitführung; Stoß v = MT₀/(πx²) und
     Lebensdauer 8πM²/(3T₀).

  Nicht Gegenstand des Beweises: ob die Erhaltungsform über den Stoß hinweg gilt ([SETZUNG]),
  die Simulation und alle Zahlenwerte für wirkliche Schwarze Löcher.
-/
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Integrals

open Real

namespace FfgftMathlib.Kollaps

/-! ## 1. Satz A: die Bremsfunktion -/

/-- Dichtegrenze aus der kleinsten Zeit T. -/
noncomputable def rhoMax (G T : ℝ) : ℝ := 3 / (8 * π * G * T ^ 2)

/-- Die Rate ist die halbe Ableitung von sin²(bT)/T² nach b: H = sin(2bT)/(2T). -/
theorem rate_aus_wirkung (T b : ℝ) (hT : 0 < T) :
    HasDerivAt (fun b => (sin (b * T) / T) ^ 2 / 2) (sin (2 * b * T) / (2 * T)) b := by
  have h1 : HasDerivAt (fun b : ℝ => b * T) T b := by simpa using (hasDerivAt_id b).mul_const T
  have h2 := (((h1.sin).div_const T).pow 2).div_const 2
  convert h2 using 1
  rw [show 2 * b * T = 2 * (b * T) by ring, sin_two_mul, mul_div_cancel_right₀ _ hT.ne']
  norm_num; ring

/-- Satz A (Dok. 412). -/
theorem satzA (G T ρ b : ℝ) (hT : 0 < T)
    (hρ : 8 * π * G / 3 * ρ = (sin (b * T) / T) ^ 2) :
    (sin (2 * b * T) / (2 * T)) ^ 2 = 8 * π * G / 3 * ρ * (1 - ρ / rhoMax G T) := by
  have hπ := pi_pos
  have h1 : ρ / rhoMax G T = sin (b * T) ^ 2 := by
    have : ρ / rhoMax G T = 8 * π * G / 3 * ρ * T ^ 2 := by unfold rhoMax; field_simp; ring
    rw [this, hρ]; field_simp
  rw [h1, hρ, show 2 * b * T = 2 * (b * T) by ring, sin_two_mul, ← cos_sq']
  field_simp; ring

/-- Die Rate überschreitet nie 1/(2T). -/
theorem rate_schranke (T b : ℝ) (hT : 0 < T) : |sin (2 * b * T) / (2 * T)| ≤ 1 / (2 * T) := by
  rw [abs_div, abs_of_pos (by positivity : 0 < 2 * T)]
  exact div_le_div_of_nonneg_right (abs_sin_le_one _) (by positivity)

/-- Mit T₀ = ξt_P, t_P² = G und ρ_P = 1/G² (ħ = c = 1): ρ_max = 3/(8πξ²)·ρ_P. -/
theorem grenze_in_planck (G ξ tP : ℝ) (hG : 0 < G) (hξ : 0 < ξ) (htP : tP ^ 2 = G) :
    rhoMax G (ξ * tP) = 3 / (8 * π * ξ ^ 2) * (1 / G ^ 2) := by
  have hπ := pi_pos
  unfold rhoMax; rw [mul_pow, htP]; field_simp; ring

/-- Bei der alten Grenze ξ⁻⁴ρ_P wäre die Rate √(8π/3)/ξ² je Planckzeit, das ist
    mehr als 1/T₀, sobald ξ < √(8π/3) ist: Die Schranke für die Zeit greift früher. -/
theorem alte_grenze_zu_hoch (ξ : ℝ) (hξ : 0 < ξ) (h : ξ ^ 2 < 8 * π / 3) :
    (1 / ξ) ^ 2 < 8 * π / 3 * (1 / ξ ^ 4) := by
  have : 8 * π / 3 * (1 / ξ ^ 4) = (8 * π / 3) / ξ ^ 2 * (1 / ξ) ^ 2 := by field_simp; ring
  rw [this]
  have h1 : 1 < (8 * π / 3) / ξ ^ 2 := by rwa [lt_div_iff₀ (by positivity), one_mul]
  have h2 : 0 < (1 / ξ) ^ 2 := by positivity
  nlinarith

/-- Mit ξ = 4/30000 müsste sich der Körper dabei in weniger als einem Zehntausendstel von T₀
    verändern: (10⁴·ξ)² < 8π/3. -/
theorem alte_grenze_zahl : ((10 : ℝ) ^ 4 * (4 / 30000)) ^ 2 < 8 * π / 3 := by
  have := two_le_pi; norm_num; linarith

/-! ## 2. Die Lösung für Staub -/

/-- ρ(t) = ρ_m/(1 + 6πGρ_m t²). -/
noncomputable def rho (G ρm t : ℝ) : ℝ := ρm / (1 + 6 * π * G * ρm * t ^ 2)
/-- Die zugehörige Rate ȧ/a. -/
noncomputable def rate (G ρm t : ℝ) : ℝ := 4 * π * G * ρm * t / (1 + 6 * π * G * ρm * t ^ 2)

theorem nenner_positiv (G ρm t : ℝ) (hG : 0 < G) (hρ : 0 < ρm) :
    0 < 1 + 6 * π * G * ρm * t ^ 2 := by have := pi_pos; positivity

/-- Beide Gleichungen gelten zu jeder Zeit: ρ' = −3Hρ und H² = (8πG/3)ρ(1 − ρ/ρ_m). -/
theorem staub_loesung (G ρm t : ℝ) (hG : 0 < G) (hρ : 0 < ρm) :
    HasDerivAt (rho G ρm) (-3 * rate G ρm t * rho G ρm t) t ∧
      rate G ρm t ^ 2 = 8 * π * G / 3 * rho G ρm t * (1 - rho G ρm t / ρm) := by
  have hn := (nenner_positiv G ρm t hG hρ).ne'
  constructor
  · have h1 : HasDerivAt (fun t : ℝ => 1 + 6 * π * G * ρm * t ^ 2)
        (6 * π * G * ρm * (2 * t)) t := by
      have := ((hasDerivAt_pow 2 t).const_mul (6 * π * G * ρm)).const_add 1
      convert this using 1; norm_num
    have h2 := (h1.inv hn).const_mul ρm
    have h3 : HasDerivAt (rho G ρm)
        (ρm * (-(6 * π * G * ρm * (2 * t)) / (1 + 6 * π * G * ρm * t ^ 2) ^ 2)) t := by
      convert h2 using 1
    convert h3 using 1
    unfold rate rho; field_simp; ring
  · unfold rate rho; field_simp; ring

/-- Die Dichte bleibt zwischen 0 und ρ_m und läuft nach t = 0 als Spiegelbild zurück. -/
theorem staub_endlich (G ρm t : ℝ) (hG : 0 < G) (hρ : 0 < ρm) :
    0 < rho G ρm t ∧ rho G ρm t ≤ ρm ∧ rho G ρm (-t) = rho G ρm t := by
  have hn := nenner_positiv G ρm t hG hρ
  have hπ := pi_pos
  refine ⟨div_pos hρ hn, div_le_self hρ.le ?_, by unfold rho; rw [neg_sq]⟩
  have : 0 ≤ 6 * π * G * ρm * t ^ 2 := by positivity
  linarith

/-! ## 3. Der Außenraum (μ = GM) -/

/-- F(r) = 1 − 2μ/r + 4T²μ²/r⁴. -/
noncomputable def aussen (T μ r : ℝ) : ℝ := 1 - 2 * μ / r + 4 * T ^ 2 * μ ^ 2 / r ^ 4

/-- Die Oberfläche einer Staubkugel fällt mit Ṙ² = H²R²; daraus folgt 1 − F = Ṙ². -/
theorem aussen_aus_innen (G T M r : ℝ) (hr : 0 < r) :
    1 - aussen T (G * M) r =
      8 * π * G / 3 * (3 * M / (4 * π * r ^ 3)) *
        (1 - 3 * M / (4 * π * r ^ 3) / rhoMax G T) * r ^ 2 := by
  have hπ := pi_pos
  unfold aussen rhoMax; field_simp; ring

/-- Am Umkehrpunkt r³ = 2T²μ ist F = 1: Eine ruhende Uhr ginge dort wie in großer Ferne. -/
theorem umkehrpunkt (T μ r : ℝ) (hr : 0 < r) (h : r ^ 3 = 2 * T ^ 2 * μ) : aussen T μ r = 1 := by
  unfold aussen
  have h1 : 4 * T ^ 2 * μ ^ 2 / r ^ 4 = 2 * μ / r := by
    rw [div_eq_div_iff (by positivity) hr.ne',
      show 4 * T ^ 2 * μ ^ 2 * r = 2 * μ * (2 * T ^ 2 * μ) * r by ring, ← h]; ring
  rw [h1]; ring

/-! ## 4. Die kleinste Masse mit Horizont -/

theorem quadrat_form (T μ r : ℝ) :
    r ^ 4 - 2 * μ * r ^ 3 + 4 * T ^ 2 * μ ^ 2 =
      (r - 3 / 2 * μ) ^ 2 * (r ^ 2 + μ * r + 3 / 4 * μ ^ 2) +
        μ ^ 2 * (64 * T ^ 2 - 27 * μ ^ 2) / 16 := by ring

theorem aussen_zaehler (T μ r : ℝ) (hr : 0 < r) :
    aussen T μ r = (r ^ 4 - 2 * μ * r ^ 3 + 4 * T ^ 2 * μ ^ 2) / r ^ 4 := by
  unfold aussen; field_simp; ring

/-- Einen Horizont gibt es genau dann, wenn 27μ² ≥ 64T² ist. -/
theorem horizont_gdw (T μ : ℝ) (hμ : 0 < μ) :
    (∃ r, 0 < r ∧ aussen T μ r = 0) ↔ 64 * T ^ 2 ≤ 27 * μ ^ 2 := by
  constructor
  · rintro ⟨r, hr, h⟩
    rw [aussen_zaehler T μ r hr, div_eq_zero_iff, or_iff_left (by positivity), quadrat_form] at h
    have h1 : 0 ≤ (r - 3 / 2 * μ) ^ 2 * (r ^ 2 + μ * r + 3 / 4 * μ ^ 2) := by positivity
    have h2 : 0 < μ ^ 2 := by positivity
    by_contra hc
    push_neg at hc
    have : 0 < μ ^ 2 * (64 * T ^ 2 - 27 * μ ^ 2) / 16 := by
      have : 0 < 64 * T ^ 2 - 27 * μ ^ 2 := by linarith
      positivity
    linarith
  · intro h
    have hc : ContinuousOn (aussen T μ) (Set.Icc (3 / 2 * μ) (2 * μ)) := by
      unfold aussen
      apply ContinuousOn.add
      · apply continuousOn_const.sub
        exact continuousOn_const.div continuousOn_id fun r hr => by
          have h5 : 3 / 2 * μ ≤ r := hr.1
          exact (by nlinarith : (0 : ℝ) < r).ne'
      · exact continuousOn_const.div (continuousOn_pow 4) fun r hr => by
          have : 0 < r := by have := hr.1; nlinarith
          positivity
    have h1 : aussen T μ (3 / 2 * μ) ≤ 0 := by
      rw [aussen_zaehler T μ _ (by positivity), quadrat_form]
      apply div_nonpos_of_nonpos_of_nonneg _ (by positivity)
      have h2 : 0 ≤ μ ^ 2 := by positivity
      nlinarith
    have h2 : 0 ≤ aussen T μ (2 * μ) := by
      unfold aussen
      have : 1 - 2 * μ / (2 * μ) = 0 := by rw [div_self (by positivity), sub_self]
      rw [this]; positivity
    obtain ⟨r, hr, h3⟩ := intermediate_value_Icc (by linarith : 3 / 2 * μ ≤ 2 * μ) hc ⟨h1, h2⟩
    exact ⟨r, by have := hr.1; nlinarith, h3⟩

/-- Der äußere Horizont liegt zwischen (3/2)GM und 2GM. -/
theorem horizont_lage (T μ r : ℝ) (hT : 0 < T) (hr : 0 < r) (hμ : 0 < μ)
    (h : aussen T μ r = 0) : r < 2 * μ := by
  rw [aussen_zaehler T μ r hr, div_eq_zero_iff, or_iff_left (by positivity)] at h
  by_contra hc
  push_neg at hc
  have h1 : 0 ≤ r ^ 3 * (r - 2 * μ) := mul_nonneg (by positivity) (by linarith)
  have h2 : 0 < 4 * T ^ 2 * μ ^ 2 := by positivity
  nlinarith

/-- An der Grenze hat F bei r = (3/2)μ eine doppelte Nullstelle: F und die Steigung F' sind
    null, also auch die Temperatur des Horizonts. -/
theorem grenze_kalt (T μ : ℝ) (hμ : 0 < μ) (h : 64 * T ^ 2 = 27 * μ ^ 2) :
    aussen T μ (3 / 2 * μ) = 0 ∧ HasDerivAt (aussen T μ) 0 (3 / 2 * μ) := by
  have hT : T ^ 2 = 27 / 64 * μ ^ 2 := by linarith
  have h0 : (3 / 2 * μ) ≠ 0 := by positivity
  constructor
  · unfold aussen; rw [hT]; field_simp; ring
  · have h1 := ((hasDerivAt_id (3 / 2 * μ)).inv h0).const_mul (2 * μ)
    have h2 := ((hasDerivAt_pow 4 (3 / 2 * μ)).inv (pow_ne_zero 4 h0)).const_mul
      (4 * T ^ 2 * μ ^ 2)
    have h3 := (h1.const_sub 1).add h2
    have h4 : HasDerivAt (aussen T μ) (-(2 * μ * (-1 / (3 / 2 * μ) ^ 2)) + 4 * T ^ 2 * μ ^ 2 *
        (-((4 : ℕ) * (3 / 2 * μ) ^ (4 - 1)) / ((3 / 2 * μ) ^ 4) ^ 2)) (3 / 2 * μ) := by
      convert h3 using 1
    convert h4 using 1
    rw [hT]; field_simp; ring

/-- Mit T₀ = ξt_P und GM_P = t_P (c = 1) ist die Grenze M_min = (8/(3√3))·ξ·m_P. -/
theorem kleinste_masse (G M ξ tP mP : ℝ) (hG : 0 < G) (hM : 0 < M) (hξ : 0 < ξ) (hm : 0 < mP)
    (hP : tP = G * mP) (h : 64 * (ξ * tP) ^ 2 = 27 * (G * M) ^ 2) :
    M = 8 / (3 * √3) * ξ * mP := by
  have h3 : √3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hs : 0 < √3 := Real.sqrt_pos.mpr (by norm_num)
  have h1 : M ^ 2 = (8 / (3 * √3) * ξ * mP) ^ 2 := by
    rw [hP] at h
    have h2 : G ^ 2 * (27 * M ^ 2) = G ^ 2 * (64 * (ξ * mP) ^ 2) := by linarith
    have h4 := mul_left_cancel₀ (by positivity : G ^ 2 ≠ 0) h2
    have h5 : (8 / (3 * √3) * ξ * mP) ^ 2 = 64 * (ξ * mP) ^ 2 / (9 * √3 ^ 2) := by ring
    rw [h5, h3]; linarith
  exact (pow_left_inj₀ hM.le (by positivity) two_ne_zero).mp h1

/-- 8/(3√3) = 1,539…, gerundet 1,54. -/
theorem kleinste_masse_zahl : (1.5396 : ℝ) < 8 / (3 * √3) ∧ 8 / (3 * √3) < 1.5397 := by
  have hs : 0 < √3 := Real.sqrt_pos.mpr (by norm_num)
  have h1 : (1.73205 : ℝ) < √3 := by rw [Real.lt_sqrt (by norm_num)]; norm_num
  have h2 : √3 < (1.732051 : ℝ) := by rw [Real.sqrt_lt' (by norm_num)]; norm_num
  constructor
  · rw [lt_div_iff₀ (by positivity)]; linarith
  · rw [div_lt_iff₀ (by positivity)]; linarith

/-! ### Der innere Horizont (Dok. 413, Abschnitt 3)

Eine Störung schaukelt sich dort mit der Rate |F'|/2 auf. Erlaubt ist höchstens 1/(2T₀). -/

/-- An einer Nullstelle ist F' = (4r − 6μ)/r². -/
theorem steigung_am_horizont (T μ r : ℝ) (hr : 0 < r) (h : aussen T μ r = 0) :
    HasDerivAt (aussen T μ) ((4 * r - 6 * μ) / r ^ 2) r := by
  have h0 := hr.ne'
  have h1 := ((hasDerivAt_id r).inv h0).const_mul (2 * μ)
  have h2 := ((hasDerivAt_pow 4 r).inv (pow_ne_zero 4 h0)).const_mul (4 * T ^ 2 * μ ^ 2)
  have h3 := (h1.const_sub 1).add h2
  have h4 : HasDerivAt (aussen T μ) (-(2 * μ * (-1 / r ^ 2)) + 4 * T ^ 2 * μ ^ 2 *
      (-((4 : ℕ) * r ^ (4 - 1)) / (r ^ 4) ^ 2)) r := by
    convert h3 using 1
  convert h4 using 1
  have h5 : 4 * T ^ 2 * μ ^ 2 / r ^ 4 = 2 * μ / r - 1 := by unfold aussen at h; linarith
  have h6 : 4 * T ^ 2 * μ ^ 2 * (-((4 : ℕ) * r ^ (4 - 1)) / (r ^ 4) ^ 2) =
      -(4 / r) * (4 * T ^ 2 * μ ^ 2 / r ^ 4) := by field_simp; ring
  rw [h6, h5]; field_simp; ring

/-- Für GM > 2T₀ ist die Rate am inneren Horizont zu groß, |F'|/2 > 1/(2T₀). -/
theorem innerer_horizont (T μ r : ℝ) (hT : 0 < T) (hr : 0 < r) (hμ : 2 * T < μ)
    (hin : r < 3 / 2 * μ) (h : aussen T μ r = 0) : 1 / T < (6 * μ - 4 * r) / r ^ 2 := by
  rw [aussen_zaehler T μ r hr, div_eq_zero_iff, or_iff_left (by positivity)] at h
  have hq : (4 * T ^ 2 * μ - r ^ 3) ^ 2 = r ^ 4 * (r ^ 2 - 4 * T ^ 2) := by
    linear_combination (4 * T ^ 2) * h
  have hr2 : 2 * T ≤ r := by
    have h1 : 0 ≤ r ^ 4 * (r ^ 2 - 4 * T ^ 2) := by rw [← hq]; positivity
    have h2 : 0 ≤ r ^ 2 - 4 * T ^ 2 := nonneg_of_mul_nonneg_right h1 (by positivity)
    nlinarith
  rw [div_lt_div_iff₀ hT (by positivity), one_mul]
  rcases le_or_lt (r ^ 3) (4 * T ^ 2 * μ) with hc | hc
  · -- Ast mit 4T²μ ≥ r³
    have h1 : 0 ≤ r * (r - 2 * T) * (3 * r + 4 * T) :=
      mul_nonneg (mul_nonneg hr.le (by linarith)) (by positivity)
    rcases eq_or_lt_of_le hr2 with h2 | h2
    · subst h2; nlinarith
    · have h3 : 0 < r * (r - 2 * T) * (3 * r + 4 * T) :=
        mul_pos (mul_pos hr (by linarith)) (by positivity)
      have h4 : 2 * T * r ^ 2 < 2 * T * ((6 * μ - 4 * r) * T) := by nlinarith
      exact lt_of_mul_lt_mul_left h4 (by positivity)
  · -- der andere Ast gehört zum äußeren Horizont
    exfalso
    have h1 : 0 < r ^ 3 - 4 * T ^ 2 * μ := by linarith
    have h2 : (r ^ 3 - 4 * T ^ 2 * μ) ^ 2 = r ^ 4 * (r ^ 2 - 4 * T ^ 2) := by rw [← hq]; ring
    have h3 : r ^ 3 - 4 * T ^ 2 * μ < r ^ 3 - 8 / 3 * T ^ 2 * r := by nlinarith [sq_pos_of_pos hT]
    have h4 : r ^ 4 * (r ^ 2 - 4 * T ^ 2) < (r ^ 3 - 8 / 3 * T ^ 2 * r) ^ 2 := by
      rw [← h2]; exact pow_lt_pow_left₀ h3 h1.le two_ne_zero
    have h5 : 3 * r ^ 2 < 16 * T ^ 2 := by
      have h6 : 0 < r ^ 2 * T ^ 2 * (16 * T ^ 2 - 3 * r ^ 2) := by nlinarith
      by_contra hn
      push_neg at hn
      have h7 := mul_nonpos_of_nonneg_of_nonpos (by positivity : 0 ≤ r ^ 2 * T ^ 2)
        (by linarith : 16 * T ^ 2 - 3 * r ^ 2 ≤ 0)
      linarith
    have h8 : r ^ 3 - 4 * T ^ 2 * μ < r ^ 3 - 8 * T ^ 3 := by nlinarith [sq_pos_of_pos hT]
    have h9 : r ^ 4 * (r ^ 2 - 4 * T ^ 2) < (r ^ 3 - 8 * T ^ 3) ^ 2 := by
      rw [← h2]; exact pow_lt_pow_left₀ h8 h1.le two_ne_zero
    have h10 : 0 < 4 * T ^ 2 * ((r - 2 * T) * (r ^ 3 - 2 * T * r ^ 2 - 4 * T ^ 2 * r - 8 * T ^ 3)) := by
      nlinarith
    have h11 : r ^ 3 - 2 * T * r ^ 2 - 4 * T ^ 2 * r - 8 * T ^ 3 < 0 := by
      have h12 : r < 5 / 2 * T := by nlinarith
      have h13 : r ^ 3 ≤ 5 / 2 * T * r ^ 2 := by nlinarith [sq_nonneg r]
      nlinarith [sq_nonneg r]
    have h14 : (r - 2 * T) * (r ^ 3 - 2 * T * r ^ 2 - 4 * T ^ 2 * r - 8 * T ^ 3) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by linarith) h11.le
    nlinarith [sq_pos_of_pos hT]

/-- Die Schwelle ist genau GM = 2T₀: Dort liegt der innere Horizont bei r = 2T₀ und die Rate
    ist genau 1/(2T₀). Das ist das 3√3/4-Fache der kleinsten Masse, rund das 1,299-Fache. -/
theorem schwelle (T : ℝ) (hT : 0 < T) :
    aussen T (2 * T) (2 * T) = 0 ∧ (6 * (2 * T) - 4 * (2 * T)) / (2 * T) ^ 2 = 1 / T ∧
      2 / (8 / (3 * √3)) = 3 * √3 / 4 ∧ (1.299 : ℝ) < 3 * √3 / 4 ∧ 3 * √3 / 4 < 1.2991 := by
  have hs : 0 < √3 := Real.sqrt_pos.mpr (by norm_num)
  have h1 : (1.73205 : ℝ) < √3 := by rw [Real.lt_sqrt (by norm_num)]; norm_num
  have h2 : √3 < (1.732051 : ℝ) := by rw [Real.sqrt_lt' (by norm_num)]; norm_num
  refine ⟨by unfold aussen; field_simp; ring, by field_simp; ring, by field_simp; ring,
    by linarith, by linarith⟩

/-! ## 5. Schichten und Stoßwelle (Dok. 413, G = c = 1) -/

/-- Eine Schicht mit R³ = (9/2)m(t − t_b)² + 2T²m folgt dem Gesetz aus Dok. 412:
    Ṙ² = 2m/R − 4T²m²/R⁴. -/
theorem schicht_bahn (R : ℝ → ℝ) (V T m tb t : ℝ) (hR : 0 < R t) (hd : HasDerivAt R V t)
    (h : ∀ s, R s ^ 3 = 9 / 2 * m * (s - tb) ^ 2 + 2 * T ^ 2 * m) :
    V ^ 2 = 2 * m / R t - 4 * T ^ 2 * m ^ 2 / R t ^ 4 := by
  have h1 := hd.pow 3
  have h2 : HasDerivAt (fun s : ℝ => 9 / 2 * m * (s - tb) ^ 2 + 2 * T ^ 2 * m)
      (9 * m * (t - tb)) t := by
    have := ((((hasDerivAt_id t).sub_const tb).pow 2).const_mul (9 / 2 * m)).add_const
      (2 * T ^ 2 * m)
    convert this using 1; norm_num; ring
  have h3 : (fun s => R s ^ 3) = fun s => 9 / 2 * m * (s - tb) ^ 2 + 2 * T ^ 2 * m := funext h
  rw [h3] at h1
  have h4 : 3 * R t ^ 2 * V = 9 * m * (t - tb) := by
    have := h1.unique h2; norm_num at this; linarith
  have h5 := h t
  have h6 : R t ^ 4 * V ^ 2 = 2 * m * (R t ^ 3 - 2 * T ^ 2 * m) := by
    have : 9 * (R t ^ 4 * V ^ 2) = (3 * R t ^ 2 * V) ^ 2 := by ring
    rw [h4] at this
    rw [h5]; nlinarith
  have h7 : 2 * m / R t - 4 * T ^ 2 * m ^ 2 / R t ^ 4 =
      2 * m * (R t ^ 3 - 2 * T ^ 2 * m) / R t ^ 4 := by field_simp; ring
  rw [h7, eq_div_iff (by positivity), ← h6]; ring

/-- Ableitung von R³ nach m bei fester Zeit, τ = t − t_b und s = dt_b/d ln m. -/
theorem schicht_abstand (tb : ℝ → ℝ) (T m s t : ℝ) (hm : 0 < m)
    (h : HasDerivAt tb (s / m) m) :
    HasDerivAt (fun m => 9 / 2 * m * (t - tb m) ^ 2 + 2 * T ^ 2 * m)
      (9 / 2 * (t - tb m) ^ 2 - 9 * s * (t - tb m) + 2 * T ^ 2) m := by
  have h1 := ((hasDerivAt_id m).const_mul (9 / 2)).mul ((h.const_sub t).pow 2)
  have h2 := h1.add ((hasDerivAt_id m).const_mul (2 * T ^ 2))
  convert h2 using 1
  norm_num; field_simp; ring

/-- Satz A (Dok. 413): Nach der Umkehr überholt die innere Schicht die äußere genau dann,
    wenn dt_b/d ln m > (2/3)T ist. -/
theorem schichten_treffen (T s : ℝ) (hT : 0 < T) :
    (∃ τ, 0 < τ ∧ 9 / 2 * τ ^ 2 - 9 * s * τ + 2 * T ^ 2 < 0) ↔ 2 / 3 * T < s := by
  constructor
  · rintro ⟨τ, hτ, h⟩
    have h1 := sq_nonneg (3 * τ - 2 * T)
    have h2 : 6 * T * τ < 9 * s * τ := by nlinarith
    have h3 : 6 * T < 9 * s := lt_of_mul_lt_mul_right h2 hτ.le
    linarith
  · intro h
    exact ⟨2 / 3 * T, by positivity, by nlinarith⟩

/-- Die Masse wird mit x·sin(2bT)/(2T) mitgeführt: Ableitung von m = x³ sin²(bT)/(2T²) nach
    der erhaltenen Größe w = x²b. -/
theorem mitfuehrung (T x b : ℝ) (hT : 0 < T) (hx : 0 < x) :
    HasDerivAt (fun w => x ^ 3 * sin (w / x ^ 2 * T) ^ 2 / (2 * T ^ 2))
      (x * sin (2 * b * T) / (2 * T)) (x ^ 2 * b) := by
  have h1 : HasDerivAt (fun w : ℝ => w / x ^ 2 * T) (1 / x ^ 2 * T) (x ^ 2 * b) := by
    simpa using ((hasDerivAt_id (x ^ 2 * b)).div_const (x ^ 2)).mul_const T
  have h2 := (((h1.sin).pow 2).const_mul (x ^ 3)).div_const (2 * T ^ 2)
  convert h2 using 1
  have h3 : x ^ 2 * b / x ^ 2 * T = b * T := by field_simp
  rw [h3, show 2 * b * T = 2 * (b * T) by ring, sin_two_mul]
  norm_num; field_simp; ring

/-- Springt an der Schale die Masse um M und die Phase bT um π, also x²b um x²π/T, so ist
    v = MT/(πx²). -/
theorem stoss_geschwindigkeit (M T x v : ℝ) (hT : 0 < T) (hx : 0 < x)
    (h : v * (x ^ 2 * (π / T)) = M) : v = M * T / (π * x ^ 2) := by
  have hπ := pi_pos
  have h1 : π / T * T = π := div_mul_cancel₀ _ hT.ne'
  rw [eq_div_iff (by positivity), ← h]
  calc v * (π * x ^ 2) = v * (x ^ 2 * (π / T * T)) := by rw [h1]; ring
    _ = v * (x ^ 2 * (π / T)) * T := by ring

/-- Zeit bis zum Horizont bei x = 2M: ∫ dx/v = 8πM²/(3T). -/
theorem lebensdauer (M T : ℝ) (hM : 0 < M) (hT : 0 < T) :
    ∫ x in (0 : ℝ)..2 * M, π * x ^ 2 / (M * T) = 8 * π * M ^ 2 / (3 * T) := by
  have h1 : ∀ x : ℝ, π * x ^ 2 / (M * T) = π / (M * T) * x ^ 2 := fun x => by ring
  simp only [h1]
  rw [intervalIntegral.integral_const_mul, integral_pow]
  norm_num; field_simp; ring

/-- In Planckeinheiten, M = μ·t_P (μ = M/m_P) und T = ξt_P: τ = (8π/(3ξ))·μ²·t_P. -/
theorem lebensdauer_planck (μ ξ tP : ℝ) (hξ : 0 < ξ) (ht : 0 < tP) :
    8 * π * (μ * tP) ^ 2 / (3 * (ξ * tP)) = 8 * π / (3 * ξ) * μ ^ 2 * tP := by
  field_simp; ring

end FfgftMathlib.Kollaps
