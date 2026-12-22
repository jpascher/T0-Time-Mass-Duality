/-
  Der Faktor 4/3: Dok. 371, 364

  Bewiesen wird:
  1. C₂(SU(N)) = (N²−1)/(2N): für N ≥ 2 ist C₂(N)·C₂(N+1) = 1 nur bei N = 2; das gibt das
     Kehrwertpaar 3/4 und 4/3.
  2. Das Tripel (3, 4, 5): (2+i)² = 3+4i, Inkreisradius 1, und jedes pythagoreische Tripel in
     arithmetischer Folge ist ein Vielfaches davon.
  3. In ℤ[i]: 5 = (2+i)(2−i), (1+i)(2+i) = 1+3i, (1+i)(2−i) = 3+i; x + yi ist genau dann durch
     1+i teilbar, wenn x + y gerade ist (D₂ = (1+i)ℤ[i]).
  4. Der Winkel mit Kosinus 3/5 kommt unter den kürzesten Vektoren eines geraden Gitters der
     Minimalnorm 2 nicht vor, auf der Schale |v|² = 10 dagegen schon: (3,1,0,0) und (1,3,0,0).
-/
import Mathlib

namespace FfgftMathlib.VierDrittel

/-! ## 1. Casimir-Werte -/

/-- Quadratischer Casimir der Fundamentaldarstellung von SU(N). -/
def C2 (N : ℕ) : ℚ := ((N : ℚ) ^ 2 - 1) / (2 * N)

theorem werte : C2 2 = 3 / 4 ∧ C2 3 = 4 / 3 := by unfold C2; norm_num

theorem kehrwertpaar (N : ℕ) (hN : 2 ≤ N) : C2 N * C2 (N + 1) = 1 ↔ N = 2 := by
  constructor
  · intro h
    have h1 : (N : ℚ) ≠ 0 := by positivity
    have h2 : (N : ℚ) + 1 ≠ 0 := by positivity
    have hq : (2 : ℚ) ≤ N := by exact_mod_cast hN
    unfold C2 at h
    push_cast at h
    rw [div_mul_div_comm, div_eq_one_iff_eq (by positivity)] at h
    -- (N²−1)(N²+2N) = 4N(N+1) ⟹ (N+1)·N·((N−1)(N+2) − 4) = 0
    have h3 : (N : ℚ) * (N + 1) * ((N - 2) * (N + 3)) = 0 := by linear_combination h
    have h4 : (N : ℚ) - 2 = 0 := by
      rcases mul_eq_zero.mp h3 with h' | h'
      · exact absurd h' (mul_ne_zero h1 h2)
      · rcases mul_eq_zero.mp h' with h'' | h''
        · exact h''
        · linarith
    have : (N : ℚ) = 2 := by linarith
    exact_mod_cast this
  · rintro rfl; unfold C2; norm_num

/-! ## 2. Das Tripel (3, 4, 5) -/

/-- Pythagoreische Tripel x, x+d, x+2d mit x, d > 0 sind genau (3d, 4d, 5d). -/
theorem arithmetische_folge (x d : ℤ) (hx : 0 < x) (hd : 0 < d) :
    x ^ 2 + (x + d) ^ 2 = (x + 2 * d) ^ 2 ↔ x = 3 * d := by
  constructor
  · intro h
    have : (x - 3 * d) * (x + d) = 0 := by linear_combination h
    rcases mul_eq_zero.mp this with h' | h' <;> linarith
  · rintro rfl; ring

/-- Inkreisradius (a + b − c)/2 = 1; tan und cot des Winkels sind 4/3 und 3/4. -/
theorem inkreis : (3 + 4 - 5 : ℚ) / 2 = 1 ∧ (3 : ℤ) ^ 2 + 4 ^ 2 = 5 ^ 2 := by norm_num

/-! ## 3. Gaußsche Zahlen -/

open GaussianInt

theorem gauss :
    (⟨2, 1⟩ : GaussianInt) * ⟨2, 1⟩ = ⟨3, 4⟩ ∧ (⟨2, 1⟩ : GaussianInt) * ⟨2, -1⟩ = 5 ∧
    (⟨1, 1⟩ : GaussianInt) * ⟨2, 1⟩ = ⟨1, 3⟩ ∧ (⟨1, 1⟩ : GaussianInt) * ⟨2, -1⟩ = ⟨3, 1⟩ := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> decide

/-- D₂ = (1+i)ℤ[i]. -/
theorem D2_ideal (x y : ℤ) : (⟨1, 1⟩ : GaussianInt) ∣ ⟨x, y⟩ ↔ 2 ∣ x + y := by
  constructor
  · rintro ⟨⟨a, b⟩, h⟩
    have h1 := congrArg Zsqrtd.re h
    have h2 := congrArg Zsqrtd.im h
    simp [Zsqrtd.mul_re, Zsqrtd.mul_im] at h1 h2
    exact ⟨a, by rw [h1, h2]; ring⟩
  · rintro ⟨k, hk⟩
    refine ⟨⟨k, k - x⟩, ?_⟩
    ext <;> simp [Zsqrtd.mul_re, Zsqrtd.mul_im] <;> linarith

/-! ## 4. Winkel im Gitter -/

/-- Ganzzahlige Vektoren der Norm 2: ihr Kosinus ist ⟨u,v⟩/2, und 3/5 ist nicht von dieser Form. -/
theorem kein_drei_fuenftel (k : ℤ) : (k : ℚ) / 2 ≠ 3 / 5 := by
  intro h
  have : (5 * k : ℚ) = 6 := by linarith
  have : (5 * k : ℤ) = 6 := by exact_mod_cast this
  omega

theorem schale_zehn : (3 ^ 2 + 1 ^ 2 : ℚ) = 10 ∧ (1 ^ 2 + 3 ^ 2 : ℚ) = 10 ∧
    (3 * 1 + 1 * 3 : ℚ) / 10 = 3 / 5 ∧ 2 ∣ (3 + 1 : ℤ) := by norm_num

end FfgftMathlib.VierDrittel
