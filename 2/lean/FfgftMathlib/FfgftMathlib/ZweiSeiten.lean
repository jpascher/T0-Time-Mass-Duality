/-
  Galaxien und die Ladung des Zeitzyklus: Dok. 414, 416, 417, 418

  Bewiesen wird (reine Mathematik, ohne die physikalischen Setzungen):
  1. Satz aus Dok. 416: Zwei Seiten mit festem Produkt a_bg² und Mittelwert a_N + a_bg geben
     a = √(a_N² + a_N·a₀) mit a₀ = 2a_bg; die beiden Seiten gibt es immer und nur einmal.
     Der Zusatz zu Newton ist höchstens a_bg, weit draußen wird v⁴ = GMa₀.
  2. Schreibweise mit χ, das gemischte Glied der Energie, und die Steigung cosh χ − 1 der
     Energiedichte. Der Fluss wächst in jeder Richtung streng: höchstens ein Gleichgewicht
     je Verteilung der Masse. Nahe an der Masse bleibt Newton.
  3. Dok. 414: Summe über Umläufe, Grenzfall schwacher Felder mit Schranken; die Energiedichte
     ρ = −P + √X·J/a³ gilt exakt; Schallgeschwindigkeit c_s² = ε/(2 + 3ε).
  4. Dok. 418: P = (X − μ²)²/(2λ) folgt aus einem Feld mit Betrag und Phase; ein einziger
     Strom, der zusammenläuft, endet nach endlicher Zeit; über einen Streifen gemittelt
     addieren sich die Dichten; bei Dichte ∝ 1/r ist die Anziehung überall gleich.
  5. Dok. 417: Ohne feste Mulde sind alle Ausschläge gleich groß, mit ihr abwechselnd.

  Nicht Gegenstand des Beweises: warum das Produkt fest ist, der Wert von a₀ und der
  Vergleich mit den Drehkurven.
-/
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.SpecialFunctions.Integrals

open Real Filter Topology

namespace FfgftMathlib.ZweiSeiten

/-! ## 1. Der Satz aus Dok. 416 -/

/-- Zwei Seiten ap ≥ am mit ap·am = abg² und (ap + am)/2 = aN + abg. -/
theorem zwei_seiten (ap am abg aN : ℝ) (hle : am ≤ ap) (hprod : ap * am = abg ^ 2)
    (hsum : (ap + am) / 2 = aN + abg) :
    (ap - am) / 2 = √(aN ^ 2 + aN * (2 * abg)) := by
  have h : ((ap - am) / 2) ^ 2 = aN ^ 2 + aN * (2 * abg) := by
    have h1 : ((ap - am) / 2) ^ 2 = ((ap + am) / 2) ^ 2 - ap * am := by ring
    rw [h1, hsum, hprod]; ring
  rw [← h, Real.sqrt_sq (by linarith)]

/-- Diese beiden Seiten gibt es zu jedem aN ≥ 0. -/
theorem seiten_vorhanden (abg aN : ℝ) (hb : 0 ≤ abg) (hN : 0 ≤ aN) :
    ∃ ap am : ℝ, am ≤ ap ∧ 0 ≤ am ∧ ap * am = abg ^ 2 ∧ (ap + am) / 2 = aN + abg := by
  have h0 : 0 ≤ aN ^ 2 + aN * (2 * abg) := by positivity
  have hs := Real.sqrt_nonneg (aN ^ 2 + aN * (2 * abg))
  have h2 := Real.sq_sqrt h0
  refine ⟨aN + abg + √(aN ^ 2 + aN * (2 * abg)), aN + abg - √(aN ^ 2 + aN * (2 * abg)),
    by linarith, ?_, by nlinarith, by ring⟩
  have : √(aN ^ 2 + aN * (2 * abg)) ≤ aN + abg :=
    Real.sqrt_le_iff.mpr ⟨by positivity, by nlinarith⟩
  linarith

/-- Sie sind durch Summe und Produkt bis auf die Reihenfolge festgelegt: Was beim Tausch der
    Seiten gleich bleibt, hängt bei festem Produkt nur von ihrer Summe ab. -/
theorem nur_die_summe (a b c d : ℝ) (hs : a + b = c + d) (hp : a * b = c * d) :
    (a = c ∧ b = d) ∨ (a = d ∧ b = c) := by
  have h : (a - c) * (a - d) = 0 := by
    have : b = c + d - a := by linarith
    rw [this] at hp; nlinarith
  rcases mul_eq_zero.mp h with h1 | h1
  · left; constructor <;> linarith
  · right; constructor <;> linarith

/-- Der Zusatz zu Newton liegt zwischen 0 und abg. -/
theorem zusatz (abg aN : ℝ) (hb : 0 ≤ abg) (hN : 0 ≤ aN) :
    aN ≤ √(aN ^ 2 + aN * (2 * abg)) ∧ √(aN ^ 2 + aN * (2 * abg)) ≤ aN + abg := by
  constructor
  · apply Real.le_sqrt_of_sq_le; nlinarith [mul_nonneg hN hb]
  · exact Real.sqrt_le_iff.mpr ⟨by positivity, by nlinarith⟩

/-- v⁴ = (a·r)² mit a_N = K/r², K = GM: v⁴ = K²/r² + K·a₀. -/
theorem umlauf (K a0 r : ℝ) (hK : 0 ≤ K) (ha : 0 ≤ a0) (hr : 0 < r) :
    (√((K / r ^ 2) ^ 2 + K / r ^ 2 * a0) * r) ^ 2 = K ^ 2 * (r⁻¹) ^ 2 + K * a0 := by
  rw [mul_pow, Real.sq_sqrt (by positivity)]; field_simp; ring

/-- Weit draußen wird die Umlaufgeschwindigkeit konstant, v⁴ → GMa₀. -/
theorem flache_kurve (K a0 : ℝ) (hK : 0 ≤ K) (ha : 0 ≤ a0) :
    Tendsto (fun r => (√((K / r ^ 2) ^ 2 + K / r ^ 2 * a0) * r) ^ 2) atTop (𝓝 (K * a0)) := by
  have h1 : Tendsto (fun r : ℝ => K ^ 2 * (r⁻¹) ^ 2 + K * a0) atTop (𝓝 (K * a0)) := by
    have := ((tendsto_inv_atTop_zero (𝕜 := ℝ)).pow 2).const_mul (K ^ 2) |>.add_const (K * a0)
    simpa using this
  refine h1.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with r hr
  exact (umlauf K a0 r hK ha hr).symm

/-! ## 2. Schreibweise mit χ und die Energie -/

/-- a± = a_bg·e^{±χ}: Produkt a_bg², halbe Differenz a_bg·sinh χ, a_N = a_bg(cosh χ − 1). -/
theorem seiten_chi (abg χ : ℝ) :
    abg * exp χ * (abg * exp (-χ)) = abg ^ 2 ∧
      (abg * exp χ - abg * exp (-χ)) / 2 = abg * sinh χ ∧
      (abg * exp χ + abg * exp (-χ)) / 2 = abg * (cosh χ - 1) + abg := by
  refine ⟨?_, ?_, ?_⟩
  · have : exp χ * exp (-χ) = 1 := by rw [← exp_add]; simp
    calc abg * exp χ * (abg * exp (-χ)) = abg ^ 2 * (exp χ * exp (-χ)) := by ring
      _ = abg ^ 2 := by rw [this, mul_one]
  · rw [sinh_eq]; ring
  · rw [cosh_eq]; ring

/-- Gemischtes Glied: a²/(8πG) = w_N + p mit p = 2√(w_N·w_bg), und
    (√w_N + √w_bg)² = w_N + w_bg + p. Hier k = 8πG. -/
theorem energie_gemischt (aN abg k : ℝ) (hN : 0 ≤ aN) (hb : 0 ≤ abg) (hk : 0 < k) :
    (aN ^ 2 + aN * (2 * abg)) / k = aN ^ 2 / k + 2 * √(aN ^ 2 / k * (abg ^ 2 / k)) ∧
      (√(aN ^ 2 / k) + √(abg ^ 2 / k)) ^ 2 =
        aN ^ 2 / k + abg ^ 2 / k + 2 * √(aN ^ 2 / k * (abg ^ 2 / k)) := by
  have h1 : aN ^ 2 / k * (abg ^ 2 / k) = (aN * abg / k) ^ 2 := by ring
  constructor
  · rw [h1, Real.sqrt_sq (by positivity)]; ring
  · rw [add_sq, Real.sq_sqrt (by positivity), Real.sq_sqrt (by positivity),
      Real.sqrt_mul (by positivity)]; ring

/-- Energiedichte aus Dok. 416 in Einheiten von a_bg²/(4πG). -/
noncomputable def energie (χ : ℝ) : ℝ := χ / 2 - sinh χ + sinh (2 * χ) / 4

/-- Ihre Ableitung nach χ ist (cosh χ − 1)·cosh χ; nach s = sinh χ also cosh χ − 1. -/
theorem energie_steigung (χ : ℝ) :
    HasDerivAt energie ((cosh χ - 1) * cosh χ) χ ∧ HasDerivAt sinh (cosh χ) χ := by
  refine ⟨?_, hasDerivAt_sinh χ⟩
  have h1 := (((hasDerivAt_id χ).const_mul 2).sinh).div_const 4
  have h2 := (((hasDerivAt_id χ).div_const 2).sub (hasDerivAt_sinh χ)).add h1
  have h3 : HasDerivAt energie (1 / 2 - cosh χ + cosh (2 * χ) * (2 * 1) / 4) χ := by
    convert h2 using 1
  convert h3 using 1
  rw [cosh_two_mul]
  have := cosh_sq χ
  linear_combination (1 / 2) * this

/-- Die Steigung cosh χ − 1 = tanh(χ/2)·sinh χ ist die Feldstärke der Gleichung. -/
theorem steigung_ist_feld (χ : ℝ) : cosh χ - 1 = tanh (χ / 2) * sinh χ := by
  have h1 : χ = 2 * (χ / 2) := by ring
  have h2 : cosh χ = cosh (χ / 2) ^ 2 + sinh (χ / 2) ^ 2 := by
    conv_lhs => rw [h1, cosh_two_mul]
  have h3 : sinh χ = 2 * sinh (χ / 2) * cosh (χ / 2) := by
    conv_lhs => rw [h1, sinh_two_mul]
  have h4 := cosh_sq (χ / 2)
  have h5 : cosh (χ / 2) ≠ 0 := (cosh_pos _).ne'
  rw [h2, h3, tanh_eq_sinh_div_cosh]
  field_simp
  linear_combination (cosh (χ / 2)) * h4

/-- Sie wächst für χ ≥ 0 streng: Die Energie ist nach oben gewölbt. -/
theorem steigung_waechst (a b : ℝ) (ha : 0 ≤ a) (hab : a < b) : cosh a - 1 < cosh b - 1 := by
  have : cosh a < cosh b := cosh_strictMonoOn (Set.mem_Ici.mpr ha)
    (Set.mem_Ici.mpr (ha.trans hab.le)) hab
  linarith

/-- Nahe an der Masse (χ groß) wird aus dem Gesetz das von Newton: tanh(χ/2) liegt um weniger als
    2e^{−χ} unter 1. -/
theorem grenze_newton (χ : ℝ) : 1 - 2 * exp (-χ) < tanh (χ / 2) ∧ tanh (χ / 2) < 1 := by
  have h1 : exp (χ / 2) * exp (-(χ / 2)) = 1 := by rw [← exp_add]; simp
  have h2 : exp (-χ) = exp (-(χ / 2)) * exp (-(χ / 2)) := by rw [← exp_add]; ring_nf
  have hp := exp_pos (χ / 2)
  have hm := exp_pos (-(χ / 2))
  have hc : 0 < cosh (χ / 2) := cosh_pos _
  have e1 : cosh (χ / 2) = (exp (χ / 2) + exp (-(χ / 2))) / 2 := cosh_eq _
  have e2 : sinh (χ / 2) = (exp (χ / 2) - exp (-(χ / 2))) / 2 := sinh_eq _
  rw [tanh_eq_sinh_div_cosh]
  constructor
  · rw [lt_div_iff₀ hc, e1, e2, h2]
    have h3 : exp (-(χ / 2)) * exp (-(χ / 2)) * exp (χ / 2) = exp (-(χ / 2)) := by
      rw [mul_assoc, mul_comm (exp (-(χ / 2))) (exp (χ / 2)), h1, mul_one]
    have h4 : 0 < exp (-(χ / 2)) * exp (-(χ / 2)) * exp (-(χ / 2)) := by positivity
    nlinarith
  · rw [div_lt_one hc, e1, e2]; linarith

/-- Fluss je Feldstärke: μ(s) = tanh(χ/2) = s/(√(1 + s²) + 1) mit s = sinh χ. -/
noncomputable def mue (s : ℝ) : ℝ := s / (√(1 + s ^ 2) + 1)

theorem mue_ist_tanh (χ : ℝ) : mue (sinh χ) = tanh (χ / 2) := by
  have h1 : √(1 + sinh χ ^ 2) = cosh χ := by
    rw [show 1 + sinh χ ^ 2 = cosh χ ^ 2 by rw [cosh_sq]; ring, Real.sqrt_sq (cosh_pos _).le]
  have h2 : cosh χ + 1 ≠ 0 := by have := cosh_pos χ; positivity
  have h3 := steigung_ist_feld χ
  have h4 := cosh_sq χ
  unfold mue; rw [h1, div_eq_iff h2]
  by_cases hs : sinh χ = 0
  · have : χ = 0 := sinh_eq_zero.mp hs
    subst this; simp
  · have h5 : sinh χ * sinh χ = sinh χ * (tanh (χ / 2) * (cosh χ + 1)) := by
      have : (cosh χ - 1) * (cosh χ + 1) = tanh (χ / 2) * sinh χ * (cosh χ + 1) := by rw [h3]
      nlinarith
    exact mul_left_cancel₀ hs h5

/-- Der Fluss μ(s)·s = √(1 + s²) − 1 wächst streng. -/
theorem fluss_betrag (s : ℝ) : mue s * s = √(1 + s ^ 2) - 1 := by
  have h1 : 0 ≤ √(1 + s ^ 2) := Real.sqrt_nonneg _
  have h2 : √(1 + s ^ 2) ^ 2 = 1 + s ^ 2 := Real.sq_sqrt (by positivity)
  unfold mue; rw [div_mul_eq_mul_div, div_eq_iff (by positivity)]; nlinarith

/-- Zwei Felder a ≠ b mit den Beträgen A, B und dem Skalarprodukt c: (μ(A)a − μ(B)b)·(a − b) > 0.
    Zwei verschiedene Lösungen zur selben Masse können deshalb nicht nebeneinander bestehen:
    Über den Raum summiert müsste dieser Ausdruck null sein. -/
theorem fluss_streng_monoton (A B c : ℝ) (hA : 0 ≤ A) (hB : 0 ≤ B) (hc : c ≤ A * B)
    (hc' : -(A * B) ≤ c) (hne : 0 < A ^ 2 + B ^ 2 - 2 * c) :
    0 < mue A * A ^ 2 + mue B * B ^ 2 - (mue A + mue B) * c := by
  have hmA : 0 ≤ mue A := by unfold mue; positivity
  have hmB : 0 ≤ mue B := by unfold mue; positivity
  have fA := fluss_betrag A
  have fB := fluss_betrag B
  have h1 : mue A * A ^ 2 + mue B * B ^ 2 - (mue A + mue B) * c =
      (mue A * A - mue B * B) * (A - B) + (mue A + mue B) * (A * B - c) := by ring
  have h2 : 0 ≤ (mue A + mue B) * (A * B - c) := mul_nonneg (by linarith) (by linarith)
  have mono : ∀ s t : ℝ, 0 ≤ s → s < t → mue s * s < mue t * t := fun s t hs hst => by
    rw [fluss_betrag, fluss_betrag]
    have : √(1 + s ^ 2) < √(1 + t ^ 2) := Real.sqrt_lt_sqrt (by positivity) (by nlinarith)
    linarith
  rw [h1]
  rcases lt_trichotomy A B with h | h | h
  · have := mono A B hA h
    have : 0 < (mue A * A - mue B * B) * (A - B) :=
      mul_pos_of_neg_of_neg (by linarith) (by linarith)
    linarith
  · subst h
    have hA' : 0 < A := by
      rcases eq_or_lt_of_le hA with h0 | h0
      · subst h0; nlinarith
      · exact h0
    have hm : 0 < mue A := by unfold mue; positivity
    have : 0 < (mue A + mue A) * (A * A - c) := mul_pos (by linarith) (by nlinarith)
    linarith
  · have := mono B A hB h
    have : 0 < (mue A * A - mue B * B) * (A - B) := mul_pos (by linarith) (by linarith)
    linarith

/-! ## 3. Dok. 414 -/

/-- Jeder Umlauf trägt den Faktor e^{−s} bei, s = √(a_N/a₀): Die Summe ist a_N/(1 − e^{−s}). -/
theorem summe_umlaeufe (aN s : ℝ) (hs : 0 < s) :
    ∑' n : ℕ, aN * exp (-(n * s)) = aN / (1 - exp (-s)) := by
  have h1 : ∀ n : ℕ, aN * exp (-(n * s)) = aN * exp (-s) ^ n := fun n => by
    rw [← exp_nat_mul]; ring_nf
  simp only [h1]
  rw [tsum_mul_left, tsum_geometric_of_lt_one (exp_pos _).le (by rw [exp_lt_one_iff]; linarith)]
  rfl

/-- Schwache Felder: Das Verhältnis von a zu √(a_N·a₀) ist s/(1 − e^{−s}) und liegt zwischen
    1 und 1 + s. -/
theorem schwaches_feld (s : ℝ) (hs : 0 < s) :
    1 ≤ s / (1 - exp (-s)) ∧ s / (1 - exp (-s)) ≤ 1 + s := by
  have h1 : exp (-s) < 1 := by rw [exp_lt_one_iff]; linarith
  have h2 : 1 - s ≤ exp (-s) := by have := add_one_le_exp (-s); linarith
  have h3 : exp (-s) * (1 + s) ≤ 1 := by
    have h4 : 1 + s ≤ exp s := by have := add_one_le_exp s; linarith
    calc exp (-s) * (1 + s) ≤ exp (-s) * exp s := by
          exact mul_le_mul_of_nonneg_left h4 (exp_pos _).le
      _ = 1 := by rw [← exp_add]; simp
  constructor
  · rw [le_div_iff₀ (by linarith)]; linarith
  · rw [div_le_iff₀ (by linarith)]; nlinarith

/-- Mit a_N = a₀s² ist a/√(a_N·a₀) genau dieses Verhältnis. -/
theorem verhaeltnis (a0 s : ℝ) (ha : 0 < a0) (hs : 0 < s) :
    a0 * s ^ 2 / (1 - exp (-s)) / √(a0 * s ^ 2 * a0) = s / (1 - exp (-s)) := by
  have h1 : a0 * s ^ 2 * a0 = (a0 * s) ^ 2 := by ring
  have h2 : 1 - exp (-s) ≠ 0 := by
    have : exp (-s) < 1 := by rw [exp_lt_one_iff]; linarith
    linarith
  rw [h1, Real.sqrt_sq (by positivity)]; field_simp; ring

/-- Satz B (Dok. 414), exakt: Mit J = 2a³P'√X und ρ = 2XP' − P ist ρ = −P + √X·J/a³. -/
theorem satzB (X P P' a J : ℝ) (hX : 0 ≤ X) (ha : 0 < a) (hJ : J = 2 * a ^ 3 * P' * √X) :
    2 * X * P' - P = -P + √X * J / a ^ 3 := by
  have h : √X * √X = X := Real.mul_self_sqrt hX
  have h2 : √X * J / a ^ 3 = 2 * P' * (√X * √X) := by
    rw [hJ, div_eq_iff (by positivity)]; ring
  rw [h2, h]; ring

/-- Für P = (X − X₀)²/(2λ) und X = X₀(1 + ε) ist c_s² = P'/(P' + 2XP'') = ε/(2 + 3ε). -/
theorem schall (X0 lam ε : ℝ) (hX : 0 < X0) (hl : 0 < lam) (hε : 0 ≤ ε) :
    (X0 * ε / lam) / (X0 * ε / lam + 2 * (X0 * (1 + ε)) * (1 / lam)) = ε / (2 + 3 * ε) ∧
      ε / (2 + 3 * ε) ≤ ε / 2 := by
  constructor
  · rw [div_eq_div_iff (by positivity) (by positivity)]; field_simp; ring
  · exact div_le_div_of_nonneg_left hε (by norm_num) (by linarith)

/-! ## 4. Dok. 418 -/

/-- Feld mit Betrag und Phase: n ist das Betragsquadrat. Der größte Wert von
    n(X − μ²) − (λ/2)n² ist P = (X − μ²)²/(2λ), erreicht genau bei n = (X − μ²)/λ. -/
theorem betrag_und_phase (X μ lam n : ℝ) (hl : 0 < lam) :
    n * (X - μ ^ 2) - lam / 2 * n ^ 2 ≤ (X - μ ^ 2) ^ 2 / (2 * lam) ∧
      (n * (X - μ ^ 2) - lam / 2 * n ^ 2 = (X - μ ^ 2) ^ 2 / (2 * lam) ↔
        n = (X - μ ^ 2) / lam) := by
  have h : (X - μ ^ 2) ^ 2 / (2 * lam) - (n * (X - μ ^ 2) - lam / 2 * n ^ 2) =
      lam / 2 * (n - (X - μ ^ 2) / lam) ^ 2 := by field_simp; ring
  have h1 : 0 ≤ lam / 2 * (n - (X - μ ^ 2) / lam) ^ 2 := by positivity
  refine ⟨by linarith, fun h2 => ?_, fun h2 => ?_⟩
  · rw [h2, sub_self, eq_comm, mul_eq_zero, pow_eq_zero_iff two_ne_zero] at h
    have := h.resolve_left (by positivity)
    linarith
  · rw [h2, sub_self] at h; norm_num at h; rw [h2]; linarith

/-- P ist nie negativ und nur beim Takt X = μ² null: kein konstanter Term. -/
theorem P_minimum (X μ lam : ℝ) (hl : 0 < lam) :
    0 ≤ (X - μ ^ 2) ^ 2 / (2 * lam) ∧ ((X - μ ^ 2) ^ 2 / (2 * lam) = 0 ↔ X = μ ^ 2) := by
  refine ⟨by positivity, ?_⟩
  rw [div_eq_zero_iff, or_iff_left (by positivity), pow_eq_zero_iff two_ne_zero, sub_eq_zero]

/-- Ein einziger Strom: Längs der Bahn ändert sich das Gefälle g der Geschwindigkeit wie
    g' = −g². Läuft der Strom zusammen (g(0) < 0), gibt es keine Lösung für alle Zeiten. -/
theorem strom_endet (g : ℝ → ℝ) (h : ∀ t, HasDerivAt g (-(g t) ^ 2) t) : 0 ≤ g 0 := by
  by_contra hneg
  push_neg at hneg
  have hmono : Antitone g := antitone_of_deriv_nonpos (fun t => (h t).differentiableAt)
    fun t => by rw [(h t).deriv]; nlinarith [sq_nonneg (g t)]
  have hlt : ∀ t, 0 ≤ t → g t < 0 := fun t ht => (hmono ht).trans_lt hneg
  set T := -1 / g 0 with hT
  have hTpos : 0 < T := div_pos_of_neg_of_neg (by norm_num) hneg
  -- 1/g wächst mit der Steigung 1
  have h1 : ∀ t ∈ Set.Icc 0 T, HasDerivWithinAt (fun s => (g s)⁻¹ - s) 0 (Set.Icc 0 T) t := by
    intro t ht
    have h2 := ((h t).inv (hlt t ht.1).ne).sub (hasDerivAt_id t)
    have h3 : HasDerivAt (fun s => (g s)⁻¹ - s) 0 t := by
      convert h2 using 1
      have := (hlt t ht.1).ne
      field_simp
    exact h3.hasDerivWithinAt
  have h4 := constant_of_derivWithin_zero (fun t ht => (h1 t ht).differentiableWithinAt)
    (fun t ht => (h1 t (Set.Ico_subset_Icc_self ht)).derivWithin
      (uniqueDiffOn_Icc hTpos t (Set.Ico_subset_Icc_self ht))) T ⟨hTpos.le, le_refl _⟩
  have h5 : (g T)⁻¹ = 0 := by
    simp only [sub_zero] at h4
    have : (g 0)⁻¹ + T = 0 := by rw [hT]; field_simp
    linarith
  exact absurd (inv_eq_zero.mp h5) (hlt T hTpos.le).ne

/-- Zwei Ströme mit den Amplituden A und B überlagert: Über einen Streifen gemittelt bleibt
    die Summe der Dichten A² + B². -/
theorem streifen_mittel (A B φ : ℝ) :
    (∫ x in (0 : ℝ)..2 * π, (A ^ 2 + B ^ 2 + 2 * A * B * cos (x + φ))) =
      2 * π * (A ^ 2 + B ^ 2) := by
  rw [intervalIntegral.integral_add (by apply Continuous.intervalIntegrable; continuity)
    (by apply Continuous.intervalIntegrable; continuity), intervalIntegral.integral_const,
    intervalIntegral.integral_const_mul, intervalIntegral.integral_comp_add_right, integral_cos]
  have : sin (2 * π + φ) = sin φ := by rw [add_comm]; exact sin_add_two_pi φ
  rw [this, zero_add, sub_self]; simp

/-- In der Mitte eines Hofs wächst die eingeschlossene Ladung wie r²: gleiche Anziehung. -/
theorem mitte_gleich (G k r : ℝ) (hr : 0 < r) : G * (k * r ^ 2) / r ^ 2 = G * k := by
  field_simp; ring

/-! ## 5. Dok. 417: die Gipfel -/

theorem cos_npi (n : ℕ) : cos (n * π) = (-1) ^ n := by
  have := cos_nat_mul_pi_sub 0 n; simpa using this

/-- Ausschlag bei Umkehr Nummer n einer Schwingung A·cos um die Mitte −Φ. -/
theorem ausschlag (A Φ : ℝ) (n : ℕ) :
    |A * cos (n * π)| = |A| ∧
      |-Φ + A * cos ((2 * n : ℕ) * π)| = |A - Φ| ∧
      |-Φ + A * cos ((2 * n + 1 : ℕ) * π)| = |A + Φ| := by
  refine ⟨?_, ?_, ?_⟩
  · rw [cos_npi, abs_mul, abs_pow, abs_neg, abs_one, one_pow, mul_one]
  · rw [cos_npi, pow_mul, neg_one_sq, one_pow]; ring_nf
  · rw [cos_npi, pow_succ, pow_mul, neg_one_sq, one_pow, ← abs_neg]; ring_nf

/-- Ohne feste Mulde (Φ = 0) sind sie gleich, mit ihr (A, Φ > 0) verschieden groß. -/
theorem abwechselnd (A Φ : ℝ) (hA : 0 < A) (hΦ : 0 < Φ) : |A - Φ| < |A + Φ| := by
  rw [abs_of_pos (by linarith : 0 < A + Φ), abs_lt]
  constructor <;> linarith

end FfgftMathlib.ZweiSeiten
