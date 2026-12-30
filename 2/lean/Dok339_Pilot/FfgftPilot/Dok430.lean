/-
  Dok. 430 — Die gemeinsame Wirkung: der Tausch von Masse und Zeit (Satz 5) und das Vorzeichen von
  Dichte plus Druck (Satz 6)

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Satz 5, in jedem kommutativen Ring mit einer Ableitung: Ist (y')² = c₀ + c₁y + c₂y² + c₃y³ + c₄y⁴
    und b = 1/y, so gilt für b dieselbe Gleichung mit cₖ und c₄₋ₖ vertauscht. Zu cₖ gehört w = (1 − k)/3,
    und der Tausch ist w → −w − 2/3.
  * Wann er eine Symmetrie des Verlaufs ist: genau dann, wenn c₀ = c₄ und c₁ = c₃ ist (in jedem
    geordneten Körper).
  * Eine Symmetrie der Wirkung ist er nicht: Der Unterschied −6(a')² + 6((1/a)')² ist für keine Funktion
    W ein Randterm, also nie die Ableitung von W(a). Für ruhende Massen ist der Tausch U → −U eine
    Symmetrie, mit dem Lauf nur, wenn ∇u·∇U = 0 ist.
  * Gleichung (430c2), das gemischte Glied x(1 − y)²/y = x/y − 2x + xy und warum c₂ für x > 1/4 negativ
    ist; Einsteins ruhender Raum verlangt c₀ = c₄ = 1/2.
  * Satz 6: Für die Dichte c₂/y² + c₃/y + c₄ ist −⅓·a·dρ/da = ⅓·(2c₂/y² + c₃/y). Mit c₂ < 0 und c₃ > 0
    ist das genau für y < 2|c₂|/c₃ negativ, und dort ist es nie ein Quadrat: Ein Feld mit gewöhnlicher
    Bewegungsenergie kann den Stoff nicht tragen.

  Nicht Gegenstand des Beweises: die Wirkung (430S) selbst (Satz 1) und die Gleichungen, die aus ihr
  folgen (Satz 2 bis 4); dass Dichte plus Druck gleich −⅓·a·dρ/da ist (Erhaltung der Energie); dass
  Dichte plus Druck bei einem Feld das Doppelte der Bewegungsenergie ist; und die gemessenen Zahlen.
-/
import FfgftPilot.Ordnung

namespace FfgftPilot.Dok430
open Lean.Grind FfgftPilot.Ordnung
set_option grind.warning false

section
variable {α : Type} [CommRing α]

/-- Eine Ableitung nach der Zeit: Summenregel und Produktregel. -/
structure Ableitung (d : α → α) : Prop where
  plus : ∀ x y, d (x + y) = d x + d y
  mal : ∀ x y, d (x * y) = d x * y + x * d y

/-- Die Ableitung der Eins ist null. -/
theorem Ableitung.eins {d : α → α} (h : Ableitung d) : d 1 = 0 := by
  have h1 := h.mal 1 1
  rw [CommRing.mul_one, CommRing.mul_one, CommRing.one_mul] at h1
  generalize d 1 = x at *
  grind +ring

/-- Ableitung des Kehrwerts: Ist y·b = 1, so ist b' = −b²·y'. -/
theorem Ableitung.kehrwert {d : α → α} (h : Ableitung d) (y b : α) (hb : y * b = 1) :
    d b = -(b * b * d y) := by
  have h1 := h.mal y b
  rw [hb, h.eins] at h1
  generalize d y = p at *
  generalize d b = q at *
  have h2 : q = q * (y * b) := by rw [hb, CommRing.mul_one]
  have h3 : q * (y * b) = b * (p * b + y * q) - b * b * p := by clear h1 h2 hb; grind +ring
  rw [h2, h3, ← h1]
  clear h1 h2 h3 hb
  grind +ring

/-! ## Satz 5: Der Tausch von Masse und Zeit -/

/-- Die rechte Seite von Gleichung (430poly). -/
def P (c0 c1 c2 c3 c4 y : α) : α :=
  c0 + c1 * y + c2 * (y * y) + c3 * (y * y * y) + c4 * (y * y * y * y)

/-- Satz 5: y = m/m* erfülle (y')² = c₀ + c₁y + c₂y² + c₃y³ + c₄y⁴ (Zeit in Einheiten von R*/c). Dann
    erfüllt b = 1/y, das ist die Zeit T̃ in Einheiten von 1/m*, dieselbe Gleichung mit cₖ und c₄₋ₖ
    vertauscht. -/
theorem Satz5_Tausch (d : α → α) (h : Ableitung d) (c0 c1 c2 c3 c4 y b : α) (hb : y * b = 1)
    (lauf : d y * d y = P c0 c1 c2 c3 c4 y) : d b * d b = P c4 c3 c2 c1 c0 b := by
  rw [h.kehrwert y b hb]
  have e1 : -(b * b * d y) * -(b * b * d y) = b * b * (b * b) * (d y * d y) := by
    generalize d y = p
    clear lauf hb
    grind +ring
  rw [e1, lauf]
  -- b⁴·yᵏ = b⁴⁻ᵏ
  have k1 : b * b * (b * b) * y = b * b * b := by
    have : b * b * (b * b) * y = b * b * b * (y * b) := by clear lauf hb e1; grind +ring
    rw [this, hb, CommRing.mul_one]
  have k2 : b * b * (b * b) * (y * y) = b * b := by
    have : b * b * (b * b) * (y * y) = b * b * (y * b) * (y * b) := by clear lauf hb e1 k1; grind +ring
    rw [this, hb, CommRing.mul_one, CommRing.mul_one]
  have k3 : b * b * (b * b) * (y * y * y) = b := by
    have : b * b * (b * b) * (y * y * y) = b * (y * b) * (y * b) * (y * b) := by
      clear lauf hb e1 k1 k2; grind +ring
    rw [this, hb, CommRing.mul_one, CommRing.mul_one, CommRing.mul_one]
  have k4 : b * b * (b * b) * (y * y * y * y) = 1 := by
    have : b * b * (b * b) * (y * y * y * y) = (y * b) * (y * b) * (y * b) * (y * b) := by
      clear lauf hb e1 k1 k2 k3; grind +ring
    rw [this, hb, CommRing.mul_one, CommRing.mul_one, CommRing.mul_one]
  have e2 : b * b * (b * b) * P c0 c1 c2 c3 c4 y = c0 * (b * b * (b * b)) +
      c1 * (b * b * (b * b) * y) + c2 * (b * b * (b * b) * (y * y)) +
      c3 * (b * b * (b * b) * (y * y * y)) + c4 * (b * b * (b * b) * (y * y * y * y)) := by
    unfold P
    clear lauf hb e1 k1 k2 k3 k4
    grind +ring
  rw [e2, k1, k2, k3, k4]
  unfold P
  clear lauf hb e1 e2 k1 k2 k3 k4
  grind +ring

/-- In der Schreibweise des Dokuments ist y = e^u, also y' = y·u'. Der Tausch ist dann u → −u: Aus
    y' = y·u' wird b' = b·(−u'). -/
theorem Satz5_u (d : α → α) (h : Ableitung d) (y b us : α) (hb : y * b = 1) (hu : d y = y * us) :
    d b = b * -us := by
  rw [h.kehrwert y b hb, hu]
  have : b * b * (y * us) = b * (y * b) * us := by clear hu hb; grind +ring
  rw [this, hb]
  clear hu hb this
  grind +ring

/-- Zu cₖ gehört w = (1 − k)/3: Eine Dichte ∝ y^(−3(1+w)) gibt in (u')² ∝ ρ·y² die Potenz y^(k−2). Der
    Tausch k → 4 − k ist w → −w − 2/3. Alles steht mit 3 malgenommen, v = 3w. -/
theorem Satz5_w (k v : Int) : (-3 - v + 2 = k - 2 ↔ v = 1 - k) ∧
    (v = 1 - k → 1 - (4 - k) = -v - 2) := by omega

/-- Die fünf Glieder: Licht (w = 1/3) tauscht mit dem konstanten Glied (−1), Materie (0) mit ihrem
    Spiegelbild (−2/3), und das Glied ohne Partner (−1/3) geht in sich über. -/
theorem Satz5_Paare : [0, 1, 2, 3, 4].map (fun k : Int => (1 - k, 1 - (4 - k))) =
    [(1, -3), (0, -2), (-1, -1), (-2, 0), (-3, 1)] := by decide

end

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Im geordneten Ring ist ein Produkt nur null, wenn ein Faktor null ist. -/
theorem ohne_Nullteiler (a b : K) (h : a * b = 0) : a = 0 ∨ b = 0 := by
  have neg : ∀ x : K, x < 0 → 0 < -x := by
    intro x hx
    have := sub_pos.2 hx
    rwa [CommRing.sub_eq_add_neg, CommRing.zero_add] at this
  have nn := Geordnet.nicht_selbst (0 : K)
  rcases Geordnet.vergleich a 0 with ha | ha | ha
  · rcases Geordnet.vergleich b 0 with hb | hb | hb
    · have h1 := Geordnet.mal _ _ (neg a ha) (neg b hb)
      rw [CommRing.neg_mul, CommRing.mul_neg, CommRing.neg_neg, h] at h1
      exact absurd h1 nn
    · exact Or.inr hb
    · have h1 := Geordnet.mal _ _ (neg a ha) hb
      rw [CommRing.neg_mul, h, CommRing.neg_zero] at h1
      exact absurd h1 nn
  · exact Or.inl ha
  · rcases Geordnet.vergleich b 0 with hb | hb | hb
    · have h1 := Geordnet.mal _ _ ha (neg b hb)
      rw [CommRing.mul_neg, h, CommRing.neg_zero] at h1
      exact absurd h1 nn
    · exact Or.inr hb
    · have h1 := Geordnet.mal _ _ ha hb
      rw [h] at h1
      exact absurd h1 nn

/-- Natürliche Zahlen größer null sind positiv. -/
theorem zahl_pos (e : (1 : K) ≠ 0) (n : Nat) (hn : 0 < n) : (0 : K) < OfNat.ofNat (α := K) n :=
  lt_of_lt_of_le (one_pos e) (zahl_le (K := K) hn)

/-- Aus n·a = 0 mit einer natürlichen Zahl n > 0 folgt a = 0. -/
theorem zahl_kuerzen (e : (1 : K) ≠ 0) (n : Nat) (hn : 0 < n) (a : K)
    (h : OfNat.ofNat (α := K) n * a = 0) : a = 0 := by
  rcases ohne_Nullteiler _ _ h with h1 | h1
  · have := zahl_pos e n hn
    rw [h1] at this
    exact absurd this (Geordnet.nicht_selbst 0)
  · exact h1

/-- Satz 5, wann der Tausch eine Symmetrie des Verlaufs ist: Der Verlauf und sein getauschter haben für
    alle y > 0 genau dann dieselbe rechte Seite, wenn c₀ = c₄ und c₁ = c₃ ist. Das Glied c₂ ist frei. -/
theorem Satz5_Symmetrie (e : (1 : K) ≠ 0) (c0 c1 c2 c3 c4 : K) :
    (∀ y : K, 0 < y → P c0 c1 c2 c3 c4 y = P c4 c3 c2 c1 c0 y) ↔ c0 = c4 ∧ c1 = c3 := by
  constructor
  · intro h
    have h2 := CommRing.sub_eq_zero_iff.2 (h 2 (zahl_pos e 2 (by decide)))
    have h3 := CommRing.sub_eq_zero_iff.2 (h 3 (zahl_pos e 3 (by decide)))
    -- aus y = 2 und y = 3: 20(c₀ − c₄) = 0 und 6(c₁ − c₃) = −15(c₀ − c₄)
    have h4 : (20 : K) * (c0 - c4) = 0 := by
      have e1 : (20 : K) * (c0 - c4) = 4 * (P c0 c1 c2 c3 c4 2 - P c4 c3 c2 c1 c0 2) -
          (P c0 c1 c2 c3 c4 3 - P c4 c3 c2 c1 c0 3) := by
        clear h h2 h3; unfold P; grind +ring
      rw [e1, h2, h3, CommRing.mul_zero, CommRing.sub_self]
    have h5 := zahl_kuerzen e 20 (by decide) _ h4
    have h6 : (6 : K) * (c1 - c3) = 0 := by
      have e1 : (6 : K) * (c1 - c3) = -15 * (c0 - c4) -
          (P c0 c1 c2 c3 c4 2 - P c4 c3 c2 c1 c0 2) := by
        clear h h2 h3 h4 h5; unfold P; grind +ring
      rw [e1, h5, h2, CommRing.mul_zero, CommRing.sub_self]
    have h7 := zahl_kuerzen e 6 (by decide) _ h6
    exact ⟨CommRing.sub_eq_zero_iff.1 h5, CommRing.sub_eq_zero_iff.1 h7⟩
  · rintro ⟨rfl, rfl⟩ y _
    rfl

/-- Satz 5, die Wirkung: Die Wirkung des Laufs ist −6e^{2u}(u')² = −6(a')² mit a = e^u; für 1/a steht
    dort −6(b')² mit b' = −b²a'. Der Unterschied ist kein Randterm: Es gibt keine Funktion g(a) (die
    Ableitung einer Funktion W(a)), mit der (a')² − (b')² für alle Werte a > 0 und alle
    Geschwindigkeiten v = a' gleich g(a)·v = dW/dη wäre. -/
theorem Satz5_kein_Randterm (e : (1 : K) ≠ 0) (hK : Kehrwerte K) :
    ¬ ∃ g : K → K, ∀ a b v : K, 0 < a → a * b = 1 →
      v * v - -(b * b * v) * -(b * b * v) = g a * v := by
  rintro ⟨g, h⟩
  have h2 : (2 : K) ≠ 0 := fun h0 => Geordnet.nicht_selbst (0 : K) (by
    have := zahl_pos e 2 (by decide); rwa [show (OfNat.ofNat (α := K) 2) = 0 from h0] at this)
  obtain ⟨b, hb⟩ := hK 2 h2
  -- vorwärts und rückwärts: links dasselbe, rechts das Vorzeichen gewechselt
  have v1 := h 2 b 1 (zahl_pos e 2 (by decide)) hb
  have v2 := h 2 b (-1) (zahl_pos e 2 (by decide)) hb
  generalize g 2 = x at *
  clear h
  have s : 2 * (1 - b * b * (b * b)) = 0 := by
    have e0 : 2 * (1 - b * b * (b * b)) = (1 * 1 - -(b * b * 1) * -(b * b * 1)) +
        (-1 * -1 - -(b * b * -1) * -(b * b * -1)) := by clear v1 v2 hb; grind +ring
    rw [e0, v1, v2]
    clear v1 v2 hb e0
    grind +ring
  -- mal 16, mit 2b = 1: 2(16 − 1) = 30 = 0
  have t : (30 : K) * 1 = 0 := by
    have e1 : (16 : K) * (2 * (1 - b * b * (b * b))) = 32 - 2 * ((2 * b) * (2 * b) * ((2 * b) * (2 * b))) := by
      clear s v1 v2 hb; grind +ring
    rw [s, hb, CommRing.mul_zero] at e1
    rw [e1]
    clear s v1 v2 hb e1
    grind +ring
  exact e (zahl_kuerzen e 30 (by decide) 1 t)

/-- Der räumliche Teil der Wirkung (430S) in einer Richtung, ohne den Faktor e^{2u}: R(h) + 6(∇u)²
    − 2(∇U)² − 4∇u·∇U. -/
def raumteil (r gu gU : K) : K := r + 6 * (gu * gu) - 2 * (gU * gU) - 4 * (gu * gU)

/-- Für ruhende Massen (∇u = 0) ändert der Tausch U → −U nichts. Mit dem Lauf bleibt dieser Teil nur
    gleich, wenn ∇u·∇U = 0 ist. -/
theorem Satz5_ruhende_Massen (e : (1 : K) ≠ 0) (r gu gU : K) :
    raumteil r 0 (-gU) = raumteil r 0 gU ∧
      (raumteil r gu (-gU) = raumteil r gu gU ↔ gu * gU = 0) := by
  constructor
  · unfold raumteil; grind +ring
  · unfold raumteil
    constructor
    · intro h
      have h1 : (8 : K) * (gu * gU) = 0 := by grind +ring
      exact zahl_kuerzen e 8 (by decide) _ h1
    · intro h
      have h1 : gu * -gU = 0 := by rw [CommRing.mul_neg, h, CommRing.neg_zero]
      rw [h1, h]
      grind +ring

/-! ## Das Gleichgewicht -/

omit [Geordnet K] in
/-- Gleichung (430c2): Mit c₁ = c₃ = x, c₀ = r und c₄ = ½ ist die Summe in der Epoche H = c/R* gleich
    eins, also c₂ = ½ − 2x − r (mit 2 malgenommen). -/
theorem Gleichgewicht (c0 c1 c2 c3 c4 x r : K) (h0 : c0 = r) (h1 : c1 = x) (h3 : c3 = x)
    (h4 : 2 * c4 = 1) (summe : P c0 c1 c2 c3 c4 1 = 1) : 2 * c2 = 1 - 4 * x - 2 * r := by
  unfold P at summe
  subst h0 h1 h3
  grind +ring

/-- c₂ ist negativ, sobald x > ¼ ist (r ist ein Anteil, also nicht negativ). -/
theorem c2_negativ (c2 x r : K) (h : 2 * c2 = 1 - 4 * x - 2 * r) (hr : 0 ≤ r) (hx : 1 < 4 * x) :
    2 * c2 < 0 := by
  rw [h]
  apply sub_pos.1
  have h1 := lt_of_lt_of_le (sub_pos.2 hx) (by
    have := add_le (le_refl (4 * x - 1)) (add_nonneg hr hr); rwa [CommRing.add_zero] at this)
  have h2 : 0 - (1 - 4 * x - 2 * r) = 4 * x - 1 + (r + r) := by clear h h1; grind +ring
  rwa [h2]

omit [Geordnet K] in
/-- Das gemischte Glied: x·(1 − y)²/y = x/y − 2x + x·y, mit b = 1/y. -/
theorem Mischglied (x y b : K) (hb : y * b = 1) :
    x * ((1 - y) * (1 - y)) * b = x * b - 2 * x + x * y := by
  have e1 : x * ((1 - y) * (1 - y)) * b = x * b - 2 * x * (y * b) + x * y * (y * b) := by
    clear hb; grind +ring
  rw [e1, hb]
  clear hb e1
  grind +ring

/-- Einsteins ruhender Raum voller Licht: Mit der Krümmung −1 (c₂ = −1) und c₁ = c₃ = 0 verlangt
    u' = 0 und u'' = 0 bei y = 1, dass P und seine Ableitung 2c₂ + 4c₄ dort null sind. Daraus folgt
    c₀ = c₄ = ½, also κ = 3c₄ = 3/2. -/
theorem Einsteins_ruhender_Raum (e : (1 : K) ≠ 0) (c0 c4 : K) (h1 : P c0 0 (-1) 0 c4 1 = 0)
    (h2 : 2 * (-1) + 4 * c4 = 0) : 2 * c0 = 1 ∧ 2 * c4 = 1 ∧ 2 * (3 * c4) = 3 := by
  have h3 : (2 : K) * (2 * c4 - 1) = 0 := by grind +ring
  have h4 := CommRing.sub_eq_zero_iff.1 (zahl_kuerzen e 2 (by decide) _ h3)
  unfold P at h1
  refine ⟨?_, h4, ?_⟩
  · clear h2 h3; grind +ring
  · clear h1 h2 h3; grind +ring

/-! ## Satz 6: Die drei Glieder sind kein gewöhnlicher Stoff -/

/-- Die Dichte zu c₂, c₃ und c₄, bis auf einen festen Faktor: (c₂y² + c₃y³ + c₄y⁴)/y⁴ mit b = 1/y. -/
def dichte (c2 c3 c4 b : K) : K := c2 * (b * b) + c3 * b + c4

omit [Geordnet K] in
/-- Satz 6, die Formel: Für die Dichte ρ = c₂/y² + c₃/y + c₄ (mit festen Zahlen c₂, c₃, c₄) ist
    y·ρ' = −(2c₂/y² + c₃/y)·y', also −a·dρ/da = 2c₂/y² + c₃/y. Das ist das Dreifache von Dichte plus
    Druck. -/
theorem Satz6_Formel (d : K → K) (h : Ableitung d) (c2 c3 c4 y b : K) (hb : y * b = 1) (f2 : d c2 = 0)
    (f3 : d c3 = 0) (f4 : d c4 = 0) :
    y * d (dichte c2 c3 c4 b) = -(2 * c2 * (b * b) + c3 * b) * d y := by
  unfold dichte
  rw [h.plus, h.plus, h.mal, h.mal c3, h.mal b, f2, f3, f4, h.kehrwert y b hb]
  generalize d y = p
  have e1 : y * (0 * (b * b) + c2 * (-(b * b * p) * b + b * -(b * b * p)) +
      (0 * b + c3 * -(b * b * p)) + 0) = -(2 * c2 * (b * b) * (y * b) + c3 * b * (y * b)) * p := by
    clear hb f2 f3 f4; grind +ring
  rw [e1, hb]
  clear hb f2 f3 f4 e1
  grind +ring

/-- Satz 6, das Vorzeichen: Für y > 0 ist 2c₂/y² + c₃/y genau dann negativ, wenn c₃·y < −2c₂ ist. Mit
    c₂ < 0 und c₃ > 0 heißt das y < 2|c₂|/c₃. -/
theorem Satz6_Vorzeichen (e : (1 : K) ≠ 0) (c2 c3 y b : K) (hy : 0 < y) (hb : y * b = 1) :
    2 * c2 * (b * b) + c3 * b < 0 ↔ c3 * y < -(2 * c2) := by
  have hb0 : 0 < b := by
    rcases le_or_lt b 0 with h | h
    · have h1 := mul_le_left (le_of_lt hy) h
      rw [hb, CommRing.mul_zero] at h1
      exact absurd (one_pos e) (not_lt_of_le h1)
    · exact h
  -- mal y² und mal b²
  have k1 : y * y * (0 - (2 * c2 * (b * b) + c3 * b)) = -(2 * c2) - c3 * y := by
    have : y * y * (0 - (2 * c2 * (b * b) + c3 * b)) =
        -(2 * c2) * (y * b) * (y * b) - c3 * y * (y * b) := by clear hb; grind +ring
    rw [this, hb, CommRing.mul_one, CommRing.mul_one, CommRing.mul_one]
  have k2 : b * b * (-(2 * c2) - c3 * y) = 0 - (2 * c2 * (b * b) + c3 * b) := by
    have : b * b * (-(2 * c2) - c3 * y) = -(2 * c2 * (b * b)) - c3 * b * (y * b) := by
      clear hb k1; grind +ring
    rw [this, hb]
    clear hb k1 this
    grind +ring
  constructor
  · intro h
    have h1 := Geordnet.mal _ _ (Geordnet.mal _ _ hy hy) (sub_pos.2 h)
    rw [k1] at h1
    exact sub_pos.1 h1
  · intro h
    have h1 := Geordnet.mal _ _ (Geordnet.mal _ _ hb0 hb0) (sub_pos.2 h)
    rw [k2] at h1
    exact sub_pos.1 h1

/-- Satz 6, die Folgerung: Bei einem Feld mit gewöhnlicher Bewegungsenergie ist Dichte plus Druck ein
    Quadrat (φ')². Unterhalb von y = 2|c₂|/c₃ ist k·(2c₂/y² + c₃/y) aber für keinen positiven Faktor k
    ein Quadrat. -/
theorem Satz6_kein_Feld (e : (1 : K) ≠ 0) (c2 c3 y b k phi : K) (hy : 0 < y) (hb : y * b = 1)
    (hk : 0 < k) (h : c3 * y < -(2 * c2)) : k * (2 * c2 * (b * b) + c3 * b) ≠ phi * phi := by
  intro h1
  have h2 := (Satz6_Vorzeichen e c2 c3 y b hy hb).2 h
  have h3 := Geordnet.mal _ _ hk (sub_pos.2 h2)
  have h4 : k * (0 - (2 * c2 * (b * b) + c3 * b)) = 0 - k * (2 * c2 * (b * b) + c3 * b) := by
    clear h1 h3 hb; grind +ring
  rw [h4, h1] at h3
  exact absurd (sub_pos.1 h3) (not_lt_of_le (quadrat phi))

end

/-- Die Zahl im Dokument: Mit c₂ = −0,076 und c₃ = x = 0,288 liegt die Grenze 2|c₂|/c₃ zwischen 0,52
    und 0,53. (Aus c₂ = ½ − 2x − r mit r = 8·10⁻⁵ ist x = 0,28796.) -/
theorem Satz6_Zahl : 52 * 288 < 100 * (2 * 76) ∧ 100 * (2 * 76) < 53 * 288 ∧
    2 * 28796 + 8 = 50000 + 7600 := by decide

end FfgftPilot.Dok430
