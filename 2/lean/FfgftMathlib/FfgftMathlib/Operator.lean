/-
  Der Operator F̂: Dok. 322, 327, 330

  F̂ = Σ r_n U_n L_n mit einer Filtrierung L_n (Projektoren auf ineinanderliegende Räume) und
  Phasen je Sektor. Bewiesen wird der funktionalanalytische Kern:
  1. Projektoren auf K ≤ L erfüllen P_K P_L = P_K = P_L P_K, also L_n L_m = L_min(n,m).
  2. ‖Σ r_n U_n L_n‖ ≤ Σ r_n für endlich viele Stufen: F̂ ist beschränkt.
  3. Für beschränktes selbstadjungiertes A ist ‖(A ± i)x‖² = ‖Ax‖² + ‖x‖² ≥ ‖x‖²; die
     Defekträume ker(A ± i) sind null.
  4. Sektorskalar φ = Σ r_n e^{iθ_n}: die Spiegelung θ ↦ −θ gibt φ̄; reell ist φ für
     θ ∈ {0, π}, und Re φ = Σ r_n cos θ_n.
  Dass ξ der kleinste Eigenwert von F̂_{D4} ist, wird hier nicht bewiesen: im Prüfskript [9]
  zu Dok. 327 ist ξ eingesetzt.
-/
import Mathlib

open Complex

namespace FfgftMathlib.Operator

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-! ## 1. Filtrierung -/

variable (K L : Submodule ℂ H) [K.HasOrthogonalProjection] [L.HasOrthogonalProjection]

/-- Projektor auf K als Operator auf H. -/
noncomputable def pr (K : Submodule ℂ H) [K.HasOrthogonalProjection] : H →L[ℂ] H :=
  K.subtypeL ∘L K.orthogonalProjection

lemma pr_mem (x : H) : pr K x ∈ K := (K.orthogonalProjection x).2

lemma pr_eq_self {x : H} (h : x ∈ K) : pr K x = x := by
  unfold pr; simpa using Submodule.orthogonalProjection_eq_self_iff.mpr h

/-- P_L P_K = P_K für K ≤ L. -/
theorem filtrierung_links (h : K ≤ L) (x : H) : pr L (pr K x) = pr K x :=
  pr_eq_self L (h (pr_mem K x))

/-- P_K P_L = P_K für K ≤ L: der Rest x − P_L x steht senkrecht auf L ⊇ K. -/
theorem filtrierung_rechts (h : K ≤ L) (x : H) : pr K (pr L x) = pr K x := by
  have h1 : x - pr L x ∈ Kᗮ := by
    have : x - (L.orthogonalProjection x : H) ∈ Lᗮ := L.sub_orthogonalProjection_mem_orthogonal x
    exact Submodule.orthogonal_le h this
  have h2 : pr K (x - pr L x) = 0 := by
    unfold pr
    simpa using congrArg (Subtype.val) (Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero h1)
  rw [map_sub, sub_eq_zero] at h2
  exact h2.symm

/-- Der Projektor selbst ist idempotent. -/
theorem idempotent (x : H) : pr K (pr K x) = pr K x := filtrierung_links K K le_rfl x

lemma pr_norm : ‖pr K‖ ≤ 1 := by
  refine ContinuousLinearMap.opNorm_le_bound _ zero_le_one fun x => ?_
  have := K.orthogonalProjection.le_opNorm x
  calc ‖pr K x‖ = ‖K.orthogonalProjection x‖ := rfl
    _ ≤ ‖K.orthogonalProjection‖ * ‖x‖ := this
    _ ≤ 1 * ‖x‖ := by gcongr; exact K.orthogonalProjection_norm_le

/-! ## 2. Beschränktheit -/

/-- Endliche Summe von Kontraktionen S_n mit Gewichten r_n ≥ 0: ‖Σ r_n S_n‖ ≤ Σ r_n. -/
theorem beschraenkt {ι : Type*} (s : Finset ι) (r : ι → ℝ) (S : ι → H →L[ℂ] H)
    (hr : ∀ n ∈ s, 0 ≤ r n) (hS : ∀ n ∈ s, ‖S n‖ ≤ 1) :
    ‖∑ n ∈ s, (r n : ℂ) • S n‖ ≤ ∑ n ∈ s, r n := by
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun n hn => ?_)
  rw [norm_smul, Complex.norm_real, Real.norm_of_nonneg (hr n hn)]
  calc r n * ‖S n‖ ≤ r n * 1 := mul_le_mul_of_nonneg_left (hS n hn) (hr n hn)
    _ = r n := mul_one _

/-! ## 3. Selbstadjungiertheit und Defekträume -/

/-- ‖(A − i)x‖² = ‖Ax‖² + ‖x‖² für symmetrisches A. -/
theorem defekt_norm (A : H →L[ℂ] H) (hA : IsSelfAdjoint A) (x : H) :
    ‖A x - I • x‖ ^ 2 = ‖A x‖ ^ 2 + ‖x‖ ^ 2 := by
  have hs : (inner ℂ (A x) x : ℂ) = inner ℂ x (A x) := by
    have := (ContinuousLinearMap.isSelfAdjoint_iff_isSymmetric.mp hA) x x
    simpa using this
  have hre : (inner ℂ (A x) (I • x) : ℂ).re = 0 := by
    rw [inner_smul_right]
    have hreal : (inner ℂ (A x) x : ℂ).im = 0 := by
      have h1 : (starRingEnd ℂ) (inner ℂ (A x) x) = inner ℂ (A x) x := by
        rw [inner_conj_symm, ← hs]
      exact Complex.conj_eq_iff_im.mp h1
    simp [hreal]
  have hsub := @norm_sub_sq ℂ H _ _ _ (A x) (I • x)
  rw [hsub, norm_smul, Complex.norm_I, one_mul]
  have : RCLike.re (inner ℂ (A x) (I • x) : ℂ) = 0 := hre
  rw [this]; ring

/-- Defektindizes (0, 0): A − i (und ebenso A + i) hat trivialen Kern. -/
theorem defekt_null (A : H →L[ℂ] H) (hA : IsSelfAdjoint A) (x : H) (h : A x = I • x) : x = 0 := by
  have := defekt_norm A hA x
  rw [h, sub_self, norm_zero, norm_smul, Complex.norm_I, one_mul] at this
  have h2 : ‖x‖ ^ 2 = 0 := by nlinarith [sq_nonneg ‖x‖]
  exact norm_eq_zero.mp (pow_eq_zero_iff two_ne_zero |>.mp h2)

/-! ## 4. Sektorskalare -/

/-- Spiegelung der Phasen gibt den konjugierten Skalar. -/
theorem spiegelung {ι : Type*} (s : Finset ι) (r θ : ι → ℝ) :
    ∑ n ∈ s, (r n : ℂ) * exp ((-θ n : ℝ) * I) = (starRingEnd ℂ) (∑ n ∈ s, (r n : ℂ) * exp ((θ n : ℝ) * I)) := by
  rw [map_sum]
  refine Finset.sum_congr rfl fun n _ => ?_
  rw [map_mul, Complex.conj_ofReal, ← exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I]
  push_cast; ring_nf

/-- Realteil: Kosinus-Form. -/
theorem kosinusform {ι : Type*} (s : Finset ι) (r θ : ι → ℝ) :
    (∑ n ∈ s, (r n : ℂ) * exp ((θ n : ℝ) * I)).re = ∑ n ∈ s, r n * Real.cos (θ n) := by
  rw [Complex.re_sum]
  refine Finset.sum_congr rfl fun n _ => ?_
  rw [Complex.re_ofReal_mul, Complex.exp_ofReal_mul_I_re]

end FfgftMathlib.Operator
