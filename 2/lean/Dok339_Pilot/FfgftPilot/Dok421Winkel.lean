/-
  Dok. 421 — Die Massenlücke der starken Kraft: der Winkel zwischen zwei Farbschritten (Satz C)

  Bewiesen (im Lean-Prüfkern, ohne Mathlib), über jedem kommutativen Ring, also auch in den
  komplexen Zahlen:
  * Satz C (a), für jede Zahl n von Zuständen: Sind X und Z umkehrbar und ist ZX = q·XZ, so ist
    qⁿ = 1, und umgekehrt kommt jedes q mit qⁿ = 1 vor. Der Beweis geht wie im Dokument über die
    Determinante (`Determinante.lean`). In Ringen ohne Nullteiler bleibt bei einem Zustand nur
    q = 1, bei zweien q = ±1 und bei dreien q = 1, ω oder ω².
  * Satz C (b), drei Farben, für beide Vorzeichen des Winkels: Die acht Schritte sind die Produkte
    XᵃZᵇ außer der Eins. Jeder vertauscht mit genau sechs anderen nicht; gleich sind die Phasen nur
    für ihn selbst und seine Umkehrung. Der Unterschied der beiden Reihenfolgen ist
    (Phase − Phase)·Schritt, das Quadrat seines Betrags immer 3. Daraus C_A = 3, als doppelter
    Vertauscher für jede spurlose 3×3-Matrix. Dasselbe für zwei Zustände mit q = −1: C_A = 2. Beide
    Werte kommen aus einem Satz für n Zustände. Beim Winkel null vertauschen alle Schritte, für
    jede Größe n.
  * Die Zahlen 11/3·C_A = 11 und 34/3·C_A² = 102; mit N Quarksorten sind 11 − 2N/3 und 102 − 38N/3
    genau für N ≤ 8 beide positiv.
  * Die Zerlegung 11 = 12 − 1 = 12σ² − 1 bei σ = 1 aus der Summe über die Stufen im Farbfeld; die
    vier Richtungen; und dass die Bewegung allein das halbe magnetische Moment gibt.
  * Dreht jeder Ort seine Farbe für sich, so ändert sich die Spur auf keinem geschlossenen Weg, für
    jede Größe n und jede Länge des Wegs.

  Nicht Gegenstand des Beweises: dass die acht Schritte die Gluonen sind; dass C_A sagt, wie stark
  ein Gluon auf andere wirkt; dass die beiden Zahlen den Lauf der Kraft bestimmen und wie sie von
  der Zahl der Quarksorten abhängen (Caswell); der Wert der Stufensumme selbst und dass die zweite
  Hälfte des magnetischen Moments aus dem Nichtvertauschen kommt; und die Massenlücke selbst. Die Drehwinkel stehen
  hier als Einheitswurzeln: q = 1, ω, ω² für 0°, 120°, −120° und q = −1 für 180°.
-/
import FfgftPilot.Determinante
import FfgftPilot.FarbeFixpunkte
import FfgftPilot.Bruch

namespace FfgftPilot.Dok421Winkel
open Lean.Grind FfgftPilot.Determinante
open FfgftPilot.FarbeFixpunkte (E)
set_option grind.warning false

section
variable {α : Type} [CommRing α]

/-! ## Satz C (a): welche Winkel es auf n Zuständen gibt -/

/-- Satz C (a): Zwei umkehrbare Schritte X und Z auf n Zuständen (X' und Z' sind die Umkehrungen)
    sollen sich in umgekehrter Reihenfolge nur um den Faktor q unterscheiden, ZX = q·XZ. Dann ist
    qⁿ = 1. Das gilt für jede Zahl n und über jedem kommutativen Ring. -/
theorem SatzC_a (n : Nat) (q : α) (X X' Z Z' : Mat α) (hX : Gleich n (mal n X X') eins)
    (hZ : Gleich n (mal n Z Z') eins) (h : Gleich n (mal n Z X) (skal q (mal n X Z))) :
    q ^ n = 1 := by
  have h1 := Det_gleich h
  have h2 := Det_gleich hX
  have h3 := Det_gleich hZ
  rw [Det_mal, Det_skal, Det_mal] at h1
  rw [Det_mal, Det_eins] at h2 h3
  generalize Det n X = x at *
  generalize Det n Z = z at *
  generalize Det n X' = x' at *
  generalize Det n Z' = z' at *
  generalize q ^ n = p at *
  have h4 : p = p * (x * x') * (z * z') := by rw [h2, h3]; grind +ring
  have h5 : p * (x * x') * (z * z') = p * (x * z) * (x' * z') := by grind +ring
  have h6 : z * x * (x' * z') = x * x' * (z * z') := by grind +ring
  rw [h4, h5, ← h1, h6, h2, h3]
  grind +ring

/-- Dasselbe mit der Voraussetzung, dass beide Determinanten von null verschieden sind, in einem
    Ring ohne Nullteiler. -/
theorem SatzC_a_det (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (n : Nat) (q : α)
    (X Z : Mat α) (hX : Det n X ≠ 0) (hZ : Det n Z ≠ 0)
    (h : Gleich n (mal n Z X) (skal q (mal n X Z))) : q ^ n = 1 := by
  have h1 := Det_gleich h
  rw [Det_mal, Det_skal, Det_mal] at h1
  generalize Det n X = x at *
  generalize Det n Z = z at *
  generalize q ^ n = p at *
  have h2 : (p - 1) * (x * z) = 0 := by grind +ring
  rcases nullteiler _ _ h2 with h3 | h3
  · grind +ring
  · rcases nullteiler _ _ h3 with h4 | h4
    · exact absurd h4 hX
    · exact absurd h4 hZ

/-- q^(mk) = (q^m)^k. -/
theorem pot_mal (q : α) (m k : Nat) : q ^ (m * k) = (q ^ m) ^ k := by
  induction k with
  | zero => rw [Nat.mul_zero, CommRing.pow_zero, CommRing.pow_zero]
  | succ k ih => rw [Nat.mul_succ, CommRing.pow_add, ih, CommRing.pow_succ]

/-- 1^k = 1. -/
theorem eins_pot (k : Nat) : (1 : α) ^ k = 1 := by
  induction k with
  | zero => rw [CommRing.pow_zero]
  | succ k ih => rw [CommRing.pow_succ, ih, CommRing.mul_one]

/-- Ist qⁿ = 1, so zählt im Exponenten nur der Rest beim Teilen durch n. -/
theorem pot_rest {q : α} {n : Nat} (hq : q ^ n = 1) (b m : Nat) :
    q ^ (b * (m % n)) = q ^ (b * m) := by
  have h : b * m = n * (b * (m / n)) + b * (m % n) := by
    calc b * m = b * (n * (m / n) + m % n) := by rw [Nat.div_add_mod]
      _ = _ := by rw [Nat.mul_add, Nat.mul_left_comm]
  rw [h, CommRing.pow_add, pot_mal q n, hq, eins_pot, CommRing.one_mul]

/-- Der Schritt XᵃZᵇ. X = J q n 1 0 schickt den Zustand j nach j + 1 (reihum), Z = J q n 0 1 gibt
    dem Zustand j die Phase qʲ. Dass J wirklich dieses Produkt ist, sagt `J_ist_Produkt`. -/
def J (q : α) (n a b : Nat) : Mat α := fun i j => if i = (j + a) % n then q ^ (b * j) else 0

/-- (XᵃZᵇ)(XᶜZᵈ) = q^(bc)·Xᵃ⁺ᶜZᵇ⁺ᵈ, für jede Größe n mit qⁿ = 1. -/
theorem J_mal {q : α} {n : Nat} (hq : q ^ n = 1) (a b c d : Nat) :
    Gleich n (mal n (J q n a b) (J q n c d)) (skal (q ^ (b * c)) (J q n (a + c) (b + d))) := by
  intro i hi j hj
  have hk : (j + c) % n < n := Nat.mod_lt _ (by omega)
  simp only [mal, skal]
  rw [summe_eines n ((j + c) % n) _ hk (fun t _ ht => by simp only [J, if_neg ht]; grind +ring)]
  simp only [J, if_true, Nat.mod_add_mod]
  rw [show j + c + a = j + (a + c) by omega, pot_rest hq]
  by_cases h : i = (j + (a + c)) % n
  · simp only [if_pos h]
    rw [← CommRing.pow_add, ← CommRing.pow_add]
    congr 1
    rw [Nat.mul_add, Nat.add_mul]
    omega
  · simp only [if_neg h]; grind +ring

/-- X⁰Z⁰ = Xⁿ = Zⁿ = 1. -/
theorem J_eins {q : α} {n : Nat} (hq : q ^ n = 1) : Gleich n (J q n 0 0) eins ∧
    Gleich n (J q n n 0) eins ∧ Gleich n (J q n 0 n) eins := by
  have key : ∀ i j : Nat, (if i = j then (1 : α) else 0) = if j = i then 1 else 0 := by
    intro i j
    by_cases h : i = j
    · simp only [h]
    · simp only [if_neg h, if_neg (fun h' : j = i => h h'.symm)]
  refine ⟨?_, ?_, ?_⟩ <;> intro i hi j hj <;> simp only [J, eins]
  · rw [Nat.add_zero, Nat.mod_eq_of_lt hj, Nat.zero_mul, CommRing.pow_zero, key]
  · rw [Nat.add_mod_right, Nat.mod_eq_of_lt hj, Nat.zero_mul, CommRing.pow_zero, key]
  · rw [Nat.add_zero, Nat.mod_eq_of_lt hj, pot_mal, hq, eins_pot, key]

/-- „q kommt auf n Zuständen vor“: Es gibt zwei umkehrbare Schritte mit ZX = q·XZ. -/
def Kommt_vor (n : Nat) (q : α) : Prop :=
  ∃ X X' Z Z' : Mat α, Gleich n (mal n X X') eins ∧ Gleich n (mal n Z Z') eins ∧
    Gleich n (mal n Z X) (skal q (mal n X Z))

/-- Satz C (a), vollständig: Auf n Zuständen kommen genau die q mit qⁿ = 1 vor, also genau die
    Vielfachen von 360°/n. Zu jedem solchen q ist (Verschiebung, Phasen 1, q, q², …) ein Beispiel. -/
theorem SatzC_a_genau (n : Nat) (hn : 0 < n) (q : α) : Kommt_vor n q ↔ q ^ n = 1 := by
  constructor
  · rintro ⟨X, X', Z, Z', hX, hZ, h⟩
    exact SatzC_a n q X X' Z Z' hX hZ h
  · intro hq
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    refine ⟨J q (m + 1) 1 0, J q (m + 1) m 0, J q (m + 1) 0 1, J q (m + 1) 0 m, ?_, ?_, ?_⟩
    · intro i hi j hj
      rw [J_mal hq 1 0 m 0 i hi j hj, ← (J_eins hq).2.1 i hi j hj, skal, Nat.zero_mul,
        CommRing.pow_zero, CommRing.one_mul, Nat.add_comm 1 m]
    · intro i hi j hj
      rw [J_mal hq 0 1 0 m i hi j hj, ← (J_eins hq).2.2 i hi j hj, skal, Nat.mul_zero,
        CommRing.pow_zero, CommRing.one_mul, Nat.add_comm 1 m]
    · intro i hi j hj
      have h1 := J_mal hq 0 1 1 0 i hi j hj
      have h2 := J_mal hq 1 0 0 1 i hi j hj
      simp only [skal] at h1 h2 ⊢
      rw [h1, h2, Nat.zero_mul, CommRing.pow_zero, CommRing.one_mul, Nat.mul_one,
        CommRing.pow_succ, CommRing.pow_zero, CommRing.one_mul]

/-- Ein Zustand, wie beim Licht: nur der Winkel null. -/
theorem SatzC_a_ein_Zustand (q : α) : Kommt_vor 1 q ↔ q = 1 := by
  rw [SatzC_a_genau 1 (by decide)]
  constructor <;> intro h <;> grind +ring

/-- Zwei Zustände: 0° und 180°, in jedem Ring ohne Nullteiler. -/
theorem SatzC_a_zwei_Zustaende (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (q : α) :
    Kommt_vor 2 q ↔ q = 1 ∨ q = -1 := by
  rw [SatzC_a_genau 2 (by decide)]
  constructor
  · intro h
    have h1 : (q - 1) * (q + 1) = 0 := by grind +ring
    rcases nullteiler _ _ h1 with h2 | h2
    · exact Or.inl (CommRing.sub_eq_zero_iff.1 h2)
    · right; grind +ring
  · rintro (h | h) <;> subst h <;> grind +ring

/-- Drei Zustände: 0°, 120° und −120°, und dazwischen nichts. Ist ω² + ω + 1 = 0 und hat der Ring
    keine Nullteiler, so ist q eine von 1, ω und ω². -/
theorem SatzC_a_drei_Zustaende (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (w : α)
    (hw : w * w + w + 1 = 0) (q : α) : Kommt_vor 3 q ↔ q = 1 ∨ q = w ∨ q = w * w := by
  rw [SatzC_a_genau 3 (by decide)]
  constructor
  · intro h
    have h1 : (q - 1) * ((q - w) * (q - w * w)) = 0 := by grind +ring
    rcases nullteiler _ _ h1 with h2 | h2
    · exact Or.inl (CommRing.sub_eq_zero_iff.1 h2)
    · rcases nullteiler _ _ h2 with h3 | h3
      · exact Or.inr (Or.inl (CommRing.sub_eq_zero_iff.1 h3))
      · exact Or.inr (Or.inr (CommRing.sub_eq_zero_iff.1 h3))
  · rintro (h | h | h) <;> subst h <;> grind +ring

end

/-! ## Zahlen a + b·ω: ein Ring, in dem alle Voraussetzungen erfüllt sind

  `E` aus `FarbeFixpunkte.lean` sind die Zahlen a + b·ω mit ganzen a, b und ω² = −1 − ω. -/

/-- Zwei Zahlen a + b·ω sind gleich, wenn a und b übereinstimmen. -/
theorem E_ext {x y : E} (h1 : x.a = y.a) (h2 : x.b = y.b) : x = y := by
  cases x; cases y; simp_all

/-- xⁿ. -/
def potE (x : E) : Nat → E
  | 0 => ⟨1, 0⟩
  | n + 1 => (potE x n).mul x

/-! Die fünf folgenden Sätze sind die Rechenregeln, die ein kommutativer Ring verlangt. -/

/-- (xy)z = x(yz). -/
theorem E_assoz (x y z : E) : (x.mul y).mul z = x.mul (y.mul z) := by
  apply E_ext <;> simp only [E.mul] <;> grind +ring
/-- xy = yx. -/
theorem E_komm (x y : E) : x.mul y = y.mul x := by
  apply E_ext <;> simp only [E.mul] <;> grind +ring
/-- x·1 = x. -/
theorem E_eins (x : E) : x.mul ⟨1, 0⟩ = x := by
  apply E_ext <;> simp only [E.mul] <;> grind +ring
/-- x(y + z) = xy + xz. -/
theorem E_verteilen (x y z : E) : x.mul (y.add z) = (x.mul y).add (x.mul z) := by
  apply E_ext <;> simp only [E.mul, E.add] <;> grind +ring
/-- 0·x = 0. -/
theorem E_null (x : E) : (⟨0, 0⟩ : E).mul x = ⟨0, 0⟩ := by
  apply E_ext <;> simp only [E.mul] <;> grind +ring

/-- Die Zahlen a + b·ω bilden einen kommutativen Ring. -/
instance ringE : CommRing E where
  add := E.add
  mul := E.mul
  neg x := ⟨-x.a, -x.b⟩
  sub := E.sub
  hPow := potE
  ofNat n := ⟨⟨n, 0⟩⟩
  natCast := ⟨fun n => ⟨n, 0⟩⟩
  intCast := ⟨fun n => ⟨n, 0⟩⟩
  add_assoc x y z := by apply E_ext <;> exact Int.add_assoc _ _ _
  add_comm x y := by apply E_ext <;> exact Int.add_comm _ _
  add_zero x := by apply E_ext <;> exact Int.add_zero _
  neg_add_cancel x := by apply E_ext <;> exact Int.add_left_neg _
  mul_assoc := E_assoz
  mul_comm := E_komm
  mul_one := E_eins
  left_distrib := E_verteilen
  zero_mul := E_null
  sub_eq_add_neg x y := by apply E_ext <;> exact Int.sub_eq_add_neg
  pow_zero _ := rfl
  pow_succ _ _ := rfl
  ofNat_succ _ := rfl

/-- ω. -/
def om : E := ⟨0, 1⟩
/-- ω² + ω + 1 = 0. -/
theorem om_Gleichung : om * om + om + 1 = 0 := by decide

/-- |a + bω|² = a² − ab + b². -/
def betrag2 (x : E) : Int := x.a * x.a - x.a * x.b + x.b * x.b

/-- |xy|² = |x|²·|y|². -/
theorem betrag2_mal (x y : E) : betrag2 (x * y) = betrag2 x * betrag2 y := by
  show betrag2 (E.mul x y) = _
  simp only [betrag2, E.mul]; grind +ring

/-- Ein Quadrat ist nie negativ. -/
theorem quadrat_nicht_negativ (x : Int) : 0 ≤ x * x := by
  rw [← Int.natAbs_mul_self]; exact Int.ofNat_nonneg _

/-- Nur die Null hat den Betrag null. -/
theorem betrag2_null (x : E) (h : betrag2 x = 0) : x = 0 := by
  have h1 : 4 * betrag2 x = (2 * x.a - x.b) * (2 * x.a - x.b) + 3 * (x.b * x.b) := by
    simp only [betrag2]; grind +ring
  have h2 := quadrat_nicht_negativ (2 * x.a - x.b)
  have h3 := quadrat_nicht_negativ x.b
  have hb : x.b = 0 := by
    have : x.b * x.b = 0 := by omega
    exact (Int.mul_eq_zero.1 this).elim id id
  have ha : x.a = 0 := by
    have : (2 * x.a - x.b) * (2 * x.a - x.b) = 0 := by omega
    have := (Int.mul_eq_zero.1 this).elim id id
    omega
  exact E_ext ha hb

/-- Ein Produkt ist nur null, wenn ein Faktor null ist. -/
theorem E_ohne_Nullteiler (x y : E) (h : x * y = 0) : x = 0 ∨ y = 0 := by
  have h1 := betrag2_mal x y
  rw [h, show betrag2 (0 : E) = 0 by decide] at h1
  rcases Int.mul_eq_zero.1 h1.symm with h | h
  · exact Or.inl (betrag2_null x h)
  · exact Or.inr (betrag2_null y h)

/-- Satz C (a) in den Zahlen a + b·ω, ohne weitere Voraussetzung: Mit einem Zustand kommt nur 1 vor,
    mit zweien ±1, mit dreien 1, ω und ω² = −1 − ω. -/
theorem SatzC_a_exakt (q : E) : (Kommt_vor 1 q ↔ q = ⟨1, 0⟩) ∧
    (Kommt_vor 2 q ↔ q = ⟨1, 0⟩ ∨ q = ⟨-1, 0⟩) ∧
    (Kommt_vor 3 q ↔ q = ⟨1, 0⟩ ∨ q = ⟨0, 1⟩ ∨ q = ⟨-1, -1⟩) :=
  ⟨SatzC_a_ein_Zustand q, SatzC_a_zwei_Zustaende E_ohne_Nullteiler q,
    SatzC_a_drei_Zustaende E_ohne_Nullteiler om om_Gleichung q⟩

instance (n : Nat) (A B : Mat E) : Decidable (Gleich n A B) :=
  inferInstanceAs (Decidable (∀ i, i < n → ∀ j, j < n → A i j = B i j))

/-- Tabelle als Matrix. -/
def tab (l : List (List E)) : Mat E := fun i j => (l.getD i []).getD j 0

/-- Beispiele zum Nachrechnen, für n = 1, 2, 3 zu jedem erlaubten q ein Paar X, Z mit seinen
    Umkehrungen: X schiebt die Zustände reihum, Z gibt ihnen die Phasen 1, q, q². -/
theorem Beispiele :
    (let X := tab [[1]]; let Z := tab [[1]]
     Gleich 1 (mal 1 X X) eins ∧ Gleich 1 (mal 1 Z Z) eins ∧ Gleich 1 (mal 1 Z X) (mal 1 X Z)) ∧
    (∀ q ∈ [1, (⟨-1, 0⟩ : E)], let X := tab [[0, 1], [1, 0]]; let Z := tab [[1, 0], [0, q]]
     Gleich 2 (mal 2 X X) eins ∧ Gleich 2 (mal 2 Z Z) eins ∧
     Gleich 2 (mal 2 Z X) (skal q (mal 2 X Z))) ∧
    (∀ q ∈ [1, om, om * om], let X := tab [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
     let X' := tab [[0, 1, 0], [0, 0, 1], [1, 0, 0]]
     let Z := tab [[1, 0, 0], [0, q, 0], [0, 0, q * q]]
     let Z' := tab [[1, 0, 0], [0, q * q, 0], [0, 0, q]]
     Gleich 3 (mal 3 X X') eins ∧ Gleich 3 (mal 3 Z Z') eins ∧
     Gleich 3 (mal 3 Z X) (skal q (mal 3 X Z))) := by
  decide +kernel

section
variable {α : Type} [CommRing α]

/-! ## Der doppelte Vertauscher für n Zustände -/

/-- Der Rest einer Zahl unter 2n beim Teilen durch n. -/
theorem rest_bis {n x : Nat} (h : x < 2 * n) : x % n = if x < n then x else x - n := by
  split
  · next h1 => exact Nat.mod_eq_of_lt h1
  · next h1 => rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]

/-- Reihum um i weiter und wieder zurück; und zweimal an i gespiegelt. -/
theorem hin_und_zurueck {n i a : Nat} (hi : i < n) (ha : a < n) :
    ((i + a) % n + (n - i)) % n = a ∧ (i + (a + (n - i)) % n) % n = a ∧
    (i + (n - (i + (n - a)) % n)) % n = a := by
  refine ⟨?_, ?_, ?_⟩
  · rw [rest_bis (n := n) (x := i + a) (by omega)]
    split <;> rw [rest_bis (by omega)] <;> split <;> omega
  · rw [rest_bis (n := n) (x := a + (n - i)) (by omega)]
    split <;> rw [rest_bis (by omega)] <;> split <;> omega
  · rw [rest_bis (n := n) (x := i + (n - a)) (by omega)]
    split <;> rw [rest_bis (by omega)] <;> split <;> omega

/-- Der gespiegelte und konjugierte Schritt; qq steht für das Konjugierte von q. -/
def Jd (qq : α) (n a b : Nat) : Mat α := fun i j => if j = (i + a) % n then qq ^ (b * i) else 0

/-- Vertauscher AB − BA. -/
def vert (n : Nat) (A B : Mat α) : Mat α := minus (mal n A B) (mal n B A)

/-- A(B − C) = AB − AC und (B − C)A = BA − CA. -/
theorem mal_minus (n : Nat) (A B C : Mat α) :
    mal n A (minus B C) = minus (mal n A B) (mal n A C) ∧
    mal n (minus B C) A = minus (mal n B A) (mal n C A) := by
  constructor <;> funext i j
  · exact (summe_gleich n _ _ (fun t _ => by simp only [minus]; grind +ring)).trans
      (summe_minus n _ _)
  · exact (summe_gleich n _ _ (fun t _ => by simp only [minus]; grind +ring)).trans
      (summe_minus n _ _)

/-- Die Einträge von J†MJ: M reihum um a verschoben und mit Phasen versehen. -/
theorem Jd_M_J (q qq : α) (n a b : Nat) (M : Mat α) (i j : Nat) (hn : 0 < n) :
    mal n (mal n (Jd qq n a b) M) (J q n a b) i j =
      qq ^ (b * i) * q ^ (b * j) * M ((i + a) % n) ((j + a) % n) := by
  simp only [mal]
  rw [summe_eines n ((j + a) % n) _ (Nat.mod_lt _ hn) (fun t _ ht => by
    simp only [J, if_neg ht]; grind +ring)]
  rw [summe_eines n ((i + a) % n) _ (Nat.mod_lt _ hn) (fun t _ ht => by
    simp only [Jd, if_neg ht]; grind +ring)]
  simp only [J, Jd, if_true]
  grind +ring

/-- Die Einträge von JMJ†: M um a zurückgeschoben und mit Phasen versehen. -/
theorem J_M_Jd (q qq : α) (n a b : Nat) (M : Mat α) (i j : Nat) (hi : i < n) (hj : j < n)
    (ha : a ≤ n) : mal n (mal n (J q n a b) M) (Jd qq n a b) i j =
      q ^ (b * ((i + (n - a)) % n)) * qq ^ (b * ((j + (n - a)) % n)) *
        M ((i + (n - a)) % n) ((j + (n - a)) % n) := by
  have hn : 0 < n := by omega
  have key : ∀ k t, k < n → t < n → (k = (t + a) % n ↔ t = (k + (n - a)) % n) := by
    intro k t hk ht
    rw [rest_bis (by omega), rest_bis (by omega)]
    split <;> split <;> omega
  simp only [mal]
  rw [summe_eines n ((j + (n - a)) % n) _ (Nat.mod_lt _ hn) (fun t ht hne => by
    have : ¬ j = (t + a) % n := fun h => hne ((key j t hj ht).1 h)
    simp only [Jd, if_neg this]; grind +ring)]
  rw [summe_eines n ((i + (n - a)) % n) _ (Nat.mod_lt _ hn) (fun t ht hne => by
    have : ¬ i = (t + a) % n := fun h => hne ((key i t hi ht).1 h)
    simp only [J, if_neg this]; grind +ring)]
  have h1 := (key i _ hi (Nat.mod_lt (i + (n - a)) hn)).2 rfl
  have h2 := (key j _ hj (Nat.mod_lt (j + (n - a)) hn)).2 rfl
  simp only [J, Jd, if_pos h1, if_pos h2]
  grind +ring

/-- J†J = 1 und JJ† = 1, wenn q·q̄ = 1 ist. -/
theorem Jd_J (n : Nat) (q qq : α) (hq : q * qq = 1) (a b : Nat) (ha : a ≤ n) :
    Gleich n (mal n (Jd qq n a b) (J q n a b)) eins ∧
    Gleich n (mal n (J q n a b) (Jd qq n a b)) eins := by
  have hp : ∀ m : Nat, qq ^ m * q ^ m = 1 := by
    intro m
    induction m with
    | zero => rw [CommRing.pow_zero, CommRing.pow_zero, CommRing.mul_one]
    | succ m ih => rw [CommRing.pow_succ, CommRing.pow_succ]; grind +ring
  constructor <;> intro i hi j hj
  · have h := Jd_M_J q qq n a b eins i j (by omega)
    have h' : mal n (mal n (Jd qq n a b) eins) (J q n a b) i j =
        mal n (Jd qq n a b) (J q n a b) i j :=
      mal_gleich (mal_eins n _) (Gleich.rfl' n _) i hi j hj
    rw [← h', h]
    simp only [eins]
    by_cases hij : j = i
    · subst hij; simp only [if_true]; rw [hp, CommRing.mul_one]
    · have : ¬ (j + a) % n = (i + a) % n := by
        rw [rest_bis (by omega), rest_bis (by omega)]
        split <;> split <;> omega
      simp only [if_neg hij, if_neg this]; grind +ring
  · have h := J_M_Jd q qq n a b eins i j hi hj ha
    have h' : mal n (mal n (J q n a b) eins) (Jd qq n a b) i j =
        mal n (J q n a b) (Jd qq n a b) i j :=
      mal_gleich (mal_eins n _) (Gleich.rfl' n _) i hi j hj
    rw [← h', h]
    simp only [eins]
    by_cases hij : j = i
    · subst hij; simp only [if_true]; rw [CommRing.mul_comm (q ^ _), hp, CommRing.mul_one]
    · have : ¬ (j + (n - a)) % n = (i + (n - a)) % n := by
        rw [rest_bis (by omega), rest_bis (by omega)]
        split <;> split <;> omega
      simp only [if_neg hij, if_neg this]; grind +ring

/-- [J†,[J, M]] = 2M − J†MJ − JMJ†. -/
theorem vert_vert (n : Nat) (q qq : α) (hq : q * qq = 1) (a b : Nat) (ha : a ≤ n) (M : Mat α)
    (i j : Nat) (hi : i < n) (hj : j < n) :
    vert n (Jd qq n a b) (vert n (J q n a b) M) i j =
      2 * M i j - mal n (mal n (Jd qq n a b) M) (J q n a b) i j -
        mal n (mal n (J q n a b) M) (Jd qq n a b) i j := by
  obtain ⟨h1, h2⟩ := Jd_J n q qq hq a b ha
  have h3 : mal n (Jd qq n a b) (mal n (J q n a b) M) i j = M i j := by
    rw [← mal_assoz]
    exact ((mal_gleich h1 (Gleich.rfl' n M)).trans (eins_mal n M)) i hi j hj
  have h4 : mal n (mal n M (J q n a b)) (Jd qq n a b) i j = M i j := by
    rw [mal_assoz]
    exact ((mal_gleich (Gleich.rfl' n M) h2).trans (mal_eins n M)) i hi j hj
  unfold vert
  rw [(mal_minus n _ _ _).1, (mal_minus n _ _ _).2]
  simp only [minus]
  rw [h3, h4, ← mal_assoz]
  grind +ring

/-- Der doppelte Vertauscher, über alle n² Schritte summiert, für n Zustände: 2n²·M − 2n·Spur(M)·1.
    Voraussetzung ist nur, dass sich die Phasen aufheben, Σ_b (qⁱ q̄ʲ)ᵇ = 0 für i ≠ j. Mit T = J/√(2n),
    dem üblichen Maß, ist er für spurloses M also n·M, das heißt C_A = n. -/
theorem doppelter_Vertauscher (n : Nat) (q qq : α) (hq : q * qq = 1)
    (hs : ∀ i, i < n → ∀ j, j < n →
      summe n (fun b => q ^ (b * i) * qq ^ (b * j)) = if i = j then zahl n else 0)
    (M : Mat α) (i j : Nat) (hi : i < n) (hj : j < n) :
    summe n (fun a => summe n (fun b => vert n (Jd qq n a b) (vert n (J q n a b) M) i j)) =
      2 * (zahl n * zahl n) * M i j - 2 * zahl n * (if i = j then spur n M else 0) := by
  have hn : 0 < n := by omega
  have h1 : ∀ a, a < n → summe n (fun b => mal n (mal n (Jd qq n a b) M) (J q n a b) i j) =
      if i = j then zahl n * M ((i + a) % n) ((i + a) % n) else 0 := by
    intro a _
    rw [summe_gleich n _ (fun b => M ((i + a) % n) ((j + a) % n) *
      (q ^ (b * j) * qq ^ (b * i))) (fun b _ => by rw [Jd_M_J q qq n a b M i j hn]; grind +ring),
      summe_mal, hs j hj i hi]
    by_cases hij : i = j
    · subst hij; simp only [if_true]; grind +ring
    · simp only [if_neg hij, if_neg (fun h : j = i => hij h.symm)]; grind +ring
  have h2 : ∀ a, a < n → summe n (fun b => mal n (mal n (J q n a b) M) (Jd qq n a b) i j) =
      if i = j then zahl n * M ((i + (n - a)) % n) ((i + (n - a)) % n) else 0 := by
    intro a ha
    rw [summe_gleich n _ (fun b => M ((i + (n - a)) % n) ((j + (n - a)) % n) *
      (q ^ (b * ((i + (n - a)) % n)) * qq ^ (b * ((j + (n - a)) % n)))) (fun b _ => by
        rw [J_M_Jd q qq n a b M i j hi hj (by omega)]; grind +ring),
      summe_mal, hs _ (Nat.mod_lt _ hn) _ (Nat.mod_lt _ hn)]
    by_cases hij : i = j
    · subst hij; simp only [if_true]; grind +ring
    · have : ¬ (i + (n - a)) % n = (j + (n - a)) % n := by
        rw [rest_bis (by omega), rest_bis (by omega)]
        split <;> split <;> omega
      simp only [if_neg hij, if_neg this]; grind +ring
  have h3 : summe n (fun a => summe n (fun b =>
      vert n (Jd qq n a b) (vert n (J q n a b) M) i j)) =
      summe n (fun a => zahl n * (2 * M i j) -
        (if i = j then zahl n * M ((i + a) % n) ((i + a) % n) else 0) -
        (if i = j then zahl n * M ((i + (n - a)) % n) ((i + (n - a)) % n) else 0)) :=
    summe_gleich n _ _ (fun a ha => by
      rw [← h1 a ha, ← h2 a ha, ← summe_fest, ← summe_minus, ← summe_minus]
      exact summe_gleich n _ _ (fun b _ => vert_vert n q qq hq a b (by omega) M i j hi hj))
  rw [h3, summe_minus, summe_minus, summe_fest]
  by_cases hij : i = j
  · simp only [if_pos hij]
    have h4 : summe n (fun a => zahl n * M ((i + a) % n) ((i + a) % n)) = zahl n * spur n M := by
      rw [summe_mal]
      congr 1
      exact summe_umordnen n (fun s => M s s) (fun a => (i + a) % n) (fun s => (s + (n - i)) % n)
        (fun a ha => ⟨Nat.mod_lt _ hn, (hin_und_zurueck hi ha).1⟩)
        (fun s hs => ⟨Nat.mod_lt _ hn, (hin_und_zurueck hi hs).2.1⟩)
    have h5 : summe n (fun a => zahl n * M ((i + (n - a)) % n) ((i + (n - a)) % n)) =
        zahl n * spur n M := by
      rw [summe_mal]
      congr 1
      exact summe_umordnen n (fun s => M s s) (fun a => (i + (n - a)) % n)
        (fun s => (i + (n - s)) % n)
        (fun a ha => ⟨Nat.mod_lt _ hn, (hin_und_zurueck hi ha).2.2⟩)
        (fun s hs => ⟨Nat.mod_lt _ hn, (hin_und_zurueck hi hs).2.2⟩)
    rw [h4, h5]
    grind +ring
  · simp only [if_neg hij]
    rw [summe_null]
    grind +ring

/-! ## Satz C (b): drei Farben, acht Schritte

  w steht für ω, eine Zahl mit ω² + ω + 1 = 0, und das Konjugierte von ω ist ω². Auch ω² löst diese
  Gleichung; die Sätze gelten deshalb für 120° und für −120°. -/

/-- Potenzen einer Matrix. -/
def pot (n : Nat) (A : Mat α) : Nat → Mat α
  | 0 => eins
  | k + 1 => mal n (pot n A k) A

/-- J q n a b ist wirklich das Produkt XᵃZᵇ. -/
theorem J_ist_Produkt {q : α} {n : Nat} (hq : q ^ n = 1) (a b : Nat) :
    Gleich n (mal n (pot n (J q n 1 0) a) (pot n (J q n 0 1) b)) (J q n a b) := by
  have h1 : ∀ a, Gleich n (pot n (J q n 1 0) a) (J q n a 0) := by
    intro a
    induction a with
    | zero => exact (J_eins hq).1.symm
    | succ a ih =>
      refine (mal_gleich ih (Gleich.rfl' n _)).trans ((J_mal hq a 0 1 0).trans ?_)
      intro i _ j _
      rw [skal, Nat.zero_mul, CommRing.pow_zero, CommRing.one_mul]
  have h2 : ∀ b, Gleich n (pot n (J q n 0 1) b) (J q n 0 b) := by
    intro b
    induction b with
    | zero => exact (J_eins hq).1.symm
    | succ b ih =>
      refine (mal_gleich ih (Gleich.rfl' n _)).trans ((J_mal hq 0 b 0 1).trans ?_)
      intro i _ j _
      rw [skal, Nat.mul_zero, CommRing.pow_zero, CommRing.one_mul]
  refine (mal_gleich (h1 a) (h2 b)).trans ((J_mal hq a 0 0 b).trans ?_)
  intro i _ j _
  rw [skal, Nat.zero_mul, CommRing.pow_zero, CommRing.one_mul, Nat.add_zero, Nat.zero_add]

/-- Der Unterschied der beiden Reihenfolgen ist ein Unterschied zweier Phasen mal ein Schritt:
    JₘJₗ − JₗJₘ = (q^(m₂l₁) − q^(l₂m₁))·Jₘ₊ₗ, für jede Größe n mit qⁿ = 1. -/
theorem SatzC_b_Unterschied {q : α} {n : Nat} (hq : q ^ n = 1) (a b c d : Nat) :
    Gleich n (vert n (J q n a b) (J q n c d))
      (skal (q ^ (b * c) - q ^ (d * a)) (J q n (a + c) (b + d))) := by
  intro i hi j hj
  have h1 := J_mal hq a b c d i hi j hj
  have h2 := J_mal hq c d a b i hi j hj
  rw [Nat.add_comm c a, Nat.add_comm d b] at h2
  simp only [vert, minus, skal] at h1 h2 ⊢
  rw [h1, h2]
  grind +ring

/-- ω³ = 1. -/
theorem drittel (w : α) (hw : w * w + w + 1 = 0) : w ^ 3 = 1 := by grind +ring

/-- Alle Unterschiede sind gleich stark: Sind die Phasen ωˢ und ωᵗ verschieden, so ist
    |ωˢ − ωᵗ|² = 3 (Zahl mal konjugierte Zahl), das ist (2·sin 60°)². -/
theorem SatzC_b_gleich_stark (w : α) (hw : w * w + w + 1 = 0) (s t : Nat) :
    (w ^ s - w ^ t) * ((w * w) ^ s - (w * w) ^ t) = if s % 3 = t % 3 then 0 else 3 := by
  have h3 := drittel w hw
  have h4 : (w * w) ^ 3 = 1 := by grind +ring
  have key : ∀ (q : α), q ^ 3 = 1 → ∀ m, q ^ m = q ^ (m % 3) := by
    intro q hq m
    have := pot_rest hq 1 m
    rw [Nat.one_mul, Nat.one_mul] at this
    exact this.symm
  rw [key w h3 s, key w h3 t, key (w * w) h4 s, key (w * w) h4 t]
  have hs : s % 3 = 0 ∨ s % 3 = 1 ∨ s % 3 = 2 := by omega
  have ht : t % 3 = 0 ∨ t % 3 = 1 ∨ t % 3 = 2 := by omega
  rcases hs with hs | hs | hs <;> rcases ht with ht | ht | ht <;> rw [hs, ht] <;> simp <;>
    grind +ring

/-- Die acht Produkte XᵃZᵇ außer der Eins, als Paare (a, b). -/
def acht : List (Nat × Nat) := [(0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)]

/-- Zwei Schritte vertauschen genau dann, wenn die beiden Phasen gleich sind; über jedem Ring, in
    dem 3 ≠ 0 ist. -/
theorem SatzC_b_vertauscht_genau (w : α) (hw : w * w + w + 1 = 0) (h3 : (3 : α) ≠ 0)
    (a b c d : Nat) : Gleich 3 (mal 3 (J w 3 a b) (J w 3 c d)) (mal 3 (J w 3 c d) (J w 3 a b)) ↔
      b * c % 3 = d * a % 3 := by
  have hq := drittel w hw
  constructor
  · intro h
    have hk : (0 + (a + c)) % 3 < 3 := Nat.mod_lt _ (by decide)
    have h1 := SatzC_b_Unterschied hq a b c d _ hk 0 (by decide)
    have h2 := h _ hk 0 (by decide)
    simp only [vert, minus, skal, J, if_true, Nat.mul_zero, CommRing.pow_zero] at h1
    have h4 : w ^ (b * c) - w ^ (d * a) = 0 := by
      rw [CommRing.mul_one] at h1
      rw [← h1]
      simp only [J] at h2
      rw [h2]
      grind +ring
    have h5 := SatzC_b_gleich_stark w hw (b * c) (d * a)
    rw [h4, CommRing.zero_mul] at h5
    by_cases hh : b * c % 3 = d * a % 3
    · exact hh
    · rw [if_neg hh] at h5
      exact absurd h5.symm h3
  · intro h i hi j hj
    have h1 := J_mal hq a b c d i hi j hj
    have h2 := J_mal hq c d a b i hi j hj
    rw [Nat.add_comm c a, Nat.add_comm d b] at h2
    have h4 : w ^ (b * c) = w ^ (d * a) := by
      have e1 := pot_rest hq 1 (b * c)
      have e2 := pot_rest hq 1 (d * a)
      rw [Nat.one_mul, Nat.one_mul] at e1 e2
      rw [← e1, ← e2, h]
    rw [h1, h2, h4]

/-- Die Umkehrung eines Schritts. -/
def umkehrung (m : Nat × Nat) : Nat × Nat := ((3 - m.1) % 3, (3 - m.2) % 3)

/-- Satz C (b): Es sind acht Schritte. Jeder vertauscht mit genau sechs anderen nicht. Gleich sind
    die beiden Phasen nur für einen Schritt mit sich selbst und mit seiner Umkehrung. -/
theorem SatzC_b_sechs : acht.length = 8 ∧ acht.Nodup ∧
    (acht.all fun m => (acht.filter fun l => m.2 * l.1 % 3 != l.2 * m.1 % 3).length == 6) = true ∧
    (acht.all fun m => acht.all fun l =>
      (m.2 * l.1 % 3 == l.2 * m.1 % 3) == (l == m || l == umkehrung m)) = true := by
  decide +kernel

/-- Summe über eine Liste. -/
def summeL {β : Type} (f : β → α) : List β → α
  | [] => 0
  | x :: l => f x + summeL f l

/-- Für jeden der acht Schritte ist die Summe dieser Betragsquadrate 18 = 6·3. -/
theorem SatzC_b_Normquadrate (w : α) (hw : w * w + w + 1 = 0) : ∀ m ∈ acht,
    summeL (fun l : Nat × Nat => (w ^ (m.2 * l.1) - w ^ (l.2 * m.1)) *
      ((w * w) ^ (m.2 * l.1) - (w * w) ^ (l.2 * m.1))) acht = 6 * 3 := by
  intro m hm
  simp only [SatzC_b_gleich_stark w hw]
  simp only [acht, List.mem_cons, List.not_mem_nil, or_false] at hm
  rcases hm with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> simp [summeL, acht] <;>
    grind +ring

/-- Für n = 3 heben sich die Phasen auf. -/
theorem Phasen_drei (w : α) (hw : w * w + w + 1 = 0) : ∀ i, i < 3 → ∀ j, j < 3 →
    summe 3 (fun b => w ^ (b * i) * (w * w) ^ (b * j)) = if i = j then zahl 3 else 0 := by
  intro i hi j hj
  have h3 : ∀ i, i < 3 → i = 0 ∨ i = 1 ∨ i = 2 := by omega
  rcases h3 i hi with rfl | rfl | rfl <;> rcases h3 j hj with rfl | rfl | rfl <;>
    simp [summe, zahl, CommRing.pow_zero] <;> grind +ring

/-- Das übliche Maß: Für jeden der acht Schritte ist J†J = 1 und Spur J = 0. Also ist
    2·Spur(J†J) = 6, und mit T = J/√6 wird Spur(T†T) = ½. -/
theorem SatzC_b_Mass (w : α) (hw : w * w + w + 1 = 0) : ∀ m ∈ acht,
    Gleich 3 (mal 3 (Jd (w * w) 3 m.1 m.2) (J w 3 m.1 m.2)) eins ∧
    spur 3 (J w 3 m.1 m.2) = 0 ∧
    2 * spur 3 (mal 3 (Jd (w * w) 3 m.1 m.2) (J w 3 m.1 m.2)) = 6 := by
  intro m hm
  have hm3 : m.1 ≤ 3 := by
    have : acht.all (fun m => decide (m.1 ≤ 3)) = true := by decide
    exact of_decide_eq_true (List.all_eq_true.1 this m hm)
  have key := (Jd_J 3 w (w * w) (by grind +ring) m.1 m.2 hm3).1
  refine ⟨key, ?_, ?_⟩
  · simp only [acht, List.mem_cons, List.not_mem_nil, or_false] at hm
    rcases hm with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      simp [spur, summe, J, CommRing.pow_zero] <;> grind +ring
  · rw [spur_gleich key]
    simp only [spur, summe, eins, if_true]
    grind +ring

/-- Satz C (b), C_A = 3: Der doppelte Vertauscher Σₗ[Jₗ†,[Jₗ, M]] über die acht Schritte ist für
    jede spurlose 3×3-Matrix M gleich 6·3·M. Mit T = J/√6, dem üblichen Maß, ist er also 3·M. -/
theorem SatzC_b_CA (w : α) (hw : w * w + w + 1 = 0) (M : Mat α) (hM : spur 3 M = 0) :
    Gleich 3 (fun i j => summeL (fun l : Nat × Nat =>
      vert 3 (Jd (w * w) 3 l.1 l.2) (vert 3 (J w 3 l.1 l.2) M) i j) acht) (skal (6 * 3) M) := by
  intro i hi j hj
  have hq : w * (w * w) = 1 := by grind +ring
  have h1 := doppelter_Vertauscher 3 w (w * w) hq (Phasen_drei w hw) M i j hi hj
  -- die Eins, (a, b) = (0, 0), trägt nichts bei
  have h2 := vert_vert 3 w (w * w) hq 0 0 (by decide) M i j hi hj
  rw [Jd_M_J w (w * w) 3 0 0 M i j (by decide), J_M_Jd w (w * w) 3 0 0 M i j hi hj (by decide),
    Nat.add_zero, Nat.add_zero, Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hj,
    rest_bis (by omega), rest_bis (by omega), if_neg (by omega), if_neg (by omega),
    show i + (3 - 0) - 3 = i by omega, show j + (3 - 0) - 3 = j by omega] at h2
  simp only [Nat.zero_mul, CommRing.pow_zero] at h2
  have h0 : (if i = j then (0 : α) else 0) = 0 := by split <;> rfl
  rw [hM, h0] at h1
  simp only [summe, zahl] at h1
  simp only [skal, summeL, acht]
  generalize vert 3 (Jd (w * w) 3 0 0) (vert 3 (J w 3 0 0) M) i j = v00 at *
  clear hw hq hM h0 hi hj
  grind +ring

/-- Insbesondere für jeden der acht Schritte selbst: Σₗ[Jₗ†,[Jₗ, Jₘ]] = 18·Jₘ. -/
theorem SatzC_b_CA_Schritte (w : α) (hw : w * w + w + 1 = 0) : ∀ m ∈ acht,
    Gleich 3 (fun i j => summeL (fun l : Nat × Nat => vert 3 (Jd (w * w) 3 l.1 l.2)
      (vert 3 (J w 3 l.1 l.2) (J w 3 m.1 m.2)) i j) acht) (skal 18 (J w 3 m.1 m.2)) := by
  intro m hm i hi j hj
  rw [SatzC_b_CA w hw _ (SatzC_b_Mass w hw m hm).2.1 i hi j hj]
  simp only [skal]
  generalize J w 3 m.1 m.2 i j = x
  clear hw
  grind +ring

/-! ### Zwei Zustände, 180° -/

/-- Bei zwei Zuständen und q = −1 gibt es drei Schritte. -/
def drei : List (Nat × Nat) := [(0, 1), (1, 0), (1, 1)]

/-- Jeder vertauscht mit den beiden anderen nicht, und der Betrag des Unterschieds der Phasen ist
    immer 2: |1 − (−1)|² = 4. -/
theorem zwei_Zustaende_Schritte :
    (drei.all fun m => (drei.filter fun l => m.2 * l.1 % 2 != l.2 * m.1 % 2).length == 2) = true ∧
    (1 - (-1) : α) * (1 - (-1)) = 4 := by
  refine ⟨by decide +kernel, by grind +ring⟩

/-- Für n = 2 und q = −1 heben sich die Phasen auf. -/
theorem Phasen_zwei : ∀ i, i < 2 → ∀ j, j < 2 →
    summe 2 (fun b => (-1 : α) ^ (b * i) * (-1) ^ (b * j)) = if i = j then zahl 2 else 0 := by
  intro i hi j hj
  have h2 : ∀ i, i < 2 → i = 0 ∨ i = 1 := by omega
  rcases h2 i hi with rfl | rfl <;> rcases h2 j hj with rfl | rfl <;>
    simp [summe, zahl, CommRing.pow_zero] <;> grind +ring

/-- C_A = 2 für zwei Zustände, aus demselben allgemeinen Satz: Der doppelte Vertauscher über die drei
    Schritte gibt für jede spurlose 2×2-Matrix 4·2·M. Dabei ist J†J = 1, also 2·Spur(J†J) = 4, und
    T = J/2 steht im üblichen Maß. -/
theorem zwei_Zustaende_CA (M : Mat α) (hM : spur 2 M = 0) :
    Gleich 2 (fun i j => summeL (fun l : Nat × Nat =>
      vert 2 (Jd (-1) 2 l.1 l.2) (vert 2 (J (-1) 2 l.1 l.2) M) i j) drei) (skal (4 * 2) M) ∧
    ∀ a b, a ≤ 2 → 2 * spur 2 (mal 2 (Jd (-1 : α) 2 a b) (J (-1) 2 a b)) = 4 := by
  have hq : (-1 : α) * (-1) = 1 := by grind +ring
  constructor
  · intro i hi j hj
    have h1 := doppelter_Vertauscher 2 (-1 : α) (-1) hq Phasen_zwei M i j hi hj
    have h2 := vert_vert 2 (-1 : α) (-1) hq 0 0 (by decide) M i j hi hj
    rw [Jd_M_J (-1) (-1) 2 0 0 M i j (by decide), J_M_Jd (-1) (-1) 2 0 0 M i j hi hj (by decide),
      Nat.add_zero, Nat.add_zero, Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hj,
      rest_bis (by omega), rest_bis (by omega), if_neg (by omega), if_neg (by omega),
      show i + (2 - 0) - 2 = i by omega, show j + (2 - 0) - 2 = j by omega] at h2
    simp only [Nat.zero_mul, CommRing.pow_zero] at h2
    have h0 : (if i = j then (0 : α) else 0) = 0 := by split <;> rfl
    rw [hM, h0] at h1
    simp only [summe, zahl] at h1
    simp only [skal, summeL, drei]
    generalize vert 2 (Jd (-1) 2 0 0) (vert 2 (J (-1) 2 0 0) M) i j = v00 at *
    clear hq hM h0 hi hj
    grind +ring
  · intro a b ha
    rw [spur_gleich (Jd_J 2 (-1 : α) (-1) hq a b ha).1]
    simp only [spur, summe, eins, if_true]
    grind +ring

/-! ### Winkel null -/

/-- Vertauscht A mit B und mit C, so auch mit BC. -/
theorem vertauscht_Produkt {n : Nat} {A B C : Mat α} (h1 : Gleich n (mal n A B) (mal n B A))
    (h2 : Gleich n (mal n A C) (mal n C A)) :
    Gleich n (mal n A (mal n B C)) (mal n (mal n B C) A) := by
  have e1 : Gleich n (mal n A (mal n B C)) (mal n (mal n B A) C) := by
    rw [← mal_assoz]; exact mal_gleich h1 (Gleich.rfl' n C)
  have e2 : Gleich n (mal n (mal n B A) C) (mal n B (mal n C A)) := by
    rw [mal_assoz]; exact mal_gleich (Gleich.rfl' n B) h2
  rw [mal_assoz]
  exact e1.trans e2

/-- Vertauscht A mit B, so auch mit jeder Potenz von B. -/
theorem vertauscht_Potenz {n : Nat} {A B : Mat α} (h : Gleich n (mal n A B) (mal n B A)) (k : Nat) :
    Gleich n (mal n A (pot n B k)) (mal n (pot n B k) A) := by
  induction k with
  | zero => exact (mal_eins n A).trans (eins_mal n A).symm
  | succ k ih => exact vertauscht_Produkt ih h

/-- Satz C (b), Schluss: Ist der Winkel null, ZX = XZ, so vertauschen alle Schritte XᵃZᵇ, für jede
    Größe n. Alle Vertauscher sind null, also auch C_A. -/
theorem SatzC_b_Winkel_null (n : Nat) (X Z : Mat α) (h : Gleich n (mal n Z X) (mal n X Z))
    (a b c d : Nat) : Gleich n (vert n (mal n (pot n X a) (pot n Z b)) (mal n (pot n X c) (pot n Z d)))
      (fun _ _ => 0) := by
  have xx : ∀ a c, Gleich n (mal n (pot n X a) (pot n X c)) (mal n (pot n X c) (pot n X a)) :=
    fun a c => vertauscht_Potenz (vertauscht_Potenz (Gleich.rfl' n (mal n X X)) a).symm c
  have zz : ∀ b d, Gleich n (mal n (pot n Z b) (pot n Z d)) (mal n (pot n Z d) (pot n Z b)) :=
    fun b d => vertauscht_Potenz (vertauscht_Potenz (Gleich.rfl' n (mal n Z Z)) b).symm d
  have zx : ∀ b c, Gleich n (mal n (pot n Z b) (pot n X c)) (mal n (pot n X c) (pot n Z b)) :=
    fun b c => vertauscht_Potenz (vertauscht_Potenz h.symm b).symm c
  have h1 : Gleich n (mal n (mal n (pot n X a) (pot n Z b)) (pot n X c))
      (mal n (pot n X c) (mal n (pot n X a) (pot n Z b))) :=
    (vertauscht_Produkt (xx c a) (zx b c).symm).symm
  have h2 : Gleich n (mal n (mal n (pot n X a) (pot n Z b)) (pot n Z d))
      (mal n (pot n Z d) (mal n (pot n X a) (pot n Z b))) :=
    (vertauscht_Produkt (zx d a) (zz d b)).symm
  intro i hi j hj
  rw [vert, minus, vertauscht_Produkt h1 h2 i hi j hj]
  grind +ring

/-! ## Drehungen von Ort zu Ort -/

/-- Ein Weg: Schritte, jeder mit seiner Farbdrehung U und dem Ort, an dem er endet. Geht man eine
    Kante rückwärts, so ist U die Umkehrung ihrer Drehung. -/
abbrev Weg (Ort α : Type) := List (Mat α × Ort)

/-- Die Drehungen des Wegs hintereinander. -/
def produkt (n : Nat) {Ort : Type} : Weg Ort α → Mat α
  | [] => eins
  | (U, _) :: w => mal n U (produkt n w)

omit [CommRing α] in
/-- Wo der Weg endet, der in x beginnt. -/
def ende {Ort : Type} : Ort → Weg Ort α → Ort
  | x, [] => x
  | _, (_, y) :: w => ende y w

/-- Jeder Ort x dreht seine Farbe um g x; h x ist die Umkehrung. Aus einem Schritt U von x nach y
    wird dabei g(x)·U·h(y). -/
def gedreht (n : Nat) {Ort : Type} (g h : Ort → Mat α) : Ort → Weg Ort α → Weg Ort α
  | _, [] => []
  | x, (U, y) :: w => (mal n (mal n (g x) U) (h y), y) :: gedreht n g h y w

/-- Auf einem Weg bleiben nur die Drehungen am Anfang und am Ende übrig. -/
theorem Weg_gedreht (n : Nat) {Ort : Type} (g h : Ort → Mat α)
    (hg : ∀ x, Gleich n (mal n (h x) (g x)) eins) (w : Weg Ort α) (hw : w ≠ []) (x : Ort) :
    Gleich n (produkt n (gedreht n g h x w)) (mal n (mal n (g x) (produkt n w)) (h (ende x w))) := by
  induction w generalizing x with
  | nil => exact absurd rfl hw
  | cons s w ih =>
    obtain ⟨U, y⟩ := s
    cases w with
    | nil =>
      simp only [gedreht, produkt, ende]
      refine (mal_eins n _).trans (mal_gleich (mal_gleich (Gleich.rfl' n _) ?_) (Gleich.rfl' n _))
      exact (mal_eins n U).symm
    | cons s' w' =>
      have h1 := ih (by simp) y
      rw [gedreht, produkt, produkt, ende]
      refine (mal_gleich (Gleich.rfl' n _) h1).trans ?_
      generalize produkt n (s' :: w') = P
      generalize h (ende y (s' :: w')) = H
      -- (g U h)(g' P H) = (g (U P)) H wegen h g' = 1
      have e1 : mal n (mal n (mal n (g x) U) (h y)) (mal n (mal n (g y) P) H) =
          mal n (mal n (mal n (g x) U) (mal n (mal n (h y) (g y)) P)) H := by
        simp only [mal_assoz]
      have e2 : mal n (mal n (g x) (mal n U P)) H = mal n (mal n (mal n (g x) U) P) H := by
        simp only [mal_assoz]
      rw [e1, e2]
      exact mal_gleich (mal_gleich (Gleich.rfl' n _)
        ((mal_gleich (hg y) (Gleich.rfl' n P)).trans (eins_mal n P))) (Gleich.rfl' n H)

/-- Dreht jeder Ort seine Farbe für sich, so bleibt die Spur auf jedem geschlossenen Weg gleich:
    für jede Größe n, jede Länge des Wegs und jedes Gitter. -/
theorem geschlossener_Weg (n : Nat) {Ort : Type} (g h : Ort → Mat α)
    (hg : ∀ x, Gleich n (mal n (h x) (g x)) eins) (w : Weg Ort α) (x : Ort) (hx : ende x w = x) :
    spur n (produkt n (gedreht n g h x w)) = spur n (produkt n w) := by
  cases w with
  | nil => rfl
  | cons s w =>
    rw [spur_gleich (Weg_gedreht n g h hg (s :: w) (by simp) x), hx, spur_tausch, ← mal_assoz]
    exact spur_gleich ((mal_gleich (hg x) (Gleich.rfl' n _)).trans (eins_mal n _))

/-- Rückwärts über eine Kante: Ist U' die Umkehrung von U, so ist auch die gedrehte Kante von y nach
    x die Umkehrung der gedrehten von x nach y. -/
theorem rueckwaerts (n : Nat) {Ort : Type} (g h : Ort → Mat α)
    (hg : ∀ x, Gleich n (mal n (h x) (g x)) eins) (gh : ∀ x, Gleich n (mal n (g x) (h x)) eins)
    (U U' : Mat α) (hU : Gleich n (mal n U U') eins) (x y : Ort) :
    Gleich n (mal n (mal n (mal n (g x) U) (h y)) (mal n (mal n (g y) U') (h x))) eins := by
  have e1 : mal n (mal n (mal n (g x) U) (h y)) (mal n (mal n (g y) U') (h x)) =
      mal n (mal n (g x) (mal n U (mal n (mal n (h y) (g y)) U'))) (h x) := by
    simp only [mal_assoz]
  rw [e1]
  have e2 : Gleich n (mal n U (mal n (mal n (h y) (g y)) U')) eins :=
    (mal_gleich (Gleich.rfl' n U) ((mal_gleich (hg y) (Gleich.rfl' n U')).trans
      (eins_mal n U'))).trans hU
  exact (mal_gleich ((mal_gleich (Gleich.rfl' n _) e2).trans (mal_eins n _))
    (Gleich.rfl' n _)).trans (gh x)

/-- Der Fall einer kleinen Fläche mit vier Kanten und den Ecken 1, 2, 3, 4. -/
theorem Flaeche (n : Nat) (g h : Nat → Mat α) (hg : ∀ x, Gleich n (mal n (h x) (g x)) eins)
    (U₁ U₂ U₃ U₄ : Mat α) :
    spur n (produkt n (gedreht n g h 1 [(U₁, 2), (U₂, 3), (U₃, 4), (U₄, 1)])) =
      spur n (produkt n ([(U₁, 2), (U₂, 3), (U₃, 4), (U₄, 1)] : Weg Nat α)) :=
  geschlossener_Weg n g h hg _ 1 rfl

end

/-! ## Die beiden Zahlen -/

/-- Gleichung für C_A im Dokument: Aus |ω − 1|² = 4·sin²60° = 3 ist sin²60° = 3/4, und
    (2/3)·6·(3/4) = 3. Bei zwei Zuständen ist sin²90° = 1 und (2/2)·2·1 = 2. -/
theorem Formel_CA : Bruch.gleich (Bruch.mal (Bruch.mal (2, 3) (6, 1)) (3, 4)) (3, 1) = true ∧
    Bruch.gleich (Bruch.mal (Bruch.mal (2, 2) (2, 1)) (1, 1)) (2, 1) = true := by decide

/-- Aus C_A = 3 werden 11/3·C_A = 11 und 34/3·C_A² = 102. -/
theorem elf_und_hundertzwei : Bruch.gleich (Bruch.mal (11, 3) (3, 1)) (11, 1) = true ∧
    Bruch.gleich (Bruch.mal (34, 3) (Bruch.quadrat (3, 1))) (102, 1) = true := by decide

/-- Mit N Quarksorten sind es 11 − 2N/3 = (33 − 2N)/3 und 102 − 38N/3 = (306 − 38N)/3. Beide sind
    genau für N ≤ 8 positiv, die erste allein bis N = 16. -/
theorem bis_acht_Sorten (N : Int) :
    (0 < 3 * 11 - 2 * N ∧ 0 < 3 * 102 - 38 * N ↔ N ≤ 8) ∧ (0 < 3 * 11 - 2 * N ↔ N ≤ 16) := by
  omega

/-! ## Woher die 12 und die −1 in der Elf kommen -/

/-- Die Stufen (2n + 1 − 2σ)·B einer Welle mit dem Spin σ längs des Felds sind 2B·(n + a) mit
    2a = 1 − 2σ. Ihre Summe ist bis auf einen festen Faktor a² − a + 1/6 (vorausgesetzt, als
    bekannte Zeta-Summe). Zwölfmal dieser Wert ist 12σ² − 1, hier mit s = 2σ geschrieben. -/
theorem Stufensumme {α : Type} [Lean.Grind.CommRing α] (a s : α) (h : 2 * a = 1 - s) : 12 * (a * a) - 12 * a + 2 = 3 * (s * s) - 1 := by
  have h2 : 12 * (a * a) - 12 * a + 2 = 3 * ((2 * a) * (2 * a)) - 6 * (2 * a) + 2 := by grind +ring
  rw [h2, h]; grind +ring

/-- Ohne Spin −1, beim Quark (s = 1) 2, beim Gluon (s = 2) 12 − 1 = 11. Mit C_A = 3 ist
    11/3·C_A = 11. -/
theorem zwoelf_minus_eins : 3 * (0 * 0) - 1 = (-1 : Int) ∧ 3 * (1 * 1) - 1 = (2 : Int) ∧
    3 * (2 * 2) = (12 : Int) ∧ 3 * (2 * 2) - 1 = (11 : Int) := by decide

/-- Von d Richtungen schwingt eine Welle in d − 2. Zwei davon sind die Drehsinne um das Feld, die
    übrigen d − 4 haben längs des Felds keinen Spin. Die Summe 2·11 − (d − 4) ist genau bei vier
    Richtungen 2·11. -/
theorem vier_Richtungen (d : Int) : 2 * 11 - (d - 4) = 2 * 11 ↔ d = 4 := by omega

/-- Dieselbe Zahl 1/12 steht in 2/9 = (3 − 1/3)/12 (Dok. 429) und in 11 = 12·(1 − 1/12). -/
theorem gleiches_Zwoelftel : Bruch.gleich (Bruch.mal (8, 3) (1, 12)) (2, 9) = true ∧
    Bruch.gleich (Bruch.mal (12, 1) (11, 12)) (11, 1) = true := by decide

/-- Woher die erste Hälfte des magnetischen Moments kommt. X und Y sind die Schritte in zwei
    Richtungen, als Abbildungen, die Summen achten; im Feld gilt X(Yu) = Y(Xu) + F(u). Für die Welle
    (a, b) steht links Wirbel und Quelle zusammen, rechts die Bewegung XX + YY für jede Richtung und
    dazu einmal F, das a und b ineinander dreht. -/
theorem Bewegung_gibt_F {α : Type} [Lean.Grind.CommRing α] (X Y F : α → α)
    (hX : ∀ u v, X (u + v) = X u + X v) (hY : ∀ u v, Y (u + v) = Y u + Y v)
    (h : ∀ u, X (Y u) = Y (X u) + F u) (a b : α) :
    X (X a + Y b) + Y (Y a) - Y (X b) = X (X a) + Y (Y a) + F b ∧
    Y (X a + Y b) + X (X b) - X (Y a) = X (X b) + Y (Y b) - F a := by
  rw [hX, hY, h b, h a]
  constructor <;> grind +ring

end FfgftPilot.Dok421Winkel
