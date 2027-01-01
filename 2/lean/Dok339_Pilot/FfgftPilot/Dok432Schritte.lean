/-
  Dok. 432 (Der Teilchenzoo) — Ganz zählen, Knoten, Wellen und die Schritte der Kräfte

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Satz 5 in jedem Rechenbereich ohne Nullteiler, in dem keine ganze Zahl außer 0 null ist und in dem
    es einen Zeiger ζ von 4,5° gibt (ζ⁴⁰ = −1, ζ⁸ ≠ −1), also auch in den komplexen Zahlen: Von den 23
    Runden ist die Summe der T + m außen genau bei den freien null. Die Werte sind ±2 bei P, ±√10 bei
    S und ±√(10 ± 3√10) bei D und X; dazu die Differenzen T − m.
  * Satz 6 (a): die kleinsten ganzen Zahlen (a, b) zu jeder der 23 Runden, gesucht unter allen ganzen
    Zahlen; bei X zwei Paare, sonst eines. Wer die Außenwerte erhält, erhält auch a und b. (b) für alle
    ganzen Zahlen. Ein Dreier aus D und X kann sich nicht in Freies auflösen.
  * „Wenige Teilnehmer“ für alle Vorgänge mit höchstens fünf; mit sechs gibt es ein Gegenbeispiel.
    „Knoten“: die ganze Tabelle.
  * Satz 7 in jedem Rechenbereich, die Erhaltung der r für beliebig viele Teilnehmer; dazu, dass die
    Welle r = 0 von K zu jeder Kopie die passende Änderung von k mitbringt.
  * Satz 9 (a) für Leitern jeder Länge, (b) für Leitern aus zwei und drei Sorten und für E, die beiden
    N und das Gegenstück von E.
  * Satz 10 als Folge daraus, wie der Tausch auf die Kopien wirkt; das ist innen nachgerechnet. Kehrt er
    die Phasen um, so sind alle drei Massen von E frei wählbar.
  * Die acht Farbschritte bleiben unter sich. Mit S von der Ladung 2/3 sind es genau fünfzehn Schritte,
    der neue ist 3(B − ℓ); mit W und beiden S genau 39. In jedem kommutativen Ring, in dem man durch 2
    und 3 teilen kann, ist die Basis angegeben und ihre Unabhängigkeit bewiesen.

  Nicht Gegenstand des Beweises: dass die komplexe Zahl e^{2πi/80} die Annahmen an ζ erfüllt und dass
  1, ζ, …, ζ³¹ über den ganzen Zahlen unabhängig sind (beides bekannt; das Zweite steht als Annahme im
  Satz `Satz6_a_Umwandlung`). Auch der Schluss von Satz 9 (a) auf ein weiteres neutrales
  Kraftteilchen ist keine Rechnung. Dass eine Ladung außen ganz zählt, dass die Vermittler unter sich
  bleiben und dass Massen eine Symmetrie achten, sind Setzungen. Nicht bewiesen sind die Angaben zu
  45 Schritten bei drei Kopien und zu zehn Vermittlern bei drei Wellen von K. Welches Teilchen
  welche Sorte ist, sagt kein Beweis.
-/
import FfgftPilot.Dok432Runden
import FfgftPilot.Dok431Torus

namespace FfgftPilot.Dok432Schritte

open FfgftPilot.Dok431Innen (plus minus neg takt kehr einheiten)
open FfgftPilot.Dok432Runden (runden dinge sorte Sorte sorten ziffer summeZeit summeMasse produkt
  rundeVon hat ruhend stellungen umlaeufe sorteS)

/-! ## Satz 5: Die Summe außen

  Außen wird jede der 80 Zahlen ein Winkel. Zu m = gᵃ gehört der Zeiger ζᵃ mit a·4,5°, zu T = 1/m der
  gespiegelte Zeiger ζ^(80−a). Eine Runde ist hier die Liste ihrer Winkel a. -/

/-- Die Zahl gᵃ innen. -/
def zahl (a : Nat) : Nat := (einheiten 4).getD a 0

/-- Die Winkel der 21 Runden, nach Sorten geordnet. -/
def winkelVon : Sorte → List (List Nat)
  | .L => [[20, 60]]
  | .E => [[10, 30], [50, 70]]
  | .N => [[5, 15, 45, 55], [25, 75, 65, 35]]
  | .K => [[4, 12, 36, 28], [44, 52, 76, 68]]
  | .P => [[8, 24, 72, 56], [16, 48, 64, 32]]
  | .S => [[2, 6, 18, 54], [14, 42, 46, 58], [22, 66, 38, 34], [26, 78, 74, 62]]
  | .D => [[1, 3, 9, 27], [13, 39, 37, 31], [41, 43, 49, 67], [53, 79, 77, 71]]
  | .X => [[7, 21, 63, 29], [11, 33, 19, 57], [17, 51, 73, 59], [23, 69, 47, 61]]

/-- Dazu die beiden Ziffern +1 und −1. -/
def winkel : List (List Nat) := [[0], [40]] ++ sorten.flatMap winkelVon

/-- Das sind genau die 23 Runden aus `Dok432Runden`, jede bei ihrer Sorte. Innen ist gᵃ·g⁸⁰⁻ᵃ = 1
    und −gᵃ = gᵃ⁺⁴⁰. -/
theorem Winkel_der_Runden :
    winkel.length = 23 ∧ (∀ o ∈ winkel, o.map zahl ∈ runden) ∧
    (∀ o ∈ runden, o ∈ winkel.map (·.map zahl)) ∧
    (∀ s ∈ sorten, ∀ o ∈ winkelVon s, sorte (o.map zahl) = s) ∧
    ((List.range 80).all fun a => kehr (zahl a) == zahl ((80 - a) % 80) &&
      neg 4 (zahl a) == zahl ((a + 40) % 80)) = true := by
  decide +kernel

/-- Der Grund im Beweis von Satz 5, innen: Nach der halben Runde ist aus m bei L und N genau −m
    geworden, bei E und K genau −T, bei einer gebundenen Runde keines von beiden. -/
theorem Satz5_Grund : ∀ o ∈ dinge, ∀ m ∈ o,
    let halb := Nat.repeat (takt 4) (o.length / 2) m
    (halb = neg 4 m ↔ sorte o = .L ∨ sorte o = .N) ∧
    (halb = neg 4 (kehr m) ↔ sorte o = .E ∨ sorte o = .K) := by
  decide +kernel

section
open Lean.Grind
set_option grind.warning false

/-- Ein Rechenbereich mit einem Zeiger ζ von 4,5°: Vierzigmal weitergedreht zeigt er nach hinten, nach
    achtmal noch nicht. Ein Produkt ist nur null, wenn ein Faktor null ist, und keine ganze Zahl außer
    0 ist null. Das gilt in den komplexen Zahlen mit ζ = e^{2πi/80}. -/
structure Zeiger (α : Type) [CommRing α] where
  z : α
  halb : z ^ 40 = -1
  nicht_frueher : z ^ 8 ≠ -1
  nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0
  zaehlt : ∀ n : Nat, (OfNat.ofNat n : α) = 0 → n = 0

variable {α : Type} [CommRing α]

/-- Σ(T + m) und Σ(T − m) einer Runde außen. -/
def aussenSumme (z : α) : List Nat → α
  | [] => 0
  | a :: o => z ^ (80 - a) + z ^ a + aussenSumme z o
def aussenDifferenz (z : α) : List Nat → α
  | [] => 0
  | a :: o => z ^ (80 - a) - z ^ a + aussenDifferenz z o

theorem kreis_faktor (z : α) (h : z ^ 40 = -1) :
    (z ^ 8 + 1) * (z ^ 32 - z ^ 24 + z ^ 16 - z ^ 8 + 1) = 0 := by grind +ring

/-- Kreisteilungsgleichung der achtzigsten Einheitswurzeln. -/
theorem Kreisteilung (Z : Zeiger α) : Z.z ^ 32 - Z.z ^ 24 + Z.z ^ 16 - Z.z ^ 8 + 1 = 0 :=
  (Z.nullteiler _ _ (kreis_faktor _ Z.halb)).resolve_left fun h =>
    Z.nicht_frueher (Dok432Runden.aus_plus_eins _ h)

/-- Potenzen von ζ einsetzen und mit den Ringregeln ausrechnen. -/
macro "aussenrechnen" : tactic => `(tactic|
  (simp only [aussenSumme, aussenDifferenz, Nat.reduceSub, CommRing.pow_zero]; grind +ring))

theorem quadrat_wie (x y c : α) (h : x = y ∨ x = -y) (hy : y * y = c) : x * x = c := by
  rcases h with rfl | rfl
  · exact hy
  · rw [CommRing.neg_mul, CommRing.mul_neg, CommRing.neg_neg, hy]

theorem aussen_LNEK (z : α) (h : z ^ 40 = -1) :
    (∀ o ∈ winkelVon .L ++ winkelVon .N, aussenSumme z o = 0 ∧ aussenDifferenz z o = 0) ∧
    ∀ o ∈ winkelVon .E ++ winkelVon .K, aussenSumme z o = 0 := by
  constructor <;> intro o ho <;>
    simp only [winkelVon, List.cons_append, List.nil_append, List.mem_cons, List.not_mem_nil,
      or_false] at ho
  · rcases ho with rfl | rfl | rfl <;> constructor <;> aussenrechnen
  · rcases ho with rfl | rfl | rfl | rfl <;> aussenrechnen

theorem aussen_PZ (z : α) (k : z ^ 32 - z ^ 24 + z ^ 16 - z ^ 8 + 1 = 0) :
    ∀ o ∈ [[0], [40]] ++ winkelVon .P,
      (aussenSumme z o = 2 ∨ aussenSumme z o = -2) ∧ aussenDifferenz z o = 0 := by
  intro o ho
  simp only [winkelVon, List.cons_append, List.nil_append, List.mem_cons, List.not_mem_nil,
    or_false] at ho
  rcases ho with rfl | rfl | rfl | rfl
  · exact ⟨Or.inl (by aussenrechnen), by aussenrechnen⟩
  · exact ⟨Or.inr (by aussenrechnen), by aussenrechnen⟩
  · exact ⟨Or.inl (by aussenrechnen), by aussenrechnen⟩
  · exact ⟨Or.inr (by aussenrechnen), by aussenrechnen⟩

theorem differenz_EK (z : α) (k : z ^ 32 - z ^ 24 + z ^ 16 - z ^ 8 + 1 = 0) :
    (∀ o ∈ winkelVon .E, aussenDifferenz z o * aussenDifferenz z o = -8) ∧
    ∀ o ∈ winkelVon .K, aussenDifferenz z o * aussenDifferenz z o = -20 := by
  have e : aussenDifferenz z [10, 30] * aussenDifferenz z [10, 30] = -8 := by aussenrechnen
  have f : aussenDifferenz z [4, 12, 36, 28] * aussenDifferenz z [4, 12, 36, 28] = -20 := by
    aussenrechnen
  constructor <;> intro o ho <;>
    simp only [winkelVon, List.mem_cons, List.not_mem_nil, or_false] at ho
  · rcases ho with rfl | rfl
    · exact e
    · exact quadrat_wie _ _ _ (Or.inr (by clear e f; aussenrechnen)) e
  · rcases ho with rfl | rfl
    · exact f
    · exact quadrat_wie _ _ _ (Or.inr (by clear e f; aussenrechnen)) f

theorem aussen_S (z : α) (h : z ^ 40 = -1) (k : z ^ 32 - z ^ 24 + z ^ 16 - z ^ 8 + 1 = 0) :
    ∀ o ∈ winkelVon .S, aussenSumme z o * aussenSumme z o = 10 ∧
      aussenDifferenz z o * aussenDifferenz z o = -2 := by
  have e : aussenSumme z [2, 6, 18, 54] * aussenSumme z [2, 6, 18, 54] = 10 := by
    clear h; aussenrechnen
  have f : aussenDifferenz z [2, 6, 18, 54] * aussenDifferenz z [2, 6, 18, 54] = -2 := by
    clear h; aussenrechnen
  intro o ho
  simp only [winkelVon, List.mem_cons, List.not_mem_nil, or_false] at ho
  rcases ho with rfl | rfl | rfl | rfl
  · exact ⟨e, f⟩
  · exact ⟨quadrat_wie _ _ _ (Or.inr (by clear e f k; aussenrechnen)) e,
      quadrat_wie _ _ _ (Or.inr (by clear e f k; aussenrechnen)) f⟩
  · exact ⟨quadrat_wie _ _ _ (Or.inr (by clear e f h; aussenrechnen)) e,
      quadrat_wie _ _ _ (Or.inl (by clear e f h; aussenrechnen)) f⟩
  · exact ⟨quadrat_wie _ _ _ (Or.inl (by clear e f h; aussenrechnen)) e,
      quadrat_wie _ _ _ (Or.inr (by clear e f h; aussenrechnen)) f⟩

/-- √10 außen: die Summe der T + m bei der ersten Runde S. -/
def wurzel10 (z : α) : α := aussenSumme z [2, 6, 18, 54]

theorem aussen_D (z : α) (h : z ^ 40 = -1) (k : z ^ 32 - z ^ 24 + z ^ 16 - z ^ 8 + 1 = 0) :
    ∀ o ∈ winkelVon .D, aussenSumme z o * aussenSumme z o = 10 + 3 * wurzel10 z ∧
      aussenDifferenz z o * aussenDifferenz z o = -(10 + wurzel10 z) := by
  have e : aussenSumme z [1, 3, 9, 27] * aussenSumme z [1, 3, 9, 27] = 10 + 3 * wurzel10 z := by
    unfold wurzel10; clear h; aussenrechnen
  have f : aussenDifferenz z [1, 3, 9, 27] * aussenDifferenz z [1, 3, 9, 27] =
      -(10 + wurzel10 z) := by unfold wurzel10; clear h; aussenrechnen
  intro o ho
  simp only [winkelVon, List.mem_cons, List.not_mem_nil, or_false] at ho
  rcases ho with rfl | rfl | rfl | rfl
  · exact ⟨e, f⟩
  · exact ⟨quadrat_wie _ _ _ (Or.inr (by clear e f h; aussenrechnen)) e,
      quadrat_wie _ _ _ (Or.inl (by clear e f h; aussenrechnen)) f⟩
  · exact ⟨quadrat_wie _ _ _ (Or.inr (by clear e f k; aussenrechnen)) e,
      quadrat_wie _ _ _ (Or.inr (by clear e f k; aussenrechnen)) f⟩
  · exact ⟨quadrat_wie _ _ _ (Or.inl (by clear e f h; aussenrechnen)) e,
      quadrat_wie _ _ _ (Or.inr (by clear e f h; aussenrechnen)) f⟩

theorem aussen_X (z : α) (h : z ^ 40 = -1) (k : z ^ 32 - z ^ 24 + z ^ 16 - z ^ 8 + 1 = 0) :
    ∀ o ∈ winkelVon .X, aussenSumme z o * aussenSumme z o = 10 - 3 * wurzel10 z ∧
      aussenDifferenz z o * aussenDifferenz z o = -(10 - wurzel10 z) := by
  have e : aussenSumme z [7, 21, 63, 29] * aussenSumme z [7, 21, 63, 29] = 10 - 3 * wurzel10 z := by
    unfold wurzel10; clear h; aussenrechnen
  have f : aussenDifferenz z [7, 21, 63, 29] * aussenDifferenz z [7, 21, 63, 29] =
      -(10 - wurzel10 z) := by unfold wurzel10; clear h; aussenrechnen
  intro o ho
  simp only [winkelVon, List.mem_cons, List.not_mem_nil, or_false] at ho
  rcases ho with rfl | rfl | rfl | rfl
  · exact ⟨e, f⟩
  · exact ⟨quadrat_wie _ _ _ (Or.inr (by clear e f h; aussenrechnen)) e,
      quadrat_wie _ _ _ (Or.inl (by clear e f h; aussenrechnen)) f⟩
  · exact ⟨quadrat_wie _ _ _ (Or.inl (by clear e f h; aussenrechnen)) e,
      quadrat_wie _ _ _ (Or.inr (by clear e f h; aussenrechnen)) f⟩
  · exact ⟨quadrat_wie _ _ _ (Or.inr (by clear e f k; aussenrechnen)) e,
      quadrat_wie _ _ _ (Or.inr (by clear e f k; aussenrechnen)) f⟩

/-- Die Werte außen, als Quadrate: Bei L und N sind Summe und Differenz null. Bei E und K ist die Summe
    null, das Quadrat der Differenz −8 und −20. Bei P und den Ziffern ist die Summe ±2, die Differenz
    null. Bei S sind die Quadrate 10 und −2, bei D 10 + 3w und −(10 + w), bei X 10 − 3w und −(10 − w)
    mit w² = 10. Die Differenz T − m ist rein imaginär, deshalb sind ihre Quadrate negativ; im Dokument
    steht ihr Betrag. -/
theorem Aussenwerte (Z : Zeiger α) : wurzel10 Z.z * wurzel10 Z.z = 10 ∧
    (∀ o ∈ winkelVon .L ++ winkelVon .N, aussenSumme Z.z o = 0 ∧ aussenDifferenz Z.z o = 0) ∧
    (∀ o ∈ winkelVon .E, aussenSumme Z.z o = 0 ∧ aussenDifferenz Z.z o * aussenDifferenz Z.z o = -8) ∧
    (∀ o ∈ winkelVon .K, aussenSumme Z.z o = 0 ∧ aussenDifferenz Z.z o * aussenDifferenz Z.z o = -20) ∧
    (∀ o ∈ [[0], [40]] ++ winkelVon .P,
      (aussenSumme Z.z o = 2 ∨ aussenSumme Z.z o = -2) ∧ aussenDifferenz Z.z o = 0) ∧
    (∀ o ∈ winkelVon .S, aussenSumme Z.z o * aussenSumme Z.z o = 10 ∧
      aussenDifferenz Z.z o * aussenDifferenz Z.z o = -2) ∧
    (∀ o ∈ winkelVon .D, aussenSumme Z.z o * aussenSumme Z.z o = 10 + 3 * wurzel10 Z.z ∧
      aussenDifferenz Z.z o * aussenDifferenz Z.z o = -(10 + wurzel10 Z.z)) ∧
    (∀ o ∈ winkelVon .X, aussenSumme Z.z o * aussenSumme Z.z o = 10 - 3 * wurzel10 Z.z ∧
      aussenDifferenz Z.z o * aussenDifferenz Z.z o = -(10 - wurzel10 Z.z)) := by
  have k := Kreisteilung Z
  have a := aussen_LNEK Z.z Z.halb
  have d := differenz_EK Z.z k
  have s := aussen_S Z.z Z.halb k
  exact ⟨(s [2, 6, 18, 54] (by simp [winkelVon])).1, a.1,
    fun o ho => ⟨a.2 o (List.mem_append_left _ ho), d.1 o ho⟩,
    fun o ho => ⟨a.2 o (List.mem_append_right _ ho), d.2 o ho⟩,
    aussen_PZ Z.z k, s, aussen_D Z.z Z.halb k, aussen_X Z.z Z.halb k⟩

/-! ### Aus den Werten folgt, wo es null ist -/

theorem null_quadrat (x c : α) (h : x * x = c) (h0 : x = 0) : c = 0 := by
  rw [← h, h0, CommRing.zero_mul]
theorem ohne_minus (c : α) (h : -c = 0) : c = 0 := (CommRing.neg_eq_zero c).1 h
theorem produkt_10 (w : α) (h : w * w = 10) :
    (10 + 3 * w) * (10 - 3 * w) = 10 ∧ (10 + w) * (10 - w) = 90 := by constructor <;> grind +ring
theorem aus_10_3 (w : α) (h : w * w = 10) (h0 : 10 + 3 * w = 0) : (10 : α) = 0 := by
  rw [← (produkt_10 w h).1, h0, CommRing.zero_mul]
theorem aus_10_m3 (w : α) (h : w * w = 10) (h0 : 10 - 3 * w = 0) : (10 : α) = 0 := by
  rw [← (produkt_10 w h).1, h0, CommRing.mul_zero]
theorem aus_10_1 (w : α) (h : w * w = 10) (h0 : -(10 + w) = 0) : (90 : α) = 0 := by
  rw [← (produkt_10 w h).2, ohne_minus _ h0, CommRing.zero_mul]
theorem aus_10_m1 (w : α) (h : w * w = 10) (h0 : -(10 - w) = 0) : (90 : α) = 0 := by
  rw [← (produkt_10 w h).2, ohne_minus _ h0, CommRing.mul_zero]

/-- Liegt o in einer der verketteten Listen, so liegt es auch in der ganzen. -/
macro "dabei" h:term : tactic => `(tactic| simp only [List.mem_append, $h:term, true_or, or_true])

/-- Zeigt eine Runde innen kein Drittel? -/
def istFrei (o : List Nat) : Bool :=
  Nat.beq (plus 4 (summeZeit (o.map zahl)) (summeMasse (o.map zahl))) 0
/-- Ist die Runde aus L, N, P oder eine Ziffer? -/
def ohneDifferenz (o : List Nat) : Bool :=
  (winkelVon .L ++ winkelVon .N ++ [[0], [40]] ++ winkelVon .P).contains o

theorem frei_nach_Sorten : (∀ o ∈ winkelVon .L ++ winkelVon .N ++ winkelVon .E ++ winkelVon .K,
      istFrei o = true) ∧
    (∀ o ∈ [[0], [40]] ++ winkelVon .P ++ winkelVon .S ++ winkelVon .D ++ winkelVon .X,
      istFrei o = false) ∧
    (∀ o ∈ winkelVon .E ++ winkelVon .K ++ winkelVon .S ++ winkelVon .D ++ winkelVon .X,
      ohneDifferenz o = false) := by
  decide +kernel

/-- Satz 5: Mit vier Ziffern ist bei jeder der 23 Runden die Summe der T + m außen genau dann null,
    wenn die Runde frei ist, wenn also Σ(T + m) innen null ist. -/
theorem Satz5 (Z : Zeiger α) : ∀ o ∈ winkel, aussenSumme Z.z o = 0 ↔ istFrei o = true := by
  obtain ⟨hw, hLN, hE, hK, hP, hS, hD, hX⟩ := Aussenwerte Z
  obtain ⟨fr, gb, _⟩ := frei_nach_Sorten
  have n2 : (2 : α) ≠ 0 := fun h => by have := Z.zaehlt 2 h; omega
  have n10 : (10 : α) ≠ 0 := fun h => by have := Z.zaehlt 10 h; omega
  have ja : ∀ o, istFrei o = true → aussenSumme Z.z o = 0 →
      (aussenSumme Z.z o = 0 ↔ istFrei o = true) := fun _ h1 h2 => ⟨fun _ => h1, fun _ => h2⟩
  have nein : ∀ o, istFrei o = false → aussenSumme Z.z o ≠ 0 →
      (aussenSumme Z.z o = 0 ↔ istFrei o = true) := fun _ h1 h2 =>
    ⟨fun h => absurd h h2, fun h => by rw [h1] at h; cases h⟩
  intro o ho
  simp only [winkel, sorten, List.flatMap_cons, List.flatMap_nil, List.mem_append, List.append_nil]
    at ho
  rcases ho with h | h | h | h | h | h | h | h | h
  · refine nein o (gb o (by dabei h)) fun h0 => ?_
    rcases (hP o (by simp only [List.mem_append]; exact Or.inl h)).1 with h1 | h1 <;>
      rw [h0] at h1
    · exact n2 h1.symm
    · exact n2 (ohne_minus _ h1.symm)
  · exact ja o (fr o (by dabei h)) (hLN o (by dabei h)).1
  · exact ja o (fr o (by dabei h)) (hE o h).1
  · exact nein o (gb o (by dabei h)) fun h0 =>
      n10 (aus_10_3 _ hw (null_quadrat _ _ (hD o h).1 h0))
  · exact nein o (gb o (by dabei h)) fun h0 =>
      n10 (aus_10_m3 _ hw (null_quadrat _ _ (hX o h).1 h0))
  · exact ja o (fr o (by dabei h)) (hLN o (by dabei h)).1
  · exact ja o (fr o (by dabei h)) (hK o h).1
  · exact nein o (gb o (by dabei h)) fun h0 => n10 (null_quadrat _ _ (hS o h).1 h0)
  · refine nein o (gb o (by dabei h)) fun h0 => ?_
    rcases (hP o (by simp only [List.mem_append]; exact Or.inr h)).1 with h1 | h1 <;>
      rw [h0] at h1
    · exact n2 h1.symm
    · exact n2 (ohne_minus _ h1.symm)

/-- „Auch für T − m stimmt es nicht“: Die Summe der T − m ist außen genau bei L, N, P und den Ziffern
    null, bei X also nicht, obwohl dort die Ziffer Σ(T − m) null ist (`Dok432Runden.sorte`). -/
theorem Differenz_aussen (Z : Zeiger α) :
    ∀ o ∈ winkel, aussenDifferenz Z.z o = 0 ↔ ohneDifferenz o = true := by
  obtain ⟨hw, hLN, hE, hK, hP, hS, hD, hX⟩ := Aussenwerte Z
  obtain ⟨_, _, un⟩ := frei_nach_Sorten
  have n : ∀ k : Nat, k ≠ 0 → (OfNat.ofNat k : α) ≠ 0 := fun k hk h => hk (Z.zaehlt k h)
  have ja : ∀ o, o ∈ winkelVon .L ++ winkelVon .N ++ [[0], [40]] ++ winkelVon .P →
      aussenDifferenz Z.z o = 0 → (aussenDifferenz Z.z o = 0 ↔ ohneDifferenz o = true) :=
    fun o h1 h2 => ⟨fun _ => by simpa [ohneDifferenz] using h1, fun _ => h2⟩
  have nein : ∀ o, ohneDifferenz o = false → aussenDifferenz Z.z o ≠ 0 →
      (aussenDifferenz Z.z o = 0 ↔ ohneDifferenz o = true) := fun _ h1 h2 =>
    ⟨fun h => absurd h h2, fun h => by rw [h1] at h; cases h⟩
  intro o ho
  simp only [winkel, sorten, List.flatMap_cons, List.flatMap_nil, List.mem_append, List.append_nil]
    at ho
  rcases ho with h | h | h | h | h | h | h | h | h
  · exact ja o (by dabei h) (hP o (by simp only [List.mem_append]; exact Or.inl h)).2
  · exact ja o (by dabei h) (hLN o (by dabei h)).2
  · exact nein o (un o (by dabei h)) fun h0 =>
      n 8 (by decide) (ohne_minus _ (null_quadrat _ _ (hE o h).2 h0))
  · exact nein o (un o (by dabei h)) fun h0 =>
      n 90 (by decide) (aus_10_1 _ hw (null_quadrat _ _ (hD o h).2 h0))
  · exact nein o (un o (by dabei h)) fun h0 =>
      n 90 (by decide) (aus_10_m1 _ hw (null_quadrat _ _ (hX o h).2 h0))
  · exact ja o (by dabei h) (hLN o (by dabei h)).2
  · exact nein o (un o (by dabei h)) fun h0 =>
      n 20 (by decide) (ohne_minus _ (null_quadrat _ _ (hK o h).2 h0))
  · exact nein o (un o (by dabei h)) fun h0 =>
      n 2 (by decide) (ohne_minus _ (null_quadrat _ _ (hS o h).2 h0))
  · exact ja o (by dabei h) (hP o (by simp only [List.mem_append]; exact Or.inr h)).2
end

/-! ## Satz 6 (a): Die kleinsten ganzen Zahlen -/

/-- Die drei Eigenschaften aus Satz 6 (a) für ganze Zahlen a und b: Die Reste beim Teilen durch drei
    sind t und m. Es ist a + b = 0 genau dann, wenn p gilt, und a − b = 0 genau dann, wenn d gilt. -/
def Passt (t m : Int) (p d : Prop) (a b : Int) : Prop :=
  (a - t) % 3 = 0 ∧ (b - m) % 3 = 0 ∧ (a + b = 0 ↔ p) ∧ (a - b = 0 ↔ d)

/-- Unter allen ganzen Zahlen mit diesen Eigenschaften ist a² + b² am kleinsten. -/
def Kleinste (t m : Int) (p d : Prop) (a b : Int) : Prop :=
  Passt t m p d a b ∧ ∀ a' b', Passt t m p d a' b' → a * a + b * b ≤ a' * a' + b' * b'

instance (t m : Int) (p d : Prop) [Decidable p] [Decidable d] (a b : Int) :
    Decidable (Passt t m p d a b) := by unfold Passt; infer_instance

theorem hoechstens_zwei (a b : Int) (h : a * a + b * b ≤ 5) :
    (-2 ≤ a ∧ a ≤ 2) ∧ (-2 ≤ b ∧ b ≤ 2) := by
  have ha := Dok431Torus.quadrat a
  have hb := Dok431Torus.quadrat b
  exact ⟨Dok431Torus.klein a 2 (by omega) (by omega), Dok431Torus.klein b 2 (by omega) (by omega)⟩

/-- Es genügt, die 25 Paare mit Beträgen bis 2 durchzusehen. -/
theorem kleinste_aus_Tafel (t m : Int) (p d : Prop) [Decidable p] [Decidable d] (N : Int)
    (hN : N ≤ 5) (L : List (Int × Int)) (hL : L ≠ [])
    (norm : ∀ x ∈ L, x.1 * x.1 + x.2 * x.2 = N)
    (tafel : ∀ i j : Fin 5, let a := (i.val : Int) - 2; let b := (j.val : Int) - 2
      (Passt t m p d a b ∧ a * a + b * b ≤ N) ↔ (a, b) ∈ L) (a b : Int) :
    Kleinste t m p d a b ↔ (a, b) ∈ L := by
  have im : ∀ a b : Int, a * a + b * b ≤ N → (Passt t m p d a b ↔ (a, b) ∈ L) := by
    intro a b h
    obtain ⟨⟨a1, a2⟩, b1, b2⟩ := hoechstens_zwei a b (by omega)
    obtain ⟨i, hi⟩ := Int.eq_ofNat_of_zero_le (show 0 ≤ a + 2 by omega)
    obtain ⟨j, hj⟩ := Int.eq_ofNat_of_zero_le (show 0 ≤ b + 2 by omega)
    have ea : a = (i : Int) - 2 := by omega
    have eb : b = (j : Int) - 2 := by omega
    subst ea eb
    have := tafel ⟨i, by omega⟩ ⟨j, by omega⟩
    simp only at this
    exact ⟨fun hp => this.1 ⟨hp, h⟩, fun hp => (this.2 hp).1⟩
  constructor
  · rintro ⟨h1, h2⟩
    match L, hL with
    | x :: _, _ =>
      have hx := norm x (by simp)
      have h3 := h2 x.1 x.2 ((im x.1 x.2 (by omega)).2 (by simp))
      exact (im a b (by omega)).1 h1
  · intro h
    have hn := norm _ h
    simp only at hn
    refine ⟨(im a b (by omega)).2 h, fun a' b' h' => ?_⟩
    by_cases hc : a' * a' + b' * b' ≤ N
    · have := norm _ ((im a' b' hc).1 h')
      simp only at this
      omega
    · omega

/-- Die kleinsten Paare (a, b) einer Runde: bei X mit den Ziffern ±(1, 1) die beiden Paare ±(−2, 1) und
    ±(1, −2), sonst das Paar der Ziffern (ΣT, Σm) selbst. -/
def kleinste (o : List Nat) : List (Int × Int) :=
  let t := ziffer (summeZeit (o.map zahl))
  let m := ziffer (summeMasse (o.map zahl))
  if winkelVon .X |>.contains o then [(-2 * t, m), (t, -2 * m)] else [(t, m)]

/-- Die elf Fälle, die vorkommen: Ziffern, die beiden Ja-Nein-Fragen und die kleinsten Paare. -/
def faelle : List (Int × Int × Bool × Bool × List (Int × Int)) :=
  [(0, 0, true, true, [(0, 0)]), (1, -1, true, false, [(1, -1)]), (-1, 1, true, false, [(-1, 1)]),
   (1, 0, false, false, [(1, 0)]), (-1, 0, false, false, [(-1, 0)]), (0, 1, false, false, [(0, 1)]),
   (0, -1, false, false, [(0, -1)]), (1, 1, false, false, [(-2, 1), (1, -2)]),
   (-1, -1, false, false, [(2, -1), (-1, 2)]), (1, 1, false, true, [(1, 1)]),
   (-1, -1, false, true, [(-1, -1)])]

theorem faelle_vollstaendig : ∀ o ∈ winkel, (ziffer (summeZeit (o.map zahl)),
    ziffer (summeMasse (o.map zahl)), istFrei o, ohneDifferenz o, kleinste o) ∈ faelle := by
  decide +kernel

theorem faelle_Tafel : ∀ f ∈ faelle, f.2.2.2.2 ≠ [] ∧
    (∀ x ∈ f.2.2.2.2, x.1 * x.1 + x.2 * x.2 = (f.2.2.2.2.map fun x => x.1 * x.1 + x.2 * x.2).headD 0) ∧
    (f.2.2.2.2.map fun x => x.1 * x.1 + x.2 * x.2).headD 0 ≤ 5 ∧
    ∀ i j : Fin 5, let a := (i.val : Int) - 2; let b := (j.val : Int) - 2
      (Passt f.1 f.2.1 (f.2.2.1 = true) (f.2.2.2.1 = true) a b ∧
        a * a + b * b ≤ (f.2.2.2.2.map fun x => x.1 * x.1 + x.2 * x.2).headD 0) ↔
      (a, b) ∈ f.2.2.2.2 := by
  decide +kernel

/-- Satz 6 (a), erster Teil: Zu jeder der 23 Runden sind die kleinsten ganzen Zahlen a und b, deren
    Reste ΣT und Σm sind, deren Summe genau dann null ist, wenn außen Σ(T + m) null ist, und deren
    Differenz genau dann null ist, wenn außen Σ(T − m) null ist, genau die Paare in `kleinste`. Bei X
    sind es zwei, die der Tausch von a und b verbindet, sonst ist es eines. -/
theorem Satz6_a {α : Type} [Lean.Grind.CommRing α] (Z : Zeiger α) : ∀ o ∈ winkel, ∀ a b : Int,
    Kleinste (ziffer (summeZeit (o.map zahl))) (ziffer (summeMasse (o.map zahl)))
      (aussenSumme Z.z o = 0) (aussenDifferenz Z.z o = 0) a b ↔ (a, b) ∈ kleinste o := by
  intro o ho a b
  have h1 : (aussenSumme Z.z o = 0) = (istFrei o = true) := propext (Satz5 Z o ho)
  have h2 : (aussenDifferenz Z.z o = 0) = (ohneDifferenz o = true) := propext (Differenz_aussen Z o ho)
  rw [h1, h2]
  have h3 := faelle_vollstaendig o ho
  obtain ⟨f1, f2, f3, f4⟩ := faelle_Tafel _ h3
  exact kleinste_aus_Tafel _ _ _ _ _ f3 _ f1 f2 f4 a b

/-- Die Tabelle nach Satz 6: die Werte (a, b) jeder Sorte. -/
def abWerte : Sorte → List (Int × Int)
  | .N | .L => [(0, 0)]
  | .E | .K => [(1, -1), (-1, 1)]
  | .D | .S => [(1, 0), (-1, 0), (0, 1), (0, -1)]
  | .X => [(2, -1), (-2, 1), (-1, 2), (1, -2)]
  | .P => [(1, 1), (-1, -1)]

/-- Sie sind genau die kleinsten Paare der Runden dieser Sorte; a + b ist 0 bei N, L, E und K, ±1 bei
    D, S und X und ±2 bei P. -/
theorem Tabelle_ab :
    (∀ s ∈ sorten, (∀ x ∈ abWerte s, x ∈ (winkelVon s).flatMap kleinste) ∧
      ∀ x ∈ (winkelVon s).flatMap kleinste, x ∈ abWerte s) ∧
    sorten.map (fun s => (abWerte s).map fun x => (x.1 + x.2).natAbs) =
      [[0], [0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [0], [0, 0], [1, 1, 1, 1], [2, 2]] := by
  decide +kernel

/-! ### Wer die Außenwerte erhält, erhält auch a und b -/

section
open Lean.Grind
set_option grind.warning false
variable {α : Type} [CommRing α]

/-- h 0 + h 1 + … + h (n − 1). -/
def summe (n : Nat) (h : Nat → α) : α := match n with
  | 0 => 0
  | n + 1 => summe n h + h n

theorem umstellen (a b c d : α) : a + b + (c + d) = a + c + (b + d) := by grind +ring
theorem summe_plus (n : Nat) (g h : Nat → α) :
    summe n (fun k => g k + h k) = summe n g + summe n h := by
  induction n with
  | zero => simp only [summe, CommRing.add_zero]
  | succ n ih => simp only [summe, ih, umstellen]
theorem summe_mal (n : Nat) (a : α) (h : Nat → α) :
    summe n (fun k => a * h k) = a * summe n h := by
  induction n with
  | zero => simp only [summe, CommRing.mul_zero]
  | succ n ih => simp only [summe, ih, CommRing.left_distrib]
theorem summe_null (n : Nat) : summe n (fun _ => (0 : α)) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [summe, ih, CommRing.add_zero]
theorem summe_eins (n : Nat) (j : Nat) (hj : j < n) (h : Nat → α) :
    summe n (fun k => if k = j then h k else 0) = h j := by
  have key : ∀ n, summe n (fun k => if k = j then h k else 0) = if j < n then h j else 0 := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih =>
      simp only [summe, ih]
      by_cases h1 : j < n
      · have h2 : ¬ n = j := by omega
        have h3 : j < n + 1 := by omega
        simp only [h1, h2, h3, if_true, if_false, CommRing.add_zero]
      · by_cases h2 : n = j
        · subst h2
          simp only [Nat.lt_irrefl, Nat.lt_succ_self, if_true, if_false, CommRing.zero_add]
        · have h3 : ¬ j < n + 1 := by omega
          simp only [h1, h2, h3, if_false, CommRing.add_zero]
  rw [key]; simp only [hj, if_true]

/-- Der Außenwert einer Sammlung: die Summe der Zeiger aller ihrer m. -/
def aussenwert (z : α) : List Nat → α
  | [] => 0
  | a :: o => z ^ a + aussenwert z o

/-- ζᵃ als Verbindung von 1, ζ, …, ζ³¹, als Liste von Paaren (Vorzahl, Potenz): Wegen ζ⁴⁰ = −1 genügt
    a < 40, und ζ³²⁺ʳ ist ζ²⁴⁺ʳ − ζ¹⁶⁺ʳ + ζ⁸⁺ʳ − ζʳ. -/
def unter32 (a : Nat) : List (Int × Nat) :=
  let s : Int := if a < 40 then 1 else -1
  let e := a % 40
  if e < 32 then [(s, e)] else [(s, e - 8), (-s, e - 16), (s, e - 24), (-s, e - 32)]

/-- Die ganze Vorzahl von ζⁱ in einer solchen Liste und im Außenwert einer Sammlung. -/
def vorzahlL : List (Int × Nat) → Nat → Int
  | [], _ => 0
  | t :: l, i => if i = t.2 then t.1 + vorzahlL l i else vorzahlL l i
def vorzahl (o : List Nat) (i : Nat) : Int := vorzahlL (o.flatMap unter32) i

def wertL (z : α) : List (Int × Nat) → α
  | [] => 0
  | t :: l => (t.1 : α) * z ^ t.2 + wertL z l

theorem vierzig_weiter (z x : α) (h : z ^ 40 = -1) : z ^ 40 * x = (-1) * x := by rw [h]
theorem zweiunddreissig_weiter (z x : α) (k : z ^ 32 - z ^ 24 + z ^ 16 - z ^ 8 + 1 = 0) :
    z ^ 32 * x = z ^ 24 * x - z ^ 16 * x + z ^ 8 * x - x := by grind +ring
theorem vier_Glieder (s a b c d : α) :
    s * a + (-s * b + (s * c + (-s * d + 0))) = s * (a - b + c - d) := by grind +ring

theorem unter32_richtig (z : α) (h : z ^ 40 = -1)
    (k : z ^ 32 - z ^ 24 + z ^ 16 - z ^ 8 + 1 = 0) (a : Nat) (ha : a < 80) :
    wertL z (unter32 a) = z ^ a := by
  have key : ∀ e : Nat, e < 40 → ∀ s : Int, wertL z (if e < 32 then [(s, e)] else
      [(s, e - 8), (-s, e - 16), (s, e - 24), (-s, e - 32)]) = (s : α) * z ^ e := by
    intro e he s
    by_cases h3 : e < 32
    · simp only [h3, if_true, wertL, CommRing.add_zero]
    · obtain ⟨r, rfl⟩ : ∃ r, e = 32 + r := ⟨e - 32, by omega⟩
      have e1 : 32 + r - 8 = 24 + r := by omega
      have e2 : 32 + r - 16 = 16 + r := by omega
      have e3 : 32 + r - 24 = 8 + r := by omega
      have e4 : 32 + r - 32 = r := by omega
      simp only [h3, if_false, wertL, e1, e2, e3, e4, CommRing.pow_add, CommRing.intCast_neg]
      rw [zweiunddreissig_weiter z (z ^ r) k, vier_Glieder]
  by_cases h3 : a < 40
  · have e : a % 40 = a := Nat.mod_eq_of_lt h3
    simp only [unter32, h3, if_true, e, key a h3 1, CommRing.intCast_one, CommRing.one_mul]
  · obtain ⟨b, rfl⟩ : ∃ b, a = 40 + b := ⟨a - 40, by omega⟩
    have hb : b < 40 := by omega
    have e : (40 + b) % 40 = b := by omega
    simp only [unter32, h3, if_false, e, key b hb (-1), CommRing.pow_add, vierzig_weiter z _ h,
      CommRing.intCast_neg_one]

theorem unter32_klein (a : Nat) : ∀ t ∈ unter32 a, t.2 < 32 := by
  intro t ht
  have h40 : a % 40 < 40 := Nat.mod_lt _ (by decide)
  simp only [unter32] at ht
  split at ht
  · simp at ht; rw [ht]; assumption
  · simp at ht
    rcases ht with rfl | rfl | rfl | rfl <;> simp only <;> omega

theorem wertL_append (z : α) (l l' : List (Int × Nat)) :
    wertL z (l ++ l') = wertL z l + wertL z l' := by
  induction l with
  | nil => simp only [List.nil_append, wertL, CommRing.zero_add]
  | cons t l ih => simp only [List.cons_append, wertL, ih, CommRing.add_assoc]

theorem wertL_vorzahl (z : α) (l : List (Int × Nat)) (h : ∀ t ∈ l, t.2 < 32) :
    wertL z l = summe 32 fun i => (vorzahlL l i : α) * z ^ i := by
  induction l with
  | nil => simp only [wertL, vorzahlL, CommRing.intCast_zero, CommRing.zero_mul, summe_null]
  | cons t l ih =>
    have e : (fun i => ((vorzahlL (t :: l) i : Int) : α) * z ^ i) =
        fun i => (if i = t.2 then (t.1 : α) * z ^ i else 0) + (vorzahlL l i : α) * z ^ i := by
      funext i
      simp only [vorzahlL]
      by_cases hi : i = t.2
      · simp only [hi, if_true, CommRing.intCast_add, CommRing.right_distrib]
      · simp only [hi, if_false, CommRing.zero_add]
    rw [e, summe_plus, summe_eins 32 t.2 (h t (by simp)) (fun i => (t.1 : α) * z ^ i), wertL,
      ih fun x hx => h x (by simp [hx])]

/-- Der Außenwert jeder Sammlung ist eine Verbindung von 1, ζ, …, ζ³¹ mit ganzen Vorzahlen. -/
theorem Aussenwert_ganze_Vorzahlen (Z : Zeiger α) (o : List Nat) (ho : ∀ a ∈ o, a < 80) :
    aussenwert Z.z o = summe 32 fun i => (vorzahl o i : α) * Z.z ^ i := by
  have h3 : aussenwert Z.z o = wertL Z.z (o.flatMap unter32) := by
    induction o with
    | nil => rfl
    | cons a o ih =>
      rw [List.flatMap_cons, wertL_append, aussenwert,
        unter32_richtig Z.z Z.halb (Kreisteilung Z) a (ho a (by simp)),
        ih fun x hx => ho x (by simp [hx])]
  rw [h3]
  refine wertL_vorzahl Z.z _ fun t ht => ?_
  obtain ⟨a, _, ha⟩ := List.mem_flatMap.1 ht
  exact unter32_klein a t ha
end

theorem vorzahlL_append (l l' : List (Int × Nat)) (i : Nat) :
    vorzahlL (l ++ l') i = vorzahlL l i + vorzahlL l' i := by
  induction l with
  | nil => simp [vorzahlL]
  | cons t l ih => simp only [List.cons_append, vorzahlL, ih]; split <;> omega

/-- a und b, abgelesen an den Vorzahlen des Außenwerts. Mit w = ja und nein sind es die beiden
    Möglichkeiten, die zwei Paare auf die vier Runden X zu verteilen. -/
def ablesenA (w : Bool) (c : Nat → Int) : Int :=
  c 0 + c 2 - c 3 + c 10 + c 20 + if w then -2 * (c 7 - c 5) - c 11 else (c 7 - c 5) + 2 * c 11
def ablesenB (w : Bool) (c : Nat → Int) : Int :=
  c 0 - c 5 - c 10 - c 20 + if w then (c 7 - c 5) + 2 * c 11 else -2 * (c 7 - c 5) - c 11
def verteilung (w : Bool) (o : List Nat) : Int × Int :=
  (ablesenA w (vorzahl o), ablesenB w (vorzahl o))

/-- Die Runde mit dem Winkel a. Der Tausch von T und m macht aus a den Winkel 80 − a, das Umkehren der
    Vorzeichen a + 40 (`Winkel_der_Runden`). -/
def rundeMit (a : Nat) : List Nat := (winkel.find? fun o => o.any (Nat.beq a)).getD []
def tausch (o : List Nat) : List Nat := rundeMit ((80 - o.headD 0) % 80)
def umkehr (o : List Nat) : List Nat := rundeMit ((o.headD 0 + 40) % 80)

/-- Beide Verteilungen wählen zu jeder Runde eines der kleinsten Paare, und Tausch und Umkehren nehmen
    sie mit. -/
theorem Verteilungen_passen : ∀ w ∈ [true, false], ∀ o ∈ winkel,
    verteilung w o ∈ kleinste o ∧
    verteilung w (tausch o) = ((verteilung w o).2, (verteilung w o).1) ∧
    verteilung w (umkehr o) = (-(verteilung w o).1, -(verteilung w o).2) := by
  decide +kernel

/-- Mehr Verteilungen dieser Art gibt es nicht. -/
theorem nur_zwei_Verteilungen (f : List Nat → Int × Int) (h1 : ∀ o ∈ winkel, f o ∈ kleinste o)
    (h2 : ∀ o ∈ winkel, f (tausch o) = ((f o).2, (f o).1))
    (h3 : ∀ o ∈ winkel, f (umkehr o) = (-(f o).1, -(f o).2)) :
    ∃ w, ∀ o ∈ winkel, f o = verteilung w o := by
  have a7 := h1 [7, 21, 63, 29] (by decide)
  have k7 : kleinste [7, 21, 63, 29] = [(-2, 1), (1, -2)] := by decide +kernel
  have a17 := h2 [7, 21, 63, 29] (by decide)
  have e17 : tausch [7, 21, 63, 29] = [17, 51, 73, 59] := by decide +kernel
  have a23 := h3 [7, 21, 63, 29] (by decide)
  have e23 : umkehr [7, 21, 63, 29] = [23, 69, 47, 61] := by decide +kernel
  have a11 := h3 [17, 51, 73, 59] (by decide)
  have e11 : umkehr [17, 51, 73, 59] = [11, 33, 19, 57] := by decide +kernel
  rw [k7] at a7
  rw [e17] at a17
  rw [e23] at a23
  rw [e11, a17] at a11
  have rest : ∀ w ∈ [true, false], ∀ o ∈ winkel,
      o ∈ winkelVon .X ∨ kleinste o = [verteilung w o] := by decide +kernel
  have fertig : ∀ w ∈ [true, false], f [7, 21, 63, 29] = verteilung w [7, 21, 63, 29] →
      ∀ o ∈ winkel, f o = verteilung w o := by
    intro w hw h7 o ho
    rcases rest w hw o ho with hx | hx
    · have v := Verteilungen_passen w hw
      have b17 := (v [7, 21, 63, 29] (by decide)).2.1
      have b23 := (v [7, 21, 63, 29] (by decide)).2.2
      have b11 := (v [17, 51, 73, 59] (by decide)).2.2
      rw [e17] at b17
      rw [e23] at b23
      rw [e11, b17] at b11
      simp only [winkelVon, List.mem_cons, List.not_mem_nil, or_false] at hx
      rcases hx with rfl | rfl | rfl | rfl
      · exact h7
      · rw [a11, b11, h7]
      · rw [a17, b17, h7]
      · rw [a23, b23, h7]
    · have := h1 o ho
      rw [hx] at this
      simpa using this
  simp only [List.mem_cons, List.not_mem_nil, or_false] at a7
  rcases a7 with a7 | a7
  · exact ⟨true, fertig true (by simp) (by rw [a7]; decide +kernel)⟩
  · exact ⟨false, fertig false (by simp) (by rw [a7]; decide +kernel)⟩

theorem ablesen_Sammlung (w : Bool) (A : List (List Nat)) :
    ablesenA w (vorzahl A.flatten) = (A.map fun o => (verteilung w o).1).sum ∧
    ablesenB w (vorzahl A.flatten) = (A.map fun o => (verteilung w o).2).sum := by
  induction A with
  | nil => cases w <;> decide
  | cons o A ih =>
    have e : ∀ i, vorzahl (o :: A).flatten i = vorzahl o i + vorzahl A.flatten i := by
      intro i
      simp only [vorzahl, List.flatten_cons, List.flatMap_append, vorzahlL_append]
    rw [List.map_cons, List.sum_cons, List.map_cons, List.sum_cons, ← ih.1, ← ih.2]
    simp only [verteilung, ablesenA, ablesenB, e]
    cases w <;> simp <;> omega

section
open Lean.Grind
set_option grind.warning false
variable {α : Type} [CommRing α]

theorem minus_Summen (z : α) (c d : Nat → Int) (h : summe 32 (fun i => (c i : α) * z ^ i) =
    summe 32 fun i => (d i : α) * z ^ i) :
    summe 32 (fun i => ((c i - d i : Int) : α) * z ^ i) = 0 := by
  have e : (fun i => ((c i - d i : Int) : α) * z ^ i) =
      fun i => (c i : α) * z ^ i + (-1) * ((d i : α) * z ^ i) := by
    funext i
    rw [CommRing.intCast_sub]
    generalize (c i : α) = a
    generalize (d i : α) = b
    generalize z ^ i = x
    grind +ring
  rw [e, summe_plus, summe_mal, h]
  generalize summe 32 (fun i => (d i : α) * z ^ i) = x
  grind +ring

/-- Satz 6 (a), letzter Teil: f verteile die kleinsten Paare so auf die Runden, dass Tausch und Umkehren
    der Vorzeichen sie mitnehmen. Haben zwei Sammlungen A und B außen denselben Wert, so stimmen auch
    Σa und Σb überein. Vorausgesetzt ist die bekannte Tatsache, dass 1, ζ, …, ζ³¹ über den ganzen
    Zahlen unabhängig sind. -/
theorem Satz6_a_Umwandlung (Z : Zeiger α)
    (unabhaengig : ∀ c : Nat → Int, summe 32 (fun i => (c i : α) * Z.z ^ i) = 0 →
      ∀ i, i < 32 → c i = 0)
    (f : List Nat → Int × Int) (h1 : ∀ o ∈ winkel, f o ∈ kleinste o)
    (h2 : ∀ o ∈ winkel, f (tausch o) = ((f o).2, (f o).1))
    (h3 : ∀ o ∈ winkel, f (umkehr o) = (-(f o).1, -(f o).2))
    (A B : List (List Nat)) (hA : ∀ o ∈ A, o ∈ winkel) (hB : ∀ o ∈ B, o ∈ winkel)
    (gleich : aussenwert Z.z A.flatten = aussenwert Z.z B.flatten) :
    (A.map fun o => (f o).1).sum = (B.map fun o => (f o).1).sum ∧
    (A.map fun o => (f o).2).sum = (B.map fun o => (f o).2).sum := by
  obtain ⟨w, hw⟩ := nur_zwei_Verteilungen f h1 h2 h3
  have k80 : ∀ o ∈ winkel, ∀ a ∈ o, a < 80 := by decide
  have ziehe : ∀ C : List (List Nat), (∀ o ∈ C, o ∈ winkel) →
      (∀ a ∈ C.flatten, a < 80) ∧ (C.map fun o => (f o).1) = (C.map fun o => (verteilung w o).1) ∧
      (C.map fun o => (f o).2) = (C.map fun o => (verteilung w o).2) := by
    intro C hC
    refine ⟨fun a ha => ?_, ?_, ?_⟩
    · obtain ⟨o, ho, hao⟩ := List.mem_flatten.1 ha
      exact k80 o (hC o ho) a hao
    · exact List.map_congr_left fun o ho => by rw [hw o (hC o ho)]
    · exact List.map_congr_left fun o ho => by rw [hw o (hC o ho)]
  obtain ⟨a1, a2, a3⟩ := ziehe A hA
  obtain ⟨b1, b2, b3⟩ := ziehe B hB
  rw [Aussenwert_ganze_Vorzahlen Z _ a1, Aussenwert_ganze_Vorzahlen Z _ b1] at gleich
  have hv := unabhaengig _ (minus_Summen Z.z _ _ gleich)
  have g : ∀ i, i < 32 → vorzahl A.flatten i = vorzahl B.flatten i := fun i hi => by
    have := hv i hi; omega
  rw [a2, a3, b2, b3, ← (ablesen_Sammlung w A).1, ← (ablesen_Sammlung w A).2,
    ← (ablesen_Sammlung w B).1, ← (ablesen_Sammlung w B).2]
  simp only [ablesenA, ablesenB, g 0 (by decide), g 2 (by decide), g 3 (by decide), g 5 (by decide),
    g 7 (by decide), g 10 (by decide), g 11 (by decide), g 20 (by decide), and_self]
end

/-! ## Satz 6 (b): Der Schutz des Dreiers -/

theorem drei_teilt_Faktor (u v : Int) (hu : u % 3 ≠ 0) (h : (u * v) % 3 = 0) : v % 3 = 0 := by
  rw [Int.mul_emod] at h
  have a : u % 3 = 1 ∨ u % 3 = 2 := by omega
  have b : v % 3 = 0 ∨ v % 3 = 1 ∨ v % 3 = 2 := by omega
  rcases a with a | a <;> rcases b with b | b | b <;> rw [a, b] at h <;> simp at h <;> omega

/-- Satz 6 (b), für alle ganzen Zahlen: Eine Ladung sei ⅓(αa + βb) mit α und β ohne gemeinsamen
    Teiler, und sie sei ganz bei allem, was kein Drittel zeigt (a + b durch drei teilbar). x und y seien
    die Änderungen von a und b. Bleibt die Ladung genau erhalten und dazu einer der beiden Reste, so
    bleibt auch der andere, und a + b ändert sich um ein Vielfaches von neun. -/
theorem Satz6_b (α β : Int) (teilerfremd : ∀ d : Int, d ∣ α → d ∣ β → d ∣ 1)
    (ganz : ∀ a b : Int, (a + b) % 3 = 0 → (α * a + β * b) % 3 = 0) (x y : Int)
    (ladung : α * x + β * y = 0) (rest : x % 3 = 0 ∨ y % 3 = 0) :
    x % 3 = 0 ∧ y % 3 = 0 ∧ (x + y) % 9 = 0 := by
  have h1 : (α - β) % 3 = 0 := by have := ganz 1 (-1) (by decide); omega
  have h2 : α % 3 ≠ 0 := fun h => by
    have h3 := teilerfremd 3 (Int.dvd_of_emod_eq_zero h) (Int.dvd_of_emod_eq_zero (by omega))
    omega
  have hx : x % 3 = 0 := by
    rcases rest with h | h
    · exact h
    · apply drei_teilt_Faktor α x h2
      obtain ⟨k, hk⟩ := Int.dvd_of_emod_eq_zero h
      rw [hk, Int.mul_left_comm] at ladung
      omega
  have hy : y % 3 = 0 := by
    apply drei_teilt_Faktor β y (by omega)
    obtain ⟨k, hk⟩ := Int.dvd_of_emod_eq_zero hx
    rw [hk, Int.mul_left_comm] at ladung
    omega
  obtain ⟨s, hs⟩ := Int.dvd_of_emod_eq_zero hx
  obtain ⟨r, hr⟩ := Int.dvd_of_emod_eq_zero hy
  refine ⟨hx, hy, ?_⟩
  -- mit x = 3s und y = 3r ist α(s + r) = (α − β)r
  obtain ⟨c, hc⟩ := Int.dvd_of_emod_eq_zero h1
  have h4 : (s + r) % 3 = 0 := by
    apply drei_teilt_Faktor α (s + r) h2
    have e : α * (s + r) = 3 * (c * r) := by
      have h5 : α * s + β * r = 0 := by
        rw [hs, hr, Int.mul_left_comm, Int.mul_left_comm β] at ladung
        omega
      have h6 : α = β + 3 * c := by omega
      rw [Int.mul_add]
      have h7 : α * r = β * r + 3 * (c * r) := by rw [h6, Int.add_mul, Int.mul_assoc]
      omega
    omega
  omega

/-- „Was daraus folgt“: Ein Dreier mit a + b = ±3 kann mit einer solchen Ladung nicht in etwas mit
    A + B = 0 übergehen: Bliebe die Ladung genau erhalten, so änderten sich beide Reste. -/
theorem Dreier_geschuetzt (α β : Int) (teilerfremd : ∀ d : Int, d ∣ α → d ∣ β → d ∣ 1)
    (ganz : ∀ a b : Int, (a + b) % 3 = 0 → (α * a + β * b) % 3 = 0) (a b A B : Int)
    (dreier : a + b = 3 ∨ a + b = -3) (freies : A + B = 0)
    (ladung : α * a + β * b = α * A + β * B) : (a - A) % 3 ≠ 0 ∧ (b - B) % 3 ≠ 0 := by
  have h : α * (a - A) + β * (b - B) = 0 := by rw [Int.mul_sub, Int.mul_sub]; omega
  constructor <;> intro hr
  · have := (Satz6_b α β teilerfremd ganz _ _ h (Or.inl hr)).2.2; omega
  · have := (Satz6_b α β teilerfremd ganz _ _ h (Or.inr hr)).2.2; omega

/-- Alle Dreier aus D und X mit gleichem Drittel, jeder einmal (die Nummern steigen). -/
def dreierDX : List (List (List Nat)) :=
  let l := (winkelVon .D ++ winkelVon .X).zipIdx
  let s := fun (o : List Nat) => plus 4 (summeZeit (o.map zahl)) (summeMasse (o.map zahl))
  l.flatMap fun x => (l.filter fun y => x.2 ≤ y.2 && s x.1 == s y.1).flatMap fun y =>
    (l.filter fun u => y.2 ≤ u.2 && s x.1 == s u.1).map fun u => [x.1, y.1, u.1]

/-- „Mit Dritteln allein könnten es alle 40 solchen Dreier“: Es sind 40. Jeder zeigt zusammen kein
    Drittel, und zu jedem gibt es eine freie Runde E oder N mit demselben Produkt und denselben Resten
    ΣT und Σm. Ganz gezählt ist a + b aber immer ±3, bei jeder Wahl der kleinsten Paare, und bei den
    freien Sorten 0. -/
theorem Dreier_DX : dreierDX.length = 40 ∧
    (dreierDX.all fun d =>
      let m := d.flatten.map zahl
      let f := (winkelVon .E ++ winkelVon .N).map (·.map zahl)
      f.any fun o => produkt o == produkt m && summeZeit o == summeZeit m &&
        summeMasse o == summeMasse m) = true ∧
    (dreierDX.all fun d => (kleinste (d.getD 0 [])).all fun x => (kleinste (d.getD 1 [])).all fun y =>
      (kleinste (d.getD 2 [])).all fun u =>
        (x.1 + x.2 + (y.1 + y.2) + (u.1 + u.2)).natAbs == 3) = true ∧
    ∀ s ∈ [Sorte.L, .E, .N, .K], ∀ x ∈ abWerte s, x.1 + x.2 = 0 := by
  decide +kernel

/-! ## Knoten und wenige Teilnehmer -/

/-- Die Tabelle „Knoten“: Ein x mit Produkt − gibt ein k mit Produkt + ab und wird zu y. -/
def knoten : List (Sorte × Sorte × Sorte) :=
  [(.N, .N, .L), (.E, .E, .L), (.D, .D, .L), (.X, .X, .L),
   (.E, .N, .K), (.N, .E, .K), (.D, .D, .K), (.D, .X, .K), (.X, .D, .K),
   (.D, .N, .S), (.N, .D, .S), (.D, .E, .S), (.E, .D, .S), (.X, .E, .S), (.E, .X, .S),
   (.D, .D, .P), (.X, .X, .P)]

/-- „Knoten“: Unter den Sorten N, E, D, X mit Produkt − und L, K, S, P mit Produkt + geht die Rechnung
    mit a und b genau in den Zeilen der Tabelle auf. Dabei verbindet K die beiden D miteinander, nicht
    eines mit sich selbst, und P ein D mit dem Gegenstück des anderen D, ebenso bei den X. -/
theorem Knoten :
    (∀ x ∈ [Sorte.N, .E, .D, .X], ∀ y ∈ [Sorte.N, .E, .D, .X], ∀ k ∈ [Sorte.L, .K, .S, .P],
      (∃ v ∈ abWerte x, ∃ w ∈ abWerte y, ∃ u ∈ abWerte k, v = (w.1 + u.1, w.2 + u.2)) ↔
        (x, y, k) ∈ knoten) ∧
    (∀ v ∈ abWerte .D, ∀ w ∈ abWerte .D, ∀ u ∈ abWerte .K, v = (w.1 + u.1, w.2 + u.2) →
      w = (v.2, v.1) ∧ v ≠ w) ∧
    ∀ s ∈ [Sorte.D, .X], ∀ v ∈ abWerte s, ∀ w ∈ abWerte s, ∀ u ∈ abWerte .P,
      v = (w.1 + u.1, w.2 + u.2) → w = (-v.2, -v.1) := by
  decide +kernel

/-- „In jeder Reihe eine Leiter“: Ordnet man die Werte der Sorten mit Produkt − nach a + b, so bilden
    sie in den Reihen 1, 0 und −1 die Leitern X, D, D, X und E, N, E und X, D, D, X. Von Sprosse zu
    Sprosse ändert sich (a, b) um (−1, 1), einen Wert von K. -/
theorem Leitern :
    let leiter : List (List (Int × Int)) := [[(2, -1), (1, 0), (0, 1), (-1, 2)],
      [(1, -1), (0, 0), (-1, 1)], [(1, -2), (0, -1), (-1, 0), (-2, 1)]]
    (∀ l ∈ leiter, ∀ p ∈ l.zip l.tail, p.2 = (p.1.1 - 1, p.1.2 + 1)) ∧ (-1, 1) ∈ abWerte .K ∧
    ∀ s ∈ [Sorte.N, .E, .D, .X], ∀ x ∈ abWerte s,
      (leiter.zip [1, 0, -1]).any (fun l => l.1.contains x && x.1 + x.2 == l.2) = true := by
  decide +kernel

/-- Wer an einem Vorgang teilnehmen kann: (a, b, Produkt) für jede Sorte. -/
def teilnehmer : List (Int × Int × Int) := sorten.flatMap fun s => (abWerte s).map fun x =>
  (x.1, x.2, if [Sorte.N, .E, .D, .X].contains s then -1 else 1)

def summeA (l : List (Int × Int × Int)) : Int := (l.map (·.1)).sum
def summeB (l : List (Int × Int × Int)) : Int := (l.map (·.2.1)).sum
/-- Zahl der Dinge mit Produkt − und das Produkt einer Sammlung. -/
def zahlMinus : List (Int × Int × Int) → Nat
  | [] => 0
  | x :: l => zahlMinus l + if x.2.2 = -1 then 1 else 0
def vorzeichen : List (Int × Int × Int) → Int
  | [] => 1
  | x :: l => x.2.2 * vorzeichen l

theorem teilnehmer_Schranken : ∀ x ∈ teilnehmer, (x.2.2 = 1 ∨ x.2.2 = -1) ∧
    x.1 + x.2.1 ≤ 2 - (if x.2.2 = -1 then 1 else 0) ∧
    -(x.1 + x.2.1) ≤ 2 - (if x.2.2 = -1 then 1 else 0) ∧
    x.1 ≤ 1 + (if x.2.2 = -1 then 1 else 0) ∧ -x.1 ≤ 1 + (if x.2.2 = -1 then 1 else 0) := by
  decide +kernel

theorem sammlung_Schranken (l : List (Int × Int × Int)) (h : ∀ x ∈ l, x ∈ teilnehmer) :
    vorzeichen l = (if zahlMinus l % 2 = 0 then 1 else -1) ∧
    summeA l + summeB l ≤ 2 * l.length - zahlMinus l ∧
    -(summeA l + summeB l) ≤ 2 * l.length - zahlMinus l ∧
    summeA l ≤ l.length + zahlMinus l ∧ -summeA l ≤ l.length + zahlMinus l := by
  induction l with
  | nil => simp [vorzeichen, zahlMinus, summeA, summeB]
  | cons x l ih =>
    obtain ⟨i1, i2, i3, i4, i5⟩ := ih fun y hy => h y (by simp [hy])
    obtain ⟨s1, s2, s3, s4, s5⟩ := teilnehmer_Schranken x (h x (by simp))
    obtain ⟨a, b, v⟩ := x
    simp only [summeA, summeB] at i2 i3 i4 i5
    simp only [vorzeichen, zahlMinus, summeA, summeB, List.map_cons, List.sum_cons,
      List.length_cons, i1] at s1 s2 s3 s4 s5 ⊢
    rcases s1 with rfl | rfl <;> simp at s2 s3 s4 s5 ⊢
    · refine ⟨by omega, by omega, by omega, by omega⟩
    · refine ⟨?_, by omega, by omega, by omega, by omega⟩
      split <;> split <;> omega

/-- „Wenige Teilnehmer“: A und B seien Sammlungen vorher und nachher, zusammen höchstens fünf Dinge.
    Bleiben das Produkt, die Ladung ⅓(2b − a) und der Rest ΣT erhalten, so bleiben a und b selbst
    erhalten. -/
theorem Wenige_Teilnehmer (A B : List (Int × Int × Int)) (hA : ∀ x ∈ A, x ∈ teilnehmer)
    (hB : ∀ x ∈ B, x ∈ teilnehmer) (anzahl : A.length + B.length ≤ 5)
    (produkt : vorzeichen A = vorzeichen B)
    (ladung : 2 * summeB A - summeA A = 2 * summeB B - summeA B)
    (rest : (summeA A - summeA B) % 3 = 0) : summeA A = summeA B ∧ summeB A = summeB B := by
  obtain ⟨a1, a2, a3, a4, a5⟩ := sammlung_Schranken A hA
  obtain ⟨b1, b2, b3, b4, b5⟩ := sammlung_Schranken B hB
  rw [a1, b1] at produkt
  have par : (zahlMinus A + zahlMinus B) % 2 = 0 := by
    split at produkt <;> split at produkt <;> omega
  omega

/-- Mit sechs Teilnehmern geht es: Drei P gehen über in das Gegenstück eines P, ein X und ein N.
    Produkt, Ladung und Reste stimmen, a und b ändern sich um 6 und 3. -/
theorem Sechs_Teilnehmer :
    let A : List (Int × Int × Int) := [(1, 1, 1), (1, 1, 1), (1, 1, 1)]
    let B : List (Int × Int × Int) := [(-1, -1, 1), (-2, 1, -1), (0, 0, -1)]
    (∀ x ∈ A ++ B, x ∈ teilnehmer) ∧ vorzeichen A = vorzeichen B ∧
    2 * summeB A - summeA A = 2 * summeB B - summeA B ∧ (summeA A - summeA B) % 3 = 0 ∧
    summeA A - summeA B = 6 ∧ summeB A - summeB B = 3 := by
  decide +kernel

/-! ## Satz 7: Kopie oder Welle -/

section
open Lean.Grind
set_option grind.warning false
variable {α : Type} [CommRing α]

theorem hoch_drei (w : α) (hw : w ^ 3 = 1) (r : Nat) : (w ^ r) ^ 3 = 1 := by
  rw [← Dok432Runden.pow_mul', Nat.mul_comm, Dok432Runden.pow_mul', hw, Dok432Runden.eins_hoch]

theorem dreimal_weiter (x y : α) (h : y ^ 3 = 1) : x = y ^ 2 * (y * x) := by grind +ring

/-- Satz 7 (a): ψ(j) sei die Stärke der Kopie j. ψ habe ein festes r: Von einer Kopie zur nächsten
    kommt die Phase wʳ mit w³ = 1 dazu. ψ habe ein festes k: Alle beteiligten Kopien haben dasselbe
    k + q·j (Satz 4). Ist ψ nicht überall null, so ist q = 0. Umgekehrt haben bei q = 0 alle Kopien
    dasselbe k. -/
theorem Satz7_a (w : α) (hw : w ^ 3 = 1) (ψ : Nat → α) (nicht_null : ∃ j, ψ j ≠ 0) (r : Nat)
    (welle : ∀ j, ψ (j + 1) = w ^ r * ψ j) (k q : Int) :
    (∃ κ : Int, ∀ j : Nat, ψ j ≠ 0 → (k + q * j) % 3 = κ % 3) ↔ q % 3 = 0 := by
  constructor
  · rintro ⟨κ, fest⟩
    obtain ⟨j, hj⟩ := nicht_null
    have h1 : ψ (j + 1) ≠ 0 := by
      intro h
      apply hj
      rw [dreimal_weiter (ψ j) (w ^ r) (hoch_drei w hw r), ← welle, h, CommRing.mul_zero]
    have a := fest j hj
    have b := fest (j + 1) h1
    have c : q * ((j + 1 : Nat) : Int) = q * (j : Int) + q := by
      rw [Int.natCast_add, Int.mul_add]; simp
    rw [c] at b
    omega
  · intro h
    refine ⟨k, fun j _ => ?_⟩
    rw [Int.add_emod, Int.mul_emod, h]
    simp

/-- Satz 7 (b): Ein Schritt führe auf der Kopie i von (k₁ + q₁i, q₁) nach (k₂ + q₂i, q₂), behandle also
    alle Kopien gleich, und er ändere q. Dann ändert er k auf verschiedenen Kopien um verschiedene
    Reste, auf den drei Kopien also um drei verschiedene. Ein Kraftteilchen mit einem festen k kann das
    nicht leisten. -/
theorem Satz7_b (k₁ q₁ k₂ q₂ : Int) (h : (q₂ - q₁) % 3 ≠ 0) :
    (∀ i j : Int, ((k₂ + q₂ * i) - (k₁ + q₁ * i)) % 3 = ((k₂ + q₂ * j) - (k₁ + q₁ * j)) % 3 →
      i % 3 = j % 3) ∧
    ¬ ∃ κ : Int, ∀ i ∈ [0, 1, 2], ((k₂ + q₂ * i) - (k₁ + q₁ * i)) % 3 = κ % 3 := by
  constructor
  · intro i j g
    have e : ((q₂ - q₁) * (i - j)) % 3 = 0 := by
      have e2 : (q₂ - q₁) * (i - j) =
          ((k₂ + q₂ * i) - (k₁ + q₁ * i)) - ((k₂ + q₂ * j) - (k₁ + q₁ * j)) := by grind +ring
      omega
    have := drei_teilt_Faktor _ _ h e
    omega
  · rintro ⟨κ, hκ⟩
    have a := hκ 0 (by simp)
    have b := hκ 1 (by simp)
    omega

/-- Satz 7 (b), zweiter Teil: Die Welle r = 0 von K enthält alle drei Kopien, und die Kopie j bringt
    k₃ + (q₂ − q₁)·j mit, denn K trägt den Unterschied der beiden q. Zu jeder Kopie i des Dings gibt es
    eine Kopie von K, die genau die nötige Änderung von k leistet, und zu verschiedenen Kopien i gehören
    verschiedene Kopien von K. -/
theorem Satz7_b_Welle (k₁ q₁ k₂ q₂ k₃ : Int) (h : (q₂ - q₁) % 3 ≠ 0) :
    (∀ i : Int, ∃ j ∈ [0, 1, 2], (k₃ + (q₂ - q₁) * j) % 3 =
      ((k₂ + q₂ * i) - (k₁ + q₁ * i)) % 3) ∧
    ∀ i i' j : Int, (k₃ + (q₂ - q₁) * j) % 3 = ((k₂ + q₂ * i) - (k₁ + q₁ * i)) % 3 →
      (k₃ + (q₂ - q₁) * j) % 3 = ((k₂ + q₂ * i') - (k₁ + q₁ * i')) % 3 → i % 3 = i' % 3 := by
  constructor
  · intro i
    have e : (k₂ + q₂ * i) - (k₁ + q₁ * i) = k₂ - k₁ + (q₂ - q₁) * i := by
      rw [Int.sub_mul]; omega
    rw [e]
    generalize (q₂ - q₁) * i = c
    have h' : (q₂ - q₁) % 3 = 1 ∨ (q₂ - q₁) % 3 = 2 := by omega
    generalize q₂ - q₁ = d at *
    have t : (k₂ - k₁ + c - k₃) % 3 = 0 ∨ (k₂ - k₁ + c - k₃) % 3 = 1 ∨
      (k₂ - k₁ + c - k₃) % 3 = 2 := by omega
    rcases t with t | t | t
    · exact ⟨0, by simp, by omega⟩
    · rcases h' with h' | h'
      · exact ⟨1, by simp, by omega⟩
      · exact ⟨2, by simp, by omega⟩
    · rcases h' with h' | h'
      · exact ⟨2, by simp, by omega⟩
      · exact ⟨1, by simp, by omega⟩
  · intro i i' j h1 h2
    exact (Satz7_b k₁ q₁ k₂ q₂ h).1 i i' (h1.symm.trans h2)

/-- Summe über die drei Kopien 0, 1, 2. -/
def drei (f : Nat → α) : α := f 0 + f 1 + f 2

/-- Stärke eines Vorgangs mit beliebig vielen Teilnehmern: A gibt zu jeder Wahl der Kopien eine Stärke,
    und der Teilnehmer mit der Zahl r ist eine Welle mit der Phase w^(r·j) auf der Kopie j. Wellen, die
    beim Vorgang entstehen, zählen mit −r, also mit 2r. -/
def staerke (w : α) : List Nat → (List Nat → α) → α
  | [], A => A []
  | r :: rs, A => drei fun j => w ^ (r * j) * staerke w rs fun l => A (j :: l)

/-- Alle Kopien um eins weiterrücken. -/
def ruecken (l : List Nat) : List Nat := l.map fun j => (j + 1) % 3

theorem staerke_ruecken (w : α) (hw : w ^ 3 = 1) (rs : List Nat) (A : List Nat → α) :
    w ^ rs.sum * staerke w rs (fun l => A (ruecken l)) = staerke w rs A := by
  induction rs generalizing A with
  | nil =>
    simp only [List.sum_nil, staerke, CommRing.pow_zero, CommRing.one_mul, ruecken, List.map_nil]
  | cons r rs ih =>
    have h := fun j => ih fun l => A (j :: l)
    have e : ∀ j, (fun l => A (ruecken (j :: l))) = fun l => A ((j + 1) % 3 :: ruecken l) :=
      fun j => rfl
    simp only [staerke, drei, List.sum_cons, CommRing.pow_add, e]
    rw [← h 0, ← h 1, ← h 2]
    have h3 := hoch_drei w hw r
    have p0 : w ^ (r * 0) = 1 := by rw [Nat.mul_zero, CommRing.pow_zero]
    have p1 : w ^ (r * 1) = w ^ r := by rw [Nat.mul_one]
    have p2 : w ^ (r * 2) = w ^ r * w ^ r := by rw [Nat.mul_two, CommRing.pow_add]
    simp only [p0, p1, p2, Nat.reduceAdd, Nat.reduceMod]
    generalize w ^ r = x at h3 ⊢
    generalize w ^ rs.sum = y
    generalize staerke w rs (fun l => A (0 :: ruecken l)) = a
    generalize staerke w rs (fun l => A (1 :: ruecken l)) = b
    generalize staerke w rs (fun l => A (2 :: ruecken l)) = c
    clear h ih e p0 p1 p2 hw
    grind +ring

theorem hoch_eins (w : α) (hw : w ^ 2 + w + 1 = 0) (h3 : (3 : α) ≠ 0) (r : Nat) (h : w ^ r = 1) :
    r % 3 = 0 := by
  have hw3 : w ^ 3 = 1 := by clear h3 h; grind +ring
  have e : r = 3 * (r / 3) + r % 3 := by omega
  have e2 : w ^ r = w ^ (r % 3) := by
    have e3 : w ^ r = w ^ (3 * (r / 3)) * w ^ (r % 3) := by rw [← CommRing.pow_add, ← e]
    rw [e3, Dok432Runden.pow_mul', hw3, Dok432Runden.eins_hoch, CommRing.one_mul]
  rw [e2] at h
  have : r % 3 = 0 ∨ r % 3 = 1 ∨ r % 3 = 2 := by omega
  rcases this with k | k | k
  · exact k
  · exfalso; rw [k] at h; apply h3; clear hw3 e e2 h3 k; grind +ring
  · exfalso; rw [k] at h; apply h3; clear hw3 e e2 h3 k; grind +ring

theorem gleich_bleibt (x y : α) (h : y * x = x) : (y - 1) * x = 0 := by grind +ring

/-- Satz 7 (c), erster Teil, für beliebig viele Teilnehmer: w sei eine echte dritte Einheitswurzel, und
    der Vorgang bevorzuge keine Kopie, ändere sich also nicht, wenn man alle Kopien um eins
    weiterrückt. Ist seine Stärke nicht null, so ist die Summe aller r durch drei teilbar. -/
theorem Satz7_c_Erhaltung (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (h3 : (3 : α) ≠ 0)
    (w : α) (hw : w ^ 2 + w + 1 = 0) (rs : List Nat) (A : List Nat → α)
    (gleich : ∀ l, A (ruecken l) = A l) (geht : staerke w rs A ≠ 0) : rs.sum % 3 = 0 := by
  have hw3 : w ^ 3 = 1 := by clear h3 geht nullteiler gleich; grind +ring
  have h := staerke_ruecken w hw3 rs A
  have e : (fun l => A (ruecken l)) = A := funext gleich
  rw [e] at h
  have h2 := (nullteiler _ _ (gleich_bleibt _ _ h)).resolve_right geht
  exact hoch_eins w hw h3 _ (Dok432Runden.aus_minus_eins _ h2)

/-- Der Vorgang E → N + K, bei dem die Kopie mitgenommen wird: Alle drei Teilnehmer haben dieselbe
    Kopie, und jede Kopie ist gleich stark. -/
def mitnehmen (g : α) : List Nat → α
  | [i, j, l] => if j = i ∧ l = i then g else 0
  | _ => 0

/-- Satz 7 (c), zweiter Teil: Wird die Kopie mitgenommen, so verbindet die Welle r = 0 von K jede der
    drei Wellen von E nur mit der Welle von N, die dasselbe r hat, und alle drei mit derselben Stärke
    3g. -/
theorem Satz7_c_gleich_stark (w g : α) (hw : w ^ 2 + w + 1 = 0) :
    ∀ r ∈ [0, 1, 2], ∀ s ∈ [0, 1, 2],
      staerke w [r, 2 * s, 0] (mitnehmen g) = if r = s then 3 * g else 0 := by
  intro r hr s hs
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hr hs
  rcases hr with rfl | rfl | rfl <;> rcases hs with rfl | rfl | rfl <;>
    simp [staerke, drei, mitnehmen, CommRing.pow_zero, CommRing.mul_zero, CommRing.add_zero,
      CommRing.zero_add] <;> grind +ring

/-! ## Schritte als Matrizen

  Ein Schritt macht aus dem Ding j das Ding i mit einer Stärke X i j. Die Vertauschung zweier Schritte
  ist XY − YX. -/

abbrev Mat (α : Type) := Nat → Nat → α

/-- Erst Y, dann X; gerechnet wird mit den Dingen 0, …, n − 1. -/
def hinter (n : Nat) (X Y : Mat α) : Mat α := fun i j => summe n fun k => X i k * Y k j
def vert (n : Nat) (X Y : Mat α) : Mat α := fun i j => hinter n X Y i j - hinter n Y X i j
/-- a·X + b·Y. -/
def verb (a : α) (X : Mat α) (b : α) (Y : Mat α) : Mat α := fun i j => a * X i j + b * Y i j

/-! ## Satz 9: Leitern

  Eine Leiter hat n Sorten 0, …, n − 1. W⁺ führt von i − 1 nach i mit der Stärke s i, W⁻ zurück mit der
  Stärke t i (bei komplexen Stärken die konjugierte). -/

def auf (n : Nat) (s : Nat → α) : Mat α := fun i j => if i = j + 1 ∧ i < n then s i else 0
def ab (n : Nat) (t : Nat → α) : Mat α := fun i j => if j = i + 1 ∧ j < n then t j else 0
/-- Das Quadrat der Stärke auf der Sprosse i; über und unter der Leiter ist es null. -/
def sprosse (n : Nat) (s t : Nat → α) (i : Nat) : α := if 1 ≤ i ∧ i < n then s i * t i else 0
/-- Ein neutraler Schritt lässt jede Sorte stehen. -/
def neutral (d : Nat → α) : Mat α := fun i j => if i = j then d i else 0

theorem hinter_auf_ab (n : Nat) (s t : Nat → α) :
    hinter n (auf n s) (ab n t) = neutral (sprosse n s t) := by
  funext i j
  simp only [hinter]
  by_cases hi : 1 ≤ i ∧ i < n
  · obtain ⟨m, rfl⟩ : ∃ m, i = m + 1 := ⟨i - 1, by omega⟩
    have e : (fun k => auf n s (m + 1) k * ab n t k j) =
        fun k => if k = m then (if m + 1 = j then s (m + 1) * t (m + 1) else 0) else 0 := by
      funext k
      by_cases hk : k = m
      · subst hk
        by_cases hj : k + 1 = j
        · subst hj
          simp only [auf, ab, hi.2, and_self, if_true]
        · have h2 : ¬ (j = k + 1 ∧ j < n) := by omega
          simp only [auf, ab, h2, hj, if_false, if_true, CommRing.mul_zero]
      · have h1 : ¬ (m + 1 = k + 1 ∧ m + 1 < n) := by omega
        simp only [auf, h1, hk, if_false, CommRing.zero_mul]
    rw [e, summe_eins n m (by omega) (fun _ => if m + 1 = j then s (m + 1) * t (m + 1) else 0)]
    simp only [neutral, sprosse, hi, and_self, if_true]
  · have e : (fun k => auf n s i k * ab n t k j) = fun _ => 0 := by
      funext k
      have h1 : ¬ (i = k + 1 ∧ i < n) := by omega
      simp only [auf, h1, if_false, CommRing.zero_mul]
    rw [e, summe_null]
    simp only [neutral, sprosse, hi, if_false, ite_self]

theorem hinter_ab_auf (n : Nat) (s t : Nat → α) :
    hinter n (ab n t) (auf n s) = neutral fun i => sprosse n s t (i + 1) := by
  funext i j
  simp only [hinter]
  by_cases hi : i + 1 < n
  · have e : (fun k => ab n t i k * auf n s k j) =
        fun k => if k = i + 1 then (if i = j then s (i + 1) * t (i + 1) else 0) else 0 := by
      funext k
      by_cases hk : k = i + 1
      · subst hk
        by_cases hj : i = j
        · subst hj
          simp only [auf, ab, hi, and_self, if_true, CommRing.mul_comm]
        · have h2 : ¬ (i + 1 = j + 1 ∧ i + 1 < n) := by omega
          simp only [auf, ab, h2, hj, if_false, if_true, CommRing.mul_zero]
      · have h1 : ¬ (k = i + 1 ∧ k < n) := by omega
        simp only [ab]
        rw [if_neg h1, if_neg hk, CommRing.zero_mul]
    rw [e, summe_eins n (i + 1) hi (fun _ => if i = j then s (i + 1) * t (i + 1) else 0)]
    have h1 : 1 ≤ i + 1 ∧ i + 1 < n := by omega
    simp only [neutral, sprosse, h1, and_self, if_true]
  · have e : (fun k => ab n t i k * auf n s k j) = fun _ => 0 := by
      funext k
      have h1 : ¬ (k = i + 1 ∧ k < n) := by omega
      simp only [ab, h1, if_false, CommRing.zero_mul]
    rw [e, summe_null]
    have h1 : ¬ (1 ≤ i + 1 ∧ i + 1 < n) := by omega
    simp only [neutral, sprosse, h1, if_false, ite_self]

/-- Satz 9 (a), Anfang, für Leitern jeder Länge: Die Vertauschung von W⁺ und W⁻ ist ein neutraler
    Schritt. Eine Sprosse gibt ihrer oberen Sorte das Quadrat ihrer Stärke, ihrer unteren das Negative
    davon. -/
theorem Leiter_Vertauschung (n : Nat) (s t : Nat → α) : vert n (auf n s) (ab n t) =
    neutral fun i => sprosse n s t i - sprosse n s t (i + 1) := by
  funext i j
  simp only [vert, hinter_auf_ab, hinter_ab_auf, neutral]
  split
  · rfl
  · exact CommRing.sub_self _

theorem kette (a b c : α) : a - b + (b - c) = a - c := by grind +ring

/-- Auf jeder Leiter ist die Summe dieser Zahlen null. -/
theorem Leiter_Summe (n : Nat) (s t : Nat → α) :
    summe n (fun i => sprosse n s t i - sprosse n s t (i + 1)) = 0 := by
  have key : ∀ m, summe m (fun i => sprosse n s t i - sprosse n s t (i + 1)) =
      sprosse n s t 0 - sprosse n s t m := by
    intro m
    induction m with
    | zero => rw [CommRing.sub_self]; rfl
    | succ m ih => simp only [summe, ih, kette]
  have h0 : sprosse n s t 0 = 0 := by simp only [sprosse]; rw [if_neg (by omega)]
  have h1 : sprosse n s t n = 0 := by simp only [sprosse]; rw [if_neg (by omega)]
  rw [key, h0, h1, CommRing.sub_self]

theorem summe_kongruent (f g : Nat → α) (m : Nat) (h : ∀ i, i < m → f i = g i) :
    summe m f = summe m g := by
  induction m with
  | zero => rfl
  | succ m ih => rw [summe, summe, ih fun i hi => h i (by omega), h m (by omega)]

theorem Ladungssumme (n : Nat) (c : Int) (x : α) :
    2 * summe n (fun i => x * ((c + 3 * (i : Int) : Int) : α)) =
      x * (((n : Int) * (2 * c + 3 * ((n : Int) - 1)) : Int) : α) := by
  induction n with
  | zero => simp [summe, CommRing.mul_zero, CommRing.intCast_zero]
  | succ n ih =>
    have e : ((n + 1 : Nat) : Int) * (2 * c + 3 * (((n + 1 : Nat) : Int) - 1)) =
        (n : Int) * (2 * c + 3 * ((n : Int) - 1)) + 2 * (c + 3 * (n : Int)) := by
      rw [Int.natCast_add]
      generalize (n : Int) = m
      simp only [Int.natCast_one]
      grind +ring
    have e2 : ∀ a b : Int, ((a + 2 * b : Int) : α) = (a : α) + 2 * (b : α) := by
      intro a b
      rw [CommRing.intCast_add, CommRing.intCast_mul, CommRing.intCast_ofNat]
    rw [e, summe, CommRing.left_distrib, ih, e2, CommRing.left_distrib x, CommRing.mul_left_comm 2 x]

theorem rest_null (y : α) (h : 0 - y = 0) : y = 0 := by grind +ring

/-- Satz 9 (a), für Leitern jeder Länge mit beliebigen Stärken: Die Ladungen steigen von Sprosse zu
    Sprosse um eins und sind Drittel, die keine ganzen Zahlen sind, (c + 3i)/3 mit c nicht durch drei
    teilbar. Ist die Vertauschung von W⁺ und W⁻ dort ein Vielfaches x der Ladung, so ist das Quadrat
    jeder Stärke null. Sobald das W auf der Leiter X, D, D, X etwas tut, ist sie also nicht das Licht.
    Bleiben die Vermittler unter sich, so braucht es ein weiteres neutrales Kraftteilchen. -/
theorem Satz9_a (ganz : ∀ (k : Int) (x : α), k ≠ 0 → (k : α) * x = 0 → x = 0) (n : Nat) (hn : 1 ≤ n)
    (s t : Nat → α) (c : Int) (drittel : c % 3 ≠ 0) (x : α) (licht : ∀ i, i < n →
      3 * vert n (auf n s) (ab n t) i i = x * ((c + 3 * (i : Int) : Int) : α)) :
    ∀ i, sprosse n s t i = 0 := by
  simp only [Leiter_Vertauschung, neutral, if_true] at licht
  have h1 := Ladungssumme n c x
  rw [← summe_kongruent _ _ n licht, summe_mal, Leiter_Summe n, CommRing.mul_zero,
    CommRing.mul_zero] at h1
  have hx : x = 0 := by
    refine ganz _ x ?_ (by rw [CommRing.mul_comm]; exact h1.symm)
    intro h
    rcases Int.mul_eq_zero.1 h with h | h <;> omega
  have h0 : sprosse n s t 0 = 0 := by simp only [sprosse]; rw [if_neg (by omega)]
  intro i
  induction i with
  | zero => exact h0
  | succ i ih =>
    by_cases hi : i < n
    · have h2 := licht i hi
      rw [hx, CommRing.zero_mul, ih] at h2
      exact rest_null _ (ganz 3 _ (by decide) (by rw [CommRing.intCast_ofNat]; exact h2))
    · simp only [sprosse]; rw [if_neg (by omega)]

/-- Gegenprobe zu Satz 9 (a): Auf der Leiter E, N, Gegenstück von E mit den Ladungen −1, 0, 1 und
    gleichen Stärken ist die Vertauschung genau die Ladung. „Ohne Quarks käme man mit W⁺, W⁻ und dem
    Licht aus.“ -/
theorem ohne_Quarks : ∀ i j : Fin 3, vert 3 (auf 3 fun _ => (1 : Int)) (ab 3 fun _ => 1) i j =
    if i = j then (i.val : Int) - 1 else 0 := by decide

theorem hinter_neutral_links (n : Nat) (d : Nat → α) (X : Mat α) (i j : Nat) (hi : i < n) :
    hinter n (neutral d) X i j = d i * X i j := by
  simp only [hinter]
  have e : (fun k => neutral d i k * X k j) = fun k => if k = i then d i * X k j else 0 := by
    funext k
    by_cases hk : k = i
    · subst hk; simp only [neutral, if_true]
    · have h1 : ¬ i = k := fun h => hk h.symm
      simp only [neutral, h1, hk, if_false, CommRing.zero_mul]
  rw [e, summe_eins n i hi (fun k => d i * X k j)]

theorem hinter_neutral_rechts (n : Nat) (d : Nat → α) (X : Mat α) (i j : Nat) (hj : j < n) :
    hinter n X (neutral d) i j = X i j * d j := by
  simp only [hinter]
  have e : (fun k => X i k * neutral d k j) = fun k => if k = j then X i k * d k else 0 := by
    funext k
    by_cases hk : k = j
    · subst hk; simp only [neutral, if_true]
    · simp only [neutral, hk, if_false, CommRing.mul_zero]
  rw [e, summe_eins n j hj (fun k => X i k * d k)]

theorem sprosse_Faktor (a b c d : α) : (b - c) * d - d * (a - b) = (2 * b - a - c) * d := by
  grind +ring

/-- Die Vertauschung des neutralen Schritts mit W⁺, auf der Sprosse von i nach i + 1. -/
theorem Leiter_zweimal (n : Nat) (s t : Nat → α) (i : Nat) (hi : i + 1 < n) :
    vert n (vert n (auf n s) (ab n t)) (auf n s) (i + 1) i =
      (2 * sprosse n s t (i + 1) - sprosse n s t i - sprosse n s t (i + 2)) * s (i + 1) := by
  rw [Leiter_Vertauschung]
  have h : auf n s (i + 1) i = s (i + 1) := by simp only [auf, hi, and_self, if_true]
  simp only [vert]
  rw [hinter_neutral_links n _ _ _ _ hi, hinter_neutral_rechts n _ _ _ _ (by omega), h]
  exact sprosse_Faktor _ _ _ _

theorem kuerzen (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (a b x : α) (hx : x ≠ 0)
    (h : a * x = b * x) : a = b := by
  have h1 : (a - b) * x = 0 := by
    rw [CommRing.sub_eq_add_neg, CommRing.right_distrib, h, CommRing.neg_mul, CommRing.add_neg_cancel]
  exact CommRing.sub_eq_zero_iff.1 ((nullteiler _ _ h1).resolve_right hx)

theorem zwei_Sorten (y x : α) (h : 2 * y - 0 - 0 = x) : 2 * y = x := by grind +ring
theorem drei_Sorten (y u x : α) (h : 2 * y - 0 - u = x) (k : 2 * u - y - 0 = x) :
    3 * (y - x) = 0 ∧ 3 * (u - x) = 0 := by constructor <;> grind +ring

/-- Satz 9 (b), Stärken: Genügt ein weiteres neutrales Kraftteilchen, so gibt es mit W⁺ wieder ein
    Vielfaches x von W⁺, auf allen Leitern dasselbe. Auf einer Leiter aus zwei Sorten ist dann das
    Quadrat der Stärke x/2, auf einer aus drei Sorten auf beiden Sprossen x. Es ist dort also doppelt
    so groß und die Stärke √2-mal so groß. -/
theorem Satz9_b_Staerken (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (h3 : (3 : α) ≠ 0)
    (x : α) (s t u v : Nat → α) (hs : s 1 ≠ 0) (hu : u 1 ≠ 0 ∧ u 2 ≠ 0)
    (zwei : vert 2 (vert 2 (auf 2 s) (ab 2 t)) (auf 2 s) = fun i j => x * auf 2 s i j)
    (drei : vert 3 (vert 3 (auf 3 u) (ab 3 v)) (auf 3 u) = fun i j => x * auf 3 u i j) :
    2 * (s 1 * t 1) = x ∧ u 1 * v 1 = x ∧ u 2 * v 2 = x ∧ u 1 * v 1 = 2 * (s 1 * t 1) := by
  have a := congrFun (congrFun zwei 1) 0
  have b := congrFun (congrFun drei 1) 0
  have c := congrFun (congrFun drei 2) 1
  rw [Leiter_zweimal 2 s t 0 (by decide)] at a
  rw [Leiter_zweimal 3 u v 0 (by decide)] at b
  rw [Leiter_zweimal 3 u v 1 (by decide)] at c
  have a' : 2 * (s 1 * t 1) - 0 - 0 = x := kuerzen nullteiler _ _ _ hs a
  have b' : 2 * (u 1 * v 1) - 0 - u 2 * v 2 = x := kuerzen nullteiler _ _ _ hu.1 b
  have c' : 2 * (u 2 * v 2) - u 1 * v 1 - 0 = x := kuerzen nullteiler _ _ _ hu.2 c
  obtain ⟨d, e⟩ := drei_Sorten _ _ _ b' c'
  have d' := CommRing.sub_eq_zero_iff.1 ((nullteiler _ _ d).resolve_left h3)
  have e' := CommRing.sub_eq_zero_iff.1 ((nullteiler _ _ e).resolve_left h3)
  exact ⟨zwei_Sorten _ _ a', d', e', by rw [d', zwei_Sorten _ _ a']⟩

/-- W⁺ und W⁻ zwischen E (0), den beiden N (1 und 2) und dem Gegenstück von E (3): v sind die Stärken
    von E zu den N, u die von den N zum Gegenstück. -/
def aufN (v₁ v₂ u₁ u₂ : α) : Mat α := fun i j => match i, j with
  | 1, 0 => v₁ | 2, 0 => v₂ | 3, 1 => u₁ | 3, 2 => u₂ | _, _ => 0
def abN (v₁ v₂ u₁ u₂ : α) : Mat α := fun i j => match i, j with
  | 0, 1 => v₁ | 0, 2 => v₂ | 1, 3 => u₁ | 2, 3 => u₂ | _, _ => 0

section
variable (v₁ v₂ u₁ u₂ w₁ w₂ y₁ y₂ x : α)
  (a1 : (v₁ * w₁ - y₁ * u₁) * v₁ + (v₁ * w₂ - y₁ * u₂) * v₂ - v₁ * (0 - (w₁ * v₁ + w₂ * v₂)) = x * v₁)
  (a2 : (v₂ * w₁ - y₂ * u₁) * v₁ + (v₂ * w₂ - y₂ * u₂) * v₂ - v₂ * (0 - (w₁ * v₁ + w₂ * v₂)) = x * v₂)
  (b1 : (u₁ * y₁ + u₂ * y₂ - 0) * u₁ - (u₁ * (v₁ * w₁ - y₁ * u₁) + u₂ * (v₂ * w₁ - y₂ * u₁)) = x * u₁)
  (b2 : (u₁ * y₁ + u₂ * y₂ - 0) * u₂ - (u₁ * (v₁ * w₂ - y₁ * u₂) + u₂ * (v₂ * w₂ - y₂ * u₂)) = x * u₂)
include a1 a2 in
theorem N_eins : (u₁ * v₁ + u₂ * v₂) *
    (2 * (w₁ * v₁ + w₂ * v₂) - (u₁ * y₁ + u₂ * y₂) - x) = 0 := by grind +ring
include b1 b2 in
theorem N_zwei : (u₁ * v₁ + u₂ * v₂) *
    (2 * (u₁ * y₁ + u₂ * y₂) - (w₁ * v₁ + w₂ * v₂) - x) = 0 := by grind +ring
include a1 a2 in
theorem N_drei (c : u₁ * v₁ + u₂ * v₂ = 0) :
    (w₁ * v₁ + w₂ * v₂) * (2 * (w₁ * v₁ + w₂ * v₂) - x) = 0 := by grind +ring
include b1 b2 in
theorem N_vier (c : u₁ * v₁ + u₂ * v₂ = 0) :
    (u₁ * y₁ + u₂ * y₂) * (2 * (u₁ * y₁ + u₂ * y₂) - x) = 0 := by grind +ring
include a1 a2 in
theorem N_fuenf (p : w₁ * v₁ + w₂ * v₂ = x) :
    (u₁ * v₁ + u₂ * v₂) * y₁ = x * v₁ ∧ (u₁ * v₁ + u₂ * v₂) * y₂ = x * v₂ := by
  constructor <;> grind +ring
end
theorem N_drittel (p q x : α) (h : 2 * p - q - x = 0) (k : 2 * q - p - x = 0) :
    3 * (p - x) = 0 ∧ 3 * (q - x) = 0 := by constructor <;> grind +ring
theorem N_parallel (c v₁ v₂ y₁ y₂ x : α) (h : c * y₁ = x * v₁) (k : c * y₂ = x * v₂) :
    c * (v₁ * y₂ - v₂ * y₁) = 0 := by grind +ring
theorem N_neutral (c x p q u y : α) (h : c * y = x * p) (k : c * q = x * u) :
    c * (p * q - y * u) = 0 := by grind +ring

theorem N_sechs (v₁ v₂ u₁ u₂ w₁ w₂ y₁ y₂ x : α)
    (b1 : (u₁ * y₁ + u₂ * y₂ - 0) * u₁ -
      (u₁ * (v₁ * w₁ - y₁ * u₁) + u₂ * (v₂ * w₁ - y₂ * u₁)) = x * u₁)
    (b2 : (u₁ * y₁ + u₂ * y₂ - 0) * u₂ -
      (u₁ * (v₁ * w₂ - y₁ * u₂) + u₂ * (v₂ * w₂ - y₂ * u₂)) = x * u₂)
    (p : u₁ * y₁ + u₂ * y₂ = x) :
    (u₁ * v₁ + u₂ * v₂) * w₁ = x * u₁ ∧ (u₁ * v₁ + u₂ * v₂) * w₂ = x * u₂ := by
  constructor <;> grind +ring

/-- Satz 9 (b), Neutrinos: Das W erreiche von E und von seinem Gegenstück aus ein N, die Quadrate
    beider Stärken seien also nicht null, und ein weiteres neutrales Kraftteilchen genüge. Dann stehen
    die beiden Pfeile entweder senkrecht aufeinander, und es sind zwei Leitern aus zwei Sorten mit
    dem Quadrat x/2, oder sie sind parallel, und es ist eine Leiter aus dreien mit dem Quadrat x. Im
    zweiten Fall gibt der neutrale Schritt bei den N überall null, kein N spürt ihn. -/
theorem Satz9_b_Neutrinos (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (h3 : (3 : α) ≠ 0)
    (v₁ v₂ u₁ u₂ w₁ w₂ y₁ y₂ x : α)
    (hv : w₁ * v₁ + w₂ * v₂ ≠ 0) (hu : u₁ * y₁ + u₂ * y₂ ≠ 0)
    (h : vert 4 (vert 4 (aufN v₁ v₂ u₁ u₂) (abN w₁ w₂ y₁ y₂)) (aufN v₁ v₂ u₁ u₂) =
      fun i j => x * aufN v₁ v₂ u₁ u₂ i j) :
    (u₁ * v₁ + u₂ * v₂ = 0 ∧ 2 * (w₁ * v₁ + w₂ * v₂) = x ∧ 2 * (u₁ * y₁ + u₂ * y₂) = x) ∨
    (v₁ * y₂ = v₂ * y₁ ∧ w₁ * v₁ + w₂ * v₂ = x ∧ u₁ * y₁ + u₂ * y₂ = x ∧
      ∀ i ∈ [1, 2], ∀ j ∈ [1, 2], vert 4 (aufN v₁ v₂ u₁ u₂) (abN w₁ w₂ y₁ y₂) i j = 0) := by
  have a1 := congrFun (congrFun h 1) 0
  have a2 := congrFun (congrFun h 2) 0
  have b1 := congrFun (congrFun h 3) 1
  have b2 := congrFun (congrFun h 3) 2
  simp only [vert, hinter, summe, aufN, abN, CommRing.zero_mul, CommRing.mul_zero,
    CommRing.zero_add, CommRing.add_zero] at a1 a2 b1 b2
  have null := @CommRing.sub_eq_zero_iff α _
  by_cases c : u₁ * v₁ + u₂ * v₂ = 0
  · left
    exact ⟨c, null.1 ((nullteiler _ _ (N_drei _ _ _ _ _ _ _ _ _ a1 a2 c)).resolve_left hv),
      null.1 ((nullteiler _ _ (N_vier _ _ _ _ _ _ _ _ _ b1 b2 c)).resolve_left hu)⟩
  · right
    have e1 := (nullteiler _ _ (N_eins _ _ _ _ _ _ _ _ _ a1 a2)).resolve_left c
    have e2 := (nullteiler _ _ (N_zwei _ _ _ _ _ _ _ _ _ b1 b2)).resolve_left c
    obtain ⟨d1, d2⟩ := N_drittel _ _ _ e1 e2
    have p := null.1 ((nullteiler _ _ d1).resolve_left h3)
    have q := null.1 ((nullteiler _ _ d2).resolve_left h3)
    obtain ⟨f1, f2⟩ := N_fuenf _ _ _ _ _ _ _ _ _ a1 a2 p
    obtain ⟨g1, g2⟩ := N_sechs _ _ _ _ _ _ _ _ _ b1 b2 q
    have weg : ∀ {r : α}, (u₁ * v₁ + u₂ * v₂) * r = 0 → r = 0 := fun hr =>
      (nullteiler _ _ hr).resolve_left c
    refine ⟨null.1 (weg (N_parallel _ _ _ _ _ _ f1 f2)), p, q, ?_⟩
    intro i hi j hj
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hi hj
    rcases hi with rfl | rfl <;> rcases hj with rfl | rfl <;>
      simp only [vert, hinter, summe, aufN, abN, CommRing.zero_mul, CommRing.mul_zero,
        CommRing.zero_add, CommRing.add_zero]
    · exact weg (N_neutral _ _ _ _ _ _ f1 g1)
    · exact weg (N_neutral _ _ _ _ _ _ f1 g2)
    · exact weg (N_neutral _ _ _ _ _ _ f2 g1)
    · exact weg (N_neutral _ _ _ _ _ _ f2 g2)
end

/-! ## Satz 10: Was der Tausch mit den Kopien macht -/

/-- Innen, bei E: Der Tausch von T und m führt die Kopie j = z − (T + m) in die Kopie j der anderen
    Runde E, das Umkehren aller Vorzeichen führt sie in deren Kopie −j. -/
theorem Satz10_Kopien_E : ∀ o ∈ umlaeufe, sorteS o = .E → ∀ x ∈ o,
    let j := fun (y : Nat × Nat × Nat) => minus 4 y.2.2 (plus 4 y.1 y.2.1)
    let v := (neg 4 x.1, neg 4 x.2.1, neg 4 x.2.2)
    hat (o.map (·.2.1)) x.1 = false ∧ sorte (rundeVon x.1) = .E ∧ j (x.2.1, x.1, x.2.2) = j x ∧
    hat (o.map (·.2.1)) v.2.1 = false ∧ sorte (rundeVon v.2.1) = .E ∧ j v = neg 4 (j x) := by
  decide +kernel

/-- Innen, bei D: Ruht bei einem D der Zähler von m, so führt der Tausch in ein D, bei dem der Zähler
    von T ruht, und die Stellungen z sind bei beiden dieselben. Die Kopie z des einen wird also zur
    Kopie z des anderen. -/
theorem Satz10_Kopien_D : ∀ o ∈ dinge, sorte o = .D → ruhend o = [(0, 1)] → ∀ m ∈ o,
    sorte (rundeVon (kehr m)) = .D ∧ ruhend (rundeVon (kehr m)) = [(1, 0)] ∧
    stellungen (0, 1) m = stellungen (1, 0) (kehr m) ∧ (stellungen (0, 1) m).length = 3 := by
  decide +kernel

section
open Lean.Grind
variable {α : Type} [CommRing α]

/-- Die Welle r eines Dings: `false` und `true` stehen für zwei Dinge, die der Tausch ineinander
    überführt, j für die Kopie. -/
def welle (w : α) (ding : Bool) (r : Nat) : Bool → Nat → α :=
  fun d j => if d = ding then w ^ (r * j) else 0
/-- Der Tausch, der die Phasen stehen lässt, und der, der sie umkehrt. Der zweite ist bei E zugleich
    der Übergang zum Gegenstück einer Welle. -/
def tauschen (ψ : Bool → Nat → α) : Bool → Nat → α := fun d j => ψ (!d) j
def tauschen_umgekehrt (quer : α → α) (ψ : Bool → Nat → α) : Bool → Nat → α :=
  fun d j => quer (ψ (!d) j)

theorem tauschen_welle (w : α) (d : Bool) (r : Nat) : tauschen (welle w d r) = welle w (!d) r := by
  funext e j
  cases d <;> cases e <;> rfl
theorem tauschen_umgekehrt_welle (w : α) (quer : α → α) (q0 : quer 0 = 0)
    (q : ∀ k, quer (w ^ k) = w ^ (2 * k)) (d : Bool) (r : Nat) :
    tauschen_umgekehrt quer (welle w d r) = welle w (!d) (2 * r) := by
  funext e j
  have h : 2 * (r * j) = 2 * r * j := (Nat.mul_assoc _ _ _).symm
  cases d <;> cases e <;> simp [tauschen_umgekehrt, welle, q0, q, h]

/-- Satz 10 (a): Achten die Massen den Tausch, so hat das eine D bei der Welle r dieselbe Masse wie das
    andere bei r oder, wenn der Tausch die Phasen umkehrt, bei −r (hier 2r). In beiden Fällen sind es
    dieselben drei Massen. -/
theorem Satz10_a {β : Type} (w : α) (hw : w ^ 3 = 1) (quer : α → α) (q0 : quer 0 = 0)
    (q : ∀ k, quer (w ^ k) = w ^ (2 * k)) (masse : (Bool → Nat → α) → β) :
    ((∀ ψ, masse (tauschen ψ) = masse ψ) →
      [0, 1, 2].map (fun r => masse (welle w false r)) =
        [0, 1, 2].map fun r => masse (welle w true r)) ∧
    ((∀ ψ, masse (tauschen_umgekehrt quer ψ) = masse ψ) →
      [0, 1, 2].map (fun r => masse (welle w false r)) =
        [0, 2, 1].map fun r => masse (welle w true r)) := by
  constructor
  · intro h
    have e : ∀ r, masse (welle w false r) = masse (welle w true r) := fun r => by
      rw [← h (welle w false r), tauschen_welle]; rfl
    simp only [e]
  · intro h
    have e : ∀ r, masse (welle w false r) = masse (welle w true (2 * r)) := fun r => by
      rw [← h (welle w false r), tauschen_umgekehrt_welle w quer q0 q]; rfl
    have vier : welle w true 4 = welle w true 1 := by
      funext d j
      have e4 : w ^ (4 * j) = w ^ (1 * j) := by
        have h4 : 4 * j = 3 * j + 1 * j := by omega
        rw [h4, CommRing.pow_add, Dok432Runden.pow_mul', hw, Dok432Runden.eins_hoch, CommRing.one_mul]
      simp only [welle, e4]
    simp only [List.map_cons, List.map_nil, e, Nat.reduceMul, vier]

/-- Satz 10 (b): Ding und Gegenstück seien gleich schwer; das Gegenstück der Welle r von E ist die Welle
    −r des anderen E. Achten die Massen auch den Tausch, der die Phasen stehen lässt, so sind bei E die
    Wellen r = +1 und r = −1 gleich schwer. (Kehrt der Tausch die Phasen um, so ist er bei E derselbe
    Übergang wie der zum Gegenstück, und es folgt nichts Neues.) -/
theorem Satz10_b {β : Type} (w : α) (quer : α → α) (q0 : quer 0 = 0)
    (q : ∀ k, quer (w ^ k) = w ^ (2 * k)) (masse : (Bool → Nat → α) → β)
    (gegenstueck : ∀ ψ, masse (tauschen_umgekehrt quer ψ) = masse ψ)
    (tausch_achten : ∀ ψ, masse (tauschen ψ) = masse ψ) :
    masse (welle w false 1) = masse (welle w false 2) := by
  rw [← gegenstueck (welle w false 1), tauschen_umgekehrt_welle w quer q0 q,
    ← tausch_achten (welle w false 2), tauschen_welle]

omit [CommRing α] in
/-- Zweimal getauscht ist nichts geändert. -/
theorem tauschen_zweimal (quer : α → α) (hin : ∀ x, quer (quer x) = x) (ψ : Bool → Nat → α) :
    tauschen_umgekehrt quer (tauschen_umgekehrt quer ψ) = ψ := by
  funext d j; simp [tauschen_umgekehrt, hin]

theorem eins_nicht_null (h3 : (3 : α) ≠ 0) : (1 : α) ≠ 0 := by
  intro h
  have e : (3 : α) = 1 + 1 + 1 := by grind +ring
  have n : (0 : α) + 0 + 0 = 0 := by grind +ring
  exact h3 (by rw [e, h, n])
theorem w_nicht_eins (w : α) (hw : w ^ 2 + w + 1 = 0) (h3 : (3 : α) ≠ 0) : w ≠ 1 := by
  intro h
  have e : (1 : α) ^ 2 + 1 + 1 = 3 := by grind +ring
  rw [h] at hw
  exact h3 (e.symm.trans hw)
theorem w2_nicht_eins (w : α) (hw : w ^ 2 + w + 1 = 0) (h3 : (3 : α) ≠ 0) : w ^ 2 ≠ 1 := by
  intro h; apply h3; clear h3; grind +ring
theorem w2_nicht_w (w : α) (hw : w ^ 2 + w + 1 = 0) (h3 : (3 : α) ≠ 0) : w ^ 2 ≠ w := by
  intro h; apply h3; clear h3; grind +ring

open Classical in
/-- Satz 10 (b), letzter Teil: Kehrt der Tausch die Phasen um, so ist er bei E derselbe Übergang wie der
    zum Gegenstück, und für E folgt nichts. Zu beliebig vorgegebenen Massen M 0, M 1, M 2 gibt es nämlich
    eine Massenfunktion, die diesen Übergang achtet und den drei Wellen von E genau diese Massen gibt. -/
theorem Satz10_b_folgt_nichts {β : Type} (w : α) (hw : w ^ 2 + w + 1 = 0) (h3 : (3 : α) ≠ 0)
    (quer : α → α) (q0 : quer 0 = 0) (hin : ∀ x, quer (quer x) = x) (M : Nat → β) :
    ∃ masse : (Bool → Nat → α) → β, (∀ ψ, masse (tauschen_umgekehrt quer ψ) = masse ψ) ∧
      ∀ r ∈ [0, 1, 2], masse (welle w false r) = M r := by
  have um : ∀ ψ φ : Bool → Nat → α, tauschen_umgekehrt quer ψ = φ ↔
      ψ = tauschen_umgekehrt quer φ := by
    intro ψ φ; constructor
    · intro h; rw [← h, tauschen_zweimal quer hin]
    · intro h; rw [h, tauschen_zweimal quer hin]
  have gl : ∀ r s, welle w false r = welle w false s → w ^ r = w ^ s := by
    intro r s h
    have := congrFun (congrFun h false) 1
    simpa [welle] using this
  have seite : ∀ r s, welle w false r ≠ tauschen_umgekehrt quer (welle w false s) := by
    intro r s h
    have := congrFun (congrFun h false) 0
    simp [welle, tauschen_umgekehrt, q0, CommRing.pow_zero] at this
    exact eins_nicht_null h3 this
  have p0 : w ^ 0 = 1 := CommRing.pow_zero w
  have p1 : w ^ 1 = w := by grind +ring
  refine ⟨fun ψ => if ψ = welle w false 0 ∨ ψ = tauschen_umgekehrt quer (welle w false 0) then M 0
    else if ψ = welle w false 1 ∨ ψ = tauschen_umgekehrt quer (welle w false 1) then M 1
    else M 2, ?_, ?_⟩
  · intro ψ
    have k : ∀ r, (tauschen_umgekehrt quer ψ = welle w false r ∨
        tauschen_umgekehrt quer ψ = tauschen_umgekehrt quer (welle w false r)) ↔
        (ψ = welle w false r ∨ ψ = tauschen_umgekehrt quer (welle w false r)) := by
      intro r
      rw [um, um, tauschen_zweimal quer hin]
      exact Or.comm
    simp only [k]
  · have n10 : welle w false 1 ≠ welle w false 0 := fun h => w_nicht_eins w hw h3 (by
      have := gl _ _ h; rwa [p0, p1] at this)
    have n20 : welle w false 2 ≠ welle w false 0 := fun h => w2_nicht_eins w hw h3 (by
      have := gl _ _ h; rwa [p0] at this)
    have n21 : welle w false 2 ≠ welle w false 1 := fun h => w2_nicht_w w hw h3 (by
      have := gl _ _ h; rwa [p1] at this)
    intro r hr
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
    rcases hr with rfl | rfl | rfl
    · simp
    · simp [n10, seite]
    · simp [n20, n21, seite]
end

/-! ## Wie viele Schritte es sind, wenn sie unter sich bleiben sollen

  Ein Schritt mit ganzen Stärken wird als Liste (i, j, v) seiner Einträge gerechnet, von j nach i mit
  der Stärke v. -/

abbrev Schritt := List (Nat × Nat × Int)

section
open Lean.Grind
set_option grind.warning false
variable {α : Type} [CommRing α]

/-- Die Matrix eines Schritts, in jedem kommutativen Ring. -/
def bild : Schritt → Mat α
  | [] => fun _ _ => 0
  | e :: x => fun r s => (if r = e.1 ∧ s = e.2.1 then (e.2.2 : α) else 0) + bild x r s

/-- Die kleinste Menge von Schritten, die G enthält und mit je zwei Schritten X und Y auch jede
    Verbindung a·X + b·Y und die Vertauschung XY − YX. -/
inductive Huelle (n : Nat) (G : List Schritt) : Mat α → Prop
  | aus (g : Schritt) : g ∈ G → Huelle n G (bild g)
  | verb (a b : α) (X Y : Mat α) : Huelle n G X → Huelle n G Y → Huelle n G (verb a X b Y)
  | vert (X Y : Mat α) : Huelle n G X → Huelle n G Y → Huelle n G (vert n X Y)

/-- Die Verbindung c 0·b₀ + c 1·b₁ + … der Schritte einer Liste. -/
def kombi : (Nat → α) → List Schritt → Mat α
  | _, [] => fun _ _ => 0
  | c, b :: B => verb (c 0) (bild b) 1 (kombi (fun k => c (k + 1)) B)

/-! ### Rechenregeln für Matrizen -/

theorem links_verteilen (a x b y z : α) : (a * x + b * y) * z = a * (x * z) + b * (y * z) := by
  grind +ring
theorem rechts_verteilen (a x b y z : α) : z * (a * x + b * y) = a * (z * x) + b * (z * y) := by
  grind +ring
theorem ordnen (a x b y u v : α) :
    a * x + b * y - (a * u + b * v) = a * (x - u) + b * (y - v) := by grind +ring

theorem hinter_links (n : Nat) (a b : α) (X X' Y : Mat α) :
    hinter n (verb a X b X') Y = verb a (hinter n X Y) b (hinter n X' Y) := by
  funext r s
  simp only [hinter, verb, links_verteilen, summe_plus, summe_mal]
theorem hinter_rechts (n : Nat) (a b : α) (X Y Y' : Mat α) :
    hinter n X (verb a Y b Y') = verb a (hinter n X Y) b (hinter n X Y') := by
  funext r s
  simp only [hinter, verb, rechts_verteilen, summe_plus, summe_mal]
theorem vert_links (n : Nat) (a b : α) (X X' Y : Mat α) :
    vert n (verb a X b X') Y = verb a (vert n X Y) b (vert n X' Y) := by
  funext r s
  simp only [vert, hinter_links, hinter_rechts, verb, ordnen]
theorem vert_rechts (n : Nat) (a b : α) (X Y Y' : Mat α) :
    vert n X (verb a Y b Y') = verb a (vert n X Y) b (vert n X Y') := by
  funext r s
  simp only [vert, hinter_links, hinter_rechts, verb, ordnen]

theorem summe_tauschen (n m : Nat) (f : Nat → Nat → α) :
    summe n (fun k => summe m fun l => f k l) = summe m fun l => summe n fun k => f k l := by
  induction n with
  | zero => simp only [summe, summe_null]
  | succ n ih => simp only [summe, ih, summe_plus]
theorem summe_mal_rechts (n : Nat) (a : α) (h : Nat → α) :
    summe n (fun k => h k * a) = summe n h * a := by
  simp only [CommRing.mul_comm _ a, summe_mal]
theorem hinter_assoz (n : Nat) (X Y Z : Mat α) :
    hinter n (hinter n X Y) Z = hinter n X (hinter n Y Z) := by
  funext r s
  simp only [hinter, ← summe_mal, ← summe_mal_rechts]
  rw [summe_tauschen]
  simp only [CommRing.mul_assoc]

theorem als_verb (X Y : Mat α) : (fun r s => X r s - Y r s) = verb 1 X (-1) Y := by
  funext r s
  simp only [verb]
  grind +ring
theorem verb_als (X Y : Mat α) (r s : Nat) : verb 1 X (-1) Y r s = X r s - Y r s :=
  (congrFun (congrFun (als_verb X Y) r) s).symm
theorem jacobi_Zahlen (a b c d e f : α) :
    a - b - (c - d) = 1 * (a - e - (f - d)) + -1 * (b - f - (e - c)) := by grind +ring

/-- [[X, Y], Z] = [X, [Y, Z]] − [Y, [X, Z]]. -/
theorem vert_vert (n : Nat) (X Y Z : Mat α) : vert n (vert n X Y) Z =
    verb 1 (vert n X (vert n Y Z)) (-1) (vert n Y (vert n X Z)) := by
  have e : ∀ A B : Mat α, vert n A B = verb 1 (hinter n A B) (-1) (hinter n B A) :=
    fun A B => als_verb _ _
  funext r s
  have l : ∀ A B C : Mat α, hinter n (vert n A B) C r s =
      hinter n (hinter n A B) C r s - hinter n (hinter n B A) C r s := fun A B C => by
    rw [e A B, hinter_links, verb_als]
  have k : ∀ A B C : Mat α, hinter n C (vert n A B) r s =
      hinter n C (hinter n A B) r s - hinter n C (hinter n B A) r s := fun A B C => by
    rw [e A B, hinter_rechts, verb_als]
  show hinter n (vert n X Y) Z r s - hinter n Z (vert n X Y) r s =
    1 * (hinter n X (vert n Y Z) r s - hinter n (vert n Y Z) X r s) +
      -1 * (hinter n Y (vert n X Z) r s - hinter n (vert n X Z) Y r s)
  rw [l X Y Z, k X Y Z, k Y Z X, l Y Z X, k X Z Y, l X Z Y]
  simp only [hinter_assoz]
  exact jacobi_Zahlen _ _ _ _ _ _

/-! ### Der Spann einer Liste -/

/-- Ist X eine Verbindung der Schritte aus B? -/
def ImSpann (B : List Schritt) (X : Mat α) : Prop := ∃ c : Nat → α, X = kombi c B

theorem kombi_Zahlen (a b c d x u v : α) :
    a * (c * x + 1 * u) + b * (d * x + 1 * v) = (a * c + b * d) * x + 1 * (a * u + b * v) := by
  grind +ring
theorem kombi_verb (a b : α) (c d : Nat → α) (B : List Schritt) :
    verb a (kombi c B) b (kombi d B) = kombi (fun k => a * c k + b * d k) B := by
  induction B generalizing c d with
  | nil => funext r s; simp only [verb, kombi, CommRing.mul_zero, CommRing.add_zero]
  | cons e B ih =>
    funext r s
    have h := congrFun (congrFun (ih (fun k => c (k + 1)) (fun k => d (k + 1))) r) s
    simp only [verb] at h
    simp only [verb, kombi, ← h, kombi_Zahlen]
theorem kombi_null (B : List Schritt) : kombi (fun _ => (0 : α)) B = fun _ _ => 0 := by
  induction B with
  | nil => rfl
  | cons e B ih =>
    funext r s
    simp only [kombi, verb, ih, CommRing.zero_mul, CommRing.mul_zero, CommRing.add_zero]

theorem spann_verb {B : List Schritt} (a b : α) {X Y : Mat α} (hX : ImSpann B X)
    (hY : ImSpann B Y) : ImSpann B (verb a X b Y) := by
  obtain ⟨c, rfl⟩ := hX
  obtain ⟨d, rfl⟩ := hY
  exact ⟨_, kombi_verb a b c d B⟩
theorem spann_null (B : List Schritt) : ImSpann B (fun _ _ => (0 : α)) := ⟨_, (kombi_null B).symm⟩

theorem vert_null (n : Nat) (X : Mat α) : vert n X (fun _ _ => 0) = fun _ _ => 0 := by
  funext r s
  simp only [vert, hinter, CommRing.zero_mul, CommRing.mul_zero, summe_null, CommRing.sub_self]

theorem spann_rechts (n : Nat) (B : List Schritt) (X : Mat α) (C : List Schritt) (c : Nat → α)
    (h : ∀ b ∈ C, ImSpann B (vert n X (bild b))) : ImSpann B (vert n X (kombi c C)) := by
  induction C generalizing c with
  | nil => exact (vert_null n X) ▸ spann_null B
  | cons b C ih =>
    rw [kombi, vert_rechts]
    exact spann_verb _ _ (h b (by simp)) (ih _ fun x hx => h x (by simp [hx]))

/-- Liegen die Erzeuger und ihre Vertauschungen mit den Schritten aus B im Spann von B, so liegt die
    ganze Hülle darin. -/
theorem huelle_im_spann (n : Nat) (G B : List Schritt) (hG : ∀ g ∈ G, ImSpann B (bild g : Mat α))
    (hB : ∀ g ∈ G, ∀ b ∈ B, ImSpann B (vert n (bild g : Mat α) (bild b))) (X : Mat α)
    (hX : Huelle n G X) : ImSpann B X := by
  have key : ∀ X : Mat α, Huelle n G X → ∀ Y, ImSpann B Y → ImSpann B (vert n X Y) := by
    intro X hX
    induction hX with
    | aus g hg =>
      rintro Y ⟨c, rfl⟩
      exact spann_rechts n B _ B c fun b hb => hB g hg b hb
    | verb a b X X' _ _ h h' =>
      intro Y hY
      rw [vert_links]
      exact spann_verb _ _ (h Y hY) (h' Y hY)
    | vert X X' _ _ h h' =>
      intro Y hY
      rw [vert_vert]
      exact spann_verb _ _ (h _ (h' Y hY)) (h' _ (h Y hY))
  induction hX with
  | aus g hg => exact hG g hg
  | verb a b X Y _ _ hX hY => exact spann_verb a b hX hY
  | vert X Y hX _ _ hY => exact key X hX Y hY

theorem spann_in_huelle (n : Nat) (G B : List Schritt) (g : Schritt) (hg : g ∈ G)
    (hB : ∀ b ∈ B, Huelle n G (bild b : Mat α)) (c : Nat → α) : Huelle n G (kombi c B) := by
  induction B generalizing c with
  | nil =>
    have h := Huelle.verb (n := n) (G := G) (0 : α) 0 _ _ (Huelle.aus g hg) (Huelle.aus g hg)
    have e : verb (0 : α) (bild g) 0 (bild g) = kombi c [] := by
      funext r s; simp only [verb, kombi, CommRing.zero_mul, CommRing.add_zero]
    exact e ▸ h
  | cons b B ih => exact Huelle.verb _ _ _ _ (hB b (by simp)) (ih (fun x hx => hB x (by simp [hx])) _)

theorem spann_aus (B : List Schritt) (b : Schritt) (hb : b ∈ B) : ImSpann B (bild b : Mat α) := by
  induction B with
  | nil => simp at hb
  | cons e B ih =>
    rcases List.mem_cons.1 hb with rfl | hb
    · refine ⟨fun k => if k = 0 then 1 else 0, ?_⟩
      have h : (fun k => if k + 1 = 0 then (1 : α) else 0) = fun _ => 0 := by
        funext k
        simp only [Nat.add_eq_zero, Nat.succ_ne_self, and_false, if_false, Nat.one_ne_zero]
      funext r s
      simp only [kombi, verb, h, kombi_null, if_true, CommRing.one_mul, CommRing.mul_zero,
        CommRing.add_zero]
    · obtain ⟨c, hc⟩ := ih hb
      refine ⟨fun k => if k = 0 then 0 else c (k - 1), ?_⟩
      have h : (fun k => if k + 1 = 0 then (0 : α) else c (k + 1 - 1)) = c := by
        funext k
        simp only [Nat.add_eq_zero, and_false, if_false, Nat.one_ne_zero, Nat.add_sub_cancel]
      funext r s
      simp only [kombi, verb, h, ← hc, if_true, CommRing.zero_mul, CommRing.zero_add, CommRing.one_mul]

/-! ### Rechnen mit den Listen -/

def mehrfach (c : Int) (x : Schritt) : Schritt := x.map fun e => (e.1, e.2.1, c * e.2.2)
def hinterS (x y : Schritt) : Schritt :=
  x.flatMap fun e => (y.filter fun f => Nat.beq f.1 e.2.1).map fun f => (e.1, f.2.1, e.2.2 * f.2.2)
/-- Die Vertauschung zweier Schritte als Liste. -/
def vertS (x y : Schritt) : Schritt := hinterS x y ++ mehrfach (-1) (hinterS y x)

theorem bild_append (x y : Schritt) :
    (bild (x ++ y) : Mat α) = fun r s => bild x r s + bild y r s := by
  induction x with
  | nil => funext r s; simp only [List.nil_append, bild, CommRing.zero_add]
  | cons e x ih => funext r s; simp only [List.cons_append, bild, ih, CommRing.add_assoc]

theorem bild_mehrfach (c : Int) (x : Schritt) :
    (bild (mehrfach c x) : Mat α) = fun r s => (c : α) * bild x r s := by
  induction x with
  | nil => funext r s; simp only [mehrfach, List.map_nil, bild, CommRing.mul_zero]
  | cons e x ih =>
    funext r s
    simp only [mehrfach, List.map_cons, bild] at ih ⊢
    rw [ih, CommRing.left_distrib]
    congr 1
    split
    · rw [CommRing.intCast_mul]
    · rw [CommRing.mul_zero]

/-- Kommen nur die Dinge 0, …, n − 1 vor? -/
def gueltig (n : Nat) (x : Schritt) : Bool := x.all fun e => Nat.blt e.1 n && Nat.blt e.2.1 n

theorem bild_hinterS (n : Nat) (x y : Schritt) (hx : gueltig n x = true) :
    (bild (hinterS x y) : Mat α) = hinter n (bild x) (bild y) := by
  induction x with
  | nil =>
    funext r s
    simp only [hinterS, List.flatMap_nil, bild, hinter, CommRing.zero_mul, summe_null]
  | cons e x ih =>
    simp only [gueltig, List.all_cons, Bool.and_eq_true, Nat.blt_eq] at hx
    have h1 := ih hx.2
    funext r s
    have e1 : hinterS (e :: x) y = ((y.filter fun f => Nat.beq f.1 e.2.1).map fun f =>
        (e.1, f.2.1, e.2.2 * f.2.2)) ++ hinterS x y := rfl
    rw [e1, bild_append, h1]
    show _ = summe n fun k => (bild (e :: x) r k : α) * bild y k s
    simp only [bild, CommRing.right_distrib, summe_plus]
    show _ + hinter n (bild x) (bild y) r s = _ + hinter n (bild x) (bild y) r s
    congr 1
    have e2 : (fun k => (if r = e.1 ∧ k = e.2.1 then (e.2.2 : α) else 0) * bild y k s) =
        fun k => if k = e.2.1 then (if r = e.1 then (e.2.2 : α) * bild y k s else 0) else 0 := by
      funext k
      by_cases hk : k = e.2.1 <;> by_cases hr : r = e.1 <;> simp only [hk, hr, and_true, and_false,
        true_and, false_and, if_true, if_false, CommRing.zero_mul]
    rw [e2, summe_eins n e.2.1 hx.1.2 (fun k => if r = e.1 then (e.2.2 : α) * bild y k s else 0)]
    clear e1 e2 h1 ih hx
    induction y with
    | nil => simp only [List.filter_nil, List.map_nil, bild, CommRing.mul_zero, ite_self]
    | cons f y ih =>
      by_cases hf : f.1 = e.2.1
      · have hb : Nat.beq f.1 e.2.1 = true := by rw [hf]; exact Nat.beq_refl _
        simp only [List.filter_cons, hb, if_true, List.map_cons, bild]
        rw [ih, CommRing.intCast_mul]
        by_cases hr : r = e.1 <;> by_cases hs : s = f.2.1 <;>
          simp only [hr, hs, hf, true_and, and_true, and_false, false_and, if_true, if_false,
            CommRing.left_distrib, CommRing.mul_zero, CommRing.zero_add, CommRing.add_zero]
      · have hb : ¬ Nat.beq f.1 e.2.1 = true := fun h => hf (Nat.eq_of_beq_eq_true h)
        have hf' : ¬ e.2.1 = f.1 := fun h => hf h.symm
        simp only [List.filter_cons, hb, Bool.false_eq_true, if_false, bild, hf', false_and,
          CommRing.zero_add, ih]

theorem plus_minus_eins (a b : α) : a + ((-1 : Int) : α) * b = a - b := by
  rw [CommRing.intCast_neg_one, ← CommRing.neg_eq_neg_one_mul, CommRing.sub_eq_add_neg]

theorem bild_vertS (n : Nat) (x y : Schritt) (hx : gueltig n x = true) (hy : gueltig n y = true) :
    (bild (vertS x y) : Mat α) = vert n (bild x) (bild y) := by
  funext r s
  simp only [vertS, bild_append, bild_mehrfach, bild_hinterS n x y hx, bild_hinterS n y x hy, vert,
    plus_minus_eins]

/-- Der Eintrag an der Stelle (r, s) als ganze Zahl. -/
def eintrag : Schritt → Nat → Nat → Int
  | [], _, _ => 0
  | e :: x, r, s =>
    if Nat.beq r e.1 && Nat.beq s e.2.1 then e.2.2 + eintrag x r s else eintrag x r s

theorem stelle_gleich (r s i j : Nat) : (Nat.beq r i && Nat.beq s j) = true ↔ r = i ∧ s = j := by
  rw [Bool.and_eq_true]
  exact ⟨fun h => ⟨Nat.eq_of_beq_eq_true h.1, Nat.eq_of_beq_eq_true h.2⟩,
    fun h => ⟨by rw [h.1]; exact Nat.beq_refl _, by rw [h.2]; exact Nat.beq_refl _⟩⟩

theorem bild_eintrag (x : Schritt) (r s : Nat) : (bild x r s : α) = (eintrag x r s : α) := by
  induction x with
  | nil => simp only [bild, eintrag, CommRing.intCast_zero]
  | cons e x ih =>
    simp only [bild, eintrag, ih, stelle_gleich]
    split
    · rw [CommRing.intCast_add]
    · rw [CommRing.zero_add]

/-- Heben sich alle Einträge auf? -/
def istNull (x : Schritt) : Bool := x.all fun e => eintrag x e.1 e.2.1 == 0

theorem bild_istNull (x : Schritt) (h : istNull x = true) : (bild x : Mat α) = fun _ _ => 0 := by
  funext r s
  rw [bild_eintrag]
  have h0 : eintrag x r s = 0 := by
    by_cases hp : ∃ e ∈ x, r = e.1 ∧ s = e.2.1
    · obtain ⟨e, he, rfl, rfl⟩ := hp
      have := List.all_eq_true.1 h e he
      simpa using this
    · clear h
      induction x with
      | nil => rfl
      | cons e x ih =>
        have h1 : ¬(r = e.1 ∧ s = e.2.1) := fun h => hp ⟨e, by simp, h⟩
        rw [eintrag, if_neg (by rw [stelle_gleich]; exact h1)]
        exact ih fun ⟨f, hf, h⟩ => hp ⟨f, by simp [hf], h⟩
  rw [h0, CommRing.intCast_zero]

/-- Eine Verbindung benannter Schritte mit ganzen Vorzahlen. -/
def zusammen {N : Type} (st : N → Schritt) (l : List (Int × N)) : Schritt :=
  l.flatMap fun e => mehrfach e.1 (st e.2)

theorem spann_zusammen {N : Type} (st : N → Schritt) (B : List Schritt) (l : List (Int × N))
    (h : ∀ e ∈ l, ImSpann B (bild (st e.2) : Mat α)) :
    ImSpann B (bild (zusammen st l) : Mat α) := by
  induction l with
  | nil => exact spann_null B
  | cons e l ih =>
    have h1 := spann_verb (e.1 : α) 1 (h e (by simp)) (ih fun x hx => h x (by simp [hx]))
    have h2 : verb (e.1 : α) (bild (st e.2)) 1 (bild (zusammen st l)) =
        (bild (zusammen st (e :: l)) : Mat α) := by
      funext r s
      simp only [verb, zusammen, List.flatMap_cons, bild_append, bild_mehrfach, CommRing.one_mul]
    exact h2 ▸ h1

theorem durch_N (n q x y : α) (hq : n * q = 1) (h : n * x - y = 0) : x = q * y + 0 * y := by
  have h1 : q * (n * x - y) = 0 := by rw [h, CommRing.mul_zero]
  grind +ring

/-- Ist N·z gleich der Verbindung l? -/
def gleicht (N : Int) {M : Type} (st : M → Schritt) (z : Schritt) (l : List (Int × M)) : Bool :=
  istNull (mehrfach N z ++ mehrfach (-1) (zusammen st l))

theorem gleicht_richtig {M : Type} (N : Int) (q : α) (hq : (N : α) * q = 1) (st : M → Schritt)
    (z : Schritt) (l : List (Int × M)) (h : gleicht N st z l = true) :
    (bild z : Mat α) = verb q (bild (zusammen st l)) 0 (bild (zusammen st l)) := by
  have h1 := bild_istNull (α := α) _ h
  funext r s
  have h2 := congrFun (congrFun h1 r) s
  simp only [bild_append, bild_mehrfach, plus_minus_eins] at h2
  exact durch_N _ _ _ _ hq h2

/-- Ist N·z eine Verbindung l von Schritten aus dem Spann und N umkehrbar, so liegt z im Spann. -/
theorem spann_geteilt {M : Type} (N : Int) (q : α) (hq : (N : α) * q = 1) (st : M → Schritt)
    (B : List Schritt) (z : Schritt) (l : List (Int × M)) (h : gleicht N st z l = true)
    (hl : ∀ e ∈ l, ImSpann B (bild (st e.2) : Mat α)) : ImSpann B (bild z : Mat α) := by
  rw [gleicht_richtig N q hq st z l h]
  have hs := spann_zusammen (α := α) st B l hl
  exact spann_verb _ _ hs hs

/-! ### Unabhängigkeit -/

/-- Eine Messgröße ist eine Verbindung von Einträgen einer Matrix. -/
def mess : Schritt → Mat α → α
  | [], _ => 0
  | e :: f, X => (e.2.2 : α) * X e.1 e.2.1 + mess f X
def messS : Schritt → Schritt → Int
  | [], _ => 0
  | e :: f, z => e.2.2 * eintrag z e.1 e.2.1 + messS f z

theorem mess_bild (f z : Schritt) : mess f (bild z : Mat α) = (messS f z : α) := by
  induction f with
  | nil => simp only [mess, messS, CommRing.intCast_zero]
  | cons e f ih =>
    simp only [mess, messS, ih, bild_eintrag, CommRing.intCast_add, CommRing.intCast_mul]
theorem mess_Zahlen (v a x b y m n : α) :
    v * (a * x + b * y) + (a * m + b * n) = a * (v * x + m) + b * (v * y + n) := by grind +ring
theorem mess_verb (f : Schritt) (a b : α) (X Y : Mat α) :
    mess f (verb a X b Y) = a * mess f X + b * mess f Y := by
  induction f with
  | nil => simp only [mess, CommRing.mul_zero, CommRing.add_zero]
  | cons e f ih => simp only [mess, ih, verb, mess_Zahlen]
theorem mess_null (f : Schritt) : mess f (fun _ _ => (0 : α)) = 0 := by
  induction f with
  | nil => rfl
  | cons e f ih => simp only [mess, ih, CommRing.mul_zero, CommRing.add_zero]

/-- Gibt die Messgröße f am k-ten Schritt der Liste den Wert r und an allen anderen null? -/
def trennt (f : Schritt) (r : Int) : Nat → List Schritt → Bool
  | _, [] => true
  | 0, b :: B => messS f b == r && B.all fun d => messS f d == 0
  | k + 1, b :: B => messS f b == 0 && trennt f r k B

theorem mess_rest (f : Schritt) (B : List Schritt) (c : Nat → α)
    (h : (B.all fun d => messS f d == 0) = true) : mess f (kombi c B) = 0 := by
  induction B generalizing c with
  | nil => exact mess_null f
  | cons b B ih =>
    simp only [List.all_cons, Bool.and_eq_true, beq_iff_eq] at h
    rw [kombi, mess_verb, mess_bild, h.1, ih _ h.2, CommRing.intCast_zero, CommRing.mul_zero,
      CommRing.mul_zero, CommRing.add_zero]

theorem mess_trennt (f : Schritt) (r : Int) (k : Nat) (B : List Schritt) (c : Nat → α)
    (hk : k < B.length) (h : trennt f r k B = true) : mess f (kombi c B) = c k * (r : α) := by
  induction B generalizing c k with
  | nil => simp at hk
  | cons b B ih =>
    cases k with
    | zero =>
      simp only [trennt, Bool.and_eq_true, beq_iff_eq] at h
      rw [kombi, mess_verb, mess_bild, h.1, mess_rest f B _ h.2, CommRing.mul_zero, CommRing.add_zero]
    | succ k =>
      simp only [trennt, Bool.and_eq_true, beq_iff_eq] at h
      rw [kombi, mess_verb, mess_bild, h.1, ih k _ (by simpa using hk) h.2, CommRing.intCast_zero,
        CommRing.mul_zero, CommRing.one_mul, CommRing.zero_add]

/-- Gibt es zu jedem Schritt der Liste eine Messgröße, die nur ihn sieht, und ist ihr Wert dort
    umkehrbar, so ist jede Verbindung auf genau eine Weise eine. -/
theorem unabhaengig (B : List Schritt) (F : Nat → Int × Schritt)
    (h : ∀ k, k < B.length → trennt (F k).2 (F k).1 k B = true)
    (inv : ∀ k, k < B.length → ∃ q : α, ((F k).1 : α) * q = 1) (c d : Nat → α)
    (hcd : kombi c B = kombi d B) (k : Nat) (hk : k < B.length) : c k = d k := by
  have h1 := mess_trennt (F k).2 (F k).1 k B c hk (h k hk)
  have h2 := mess_trennt (F k).2 (F k).1 k B d hk (h k hk)
  rw [hcd, h2] at h1
  obtain ⟨q, hq⟩ := inv k hk
  have h3 := congrArg (· * q) h1
  simp only [CommRing.mul_assoc, hq, CommRing.mul_one] at h3
  exact h3.symm

/-! ### Der gemeinsame Rahmen für 8, 15 und 39 Schritte -/

/-- Alles, was mit ganzen Zahlen zu prüfen ist: `namen` benennt die Schritte der Liste, `erz` die
    Erzeuger. `klammer x y` gibt die Vertauschung von x und y als Verbindung an (die
    Strukturkonstanten); dabei dürfen Schritte vorkommen, die im Spann der Liste liegen, das sagt
    `gut`. `rezept x` gibt das Doppelte jedes Schritts, der kein Erzeuger ist, als Verbindung von
    Vertauschungen zweier Erzeuger, `messung x` eine Messgröße, die nur x sieht. -/
structure Tafel (N : Type) where
  st : N → Schritt
  erz : List N
  namen : List N
  gut : N → Bool
  klammer : N → N → List (Int × N)
  rezept : N → List (Int × N × N)
  messung : N → Int × Schritt

namespace Tafel
variable {N : Type} (T : Tafel N)

def basis : List Schritt := T.namen.map T.st
def erzeuger : List Schritt := T.erz.map T.st

/-- Stimmt die angegebene Vertauschung von x mit jedem Schritt der Liste? -/
def zeile (x : N) : Bool := T.namen.all fun y =>
  (T.klammer x y).all (fun e => T.gut e.2) && gleicht 1 T.st (vertS (T.st x) (T.st y)) (T.klammer x y)
/-- Ist x ein Erzeuger, oder stimmt sein Rezept aus Vertauschungen von Erzeugern? -/
def erzeugt (istErz : N → Bool) (x : N) : Bool := istErz x ||
  (T.rezept x).all (fun e => istErz e.2.1 && istErz e.2.2) &&
    istNull (mehrfach 2 (T.st x) ++
      mehrfach (-1) ((T.rezept x).flatMap fun e => mehrfach e.1 (vertS (T.st e.2.1) (T.st e.2.2))))

theorem im_Spann (n : Nat) (hn : ∀ x, gueltig n (T.st x) = true)
    (hgut : ∀ x, T.gut x = true → ImSpann T.basis (bild (T.st x) : Mat α))
    (herz : ∀ x ∈ T.erz, T.gut x = true) (hz : ∀ x ∈ T.erz, T.zeile x = true) (X : Mat α)
    (hX : Huelle n T.erzeuger X) : ImSpann T.basis X := by
  refine huelle_im_spann n T.erzeuger T.basis ?_ ?_ X hX
  · intro g hg
    obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hg
    exact hgut x (herz x hx)
  · intro g hg b hb
    obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hg
    obtain ⟨y, hy, rfl⟩ := List.mem_map.1 hb
    have h := List.all_eq_true.1 (hz x hx) y hy
    rw [Bool.and_eq_true] at h
    rw [← bild_vertS n _ _ (hn x) (hn y)]
    exact spann_geteilt 1 1 (by rw [CommRing.intCast_one, CommRing.mul_one]) T.st T.basis _ _ h.2
      fun e he => hgut e.2 (List.all_eq_true.1 h.1 e he)

theorem rezept_in_huelle (n : Nat) (hn : ∀ x, gueltig n (T.st x) = true) (istErz : N → Bool)
    (hE : ∀ x, istErz x = true → T.st x ∈ T.erzeuger) (g : Schritt) (hg : g ∈ T.erzeuger)
    (l : List (Int × N × N)) (hl : ∀ e ∈ l, istErz e.2.1 = true ∧ istErz e.2.2 = true) :
    Huelle n T.erzeuger (bild (l.flatMap fun e =>
      mehrfach e.1 (vertS (T.st e.2.1) (T.st e.2.2))) : Mat α) := by
  induction l with
  | nil =>
    have h := Huelle.verb (n := n) (G := T.erzeuger) (0 : α) 0 _ _ (Huelle.aus g hg) (Huelle.aus g hg)
    have e : verb (0 : α) (bild g) 0 (bild g) = fun _ _ => 0 := by
      funext r s; simp only [verb, CommRing.zero_mul, CommRing.add_zero]
    rw [e] at h
    exact h
  | cons e l ih =>
    have h1 := hl e (by simp)
    have h2 := Huelle.verb (e.1 : α) 1 _ _
      (Huelle.vert _ _ (Huelle.aus (n := n) _ (hE _ h1.1)) (Huelle.aus (n := n) _ (hE _ h1.2)))
      (ih fun x hx => hl x (by simp [hx]))
    rw [← bild_vertS n _ _ (hn _) (hn _)] at h2
    have h3 : verb (e.1 : α) (bild (vertS (T.st e.2.1) (T.st e.2.2))) 1
        (bild (l.flatMap fun e => mehrfach e.1 (vertS (T.st e.2.1) (T.st e.2.2)))) =
        (bild ((e :: l).flatMap fun e => mehrfach e.1 (vertS (T.st e.2.1) (T.st e.2.2))) : Mat α) := by
      funext r s
      simp only [verb, List.flatMap_cons, bild_append, bild_mehrfach, CommRing.one_mul]
    exact h3 ▸ h2

theorem in_Huelle (h : α) (h2 : 2 * h = 1) (n : Nat) (hn : ∀ x, gueltig n (T.st x) = true)
    (istErz : N → Bool) (hE : ∀ x, istErz x = true → T.st x ∈ T.erzeuger) (g : Schritt)
    (hg : g ∈ T.erzeuger) (hr : ∀ x ∈ T.namen, T.erzeugt istErz x = true) (c : Nat → α) :
    Huelle n T.erzeuger (kombi c T.basis) := by
  refine spann_in_huelle n _ _ g hg ?_ c
  intro b hb
  obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hb
  have k := hr x hx
  simp only [erzeugt, Bool.or_eq_true, Bool.and_eq_true] at k
  rcases k with k | k
  · exact Huelle.aus _ (hE x k)
  · have h1 := T.rezept_in_huelle (α := α) n hn istErz hE g hg (T.rezept x) fun e he => by
      have := List.all_eq_true.1 k.1 e he
      rwa [Bool.and_eq_true] at this
    have h3 := bild_istNull (α := α) _ k.2
    have h4 := Huelle.verb h 0 _ _ h1 h1
    have h6 : (bild (T.st x) : Mat α) = verb h (bild ((T.rezept x).flatMap fun e =>
        mehrfach e.1 (vertS (T.st e.2.1) (T.st e.2.2)))) 0 (bild ((T.rezept x).flatMap fun e =>
        mehrfach e.1 (vertS (T.st e.2.1) (T.st e.2.2)))) := by
      funext r s
      have h5 := congrFun (congrFun h3 r) s
      simp only [bild_append, bild_mehrfach, plus_minus_eins] at h5
      exact durch_N ((2 : Int) : α) h _ _ (by rw [CommRing.intCast_ofNat]; exact h2) h5
    rw [h6]
    exact h4

theorem getrennt (h : α) (d : α) (h2 : 2 * h = 1) (h3 : 3 * d = 1)
    (ht : (T.namen.zipIdx.all fun x => trennt (T.messung x.1).2 (T.messung x.1).1 x.2 T.basis &&
      [1, 2, 3, 6].contains (T.messung x.1).1) = true) (c e : Nat → α)
    (hce : kombi c T.basis = kombi e T.basis) (k : Nat) (hk : k < T.namen.length) : c k = e k := by
  have hb : T.basis.length = T.namen.length := by simp [basis]
  have hF : ∀ k, (hk : k < T.namen.length) →
      trennt (T.messung T.namen[k]).2 (T.messung T.namen[k]).1 k T.basis = true ∧
      [1, 2, 3, 6].contains (T.messung T.namen[k]).1 = true := by
    intro k hk
    have hm : (T.namen[k], k) ∈ T.namen.zipIdx := by
      rw [List.mk_mem_zipIdx_iff_getElem?]
      exact List.getElem?_eq_getElem hk
    have := List.all_eq_true.1 ht _ hm
    rwa [Bool.and_eq_true] at this
  refine unabhaengig T.basis
    (fun k => if hk : k < T.namen.length then T.messung T.namen[k] else (1, []))
    ?_ ?_ c e hce k (by omega)
  · intro k hk
    have hk' : k < T.namen.length := by omega
    simp only [hk', dif_pos]
    exact (hF k hk').1
  · intro k hk
    have hk' : k < T.namen.length := by omega
    simp only [hk', dif_pos]
    have := (hF k hk').2
    simp only [List.contains_cons, List.contains_nil, Bool.or_false, Bool.or_eq_true,
      beq_iff_eq] at this
    rcases this with e1 | e1 | e1 | e1 <;> rw [e1]
    · exact ⟨1, by rw [CommRing.intCast_ofNat]; exact CommRing.mul_one _⟩
    · exact ⟨h, by rw [CommRing.intCast_ofNat]; exact h2⟩
    · exact ⟨d, by rw [CommRing.intCast_ofNat]; exact h3⟩
    · refine ⟨h * d, ?_⟩
      rw [CommRing.intCast_ofNat]
      clear hce hF ht hb hk hk' e1
      grind +ring

/-- Zusammengefasst: Stimmen alle Einträge der Tafel, so besteht die Hülle der Erzeuger genau aus den
    Verbindungen der Liste, und jede ist es auf genau eine Weise. -/
theorem fertig [DecidableEq N] (h d : α) (h2 : 2 * h = 1) (h3 : 3 * d = 1) (n : Nat)
    (hn : ∀ x, gueltig n (T.st x) = true)
    (hgut : ∀ x, T.gut x = true → ImSpann T.basis (bild (T.st x) : Mat α))
    (herz : (T.erz.all T.gut) = true) (hz : (T.erz.all T.zeile) = true)
    (hr : (T.namen.all (T.erzeugt fun x => T.erz.contains x)) = true)
    (ht : (T.namen.zipIdx.all fun x => trennt (T.messung x.1).2 (T.messung x.1).1 x.2 T.basis &&
      [1, 2, 3, 6].contains (T.messung x.1).1) = true) (e₀ : N) (he : e₀ ∈ T.erz) :
    (∀ X : Mat α, Huelle n T.erzeuger X ↔ ImSpann T.basis X) ∧
    ∀ c e : Nat → α, kombi c T.basis = kombi e T.basis → ∀ k, k < T.namen.length → c k = e k := by
  refine ⟨fun X => ⟨T.im_Spann n hn hgut (fun x hx => List.all_eq_true.1 herz x hx)
    (fun x hx => List.all_eq_true.1 hz x hx) X, ?_⟩, T.getrennt h d h2 h3 ht⟩
  rintro ⟨c, rfl⟩
  exact T.in_Huelle h h2 n hn _
    (fun x hx => List.mem_map_of_mem (List.contains_iff_mem.1 hx)) (T.st e₀) (List.mem_map_of_mem he)
    (fun x hx => List.all_eq_true.1 hr x hx) c
end Tafel
end

/-! ### Die Dinge und die Schritte

  Dinge 0 bis 7: u in drei Farben, N, d in drei Farben, E. Dinge 8 bis 15: ihre Gegenstücke. Auf den
  Gegenstücken wirkt ein Schritt umgekehrt und mit anderem Vorzeichen. „Farbe“ 3 ist das Lepton. -/

/-- Schritt zwischen Dingen und Schritt vom Gegenstück zum Ding, jeweils mit seiner Wirkung auf den
    Gegenstücken. -/
def dingDing (l : Schritt) : Schritt :=
  l.flatMap fun e => [(e.1, e.2.1, e.2.2), (e.2.1 + 8, e.1 + 8, -e.2.2)]
def gegenDing (l : Schritt) : Schritt :=
  l.flatMap fun e => [(e.1, e.2.1 + 8, e.2.2), (e.2.1, e.1 + 8, -e.2.2)]
/-- Derselbe Schritt zurück. -/
def zurueck (x : Schritt) : Schritt := x.map fun e => (e.2.1, e.1, e.2.2)
/-- Ein neutraler Schritt mit den angegebenen Zahlen auf den acht Dingen. -/
def zaehlen (v : List Int) : Schritt :=
  dingDing (v.zipIdx.flatMap fun x => if x.1 = 0 then [] else [(x.2, x.2, x.1)])

/-- Die Namen der Schritte. E c d macht aus der Farbe d die Farbe c, bei u und d zugleich: für c, d < 3
    ist das ein Farbschritt, mit c = 3 oder d = 3 das S mit der Ladung 2/3 und sein Gegenstück.
    S c d verbindet Gegenstücke der Farbe d mit Dingen der Farbe c und ist in beiden symmetrisch: für
    c < 3 und d = 3 ist es das S mit −1/3, für c, d < 3 ein P, S 3 3 ändert ℓ um zwei. T c d ist
    derselbe Schritt zurück. K1 und K2 sind die beiden neutralen Farbschritte, B zählt 3B, L zählt ℓ,
    BL ist 3(B − ℓ), W und V sind W⁺ und W⁻, H ist ihre Vertauschung. E c c und D c d = E c c − E d d
    sind Hilfsnamen, die nur beim Rechnen vorkommen. -/
inductive Name
  | E (c d : Fin 4) | S (c d : Fin 4) | T (c d : Fin 4) | D (c d : Fin 4)
  | K1 | K2 | B | L | BL | W | V | H
deriving DecidableEq

def paarblock (c d : Nat) : Schritt :=
  if Nat.beq c d then gegenDing [(c, d + 4, 1)] else gegenDing [(c, d + 4, 1), (c + 4, d, -1)]
def schrittW : Schritt := dingDing [(0, 4, 1), (1, 5, 1), (2, 6, 1), (3, 7, 1)]

def schritt : Name → Schritt
  | .E c d => dingDing [(c, d, 1), (c + 4, d + 4, 1)]
  | .S c d => paarblock (min c.val d.val) (max c.val d.val)
  | .T c d => zurueck (paarblock (min c.val d.val) (max c.val d.val))
  | .D c d => dingDing [(c, c, 1), (c + 4, c + 4, 1), (d, d, -1), (d + 4, d + 4, -1)]
  | .K1 => zaehlen [1, -1, 0, 0, 1, -1, 0, 0]
  | .K2 => zaehlen [0, 1, -1, 0, 0, 1, -1, 0]
  | .B => zaehlen [1, 1, 1, 0, 1, 1, 1, 0]
  | .L => zaehlen [0, 0, 0, 1, 0, 0, 0, 1]
  | .BL => zaehlen [1, 1, 1, -3, 1, 1, 1, -3]
  | .W => schrittW
  | .V => zurueck schrittW
  | .H => zaehlen [1, 1, 1, 1, -1, -1, -1, -1]

theorem schritt_gueltig (x : Name) : gueltig 16 (schritt x) = true := by
  cases x with
  | E c d => revert c d; decide
  | S c d => revert c d; decide
  | T c d => revert c d; decide
  | D c d => revert c d; decide
  | _ => decide

/-! ### Die Vertauschungen -/

def wenn (b : Bool) (l : List (Int × Name)) : List (Int × Name) := if b then l else []
/-- Zahl eines neutralen Schritts auf der Farbe c. -/
def gewicht : Name → Fin 4 → Int
  | .K1, c => [1, -1, 0, 0].getD c 0
  | .K2, c => [0, 1, -1, 0].getD c 0
  | .B, c => [1, 1, 1, 0].getD c 0
  | .L, c => [0, 0, 0, 1].getD c 0
  | .BL, c => [1, 1, 1, -3].getD c 0
  | _, _ => 0
/-- Bei gleichen Farben ist der symmetrische Schritt doppelt zu zählen. -/
def doppelt (c d : Fin 4) : Int := if c = d then 2 else 1

/-- Die Strukturkonstanten: die Vertauschung eines Erzeugers x mit y. -/
def klammer : Name → Name → List (Int × Name)
  | .E a b, .E c d => if b = c ∧ d = a then [(1, .D a b)] else
      wenn (b = c) [(1, .E a d)] ++ wenn (d = a) [(-1, .E c b)]
  | .E a b, .S c d =>
    wenn (b = c) [(doppelt a d, .S a d)] ++ wenn (b = d && c != d) [(doppelt a c, .S a c)]
  | .E a b, .T c d =>
    wenn (a = c) [(-doppelt b d, .T b d)] ++ wenn (a = d && c != d) [(-doppelt b c, .T b c)]
  | .E _ _, .W | .E _ _, .V | .E _ _, .H => []
  | .E a b, y => [(gewicht y b - gewicht y a, .E a b)]
  | .S c d, .E a b =>
    wenn (b = c) [(-doppelt a d, .S a d)] ++ wenn (b = d && c != d) [(-doppelt a c, .S a c)]
  | .S a b, .T c d => (if a = b then [(a, a)] else [(a, b), (b, a)]).flatMap fun p =>
      (if c = d then [(c, c)] else [(c, d), (d, c)]).flatMap fun q =>
        wenn (p.2 = q.1) [(1, .E p.1 q.2)]
  | .S _ _, .S _ _ | .S _ _, .W | .S _ _, .V | .S _ _, .H => []
  | .S c d, y => [(-(gewicht y c + gewicht y d), .S c d)]
  | .T c d, .E a b =>
    wenn (a = c) [(doppelt b d, .T b d)] ++ wenn (a = d && c != d) [(doppelt b c, .T b c)]
  | .T c d, .S a b => (if a = b then [(a, a)] else [(a, b), (b, a)]).flatMap fun p =>
      (if c = d then [(c, c)] else [(c, d), (d, c)]).flatMap fun q =>
        wenn (p.2 = q.1) [(-1, .E p.1 q.2)]
  | .T _ _, .T _ _ | .T _ _, .W | .T _ _, .V | .T _ _, .H => []
  | .T c d, y => [(gewicht y c + gewicht y d, .T c d)]
  | .W, .V => [(1, .H)]
  | .V, .W => [(-1, .H)]
  | .W, .H => [(-2, .W)]
  | .V, .H => [(2, .V)]
  | _, _ => []

/-- Dreimal E c c, ausgedrückt durch 3B, ℓ, K1 und K2. -/
def dreiE (c : Fin 4) : List (Int × Name) :=
  [[(1, .B), (2, .K1), (1, .K2)], [(1, .B), (-1, .K1), (1, .K2)], [(1, .B), (-1, .K1), (-2, .K2)],
    [(3, .L)]].getD c []
/-- Dreimal D c d, ausgedrückt durch K1, K2 und 3(B − ℓ). -/
def dreiD (c d : Fin 4) : List (Int × Name) :=
  let r : List (Int × Int × Int) := [(2, 1, 0), (-1, 1, 0), (-1, -2, 0), (0, 0, -1)]
  let x := r.getD c (0, 0, 0)
  let y := r.getD d (0, 0, 0)
  wenn (x.1 != y.1) [(x.1 - y.1, .K1)] ++ wenn (x.2.1 != y.2.1) [(x.2.1 - y.2.1, .K2)] ++
    wenn (x.2.2 != y.2.2) [(x.2.2 - y.2.2, .BL)]

/-! ### Die drei Tafeln -/

def vier : List (Fin 4) := [0, 1, 2, 3]
def dreiF : List (Fin 4) := [0, 1, 2]
def ungleich (l : List (Fin 4)) : List Name :=
  l.flatMap fun c => (l.filter (c ≠ ·)).map (.E c)
def symmetrisch : List Name :=
  vier.flatMap fun c => (vier.filter (c ≤ ·)).flatMap fun d => [.S c d, .T c d]

/-- Die acht Farbschritte: sechs zwischen verschiedenen Farben und die beiden neutralen. -/
def tafel8 : Tafel Name where
  st := schritt
  erz := ungleich dreiF
  namen := ungleich dreiF ++ [.K1, .K2]
  gut := fun x => match x with | .E c d | .D c d => c ≠ d && c != 3 && d != 3 | _ => false
  klammer := klammer
  rezept := fun x => match x with
    | .K1 => [(2, .E 0 1, .E 1 0)] | .K2 => [(2, .E 1 2, .E 2 1)] | _ => []
  messung := fun x => match x with
    | .E c d => (1, [(c, d, 1)]) | .K1 => (1, [(0, 0, 1)]) | .K2 => (1, [(2, 2, -1)]) | _ => (1, [])

/-- Dazu S mit 2/3 und sein Gegenstück in drei Farben und der eine neue Schritt 3(B − ℓ). -/
def tafel15 : Tafel Name where
  st := schritt
  erz := ungleich vier
  namen := ungleich dreiF ++ [.K1, .K2] ++ (dreiF.flatMap fun c => [.E c 3, .E 3 c]) ++ [.BL]
  gut := fun x => match x with | .E c d | .D c d => c ≠ d | _ => false
  klammer := klammer
  rezept := fun x => match x with
    | .K1 => [(2, .E 0 1, .E 1 0)] | .K2 => [(2, .E 1 2, .E 2 1)]
    | .BL => [(2, .E 0 3, .E 3 0), (2, .E 1 3, .E 3 1), (2, .E 2 3, .E 3 2)] | _ => []
  messung := fun x => match x with
    | .E c d => (1, [(c, d, 1)]) | .K1 => (3, [(0, 0, 3), (3, 3, 1)])
    | .K2 => (3, [(2, 2, -3), (3, 3, -1)]) | .BL => (3, [(3, 3, -1)]) | _ => (1, [])

/-- Farbschritte, W und beide S mit ihren Gegenstücken als Erzeuger. Dazu kommen die beiden neutralen
    Farbschritte, die Vertauschung H von W⁺ und W⁻, zwölf P, zwei Schritte, die ℓ um zwei ändern, 3B
    und ℓ. -/
def tafel39 : Tafel Name where
  st := schritt
  erz := ungleich dreiF ++ (dreiF.flatMap fun c => [.E c 3, .E 3 c, .S c 3, .T c 3]) ++ [.W, .V]
  namen := ungleich vier ++ [.K1, .K2] ++ [.W, .V, .H] ++ symmetrisch ++ [.B, .L]
  gut := fun x => match x with
    | .E _ _ | .S _ _ | .T _ _ | .W | .V | .H => true | .D c d => c ≠ d | _ => false
  klammer := klammer
  rezept := fun x => match x with
    | .K1 => [(2, .E 0 1, .E 1 0)] | .K2 => [(2, .E 1 2, .E 2 1)] | .H => [(2, .W, .V)]
    | .S c d => if d = 3 then [(1, .E 3 0, .S 0 3)] else [(if c = d then 1 else 2, .E c 3, .S d 3)]
    | .T c d => if d = 3 then [(-1, .E 0 3, .T 0 3)] else [(if c = d then -1 else -2, .E 3 c, .T d 3)]
    | .B => dreiF.flatMap fun c => [(1, .E c 3, .E 3 c), (1, .S c 3, .T c 3)]
    | .L => [(1, .S 0 3, .T 0 3), (-1, .E 0 3, .E 3 0)]
    | _ => []
  messung := fun x => match x with
    | .E c d => (1, [(c, d, 1)]) | .S c d => (1, [(c, d + 12, 1)]) | .T c d => (1, [(d + 12, c, 1)])
    | .W => (1, [(0, 4, 1)]) | .V => (1, [(4, 0, 1)]) | .H => (2, [(0, 0, 1), (4, 4, -1)])
    | .K1 => (6, [(0, 0, 2), (4, 4, 2), (1, 1, -1), (5, 5, -1), (2, 2, -1), (6, 6, -1)])
    | .K2 => (6, [(0, 0, 1), (4, 4, 1), (1, 1, 1), (5, 5, 1), (2, 2, -2), (6, 6, -2)])
    | .B => (6, [(0, 0, 1), (4, 4, 1), (1, 1, 1), (5, 5, 1), (2, 2, 1), (6, 6, 1)])
    | .L => (2, [(3, 3, 1), (7, 7, 1)]) | .D _ _ | .BL => (1, [])

/-! ### Die Ergebnisse -/

section
open Lean.Grind
variable {α : Type} [CommRing α]

theorem gut_8 (d : α) (h3 : 3 * d = 1) (x : Name) (h : tafel8.gut x = true) :
    ImSpann tafel8.basis (bild (tafel8.st x) : Mat α) := by
  have k : ∀ c d : Fin 4, tafel8.gut (.E c d) = true → schritt (.E c d) ∈ tafel8.basis ∧
      gleicht 3 schritt (schritt (.D c d)) (dreiD c d) = true ∧
      ∀ e ∈ dreiD c d, schritt e.2 ∈ tafel8.basis := by decide +kernel
  cases x with
  | E a b => exact spann_aus _ _ (k a b h).1
  | D a b =>
    exact spann_geteilt 3 d (by rw [CommRing.intCast_ofNat]; exact h3) schritt _ _ _ (k a b h).2.1
      fun e he => spann_aus _ _ ((k a b h).2.2 e he)
  | _ => simp [tafel8] at h

theorem gut_15 (d : α) (h3 : 3 * d = 1) (x : Name) (h : tafel15.gut x = true) :
    ImSpann tafel15.basis (bild (tafel15.st x) : Mat α) := by
  have k : ∀ c d : Fin 4, tafel15.gut (.E c d) = true → schritt (.E c d) ∈ tafel15.basis ∧
      gleicht 3 schritt (schritt (.D c d)) (dreiD c d) = true ∧
      ∀ e ∈ dreiD c d, schritt e.2 ∈ tafel15.basis := by decide +kernel
  cases x with
  | E a b => exact spann_aus _ _ (k a b h).1
  | D a b =>
    exact spann_geteilt 3 d (by rw [CommRing.intCast_ofNat]; exact h3) schritt _ _ _ (k a b h).2.1
      fun e he => spann_aus _ _ ((k a b h).2.2 e he)
  | _ => simp [tafel15] at h

theorem gut_39 (d : α) (h3 : 3 * d = 1) (x : Name) (h : tafel39.gut x = true) :
    ImSpann tafel39.basis (bild (tafel39.st x) : Mat α) := by
  have e1 : ∀ c d : Fin 4, c ≠ d → schritt (.E c d) ∈ tafel39.basis := by decide +kernel
  have e2 : ∀ c : Fin 4, gleicht 3 schritt (schritt (.E c c)) (dreiE c) = true ∧
      ∀ e ∈ dreiE c, schritt e.2 ∈ tafel39.basis := by decide +kernel
  have e3 : ∀ c d : Fin 4, schritt (.S c d) ∈ tafel39.basis ∧ schritt (.T c d) ∈ tafel39.basis := by
    decide +kernel
  have e4 : ∀ c d : Fin 4, gleicht 1 schritt (schritt (.D c d)) [(1, .E c c), (-1, .E d d)] = true := by
    decide +kernel
  have e5 : schritt .W ∈ tafel39.basis ∧ schritt .V ∈ tafel39.basis ∧ schritt .H ∈ tafel39.basis := by
    decide +kernel
  have hE : ∀ c d : Fin 4, ImSpann tafel39.basis (bild (schritt (.E c d)) : Mat α) := by
    intro a b
    by_cases hab : a = b
    · subst hab
      exact spann_geteilt 3 d (by rw [CommRing.intCast_ofNat]; exact h3) schritt _ _ _ (e2 a).1
        fun e he => spann_aus _ _ ((e2 a).2 e he)
    · exact spann_aus _ _ (e1 a b hab)
  cases x with
  | E a b => exact hE a b
  | S a b => exact spann_aus _ _ (e3 a b).1
  | T a b => exact spann_aus _ _ (e3 a b).2
  | D a b =>
    refine spann_geteilt 1 1 (by rw [CommRing.intCast_one, CommRing.mul_one]) schritt _ _ _ (e4 a b) ?_
    intro e he
    simp only [List.mem_cons, List.not_mem_nil, or_false] at he
    rcases he with rfl | rfl <;> exact hE _ _
  | W => exact spann_aus _ _ e5.1
  | V => exact spann_aus _ _ e5.2.1
  | H => exact spann_aus _ _ e5.2.2
  | _ => simp [tafel39] at h
end

theorem Zeilen_8 : (tafel8.erz.all tafel8.zeile) = true := by decide +kernel
theorem Zeilen_15 : (tafel15.erz.all tafel15.zeile) = true := by decide +kernel
theorem Zeilen_39_a : ((tafel39.erz.take 6).all tafel39.zeile) = true := by decide +kernel
theorem Zeilen_39_b : (((tafel39.erz.drop 6).take 6).all tafel39.zeile) = true := by decide +kernel
theorem Zeilen_39_c : ((tafel39.erz.drop 12).all tafel39.zeile) = true := by decide +kernel

section
open Lean.Grind
set_option grind.warning false
variable {α : Type} [CommRing α]

/-- „Die acht Farbschritte bleiben unter sich“, in jedem kommutativen Ring, in dem man durch 2 und 3
    teilen kann (h = ½, d = ⅓): Die kleinste Menge, die die sechs Schritte zwischen zwei verschiedenen
    Farben enthält und mit je zwei Schritten auch jede Verbindung und die Vertauschung, besteht genau
    aus den Verbindungen von acht Schritten, und jede ist es auf genau eine Weise. -/
theorem Acht_Farbschritte (h d : α) (h2 : 2 * h = 1) (h3 : 3 * d = 1) : tafel8.basis.length = 8 ∧
    (∀ X : Mat α, Huelle 16 tafel8.erzeuger X ↔ ∃ c : Nat → α, X = kombi c tafel8.basis) ∧
    ∀ c e : Nat → α, kombi c tafel8.basis = kombi e tafel8.basis → ∀ k, k < 8 → c k = e k :=
  ⟨by decide, tafel8.fertig h d h2 h3 16 schritt_gueltig (gut_8 d h3) (by decide +kernel) Zeilen_8
    (by decide +kernel) (by decide +kernel) (.E 0 1) (by decide)⟩

/-- „S als vierte Farbe“: Nimmt man zu den Farbschritten das S mit der Ladung 2/3 und sein Gegenstück in
    drei Farben dazu, so sind es genau fünfzehn Schritte: die acht, die sechs von S und genau ein neuer,
    3(B − ℓ). -/
theorem Fuenfzehn_Schritte (h d : α) (h2 : 2 * h = 1) (h3 : 3 * d = 1) :
    tafel15.namen = tafel8.namen ++ [.E 0 3, .E 3 0, .E 1 3, .E 3 1, .E 2 3, .E 3 2] ++ [.BL] ∧
    tafel15.basis.length = 15 ∧
    (∀ X : Mat α, Huelle 16 tafel15.erzeuger X ↔ ∃ c : Nat → α, X = kombi c tafel15.basis) ∧
    ∀ c e : Nat → α, kombi c tafel15.basis = kombi e tafel15.basis → ∀ k, k < 15 → c k = e k :=
  ⟨by decide, by decide, tafel15.fertig h d h2 h3 16 schritt_gueltig (gut_15 d h3)
    (by decide +kernel) Zeilen_15 (by decide +kernel) (by decide +kernel) (.E 0 1) (by decide)⟩

/-- Der neue Schritt 3(B − ℓ) kommt bei den acht Farbschritten allein nicht vor: Sie lassen das Lepton
    in Ruhe, er gibt ihm die Zahl −3. -/
theorem BL_ist_neu (h d : α) (h2 : 2 * h = 1) (h3 : 3 * d = 1) (eins : (1 : α) ≠ 0) :
    ¬ Huelle 16 tafel8.erzeuger (bild (schritt .BL) : Mat α) := by
  intro hX
  obtain ⟨c, hc⟩ := ((Acht_Farbschritte h d h2 h3).2.1 _).1 hX
  have a := congrArg (mess [(3, 3, 1)]) hc
  rw [mess_rest [(3, 3, 1)] tafel8.basis c (by decide +kernel), mess_bild] at a
  have b : messS [(3, 3, 1)] (schritt .BL) = -3 := by decide +kernel
  rw [b, CommRing.intCast_neg, CommRing.intCast_ofNat] at a
  apply eins
  rw [← h3, ohne_minus _ a, CommRing.zero_mul]

/-- „Alle fünfzehn vertragen sich mit dem W“: Jeder von ihnen vertauscht mit W⁺ und mit W⁻. -/
theorem Fuenfzehn_mit_W (x : Name) (hx : x ∈ tafel15.namen) :
    vert 16 (bild (schritt x)) (bild (schritt .W) : Mat α) = (fun _ _ => 0) ∧
    vert 16 (bild (schritt x)) (bild (schritt .V) : Mat α) = fun _ _ => 0 := by
  have k : ∀ x ∈ tafel15.namen, istNull (vertS (schritt x) (schritt .W)) = true ∧
      istNull (vertS (schritt x) (schritt .V)) = true := by decide +kernel
  constructor
  · rw [← bild_vertS 16 _ _ (schritt_gueltig x) (schritt_gueltig _)]
    exact bild_istNull _ (k x hx).1
  · rw [← bild_vertS 16 _ _ (schritt_gueltig x) (schritt_gueltig _)]
    exact bild_istNull _ (k x hx).2

/-- „Und wenn alle vier Kraftsorten wirken?“: Farbschritte, W⁺ und W⁻, beide S mit ihren Gegenstücken
    und alles, was durch Verbinden und Vertauschen aus ihnen folgt, sind genau 39 Schritte, wenn das W
    beide Händigkeiten gleich behandelt. Die P gehören dazu, sie sind Vertauschungen der beiden S. -/
theorem Neununddreissig_Schritte (h d : α) (h2 : 2 * h = 1) (h3 : 3 * d = 1) :
    tafel39.basis.length = 39 ∧
    (∀ X : Mat α, Huelle 16 tafel39.erzeuger X ↔ ∃ c : Nat → α, X = kombi c tafel39.basis) ∧
    ∀ c e : Nat → α, kombi c tafel39.basis = kombi e tafel39.basis → ∀ k, k < 39 → c k = e k := by
  have z : (tafel39.erz.all tafel39.zeile) = true := by
    have e : tafel39.erz = tafel39.erz.take 6 ++
        ((tafel39.erz.drop 6).take 6 ++ tafel39.erz.drop 12) := by decide
    rw [e, List.all_append, List.all_append, Zeilen_39_a, Zeilen_39_b, Zeilen_39_c]
    rfl
  exact ⟨by decide, tafel39.fertig h d h2 h3 16 schritt_gueltig (gut_39 d h3) (by decide +kernel) z
    (by decide +kernel) (by decide +kernel) (.E 0 1) (by decide)⟩
end

/-- Die Zahlen (a, b) und ℓ der sechzehn Dinge: u, u, u, N, d, d, d, E und ihre Gegenstücke. -/
def abDing (i : Nat) : Int × Int × Int :=
  let l : List (Int × Int × Int) := [(0, 1, 0), (0, 1, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (1, 0, 0),
    (1, 0, 0), (1, -1, 1)]
  let x := l.getD (i % 8) (0, 0, 0)
  if i < 8 then x else (-x.1, -x.2.1, -x.2.2)
/-- Was ein Schritt an a, b und ℓ ändert, an jedem seiner Einträge. -/
def aenderungen (x : Schritt) : List (Int × Int × Int) := (x.map fun e =>
  let p := abDing e.1
  let q := abDing e.2.1
  (p.1 - q.1, p.2.1 - q.2.1, p.2.2 - q.2.2)).eraseDups

/-- „Jeder hat Zahlen a und b, die auch bei L, K, S oder P stehen“: Jeder der 39 Schritte ändert a, b
    und ℓ um einen festen Betrag. Bei elf ist (a, b) = (0, 0), bei je zwei ±(1, −1), bei je dreien
    ±(1, 0) und ±(0, 1), bei je sechs ±(1, 1). -/
theorem Zahlen_der_39 : (∀ x ∈ tafel39.namen, (aenderungen (schritt x)).length = 1 ∧
      ∀ w ∈ aenderungen (schritt x),
        (w.1, w.2.1) ∈ [Sorte.L, .K, .S, .P].flatMap abWerte) ∧
    [(0, 0), (1, -1), (-1, 1), (1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)].map (fun w =>
      tafel39.namen.countP fun x => (aenderungen (schritt x)).any fun u => (u.1, u.2.1) == w) =
      [11, 2, 2, 3, 3, 3, 3, 6, 6] := by
  decide +kernel

/-- Das S mit der Ladung 2/3 „macht aus N ein u und aus E ein d, beide Male mit demselben Schritt
    (0, 1)“. Das S mit −1/3 macht mit dem Schritt (1, 0) aus dem Gegenstück von E ein u und aus dem
    Gegenstück von N ein d. -/
theorem Schritte_von_S : (aenderungen (schritt (.E 0 3))).map (fun w => (w.1, w.2.1)) = [(0, 1)] ∧
    (0, 3, 1) ∈ schritt (.E 0 3) ∧ (4, 7, 1) ∈ schritt (.E 0 3) ∧
    (aenderungen (schritt (.S 0 3))).map (fun w => (w.1, w.2.1)) = [(1, 0)] ∧
    (0, 15, 1) ∈ schritt (.S 0 3) ∧ (4, 11, -1) ∈ schritt (.S 0 3) := by
  decide +kernel

end FfgftPilot.Dok432Schritte
