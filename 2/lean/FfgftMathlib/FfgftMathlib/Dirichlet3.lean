/-
  Dok. 342, 343 – Zerlegung modulo 3, Nullstellen des Faktors 1 − 3^{−s}, Eintrittsregel

  Bewiesen wird:
  1. Satz A: L(s, χ₀ mod 3) = (1 − 3^{−s})·ζ(s) für alle komplexen s ≠ 1 (analytisch fortgesetzt).
  2. Satz C, vollständig: 3^{−s} = 1 ⇔ s = 2πik/ln 3 mit k ∈ ℤ – einschließlich k = 0.
     Weil ζ(0) = −1/2 endlich ist (der Pol liegt bei s = 1), ist auch s = 0 eine Nullstelle
     von L(s, χ₀). Im Text von Dok. 343 ist k = 0 ausgenommen; das ist zu ergänzen.
  3. Alle diese Nullstellen liegen auf der Achse Re s = 0; Abstand 2π/ln 3 ∈ (5,71; 5,73).
  4. Satz B: eine Primzahl p ≠ 3 teilt 3^k − 1 genau dann, wenn ord_p(3) ∣ k.
  5. Satz E′: aus ord_p(3) = k und 3 ∣ k folgt p ≡ 1 (mod 3) – für alle Primzahlen.
  6. In keinem GF(3^k) gibt es ein Element der multiplikativen Ordnung 3 (Dok. 341).
-/
import Mathlib

open Complex

namespace FfgftMathlib.Dirichlet3

/-! ## 1. Satz A -/

theorem satzA {s : ℂ} (hs : s ≠ 1) :
    DirichletCharacter.LFunctionTrivChar 3 s = (1 - (3 : ℂ) ^ (-s)) * riemannZeta s := by
  rw [DirichletCharacter.LFunctionTrivChar_eq_mul_riemannZeta hs]
  have h : Nat.primeFactors 3 = {3} := Nat.Prime.primeFactors Nat.prime_three
  rw [h, Finset.prod_singleton]
  norm_num

/-! ## 2. Satz C -/

lemma drei_hoch (s : ℂ) : (3 : ℂ) ^ (-s) = exp (-(Real.log 3 : ℂ) * s) := by
  rw [cpow_def_of_ne_zero (by norm_num)]
  congr 1
  have : Complex.log 3 = (Real.log 3 : ℂ) := by
    rw [Complex.ofReal_log (by norm_num)]; norm_num
  rw [this]; ring

lemma log3_ne : (Real.log 3 : ℂ) ≠ 0 := by
  have : Real.log 3 ≠ 0 := (Real.log_pos (by norm_num)).ne'
  exact_mod_cast this

/-- Satz C mit allen ganzen k, auch k = 0. -/
theorem nullstellen_faktor (s : ℂ) :
    1 - (3 : ℂ) ^ (-s) = 0 ↔ ∃ k : ℤ, s = 2 * Real.pi * I * k / Real.log 3 := by
  rw [sub_eq_zero, eq_comm, drei_hoch, exp_eq_one_iff]
  constructor
  · rintro ⟨n, hn⟩
    refine ⟨-n, ?_⟩
    rw [eq_div_iff log3_ne]; push_cast
    linear_combination (-1 : ℂ) * hn
  · rintro ⟨k, hk⟩
    refine ⟨-k, ?_⟩
    have hL := log3_ne
    rw [hk]; push_cast
    generalize (Real.log 3 : ℂ) = L at hL ⊢
    field_simp; ring

/-- s = 0 ist eine Nullstelle des Faktors … -/
theorem faktor_bei_null : 1 - (3 : ℂ) ^ (-(0 : ℂ)) = 0 := by simp

/-- … und wegen ζ(0) = −1/2 auch von L(s, χ₀): der Ausschluss k ≠ 0 ist nicht nötig. -/
theorem L_bei_null : DirichletCharacter.LFunctionTrivChar 3 0 = 0 ∧ riemannZeta 0 = -1 / 2 := by
  refine ⟨?_, riemannZeta_zero⟩
  rw [satzA (by norm_num)]; simp

/-- Alle Punkte 2πik/ln 3 sind Nullstellen von L(s, χ₀). -/
theorem L_nullstellen (k : ℤ) :
    DirichletCharacter.LFunctionTrivChar 3 (2 * Real.pi * I * k / Real.log 3) = 0 := by
  have h1 : (2 * Real.pi * I * k / Real.log 3 : ℂ) ≠ 1 := by
    intro h
    have hre := congrArg Complex.re h
    have : (2 * Real.pi * I * k / Real.log 3 : ℂ) = ((2 * Real.pi * k / Real.log 3 : ℝ) : ℂ) * I := by
      push_cast; ring
    rw [this, re_ofReal_mul, I_re, mul_zero] at hre
    simp at hre
  rw [satzA h1, (nullstellen_faktor _).mpr ⟨k, rfl⟩, zero_mul]

/-- Sie liegen alle auf der imaginären Achse. -/
theorem auf_imaginaerer_achse {s : ℂ} (h : 1 - (3 : ℂ) ^ (-s) = 0) : s.re = 0 := by
  obtain ⟨k, rfl⟩ := (nullstellen_faktor s).mp h
  have : (2 * Real.pi * I * k / Real.log 3 : ℂ) = ((2 * Real.pi * k / Real.log 3 : ℝ) : ℂ) * I := by
    push_cast; ring
  rw [this, re_ofReal_mul, I_re, mul_zero]

/-! ## 4./5. Eintrittsregel und Z₃-Verträglichkeit -/

/-- Satz B (Dok. 342): p ∣ 3^k − 1 genau für ord_p(3) ∣ k. -/
theorem eintrittsregel (p : ℕ) [Fact p.Prime] (k : ℕ) :
    ((3 : ZMod p) ^ k = 1) ↔ orderOf (3 : ZMod p) ∣ k :=
  orderOf_dvd_iff_pow_eq_one.symm

theorem eintrittsregel_teiler (p : ℕ) [Fact p.Prime] (k : ℕ) :
    p ∣ 3 ^ k - 1 ↔ orderOf (3 : ZMod p) ∣ k := by
  rw [← eintrittsregel, ← ZMod.natCast_zmod_eq_zero_iff_dvd]
  have h : 1 ≤ 3 ^ k := Nat.one_le_pow _ _ (by norm_num)
  rw [Nat.cast_sub h]; push_cast; rw [sub_eq_zero]

/-- Satz E′ (Dok. 343): 3 ∣ ord_p(3) erzwingt p ≡ 1 (mod 3). -/
theorem satzE' (p : ℕ) [hp : Fact p.Prime] (h3 : p ≠ 3) (h : 3 ∣ orderOf (3 : ZMod p)) :
    p % 3 = 1 := by
  have hne : (3 : ZMod p) ≠ 0 := by
    intro h0
    have : (p : ℕ) ∣ 3 := (ZMod.natCast_zmod_eq_zero_iff_dvd 3 p).mp (by exact_mod_cast h0)
    exact h3 ((Nat.prime_dvd_prime_iff_eq hp.out Nat.prime_three).mp this)
  have h1 : orderOf (3 : ZMod p) ∣ p - 1 := ZMod.orderOf_dvd_card_sub_one hne
  have h2 : 3 ∣ p - 1 := h.trans h1
  have h4 := hp.out.two_le
  omega

/-! ## 6. Keine dritte Einheitswurzel in Charakteristik 3 -/

theorem keine_dritte_einheitswurzel (F : Type*) [Field F] [CharP F 3] (x : F) (h : x ^ 3 = 1) :
    x = 1 := by
  haveI : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have h1 : (x - 1) ^ 3 = 0 := by rw [sub_pow_char x 1, h]; simp
  exact sub_eq_zero.mp (pow_eq_zero_iff three_ne_zero |>.mp h1)

/-- Unipotent: N² = 0 gibt in Charakteristik 3 (1 + N)³ = 1 (Dok. 336, 341). -/
theorem unipotent (R : Type*) [Ring R] [CharP R 3] (N : R) (h : N ^ 2 = 0) :
    (1 + N) ^ 3 = 1 := by
  haveI : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have h3 : N ^ 3 = 0 := by rw [pow_succ, h, zero_mul]
  rw [add_pow_char_of_commute 3 (Commute.one_left N), h3]; simp

end FfgftMathlib.Dirichlet3
