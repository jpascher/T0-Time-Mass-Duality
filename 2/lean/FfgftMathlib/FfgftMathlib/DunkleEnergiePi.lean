/-
  Dunkle Energie als Projektionsgröße: Aussagen mit π und Ableitungen
  (Mathlib-Ergänzung zu FfgftPilot/DunkleEnergie.lean;
   Skripte: 2/python/DunkleEnergie_Skripte/)

  Lesart [S]: Die Dunkle Energie ist die ausgerollte Erscheinung der
  Abschlussskala Λ* (Dok. 312), kein eigenes Feld. Zeitliche Änderung
  kann dann nur aus der Projektion kommen (Schließungsgabelung A/B/C,
  Dok. 295/313/314). Fall C: 1/ξ wächst um 100 je Umlauf, also
  ρ_DE ∝ ξ²⁰ ∝ (1 + θ/(150π))⁻²⁰ mit θ = H₀(η − η₀); heute
  dθ/d ln a = 1, also w₀ = −1 + 20/(450π).
-/
import Mathlib.Data.Real.Pi.Bounds
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

open Real

namespace FfgftMathlib.DunkleEnergie

/-! ## 1. Bremsparameter, reell -/

/-- Flach mit Materie und Λ: q₀ = Ω_m/2 − Ω_Λ = (1 − κ)/2 mit κ = 3Ω_Λ. -/
theorem q0_kappa (Ωm ΩΛ : ℝ) (h : Ωm + ΩΛ = 1) :
    Ωm / 2 - ΩΛ = (1 - 3 * ΩΛ) / 2 := by linarith

/-- Beschleunigung genau dann, wenn κ = 3Ω_Λ > 1. -/
theorem beschleunigt_gdw (Ωm ΩΛ : ℝ) (h : Ωm + ΩΛ = 1) :
    Ωm / 2 - ΩΛ < 0 ↔ 1 < 3 * ΩΛ := by constructor <;> intro <;> linarith

/-- Mit Strahlung (w = 1/3) und Materie (w = 0), ohne Λ: q₀ ≥ 0. -/
theorem keine_beschleunigung_ohne_lambda (Ωr Ωm : ℝ) (hr : 0 ≤ Ωr) (hm : 0 ≤ Ωm) :
    0 ≤ Ωr + Ωm / 2 := by linarith

/-! ## 2. Fall C: w₀ = −1 + 20/(450π) liegt bei −0,986 -/

/-- Vorhersage für w₀ im Fall C (ξ läuft, ein Rekursionsschritt je Umlauf). -/
noncomputable def w0C : ℝ := -1 + 20 / (450 * π)

/-- Schranken: −0,9860 < w₀ < −0,9858. -/
theorem w0C_schranken : -0.9860 < w0C ∧ w0C < -0.9858 := by
  have h1 := pi_gt_d2   -- 3,14 < π
  have h2 := pi_lt_d2   -- π < 3,15
  have hp : 0 < π := pi_pos
  unfold w0C
  constructor
  · rw [show (-0.9860 : ℝ) = -1 + 0.0140 by norm_num]
    have : (0.0140 : ℝ) < 20 / (450 * π) := by
      rw [lt_div_iff₀ (by positivity)]; nlinarith
    linarith
  · rw [show (-0.9858 : ℝ) = -1 + 0.0142 by norm_num]
    have : 20 / (450 * π) < (0.0142 : ℝ) := by
      rw [div_lt_iff₀ (by positivity)]; nlinarith
    linarith

/-- Fall C weicht von w = −1 um weniger als 0,015 ab: |1 + w₀| < 0,015. -/
theorem fallC_nahe_lambda : |1 + w0C| < 0.015 := by
  obtain ⟨h1, h2⟩ := w0C_schranken
  rw [abs_lt]; constructor <;> linarith

/-- Abstand zum DESI-Wert w₀ = −0,752 ± 0,057 (DESI+CMB+DESY5,
    arXiv:2503.14738, Gl. 28): mehr als 4 Standardabweichungen,
    nur in w₀ (die Korrelation mit wₐ ist hier nicht berücksichtigt). -/
theorem fallC_abstand_desi : 4 < (-0.752 - w0C) / 0.057 := by
  obtain ⟨_, h2⟩ := w0C_schranken
  rw [lt_div_iff₀ (by norm_num)]; linarith

/-- Dichteverhältnis an der Wand (θ = −π) gegen heute: (149/150)⁻²⁰
    liegt zwischen 1,14 und 1,15. -/
theorem wand_verhaeltnis :
    (1.14 : ℝ) < ((149 : ℝ) / 150)⁻¹ ^ 20 ∧ ((149 : ℝ) / 150)⁻¹ ^ 20 < 1.15 := by
  constructor <;> norm_num

/-! ## 3. Halbzyklus: Spiegelsymmetrie erzwingt H = 0 am Beobachter

  Fall A der Schließungsgabelung (exakte Periode 2π). Ist m(θ) um die
  Wand θ = π spiegelsymmetrisch, so ist m gerade um θ = 0, und die
  Ableitung am Beobachter verschwindet: H = a'/a² = 0 — im Widerspruch
  zu H₀ ≠ 0. Der Halbzyklus folgt also nicht aus der Symmetrie. -/

theorem gerade_um_null (f : ℝ → ℝ)
    (hper : ∀ x, f (x + 2 * π) = f x)
    (hsym : ∀ x, f (π + x) = f (π - x)) (x : ℝ) : f (-x) = f x := by
  have h1 := hper (-x)
  have h2 := hsym (π - x)
  rw [show -x + 2 * π = π + (π - x) by ring, h2,
      show π - (π - x) = x by ring] at h1
  exact h1.symm

theorem keine_aenderung_am_beobachter (f : ℝ → ℝ)
    (hper : ∀ x, f (x + 2 * π) = f x)
    (hsym : ∀ x, f (π + x) = f (π - x)) :
    deriv f 0 = 0 := by
  have hf : (fun x => f (-x)) = f := funext (gerade_um_null f hper hsym)
  have h := deriv_comp_neg (f := f) (x := 0)
  rw [hf, neg_zero] at h
  linarith

/-! ## 4. Wegverlängerung als Entfernungsgesetz: Richtungen geprüft

  Konstante Verlängerungsrate je Wegstück heißt 1+z = e^{ξx}; in der
  Massenlesart a(η) = e^{Hη} in konformer Zeit. Mit dt = a dη folgt
  t(η) = e^{Hη}/H, also a = H·t: linear in t, q = 0.
  Richtung der Beschleunigung: q = −a·ä/ȧ² < 0 genau dann, wenn ä > 0,
  d. h. die Rate ȧ (in der Massenlesart die Verlängerungsrate je
  Wegstück, aH/c) wächst zur Gegenwart hin. Gegen die Rotverschiebung
  aufgetragen, r(z) = E(z)/(1+z) mit E(0) = 1: r′(0) = E′(0) − 1 = q₀.
  Beschleunigung (q₀ < 0) heißt also: r fällt mit z, ist heute größer. -/

/-- dt/dη = a(η) für a = e^{Hη} und t = e^{Hη}/H. -/
theorem kosmische_zeit_ableitung (H η : ℝ) (hH : H ≠ 0) :
    HasDerivAt (fun η => Real.exp (H * η) / H) (Real.exp (H * η)) η := by
  have h1 : HasDerivAt (fun η => H * η) H η := by
    simpa using (hasDerivAt_id η).const_mul H
  have h2 := (h1.exp).div_const H
  convert h2 using 1
  field_simp

/-- a = H·t: der Skalenfaktor ist linear in der kosmischen Zeit. -/
theorem exp_konform_ist_linear (H η : ℝ) (hH : H ≠ 0) :
    Real.exp (H * η) = H * (Real.exp (H * η) / H) := by
  field_simp

/-- Bremsparameter q = −a·ä/ȧ². -/
noncomputable def q (a : ℝ → ℝ) (t : ℝ) : ℝ :=
  -(a t * deriv (deriv a) t) / (deriv a t) ^ 2

/-- Linearer Verlauf a = k·t: q = 0 (weder gebremst noch beschleunigt). -/
theorem q_linear (k t : ℝ) : q (fun t => k * t) t = 0 := by
  have h1 : deriv (fun t : ℝ => k * t) = fun _ => k := by
    funext x; simpa using (hasDerivAt_id x).const_mul k |>.deriv
  simp [q, h1]

/-- Richtung: Bei a > 0 und ȧ ≠ 0 ist q < 0 genau dann, wenn ä > 0. -/
theorem beschleunigt_gdw_rate_waechst (A V B : ℝ) (hA : 0 < A) (hV : V ≠ 0) :
    -(A * B) / V ^ 2 < 0 ↔ 0 < B := by
  have hV2 : 0 < V ^ 2 := by positivity
  rw [div_neg_iff]
  constructor
  · rintro (⟨h1, h2⟩ | ⟨h1, _⟩)
    · nlinarith
    · nlinarith
  · intro hB
    right; exact ⟨by nlinarith, hV2⟩

/-- Rate gegen die Rotverschiebung: r(z) = E(z)/(1+z) mit E(0) = 1 hat
    r′(0) = E′(0) − 1. Mit E′(0) = 1 + q₀ ist das q₀: Bei Beschleunigung
    fällt r mit z, die Verlängerung je Wegstück ist heute am größten. -/
theorem rate_ableitung (E : ℝ → ℝ) (e1 : ℝ) (hE : HasDerivAt E e1 0) (h0 : E 0 = 1) :
    HasDerivAt (fun z => E z / (1 + z)) (e1 - 1) 0 := by
  have hg : HasDerivAt (fun z : ℝ => 1 + z) 1 0 := by
    simpa using (hasDerivAt_id (0:ℝ)).const_add 1
  have h := hE.div hg (by norm_num)
  convert h using 1
  simp [h0]

end FfgftMathlib.DunkleEnergie
