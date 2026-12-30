/-
  Hilfsmodul: Rechnen mit ≤ und < in jedem geordneten Körper

  Die Module Dok425, Dok430 und Dok424 brauchen Ungleichungen für beliebige reelle Zahlen. Ohne
  Mathlib gibt es die reellen Zahlen hier nicht. Stattdessen stehen in der Klasse `Geordnet` die
  bekannten Rechenregeln der Ordnung als Voraussetzung. Die reellen und die rationalen Zahlen
  erfüllen sie; jeder Satz gilt damit auch dort.

  Bewiesen (im Lean-Prüfkern, ohne Mathlib): Monotonie von Plus, Mal und Potenzen, Kürzen durch
  positive Zahlen, Wurzelziehen aus Ungleichungen, und dass Quadrate nicht negativ sind.

  Nicht Gegenstand des Beweises: dass es solche Körper gibt (für die ganzen Zahlen sind alle Regeln
  außer dem Kehrwert nachgewiesen, `Geordnet` für Int).
-/

namespace FfgftPilot.Ordnung
open Lean.Grind
set_option grind.warning false

/-- Ein kommutativer Ring mit Ordnung: < ist mit Plus und mit positiven Faktoren verträglich, und je
    zwei Zahlen sind vergleichbar. -/
class Geordnet (K : Type) [CommRing K] extends LT K, LE K where
  kleiner_gleich : ∀ a b : K, a ≤ b ↔ a < b ∨ a = b
  nicht_selbst : ∀ a : K, ¬ a < a
  weiter : ∀ a b c : K, a < b → b < c → a < c
  vergleich : ∀ a b : K, a < b ∨ a = b ∨ b < a
  plus : ∀ a b c : K, a < b → a + c < b + c
  mal : ∀ a b : K, 0 < a → 0 < b → 0 < a * b

/-- Ein Körper ist es, wenn jede Zahl außer der Null einen Kehrwert hat. -/
def Kehrwerte (K : Type) [CommRing K] : Prop := ∀ a : K, a ≠ 0 → ∃ b, a * b = 1

/-- Die ganzen Zahlen erfüllen die Regeln der Ordnung. -/
instance : Geordnet Int where
  kleiner_gleich a b := by omega
  nicht_selbst a := by omega
  weiter a b c := by omega
  vergleich a b := by omega
  plus a b c := by intro h; exact Int.add_lt_add_right h c
  mal a b := Int.mul_pos

variable {K : Type} [CommRing K] [Geordnet K]

/-- a ≤ a. -/
theorem le_refl (a : K) : a ≤ a := (Geordnet.kleiner_gleich a a).2 (Or.inr rfl)

/-- Aus a < b folgt a ≤ b. -/
theorem le_of_lt {a b : K} (h : a < b) : a ≤ b := (Geordnet.kleiner_gleich a b).2 (Or.inl h)

/-- Aus a < b und b ≤ c folgt a < c. -/
theorem lt_of_lt_of_le {a b c : K} (h1 : a < b) (h2 : b ≤ c) : a < c := by
  rcases (Geordnet.kleiner_gleich b c).1 h2 with h | h
  · exact Geordnet.weiter a b c h1 h
  · exact h ▸ h1

/-- Aus a ≤ b und b < c folgt a < c. -/
theorem lt_of_le_of_lt {a b c : K} (h1 : a ≤ b) (h2 : b < c) : a < c := by
  rcases (Geordnet.kleiner_gleich a b).1 h1 with h | h
  · exact Geordnet.weiter a b c h h2
  · exact h ▸ h2

/-- Aus a ≤ b und b ≤ c folgt a ≤ c. -/
theorem le_trans {a b c : K} (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c := by
  rcases (Geordnet.kleiner_gleich a b).1 h1 with h | h
  · exact le_of_lt (lt_of_lt_of_le h h2)
  · exact h ▸ h2

/-- Entweder ist a ≤ b, oder b < a. -/
theorem le_or_lt (a b : K) : a ≤ b ∨ b < a := by
  rcases Geordnet.vergleich a b with h | h | h
  · exact Or.inl (le_of_lt h)
  · exact Or.inl (h ▸ le_refl a)
  · exact Or.inr h

/-- b < a und a ≤ b schließen sich aus. -/
theorem not_lt_of_le {a b : K} (h : a ≤ b) : ¬ b < a := fun h' =>
  Geordnet.nicht_selbst a (lt_of_le_of_lt h h')

/-- a ≤ b und c ≤ d geben a + c ≤ b + d. -/
theorem add_le {a b c d : K} (h1 : a ≤ b) (h2 : c ≤ d) : a + c ≤ b + d := by
  have key : ∀ {a b : K} (c : K), a ≤ b → a + c ≤ b + c := by
    intro a b c h
    rcases (Geordnet.kleiner_gleich a b).1 h with h | h
    · exact le_of_lt (Geordnet.plus a b c h)
    · exact h ▸ le_refl _
  refine le_trans (key c h1) ?_
  rw [CommRing.add_comm b c, CommRing.add_comm b d]
  exact key b h2

/-- a ≤ b gilt genau dann, wenn b − a nicht negativ ist. -/
theorem sub_nonneg {a b : K} : 0 ≤ b - a ↔ a ≤ b := by
  constructor
  · intro h
    have h1 := add_le h (le_refl a)
    rw [CommRing.zero_add, CommRing.sub_eq_add_neg, CommRing.add_assoc, CommRing.neg_add_cancel,
      CommRing.add_zero] at h1
    exact h1
  · intro h
    have h1 := add_le h (le_refl (-a))
    rw [CommRing.add_neg_cancel, ← CommRing.sub_eq_add_neg] at h1
    exact h1

/-- a < b gilt genau dann, wenn b − a positiv ist. -/
theorem sub_pos {a b : K} : 0 < b - a ↔ a < b := by
  constructor
  · intro h
    have h1 := Geordnet.plus _ _ a h
    rw [CommRing.zero_add, CommRing.sub_eq_add_neg, CommRing.add_assoc, CommRing.neg_add_cancel,
      CommRing.add_zero] at h1
    exact h1
  · intro h
    have h1 := Geordnet.plus _ _ (-a) h
    rw [CommRing.add_neg_cancel, ← CommRing.sub_eq_add_neg] at h1
    exact h1

/-- Das Produkt nicht negativer Zahlen ist nicht negativ. -/
theorem mul_nonneg {a b : K} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b := by
  rcases (Geordnet.kleiner_gleich 0 a).1 ha with h1 | h1
  · rcases (Geordnet.kleiner_gleich 0 b).1 hb with h2 | h2
    · exact le_of_lt (Geordnet.mal a b h1 h2)
    · rw [← h2, CommRing.mul_zero]; exact le_refl 0
  · rw [← h1, CommRing.zero_mul]; exact le_refl 0

/-- Die Summe nicht negativer Zahlen ist nicht negativ. -/
theorem add_nonneg {a b : K} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a + b := by
  have h := add_le ha hb
  rwa [CommRing.add_zero] at h

/-- Ein Quadrat ist nie negativ. -/
theorem quadrat (a : K) : 0 ≤ a * a := by
  rcases le_or_lt 0 a with h | h
  · exact mul_nonneg h h
  · have h1 : 0 ≤ -a := by
      have := (sub_nonneg (a := a) (b := 0)).2 (le_of_lt h)
      rwa [CommRing.sub_eq_add_neg, CommRing.zero_add] at this
    have h2 := mul_nonneg h1 h1
    rwa [CommRing.neg_mul, CommRing.mul_neg, CommRing.neg_neg] at h2

/-- 0 < 1, sobald 1 ≠ 0 ist. -/
theorem one_pos (h : (1 : K) ≠ 0) : (0 : K) < 1 := by
  have h1 := quadrat (1 : K)
  rw [CommRing.mul_one] at h1
  rcases (Geordnet.kleiner_gleich (0 : K) 1).1 h1 with h2 | h2
  · exact h2
  · exact absurd h2.symm h

/-- 0 ≤ 1. -/
theorem one_nonneg : (0 : K) ≤ 1 := by
  have h1 := quadrat (1 : K)
  rwa [CommRing.mul_one] at h1

/-- Zwischen nicht negativen Zahlen darf man Ungleichungen malnehmen. -/
theorem mul_le {a b c d : K} (ha : 0 ≤ a) (hab : a ≤ b) (hc : 0 ≤ c) (hcd : c ≤ d) :
    a * c ≤ b * d := by
  have h1 := mul_nonneg (sub_nonneg.2 hab) hc
  have h2 := mul_nonneg (le_trans ha hab) (sub_nonneg.2 hcd)
  apply sub_nonneg.1
  have h3 := add_nonneg h1 h2
  have : b * d - a * c = (b - a) * c + b * (d - c) := by grind +ring
  rwa [this]

/-- Dasselbe mit einem gemeinsamen Faktor links. -/
theorem mul_le_left {a b c : K} (hc : 0 ≤ c) (h : a ≤ b) : c * a ≤ c * b := by
  have h1 := mul_nonneg hc (sub_nonneg.2 h)
  apply sub_nonneg.1
  have : c * b - c * a = c * (b - a) := by grind +ring
  rwa [this]

/-- Dasselbe mit einem gemeinsamen Faktor rechts. -/
theorem mul_le_right {a b c : K} (hc : 0 ≤ c) (h : a ≤ b) : a * c ≤ b * c := by
  rw [CommRing.mul_comm a c, CommRing.mul_comm b c]
  exact mul_le_left hc h

/-- Durch eine positive Zahl darf man kürzen. -/
theorem le_of_mul_le {a b c : K} (hc : 0 < c) (h : c * a ≤ c * b) : a ≤ b := by
  rcases le_or_lt a b with h1 | h1
  · exact h1
  · have h2 := Geordnet.mal _ _ hc (sub_pos.2 h1)
    have h3 : c * (a - b) = c * a - c * b := by grind +ring
    rw [h3] at h2
    exact absurd (sub_pos.1 h2) (not_lt_of_le h)

/-- Produkte positiver Zahlen sind positiv, auch Potenzen. -/
theorem pow_pos (h1 : (1 : K) ≠ 0) {a : K} (ha : 0 < a) (n : Nat) : 0 < a ^ n := by
  induction n with
  | zero => rw [CommRing.pow_zero]; exact one_pos h1
  | succ n ih => rw [CommRing.pow_succ]; exact Geordnet.mal _ _ ih ha

/-- Potenzen nicht negativer Zahlen sind nicht negativ. -/
theorem pow_nonneg {a : K} (ha : 0 ≤ a) (n : Nat) : 0 ≤ a ^ n := by
  induction n with
  | zero => rw [CommRing.pow_zero]; exact one_nonneg
  | succ n ih => rw [CommRing.pow_succ]; exact mul_nonneg ih ha

/-- Potenzieren erhält ≤. -/
theorem pow_le {a b : K} (ha : 0 ≤ a) (h : a ≤ b) (n : Nat) : a ^ n ≤ b ^ n := by
  induction n with
  | zero => rw [CommRing.pow_zero, CommRing.pow_zero]; exact le_refl 1
  | succ n ih =>
    rw [CommRing.pow_succ, CommRing.pow_succ]
    exact mul_le (pow_nonneg ha n) ih ha h

/-- Potenzieren erhält <, wenn der Exponent nicht null ist. -/
theorem pow_lt {a b : K} (ha : 0 ≤ a) (h : a < b) (n : Nat) : a ^ (n + 1) < b ^ (n + 1) := by
  have h1 : (1 : K) ≠ 0 := by
    intro h1
    have : b - a = 0 := by rw [← CommRing.mul_one (b - a), h1, CommRing.mul_zero]
    exact Geordnet.nicht_selbst (0 : K) (by have := sub_pos.2 h; rwa [‹b - a = 0›] at this)
  have hb : 0 < b := lt_of_le_of_lt ha h
  induction n with
  | zero =>
    rw [CommRing.pow_succ, CommRing.pow_succ, CommRing.pow_zero, CommRing.pow_zero,
      CommRing.one_mul, CommRing.one_mul]
    exact h
  | succ n ih =>
    rw [CommRing.pow_succ a, CommRing.pow_succ b]
    refine lt_of_le_of_lt (mul_le_right ha (le_of_lt ih)) ?_
    have h2 := Geordnet.mal _ _ (pow_pos h1 hb (n + 1)) (sub_pos.2 h)
    have h3 : b ^ (n + 1) * (b - a) = b ^ (n + 1) * b - b ^ (n + 1) * a := by grind +ring
    rw [h3] at h2
    exact sub_pos.1 h2

/-- Wurzelziehen: Aus aⁿ ≤ bⁿ folgt a ≤ b, wenn beide nicht negativ sind und n ≥ 1 ist. -/
theorem le_of_pow_le {a b : K} (hb : 0 ≤ b) (n : Nat) (hn : 0 < n) (h : a ^ n ≤ b ^ n) : a ≤ b := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  rcases le_or_lt a b with h1 | h1
  · exact h1
  · exact absurd (pow_lt hb h1 m) (not_lt_of_le h)

/-- Natürliche Zahlen behalten im geordneten Ring ihre Ordnung. -/
theorem zahl_le {m n : Nat} (h : m ≤ n) :
    (OfNat.ofNat (α := K) m) ≤ OfNat.ofNat (α := K) n := by
  have key : ∀ k, OfNat.ofNat (α := K) m ≤ OfNat.ofNat (α := K) (m + k) := by
    intro k
    induction k with
    | zero => exact le_refl _
    | succ k ih =>
      rw [← Nat.add_assoc, CommRing.ofNat_succ (m + k)]
      have h1 := add_le ih (one_nonneg (K := K))
      rwa [CommRing.add_zero] at h1
  have := key (n - m)
  rwa [Nat.add_sub_cancel' h] at this

/-- Eine natürliche Zahl ist nicht negativ. -/
theorem zahl_nonneg (n : Nat) : (0 : K) ≤ OfNat.ofNat (α := K) n := zahl_le (Nat.zero_le n)

end FfgftPilot.Ordnung
