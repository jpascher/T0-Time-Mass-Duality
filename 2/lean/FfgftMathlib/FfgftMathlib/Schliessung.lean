/-
  Schließung und Komma: Dok. 315, 316, 333, 339, 358, 399, A040

  Bewiesen wird:
  1. Additive Form 1 − 100ξ = 74/75 exakt; multiplikative Form (1 − ξ)¹⁰⁰ liegt darüber,
     Abstand zwischen 8,76·10⁻⁵ und 8,77·10⁻⁵; Binomialterm 4950ξ² = 8,8·10⁻⁵.
  2. Torus-Dichotomie auf dem Kreis: die Vielfachen von a sind genau dann dicht, wenn a
     irrational ist; für a = 74/75 ist die Ordnung 75.
  3. Reine Quinten schließen nie: 3^a = 2^b nur für a = b = 0; log₂(3/2) ist irrational,
     die Quintenfolge liegt also dicht auf dem Oktavkreis.
  4. In jeder endlichen Gruppe schließt jede Kette (kein Komma).
  5. K_frak^(−36) gegen 16/π²: relativer Abstand zwischen 9,97·10⁻⁵ und 9,98·10⁻⁵, nicht null.
     Die Beziehung ist also eine Näherung und keine Gleichung.
  6. Kommas als exakte Brüche: Diesis 128/125, pythagoreisches Komma 3¹²/2¹⁹.
-/
import Mathlib

open Real

namespace FfgftMathlib.Schliessung

/-! ## 1. Additive und multiplikative Form -/

theorem additiv : (1 : ℚ) - 100 * (4 / 30000) = 74 / 75 ∧ 100 * (4 / 30000 : ℚ) = 1 / 75 := by
  norm_num

theorem formabstand :
    (876 / 10 ^ 7 : ℚ) < (1 - 4 / 30000) ^ 100 - 74 / 75 ∧
      (1 - 4 / 30000 : ℚ) ^ 100 - 74 / 75 < 877 / 10 ^ 7 := by norm_num

theorem binomialterm : (4950 : ℚ) * (4 / 30000) ^ 2 = 88 / 10 ^ 6 := by norm_num

/-! ## 2. Dichotomie rational/irrational -/

/-- Drehung um den Bruchteil a: dichte Bahn genau für irrationales a. -/
theorem dicht_gdw_irrational (a : ℝ) :
    DenseRange (fun n : ℤ => n • (a : AddCircle (1 : ℝ))) ↔ Irrational a := by
  have := AddCircle.denseRange_zsmul_coe_iff (a := a) (p := 1)
  simpa using this

/-- Die Drehung um 74/75 hat genau die Ordnung 75. -/
theorem ordnung_75 : addOrderOf ((74 / 75 : ℝ) : AddCircle (1 : ℝ)) = 75 := by
  haveI : Fact ((0 : ℝ) < 1) := ⟨one_pos⟩
  have h := AddCircle.addOrderOf_div_of_gcd_eq_one (p := (1 : ℝ)) (m := 74) (n := 75)
    (by norm_num) (by decide)
  simpa using h

/-! ## 3. Reine Quinten -/

/-- 3^a = 2^b nur für a = b = 0 (Dok. 358 Satz A). -/
theorem quinten_schliessen_nie (a b : ℕ) (h : 3 ^ a = 2 ^ b) : a = 0 ∧ b = 0 := by
  have hb : b = 0 := by
    by_contra hb
    have h2 : 2 ∣ 3 ^ a := h ▸ dvd_pow_self 2 hb
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h2
    omega
  subst hb
  refine ⟨?_, rfl⟩
  by_contra ha
  have h3 : 1 < 3 ^ a := Nat.one_lt_pow ha (by norm_num)
  simp at h; omega

/-- log₂(3/2) ist irrational. -/
theorem quinte_irrational : Irrational (Real.logb 2 (3 / 2)) := by
  rintro ⟨q, hq⟩
  -- q = m/n mit n > 0; dann (3/2)^n = 2^m
  have hn : (0 : ℝ) < q.den := by exact_mod_cast q.pos
  have h1 : (3 / 2 : ℝ) = 2 ^ (q : ℝ) := by
    rw [hq, Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)]
  have h2 : (3 / 2 : ℝ) ^ q.den = 2 ^ (q.num : ℝ) := by
    rw [h1, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    congr 1
    have : (q : ℝ) = q.num / q.den := by exact_mod_cast (Rat.num_div_den q).symm
    rw [this]; field_simp
  have hpos : (0 : ℝ) < q := by
    rw [hq]; exact Real.logb_pos (by norm_num) (by norm_num)
  have hnum : 0 < q.num := Rat.num_pos.mpr (by exact_mod_cast hpos)
  obtain ⟨m, hm⟩ := Int.eq_ofNat_of_zero_le hnum.le
  rw [hm] at h2
  have h3 : (3 : ℝ) ^ q.den = 2 ^ (m + q.den) := by
    have h4 : ((m : ℤ) : ℝ) = ((m : ℕ) : ℝ) := by push_cast; rfl
    rw [h4, Real.rpow_natCast, div_pow, div_eq_iff (by positivity)] at h2
    rw [h2, pow_add]
  have h5 : 3 ^ q.den = 2 ^ (m + q.den) := by exact_mod_cast h3
  have := (quinten_schliessen_nie _ _ h5).1
  exact q.den_nz this

/-- Die Folge reiner Quinten liegt dicht auf dem Oktavkreis. -/
theorem quintenfolge_dicht :
    DenseRange (fun n : ℤ => n • (Real.logb 2 (3 / 2) : AddCircle (1 : ℝ))) :=
  (dicht_gdw_irrational _).mpr quinte_irrational

/-! ## 4. Endliche Gruppen: kein Komma -/

/-- In einer endlichen Gruppe der Ordnung n ist gⁿ = 1; speziell x^(3^k − 1) = 1 in GF(3^k)*. -/
theorem kein_komma (G : Type*) [Group G] [Fintype G] (g : G) : g ^ Fintype.card G = 1 :=
  pow_card_eq_one

/-! ## 5. K_frak^(−36) und 16/π² -/

/-- Relativer Abstand rund 10⁻⁴ (Dok. 315: 0,01 %) und ungleich null. -/
theorem packungsdichte :
    (9.97 / 10 ^ 5 : ℝ) < (75 / 74 : ℝ) ^ 36 * (π ^ 2 / 16) - 1 ∧
      (75 / 74 : ℝ) ^ 36 * (π ^ 2 / 16) - 1 < 9.98 / 10 ^ 5 := by
  have h1 := Real.pi_gt_d20
  have h2 := Real.pi_lt_d20
  have h3 : (3.14159265358979323846 : ℝ) ^ 2 < π ^ 2 := by
    apply pow_lt_pow_left₀ h1 (by norm_num) (by norm_num)
  have h4 : π ^ 2 < (3.14159265358979323847 : ℝ) ^ 2 := by
    apply pow_lt_pow_left₀ h2 (by positivity) (by norm_num)
  have hc : (0 : ℝ) < (75 / 74 : ℝ) ^ 36 := by positivity
  constructor
  · have := mul_lt_mul_of_pos_left (div_lt_div_of_pos_right h3 (by norm_num : (0 : ℝ) < 16)) hc
    refine lt_of_lt_of_le ?_ (sub_le_sub_right this.le 1)
    norm_num
  · have := mul_lt_mul_of_pos_left (div_lt_div_of_pos_right h4 (by norm_num : (0 : ℝ) < 16)) hc
    refine lt_of_le_of_lt (sub_le_sub_right this.le 1) ?_
    norm_num

/-- K^(−36) = 16/π² gilt nicht exakt (Dok. 339 führt die Näherung unter [B]). -/
theorem packungsdichte_nicht_exakt : (75 / 74 : ℝ) ^ 36 ≠ 16 / π ^ 2 := by
  intro h
  have h1 := packungsdichte.1
  rw [h] at h1
  have : (16 / π ^ 2) * (π ^ 2 / 16) = 1 := by have := Real.pi_ne_zero; field_simp
  rw [this] at h1; norm_num at h1

/-! ## 6. Kommas -/

theorem kommas : (2 : ℚ) / (5 / 4) ^ 3 = 128 / 125 ∧
    (3 / 2 : ℚ) ^ 12 / 2 ^ 7 = 3 ^ 12 / 2 ^ 19 ∧ (1 : ℚ) < 3 ^ 12 / 2 ^ 19 := by norm_num

end FfgftMathlib.Schliessung
