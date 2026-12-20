/-
  Dok. 406 – Nichtschließung und Perioden: die FFGFT-Spirale als Periodenweg
  (Skript: 2/python/Dok406_Skripte/pruef_406_spirale_periodenweg.py)

  Geprüft wird nur die Mathematik der Lesart, nicht ihre physikalische
  Zuordnung und nicht der Schanuel-Satz selbst (dessen Formalisierung liegt
  bei openai/math und ist nicht Teil dieses Projekts).

  1. Endpunkt und Stockwerk: exp(1 + 2πi) = exp(1).
  2. Der Periodenweg u(s) = exp(s(1 + 2πi)) hat Betrag eˢ und Winkel 2πs
     (logarithmische Spirale), beginnt bei 1 und endet bei e.
  3. FFGFT-Spirale ρ = 75·e^{β/2π}: je Runde (Δβ = 2π) Faktor e.
  4. Eingefrorener Fall: exp(2πi·74/75) ist primitive 75-te Einheitswurzel,
     die Windung schließt nach 75 Umläufen und nicht früher.
  5. Verkürzte Halbdrehung (Lesart zu Dok. 008):
     exp(iπ·74/75) + 1 = 1 − exp(−iπ/75).
-/
import Mathlib.Analysis.SpecialFunctions.Complex.Circle
import Mathlib.RingTheory.RootsOfUnity.Complex

open Real

namespace FfgftMathlib.Periodenweg

/-! ## 1. Endpunkt und Stockwerk -/

/-- Der Endpunkt unterscheidet die Stockwerke nicht: exp(1 + 2πi) = exp(1). -/
theorem endpunkt_stockwerk :
    Complex.exp (1 + 2 * π * Complex.I) = Complex.exp 1 := by
  rw [Complex.exp_add, Complex.exp_two_pi_mul_I, mul_one]

/-! ## 2. Der Periodenweg zu 1 + 2πi -/

/-- Der Weg u(s) = exp(s·(1 + 2πi)), 0 ≤ s ≤ 1. -/
noncomputable def weg (s : ℝ) : ℂ := Complex.exp (s * (1 + 2 * π * Complex.I))

/-- Polarform: Radius eˢ, Winkel 2πs – also ln|u| = arg u / 2π (Log-Spirale). -/
theorem weg_polar (s : ℝ) :
    weg s = (Real.exp s : ℂ) * Complex.exp (2 * π * s * Complex.I) := by
  unfold weg
  rw [mul_add, mul_one, Complex.exp_add, Complex.ofReal_exp]
  congr 2
  ring

/-- Betrag des Weges: ‖u(s)‖ = eˢ. -/
theorem weg_betrag (s : ℝ) : ‖weg s‖ = Real.exp s := by
  rw [weg_polar, norm_mul]
  · have h1 : ‖(Real.exp s : ℂ)‖ = Real.exp s := by
      rw [Complex.norm_real, Real.norm_eq_abs, abs_of_pos (Real.exp_pos s)]
    have h2 : ‖Complex.exp (2 * π * s * Complex.I)‖ = 1 := by
      have : (2 * π * s * Complex.I) = ((2 * π * s : ℝ) : ℂ) * Complex.I := by push_cast; ring
      rw [this, Complex.norm_exp_ofReal_mul_I]
    rw [h1, h2, mul_one]

/-- Der Weg beginnt bei 1. -/
theorem weg_start : weg 0 = 1 := by simp [weg]

/-- Der Weg endet bei e. -/
theorem weg_ende : weg 1 = (Real.exp 1 : ℂ) := by
  unfold weg
  rw [Complex.ofReal_one, one_mul, endpunkt_stockwerk, Complex.ofReal_exp, Complex.ofReal_one]

/-! ## 3. Die FFGFT-Spirale ρ = 75·e^{β/2π} -/

/-- Radius der FFGFT-Spirale als Funktion des Präzessionswinkels. -/
noncomputable def rho (β : ℝ) : ℝ := 75 * Real.exp (β / (2 * π))

/-- Je Präzessionsrunde (Δβ = 2π) wächst der Radius um den Faktor e. -/
theorem rho_runde (β : ℝ) : rho (β + 2 * π) = Real.exp 1 * rho β := by
  have h : (2 * π) ≠ 0 := (by positivity : (0 : ℝ) < 2 * π).ne'
  unfold rho
  rw [add_div, div_self h, Real.exp_add]
  ring

/-! ## 4. Eingefrorener Fall: Rotationszahl 74/75 -/

/-- exp(2πi·74/75) ist eine primitive 75-te Einheitswurzel. -/
theorem einheitswurzel_74_75 :
    IsPrimitiveRoot (Complex.exp (2 * π * Complex.I * (74 / 75))) 75 := by
  have h := Complex.isPrimitiveRoot_exp_of_coprime 74 75 (by norm_num) (by decide)
  simpa using h

/-- Nach 75 Umläufen schließt die Windung. -/
theorem schliesst_nach_75 :
    Complex.exp (2 * π * Complex.I * (74 / 75)) ^ 75 = 1 :=
  einheitswurzel_74_75.pow_eq_one

/-- … und nicht früher. -/
theorem schliesst_nicht_frueher (k : ℕ) (hk0 : 0 < k) (hk : k < 75) :
    Complex.exp (2 * π * Complex.I * (74 / 75)) ^ k ≠ 1 :=
  einheitswurzel_74_75.pow_ne_one_of_pos_of_lt hk0 hk

/-! ## 5. Verkürzte Halbdrehung (Lesart zu Dok. 008) -/

/-- exp(iπ·74/75) + 1 = 1 − exp(−iπ/75). -/
theorem halbdrehung :
    Complex.exp (π * Complex.I * (74 / 75)) + 1
      = 1 - Complex.exp (-(π * Complex.I / 75)) := by
  have h : (π : ℂ) * Complex.I * (74 / 75) = π * Complex.I + -(π * Complex.I / 75) := by ring
  rw [h, Complex.exp_add, Complex.exp_pi_mul_I]
  ring

end FfgftMathlib.Periodenweg
