/-
  Massendarstellung der Gravitation: Dok. 389, 392, 403, 405, A142

  Bewiesen wird (reine Analysis, ohne die physikalische Setzung):
  1. ∇²m/m = ∇² ln m + |∇ ln m|² (eindimensional je Richtung, damit auch die Summe):
     die Feldgleichungen von A142 und Dok. 389 stimmen nur für konstantes m überein.
  2. PPN: g₀₀ = e^{−2U} hat die Entwicklung 1 − 2U + 2U² (β = 1),
     g₀₀ = (1 − U)² hat 1 − 2U + U² (β = 1/2).
  3. Außenlösung: ln m = −GM/r ist harmonisch, (ln m)'' + (2/r)(ln m)' = 0, und die
     Gezeitenwerte auf der Achse sind (−2, 1, 1)·GM/r³ mit Spur 0.
  4. Gruppengeschwindigkeit v = p/√(p² + m²): < 1 für m ≠ 0, = 1 für m = 0.
  5. ε = μ = 1 + 2U: Koordinatengeschwindigkeit 1/√(εμ) = 1/(1+2U), Impedanz 1.
  6. Horizont: einlaufendes Licht im freien Fall E/(1 + √(r_s/r)), am Horizont E/2.
  7. Flache Rotationskurve: ρ ∝ 1/r² gibt M(<r) = v²r/G (linear, nicht logarithmisch).
-/
import Mathlib

open Real

namespace FfgftMathlib.Massenfeld

/-! ## 1. Die beiden Feldgleichungen -/

/-- (ln m)'' + ((ln m)')² = m''/m an jedem Punkt mit m > 0. -/
theorem log_identitaet (m m' : ℝ → ℝ) (m'' x : ℝ) (hpos : ∀ y, 0 < m y)
    (h1 : ∀ y, HasDerivAt m (m' y) y) (h2 : HasDerivAt m' m'' x) :
    (∀ y, HasDerivAt (fun y => log (m y)) (m' y / m y) y) ∧
    HasDerivAt (fun y => m' y / m y) (m'' / m x - (m' x / m x) ^ 2) x := by
  refine ⟨fun y => (h1 y).log (hpos y).ne', ?_⟩
  have h := h2.div (h1 x) (hpos x).ne'
  convert h using 1
  have := (hpos x).ne'
  field_simp; ring

/-- Gleiche Quelle in beiden Gleichungen erzwingt in jeder Richtung (ln m)' = 0. -/
theorem nur_konstant (a b c gx gy gz : ℝ)
    (h : a + b + c + (gx ^ 2 + gy ^ 2 + gz ^ 2) = a + b + c) : gx = 0 ∧ gy = 0 ∧ gz = 0 := by
  have h0 : gx ^ 2 + gy ^ 2 + gz ^ 2 = 0 := by linarith
  refine ⟨?_, ?_, ?_⟩ <;>
    exact pow_eq_zero_iff two_ne_zero |>.mp (by nlinarith [sq_nonneg gx, sq_nonneg gy, sq_nonneg gz])

/-! ## 2. PPN-Koeffizienten -/

/-- Exponentielle Form: Wert, erste und zweite Ableitung bei U = 0 sind 1, −2, 4 = 2·2β, β = 1. -/
theorem ppn_exponentiell :
    (fun U : ℝ => exp (-2 * U)) 0 = 1 ∧
    (∀ U : ℝ, HasDerivAt (fun U : ℝ => exp (-2 * U)) (-2 * exp (-2 * U)) U) ∧
    HasDerivAt (fun U : ℝ => -2 * exp (-2 * U)) 4 0 := by
  have h (U : ℝ) : HasDerivAt (fun U : ℝ => exp (-2 * U)) (-2 * exp (-2 * U)) U := by
    have h1 : HasDerivAt (fun U : ℝ => -2 * U) (-2) U := by
      simpa using (hasDerivAt_id U).const_mul (-2)
    simpa [mul_comm] using h1.exp
  refine ⟨by simp, h, ?_⟩
  have := (h 0).const_mul (-2)
  norm_num at this ⊢
  exact this

/-- Lineare Form: (1 − U)² = 1 − 2U + U², also β = 1/2. -/
theorem ppn_linear (U : ℝ) : (1 - U) ^ 2 = 1 - 2 * U + 2 * (1 / 2) * U ^ 2 := by ring

/-- Nordtvedt-Parameter η = 4β − γ − 3 für die fünf Darstellungen aus Dok. 392. -/
theorem nordtvedt :
    (4 * 1 - 1 - 3 : ℚ) = 0 ∧ (4 * (1/2) - 1 - 3 : ℚ) = -2 ∧ (4 * 1 - 0 - 3 : ℚ) = 1 ∧
      (4 * (1/2) - (-1) - 3 : ℚ) = 0 := by norm_num

/-- Periheldrehung relativ zur ART: (2 + 2γ − β)/3. -/
theorem perihel :
    ((2 + 2 * 1 - 1) / 3 : ℚ) = 1 ∧ ((2 + 2 * 1 - 1/2) / 3 : ℚ) = 7 / 6 ∧
      ((2 + 2 * 0 - 1) / 3 : ℚ) = 1 / 3 ∧ ((2 + 2 * (-1) - 1/2) / 3 : ℚ) = -1 / 6 := by norm_num

/-! ## 3. Außenfeld -/

theorem aussenfeld (k r : ℝ) (hr : 0 < r) :
    HasDerivAt (fun r : ℝ => -k / r) (k / r ^ 2) r ∧
    HasDerivAt (fun r : ℝ => k / r ^ 2) (-2 * k / r ^ 3) r ∧
    (-2 * k / r ^ 3) + 2 / r * (k / r ^ 2) = 0 := by
  have h0 := hr.ne'
  refine ⟨?_, ?_, ?_⟩
  · have := (hasDerivAt_inv h0).const_mul (-k)
    convert this using 1
    field_simp
  · have h1 : HasDerivAt (fun r : ℝ => r ^ 2) (2 * r) r := by simpa using hasDerivAt_pow 2 r
    have := (h1.inv (pow_ne_zero 2 h0)).const_mul k
    convert this using 1
    field_simp; ring
  · field_simp; ring

/-- Gezeiten auf der Achse: radial −2GM/r³, quer je (1/r)·GM/r² = GM/r³, Spur 0. -/
theorem gezeiten_spur (k r : ℝ) (hr : 0 < r) :
    1 / r * (k / r ^ 2) = k / r ^ 3 ∧ -2 * k / r ^ 3 + k / r ^ 3 + k / r ^ 3 = 0 := by
  have h0 := hr.ne'
  constructor
  · rw [div_mul_div_comm, one_mul, ← pow_succ']
  · field_simp; ring

/-! ## 4. Gruppengeschwindigkeit -/

/-- dE/dp = p/√(p² + m²). -/
theorem gruppengeschwindigkeit (p m : ℝ) (h : 0 < p ^ 2 + m ^ 2) :
    HasDerivAt (fun p : ℝ => √(p ^ 2 + m ^ 2)) (p / √(p ^ 2 + m ^ 2)) p := by
  have h1 : HasDerivAt (fun p : ℝ => p ^ 2 + m ^ 2) (2 * p) p := by
    simpa using (hasDerivAt_pow 2 p).add_const (m ^ 2)
  convert h1.sqrt h.ne' using 1
  rw [mul_div_mul_left _ _ two_ne_zero]

theorem masse_langsamer_als_licht (p m : ℝ) (hm : m ≠ 0) : |p / √(p ^ 2 + m ^ 2)| < 1 := by
  have h2 : 0 < p ^ 2 + m ^ 2 := by positivity
  have hs : 0 < √(p ^ 2 + m ^ 2) := sqrt_pos.mpr h2
  rw [abs_div, abs_of_pos hs, div_lt_one hs]
  apply lt_sqrt_of_sq_lt
  rw [sq_abs]; have : 0 < m ^ 2 := by positivity
  linarith

theorem masselos_lichtschnell (p : ℝ) (hp : 0 < p) : p / √(p ^ 2 + 0 ^ 2) = 1 := by
  rw [zero_pow two_ne_zero, add_zero, sqrt_sq hp.le, div_self hp.ne']

/-! ## 5. Medium-Form -/

theorem medium (U : ℝ) (hU : 0 < 1 + 2 * U) :
    1 / √((1 + 2 * U) * (1 + 2 * U)) = 1 / (1 + 2 * U) ∧ √((1 + 2 * U) / (1 + 2 * U)) = 1 := by
  rw [sqrt_mul_self hU.le, div_self hU.ne', sqrt_one]; exact ⟨rfl, rfl⟩

/-! ## 6. Horizont -/

theorem frei_fallend_am_horizont (E rs : ℝ) (h : 0 < rs) : E / (1 + √(rs / rs)) = E / 2 := by
  rw [div_self h.ne', sqrt_one]; norm_num

/-! ## 7. Flache Rotationskurve -/

/-- M(<r) = ∫₀^r 4πs²·v²/(4πGs²) ds = v²r/G. -/
theorem masse_linear (v G r : ℝ) :
    ∫ _s in (0:ℝ)..r, v ^ 2 / G = v ^ 2 / G * r := by
  rw [intervalIntegral.integral_const]; simp [mul_comm]

/-- Tiefer MOND-Grenzfall: a = √(GMa₀)/r und v² = a·r geben v⁴ = GMa₀. -/
theorem tief_mond (G M a0 r v : ℝ) (hr : 0 < r) (h : 0 ≤ G * M * a0)
    (hv : v ^ 2 = √(G * M * a0) / r * r) : v ^ 4 = G * M * a0 := by
  rw [div_mul_cancel₀ _ hr.ne'] at hv
  calc v ^ 4 = (v ^ 2) ^ 2 := by ring
    _ = G * M * a0 := by rw [hv, sq_sqrt h]

end FfgftMathlib.Massenfeld
