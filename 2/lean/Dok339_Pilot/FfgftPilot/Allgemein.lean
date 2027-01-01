/-
  Allgemeine Fassungen zu Dok. 147, 190, 372 und 401

  Bewiesen wird für jeden geordneten Ring, also auch für die reellen Zahlen:
  1. Dok. 372: (Σx)² ≤ n·Σx² für jede Zahl n, mit Gleichheit genau dann, wenn alle x gleich sind.
     Der Grund ist n·Σx² − (Σx)² = Σ_{i<j}(xᵢ − xⱼ)². In ZirkulantKoide.lean steht der
     Gleichheitsfall nur für n = 3.
  2. Dok. 147 und 401: Die Dämpfung v ↦ d·v vertauscht mit jeder linearen Abbildung, und ihre
     Choi-Matrix ist für jedes d zwischen 0 und 1 nicht negativ. Der Kanal ist also vollständig
     positiv. In Quantenrechner.lean steht das nur für d = 99/100.

  Nicht Gegenstand des Beweises: dass die x Massen sind, welchen Wert d hat und warum gedämpft wird.
-/
import FfgftPilot.Ordnung

namespace FfgftPilot.Allgemein
open Lean.Grind FfgftPilot.Ordnung
set_option grind.warning false
variable {K : Type} [CommRing K] [Geordnet K]

/-! ## Dok. 372: Cauchy–Schwarz mit Gleichheitsfall -/

/-- Die Summe f 0 + … + f (n − 1). -/
def sum : Nat → (Nat → K) → K
  | 0, _ => 0
  | n + 1, f => sum n f + f n

/-- Eine Summe nicht negativer Zahlen ist nicht negativ. -/
theorem sum_nonneg (n : Nat) (f : Nat → K) (h : ∀ i, i < n → 0 ≤ f i) : 0 ≤ sum n f := by
  induction n with
  | zero => exact le_refl 0
  | succ n ih => exact add_nonneg (ih fun i hi => h i (by omega)) (h n (by omega))

/-- Sind a und b nicht negativ und ist a + b = 0, so sind beide null. -/
theorem null_aus_summe {a b : K} (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a + b = 0) : a = 0 ∧ b = 0 := by
  have hb0 : b = 0 := by
    rcases (Geordnet.kleiner_gleich 0 b).1 hb with h1 | h1
    · exfalso
      have h2 := Geordnet.plus 0 b a h1
      have h3 : (0 : K) + a = a := by clear h2; grind +ring
      have h4 : b + a = 0 := by rw [← h]; clear h2; grind +ring
      rw [h3, h4] at h2
      exact not_lt_of_le ha h2
    · exact h1.symm
  refine ⟨?_, hb0⟩
  rw [hb0] at h; clear ha hb; grind +ring

/-- Ist eine Summe nicht negativer Zahlen null, so ist jedes Glied null. -/
theorem sum_null (n : Nat) (f : Nat → K) (h : ∀ i, i < n → 0 ≤ f i) (h0 : sum n f = 0) :
    ∀ i, i < n → f i = 0 := by
  induction n with
  | zero => intro i hi; omega
  | succ n ih =>
    obtain ⟨h1, h2⟩ := null_aus_summe (sum_nonneg n f fun i hi => h i (by omega)) (h n (by omega)) h0
    intro i hi
    rcases Nat.lt_succ_iff_lt_or_eq.1 hi with h3 | h3
    · exact ih (fun i hi => h i (by omega)) h1 i h3
    · rw [h3]; exact h2

/-- Nur die Null hat das Quadrat null. -/
theorem quadrat_null {a : K} (h : a * a = 0) : a = 0 := by
  rcases Geordnet.vergleich a 0 with h1 | h1 | h1
  · exfalso
    have h2 : 0 < 0 - a := sub_pos.2 h1
    have h3 := Geordnet.mal _ _ h2 h2
    have h4 : (0 - a) * (0 - a) = 0 := by rw [← h]; clear h1 h2 h3; grind +ring
    rw [h4] at h3; exact Geordnet.nicht_selbst 0 h3
  · exact h1
  · exfalso
    have h3 := Geordnet.mal _ _ h1 h1
    rw [h] at h3; exact Geordnet.nicht_selbst 0 h3

/-- Die Zahl n als Summe von n Einsen. -/
def anzahl (n : Nat) : K := sum n (fun _ => 1)

/-- n·Σx² − (Σx)², Schritt für Schritt: Mit einem Glied mehr kommt Σ(xᵢ − x_n)² dazu. -/
def streuung (x : Nat → K) : Nat → K
  | 0 => 0
  | n + 1 => streuung x n + sum n (fun i => (x i - x n) * (x i - x n))

omit [Geordnet K] in
/-- Σ(xᵢ − z)² ausmultipliziert. -/
theorem sum_abstand (x : Nat → K) (z : K) (n : Nat) :
    sum n (fun i => (x i - z) * (x i - z)) =
      sum n (fun i => x i * x i) - 2 * z * sum n x + anzahl n * (z * z) := by
  induction n with
  | zero => simp only [sum, anzahl]; grind +ring
  | succ n ih =>
    simp only [anzahl] at ih
    simp only [sum, anzahl, ih]; grind +ring

omit [Geordnet K] in
/-- Lagrange: n·Σx² = (Σx)² + Σ_{i<j}(xᵢ − xⱼ)². -/
theorem lagrange (x : Nat → K) (n : Nat) :
    anzahl n * sum n (fun i => x i * x i) = sum n x * sum n x + streuung x n := by
  induction n with
  | zero => simp only [sum, streuung, anzahl]; grind +ring
  | succ n ih =>
    simp only [streuung, sum_abstand]
    simp only [anzahl] at ih ⊢
    simp only [sum]
    generalize sum n (fun i => x i * x i) = q at *
    generalize sum n x = s at *
    generalize streuung x n = d at *
    generalize sum n (fun _ => (1 : K)) = m at *
    grind +ring

/-- Die Streuung ist nicht negativ. -/
theorem streuung_nonneg (x : Nat → K) (n : Nat) : 0 ≤ streuung x n := by
  induction n with
  | zero => exact le_refl 0
  | succ n ih => exact add_nonneg ih (sum_nonneg n _ fun i _ => quadrat _)

/-- Cauchy–Schwarz mit Gleichheitsfall für jedes n: (Σx)² ≤ n·Σx², und Gleichheit gilt genau dann,
    wenn alle x gleich sind. Mit Q = Σx²/(Σx)² heißt das Q·n ≥ 1, mit Gleichheit genau bei gleichen
    Massen. -/
theorem Gleichheit_gdw_gleich (x : Nat → K) (n : Nat) :
    sum n x * sum n x ≤ anzahl n * sum n (fun i => x i * x i) ∧
    (anzahl n * sum n (fun i => x i * x i) = sum n x * sum n x ↔
      ∀ i j, i < n → j < n → x i = x j) := by
  have hl := lagrange x n
  have h0 := streuung_nonneg x n
  refine ⟨?_, ?_, ?_⟩
  · rw [hl]; apply sub_nonneg.1
    have : sum n x * sum n x + streuung x n - sum n x * sum n x = streuung x n := by
      clear hl h0; grind +ring
    rw [this]; exact h0
  · intro h
    have hs : streuung x n = 0 := by rw [hl] at h; clear hl h0; grind +ring
    clear hl h0 h
    induction n with
    | zero => intro i j hi; omega
    | succ n ih =>
      obtain ⟨h1, h2⟩ := null_aus_summe (streuung_nonneg x n) (sum_nonneg n _ fun i _ => quadrat _) hs
      have h3 : ∀ i, i < n → x i = x n := fun i hi => by
        have h4 := quadrat_null (sum_null n _ (fun i _ => quadrat _) h2 i hi)
        clear h1 h2 hs; grind +ring
      have h5 : ∀ i, i < n + 1 → x i = x n := fun i hi => by
        rcases Nat.lt_succ_iff_lt_or_eq.1 hi with h6 | h6
        · exact h3 i h6
        · rw [h6]
      intro i j hi hj; rw [h5 i hi, h5 j hj]
  · intro h
    have hs : streuung x n = 0 := by
      clear hl h0
      induction n with
      | zero => rfl
      | succ n ih =>
        have h1 := ih (fun i j hi hj => h i j (by omega) (by omega))
        have h2 : ∀ m, m ≤ n → sum m (fun i => (x i - x n) * (x i - x n)) = 0 := by
          intro m hm
          induction m with
          | zero => rfl
          | succ m im =>
            simp only [sum]
            rw [im (by omega), h m n (by omega) (by omega)]; clear im; grind +ring
        simp only [streuung]
        rw [h1, h2 n (Nat.le_refl _)]; grind +ring
    rw [hl, hs]; clear hl h0 hs; grind +ring

/-! ## Dok. 147 und 401: die Dämpfung für jedes d -/

omit [Geordnet K] in
/-- Die Dämpfung v ↦ d·v vertauscht mit jeder linearen Abbildung, also mit jeder Drehung. -/
theorem Daempfung_allgemein (d : K) (n : Nat) (A : Nat → Nat → K) (v : Nat → K) (i : Nat) :
    sum n (fun j => A i j * (d * v j)) = d * sum n (fun j => A i j * v j) := by
  induction n with
  | zero => simp only [sum]; grind +ring
  | succ n ih => simp only [sum, ih]; grind +ring

/-- Choi-Matrix (mal 2) der Dämpfung für jedes d:
    (1+d, 0, 0, 2d), (0, 1−d, 0, 0), (0, 0, 1−d, 0), (2d, 0, 0, 1+d). Ihre quadratische Form auf
    komplexen Vektoren (a + ia', b + ib', c + ic', e + ie') ist für 0 ≤ d ≤ 1 nie negativ. Der Kanal ist also für jedes solche d vollständig positiv. -/
theorem Kanal_allgemein (d : K) (h0 : 0 ≤ d) (h1 : d ≤ 1) (a a' b b' c c' e e' : K) :
    0 ≤ (1 + d) * (a * a + a' * a') + 2 * (2 * d * (a * e + a' * e')) + (1 + d) * (e * e + e' * e')
      + (1 - d) * (b * b + b' * b') + (1 - d) * (c * c + c' * c') := by
  have q := fun x : K => quadrat x
  have hz : (0 : K) ≤ 2 := zahl_nonneg (K := K) 2
  have h := add_nonneg
    (mul_nonneg (sub_nonneg.2 h1) (add_nonneg (add_nonneg (add_nonneg (q a) (q a')) (add_nonneg (q e) (q e')))
      (add_nonneg (add_nonneg (q b) (q b')) (add_nonneg (q c) (q c')))))
    (mul_nonneg (mul_nonneg hz h0) (add_nonneg (q (a + e)) (q (a' + e'))))
  have e1 : (1 - d) * (a * a + a' * a' + (e * e + e' * e') + (b * b + b' * b' + (c * c + c' * c'))) +
      2 * d * ((a + e) * (a + e) + (a' + e') * (a' + e')) =
      (1 + d) * (a * a + a' * a') + 2 * (2 * d * (a * e + a' * e')) + (1 + d) * (e * e + e' * e')
      + (1 - d) * (b * b + b' * b') + (1 - d) * (c * c + c' * c') := by
    clear h h0 h1 q hz; grind +ring
  rw [← e1]; exact h

end FfgftPilot.Allgemein
