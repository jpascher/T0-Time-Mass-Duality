/-
  Die Grundrelation T·m = 1 und das Vakuum: Dok. 003, 306, 339, 350, 354, 355, 372, 391, A050

  Bewiesen wird, was aus T·m = 1 rechnerisch folgt, und wo eine Zusatzannahme eingeht:
  1. T·m = 1 schließt m = 0 und T = 0 aus; T = 1/m; Zeitverhältnisse sind umgekehrte
     Massenverhältnisse; aus T ≥ T₀ > 0 folgt m ≤ 1/T₀ (Dok. 306, 350 Satz B).
  2. Die Folgerung „kein masseloses Vakuum“ (Dok. 354, 355) gilt für jede Mode, der die
     Relation zugeschrieben wird. Gilt sie für alle Moden, so gibt es auch keine masselose
     Mode wie das Photon. Für ⟨Φ⟩ ≠ 0 braucht man also die Annahme, dass das Vakuum eine
     endliche Eigenzeit hat; das Photon ist nur als Grenzfall T → ∞ erfasst (Dok. 339).
  3. Higgs-Potential V(x) = μ²x + λx² mit x = |Φ|² ≥ 0, λ > 0: das Minimum liegt genau dann bei
     x > 0, wenn μ² < 0 ist, und dann bei x = −μ²/(2λ).
  4. Q = I₃ + Y/2 ist 0 für I₃ = −1/2, Y = 1; ein Generator mit Qv = 0 lässt v fest.
  5. sin²θ_W = 2/9 (Dok. 372): M_W = √(7/9)·91,1876 GeV liegt zwischen 80,41 und 80,43 GeV.
-/
import Mathlib

open Real

namespace FfgftMathlib.Grundrelation

/-! ## 1. Folgerungen aus T·m = 1 -/

theorem keine_null (T m : ℝ) (h : T * m = 1) : m ≠ 0 ∧ T ≠ 0 ∧ T = 1 / m := by
  have hm : m ≠ 0 := right_ne_zero_of_mul_eq_one h
  exact ⟨hm, left_ne_zero_of_mul_eq_one h, eq_div_of_mul_eq hm h⟩

theorem zeitverhaeltnis (T₁ T₂ m₁ m₂ : ℝ) (h₁ : T₁ * m₁ = 1) (h₂ : T₂ * m₂ = 1) :
    T₁ / T₂ = m₂ / m₁ := by
  obtain ⟨a, b, c⟩ := keine_null _ _ h₁
  obtain ⟨d, e, f⟩ := keine_null _ _ h₂
  rw [c, f]; field_simp

/-- Kleinste Zeit T₀ gibt größte Masse 1/T₀. -/
theorem massenschranke (T m T₀ : ℝ) (h : T * m = 1) (h0 : 0 < T₀) (hT : T₀ ≤ T) : m ≤ 1 / T₀ := by
  have hTpos : 0 < T := lt_of_lt_of_le h0 hT
  have hm : m = 1 / T := eq_div_of_mul_eq hTpos.ne' (by linarith)
  rw [hm]; exact one_div_le_one_div_of_le h0 hT

/-! ## 2. Was die Relation über das Vakuum sagt -/

/-- Bei m = 0 hat T·m = 1 keine Lösung. -/
theorem keine_loesung : ¬ ∃ T : ℝ, T * 0 = 1 := by simp

/-- Erfüllt jede Mode die Relation, dann ist keine Mode masselos, auch das Photon nicht. -/
theorem auch_kein_photon {Mode : Type*} (m : Mode → ℝ) (h : ∀ k, ∃ T : ℝ, T * m k = 1) (k : Mode) :
    m k ≠ 0 := by
  obtain ⟨T, hT⟩ := h k
  exact (keine_null T (m k) hT).1

/-- Als Grenzfall: m → 0⁺ gibt T = 1/m → ∞. -/
theorem grenzfall : Filter.Tendsto (fun m : ℝ => 1 / m) (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop := by
  simpa using tendsto_inv_nhdsGT_zero (𝕜 := ℝ)

/-! ## 3. Potential -/

/-- Quadratische Ergänzung: V(x) = λ(x + μ²/(2λ))² − μ⁴/(4λ). -/
theorem potential (mu2 l x : ℝ) (hl : 0 < l) :
    mu2 * x + l * x ^ 2 = l * (x + mu2 / (2 * l)) ^ 2 - mu2 ^ 2 / (4 * l) := by
  field_simp; ring

/-- Auf x ≥ 0 ist das Minimum genau dann bei einem x > 0, wenn μ² < 0. -/
theorem minimum (mu2 l : ℝ) (hl : 0 < l) :
    (∃ x > 0, ∀ y ≥ 0, mu2 * x + l * x ^ 2 ≤ mu2 * y + l * y ^ 2) ↔ mu2 < 0 := by
  constructor
  · rintro ⟨x, hx, h⟩
    by_contra hc
    have h0 := h 0 le_rfl
    have hc' : 0 ≤ mu2 := not_lt.mp hc
    have : 0 < mu2 * x + l * x ^ 2 := by positivity
    simp at h0; linarith
  · intro h
    refine ⟨-mu2 / (2 * l), div_pos (by linarith) (by linarith), fun y _ => ?_⟩
    rw [potential mu2 l _ hl, potential mu2 l y hl,
      show -mu2 / (2 * l) + mu2 / (2 * l) = 0 by ring]
    have : 0 ≤ l * (y + mu2 / (2 * l)) ^ 2 := by positivity
    linarith

/-! ## 4. Neutrales Vakuum -/

theorem gell_mann_nishijima : (-1 / 2 : ℚ) + 1 / 2 = 0 ∧ (-1 / 2 : ℚ) + (-1) / 2 = -1 := by norm_num

/-- Qv = 0 gibt exp(αQ)v = v: die von Q erzeugte Gruppe lässt das Vakuum fest. -/
theorem restgruppe {n : Type*} [Fintype n] [DecidableEq n] (Q : Matrix n n ℂ) (v : n → ℂ)
    (h : Q.mulVec v = 0) (k : ℕ) (hk : k ≠ 0) : (Q ^ k).mulVec v = 0 := by
  obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk
  rw [pow_succ, ← Matrix.mulVec_mulVec, h, Matrix.mulVec_zero]

/-! ## 5. W-Masse aus sin²θ_W = 2/9 -/

theorem w_masse : (80.41 : ℝ) < √(7 / 9) * 91.1876 ∧ √(7 / 9) * 91.1876 < 80.43 := by
  have h1 : (0.8819 : ℝ) < √(7 / 9) := by rw [lt_sqrt (by norm_num)]; norm_num
  have h2 : √(7 / 9) < (0.88192 : ℝ) := by rw [sqrt_lt' (by norm_num)]; norm_num
  constructor <;> linarith

end FfgftMathlib.Grundrelation
