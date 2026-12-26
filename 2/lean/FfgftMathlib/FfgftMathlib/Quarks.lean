/-
  Quarks: Umlauf, dreifache Phase, strange und Top, Proton
  Dok. 006, 189, 289, 319, 321, 372, 402, 421, 422

  Bewiesen wird:
  1. Umlauf: q Quarks und p Antiquarks schließen sich genau für 3 ∣ q − p, in Grad wie mit der
     dritten Einheitswurzel. Ein Quark bleibt offen, auch mit beliebig vielen Paaren. Jede
     geschlossene Zusammensetzung enthält drei Quarks, drei Antiquarks oder ein Paar. Geschlossen
     ist dasselbe wie ganzzahlig geladen.
  2. Farbwechsel: Der Schritt zur nächsten Farbe, θ → θ + 2π/3, vertauscht die drei Amplituden im
     Kreis. Unverändert bleiben cos nθ genau für 3 ∣ n, also die dreifache Phase, und das Gewicht
     des neutralen Anteils, 3c². Bei d = √2·c ist es die halbe Summe der drei Massen. Mehr ist es
     nicht: Jede Größe aus den drei Amplituden, die beim Farbwechsel gleich bleibt, ist bei festem
     c und d durch die dreifache Phase festgelegt. Für N Farben steht N an der Stelle der 3.
  3. Das Produkt der drei Amplituden enthält die Phase nur als 3θ. Daraus folgt für bottom die
     geschlossene Form a₀(3θ) = 2 + 2·a₀a₁a₂.
  4. Zahlen zur Regel aus Dok. 422 (Grundwert 3M, Phase 3·2/9) mit den Leptonmassen der PDG:
        92,2 < m_s < 92,3    1359 < m_c < 1360    4197 < m_b < 4198 (MeV).
     Die Wurzel zu strange ist negativ. Charm liegt über zehn Standardabweichungen neben dem
     Messwert. 3M liegt 0,34 bis 0,35 % über der Protonmasse.
  5. Zu zwei Wurzeln x, y hat die Koide-Bedingung genau die Lösungen z und 4(x + y) − z. Zu charm
     und bottom sind das strange und das Top, 173,2 < m_t < 173,3 GeV. Zu charm und strange gibt
     dieselbe Gleichung kein up-Quark.
  6. Leiter: Auch mit den Vorfaktoren 2 und 3/2 aus Dok. 006 für charm und bottom liegt die eine
     Lösung beim Top (171,2 bis 171,3 GeV), die andere bei strange (84 bis 86 MeV). Der Ansatz
     r = n_φ²/(3n_θ) aus Dok. 189 schränkt nichts ein. Vorfaktoren aus der Regel gegen die der Leiter.
  7. Tripel gleicher Ladung erfüllen die Bedingung nicht: Q > 0,71 für (d, s, b) und Q > 0,83 für
     (u, c, t), für alle Massen in den angegebenen Bereichen.
  8. Größe: Im Gleichgewicht von A/r und B·r³ trägt das zweite Glied ein Viertel, und es ist das
     Minimum. Mit n Strängen zu je k/R ist R = (4n/3)·k/E, für drei Stränge das Vierfache von k/E.
  9. exp(−k·x^{−1/4}) ist keine Potenz von x: Λ_QCD steht nicht auf der Leiter.

  Nicht Gegenstand: dass das Quarktripel den Grundwert 3M und die Phase 3θ hat, dass das Proton
  den neutralen Anteil wiegt und dass jeder Strang ħc/R trägt. Das sind Setzungen in Dok. 422.
-/
import Mathlib
import FfgftMathlib.ZirkulantKoide
import FfgftMathlib.GoldeneGewichte

open Real

namespace FfgftMathlib.Quarks

open ZirkulantKoide (amp amp0 amp1 amp2 summe quadratsumme Q)
open GoldeneGewichte (a cos_plus0 cos_plus1 cos_plus2 cos_schranken sin_schranken
  sqrt2_schranken sqrt3_schranken)

/-! ## 1. Umlauf -/

/-- Winkel in Grad: Jedes Quark bringt ein Drittel Umlauf mit, jedes Antiquark nimmt es zurück. -/
def winkel (q p : ℕ) : ℤ := 120 * ((q : ℤ) - (p : ℤ))

/-- Geschlossen heißt: Der Winkel ist ein ganzes Vielfaches von 360°. -/
def Geschlossen (q p : ℕ) : Prop := (360 : ℤ) ∣ winkel q p

theorem geschlossen_gdw (q p : ℕ) : Geschlossen q p ↔ (3 : ℤ) ∣ (q : ℤ) - (p : ℤ) := by
  unfold Geschlossen winkel; omega

/-- Ein Quark bleibt offen, zwei ebenso; drei Quarks und Quark mit Antiquark schließen sich. -/
theorem kleine_faelle :
    ¬ Geschlossen 1 0 ∧ ¬ Geschlossen 2 0 ∧ Geschlossen 3 0 ∧ Geschlossen 1 1 := by
  simp only [geschlossen_gdw]; decide

/-- Ein überzähliges Quark bleibt offen, wie viele Quark-Antiquark-Paare auch dazukommen. -/
theorem ein_quark_bleibt_offen (n : ℕ) : ¬ Geschlossen (n + 1) n := by
  rw [geschlossen_gdw]; push_cast; omega

/-- Was sich schließt und nicht leer ist, enthält drei Quarks, drei Antiquarks oder ein Paar. -/
theorem kleinste_zusammensetzung (q p : ℕ) (h : Geschlossen q p) (h0 : 0 < q + p) :
    3 ≤ q ∨ 3 ≤ p ∨ (1 ≤ q ∧ 1 ≤ p) := by
  rw [geschlossen_gdw] at h; omega

/-- Dritte Einheitswurzel, die Phase einer Farbe. -/
noncomputable def ω : ℂ := Complex.exp (2 * π * Complex.I / (3 : ℕ))

lemma ω_prim : IsPrimitiveRoot ω 3 := Complex.isPrimitiveRoot_exp 3 (by norm_num)

lemma ω_ne : ω ≠ 0 := ω_prim.ne_zero (by norm_num)

/-- Dasselbe mit Phasen: ω je Quark, ω⁻¹ je Antiquark. Das Ganze gibt 1 genau, wenn es sich
    schließt. -/
theorem phase_gdw (q p : ℕ) : ω ^ q * ω⁻¹ ^ p = 1 ↔ Geschlossen q p := by
  have h : ω ^ q * ω⁻¹ ^ p = ω ^ ((q : ℤ) - (p : ℤ)) := by
    rw [zpow_sub₀ ω_ne, zpow_natCast, zpow_natCast, inv_pow, div_eq_mul_inv]
  rw [h, ω_prim.zpow_eq_one_iff_dvd, geschlossen_gdw]; norm_num

/-- Das Zentrum von SU(3) dreht ein Quark um 120° … -/
theorem zentrum_quark (x : Fin 3 → ℂ) :
    (ω • (1 : Matrix (Fin 3) (Fin 3) ℂ)).mulVec x = ω • x := by
  simp [Matrix.smul_mulVec_assoc]

/-- … und lässt ein Gluon unverändert: Gluonen tragen zum Schließen nichts bei. -/
theorem zentrum_gluon (X : Matrix (Fin 3) (Fin 3) ℂ) :
    (ω • (1 : Matrix (Fin 3) (Fin 3) ℂ)) * X * (ω⁻¹ • (1 : Matrix (Fin 3) (Fin 3) ℂ)) = X := by
  simp [smul_smul, inv_mul_cancel₀ ω_ne]

/-- Dreifache Ladung: +2 je Quark der Art u, c, t und −1 je Quark der Art d, s, b,
    Antiquarks umgekehrt. -/
def ladung3 (u d u' d' : ℕ) : ℤ := (2 * u - d) - (2 * u' - d')

/-- Eine Zusammensetzung schließt sich genau dann, wenn ihre Ladung ganzzahlig ist. -/
theorem geschlossen_gdw_ganzzahlig (u d u' d' : ℕ) :
    Geschlossen (u + d) (u' + d') ↔ (3 : ℤ) ∣ ladung3 u d u' d' := by
  rw [geschlossen_gdw]; unfold ladung3; push_cast; omega

/-! ## 2. Was beim Farbwechsel unverändert bleibt -/

/-- Der Schritt zur nächsten Farbe, θ → θ + 2π/3, vertauscht die drei Amplituden im Kreis. -/
theorem farbe_weiter (c d θ : ℝ) :
    amp c d (θ + 2 * π / 3) 0 = amp c d θ 1 ∧ amp c d (θ + 2 * π / 3) 1 = amp c d θ 2 ∧
      amp c d (θ + 2 * π / 3) 2 = amp c d θ 0 := by
  unfold ZirkulantKoide.amp
  refine ⟨?_, ?_, ?_⟩
  · have h : θ + 2 * π / 3 + 2 * π * ((0 : ℕ) : ℝ) / 3 = θ + 2 * π * ((1 : ℕ) : ℝ) / 3 := by
      push_cast; ring
    rw [h]
  · have h : θ + 2 * π / 3 + 2 * π * ((1 : ℕ) : ℝ) / 3 = θ + 2 * π * ((2 : ℕ) : ℝ) / 3 := by
      push_cast; ring
    rw [h]
  · have h : θ + 2 * π / 3 + 2 * π * ((2 : ℕ) : ℝ) / 3
        = θ + 2 * π * ((0 : ℕ) : ℝ) / 3 + 2 * π := by push_cast; ring
    rw [h, cos_add_two_pi]

/-- cos nθ bleibt beim Farbwechsel für jede Phase gleich genau dann, wenn 3 ∣ n. Die Phase selbst
    (n = 1) hängt also davon ab, bei welcher Farbe man anfängt, die dreifache nicht. -/
theorem unveraendert_gdw (n : ℕ) :
    (∀ θ : ℝ, cos (n * (θ + 2 * π / 3)) = cos (n * θ)) ↔ 3 ∣ n := by
  constructor
  · intro h
    have h0 := h 0
    rw [zero_add, mul_zero, cos_zero, cos_eq_one_iff] at h0
    obtain ⟨k, hk⟩ := h0
    have h1 : (3 * (k : ℝ) - n) * (2 * π) = 0 := by linear_combination 3 * hk
    have h2 : (3 * (k : ℝ) - n) = 0 :=
      (mul_eq_zero.mp h1).resolve_right (by positivity)
    have h3 : 3 * k = (n : ℤ) := by
      have : (3 * (k : ℝ)) = n := by linarith
      exact_mod_cast this
    omega
  · rintro ⟨m, rfl⟩ θ
    have h : ((3 * m : ℕ) : ℝ) * (θ + 2 * π / 3) = ((3 * m : ℕ) : ℝ) * θ + m * (2 * π) := by
      push_cast; ring
    rw [h, cos_add_nat_mul_two_pi]

/-- Die dreifache Phase: Kosinus und Sinus bleiben beim Farbwechsel gleich. -/
theorem dreifache_phase (θ : ℝ) :
    cos (3 * (θ + 2 * π / 3)) = cos (3 * θ) ∧ sin (3 * (θ + 2 * π / 3)) = sin (3 * θ) := by
  have h : 3 * (θ + 2 * π / 3) = 3 * θ + 2 * π := by ring
  rw [h]; exact ⟨cos_add_two_pi _, sin_add_two_pi _⟩

/-- Gewicht des neutralen Anteils: Die Projektion auf (1,1,1)/√3 hat das Quadrat 3c². -/
theorem neutrales_gewicht (c d θ : ℝ) :
    ((amp c d θ 0 + amp c d θ 1 + amp c d θ 2) / √3) ^ 2 = 3 * c ^ 2 := by
  rw [summe, div_pow, sq_sqrt (by norm_num)]; ring

/-- Bei d = √2·c ist das die halbe Summe der drei Massen. -/
theorem halbe_summe (c θ : ℝ) :
    3 * c ^ 2 = (amp c (√2 * c) θ 0 ^ 2 + amp c (√2 * c) θ 1 ^ 2 + amp c (√2 * c) θ 2 ^ 2) / 2 := by
  rw [quadratsumme, mul_pow, sq_sqrt (by norm_num)]; ring

/-- Mehr ist nicht farblos: Jede Größe F aus den drei Amplituden, die sich beim Farbwechsel nicht
    ändert, ist bei festem c und d durch die dreifache Phase schon festgelegt. -/
theorem farblos_nur_dreifach {α : Type*} (F : ℝ → ℝ → ℝ → α)
    (hF : ∀ x y z, F y z x = F x y z) (c d θ ψ : ℝ)
    (hc : cos (3 * θ) = cos (3 * ψ)) (hs : sin (3 * θ) = sin (3 * ψ)) :
    F (amp c d θ 0) (amp c d θ 1) (amp c d θ 2) = F (amp c d ψ 0) (amp c d ψ 1) (amp c d ψ 2) := by
  have hp : Function.Periodic
      (fun t => F (amp c d t 0) (amp c d t 1) (amp c d t 2)) (2 * π / 3) := by
    intro t
    obtain ⟨h0, h1, h2⟩ := farbe_weiter c d t
    simp only [h0, h1, h2]
    exact hF _ _ _
  obtain ⟨m, hm⟩ := Real.Angle.angle_eq_iff_two_pi_dvd_sub.mp (Real.Angle.cos_sin_inj hc hs)
  have h : θ = ψ + m * (2 * π / 3) := by linear_combination hm / 3
  have := (hp.int_mul m) ψ
  simp only at this
  rw [h]; exact this

/-- Dasselbe für N Farben: cos nθ bleibt beim Schritt θ → θ + 2π/N gleich genau für N ∣ n. -/
theorem unveraendert_N (N n : ℕ) (hN : 0 < N) :
    (∀ θ : ℝ, cos (n * (θ + 2 * π / N)) = cos (n * θ)) ↔ N ∣ n := by
  have hN0 : (N : ℝ) ≠ 0 := by exact_mod_cast hN.ne'
  constructor
  · intro h
    have h0 := h 0
    rw [zero_add, mul_zero, cos_zero, cos_eq_one_iff] at h0
    obtain ⟨k, hk⟩ := h0
    have h1 : ((N : ℝ) * k - n) * (2 * π) = 0 := by
      have : (N : ℝ) * (n * (2 * π / N)) = n * (2 * π) := by field_simp
      linear_combination (N : ℝ) * hk + this
    have h2 : ((N : ℝ) * k - n) = 0 := (mul_eq_zero.mp h1).resolve_right (by positivity)
    have h3 : (n : ℤ) = N * k := by
      have : (n : ℝ) = N * k := by linarith
      exact_mod_cast this
    exact Int.natCast_dvd_natCast.mp ⟨k, h3⟩
  · rintro ⟨m, rfl⟩ θ
    have h : ((N * m : ℕ) : ℝ) * (θ + 2 * π / N) = ((N * m : ℕ) : ℝ) * θ + m * (2 * π) := by
      push_cast; field_simp; ring
    rw [h, cos_add_nat_mul_two_pi]

/-- N gleichmäßig verteilte Phasen heben sich auf (N ≥ 2). -/
theorem phasen_heben_sich_auf (N : ℕ) (hN : 1 < N) (θ : ℝ) :
    ∑ k ∈ Finset.range N, cos (θ + 2 * π * k / N) = 0 := by
  have hN0 : N ≠ 0 := by omega
  have hz : IsPrimitiveRoot (Complex.exp (2 * π * Complex.I / N)) N :=
    Complex.isPrimitiveRoot_exp N hN0
  have hs := hz.geom_sum_eq_zero hN
  have hk : ∀ k : ℕ, Complex.exp (θ * Complex.I) * Complex.exp (2 * π * Complex.I / N) ^ k
      = Complex.exp (((θ + 2 * π * k / N : ℝ) : ℂ) * Complex.I) := by
    intro k
    rw [← Complex.exp_nat_mul, ← Complex.exp_add]
    congr 1; push_cast; ring
  have h : ∑ k ∈ Finset.range N, Complex.exp (((θ + 2 * π * k / N : ℝ) : ℂ) * Complex.I) = 0 := by
    rw [← Finset.sum_congr rfl (fun k _ => hk k), ← Finset.mul_sum, hs, mul_zero]
  have hr := congrArg Complex.re h
  rw [Complex.re_sum] at hr
  simpa only [Complex.exp_ofReal_mul_I_re, Complex.zero_re] using hr

/-- Das Gewicht des neutralen Anteils ist bei N Farben N·c²: Der Faktor drei ist die Zahl der
    Farben. -/
theorem neutrales_gewicht_N (N : ℕ) (hN : 1 < N) (c d θ : ℝ) :
    ((∑ k ∈ Finset.range N, (c + d * cos (θ + 2 * π * k / N))) / √N) ^ 2 = N * c ^ 2 := by
  have hN0 : (N : ℝ) ≠ 0 := by have : N ≠ 0 := by omega
                               exact_mod_cast this
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, phasen_heben_sich_auf N hN θ, div_pow,
    sq_sqrt (Nat.cast_nonneg N), Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  field_simp; ring

/-! ## 3. Das Produkt der Amplituden -/

/-- Das Produkt enthält die Phase nur als 3θ. -/
theorem produkt (c d θ : ℝ) :
    amp c d θ 0 * amp c d θ 1 * amp c d θ 2
      = c ^ 3 - 3 / 4 * c * d ^ 2 + d ^ 3 / 4 * cos (3 * θ) := by
  have h3 : √3 ^ 2 = 3 := sq_sqrt (by norm_num)
  have hs := sin_sq_add_cos_sq θ
  rw [amp0, amp1, amp2, cos_three_mul]
  linear_combination (-(c + d * cos θ) * d ^ 2 * sin θ ^ 2 / 4) * h3
    + (-(c + d * cos θ) * 3 * d ^ 2 / 4) * hs

/-- Geschlossene Form für bottom: Mit dem Grundwert 3M und der Phase 3θ ist
    √m_b = 2√(3M)·(1 + √(m_e·m_μ·m_τ/M³)). -/
theorem bottom_form (θ : ℝ) : a (3 * θ) 0 = 2 + 2 * (a θ 0 * a θ 1 * a θ 2) := by
  have h2 : √2 ^ 2 = 2 := sq_sqrt (by norm_num)
  have e : a θ 0 * a θ 1 * a θ 2 = amp 1 √2 θ 0 * amp 1 √2 θ 1 * amp 1 √2 θ 2 := rfl
  rw [e, produkt]
  simp only [a, cos_plus0]
  linear_combination (3 / 2 - √2 * cos (3 * θ) / 2) * h2

/-! ## 4. Zahlen zur Regel: Grundwert 3M, Phase 3·2/9 -/

/-- 3M = (m_e + m_μ + m_τ)/2 in MeV, Leptonmassen nach PDG 2024. -/
noncomputable def G : ℝ := (0.51099895069 + 105.6583755 + 1776.93) / 2

/-- 3M liegt 0,34 bis 0,35 % über der Protonmasse 938,27209 MeV. -/
theorem proton_abstand : (0.0034 : ℝ) < G / 938.27209 - 1 ∧ G / 938.27209 - 1 < 0.0035 := by
  unfold G; norm_num

lemma cos_zwei_drittel : (0.7858872607 : ℝ) < cos (2 / 3) ∧ cos (2 / 3) < 0.7858872608 := by
  obtain ⟨h1, h2⟩ := cos_schranken
  have e : cos (2 / 3) = 4 * cos (2 / 9) ^ 3 - 3 * cos (2 / 9) := by
    rw [← cos_three_mul]; norm_num
  have p1 : (0.975410085389 : ℝ) ^ 3 < cos (2 / 9) ^ 3 :=
    pow_lt_pow_left₀ h1 (by norm_num) (by norm_num)
  have p2 : cos (2 / 9) ^ 3 < (0.975410085390 : ℝ) ^ 3 :=
    pow_lt_pow_left₀ h2 (by linarith) (by norm_num)
  rw [e]; norm_num at p1 p2 ⊢; constructor <;> linarith

lemma sin_zwei_drittel : (0.6183698030 : ℝ) < sin (2 / 3) ∧ sin (2 / 3) < 0.6183698031 := by
  obtain ⟨h1, h2⟩ := sin_schranken
  have e : sin (2 / 3) = 3 * sin (2 / 9) - 4 * sin (2 / 9) ^ 3 := by
    rw [← sin_three_mul]; norm_num
  have p1 : (0.220397743456 : ℝ) ^ 3 < sin (2 / 9) ^ 3 :=
    pow_lt_pow_left₀ h1 (by norm_num) (by norm_num)
  have p2 : sin (2 / 9) ^ 3 < (0.220397743457 : ℝ) ^ 3 :=
    pow_lt_pow_left₀ h2 (by linarith) (by norm_num)
  rw [e]; norm_num at p1 p2 ⊢; constructor <;> linarith

/-- Schranken für bottom (k = 0), strange (k = 1) und charm (k = 2). -/
lemma q_schranken :
    (2.1114124 : ℝ) < a (2 / 3) 0 ∧ a (2 / 3) 0 < 2.1114125 ∧
    (-0.3130515 : ℝ) < a (2 / 3) 1 ∧ a (2 / 3) 1 < -0.3130514 ∧
    (1.2016390 : ℝ) < a (2 / 3) 2 ∧ a (2 / 3) 2 < 1.2016391 := by
  obtain ⟨c1, c2⟩ := cos_zwei_drittel
  obtain ⟨s1, s2⟩ := sin_zwei_drittel
  obtain ⟨u1, u2⟩ := sqrt2_schranken
  obtain ⟨v1, v2⟩ := sqrt3_schranken
  have p1 : (1.41421356237 * 0.7858872607 : ℝ) < √2 * cos (2 / 3) :=
    mul_lt_mul'' u1 c1 (by norm_num) (by norm_num)
  have p2 : √2 * cos (2 / 3) < 1.41421356238 * 0.7858872608 :=
    mul_lt_mul'' u2 c2 (by positivity) (by linarith)
  have q1 : (1.41421356237 * 1.73205080756 : ℝ) < √2 * √3 :=
    mul_lt_mul'' u1 v1 (by norm_num) (by norm_num)
  have q2 : √2 * √3 < 1.41421356238 * 1.73205080757 :=
    mul_lt_mul'' u2 v2 (by positivity) (by positivity)
  have r1 : (1.41421356237 * 1.73205080756 * 0.6183698030 : ℝ) < √2 * √3 * sin (2 / 3) :=
    mul_lt_mul'' q1 s1 (by norm_num) (by norm_num)
  have r2 : √2 * √3 * sin (2 / 3) < 1.41421356238 * 1.73205080757 * 0.6183698031 :=
    mul_lt_mul'' q2 s2 (by positivity) (by linarith)
  have e0 : a (2 / 3) 0 = 1 + √2 * cos (2 / 3) := by simp only [a, cos_plus0]
  have e1 : a (2 / 3) 1 = 1 - √2 * cos (2 / 3) / 2 - √2 * √3 * sin (2 / 3) / 2 := by
    simp only [a, cos_plus1]; ring
  have e2 : a (2 / 3) 2 = 1 - √2 * cos (2 / 3) / 2 + √2 * √3 * sin (2 / 3) / 2 := by
    simp only [a, cos_plus2]; ring
  rw [e0, e1, e2]
  norm_num at p1 p2 r1 r2
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- Das Minuszeichen bei strange kommt aus der Formel und wird nicht gewählt. -/
theorem strange_negativ : a (2 / 3) 1 < 0 ∧ 0 < a (2 / 3) 2 ∧ 0 < a (2 / 3) 0 := by
  obtain ⟨b1, -, -, s2, c1, -⟩ := q_schranken
  exact ⟨by linarith, by linarith, by linarith⟩

/-- Massen in MeV: strange, charm, bottom. -/
theorem massen :
    (92.2 < G * a (2 / 3) 1 ^ 2 ∧ G * a (2 / 3) 1 ^ 2 < 92.3) ∧
    (1359 < G * a (2 / 3) 2 ^ 2 ∧ G * a (2 / 3) 2 ^ 2 < 1360) ∧
    (4197 < G * a (2 / 3) 0 ^ 2 ∧ G * a (2 / 3) 0 ^ 2 < 4198) := by
  obtain ⟨b1, b2, s1, s2, c1, c2⟩ := q_schranken
  unfold G
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩ <;> nlinarith

/-- Charm: Der Messwert 1273,0 ± 4,6 MeV liegt mehr als zehn Standardabweichungen darunter. -/
theorem charm_ausserhalb : 1273.0 + 10 * 4.6 < G * a (2 / 3) 2 ^ 2 := by
  have := massen.2.1.1; norm_num at this ⊢; linarith

/-! ## 5. Strange und Top als die beiden Lösungen zu charm und bottom -/

/-- Koide-Bedingung für drei Wurzeln aus Massen, mit Vorzeichen. -/
def Koide (x y z : ℝ) : Prop := 3 * (x ^ 2 + y ^ 2 + z ^ 2) = 2 * (x + y + z) ^ 2

theorem koide_gdw_Q (x y z : ℝ) (h : x + y + z ≠ 0) : Koide x y z ↔ Q x y z = 2 / 3 := by
  unfold Koide ZirkulantKoide.Q
  rw [div_eq_div_iff (pow_ne_zero 2 h) (by norm_num)]
  constructor <;> intro h' <;> linarith

/-- Zu festen x, y gibt es neben z genau eine weitere Lösung, 4(x + y) − z. -/
theorem zwei_loesungen (x y z w : ℝ) (h : Koide x y z) :
    Koide x y w ↔ w = z ∨ w = 4 * (x + y) - z := by
  unfold Koide at *
  constructor
  · intro hw
    have h1 : (w - z) * (w - (4 * (x + y) - z)) = 0 := by linear_combination hw - h
    rcases mul_eq_zero.mp h1 with h2 | h2
    · left; linarith
    · right; linarith
  · rintro (rfl | rfl)
    · exact h
    · linear_combination h

/-- Beide Lösungen ausgeschrieben. -/
theorem loesungen (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    Koide x y z ↔ z = 2 * (x + y) + √(3 * (x ^ 2 + y ^ 2 + 4 * x * y)) ∨
      z = 2 * (x + y) - √(3 * (x ^ 2 + y ^ 2 + 4 * x * y)) := by
  have hr : √(3 * (x ^ 2 + y ^ 2 + 4 * x * y)) ^ 2 = 3 * (x ^ 2 + y ^ 2 + 4 * x * y) :=
    sq_sqrt (by positivity)
  set r := √(3 * (x ^ 2 + y ^ 2 + 4 * x * y))
  unfold Koide
  constructor
  · intro h
    have h1 : (z - (2 * (x + y) + r)) * (z - (2 * (x + y) - r)) = 0 := by
      linear_combination h - hr
    rcases mul_eq_zero.mp h1 with h2 | h2
    · left; linarith
    · right; linarith
  · rintro (rfl | rfl) <;> linear_combination hr

/-- Das Tripel (charm, bottom, strange) der Regel erfüllt die Bedingung, für jede Phase. -/
theorem koide_regel (θ : ℝ) : Koide (a θ 2) (a θ 0) (a θ 1) := by
  unfold Koide
  have h1 := GoldeneGewichte.summe_a θ
  have h2 := GoldeneGewichte.summe_a_quadrat θ
  have e1 : a θ 2 + a θ 0 + a θ 1 = 3 := by linarith
  have e2 : a θ 2 ^ 2 + a θ 0 ^ 2 + a θ 1 ^ 2 = 6 := by linarith
  rw [e1, e2]; norm_num

/-- Die zweite Lösung zu charm und bottom ist das Top: zwischen 173,2 und 173,3 GeV. -/
theorem top :
    Koide (a (2 / 3) 2) (a (2 / 3) 0) (4 * (a (2 / 3) 2 + a (2 / 3) 0) - a (2 / 3) 1) ∧
      173200 < G * (4 * (a (2 / 3) 2 + a (2 / 3) 0) - a (2 / 3) 1) ^ 2 ∧
      G * (4 * (a (2 / 3) 2 + a (2 / 3) 0) - a (2 / 3) 1) ^ 2 < 173300 := by
  refine ⟨(zwei_loesungen _ _ _ _ (koide_regel (2 / 3))).mpr (Or.inr rfl), ?_⟩
  obtain ⟨b1, b2, s1, s2, c1, c2⟩ := q_schranken
  set t := 4 * (a (2 / 3) 2 + a (2 / 3) 0) - a (2 / 3) 1 with ht
  have t1 : (13.565257 : ℝ) - 0.000001 < t := by rw [ht]; linarith
  have t2 : t < 13.565257 + 0.000001 := by rw [ht]; linarith
  unfold G
  constructor <;> nlinarith

/-- Dieselbe Gleichung zu charm und strange (beide Wurzeln positiv) gibt kein up-Quark: Ihre
    Lösungen liegen unter 0,04 MeV und über 1900 MeV, gemessen sind 2,16 MeV. -/
theorem up_kommt_nicht_heraus (z : ℝ) (h : Koide (a (2 / 3) 2) (-a (2 / 3) 1) z) :
    G * z ^ 2 < 0.04 ∨ 1900 < G * z ^ 2 := by
  obtain ⟨-, -, s1, s2, c1, c2⟩ := q_schranken
  have hx : 0 < a (2 / 3) 2 := by linarith
  have hy : 0 < -a (2 / 3) 1 := by linarith
  set x := a (2 / 3) 2
  set y := -a (2 / 3) 1 with hy'
  have y1 : (0.3130514 : ℝ) < y := by linarith
  have y2 : y < 0.3130515 := by linarith
  have m1 : (1.2016390 * 0.3130514 : ℝ) < x * y := mul_lt_mul'' c1 y1 (by norm_num) (by norm_num)
  have m2 : x * y < 1.2016391 * 0.3130515 := mul_lt_mul'' c2 y2 hx.le hy.le
  have xx1 := pow_lt_pow_left₀ c1 (by norm_num) two_ne_zero
  have xx2 := pow_lt_pow_left₀ c2 hx.le two_ne_zero
  have yy1 := pow_lt_pow_left₀ y1 (by norm_num) two_ne_zero
  have yy2 := pow_lt_pow_left₀ y2 hy.le two_ne_zero
  have r1 : (3.02321 : ℝ) < √(3 * (x ^ 2 + y ^ 2 + 4 * x * y)) := by
    rw [lt_sqrt (by norm_num)]; norm_num at m1 xx1 yy1 ⊢; linarith
  have r2 : √(3 * (x ^ 2 + y ^ 2 + 4 * x * y)) < 3.02323 := by
    rw [sqrt_lt' (by norm_num)]; norm_num at m2 xx2 yy2 ⊢; linarith
  have hG : G = 941.549687225345 := by unfold G; norm_num
  rcases (loesungen x y z hx.le hy.le).mp h with h' | h'
  · right
    have z1 : (6.05 : ℝ) < z := by rw [h']; norm_num at c1 y1 r1 ⊢; linarith
    have q1 := pow_lt_pow_left₀ z1 (by norm_num) two_ne_zero
    rw [hG]; norm_num at q1 ⊢; linarith
  · left
    have z1 : (0.0061 : ℝ) < z := by rw [h']; norm_num at c1 y1 r2 ⊢; linarith
    have z2 : z < 0.0062 := by rw [h']; norm_num at c2 y2 r1 ⊢; linarith
    have q2 := pow_lt_pow_left₀ z2 (by linarith) two_ne_zero
    rw [hG]; norm_num at q2 ⊢; linarith

/-! ## 6. Die Leiter aus Dok. 006 und 189 -/

/-- Mit den Vorfaktoren 2 und 3/2 der Leiter für charm und bottom (m = r·ξ^p·v, p = 2/3 und 1/2,
    v = 246220 MeV) liegt die eine Lösung bei −√m mit 84 < m < 86 MeV (strange, gemessen 93,5)
    und die andere bei 171,2 < m < 171,3 GeV (Top). x und y sind die Wurzeln aus den Massen von
    charm und bottom. -/
theorem leiter (x y z : ℝ) (hx : 0 < x) (hy : 0 < y)
    (hc : (x ^ 2) ^ 3 = (2 * 246220) ^ 3 * (4 / 30000) ^ 2)
    (hb : (y ^ 2) ^ 2 = (3 / 2 * 246220) ^ 2 * (4 / 30000)) (hK : Koide x y z) :
    (171200 < z ^ 2 ∧ z ^ 2 < 171300 ∧ 0 < z) ∨ (84 < z ^ 2 ∧ z ^ 2 < 86 ∧ z < 0) := by
  have x1 : (1285.22 : ℝ) < x ^ 2 := by
    by_contra h
    have h1 := pow_le_pow_left₀ (by positivity) (not_lt.mp h) 3
    rw [hc] at h1; norm_num at h1
  have x2 : x ^ 2 < 1285.23 := by
    by_contra h
    have h1 := pow_le_pow_left₀ (by norm_num) (not_lt.mp h) 3
    rw [hc] at h1; norm_num at h1
  have y1 : (4264.65 : ℝ) < y ^ 2 := by
    by_contra h
    have h1 := pow_le_pow_left₀ (by positivity) (not_lt.mp h) 2
    rw [hb] at h1; norm_num at h1
  have y2 : y ^ 2 < 4264.66 := by
    by_contra h
    have h1 := pow_le_pow_left₀ (by norm_num) (not_lt.mp h) 2
    rw [hb] at h1; norm_num at h1
  have a1 : (35.8498 : ℝ) < x :=
    lt_of_pow_lt_pow_left₀ 2 hx.le (lt_trans (by norm_num) x1)
  have a2 : x < 35.8503 := lt_of_pow_lt_pow_left₀ 2 (by norm_num) (x2.trans (by norm_num))
  have b1 : (65.3041 : ℝ) < y :=
    lt_of_pow_lt_pow_left₀ 2 hy.le (lt_trans (by norm_num) y1)
  have b2 : y < 65.3045 := lt_of_pow_lt_pow_left₀ 2 (by norm_num) (y2.trans (by norm_num))
  have m1 : (35.8498 * 65.3041 : ℝ) < x * y := mul_lt_mul'' a1 b1 (by norm_num) (by norm_num)
  have m2 : x * y < 35.8503 * 65.3045 := mul_lt_mul'' a2 b2 hx.le hy.le
  have r1 : (211.52 : ℝ) < √(3 * (x ^ 2 + y ^ 2 + 4 * x * y)) := by
    rw [lt_sqrt (by norm_num)]; norm_num at m1 x1 y1 ⊢; linarith
  have r2 : √(3 * (x ^ 2 + y ^ 2 + 4 * x * y)) < 211.53 := by
    rw [sqrt_lt' (by norm_num)]; norm_num at m2 x2 y2 ⊢; linarith
  rcases (loesungen x y z hx.le hy.le).mp hK with h | h
  · left
    have z1 : (413.82 : ℝ) < z := by rw [h]; norm_num at a1 b1 r1 ⊢; linarith
    have z2 : z < 413.85 := by rw [h]; norm_num at a2 b2 r2 ⊢; linarith
    have q1 := pow_lt_pow_left₀ z1 (by norm_num) two_ne_zero
    have q2 := pow_lt_pow_left₀ z2 (by linarith) two_ne_zero
    norm_num at q1 q2
    exact ⟨by linarith, by linarith, by linarith⟩
  · right
    have z1 : (9.20 : ℝ) < -z := by rw [h]; norm_num at a2 b2 r1 ⊢; linarith
    have z2 : -z < 9.23 := by rw [h]; norm_num at a1 b1 r2 ⊢; linarith
    have q1 := pow_lt_pow_left₀ z1 (by norm_num) two_ne_zero
    have q2 := pow_lt_pow_left₀ z2 (by linarith) two_ne_zero
    rw [neg_sq] at q1 q2
    norm_num at q1 q2
    exact ⟨by linarith, by linarith, by linarith⟩

/-- Der Ansatz r = n_φ²/(n_θ·3) für die Quark-Vorfaktoren (Dok. 189) schränkt nichts ein: Jede
    positive rationale Zahl hat diese Form. -/
theorem ansatz_ohne_einschraenkung (r : ℚ) (hr : 0 < r) :
    ∃ nφ nθ : ℕ, 0 < nθ ∧ r = (nφ : ℚ) ^ 2 / (nθ * 3) := by
  have hn : 0 < r.num := Rat.num_pos.mpr hr
  have hN : (r.num.toNat : ℤ) = r.num := Int.toNat_of_nonneg hn.le
  have hNq : ((r.num.toNat : ℕ) : ℚ) = (r.num : ℚ) := by exact_mod_cast hN
  have hNpos : 0 < r.num.toNat := by omega
  have hd : (r.den : ℚ) ≠ 0 := by exact_mod_cast r.den_nz
  have hnq : (r.num : ℚ) ≠ 0 := by exact_mod_cast hn.ne'
  refine ⟨3 * r.num.toNat, 3 * r.num.toNat * r.den, by have := r.den_pos; positivity, ?_⟩
  push_cast
  rw [hNq]
  have h : r = (r.num : ℚ) / r.den := (Rat.num_div_den r).symm
  conv_lhs => rw [h]
  field_simp
  ring

/-- Vorfaktoren, die aus der Regel folgen, geteilt durch die Werte 26/9, 2, 3/2 und 1/28 der Leiter:
    strange 2 bis 3 % darunter, charm 5 bis 6 % darüber, bottom 1 bis 2 % darunter, Top bis 1 %
    darüber. y und w stehen für ξ^{1/3} und ξ^{1/2}. -/
theorem vorfaktoren (y w : ℝ) (hy : 0 < y) (hw : 0 < w) (h3 : y ^ 3 = 4 / 30000)
    (h2 : w ^ 2 = 4 / 30000) :
    let t := 4 * (a (2 / 3) 2 + a (2 / 3) 0) - a (2 / 3) 1
    (0.97 * (26 / 9) < G * a (2 / 3) 1 ^ 2 / (246220 * (4 / 30000)) ∧
      G * a (2 / 3) 1 ^ 2 / (246220 * (4 / 30000)) < 0.98 * (26 / 9)) ∧
    (1.05 * 2 < G * a (2 / 3) 2 ^ 2 / (246220 * y ^ 2) ∧
      G * a (2 / 3) 2 ^ 2 / (246220 * y ^ 2) < 1.06 * 2) ∧
    (0.98 * (3 / 2) < G * a (2 / 3) 0 ^ 2 / (246220 * w) ∧
      G * a (2 / 3) 0 ^ 2 / (246220 * w) < 0.99 * (3 / 2)) ∧
    (1.00 * (1 / 28) < G * t ^ 2 * y / 246220 ∧ G * t ^ 2 * y / 246220 < 1.01 * (1 / 28)) := by
  intro t
  have y1 : (0.05108 : ℝ) < y := by
    by_contra h
    have := pow_le_pow_left₀ hy.le (not_lt.mp h) 3
    rw [h3] at this; norm_num at this
  have y2 : y < 0.05109 := by
    by_contra h
    have := pow_le_pow_left₀ (by norm_num) (not_lt.mp h) 3
    rw [h3] at this; norm_num at this
  have w1 : (0.011547 : ℝ) < w := by
    by_contra h
    have := pow_le_pow_left₀ hw.le (not_lt.mp h) 2
    rw [h2] at this; norm_num at this
  have w2 : w < 0.011548 := by
    by_contra h
    have := pow_le_pow_left₀ (by norm_num) (not_lt.mp h) 2
    rw [h2] at this; norm_num at this
  obtain ⟨⟨s1, s2⟩, ⟨c1, c2⟩, ⟨b1, b2⟩⟩ := massen
  obtain ⟨-, t1, t2⟩ := top
  have yy1 : (0.05108 : ℝ) ^ 2 < y ^ 2 := pow_lt_pow_left₀ y1 (by norm_num) (by norm_num)
  have yy2 : y ^ 2 < (0.05109 : ℝ) ^ 2 := pow_lt_pow_left₀ y2 hy.le (by norm_num)
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · rw [lt_div_iff₀ (by norm_num)]; norm_num at s1 ⊢; linarith
  · rw [div_lt_iff₀ (by norm_num)]; norm_num at s2 ⊢; linarith
  · rw [lt_div_iff₀ (by positivity)]; norm_num at yy2 ⊢; linarith
  · rw [div_lt_iff₀ (by positivity)]; norm_num at yy1 ⊢; linarith
  · rw [lt_div_iff₀ (by positivity)]; norm_num at w2 ⊢; linarith
  · rw [div_lt_iff₀ (by positivity)]; norm_num at w1 ⊢; linarith
  · rw [lt_div_iff₀ (by norm_num)]
    have : 173200 * 0.05108 < G * t ^ 2 * y := mul_lt_mul'' t1 y1 (by norm_num) (by norm_num)
    norm_num at this ⊢; linarith
  · rw [div_lt_iff₀ (by norm_num)]
    have h0 : 0 ≤ G * t ^ 2 := mul_nonneg (by unfold G; norm_num) (sq_nonneg t)
    have : G * t ^ 2 * y < 173300 * 0.05109 := mul_lt_mul'' t2 y2 h0 hy.le
    norm_num at this ⊢; linarith

/-! ## 7. Quarks gleicher Ladung -/

/-- (d, s, b): Für alle Massen in diesen Bereichen (MeV) ist Q > 0,71, also nicht 2/3. -/
theorem gleiche_ladung_unten (d s b : ℝ) (hd1 : 4.5 ≤ d) (hd2 : d ≤ 4.9) (hs1 : 91 ≤ s)
    (hs2 : s ≤ 96) (hb1 : 4160 ≤ b) (hb2 : b ≤ 4210) : 0.71 < Q √d √s √b := by
  have r1 : √d ≤ 2.22 := by rw [sqrt_le_left (by norm_num)]; norm_num at *; linarith
  have r2 : √s ≤ 9.80 := by rw [sqrt_le_left (by norm_num)]; norm_num at *; linarith
  have r3 : √b ≤ 64.89 := by rw [sqrt_le_left (by norm_num)]; norm_num at *; linarith
  have p1 : 0 < √d := sqrt_pos.mpr (by linarith)
  have p2 : 0 < √s := sqrt_pos.mpr (by linarith)
  have p3 : 0 < √b := sqrt_pos.mpr (by linarith)
  unfold ZirkulantKoide.Q
  rw [sq_sqrt (by linarith), sq_sqrt (by linarith), sq_sqrt (by linarith),
    lt_div_iff₀ (by positivity)]
  have h : (√d + √s + √b) ^ 2 ≤ (2.22 + 9.80 + 64.89) ^ 2 :=
    pow_le_pow_left₀ (by positivity) (by linarith) 2
  norm_num at h ⊢; linarith

/-- (u, c, t): Für alle Massen in diesen Bereichen (MeV) ist Q > 0,83, also nicht 2/3. -/
theorem gleiche_ladung_oben (u c t : ℝ) (hu1 : 1.9 ≤ u) (hu2 : u ≤ 2.4) (hc1 : 1255 ≤ c)
    (hc2 : c ≤ 1291) (ht1 : 171000 ≤ t) (ht2 : t ≤ 174000) : 0.83 < Q √u √c √t := by
  have r1 : √u ≤ 1.55 := by rw [sqrt_le_left (by norm_num)]; norm_num at *; linarith
  have r2 : √c ≤ 35.94 := by rw [sqrt_le_left (by norm_num)]; norm_num at *; linarith
  have r3 : √t ≤ 417.14 := by rw [sqrt_le_left (by norm_num)]; norm_num at *; linarith
  have p1 : 0 < √u := sqrt_pos.mpr (by linarith)
  have p2 : 0 < √c := sqrt_pos.mpr (by linarith)
  have p3 : 0 < √t := sqrt_pos.mpr (by linarith)
  unfold ZirkulantKoide.Q
  rw [sq_sqrt (by linarith), sq_sqrt (by linarith), sq_sqrt (by linarith),
    lt_div_iff₀ (by positivity)]
  have h : (√u + √c + √t) ^ 2 ≤ (1.55 + 35.94 + 417.14) ^ 2 :=
    pow_le_pow_left₀ (by positivity) (by linarith) 2
  norm_num at h ⊢; linarith

/-! ## 8. Größe des Protons -/

/-- Energie der Stränge (A/r) und des Felds, das sie zusammenhält (B·r³). -/
noncomputable def E (A B r : ℝ) : ℝ := A / r + B * r ^ 3

theorem ableitung (A B r : ℝ) (hr : r ≠ 0) :
    HasDerivAt (E A B) (-A / r ^ 2 + 3 * B * r ^ 2) r := by
  have h1 : HasDerivAt (fun x : ℝ => A / x) (-A / r ^ 2) r := by
    have := (hasDerivAt_inv hr).const_mul A
    convert this using 1
    field_simp
  have h2 : HasDerivAt (fun x : ℝ => B * x ^ 3) (3 * B * r ^ 2) r := by
    have := (hasDerivAt_pow 3 r).const_mul B
    convert this using 1
    push_cast; ring
  exact h1.add h2

/-- Gleichgewicht heißt A = 3B·R⁴. -/
theorem gleichgewicht_gdw (A B R : ℝ) (hR : 0 < R) :
    -A / R ^ 2 + 3 * B * R ^ 2 = 0 ↔ A = 3 * B * R ^ 4 := by
  have h : -A / R ^ 2 + 3 * B * R ^ 2 = (3 * B * R ^ 4 - A) / R ^ 2 := by field_simp; ring
  rw [h, div_eq_zero_iff]
  constructor
  · rintro (h1 | h1)
    · linarith
    · exact absurd h1 (by positivity)
  · intro h1; left; linarith

/-- Im Gleichgewicht trägt das Feld ein Viertel des Ganzen, die Stränge tragen drei Viertel. -/
theorem ein_viertel (A B R : ℝ) (hR : 0 < R) (h : A = 3 * B * R ^ 4) :
    B * R ^ 3 = E A B R / 4 ∧ A / R = 3 * E A B R / 4 := by
  unfold E; rw [h]; constructor <;> (field_simp; ring)

/-- Es ist das Minimum der Energie über alle Größen. -/
theorem minimum (A B R r : ℝ) (hB : 0 ≤ B) (hR : 0 < R) (hr : 0 < r) (h : A = 3 * B * R ^ 4) :
    E A B R ≤ E A B r := by
  have e : E A B r - E A B R = B / r * ((r - R) ^ 2 * (r ^ 2 + 2 * r * R + 3 * R ^ 2)) := by
    unfold E; rw [h]; field_simp; ring
  have : 0 ≤ B / r * ((r - R) ^ 2 * (r ^ 2 + 2 * r * R + 3 * R ^ 2)) := by positivity
  linarith

/-- n Stränge zu je k/R: R ist das 4n/3-Fache von k/E. -/
theorem groesse (n k B R : ℝ) (hn : 0 < n) (hk : 0 < k) (hR : 0 < R) (hB : 0 ≤ B)
    (h : n * k = 3 * B * R ^ 4) : R = 4 * n / 3 * (k / E (n * k) B R) := by
  have hE : 0 < E (n * k) B R := by unfold E; positivity
  have h4 := (ein_viertel (n * k) B R hR h).2
  have h5 : n * k = 3 * E (n * k) B R / 4 * R := by rw [← h4]; field_simp
  rw [mul_div_assoc', eq_div_iff hE.ne']
  linear_combination (-4 / 3) * h5

/-- Drei Stränge: das Vierfache von k/E, mit k = ħc also das Vierfache von ħ/(mc). -/
theorem drei_straenge (k B R : ℝ) (hk : 0 < k) (hR : 0 < R) (hB : 0 ≤ B)
    (h : 3 * k = 3 * B * R ^ 4) : R = 4 * (k / E (3 * k) B R) := by
  have := groesse 3 k B R (by norm_num) hk hR hB h
  linarith

/-- 4ħ/(m_p·c) liegt zwischen 0,8412 und 0,8413 fm (ħc = 197,3269804 MeV fm). -/
theorem proton_groesse :
    (0.8412 : ℝ) < 4 * 197.3269804 / 938.27209 ∧ (4 : ℝ) * 197.3269804 / 938.27209 < 0.8413 := by
  norm_num

/-! ## 9. Λ_QCD steht nicht auf der Leiter -/

/-- exp(−k·x^{−1/4}) ist für k ≠ 0 keine Potenz C·x^p; die drei Stellen 1, 16 und 256 genügen.
    Deshalb findet sich zu Λ_QCD kein Exponent (Dok. 421, 372). -/
theorem lambda_keine_potenz (k C p : ℝ) (hk : k ≠ 0) :
    ¬ ∀ x : ℝ, 0 < x → exp (-k * x ^ (-(1 / 4) : ℝ)) = C * x ^ p := by
  intro h
  have h1 := h 1 one_pos
  have h2 := h 16 (by norm_num)
  have h3 := h 256 (by norm_num)
  have e2 : (16 : ℝ) ^ (-(1 / 4) : ℝ) = 1 / 2 := by
    rw [show (16 : ℝ) = 2 ^ (4 : ℝ) by norm_num, ← rpow_mul (by norm_num)]
    norm_num [rpow_neg_one]
  have e3 : (256 : ℝ) ^ (-(1 / 4) : ℝ) = 1 / 4 := by
    rw [show (256 : ℝ) = 4 ^ (4 : ℝ) by norm_num, ← rpow_mul (by norm_num)]
    norm_num [rpow_neg_one]
  have e4 : (256 : ℝ) ^ p = 16 ^ p * 16 ^ p := by
    rw [← mul_rpow (by norm_num) (by norm_num)]; norm_num
  rw [one_rpow, one_rpow, mul_one, mul_one] at h1
  rw [e2] at h2
  rw [e3, e4] at h3
  -- (C·16^p)² = C·(C·16^p·16^p): exp(−k) = exp(−5k/4)
  have h4 : exp (-k * (1 / 2)) * exp (-k * (1 / 2)) = exp (-k) * exp (-k * (1 / 4)) := by
    rw [h1, h2, h3]; ring
  rw [← exp_add, ← exp_add, exp_eq_exp] at h4
  exact hk (by linarith)

end FfgftMathlib.Quarks
