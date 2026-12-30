/-
  Der Massenlauf und sein Gleichgewicht: Dok. 408, 415, 417, 418, 419

  Bewiesen wird (reine Mathematik, ohne die physikalischen Setzungen):
  1. Einsteins statische Lösung: ΛR² = (1 + 3w)/(1 + w); Staub gibt 1, Licht 3/2, und
     3/2 gehört nur zu w = 1/3.
  2. Die Form des Verlaufs (Dok. 419, Gl. 3) folgt aus drei Bedingungen in einer Epoche.
     Der Beitrag der Materie ist ein Quadrat, bleibt beim Tausch von Masse und Zeit gleich
     und hat bei m = m* den Wert null und die Steigung null.
  3. H = c/R* gilt in genau einer Epoche. Der Massenlauf steht nie still.
  4. Der Lichtweg bis zu dieser Epoche, gemessen mit deren Maßstab, fällt streng mit der
     Menge x der Materie: Zu jedem Lichtweg gehört höchstens ein x.
  5. Erstes Integral von u'' = B₁ sinh(u − u₁) + 2B₂ sinh 2(u − u₂) und seine Umkehrung;
     Spiegelsymmetrie u → −u; Materie und Λ allein haben sie nicht.
  6. Geschlossener Raum: Das Mittel einer zweiten Ableitung ist null. Eine gleichmäßige
     Dichte kann dort nicht ruhen; mit dem Zeitteil folgt (u')² = (8πG/3)ρ̄(m/m₀)².
  7. Wellen im geschlossenen Raum: k = 2πn/L mit ganzem n; sechs längste Wellen.

  Nicht Gegenstand des Beweises: die Setzungen selbst (Spiegelbilder, Halbzyklus, Epoche),
  der Zahlenwert x = 0,288 und jeder Vergleich mit Messungen. Dafür:
  2/python/Dok419_Skripte/pruef_419_gleichgewicht.py
-/
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

open Real

namespace FfgftMathlib.Massenlauf

/-! ## 1. Einsteins statische Lösung und der Faktor 3/2 (Dok. 419, Gl. 2) -/

/-- Ein Raum mit dem Inhalt p = wρc² ruht: keine Beschleunigung (h1) und keine Rate (h2).
    q steht für 4πGρ/c², K für 1/R². Dann ist ΛR² = (1 + 3w)/(1 + w). -/
theorem einstein_statisch (q w Λ K : ℝ) (hq : 0 < q) (hw : 0 < 1 + w)
    (h1 : -(q / 3) * (1 + 3 * w) + Λ / 3 = 0) (h2 : 2 * q / 3 + Λ / 3 - K = 0) :
    0 < K ∧ Λ / K = (1 + 3 * w) / (1 + w) := by
  have hΛ : Λ = q * (1 + 3 * w) := by linarith
  have hK : K = q * (1 + w) := by rw [hΛ] at h2; linarith
  refine ⟨by rw [hK]; positivity, ?_⟩
  rw [hΛ, hK, mul_div_mul_left _ _ hq.ne']

/-- Staub (w = 0) gibt 1, Licht (w = 1/3) gibt 3/2. -/
theorem faktor_staub_licht :
    ((1 + 3 * 0) / (1 + 0) : ℝ) = 1 ∧ ((1 + 3 * (1 / 3)) / (1 + 1 / 3) : ℝ) = 3 / 2 := by
  norm_num

/-- Der Faktor 3/2 gehört nur zum Licht. -/
theorem faktor_nur_licht (w : ℝ) (hw : 0 < 1 + w) :
    (1 + 3 * w) / (1 + w) = 3 / 2 ↔ w = 1 / 3 := by
  rw [div_eq_div_iff hw.ne' two_ne_zero]
  constructor <;> intro h <;> linarith

/-! ## 2. Die Form des Verlaufs (Dok. 417 und 419, Gl. 3)

y = m/m* ist die Masse in Einheiten ihres Werts in der Epoche mit H = c/R*. Alle Beiträge
stehen in Einheiten von (c/R*)². -/

/-- Verlauf aus Dok. 417: Materie mit Spiegelbild (Umkehrpunkt bei y = 1), Licht r/y²,
    Abschlussskala Λ = κ/R*² und Integrationskonstante g. -/
noncomputable def allgemein (x r κ g y : ℝ) : ℝ :=
  x * (1 / y + y) + r / y ^ 2 + κ / 3 * y ^ 2 + g

/-- Beitrag der Materie im Gleichgewicht. -/
noncomputable def materie (y : ℝ) : ℝ := (1 - y) ^ 2 / y

/-- Dok. 419, Gl. (3). -/
noncomputable def F (x r y : ℝ) : ℝ :=
  (1 + y ^ 2) / 2 + x * materie y + r * ((1 - y ^ 2) / y ^ 2)

/-- H = c/R* bei y = 1 legt die Integrationskonstante fest. -/
theorem konstante_festgelegt (x r g : ℝ) :
    allgemein x r (3 / 2) g 1 = 1 ↔ g = 1 / 2 - 2 * x - r := by
  unfold allgemein; constructor <;> intro h <;> [skip; subst h] <;> norm_num at * <;> linarith

/-- Die drei Bedingungen (Umkehrpunkt bei y = 1, κ = 3/2, H = c/R* bei y = 1) geben Gl. (3). -/
theorem verlauf_form (x r g y : ℝ) (hy : y ≠ 0) (h : allgemein x r (3 / 2) g 1 = 1) :
    allgemein x r (3 / 2) g y = F x r y := by
  rw [konstante_festgelegt] at h; subst h
  unfold allgemein F materie; field_simp; ring

/-- Vertauscht man Masse und Zeit, y ↔ 1/y, bleibt der Beitrag der Materie gleich. -/
theorem materie_tausch (y : ℝ) (hy : y ≠ 0) : materie (1 / y) = materie y := by
  unfold materie; field_simp; ring

/-- Es ist das Quadrat (√y − 1/√y)². -/
theorem materie_quadrat (y : ℝ) (hy : 0 < y) : materie y = (√y - 1 / √y) ^ 2 := by
  have h1 : √y ^ 2 = y := Real.sq_sqrt hy.le
  have h2 : √y ≠ 0 := (Real.sqrt_pos.mpr hy).ne'
  have h3 : √y * (1 / √y) = 1 := mul_one_div_cancel h2
  have h4 : (√y - 1 / √y) ^ 2 = √y ^ 2 - 2 * (√y * (1 / √y)) + 1 / √y ^ 2 := by ring
  rw [h4, h3, h1]; unfold materie; field_simp; ring

/-- Dok. 418: Beim Tausch y → 1/y gehen Materie x/y und Spiegelbild x·y ineinander über, ebenso
    Licht a/y² und Abschlussskala a·y². Nur die Konstante g geht in sich selbst über. -/
theorem paare_tausch (x a g y : ℝ) (hy : y ≠ 0) :
    x / (1 / y) = x * y ∧ x * (1 / y) = x / y ∧ a / (1 / y) ^ 2 = a * y ^ 2 ∧
      a * (1 / y) ^ 2 = a / y ^ 2 ∧ (fun _ : ℝ => g) (1 / y) = (fun _ : ℝ => g) y := by
  refine ⟨by field_simp, by field_simp, by field_simp, by field_simp, rfl⟩

/-- Er ist nie negativ und verschwindet nur bei y = 1. -/
theorem materie_null (y : ℝ) (hy : 0 < y) : 0 ≤ materie y ∧ (materie y = 0 ↔ y = 1) := by
  unfold materie
  refine ⟨by positivity, ?_⟩
  rw [div_eq_zero_iff, or_iff_left hy.ne', pow_eq_zero_iff two_ne_zero, sub_eq_zero, eq_comm]

/-- Er ändert sich dort auch nicht: Die Steigung bei y = 1 ist null. -/
theorem materie_steigung : HasDerivAt materie 0 1 := by
  have h1 : HasDerivAt (fun y : ℝ => 1 - y) (-1) 1 := by
    simpa using (hasDerivAt_id (1 : ℝ)).const_sub 1
  have h2 := (h1.pow 2).div (hasDerivAt_id (1 : ℝ)) one_ne_zero
  have h3 : HasDerivAt (fun y : ℝ => (1 - y) ^ 2 / y) 0 1 := by
    convert h2 using 1; norm_num
  exact h3

/-- In dieser Epoche trägt die Abschlussskala genau die Hälfte von H². -/
theorem abschluss_haelfte (x r : ℝ) : (3 / 2) / 3 * (1 : ℝ) ^ 2 = F x r 1 / 2 := by
  unfold F materie; norm_num

/-- Mit κ = 1, dem Wert für Staub (Dok. 312), wäre es ein Drittel, Λ* = 1/R_H² mit R_H = c/H. -/
theorem anteil_ein_drittel (c H : ℝ) (hc : 0 < c) (hH : 0 < H) :
    1 / (c / H) ^ 2 * c ^ 2 / (3 * H ^ 2) = 1 / 3 := by
  field_simp; ring

/-! ## 3. Genau eine Epoche

Die Rate im mitlaufenden Maß ist H² = F(y)/y². -/

theorem epoche_faktor (x r y : ℝ) (hy : y ≠ 0) :
    F x r y / y ^ 2 - 1 =
      (1 - y) * (y ^ 2 * (1 + y) / 2 + x * y * (1 - y) + r * (1 + y)) / y ^ 4 := by
  unfold F materie; field_simp; ring

theorem epoche_positiv (x r y : ℝ) (hx0 : 0 ≤ x) (hx1 : x ≤ 1) (hr : 0 ≤ r) (hy : 0 < y) :
    0 < y ^ 2 * (1 + y) / 2 + x * y * (1 - y) + r * (1 + y) := by
  have h : y ^ 2 * (1 + y) / 2 + x * y * (1 - y) + r * (1 + y) =
      y * ((1 - x) * (y * (1 + y) / 2) + x * (((y - 1 / 2) ^ 2 + 7 / 4) / 2)) + r * (1 + y) := by
    ring
  rw [h]
  have h1 : 0 < (1 - x) * (y * (1 + y) / 2) + x * (((y - 1 / 2) ^ 2 + 7 / 4) / 2) := by
    rcases eq_or_lt_of_le hx0 with h0 | h0
    · subst h0; simp; positivity
    · have : 0 ≤ (1 - x) * (y * (1 + y) / 2) := mul_nonneg (by linarith) (by positivity)
      have : 0 < x * (((y - 1 / 2) ^ 2 + 7 / 4) / 2) := by positivity
      linarith
  positivity

/-- Für 0 ≤ x ≤ 1 gilt H = c/R* genau bei y = 1. Vorher war H größer, danach ist es kleiner. -/
theorem eine_epoche (x r y : ℝ) (hx0 : 0 ≤ x) (hx1 : x ≤ 1) (hr : 0 ≤ r) (hy : 0 < y) :
    (F x r y / y ^ 2 = 1 ↔ y = 1) ∧ (y < 1 → 1 < F x r y / y ^ 2) ∧
      (1 < y → F x r y / y ^ 2 < 1) := by
  have hf := epoche_faktor x r y hy.ne'
  have hp := epoche_positiv x r y hx0 hx1 hr hy
  have h4 : 0 < y ^ 4 := by positivity
  refine ⟨⟨fun h => ?_, fun h => ?_⟩, fun h => ?_, fun h => ?_⟩
  · rw [h, sub_self, eq_comm, div_eq_zero_iff, or_iff_left h4.ne', mul_eq_zero,
      or_iff_left hp.ne'] at hf
    linarith
  · subst h; unfold F materie; norm_num
  · have : 0 < F x r y / y ^ 2 - 1 := by
      rw [hf]; exact div_pos (mul_pos (by linarith) hp) h4
    linarith
  · have : F x r y / y ^ 2 - 1 < 0 := by
      rw [hf]; exact div_neg_of_neg_of_pos (mul_neg_of_neg_of_pos (by linarith) hp) h4
    linarith

/-- Dasselbe für den Verlauf mit Materie, Licht und Λ aus Dok. 408: H² = A/a³ + B/a⁴ + C fällt
    streng, also gibt es höchstens eine Epoche mit gegebenem H. -/
theorem eine_epoche_lambda (A B C a b : ℝ) (hA : 0 < A) (hB : 0 ≤ B) (ha : 0 < a) (hab : a < b) :
    A / b ^ 3 + B / b ^ 4 + C < A / a ^ 3 + B / a ^ 4 + C := by
  have h1 : A / b ^ 3 < A / a ^ 3 :=
    div_lt_div_of_pos_left hA (by positivity) (pow_lt_pow_left₀ hab ha.le (by norm_num))
  have h2 : B / b ^ 4 ≤ B / a ^ 4 :=
    div_le_div_of_nonneg_left hB (by positivity) (pow_le_pow_left₀ ha.le hab.le 4)
  linarith

/-- Der Massenlauf steht nie still. -/
theorem steht_nie_still (x r y : ℝ) (hx0 : 0 ≤ x) (hr : 0 ≤ r) (hr1 : r ≤ 1) (hy : 0 < y) :
    0 < F x r y := by
  have h : F x r y = ((1 - r) * (y ^ 2 * (1 + y ^ 2)) / 2 + r * (y ^ 4 - y ^ 2 + 2) / 2
      + x * y * (1 - y) ^ 2) / y ^ 2 := by unfold F materie; field_simp; ring
  rw [h]
  have h1 : 0 < (1 - r) * (y ^ 2 * (1 + y ^ 2)) / 2 + r * (y ^ 4 - y ^ 2 + 2) / 2 := by
    have h2 : y ^ 4 - y ^ 2 + 2 = (y ^ 2 - 1 / 2) ^ 2 + 7 / 4 := by ring
    rw [h2]
    rcases eq_or_lt_of_le hr with h0 | h0
    · subst h0; simp; positivity
    · have : 0 ≤ (1 - r) * (y ^ 2 * (1 + y ^ 2)) / 2 := by
        have : 0 ≤ 1 - r := by linarith
        positivity
      have : 0 < r * ((y ^ 2 - 1 / 2) ^ 2 + 7 / 4) / 2 := by positivity
      linarith
  positivity

/-! ## 4. Der Lichtweg und die Menge der Materie

Weg = ∫ dt mit dt = dy/(y·u'), in Einheiten von R*. -/

/-- y²·F(y), ohne Nenner geschrieben. -/
noncomputable def nenner (x r y : ℝ) : ℝ := y ^ 2 * (1 + y ^ 2) / 2 + x * (y * (1 - y) ^ 2) + r * (1 - y ^ 2)

theorem nenner_form (x r y : ℝ) (hy : y ≠ 0) : y ^ 2 * F x r y = nenner x r y := by
  unfold F materie nenner; field_simp; ring

theorem nenner_positiv (x r y : ℝ) (hx : 0 ≤ x) (hr : 0 < r) (h0 : 0 ≤ y) (h1 : y ≤ 1) :
    0 < nenner x r y := by
  unfold nenner
  have hx' : 0 ≤ x * (y * (1 - y) ^ 2) := by positivity
  rcases eq_or_lt_of_le h0 with h | h
  · subst h; norm_num; exact hr
  · have h2 : 0 < y ^ 2 * (1 + y ^ 2) / 2 := by positivity
    have h3 : 0 ≤ r * (1 - y ^ 2) := mul_nonneg hr.le (by nlinarith)
    linarith

/-- Lichtweg vom Anfang bis zur Epoche y = 1. -/
noncomputable def weg (x r : ℝ) : ℝ := ∫ y in (0 : ℝ)..1, 1 / √(nenner x r y)

theorem weg_stetig (x r : ℝ) (hx : 0 ≤ x) (hr : 0 < r) :
    ContinuousOn (fun y => 1 / √(nenner x r y)) (Set.Icc 0 1) := by
  apply ContinuousOn.div continuousOn_const
  · apply Continuous.continuousOn
    apply Real.continuous_sqrt.comp
    unfold nenner; continuity
  · intro y hy
    exact (Real.sqrt_pos.mpr (nenner_positiv x r y hx hr hy.1 hy.2)).ne'

/-- Mehr Materie, kürzerer Weg. -/
theorem weg_faellt (r a b : ℝ) (hr : 0 < r) (ha : 0 ≤ a) (hab : a < b) : weg b r < weg a r := by
  have hb : 0 ≤ b := ha.trans hab.le
  unfold weg
  apply intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt one_pos
    (weg_stetig b r hb hr) (weg_stetig a r ha hr)
  · intro y hy
    have h1 := nenner_positiv a r y ha hr hy.1.le hy.2
    apply one_div_le_one_div_of_le (Real.sqrt_pos.mpr h1)
    apply Real.sqrt_le_sqrt
    unfold nenner
    have : 0 ≤ y * (1 - y) ^ 2 := mul_nonneg hy.1.le (sq_nonneg _)
    nlinarith [mul_le_mul_of_nonneg_right hab.le this]
  · refine ⟨1 / 2, by norm_num, ?_⟩
    have h1 := nenner_positiv a r (1 / 2) ha hr (by norm_num) (by norm_num)
    apply one_div_lt_one_div_of_lt (Real.sqrt_pos.mpr h1)
    apply Real.sqrt_lt_sqrt h1.le
    unfold nenner; nlinarith

/-- Ein vorgegebener Lichtweg, etwa der Halbzyklus π/K_frak, lässt höchstens ein x zu. -/
theorem halbzyklus_legt_x_fest (r a b W : ℝ) (hr : 0 < r) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h1 : weg a r = W) (h2 : weg b r = W) : a = b := by
  rcases lt_trichotomy a b with h | h | h
  · have := weg_faellt r a b hr ha h; rw [h1, h2] at this; exact absurd this (lt_irrefl _)
  · exact h
  · have := weg_faellt r b a hr hb h; rw [h1, h2] at this; exact absurd this (lt_irrefl _)

/-- Der Rand mit Defekt: 1/K_frak = 75/74 liegt zwischen 1,0135 und 1,0136. -/
theorem rand_mit_defekt : (1 / (1 - 100 * (4 / 30000)) : ℝ) = 75 / 74 ∧
    (1.0135 : ℝ) < 75 / 74 ∧ (75 / 74 : ℝ) < 1.0136 := by norm_num

/-! ## 5. Das Gesetz des Massenlaufs (Dok. 415 und 417) -/

/-- m₁/m + m/m₁ = 2 cosh(u − u₁) mit u = ln m. -/
theorem paar_cosh (m m₁ : ℝ) (hm : 0 < m) (h1 : 0 < m₁) :
    m₁ / m + m / m₁ = 2 * cosh (log m - log m₁) := by
  rw [cosh_eq, neg_sub, exp_sub, exp_sub, exp_log hm, exp_log h1]; ring

/-- Aus u'' = B₁ sinh(u − u₁) + 2B₂ sinh 2(u − u₂) folgt (u')² bis auf eine Konstante g. -/
theorem erstes_integral (u v : ℝ → ℝ) (B₁ B₂ u₁ u₂ : ℝ) (hu : ∀ t, HasDerivAt u (v t) t)
    (hv : ∀ t, HasDerivAt v (B₁ * sinh (u t - u₁) + 2 * B₂ * sinh (2 * (u t - u₂))) t) :
    ∃ g, ∀ t, v t ^ 2 = 2 * B₁ * cosh (u t - u₁) + 2 * B₂ * cosh (2 * (u t - u₂)) + g := by
  have hd : ∀ t, HasDerivAt (fun t => v t ^ 2 - 2 * B₁ * cosh (u t - u₁)
      - 2 * B₂ * cosh (2 * (u t - u₂))) 0 t := by
    intro t
    have h1 := (hv t).pow 2
    have h2 := (((hu t).sub_const u₁).cosh).const_mul (2 * B₁)
    have h3 := ((((hu t).sub_const u₂).const_mul 2).cosh).const_mul (2 * B₂)
    convert (h1.sub h2).sub h3 using 1
    norm_num; ring
  have hc := is_const_of_deriv_eq_zero (fun t => (hd t).differentiableAt) (fun t => (hd t).deriv)
  refine ⟨v 0 ^ 2 - 2 * B₁ * cosh (u 0 - u₁) - 2 * B₂ * cosh (2 * (u 0 - u₂)), fun t => ?_⟩
  have := hc t 0
  simp only at this
  linarith

/-- Umgekehrt: Aus der Formel für (u')² folgt das Gesetz überall, wo u' ≠ 0 ist. -/
theorem aus_dem_integral (u v : ℝ → ℝ) (B₁ B₂ u₁ u₂ g a t : ℝ) (hu : HasDerivAt u (v t) t)
    (hv : HasDerivAt v a t)
    (h : ∀ s, v s ^ 2 = 2 * B₁ * cosh (u s - u₁) + 2 * B₂ * cosh (2 * (u s - u₂)) + g)
    (hne : v t ≠ 0) : a = B₁ * sinh (u t - u₁) + 2 * B₂ * sinh (2 * (u t - u₂)) := by
  have h1 := hv.pow 2
  have h2 := (((hu.sub_const u₁).cosh).const_mul (2 * B₁)).add
    ((((hu.sub_const u₂).const_mul 2).cosh).const_mul (2 * B₂)) |>.add_const g
  have h3 : (fun s => v s ^ 2) = fun s =>
      2 * B₁ * cosh (u s - u₁) + 2 * B₂ * cosh (2 * (u s - u₂)) + g := funext h
  rw [h3] at h1
  have h4 := h1.unique h2
  have h5 : 2 * v t * a = 2 * v t * (B₁ * sinh (u t - u₁) + 2 * B₂ * sinh (2 * (u t - u₂))) := by
    norm_num at h4; linarith
  exact mul_left_cancel₀ (mul_ne_zero two_ne_zero hne) h5

/-- Liegen beide Umkehrpunkte bei u = 0, ist mit u auch −u eine Lösung (Tausch von Masse und
    Zeit). -/
theorem tausch_loesung (u v : ℝ → ℝ) (B₁ B₂ t : ℝ) (hu : HasDerivAt u (v t) t)
    (hv : HasDerivAt v (B₁ * sinh (u t) + 2 * B₂ * sinh (2 * u t)) t) :
    HasDerivAt (fun s => -u s) (-v t) t ∧
      HasDerivAt (fun s => -v s) (B₁ * sinh (-u t) + 2 * B₂ * sinh (2 * -u t)) t := by
  refine ⟨hu.neg, ?_⟩
  convert hv.neg using 1
  rw [mul_neg, sinh_neg, sinh_neg]; ring

/-- Materie und Λ allein, a/x + b·x², sind unter x → 1/x nur gleich, wenn beide fehlen. -/
theorem friedmann_ohne_dualitaet (a b : ℝ)
    (h : ∀ x : ℝ, 0 < x → a / x + b * x ^ 2 = a / (1 / x) + b * (1 / x) ^ 2) : a = 0 ∧ b = 0 := by
  have h2 := h 2 (by norm_num); have h3 := h 3 (by norm_num)
  norm_num at h2 h3
  constructor <;> linarith

/-- x + 1/x + 2cos φ = |√x + e^{iφ}/√x|², nach Real- und Imaginärteil geschrieben. -/
theorem dreiheit (x φ : ℝ) (hx : 0 < x) :
    (√x + cos φ / √x) ^ 2 + (sin φ / √x) ^ 2 = x + 1 / x + 2 * cos φ := by
  have hs : √x ≠ 0 := (Real.sqrt_pos.mpr hx).ne'
  have h2 : √x ^ 2 = x := Real.sq_sqrt hx.le
  have h3 : √x * (cos φ / √x) = cos φ := by field_simp
  have h4 : (√x + cos φ / √x) ^ 2 + (sin φ / √x) ^ 2 =
      √x ^ 2 + 2 * (√x * (cos φ / √x)) + (cos φ ^ 2 + sin φ ^ 2) / √x ^ 2 := by ring
  rw [h4, h3, cos_sq_add_sin_sq, h2]; ring

/-! ## 6. Der geschlossene Raum (Dok. 415 und 417)

Je Richtung mit Umfang L gerechnet; im flachen geschlossenen Raum ist die Laplace-Summe die
Summe über drei solche Richtungen. -/

/-- Über einen Umlauf gemittelt verschwindet jede zweite Ableitung. -/
theorem geschlossen (f g : ℝ → ℝ) (L : ℝ) (hper : f L = f 0) (h : ∀ s, HasDerivAt f (g s) s)
    (hg : Continuous g) : ∫ s in (0 : ℝ)..L, g s = 0 := by
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun s _ => h s) (hg.intervalIntegrable 0 L),
    hper, sub_self]

/-- Das statische Gaußsche Gesetz hat für eine gleichmäßige Dichte c ≠ 0 keine Lösung. -/
theorem gleichmaessig_ruht_nicht (f : ℝ → ℝ) (L c : ℝ) (hL : 0 < L) (hper : f L = f 0)
    (h : ∀ s, HasDerivAt f c s) : c = 0 := by
  have h1 := geschlossen f (fun _ => c) L hper h continuous_const
  rw [intervalIntegral.integral_const, sub_zero, smul_eq_mul, mul_eq_zero] at h1
  exact h1.resolve_left hL.ne'

/-- Mit dem Zeitteil: Aus c²·∂² ln m = 4πGρ s² − (3/2)v² mit s = m/m₀ folgt die Rate
    v² = (8πG/3)·ρ̄·s², also der Materieteil der Friedmann-Gleichung. -/
theorem mit_zeitteil (f ρ : ℝ → ℝ) (L G s v : ℝ) (hL : 0 < L) (hper : f L = f 0)
    (hρ : Continuous ρ)
    (h : ∀ z, HasDerivAt f (4 * π * G * ρ z * s ^ 2 - 3 / 2 * v ^ 2) z) :
    v ^ 2 = 8 * π * G / 3 * ((∫ z in (0 : ℝ)..L, ρ z) / L) * s ^ 2 := by
  have h1 := geschlossen f _ L hper h (by fun_prop)
  have h2 : ∀ z, 4 * π * G * ρ z * s ^ 2 - 3 / 2 * v ^ 2 =
      (4 * π * G * s ^ 2) * ρ z - 3 / 2 * v ^ 2 := fun z => by ring
  simp only [h2] at h1
  rw [intervalIntegral.integral_sub ((continuous_const.mul hρ).intervalIntegrable 0 L)
    (continuous_const.intervalIntegrable 0 L), intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const, sub_zero, smul_eq_mul] at h1
  field_simp
  linarith

/-- Eine mittlere Dichte über null erzwingt einen Lauf der Massen. -/
theorem dichte_treibt (G ρ s v : ℝ) (hG : 0 < G) (hρ : 0 < ρ) (hs : s ≠ 0)
    (h : v ^ 2 = 8 * π * G / 3 * ρ * s ^ 2) : v ≠ 0 := by
  rintro rfl
  have : 0 < 8 * π * G / 3 * ρ * s ^ 2 := by positivity
  rw [← h] at this; norm_num at this

/-! ## 7. Wellen im geschlossenen Raum (Dok. 419, Abschnitt 5) -/

/-- Eine Welle schließt nach der Strecke L genau dann an sich selbst an, wenn k = 2πn/L ist. -/
theorem welle_passt (k L : ℝ) (hL : 0 < L) :
    (∀ s : ℝ, Complex.exp (Complex.I * k * (s + L)) = Complex.exp (Complex.I * k * s)) ↔
      ∃ n : ℤ, k = 2 * π * n / L := by
  constructor
  · intro h
    have h0 := h 0
    simp only [Complex.ofReal_zero, zero_add, mul_zero, Complex.exp_zero] at h0
    rw [Complex.exp_eq_one_iff] at h0
    obtain ⟨n, hn⟩ := h0
    refine ⟨n, ?_⟩
    have h1 : (Complex.I : ℂ) * (k * L) = Complex.I * (2 * π * n) := by
      rw [← mul_assoc, hn]; ring
    have h2 := mul_left_cancel₀ Complex.I_ne_zero h1
    have h3 : k * L = 2 * π * n := by exact_mod_cast h2
    rw [eq_div_iff hL.ne', h3]
  · rintro ⟨n, rfl⟩ s
    have h1 : Complex.I * ((2 * π * n / L : ℝ) : ℂ) * (s + L) =
        Complex.I * ((2 * π * n / L : ℝ) : ℂ) * s + n * (2 * π * Complex.I) := by
      have : (L : ℂ) ≠ 0 := by exact_mod_cast hL.ne'
      push_cast; field_simp; ring
    rw [h1, Complex.exp_add, Complex.exp_int_mul_two_pi_mul_I, mul_one]

/-- Es gibt genau sechs längste Wellen: n = (±1, 0, 0) und Vertauschungen. -/
theorem sechs_laengste : ((Finset.Icc (-1 : ℤ) 1 ×ˢ Finset.Icc (-1 : ℤ) 1 ×ˢ
    Finset.Icc (-1 : ℤ) 1).filter fun n => n.1 ^ 2 + n.2.1 ^ 2 + n.2.2 ^ 2 = 1).card = 6 := by
  decide

end FfgftMathlib.Massenlauf
