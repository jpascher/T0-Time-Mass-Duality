/-
  Die Z₃-Wirkungen auf T⁴ und ihre Fixpunkte
  Dok. 314, 320, 321, 322, 330, 349, 399

  Im Korpus kommen zwei verschiedene Wirkungen der Ordnung 3 vor:
    A – Spur −2, isoklin, ohne festen Vektor (Dok. 314, 330, 349, 363, 399),
    τ – zyklische Vertauschung (x₁,x₂,x₃,x₄) ↦ (x₂,x₃,x₁,x₄) (Dok. 321), Spur 1.
  Bewiesen wird:
  1. Für jede lineare Isometrie A mit A² + A + 1 = 0 gilt ‖x − Ax‖² = 3‖x‖².
     (A erfüllt das, τ nicht.)
  2. Folge für die in Dok. 320/322/330 genannten Punkte (Einheit: volle Periode):
     F₇ = (2/3)(1,1,1,1) hat 3‖F₇‖² = 16/3; das ist keine ganze Zahl. F₇ ist deshalb unter
     keiner solchen Wirkung Fixpunkt eines ganzzahligen Gitters (ℤ⁴, D4, …).
     F₂ = (1/3)(1,1,1,0) hat 3‖F₂‖² = 1; das ist in D4 (gerades Gitter) unmöglich.
  3. Unter τ sind F₂, F₅, F₇ fest – aber ebenso jeder Punkt (a,a,a,b): die Fixmenge ist
     zweidimensional, nicht neun einzelne Punkte; det(1 − τ) = 0 gegen det(1 − A) = 9.
  4. τ hat eine invariante Richtung (x₄, in Dok. 321 Quelle von U(1)_Y), A hat keine.
     A und τ sind nicht konjugiert (Spur −2 gegen 1).
  5. Zyklische Stimmvertauschung in n-stufiger Stimmung (Dok. 399): drei Fixpunkte genau
     für 3 ∣ n, sonst einer – für alle n, nicht nur für geprüfte.
-/
import Mathlib

open Matrix

namespace FfgftMathlib.Fixpunkte

/-! ## 1. Der Normsatz -/

section Norm
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Isoklin: aus A² + A + 1 = 0 folgt ‖x − Ax‖² = 3‖x‖². -/
theorem normsatz (A : E →ₗᵢ[ℝ] E) (h : ∀ x, A (A x) + A x + x = 0) (x : E) :
    ‖x - A x‖ ^ 2 = 3 * ‖x‖ ^ 2 := by
  -- ⟨x, A²x⟩ = ⟨Ax, A³x⟩ = ⟨Ax, x⟩
  have h3 : A (A (A x)) = x := by
    have h1 := h (A x)
    have h2 := h x
    have h4 : A (A x) = -A x - x := by rw [← sub_eq_zero]; rw [← h2]; abel
    rw [← sub_eq_zero]
    calc A (A (A x)) - x = (A (A (A x)) + A (A x) + A x) - (A (A x) + A x + x) := by abel
      _ = 0 := by rw [h1, h2, sub_zero]
  have h5 : inner ℝ x (A (A x)) = inner ℝ x (A x) := by
    have := A.inner_map_map x (A (A x))
    rw [h3] at this
    rw [← this, real_inner_comm]
  have h6 : inner ℝ x (A (A x)) + inner ℝ x (A x) + ‖x‖ ^ 2 = 0 := by
    have := congrArg (fun y => inner ℝ x y) (h x)
    simp only [inner_add_right, inner_zero_right, real_inner_self_eq_norm_sq] at this
    exact this
  rw [norm_sub_sq_real, A.norm_map]
  rw [h5] at h6
  linarith

/-- Einziger fester Vektor einer solchen Wirkung ist 0. -/
theorem nur_null_fest (A : E →ₗᵢ[ℝ] E) (h : ∀ x, A (A x) + A x + x = 0) (x : E)
    (hx : A x = x) : x = 0 := by
  have := normsatz A h x
  rw [hx, sub_self, norm_zero] at this
  have h2 : ‖x‖ ^ 2 = 0 := by linarith
  exact norm_eq_zero.mp (pow_eq_zero_iff two_ne_zero |>.mp h2)

end Norm

/-! ## 2. Die Punkte F₂, F₅, F₇ -/

abbrev E4 := EuclideanSpace ℝ (Fin 4)

/-- F₂, F₅, F₇ aus Dok. 320, in Einheiten der vollen Periode 2πR. -/
noncomputable def F2 : E4 := !₂[1/3, 1/3, 1/3, 0]
noncomputable def F5 : E4 := !₂[2/3, 2/3, 2/3, 0]
noncomputable def F7 : E4 := !₂[2/3, 2/3, 2/3, 2/3]

lemma norm_sq4 (a b c d : ℝ) : ‖(!₂[a, b, c, d] : E4)‖ ^ 2 = a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2 := by
  rw [EuclideanSpace.norm_eq, Real.sq_sqrt (by positivity)]
  simp [Fin.sum_univ_four, sq_abs]

theorem dreifache_normen : 3 * ‖F2‖ ^ 2 = 1 ∧ 3 * ‖F5‖ ^ 2 = 4 ∧ 3 * ‖F7‖ ^ 2 = 16 / 3 := by
  refine ⟨?_, ?_, ?_⟩
  · rw [F2, norm_sq4]; norm_num
  · rw [F5, norm_sq4]; norm_num
  · rw [F7, norm_sq4]; norm_num

/-- F₇ ist kein Fixpunkt: x − Ax hat keine ganzzahlige Norm, liegt also in keinem Gitter,
    dessen Vektoren ganzzahliges Normquadrat haben (ℤ⁴, D4, A₂⊕A₂ …). -/
theorem F7_kein_fixpunkt (A : E4 →ₗᵢ[ℝ] E4) (h : ∀ x, A (A x) + A x + x = 0)
    (Λ : Set E4) (hΛ : ∀ v ∈ Λ, ∃ n : ℤ, ‖v‖ ^ 2 = n) : F7 - A F7 ∉ Λ := by
  intro hm
  obtain ⟨n, hn⟩ := hΛ _ hm
  rw [normsatz A h, dreifache_normen.2.2] at hn
  have h1 : (16 : ℝ) = 3 * n := by linarith
  have h2 : (16 : ℤ) = 3 * n := by exact_mod_cast h1
  omega

/-- F₂ ist in einem geraden Gitter (D4: alle Normquadrate gerade) kein Fixpunkt. -/
theorem F2_kein_fixpunkt_in_D4 (A : E4 →ₗᵢ[ℝ] E4) (h : ∀ x, A (A x) + A x + x = 0)
    (Λ : Set E4) (hΛ : ∀ v ∈ Λ, ∃ n : ℤ, ‖v‖ ^ 2 = 2 * n) : F2 - A F2 ∉ Λ := by
  intro hm
  obtain ⟨n, hn⟩ := hΛ _ hm
  rw [normsatz A h, dreifache_normen.1] at hn
  have h2 : (1 : ℤ) = 2 * n := by exact_mod_cast hn
  omega

/-! ## 3./4. Vergleich der beiden Wirkungen -/

/-- τ aus Dok. 321: zyklische Vertauschung der ersten drei Richtungen. -/
def tau : Matrix (Fin 4) (Fin 4) ℚ := !![0,1,0,0; 0,0,1,0; 1,0,0,0; 0,0,0,1]

/-- A aus Dok. 314/349: Rechtsmultiplikation mit q = (−1 − i − j − k)/2. -/
def A : Matrix (Fin 4) (Fin 4) ℚ :=
  (1/2 : ℚ) • !![-1, 1, 1, 1; -1, -1, -1, 1; -1, 1, -1, -1; -1, -1, 1, -1]

theorem A_eigenschaften : A * A + A + 1 = 0 ∧ A * Aᵀ = 1 ∧ A.trace = -2 := by
  refine ⟨?_, ?_, ?_⟩ <;> decide +kernel

theorem tau_eigenschaften : tau * tau * tau = 1 ∧ tau.trace = 1 ∧ tau * tau + tau + 1 ≠ 0 := by
  refine ⟨?_, ?_, ?_⟩ <;> decide +kernel

theorem determinanten : (1 - A).det = 9 ∧ (1 - tau).det = 0 := by
  constructor <;> decide +kernel

/-- Die beiden Wirkungen sind nicht konjugiert: kein Basiswechsel führt A in τ über. -/
theorem nicht_konjugiert (P : Matrix (Fin 4) (Fin 4) ℚ) (hP : IsUnit P.det) :
    P * A * P⁻¹ ≠ tau := by
  intro h
  have h1 : (P * A * P⁻¹).trace = A.trace := by
    rw [Matrix.trace_mul_comm, ← Matrix.mul_assoc, Matrix.nonsing_inv_mul P hP, Matrix.one_mul]
  rw [h, tau_eigenschaften.2.1, A_eigenschaften.2.2] at h1
  norm_num at h1

/-- Unter τ ist jeder Punkt (a,a,a,b) fest – eine ganze Ebene, darunter F₂, F₅, F₇. -/
theorem tau_fixebene (x : Fin 4 → ℚ) : tau *ᵥ x = x ↔ x 0 = x 1 ∧ x 1 = x 2 := by
  constructor
  · intro h
    have h0 := congrFun h 0
    have h1 := congrFun h 1
    simp [tau, Matrix.mulVec, dotProduct, Fin.sum_univ_four] at h0 h1
    exact ⟨h0.symm, h1.symm⟩
  · rintro ⟨h0, h1⟩
    ext i; fin_cases i <;>
      simp [tau, Matrix.mulVec, dotProduct, Fin.sum_univ_four, h0, h1]

/-- Unter A ist nur der Nullvektor fest: es gibt keine invariante vierte Richtung. -/
theorem A_keine_feste_richtung (x : Fin 4 → ℚ) (h : A *ᵥ x = x) : x = 0 := by
  have h2 : (A * A + A + 1) *ᵥ x = 0 := by rw [A_eigenschaften.1, Matrix.zero_mulVec]
  rw [Matrix.add_mulVec, Matrix.add_mulVec, Matrix.one_mulVec, ← Matrix.mulVec_mulVec, h, h] at h2
  ext i
  have := congrFun h2 i
  simp at this
  simp; linarith

/-! ## 5. Fixpunkte in n-stufiger Stimmung (Dok. 399) -/

/-- Wirkung der zyklischen Stimmvertauschung auf die Intervalle (a, b). -/
def stimm (n : ℕ) (p : ZMod n × ZMod n) : ZMod n × ZMod n := (p.2 - p.1, -p.1)

/-- (a, b) ist genau dann fest, wenn b = 2a und 3a = 0. -/
theorem stimm_fest (n : ℕ) (p : ZMod n × ZMod n) :
    stimm n p = p ↔ p.2 = 2 * p.1 ∧ 3 * p.1 = 0 := by
  obtain ⟨a, b⟩ := p
  simp only [stimm, Prod.mk.injEq]
  constructor
  · rintro ⟨h1, h2⟩
    have hb : b = 2 * a := by linear_combination h1
    exact ⟨hb, by linear_combination -h2 - hb⟩
  · rintro ⟨rfl, h3⟩
    exact ⟨by ring, by linear_combination -h3⟩

/-- Ist 3 kein Teiler von n, bleibt nur das Unisono. -/
theorem stimm_nur_unisono (n : ℕ) (h : ¬ 3 ∣ n) (p : ZMod n × ZMod n) (hp : stimm n p = p) :
    p = 0 := by
  obtain ⟨h1, h2⟩ := (stimm_fest n p).mp hp
  have hu : IsUnit (3 : ZMod n) := by
    have : Nat.Coprime 3 n := (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr h
    exact_mod_cast (ZMod.isUnit_iff_coprime 3 n).mpr this
  have ha : p.1 = 0 := by
    have := hu.mul_left_cancel (h2.trans (mul_zero 3).symm)
    exact this
  ext
  · exact ha
  · rw [h1, ha, mul_zero]; rfl

/-- Für n = 3m (m > 0) sind genau (0,0), (m,2m), (2m,4m) fest. -/
theorem stimm_drei_fixpunkte (m : ℕ) (hm : 0 < m) (p : ZMod (3 * m) × ZMod (3 * m)) :
    stimm (3 * m) p = p ↔
      p = (0, 0) ∨ p = ((m : ZMod (3 * m)), 2 * (m : ZMod (3 * m))) ∨
      p = (2 * (m : ZMod (3 * m)), 4 * (m : ZMod (3 * m))) := by
  haveI : NeZero (3 * m) := ⟨by omega⟩
  have h3m : (3 : ZMod (3 * m)) * (m : ZMod (3 * m)) = 0 := by
    have := ZMod.natCast_self (3 * m)
    push_cast at this; exact this
  rw [stimm_fest]
  constructor
  · rintro ⟨h1, h2⟩
    obtain ⟨a, b⟩ := p
    simp only at h1 h2
    -- a als natürliche Zahl < 3m
    have ha : ((a.val : ℕ) : ZMod (3 * m)) = a := ZMod.natCast_zmod_val a
    have hlt := ZMod.val_lt a
    have hd : 3 * m ∣ 3 * a.val := by
      rw [← ZMod.natCast_zmod_eq_zero_iff_dvd]; push_cast; rw [ha]; exact h2
    obtain ⟨t, ht⟩ : m ∣ a.val := (Nat.mul_dvd_mul_iff_left (by norm_num)).mp hd
    have ht3 : t < 3 := by
      by_contra hc
      have : 3 ≤ t := by omega
      have : m * 3 ≤ m * t := Nat.mul_le_mul_left m this
      omega
    subst h1
    rw [ht] at ha
    interval_cases t
    · left; simp at ha; simp [← ha]
    · right; left; simp at ha; simp [← ha]
    · right; right; push_cast at ha
      rw [← ha]; ext <;> simp <;> ring
  · rintro (rfl | rfl | rfl)
    · simp
    · exact ⟨rfl, h3m⟩
    · refine ⟨by ring, ?_⟩
      linear_combination 2 * h3m

end FfgftMathlib.Fixpunkte
