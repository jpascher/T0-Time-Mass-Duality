/-
  Dok. 435 (Das schwingende Proton), Sätze 1 bis 5

  Bewiesen (im Lean-Prüfkern, ohne Mathlib), für jeden kommutativen Ring oder jeden geordneten Ring:
  * Satz 1: Im Gleichgewicht c = bR⁴ ist R·E = 4c und R³·E'' = 12c.
  * Satz 2: Eine Rückstellmatrix, die alle drei Stränge gleich behandelt, hat die Werte a+2b und zweimal
    a−b. Drei Feldenergien mit derselben Energie bei gleichen Halbmessern haben 4:1:1, 4:2:2 und 4:4:4.
  * Satz 3: Die Blöcke A = 2(I+J), B = 2(J−I), C = 4I; BB = 2A. Eliminiert man die Amplituden, so bleibt
    I+J, eliminiert man die Halbmesser, so bleibt 2I. Mit einem gemeinsamen Halbmesser bleiben 2, 4, 4.
  * Satz 4: Zwischen λ = 2 und λ = 4 gibt es keine Schwingung, gleich welche Trägheit die Halbmesser haben.
    Der Rand λ = 2 wird erreicht. Ein angehängter Schwingkreis, dessen eigene Frequenz höher liegt als die
    gesuchte, wirkt wie eine Trägheit und ändert daran nichts.
  * Satz 5: Die Nullstelle bei z² = 4 hängt weder von der Trägheit noch von der Dämpfung ab.

  Nicht Gegenstand des Beweises: dass das Proton so gebaut ist wie angesetzt, die Integrale über die
  Wellen, die Ableitungen der Energie (hier stehen die fertigen Matrizen), alle Zahlen und Messwerte.
-/
import FfgftPilot.Ordnung

namespace FfgftPilot.Dok435Schwingung
open Lean.Grind
open FfgftPilot.Ordnung
set_option grind.warning false
set_option maxHeartbeats 4000000

section Ring
variable {α : Type} [CommRing α]

/-- Satz 1: E = 3c/R + bR³ mit c = bR⁴, u = 1/R. Dann ist R·E = 4c. -/
theorem Satz1_energie (b c R u : α) (hu : R * u = 1) (h : c = b * R ^ 4) :
    R * (3 * c * u + b * R ^ 3) = 4 * c := by grind +ring

/-- Satz 1: E'' = 6c/R³ + 6bR; dann ist R³·E'' = 12c. -/
theorem Satz1_steif (b c R u : α) (hu : R * u = 1) (h : c = b * R ^ 4) :
    R ^ 3 * (6 * c * u ^ 3 + 6 * b * R) = 12 * c := by grind +ring

/-- Eine Matrix mit a auf der Diagonale und b daneben, angewandt auf (x,y,z). -/
def gleich (a b x y z : α) : α × α × α := (a * x + b * y + b * z, b * x + a * y + b * z, b * x + b * y + a * z)

/-- Satz 2: Die gleichphasige Schwingung hat den Wert a + 2b. -/
theorem Satz2_gemeinsam (a b x : α) : gleich a b x x x = ((a + 2 * b) * x, (a + 2 * b) * x, (a + 2 * b) * x) := by
  simp only [gleich, Prod.mk.injEq]; refine ⟨?_, ?_, ?_⟩ <;> grind +ring

/-- Satz 2: Jede Gegenbewegung (Summe null) hat den Wert a − b. -/
theorem Satz2_gegen (a b x y z : α) (h : x + y + z = 0) :
    gleich a b x y z = ((a - b) * x, (a - b) * y, (a - b) * z) := by
  simp only [gleich, Prod.mk.injEq]; refine ⟨?_, ?_, ?_⟩ <;> grind +ring

/-- Eine gleichmäßige Anregung trifft keine Gegenbewegung. -/
theorem unsichtbar (s x y z : α) (h : x + y + z = 0) : s * x + s * y + s * z = 0 := by grind +ring

/-- Satz 5: Ist q = 4 − z² null, so ist die Determinante p·q − 2 gleich −2, für jedes p. Die Antwort am
    Halbmesser, q/(p·q − 2), ist dort null, die an der Amplitude nicht. -/
theorem Satz5 (p z : α) (h : z * z = 4) : (4 - z * z = 0) ∧ p * (4 - z * z) - 2 = -2 := by
  constructor <;> grind +ring

end Ring

/-! ## Satz 2 und 3 mit ganzen Zahlen -/

/-- Satz 2: V = R₁R₂R₃ gibt (2,1), V = (ΣR/3)³ dreifach (8,2), V = ΣR³/3 gibt (4,0). -/
theorem Satz2_drei :
    ((2 : Int) + 2 * 1 = 4 ∧ (2 : Int) - 1 = 1) ∧ ((8 : Int) + 2 * 2 = 3 * 4 ∧ (8 : Int) - 2 = 3 * 2) ∧
    ((4 : Int) + 2 * 0 = 4 ∧ (4 : Int) - 0 = 4) := by decide

abbrev Mat := Fin 3 → Fin 3 → Int
def mal (X Y : Mat) : Mat := fun i j => X i 0 * Y 0 j + X i 1 * Y 1 j + X i 2 * Y 2 j
def I : Mat := fun i j => if i = j then 1 else 0
def J : Mat := fun _ _ => 1
def A : Mat := fun i j => 2 * (I i j + J i j)
def B : Mat := fun i j => 2 * (J i j - I i j)
/-- Achtfacher Kehrwert von A. -/
def A8 : Mat := fun i j => 4 * I i j - J i j

theorem Satz3_A8 : ∀ i j, mal A A8 i j = 8 * I i j := by decide
theorem Satz3_BB : ∀ i j, mal B B i j = 2 * A i j := by decide
/-- Amplituden eliminiert: 4·(A − B·B/4) = 4·(I + J). -/
theorem Satz3_statisch : ∀ i j, 4 * A i j - mal B B i j = 4 * (I i j + J i j) := by decide
/-- Halbmesser eliminiert: 8·(4I − B·A⁻¹·B) = 8·2I. -/
theorem Satz3_dynamisch : ∀ i j, 8 * (4 * I i j) - mal B (mal A8 B) i j = 8 * (2 * I i j) := by decide
/-- Ein gemeinsamer Halbmesser: Die Steifigkeit ist ΣA = 24, die Kopplung an jede Amplitude 4. Übrig bleibt
    3·(4I − 16J/24) = 12I − 2J, mit den Werten 3·2 und zweimal 3·4. -/
theorem Satz3_ein_halbmesser :
    (A 0 0 + A 0 1 + A 0 2 + A 1 0 + A 1 1 + A 1 2 + A 2 0 + A 2 1 + A 2 2 = 24) ∧
    (∀ j, B 0 j + B 1 j + B 2 j = 4) ∧ gleich (10 : Int) (-2) 1 1 1 = (3 * 2, 3 * 2, 3 * 2) ∧
    gleich (10 : Int) (-2) 1 (-1) 0 = (3 * 4, -(3 * 4), 0) := by decide

/-! ## Satz 4 -/

section Ordnung
variable {K : Type} [CommRing K] [Geordnet K]

/-- Sind zwei Größen nicht negativ und ihre Summe null, so ist die erste null. -/
theorem null_links {a b : K} (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a + b = 0) : a = 0 := by
  rcases (Geordnet.kleiner_gleich 0 a).1 ha with h1 | h1
  · exfalso
    have h2 := Geordnet.plus 0 a b h1
    have h3 : (0 : K) + b = b := by grind +ring
    rw [h3, h] at h2
    exact Geordnet.nicht_selbst _ (lt_of_le_of_lt hb h2)
  · exact h1.symm

theorem null_rechts {a b : K} (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a + b = 0) : b = 0 := by
  have h1 : b + a = 0 := by grind +ring
  exact null_links hb ha h1

/-- Ist ein Produkt mit positivem Faktor null, so ist der andere Faktor null. -/
theorem kuerze {a b : K} (ha : 0 < a) (h : a * b = 0) : b = 0 := by
  rcases Geordnet.vergleich b 0 with h1 | h1 | h1
  · exfalso
    have h2 := Geordnet.mal a (0 - b) ha (sub_pos.2 h1)
    have h3 : a * (0 - b) = 0 := by grind +ring
    rw [h3] at h2; exact Geordnet.nicht_selbst _ h2
  · exact h1
  · exfalso
    have h2 := Geordnet.mal a b ha h1
    rw [h] at h2; exact Geordnet.nicht_selbst _ h2

theorem quadrat_null {a : K} (h : a * a = 0) : a = 0 := by
  rcases Geordnet.vergleich a 0 with h1 | h1 | h1
  · exfalso
    have h2 := Geordnet.mal (0 - a) (0 - a) (sub_pos.2 h1) (sub_pos.2 h1)
    have h3 : (0 - a) * (0 - a) = 0 := by grind +ring
    rw [h3] at h2; exact Geordnet.nicht_selbst _ h2
  · exact h1
  · exact kuerze h1 h

/-- Satz 4: x sind die Auslenkungen der Halbmesser, a die der Amplituden, w = M·x die Trägheitskräfte der
    Halbmesser mit irgendeiner Trägheit M, für die x·w ≥ 0 ist. Für 2 < l < 4 gibt es keine Lösung außer null. -/
theorem Satz4 (l x1 x2 x3 a1 a2 a3 w1 w2 w3 : K) (hl2 : 2 < l) (hl4 : l < 4) (h20 : (0 : K) < 2)
    (hw : 0 ≤ x1 * w1 + x2 * w2 + x3 * w3)
    (r1 : 4 * x1 + 2 * x2 + 2 * x3 + (2 * a2 + 2 * a3) = l * w1)
    (r2 : 2 * x1 + 4 * x2 + 2 * x3 + (2 * a1 + 2 * a3) = l * w2)
    (r3 : 2 * x1 + 2 * x2 + 4 * x3 + (2 * a1 + 2 * a2) = l * w3)
    (s1 : 2 * x2 + 2 * x3 + 4 * a1 = l * a1)
    (s2 : 2 * x1 + 2 * x3 + 4 * a2 = l * a2)
    (s3 : 2 * x1 + 2 * x2 + 4 * a3 = l * a3) :
    (x1 = 0 ∧ x2 = 0 ∧ x3 = 0) ∧ (a1 = 0 ∧ a2 = 0 ∧ a3 = 0) := by
  have hs : 0 < 4 - l := sub_pos.2 hl4
  have ht : 0 < l - 2 := sub_pos.2 hl2
  have hl0 : 0 < l := Geordnet.weiter _ _ _ h20 hl2
  let S := x1 + x2 + x3
  have hq : 0 ≤ x1 * x1 + x2 * x2 + x3 * x3 + S * S :=
    add_nonneg (add_nonneg (add_nonneg (quadrat _) (quadrat _)) (quadrat _)) (quadrat _)
  have key : ((l - 2) * 2) * (x1 * x1 + x2 * x2 + x3 * x3 + S * S)
      + ((4 - l) * l) * (x1 * w1 + x2 * w2 + x3 * w3) = 0 := by
    simp only [S]
    have e1 : (4 - l) * a1 = -(2 * x2 + 2 * x3) := by grind +ring
    have e2 : (4 - l) * a2 = -(2 * x1 + 2 * x3) := by grind +ring
    have e3 : (4 - l) * a3 = -(2 * x1 + 2 * x2) := by grind +ring
    have f : (4 - l) * l * (x1 * w1 + x2 * w2 + x3 * w3)
        = (4 - l) * (x1 * (4 * x1 + 2 * x2 + 2 * x3) + x2 * (2 * x1 + 4 * x2 + 2 * x3) + x3 * (2 * x1 + 2 * x2 + 4 * x3))
          + x1 * (2 * ((4 - l) * a2) + 2 * ((4 - l) * a3)) + x2 * (2 * ((4 - l) * a1) + 2 * ((4 - l) * a3))
          + x3 * (2 * ((4 - l) * a1) + 2 * ((4 - l) * a2)) := by
      have : (4 - l) * l * (x1 * w1 + x2 * w2 + x3 * w3)
          = (4 - l) * (x1 * (l * w1) + x2 * (l * w2) + x3 * (l * w3)) := by grind +ring
      rw [this, ← r1, ← r2, ← r3]; grind +ring
    rw [f, e1, e2, e3]; grind +ring
  have p1 : 0 < (l - 2) * 2 := Geordnet.mal _ _ ht h20
  have p2 : 0 < (4 - l) * l := Geordnet.mal _ _ hs hl0
  have n1 := null_links (mul_nonneg (le_of_lt p1) hq) (mul_nonneg (le_of_lt p2) hw) key
  have n2 := kuerze p1 n1
  have q12 := add_nonneg (quadrat x1) (quadrat x2)
  have q3 := null_links (add_nonneg q12 (quadrat x3)) (quadrat S) n2
  have q4 := null_links q12 (quadrat x3) q3
  have z1 : x1 = 0 := quadrat_null (null_links (quadrat x1) (quadrat x2) q4)
  have z2 : x2 = 0 := quadrat_null (null_rechts (quadrat x1) (quadrat x2) q4)
  have z3 : x3 = 0 := quadrat_null (null_rechts q12 (quadrat x3) q3)
  subst z1; subst z2; subst z3
  refine ⟨⟨rfl, rfl, rfl⟩, ?_, ?_, ?_⟩ <;> apply kuerze hs <;> grind +ring

/-- Satz 4, Zusatz: Ein Kreis (Trägheit m, Feder k) hängt am Halbmesser x; seine Auslenkung ist y. Liegt seine
    eigene Frequenz höher als die gesuchte (0 < k − l·m), so schwingt er gleichsinnig mit: x·y ≥ 0. -/
theorem Satz4_gleichsinnig (l m k x y : K) (hk : 0 < k) (hs : 0 < k - l * m)
    (h : k * (y - x) = l * (m * y)) : 0 ≤ x * y := by
  have h1 : k * (x * y) = (k - l * m) * (y * y) := by grind +ring
  apply le_of_mul_le hk
  have h2 : k * 0 = (0 : K) := by grind +ring
  rw [h2, h1]
  exact mul_nonneg (le_of_lt hs) (quadrat y)

/-- Seine Kraft auf den Halbmesser ist genau die einer zusätzlichen Trägheit: k(x − y) = −l·(m·y). -/
theorem Satz4_kraft {α : Type} [CommRing α] (l m k x y : α) (h : k * (y - x) = l * (m * y)) :
    k * (x - y) = -(l * (m * y)) := by grind +ring

end Ordnung

/-- Der untere Rand wird erreicht: l = 2 ohne eigene Trägheit der Halbmesser, x = (1,1,1), a = (−2,−2,−2). -/
theorem Satz4_rand : (4 * 1 + 2 * 1 + 2 * 1 + (2 * (-2) + 2 * (-2)) = (2 * 0 : Int)) ∧
    (2 * 1 + 2 * 1 + 4 * (-2) = (2 * (-2) : Int)) := by decide

/-- Satz 8: Auf dem Kreis hat eine Welle mit k Wirkungseinheiten im Spiegel das Vorzeichen (-1)^k. Hier steht statt
    des Vorzeichens die Zahl modulo 2; das Antiquark zählt eins mehr. Tragen fünf Stränge je mindestens eine Einheit
    und hat das Ganze die Parität des Protons (drei Quarks mit je einer Einheit), so sind es mindestens sechs. -/
theorem Satz8_mindestens_sechs (a b c d e : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c) (hd : 1 ≤ d) (he : 1 ≤ e)
    (h : (a + b + c + d + (e + 1)) % 2 = (1 + 1 + 1) % 2) : 6 ≤ a + b + c + d + e := by omega

/-- Sechs werden erreicht, und fünf Grundwellen haben die umgekehrte Parität. -/
theorem Satz8_scharf : (2 + 1 + 1 + 1 + (1 + 1)) % 2 = (1 + 1 + 1) % 2 ∧
    (1 + 1 + 1 + 1 + (1 + 1)) % 2 ≠ (1 + 1 + 1) % 2 := by decide

end FfgftPilot.Dok435Schwingung
