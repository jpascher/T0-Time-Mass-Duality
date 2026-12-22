/-
  Dok. 321 (SU(3) aus Z₃-Sektoren), 324 (Trine, Casimir), 336

  Bewiesen wird:
  1. Projektoren: in jeder kommutativen ℂ-Algebra mit t³ = 1 (die von τ erzeugte Algebra ist
     kommutativ) sind P_a = (1 + a·t + a²·t²)/3, a³ = 1, idempotent, für a ≠ b orthogonal,
     und τP_a = a⁻¹P_a.
  2. Die acht Übergangsoperatoren T₁…T₈ erfüllen die su(3)-Relationen der Tabelle in Dok. 321,
     die Normierung tr(T_aT_b) = δ_ab/2 und ΣT_a² = 4/3.
  3. Grenze der Aussage (a): Der Schluss läuft für jede Zahl n von Sektoren gleich;
     3 ist Eingabe (|Z₃| = 3), n² − 1 Generatoren folgen dann.
  4. Grenze der Aussage (b): Die drei Operatoren der Paarung H₁ ↔ H₂ (Abschnitt 7.3) liegen
     selbst in su(3) und vertauschen nicht mit T₁. Was mit allen T_a vertauscht, ist ein
     Vielfaches der Eins. Auf demselben ℂ³ gibt es also keine zweite, unabhängige SU(2);
     für SU(3)×SU(2) braucht es einen weiteren Faktor.
  5. Trine: T = 1 + (ω−1)P mit P² = P, ω³ = 1 gibt T³ = 1 exakt.
  6. Spurformel: sin²θ_W = 3/8; für N Farben N/(2(N+1)).
-/
import Mathlib

open Matrix Complex

namespace FfgftMathlib.SU3Sektoren

/-! ## 1. Sektorprojektoren -/

section Projektoren
variable {R : Type*} [CommRing R] [Algebra ℂ R]

/-- Projektor zum Sektor a (a ist die inverse Phase, a³ = 1). -/
noncomputable def P (t : R) (a : ℂ) : R := (1 / 3 : ℂ) • (1 + a • t + a ^ 2 • t ^ 2)

theorem P_idempotent (t : R) (ht : t ^ 3 = 1) (a : ℂ) (ha : a ^ 3 = 1) :
    P t a * P t a = P t a := by
  have h : (algebraMap ℂ R a) ^ 3 = 1 := by rw [← map_pow, ha, map_one]
  have h3 : (algebraMap ℂ R (1 / 3)) * 3 = 1 := by
    rw [← map_ofNat (algebraMap ℂ R) 3, ← map_mul]; norm_num
  unfold P
  simp only [Algebra.smul_def, map_pow]
  set b := algebraMap ℂ R a
  set c := algebraMap ℂ R (1 / 3)
  linear_combination (c ^ 2 * (b ^ 4 * t + 2 * b ^ 3)) * ht
    + (c ^ 2 * (b * t + 2)) * h + (c * (1 + b * t + b ^ 2 * t ^ 2)) * h3

theorem P_orthogonal (t : R) (ht : t ^ 3 = 1) (a b : ℂ) (ha : a ^ 3 = 1) (hb : b ^ 3 = 1)
    (hab : a ≠ b) : P t a * P t b = 0 := by
  have h1 : a ^ 2 + a * b + b ^ 2 = 0 := by
    have : (a - b) * (a ^ 2 + a * b + b ^ 2) = 0 := by linear_combination ha - hb
    exact (mul_eq_zero.mp this).resolve_left (sub_ne_zero.mpr hab)
  have h : (algebraMap ℂ R a) ^ 2 + algebraMap ℂ R a * algebraMap ℂ R b
      + (algebraMap ℂ R b) ^ 2 = 0 := by
    rw [← map_pow, ← map_pow, ← map_mul, ← map_add, ← map_add, h1, map_zero]
  have hA : (algebraMap ℂ R a) ^ 3 = 1 := by rw [← map_pow, ha, map_one]
  have hB : (algebraMap ℂ R b) ^ 3 = 1 := by rw [← map_pow, hb, map_one]
  unfold P
  simp only [Algebra.smul_def, map_pow]
  set x := algebraMap ℂ R a
  set y := algebraMap ℂ R b
  set c := algebraMap ℂ R (1 / 3)
  -- Koeffizienten von 1, t, t² verschwinden einzeln
  have k0 : 1 + x * y ^ 2 + x ^ 2 * y = 0 := by linear_combination y * h - hB
  have k1 : x + y + x ^ 2 * y ^ 2 = 0 := by
    linear_combination x ^ 2 * h - (x + y) * hA
  linear_combination (c ^ 2) * k0 + (c ^ 2 * t) * k1 + (c ^ 2 * t ^ 2) * h
    + (c ^ 2 * (x * y ^ 2 + x ^ 2 * y + x ^ 2 * y ^ 2 * t)) * ht

theorem P_eigen (t : R) (ht : t ^ 3 = 1) (a : ℂ) (ha : a ^ 3 = 1) :
    a • (t * P t a) = P t a := by
  have h : (algebraMap ℂ R a) ^ 3 = 1 := by rw [← map_pow, ha, map_one]
  unfold P
  simp only [Algebra.smul_def, map_pow]
  set b := algebraMap ℂ R a
  set c := algebraMap ℂ R (1 / 3)
  linear_combination (c * b ^ 3) * ht + c * h

end Projektoren

/-! ## 2. Die acht Übergangsoperatoren -/

/-- T₁…T₈ aus Dok. 321 (Index 0…7). -/
noncomputable def T : Fin 8 → Matrix (Fin 3) (Fin 3) ℂ
  | 0 => !![0, 1/2, 0; 1/2, 0, 0; 0, 0, 0]
  | 1 => !![0, -I/2, 0; I/2, 0, 0; 0, 0, 0]
  | 2 => !![1/2, 0, 0; 0, -1/2, 0; 0, 0, 0]
  | 3 => !![0, 0, 1/2; 0, 0, 0; 1/2, 0, 0]
  | 4 => !![0, 0, -I/2; 0, 0, 0; I/2, 0, 0]
  | 5 => !![0, 0, 0; 0, 0, 1/2; 0, 1/2, 0]
  | 6 => !![0, 0, 0; 0, 0, -I/2; 0, I/2, 0]
  | 7 => !![1/(2*(√3:ℝ)), 0, 0; 0, 1/(2*(√3:ℝ)), 0; 0, 0, -1/(√3:ℝ)]

lemma w3 : ((√3 : ℝ) : ℂ) ^ 2 = 3 := by
  have : (√3 : ℝ) ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  exact_mod_cast this

lemma w3_ne : ((√3 : ℝ) : ℂ) ≠ 0 := by
  have : (√3 : ℝ) ≠ 0 := by positivity
  exact_mod_cast this

/-- Kommutator. -/
noncomputable def K (X Y : Matrix (Fin 3) (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ := X * Y - Y * X

macro "mat3" : tactic => `(tactic| (
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [K, T, Matrix.mul_apply, Fin.sum_univ_three, Matrix.smul_apply, Matrix.sub_apply] <;>
    ring_nf <;> simp [I_sq] <;> ring_nf))

/-- [T₁,T₂] = iT₃ -/
theorem k12 : K (T 0) (T 1) = I • T 2 := by mat3
/-- [T₁,T₄] = (i/2)T₇, [T₁,T₅] = −(i/2)T₆ -/
theorem k14 : K (T 0) (T 3) = (I/2) • T 6 := by mat3
theorem k15 : K (T 0) (T 4) = (-I/2) • T 5 := by mat3
/-- [T₂,T₄] = (i/2)T₆, [T₂,T₅] = (i/2)T₇ -/
theorem k24 : K (T 1) (T 3) = (I/2) • T 5 := by mat3
theorem k25 : K (T 1) (T 4) = (I/2) • T 6 := by mat3
/-- [T₃,T₄] = (i/2)T₅, [T₃,T₆] = −(i/2)T₇ -/
theorem k34 : K (T 2) (T 3) = (I/2) • T 4 := by mat3
theorem k36 : K (T 2) (T 5) = (-I/2) • T 6 := by mat3
/-- [T₃,T₈] = 0 -/
theorem k38 : K (T 2) (T 7) = 0 := by mat3

/-- [T₄,T₅] = (i/2)T₃ + i(√3/2)T₈ und [T₆,T₇] = −(i/2)T₃ + i(√3/2)T₈ -/
theorem k45 : K (T 3) (T 4) = (I/2) • T 2 + (I * (√3:ℝ) / 2) • T 7 := by
  have h := w3_ne
  have h2 := w3
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [K, T, Matrix.mul_apply, Fin.sum_univ_three, Matrix.smul_apply, Matrix.sub_apply] <;>
    field_simp <;> ring_nf

theorem k67 : K (T 5) (T 6) = (-I/2) • T 2 + (I * (√3:ℝ) / 2) • T 7 := by
  have h := w3_ne
  have h2 := w3
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [K, T, Matrix.mul_apply, Fin.sum_univ_three, Matrix.smul_apply, Matrix.sub_apply] <;>
    field_simp <;> ring_nf

set_option maxHeartbeats 4000000 in
/-- Normierung tr(T_aT_b) = δ_ab/2 für alle 64 Paare. -/
theorem normierung (a b : Fin 8) : (T a * T b).trace = if a = b then 1/2 else 0 := by
  have h := w3_ne
  have h2 := w3
  have h4 : ((√3 : ℝ) : ℂ) ^ 4 = 9 := by
    rw [show (4 : ℕ) = 2 * 2 by norm_num, pow_mul, h2]; norm_num
  fin_cases a <;> fin_cases b <;>
    simp [T, Matrix.trace, Matrix.mul_apply, Fin.sum_univ_three] <;>
    field_simp <;> ring_nf <;> simp [I_sq, h2, h4] <;> norm_num

set_option maxHeartbeats 4000000 in
/-- Quadratischer Casimir der Fundamentaldarstellung: ΣT_a² = 4/3. -/
theorem casimir : ∑ a, T a * T a = (4/3 : ℂ) • (1 : Matrix (Fin 3) (Fin 3) ℂ) := by
  have h := w3_ne
  have h2 := w3
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Fin.sum_univ_eight, T, Matrix.mul_apply, Fin.sum_univ_three, Matrix.add_apply] <;>
    field_simp <;> ring_nf <;> simp [I_sq, h2] <;> ring_nf

/-- C₂(N) = (N² − 1)/(2N) ist 4/3 genau für N = 3 (unter den natürlichen Zahlen ≥ 1). -/
theorem casimir_nur_N3 (N : ℕ) (hN : 1 ≤ N) :
    ((N : ℚ) ^ 2 - 1) / (2 * N) = 4 / 3 ↔ N = 3 := by
  have h0 : (N : ℚ) ≠ 0 := by positivity
  constructor
  · intro h
    rw [div_eq_div_iff (by positivity) (by norm_num)] at h
    have h1 : ((N : ℚ) - 3) * (3 * N + 1) = 0 := by linear_combination h
    rcases mul_eq_zero.mp h1 with h2 | h2
    · have : (N : ℚ) = 3 := by linarith
      exact_mod_cast this
    · have : (0 : ℚ) ≤ N := by positivity
      linarith
  · rintro rfl; norm_num

/-! ## 4. Was mit allen T_a vertauscht, ist ein Vielfaches der Eins -/

macro "e3" : tactic => `(tactic| (
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [T, Matrix.single, Matrix.smul_apply, Matrix.sub_apply, Matrix.add_apply] <;>
    ring_nf <;> simp [I_sq] <;> ring_nf))

lemma e01 : Matrix.single (0 : Fin 3) (1 : Fin 3) (1 : ℂ) = T 0 + I • T 1 := by e3
lemma e10 : Matrix.single (1 : Fin 3) (0 : Fin 3) (1 : ℂ) = T 0 - I • T 1 := by e3
lemma e02 : Matrix.single (0 : Fin 3) (2 : Fin 3) (1 : ℂ) = T 3 + I • T 4 := by e3
lemma e20 : Matrix.single (2 : Fin 3) (0 : Fin 3) (1 : ℂ) = T 3 - I • T 4 := by e3
lemma e12 : Matrix.single (1 : Fin 3) (2 : Fin 3) (1 : ℂ) = T 5 + I • T 6 := by e3
lemma e21 : Matrix.single (2 : Fin 3) (1 : Fin 3) (1 : ℂ) = T 5 - I • T 6 := by e3

/-- Vertauscht M mit allen acht Operatoren, so ist M ein Vielfaches der Eins. -/
theorem kommutant_skalar (M : Matrix (Fin 3) (Fin 3) ℂ) (h : ∀ a, Commute (T a) M) :
    ∃ c : ℂ, M = c • (1 : Matrix (Fin 3) (Fin 3) ℂ) := by
  have hp (a b : Fin 8) : Commute (T a + I • T b) M :=
    (h a).add_left ((h b).smul_left I)
  have hm (a b : Fin 8) : Commute (T a - I • T b) M :=
    (h a).sub_left ((h b).smul_left I)
  have hall : Pairwise fun i j : Fin 3 => Commute (Matrix.single i j (1 : ℂ)) M := by
    intro i j hij
    fin_cases i <;> fin_cases j <;> simp at hij ⊢
    · rw [e01]; exact hp 0 1
    · rw [e02]; exact hp 3 4
    · rw [e10]; exact hm 0 1
    · rw [e12]; exact hp 5 6
    · rw [e20]; exact hm 3 4
    · rw [e21]; exact hm 5 6
  obtain ⟨c, hc⟩ := mem_range_scalar_of_commute_single hall
  refine ⟨c, ?_⟩
  rw [← hc, Matrix.scalar_apply, ← Matrix.smul_one_eq_diagonal]

/-- Die drei Operatoren der Paarung H₁ ↔ H₂ (Dok. 321, Abschnitt 7.3): σ₁/2, σ₂/2, σ₃/2
    auf den Sektoren 1 und 2. -/
noncomputable def S3 : Matrix (Fin 3) (Fin 3) ℂ := !![0, 0, 0; 0, 1/2, 0; 0, 0, -1/2]

/-- Sie bilden eine su(2) … -/
theorem su2_relation : K (T 5) (T 6) = I • S3 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [K, T, S3, Matrix.mul_apply, Fin.sum_univ_three, Matrix.smul_apply, Matrix.sub_apply] <;>
    ring_nf

/-- … die ganz in su(3) liegt: S₃ = (√3·T₈ − T₃)/2 … -/
theorem su2_in_su3 : S3 = ((√3:ℝ) / 2 : ℂ) • T 7 - (1/2 : ℂ) • T 2 := by
  have h := w3_ne
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [T, S3, Matrix.smul_apply, Matrix.sub_apply] <;> field_simp <;> ring_nf

/-- … und nicht mit der Farbe vertauscht: [T₁, T₆] = (i/2)T₅ ≠ 0. -/
theorem su2_vertauscht_nicht : K (T 0) (T 5) = (I/2) • T 4 ∧ ¬ Commute (T 0) (T 5) := by
  have h1 : K (T 0) (T 5) = (I/2) • T 4 := by mat3
  refine ⟨h1, fun h => ?_⟩
  have h0 : K (T 0) (T 5) = 0 := by rw [K, h.eq, sub_self]
  rw [h1] at h0
  have := congrFun (congrFun h0 0) 2
  simp [T, Matrix.smul_apply] at this

/-! ## 5. Trine-Satz (Dok. 324, 336) -/

/-- T = 1 + (ω − 1)P mit P² = P und ω³ = 1: T³ = 1, exakt und in jeder ℂ-Algebra. -/
theorem trine {R : Type*} [Ring R] [Algebra ℂ R] (p : R) (hp : p * p = p) (w : ℂ) (hw : w ^ 3 = 1) :
    (1 + (w - 1) • p) ^ 3 = 1 := by
  have h2 : (1 + (w - 1) • p) * (1 + (w - 1) • p) = 1 + (w ^ 2 - 1) • p := by
    rw [add_mul, one_mul, mul_add, mul_one, smul_mul_smul_comm, hp, add_assoc, ← add_smul, ← add_smul]
    congr 2; ring
  rw [pow_succ, pow_two, h2, add_mul, one_mul, mul_add, mul_one, smul_mul_smul_comm, hp,
    add_assoc, ← add_smul, ← add_smul]
  have : (w - 1 + (w ^ 2 - 1 + (w ^ 2 - 1) * (w - 1))) = 0 := by linear_combination hw
  rw [this, zero_smul, add_zero]

/-! ## 6. Spurformel -/

/-- sin²θ_W = tr T₃²/tr Q² = 3/8 für das 5-Plet (3× d mit −1/3, e mit −1, ν mit 0). -/
theorem weinberg_gut :
    ((3 * 0 + (1/2)^2 + (1/2)^2 : ℚ) / (3 * (1/3)^2 + 1^2 + 0^2)) = 3 / 8 := by norm_num

/-- Für N Farben mit Ladung −1/N: N/(2(N+1)); der Wert 3/8 gehört zu N = 3 und nur dazu. -/
theorem weinberg_N (N : ℕ) (hN : 1 ≤ N) :
    ((1/2)^2 + (1/2)^2 : ℚ) / (N * (1 / N)^2 + 1) = 3 / 8 ↔ N = 3 := by
  have h0 : (N : ℚ) ≠ 0 := by positivity
  have h1 : (N * (1 / N)^2 + 1 : ℚ) = (1 + N) / N := by field_simp; ring
  rw [h1]
  have h2 : (1 + N : ℚ) ≠ 0 := by positivity
  constructor
  · intro h
    field_simp at h
    have : (N : ℚ) = 3 := by linarith
    exact_mod_cast this
  · rintro rfl; norm_num

/-- Trialität (Dok. 321): Meson 1+2, Baryon 1+1+1, Digluon 0+0 sind neutral, ein Quark nicht. -/
theorem trialitaet : (1 + 2 : ZMod 3) = 0 ∧ (1 + 1 + 1 : ZMod 3) = 0 ∧ (0 + 0 : ZMod 3) = 0 ∧
    (1 : ZMod 3) ≠ 0 := by decide

end FfgftMathlib.SU3Sektoren
