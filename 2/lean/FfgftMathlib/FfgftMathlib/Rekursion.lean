/-
  Die Rekursion ξ_{n+1} = ξ_n(1 − 100ξ_n), ξ₀ = 4/30000
  A050, Dok. 295, 333, 381, 399 (Fall C), 405, 406

  Bewiesen wird (für die Folge selbst, ohne Kontinuumsnäherung):
  1. 0 < ξ_n ≤ 1/7500; streng fallend, kein Wert wird zweimal angenommen.
  2. Einziger Fixpunkt ist 0; Grenzwert ist 0.
  3. Kehrwert: 7500 + 100n ≤ 1/ξ_n ≤ 7500 + (100 + 50/37)·n
     (also die Kontinuumsform 1/(100(n+75)) als beweisbare Schranke, nicht nur als Näherung).
  4. Teleskopprodukt: ∏_{k<n}(1 − 100ξ_k) = ξ_n/ξ₀, mit Grenzwert 0.
  5. Der aufsummierte Defekt Σ100ξ_k ist unbeschränkt (Fall C schließt nie).
  6. Eingefroren: Defekt 100ξ₀ = 1/75; n·74/75 ist ganz genau für 75 ∣ n.
  7. Masse und Zeit: m_n·T_n und m_n·ξ_n bleiben konstant (Dok. 405).
-/
import Mathlib

open Filter Topology

namespace FfgftMathlib.Rekursion

/-- Die Rekursionsfolge mit ξ₀ = 4/30000. -/
noncomputable def xi : ℕ → ℝ
  | 0 => 4 / 30000
  | n + 1 => xi n * (1 - 100 * xi n)

lemma xi_zero : xi 0 = 1 / 7500 := by norm_num [xi]

lemma xi_succ (n : ℕ) : xi (n + 1) = xi n * (1 - 100 * xi n) := rfl

/-! ## 1. Positivität, Monotonie, Injektivität -/

theorem schranken (n : ℕ) : 0 < xi n ∧ xi n ≤ 1 / 7500 := by
  induction n with
  | zero => rw [xi_zero]; norm_num
  | succ n ih =>
    obtain ⟨h1, h2⟩ := ih
    rw [xi_succ]
    have h3 : 0 < 1 - 100 * xi n := by linarith
    exact ⟨mul_pos h1 h3, by nlinarith⟩

lemma faktor_pos (n : ℕ) : 0 < 1 - 100 * xi n := by
  have := (schranken n).2; linarith

theorem streng_fallend : StrictAnti xi := by
  refine strictAnti_nat_of_succ_lt fun n => ?_
  have h := (schranken n).1
  rw [xi_succ]; nlinarith

/-- Nichtschließungssatz (A050): kein Wert wird zweimal angenommen, 0 wird nie erreicht. -/
theorem kein_wert_zweimal : Function.Injective xi ∧ ∀ n, xi n ≠ 0 :=
  ⟨streng_fallend.injective, fun n => (schranken n).1.ne'⟩

/-! ## 2. Fixpunkt -/

theorem einziger_fixpunkt (x : ℝ) : x * (1 - 100 * x) = x ↔ x = 0 := by
  constructor
  · intro h
    have : x ^ 2 = 0 := by nlinarith
    exact pow_eq_zero_iff two_ne_zero |>.mp this
  · rintro rfl; ring

/-! ## 3. Schranken für den Kehrwert -/

lemma kehrwert_schritt (n : ℕ) :
    1 / xi (n + 1) = 1 / xi n + 100 / (1 - 100 * xi n) := by
  have h1 := (schranken n).1.ne'
  have h2 := (faktor_pos n).ne'
  rw [xi_succ]; field_simp

theorem kehrwert_unten (n : ℕ) : 7500 + 100 * (n : ℝ) ≤ 1 / xi n := by
  induction n with
  | zero => rw [xi_zero]; norm_num
  | succ n ih =>
    rw [kehrwert_schritt]
    have h2 := faktor_pos n
    have h3 := (schranken n).1
    have h4 : 100 ≤ 100 / (1 - 100 * xi n) := by
      rw [le_div_iff₀ h2]; nlinarith
    push_cast; linarith

theorem kehrwert_oben (n : ℕ) : 1 / xi n ≤ 7500 + (100 + 50 / 37) * (n : ℝ) := by
  induction n with
  | zero => rw [xi_zero]; norm_num
  | succ n ih =>
    rw [kehrwert_schritt]
    have h2 := faktor_pos n
    have h3 := (schranken n).2
    have h4 : 100 / (1 - 100 * xi n) ≤ 100 + 50 / 37 := by
      rw [div_le_iff₀ h2]; nlinarith
    push_cast; linarith

/-- Die Kontinuumsform aus Dok. 295 ist eine echte obere Schranke: ξ_n ≤ 1/(100(n+75)). -/
theorem kontinuumsform_obere_schranke (n : ℕ) : xi n ≤ 1 / (100 * ((n : ℝ) + 75)) := by
  have h1 := (schranken n).1
  have h2 := kehrwert_unten n
  have h3 : (0 : ℝ) < 100 * ((n : ℝ) + 75) := by positivity
  rw [le_div_iff₀ h3]
  rw [le_div_iff₀ h1] at h2
  linarith

theorem grenzwert_null : Tendsto xi atTop (𝓝 0) := by
  have h : Tendsto (fun n : ℕ => 1 / (100 * ((n : ℝ) + 75))) atTop (𝓝 0) := by
    have h1 : Tendsto (fun n : ℕ => 100 * ((n : ℝ) + 75)) atTop atTop :=
      Tendsto.const_mul_atTop (by norm_num)
        (tendsto_atTop_add_const_right _ _ tendsto_natCast_atTop_atTop)
    exact h1.inv_tendsto_atTop.congr fun n => by simp [one_div]
  exact squeeze_zero (fun n => (schranken n).1.le) kontinuumsform_obere_schranke h

/-! ## 4. Teleskopprodukt (Dok. 381) -/

theorem teleskopprodukt (n : ℕ) :
    ∏ k ∈ Finset.range n, (1 - 100 * xi k) = xi n / xi 0 := by
  induction n with
  | zero => simp [div_self (schranken 0).1.ne']
  | succ n ih => rw [Finset.prod_range_succ, ih, xi_succ]; ring

/-! ## 5. Unbeschränkter Defekt -/

lemma defekt_unten (k : ℕ) : 1 / ((102 : ℝ) * ((k : ℝ) + 1)) ≤ 100 * xi k := by
  have h1 := (schranken k).1
  have h2 := kehrwert_oben k
  rw [div_le_iff₀ h1] at h2
  have hk : (0 : ℝ) ≤ k := Nat.cast_nonneg k
  rw [div_le_iff₀ (by positivity)]
  nlinarith [mul_nonneg hk h1.le]

/-- Fall C: der kumulierte Defekt Σ100ξ_k übersteigt jede Schranke. -/
theorem defekt_unbeschraenkt :
    Tendsto (fun n => ∑ k ∈ Finset.range n, 100 * xi k) atTop atTop := by
  have h : Tendsto (fun n => ∑ k ∈ Finset.range n, (1 / 102 : ℝ) * (1 / ((k : ℝ) + 1)))
      atTop atTop := by
    simp_rw [← Finset.mul_sum]
    exact Tendsto.const_mul_atTop (by norm_num) Real.tendsto_sum_range_one_div_nat_succ_atTop
  refine tendsto_atTop_mono (fun n => Finset.sum_le_sum fun k _ => ?_) h
  have := defekt_unten k
  calc (1 / 102 : ℝ) * (1 / ((k : ℝ) + 1)) = 1 / (102 * ((k : ℝ) + 1)) := by
        rw [one_div_mul_one_div]
    _ ≤ _ := this

/-! ## 6. Eingefrorener Fall -/

theorem defekt_eingefroren : 100 * xi 0 = 1 / 75 ∧ 1 - 100 * xi 0 = 74 / 75 := by
  rw [xi_zero]; norm_num

/-- 75(1 − ε) = 74 genau für ε = 1/75 = 100ξ₀. -/
theorem schliessungskomma (ε : ℝ) : 75 * (1 - ε) = 74 ↔ ε = 100 * xi 0 := by
  rw [defekt_eingefroren.1]; constructor <;> intro h <;> linarith

/-- n verkürzte Umläufe ergeben eine ganze Zahl von Umläufen genau für 75 ∣ n. -/
theorem schliesst_gdw (n : ℕ) : (∃ m : ℤ, (n : ℚ) * (74 / 75) = m) ↔ 75 ∣ n := by
  constructor
  · rintro ⟨m, hm⟩
    have h1 : (n : ℚ) * 74 = m * 75 := by field_simp at hm; linarith
    have h2 : (n : ℤ) * 74 = m * 75 := by exact_mod_cast h1
    omega
  · rintro ⟨k, rfl⟩
    exact ⟨74 * k, by push_cast; ring⟩

/-! ## 7. Diskreter Massenlauf (Dok. 405) -/

/-- Mit T_{n+1} = K_n T_n und m_{n+1} = m_n/K_n bleiben m·T und m·ξ konstant. -/
theorem masse_mal_zeit (m T : ℕ → ℝ) (hT : ∀ n, T (n + 1) = (1 - 100 * xi n) * T n)
    (hm : ∀ n, m (n + 1) = m n / (1 - 100 * xi n)) (n : ℕ) :
    m n * T n = m 0 * T 0 ∧ m n * xi n = m 0 * xi 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := (faktor_pos n).ne'
    rw [hT, hm, xi_succ, ← ih.1, ← ih.2]
    constructor <;> field_simp <;> ring

end FfgftMathlib.Rekursion
