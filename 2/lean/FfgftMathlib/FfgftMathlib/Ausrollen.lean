/-
  Einrollen, Ausrollen und die Brücken danach: Dok. 408, 409, 410, 411, 412

  Bewiesen wird (reine Mathematik, ohne die physikalischen Setzungen):
  1. Dok. 408: Eine Mode mit Schließungsphase φ hat genau die Frequenzen ν = n + φ/2π. Faktor
     1 − 1/(75n) für Obertöne, Gegenlauf. Bei φ/2π = p/q schließt der Umlauf genau nach
     Vielfachen von q, bei irrationalem Wert nie. Das nächste Bild liegt nie weiter weg als
     π, der Antipode genau π.
  2. Aus A² + A + 1 = 0 folgen (1 − A)(2 + A) = 3 und A³ = 1; jede mit A verträgliche Phase
     hat die dritte Potenz 1.
  3. Verschiebung um einen Umlauf selbstadjungiert nur für sin φ = 0; Realteil von F̂ für reelle
     Felder; der Wechsel eingerollt/ausgerollt bei s* = R²/4π; ein Halbzyklus in jeder Epoche
     gäbe q₀ = 1/π; Friedmann-Integral aus dem Gaußschen Gesetz.
  4. Dok. 409: Gleichbehandlung von m und T̃ erzwingt ∇² ln m = 0; die Zahl c gibt β = 1 − c/2;
     Welle und Windung zusammen geben das Vorzeichen (−1)^⟨β,Aα⟩.
  5. Dok. 410: Dreiertakt −1/2, −1/2, 1 und die Schranke |σ_k| ≤ r_k für fallende Gewichte
     (schärfer als 2r_k/√3); Lösung für eine einzelne Masse bei beliebigem κ; nur s = 1, also
     κ = 2, gibt eine endliche Horizontfläche; das Eichfeld gleicht örtliche Drehungen aus.
  6. Dok. 411 und 412: tri-bimaximale Mischung aus drei Punkten und einer Spiegelung;
     sin²θ_W = 3/8 aus den Ladungsquadraten; Masse null bei der Phase 15°.

  Nicht Gegenstand des Beweises: die Zuordnung zu Teilchen, die Wahl des Trägers und die
  Vergleiche mit Messwerten.
-/
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NoncommRing
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.SpecialFunctions.Pow.Continuity
import Mathlib.Analysis.Calculus.MeanValue

open Real Filter Topology

namespace FfgftMathlib.Ausrollen

/-! ## 1. Frequenz, Schließungsphase und Rand der Karte (Dok. 408) -/

/-- f(t + 1) = e^{iφ}·f(t) gilt für f(t) = e^{2πiνt} genau dann, wenn ν = n + φ/2π ist. -/
theorem frequenz (ν φ : ℝ) :
    (∀ t : ℝ, Complex.exp (2 * π * Complex.I * ν * (t + 1)) =
      Complex.exp (φ * Complex.I) * Complex.exp (2 * π * Complex.I * ν * t)) ↔
      ∃ n : ℤ, ν = n + φ / (2 * π) := by
  have hπ : (π : ℂ) ≠ 0 := by exact_mod_cast pi_ne_zero
  constructor
  · intro h
    have h0 := h 0
    simp only [Complex.ofReal_zero, zero_add, mul_one, mul_zero, Complex.exp_zero] at h0
    rw [Complex.exp_eq_exp_iff_exists_int] at h0
    obtain ⟨n, hn⟩ := h0
    refine ⟨n, ?_⟩
    have h1 : Complex.I * (2 * π * ν) = Complex.I * (φ + n * (2 * π)) := by
      linear_combination hn
    have h2 := mul_left_cancel₀ Complex.I_ne_zero h1
    have h3 : 2 * π * ν = φ + n * (2 * π) := by exact_mod_cast h2
    have := pi_pos
    field_simp; linarith
  · rintro ⟨n, rfl⟩ t
    rw [← Complex.exp_add, Complex.exp_eq_exp_iff_exists_int]
    refine ⟨n, ?_⟩
    push_cast; field_simp; ring

/-- Grundmode 74/75; ein Oberton n trägt den Faktor 1 − 1/(75n), also 149/150 und 224/225. -/
theorem obertoene :
    (1 - 1 / 75 : ℝ) = 74 / 75 ∧ (∀ n : ℝ, n ≠ 0 → (n - 1 / 75) / n = 1 - 1 / (75 * n)) ∧
      (1 - 1 / (75 * 2) : ℝ) = 149 / 150 ∧ (1 - 1 / (75 * 3) : ℝ) = 224 / 225 := by
  refine ⟨by norm_num, fun n hn => ?_, by norm_num, by norm_num⟩
  field_simp; ring

/-- Ein Produkt aus k Grundmoden trägt die Phase k·φ. Sie ist erst für k = 76 wieder φ. -/
theorem produkte (k : ℕ) (hk : 1 < k) (h : (75 : ℤ) ∣ (k : ℤ) - 1) : 76 ≤ k := by omega

/-- Zwei Grundmoden geben 2 − 2/75, der Oberton 2 − 1/75. -/
theorem quanten_und_oberton : (2 * (74 / 75) : ℝ) = 2 - 2 / 75 ∧ (2 : ℝ) - 2 / 75 ≠ 2 - 1 / 75 := by
  norm_num

/-- Gegenrichtung: mit gleicher Phase 76/75, mit umgekehrter 74/75. -/
theorem gegenlauf : |(-1 : ℝ) - 1 / 75| = 76 / 75 ∧ |(-1 : ℝ) + 1 / 75| = 74 / 75 := by
  constructor <;> rw [abs_of_neg (by norm_num)] <;> norm_num

/-- Ist φ/2π = p/q gekürzt, schließt der Umlauf genau nach den Vielfachen von q. -/
theorem schliesst_nach_q (p : ℤ) (q n : ℕ) (hq : 0 < q) (h : IsCoprime (q : ℤ) p) :
    (∃ k : ℤ, (n : ℝ) * (p / q) = k) ↔ q ∣ n := by
  have hq' : (q : ℝ) ≠ 0 := by exact_mod_cast hq.ne'
  constructor
  · rintro ⟨k, hk⟩
    have h1 : (n : ℝ) * p = k * q := by field_simp at hk; linarith
    have h2 : (n : ℤ) * p = k * q := by exact_mod_cast h1
    have h3 : (q : ℤ) ∣ n := h.dvd_of_dvd_mul_right ⟨k, by rw [h2]; ring⟩
    exact_mod_cast h3
  · rintro ⟨m, rfl⟩
    refine ⟨m * p, ?_⟩
    push_cast; field_simp; ring

/-- Schließt er irgendwann, ist φ/2π rational; bei einem irrationalen Wert schließt er nie. -/
theorem schliesst_nur_rational (x : ℝ) (n : ℕ) (k : ℤ) (hn : 0 < n) (h : (n : ℝ) * x = k) :
    ∃ q : ℚ, x = q := by
  have hn' : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  refine ⟨k / n, ?_⟩
  push_cast; field_simp; linarith

/-- Zu jedem Winkel gibt es ein Bild im Abstand höchstens π. -/
theorem naechstes_bild (θ : ℝ) : ∃ n : ℤ, |θ - 2 * π * n| ≤ π := by
  have hπ := pi_pos
  refine ⟨round (θ / (2 * π)), ?_⟩
  have h1 := abs_sub_round (θ / (2 * π))
  have h2 : θ - 2 * π * (round (θ / (2 * π)) : ℤ) =
      2 * π * (θ / (2 * π) - (round (θ / (2 * π)) : ℤ)) := by field_simp
  rw [h2, abs_mul, abs_of_pos (by positivity : 0 < 2 * π)]
  nlinarith

/-- Am Antipoden θ = π ist kein Bild näher als π: Er ist der Rand der eindeutigen Karte. -/
theorem antipode (n : ℤ) : π ≤ |π - 2 * π * n| := by
  have hπ := pi_pos
  have h1 : π - 2 * π * n = π * ((1 - 2 * n : ℤ) : ℝ) := by push_cast; ring
  have h2 : (1 : ℝ) ≤ |((1 - 2 * n : ℤ) : ℝ)| := by
    rw [← Int.cast_abs]
    exact_mod_cast Int.one_le_abs (by omega)
  rw [h1, abs_mul, abs_of_pos hπ]; nlinarith

/-! ## 2. Die Dreiheit -/

/-- Aus A² + A + 1 = 0 folgen (1 − A)(2 + A) = 3 und A³ = 1, auch für Matrizen. -/
theorem dreiheit_drei {R : Type*} [Ring R] (A : R) (h : A ^ 2 + A + 1 = 0) :
    (1 - A) * (2 + A) = 3 ∧ A ^ 3 = 1 := by
  constructor
  · have h2 : (2 : R) = 1 + 1 := by norm_num
    have h3 : (3 : R) = 1 + 1 + 1 := by norm_num
    have h1 : (1 - A) * (2 + A) = 3 - (A ^ 2 + A + 1) := by rw [h3, h2]; noncomm_ring
    rw [h1, h, sub_zero]
  · have h1 : A ^ 3 - 1 = (A - 1) * (A ^ 2 + A + 1) := by noncomm_ring
    rw [h, mul_zero, sub_eq_zero] at h1; exact h1

/-- Eine Phase χ auf dem Gitter, die A nicht ändert, hat die dritte Potenz 1. -/
theorem phase_drittel {V : Type*} [AddCommGroup V] (A : V → V) (χ : V → ℂ) (h0 : χ 0 = 1)
    (hadd : ∀ v w, χ (v + w) = χ v * χ w) (hinv : ∀ v, χ (A v) = χ v)
    (hA : ∀ v, A (A v) + A v + v = 0) (v : V) : χ v ^ 3 = 1 := by
  calc χ v ^ 3 = χ (A (A v)) * χ (A v) * χ v := by rw [hinv, hinv]; ring
    _ = χ (A (A v) + A v + v) := by rw [hadd, hadd]
    _ = 1 := by rw [hA, h0]

/-! ## 3. Operatoren, Wechsel der Darstellung und Halbzyklus (Dok. 408) -/

/-- Die Verschiebung um einen Umlauf, e^{iφ}, ist nur für sin φ = 0 selbstadjungiert. -/
theorem verschiebung (φ : ℝ) :
    (starRingEnd ℂ) (Complex.exp (φ * Complex.I)) = Complex.exp (φ * Complex.I) ↔ sin φ = 0 := by
  rw [Complex.conj_eq_iff_im, Complex.exp_ofReal_mul_I_im]

/-- Auf dem Paar k, −k mit den Gewichten a = |f_k|² und b = |f_{−k}|²: Der Realteil wirkt auf
    die Summe, der Imaginärteil nur auf den Unterschied; für reelle Felder ist a = b. -/
theorem realteil (σ : ℂ) (a b : ℝ) :
    σ * a + (starRingEnd ℂ) σ * b = (σ.re * (a + b) : ℝ) + (σ.im * (a - b) : ℝ) * Complex.I ∧
      σ * a + (starRingEnd ℂ) σ * a = (2 * σ.re * a : ℝ) := by
  constructor <;> apply Complex.ext <;> simp <;> ring

/-- Bei s* = R²/4π haben beide Seiten der Übersetzungsformel dieselben Glieder: Exponent πn²
    und Vorfaktor 1. -/
theorem wechsel (R n : ℝ) (hR : 0 < R) :
    R ^ 2 / (4 * π) * (2 * π * n / R) ^ 2 = π * n ^ 2 ∧
      R ^ 2 * n ^ 2 / (4 * (R ^ 2 / (4 * π))) = π * n ^ 2 ∧
      R / √(4 * π * (R ^ 2 / (4 * π))) = 1 := by
  have hπ := pi_pos
  refine ⟨by field_simp; ring, by field_simp; ring, ?_⟩
  have : 4 * π * (R ^ 2 / (4 * π)) = R ^ 2 := by field_simp
  rw [this, Real.sqrt_sq hR.le, div_self hR.ne']

/-- Soll η·a'/a = p in jeder Epoche gelten, also a' = pa/η und a'' = p(p − 1)a/η², so ist der
    Bremsparameter q = 1 − a·a''/a'² = 1/p, für p = π also 1/π > 0. -/
theorem halbzyklus_immer (a η p : ℝ) (ha : a ≠ 0) (hη : η ≠ 0) (hp : p ≠ 0) :
    1 - a * (p * (p - 1) * a / η ^ 2) / (p * a / η) ^ 2 = 1 / p := by
  field_simp; ring

/-- Aus ä = −(4πG/3)·M/a² (M = ρa³ fest) folgt, dass ½ȧ² − (4πG/3)M/a konstant ist. Die
    Bewegungsgleichung wird nur auf einem Zeitabschnitt [α, β] verlangt. Für alle Zeiten zugleich
    wäre sie bei Anziehung (k > 0) nie erfüllt, denn eine überall positive Lösung gibt es dann
    nicht; auf einem Abschnitt mit α > 0 erfüllt sie zum Beispiel a = t^(2/3) mit k = 2/9. -/
theorem friedmann_integral (a v : ℝ → ℝ) (k α β : ℝ) (hpos : ∀ t ∈ Set.Icc α β, 0 < a t)
    (h1 : ∀ t ∈ Set.Icc α β, HasDerivAt a (v t) t)
    (h2 : ∀ t ∈ Set.Icc α β, HasDerivAt v (-k / a t ^ 2) t) :
    ∀ t ∈ Set.Icc α β, v t ^ 2 / 2 - k / a t = v α ^ 2 / 2 - k / a α := by
  have hd : ∀ t ∈ Set.Icc α β, HasDerivAt (fun t => v t ^ 2 / 2 - k * (a t)⁻¹) 0 t := by
    intro t ht
    have h3 := (((h2 t ht).pow 2).div_const 2).sub (((h1 t ht).inv (hpos t ht).ne').const_mul k)
    convert h3 using 1
    norm_num; ring
  intro t ht
  have h4 := constant_of_has_deriv_right_zero
    (fun s hs => (hd s hs).continuousAt.continuousWithinAt)
    (fun s hs => (hd s (Set.Ico_subset_Icc_self hs)).hasDerivWithinAt) t ht
  simpa [div_eq_mul_inv] using h4

/-! ## 4. Dok. 409: die Feldgleichung und β -/

/-- L steht für ∇² ln m, g für |∇ ln m|. Gilt L + c·g² = 0 für m und für T̃ = 1/m (beide
    Vorzeichen kehren sich um), so ist c = 0 und L = 0. -/
theorem dualitaet (L g c : ℝ) (h1 : L + c * g ^ 2 = 0) (h2 : -L + c * (-g) ^ 2 = 0)
    (hg : g ≠ 0) : c = 0 ∧ L = 0 := by
  have h3 : c * g ^ 2 = 0 := by nlinarith
  have h4 : c = 0 := (mul_eq_zero.mp h3).resolve_right (pow_ne_zero 2 hg)
  exact ⟨h4, by rw [h4] at h1; linarith⟩

/-- Außenlösung für c ≠ 0 in x = 1/r: U = ln(1 − ckx)/c erfüllt U'' + cU'² = 0. -/
theorem aussenloesung (c k x : ℝ) (hc : c ≠ 0) (hx : 0 < 1 - c * k * x) :
    HasDerivAt (fun x => log (1 - c * k * x) / c) (-k / (1 - c * k * x)) x ∧
      HasDerivAt (fun x => -k / (1 - c * k * x)) (-c * k ^ 2 / (1 - c * k * x) ^ 2) x ∧
      -c * k ^ 2 / (1 - c * k * x) ^ 2 + c * (-k / (1 - c * k * x)) ^ 2 = 0 := by
  have h0 := hx.ne'
  have h1 : HasDerivAt (fun x : ℝ => 1 - c * k * x) (-(c * k)) x := by
    simpa using ((hasDerivAt_id x).const_mul (c * k)).const_sub 1
  refine ⟨?_, ?_, ?_⟩
  · convert (h1.log h0).div_const c using 1
    field_simp; ring
  · convert (h1.inv h0).const_mul (-k) using 1
    field_simp; ring
  · field_simp

/-- Zweite Ableitung von e^{2U} bei x = 0 ist 4βk² mit β = 1 − c/2: c = 0 gibt β = 1, die
    lineare Form c = 1 gibt β = 1/2. -/
theorem beta_aus_c (c k : ℝ) (U U' : ℝ → ℝ) (h0 : U 0 = 0) (h0' : U' 0 = -k)
    (h1 : ∀ x, HasDerivAt U (U' x) x) (h2 : HasDerivAt U' (-c * k ^ 2) 0) :
    (∀ x, HasDerivAt (fun x => exp (2 * U x)) (2 * U' x * exp (2 * U x)) x) ∧
      HasDerivAt (fun x => 2 * U' x * exp (2 * U x)) (4 * (1 - c / 2) * k ^ 2) 0 := by
  have h3 : ∀ x, HasDerivAt (fun x => exp (2 * U x)) (2 * U' x * exp (2 * U x)) x := fun x => by
    convert ((h1 x).const_mul 2).exp using 1; ring
  refine ⟨h3, ?_⟩
  convert (h2.const_mul 2).mul (h3 0) using 1
  rw [h0, h0']; simp; ring

/-- Welle und Windung zusammen: V_α ψ(x) = e^{i⟨α,x⟩}·ψ(x + πAα) erfüllt
    V_α V_β = e^{iπ⟨β,Aα⟩}·V_{α+β}; für ganzes ⟨β,Aα⟩ = n ist der Faktor (−1)ⁿ. -/
theorem welle_und_windung {E : Type*} [AddCommGroup E] [Module ℝ E] (p : E →ₗ[ℝ] E →ₗ[ℝ] ℝ)
    (A : E →ₗ[ℝ] E) (ψ : E → ℂ) (a b x : E) (n : ℤ) (hn : p b (A a) = n) :
    Complex.exp (p a x * Complex.I) *
        (Complex.exp (p b (x + π • A a) * Complex.I) * ψ (x + π • A a + π • A b)) =
      (-1) ^ n * (Complex.exp (p (a + b) x * Complex.I) * ψ (x + π • A (a + b))) := by
  have h1 : Complex.exp ((n : ℂ) * (π * Complex.I)) = (-1) ^ n := by
    rw [Complex.exp_int_mul, Complex.exp_pi_mul_I]
  have h2 : x + π • A a + π • A b = x + π • A (a + b) := by
    rw [map_add, smul_add, add_assoc]
  have h3 : Complex.exp (p a x * Complex.I) * Complex.exp (p b (x + π • A a) * Complex.I) =
      Complex.exp ((n : ℂ) * (π * Complex.I)) * Complex.exp (p (a + b) x * Complex.I) := by
    rw [← Complex.exp_add, ← Complex.exp_add]
    congr 1
    rw [map_add, map_smul, hn, map_add, LinearMap.add_apply, smul_eq_mul]
    push_cast; ring
  rw [h2, ← mul_assoc, h3, h1, mul_assoc]

/-- Y = 2T₃R + (B − L) gibt für eine Generation genau die Hyperladungen aus Dok. 400:
    q, u, d, ℓ, e, ν. -/
theorem hyperladungen :
    (2 * 0 + 1 / 3 : ℚ) = 1 / 3 ∧ (2 * (1 / 2) + 1 / 3 : ℚ) = 4 / 3 ∧
      (2 * (-1 / 2) + 1 / 3 : ℚ) = -2 / 3 ∧ (2 * 0 - 1 : ℚ) = -1 ∧
      (2 * (-1 / 2) - 1 : ℚ) = -2 ∧ (2 * (1 / 2) - 1 : ℚ) = 0 := by norm_num

/-! ## 5. Dok. 410 -/

/-- Kosinus der Drittelphasen: 1 für Vielfache von 3, sonst −1/2. -/
theorem dreiertakt : cos (2 * π / 3) = -1 / 2 ∧ cos (4 * π / 3) = -1 / 2 ∧ cos (2 * π) = 1 := by
  refine ⟨?_, ?_, cos_two_pi⟩
  · rw [show 2 * π / 3 = π - π / 3 by ring, cos_pi_sub, cos_pi_div_three]; norm_num
  · rw [show 4 * π / 3 = π / 3 + π by ring, cos_add_pi, cos_pi_div_three]; norm_num

/-- Teilsummen der Potenzen einer dritten Einheitswurzel ω ≠ 1 haben höchstens den Betrag 1. -/
theorem teilsummen (ω : ℂ) (h : ω ^ 2 + ω + 1 = 0) (N : ℕ) :
    ‖∑ j ∈ Finset.range N, ω ^ j‖ ≤ 1 := by
  have h3 : ω ^ 3 = 1 := by linear_combination (ω - 1) * h
  have hn : ‖ω‖ = 1 := by
    have : ‖ω‖ ^ 3 = 1 := by rw [← norm_pow, h3, norm_one]
    exact (pow_eq_one_iff_of_nonneg (norm_nonneg _) (by norm_num)).mp this
  have key : ∀ N : ℕ, (∑ j ∈ Finset.range N, ω ^ j = 0 ∧ ω ^ N = 1) ∨
      (∑ j ∈ Finset.range N, ω ^ j = 1 ∧ ω ^ N = ω) ∨
      (∑ j ∈ Finset.range N, ω ^ j = -ω ^ 2 ∧ ω ^ N = ω ^ 2) := by
    intro N
    induction N with
    | zero => left; simp
    | succ N ih =>
      rcases ih with ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩
      · right; left; rw [Finset.sum_range_succ, h1, h2, pow_succ ω N, h2]; simp
      · right; right; rw [Finset.sum_range_succ, h1, h2, pow_succ ω N, h2]
        exact ⟨by linear_combination h, by ring⟩
      · left; rw [Finset.sum_range_succ, h1, h2, pow_succ ω N, h2]
        exact ⟨by ring, by linear_combination h3⟩
  rcases key N with ⟨h1, _⟩ | ⟨h1, _⟩ | ⟨h1, _⟩ <;> rw [h1]
  · simp
  · simp
  · rw [norm_neg, norm_pow, hn, one_pow]

/-- Fallende Gewichte r ≥ 0 und beschränkte Teilsummen: Die gewichtete Summe bleibt unter r₀. -/
theorem abel_schranke (z : ℕ → ℂ) (r : ℕ → ℝ) (hr : ∀ n, r (n + 1) ≤ r n) (h0 : ∀ n, 0 ≤ r n)
    (hS : ∀ N, ‖∑ j ∈ Finset.range N, z j‖ ≤ 1) (N : ℕ) :
    ‖∑ j ∈ Finset.range N, (r j : ℂ) * z j‖ ≤ r 0 := by
  have key : ∀ N : ℕ, ‖(∑ j ∈ Finset.range N, (r j : ℂ) * z j) -
      (r N : ℂ) * ∑ j ∈ Finset.range N, z j‖ ≤ r 0 - r N := by
    intro N
    induction N with
    | zero => simp
    | succ N ih =>
      have h1 : (∑ j ∈ Finset.range (N + 1), (r j : ℂ) * z j) -
          (r (N + 1) : ℂ) * ∑ j ∈ Finset.range (N + 1), z j =
          ((∑ j ∈ Finset.range N, (r j : ℂ) * z j) - (r N : ℂ) * ∑ j ∈ Finset.range N, z j) +
            ((r N - r (N + 1) : ℝ) : ℂ) * ∑ j ∈ Finset.range (N + 1), z j := by
        rw [Finset.sum_range_succ, Finset.sum_range_succ]; push_cast; ring
      rw [h1]
      have h2 : ‖((r N - r (N + 1) : ℝ) : ℂ) * ∑ j ∈ Finset.range (N + 1), z j‖ ≤
          r N - r (N + 1) := by
        have h3 : 0 ≤ r N - r (N + 1) := by linarith [hr N]
        rw [norm_mul, Complex.norm_real, Real.norm_of_nonneg h3]
        exact mul_le_of_le_one_right h3 (hS _)
      calc _ ≤ _ + _ := norm_add_le _ _
        _ ≤ (r 0 - r N) + (r N - r (N + 1)) := add_le_add ih h2
        _ = r 0 - r (N + 1) := by ring
  have h4 : ‖(r N : ℂ) * ∑ j ∈ Finset.range N, z j‖ ≤ r N := by
    rw [norm_mul, Complex.norm_real, Real.norm_of_nonneg (h0 N)]
    exact mul_le_of_le_one_right (h0 N) (hS N)
  calc ‖∑ j ∈ Finset.range N, (r j : ℂ) * z j‖
      = ‖((∑ j ∈ Finset.range N, (r j : ℂ) * z j) - (r N : ℂ) * ∑ j ∈ Finset.range N, z j) +
          (r N : ℂ) * ∑ j ∈ Finset.range N, z j‖ := by rw [sub_add_cancel]
    _ ≤ (r 0 - r N) + r N := (norm_add_le _ _).trans (add_le_add (key N) h4)
    _ = r 0 := by ring

/-- Geladener Sektor (Dok. 410): |σ_k| ≤ r_k, gleich wie viele Stufen folgen. -/
theorem sektor_schranke (ω : ℂ) (h : ω ^ 2 + ω + 1 = 0) (r : ℕ → ℝ)
    (hr : ∀ n, r (n + 1) ≤ r n) (h0 : ∀ n, 0 ≤ r n) (N : ℕ) :
    ‖∑ j ∈ Finset.range N, (r j : ℂ) * ω ^ j‖ ≤ r 0 :=
  abel_schranke (fun j => ω ^ j) r hr h0 (teilsummen ω h) N

/-- Die neue Schranke ist schärfer: r ≤ 2r/√3. -/
theorem schaerfer (r : ℝ) (hr : 0 ≤ r) : r ≤ 2 / √3 * r := by
  have h1 : √3 ≤ 2 := Real.sqrt_le_iff.mpr ⟨by norm_num, by norm_num⟩
  have h2 : 1 ≤ 2 / √3 := by rw [le_div_iff₀ (Real.sqrt_pos.mpr (by norm_num))]; linarith
  nlinarith

/-- Einzelne Masse bei beliebigem κ (Dok. 410): h = dr² + ρ²dΩ² mit ρ² = r² − 2ar und
    U = (s/2)·ln(1 − 2a/r). Die Ableitungen von ρ und U; ρ²U' = sa ist fest, also ∇²U = 0. -/
theorem einzelmasse_ableitungen (a r s : ℝ) (hr : 0 < r) (h : 0 < r ^ 2 - 2 * a * r) :
    HasDerivAt (fun r => √(r ^ 2 - 2 * a * r)) ((r - a) / √(r ^ 2 - 2 * a * r)) r ∧
      HasDerivAt (fun r => (r - a) / √(r ^ 2 - 2 * a * r))
        (-a ^ 2 / √(r ^ 2 - 2 * a * r) ^ 3) r ∧
      HasDerivAt (fun r => s / 2 * log (1 - 2 * a / r)) (s * a / (r ^ 2 - 2 * a * r)) r := by
  have hs : 0 < √(r ^ 2 - 2 * a * r) := Real.sqrt_pos.mpr h
  have hq : √(r ^ 2 - 2 * a * r) ^ 2 = r ^ 2 - 2 * a * r := Real.sq_sqrt h.le
  have h1 : HasDerivAt (fun r : ℝ => r ^ 2 - 2 * a * r) (2 * r - 2 * a) r := by
    have := (hasDerivAt_pow 2 r).sub ((hasDerivAt_id r).const_mul (2 * a))
    convert this using 1; norm_num
  have h2 : HasDerivAt (fun r => √(r ^ 2 - 2 * a * r)) ((r - a) / √(r ^ 2 - 2 * a * r)) r := by
    convert h1.sqrt h.ne' using 1
    rw [show 2 * r - 2 * a = 2 * (r - a) by ring, mul_div_mul_left _ _ two_ne_zero]
  refine ⟨h2, ?_, ?_⟩
  · have h3 := ((hasDerivAt_id r).sub_const a).div h2 hs.ne'
    convert h3 using 1
    have h4 : 1 * √(r ^ 2 - 2 * a * r) - (id r - a) * ((r - a) / √(r ^ 2 - 2 * a * r)) =
        (√(r ^ 2 - 2 * a * r) ^ 2 - (r - a) ^ 2) / √(r ^ 2 - 2 * a * r) := by
      simp only [id]; field_simp; ring
    have h5 : √(r ^ 2 - 2 * a * r) ^ 2 - (r - a) ^ 2 = -a ^ 2 := by rw [hq]; ring
    rw [h4, h5, div_div, ← pow_succ']
  · have h5 : 1 - 2 * a / r = (r ^ 2 - 2 * a * r) / r ^ 2 := by field_simp; ring
    have h6 : 0 < 1 - 2 * a / r := by rw [h5]; positivity
    have h7 : HasDerivAt (fun r : ℝ => 1 - 2 * a / r) (2 * a / r ^ 2) r := by
      have := ((hasDerivAt_inv hr.ne').const_mul (2 * a)).const_sub 1
      convert this using 1; field_simp
    convert (h7.log h6.ne').const_mul (s / 2) using 1
    rw [h5]; field_simp; ring

/-- Mit ρ' = (r − a)/ρ, ρ'' = −a²/ρ³ und U' = sa/ρ²: Der Winkelteil 1 − ρ'² − ρρ'' verschwindet,
    und R_rr = −2ρ''/ρ ist genau dann κU'², wenn κs² = 2 ist. -/
theorem einzelmasse (a r s κ ρ : ℝ) (ha : a ≠ 0) (hρ : 0 < ρ) (h : ρ ^ 2 = r ^ 2 - 2 * a * r) :
    1 - ((r - a) / ρ) ^ 2 - ρ * (-a ^ 2 / ρ ^ 3) = 0 ∧
      (-2 * (-a ^ 2 / ρ ^ 3) / ρ = κ * (s * a / ρ ^ 2) ^ 2 ↔ κ * s ^ 2 = 2) := by
  have h0 := hρ.ne'
  constructor
  · have h1 : 1 - ((r - a) / ρ) ^ 2 - ρ * (-a ^ 2 / ρ ^ 3) =
        (ρ ^ 2 - (r - a) ^ 2 + a ^ 2) / ρ ^ 2 := by field_simp; ring
    rw [h1, h, show r ^ 2 - 2 * a * r - (r - a) ^ 2 + a ^ 2 = 0 by ring, zero_div]
  · have h1 : -2 * (-a ^ 2 / ρ ^ 3) / ρ = 2 * (a ^ 2 / ρ ^ 4) := by field_simp; ring
    have h2 : κ * (s * a / ρ ^ 2) ^ 2 = κ * s ^ 2 * (a ^ 2 / ρ ^ 4) := by field_simp; ring
    have h3 : a ^ 2 / ρ ^ 4 ≠ 0 := by positivity
    rw [h1, h2]
    exact ⟨fun h4 => (mul_right_cancel₀ h3 h4).symm, fun h4 => by rw [h4]⟩

/-- Horizontfläche ∝ u^{1−s} mit u = 1 − 2a/r → 0: null für s < 1, unendlich für s > 1. Nur
    s = 1, also κ = 2/s² = 2, gibt eine endliche Fläche. -/
theorem horizontflaeche (s : ℝ) :
    (s < 1 → Tendsto (fun u : ℝ => u ^ (1 - s)) (𝓝[>] 0) (𝓝 0)) ∧
      (1 < s → Tendsto (fun u : ℝ => u ^ (1 - s)) (𝓝[>] 0) atTop) ∧
      (s = 1 → ∀ u : ℝ, u ^ (1 - s) = 1) := by
  have key : ∀ p : ℝ, 0 < p → Tendsto (fun u : ℝ => u ^ p) (𝓝[>] 0) (𝓝 0) := fun p hp => by
    have h1 := (Real.continuousAt_rpow_const 0 p (Or.inr hp.le)).tendsto
    rw [Real.zero_rpow hp.ne'] at h1
    exact h1.mono_left nhdsWithin_le_nhds
  refine ⟨fun h => key _ (by linarith), fun h => ?_, fun h u => by rw [h]; simp⟩
  have h1 := key (s - 1) (by linarith)
  have h2 : Tendsto (fun u : ℝ => u ^ (s - 1)) (𝓝[>] 0) (𝓝[>] 0) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨h1, ?_⟩
    filter_upwards [self_mem_nhdsWithin] with u hu
    exact Real.rpow_pos_of_pos hu _
  refine (h2.inv_tendsto_nhdsGT_zero).congr' ?_
  filter_upwards [self_mem_nhdsWithin] with u hu
  rw [Pi.inv_apply, ← Real.rpow_neg (le_of_lt hu), neg_sub]

/-- Das Feld a gleicht eine örtliche Drehung g aus: Mit a' = g⁻¹ag − g⁻¹∂g geht D(Ψg) in (DΨ)g
    über. dΨ und dg stehen für die Ableitungen, h für g⁻¹. -/
theorem eichfeld {R : Type*} [Ring R] (Ψ dΨ g h dg a : R) (hg : g * h = 1) :
    (dΨ * g + Ψ * dg) + Ψ * g * (h * a * g - h * dg) = (dΨ + Ψ * a) * g := by
  have h1 : Ψ * g * (h * a * g - h * dg) = Ψ * (g * h) * a * g - Ψ * (g * h) * dg := by
    noncomm_ring
  rw [h1, hg]; noncomm_ring

/-- 8π = 2⁴·(π/2): Das π gehört zum Halbzyklus, offen bleibt die 2. -/
theorem vorfaktor : 8 * π = 2 ^ 4 * (π / 2) := by ring

/-- Der übliche kosmologische Term e^{−2U} ist unter U → −U nur bei U = 0 gleich. -/
theorem lambda_nicht_dual (U : ℝ) : exp (-2 * U) = exp (2 * U) ↔ U = 0 := by
  rw [exp_eq_exp]; constructor <;> intro h <;> linarith

/-! ## 6. Dok. 411 und 412 -/

/-- Quadrate der Ladungen einer Generation: Farbe 2, schwach 2, Hyperladung (Y/2)² 10/3;
    daraus sin²θ_W = 2/(2 + 10/3) = 3/8. -/
theorem kopplungen :
    (1 / 2 * (2 + 1 + 1) : ℚ) = 2 ∧ (1 / 2 * (3 + 1) : ℚ) = 2 ∧
      (6 * (1 / 6) ^ 2 + 3 * (2 / 3) ^ 2 + 3 * (1 / 3) ^ 2 + 2 * (1 / 2) ^ 2 + 1 : ℚ) = 10 / 3 ∧
      (2 / (2 + 10 / 3) : ℚ) = 3 / 8 := by norm_num

/-- Drei Punkte 0, p, −p. Geladene Leptonen sind Wellen (1, ω^k, ω^{−k})/√3, Neutrinos die
    Zustände ν₁ = (0,1,1)/√2, ν₂ = (1,0,0), ν₃ = (0,1,−1)/√2. Für c + is = ω^k mit c² + s² = 1
    sind die Überlappungen |⟨ν₂|k⟩|² = 1/3, |⟨ν₃|k⟩|² = 2s²/3 und |⟨ν₁|k⟩|² = 2c²/3. -/
theorem ueberlappung (c s : ℝ) :
    Complex.normSq ((1 : ℂ) / √3) = 1 / 3 ∧
      Complex.normSq (((⟨c, s⟩ : ℂ) - ⟨c, -s⟩) / (√3 * √2)) = 2 * s ^ 2 / 3 ∧
      Complex.normSq (((⟨c, s⟩ : ℂ) + ⟨c, -s⟩) / (√3 * √2)) = 2 * c ^ 2 / 3 := by
  have h3 : √3 * √3 = 3 := Real.mul_self_sqrt (by norm_num)
  have h2 : √2 * √2 = 2 := Real.mul_self_sqrt (by norm_num)
  have h6 : √3 * √2 * (√3 * √2) = 6 := by
    calc √3 * √2 * (√3 * √2) = (√3 * √3) * (√2 * √2) := by ring
      _ = 6 := by rw [h3, h2]; norm_num
  refine ⟨?_, ?_, ?_⟩
  · rw [Complex.normSq_div, Complex.normSq_one, Complex.normSq_ofReal, h3]
  · rw [Complex.normSq_div, ← Complex.ofReal_mul, Complex.normSq_ofReal, h6,
      Complex.normSq_apply]
    simp; ring
  · rw [Complex.normSq_div, ← Complex.ofReal_mul, Complex.normSq_ofReal, h6,
      Complex.normSq_apply]
    simp; ring

/-- Daraus die Winkel: k = 0 (c = 1, s = 0) gibt θ₁₃ = 0 und sin²θ₁₂ = 1/3, k = ±1
    (s² = 3/4) gibt sin²θ₂₃ = 1/2. -/
theorem tri_bimaximal (s : ℝ) (hs : s ^ 2 = 3 / 4) :
    (2 * (0 : ℝ) ^ 2 / 3 = 0) ∧ ((1 / 3) / (1 - 2 * (0 : ℝ) ^ 2 / 3) = 1 / 3) ∧
      (2 * s ^ 2 / 3) / (1 - 2 * (0 : ℝ) ^ 2 / 3) = 1 / 2 := by
  refine ⟨by norm_num, by norm_num, ?_⟩
  rw [hs]; norm_num

/-- Koide-Form mit d = √2·c: Bei der Phase 15° hat eine Generation genau die Masse null. -/
theorem masse_null_bei_15 : 1 + √2 * cos (π / 12 + 2 * π / 3) = 0 := by
  have h2 : √2 * √2 = 2 := Real.mul_self_sqrt (by norm_num)
  rw [show π / 12 + 2 * π / 3 = π - π / 4 by ring, cos_pi_sub, cos_pi_div_four]
  linear_combination (-1 / 2) * h2

end FfgftMathlib.Ausrollen
