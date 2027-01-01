/-
  Dok. 428 — Ein Zehntel genügt: kleine Schritte, zwei Schnitte, Überschuss und der verschobene Kasten

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Satz 9, erste Aussage, für beliebige Schrittmatrizen jeder Größe über jedem kommutativen Ring: Die vier
    Möglichkeiten an den beiden Schnitten, ausgeschrieben als Summen über die Felder dort, haben die Gewichte
    Z(L)², Z(L)², Z(2L) und Z(2L). Gleich und verschieden stehen also im Verhältnis Z(L)² : Z(2L) = e^x(L) : 1.
  * Satz 1 im Ganzen, in jedem geordneten Körper, also auch in den reellen Zahlen: Kommen auf L mindestens
    1000 Gitterabstände und ist x(L) < 0,059, so liegt in jedem würfelförmigen Raum mit einer Seite M ≥ 2L jeder
    andere Zustand um mindestens (ħc/L)·ln(0,0304/q(x(L))) über dem Vakuum. Der Beweis folgt den Schritten 1 bis 4
    aus Anhang A; statt mit Logarithmen und Ableitungen rechnet er mit Potenzen und ganzen Gitterschritten.
  * Satz 5: x(L) = −ln Spur ρ² als Gleichung ohne Logarithmus, die Ungleichung mit einem beliebigen Zustand φ und
    x ≤ S.
  * Satz 6 im Ganzen: c ≥ 0, x(L) + c(2L) = 2(ln Z_B − 8L⁴ψ), x(L) ≤ 16·c(L), und aus x(L) < 0,0231 folgt
    c(2L) ≤ x(L)²/0,0231. Dazu die Folgerung: x < x* kommt genau dann vor, wenn 16·c < x* vorkommt.
  * Satz 4 mit den Schritten 2 bis 5 aus Anhang E, für endlich viele Einstellungen des Felds: Springt die
    mittlere Energie bei einer Stärke, so ist dort x(L) ≥ 0,0231.
  * Satz 7 und Satz 8.
  * Der verschobene Kasten: Die Punkte, an denen man wieder am Anfang ist, bilden das Gitter D4. Genau 24 davon
    liegen am nächsten, 16 + 6 + 2, alle so weit weg wie eine Raumseite lang ist, und Zeit und Raum zählen gleich.
  * Aus Anhang B: Bei zwei gleich schweren Vakua ist x(L) ≥ ln 2.
  In Satz 4, der letzten Aussage von Satz 6 und x ≤ S kommen ln und e^a vor. Benutzt wird nur ln(ab) = ln a + ln b,
  ln a ≤ a − 1, e^(a+b) = e^a·e^b und e^a ≥ 1 + a; die Sätze gelten für alle Funktionen mit diesen Eigenschaften.

  Nicht Gegenstand des Beweises: dass die Zustandssumme eines Gitterfelds die Eigenschaften hat, die hier von
  ihr verlangt werden (für endlich viele Zustände ist es gezeigt); dass ein Kasten mit x(L) < 0,059 bei der
  Kraft an der kleinsten Länge vorkommt, das ist die offene Ungleichung des Dokuments; dass es den Grenzwert ψ gibt
  und dass er bei einem Sprung der Energie einen Knick hat; Satz 2 und Satz 3, die mit eigenen Programmen gerechnet
  sind; die zweite Form von Satz 9 mit dem Doppelintegral; das Gegenbeispiel mit x = 0,166 aus Anhang B; und das
  Verhalten freier Gluonen, das Satz 7 voraussetzt.
-/
import FfgftPilot.Dok425

namespace FfgftPilot.Dok428
open Lean.Grind FfgftPilot.Determinante FfgftPilot.Ordnung FfgftPilot.Dok425
set_option grind.warning false

/-! ## Satz 9: Zwei Schnitte -/

section
variable {α : Type} [CommRing α]

/-- Die Schrittmatrizen eines Zeitabschnitts, der Reihe nach malgenommen. Der Eintrag (i, j) ist die
    Summe über alle Verläufe des Felds von i am Anfang bis j am Ende. -/
def kette (n : Nat) : List (Mat α) → Mat α
  | [] => eins
  | T :: l => mal n T (kette n l)

/-- Zustandssumme eines geschlossenen Kastens: Anfang und Ende sind dasselbe Feld. -/
def Zu (n : Nat) (l : List (Mat α)) : α := spur n (kette n l)

/-- Zwei Abschnitte hintereinander. -/
theorem kette_anhaengen (n : Nat) (l l' : List (Mat α)) :
    Gleich n (kette n (l ++ l')) (mal n (kette n l) (kette n l')) := by
  induction l with
  | nil => exact (eins_mal n _).symm
  | cons T l ih =>
    show Gleich n (mal n T (kette n (l ++ l'))) (mal n (mal n T (kette n l)) (kette n l'))
    rw [mal_assoz]
    exact mal_gleich (Gleich.rfl' n T) ih

/-- Welcher der beiden Kästen weitermacht: Ohne Wechsel bleibt das Feld im eigenen, beim Wechsel geht es
    in den anderen. -/
def weiter (wechsel : Bool) (eigen anderer : Nat) : Nat := if wechsel then anderer else eigen

/-- Das Gewicht einer der vier Möglichkeiten. A ist der Abschnitt vom ersten Schnitt zum zweiten, B der
    vom zweiten zurück zum ersten, in beiden Kästen gleich. Am ersten Schnitt kommen aus den Abschnitten
    B der beiden Kästen die Felder i₁ und i₂ an, am zweiten aus den Abschnitten A die Felder j₁ und j₂.
    Summiert wird über alle vier. Wechseln die Felder an einem Schnitt, so geht es dort mit dem Feld des
    anderen Kastens weiter. -/
def schnitt (n : Nat) (A B : Mat α) (w₁ w₂ : Bool) : α :=
  summe n fun i₁ => summe n fun i₂ => summe n fun j₁ => summe n fun j₂ =>
    A (weiter w₁ i₁ i₂) j₁ * A (weiter w₁ i₂ i₁) j₂ * (B (weiter w₂ j₁ j₂) i₁ * B (weiter w₂ j₂ j₁) i₂)

/-- Eine Doppelsumme aus Produkten ist ein Produkt von Summen. -/
theorem summe_produkt (n m : Nat) (f g : Nat → α) :
    summe n (fun i => summe m (fun j => f i * g j)) = summe n f * summe m g := by
  rw [summe_gleich n _ (fun i => summe m g * f i) (fun i _ => by rw [summe_mal, CommRing.mul_comm]),
    summe_mal, CommRing.mul_comm]

/-- Spur(AB) als Doppelsumme. -/
theorem spur_mal (n : Nat) (A B : Mat α) :
    spur n (mal n A B) = summe n (fun i => summe n (fun j => A i j * B j i)) := rfl

/-- Spur(ABAB) als vierfache Summe. -/
theorem spur_zweimal (n : Nat) (A B : Mat α) :
    spur n (mal n (mal n A B) (mal n A B)) =
      summe n fun i₁ => summe n fun i₂ => summe n fun j₁ => summe n fun j₂ =>
        A i₁ j₁ * B j₁ i₂ * (A i₂ j₂ * B j₂ i₁) := by
  refine summe_gleich n _ _ (fun i₁ _ => summe_gleich n _ _ (fun i₂ _ => ?_))
  exact (summe_produkt n n (fun j₁ => A i₁ j₁ * B j₁ i₂) (fun j₂ => A i₂ j₂ * B j₂ i₁)).symm

/-- Satz 9, erste Aussage, für einen Kasten aus den Abschnitten A und B: Bleiben die Felder an beiden
    Schnitten im eigenen Kasten oder wechseln sie an beiden, so ist das Gewicht Spur(AB)². Wechseln sie an
    genau einem, so ist es Spur(ABAB), die Zustandssumme des doppelt so langen Kastens. -/
theorem Satz9_Abschnitte (n : Nat) (A B : Mat α) :
    schnitt n A B false false = spur n (mal n A B) * spur n (mal n A B) ∧
    schnitt n A B true true = spur n (mal n A B) * spur n (mal n A B) ∧
    schnitt n A B false true = spur n (mal n (mal n A B) (mal n A B)) ∧
    schnitt n A B true false = spur n (mal n (mal n A B) (mal n A B)) := by
  -- viermal dieselbe Summe, nur anders benannt
  have quad : ∀ C : Mat α, (summe n fun i₁ => summe n fun i₂ => summe n fun j₁ => summe n fun j₂ =>
      A i₁ j₁ * C j₁ i₁ * (A i₂ j₂ * C j₂ i₂)) = spur n (mal n A C) * spur n (mal n A C) := by
    intro C
    rw [spur_mal, ← summe_produkt]
    refine summe_gleich n _ _ (fun i₁ _ => summe_gleich n _ _ (fun i₂ _ => ?_))
    exact summe_produkt n n (fun j₁ => A i₁ j₁ * C j₁ i₁) (fun j₂ => A i₂ j₂ * C j₂ i₂)
  have um : ∀ a b c d : α, a * b * (c * d) = a * c * (b * d) := by intro a b c d; grind +ring
  have um' : ∀ a b c d : α, a * b * (c * d) = a * d * (b * c) := by intro a b c d; grind +ring
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [← quad]
    exact summe_gleich n _ _ fun i₁ _ => summe_gleich n _ _ fun i₂ _ => summe_gleich n _ _ fun j₁ _ =>
      summe_gleich n _ _ fun j₂ _ => um _ _ _ _
  · rw [← quad, summe_tausch]
    exact summe_gleich n _ _ fun i₁ _ => summe_gleich n _ _ fun i₂ _ => summe_gleich n _ _ fun j₁ _ =>
      summe_gleich n _ _ fun j₂ _ => um' _ _ _ _
  · rw [spur_zweimal]
    exact summe_gleich n _ _ fun i₁ _ => summe_gleich n _ _ fun i₂ _ => summe_gleich n _ _ fun j₁ _ =>
      summe_gleich n _ _ fun j₂ _ => um' _ _ _ _
  · rw [spur_zweimal, summe_tausch]
    exact summe_gleich n _ _ fun i₁ _ => summe_gleich n _ _ fun i₂ _ => summe_gleich n _ _ fun j₁ _ =>
      summe_gleich n _ _ fun j₂ _ => um _ _ _ _

/-- **Satz 9 (Zwei Schnitte), erste Aussage.** Der Kasten mit der Zeitseite L besteht aus L beliebigen
    Schrittmatrizen der Größe n mit Einträgen aus einem beliebigen kommutativen Ring; l₁ sind die Schritte
    vom ersten Schnitt zum zweiten, l₂ die vom zweiten zurück zum ersten. Dann haben die vier
    Möglichkeiten die Gewichte Z(L)², Z(L)², Z(2L), Z(2L). -/
theorem Satz9 (n : Nat) (l₁ l₂ : List (Mat α)) :
    schnitt n (kette n l₁) (kette n l₂) false false = Zu n (l₁ ++ l₂) * Zu n (l₁ ++ l₂) ∧
    schnitt n (kette n l₁) (kette n l₂) true true = Zu n (l₁ ++ l₂) * Zu n (l₁ ++ l₂) ∧
    schnitt n (kette n l₁) (kette n l₂) false true = Zu n ((l₁ ++ l₂) ++ (l₁ ++ l₂)) ∧
    schnitt n (kette n l₁) (kette n l₂) true false = Zu n ((l₁ ++ l₂) ++ (l₁ ++ l₂)) := by
  have h1 : Zu n (l₁ ++ l₂) = spur n (mal n (kette n l₁) (kette n l₂)) :=
    spur_gleich (kette_anhaengen n l₁ l₂)
  have h2 : Zu n ((l₁ ++ l₂) ++ (l₁ ++ l₂)) =
      spur n (mal n (mal n (kette n l₁) (kette n l₂)) (mal n (kette n l₁) (kette n l₂))) :=
    spur_gleich ((kette_anhaengen n _ _).trans
      (mal_gleich (kette_anhaengen n l₁ l₂) (kette_anhaengen n l₁ l₂)))
  rw [h1, h2]
  exact Satz9_Abschnitte n _ _

/-- Satz 9, das Verhältnis: Die beiden Möglichkeiten, in denen sich die Schnitte gleich entscheiden,
    verhalten sich zu den beiden mit verschiedener Entscheidung wie Z(L)² zu Z(2L). Ist also
    Z(L)² = E·Z(2L) mit E = e^x(L), so stehen sie im Verhältnis E : 1. -/
theorem Satz9_Verhaeltnis (n : Nat) (l₁ l₂ : List (Mat α)) :
    let g := schnitt n (kette n l₁) (kette n l₂) false false + schnitt n (kette n l₁) (kette n l₂) true true
    let v := schnitt n (kette n l₁) (kette n l₂) false true + schnitt n (kette n l₁) (kette n l₂) true false
    g * Zu n ((l₁ ++ l₂) ++ (l₁ ++ l₂)) = v * (Zu n (l₁ ++ l₂) * Zu n (l₁ ++ l₂)) ∧
    ∀ E : α, Zu n (l₁ ++ l₂) * Zu n (l₁ ++ l₂) = E * Zu n ((l₁ ++ l₂) ++ (l₁ ++ l₂)) → g = E * v := by
  obtain ⟨h1, h2, h3, h4⟩ := Satz9 n l₁ l₂
  simp only [h1, h2, h3, h4]
  generalize Zu n ((l₁ ++ l₂) ++ (l₁ ++ l₂)) = z2
  generalize Zu n (l₁ ++ l₂) * Zu n (l₁ ++ l₂) = z
  refine ⟨by grind +ring, fun E h => ?_⟩
  rw [h]; grind +ring

end

/-! ## Rechnen mit Potenzen und mit den Zahlen der Schwelle -/

section
variable {K : Type} [CommRing K]

/-- n als Zahl in K. -/
abbrev alsK (n : Nat) : K := OfNat.ofNat (α := K) n

/-- (ab)ⁿ = aⁿbⁿ. -/
theorem mal_pot (a b : K) (n : Nat) : (a * b) ^ n = a ^ n * b ^ n := by
  induction n with
  | zero => rw [CommRing.pow_zero, CommRing.pow_zero, CommRing.pow_zero, CommRing.mul_one]
  | succ n ih =>
    rw [CommRing.pow_succ, CommRing.pow_succ a, CommRing.pow_succ b, ih]
    generalize a ^ n = x
    generalize b ^ n = y
    grind +ring

variable [Geordnet K]

/-- 0 < n in K. -/
theorem alsK_pos (e : (1 : K) ≠ 0) {n : Nat} (h : 0 < n) : (0 : K) < alsK n :=
  lt_of_lt_of_le (one_pos e) (zahl_le (K := K) h)

/-- Aus 0 ≤ b − a folgt a ≤ b, wobei die Differenz umgeformt werden darf. -/
theorem le_aus {a b d : K} (h : 0 ≤ d) (e : b - a = d) : a ≤ b := sub_nonneg.1 (e ▸ h)

/-- Die Tangente an xⁿ⁺¹: yⁿ⁺¹ + n·xⁿ⁺¹ ≥ (n + 1)·xⁿ·y für x, y ≥ 0. -/
theorem Tangente {x y : K} (hx : 0 ≤ x) (hy : 0 ≤ y) (n : Nat) :
    alsK (n + 1) * (x ^ n * y) ≤ y ^ (n + 1) + alsK n * x ^ (n + 1) := by
  induction n with
  | zero =>
    rw [CommRing.pow_zero, CommRing.pow_succ, CommRing.pow_zero, CommRing.pow_succ, CommRing.pow_zero]
    refine le_aus (le_refl 0) ?_
    show 1 * y + 0 * (1 * x) - 1 * (1 * y) = 0
    grind +ring
  | succ n ih =>
    have h1 := mul_nonneg hy (sub_nonneg.2 ih)
    have h2 := mul_nonneg (mul_nonneg (zahl_nonneg (K := K) (n + 1)) (pow_nonneg hx n)) (quadrat (y - x))
    refine le_aus (add_nonneg h1 h2) ?_
    rw [CommRing.pow_succ y (n + 1), CommRing.pow_succ x (n + 1), CommRing.pow_succ x n]
    have e1 : (alsK (n + 1 + 1) : K) = alsK n + 1 + 1 := by
      show OfNat.ofNat (α := K) (n + 1 + 1) = _
      rw [CommRing.ofNat_succ, CommRing.ofNat_succ]
    have e2 : (OfNat.ofNat (α := K) (n + 1)) = alsK n + 1 := CommRing.ofNat_succ n
    show y ^ (n + 1) * y + alsK (n + 1) * (x ^ n * x * x) - alsK (n + 1 + 1) * (x ^ n * x * y) = _
    rw [e1]
    show y ^ (n + 1) * y + OfNat.ofNat (α := K) (n + 1) * (x ^ n * x * x) - (alsK n + 1 + 1) * (x ^ n * x * y) =
      y * (y ^ (n + 1) + alsK n * (x ^ n * x) - OfNat.ofNat (α := K) (n + 1) * (x ^ n * y)) +
        OfNat.ofNat (α := K) (n + 1) * x ^ n * ((y - x) * (y - x))
    rw [e2]
    generalize (alsK n : K) = m
    generalize x ^ n = a
    generalize y ^ (n + 1) = b
    clear ih h1 h2 e1 e2
    grind +ring

/-- 1 + n·x ≤ (1 + x)ⁿ, wenn 1 + x nicht negativ ist. -/
theorem Potenz_linear {x : K} (hx : 0 ≤ 1 + x) (n : Nat) : 1 + alsK n * x ≤ (1 + x) ^ n := by
  cases n with
  | zero =>
    rw [CommRing.pow_zero]
    refine le_aus (le_refl 0) ?_
    show 1 - (1 + 0 * x) = 0
    grind +ring
  | succ n =>
    have h1 := sub_nonneg.2 (Tangente (one_nonneg (K := K)) hx n)
    have e : ∀ m : Nat, (1 : K) ^ m = 1 := fun m => FfgftPilot.Dok421Winkel.eins_pot m
    have e2 : (alsK (n + 1) : K) = alsK n + 1 := CommRing.ofNat_succ n
    rw [e, e, e2] at h1
    refine le_aus h1 ?_
    rw [e2]
    generalize (alsK n : K) = m
    generalize (1 + x) ^ (n + 1) = b
    clear h1 e e2
    grind +ring

/-- 2 + 2n·x + n(n − 1)·x² ≤ 2(1 + x)ⁿ für x ≥ 0. -/
theorem Potenz_quadratisch {x : K} (hx : 0 ≤ x) (n : Nat) :
    2 + 2 * (alsK n * x) + alsK n * (alsK n - 1) * (x * x) ≤ 2 * (1 + x) ^ n := by
  induction n with
  | zero =>
    rw [CommRing.pow_zero]
    refine le_aus (le_refl 0) ?_
    show 2 * 1 - (2 + 2 * (0 * x) + 0 * (0 - 1) * (x * x)) = 0
    grind +ring
  | succ n ih =>
    have e2 : (alsK (n + 1) : K) = alsK n + 1 := CommRing.ofNat_succ n
    have h0 : 0 ≤ 1 + x := add_nonneg one_nonneg hx
    have h1 := mul_nonneg h0 (sub_nonneg.2 ih)
    -- n(n − 1) ≥ 0
    have h2 : (0 : K) ≤ alsK n * (alsK n - 1) := by
      cases n with
      | zero => refine le_aus (le_refl 0) ?_; show (0 : K) * (0 - 1) - 0 = 0; grind +ring
      | succ k =>
        have e3 : (alsK (k + 1) : K) = alsK k + 1 := CommRing.ofNat_succ k
        rw [e3]
        refine le_aus (mul_nonneg (add_nonneg (zahl_nonneg (K := K) k) one_nonneg) (zahl_nonneg (K := K) k)) ?_
        show (alsK k + 1) * (alsK k + 1 - 1) - 0 = (alsK k + 1) * alsK k
        generalize (alsK k : K) = m
        grind +ring
    have h3 := mul_nonneg h2 (mul_nonneg hx (mul_nonneg hx hx))
    refine le_aus (add_nonneg h1 h3) ?_
    rw [e2, CommRing.pow_succ]
    generalize (alsK n : K) = m at *
    generalize (1 + x) ^ n = b at *
    clear ih h0 h1 h2 h3 e2
    grind +ring

/-- (1 − x)ⁿ(1 + x)ⁿ ≤ 1 für 0 ≤ x ≤ 1. -/
theorem gegen_eins {x : K} (h0 : 0 ≤ x) (h1 : x ≤ 1) (n : Nat) : (1 - x) ^ n * (1 + x) ^ n ≤ 1 := by
  rw [← mal_pot]
  have h2 : 0 ≤ (1 - x) * (1 + x) := mul_nonneg (sub_nonneg.2 h1) (add_nonneg one_nonneg h0)
  have h3 : (1 - x) * (1 + x) ≤ 1 := le_aus (quadrat x) (by grind +ring)
  have h4 := pow_le h2 h3 n
  rwa [FfgftPilot.Dok421Winkel.eins_pot] at h4

/-- xⁿ ≤ 1 für 0 ≤ x ≤ 1. -/
theorem pow_le_eins {x : K} (h0 : 0 ≤ x) (h1 : x ≤ 1) (n : Nat) : x ^ n ≤ 1 := by
  have h := pow_le h0 h1 n
  rwa [FfgftPilot.Dok421Winkel.eins_pot] at h

/-- (1 + y/n)ⁿ wächst mit n. T und T' sind die Kehrwerte von n und n + 1. -/
theorem waechst {y T T' : K} (n : Nat) (hT : alsK n * T = 1) (hT' : alsK (n + 1) * T' = 1)
    (h0 : 0 ≤ 1 + y * T) (h0' : 0 ≤ 1 + y * T') : (1 + y * T) ^ n ≤ (1 + y * T') ^ (n + 1) := by
  have h1 := sub_nonneg.2 (Tangente h0 h0' n)
  refine le_aus h1 ?_
  rw [CommRing.pow_succ (1 + y * T)]
  have e1 : alsK (n + 1) * ((1 + y * T) ^ n * (1 + y * T')) =
      (1 + y * T) ^ n * (alsK (n + 1) + y * (alsK (n + 1) * T')) := by
    generalize (1 + y * T) ^ n = a
    generalize (alsK (n + 1) : K) = m
    clear hT hT' h0 h0' h1
    grind +ring
  have e2 : alsK n * ((1 + y * T) ^ n * (1 + y * T)) = (1 + y * T) ^ n * (alsK n + y * (alsK n * T)) := by
    generalize (1 + y * T) ^ n = a
    generalize (alsK n : K) = m
    clear hT hT' h0 h0' h1 e1
    grind +ring
  rw [e1, e2, hT, hT', show (alsK (n + 1) : K) = alsK n + 1 from CommRing.ofNat_succ n]
  generalize (1 + y * T) ^ n = a
  generalize (alsK n : K) = m
  generalize (1 + y * T') ^ (n + 1) = b
  clear hT hT' h0 h0' h1 e1 e2
  grind +ring

/-- (1 + v/n)ⁿ⁺¹ fällt mit n, wenn 0 ≤ v ≤ 1 ist. -/
theorem faellt {v T T' : K} (n : Nat) (hT : alsK n * T = 1) (hT' : alsK (n + 1) * T' = 1)
    (hv : 0 ≤ v) (hv1 : v ≤ 1) (h0 : 0 ≤ T) (h0' : 0 ≤ T') :
    (1 + v * T') ^ (n + 2) ≤ (1 + v * T) ^ (n + 1) := by
  have p0 : 0 ≤ 1 + v * T := add_nonneg one_nonneg (mul_nonneg hv h0)
  have p0' : 0 ≤ 1 + v * T' := add_nonneg one_nonneg (mul_nonneg hv h0')
  have h1 := sub_nonneg.2 (Tangente p0' p0 n)
  have es : (alsK (n + 1) : K) = alsK n + 1 := CommRing.ofNat_succ n
  -- T − T' = T·T'
  have hd : T - T' = T * T' := by
    have : T - T' = T * (alsK (n + 1) * T') - T' * (alsK n * T) := by rw [hT, hT']; grind +ring
    rw [this, es]
    generalize (alsK n : K) = m
    clear this h1 hT hT' es
    grind +ring
  have hge : T' ≤ T := le_aus (mul_nonneg h0 h0') hd
  -- v·T·T' ≥ v²·T'²
  have h2 : 0 ≤ v * (T * T') - v * T' * (v * T') := by
    have a1 := mul_nonneg (mul_nonneg hv h0') (sub_nonneg.2 hge)
    have a2 := mul_nonneg (mul_nonneg (mul_nonneg hv h0') h0') (sub_nonneg.2 hv1)
    have e : v * (T * T') - v * T' * (v * T') = v * T' * (T - T') + v * T' * T' * (1 - v) := by
      clear h1 hT hT' hd; grind +ring
    rw [e]; exact add_nonneg a1 a2
  have h3 := mul_nonneg (pow_nonneg p0' n) h2
  refine le_aus (add_nonneg h1 h3) ?_
  rw [show n + 2 = (n + 1) + 1 from rfl, CommRing.pow_succ (1 + v * T') (n + 1), CommRing.pow_succ (1 + v * T') n]
  have e1 : alsK (n + 1) * ((1 + v * T') ^ n * (1 + v * T)) =
      (1 + v * T') ^ n * (alsK n + 1 + v * (alsK n * T) + v * T) := by
    rw [es]
    generalize (1 + v * T') ^ n = a
    generalize (alsK n : K) = m
    clear h1 h2 h3 hT hT' hd es
    grind +ring
  have e2 : alsK n * ((1 + v * T') ^ n * (1 + v * T')) =
      (1 + v * T') ^ n * (alsK n + v * (alsK (n + 1) * T') - v * T') := by
    rw [es]
    generalize (1 + v * T') ^ n = a
    generalize (alsK n : K) = m
    clear h1 h2 h3 hT hT' hd es e1
    grind +ring
  rw [e1, e2, hT, hT', ← hd]
  generalize (1 + v * T') ^ n = a
  generalize (alsK n : K) = m
  generalize (1 + v * T) ^ (n + 1) = b
  clear h1 h2 h3 hT hT' hd es e1 e2
  grind +ring

/-- Der Kehrwert einer Zahl n ≥ 1000: 0 ≤ T und 1000·T ≤ 1. -/
theorem kehr (e : (1 : K) ≠ 0) {n : Nat} {T : K} (hn : 0 < n) (hT : alsK n * T = 1) :
    0 ≤ T ∧ ∀ k : Nat, k ≤ n → alsK k * T ≤ 1 := by
  have h0 := kehrwert_nonneg (alsK_pos e hn) hT
  refine ⟨h0, fun k hk => ?_⟩
  have := mul_le_right h0 (zahl_le (K := K) hk)
  rwa [hT] at this


/-- Weist nach, dass eine Summe von Produkten nicht negativer Größen nicht negativ ist. -/
macro "nichtneg" : tactic => `(tactic|
  repeat first
    | assumption | exact zahl_nonneg _
    | apply add_nonneg | apply mul_nonneg | apply pow_nonneg)

/-- Die Rechnung hinter der Schwelle: eine Ungleichung in zwei Größen c ≤ 0,0305 und T ≤ 1/1000. Der
    Unterschied der beiden Seiten ist c·T mal einer Summe nicht negativer Glieder; sie steht im Beweis. -/
theorem Zeuge {c T : K} (hc : 0 ≤ c) (hp : 0 ≤ 61 - 2000 * c) (hT : 0 ≤ T) (hr : 0 ≤ 1 - 1000 * T) :
    (100 + (100 * c - 48 * (c * c)) * T) * (100 + (100 * c - 48 * (c * c)) * T) *
        (1000000 + c * c * ((1000 + 1163 * T) * (1000 + 1163 * T))) * ((1 + c) * (1 + c)) ≤
      (1000 + c * (1000 + 1163 * T)) * (1000 + c * (1000 + 1163 * T)) * (1 + c * c) *
        (10000 - 2 * T * (24966 * (c * c) + 305 * c)) := by
  have hA : 0 ≤ (61 - 2000 * c) * (43100000 + c * (74600000 + c * (62700000 + c * (51400000 + c * (20300000 + c * (36 + c *
        1160)))))) := by
    nichtneg
  have hB : 0 ≤ (1 - 1000 * T) * (c * (11500000 + c * (202000000 + T * 27900000 + c * (192000000 + T * (132000000 + T * 13600000)
        + c * (125000000 + T * (26200000 + T * 14100000) + c * (89300000 + T * 38600000 + c * (c
        * (2310000 + T * (5370000 + T * 3120000))))))))) := by
    nichtneg
  have hP : 0 ≤ 20900000 + c * (85900000 + T * 81140000 + c * (29300000 + T * (440028000 + T * 23552910) + c *
        (188600000 + T * (492908000 + T * (71827092 + T * 74310000)) + c * (162700000 + T *
        (144308000 + T * (88377710 + T * 33282400)) + c * (178697804 + T * (41168000 + T *
        (88283092 + T * 9327315824)) + c * (1240 + T * (4992000000 + T * (11611392000 + T *
        6752024448)) + c * (10000 + T * (630000 + T * (7776000 + T * 3681024))))))))) := by
    nichtneg
  refine le_aus (mul_nonneg (mul_nonneg hc hT) (add_nonneg (add_nonneg hA hB) hP)) ?_
  clear hA hB hP hc hp hT hr
  grind +ring


omit [Geordnet K] in
/-- Natürliche Potenzen natürlicher Zahlen. -/
theorem alsK_pot (a n : Nat) : (alsK (a ^ n) : K) = alsK a ^ n := by
  induction n with
  | zero => rw [CommRing.pow_zero]; rfl
  | succ n ih =>
    rw [CommRing.pow_succ, ← ih]
    exact CommRing.ofNat_mul (a ^ n) a

set_option exponentiation.threshold 10000 in
/-- e^(−y) ≤ 0,0305 für y = 3,4966, auf jedem Gitter mit mindestens 1000 Abständen: (1 − y/t)ᵗ ≤ 0,0305. -/
theorem Zahl_y (e : (1 : K) ≠ 0) (hK : Kehrwerte K) {t : Nat} {T y : K} (ht : 1000 ≤ t)
    (hT : alsK t * T = 1) (hy : 10000 * y = 34966) : 10000 * (1 - y * T) ^ t ≤ 305 := by
  have y0 : 0 ≤ y := le_of_mul_le (alsK_pos (K := K) e (show 0 < 10000 by decide)) (by
    show 10000 * 0 ≤ 10000 * y
    rw [hy, CommRing.mul_zero]; exact zahl_nonneg 34966)
  -- (1 + y/n)ⁿ wächst ab n = 1000
  obtain ⟨T₀, hT₀⟩ := hK (1000 : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
    have := alsK_pos (K := K) e (show 0 < 1000 by decide); rwa [show (alsK 1000 : K) = 0 from h0] at this))
  have key : ∀ d : Nat, ∀ T' : K, alsK (1000 + d) * T' = 1 →
      (1 + y * T₀) ^ 1000 ≤ (1 + y * T') ^ (1000 + d) := by
    intro d
    induction d with
    | zero =>
      intro T' h
      have : T' = T₀ := by
        have h1 : T' = T' * (1000 * T₀) := by rw [hT₀, CommRing.mul_one]
        have h2 : T' * (1000 * T₀) = 1000 * T' * T₀ := by clear h1 h; grind +ring
        have h3 : (1000 : K) * T' = 1 := h
        rw [h1, h2, h3, CommRing.one_mul]
      rw [this]; exact le_refl _
    | succ d ih =>
      intro T' h
      obtain ⟨T'', h''⟩ := hK (alsK (1000 + d) : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
        have := alsK_pos (K := K) e (show 0 < 1000 + d by omega); rwa [h0] at this))
      have p1 := (kehr e (by omega) h'').1
      have p2 := (kehr e (by omega) h).1
      exact le_trans (ih T'' h'') (waechst (1000 + d) h'' h
        (add_nonneg one_nonneg (mul_nonneg y0 p1)) (add_nonneg one_nonneg (mul_nonneg y0 p2)))
  obtain ⟨d, rfl⟩ : ∃ d, t = 1000 + d := ⟨t - 1000, by omega⟩
  have h1 := key d T hT
  obtain ⟨T0, hTk⟩ := kehr e (by omega) hT
  have T1000 : (1000 : K) * T ≤ 1 := hTk 1000 (by omega)
  -- y·T ≤ 1
  have yT : y * T ≤ 1 := by
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 10000 by decide))
    show 10000 * (y * T) ≤ 10000 * 1
    rw [← CommRing.mul_assoc, hy, CommRing.mul_one]
    have := mul_le_left (zahl_nonneg (K := K) 35) T1000
    refine le_trans ?_ (le_trans this ?_)
    · refine le_aus (mul_nonneg (zahl_nonneg (K := K) 34) T0) ?_
      show 35 * (1000 * T) - 34966 * T = 34 * T
      clear h1 this T1000 hT hTk; grind +ring
    · show 35 * (1 : K) ≤ 10000
      rw [CommRing.mul_one]; exact zahl_le (K := K) (show 35 ≤ 10000 by decide)
  have h2 := gegen_eins (mul_nonneg y0 T0) yT (1000 + d)
  -- 10000 ≤ 305·(1 + y/1000)¹⁰⁰⁰
  have h3 : (10000 : K) ≤ 305 * (1 + y * T₀) ^ 1000 := by
    have e0 : (alsK 10000000 : K) * (1 + y * T₀) = alsK 10034966 := by
      show (10000000 : K) * (1 + y * T₀) = 10034966
      have : (10000000 : K) * (1 + y * T₀) = 10000000 + 10000 * y * (1000 * T₀) := by
        clear hy hT₀ h1 h2 key yT; grind +ring
      rw [this, hy, hT₀]; grind +ring
    apply le_of_mul_le (pow_pos e (alsK_pos (K := K) e (show 0 < 10000000 by decide)) 1000)
    have e1 : (alsK 10000000 : K) ^ 1000 * (305 * (1 + y * T₀) ^ 1000) = alsK (305 * 10034966 ^ 1000) := by
      rw [show (alsK (305 * 10034966 ^ 1000) : K) = alsK 305 * alsK (10034966 ^ 1000) from CommRing.ofNat_mul _ _,
        alsK_pot, ← e0, mal_pot, ← CommRing.mul_assoc, CommRing.mul_comm _ (305 : K), CommRing.mul_assoc]
    have e2 : (alsK 10000000 : K) ^ 1000 * 10000 = alsK (10000000 ^ 1000 * 10000) := by
      rw [show (alsK (10000000 ^ 1000 * 10000) : K) = alsK (10000000 ^ 1000) * alsK 10000 from
        CommRing.ofNat_mul _ _, alsK_pot]
    rw [e1, e2]
    exact zahl_le (by decide +kernel)
  have h4 := pow_nonneg (sub_nonneg.2 yT) (1000 + d)
  refine le_trans (mul_le_right h4 h3) ?_
  rw [CommRing.mul_assoc]
  have h5 := mul_le_left (zahl_nonneg (K := K) 305) (le_trans (mul_le_right h4 h1) (by
    rw [CommRing.mul_comm]; exact h2))
  rwa [CommRing.mul_one] at h5

set_option exponentiation.threshold 10000 in
/-- 0,03042·m^(3(t+1)) ≤ 1 für m = 1 + 1,163/t, auf jedem Gitter mit mindestens 1000 Abständen. -/
theorem Zahl_m (e : (1 : K) ≠ 0) (hK : Kehrwerte K) {t : Nat} {T m : K} (ht : 1000 ≤ t)
    (hT : alsK t * T = 1) (hm : 1000 * m = 1000 + 1163 * T) : 3042 * m ^ (3 * (t + 1)) ≤ 100000 := by
  obtain ⟨v, hv⟩ : ∃ v : K, 10000 * v = 5815 := by
    obtain ⟨i, hi⟩ := hK (10000 : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
      have := alsK_pos (K := K) e (show 0 < 10000 by decide); rwa [show (alsK 10000 : K) = 0 from h0] at this))
    refine ⟨5815 * i, ?_⟩
    have : (10000 : K) * (5815 * i) = 5815 * (10000 * i) := by clear hi hm hT; grind +ring
    rw [this, hi, CommRing.mul_one]
  have v0 : 0 ≤ v := le_of_mul_le (alsK_pos (K := K) e (show 0 < 10000 by decide)) (by
    show 10000 * 0 ≤ 10000 * v
    rw [hv, CommRing.mul_zero]; exact zahl_nonneg 5815)
  have v1 : v ≤ 1 := le_of_mul_le (alsK_pos (K := K) e (show 0 < 10000 by decide)) (by
    show 10000 * v ≤ 10000 * 1
    rw [hv, CommRing.mul_one]; exact zahl_le (K := K) (show 5815 ≤ 10000 by decide))
  obtain ⟨T0, _⟩ := kehr e (by omega) hT
  -- m ≤ (1 + v·T)²
  have m0 : 0 ≤ m := le_of_mul_le (alsK_pos (K := K) e (show 0 < 1000 by decide)) (by
    show 1000 * 0 ≤ 1000 * m
    rw [hm, CommRing.mul_zero]
    exact add_nonneg (zahl_nonneg 1000) (mul_nonneg (zahl_nonneg 1163) T0))
  have h1 : m ≤ (1 + v * T) * (1 + v * T) := by
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 10000 by decide))
    refine le_aus (mul_nonneg (zahl_nonneg (K := K) 10000) (quadrat (v * T))) ?_
    show 10000 * ((1 + v * T) * (1 + v * T)) - 10000 * m = 10000 * (v * T * (v * T))
    have : (10000 : K) * m = 10000 + 10 * (1163 * T) := by
      have : (10000 : K) * m = 10 * (1000 * m) := by clear hm hv; grind +ring
      rw [this, hm]; clear hm hv this; grind +ring
    rw [this]
    have : (10000 : K) * ((1 + v * T) * (1 + v * T)) = 10000 + 2 * (10000 * v) * T +
        10000 * (v * T * (v * T)) := by clear hm hv; grind +ring
    rw [this, hv]
    clear hm hv this; grind +ring
  -- (1 + v/n)ⁿ⁺¹ fällt ab n = 1000
  obtain ⟨T₀, hT₀⟩ := hK (1000 : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
    have := alsK_pos (K := K) e (show 0 < 1000 by decide); rwa [show (alsK 1000 : K) = 0 from h0] at this))
  have key : ∀ d : Nat, ∀ T' : K, alsK (1000 + d) * T' = 1 →
      (1 + v * T') ^ (1000 + d + 1) ≤ (1 + v * T₀) ^ 1001 := by
    intro d
    induction d with
    | zero =>
      intro T' h
      have : T' = T₀ := by
        have h1 : T' = T' * (1000 * T₀) := by rw [hT₀, CommRing.mul_one]
        have h2 : T' * (1000 * T₀) = 1000 * T' * T₀ := by clear h1 h hm hv; grind +ring
        have h3 : (1000 : K) * T' = 1 := h
        rw [h1, h2, h3, CommRing.one_mul]
      rw [this]; exact le_refl _
    | succ d ih =>
      intro T' h
      obtain ⟨T'', h''⟩ := hK (alsK (1000 + d) : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
        have := alsK_pos (K := K) e (show 0 < 1000 + d by omega); rwa [h0] at this))
      have p1 := (kehr e (by omega) h'').1
      have p2 := (kehr e (by omega) h).1
      exact le_trans (faellt (1000 + d) h'' h v0 v1 p1 p2) (ih T'' h'')
  obtain ⟨d, rfl⟩ : ∃ d, t = 1000 + d := ⟨t - 1000, by omega⟩
  have h2 := key d T hT
  have p0 : 0 ≤ 1 + v * T := add_nonneg one_nonneg (mul_nonneg v0 T0)
  have T₀0 : 0 ≤ T₀ := (kehr (n := 1000) e (by decide) hT₀).1
  -- m^(3(t+1)) ≤ ((1 + v/1000)¹⁰⁰¹)⁶
  have h3 : m ^ (3 * (1000 + d + 1)) ≤ ((1 + v * T₀) ^ 1001) ^ 6 := by
    refine le_trans (pow_le m0 h1 _) (le_trans ?_ (pow_le (pow_nonneg p0 _) h2 6))
    rw [mal_pot, ← CommRing.pow_add, ← FfgftPilot.Dok421Winkel.pot_mal,
      show 3 * (1000 + d + 1) + 3 * (1000 + d + 1) = (1000 + d + 1) * 6 by omega]
    exact le_refl _
  refine le_trans (mul_le_left (zahl_nonneg (K := K) 3042) h3) ?_
  rw [← FfgftPilot.Dok421Winkel.pot_mal]
  have e0 : (alsK 10000000 : K) * (1 + v * T₀) = alsK 10005815 := by
    show (10000000 : K) * (1 + v * T₀) = 10005815
    have : (10000000 : K) * (1 + v * T₀) = 10000000 + 10000 * v * (1000 * T₀) := by
      clear hv hT₀ h1 h2 h3 key hm; grind +ring
    rw [this, hv, hT₀]; grind +ring
  apply le_of_mul_le (pow_pos e (alsK_pos (K := K) e (show 0 < 10000000 by decide)) (1001 * 6))
  have e1 : (alsK 10000000 : K) ^ (1001 * 6) * (3042 * (1 + v * T₀) ^ (1001 * 6)) =
      alsK (3042 * 10005815 ^ (1001 * 6)) := by
    rw [show (alsK (3042 * 10005815 ^ (1001 * 6)) : K) = alsK 3042 * alsK (10005815 ^ (1001 * 6)) from
      CommRing.ofNat_mul _ _, alsK_pot, ← e0, mal_pot, ← CommRing.mul_assoc, CommRing.mul_comm _ (3042 : K),
      CommRing.mul_assoc]
  have e2 : (alsK 10000000 : K) ^ (1001 * 6) * 100000 = alsK (10000000 ^ (1001 * 6) * 100000) := by
    rw [show (alsK (10000000 ^ (1001 * 6) * 100000) : K) = alsK (10000000 ^ (1001 * 6)) * alsK 100000 from
      CommRing.ofNat_mul _ _, alsK_pot]
  show (alsK 10000000 : K) ^ (1001 * 6) * (3042 * (1 + v * T₀) ^ (1001 * 6)) ≤ alsK 10000000 ^ (1001 * 6) * 100000
  rw [e1, e2]
  exact zahl_le (by decide +kernel)

/-! ### Was gebraucht wird -/

/-- Eine Zustandssumme wie in Dok. 425, dazu eine Eigenschaft: R(t+1)² ≤ R(t)·R(t+2). Für R(t) = Σ wᵢᵗ mit
    wᵢ ≥ 0 ist das die Ungleichung von Cauchy und Schwarz (`Gewichte_schwarz`). -/
structure FeineZustandssumme (K : Type) [CommRing K] [Geordnet K] extends Zustandssumme K where
  R_schwarz : ∀ t s₁ s₂ s₃, 0 < t →
    R (t + 1) s₁ s₂ s₃ * R (t + 1) s₁ s₂ s₃ ≤ R t s₁ s₂ s₃ * R (t + 2) s₁ s₂ s₃

/-- Endlich viele nicht negative Gewichte haben diese Eigenschaft. -/
theorem Gewichte_schwarz (l : List K) (hl : ∀ w ∈ l, 0 ≤ w) (t : Nat) :
    gewicht l (t + 1) * gewicht l (t + 1) ≤ gewicht l t * gewicht l (t + 2) := by
  -- Σ vᵗ(v − w)² ≥ 0
  have key : ∀ (l : List K) (w : K), (∀ v ∈ l, 0 ≤ v) →
      0 ≤ gewicht l (t + 2) + w * w * gewicht l t - 2 * w * gewicht l (t + 1) := by
    intro l w
    induction l with
    | nil =>
      intro _
      show (0 : K) ≤ 0 + w * w * 0 - 2 * w * 0
      have : (0 : K) + w * w * 0 - 2 * w * 0 = 0 := by grind +ring
      rw [this]; exact le_refl 0
    | cons v l ih =>
      intro h
      have h1 := ih (fun u hu => h u (List.mem_cons_of_mem _ hu))
      have h2 := mul_nonneg (pow_nonneg (h v (List.mem_cons_self ..)) t) (quadrat (v - w))
      have h3 := add_nonneg h1 h2
      refine le_trans h3 (le_aus (le_refl 0) ?_)
      show v ^ (t + 2) + gewicht l (t + 2) + w * w * (v ^ t + gewicht l t) -
        2 * w * (v ^ (t + 1) + gewicht l (t + 1)) - (gewicht l (t + 2) + w * w * gewicht l t -
        2 * w * gewicht l (t + 1) + v ^ t * ((v - w) * (v - w))) = 0
      rw [show t + 2 = t + 1 + 1 from rfl, CommRing.pow_succ v (t + 1), CommRing.pow_succ v t]
      generalize v ^ t = a
      generalize gewicht l (t + 1 + 1) = b
      generalize gewicht l (t + 1) = c
      generalize gewicht l t = d
      clear h1 h2 h3 ih h
      grind +ring
  induction l with
  | nil =>
    show (0 : K) * 0 ≤ 0 * 0
    exact le_refl _
  | cons w l ih =>
    have h1 := ih (fun u hu => hl u (List.mem_cons_of_mem _ hu))
    have h2 := mul_nonneg (pow_nonneg (hl w (List.mem_cons_self ..)) t)
      (key l w (fun u hu => hl u (List.mem_cons_of_mem _ hu)))
    refine le_aus (add_nonneg (sub_nonneg.2 h1) h2) ?_
    show (w ^ t + gewicht l t) * (w ^ (t + 2) + gewicht l (t + 2)) -
      (w ^ (t + 1) + gewicht l (t + 1)) * (w ^ (t + 1) + gewicht l (t + 1)) = _
    rw [show t + 2 = t + 1 + 1 from rfl, CommRing.pow_succ w (t + 1), CommRing.pow_succ w t]
    generalize w ^ t = a
    generalize gewicht l (t + 1 + 1) = b
    generalize gewicht l (t + 1) = c
    generalize gewicht l t = d
    clear h1 h2 ih key hl
    grind +ring

/-- Ein Beispiel, damit die Voraussetzungen nicht leer sind: ein einziger weiterer Zustand, dessen
    Energie mit dem Rauminhalt wächst (`Beispiel` aus Dok. 425). -/
def FeinesBeispiel (e : (1 : K) ≠ 0) (w : K) (w0 : 0 ≤ w) (w1 : w ≤ 1) : FeineZustandssumme K where
  toZustandssumme := Beispiel e w w0 w1
  R_schwarz t b c d _ := by
    show w ^ ((t + 1) * b * c * d) * w ^ ((t + 1) * b * c * d) ≤ w ^ (t * b * c * d) * w ^ ((t + 2) * b * c * d)
    rw [← CommRing.pow_add, ← CommRing.pow_add]
    have : (t + 1) * b * c * d + (t + 1) * b * c * d = t * b * c * d + (t + 2) * b * c * d := by
      rw [show t + 2 = (t + 1) + 1 from rfl]
      simp only [Nat.add_mul, Nat.one_mul]; omega
    rw [this]; exact le_refl _

namespace FeineZustandssumme
variable (S : FeineZustandssumme K)

/-- Das x des Kastens (t; s₁, s₂, s₃) ist höchstens 2 ln(1 + c) − ln(1 + c²), also q(x) ≤ c:
    Z(t; s)²·(1 + c²) ≤ (1 + c)²·Z(2t; s). -/
def Klein (c : K) (t s₁ s₂ s₃ : Nat) : Prop :=
  S.Z t s₁ s₂ s₃ * S.Z t s₁ s₂ s₃ * (1 + c * c) ≤ (1 + c) * (1 + c) * S.Z (2 * t) s₁ s₂ s₃

/-- Dieselbe Bedingung in den Gewichten R(t) und R(2t), das Vakuum ist gekürzt. -/
theorem Klein_iff (e : (1 : K) ≠ 0) (c : K) (t s₁ s₂ s₃ : Nat) (ht : 0 < t) :
    S.Klein c t s₁ s₂ s₃ ↔ (1 + S.R t s₁ s₂ s₃) * (1 + S.R t s₁ s₂ s₃) * (1 + c * c) ≤
      (1 + c) * (1 + c) * (1 + S.R (2 * t) s₁ s₂ s₃) := by
  unfold Klein
  rw [S.summe t _ _ _ ht, S.summe (2 * t) _ _ _ (by omega), Nat.two_mul t, CommRing.pow_add,
    ← Nat.two_mul t]
  have hv := pow_pos e (S.vak_pos s₁ s₂ s₃) t
  generalize S.vak s₁ s₂ s₃ ^ t = v at *
  generalize S.R t s₁ s₂ s₃ = r
  generalize S.R (2 * t) s₁ s₂ s₃ = r2
  have hvv := Geordnet.mal _ _ hv hv
  have e1 : v * (1 + r) * (v * (1 + r)) * (1 + c * c) = v * v * ((1 + r) * (1 + r) * (1 + c * c)) := by
    clear hv hvv; grind +ring
  have e2 : (1 + c) * (1 + c) * (v * v * (1 + r2)) = v * v * ((1 + c) * (1 + c) * (1 + r2)) := by
    clear hv hvv; grind +ring
  rw [e1, e2]
  exact ⟨le_of_mul_le hvv, mul_le_left (le_of_lt hvv)⟩

/-- Anhang A, Tatsache 3: Ist q(x) ≤ c < 1/2, so wiegen alle übrigen Zustände zusammen höchstens c. -/
theorem R_klein (e : (1 : K) ≠ 0) (c : K) (hc : 0 ≤ c) (hc2 : 2 * c < 1) (t s₁ s₂ s₃ : Nat) (ht : 0 < t)
    (h : S.Klein c t s₁ s₂ s₃) : S.R t s₁ s₂ s₃ ≤ c := by
  rw [S.Klein_iff e c t _ _ _ ht] at h
  have r0 := S.R_nonneg t s₁ s₂ s₃ ht
  have r1 := S.R_faellt t (2 * t) s₁ s₂ s₃ ht (by omega)
  have r2 := S.R_doppelt t s₁ s₂ s₃ ht
  generalize S.R t s₁ s₂ s₃ = a at *
  generalize S.R (2 * t) s₁ s₂ s₃ = b at *
  have c1 : 0 ≤ (1 + c) * (1 + c) := quadrat _
  have ha1 : 0 < 1 + a := lt_of_lt_of_le (one_pos e) (le_aus r0 (by grind +ring))
  -- a(1 + c²) ≤ 2c
  have h1 : a * (1 + c * c) ≤ 2 * c := by
    have h2 := le_trans h (mul_le_left c1 (add_le (le_refl 1) r1))
    have h3 := le_of_mul_le ha1 (show (1 + a) * ((1 + a) * (1 + c * c)) ≤ (1 + a) * ((1 + c) * (1 + c)) by
      rw [← CommRing.mul_assoc, CommRing.mul_comm (1 + a) ((1 + c) * (1 + c))]; exact h2)
    exact le_aus (sub_nonneg.2 h3) (by clear h h2 h3; grind +ring)
  -- also a < 1 und a·c < 1
  have a1 : a < 1 := by
    have : a ≤ 2 * c := le_trans (le_aus (mul_nonneg r0 (quadrat c)) (by clear h h1; grind +ring)) h1
    exact lt_of_le_of_lt this hc2
  have cl : c < 1 := lt_of_le_of_lt (le_aus hc (by grind +ring)) hc2
  have ac : 0 < 1 - a * c := by
    apply sub_pos.2
    refine lt_of_le_of_lt (mul_le_left r0 (le_of_lt cl)) ?_
    rwa [CommRing.mul_one]
  -- 0 ≤ 2(c − a)(1 − ac)
  have h4 := le_trans h (mul_le_left c1 (add_le (le_refl 1) r2))
  apply le_of_mul_le (Geordnet.mal _ _ (alsK_pos (K := K) e (show 0 < 2 by decide)) ac)
  refine le_aus (sub_nonneg.2 h4) ?_
  show 2 * (1 - a * c) * c - 2 * (1 - a * c) * a = _
  clear h h1 h4 ac cl a1
  grind +ring

/-- R(t+1)·R(t+k) ≤ R(t)·R(t+k+1): Das Verhältnis zweier aufeinanderfolgender Gewichte fällt nicht. -/
theorem Verhaeltnis (t s₁ s₂ s₃ : Nat) (ht : 0 < t) (k : Nat) :
    S.R (t + 1) s₁ s₂ s₃ * S.R (t + k) s₁ s₂ s₃ ≤ S.R t s₁ s₂ s₃ * S.R (t + k + 1) s₁ s₂ s₃ := by
  induction k with
  | zero => rw [CommRing.mul_comm]; exact le_refl _
  | succ k ih =>
    have h1 := S.R_schwarz (t + k) s₁ s₂ s₃ (by omega)
    have p0 := S.R_nonneg t s₁ s₂ s₃ ht
    have p1 := S.R_nonneg (t + 1) s₁ s₂ s₃ (by omega)
    have p2 := S.R_nonneg (t + k + 1) s₁ s₂ s₃ (by omega)
    have p3 := S.R_nonneg (t + k + 2) s₁ s₂ s₃ (by omega)
    show S.R (t + 1) s₁ s₂ s₃ * S.R (t + k + 1) s₁ s₂ s₃ ≤ S.R t s₁ s₂ s₃ * S.R (t + k + 2) s₁ s₂ s₃
    generalize S.R t s₁ s₂ s₃ = a at *
    generalize S.R (t + 1) s₁ s₂ s₃ = a' at *
    generalize S.R (t + k) s₁ s₂ s₃ = g at *
    generalize S.R (t + k + 1) s₁ s₂ s₃ = g' at *
    generalize S.R (t + k + 2) s₁ s₂ s₃ = g'' at *
    rcases (Geordnet.kleiner_gleich 0 g').1 p2 with h2 | h2
    · apply le_of_mul_le h2
      have h3 := mul_le_left p1 h1
      have h4 := mul_le_right p3 ih
      have e1 : g' * (a' * g') = a' * (g' * g') := by clear h1 h3 h4 ih; grind +ring
      have e2 : g' * (a * g'') = a * g' * g'' := by clear h1 h3 h4 ih e1; grind +ring
      rw [e1, e2]
      refine le_trans h3 ?_
      rwa [← CommRing.mul_assoc]
    · rw [← h2, CommRing.mul_zero]
      exact mul_nonneg p0 p3

/-- R(t+1)ᵏ·R(t) ≤ R(t)ᵏ·R(t+k). -/
theorem vorwaerts (t s₁ s₂ s₃ : Nat) (ht : 0 < t) (k : Nat) :
    S.R (t + 1) s₁ s₂ s₃ ^ k * S.R t s₁ s₂ s₃ ≤ S.R t s₁ s₂ s₃ ^ k * S.R (t + k) s₁ s₂ s₃ := by
  induction k with
  | zero => rw [CommRing.pow_zero, CommRing.pow_zero]; exact le_refl _
  | succ k ih =>
    have h1 := S.Verhaeltnis t s₁ s₂ s₃ ht k
    have p0 := S.R_nonneg t s₁ s₂ s₃ ht
    have p1 := S.R_nonneg (t + 1) s₁ s₂ s₃ (by omega)
    rw [CommRing.pow_succ, CommRing.pow_succ]
    show _ ≤ _ * S.R (t + k + 1) s₁ s₂ s₃
    have q0 := pow_nonneg p0 k
    generalize S.R t s₁ s₂ s₃ = a at *
    generalize S.R (t + 1) s₁ s₂ s₃ = a' at *
    generalize S.R (t + k) s₁ s₂ s₃ = g at *
    generalize S.R (t + k + 1) s₁ s₂ s₃ = g' at *
    generalize a ^ k = x at *
    generalize a' ^ k = y at *
    have h2 := mul_le_left p1 ih
    have h3 := mul_le_left q0 h1
    have e1 : y * a' * a = a' * (y * a) := by clear h1 h2 h3 ih; grind +ring
    have e2 : a' * (x * g) = x * (a' * g) := by clear h1 h2 h3 ih e1; grind +ring
    have e3 : x * a * g' = x * (a * g') := CommRing.mul_assoc _ _ _
    rw [e1, e3]
    rw [e2] at h2
    exact le_trans h2 h3

/-- R(t+k)ᵏ⁺¹ ≤ R(t)·R(t+k+1)ᵏ. -/
theorem rueckwaerts (t s₁ s₂ s₃ : Nat) (ht : 0 < t) (k : Nat) :
    S.R (t + k) s₁ s₂ s₃ ^ (k + 1) ≤ S.R t s₁ s₂ s₃ * S.R (t + k + 1) s₁ s₂ s₃ ^ k := by
  induction k with
  | zero =>
    rw [CommRing.pow_succ, CommRing.pow_zero, CommRing.pow_zero, CommRing.one_mul, CommRing.mul_one]
    exact le_refl _
  | succ k ih =>
    have h1 := S.R_schwarz (t + k) s₁ s₂ s₃ (by omega)
    have p0 := S.R_nonneg t s₁ s₂ s₃ ht
    have p1 := S.R_nonneg (t + k) s₁ s₂ s₃ (by omega)
    have p2 := S.R_nonneg (t + k + 1) s₁ s₂ s₃ (by omega)
    have p3 := S.R_nonneg (t + k + 2) s₁ s₂ s₃ (by omega)
    show S.R (t + k + 1) s₁ s₂ s₃ ^ (k + 1 + 1) ≤ S.R t s₁ s₂ s₃ * S.R (t + k + 2) s₁ s₂ s₃ ^ (k + 1)
    generalize S.R t s₁ s₂ s₃ = a at *
    generalize S.R (t + k) s₁ s₂ s₃ = g at *
    generalize S.R (t + k + 1) s₁ s₂ s₃ = g' at *
    generalize S.R (t + k + 2) s₁ s₂ s₃ = g'' at *
    rcases (Geordnet.kleiner_gleich 0 g').1 p2 with h2 | h2
    · have e : (1 : K) ≠ 0 := by
        intro e
        have : g' = 0 := by rw [← CommRing.mul_one g', e, CommRing.mul_zero]
        exact Geordnet.nicht_selbst (0 : K) (by rwa [this] at h2)
      apply le_of_mul_le (pow_pos e h2 k)
      -- g'^(2k+2) ≤ (g·g'')^(k+1)
      have h3 := pow_le (mul_nonneg p2 p2) h1 (k + 1)
      rw [mal_pot, mal_pot] at h3
      have h4 := mul_le_right (pow_nonneg p3 (k + 1)) ih
      have e1 : g' ^ k * g' ^ (k + 1 + 1) = g' ^ (k + 1) * g' ^ (k + 1) := by
        rw [← CommRing.pow_add, ← CommRing.pow_add]; congr 1; omega
      have e2 : g' ^ k * (a * g'' ^ (k + 1)) = a * g' ^ k * g'' ^ (k + 1) := by
        generalize g' ^ k = x
        generalize g'' ^ (k + 1) = y
        clear h1 h2 h3 h4 ih e1; grind +ring
      rw [e1, e2]
      exact le_trans h3 h4
    · rw [← h2, CommRing.pow_succ, CommRing.mul_zero]
      exact mul_nonneg p0 (pow_nonneg p3 _)

/-- Schritt 1, die untere Schranke für die Gewichte zur Zeit 2t + 2: Mit a = R(t) ≤ c ≤ 0,0305 und
    H = R(2t) ist R(2t+2) ≥ H − (2/t)·(2,4966·H + 0,0305·a). Das ersetzt das Glied Σ wᵢ² ln(1/wᵢ) des
    Dokuments; statt des Logarithmus steht seine Tangente bei 0,0305. y ist 3,4966, c₀ ist 0,0305. -/
theorem Zeit_rest (e : (1 : K) ≠ 0) (hK : Kehrwerte K) {t : Nat} {T y c₀ : K} (ht : 1000 ≤ t)
    (hT : alsK t * T = 1) (hy : 10000 * y = 34966) (hc₀ : 10000 * c₀ = 305) (s₁ s₂ s₃ : Nat)
    (ha : S.R t s₁ s₂ s₃ ≤ c₀) :
    S.R (2 * t) s₁ s₂ s₃ - 2 * (T * ((y - 1) * S.R (2 * t) s₁ s₂ s₃ + c₀ * S.R t s₁ s₂ s₃)) ≤
      S.R (2 * t + 2) s₁ s₂ s₃ := by
  have p0 := S.R_nonneg t s₁ s₂ s₃ (by omega)
  have p1 := S.R_nonneg (2 * t) s₁ s₂ s₃ (by omega)
  have p2 := S.R_nonneg (2 * t + 1) s₁ s₂ s₃ (by omega)
  have p3 := S.R_nonneg (2 * t + 2) s₁ s₂ s₃ (by omega)
  have hd := S.R_doppelt t s₁ s₂ s₃ (by omega)
  have hs := S.R_schwarz (2 * t) s₁ s₂ s₃ (by omega)
  have hr := S.rueckwaerts t s₁ s₂ s₃ (by omega) t
  rw [← Nat.two_mul] at hr
  have hzy := Zahl_y e hK ht hT hy
  obtain ⟨T0, hTk⟩ := kehr e (by omega) hT
  have T1000 : (1000 : K) * T ≤ 1 := hTk 1000 ht
  generalize S.R t s₁ s₂ s₃ = a at *
  generalize S.R (2 * t) s₁ s₂ s₃ = H at *
  generalize S.R (2 * t + 1) s₁ s₂ s₃ = H₁ at *
  generalize S.R (2 * t + 2) s₁ s₂ s₃ = H₂ at *
  have y1 : 0 ≤ y - 1 := le_of_mul_le (alsK_pos (K := K) e (show 0 < 10000 by decide)) (by
    show 10000 * 0 ≤ 10000 * (y - 1)
    refine le_aus (zahl_nonneg (K := K) 24966) ?_
    show 10000 * (y - 1) - 10000 * 0 = 24966
    have : (10000 : K) * (y - 1) = 10000 * y - 10000 := by clear hy hT; grind +ring
    rw [this, hy]; clear hy hT; grind +ring)
  have y0 : 0 ≤ y := le_trans y1 (le_aus one_nonneg (by clear hy hT; grind +ring))
  have c₀0 : 0 ≤ c₀ := le_trans p0 ha
  have G0 : 0 ≤ T * ((y - 1) * H + c₀ * a) :=
    mul_nonneg T0 (add_nonneg (mul_nonneg y1 p1) (mul_nonneg c₀0 p0))
  rcases (Geordnet.kleiner_gleich 0 H).1 p1 with hH | hH
  · -- H > 0: rechnen mit r = H₁/H und β = a/H
    obtain ⟨j, hj⟩ := hK H (fun h0 => Geordnet.nicht_selbst (0 : K) (by rwa [h0] at hH))
    have j0 : 0 ≤ j := kehrwert_nonneg hH hj
    have jpos : 0 < j := by
      rcases (Geordnet.kleiner_gleich 0 j).1 j0 with h | h
      · exact h
      · rw [← h, CommRing.mul_zero] at hj; exact absurd hj.symm e
    -- 1 ≤ β·rᵗ
    have h1 : 1 ≤ a * j * (H₁ * j) ^ t := by
      have h2 := mul_le_right (pow_nonneg j0 (t + 1)) hr
      rw [← mal_pot, hj, FfgftPilot.Dok421Winkel.eins_pot] at h2
      rw [mal_pot]
      refine le_trans h2 (le_aus (le_refl 0) ?_)
      rw [CommRing.pow_succ]
      generalize H₁ ^ t = u
      generalize j ^ t = v
      clear h2 hr hzy hj hd hs hy hc₀ hT
      grind +ring
    -- B = c₀β − 1 ≥ 0, denn H ≤ a² ≤ c₀·a
    have hB : 0 ≤ c₀ * (a * j) - 1 := by
      have h2 := mul_le_right j0 (le_trans hd (mul_le_right p0 ha))
      rw [hj] at h2
      refine le_aus (sub_nonneg.2 h2) ?_
      clear h2 hr hzy hj hd hs hy hc₀ hT h1
      grind +ring
    have r0 : 0 ≤ H₁ * j := mul_nonneg p2 j0
    have hyT : 0 < 1 - y * T := by
      apply sub_pos.2
      have : 10000 * (y * T) < 10000 * 1 := by
        rw [← CommRing.mul_assoc, hy, CommRing.mul_one]
        refine lt_of_le_of_lt (le_trans (?_ : (34966 : K) * T ≤ 35 * (1000 * T)) (mul_le_left (zahl_nonneg (K := K) 35) T1000)) ?_
        · refine le_aus (mul_nonneg (zahl_nonneg (K := K) 34) T0) ?_
          show 35 * (1000 * T) - 34966 * T = 34 * T
          clear hr hzy hj hd hs hy hc₀ hT h1 hB T1000 hTk; grind +ring
        · show 35 * (1 : K) < 10000
          rw [CommRing.mul_one]
          refine lt_of_lt_of_le ?_ (zahl_le (K := K) (show 36 ≤ 10000 by decide))
          have := Geordnet.plus _ _ (35 : K) (one_pos e)
          have e1 : (0 : K) + 35 = 35 := CommRing.zero_add _
          have e2 : (1 : K) + 35 = OfNat.ofNat 36 := by
            show (1 : K) + 35 = 36
            clear hr hzy hj hd hs hy hc₀ hT h1 hB T1000 hTk this e1; grind +ring
          rwa [e1, e2] at this
      rcases le_or_lt (1 : K) (y * T) with h | h
      · exact absurd this (not_lt_of_le (mul_le_left (zahl_nonneg (K := K) 10000) h))
      · exact h
    -- r ≥ (1 − yT)(1 − BT)
    have hrho : (1 - y * T) * (1 - (c₀ * (a * j) - 1) * T) ≤ H₁ * j := by
      rcases le_or_lt (1 - (c₀ * (a * j) - 1) * T) 0 with hBT | hBT
      · refine le_trans (mul_le_left (le_of_lt hyT) hBT) ?_
        rwa [CommRing.mul_zero]
      · rcases le_or_lt ((1 - y * T) * (1 - (c₀ * (a * j) - 1) * T)) (H₁ * j) with h | h
        · exact h
        · exfalso
          obtain ⟨n, hn⟩ : ∃ n, t = n + 1 := ⟨t - 1, by omega⟩
          have h2 := pow_lt r0 h n
          rw [← hn] at h2
          -- β > 0
          have bpos : 0 < a * j := by
            rcases (Geordnet.kleiner_gleich 0 (a * j)).1 (mul_nonneg p0 j0) with h3 | h3
            · exact h3
            · rw [← h3, CommRing.zero_mul] at h1
              exact absurd (one_pos e) (not_lt_of_le h1)
          -- β·(1 − yT)ᵗ·(1 − BT)ᵗ ≤ 1
          have h4 : a * j * ((1 - y * T) * (1 - (c₀ * (a * j) - 1) * T)) ^ t ≤ 1 := by
            rw [mal_pot]
            have q1 := pow_nonneg (le_of_lt hBT) t
            have b1 : (c₀ * (a * j) - 1) * T ≤ 1 := by
              refine le_aus (le_of_lt hBT) rfl
            have b0 := mul_nonneg hB T0
            have q2 := gegen_eins b0 b1 t
            have q3 := Potenz_linear (add_nonneg one_nonneg b0) t
            have q4 : alsK t * ((c₀ * (a * j) - 1) * T) = c₀ * (a * j) - 1 := by
              have : alsK t * ((c₀ * (a * j) - 1) * T) = (c₀ * (a * j) - 1) * (alsK t * T) := by
                generalize (alsK t : K) = m
                clear hr hzy hj hd hs hy hc₀ hT h1 hB T1000 hTk h2 q2 q3; grind +ring
              rw [this, hT, CommRing.mul_one]
            rw [q4] at q3
            have q5 := le_trans (mul_le_left q1 q3) q2
            -- (1 − yT)ᵗ ≤ c₀
            have q6 : (1 - y * T) ^ t ≤ c₀ := le_of_mul_le (alsK_pos (K := K) e (show 0 < 10000 by decide)) (by
              show 10000 * _ ≤ 10000 * c₀
              rw [hc₀]; exact hzy)
            have q7 := mul_le_left (mul_nonneg (le_of_lt bpos) q1) q6
            refine le_trans ?_ (le_trans q7 (le_trans ?_ q5))
            · refine le_aus (le_refl 0) ?_
              generalize (1 - y * T) ^ t = u
              generalize (1 - (c₀ * (a * j) - 1) * T) ^ t = v
              clear hr hzy hj hd hs hy hc₀ hT h1 hB T1000 hTk h2 q2 q3 q4 q5 q6 q7; grind +ring
            · refine le_aus (le_refl 0) ?_
              generalize (1 - (c₀ * (a * j) - 1) * T) ^ t = v
              clear hr hzy hj hd hs hy hc₀ hT h1 hB T1000 hTk h2 q2 q3 q4 q5 q6 q7; grind +ring
          -- β·rᵗ < β·ρᵗ ≤ 1 ≤ β·rᵗ
          have h5 := Geordnet.mal _ _ bpos (sub_pos.2 h2)
          have h6 : a * j * (H₁ * j) ^ t < a * j * ((1 - y * T) * (1 - (c₀ * (a * j) - 1) * T)) ^ t := by
            apply sub_pos.1
            have : a * j * ((1 - y * T) * (1 - (c₀ * (a * j) - 1) * T)) ^ t - a * j * (H₁ * j) ^ t =
                a * j * (((1 - y * T) * (1 - (c₀ * (a * j) - 1) * T)) ^ t - (H₁ * j) ^ t) := by
              generalize ((1 - y * T) * (1 - (c₀ * (a * j) - 1) * T)) ^ t = u
              generalize (H₁ * j) ^ t = v
              clear hr hzy hj hd hs hy hc₀ hT h1 hB T1000 hTk h2 h4 h5; grind +ring
            rwa [this]
          exact Geordnet.nicht_selbst (1 : K) (lt_of_le_of_lt h1 (lt_of_lt_of_le h6 h4))
    -- H₁ ≥ H − T((y − 1)H + c₀a)
    have h7 : H - T * ((y - 1) * H + c₀ * a) ≤ H₁ := by
      have h8 := mul_le_right p1 hrho
      have e1 : H₁ * j * H = H₁ := by
        have : H₁ * j * H = H₁ * (H * j) := by clear hr hzy hj hd hs hy hc₀ hT h1 hB T1000 hTk hrho h8; grind +ring
        rw [this, hj, CommRing.mul_one]
      rw [e1] at h8
      refine le_trans (le_aus (mul_nonneg (mul_nonneg (mul_nonneg y0 T0) (mul_nonneg hB T0)) p1) ?_) h8
      · have e2 : (1 - y * T) * (1 - (c₀ * (a * j) - 1) * T) * H - (H - T * ((y - 1) * H + c₀ * a)) =
            y * T * ((c₀ * (a * j) - 1) * T) * H + T * c₀ * a * (1 - H * j) := by
          clear hr hzy hj hd hs hy hc₀ hT h1 hB T1000 hTk hrho h8; grind +ring
        rw [e2, hj]
        clear hr hzy hj hd hs hy hc₀ hT h1 hB T1000 hTk hrho h8 e2; grind +ring
    -- H·H₂ ≥ H₁²
    apply le_of_mul_le hH
    refine le_trans ?_ hs
    rcases le_or_lt 0 (H - T * ((y - 1) * H + c₀ * a)) with h9 | h9
    · refine le_trans (le_aus (quadrat (T * ((y - 1) * H + c₀ * a))) ?_) (mul_le h9 h7 h9 h7)
      clear hr hzy hj hd hs hy hc₀ hT h1 hB T1000 hTk hrho h7; grind +ring
    · refine le_trans ?_ (quadrat H₁)
      have h10 : H - 2 * (T * ((y - 1) * H + c₀ * a)) ≤ 0 :=
        le_trans (le_aus G0 (by clear hr hzy hj hd hs hy hc₀ hT h1 hB T1000 hTk hrho h7; grind +ring)) (le_of_lt h9)
      have h11 := mul_le_left p1 h10
      rwa [CommRing.mul_zero] at h11
  · -- H = 0
    refine le_trans (le_aus (mul_nonneg (zahl_nonneg (K := K) 2) G0) ?_) p3
    show 0 - (H - 2 * (T * ((y - 1) * H + c₀ * a))) = 2 * (T * ((y - 1) * H + c₀ * a))
    rw [← hH]
    clear hr hzy hd hs hy hc₀ hT T1000 hTk
    grind +ring

/-- Schritt 1: Eine Raumseite wächst von 2t auf 2t + j, j ≤ 2. Vorher sei q(x) ≤ c ≤ 0,0305, danach ist
    q(x) ≤ c·m mit m = 1 + 1,163/t. Das Dokument findet dafür den Faktor 1 + M(q)/t; M(q) ist bei der
    Schwelle 1,1607. -/
theorem Raumschritt (e : (1 : K) ≠ 0) (hK : Kehrwerte K) {t : Nat} {T m c : K} (ht : 1000 ≤ t)
    (hT : alsK t * T = 1) (hm : 1000 * m = 1000 + 1163 * T) (hc : 0 ≤ c) (hc1 : 2000 * c ≤ 61)
    (j : Nat) (hj : j ≤ 2) (r₁ r₂ : Nat) (h : S.Klein c t (2 * t) r₁ r₂) :
    S.Klein (c * m) t (2 * t + j) r₁ r₂ := by
  obtain ⟨T0, hTk⟩ := kehr e (by omega) hT
  have T1000 : (1000 : K) * T ≤ 1 := hTk 1000 ht
  have zehn := alsK_pos (K := K) e (show 0 < 10000 by decide)
  obtain ⟨i, hi⟩ := hK (10000 : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
    rwa [show (alsK 10000 : K) = 0 from h0] at zehn))
  -- die Zahlen 3,4966 und 0,0305
  have dezi : ∀ x : K, 10000 * (x * i) = x := by
    intro x
    have : (10000 : K) * (x * i) = x * (10000 * i) := by clear hm hT hi; grind +ring
    rw [this, hi, CommRing.mul_one]
  have hy := dezi 34966
  have hc₀ := dezi 305
  generalize (34966 : K) * i = y at hy
  generalize (305 : K) * i = c₀ at hc₀
  have cc₀ : c ≤ c₀ := by
    apply le_of_mul_le zehn
    show 10000 * c ≤ 10000 * c₀
    rw [hc₀]
    refine le_aus (mul_nonneg (zahl_nonneg (K := K) 5) (sub_nonneg.2 hc1)) ?_
    show 305 - 10000 * c = 5 * (61 - 2000 * c)
    clear hm hT hi hy hc₀; grind +ring
  have c2 : 2 * c < 1 := by
    rcases le_or_lt 1 (2 * c) with h1 | h1
    · exfalso
      have h2 := mul_le_left (zahl_nonneg (K := K) 1000) h1
      have e1 : (alsK 1000 : K) * (2 * c) = 2000 * c := by
        show (1000 : K) * (2 * c) = 2000 * c
        clear hm hT hi hy hc₀ h2; grind +ring
      rw [e1, CommRing.mul_one] at h2
      have h3 : (alsK 1000 : K) ≤ alsK 61 := le_trans h2 hc1
      have h4 := alsK_pos (K := K) e (show 0 < 939 by decide)
      have h5 := Geordnet.plus _ _ (alsK 61) h4
      rw [CommRing.zero_add] at h5
      rw [show (alsK 939 : K) + alsK 61 = alsK 1000 from (CommRing.ofNat_add 939 61).symm] at h5
      exact not_lt_of_le h3 h5
    · exact h1
  -- das Gewicht der übrigen Zustände vorher
  have ha := S.R_klein e c hc c2 t _ _ _ (by omega) h
  have hG := S.Zeit_rest e hK ht hT hy hc₀ (2 * t) r₁ r₂ (le_trans ha cc₀)
  have hkl := (S.Klein_iff e c t _ _ _ (by omega)).1 h
  have p0 := S.R_nonneg t (2 * t) r₁ r₂ (by omega)
  have p1 := S.R_nonneg (2 * t) (2 * t) r₁ r₂ (by omega)
  have hd := S.R_doppelt t (2 * t) r₁ r₂ (by omega)
  have hHj := S.R_faellt (2 * t + j) (2 * t + 2) (2 * t) r₁ r₂ (by omega) (by omega)
  -- eine Schranke B = 1 + (c − 0,48c²)/t mit 1 + c ≤ Bᵗ
  have h197 : (197 : K) ≤ 200 - 96 * c := by
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 2000 by decide))
    refine le_aus (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 96) (sub_nonneg.2 hc1)) (zahl_nonneg (K := K) 144)) ?_
    show 2000 * (200 - 96 * c) - 2000 * 197 = 96 * (61 - 2000 * c) + 144
    clear hm hT hi hy hc₀; grind +ring
  obtain ⟨s, hs⟩ : ∃ s : K, 100 * s = 100 * c - 48 * (c * c) := ⟨(100 * c - 48 * (c * c)) * (100 * i), by
    have : (100 : K) * ((100 * c - 48 * (c * c)) * (100 * i)) = (100 * c - 48 * (c * c)) * (10000 * i) := by
      clear hm hT hi hy hc₀; grind +ring
    rw [this, hi, CommRing.mul_one]⟩
  have s0 : 0 ≤ s := by
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 200 by decide))
    show 200 * 0 ≤ 200 * s
    have e1 : (200 : K) * s = c * (200 - 96 * c) := by
      have : (200 : K) * s = 2 * (100 * s) := by clear hm hT hi hy hc₀ hs; grind +ring
      rw [this, hs]; clear hm hT hi hy hc₀ hs this; grind +ring
    rw [e1, CommRing.mul_zero]
    exact mul_nonneg hc (le_trans (zahl_nonneg (K := K) 197) h197)
  have hB : 1 + c ≤ (1 + s * T) ^ t := by
    have h1 := Potenz_quadratisch (mul_nonneg s0 T0) t
    have e1 : alsK t * (s * T) = s := by
      have : alsK t * (s * T) = s * (alsK t * T) := by
        generalize (alsK t : K) = n; clear hm hT hi hy hc₀ hs h1; grind +ring
      rw [this, hT, CommRing.mul_one]
    have e2 : alsK t * (alsK t - 1) * (s * T * (s * T)) = s * s * (1 - T) := by
      have : alsK t * (alsK t - 1) * (s * T * (s * T)) = alsK t * (s * T) * (alsK t * (s * T) - s * T) := by
        generalize (alsK t : K) = n; clear hm hT hi hy hc₀ hs h1 e1; grind +ring
      rw [this, e1]; clear hm hT hi hy hc₀ hs h1 e1 this; grind +ring
    rw [e1, e2] at h1
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 2 by decide))
    refine le_trans ?_ h1
    show 2 * (1 + c) ≤ _
    -- 40000-fach: c²·((200 − 96c)²(1 − T) − 38400) ≥ 0
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 40000 by decide))
    have h2 := mul_le (zahl_nonneg (K := K) 197) h197 (zahl_nonneg (K := K) 197) h197
    have T1 : 0 ≤ 1 - T := sub_nonneg.2 (le_trans (le_aus (mul_nonneg (zahl_nonneg (K := K) 999) T0) (by
      show 1000 * T - T = 999 * T
      clear hm hT hi hy hc₀ hs h1 e1 e2; grind +ring)) T1000)
    have h3 := mul_le_right T1 h2
    have h4 : (38400 : K) ≤ (200 - 96 * c) * (200 - 96 * c) * (1 - T) := by
      refine le_trans (le_aus (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 39) (sub_nonneg.2 T1000))
        (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 191) T0) (zahl_nonneg (K := K) 370))) ?_) h3
      show (197 : K) * 197 * (1 - T) - 38400 = 39 * (1 - 1000 * T) + (191 * T + 370)
      clear hm hT hi hy hc₀ hs h1 e1 e2 h2 h3; grind +ring
    refine le_aus (mul_nonneg (quadrat c) (sub_nonneg.2 h4)) ?_
    show 40000 * (2 + 2 * s + s * s * (1 - T)) - 40000 * (2 * (1 + c)) = _
    have e3 : (40000 : K) * (2 + 2 * s + s * s * (1 - T)) =
        80000 + 800 * (100 * s) + 4 * (100 * s) * (100 * s) * (1 - T) := by
      clear hm hT hi hy hc₀ hs h1 e1 e2 h2 h3 h4; grind +ring
    rw [e3, hs]
    clear hm hT hi hy hc₀ hs h1 e1 e2 h2 h3 h4 e3; grind +ring
  have B0 : 1 ≤ 1 + s * T := le_aus (mul_nonneg s0 T0) (by clear hm hT hi hy hc₀ hs; grind +ring)
  -- D = 1 − (2/t)·(2,4966·c² + 0,0305·c), und D·(1 + R(2t)) ≤ 1 + R(2t + j)
  have hD : (1 - 2 * (T * ((y - 1) * (c * c) + c₀ * c))) * (1 + S.R (2 * t) (2 * t) r₁ r₂) ≤
      1 + S.R (2 * t + j) (2 * t) r₁ r₂ := by
    have hHc : S.R (2 * t) (2 * t) r₁ r₂ ≤ c * c := le_trans hd (mul_le p0 ha p0 ha)
    generalize S.R t (2 * t) r₁ r₂ = a at *
    generalize S.R (2 * t) (2 * t) r₁ r₂ = H at *
    generalize S.R (2 * t + j) (2 * t) r₁ r₂ = Hj at *
    generalize S.R (2 * t + 2) (2 * t) r₁ r₂ = H₂ at *
    have y1 : 0 ≤ y - 1 := le_of_mul_le zehn (by
      show 10000 * 0 ≤ 10000 * (y - 1)
      refine le_aus (zahl_nonneg (K := K) 24966) ?_
      show 10000 * (y - 1) - 10000 * 0 = 24966
      have : (10000 : K) * (y - 1) = 10000 * y - 10000 := by clear hy hT hm hs hi hc₀; grind +ring
      rw [this, hy]; clear hy hT hm hs hi hc₀; grind +ring)
    have c₀0 := le_trans hc cc₀
    have g1 := add_nonneg (mul_nonneg y1 (sub_nonneg.2 hHc)) (mul_nonneg c₀0 (sub_nonneg.2 ha))
    have g2 := mul_nonneg (add_nonneg (mul_nonneg y1 (quadrat c)) (mul_nonneg c₀0 hc)) p1
    have g3 := mul_nonneg (mul_nonneg (zahl_nonneg (K := K) 2) T0) (add_nonneg g1 g2)
    refine le_trans ?_ (add_le (le_refl 1) (le_trans hG hHj))
    refine le_aus g3 ?_
    show 1 + (H - 2 * (T * ((y - 1) * H + c₀ * a))) -
      (1 - 2 * (T * ((y - 1) * (c * c) + c₀ * c))) * (1 + H) =
      2 * T * ((y - 1) * (c * c - H) + c₀ * (c - a) + ((y - 1) * (c * c) + c₀ * c) * H)
    clear hy hT hm hs hi hc₀ hG hkl hd hB g1 g2 g3
    grind +ring
  -- die Ungleichung in c und T
  have hZ : (1 + s * T) * (1 + s * T) * (1 + c * m * (c * m)) * ((1 + c) * (1 + c)) ≤
      (1 + c * m) * (1 + c * m) * (1 + c * c) * (1 - 2 * (T * ((y - 1) * (c * c) + c₀ * c))) := by
    have h1 := Zeuge hc (sub_nonneg.2 hc1) T0 (sub_nonneg.2 T1000)
    apply le_of_mul_le (Geordnet.mal _ _ zehn (alsK_pos (K := K) e (show 0 < 1000000 by decide)))
    show 10000 * 1000000 * _ ≤ 10000 * 1000000 * _
    have e1 : (10000 : K) * 1000000 * ((1 + s * T) * (1 + s * T) * (1 + c * m * (c * m)) * ((1 + c) * (1 + c))) =
        (100 + 100 * s * T) * (100 + 100 * s * T) * (1000000 + c * c * (1000 * m * (1000 * m))) *
          ((1 + c) * (1 + c)) := by
      clear hy hT hm hs hi hc₀ hG hkl hd hB hD h1; grind +ring
    have e2 : (10000 : K) * 1000000 * ((1 + c * m) * (1 + c * m) * (1 + c * c) *
        (1 - 2 * (T * ((y - 1) * (c * c) + c₀ * c)))) =
        (1000 + c * (1000 * m)) * (1000 + c * (1000 * m)) * (1 + c * c) *
          (10000 - 2 * T * ((10000 * y - 10000) * (c * c) + 10000 * c₀ * c)) := by
      clear hy hT hm hs hi hc₀ hG hkl hd hB hD h1 e1; grind +ring
    have e3 : (34966 : K) - 10000 = 24966 := by clear hy hT hm hs hi hc₀ hG hkl hd hB hD h1 e1 e2; grind +ring
    rw [e1, e2, hs, hm, hy, hc₀, e3]
    exact h1
  -- zusammen: B²(1 + R(t))²(1 + (cm)²) ≤ (1 + cm)²(1 + R(2t + j))
  have hkey : (1 + s * T) * (1 + s * T) * ((1 + S.R t (2 * t) r₁ r₂) * (1 + S.R t (2 * t) r₁ r₂)) *
      (1 + c * m * (c * m)) ≤ (1 + c * m) * (1 + c * m) * (1 + S.R (2 * t + j) (2 * t) r₁ r₂) := by
    have q0 : 0 < 1 + c * c := lt_of_lt_of_le (one_pos e) (le_aus (quadrat c) (by
      clear hy hT hm hs hi hc₀ hG hkl hd hB hD hZ; grind +ring))
    apply le_of_mul_le q0
    have f1 : 0 ≤ (1 + s * T) * (1 + s * T) * (1 + c * m * (c * m)) :=
      mul_nonneg (quadrat _) (add_nonneg one_nonneg (quadrat _))
    have g1 := mul_le_left f1 hkl
    have g2 := mul_le_right (add_nonneg one_nonneg p1) hZ
    have g3 := mul_le_left (mul_nonneg (quadrat (1 + c * m)) (le_of_lt q0)) hD
    generalize S.R t (2 * t) r₁ r₂ = a at *
    generalize S.R (2 * t) (2 * t) r₁ r₂ = H at *
    generalize S.R (2 * t + j) (2 * t) r₁ r₂ = Hj at *
    generalize 1 - 2 * (T * ((y - 1) * (c * c) + c₀ * c)) = D at *
    generalize 1 + s * T = B at *
    generalize c * m = c' at *
    refine le_trans (le_trans (le_aus (le_refl 0) ?_) g1) (le_trans (le_trans (le_aus (le_refl 0) ?_) g2)
      (le_trans (le_trans (le_aus (le_refl 0) ?_) g3) (le_aus (le_refl 0) ?_)))
    all_goals clear hy hT hm hs hi hc₀ hG hkl hd hB hD hZ g1 g2 g3; grind +ring
  -- die Seite 2t oder 2t + j als Zeit gelesen
  have z1 := S.summe t (2 * t) r₁ r₂ (by omega)
  have z2 := S.summe (2 * t) t r₁ r₂ (by omega)
  have z3 := S.summe (2 * t + j) t r₁ r₂ (by omega)
  have z4 := S.summe (2 * t + j) (2 * t) r₁ r₂ (by omega)
  have w1 := S.R_nonneg (2 * t) t r₁ r₂ (by omega)
  have w2 := S.R_nonneg (2 * t + j) t r₁ r₂ (by omega)
  have w3 := S.R_faellt (2 * t) (2 * t + j) t r₁ r₂ (by omega) (by omega)
  have hv := S.vak_pos (2 * t) r₁ r₂
  have hu := S.vak_pos t r₁ r₂
  rw [S.tausch t (2 * t), z2] at z1
  unfold Klein
  rw [S.tausch t (2 * t + j), S.tausch (2 * t) (2 * t + j), z3, z4]
  clear z2 z3 z4 hG hkl hd hD hZ hHj
  generalize S.R t (2 * t) r₁ r₂ = a at *
  generalize S.R (2 * t + j) (2 * t) r₁ r₂ = Hj at *
  generalize S.R (2 * t) t r₁ r₂ = o at *
  generalize S.R (2 * t + j) t r₁ r₂ = o' at *
  generalize S.vak (2 * t) r₁ r₂ = v at *
  generalize S.vak t r₁ r₂ = u at *
  generalize 1 + s * T = B at *
  generalize c * m = c' at *
  have u0 := le_of_lt hu
  have v0 := le_of_lt hv
  have b0 : 0 ≤ B := le_trans one_nonneg B0
  have quad : ∀ (x : K) (n : Nat), x ^ (2 * n) = (x * x) ^ n := by
    intro x n
    rw [mal_pot, ← CommRing.pow_add, Nat.two_mul]
  -- u² ≤ v·B
  have huv : u * u ≤ v * B := by
    apply le_of_pow_le (mul_nonneg v0 b0) t (by omega)
    rw [mal_pot v B, ← quad]
    refine le_trans ?_ (mul_le_left (pow_nonneg v0 t) (le_trans (add_le (le_refl 1) ha) hB))
    rw [← z1]
    refine le_aus (mul_nonneg (pow_nonneg u0 (2 * t)) w1) ?_
    generalize u ^ (2 * t) = x
    clear hy hT hm hs hi hc₀ hB hkey z1 quad; grind +ring
  -- Z(t; 2t + j)² ≤ v^(2t+j)·B²(1 + a)²
  have h5 : u ^ (2 * t + j) * (1 + o') * (u ^ (2 * t + j) * (1 + o')) ≤
      v ^ (2 * t + j) * (B * B * ((1 + a) * (1 + a))) := by
    have h6 : u ^ (2 * t + j) * (1 + o') ≤ u ^ j * (v ^ t * (1 + a)) := by
      rw [← z1, CommRing.pow_add]
      refine le_aus (mul_nonneg (mul_nonneg (pow_nonneg u0 (2 * t)) (pow_nonneg u0 j)) (sub_nonneg.2 w3)) ?_
      generalize u ^ (2 * t) = x
      generalize u ^ j = x'
      clear hy hT hm hs hi hc₀ hB hkey z1 quad; grind +ring
    have h7 := mul_nonneg (pow_nonneg u0 (2 * t + j)) (add_nonneg one_nonneg w2)
    refine le_trans (mul_le h7 h6 h7 h6) ?_
    have h8 : u ^ j * u ^ j ≤ v ^ j * (B * B) := by
      rw [← mal_pot]
      refine le_trans (pow_le (mul_nonneg u0 u0) huv j) ?_
      rw [mal_pot]
      refine mul_le_left (pow_nonneg v0 j) ?_
      have h9 : ∀ n, B ^ n ≤ B ^ (n + 1) := by
        intro n
        rw [CommRing.pow_succ]
        have := mul_le_left (pow_nonneg b0 n) B0
        rwa [CommRing.mul_one] at this
      have h10 : B ^ 2 = B * B := by
        rw [CommRing.pow_succ, CommRing.pow_succ, CommRing.pow_zero, CommRing.one_mul]
      rw [← h10]
      rcases (show j = 0 ∨ j = 1 ∨ j = 2 by omega) with h | h | h
      · rw [h]; exact le_trans (h9 0) (h9 1)
      · rw [h]; exact h9 1
      · rw [h]; exact le_refl _
    have h11 := mul_le_right (quadrat (v ^ t * (1 + a))) h8
    refine le_trans (le_aus (le_refl 0) ?_) (le_trans h11 (le_aus (le_refl 0) ?_))
    · generalize u ^ j = x'
      generalize v ^ t = x
      clear hy hT hm hs hi hc₀ hB hkey z1 quad h8 h11 h6 h7; grind +ring
    · rw [CommRing.pow_add, quad, mal_pot]
      generalize v ^ j = x'
      generalize v ^ t = x
      clear hy hT hm hs hi hc₀ hB hkey z1 quad h8 h11 h6 h7; grind +ring
  have h12 := mul_le_right (add_nonneg one_nonneg (quadrat c')) h5
  have h13 := mul_le_left (pow_nonneg v0 (2 * t + j)) hkey
  refine le_trans h12 (le_trans (le_aus (le_refl 0) ?_) (le_trans h13 (le_aus (le_refl 0) ?_)))
  all_goals
    generalize v ^ (2 * t + j) = x
    clear hy hT hm hs hi hc₀ hB hkey z1 quad h5 h12 h13; grind +ring

/-- Schritt 2: Die Zeitseite wächst um einen Gitterabstand. Ist q(x) ≤ c < 1/2 zur Zeit t und c ≤ κᵗ mit
    κ ≤ 1, so ist q(x) ≤ κ·c zur Zeit t + 1. Mit κ = c^(1/t) ist das q^(1+1/t) wie im Dokument. Der Fall
    eines einzigen übrigen Zustands ist auch hier der ungünstigste. -/
theorem Zeitschritt (e : (1 : K) ≠ 0) (hK : Kehrwerte K) {t : Nat} {c κ : K} (ht : 0 < t) (hc : 0 ≤ c)
    (hc2 : 2 * c < 1) (κ0 : 0 ≤ κ) (κ1 : κ ≤ 1) (hκ : c ≤ κ ^ t) (s₁ s₂ s₃ : Nat)
    (h : S.Klein c t s₁ s₂ s₃) : S.Klein (κ * c) (t + 1) s₁ s₂ s₃ := by
  have ha := S.R_klein e c hc hc2 t _ _ _ ht h
  have hkl := (S.Klein_iff e c t _ _ _ ht).1 h
  apply (S.Klein_iff e (κ * c) (t + 1) _ _ _ (by omega)).2
  have p0 := S.R_nonneg t s₁ s₂ s₃ ht
  have p1 := S.R_nonneg (t + 1) s₁ s₂ s₃ (by omega)
  have p2 := S.R_nonneg (2 * t) s₁ s₂ s₃ (by omega)
  have p3 := S.R_nonneg (2 * (t + 1)) s₁ s₂ s₃ (by omega)
  have hf := S.R_faellt t (t + 1) s₁ s₂ s₃ ht (by omega)
  have hd := S.R_doppelt t s₁ s₂ s₃ ht
  have f1 := S.vorwaerts t s₁ s₂ s₃ ht t
  have f2 := S.Verhaeltnis t s₁ s₂ s₃ ht t
  have f3 := S.Verhaeltnis t s₁ s₂ s₃ ht (t + 1)
  rw [← Nat.two_mul] at f1 f2
  rw [show t + (t + 1) + 1 = 2 * (t + 1) by omega, show t + (t + 1) = 2 * t + 1 by omega] at f3
  -- a'²·R(2t) ≤ a²·R(2t + 2)
  have f4 := le_trans (mul_le_left p1 f2) (le_trans (le_aus (le_refl 0) (by
    show S.R t s₁ s₂ s₃ * (S.R (t + 1) s₁ s₂ s₃ * S.R (2 * t + 1) s₁ s₂ s₃) - _ = 0
    generalize S.R t s₁ s₂ s₃ = a
    generalize S.R (t + 1) s₁ s₂ s₃ = a'
    generalize S.R (2 * t + 1) s₁ s₂ s₃ = b
    clear f1 f2 f3 hkl hκ; grind +ring)) (mul_le_left p0 f3))
  clear f2 f3
  generalize S.R t s₁ s₂ s₃ = a at *
  generalize S.R (t + 1) s₁ s₂ s₃ = a' at *
  generalize S.R (2 * t) s₁ s₂ s₃ = b at *
  generalize S.R (2 * (t + 1)) s₁ s₂ s₃ = b' at *
  have kc0 := mul_nonneg κ0 hc
  rcases (Geordnet.kleiner_gleich 0 a).1 p0 with hpos | h0
  · obtain ⟨j, hj⟩ := hK a (fun h0 => Geordnet.nicht_selbst (0 : K) (by rwa [h0] at hpos))
    have j0 := kehrwert_nonneg hpos hj
    -- a' = δ·a
    have ea : a' = a' * j * a := by
      have : a' * j * a = a' * (a * j) := by clear f1 hkl hκ hj; grind +ring
      rw [this, hj, CommRing.mul_one]
    have d0 := mul_nonneg p1 j0
    generalize a' * j = δ at ea d0
    subst ea
    -- δᵗ ≤ a ≤ c ≤ κᵗ
    have hδ : δ ≤ κ := by
      apply le_of_pow_le κ0 t ht
      refine le_trans ?_ (le_trans ha hκ)
      apply le_of_mul_le (Geordnet.mal _ _ (pow_pos e hpos t) hpos)
      refine le_trans (le_trans (le_aus (le_refl 0) ?_) f1) (le_trans (mul_le_left (pow_nonneg p0 t) hd)
        (le_aus (le_refl 0) ?_))
      · rw [mal_pot]
        generalize a ^ t = x
        generalize δ ^ t = y
        clear f1 hkl hκ hj f4; grind +ring
      · generalize a ^ t = x
        clear f1 hkl hκ hj f4; grind +ring
    -- δ²·b ≤ b'
    have hb' : δ * δ * b ≤ b' := by
      apply le_of_mul_le (Geordnet.mal _ _ hpos hpos)
      refine le_trans (le_trans (le_aus (le_refl 0) ?_) f4) (le_aus (le_refl 0) ?_) <;>
        (clear f1 hkl hκ hj f4; grind +ring)
    -- b ≤ a² ≤ 1, κδb ≤ 1
    have cl : c ≤ 1 := le_trans (le_aus hc (by clear f1 hkl hκ hj f4; grind +ring)) (le_of_lt hc2)
    have a1 := le_trans ha cl
    have b1 : b ≤ 1 := by
      have := le_trans hd (mul_le p0 a1 p0 a1)
      rwa [CommRing.mul_one] at this
    have δ1 := le_trans hδ κ1
    have kdb : κ * δ * b ≤ 1 := by
      have h1 := mul_le (mul_nonneg κ0 d0) (mul_le κ0 κ1 d0 δ1) p2 b1
      rwa [CommRing.mul_one, CommRing.mul_one] at h1
    have hab := sub_nonneg.2 hd
    -- (1 + δa)²(1 + κ²b) ≤ (1 + κa)²(1 + δ²b)
    have g1 : (1 + δ * a) * (1 + δ * a) * (1 + κ * κ * b) ≤ (1 + κ * a) * (1 + κ * a) * (1 + δ * δ * b) := by
      have h1 := mul_nonneg (sub_nonneg.2 hδ) (add_nonneg (mul_nonneg (add_nonneg κ0 d0) hab)
        (mul_nonneg (mul_nonneg (zahl_nonneg (K := K) 2) p0) (sub_nonneg.2 kdb)))
      refine le_aus h1 ?_
      show _ = (κ - δ) * ((κ + δ) * (a * a - b) + 2 * a * (1 - κ * δ * b))
      clear f1 hkl hκ hj f4 h1; grind +ring
    -- (1 + κa)²(1 + κ²c²) ≤ (1 + κc)²(1 + κ²b)
    have g2 : (1 + κ * a) * (1 + κ * a) * (1 + κ * c * (κ * c)) ≤
        (1 + κ * c) * (1 + κ * c) * (1 + κ * κ * b) := by
      have h1 := mul_nonneg κ0 (sub_nonneg.2 hkl)
      have k1 := sub_nonneg.2 κ1
      have acb : 0 ≤ a * c - b := sub_nonneg.2 (le_trans hd (mul_le_left p0 ha))
      have h2 := mul_nonneg (mul_nonneg κ0 k1) hab
      have h3 := mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (zahl_nonneg (K := K) 2) κ0)
        (mul_nonneg k1 (add_nonneg one_nonneg κ0))) hc) acb
      have h4 := mul_nonneg (mul_nonneg (mul_nonneg κ0 (mul_nonneg k1 (add_nonneg one_nonneg
        (add_nonneg κ0 (quadrat κ))))) (quadrat c)) hab
      refine le_aus (add_nonneg (add_nonneg h1 h2) (add_nonneg h3 h4)) ?_
      show _ = κ * ((1 + c) * (1 + c) * (1 + b) - (1 + a) * (1 + a) * (1 + c * c)) + κ * (1 - κ) * (a * a - b) +
        (2 * κ * ((1 - κ) * (1 + κ)) * c * (a * c - b) +
          κ * ((1 - κ) * (1 + (κ + κ * κ))) * (c * c) * (a * a - b))
      clear f1 hkl hκ hj f4 h1 h2 h3 h4 g1; grind +ring
    -- zusammen, 1 + κ²b kürzen
    have q0 : 0 < 1 + κ * κ * b := lt_of_lt_of_le (one_pos e) (le_aus (mul_nonneg (quadrat κ) p2) (by
      clear f1 hkl hκ hj f4 g1 g2; grind +ring))
    have q1 : 0 ≤ 1 + δ * δ * b := add_nonneg one_nonneg (mul_nonneg (quadrat δ) p2)
    refine le_trans ?_ (mul_le_left (quadrat (1 + κ * c)) (add_le (le_refl 1) hb'))
    apply le_of_mul_le q0
    have h1 := mul_le_right (add_nonneg one_nonneg (quadrat (κ * c))) g1
    have h2 := mul_le_right q1 g2
    refine le_trans (le_trans (le_aus (le_refl 0) ?_) h1) (le_trans (le_trans (le_aus (le_refl 0) ?_) h2)
      (le_aus (le_refl 0) ?_)) <;>
      (clear f1 hkl hκ hj f4 g1 g2 h1 h2; grind +ring)
  · -- kein übriges Gewicht
    have : a' = 0 := by
      rcases (Geordnet.kleiner_gleich 0 a').1 p1 with h1 | h1
      · rw [← h0] at hf; exact absurd h1 (not_lt_of_le hf)
      · exact h1.symm
    subst this
    refine le_aus (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 2) kc0)
      (mul_nonneg (quadrat (1 + κ * c)) p3)) ?_
    show _ = 2 * (κ * c) + (1 + κ * c) * (1 + κ * c) * b'
    clear f1 hkl hκ f4 h0; grind +ring

/-- Eine größere Zahl c ist auch erlaubt, solange c ≤ 1 ist. -/
theorem Klein_groesser (e : (1 : K) ≠ 0) {q c : K} (hq : 0 ≤ q) (hqc : q ≤ c) (hc1 : c ≤ 1) (t s₁ s₂ s₃ : Nat)
    (ht : 0 < t) (h : S.Klein q t s₁ s₂ s₃) : S.Klein c t s₁ s₂ s₃ := by
  have hZ : 0 ≤ S.Z (2 * t) s₁ s₂ s₃ := by
    rw [S.summe _ _ _ _ (by omega)]
    exact mul_nonneg (pow_nonneg (le_of_lt (S.vak_pos _ _ _)) _)
      (add_nonneg one_nonneg (S.R_nonneg _ _ _ _ (by omega)))
  unfold Klein at h ⊢
  generalize S.Z (2 * t) s₁ s₂ s₃ = z2 at *
  generalize S.Z t s₁ s₂ s₃ = z1 at *
  have q0 : 0 < 1 + q * q := lt_of_lt_of_le (one_pos e) (le_aus (quadrat q) (by clear h; grind +ring))
  have hc := le_trans hq hqc
  -- (1 + c)²(1 + q²) − (1 + q)²(1 + c²) = 2(c − q)(1 − cq)
  have h1 : (1 + q) * (1 + q) * (1 + c * c) ≤ (1 + c) * (1 + c) * (1 + q * q) := by
    have h2 := mul_le hc hc1 hq (le_trans hqc hc1)
    rw [CommRing.mul_one] at h2
    refine le_aus (mul_nonneg (zahl_nonneg (K := K) 2) (mul_nonneg (sub_nonneg.2 hqc) (sub_nonneg.2 h2))) ?_
    show _ = 2 * ((c - q) * (1 - c * q))
    clear h h2; grind +ring
  apply le_of_mul_le q0
  have h3 := mul_le_right (add_nonneg one_nonneg (quadrat c)) h
  have h4 := mul_le_right hZ h1
  refine le_trans (le_trans (le_aus (le_refl 0) ?_) h3) (le_trans (le_trans (le_aus (le_refl 0) ?_) h4)
    (le_aus (le_refl 0) ?_)) <;> (clear h h1 h3 h4; grind +ring)

/-- Die drei Raumseiten darf man reihum vertauschen. -/
theorem Klein_reihum {c : K} {t s₁ s₂ s₃ : Nat} (h : S.Klein c t s₁ s₂ s₃) : S.Klein c t s₂ s₃ s₁ := by
  unfold Klein at h ⊢
  rwa [← S.reihum t s₁ s₂ s₃, ← S.reihum (2 * t) s₁ s₂ s₃]

/-- Schritt 3, der erste Teil eines Umlaufs: Alle drei Raumseiten wachsen von 2t auf 2t + j. Aus
    q(x) ≤ c ≤ 0,03042 wird höchstens c·m³. -/
theorem Raum_ganz (e : (1 : K) ≠ 0) (hK : Kehrwerte K) {t : Nat} {T m c : K} (ht : 1000 ≤ t)
    (hT : alsK t * T = 1) (hm : 1000 * m = 1000 + 1163 * T) (hc : 0 ≤ c) (hc1 : 100000 * c ≤ 3042)
    (j : Nat) (hj : j ≤ 2) (h : S.Klein c t (2 * t) (2 * t) (2 * t)) :
    S.Klein (c * m * m * m) t (2 * t + j) (2 * t + j) (2 * t + j) ∧ 0 ≤ c * m * m * m ∧
      2 * (c * m * m * m) < 1 ∧ 1 ≤ m := by
  obtain ⟨T0, hTk⟩ := kehr e (by omega) hT
  have T1000 : (1000 : K) * T ≤ 1 := hTk 1000 ht
  have m1 : 1 ≤ m := by
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 1000 by decide))
    refine le_aus (mul_nonneg (zahl_nonneg (K := K) 1163) T0) ?_
    show 1000 * m - 1000 * 1 = 1163 * T
    rw [hm]; clear hT hm; grind +ring
  have m0 := le_trans one_nonneg m1
  -- m ≤ 801/800
  have m8 : 800 * m ≤ 801 := by
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 1000 by decide))
    refine le_aus (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 931) (sub_nonneg.2 T1000))
      (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 600) T0) (zahl_nonneg (K := K) 69))) ?_
    show 1000 * 801 - 1000 * (800 * m) = 931 * (1 - 1000 * T) + (600 * T + 69)
    have : (1000 : K) * (800 * m) = 800 * (1000 * m) := by clear hT hm; grind +ring
    rw [this, hm]; clear hT hm this; grind +ring
  have c0 := mul_nonneg hc m0
  have c00 := mul_nonneg c0 m0
  have c000 := mul_nonneg c00 m0
  -- die Grenze 0,0305 hält
  have k1 := mul_le (mul_nonneg (zahl_nonneg (K := K) 800) m0) m8 (mul_nonneg (zahl_nonneg (K := K) 800) m0) m8
  have g2 : 2000 * (c * m * m) ≤ 61 := by
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 32000000 by decide))
    have k2 := mul_le (mul_nonneg (zahl_nonneg (K := K) 100000) hc) hc1
      (mul_nonneg (mul_nonneg (zahl_nonneg (K := K) 800) m0) (mul_nonneg (zahl_nonneg (K := K) 800) m0)) k1
    refine le_trans (le_trans (le_aus (le_refl 0) ?_) k2) (le_aus (zahl_nonneg (K := K) 249758) ?_)
    · show 100000 * c * (800 * m * (800 * m)) - 32000000 * (2000 * (c * m * m)) = 0
      clear hT hm k1 k2 m8; grind +ring
    · show (32000000 : K) * 61 - 3042 * (801 * 801) = 249758
      clear hT hm k1 k2 m8; grind +ring
  have g1 : 2000 * (c * m) ≤ 61 := by
    refine le_trans (le_aus (mul_nonneg (mul_nonneg (zahl_nonneg (K := K) 2000) c0) (sub_nonneg.2 m1)) ?_) g2
    show 2000 * (c * m * m) - 2000 * (c * m) = 2000 * (c * m) * (m - 1)
    clear hT hm k1 m8 g2; grind +ring
  have g0 : 2000 * c ≤ 61 := by
    refine le_trans (le_aus (mul_nonneg (mul_nonneg (zahl_nonneg (K := K) 2000) hc) (sub_nonneg.2 m1)) ?_) g1
    show 2000 * (c * m) - 2000 * c = 2000 * c * (m - 1)
    clear hT hm k1 m8 g1 g2; grind +ring
  have h1 := S.Raumschritt e hK ht hT hm hc g0 j hj _ _ h
  have h2 := S.Raumschritt e hK ht hT hm c0 g1 j hj _ _ (S.Klein_reihum h1)
  have h3 := S.Raumschritt e hK ht hT hm c00 g2 j hj _ _ (S.Klein_reihum h2)
  refine ⟨h3, c000, ?_, m1⟩
  -- 2cm³ ≤ 0,0611 < 1
  rcases le_or_lt 1 (2 * (c * m * m * m)) with h4 | h4
  · exfalso
    have k3 := mul_le c00 (le_refl (c * m * m)) (mul_nonneg (zahl_nonneg (K := K) 800) m0) m8
    have k4 := mul_le_left (zahl_nonneg (K := K) 801) g2
    have k5 := mul_le_left (zahl_nonneg (K := K) 800000) h4
    have k6 : (alsK 800000 : K) ≤ alsK 48861 := by
      refine le_trans (le_trans (le_aus (le_refl 0) ?_) k5) (le_trans ?_ (le_trans k4 (le_aus (le_refl 0) ?_)))
      · show (800000 : K) * 1 - 800000 = 0
        clear hT hm k1 m8 g0 g1 g2 k3 k4 k5 h4; grind +ring
      · refine le_trans (le_trans (le_aus (le_refl 0) ?_) (mul_le_left (zahl_nonneg (K := K) 2000) k3))
          (le_aus (le_refl 0) ?_)
        · show 2000 * (c * m * m * (800 * m)) - 800000 * (2 * (c * m * m * m)) = 0
          clear hT hm k1 m8 g0 g1 g2 k3 k4 k5 h4; grind +ring
        · show 801 * (2000 * (c * m * m)) - 2000 * (c * m * m * 801) = 0
          clear hT hm k1 m8 g0 g1 g2 k3 k4 k5 h4; grind +ring
      · show (48861 : K) - 801 * 61 = 0
        clear hT hm k1 m8 g0 g1 g2 k3 k4 k5 h4; grind +ring
    have k7 := Geordnet.plus _ _ (alsK 48861) (alsK_pos (K := K) e (show 0 < 751139 by decide))
    rw [CommRing.zero_add, show (alsK 751139 : K) + alsK 48861 = alsK 800000 from (CommRing.ofNat_add 751139 48861).symm] at k7
    exact not_lt_of_le k6 k7
  · exact h4

/-- Satz 1 für eine Zahl g zwischen 0 und 1, die für e^(−ΔE) steht: Ist q(x(L)) ≤ 0,03042·g^L, so wiegt je
    Zeitschritt in jedem würfelförmigen Raum mit einer Seite M ≥ 2L jeder andere Zustand höchstens g. -/
theorem Satz1_g (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (L : Nat) (hL : 1000 ≤ L) (q g : K) (hq : 0 ≤ q)
    (hx : S.Klein q L (2 * L) (2 * L) (2 * L)) (g0 : 0 ≤ g) (g1 : g ≤ 1) (hg : 100000 * q ≤ 3042 * g ^ L)
    (M : Nat) (hM : 2 * L ≤ M) (w : K) (hwR : ∀ t, 0 < t → w ^ t ≤ S.R t M M M) : w ≤ g := by
  have zehn := alsK_pos (K := K) e (show 0 < 100000 by decide)
  obtain ⟨i, hi⟩ := hK (100000 : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
    rwa [show (alsK 100000 : K) = 0 from h0] at zehn))
  have hi0 : 0 ≤ i := kehrwert_nonneg zehn hi
  -- die Schwelle q₁ = 0,03042
  obtain ⟨q₁, hq₁⟩ : ∃ q₁ : K, 100000 * q₁ = 3042 := ⟨3042 * i, by
    have : (100000 : K) * (3042 * i) = 3042 * (100000 * i) := by clear hi hg; grind +ring
    rw [this, hi, CommRing.mul_one]⟩
  have q10 : 0 ≤ q₁ := le_of_mul_le zehn (by
    show 100000 * 0 ≤ 100000 * q₁
    rw [hq₁, CommRing.mul_zero]; exact zahl_nonneg 3042)
  have pot1 : ∀ n : Nat, g ^ n ≤ 1 := by
    intro n
    have := pow_le g0 g1 n
    rwa [FfgftPilot.Dok421Winkel.eins_pot] at this
  -- c = q₁·gᵗ ≤ 0,03042
  have c0 : ∀ t : Nat, 0 ≤ q₁ * g ^ t := fun t => mul_nonneg q10 (pow_nonneg g0 t)
  have c1 : ∀ t : Nat, 100000 * (q₁ * g ^ t) ≤ 3042 := by
    intro t
    have h1 := mul_le_left (zahl_nonneg (K := K) 3042) (pot1 t)
    rw [CommRing.mul_one] at h1
    rwa [← CommRing.mul_assoc, hq₁]
  -- m = 1 + 1,163/t
  have hmT : ∀ t : Nat, 1000 ≤ t → ∃ T m : K, alsK t * T = 1 ∧ 1000 * m = 1000 + 1163 * T := by
    intro t ht
    obtain ⟨T, hT⟩ := hK (alsK t : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
      have := alsK_pos (K := K) e (show 0 < t by omega); rwa [h0] at this))
    refine ⟨T, (1000 + 1163 * T) * (100 * i), hT, ?_⟩
    have : (1000 : K) * ((1000 + 1163 * T) * (100 * i)) = (1000 + 1163 * T) * (100000 * i) := by
      clear hi hg hT hq₁; grind +ring
    rw [this, hi, CommRing.mul_one]
  -- in jedem Kasten (t; 2t, 2t, 2t) mit t ≥ L ist q(x) ≤ q₁·gᵗ
  have umlauf : ∀ d : Nat, S.Klein (q₁ * g ^ (L + d)) (L + d) (2 * (L + d)) (2 * (L + d)) (2 * (L + d)) := by
    intro d
    induction d with
    | zero =>
      refine S.Klein_groesser e hq ?_ ?_ _ _ _ _ (by omega) hx
      · apply le_of_mul_le zehn
        show 100000 * q ≤ 100000 * (q₁ * g ^ L)
        rwa [← CommRing.mul_assoc, hq₁]
      · apply le_of_mul_le zehn
        refine le_trans (c1 L) ?_
        show (3042 : K) ≤ 100000 * 1
        rw [CommRing.mul_one]; exact zahl_le (K := K) (show 3042 ≤ 100000 by decide)
    | succ d ih =>
      generalize ht : L + d = t at ih
      have ht1 : 1000 ≤ t := by omega
      obtain ⟨T, m, hT, hm⟩ := hmT t ht1
      obtain ⟨h1, h2, h3, m1⟩ := S.Raum_ganz e hK ht1 hT hm (c0 t) (c1 t) 2 (by omega) ih
      have m0 := le_trans one_nonneg m1
      have mpos : 0 < m := lt_of_lt_of_le (one_pos e) m1
      have m3pos : 0 < m * m * m := Geordnet.mal _ _ (Geordnet.mal _ _ mpos mpos) mpos
      have m3 : 1 ≤ m * m * m := by
        have h4 := mul_le one_nonneg m1 one_nonneg m1
        have h5 := mul_le (mul_nonneg one_nonneg one_nonneg) h4 one_nonneg m1
        rwa [CommRing.mul_one, CommRing.mul_one] at h5
      obtain ⟨k, hk⟩ := hK (m * m * m) (fun h0 => Geordnet.nicht_selbst (0 : K) (by rwa [h0] at m3pos))
      have k0 := kehrwert_nonneg m3pos hk
      -- κ = g/m³
      have hκ1 : g * k ≤ 1 := by
        apply le_of_mul_le m3pos
        have : m * m * m * (g * k) = g * (m * m * m * k) := by clear hi hg hT hq₁ hm hk; grind +ring
        rw [this, hk, CommRing.mul_one, CommRing.mul_one]
        exact le_trans g1 m3
      -- c·m³ ≤ κᵗ, das ist 0,03042·m^(3(t+1)) ≤ 1
      have hκ2 : q₁ * g ^ t * m * m * m ≤ (g * k) ^ t := by
        have h6 := Zahl_m e hK ht1 hT hm
        apply le_of_mul_le (pow_pos e m3pos t)
        rw [← mal_pot, show m * m * m * (g * k) = g by
          have : m * m * m * (g * k) = g * (m * m * m * k) := by clear hi hg hT hq₁ hm hk h6; grind +ring
          rw [this, hk, CommRing.mul_one]]
        have h7 : (m * m * m) ^ t * (m * m * m) = m ^ (3 * (t + 1)) := by
          rw [mal_pot, mal_pot, ← CommRing.pow_add, ← CommRing.pow_add]
          have : ∀ n : Nat, m ^ n * (m * m * m) = m ^ (n + 3) := by
            intro n
            rw [CommRing.pow_add]
            have : m ^ 3 = m * m * m := by
              rw [CommRing.pow_succ, CommRing.pow_succ, CommRing.pow_succ, CommRing.pow_zero, CommRing.one_mul]
            rw [this]
          rw [this]; congr 1; omega
        apply le_of_mul_le zehn
        have h8 := mul_le_left (pow_nonneg g0 t) h6
        refine le_trans (le_trans (le_aus (le_refl 0) ?_) h8) (le_aus (le_refl 0) ?_)
        · show g ^ t * (3042 * m ^ (3 * (t + 1))) - 100000 * ((m * m * m) ^ t * (q₁ * g ^ t * m * m * m)) = 0
          have : (100000 : K) * ((m * m * m) ^ t * (q₁ * g ^ t * m * m * m)) =
              g ^ t * (100000 * q₁ * ((m * m * m) ^ t * (m * m * m))) := by
            generalize (m * m * m) ^ t = u
            generalize g ^ t = v
            clear hi hg hT hq₁ hm hk h6 h7 h8; grind +ring
          rw [this, h7, hq₁]
          generalize m ^ (3 * (t + 1)) = u
          generalize g ^ t = v
          clear hi hg hT hq₁ hm hk h6 h7 h8 this; grind +ring
        · show 100000 * g ^ t - g ^ t * 100000 = 0
          generalize g ^ t = v
          clear hi hg hT hq₁ hm hk h6 h7 h8; grind +ring
      have h9 := S.Zeitschritt e hK (by omega) h2 h3 (mul_nonneg g0 k0) hκ1 hκ2 _ _ _ h1
      have h10 : g * k * (q₁ * g ^ t * m * m * m) = q₁ * g ^ (t + 1) := by
        rw [CommRing.pow_succ]
        have : g * k * (q₁ * g ^ t * m * m * m) = q₁ * (g ^ t * g) * (m * m * m * k) := by
          generalize g ^ t = v
          clear hi hg hT hq₁ hm hk; grind +ring
        rw [this, hk, CommRing.mul_one]
      rw [h10] at h9
      rw [show L + (d + 1) = t + 1 by omega]
      exact h9
  -- der Raum mit der Seite M = 2t oder 2t + 1
  obtain ⟨d, j, hj, hMd⟩ : ∃ d j : Nat, j ≤ 1 ∧ M = 2 * (L + d) + j :=
    ⟨M / 2 - L, M % 2, by omega, by omega⟩
  have h1 := umlauf d
  generalize ht : L + d = t at h1 hMd
  have ht1 : 1000 ≤ t := by omega
  obtain ⟨T, m, hT, hm⟩ := hmT t ht1
  obtain ⟨h2, h3, h4, m1⟩ := S.Raum_ganz e hK ht1 hT hm (c0 t) (c1 t) j (by omega) h1
  rw [← hMd] at h2
  have h5 := le_trans (hwR t (by omega)) (S.R_klein e _ h3 h4 t _ _ _ (by omega) h2)
  -- 0,03042·m³ ≤ 1
  apply le_of_pow_le g0 t (by omega)
  refine le_trans h5 ?_
  have h6 := Zahl_m e hK ht1 hT hm
  have m0 := le_trans one_nonneg m1
  have h7 : m * m * m ≤ m ^ (3 * (t + 1)) := by
    have : ∀ n : Nat, m * m * m ≤ m ^ (n + 3) := by
      intro n
      induction n with
      | zero =>
        rw [CommRing.pow_succ, CommRing.pow_succ, CommRing.pow_succ, CommRing.pow_zero, CommRing.one_mul]
        exact le_refl _
      | succ n ih =>
        rw [show n + 1 + 3 = (n + 3) + 1 by omega, CommRing.pow_succ]
        have := mul_le_left (pow_nonneg m0 (n + 3)) m1
        rw [CommRing.mul_one] at this
        exact le_trans ih this
    have := this (3 * t)
    rwa [show 3 * t + 3 = 3 * (t + 1) by omega] at this
  apply le_of_mul_le zehn
  have h8 := mul_le_left (pow_nonneg g0 t) (le_trans (mul_le_left (zahl_nonneg (K := K) 3042) h7) h6)
  refine le_trans (le_trans (le_aus (le_refl 0) ?_) h8) (le_aus (le_refl 0) ?_)
  · show g ^ t * (3042 * (m * m * m)) - 100000 * (q₁ * g ^ t * m * m * m) = 0
    have : (100000 : K) * (q₁ * g ^ t * m * m * m) = g ^ t * (100000 * q₁ * (m * m * m)) := by
      generalize g ^ t = v
      clear hi hg hT hq₁ hm h6 h7 h8; grind +ring
    rw [this, hq₁]
    generalize g ^ t = v
    clear hi hg hT hq₁ hm h6 h7 h8 this; grind +ring
  · show 100000 * g ^ t - g ^ t * 100000 = 0
    generalize g ^ t = v
    clear hi hg hT hq₁ hm h6 h7 h8; grind +ring

/-- Satz 1, mit der Zahl q aus Gleichung (428q). Auf die Zeitseite L kommen mindestens 1000 Gitterabstände. In dem einen Kasten mit den
    Raumseiten 2L sei x(L) ≤ 2 ln(1 + q) − ln(1 + q²) mit q < 0,03042, also q(x(L)) ≤ q. Dann gilt für jeden
    würfelförmigen Raum mit einer Seite M ≥ 2L und für jeden Zustand darin außer dem Vakuum: Ist w sein
    Gewicht je Zeitschritt, so ist w^L ≤ q/0,03042. -/
theorem Satz1_q (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (L : Nat) (hL : 1000 ≤ L) (q : K) (hq : 0 ≤ q)
    (hs : 100000 * q < 3042)
    (hx : S.Z L (2 * L) (2 * L) (2 * L) * S.Z L (2 * L) (2 * L) (2 * L) * (1 + q * q) ≤
      (1 + q) * (1 + q) * S.Z (2 * L) (2 * L) (2 * L) (2 * L))
    (M : Nat) (hM : 2 * L ≤ M) (w : K) (hw : 0 ≤ w) (hwR : ∀ t, 0 < t → w ^ t ≤ S.R t M M M) :
    3042 * w ^ L ≤ 100000 * q := by
  rcases le_or_lt (3042 * w ^ L) (100000 * q) with h | h
  · exact h
  · exfalso
    -- zuerst w ≤ 1, mit g = 1
    have w1 : w ≤ 1 := S.Satz1_g hK e L hL q 1 hq hx one_nonneg (le_refl 1) (by
      rw [FfgftPilot.Dok421Winkel.eins_pot, CommRing.mul_one]; exact le_of_lt hs) M hM w hwR
    have p0 := pow_nonneg hw L
    have ppos : 0 < w ^ L := by
      rcases (Geordnet.kleiner_gleich 0 (w ^ L)).1 p0 with h1 | h1
      · exact h1
      · rw [← h1, CommRing.mul_zero] at h
        exact absurd h (not_lt_of_le (mul_nonneg (zahl_nonneg (K := K) 100000) hq))
    -- g = w(1 − σ/L) mit 1 − σ = q/(0,03042·w^L), also g < w
    have hP := Geordnet.mal _ _ (alsK_pos (K := K) e (show 0 < 3042 by decide)) ppos
    obtain ⟨j, hj⟩ := hK (alsK 3042 * w ^ L) (fun h0 => Geordnet.nicht_selbst (0 : K) (by rwa [h0] at hP))
    have j0 := kehrwert_nonneg hP hj
    obtain ⟨T, hT⟩ := hK (alsK L : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
      have := alsK_pos (K := K) e (show 0 < L by omega); rwa [h0] at this))
    obtain ⟨T0, hTk⟩ := kehr e (by omega) hT
    have Tpos : 0 < T := by
      rcases (Geordnet.kleiner_gleich 0 T).1 T0 with h1 | h1
      · exact h1
      · rw [← h1, CommRing.mul_zero] at hT; exact absurd hT.symm e
    have T1 : T ≤ 1 := by
      have := hTk 1 (by omega)
      rwa [show (alsK 1 : K) * T = T from CommRing.one_mul T] at this
    have s1 : 0 ≤ 100000 * q * j := mul_nonneg (mul_nonneg (zahl_nonneg (K := K) 100000) hq) j0
    have jpos : 0 < j := by
      rcases (Geordnet.kleiner_gleich 0 j).1 j0 with h1 | h1
      · exact h1
      · rw [← h1, CommRing.mul_zero] at hj; exact absurd hj.symm e
    have spos : 0 < 1 - 100000 * q * j := by
      have h1 := Geordnet.mal _ _ (sub_pos.2 h) jpos
      have : (3042 * w ^ L - 100000 * q) * j = alsK 3042 * w ^ L * j - 100000 * q * j := by
        show (3042 * w ^ L - 100000 * q) * j = 3042 * w ^ L * j - 100000 * q * j
        generalize w ^ L = P
        clear hj hT h h1; grind +ring
      rw [this, hj] at h1
      exact h1
    have sT : 0 ≤ 1 + -((1 - 100000 * q * j) * T) := by
      have h1 := mul_le (le_of_lt spos) (le_aus s1 (by clear hj hT h; grind +ring) : 1 - 100000 * q * j ≤ 1) T0 T1
      rw [CommRing.mul_one] at h1
      exact le_trans (sub_nonneg.2 h1) (le_aus (le_refl 0) (by clear hj hT h; grind +ring))
    have wpos : 0 < w := by
      rcases (Geordnet.kleiner_gleich 0 w).1 hw with h1 | h1
      · exact h1
      · exfalso
        obtain ⟨n, rfl⟩ : ∃ n, L = n + 1 := ⟨L - 1, by omega⟩
        rw [← h1, CommRing.pow_succ, CommRing.mul_zero] at ppos
        exact Geordnet.nicht_selbst (0 : K) ppos
    have gw : w * (1 + -((1 - 100000 * q * j) * T)) < w := by
      apply sub_pos.1
      have h1 := Geordnet.mal _ _ wpos (Geordnet.mal _ _ spos Tpos)
      have : w - w * (1 + -((1 - 100000 * q * j) * T)) = w * ((1 - 100000 * q * j) * T) := by
        clear hj hT h h1; grind +ring
      rwa [this]
    have hg : 100000 * q ≤ 3042 * (w * (1 + -((1 - 100000 * q * j) * T))) ^ L := by
      rw [mal_pot]
      have h1 := Potenz_linear sT L
      have e1 : 1 + alsK L * -((1 - 100000 * q * j) * T) = 100000 * q * j := by
        have : 1 + alsK L * -((1 - 100000 * q * j) * T) = 1 - (1 - 100000 * q * j) * (alsK L * T) := by
          generalize (alsK L : K) = n
          clear hj hT h h1; grind +ring
        rw [this, hT]; clear hj hT h h1 this; grind +ring
      rw [e1] at h1
      have h2 := mul_le_left (le_of_lt hP) h1
      refine le_trans (le_trans (le_aus (le_refl 0) ?_) h2) (le_aus (le_refl 0) ?_)
      · have : alsK 3042 * w ^ L * (100000 * q * j) = 100000 * q * (alsK 3042 * w ^ L * j) := by
          show 3042 * w ^ L * (100000 * q * j) = 100000 * q * (3042 * w ^ L * j)
          generalize w ^ L = P
          clear hj hT h h1 h2 e1; grind +ring
        rw [this, hj]; clear hj hT h h1 h2 e1 this; grind +ring
      · show 3042 * (w ^ L * (1 + -((1 - 100000 * q * j) * T)) ^ L) - 3042 * w ^ L * (1 + -((1 - 100000 * q * j) * T)) ^ L = 0
        generalize w ^ L = P
        generalize (1 + -((1 - 100000 * q * j) * T)) ^ L = Q
        clear hj hT h h1 h2 e1; grind +ring
    have g1 := le_trans (le_of_lt gw) w1
    exact not_lt_of_le (S.Satz1_g hK e L hL q _ hq hx (mul_nonneg hw sT) g1 hg M hM w hwR) gw

/-- **Satz 1.** Auf die Zeitseite L kommen mindestens 1000 Gitterabstände. X steht für e^x(L), also
    Z(L; 2L)² = X·Z(2L; 2L), und X < 1,06078 heißt x(L) < 0,059 (e^0,059 = 1,060775…). q ist die Zahl aus
    Gleichung (428q), X·(1 + q²) = (1 + q)² mit 0 ≤ q ≤ 1. Dann gilt für jeden würfelförmigen Raum mit einer
    Seite M ≥ 2L und für jeden Zustand darin außer dem Vakuum: Ist w sein Gewicht je Zeitschritt, so ist
    w^L ≤ q/0,0304. Mit w^L = e^(−ΔE·L/ħc) ist das Gleichung (428luecke), ΔE ≥ (ħc/L)·ln(0,0304/q). Die
    Größe M kommt nicht mehr vor. K ist ein beliebiger geordneter Körper, zum Beispiel ℝ. -/
theorem Satz1 (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (L : Nat) (hL : 1000 ≤ L) (X q : K)
    (hx : S.Z L (2 * L) (2 * L) (2 * L) * S.Z L (2 * L) (2 * L) (2 * L) =
      X * S.Z (2 * L) (2 * L) (2 * L) (2 * L)) (hs : 100000 * X < 106078)
    (hq : 0 ≤ q) (hq1 : q ≤ 1) (hXq : X * (1 + q * q) = (1 + q) * (1 + q))
    (M : Nat) (hM : 2 * L ≤ M) (w : K) (hw : 0 ≤ w) (hwR : ∀ t, 0 < t → w ^ t ≤ S.R t M M M) :
    304 * w ^ L ≤ 10000 * q := by
  -- q < 0,03042
  have q3 : 100000 * q < 3042 := by
    rcases le_or_lt 3042 (100000 * q) with h | h
    · exfalso
      have a0 := sub_nonneg.2 h
      have p0 : 0 < 1 + q * q := lt_of_lt_of_le (one_pos e) (le_aus (quadrat q) (by clear hx hXq h; grind +ring))
      -- 100000(1 + q)² < 106078(1 + q²)
      have h1 := Geordnet.mal _ _ (sub_pos.2 hs) p0
      have h2 : (106078 - 100000 * X) * (1 + q * q) = 106078 * (1 + q * q) - 100000 * (X * (1 + q * q)) := by
        clear hx hXq h h1; grind +ring
      rw [h2, hXq] at h1
      -- das ist für q ≥ 0,03042 falsch
      have h3 := add_nonneg (mul_nonneg a0 (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 607800000)
        (sub_nonneg.2 hq1)) (zahl_nonneg (K := K) 19373710724))) (zahl_nonneg (K := K) 3755622408)
      have h4 := Geordnet.mal _ _ (alsK_pos (K := K) e (show 0 < 10000000000 by decide)) h1
      refine not_lt_of_le (le_aus h3 ?_) h4
      show 0 - 10000000000 * (106078 * (1 + q * q) - 100000 * ((1 + q) * (1 + q))) =
        (100000 * q - 3042) * (607800000 * (1 - q) + 19373710724) + 3755622408
      clear hx hXq h h1 h2 h3 h4; grind +ring
    · exact h
  have h := S.Satz1_q hK e L hL q hq q3 (by
    rw [← hXq]
    refine le_aus (le_refl 0) ?_
    have : X * (1 + q * q) * S.Z (2 * L) (2 * L) (2 * L) (2 * L) =
        X * S.Z (2 * L) (2 * L) (2 * L) (2 * L) * (1 + q * q) := by
      generalize S.Z (2 * L) (2 * L) (2 * L) (2 * L) = z2
      clear hx hXq q3; grind +ring
    rw [this, hx, CommRing.sub_self]) M hM w hw hwR
  -- 0,0304 statt 0,03042
  apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 10 by decide))
  refine le_trans ?_ (le_trans h (le_aus (le_refl 0) ?_))
  · refine le_aus (mul_nonneg (zahl_nonneg (K := K) 2) (pow_nonneg hw L)) ?_
    show 3042 * w ^ L - 10 * (304 * w ^ L) = 2 * w ^ L
    generalize w ^ L = P
    clear hx hXq q3 h; grind +ring
  · show 10 * (10000 * q) - 100000 * q = 0
    clear hx hXq q3 h; grind +ring

/-- Satz 1 in Gewichten: Wiegen in dem einen Kasten alle übrigen Zustände zusammen höchstens 2,9 % des
    Vakuums, so ist in jedem Würfel mit einer Seite M ≥ 2L für jeden anderen Zustand w^L ≤ 0,0295/0,03042 < 1.
    Es bleibt also eine Lücke. -/
theorem Satz1_in_Gewichten (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (L : Nat) (hL : 1000 ≤ L)
    (hR : 1000 * S.R L (2 * L) (2 * L) (2 * L) ≤ 29)
    (M : Nat) (hM : 2 * L ≤ M) (w : K) (hw : 0 ≤ w) (hwR : ∀ t, 0 < t → w ^ t ≤ S.R t M M M) :
    3042 * w ^ L ≤ 2950 := by
  have zt := alsK_pos (K := K) e (show 0 < 10000 by decide)
  obtain ⟨i, hi⟩ := hK (10000 : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
    rwa [show (alsK 10000 : K) = 0 from h0] at zt))
  have hi0 : 0 ≤ i := kehrwert_nonneg zt hi
  -- q = 0,0295
  obtain ⟨q, hq⟩ : ∃ q : K, 10000 * q = 295 := ⟨295 * i, by
    have : (10000 : K) * (295 * i) = 295 * (10000 * i) := by clear hi hR; grind +ring
    rw [this, hi, CommRing.mul_one]⟩
  have q0 : 0 ≤ q := le_of_mul_le zt (by
    show 10000 * 0 ≤ 10000 * q
    rw [hq, CommRing.mul_zero]; exact zahl_nonneg 295)
  have e10 : 100000 * q = 2950 := by
    have : (100000 : K) * q = 10 * (10000 * q) := by clear hi hR hq; grind +ring
    rw [this, hq]; clear hi hR hq this; grind +ring
  have hk : S.Klein q L (2 * L) (2 * L) (2 * L) := by
    rw [S.Klein_iff e q L _ _ _ (by omega)]
    have r0 := S.R_nonneg L (2 * L) (2 * L) (2 * L) (by omega)
    have r1 := S.R_nonneg (2 * L) (2 * L) (2 * L) (2 * L) (by omega)
    generalize S.R L (2 * L) (2 * L) (2 * L) = a at *
    generalize S.R (2 * L) (2 * L) (2 * L) (2 * L) = b at *
    -- (1 + a)²(1 + q²) ≤ (1 + q)²
    refine le_trans ?_ (le_trans (le_aus (le_refl 0) (by
      show (1 + q) * (1 + q) * 1 - (1 + q) * (1 + q) = 0
      clear hi hR hq e10; grind +ring) : (1 + q) * (1 + q) ≤ _) (mul_le_left (quadrat (1 + q)) (le_aus r1 (by
      clear hi hR hq e10; grind +ring))))
    have a1 : 0 ≤ 1000 * (1 + a) := mul_nonneg (zahl_nonneg (K := K) 1000) (add_nonneg one_nonneg r0)
    have a2 : 1000 * (1 + a) ≤ 1029 := by
      refine le_aus (sub_nonneg.2 hR) ?_
      clear hi hR hq e10 a1; grind +ring
    have a3 := mul_le_right (add_nonneg one_nonneg (quadrat (10000 * q))) (mul_le a1 a2 a1 a2)
    -- mit 10¹⁴ malgenommen
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 100000000000000 by decide))
    have b1 : (alsK 100000000000000 : K) * ((1 + a) * (1 + a) * (1 + q * q)) =
        1000 * (1 + a) * (1000 * (1 + a)) * (100000000 + 10000 * q * (10000 * q)) := by
      show (100000000000000 : K) * _ = _
      clear hi hR hq e10 a1 a2 a3; grind +ring
    have b2 : (alsK 100000000000000 : K) * ((1 + q) * (1 + q)) =
        1000000 * ((10000 + 10000 * q) * (10000 + 10000 * q)) := by
      show (100000000000000 : K) * _ = _
      clear hi hR hq e10 a1 a2 a3 b1; grind +ring
    rw [b1, b2, hq]
    refine le_trans (mul_le_right (add_nonneg (zahl_nonneg (K := K) 100000000)
      (mul_nonneg (zahl_nonneg (K := K) 295) (zahl_nonneg (K := K) 295))) (mul_le a1 a2 a1 a2)) ?_
    refine le_aus (zahl_nonneg (K := K) 10779361975) ?_
    show (1000000 : K) * ((10000 + 295) * (10000 + 295)) - 1029 * 1029 * (100000000 + 295 * 295) = 10779361975
    clear hi hR hq e10 a1 a2 a3 b1 b2; grind +ring
  have hs : 100000 * q < 3042 := by
    rw [e10]
    have := Geordnet.plus _ _ (alsK 2950 : K) (alsK_pos (K := K) e (show 0 < 92 by decide))
    rwa [CommRing.zero_add, show (alsK 92 : K) + alsK 2950 = alsK 3042 from (CommRing.ofNat_add 92 2950).symm] at this
  have h := S.Satz1_q hK e L hL q q0 hs hk M hM w hw hwR
  rwa [e10] at h

end FeineZustandssumme
end

/-! ## Beispiele zu Satz 1 und die oberste Grenze aus Anhang B -/

section
open FfgftPilot.Ordnung FfgftPilot.Dok425
variable {K : Type} [CommRing K] [Geordnet K]

/-- Die Voraussetzungen von Satz 1 sind erfüllbar: Im Beispiel mit einem einzigen weiteren Zustand,
    Z = 1 + w^(abcd), ist q = w^(8L⁴) die Zahl aus Gleichung (428q). Für w ≤ 1/100 liegt x(L) unter 0,059, und
    für w > 0 wiegt der Zustand wirklich etwas. -/
theorem Satz1_erfuellbar (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (w : K) (w0 : 0 ≤ w) (w1 : 100 * w ≤ 1)
    (L : Nat) (hL : 0 < L) : ∃ (S : FeineZustandssumme K) (X q : K),
      S.Z L (2 * L) (2 * L) (2 * L) * S.Z L (2 * L) (2 * L) (2 * L) =
        X * S.Z (2 * L) (2 * L) (2 * L) (2 * L) ∧ 100000 * X < 106078 ∧ 0 ≤ q ∧ q ≤ 1 ∧
      X * (1 + q * q) = (1 + q) * (1 + q) ∧ S.R L (2 * L) (2 * L) (2 * L) = q ∧
      q = w ^ (L * (2 * L) * (2 * L) * (2 * L)) := by
  have w1' : w ≤ 1 := by
    refine le_trans (le_aus (mul_nonneg (zahl_nonneg (K := K) 99) w0) ?_) w1
    show 100 * w - w = 99 * w
    clear w1; grind +ring
  have hN : 0 < L * (2 * L) * (2 * L) * (2 * L) :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hL (by omega)) (by omega)) (by omega)
  have eN : 2 * L * (2 * L) * (2 * L) * (2 * L) = L * (2 * L) * (2 * L) * (2 * L) + L * (2 * L) * (2 * L) * (2 * L) := by
    simp only [Nat.two_mul, Nat.add_mul]
  generalize hNN : L * (2 * L) * (2 * L) * (2 * L) = N at *
  -- q = wᴺ ≤ w ≤ 1/100
  have q0 := pow_nonneg w0 N
  have qw : 100 * w ^ N ≤ 1 := by
    obtain ⟨m, rfl⟩ : ∃ m, N = m + 1 := ⟨N - 1, by omega⟩
    have h1 := pow_faellt w0 w1' (show 1 ≤ m + 1 by omega)
    rw [CommRing.pow_succ w 0, CommRing.pow_zero, CommRing.one_mul] at h1
    exact le_trans (mul_le_left (zahl_nonneg (K := K) 100) h1) w1
  have q1 : w ^ N ≤ 1 := pow_le_eins w0 w1' N
  obtain ⟨S, hS⟩ : ∃ S : FeineZustandssumme K, S = FeinesBeispiel e w w0 w1' := ⟨_, rfl⟩
  have hZ : ∀ a b c d, S.Z a b c d = 1 + w ^ (a * b * c * d) := by intro a b c d; rw [hS]; rfl
  have hR : ∀ a b c d, S.R a b c d = w ^ (a * b * c * d) := by intro a b c d; rw [hS]; rfl
  have p0 : 0 < 1 + w ^ N * w ^ N := lt_of_lt_of_le (one_pos e) (le_aus (quadrat (w ^ N)) (by
    generalize w ^ N = q; clear w1 qw; grind +ring))
  obtain ⟨i, hi⟩ := hK (1 + w ^ N * w ^ N) (fun h => Geordnet.nicht_selbst (0 : K) (by rwa [h] at p0))
  have hX : (1 + w ^ N) * (1 + w ^ N) * i * (1 + w ^ N * w ^ N) = (1 + w ^ N) * (1 + w ^ N) := by
    have : (1 + w ^ N) * (1 + w ^ N) * i * (1 + w ^ N * w ^ N) =
        (1 + w ^ N) * (1 + w ^ N) * ((1 + w ^ N * w ^ N) * i) := by
      generalize w ^ N = q; clear w1 qw hi; grind +ring
    rw [this, hi, CommRing.mul_one]
  refine ⟨S, (1 + w ^ N) * (1 + w ^ N) * i, w ^ N, ?_, ?_, q0, q1, hX, ?_, rfl⟩
  · rw [hZ, hZ, hNN, eN, CommRing.pow_add]
    exact hX.symm
  · -- 100000(1 + q)² < 106078(1 + q²) für q ≤ 1/100
    apply sub_pos.1
    rcases le_or_lt (106078 - 100000 * ((1 + w ^ N) * (1 + w ^ N) * i)) 0 with h | h
    · exfalso
      have h1 := mul_le_right (le_of_lt p0) h
      have e1 : (106078 - 100000 * ((1 + w ^ N) * (1 + w ^ N) * i)) * (1 + w ^ N * w ^ N) =
          106078 * (1 + w ^ N * w ^ N) - 100000 * ((1 + w ^ N) * (1 + w ^ N) * i * (1 + w ^ N * w ^ N)) := by
        generalize w ^ N = q; clear w1 qw hi h h1 hX; grind +ring
      rw [e1, hX, CommRing.zero_mul] at h1
      have h2 : (4078 : K) ≤ 0 := by
        refine le_trans (le_aus (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 2000) (sub_nonneg.2 qw))
          (mul_nonneg (zahl_nonneg (K := K) 6078) (quadrat (w ^ N)))) ?_) h1
        show 106078 * (1 + w ^ N * w ^ N) - 100000 * ((1 + w ^ N) * (1 + w ^ N)) - 4078 =
          2000 * (1 - 100 * w ^ N) + 6078 * (w ^ N * w ^ N)
        generalize w ^ N = q; clear w1 qw hi h h1 hX e1; grind +ring
      exact not_lt_of_le h2 (alsK_pos (K := K) e (show 0 < 4078 by decide))
    · exact h
  · rw [hR, hNN]

/-- Anhang B, zwei gleich schwere Vakua: Hat im Kasten ein weiterer Zustand das Gewicht 1 wie das Vakuum, so
    ist Z(L)² ≥ 2·Z(2L), also x(L) ≥ ln 2 = 0,69. Bleibt außer den beiden nichts, so gilt das
    Gleichheitszeichen. -/
theorem Zwei_Vakua (S : FeineZustandssumme K) (t s₁ s₂ s₃ : Nat) (ht : 0 < t) :
    (1 ≤ S.R t s₁ s₂ s₃ → 2 * S.Z (2 * t) s₁ s₂ s₃ ≤ S.Z t s₁ s₂ s₃ * S.Z t s₁ s₂ s₃) ∧
    (S.R t s₁ s₂ s₃ = 1 → S.R (2 * t) s₁ s₂ s₃ = 1 →
      S.Z t s₁ s₂ s₃ * S.Z t s₁ s₂ s₃ = 2 * S.Z (2 * t) s₁ s₂ s₃) := by
  rw [S.summe t _ _ _ ht, S.summe (2 * t) _ _ _ (by omega), Nat.two_mul t, CommRing.pow_add,
    ← Nat.two_mul t]
  have hv := pow_nonneg (le_of_lt (S.vak_pos s₁ s₂ s₃)) t
  have h1 := S.R_faellt t (2 * t) s₁ s₂ s₃ ht (by omega)
  have h0 := S.R_nonneg t s₁ s₂ s₃ ht
  generalize S.vak s₁ s₂ s₃ ^ t = v at *
  generalize S.R t s₁ s₂ s₃ = a at *
  generalize S.R (2 * t) s₁ s₂ s₃ = b at *
  constructor
  · intro h2
    refine le_aus (mul_nonneg (quadrat v) (add_nonneg (mul_nonneg (add_nonneg one_nonneg h0) (sub_nonneg.2 h2))
      (mul_nonneg (zahl_nonneg (K := K) 2) (sub_nonneg.2 h1)))) ?_
    show v * (1 + a) * (v * (1 + a)) - 2 * (v * v * (1 + b)) = v * v * ((1 + a) * (a - 1) + 2 * (a - b))
    clear h0 h1 h2 hv; grind +ring
  · intro h2 h3
    rw [h2, h3]; clear h0 h1 h2 h3 hv; grind +ring

end

/-! ## Satz 5: x misst eine Entropie -/

section
variable {α : Type} [CommRing α]

/-- Satz 5, die Gleichung x(L) = −ln Spur ρ², ohne Logarithmus und in jedem kommutativen Ring: T ist der
    Zeitschritt, ρ = T^L/Spur T^L, s der Kehrwert von Z(L) = Spur T^L. Ist Z(L)² = X·Z(2L), also X = e^x(L), so
    ist X·Spur ρ² = 1 und Spur ρ = 1. -/
theorem Satz5_Gleichung (n L : Nat) (T : Mat α) (s X : α) (hs : Zu n (List.replicate L T) * s = 1)
    (hX : Zu n (List.replicate L T) * Zu n (List.replicate L T) = X * Zu n (List.replicate (2 * L) T)) :
    X * spur n (mal n (skal s (kette n (List.replicate L T))) (skal s (kette n (List.replicate L T)))) = 1 ∧
      spur n (skal s (kette n (List.replicate L T))) = 1 := by
  have h1 : Zu n (List.replicate (2 * L) T) =
      spur n (mal n (kette n (List.replicate L T)) (kette n (List.replicate L T))) := by
    rw [Nat.two_mul, ← List.replicate_append_replicate]
    exact spur_gleich (kette_anhaengen n _ _)
  rw [h1] at hX
  unfold Zu at hs hX
  generalize kette n (List.replicate L T) = A at *
  have h2 : spur n (skal s A) = s * spur n A := summe_mal n s _
  have h3 : spur n (mal n (skal s A) (skal s A)) = s * s * spur n (mal n A A) := by
    rw [show s * s * spur n (mal n A A) = summe n (fun i => s * s * mal n A A i i) from (summe_mal n _ _).symm]
    refine summe_gleich n _ _ (fun i _ => ?_)
    show summe n (fun t => s * A i t * (s * A t i)) = s * s * summe n (fun t => A i t * A t i)
    rw [← summe_mal]
    exact summe_gleich n _ _ (fun t _ => by grind +ring)
  constructor
  · rw [h3]
    have : X * (s * s * spur n (mal n A A)) = X * spur n (mal n A A) * (s * s) := by
      generalize spur n (mal n A A) = y; clear hs hX h1 h2 h3; grind +ring
    rw [this, ← hX]
    have : spur n A * spur n A * (s * s) = spur n A * s * (spur n A * s) := by
      generalize spur n A = y; clear hs hX h1 h2 h3 this; grind +ring
    rw [this, hs, CommRing.mul_one]
  · rw [h2, CommRing.mul_comm, hs]

end

section
open FfgftPilot.Ordnung
variable {K : Type} [CommRing K] [Geordnet K]

/-- Eine Summe nicht negativer Glieder ist nicht negativ. -/
theorem summe_nonneg (n : Nat) (f : Nat → K) (h : ∀ i, i < n → 0 ≤ f i) : 0 ≤ summe n f := by
  induction n with
  | zero => exact le_refl 0
  | succ n ih => exact add_nonneg (ih (fun i hi => h i (by omega))) (h n (by omega))

/-- Glied für Glied kleinere Summen sind kleiner. -/
theorem summe_le (n : Nat) (f g : Nat → K) (h : ∀ i, i < n → f i ≤ g i) : summe n f ≤ summe n g := by
  induction n with
  | zero => exact le_refl 0
  | succ n ih => exact add_le (ih (fun i hi => h i (by omega))) (h n (by omega))

/-- Ein Glied einer Summe nicht negativer Zahlen ist höchstens so groß wie die Summe. -/
theorem glied_le (n : Nat) (f : Nat → K) (h : ∀ i, i < n → 0 ≤ f i) (i : Nat) (hi : i < n) :
    f i ≤ summe n f := by
  induction n with
  | zero => omega
  | succ n ih =>
    have h1 := summe_nonneg n f (fun i hi => h i (by omega))
    by_cases hin : i = n
    · subst hin
      have := add_le h1 (le_refl (f i))
      rwa [CommRing.zero_add] at this
    · have := add_le (ih (fun i hi => h i (by omega)) (by omega)) (h n (by omega))
      rwa [CommRing.add_zero] at this

/-- Die Ungleichung von Cauchy und Schwarz: (Σ fg)² ≤ Σf²·Σg². -/
theorem Schwarz (n : Nat) (f g : Nat → K) :
    summe n (fun i => f i * g i) * summe n (fun i => f i * g i) ≤
      summe n (fun i => f i * f i) * summe n (fun i => g i * g i) := by
  have key : ∀ (m : Nat) (x y : K), 0 ≤ x * x * summe m (fun i => f i * f i) -
      2 * (x * y) * summe m (fun i => f i * g i) + y * y * summe m (fun i => g i * g i) := by
    intro m x y
    induction m with
    | zero =>
      refine le_trans (le_refl 0) (le_aus (le_refl 0) ?_)
      show x * x * 0 - 2 * (x * y) * 0 + y * y * 0 - 0 = 0
      grind +ring
    | succ m ih =>
      refine le_trans (add_nonneg ih (quadrat (x * f m - y * g m))) (le_aus (le_refl 0) ?_)
      simp only [summe]
      generalize summe m (fun i => f i * f i) = a
      generalize summe m (fun i => f i * g i) = b
      generalize summe m (fun i => g i * g i) = c
      generalize f m = u
      generalize g m = v
      clear ih
      grind +ring
  induction n with
  | zero => exact le_refl _
  | succ n ih =>
    refine le_aus (add_nonneg (sub_nonneg.2 ih) (key n (g n) (f n))) ?_
    simp only [summe]
    generalize summe n (fun i => f i * f i) = a
    generalize summe n (fun i => f i * g i) = b
    generalize summe n (fun i => g i * g i) = c
    generalize f n = u
    generalize g n = v
    clear ih key
    grind +ring

/-- ⟨φ, Aφ⟩ = Σ φᵢ Aᵢⱼ φⱼ. -/
def mittel (n : Nat) (A : Mat K) (φ : Nat → K) : K := summe n fun i => φ i * summe n fun j => A i j * φ j

/-- Satz 5, die zweite Ungleichung x ≤ 2 ln(Spur T^L/⟨φ, T^Lφ⟩), ohne Logarithmus: A steht für T^L, eine
    symmetrische Matrix beliebiger Größe mit Einträgen aus einem geordneten Körper, φ für einen beliebigen
    Zustand mit ⟨φ, φ⟩ = 1. Dann ist ⟨φ, Aφ⟩² ≤ ⟨Aφ, Aφ⟩ ≤ Spur A², und mit Z(L)² = X·Z(2L), Z(L) = Spur A,
    Z(2L) = Spur A² folgt X·⟨φ, Aφ⟩² ≤ Z(L)². -/
theorem Satz5_zweite (n : Nat) (A : Mat K) (φ : Nat → K)
    (hA : ∀ i, i < n → ∀ j, j < n → A i j = A j i) (hφ : summe n (fun i => φ i * φ i) = 1) :
    mittel n A φ * mittel n A φ ≤ spur n (mal n A A) ∧
    ∀ X : K, 0 ≤ X → spur n A * spur n A = X * spur n (mal n A A) →
      X * (mittel n A φ * mittel n A φ) ≤ spur n A * spur n A := by
  have h1 : mittel n A φ * mittel n A φ ≤ spur n (mal n A A) := by
    have h2 := Schwarz n φ (fun i => summe n fun j => A i j * φ j)
    rw [hφ, CommRing.one_mul] at h2
    refine le_trans h2 (summe_le n _ _ (fun i hi => ?_))
    have h3 := Schwarz n (fun j => A i j) φ
    rw [hφ, CommRing.mul_one] at h3
    refine le_trans h3 (le_aus (le_refl 0) ?_)
    rw [show mal n A A i i = summe n (fun j => A i j * A i j) from
      summe_gleich n _ _ (fun j hj => by rw [hA j hj i hi]), CommRing.sub_self]
  refine ⟨h1, fun X hX h => ?_⟩
  rw [h]
  exact mul_le_left hX h1

omit [Geordnet K] in
/-- Mit T ist auch T^L symmetrisch. -/
theorem kette_symm (n L : Nat) (T : Mat K) (hT : ∀ i, i < n → ∀ j, j < n → T i j = T j i) :
    ∀ i, i < n → ∀ j, j < n → kette n (List.replicate L T) i j = kette n (List.replicate L T) j i := by
  induction L with
  | zero =>
    intro i _ j _
    show eins i j = eins j i
    unfold eins
    by_cases h : j = i
    · rw [if_pos h, if_pos h.symm]
    · rw [if_neg h, if_neg (fun h' => h h'.symm)]
  | succ L ih =>
    intro i hi j hj
    -- T·T^L = T^L·T
    have h1 : Gleich n (kette n (List.replicate (L + 1) T)) (mal n (kette n (List.replicate L T)) T) := by
      rw [show List.replicate (L + 1) T = List.replicate L T ++ [T] from List.replicate_succ']
      refine (kette_anhaengen n _ _).trans (mal_gleich (Gleich.rfl' n _) ?_)
      exact mal_eins n T
    rw [h1 j hj i hi]
    show summe n (fun t => T i t * kette n (List.replicate L T) t j) =
      summe n (fun t => kette n (List.replicate L T) j t * T t i)
    exact summe_gleich n _ _ (fun t ht => by rw [hT i hi t ht, ih t ht j hj, CommRing.mul_comm])

/-- Satz 5, die zweite Ungleichung für den Kasten selbst: T sei ein symmetrischer Zeitschritt und
    Z(L)² = X·Z(2L) mit X ≥ 0, also X = e^x(L). Dann ist X·⟨φ, T^Lφ⟩² ≤ Z(L)² für jeden Zustand φ mit
    ⟨φ, φ⟩ = 1. -/
theorem Satz5_zweite_Kasten (n L : Nat) (T : Mat K) (hT : ∀ i, i < n → ∀ j, j < n → T i j = T j i)
    (φ : Nat → K) (hφ : summe n (fun i => φ i * φ i) = 1) (X : K) (hX : 0 ≤ X)
    (h : Zu n (List.replicate L T) * Zu n (List.replicate L T) = X * Zu n (List.replicate (2 * L) T)) :
    X * (mittel n (kette n (List.replicate L T)) φ * mittel n (kette n (List.replicate L T)) φ) ≤
      Zu n (List.replicate L T) * Zu n (List.replicate L T) := by
  refine (Satz5_zweite n _ φ (kette_symm n L T hT) hφ).2 X hX ?_
  rw [Nat.two_mul, ← List.replicate_append_replicate] at h
  rw [← spur_gleich (kette_anhaengen n (List.replicate L T) (List.replicate L T))]
  exact h

/-- Dasselbe mit den Eigenwerten gesagt, auch für komplexe Zustände: l i sind die Eigenwerte von T^L, und
    g i = |φᵢ|² ist der Anteil von φ am i-ten Eigenzustand, nicht negativ und zusammen 1. Dann ist
    (Σ gᵢlᵢ)² ≤ Σ gᵢlᵢ² ≤ Σ lᵢ². -/
theorem Satz5_zweite_Eigenwerte (n : Nat) (l g : Nat → K) (hg : ∀ i, i < n → 0 ≤ g i)
    (h1 : summe n g = 1) :
    summe n (fun i => g i * l i) * summe n (fun i => g i * l i) ≤ summe n (fun i => g i * (l i * l i)) ∧
    summe n (fun i => g i * (l i * l i)) ≤ summe n (fun i => l i * l i) ∧
    ∀ X : K, 0 ≤ X → summe n l * summe n l = X * summe n (fun i => l i * l i) →
      X * (summe n (fun i => g i * l i) * summe n (fun i => g i * l i)) ≤ summe n l * summe n l := by
  have a1 : summe n (fun i => g i * l i) * summe n (fun i => g i * l i) ≤
      summe n (fun i => g i * (l i * l i)) := by
    -- Σ g(l − m)² ≥ 0 mit m = Σ gl
    have key : ∀ m : K, summe n (fun i => g i * ((l i - m) * (l i - m))) =
        summe n (fun i => g i * (l i * l i)) - 2 * m * summe n (fun i => g i * l i) + m * m * summe n g := by
      intro m
      clear hg h1
      induction n with
      | zero =>
        show (0 : K) = 0 - 2 * m * 0 + m * m * 0
        grind +ring
      | succ n ih =>
        simp only [summe]
        rw [ih]
        generalize summe n (fun i => g i * (l i * l i)) = a
        generalize summe n (fun i => g i * l i) = b
        generalize summe n g = c
        generalize g n = u
        generalize l n = v
        clear ih
        grind +ring
    have h2 := summe_nonneg n (fun i => g i * ((l i - summe n (fun i => g i * l i)) *
      (l i - summe n (fun i => g i * l i)))) (fun i hi => mul_nonneg (hg i hi) (quadrat _))
    rw [key, h1] at h2
    refine le_aus h2 ?_
    generalize summe n (fun i => g i * (l i * l i)) = a
    generalize summe n (fun i => g i * l i) = b
    clear key h2
    grind +ring
  have a2 : summe n (fun i => g i * (l i * l i)) ≤ summe n (fun i => l i * l i) := by
    refine summe_le n _ _ (fun i hi => ?_)
    have h2 := glied_le n g hg i hi
    rw [h1] at h2
    have h3 := mul_le_right (quadrat (l i)) h2
    rwa [CommRing.one_mul] at h3
  refine ⟨a1, a2, fun X hX h => ?_⟩
  rw [h]
  exact mul_le_left hX (le_trans a1 a2)

/-- Zwei bekannte Eigenschaften des natürlichen Logarithmus: ln(ab) = ln a + ln b und ln a ≤ a − 1. Mehr
    wird von ihm nicht benutzt. -/
structure Logarithmus (ln : K → K) : Prop where
  mal : ∀ a b, 0 < a → 0 < b → ln (a * b) = ln a + ln b
  tangente : ∀ a, 0 < a → ln a ≤ a - 1

/-- Satz 5, die erste Ungleichung x ≤ S. p i sind die Eigenwerte von ρ, nicht negativ und zusammen 1, und
    S = −Σ pᵢ ln pᵢ ist die Entropie. ln darf jede Funktion mit den beiden Eigenschaften aus `Logarithmus`
    sein, zum Beispiel der natürliche Logarithmus auf ℝ. Ist X·Σpᵢ² = 1, also X = e^x(L), so ist ln X ≤ S. -/
theorem Satz5_erste (e : (1 : K) ≠ 0) (ln : K → K) (hln : Logarithmus ln) (n : Nat)
    (p : Nat → K) (hp : ∀ i, i < n → 0 ≤ p i) (h1 : summe n p = 1) (X : K)
    (hX : X * summe n (fun i => p i * p i) = 1) : ln X ≤ -summe n (fun i => p i * ln (p i)) := by
  have P0 := summe_nonneg n (fun i => p i * p i) (fun i _ => quadrat (p i))
  have PX : summe n (fun i => p i * p i) * X = 1 := by rw [CommRing.mul_comm]; exact hX
  have Ppos : 0 < summe n (fun i => p i * p i) := by
    rcases (Geordnet.kleiner_gleich 0 _).1 P0 with h | h
    · exact h
    · rw [← h, CommRing.mul_zero] at hX; exact absurd hX.symm e
  have Xpos : 0 < X := by
    rcases (Geordnet.kleiner_gleich 0 X).1 (Dok425.kehrwert_nonneg Ppos PX) with h | h
    · exact h
    · rw [← h, CommRing.zero_mul] at hX; exact absurd hX.symm e
  -- ln X = −ln P
  have ln1 : ln 1 = 0 := by
    have h := hln.mal 1 1 (one_pos e) (one_pos e)
    rw [CommRing.mul_one] at h
    generalize ln 1 = a at *
    grind +ring
  have hlnX : ln X = -ln (summe n (fun i => p i * p i)) := by
    have h := hln.mal _ _ Xpos Ppos
    rw [hX, ln1] at h
    generalize ln X = a at *
    generalize ln (summe n (fun i => p i * p i)) = b at *
    clear hX PX
    grind +ring
  rw [hlnX]
  generalize hP : summe n (fun i => p i * p i) = P at *
  -- pᵢ ln pᵢ ≤ pᵢ ln P + pᵢ²/P − pᵢ
  have h2 : summe n (fun i => p i * ln (p i)) ≤ summe n (fun i => (ln P - 1) * p i + X * (p i * p i)) := by
    refine summe_le n _ _ (fun i hi => ?_)
    rcases (Geordnet.kleiner_gleich 0 (p i)).1 (hp i hi) with h | h
    · have h3 := hln.mal P (p i * X) Ppos (Geordnet.mal _ _ h Xpos)
      have h4 : P * (p i * X) = p i := by
        have : P * (p i * X) = p i * (P * X) := by clear hX PX h3 h1 hP hlnX; grind +ring
        rw [this, PX, CommRing.mul_one]
      rw [h4] at h3
      have h5 := mul_le_left (le_of_lt h) (hln.tangente (p i * X) (Geordnet.mal _ _ h Xpos))
      rw [h3]
      refine le_aus (sub_nonneg.2 h5) ?_
      generalize ln (p i * X) = a
      generalize ln P = b
      generalize p i = c
      clear hX PX h3 h1 hP hlnX h4 h5
      grind +ring
    · rw [← h]
      refine le_aus (le_refl 0) ?_
      generalize ln P = b
      generalize ln (0 : K) = a
      clear hX PX h1 hP hlnX
      grind +ring
  rw [summe_plus, summe_mal, summe_mal, h1, hP, hX] at h2
  refine le_aus (sub_nonneg.2 h2) ?_
  generalize ln P = b
  generalize summe n (fun i => p i * ln (p i)) = a
  clear hX PX h1 h2 hP hlnX
  grind +ring

end

/-! ## Satz 6: x misst einen Überschuss -/

section
open FfgftPilot.Ordnung FfgftPilot.Dok425
variable {K : Type} [CommRing K] [Geordnet K]

/-- Was Satz 6 von F = ln Z braucht: F hängt nur von den vier Längen ab, und D(t|s) = 2F(t; s) − F(2t; s)
    ist nie negativ (Dok. 425, Satz 1, Schritt 1). -/
structure LnZ (F : Nat → Nat → Nat → Nat → K) : Prop where
  tausch : ∀ a b c d, F a b c d = F b a c d
  reihum : ∀ a b c d, F a b c d = F a c d b
  D_nonneg : ∀ t s₁ s₂ s₃, 0 < t → 0 ≤ D (fun s => 2 * s) F t s₁ s₂ s₃

/-- x(L) = D(L|2L, 2L, 2L). -/
def xL (F : Nat → Nat → Nat → Nat → K) (L : Nat) : K := D (fun s => 2 * s) F L (2 * L) (2 * L) (2 * L)

/-- Der Überschuss eines Kastens mit vier Seiten s: c(s) = ln Z_W(s) − s⁴·ψ. -/
def ueber (F : Nat → Nat → Nat → Nat → K) (ψ : K) (s : Nat) : K := F s s s s - alsK (s * s * s * s) * ψ

/-- ψ ist der Grenzwert von ln Z_W(s)/s⁴ für s = L, 2L, 4L, …: Zu jedem ε > 0 weicht ln Z_W(s) von einer
    Stelle an höchstens um ε·s⁴ von s⁴·ψ ab. -/
def Grenzwert (F : Nat → Nat → Nat → Nat → K) (L : Nat) (ψ : K) : Prop :=
  ∀ ε : K, 0 < ε → ∃ N, ∀ n, N ≤ n →
    ueber F ψ (2 ^ n * L) ≤ ε * alsK ((2 ^ n * L) * (2 ^ n * L) * (2 ^ n * L) * (2 ^ n * L)) ∧
    -(ε * alsK ((2 ^ n * L) * (2 ^ n * L) * (2 ^ n * L) * (2 ^ n * L))) ≤ ueber F ψ (2 ^ n * L)

omit [Geordnet K] in
/-- Anhang E, Schritt 2: Verdoppelt man die vier Seiten s eines Kastens eine nach der anderen, so ist
    16·ln Z_W(s) − ln Z_W(2s) eine Summe von fünfzehn Zahlen D(s|·), deren Raumseiten s oder 2s lang sind. -/
theorem Fuenfzehn (F : Nat → Nat → Nat → Nat → K) (tausch : ∀ a b c d, F a b c d = F b a c d)
    (reihum : ∀ a b c d, F a b c d = F a c d b) (s : Nat) :
    16 * F s s s s - F (2 * s) (2 * s) (2 * s) (2 * s) =
      8 * D (fun s => 2 * s) F s s s s + 4 * D (fun s => 2 * s) F s (2 * s) s s +
        2 * D (fun s => 2 * s) F s (2 * s) (2 * s) s + D (fun s => 2 * s) F s (2 * s) (2 * s) (2 * s) := by
  unfold D
  have h1 : F (2 * s) s s s = F s (2 * s) s s := tausch _ _ _ _
  have h2 : F (2 * s) (2 * s) s s = F s (2 * s) (2 * s) s := by
    rw [reihum (2 * s) (2 * s) s s, reihum (2 * s) s s (2 * s), tausch (2 * s) s (2 * s) s,
      reihum s (2 * s) (2 * s) s, reihum s (2 * s) s (2 * s), reihum s s (2 * s) (2 * s)]
  have h3 : F (2 * s) (2 * s) (2 * s) s = F s (2 * s) (2 * s) (2 * s) := by
    rw [reihum (2 * s) (2 * s) (2 * s) s, reihum (2 * s) (2 * s) s (2 * s), tausch (2 * s) s]
  simp only [h1, h2, h3]
  generalize F s s s s = a
  generalize F s (2 * s) s s = b
  generalize F s (2 * s) (2 * s) s = c
  generalize F s (2 * s) (2 * s) (2 * s) = d
  generalize F (2 * s) (2 * s) (2 * s) (2 * s) = f
  grind +ring

omit [Geordnet K] in
/-- (2s)⁴ = 16·s⁴ in K. -/
theorem vierte (s : Nat) : (alsK (2 * s * (2 * s) * (2 * s) * (2 * s)) : K) = 16 * alsK (s * s * s * s) := by
  rw [show 2 * s * (2 * s) * (2 * s) * (2 * s) = 16 * (s * s * s * s) by
    have : ∀ a b : Nat, 2 * a * (2 * b) = 4 * (a * b) := by
      intro a b; rw [Nat.mul_mul_mul_comm]
    rw [this, Nat.mul_assoc 4, Nat.mul_assoc 4]
    rw [show s * s * (2 * s) * (2 * s) = 4 * (s * s * s * s) by
      rw [show s * s * (2 * s) = 2 * (s * s * s) by rw [Nat.mul_left_comm], this]]
    omega]
  exact CommRing.ofNat_mul 16 (s * s * s * s)

/-- Mit jeder Verdopplung fällt ln Z_W(s)/s⁴: c(2s) ≤ 16·c(s), und nach k Verdopplungen
    c(2ᵏs) ≤ 16ᵏ·c(s). -/
theorem ueber_verdoppelt {F : Nat → Nat → Nat → Nat → K} (hF : LnZ F) (ψ : K) (s : Nat) (hs : 0 < s) :
    xL F s + ueber F ψ (2 * s) ≤ 16 * ueber F ψ s ∧
    ∀ k : Nat, ueber F ψ (2 ^ k * s) ≤ 16 ^ k * ueber F ψ s := by
  have key : ∀ s : Nat, 0 < s → xL F s + ueber F ψ (2 * s) ≤ 16 * ueber F ψ s := by
    intro s hs
    have h1 := Fuenfzehn F hF.tausch hF.reihum s
    have p1 := mul_nonneg (zahl_nonneg (K := K) 8) (hF.D_nonneg s s s s hs)
    have p2 := mul_nonneg (zahl_nonneg (K := K) 4) (hF.D_nonneg s (2 * s) s s hs)
    have p3 := mul_nonneg (zahl_nonneg (K := K) 2) (hF.D_nonneg s (2 * s) (2 * s) s hs)
    refine le_aus (add_nonneg (add_nonneg p1 p2) p3) ?_
    show _ = 8 * D (fun s => 2 * s) F s s s s + 4 * D (fun s => 2 * s) F s (2 * s) s s +
      2 * D (fun s => 2 * s) F s (2 * s) (2 * s) s
    unfold ueber
    rw [vierte]
    show 16 * (F s s s s - alsK (s * s * s * s) * ψ) - (D (fun s => 2 * s) F s (2 * s) (2 * s) (2 * s) +
      (F (2 * s) (2 * s) (2 * s) (2 * s) - 16 * alsK (s * s * s * s) * ψ)) = _
    generalize D (fun s => 2 * s) F s s s s = a at *
    generalize D (fun s => 2 * s) F s (2 * s) s s = b at *
    generalize D (fun s => 2 * s) F s (2 * s) (2 * s) s = c at *
    generalize D (fun s => 2 * s) F s (2 * s) (2 * s) (2 * s) = d at *
    generalize F s s s s = f at *
    generalize F (2 * s) (2 * s) (2 * s) (2 * s) = g at *
    generalize (alsK (s * s * s * s) : K) = v
    have e1 : 16 * (f - v * ψ) - (d + (g - 16 * v * ψ)) = 16 * f - g - d := by
      clear h1 p1 p2 p3; grind +ring
    rw [e1, h1]
    clear h1 p1 p2 p3 e1; grind +ring
  refine ⟨key s hs, fun k => ?_⟩
  induction k with
  | zero =>
    rw [Nat.pow_zero, Nat.one_mul, CommRing.pow_zero, CommRing.one_mul]
    exact le_refl _
  | succ k ih =>
    have hk : 0 < 2 ^ k * s := Nat.mul_pos (Nat.pow_pos (by decide)) hs
    have h1 := key (2 ^ k * s) hk
    have h2 := hF.D_nonneg (2 ^ k * s) (2 * (2 ^ k * s)) (2 * (2 ^ k * s)) (2 * (2 ^ k * s)) hk
    rw [show 2 ^ (k + 1) * s = 2 * (2 ^ k * s) by rw [Nat.pow_succ, Nat.mul_comm (2 ^ k) 2, Nat.mul_assoc],
      CommRing.pow_succ]
    have h3 := mul_le_left (zahl_nonneg (K := K) 16) ih
    refine le_trans (le_trans (le_aus h2 ?_) h1) (le_trans h3 (le_aus (le_refl 0) ?_))
    · show _ = xL F (2 ^ k * s)
      generalize ueber F ψ (2 * (2 ^ k * s)) = a
      generalize xL F (2 ^ k * s) = b
      clear h1 h2 h3 ih; grind +ring
    · show 16 ^ k * 16 * ueber F ψ s - 16 * (16 ^ k * ueber F ψ s) = 0
      generalize ueber F ψ s = a
      generalize (16 : K) ^ k = b
      clear h1 h2 h3 ih; grind +ring

/-- Ist a ≤ ε·b für jedes ε > 0 und b > 0, so ist a ≤ 0. -/
theorem le_null_aus (hK : Kehrwerte K) (e : (1 : K) ≠ 0) {a b : K} (hb : 0 < b) (h : ∀ ε, 0 < ε → a ≤ ε * b) :
    a ≤ 0 := by
  rcases le_or_lt a 0 with h1 | h1
  · exact h1
  · exfalso
    obtain ⟨j, hj⟩ := hK (2 * b) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
      have := Geordnet.mal _ _ (alsK_pos (K := K) e (show 0 < 2 by decide)) hb
      rwa [show (alsK 2 : K) * b = 0 from h0] at this))
    have p2b := Geordnet.mal _ _ (alsK_pos (K := K) e (show 0 < 2 by decide)) hb
    have j0 := kehrwert_nonneg p2b hj
    have jpos : 0 < j := by
      rcases (Geordnet.kleiner_gleich 0 j).1 j0 with h2 | h2
      · exact h2
      · rw [← h2, CommRing.mul_zero] at hj; exact absurd hj.symm e
    have h2 := h (a * j) (Geordnet.mal _ _ h1 jpos)
    -- 2a ≤ a
    have h3 := mul_le_left (zahl_nonneg (K := K) 2) h2
    have h4 : (alsK 2 : K) * (a * j * b) = a := by
      show 2 * (a * j * b) = a
      have : 2 * (a * j * b) = a * (2 * b * j) := by clear hj h2 h3; grind +ring
      rw [this, hj, CommRing.mul_one]
    rw [h4] at h3
    have h5 : a ≤ 0 := le_aus (sub_nonneg.2 h3) (by
      show 0 - a = a - 2 * a
      clear hj h2 h3 h4; grind +ring)
    exact not_lt_of_le h5 h1

/-- **Satz 6 (Überschuss).** F steht für ln Z mit Werten in einem geordneten Körper, Z_B gehört zum Kasten
    mit der Zeitseite L und den Raumseiten 2L, Z_W(s) zum Kasten mit vier Seiten s, und ψ ist der Grenzwert
    von ln Z_W(s)/s⁴. Dann ist c(s) ≥ 0 für s = L, 2L, 4L, …, es ist x(L) + c(2L) = 2(ln Z_B − 8L⁴ψ) und
    x(L) ≤ 16·c(L). -/
theorem Satz6 (hK : Kehrwerte K) (e : (1 : K) ≠ 0) {F : Nat → Nat → Nat → Nat → K} (hF : LnZ F) (L : Nat)
    (hL : 0 < L) (ψ : K) (hψ : Grenzwert F L ψ) :
    (∀ n, 0 ≤ ueber F ψ (2 ^ n * L)) ∧
    xL F L + ueber F ψ (2 * L) = 2 * (F L (2 * L) (2 * L) (2 * L) - 8 * alsK (L * L * L * L) * ψ) ∧
    xL F L ≤ 16 * ueber F ψ L := by
  have hc : ∀ n, 0 ≤ ueber F ψ (2 ^ n * L) := by
    intro n
    have hs : 0 < 2 ^ n * L := Nat.mul_pos (Nat.pow_pos (by decide)) hL
    have h1 := (ueber_verdoppelt hF ψ (2 ^ n * L) hs).2
    generalize hsd : 2 ^ n * L = s at *
    have vpos : (0 : K) < alsK (s * s * s * s) :=
      alsK_pos e (Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hs hs) hs) hs)
    -- −c(s) ≤ ε·s⁴ für jedes ε > 0
    have h2 : -ueber F ψ s ≤ 0 := by
      refine le_null_aus hK e vpos (fun ε hε => ?_)
      obtain ⟨N, hN⟩ := hψ ε hε
      have h3 := (hN (n + N) (by omega)).2
      have es : 2 ^ (n + N) * L = 2 ^ N * s := by
        rw [← hsd, Nat.pow_add, Nat.mul_comm (2 ^ n), Nat.mul_assoc]
      rw [es] at h3
      have h4 := le_trans h3 (h1 N)
      -- (2ᴺs)⁴ = 16ᴺ·s⁴
      have h5 : ∀ k : Nat, (alsK ((2 ^ k * s) * (2 ^ k * s) * (2 ^ k * s) * (2 ^ k * s)) : K) =
          16 ^ k * alsK (s * s * s * s) := by
        intro k
        induction k with
        | zero => rw [Nat.pow_zero, Nat.one_mul, CommRing.pow_zero, CommRing.one_mul]
        | succ k ih =>
          rw [show 2 ^ (k + 1) * s = 2 * (2 ^ k * s) by
            rw [Nat.pow_succ, Nat.mul_comm (2 ^ k) 2, Nat.mul_assoc], vierte, ih, CommRing.pow_succ]
          generalize (16 : K) ^ k = b
          generalize (alsK (s * s * s * s) : K) = v
          clear h3 h4; grind +ring
      rw [h5] at h4
      have p16 : (0 : K) < 16 ^ N := pow_pos e (alsK_pos (K := K) e (show 0 < 16 by decide)) N
      apply le_of_mul_le p16
      refine le_aus (sub_nonneg.2 h4) ?_
      generalize (16 : K) ^ N = b
      generalize (alsK (s * s * s * s) : K) = v
      generalize ueber F ψ s = c
      clear h3 h4 h5; grind +ring
    refine le_aus (sub_nonneg.2 h2) ?_
    generalize ueber F ψ s = c
    grind +ring
  have h6 := (ueber_verdoppelt hF ψ L hL).1
  refine ⟨hc, ?_, ?_⟩
  · unfold xL ueber D
    rw [vierte]
    generalize F L (2 * L) (2 * L) (2 * L) = a
    generalize F (2 * L) (2 * L) (2 * L) (2 * L) = b
    generalize (alsK (L * L * L * L) : K) = v
    clear h6; grind +ring
  · have h7 := hc 1
    rw [show 2 ^ 1 * L = 2 * L from rfl] at h7
    refine le_trans (le_aus h7 ?_) h6
    generalize xL F L = a
    generalize ueber F ψ (2 * L) = b
    clear h6 h7; grind +ring

/-- Was Dok. 425, Satz 1, Schritte 2 bis 4 für die fünfzehn Zahlen im nächsten Kasten liefert: Ist
    x(t) ≤ x*, so ist jede Zahl D(2t|·) mit Raumseiten 2t oder 4t höchstens x(t)²/x*. Gebraucht werden vier
    davon; die letzte ist x(2t). Für F = ln Z und x* = 0,0231 ist das unten bewiesen (`Schranke425_gilt`). -/
def Schranke425 (F : Nat → Nat → Nat → Nat → K) (xs : K) : Prop :=
  ∀ t : Nat, 0 < t → xL F t ≤ xs →
    D (fun s => 2 * s) F (2 * t) (2 * t) (2 * t) (2 * t) * xs ≤ xL F t * xL F t ∧
    D (fun s => 2 * s) F (2 * t) (2 * (2 * t)) (2 * t) (2 * t) * xs ≤ xL F t * xL F t ∧
    D (fun s => 2 * s) F (2 * t) (2 * (2 * t)) (2 * (2 * t)) (2 * t) * xs ≤ xL F t * xL F t ∧
    xL F (2 * t) * xs ≤ xL F t * xL F t

/-- Satz 6, die letzte Aussage: Aus x(L) < x* folgt c(2L) ≤ x(L)²/x*. Vorausgesetzt sind die Schranken aus
    Dok. 425 (`Schranke425`). -/
theorem Satz6_Schranke (hK : Kehrwerte K) (e : (1 : K) ≠ 0) {F : Nat → Nat → Nat → Nat → K} (hF : LnZ F)
    (L : Nat) (hL : 0 < L) (ψ : K) (hψ : Grenzwert F L ψ) (xs : K) (h425 : Schranke425 F xs)
    (hx : xL F L < xs) : ueber F ψ (2 * L) * xs ≤ xL F L * xL F L := by
  have hxs : 0 < xs := lt_of_le_of_lt (hF.D_nonneg L _ _ _ hL) hx
  have ht : ∀ n : Nat, 0 < 2 ^ n * L := fun n => Nat.mul_pos (Nat.pow_pos (by decide)) hL
  have h2 : ∀ n : Nat, 2 ^ (n + 1) * L = 2 * (2 ^ n * L) := fun n => by
    rw [Nat.pow_succ, Nat.mul_comm (2 ^ n) 2, Nat.mul_assoc]
  -- x fällt mit jeder Verdopplung
  have x0 : ∀ n : Nat, 0 ≤ xL F (2 ^ n * L) := fun n => hF.D_nonneg _ _ _ _ (ht n)
  have V := Verdopplung (fun n => xL F (2 ^ n * L)) xs hxs x0 (by
      show xL F (2 ^ 0 * L) < xs
      rwa [Nat.pow_zero, Nat.one_mul]) (fun n hn => by
      show xL F (2 ^ (n + 1) * L) * xs ≤ _
      rw [h2]; exact (h425 _ (ht n) hn).2.2.2)
  have xn : ∀ n : Nat, xL F (2 ^ n * L) ≤ xL F L := by
    intro n
    induction n with
    | zero => rw [Nat.pow_zero, Nat.one_mul]; exact le_refl _
    | succ n ih => exact le_trans (V n).2.1 ih
  -- 16c(2t) − c(4t) ≤ 15·x(L)²/x*
  have schritt : ∀ n : Nat, 16 * (ueber F ψ (2 ^ (n + 1) * L) * xs) ≤
      ueber F ψ (2 ^ (n + 2) * L) * xs + 15 * (xL F L * xL F L) := by
    intro n
    obtain ⟨d1, d2, d3, d4⟩ := h425 _ (ht n) (le_of_lt (V n).1)
    have hq := mul_le (x0 n) (xn n) (x0 n) (xn n)
    have h1 := Fuenfzehn F hF.tausch hF.reihum (2 * (2 ^ n * L))
    rw [h2 (n + 1), h2 n]
    generalize 2 * (2 ^ n * L) = s at *
    unfold xL at d4
    have q1 := mul_nonneg (zahl_nonneg (K := K) 8) (sub_nonneg.2 (le_trans d1 hq))
    have q2 := mul_nonneg (zahl_nonneg (K := K) 4) (sub_nonneg.2 (le_trans d2 hq))
    have q3 := mul_nonneg (zahl_nonneg (K := K) 2) (sub_nonneg.2 (le_trans d3 hq))
    have q4 := sub_nonneg.2 (le_trans d4 hq)
    refine le_aus (add_nonneg (add_nonneg (add_nonneg q1 q2) q3) q4) ?_
    unfold ueber
    rw [vierte]
    generalize D (fun s => 2 * s) F s s s s = a at *
    generalize D (fun s => 2 * s) F s (2 * s) s s = b at *
    generalize D (fun s => 2 * s) F s (2 * s) (2 * s) s = c at *
    generalize D (fun s => 2 * s) F s (2 * s) (2 * s) (2 * s) = d at *
    generalize F s s s s = f at *
    generalize F (2 * s) (2 * s) (2 * s) (2 * s) = g at *
    generalize (alsK (s * s * s * s) : K) = v
    generalize xL F L * xL F L = y at *
    show (g - 16 * v * ψ) * xs + 15 * y - 16 * ((f - v * ψ) * xs) =
      8 * (y - a * xs) + 4 * (y - b * xs) + 2 * (y - c * xs) + (y - d * xs)
    have e1 : (g - 16 * v * ψ) * xs + 15 * y - 16 * ((f - v * ψ) * xs) = 15 * y - (16 * f - g) * xs := by
      clear h1 q1 q2 q3 q4 d1 d2 d3 d4 hq hx V; grind +ring
    rw [e1, h1]
    clear h1 q1 q2 q3 q4 d1 d2 d3 d4 hq hx V e1; grind +ring
  -- 16ᵏ(c(2L)·x* − x²) ≤ c(2ᵏ⁺¹L)·x* − x²
  have summe : ∀ k : Nat, 16 ^ k * (ueber F ψ (2 * L) * xs - xL F L * xL F L) ≤
      ueber F ψ (2 ^ (k + 1) * L) * xs - xL F L * xL F L := by
    intro k
    induction k with
    | zero =>
      rw [CommRing.pow_zero, CommRing.one_mul, show 2 ^ (0 + 1) * L = 2 * L from rfl]
      exact le_refl _
    | succ k ih =>
      have h3 := mul_le_left (zahl_nonneg (K := K) 16) ih
      have h4 := schritt k
      rw [CommRing.pow_succ]
      show _ ≤ ueber F ψ (2 ^ (k + 2) * L) * xs - _
      refine le_trans (le_trans (le_aus (le_refl 0) ?_) h3) (le_aus (sub_nonneg.2 h4) ?_)
      · show 16 * (16 ^ k * (ueber F ψ (2 * L) * xs - xL F L * xL F L)) -
          16 ^ k * 16 * (ueber F ψ (2 * L) * xs - xL F L * xL F L) = 0
        generalize ueber F ψ (2 * L) * xs - xL F L * xL F L = a
        generalize (16 : K) ^ k = b
        clear h3 h4 ih hx V; grind +ring
      · show _ - 16 * (ueber F ψ (2 ^ (k + 1) * L) * xs - xL F L * xL F L) = _
        generalize ueber F ψ (2 ^ (k + 1) * L) * xs = a
        generalize ueber F ψ (2 ^ (k + 2) * L) * xs = b
        generalize xL F L * xL F L = y
        clear h3 h4 ih hx V; grind +ring
  -- Grenzwert
  have h2L : 0 < 2 * L := by omega
  have vpos : (0 : K) < alsK ((2 * L) * (2 * L) * (2 * L) * (2 * L)) * xs :=
    Geordnet.mal _ _ (alsK_pos e (Nat.mul_pos (Nat.mul_pos (Nat.mul_pos h2L h2L) h2L) h2L)) hxs
  have h5 : ueber F ψ (2 * L) * xs - xL F L * xL F L ≤ 0 := by
    refine le_null_aus hK e vpos (fun ε hε => ?_)
    obtain ⟨N, hN⟩ := hψ ε hε
    have h6 := mul_le_right (le_of_lt hxs) (hN (N + 1) (by omega)).1
    have h7 := summe N
    have p16 : (0 : K) < 16 ^ N := pow_pos e (alsK_pos (K := K) e (show 0 < 16 by decide)) N
    have h8 : ∀ k : Nat, (alsK ((2 ^ (k + 1) * L) * (2 ^ (k + 1) * L) * (2 ^ (k + 1) * L) * (2 ^ (k + 1) * L)) : K) =
        16 ^ k * alsK ((2 * L) * (2 * L) * (2 * L) * (2 * L)) := by
      intro k
      induction k with
      | zero => rw [show 2 ^ (0 + 1) * L = 2 * L from rfl, CommRing.pow_zero, CommRing.one_mul]
      | succ k ih =>
        rw [h2 (k + 1), vierte, ih, CommRing.pow_succ]
        generalize (16 : K) ^ k = b
        generalize (alsK ((2 * L) * (2 * L) * (2 * L) * (2 * L)) : K) = v
        clear h6 h7 hx V; grind +ring
    rw [h8] at h6
    apply le_of_mul_le p16
    refine le_trans h7 (le_trans (le_aus (quadrat (xL F L)) ?_) (le_trans h6 (le_aus (le_refl 0) ?_)))
    · generalize ueber F ψ (2 ^ (N + 1) * L) * xs = a
      generalize xL F L = b
      clear h6 h7 hx V; grind +ring
    · generalize (16 : K) ^ N = b
      generalize (alsK ((2 * L) * (2 * L) * (2 * L) * (2 * L)) : K) = v
      clear h6 h7 hx V; grind +ring
  refine le_aus (sub_nonneg.2 h5) ?_
  generalize ueber F ψ (2 * L) * xs = a
  generalize xL F L * xL F L = y
  clear h5 hx V; grind +ring

end

/-! ### Die Schranken aus Dok. 425 für ln Z

  `Schranke425` gilt für F = ln Z, wenn Z eine Zustandssumme wie in Dok. 425 ist und ln die beiden
  Eigenschaften aus `Logarithmus` hat; die Schwelle ist x* = 0,0231. -/

section
open FfgftPilot.Ordnung FfgftPilot.Dok425
variable {K : Type} [CommRing K] [Geordnet K]

/-- ln 1 = 0. -/
theorem Logarithmus.eins {ln : K → K} (h : Logarithmus ln) (e : (1 : K) ≠ 0) : ln 1 = 0 := by
  have h1 := h.mal 1 1 (one_pos e) (one_pos e)
  rw [CommRing.mul_one] at h1
  generalize ln 1 = a at *
  grind +ring

/-- ln(aⁿ) = n·ln a. -/
theorem Logarithmus.pot {ln : K → K} (h : Logarithmus ln) (e : (1 : K) ≠ 0) {a : K} (ha : 0 < a) (n : Nat) :
    ln (a ^ n) = alsK n * ln a := by
  induction n with
  | zero =>
    rw [CommRing.pow_zero, h.eins e]
    show (0 : K) = 0 * ln a
    rw [CommRing.zero_mul]
  | succ n ih =>
    rw [CommRing.pow_succ, h.mal _ _ (pow_pos e ha n) ha, ih, show (alsK (n + 1) : K) = alsK n + 1 from
      CommRing.ofNat_succ n]
    generalize (alsK n : K) = m
    generalize ln a = b
    clear ih
    grind +ring

/-- ln wächst. -/
theorem Logarithmus.waechst {ln : K → K} (h : Logarithmus ln) (hK : Kehrwerte K) {a b : K} (ha : 0 < a)
    (hab : a ≤ b) : ln a ≤ ln b := by
  have hb := lt_of_lt_of_le ha hab
  have e : (1 : K) ≠ 0 := by
    intro e
    have : a = 0 := by rw [← CommRing.mul_one a, e, CommRing.mul_zero]
    exact Geordnet.nicht_selbst (0 : K) (by rwa [this] at ha)
  obtain ⟨j, hj⟩ := hK b (fun h0 => Geordnet.nicht_selbst (0 : K) (by rwa [h0] at hb))
  have j0 := kehrwert_nonneg hb hj
  have jpos : 0 < j := by
    rcases (Geordnet.kleiner_gleich 0 j).1 j0 with h1 | h1
    · exact h1
    · rw [← h1, CommRing.mul_zero] at hj; exact absurd hj.symm e
  have h1 := h.mal b (a * j) hb (Geordnet.mal _ _ ha jpos)
  have h2 : b * (a * j) = a := by
    have : b * (a * j) = a * (b * j) := by clear hj h1; grind +ring
    rw [this, hj, CommRing.mul_one]
  rw [h2] at h1
  have h3 := h.tangente (a * j) (Geordnet.mal _ _ ha jpos)
  have h4 := mul_le_right j0 hab
  rw [hj] at h4
  rw [h1]
  refine le_aus (add_nonneg (sub_nonneg.2 h3) (sub_nonneg.2 h4)) ?_
  generalize ln b = x
  generalize ln (a * j) = y
  clear hj h1 h2 h3 h4
  grind +ring

/-- 6 − 6n·x + 3n(n − 1)·x² − n(n − 1)(n − 2)·x³ ≤ 6(1 − x)ⁿ für 0 ≤ x ≤ 1. -/
theorem Potenz_kubisch {x : K} (h0 : 0 ≤ x) (h1 : x ≤ 1) (n : Nat) :
    6 - 6 * (alsK n * x) + 3 * (alsK n * (alsK n - 1) * (x * x)) -
      alsK n * (alsK n - 1) * (alsK n - 2) * (x * x * x) ≤ 6 * (1 - x) ^ n := by
  induction n with
  | zero =>
    rw [CommRing.pow_zero]
    refine le_aus (le_refl 0) ?_
    show 6 * 1 - (6 - 6 * (0 * x) + 3 * (0 * (0 - 1) * (x * x)) - 0 * (0 - 1) * (0 - 2) * (x * x * x)) = 0
    clear h0 h1; grind +ring
  | succ n ih =>
    have e2 : (alsK (n + 1) : K) = alsK n + 1 := CommRing.ofNat_succ n
    have h2 := mul_nonneg (sub_nonneg.2 h1) (sub_nonneg.2 ih)
    -- n(n − 1)(n − 2) ≥ 0
    have h3 : (0 : K) ≤ alsK n * (alsK n - 1) * (alsK n - 2) := by
      match n with
      | 0 => refine le_aus (le_refl 0) ?_; show (0 : K) * (0 - 1) * (0 - 2) - 0 = 0; clear h0 h1 ih h2 e2; grind +ring
      | 1 => refine le_aus (le_refl 0) ?_; show (1 : K) * (1 - 1) * (1 - 2) - 0 = 0; clear h0 h1 ih h2 e2; grind +ring
      | k + 2 =>
        have e3 : (alsK (k + 2) : K) = alsK k + 1 + 1 := by
          show OfNat.ofNat (α := K) (k + 1 + 1) = _
          rw [CommRing.ofNat_succ, CommRing.ofNat_succ]
        rw [e3]
        have p := zahl_nonneg (K := K) k
        refine le_aus (mul_nonneg (mul_nonneg (add_nonneg (add_nonneg p one_nonneg) one_nonneg)
          (add_nonneg p one_nonneg)) p) ?_
        show _ = (alsK k + 1 + 1) * (alsK k + 1) * alsK k
        generalize (alsK k : K) = m
        clear h0 h1 ih h2 e2 e3 p; grind +ring
    have h4 := mul_nonneg h3 (mul_nonneg (mul_nonneg h0 h0) (mul_nonneg h0 h0))
    refine le_aus (add_nonneg h2 h4) ?_
    rw [e2, CommRing.pow_succ]
    generalize (alsK n : K) = m
    generalize (1 - x) ^ n = b
    clear h0 h1 ih h2 h3 h4 e2; grind +ring

/-- Von unten: ε − 0,502·ε² ≤ ln(1 + ε) für 0 ≤ ε ≤ 1. s steht für ε − 0,502·ε². -/
theorem ln_unten (hK : Kehrwerte K) (e : (1 : K) ≠ 0) {ln : K → K} (h : Logarithmus ln) {ε s : K} (h0 : 0 ≤ ε)
    (h1 : ε ≤ 1) (hs : 1000 * s = 1000 * ε - 502 * (ε * ε)) : s ≤ ln (1 + ε) := by
  have tausend := alsK_pos (K := K) e (show 0 < 1000 by decide)
  obtain ⟨T, hT⟩ := hK (1000 : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
    rwa [show (alsK 1000 : K) = 0 from h0] at tausend))
  have T0 : 0 ≤ T := kehrwert_nonneg tausend hT
  have ee := mul_le_left h0 h1
  rw [CommRing.mul_one] at ee
  have s0 : 0 ≤ s := by
    apply le_of_mul_le tausend
    refine le_aus (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 502) (sub_nonneg.2 ee))
      (mul_nonneg (zahl_nonneg (K := K) 498) h0)) ?_
    show 1000 * s - 1000 * 0 = 502 * (ε - ε * ε) + 498 * ε
    rw [hs]; clear hs hT ee; grind +ring
  have s1 : s ≤ 1 := by
    apply le_of_mul_le tausend
    refine le_aus (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 1000) (sub_nonneg.2 h1))
      (mul_nonneg (zahl_nonneg (K := K) 502) (quadrat ε))) ?_
    show 1000 * 1 - 1000 * s = 1000 * (1 - ε) + 502 * (ε * ε)
    rw [hs]; clear hs hT ee; grind +ring
  have T1 : 2 * T ≤ 1 := by
    rw [← hT]
    refine le_aus (mul_nonneg (zahl_nonneg (K := K) 998) T0) ?_
    show 1000 * T - 2 * T = 998 * T
    clear hs hT ee; grind +ring
  have x0 := mul_nonneg s0 T0
  have xT : s * T ≤ T := by
    have := mul_le_right T0 s1
    rwa [CommRing.one_mul] at this
  have x1 : s * T < 1 := by
    rcases le_or_lt 1 (s * T) with h2 | h2
    · exfalso
      have h3 := le_trans (mul_le_left (zahl_nonneg (K := K) 2) (le_trans h2 xT)) T1
      have h4 : (1 : K) ≤ 0 := le_aus (sub_nonneg.2 h3) (by
        show (0 : K) - 1 = 1 - 2 * 1
        clear hs hT ee; grind +ring)
      exact not_lt_of_le h4 (one_pos e)
    · exact h2
  -- (1 + ε)(1 − s/1000)¹⁰⁰⁰ ≥ 1
  have h2 := Potenz_kubisch x0 (le_of_lt x1) 1000
  have h3 : 1 ≤ (1 + ε) * (1 - s * T) ^ 1000 := by
    have p6 := alsK_pos (K := K) e (show 0 < 6 by decide)
    apply le_of_mul_le p6
    have h4 := mul_le_left (add_nonneg one_nonneg h0) h2
    refine le_trans ?_ (le_trans h4 (le_aus (le_refl 0) ?_))
    · -- 10¹⁵-fach
      apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 1000000000000000 by decide))
      have e1 : (6 : K) - 6 * (alsK 1000 * (s * T)) + 3 * (alsK 1000 * (alsK 1000 - 1) * (s * T * (s * T))) -
          alsK 1000 * (alsK 1000 - 1) * (alsK 1000 - 2) * (s * T * (s * T) * (s * T)) =
          6 - 6 * s + 3 * (s * s * (1 - T)) - s * s * s * ((1 - T) * (1 - 2 * T)) := by
        show (6 : K) - 6 * (1000 * (s * T)) + 3 * (1000 * (1000 - 1) * (s * T * (s * T))) -
          1000 * (1000 - 1) * (1000 - 2) * (s * T * (s * T) * (s * T)) = _
        have : (6 : K) - 6 * (1000 * (s * T)) + 3 * (1000 * (1000 - 1) * (s * T * (s * T))) -
          1000 * (1000 - 1) * (1000 - 2) * (s * T * (s * T) * (s * T)) =
          6 - 6 * (s * (1000 * T)) + 3 * (s * s * ((1000 * T) * (1000 * T - T))) -
            s * s * s * ((1000 * T) * (1000 * T - T) * (1000 * T - 2 * T)) := by
          clear hs hT ee h2 h4; grind +ring
        rw [this, hT]; clear hs hT ee h2 h4 this; grind +ring
      rw [e1]
      have e2 : (alsK 1000000000000000 : K) * ((1 + ε) * (6 - 6 * s + 3 * (s * s * (1 - T)) -
          s * s * s * ((1 - T) * (1 - 2 * T)))) =
          (1 + ε) * (6000000000000000 - 6000000000000 * (1000 * s) +
            1000000 * (3000 - 3 * (1000 * T)) * (1000 * s * (1000 * s)) -
            (1000000 - 3000 * (1000 * T) + 2 * (1000 * T) * (1000 * T)) * (1000 * s * (1000 * s) * (1000 * s))) := by
        show (1000000000000000 : K) * _ = _
        clear hs hT ee h2 h4 e1; grind +ring
      rw [e2, hT, hs]
      have q1 := mul_nonneg (mul_nonneg (mul_nonneg h0 h0) h0) (add_nonneg
        (mul_nonneg (zahl_nonneg (K := K) 1749249000000000) (sub_nonneg.2 h1)) (zahl_nonneg (K := K) 253761000000000))
      have q2 := mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg h0 h0) h0) (mul_nonneg h0 h0)) (add_nonneg
        (mul_nonneg (zahl_nonneg (K := K) 627618733035984) (sub_nonneg.2 h1)) (add_nonneg
          (zahl_nonneg (K := K) 875376790940016) (mul_nonneg (zahl_nonneg (K := K) 126126742988016) (mul_nonneg h0 h0))))
      have q3 := mul_nonneg (zahl_nonneg (K := K) 9000000000000) (mul_nonneg h0 h0)
      refine le_aus (add_nonneg (add_nonneg q1 q2) q3) ?_
      show _ - (1000000000000000 : K) * (6 * 1) = ε * ε * ε * (1749249000000000 * (1 - ε) + 253761000000000) +
        ε * ε * ε * (ε * ε) * (627618733035984 * (1 - ε) + (875376790940016 + 126126742988016 * (ε * ε))) +
        9000000000000 * (ε * ε)
      clear hs hT ee h2 h4 e1 e2 q1 q2 q3; grind +ring
    · show 6 * ((1 + ε) * (1 - s * T) ^ 1000) - (1 + ε) * (6 * (1 - s * T) ^ 1000) = 0
      generalize (1 - s * T) ^ 1000 = y
      clear hs hT ee h2 h4; grind +ring
  -- 0 = ln 1 ≤ ln(1 + ε) + 1000·ln(1 − s/1000) ≤ ln(1 + ε) − s
  have y0 := sub_pos.2 x1
  have ep : 0 < 1 + ε := lt_of_lt_of_le (one_pos e) (le_aus h0 (by clear hs hT ee h2 h3; grind +ring))
  have h5 := h.waechst hK (one_pos e) h3
  rw [h.eins e, h.mal _ _ ep (pow_pos e y0 1000), h.pot e y0] at h5
  have h6 := mul_le_left (zahl_nonneg (K := K) 1000) (h.tangente _ y0)
  refine le_aus (add_nonneg (sub_nonneg.2 h5) (sub_nonneg.2 h6)) ?_
  have e3 : (alsK 1000 : K) * (1 - s * T - 1) = -s := by
    show (1000 : K) * (1 - s * T - 1) = -s
    have : (1000 : K) * (1 - s * T - 1) = -(s * (1000 * T)) := by clear hs hT ee h2 h3 h5 h6; grind +ring
    rw [this, hT, CommRing.mul_one]
  rw [e3]
  generalize ln (1 + ε) = a
  generalize alsK 1000 * ln (1 - s * T) = b
  clear hs hT ee h2 h3 h5 h6 e3; grind +ring

/-- Von oben: ln(1 + u) ≤ u − 0,48·u² für 0 ≤ u ≤ 0,024. s steht für u − 0,48·u². -/
theorem ln_oben (hK : Kehrwerte K) (e : (1 : K) ≠ 0) {ln : K → K} (h : Logarithmus ln) {u s : K} (h0 : 0 ≤ u)
    (h1 : 1000 * u ≤ 24) (hs : 100 * s = 100 * u - 48 * (u * u)) : ln (1 + u) ≤ s := by
  have tausend := alsK_pos (K := K) e (show 0 < 1000 by decide)
  obtain ⟨T, hT⟩ := hK (1000 : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
    rwa [show (alsK 1000 : K) = 0 from h0] at tausend))
  have T0 : 0 ≤ T := kehrwert_nonneg tausend hT
  -- 500 − 240u ≥ 494
  have h494 : (494 : K) ≤ 500 - 240 * u := by
    apply le_of_mul_le tausend
    refine le_aus (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 240) (sub_nonneg.2 h1)) (zahl_nonneg (K := K) 240)) ?_
    show 1000 * (500 - 240 * u) - 1000 * 494 = 240 * (24 - 1000 * u) + 240
    clear hs hT h1; grind +ring
  have es : 500 * s = u * (500 - 240 * u) := by
    have : (500 : K) * s = 5 * (100 * s) := by clear hs hT h1 h494; grind +ring
    rw [this, hs]; clear hs hT h1 h494 this; grind +ring
  have s0 : 0 ≤ s := by
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 500 by decide))
    show 500 * 0 ≤ 500 * s
    rw [es, CommRing.mul_zero]
    exact mul_nonneg h0 (le_trans (zahl_nonneg (K := K) 494) h494)
  -- 1 + u ≤ (1 + s/1000)¹⁰⁰⁰
  have h2 := Potenz_quadratisch (mul_nonneg s0 T0) 1000
  have h3 : 1 + u ≤ (1 + s * T) ^ 1000 := by
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 2 by decide))
    refine le_trans ?_ h2
    have e1 : (2 : K) + 2 * (alsK 1000 * (s * T)) + alsK 1000 * (alsK 1000 - 1) * (s * T * (s * T)) =
        2 + 2 * s + s * s * (1 - T) := by
      show (2 : K) + 2 * (1000 * (s * T)) + 1000 * (1000 - 1) * (s * T * (s * T)) = _
      have : (2 : K) + 2 * (1000 * (s * T)) + 1000 * (1000 - 1) * (s * T * (s * T)) =
          2 + 2 * (s * (1000 * T)) + s * s * ((1000 * T) * (1000 * T - T)) := by
        clear hs hT h1 h494 es h2; grind +ring
      rw [this, hT]; clear hs hT h1 h494 es h2 this; grind +ring
    rw [e1]
    -- 250000-fach: u²((500 − 240u)²(1 − T) − 240000) ≥ 0
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 250000 by decide))
    have T1 : 0 ≤ 1 - T := by
      apply sub_nonneg.2
      rw [← hT]
      refine le_aus (mul_nonneg (zahl_nonneg (K := K) 999) T0) ?_
      show 1000 * T - T = 999 * T
      clear hs hT h1 h494 es h2 e1; grind +ring
    have h4 := mul_le_right T1 (mul_le (zahl_nonneg (K := K) 494) h494 (zahl_nonneg (K := K) 494) h494)
    have h5 : (240000 : K) ≤ (500 - 240 * u) * (500 - 240 * u) * (1 - T) := by
      refine le_trans (le_aus (mul_nonneg (zahl_nonneg (K := K) 3791964) T0) ?_) h4
      show (494 : K) * 494 * (1 - T) - 240000 = 3791964 * T
      have : (494 : K) * 494 * (1 - T) - 240000 = 4036 * 1 - 244036 * T := by clear hs hT h1 h494 es h2 e1 h4; grind +ring
      rw [this, ← hT]; clear hs hT h1 h494 es h2 e1 h4 this; grind +ring
    refine le_aus (mul_nonneg (quadrat u) (sub_nonneg.2 h5)) ?_
    show 250000 * (2 + 2 * s + s * s * (1 - T)) - 250000 * (2 * (1 + u)) = _
    have e3 : (250000 : K) * (2 + 2 * s + s * s * (1 - T)) =
        500000 + 1000 * (500 * s) + 500 * s * (500 * s) * (1 - T) := by
      clear hs hT h1 h494 es h2 e1 h4 h5; grind +ring
    rw [e3, es]
    clear hs hT h1 h494 es h2 e1 h4 h5 e3; grind +ring
  have y0 : 0 < 1 + s * T := lt_of_lt_of_le (one_pos e) (le_aus (mul_nonneg s0 T0) (by
    clear hs hT h1 h494 es h2 h3; grind +ring))
  have up : 0 < 1 + u := lt_of_lt_of_le (one_pos e) (le_aus h0 (by clear hs hT h1 h494 es h2 h3; grind +ring))
  have h5 := h.waechst hK up h3
  rw [h.pot e y0] at h5
  have h6 := mul_le_left (zahl_nonneg (K := K) 1000) (h.tangente _ y0)
  refine le_trans h5 (le_trans h6 (le_aus (le_refl 0) ?_))
  show s - 1000 * (1 + s * T - 1) = 0
  have : s - 1000 * (1 + s * T - 1) = s - s * (1000 * T) := by clear hs hT h1 h494 es h2 h3 h5 h6; grind +ring
  rw [this, hT, CommRing.mul_one, CommRing.sub_self]

end

section
open FfgftPilot.Ordnung FfgftPilot.Dok425
variable {K : Type} [CommRing K] [Geordnet K]

/-- ((1 + s)(1 + s²))² ≤ 1 + 2,2·s für 0 ≤ s ≤ 0,06. r steht für 2,2·s. -/
theorem Zuwachs_grob (e : (1 : K) ≠ 0) {s r : K} (h0 : 0 ≤ s) (h1 : 100 * s ≤ 6) (hr : 10 * r = 22 * s) :
    (1 + s) * (1 + s * s) * ((1 + s) * (1 + s * s)) ≤ 1 + r := by
  apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 1000 by decide))
  have a := sub_nonneg.2 h1
  have h2 : 0 ≤ (6 - 100 * s) * (s * (33 + s * (42 + s * (32 + s * (21 + s * 10))))) +
      s * (2 + s * (48 + s * (8 + s * (74 + s * 40)))) := by nichtneg
  refine le_aus h2 ?_
  show 1000 * (1 + r) - 1000 * ((1 + s) * (1 + s * s) * ((1 + s) * (1 + s * s))) = _
  have : (1000 : K) * (1 + r) = 1000 + 100 * (10 * r) := by clear hr h1 a h2; grind +ring
  rw [this, hr]
  clear hr h1 a h2 this; grind +ring

/-- ln Z erfüllt, was Satz 6 von F verlangt, wenn Z eine Zustandssumme wie in Dok. 425 ist. Für Seiten der Länge
    0 ist dort nichts verlangt; gebraucht werden nur die beiden Tauschregeln für Z. -/
theorem LnZ_gilt (hK : Kehrwerte K) (e : (1 : K) ≠ 0) {ln : K → K} (h : Logarithmus ln) (S : Zustandssumme K) :
    LnZ (fun a b c d => ln (S.Z a b c d)) ∧ (∀ t s₁ s₂ s₃, 0 < t → 0 < S.Z t s₁ s₂ s₃) ∧
    ∀ (Y : K) (t s₁ s₂ s₃ : Nat), 0 < t → 0 < Y →
      S.Z t s₁ s₂ s₃ * S.Z t s₁ s₂ s₃ ≤ Y * S.Z (2 * t) s₁ s₂ s₃ →
      D (fun s => 2 * s) (fun a b c d => ln (S.Z a b c d)) t s₁ s₂ s₃ ≤ ln Y := by
  have pos : ∀ t s₁ s₂ s₃, 0 < t → 0 < S.Z t s₁ s₂ s₃ := by
    intro t s₁ s₂ s₃ ht
    rw [S.summe t _ _ _ ht]
    refine Geordnet.mal _ _ (pow_pos e (S.vak_pos _ _ _) t) (lt_of_lt_of_le (one_pos e)
      (le_aus (S.R_nonneg t s₁ s₂ s₃ ht) ?_))
    generalize S.R t s₁ s₂ s₃ = a
    grind +ring
  have zweimal : ∀ a : K, 0 < a → ln (a * a) = 2 * ln a := by
    intro a ha
    rw [h.mal _ _ ha ha]
    generalize ln a = b
    grind +ring
  refine ⟨⟨fun a b c d => by rw [S.tausch a b], fun a b c d => by rw [S.reihum a b c d], ?_⟩, pos, ?_⟩
  · intro t s₁ s₂ s₃ ht
    -- Z(2t) ≤ Z(t)²
    have h1 : S.Z (2 * t) s₁ s₂ s₃ ≤ S.Z t s₁ s₂ s₃ * S.Z t s₁ s₂ s₃ := by
      rw [S.summe t _ _ _ ht, S.summe (2 * t) _ _ _ (by omega), Nat.two_mul t, CommRing.pow_add,
        ← Nat.two_mul t]
      have hv := pow_nonneg (le_of_lt (S.vak_pos s₁ s₂ s₃)) t
      have r0 := S.R_nonneg t s₁ s₂ s₃ ht
      have r1 := S.R_doppelt t s₁ s₂ s₃ ht
      generalize S.vak s₁ s₂ s₃ ^ t = v at *
      generalize S.R t s₁ s₂ s₃ = a at *
      generalize S.R (2 * t) s₁ s₂ s₃ = b at *
      refine le_aus (mul_nonneg (quadrat v) (add_nonneg (sub_nonneg.2 r1) (mul_nonneg (zahl_nonneg (K := K) 2) r0))) ?_
      show _ = v * v * (a * a - b + 2 * a)
      clear hv r0 r1; grind +ring
    have h2 := h.waechst hK (pos (2 * t) s₁ s₂ s₃ (by omega)) h1
    rw [zweimal _ (pos t s₁ s₂ s₃ ht)] at h2
    exact sub_nonneg.2 h2
  · intro Y t s₁ s₂ s₃ ht hY h1
    have h2 := h.waechst hK (Geordnet.mal _ _ (pos t s₁ s₂ s₃ ht) (pos t s₁ s₂ s₃ ht)) h1
    rw [zweimal _ (pos t s₁ s₂ s₃ ht), h.mal _ _ hY (pos (2 * t) s₁ s₂ s₃ (by omega))] at h2
    refine le_aus (sub_nonneg.2 h2) ?_
    show ln Y - (2 * ln (S.Z t s₁ s₂ s₃) - ln (S.Z (2 * t) s₁ s₂ s₃)) = _
    generalize ln (S.Z t s₁ s₂ s₃) = a
    generalize ln (S.Z (2 * t) s₁ s₂ s₃) = b
    generalize ln Y = c
    clear h1 h2 hY; grind +ring

/-- Dok. 425, Satz 1, Schritte 2 bis 4, für ln Z: Mit der Schwelle x* = 0,0231 ist `Schranke425` erfüllt. -/
theorem Schranke425_gilt (hK : Kehrwerte K) (e : (1 : K) ≠ 0) {ln : K → K} (h : Logarithmus ln)
    (S : Zustandssumme K) {xs : K} (hxs : 10000 * xs = 231) :
    Schranke425 (fun a b c d => ln (S.Z a b c d)) xs := by
  intro t ht hx
  obtain ⟨hF, pos, Dln⟩ := LnZ_gilt hK e h S
  have hT := alsK_pos (K := K) e (show 0 < 100000 by decide)
  obtain ⟨i, hi⟩ := hK (100000 : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
    rwa [show (alsK 100000 : K) = 0 from h0] at hT))
  have hi0 : 0 ≤ i := kehrwert_nonneg hT hi
  have xs0 : 0 ≤ xs := le_of_mul_le (alsK_pos (K := K) e (show 0 < 10000 by decide)) (by
    show 10000 * 0 ≤ 10000 * xs
    rw [hxs, CommRing.mul_zero]; exact zahl_nonneg 231)
  -- 1 + ε = Z(t)²/Z(2t), also x = ln(1 + ε)
  have p1 := pos t (2 * t) (2 * t) (2 * t) ht
  have p2 := pos (2 * t) (2 * t) (2 * t) (2 * t) (by omega)
  obtain ⟨j, hj⟩ := hK _ (fun h0 => Geordnet.nicht_selbst (0 : K) (by rwa [h0] at p2) :
    S.Z (2 * t) (2 * t) (2 * t) (2 * t) ≠ 0)
  have j0 := kehrwert_nonneg p2 hj
  have hD0 := hF.D_nonneg t (2 * t) (2 * t) (2 * t) ht
  obtain ⟨ε, hε⟩ : ∃ ε, ε = S.Z t (2 * t) (2 * t) (2 * t) * S.Z t (2 * t) (2 * t) (2 * t) * j - 1 := ⟨_, rfl⟩
  have hE : (1 + ε) * S.Z (2 * t) (2 * t) (2 * t) (2 * t) =
      S.Z t (2 * t) (2 * t) (2 * t) * S.Z t (2 * t) (2 * t) (2 * t) := by
    rw [hε]
    have : (1 + (S.Z t (2 * t) (2 * t) (2 * t) * S.Z t (2 * t) (2 * t) (2 * t) * j - 1)) *
        S.Z (2 * t) (2 * t) (2 * t) (2 * t) = S.Z t (2 * t) (2 * t) (2 * t) * S.Z t (2 * t) (2 * t) (2 * t) *
          (S.Z (2 * t) (2 * t) (2 * t) (2 * t) * j) := by
      generalize S.Z t (2 * t) (2 * t) (2 * t) = a
      generalize S.Z (2 * t) (2 * t) (2 * t) (2 * t) = b
      clear hi hj hx hxs hD0 hε; grind +ring
    rw [this, hj, CommRing.mul_one]
  have hU : S.Ueberschuss ε t (2 * t) (2 * t) (2 * t) := by
    show _ ≤ _
    rw [hE]; exact le_refl _
  have Epos : 0 < 1 + ε := by
    rcases le_or_lt (1 + ε) 0 with h1 | h1
    · exfalso
      have h2 := mul_le_right (le_of_lt p2) h1
      rw [hE, CommRing.zero_mul] at h2
      exact not_lt_of_le h2 (Geordnet.mal _ _ p1 p1)
    · exact h1
  have hxε : xL (fun a b c d => ln (S.Z a b c d)) t = ln (1 + ε) := by
    have h1 := h.mal _ _ Epos p2
    rw [hE, h.mal _ _ p1 p1] at h1
    show 2 * ln (S.Z t (2 * t) (2 * t) (2 * t)) - ln (S.Z (2 * t) (2 * t) (2 * t) (2 * t)) = _
    generalize ln (S.Z t (2 * t) (2 * t) (2 * t)) = a at *
    generalize ln (S.Z (2 * t) (2 * t) (2 * t) (2 * t)) = b at *
    generalize ln (1 + ε) = c at *
    clear hi hj hx hxs hD0 hε hE; grind +ring
  have ε0 : 0 ≤ ε := by
    -- (1 + R)² ≥ 1 + R(2t)
    have h1 : 1 * S.Z (2 * t) (2 * t) (2 * t) (2 * t) ≤ (1 + ε) * S.Z (2 * t) (2 * t) (2 * t) (2 * t) := by
      rw [hE, CommRing.one_mul, S.summe t _ _ _ ht, S.summe (2 * t) _ _ _ (by omega), Nat.two_mul t,
        CommRing.pow_add, ← Nat.two_mul t]
      have r0 := S.R_nonneg t (2 * t) (2 * t) (2 * t) ht
      have r1 := S.R_doppelt t (2 * t) (2 * t) (2 * t) ht
      generalize S.vak (2 * t) (2 * t) (2 * t) ^ t = v at *
      generalize S.R t (2 * t) (2 * t) (2 * t) = a at *
      generalize S.R (2 * t) (2 * t) (2 * t) (2 * t) = b at *
      refine le_aus (mul_nonneg (quadrat v) (add_nonneg (sub_nonneg.2 r1) (mul_nonneg (zahl_nonneg (K := K) 2) r0))) ?_
      show _ = v * v * (a * a - b + 2 * a)
      clear hi hj hx hxs hD0 hε hE r0 r1 hxε hU; grind +ring
    rw [CommRing.mul_comm 1, CommRing.mul_comm (1 + ε)] at h1
    have h2 := le_of_mul_le p2 h1
    refine le_aus (sub_nonneg.2 h2) ?_
    clear hi hj hx hxs hD0 hε hE h1 h2 hxε hU; grind +ring
  rw [hxε] at hx ⊢
  -- ε < 0,02339, sonst wäre x > 0,0231
  have tausend := alsK_pos (K := K) e (show 0 < 1000 by decide)
  have ε1 : 100000 * ε < 2339 := by
    rcases le_or_lt 2339 (100000 * ε) with h1 | h1
    · exfalso
      obtain ⟨ε₀, hε₀⟩ : ∃ ε₀ : K, 100000 * ε₀ = 2339 := ⟨2339 * i, by
        have : (100000 : K) * (2339 * i) = 2339 * (100000 * i) := by clear hi hj hx hxs hD0 hε hE hxε hU h1; grind +ring
        rw [this, hi, CommRing.mul_one]⟩
      have ε00 : 0 ≤ ε₀ := le_of_mul_le hT (by
        show 100000 * 0 ≤ 100000 * ε₀
        rw [hε₀, CommRing.mul_zero]; exact zahl_nonneg 2339)
      have ε01 : ε₀ ≤ 1 := le_of_mul_le hT (by
        show 100000 * ε₀ ≤ 100000 * 1
        rw [hε₀, CommRing.mul_one]; exact zahl_le (K := K) (show 2339 ≤ 100000 by decide))
      obtain ⟨s, hs⟩ : ∃ s : K, 1000 * s = 1000 * ε₀ - 502 * (ε₀ * ε₀) := ⟨(1000 * ε₀ - 502 * (ε₀ * ε₀)) * (100 * i), by
        have : (1000 : K) * ((1000 * ε₀ - 502 * (ε₀ * ε₀)) * (100 * i)) = (1000 * ε₀ - 502 * (ε₀ * ε₀)) * (100000 * i) := by
          clear hi hj hx hxs hD0 hε hE hxε hU h1 hε₀; grind +ring
        rw [this, hi, CommRing.mul_one]⟩
      have h2 := ln_unten hK e h ε00 ε01 hs
      have h3 : ε₀ ≤ ε := le_of_mul_le hT (by
        show 100000 * ε₀ ≤ 100000 * ε
        rwa [hε₀])
      have h4 := h.waechst hK (lt_of_lt_of_le (one_pos e) (le_aus ε00 (by
        clear hi hj hx hxs hD0 hε hE hxε hU h1 hε₀ hs h2; grind +ring)) : 0 < 1 + ε₀) (add_le (le_refl 1) h3)
      have h5 := le_trans h2 (le_trans h4 hx)
      -- 10¹³·s = 231153597658 > 10¹³·x*
      have h6 := mul_le_left (zahl_nonneg (K := K) 10000000000000) h5
      have e1 : (alsK 10000000000000 : K) * s = alsK 231153597658 := by
        show (10000000000000 : K) * s = 231153597658
        have : (10000000000000 : K) * s = 10000000000 * (1000 * s) := by
          clear hi hj hx hxs hD0 hε hE hxε hU h1 hε₀ hs h2 h5 h6; grind +ring
        rw [this, hs]
        have : (10000000000 : K) * (1000 * ε₀ - 502 * (ε₀ * ε₀)) =
            100000000 * (100000 * ε₀) - 502 * (100000 * ε₀ * (100000 * ε₀)) := by
          clear hi hj hx hxs hD0 hε hE hxε hU h1 hε₀ hs h2 h5 h6 this; grind +ring
        rw [this, hε₀]
        clear hi hj hx hxs hD0 hε hE hxε hU h1 hε₀ hs h2 h5 h6 this; grind +ring
      have e2 : (alsK 10000000000000 : K) * xs = alsK 231000000000 := by
        show (10000000000000 : K) * xs = 231000000000
        have : (10000000000000 : K) * xs = 1000000000 * (10000 * xs) := by
          clear hi hj hx hxs hD0 hε hE hxε hU h1 hε₀ hs h2 h5 h6 e1; grind +ring
        rw [this, hxs]
        clear hi hj hx hxs hD0 hε hE hxε hU h1 hε₀ hs h2 h5 h6 this e1; grind +ring
      rw [e1, e2] at h6
      have h7 := Geordnet.plus _ _ (alsK 231000000000 : K) (alsK_pos (K := K) e (show 0 < 153597658 by decide))
      rw [CommRing.zero_add, show (alsK 153597658 : K) + alsK 231000000000 = alsK 231153597658 from
        (CommRing.ofNat_add 153597658 231000000000).symm] at h7
      exact not_lt_of_le h6 h7
    · exact h1
  have a0 := sub_nonneg.2 (le_of_lt ε1)
  have ε2 : ε ≤ 1 := le_of_mul_le hT (by
    show 100000 * ε ≤ 100000 * 1
    rw [CommRing.mul_one]
    exact le_trans (le_of_lt ε1) (zahl_le (K := K) (show 2339 ≤ 100000 by decide)))
  -- s = ε − 0,502·ε² ≤ x
  obtain ⟨s, hs⟩ : ∃ s : K, 1000 * s = 1000 * ε - 502 * (ε * ε) := ⟨(1000 * ε - 502 * (ε * ε)) * (100 * i), by
    have : (1000 : K) * ((1000 * ε - 502 * (ε * ε)) * (100 * i)) = (1000 * ε - 502 * (ε * ε)) * (100000 * i) := by
      clear hi hj hx hxs hD0 hε hE hxε hU a0; grind +ring
    rw [this, hi, CommRing.mul_one]⟩
  have sx := ln_unten hK e h ε0 ε2 hs
  generalize ln (1 + ε) = x at *
  clear hε hE hxε hD0 hx
  -- s ≥ 0,9·ε
  have s9 : 9 * ε ≤ 10 * s := by
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 10000 by decide))
    refine le_aus (add_nonneg (mul_nonneg (mul_nonneg (zahl_nonneg (K := K) 1) ε0) a0)
      (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 7661) ε0) (mul_nonneg (zahl_nonneg (K := K) 49800) (mul_nonneg ε0 ε0)))) ?_
    show 10000 * (10 * s) - 10000 * (9 * ε) = 1 * ε * (2339 - 100000 * ε) + (7661 * ε + 49800 * (ε * ε))
    have : (10000 : K) * (10 * s) = 100 * (1000 * s) := by clear hi hj hxs hU a0 hs; grind +ring
    rw [this, hs]; clear hi hj hxs hU a0 hs this; grind +ring
  have s0 : 0 ≤ s := le_of_mul_le (alsK_pos (K := K) e (show 0 < 10 by decide)) (by
    show 10 * 0 ≤ 10 * s
    rw [CommRing.mul_zero]
    exact le_trans (mul_nonneg (zahl_nonneg (K := K) 9) ε0) s9)
  have ss : s * s ≤ x * x := mul_le s0 sx s0 sx
  have two : ∀ n : Nat, 2 * n ≤ 2 * (2 * n) ∧ 2 * (2 * n) ≤ 4 * n := fun n => by omega
  -- wiegen die übrigen Zustände zur Zeit t höchstens 2,5·ε, so ist D(2t|·)·x* ≤ s²
  have grob : ∀ s₁ s₂ s₃, 2 * S.R t s₁ s₂ s₃ ≤ 5 * ε →
      D (fun s => 2 * s) (fun a b c d => ln (S.Z a b c d)) (2 * t) s₁ s₂ s₃ * xs ≤ x * x := by
    intro s₁ s₂ s₃ hR
    have r0 := S.R_nonneg t s₁ s₂ s₃ ht
    have h1 := S.Zeitseite _ t s₁ s₂ s₃ ht (le_refl _)
    generalize S.R t s₁ s₂ s₃ = a at *
    have q0 : 0 < 1 + a * a := lt_of_lt_of_le (one_pos e) (le_aus (quadrat a) (by
      clear hi hj hxs hU a0 hs h1 hR; grind +ring))
    have h2 := Dln _ (2 * t) s₁ s₂ s₃ (by omega) (Geordnet.mal _ _ q0 q0) h1
    rw [h.mal _ _ q0 q0] at h2
    have h3 := h.tangente _ q0
    have h4 := le_trans h2 (add_le h3 h3)
    have h5 := mul_le_right xs0 h4
    refine le_trans h5 (le_trans ?_ ss)
    -- 2a²·x* ≤ 12,5·ε²·0,0231 ≤ 0,81·ε² ≤ s²
    have h6 := mul_le (mul_nonneg (zahl_nonneg (K := K) 2) r0) hR (mul_nonneg (zahl_nonneg (K := K) 2) r0) hR
    have h7 := mul_le (mul_nonneg (zahl_nonneg (K := K) 9) ε0) s9 (mul_nonneg (zahl_nonneg (K := K) 9) ε0) s9
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 20000 by decide))
    have h8 := mul_le_left (zahl_nonneg (K := K) 231) h6
    have h9 := mul_le_left (zahl_nonneg (K := K) 200) h7
    refine le_trans (le_trans (le_aus (le_refl 0) ?_) h8) (le_trans (le_aus (mul_nonneg (zahl_nonneg (K := K) 10425)
      (mul_nonneg ε0 ε0)) ?_) (le_trans h9 (le_aus (le_refl 0) ?_)))
    · show 231 * (2 * a * (2 * a)) - 20000 * ((1 + a * a - 1 + (1 + a * a - 1)) * xs) = 0
      have : (20000 : K) * ((1 + a * a - 1 + (1 + a * a - 1)) * xs) = 4 * (a * a) * (10000 * xs) := by
        clear hi hj hxs hU a0 hs h1 hR h2 h3 h4 h5 h6 h7 h8 h9; grind +ring
      rw [this, hxs]; clear hi hj hxs hU a0 hs h1 hR h2 h3 h4 h5 h6 h7 h8 h9 this; grind +ring
    · show 200 * (9 * ε * (9 * ε)) - 231 * (5 * ε * (5 * ε)) = 10425 * (ε * ε)
      clear hi hj hxs hU a0 hs h1 hR h2 h3 h4 h5 h6 h7 h8 h9; grind +ring
    · show 20000 * (s * s) - 200 * (10 * s * (10 * s)) = 0
      clear hi hj hxs hU a0 hs h1 hR h2 h3 h4 h5 h6 h7 h8 h9; grind +ring
  -- r₁ = 2,2·ε und r₂ = 2,2·r₁
  have r1ex : ∀ y : K, ∃ r : K, 10 * r = 22 * y := fun y => ⟨22 * y * (10000 * i), by
    have : (10 : K) * (22 * y * (10000 * i)) = 22 * y * (100000 * i) := by clear hi hj hxs hU a0 hs; grind +ring
    rw [this, hi, CommRing.mul_one]⟩
  obtain ⟨r₁, hr₁⟩ := r1ex ε
  obtain ⟨r₂, hr₂⟩ := r1ex r₁
  have r10 : 0 ≤ r₁ := le_of_mul_le (alsK_pos (K := K) e (show 0 < 10 by decide)) (by
    show 10 * 0 ≤ 10 * r₁
    rw [hr₁, CommRing.mul_zero]; exact mul_nonneg (zahl_nonneg 22) ε0)
  have r20 : 0 ≤ r₂ := le_of_mul_le (alsK_pos (K := K) e (show 0 < 10 by decide)) (by
    show 10 * 0 ≤ 10 * r₂
    rw [hr₂, CommRing.mul_zero]; exact mul_nonneg (zahl_nonneg 22) r10)
  have εk : 100 * ε ≤ 6 := by
    apply le_of_mul_le tausend
    refine le_aus (add_nonneg a0 (zahl_nonneg (K := K) 3661)) ?_
    show 1000 * 6 - 1000 * (100 * ε) = 2339 - 100000 * ε + 3661
    clear hi hj hxs hU a0 hs; grind +ring
  have r1k : 100 * r₁ ≤ 6 := by
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 10000 by decide))
    refine le_aus (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 22) a0) (zahl_nonneg (K := K) 8542)) ?_
    show 10000 * 6 - 10000 * (100 * r₁) = 22 * (2339 - 100000 * ε) + 8542
    have : (10000 : K) * (100 * r₁) = 100000 * (10 * r₁) := by clear hi hj hxs hU a0 hs hr₁ hr₂; grind +ring
    rw [this, hr₁]; clear hi hj hxs hU a0 hs hr₁ hr₂ this; grind +ring
  have Z0 : ∀ a b c d, 0 < a → 0 ≤ S.Z a b c d := fun a b c d ha => le_of_lt (pos a b c d ha)
  -- die drei Kästen (t; 2t, 2t, 2t), (t; 4t, 2t, 2t) und (t; 4t, 4t, 2t)
  have R1 := (S.Schritt1 e ε ε0 t _ _ _ ht hU).1
  have hU2 : S.Ueberschuss r₁ t (2 * (2 * t)) (2 * t) (2 * t) :=
    le_trans (S.Raumseite e ε ε ε0 t (2 * (2 * t)) _ _ ht (two t).1 (two t).2 hU R1)
      (mul_le_right (Z0 _ _ _ _ (by omega)) (Zuwachs_grob e ε0 εk hr₁))
  have R2 := (S.Schritt1 e r₁ r10 t _ _ _ ht hU2).1
  have hU2' : S.Ueberschuss r₁ t (2 * t) (2 * t) (2 * (2 * t)) := by
    show S.Z t (2 * t) (2 * t) (2 * (2 * t)) * S.Z t (2 * t) (2 * t) (2 * (2 * t)) ≤
      (1 + r₁) * S.Z (2 * t) (2 * t) (2 * t) (2 * (2 * t))
    rw [← S.reihum t (2 * (2 * t)) (2 * t) (2 * t), ← S.reihum (2 * t) (2 * (2 * t)) (2 * t) (2 * t)]
    exact hU2
  have hU3' : S.Ueberschuss r₂ t (2 * (2 * t)) (2 * t) (2 * (2 * t)) :=
    le_trans (S.Raumseite e r₁ r₁ r10 t (2 * (2 * t)) _ _ ht (two t).1 (two t).2 hU2'
      (S.Schritt1 e r₁ r10 t _ _ _ ht hU2').1) (mul_le_right (Z0 _ _ _ _ (by omega)) (Zuwachs_grob e r10 r1k hr₂))
  have hU3 : S.Ueberschuss r₂ t (2 * (2 * t)) (2 * (2 * t)) (2 * t) := by
    show S.Z t (2 * (2 * t)) (2 * (2 * t)) (2 * t) * S.Z t (2 * (2 * t)) (2 * (2 * t)) (2 * t) ≤
      (1 + r₂) * S.Z (2 * t) (2 * (2 * t)) (2 * (2 * t)) (2 * t)
    rw [S.reihum t (2 * (2 * t)) (2 * (2 * t)) (2 * t), S.reihum (2 * t) (2 * (2 * t)) (2 * (2 * t)) (2 * t)]
    exact hU3'
  obtain ⟨R3, R3'⟩ := S.Schritt1 e r₂ r20 t _ _ _ ht hU3
  have R30 := S.R_nonneg t (2 * (2 * t)) (2 * (2 * t)) (2 * t) ht
  -- 100·r₂ = 484·ε ≤ 12
  have er2 : 100 * r₂ = 484 * ε := by
    have : (100 : K) * r₂ = 10 * (10 * r₂) := by clear hi hj hxs hU a0 hs hr₁ hr₂; grind +ring
    rw [this, hr₂]
    have : (10 : K) * (22 * r₁) = 22 * (10 * r₁) := by clear hi hj hxs hU a0 hs hr₁ hr₂ this; grind +ring
    rw [this, hr₁]; clear hi hj hxs hU a0 hs hr₁ hr₂ this; grind +ring
  have r2k : 100 * r₂ ≤ 12 := by
    rw [er2]
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 100000 by decide))
    refine le_aus (add_nonneg (mul_nonneg (zahl_nonneg (K := K) 484) a0) (zahl_nonneg (K := K) 67924)) ?_
    show 100000 * 12 - 100000 * (484 * ε) = 484 * (2339 - 100000 * ε) + 67924
    clear hi hj hxs hU a0 hs hr₁ hr₂ er2; grind +ring
  have g1 : 2 * S.R t (2 * t) (2 * t) (2 * t) ≤ 5 * ε := by
    refine le_trans (mul_le_left (zahl_nonneg (K := K) 2) R1) (le_aus (mul_nonneg (zahl_nonneg (K := K) 3) ε0) ?_)
    show 5 * ε - 2 * ε = 3 * ε
    clear hi hj hxs hU a0 hs hr₁ hr₂ er2; grind +ring
  have g2 : 2 * S.R t (2 * (2 * t)) (2 * t) (2 * t) ≤ 5 * ε := by
    refine le_trans (mul_le_left (zahl_nonneg (K := K) 2) R2) ?_
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 10 by decide))
    refine le_aus (mul_nonneg (zahl_nonneg (K := K) 6) ε0) ?_
    show 10 * (5 * ε) - 10 * (2 * r₁) = 6 * ε
    have : (10 : K) * (2 * r₁) = 2 * (10 * r₁) := by clear hi hj hxs hU a0 hs hr₁ hr₂ er2; grind +ring
    rw [this, hr₁]; clear hi hj hxs hU a0 hs hr₁ hr₂ er2 this; grind +ring
  have g3 : 2 * S.R t (2 * (2 * t)) (2 * (2 * t)) (2 * t) ≤ 5 * ε := by
    generalize S.R t (2 * (2 * t)) (2 * (2 * t)) (2 * t) = a at *
    have h1 := mul_le R30 R3 R30 R3
    have h2 := mul_le (mul_nonneg (zahl_nonneg (K := K) 100) r20) r2k (mul_nonneg (zahl_nonneg (K := K) 100) r20) r2k
    -- 10000·a² ≤ 144
    have h3 : 10000 * (a * a) ≤ 144 := by
      refine le_trans (mul_le_left (zahl_nonneg (K := K) 10000) h1) (le_trans (le_aus (le_refl 0) ?_)
        (le_trans h2 (le_aus (le_refl 0) ?_)))
      · show 100 * r₂ * (100 * r₂) - 10000 * (r₂ * r₂) = 0
        clear hi hj hxs hU a0 hs hr₁ hr₂ er2 h1 h2; grind +ring
      · show (144 : K) - 12 * 12 = 0
        clear hi hj hxs hU a0 hs hr₁ hr₂ er2 h1 h2; grind +ring
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 1000000 by decide))
    have h4 := mul_le_left (zahl_nonneg (K := K) 1000000) R3'
    have h5 := mul_le_left (mul_nonneg (zahl_nonneg (K := K) 100) r20) h3
    refine le_trans h4 (le_aus (add_nonneg (sub_nonneg.2 h5) (mul_nonneg (zahl_nonneg (K := K) 90304) ε0)) ?_)
    show 1000000 * (5 * ε) - 1000000 * (r₂ * (1 + a * a)) =
      100 * r₂ * 144 - 100 * r₂ * (10000 * (a * a)) + 90304 * ε
    have : (1000000 : K) * (r₂ * (1 + a * a)) = 10000 * (100 * r₂) + 100 * r₂ * (10000 * (a * a)) := by
      clear hi hj hxs hU a0 hs hr₁ hr₂ er2 h1 h2 h3 h4 h5; grind +ring
    rw [this, er2]; clear hi hj hxs hU a0 hs hr₁ hr₂ er2 h1 h2 h3 h4 h5 this; grind +ring
  refine ⟨grob _ _ _ g1, grob _ _ _ g2, grob _ _ _ g3, ?_⟩
  -- die letzte Zahl ist x(2t): Schritt 4 aus Dok. 425
  have hP : ε ≤ dez i 2339 := by
    show ε ≤ 2339 * i
    have h1 := mul_le_right hi0 (le_of_lt ε1)
    refine le_trans (le_aus (le_refl 0) ?_) h1
    have : 100000 * ε * i = ε * (100000 * i) := by clear hi hj hxs hU a0 hs hr₁ hr₂ er2; grind +ring
    rw [this, hi, CommRing.mul_one, CommRing.sub_self]
  have hU4 := (S.Schritt4 e hi0 hi ε ε0 hP t ht hU).2
  obtain ⟨u, hu⟩ : ∃ u, u = dez i 4275090 * (ε * ε) := ⟨_, rfl⟩
  rw [← hu] at hU4
  have eu : 100000 * u = 4275090 * (ε * ε) := by
    rw [hu]
    show 100000 * (4275090 * i * (ε * ε)) = 4275090 * (ε * ε)
    have : (100000 : K) * (4275090 * i * (ε * ε)) = 4275090 * (ε * ε) * (100000 * i) := by
      clear hi hj hxs hU a0 hs hr₁ hr₂ er2 hu; grind +ring
    rw [this, hi, CommRing.mul_one]
  have ee0 := mul_nonneg ε0 ε0
  have u0 : 0 ≤ u := le_of_mul_le hT (by
    show 100000 * 0 ≤ 100000 * u
    rw [eu, CommRing.mul_zero]; exact mul_nonneg (zahl_nonneg 4275090) ee0)
  have u1 : 1000 * u ≤ 24 := by
    have h1 := mul_le (mul_nonneg (zahl_nonneg (K := K) 100000) ε0) (le_of_lt ε1)
      (mul_nonneg (zahl_nonneg (K := K) 100000) ε0) (le_of_lt ε1)
    apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 1000000000000000 by decide))
    have h2 := mul_le_left (zahl_nonneg (K := K) 4275090000) h1
    refine le_trans (le_trans (le_aus (le_refl 0) ?_) h2) (le_aus (zahl_nonneg (K := K) 611320342110000) ?_)
    · show 4275090000 * (100000 * ε * (100000 * ε)) - 1000000000000000 * (1000 * u) = 0
      have : (1000000000000000 : K) * (1000 * u) = 10000000000000 * (100000 * u) := by
        clear hi hj hxs hU a0 hs hr₁ hr₂ er2 hu eu h1 h2; grind +ring
      rw [this, eu]; clear hi hj hxs hU a0 hs hr₁ hr₂ er2 hu eu h1 h2 this; grind +ring
    · show (1000000000000000 : K) * 24 - 4275090000 * (2339 * 2339) = 611320342110000
      clear hi hj hxs hU a0 hs hr₁ hr₂ er2 hu eu h1 h2; grind +ring
  obtain ⟨v, hv⟩ : ∃ v : K, 100 * v = 100 * u - 48 * (u * u) := ⟨(100 * u - 48 * (u * u)) * (1000 * i), by
    have : (100 : K) * ((100 * u - 48 * (u * u)) * (1000 * i)) = (100 * u - 48 * (u * u)) * (100000 * i) := by
      clear hi hj hxs hU a0 hs hr₁ hr₂ er2 hu eu; grind +ring
    rw [this, hi, CommRing.mul_one]⟩
  have h1 := Dln (1 + u) (2 * t) _ _ _ (by omega) (lt_of_lt_of_le (one_pos e) (le_aus u0 (by
    clear hi hj hxs hU a0 hs hr₁ hr₂ er2 hu eu hv; grind +ring))) hU4
  have h2 := mul_le_right xs0 (le_trans h1 (ln_oben hK e h u0 u1 hv))
  refine le_trans h2 (le_trans ?_ ss)
  -- v·x* ≤ s²
  apply le_of_mul_le (alsK_pos (K := K) e (show 0 < 62500000000000000000000 by decide))
  have q := mul_nonneg ee0 (add_nonneg (add_nonneg (zahl_nonneg (K := K) 12204226242262293493)
    (mul_nonneg (zahl_nonneg (K := K) 27638006633379826) a0))
    (mul_nonneg (zahl_nonneg (K := K) 128230438941133) (mul_nonneg a0 a0)))
  refine le_aus q ?_
  show 62500000000000000000000 * (s * s) - 62500000000000000000000 * (v * xs) =
    ε * ε * (12204226242262293493 + 27638006633379826 * (2339 - 100000 * ε) +
      128230438941133 * ((2339 - 100000 * ε) * (2339 - 100000 * ε)))
  have e1 : (62500000000000000000000 : K) * (s * s) = 62500000000000000 * (1000 * s * (1000 * s)) := by
    clear hi hj hxs hU a0 hs hr₁ hr₂ er2 hu eu hv h1 h2 q; grind +ring
  have e2 : (62500000000000000000000 : K) * (v * xs) = 62500000000000000 * (100 * v) * (10000 * xs) := by
    clear hi hj hxs hU a0 hs hr₁ hr₂ er2 hu eu hv h1 h2 q e1; grind +ring
  have e3 : (62500000000000000 : K) * (100 * u - 48 * (u * u)) =
      6250000 * (10000000 * (100000 * u) - 48 * (100000 * u * (100000 * u))) := by
    clear hi hj hxs hU a0 hs hr₁ hr₂ er2 hu eu hv h1 h2 q e1 e2; grind +ring
  rw [e1, e2, hs, hv, e3, eu, hxs]
  clear hi hj hxs hU a0 hs hr₁ hr₂ er2 hu eu hv h1 h2 q e1 e2 e3; grind +ring

/-- **Satz 6 für den Kasten.** S sei eine Zustandssumme wie in Dok. 425, ln habe die beiden Eigenschaften aus
    `Logarithmus`, x* sei 0,0231, und ψ sei der Grenzwert von ln Z_W(s)/s⁴ für s = L, 2L, 4L, … Dann ist c(s) ≥ 0
    für alle diese s, x(L) + c(2L) = 2(ln Z_B − 8L⁴ψ), x(L) ≤ 16·c(L), und aus x(L) < x* folgt
    c(2L) ≤ x(L)²/x*. -/
theorem Satz6_Kasten (hK : Kehrwerte K) (e : (1 : K) ≠ 0) {ln : K → K} (h : Logarithmus ln)
    (S : Zustandssumme K) {xs : K} (hxs : 10000 * xs = 231) (L : Nat) (hL : 0 < L) (ψ : K)
    (hψ : Grenzwert (fun a b c d => ln (S.Z a b c d)) L ψ) :
    let F := fun a b c d => ln (S.Z a b c d)
    (∀ n, 0 ≤ ueber F ψ (2 ^ n * L)) ∧
    xL F L + ueber F ψ (2 * L) = 2 * (F L (2 * L) (2 * L) (2 * L) - 8 * alsK (L * L * L * L) * ψ) ∧
    xL F L ≤ 16 * ueber F ψ L ∧ (xL F L < xs → ueber F ψ (2 * L) * xs ≤ xL F L * xL F L) := by
  have hF := (LnZ_gilt hK e h S).1
  obtain ⟨h1, h2, h3⟩ := Satz6 hK e hF L hL ψ hψ
  exact ⟨h1, h2, h3, Satz6_Schranke hK e hF L hL ψ hψ xs (Schranke425_gilt hK e h S hxs)⟩

end

/-! ## Satz 4: Wo die Energie springt, ist die Bedingung nie erfüllt -/

section
open FfgftPilot.Ordnung FfgftPilot.Dok425
variable {K : Type} [CommRing K] [Geordnet K]

omit [Geordnet K] in
/-- 2ⁿ⁺¹L = 2·(2ⁿL). -/
theorem zwei_pot (n L : Nat) : 2 ^ (n + 1) * L = 2 * (2 ^ n * L) := by
  rw [Nat.pow_succ, Nat.mul_comm (2 ^ n) 2, Nat.mul_assoc]

/-- Anhang E, Schritt 2: Ist x(L) < x*, so liegt ln Z_W(s) für s = 2ⁿ⁺¹L zwischen s⁴ψ und s⁴ψ + x(2ⁿL), und
    x(2ⁿL)·x*^(2ⁿ) ≤ x*·x(L)^(2ⁿ). Der Abstand geht also sehr schnell gegen null. -/
theorem Abstand (hK : Kehrwerte K) (e : (1 : K) ≠ 0) {F : Nat → Nat → Nat → Nat → K} (hF : LnZ F) (L : Nat)
    (hL : 0 < L) (ψ : K) (hψ : Grenzwert F L ψ) (xs : K) (h425 : Schranke425 F xs) (hx : xL F L < xs)
    (n : Nat) : 0 ≤ ueber F ψ (2 ^ (n + 1) * L) ∧ ueber F ψ (2 ^ (n + 1) * L) ≤ xL F (2 ^ n * L) ∧
      xL F (2 ^ n * L) * xs ^ (2 ^ n) ≤ xs * xL F L ^ (2 ^ n) := by
  have hxs : 0 < xs := lt_of_le_of_lt (hF.D_nonneg L _ _ _ hL) hx
  have ht : ∀ n : Nat, 0 < 2 ^ n * L := fun n => Nat.mul_pos (Nat.pow_pos (by decide)) hL
  have V := Verdopplung (fun n => xL F (2 ^ n * L)) xs hxs (fun n => hF.D_nonneg _ _ _ _ (ht n)) (by
      show xL F (2 ^ 0 * L) < xs
      rwa [Nat.pow_zero, Nat.one_mul]) (fun n hn => by
      show xL F (2 ^ (n + 1) * L) * xs ≤ _
      rw [zwei_pot]; exact (h425 _ (ht n) hn).2.2.2) n
  -- derselbe Grenzwert, von 2ⁿL aus gelesen
  have hψ' : Grenzwert F (2 ^ n * L) ψ := by
    intro ε hε
    obtain ⟨N, hN⟩ := hψ ε hε
    refine ⟨N, fun m hm => ?_⟩
    have h1 := hN (m + n) (by omega)
    rwa [Nat.pow_add, Nat.mul_assoc] at h1
  have h1 := Satz6_Schranke hK e hF (2 ^ n * L) (ht n) ψ hψ' xs h425 V.1
  rw [← zwei_pot] at h1
  refine ⟨(Satz6 hK e hF L hL ψ hψ).1 (n + 1), ?_, ?_⟩
  · apply le_of_mul_le hxs
    rw [CommRing.mul_comm]
    exact le_trans h1 (mul_le_right (hF.D_nonneg _ _ _ _ (ht n)) (le_of_lt V.1))
  · have h2 := V.2.2.2
    rwa [show 2 ^ 0 * L = L by rw [Nat.pow_zero, Nat.one_mul]] at h2

/-- Zu jeder Zahl gibt es eine größere natürliche Zahl, wie in ℝ. -/
def OhneEnde (K : Type) [CommRing K] [Geordnet K] : Prop := ∀ a : K, ∃ n : Nat, a ≤ alsK n

/-- Für 0 ≤ θ < 1 wird B·θᵐ kleiner als jede positive Zahl C, sobald m groß genug ist. -/
theorem Potenz_klein (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (ende : OhneEnde K) {θ B C : K} (h0 : 0 ≤ θ)
    (h1 : θ < 1) (hB : 0 ≤ B) (hC : 0 < C) : ∃ N : Nat, ∀ m, N ≤ m → B * θ ^ m < C := by
  have y0 : 0 < 1 - θ := sub_pos.2 h1
  have yC := Geordnet.mal _ _ y0 hC
  obtain ⟨j, hj⟩ := hK ((1 - θ) * C) (fun h => Geordnet.nicht_selbst (0 : K) (by rwa [h] at yC))
  obtain ⟨N, hN⟩ := ende ((B + 1) * j)
  refine ⟨N + 1, fun m hm => ?_⟩
  have y1 : 1 - θ ≤ 1 := le_aus h0 (by clear hj hN; grind +ring)
  have a1 := gegen_eins (le_of_lt y0) y1 m
  have a2 := Potenz_linear (add_nonneg one_nonneg (le_of_lt y0)) m
  have e1 : (1 : K) - (1 - θ) = θ := by clear hj hN a1 a2; grind +ring
  rw [e1] at a1
  have t0 := pow_nonneg h0 m
  -- θᵐ·m(1 − θ) ≤ 1
  have a3 : θ ^ m * (alsK m * (1 - θ)) ≤ 1 := by
    refine le_trans (mul_le_left t0 (le_trans (le_aus (one_nonneg) ?_) a2)) a1
    generalize alsK m * (1 - θ) = u
    clear hj hN a1 a2; grind +ring
  -- B + 1 ≤ m(1 − θ)C
  have a4 : B + 1 ≤ alsK m * (1 - θ) * C := by
    have h2 := mul_le_right (le_of_lt yC) (le_trans hN (zahl_le (K := K) (show N ≤ m by omega)))
    have h3 : (B + 1) * j * ((1 - θ) * C) = B + 1 := by
      have : (B + 1) * j * ((1 - θ) * C) = (B + 1) * ((1 - θ) * C * j) := by clear hj hN a1 a2 a3 h2; grind +ring
      rw [this, hj, CommRing.mul_one]
    rw [h3] at h2
    refine le_trans h2 (le_aus (le_refl 0) ?_)
    show alsK m * (1 - θ) * C - alsK m * ((1 - θ) * C) = 0
    generalize (alsK m : K) = u
    clear hj hN a1 a2 a3 h2 h3; grind +ring
  have mpos : (0 : K) < alsK m * (1 - θ) := Geordnet.mal _ _ (alsK_pos e (by omega)) y0
  rcases le_or_lt C (B * θ ^ m) with h | h
  · exfalso
    have b1 := mul_le_left hB a3
    have b2 := mul_le_left (le_of_lt mpos) h
    have b3 : B + 1 ≤ B := by
      refine le_trans a4 (le_trans b2 (le_trans (le_aus (le_refl 0) ?_) (le_trans b1 (le_aus (le_refl 0) ?_))))
      · generalize alsK m * (1 - θ) = u
        generalize θ ^ m = v
        clear hj hN a1 a2 a3 a4 b1 b2 h; grind +ring
      · clear hj hN a1 a2 a3 a4 b1 b2 h; grind +ring
    exact not_lt_of_le (le_aus (sub_nonneg.2 b3) (by clear hj hN a1 a2 a3 a4 b1 b2 b3 h; grind +ring) : (1 : K) ≤ 0)
      (one_pos e)
  · exact h

/-- Satz 6, die Folgerung: Unter den Kästen L, 2L, 4L, … gibt es genau dann einen mit x < x*, wenn es einen
    mit 16·c < x* gibt. Die Bedingung lässt sich also an Kästen mit vier gleichen Seiten ablesen. -/
theorem Satz6_genau_dann (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (ende : OhneEnde K)
    {F : Nat → Nat → Nat → Nat → K} (hF : LnZ F) (L : Nat) (hL : 0 < L) (ψ : K) (hψ : Grenzwert F L ψ) (xs : K)
    (h425 : Schranke425 F xs) :
    (∃ n, xL F (2 ^ n * L) < xs) ↔ ∃ n, 16 * ueber F ψ (2 ^ n * L) < xs := by
  have ht : ∀ n : Nat, 0 < 2 ^ n * L := fun n => Nat.mul_pos (Nat.pow_pos (by decide)) hL
  have hψ' : ∀ n, Grenzwert F (2 ^ n * L) ψ := by
    intro n ε hε
    obtain ⟨N, hN⟩ := hψ ε hε
    refine ⟨N, fun m hm => ?_⟩
    have h1 := hN (m + n) (by omega)
    rwa [Nat.pow_add, Nat.mul_assoc] at h1
  constructor
  · rintro ⟨n, hn⟩
    have x0 := hF.D_nonneg (2 ^ n * L) (2 * (2 ^ n * L)) (2 * (2 ^ n * L)) (2 * (2 ^ n * L)) (ht n)
    have hxs : 0 < xs := lt_of_le_of_lt x0 hn
    obtain ⟨i, hi⟩ := hK xs (fun h => Geordnet.nicht_selbst (0 : K) (by rwa [h] at hxs))
    have i0 := kehrwert_nonneg hxs hi
    have ipos : 0 < i := by
      rcases (Geordnet.kleiner_gleich 0 i).1 i0 with h2 | h2
      · exact h2
      · rw [← h2, CommRing.mul_zero] at hi; exact absurd hi.symm e
    have θ1 : xL F (2 ^ n * L) * i < 1 := by
      have h1 := Geordnet.mal _ _ (sub_pos.2 hn) ipos
      apply sub_pos.1
      have : 1 - xL F (2 ^ n * L) * i = (xs - xL F (2 ^ n * L)) * i := by
        rw [← hi]; clear hi h1; grind +ring
      rwa [this]
    obtain ⟨N, hN⟩ := Potenz_klein hK e ende (mul_nonneg x0 i0) θ1
      (mul_nonneg (zahl_nonneg (K := K) 16) (le_of_lt hxs)) hxs
    have A := Abstand hK e hF (2 ^ n * L) (ht n) ψ (hψ' n) xs h425 hn N
    refine ⟨N + 1 + n, ?_⟩
    rw [Nat.pow_add, Nat.mul_assoc]
    refine lt_of_le_of_lt (mul_le_left (zahl_nonneg (K := K) 16) A.2.1) ?_
    refine lt_of_le_of_lt ?_ (hN (2 ^ N) (Nat.le_of_lt Nat.lt_two_pow_self))
    have h1 := mul_le_left (zahl_nonneg (K := K) 16) (mul_le_right (pow_nonneg i0 (2 ^ N)) A.2.2)
    have e1 : xL F (2 ^ N * (2 ^ n * L)) * xs ^ 2 ^ N * i ^ 2 ^ N = xL F (2 ^ N * (2 ^ n * L)) := by
      rw [CommRing.mul_assoc, ← mal_pot, hi, FfgftPilot.Dok421Winkel.eins_pot, CommRing.mul_one]
    have e2 : xs * xL F (2 ^ n * L) ^ 2 ^ N * i ^ 2 ^ N = xs * (xL F (2 ^ n * L) * i) ^ 2 ^ N := by
      rw [CommRing.mul_assoc, ← mal_pot]
    rw [e1, e2] at h1
    refine le_trans h1 (le_aus (le_refl 0) ?_)
    show 16 * xs * (xL F (2 ^ n * L) * i) ^ 2 ^ N - 16 * (xs * (xL F (2 ^ n * L) * i) ^ 2 ^ N) = 0
    generalize (xL F (2 ^ n * L) * i) ^ 2 ^ N = y
    clear hi h1 e1 e2 hN A; grind +ring
  · rintro ⟨n, hn⟩
    exact ⟨n, lt_of_le_of_lt (Satz6 hK e hF (2 ^ n * L) (ht n) ψ (hψ' n)).2.2 hn⟩

/-- **Satz 4.** F β steht für ln Z bei der Stärke β, ψ β für den Grenzwert von ln Z_W(s)/s⁴, s = L, 2L, 4L, …
    In der Umgebung |h| ≤ h₀ von β_t gelte, was Satz 6 von ln Z braucht, bei β_t dazu die Schranken aus
    Dok. 425 mit der Schwelle x*. Vorausgesetzt ist außerdem:
    * Schritt 3: Weil |s| ≤ s₀ ist und auf jeden Platz sechs Flächen kommen, ist die zweite Differenz von
      ln Z_W in β höchstens 36·s₀²·(s⁴)²·h².
    * Springt die mittlere Energie, so hat die konvexe Funktion ψ bei β_t einen Knick: rechts steigt sie
      mindestens mit m₂, links höchstens mit m₁ < m₂.
    Dann ist x(L) ≥ x* bei β_t. K ist ein geordneter Körper, in dem es zu jeder Zahl eine größere natürliche
    Zahl gibt, zum Beispiel ℝ. -/
theorem Satz4 (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (ende : OhneEnde K)
    (F : K → Nat → Nat → Nat → Nat → K) (ψ : K → K) (βt h₀ : K) (hh₀ : 0 < h₀) (L : Nat) (hL : 0 < L)
    (hF : ∀ h, -h₀ ≤ h → h ≤ h₀ → LnZ (F (βt + h)))
    (hψ : ∀ h, -h₀ ≤ h → h ≤ h₀ → Grenzwert (F (βt + h)) L (ψ (βt + h)))
    (xs : K) (h425 : Schranke425 (F βt) xs) (s₀ : K) (hs₀ : 0 < s₀)
    (schwankung : ∀ (s : Nat) (h : K), 0 < s → 0 ≤ h → h ≤ h₀ →
      F (βt + h) s s s s + F (βt + -h) s s s s - 2 * F βt s s s s ≤
        36 * (s₀ * s₀) * (alsK (s * s * s * s) * alsK (s * s * s * s)) * (h * h))
    (m₁ m₂ : K) (hm : m₁ < m₂) (rechts : ∀ h, 0 ≤ h → h ≤ h₀ → ψ βt + m₂ * h ≤ ψ (βt + h))
    (links : ∀ h, 0 ≤ h → h ≤ h₀ → ψ βt - m₁ * h ≤ ψ (βt + -h)) : xs ≤ xL (F βt) L := by
  rcases le_or_lt xs (xL (F βt) L) with hx | hx
  · exact hx
  · exfalso
    have h00 := le_of_lt hh₀
    have hneg : -h₀ ≤ 0 := le_aus h00 (by grind +ring)
    have eb : βt + 0 = βt := CommRing.add_zero _
    have hFt : LnZ (F βt) := by have := hF 0 hneg h00; rwa [eb] at this
    have hψt : Grenzwert (F βt) L (ψ βt) := by have := hψ 0 hneg h00; rwa [eb] at this
    have x0 : 0 ≤ xL (F βt) L := hFt.D_nonneg L _ _ _ hL
    have hxs : 0 < xs := lt_of_le_of_lt x0 hx
    have hΔ : 0 < m₂ - m₁ := sub_pos.2 hm
    have hss := Geordnet.mal _ _ hs₀ hs₀
    -- θ = x(L)/x*
    obtain ⟨i, hi⟩ := hK xs (fun h => Geordnet.nicht_selbst (0 : K) (by rwa [h] at hxs))
    have i0 := kehrwert_nonneg hxs hi
    have ipos : 0 < i := by
      rcases (Geordnet.kleiner_gleich 0 i).1 i0 with h2 | h2
      · exact h2
      · rw [← h2, CommRing.mul_zero] at hi; exact absurd hi.symm e
    have θ0 := mul_nonneg x0 i0
    have θ1 : xL (F βt) L * i < 1 := by
      have h1 := Geordnet.mal _ _ (sub_pos.2 hx) ipos
      apply sub_pos.1
      have : 1 - xL (F βt) L * i = (xs - xL (F βt) L) * i := by
        rw [← hi]; clear hi h1; grind +ring
      rwa [this]
    have d2 := Geordnet.mal _ _ hΔ hΔ
    obtain ⟨N₁, hN₁⟩ := Potenz_klein hK e ende θ0 θ1 (mul_nonneg (mul_nonneg (zahl_nonneg (K := K) 288)
      (le_of_lt hss)) (le_of_lt hxs)) d2
    -- eine Größe, ab der h = Δ/(72·s₀²·s⁴) in der Umgebung liegt
    have p72 := Geordnet.mal _ _ (Geordnet.mal _ _ (alsK_pos (K := K) e (show 0 < 72 by decide)) hss) hh₀
    obtain ⟨j, hj⟩ := hK (alsK 72 * (s₀ * s₀) * h₀) (fun h => Geordnet.nicht_selbst (0 : K) (by rwa [h] at p72))
    obtain ⟨N₂, hN₂⟩ := ende ((m₂ - m₁) * j)
    obtain ⟨n, hn1, hn2⟩ : ∃ n, N₁ ≤ n ∧ N₂ ≤ n := ⟨N₁ + N₂, by omega, by omega⟩
    have h2n : n < 2 ^ n := Nat.lt_two_pow_self
    have A := Abstand hK e hFt L hL (ψ βt) hψt xs h425 hx n
    -- x(2ⁿL) ist klein: 288·s₀²·x(2ⁿL) < Δ²
    have klein : 288 * (s₀ * s₀) * xL (F βt) (2 ^ n * L) < (m₂ - m₁) * (m₂ - m₁) := by
      refine lt_of_le_of_lt ?_ (hN₁ (2 ^ n) (by omega))
      have h1 := mul_le_right (pow_nonneg i0 (2 ^ n)) A.2.2
      have e1 : xL (F βt) (2 ^ n * L) * xs ^ 2 ^ n * i ^ 2 ^ n = xL (F βt) (2 ^ n * L) := by
        rw [CommRing.mul_assoc, ← mal_pot, hi, FfgftPilot.Dok421Winkel.eins_pot, CommRing.mul_one]
      have e2 : xs * xL (F βt) L ^ 2 ^ n * i ^ 2 ^ n = xs * (xL (F βt) L * i) ^ 2 ^ n := by
        rw [CommRing.mul_assoc, ← mal_pot]
      rw [e1, e2] at h1
      have h2 := mul_le_left (mul_nonneg (zahl_nonneg (K := K) 288) (le_of_lt hss)) h1
      refine le_trans h2 (le_aus (le_refl 0) ?_)
      show 288 * (s₀ * s₀) * xs * (xL (F βt) L * i) ^ 2 ^ n -
        288 * (s₀ * s₀) * (xs * (xL (F βt) L * i) ^ 2 ^ n) = 0
      generalize (xL (F βt) L * i) ^ 2 ^ n = y
      clear hi hj h1 h2 e1 e2 hN₁ hN₂ A; grind +ring
    -- der Kasten mit vier Seiten s = 2ⁿ⁺¹L
    have hs : 0 < 2 ^ (n + 1) * L := Nat.mul_pos (Nat.pow_pos (by decide)) hL
    have c1 : ∀ h, -h₀ ≤ h → h ≤ h₀ → 0 ≤ ueber (F (βt + h)) (ψ (βt + h)) (2 ^ (n + 1) * L) := fun h h1 h2 =>
      (Satz6 hK e (hF h h1 h2) L hL _ (hψ h h1 h2)).1 (n + 1)
    have hsn : n ≤ 2 ^ (n + 1) * L * (2 ^ (n + 1) * L) * (2 ^ (n + 1) * L) * (2 ^ (n + 1) * L) := by
      have h1 : n ≤ 2 ^ (n + 1) * L := by
        have : 2 ^ (n + 1) * 1 ≤ 2 ^ (n + 1) * L := Nat.mul_le_mul_left _ hL
        rw [Nat.pow_succ] at this ⊢; omega
      have h2 := Nat.mul_le_mul h1 hs
      have h3 := Nat.mul_le_mul h2 hs
      have h4 := Nat.mul_le_mul h3 hs
      simpa using h4
    have c2 := A.2.1
    generalize 2 ^ (n + 1) * L = s at *
    have Λpos : (0 : K) < alsK (s * s * s * s) :=
      alsK_pos e (Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hs hs) hs) hs)
    have hΛN : (alsK N₂ : K) ≤ alsK (s * s * s * s) := zahl_le (K := K) (by omega)
    have hschw := fun h => schwankung s h hs
    unfold ueber at c1 c2
    generalize (alsK (s * s * s * s) : K) = Λ at *
    -- h = Δ/(72·s₀²·Λ)
    have pk := Geordnet.mal _ _ (Geordnet.mal _ _ (alsK_pos (K := K) e (show 0 < 72 by decide)) hss) Λpos
    obtain ⟨k, hk⟩ := hK (alsK 72 * (s₀ * s₀) * Λ) (fun h => Geordnet.nicht_selbst (0 : K) (by rwa [h] at pk))
    have k0 := kehrwert_nonneg pk hk
    have hk' : 72 * (s₀ * s₀) * Λ * k = 1 := hk
    have hj' : 72 * (s₀ * s₀) * h₀ * j = 1 := hj
    have hh0 : 0 ≤ (m₂ - m₁) * k := mul_nonneg (le_of_lt hΔ) k0
    have hh1 : (m₂ - m₁) * k ≤ h₀ := by
      apply le_of_mul_le pk
      have h1 := mul_le_left (le_of_lt p72) (le_trans hN₂ hΛN)
      refine le_trans (le_aus (le_refl 0) ?_) (le_trans h1 (le_aus (le_refl 0) ?_))
      · show 72 * (s₀ * s₀) * h₀ * ((m₂ - m₁) * j) - 72 * (s₀ * s₀) * Λ * ((m₂ - m₁) * k) = 0
        have e1 : 72 * (s₀ * s₀) * h₀ * ((m₂ - m₁) * j) = (m₂ - m₁) * (72 * (s₀ * s₀) * h₀ * j) := by
          clear hi hj hk hk' hj' h1; grind +ring
        have e2 : 72 * (s₀ * s₀) * Λ * ((m₂ - m₁) * k) = (m₂ - m₁) * (72 * (s₀ * s₀) * Λ * k) := by
          clear hi hj hk hk' hj' h1 e1; grind +ring
        rw [e1, e2, hk', hj', CommRing.sub_self]
      · show 72 * (s₀ * s₀) * Λ * h₀ - 72 * (s₀ * s₀) * h₀ * Λ = 0
        clear hi hj hk hk' hj' h1; grind +ring
    have a1 := hschw _ hh0 hh1
    have a2 := rechts _ hh0 hh1
    have a3 := links _ hh0 hh1
    have a4 := c1 _ (le_trans hneg hh0) hh1
    have a5 := c1 (-((m₂ - m₁) * k)) (le_aus (sub_nonneg.2 hh1) (by
      clear hi hj hk hk' hj' a1 a2 a3; grind +ring)) (le_trans (le_aus hh0 (by
      clear hi hj hk hk' hj' a1 a2 a3; grind +ring)) h00)
    have a6 := mul_le_left (le_of_lt Λpos) (add_le a2 a3)
    generalize F (βt + (m₂ - m₁) * k) s s s s = Fp at *
    generalize F (βt + -((m₂ - m₁) * k)) s s s s = Fm at *
    generalize F βt s s s s = F0 at *
    generalize ψ (βt + (m₂ - m₁) * k) = ψp at *
    generalize ψ (βt + -((m₂ - m₁) * k)) = ψm at *
    generalize ψ βt = ψ0 at *
    generalize xL (F βt) (2 ^ n * L) = xn at *
    -- Λ·Δ·h ≤ 36·s₀²·Λ²·h² + 2x(2ⁿL)
    have b1 : Λ * ((m₂ - m₁) * ((m₂ - m₁) * k)) ≤
        36 * (s₀ * s₀) * (Λ * Λ) * ((m₂ - m₁) * k * ((m₂ - m₁) * k)) + 2 * xn := by
      have s1 := add_nonneg (add_nonneg (sub_nonneg.2 a1) (sub_nonneg.2 a6)) (add_nonneg (add_nonneg a4 a5)
        (mul_nonneg (zahl_nonneg (K := K) 2) (sub_nonneg.2 c2)))
      refine le_aus s1 ?_
      show _ = 36 * (s₀ * s₀) * (Λ * Λ) * ((m₂ - m₁) * k * ((m₂ - m₁) * k)) - (Fp + Fm - 2 * F0) +
        (Λ * (ψp + ψm) - Λ * (ψ0 + m₂ * ((m₂ - m₁) * k) + (ψ0 - m₁ * ((m₂ - m₁) * k)))) +
        (Fp - Λ * ψp + (Fm - Λ * ψm) + 2 * (xn - (F0 - Λ * ψ0)))
      clear hi hj hk hk' hj' a1 a2 a3 a4 a5 a6 c2 s1 klein; grind +ring
    -- mit 144·s₀² malgenommen: Δ² ≤ 288·s₀²·x(2ⁿL)
    have b2 := mul_le_left (mul_nonneg (zahl_nonneg (K := K) 144) (le_of_lt hss)) b1
    have b3 : (m₂ - m₁) * (m₂ - m₁) ≤ 288 * (s₀ * s₀) * xn := by
      have e1 : alsK 144 * (s₀ * s₀) * (Λ * ((m₂ - m₁) * ((m₂ - m₁) * k))) =
          2 * ((m₂ - m₁) * (m₂ - m₁)) * (72 * (s₀ * s₀) * Λ * k) := by
        show 144 * (s₀ * s₀) * (Λ * ((m₂ - m₁) * ((m₂ - m₁) * k))) = _
        clear hi hj hk hk' hj' b1 b2 klein; grind +ring
      have e2 : alsK 144 * (s₀ * s₀) * (36 * (s₀ * s₀) * (Λ * Λ) * ((m₂ - m₁) * k * ((m₂ - m₁) * k)) + 2 * xn) =
          (m₂ - m₁) * (m₂ - m₁) * ((72 * (s₀ * s₀) * Λ * k) * (72 * (s₀ * s₀) * Λ * k)) +
            288 * (s₀ * s₀) * xn := by
        show 144 * (s₀ * s₀) * (36 * (s₀ * s₀) * (Λ * Λ) * ((m₂ - m₁) * k * ((m₂ - m₁) * k)) + 2 * xn) = _
        clear hi hj hk hk' hj' b1 b2 klein e1; grind +ring
      rw [e1, e2, hk', CommRing.mul_one, CommRing.mul_one, CommRing.mul_one] at b2
      refine le_aus (sub_nonneg.2 b2) ?_
      clear hi hj hk hk' hj' b1 b2 klein e1 e2; grind +ring
    exact not_lt_of_le b3 klein

end

/-! ### Schritt 3 von Satz 4: die zweite Differenz von ln Z in der Stärke β -/

section
open FfgftPilot.Ordnung FfgftPilot.Dok425
variable {K : Type} [CommRing K] [Geordnet K]

/-- Zwei bekannte Eigenschaften von e^a: e^(a+b) = e^a·e^b und e^a ≥ 1 + a. Mehr wird davon nicht benutzt. -/
structure Exponential (exp : K → K) : Prop where
  plus : ∀ a b, exp (a + b) = exp a * exp b
  tangente : ∀ a, 1 + a ≤ exp a

/-- e^a·e^(−a) = 1 und e^a > 0. h ist die Zahl 1/2. -/
theorem Exponential.einfach {exp : K → K} (hE : Exponential exp) (e : (1 : K) ≠ 0) {h : K} (hh : 2 * h = 1) (a : K) :
    exp a * exp (-a) = 1 ∧ 0 < exp a := by
  have h0 : exp 0 = 1 := by
    have h1 := hE.plus 0 0
    rw [CommRing.add_zero] at h1
    have h2 := hE.tangente 0
    rw [CommRing.add_zero] at h2
    have h3 : 0 < exp 0 := lt_of_lt_of_le (one_pos e) h2
    have h4 : exp 0 ≤ 1 := le_of_mul_le h3 (by rw [← h1, CommRing.mul_one]; exact le_refl _)
    rcases (Geordnet.kleiner_gleich _ _).1 h4 with h5 | h5
    · exact absurd h5 (not_lt_of_le h2)
    · exact h5
  have h1 : exp a * exp (-a) = 1 := by rw [← hE.plus, CommRing.add_neg_cancel, h0]
  refine ⟨h1, ?_⟩
  have h2 : exp a = exp (a * h) * exp (a * h) := by
    rw [← hE.plus]
    congr 1
    have : a * h + a * h = a * (2 * h) := by clear hh h1; grind +ring
    rw [this, hh, CommRing.mul_one]
  have h3 : 0 ≤ exp a := by rw [h2]; exact quadrat _
  rcases (Geordnet.kleiner_gleich 0 (exp a)).1 h3 with h4 | h4
  · exact h4
  · rw [← h4, CommRing.zero_mul] at h1; exact absurd h1.symm e

/-- c(v) = (e^v + e^(−v))/2; h ist die Zahl 1/2. -/
def cosh (exp : K → K) (h v : K) : K := (exp v + exp (-v)) * h

/-- c(2v) = 2c(v)² − 1 ≤ c(v)⁴, also ln c(2v) ≤ 4·ln c(v). -/
theorem cosh_doppelt (hK : Kehrwerte K) (e : (1 : K) ≠ 0) {ln exp : K → K} (hln : Logarithmus ln) (hE : Exponential exp)
    {h : K} (hh : 2 * h = 1) (v : K) : 1 ≤ cosh exp h v ∧ ln (cosh exp h (v + v)) ≤ 4 * ln (cosh exp h v) := by
  have h0 : 0 ≤ h := kehrwert_nonneg (alsK_pos (K := K) e (show 0 < 2 by decide)) hh
  have eins : ∀ v, 1 ≤ cosh exp h v := by
    intro v
    have h1 := mul_le_right h0 (add_le (hE.tangente v) (hE.tangente (-v)))
    have h2 : (1 + v + (1 + -v)) * h = 2 * h := by clear hh h1; grind +ring
    rw [h2, hh] at h1
    exact h1
  refine ⟨eins v, ?_⟩
  have h1 := (hE.einfach e hh v).1
  have h2 : cosh exp h (v + v) = 2 * (cosh exp h v * cosh exp h v) - 1 := by
    unfold cosh
    have e1 : exp (-(v + v)) = exp (-v) * exp (-v) := by
      rw [← hE.plus]; congr 1; clear hh h1; grind +ring
    rw [hE.plus, e1]
    generalize exp v = a at *
    generalize exp (-v) = b at *
    have e2 : 2 * ((a + b) * h * ((a + b) * h)) = (a * a + b * b + 2 * (a * b)) * h * (2 * h) := by
      clear hh h1 e1; grind +ring
    rw [e2, hh, h1]
    have e3 : (a * a + b * b + 2 * 1) * h * 1 - 1 = (a * a + b * b) * h + (2 * h - 1) := by clear hh h1 e1 e2; grind +ring
    rw [e3, hh]; clear hh h1 e1 e2 e3; grind +ring
  have c0 := lt_of_lt_of_le (one_pos e) (eins v)
  have h3 : cosh exp h (v + v) ≤ cosh exp h v ^ 4 := by
    rw [h2]
    refine le_aus (quadrat (cosh exp h v * cosh exp h v - 1)) ?_
    have : ∀ c : K, c ^ 4 = c * c * (c * c) := by
      intro c
      rw [CommRing.pow_succ, CommRing.pow_succ, CommRing.pow_succ, CommRing.pow_succ, CommRing.pow_zero]
      grind +ring
    rw [this]
    generalize cosh exp h v = c
    clear hh h1 h2 c0 this; grind +ring
  have h4 := hln.waechst hK (lt_of_lt_of_le (one_pos e) (eins (v + v))) h3
  rwa [hln.pot e c0] at h4

/-- ln((e^y + e^(−y))/2) ≤ y²/2. -/
theorem cosh_schranke (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (ende : OhneEnde K) {ln exp : K → K}
    (hln : Logarithmus ln) (hE : Exponential exp) {h : K} (hh : 2 * h = 1) (y : K) (hy : 0 ≤ y) :
    2 * ln (cosh exp h y) ≤ y * y := by
  have h0 : 0 ≤ h := kehrwert_nonneg (alsK_pos (K := K) e (show 0 < 2 by decide)) hh
  -- ln c(y) ≤ 4ⁿ·ln c(y/2ⁿ)
  have a1 : ∀ n : Nat, ln (cosh exp h y) ≤ 4 ^ n * ln (cosh exp h (y * h ^ n)) := by
    intro n
    induction n with
    | zero => rw [CommRing.pow_zero, CommRing.pow_zero, CommRing.mul_one, CommRing.one_mul]; exact le_refl _
    | succ n ih =>
      have h1 := (cosh_doppelt hK e hln hE hh (y * h ^ (n + 1))).2
      have h2 : y * h ^ (n + 1) + y * h ^ (n + 1) = y * h ^ n := by
        rw [CommRing.pow_succ]
        have : y * (h ^ n * h) + y * (h ^ n * h) = y * h ^ n * (2 * h) := by
          generalize h ^ n = u; clear hh h1 ih; grind +ring
        rw [this, hh, CommRing.mul_one]
      rw [h2] at h1
      refine le_trans ih (le_trans (mul_le_left (pow_nonneg (zahl_nonneg (K := K) 4) n) h1) (le_aus (le_refl 0) ?_))
      rw [CommRing.pow_succ (OfNat.ofNat 4 : K) n]
      show 4 ^ n * 4 * ln (cosh exp h (y * h ^ (n + 1))) - 4 ^ n * (4 * ln (cosh exp h (y * h ^ (n + 1)))) = 0
      generalize ln (cosh exp h (y * h ^ (n + 1))) = u
      generalize (4 : K) ^ n = p
      clear hh h1 h2 ih; grind +ring
  -- für 0 ≤ w < 1: ln c(2w)·(1 − w)² ≤ 2w²
  have a2 : ∀ w : K, 0 ≤ w → w ≤ 1 → ln (cosh exp h (w + w)) * ((1 - w) * (1 - w)) ≤ 2 * (w * w) := by
    intro w w0 w1
    have c1 := (cosh_doppelt hK e hln hE hh (w + w)).1
    have h1 := hln.tangente _ (lt_of_lt_of_le (one_pos e) c1)
    obtain ⟨m1, m2⟩ := hE.einfach e hh w
    have m3 := (hE.einfach e hh (-w)).2
    have t1 := hE.tangente (-w)
    have t2 := hE.tangente w
    refine le_trans (mul_le_right (quadrat (1 - w)) h1) ?_
    -- c(2w) − 1 = (e^w − e^(−w))²/2
    have h2 : cosh exp h (w + w) - 1 = (exp w - exp (-w)) * (exp w - exp (-w)) * h := by
      unfold cosh
      have e1 : exp (-(w + w)) = exp (-w) * exp (-w) := by
        rw [← hE.plus]; congr 1; clear hh h1 m1; grind +ring
      rw [hE.plus, e1]
      generalize exp w = a at *
      generalize exp (-w) = b at *
      have e2 : (a - b) * (a - b) * h = (a * a + b * b) * h - a * b * (2 * h) := by clear hh h1 m1 e1; grind +ring
      rw [e2, hh, m1, CommRing.mul_one]
    rw [h2]
    generalize exp w = a at *
    generalize exp (-w) = b at *
    clear h2 h1 c1
    -- (a − b)(1 − w) ≤ 2w, denn a(1 − w) ≤ ab = 1 und b ≥ 1 − w
    have d1 : 0 ≤ (a - b) * (1 - w) := by
      have d2 := mul_nonneg (sub_nonneg.2 w1) w0
      refine mul_nonneg ?_ (sub_nonneg.2 w1)
      -- b ≤ 1 ≤ a
      have a1' : 1 ≤ a := le_trans (le_aus w0 (by clear hh m1 d2; grind +ring)) t2
      have b1 : b ≤ 1 := le_of_mul_le m2 (by rw [m1, CommRing.mul_one]; exact a1')
      exact sub_nonneg.2 (le_trans b1 a1')
    have d2 : (a - b) * (1 - w) ≤ 2 * w := by
      have h3 := mul_le_left (le_of_lt m2) t1
      rw [m1] at h3
      have h4 := mul_nonneg (sub_nonneg.2 t1) (sub_nonneg.2 w1)
      refine le_aus (add_nonneg (add_nonneg (sub_nonneg.2 h3) h4) (quadrat w)) ?_
      clear hh m1 h3 h4 d1; grind +ring
    have h5 := mul_le_right h0 (mul_le d1 d2 d1 d2)
    refine le_trans (le_aus (le_refl 0) ?_) (le_trans h5 (le_aus (le_refl 0) ?_))
    · clear hh m1 h5 d1 d2; grind +ring
    · have : 2 * w * (2 * w) * h = 2 * (w * w) * (2 * h) := by clear hh m1 h5 d1 d2; grind +ring
      rw [this, hh, CommRing.mul_one, CommRing.sub_self]
  have p1 := (cosh_doppelt hK e hln hE hh y).1
  -- 2·ln c(y)·(1 − w)² ≤ y² mit w = y/2ⁿ⁺¹
  have a3 : ∀ n : Nat, y * h ^ (n + 1) ≤ 1 →
      2 * ln (cosh exp h y) * ((1 - y * h ^ (n + 1)) * (1 - y * h ^ (n + 1))) ≤ y * y := by
    intro n hn
    have w0 := mul_nonneg hy (pow_nonneg h0 (n + 1))
    have h1 := a2 _ w0 hn
    have h2 : y * h ^ (n + 1) + y * h ^ (n + 1) = y * h ^ n := by
      rw [CommRing.pow_succ]
      have : y * (h ^ n * h) + y * (h ^ n * h) = y * h ^ n * (2 * h) := by
        generalize h ^ n = u; clear hh h1; grind +ring
      rw [this, hh, CommRing.mul_one]
    rw [h2] at h1
    have h3 := mul_le_right (quadrat (1 - y * h ^ (n + 1))) (a1 n)
    have h4 := mul_le_left (pow_nonneg (zahl_nonneg (K := K) 4) n) h1
    have h5 : (4 : K) ^ n * (h ^ n * h ^ n) = 1 := by
      rw [← mal_pot, ← mal_pot]
      have : (4 : K) * (h * h) = 2 * h * (2 * h) := by clear hh h1 h2 h3 h4; grind +ring
      rw [this, hh, CommRing.mul_one, FfgftPilot.Dok421Winkel.eins_pot]
    have h6 : (4 : K) ^ n * (2 * (y * h ^ (n + 1) * (y * h ^ (n + 1)))) * 2 = y * y := by
      rw [CommRing.pow_succ]
      have : (4 : K) ^ n * (2 * (y * (h ^ n * h) * (y * (h ^ n * h)))) * 2 =
          y * y * ((4 : K) ^ n * (h ^ n * h ^ n)) * (2 * h * (2 * h)) := by
        generalize (4 : K) ^ n = p
        generalize h ^ n = u
        clear hh h1 h2 h3 h4 h5; grind +ring
      rw [this, h5, hh, CommRing.mul_one, CommRing.mul_one, CommRing.mul_one]
    rw [← h6]
    have h7 := mul_le_right (zahl_nonneg (K := K) 2) (le_trans h3 (le_trans (le_aus (le_refl 0) (by
      show 4 ^ n * (ln (cosh exp h (y * h ^ n)) * ((1 - y * h ^ (n + 1)) * (1 - y * h ^ (n + 1)))) -
        4 ^ n * ln (cosh exp h (y * h ^ n)) * ((1 - y * h ^ (n + 1)) * (1 - y * h ^ (n + 1))) = 0
      generalize (4 : K) ^ n = p
      generalize ln (cosh exp h (y * h ^ n)) = u
      generalize h ^ (n + 1) = q
      clear hh h1 h2 h3 h4 h5 h6; grind +ring)) h4))
    refine le_trans (le_aus (le_refl 0) ?_) h7
    show ln (cosh exp h y) * ((1 - y * h ^ (n + 1)) * (1 - y * h ^ (n + 1))) * 2 -
      2 * ln (cosh exp h y) * ((1 - y * h ^ (n + 1)) * (1 - y * h ^ (n + 1))) = 0
    generalize ln (cosh exp h y) = u
    generalize h ^ (n + 1) = q
    clear hh h1 h2 h3 h4 h5 h6 h7; grind +ring
  -- Grenzwert n → ∞
  have ln0 : 0 ≤ ln (cosh exp h y) := by
    have := hln.waechst hK (one_pos e) p1
    rwa [hln.eins e] at this
  have h9 : 2 * ln (cosh exp h y) - y * y ≤ 0 := by
    refine le_null_aus hK e (one_pos e) (fun ε hε => ?_)
    have h1h : h < 1 := by
      apply sub_pos.1
      have : 1 - h = h := by rw [← hh]; clear hh a1 a2 a3; grind +ring
      rw [this]
      rcases (Geordnet.kleiner_gleich 0 h).1 h0 with h2 | h2
      · exact h2
      · rw [← h2, CommRing.mul_zero] at hh; exact absurd hh.symm e
    obtain ⟨N₁, hN₁⟩ := Potenz_klein hK e ende h0 h1h hy (one_pos e)
    obtain ⟨N₂, hN₂⟩ := Potenz_klein hK e ende h0 h1h (mul_nonneg (mul_nonneg (zahl_nonneg (K := K) 4) ln0) hy) hε
    have b1 := a3 (N₁ + N₂) (le_of_lt (hN₁ _ (by omega)))
    have b2 := le_of_lt (hN₂ (N₁ + N₂ + 1) (by omega))
    generalize ln (cosh exp h y) = u at *
    generalize h ^ (N₁ + N₂ + 1) = q at *
    refine le_aus (add_nonneg (add_nonneg (sub_nonneg.2 b1) (sub_nonneg.2 b2))
      (mul_nonneg (mul_nonneg (zahl_nonneg (K := K) 2) ln0) (quadrat (y * q)))) ?_
    show ε * 1 - (2 * u - y * y) = y * y - 2 * u * ((1 - y * q) * (1 - y * q)) + (ε - 4 * u * y * q) + 2 * u * (y * q * (y * q))
    clear hh a1 a2 a3 b1 b2; grind +ring
  refine le_aus (sub_nonneg.2 h9) ?_
  generalize ln (cosh exp h y) = u
  clear hh a1 a2 a3 h9; grind +ring

/-- Zustandssumme als Summe über n Einstellungen des Felds: Σ μ_c·e^(β·S_c). -/
def Gewichtssumme (exp : K → K) (n : Nat) (μ S : Nat → K) (β : K) : K := summe n fun c => μ c * exp (β * S c)

/-- **Anhang E, Schritt 3.** Z(β) = Σ μ_c·e^(β·S_c) mit μ_c ≥ 0 und |S_c| ≤ A, für endlich viele Einstellungen
    des Felds. Dann ist ln Z(β + h) + ln Z(β − h) − 2 ln Z(β) ≤ A²h². Mit sechs Flächen je Platz und |s| ≤ s₀ ist
    A = 6·s₀·|Λ|, das gibt die Zahl 36·s₀²·|Λ|² des Dokuments. Statt der zweiten Ableitung steht hier die zweite
    Differenz. -/
theorem Schritt3 (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (ende : OhneEnde K) {ln exp : K → K} (hln : Logarithmus ln)
    (hE : Exponential exp) (n : Nat) (μ S : Nat → K) (hμ : ∀ c, c < n → 0 ≤ μ c) (A : K) (hA : 0 < A)
    (hS : ∀ c, c < n → -A ≤ S c ∧ S c ≤ A) (β h : K) (hh : 0 ≤ h)
    (z0 : 0 < Gewichtssumme exp n μ S β) (z1 : 0 < Gewichtssumme exp n μ S (β + h))
    (z2 : 0 < Gewichtssumme exp n μ S (β + -h)) :
    ln (Gewichtssumme exp n μ S (β + h)) + ln (Gewichtssumme exp n μ S (β + -h)) -
      2 * ln (Gewichtssumme exp n μ S β) ≤ A * A * (h * h) := by
  obtain ⟨i, hi⟩ := hK (2 : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
    have := alsK_pos (K := K) e (show 0 < 2 by decide); rwa [show (alsK 2 : K) = 0 from h0] at this))
  have i0 : 0 ≤ i := kehrwert_nonneg (alsK_pos (K := K) e (show 0 < 2 by decide)) hi
  obtain ⟨j, hj⟩ := hK A (fun h0 => Geordnet.nicht_selbst (0 : K) (by rwa [h0] at hA))
  have j0 := kehrwert_nonneg hA hj
  -- e^(kS) liegt unter der Geraden zwischen e^(−kA) und e^(kA)
  have konvex : ∀ k c, c < n → exp (k * S c) ≤
      cosh exp i (k * A) + S c * j * ((exp (k * A) - exp (-(k * A))) * i) := by
    intro k c hc
    obtain ⟨s1, s2⟩ := hS c hc
    have p1 := (hE.einfach e hi (k * S c)).2
    have t1 := mul_le_left (le_of_lt p1) (hE.tangente (-(k * A) + -(k * S c)))
    have t2 := mul_le_left (le_of_lt p1) (hE.tangente (k * A + -(k * S c)))
    rw [← hE.plus] at t1 t2
    have e1 : k * S c + (-(k * A) + -(k * S c)) = -(k * A) := by clear hi hj t1 t2; grind +ring
    have e2 : k * S c + (k * A + -(k * S c)) = k * A := by clear hi hj t1 t2 e1; grind +ring
    rw [e1] at t1
    rw [e2] at t2
    -- die Anteile (1 ∓ S/A)/2
    have w1 : 0 ≤ (1 - S c * j) * i := by
      refine mul_nonneg (sub_nonneg.2 ?_) i0
      have := mul_le_right j0 s2
      rwa [hj] at this
    have w2 : 0 ≤ (1 + S c * j) * i := by
      refine mul_nonneg ?_ i0
      have h1 := mul_le_right j0 s1
      have h2 : -A * j = -1 := by
        have : -A * j = -(A * j) := by clear hi hj t1 t2 e1 e2 h1; grind +ring
        rw [this, hj]
      rw [h2] at h1
      refine le_trans (sub_nonneg.2 h1) (le_aus (le_refl 0) ?_)
      clear hi hj t1 t2 e1 e2 h1 h2; grind +ring
    have h3 := add_le (mul_le_left w1 t1) (mul_le_left w2 t2)
    refine le_trans (le_aus (le_refl 0) ?_) (le_trans h3 (le_aus (le_refl 0) ?_))
    · generalize exp (k * S c) = x
      generalize S c = s
      have : (1 - s * j) * i * (x * (1 + (-(k * A) + -(k * s)))) + (1 + s * j) * i * (x * (1 + (k * A + -(k * s)))) =
          x * (2 * i) * (1 - k * s + k * s * (A * j)) := by
        clear hi hj t1 t2 e1 e2 h3; grind +ring
      rw [this, hi, hj]; clear hi hj t1 t2 e1 e2 h3 this; grind +ring
    · unfold cosh
      generalize exp (k * A) = x
      generalize exp (-(k * A)) = x'
      clear hi hj t1 t2 e1 e2 h3; grind +ring
  -- also Z(β + k) ≤ Z(β)·c(kA) + M·sinh(kA)
  have schranke : ∀ k, Gewichtssumme exp n μ S (β + k) ≤ Gewichtssumme exp n μ S β * cosh exp i (k * A) +
      summe n (fun c => μ c * exp (β * S c) * (S c * j)) * ((exp (k * A) - exp (-(k * A))) * i) := by
    intro k
    unfold Gewichtssumme
    rw [CommRing.mul_comm (summe n fun c => μ c * exp (β * S c)), CommRing.mul_comm (summe n fun c => μ c * exp (β * S c) * (S c * j)),
      ← summe_mal, ← summe_mal, ← summe_plus]
    refine summe_le n _ _ (fun c hc => ?_)
    have h1 : exp ((β + k) * S c) = exp (β * S c) * exp (k * S c) := by
      rw [← hE.plus]; congr 1; clear hi hj; grind +ring
    rw [h1]
    have h2 := mul_le_left (mul_nonneg (hμ c hc) (le_of_lt (hE.einfach e hi (β * S c)).2)) (konvex k c hc)
    refine le_trans (le_aus (le_refl 0) ?_) (le_trans h2 (le_aus (le_refl 0) ?_))
    · generalize exp (β * S c) = x
      generalize exp (k * S c) = x'
      clear hi hj h1 h2; grind +ring
    · generalize exp (β * S c) = x
      generalize cosh exp i (k * A) = x'
      generalize (exp (k * A) - exp (-(k * A))) * i = x''
      clear hi hj h1 h2; grind +ring
  have g1 := schranke h
  have g2 := schranke (-h)
  have e1 : -h * A = -(h * A) := by clear hi hj g1 g2; grind +ring
  have e2 : cosh exp i (-(h * A)) = cosh exp i (h * A) := by
    unfold cosh
    rw [CommRing.neg_neg, CommRing.add_comm]
  rw [e1, e2, CommRing.neg_neg] at g2
  have c1 := (cosh_doppelt hK e hln hE hi (h * A)).1
  have hc := cosh_schranke hK e ende hln hE hi (h * A) (mul_nonneg hh (le_of_lt hA))
  have cpos := lt_of_lt_of_le (one_pos e) c1
  generalize Gewichtssumme exp n μ S β = Z at *
  generalize Gewichtssumme exp n μ S (β + h) = Zp at *
  generalize Gewichtssumme exp n μ S (β + -h) = Zm at *
  generalize summe n (fun c => μ c * exp (β * S c) * (S c * j)) = M at *
  generalize cosh exp i (h * A) = C at *
  -- Z(β + h)·Z(β − h) ≤ Z(β)²·c²
  have g3 : Zp * Zm ≤ Z * C * (Z * C) := by
    refine le_trans (mul_le (le_of_lt z1) g1 (le_of_lt z2) g2) (le_aus (quadrat (M * ((exp (h * A) - exp (-(h * A))) * i))) ?_)
    generalize exp (h * A) = x
    generalize exp (-(h * A)) = x'
    clear hi hj g1 g2 hc e1 e2; grind +ring
  have g4 := hln.waechst hK (Geordnet.mal _ _ z1 z2) g3
  have ZC := Geordnet.mal _ _ z0 cpos
  rw [hln.mal _ _ z1 z2, hln.mal _ _ ZC ZC, hln.mal _ _ z0 cpos] at g4
  refine le_aus (add_nonneg (sub_nonneg.2 g4) (sub_nonneg.2 hc)) ?_
  generalize ln Zp = a
  generalize ln Zm = b
  generalize ln Z = c
  generalize ln C = d
  clear hi hj g1 g2 g3 g4 hc e1 e2; grind +ring

/-- **Satz 4 für den Kasten.** Zu jeder Stärke β gehöre eine Zustandssumme S β wie in Dok. 425, und in der
    Umgebung |h| ≤ h₀ von β_t sei die Zustandssumme des Kastens mit vier Seiten s eine Summe von Gewichten
    μ_c·e^(β·G_c) über endlich viele Einstellungen des Felds, mit |G_c| ≤ 6·s⁴·s₀; G_c ist die Summe der Größen s
    aller Flächen. ψ β sei der Grenzwert von ln Z_W(s)/s⁴, s = L, 2L, 4L, … Springt die mittlere Energie bei β_t,
    hat ψ dort also einen Knick, so ist x(L) ≥ 0,0231 bei β_t. ln und e^a werden nur mit den Eigenschaften aus
    `Logarithmus` und `Exponential` benutzt. Anders als in Schritt 1 des Dokuments wird x(L) nur bei β_t
    selbst benutzt, nicht in einer Umgebung. -/
theorem Satz4_Kasten (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (ende : OhneEnde K) {ln exp : K → K}
    (hln : Logarithmus ln) (hE : Exponential exp) (S : K → Zustandssumme K) (ψ : K → K) (βt h₀ : K)
    (hh₀ : 0 < h₀) (L : Nat) (hL : 0 < L)
    (hψ : ∀ h, -h₀ ≤ h → h ≤ h₀ →
      Grenzwert (fun a b c d => ln ((S (βt + h)).Z a b c d)) L (ψ (βt + h)))
    {xs : K} (hxs : 10000 * xs = 231) (s₀ : K) (hs₀ : 0 < s₀) (N : Nat → Nat) (μ G : Nat → Nat → K)
    (hμ : ∀ s c, c < N s → 0 ≤ μ s c)
    (hG : ∀ s c, c < N s → -(6 * s₀ * alsK (s * s * s * s)) ≤ G s c ∧ G s c ≤ 6 * s₀ * alsK (s * s * s * s))
    (hZ : ∀ h, -h₀ ≤ h → h ≤ h₀ → ∀ s, 0 < s →
      (S (βt + h)).Z s s s s = Gewichtssumme exp (N s) (μ s) (G s) (βt + h))
    (m₁ m₂ : K) (hm : m₁ < m₂) (rechts : ∀ h, 0 ≤ h → h ≤ h₀ → ψ βt + m₂ * h ≤ ψ (βt + h))
    (links : ∀ h, 0 ≤ h → h ≤ h₀ → ψ βt - m₁ * h ≤ ψ (βt + -h)) :
    xs ≤ xL (fun a b c d => ln ((S βt).Z a b c d)) L := by
  refine Satz4 hK e ende (fun β a b c d => ln ((S β).Z a b c d)) ψ βt h₀ hh₀ L hL
    (fun h _ _ => (LnZ_gilt hK e hln (S (βt + h))).1) hψ xs (Schranke425_gilt hK e hln (S βt) hxs) s₀ hs₀ ?_
    m₁ m₂ hm rechts links
  intro s h hs h1 h2
  have h00 := le_of_lt hh₀
  have hneg : -h₀ ≤ 0 := le_aus h00 (by grind +ring)
  have n1 : -h₀ ≤ -h := le_aus (sub_nonneg.2 h2) (by grind +ring)
  have n2 : -h ≤ h₀ := le_trans (le_aus h1 (by grind +ring)) h00
  have e0 := hZ 0 hneg h00 s hs
  rw [CommRing.add_zero] at e0
  have e1 := hZ h (le_trans hneg h1) h2 s hs
  have e2 := hZ (-h) n1 n2 s hs
  have p0 := (LnZ_gilt hK e hln (S βt)).2.1 s s s s hs
  have p1 := (LnZ_gilt hK e hln (S (βt + h))).2.1 s s s s hs
  have p2 := (LnZ_gilt hK e hln (S (βt + -h))).2.1 s s s s hs
  rw [e0] at p0
  rw [e1] at p1
  rw [e2] at p2
  have Apos : 0 < 6 * s₀ * alsK (s * s * s * s) := Geordnet.mal _ _ (Geordnet.mal _ _
    (alsK_pos (K := K) e (show 0 < 6 by decide)) hs₀)
    (alsK_pos e (Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hs hs) hs) hs))
  have h3 := Schritt3 hK e ende hln hE (N s) (μ s) (G s) (hμ s) _ Apos (hG s) βt h h1 p0 p1 p2
  show ln ((S (βt + h)).Z s s s s) + ln ((S (βt + -h)).Z s s s s) - 2 * ln ((S βt).Z s s s s) ≤ _
  rw [e0, e1, e2]
  refine le_trans h3 (le_aus (le_refl 0) ?_)
  generalize (alsK (s * s * s * s) : K) = Λ
  clear h3 p0 p1 p2 e0 e1 e2; grind +ring

end

/-! ### Ein Beispiel mit Sprung -/

section
open FfgftPilot.Ordnung FfgftPilot.Dok425
variable {K : Type} [CommRing K] [Geordnet K]

open Classical in
/-- |β|. -/
noncomputable def betrag (β : K) : K := if 0 ≤ β then β else -β

/-- |β| ist β oder −β, nicht negativ und mindestens so groß wie beide. -/
theorem betrag_ist (β : K) : (betrag β = β ∨ betrag β = -β) ∧ 0 ≤ betrag β ∧ β ≤ betrag β ∧ -β ≤ betrag β := by
  unfold betrag
  by_cases h : 0 ≤ β
  · rw [if_pos h]
    exact ⟨Or.inl rfl, h, le_refl _, le_trans (le_aus h (by grind +ring)) h⟩
  · rw [if_neg h]
    have h1 : β ≤ 0 := by
      rcases le_or_lt β 0 with h1 | h1
      · exact h1
      · exact absurd (le_of_lt h1) h
    have h2 : 0 ≤ -β := le_trans (sub_nonneg.2 h1) (le_aus (le_refl 0) (by grind +ring))
    exact ⟨Or.inr rfl, h2, le_trans h1 h2, le_refl _⟩

/-- Zwei Einstellungen des Felds mit den Größen V und −V, V = abcd der Rauminhalt: Z = e^(βV) + e^(−βV). Das ist
    für jede Stärke β eine Zustandssumme wie in Dok. 425, mit dem Vakuum e^(|β|bcd) und einem einzigen weiteren
    Zustand. -/
noncomputable def Magnet {exp : K → K} (hE : Exponential exp) (e : (1 : K) ≠ 0) {h : K} (hh : 2 * h = 1) (β : K) :
    Zustandssumme K where
  Z a b c d := exp (β * alsK (a * b * c * d)) + exp (β * -alsK (a * b * c * d))
  tausch a b c d := by rw [Nat.mul_comm a b]
  reihum a b c d := by
    rw [show a * b * c * d = a * c * d * b by simp only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]]
  vak b c d := exp (betrag β * alsK (b * c * d))
  vak_pos b c d := (hE.einfach e hh _).2
  R t b c d := exp (-(2 * betrag β)) ^ (t * b * c * d)
  summe t b c d _ := by
    have pot : ∀ (x : K) (n : Nat), exp x ^ n = exp (x * alsK n) := by
      intro x n
      induction n with
      | zero =>
        rw [CommRing.pow_zero, show x * alsK 0 = x + -x from by
          show x * 0 = x + -x
          grind +ring, hE.plus, (hE.einfach e hh x).1]
      | succ n ih =>
        rw [CommRing.pow_succ, ih, ← hE.plus, show (alsK (n + 1) : K) = alsK n + 1 from CommRing.ofNat_succ n]
        congr 1
        generalize (alsK n : K) = m
        clear ih; grind +ring
    rw [pot, pot, show t * b * c * d = b * c * d * t by
      simp only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm],
      show (alsK (b * c * d * t) : K) = alsK (b * c * d) * alsK t from CommRing.ofNat_mul _ _]
    generalize (alsK (b * c * d) : K) = v
    generalize (alsK t : K) = m
    have e1 : exp (betrag β * v * m) * (1 + exp (-(2 * betrag β) * (v * m))) =
        exp (betrag β * (v * m)) + exp (betrag β * -(v * m)) := by
      rw [CommRing.left_distrib, CommRing.mul_one, ← hE.plus]
      congr 2 <;> grind +ring
    rw [e1]
    rcases (betrag_ist β).1 with h1 | h1
    · rw [h1]
    · rw [h1, CommRing.add_comm]
      congr 2 <;> grind +ring
  R_nonneg t b c d _ := pow_nonneg (le_of_lt (hE.einfach e hh _).2) _
  R_faellt t t' b c d _ ht := by
    refine pow_faellt (le_of_lt (hE.einfach e hh _).2) ?_
      (Nat.mul_le_mul_right d (Nat.mul_le_mul_right c (Nat.mul_le_mul_right b ht)))
    -- e^(−2|β|) ≤ 1
    have h1 := (hE.einfach e hh (2 * betrag β)).1
    have h2 := (hE.einfach e hh (2 * betrag β)).2
    have h3 : 1 ≤ exp (2 * betrag β) := le_trans (le_aus (mul_nonneg (zahl_nonneg (K := K) 2) (betrag_ist β).2.1) (by
      show 1 + 2 * betrag β - 1 = 2 * betrag β
      clear h1 h2; grind +ring)) (hE.tangente _)
    apply le_of_mul_le h2
    rw [h1, CommRing.mul_one]; exact h3
  R_doppelt t b c d _ := by
    rw [← CommRing.pow_add, show 2 * t * b * c * d = t * b * c * d + t * b * c * d by
      rw [Nat.two_mul]; simp only [Nat.add_mul]]
    exact le_refl _

/-- Die Voraussetzungen von `Satz4_Kasten` sind erfüllbar, sobald es ln und e^a gibt wie auf ℝ: Beim Magneten mit
    zwei Einstellungen ist ψ(β) = |β|, und bei β = 0 springt die Steigung von −1 auf 1. -/
theorem Satz4_erfuellbar (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (ende : OhneEnde K) {ln exp : K → K}
    (hln : Logarithmus ln) (hE : Exponential exp) (umkehr : ∀ a, ln (exp a) = a) {h : K} (hh : 2 * h = 1)
    (L : Nat) (hL : 0 < L) :
    (∀ β, Grenzwert (fun a b c d => ln ((Magnet hE e hh β).Z a b c d)) L (betrag β)) ∧
    (∀ β s, 0 < s → (Magnet hE e hh β).Z s s s s = Gewichtssumme exp 2 (fun _ => 1)
      (fun c => if c = 0 then alsK (s * s * s * s) else -alsK (s * s * s * s)) β) ∧
    (∀ k : K, 0 ≤ k → betrag 0 + 1 * k ≤ betrag (0 + k) ∧ betrag 0 - (-1) * k ≤ betrag (0 + -k)) ∧
    ((-1 : K) < 1) := by
  refine ⟨fun β ε hε => ?_, fun β s _ => ?_, fun k hk => ?_, ?_⟩
  · -- 0 ≤ ln Z − V|β| = ln(1 + e^(−2|β|V)) ≤ 1 ≤ ε·V
    obtain ⟨j, hj⟩ := hK ε (fun h0 => Geordnet.nicht_selbst (0 : K) (by rwa [h0] at hε))
    obtain ⟨N, hN⟩ := ende j
    refine ⟨N, fun n hn => ?_⟩
    have hs : 0 < 2 ^ n * L := Nat.mul_pos (Nat.pow_pos (by decide)) hL
    have hNs : N ≤ 2 ^ n * L * (2 ^ n * L) * (2 ^ n * L) * (2 ^ n * L) := by
      have h1 : N ≤ 2 ^ n * L := by
        have h2 : n < 2 ^ n := Nat.lt_two_pow_self
        have : 2 ^ n * 1 ≤ 2 ^ n * L := Nat.mul_le_mul_left _ hL
        omega
      have h2 := Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul h1 hs) hs) hs
      simpa using h2
    generalize 2 ^ n * L = s at *
    have h1 := mul_le_left (le_of_lt hε) (le_trans hN (zahl_le (K := K) hNs))
    rw [hj] at h1
    unfold ueber
    show ln (exp (β * alsK (s * s * s * s)) + exp (β * -alsK (s * s * s * s))) - alsK (s * s * s * s) * betrag β ≤ _ ∧
      _ ≤ ln (exp (β * alsK (s * s * s * s)) + exp (β * -alsK (s * s * s * s))) - alsK (s * s * s * s) * betrag β
    have V0 : (0 : K) ≤ alsK (s * s * s * s) := zahl_nonneg (s * s * s * s)
    change 1 ≤ ε * alsK (s * s * s * s) at h1
    generalize (alsK (s * s * s * s) : K) = V at *
    -- Z = e^(|β|V) + e^(−|β|V)
    have h2 : exp (β * V) + exp (β * -V) = exp (betrag β * V) + exp (-(betrag β * V)) := by
      rcases (betrag_ist β).1 with h3 | h3
      · rw [h3]; congr 2; clear hj h1; grind +ring
      · rw [h3, CommRing.add_comm]; congr 2 <;> (clear hj h1; grind +ring)
    rw [h2]
    have y0 := mul_nonneg (betrag_ist β).2.1 V0
    generalize hy : betrag β * V = y at *
    obtain ⟨m1, m2⟩ := hE.einfach e hh y
    have m3 := (hE.einfach e hh (-y)).2
    have c1 : exp y ≤ exp y + exp (-y) := le_aus (le_of_lt m3) (by clear hj h1 h2 m1; grind +ring)
    have c2 : 1 ≤ exp y := le_trans (le_aus y0 (by clear hj h1 h2 m1; grind +ring)) (hE.tangente y)
    have c3 : exp (-y) ≤ 1 := le_of_mul_le m2 (by rw [m1, CommRing.mul_one]; exact c2)
    -- Z ≤ e^y·(1 + e^(−2y)) mit e^(−2y) ≤ 1
    have d1 := hln.waechst hK m2 c1
    rw [umkehr] at d1
    have q0 : 0 < 1 + exp (-y) * exp (-y) := lt_of_lt_of_le (one_pos e) (le_aus (quadrat (exp (-y))) (by
      clear hj h1 h2 m1; grind +ring))
    have d2 : exp y + exp (-y) = exp y * (1 + exp (-y) * exp (-y)) := by
      have : exp y * (1 + exp (-y) * exp (-y)) = exp y + exp y * exp (-y) * exp (-y) := by
        clear hj h1 h2 m1; grind +ring
      rw [this, m1, CommRing.one_mul]
    have d3 : ln (exp y + exp (-y)) ≤ y + 1 := by
      rw [d2, hln.mal _ _ m2 q0, umkehr]
      refine add_le (le_refl y) (le_trans (hln.tangente _ q0) ?_)
      have := mul_le (le_of_lt m3) c3 (le_of_lt m3) c3
      rw [CommRing.mul_one] at this
      refine le_aus (sub_nonneg.2 this) ?_
      clear hj h1 h2 m1 d1 d2; grind +ring
    have hV : V * betrag β = y := by rw [← hy, CommRing.mul_comm]
    rw [hV]
    generalize ln (exp y + exp (-y)) = l at *
    constructor
    · refine le_trans ?_ h1
      refine le_aus (sub_nonneg.2 d3) ?_
      clear hj h1 h2 m1 d1 d2 d3; grind +ring
    · refine le_aus (add_nonneg (sub_nonneg.2 d1) (le_trans one_nonneg h1)) ?_
      clear hj h1 h2 m1 d2 d3; grind +ring
  · show exp (β * alsK (s * s * s * s)) + exp (β * -alsK (s * s * s * s)) =
      0 + 1 * exp (β * (if 0 = 0 then alsK (s * s * s * s) else -alsK (s * s * s * s))) +
        1 * exp (β * (if 1 = 0 then alsK (s * s * s * s) else -alsK (s * s * s * s)))
    rw [if_pos rfl, if_neg (by decide : ¬ (1 = 0))]
    generalize exp (β * alsK (s * s * s * s)) = x
    generalize exp (β * -alsK (s * s * s * s)) = y
    grind +ring
  · have b0 : betrag (0 : K) = 0 := by unfold betrag; rw [if_pos (le_refl (0 : K))]
    rw [b0]
    constructor
    · refine le_trans (le_aus (le_refl 0) ?_) (betrag_ist (0 + k)).2.2.1
      grind +ring
    · refine le_trans (le_aus (le_refl 0) ?_) (betrag_ist (0 + -k)).2.2.2
      grind +ring
  · apply sub_pos.1
    have := alsK_pos (K := K) e (show 0 < 2 by decide)
    have h2 : (1 : K) - -1 = alsK 2 := by show (1 : K) - -1 = 2; grind +ring
    rwa [h2]

end

/-! ## Satz 7: Bedingungen aus freien Wellen helfen nicht -/

section
open FfgftPilot.Ordnung FfgftPilot.Dok425
variable {K : Type} [CommRing K] [Geordnet K]

/-- **Satz 7**, in jedem geordneten Körper, in dem es zu jeder Zahl eine größere natürliche Zahl gibt. β ist
    die Stärke 6/g², F β L die Zahl aus der Bedingung, `luecke β M` die Lücke im Würfel M, und `art` sagt,
    welche Würfel gemeint sind; es soll beliebig große davon geben. Vorausgesetzt ist:
    * Aus F(L) < θ folgt bei jeder Stärke, dass in jedem Würfel dieser Art mit M ≥ 2L die Lücke mindestens
      c/L ist, mit einem festen c > 0.
    * Für β → ∞ ist die Lücke im Grenzwert höchstens γ/M: Zu jedem ε > 0 ist M·Lücke ab einer Stelle
      höchstens γ + ε.
    Dann ist F(L) bei beliebig großem β noch mindestens θ. Das schließt den Fall ein, dass F(L) über jede
    Zahl wächst. -/
theorem Satz7 (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (ende : OhneEnde K) (F : K → Nat → K)
    (luecke : K → Nat → K) (art : Nat → Prop) (gross : ∀ N : Nat, ∃ M, N ≤ M ∧ art M) (θ c γ : K)
    (hc : 0 < c)
    (folgt : ∀ (β : K) (L M : Nat), 0 < L → F β L < θ → art M → 2 * L ≤ M → c ≤ alsK L * luecke β M)
    (grenze : ∀ M, art M → ∀ ε : K, 0 < ε → ∃ β₀, ∀ β, β₀ ≤ β → alsK M * luecke β M ≤ γ + ε)
    (L : Nat) (hL : 0 < L) (β₁ : K) : ∃ β, β₁ ≤ β ∧ θ ≤ F β L := by
  apply Classical.byContradiction
  intro h
  -- sonst wäre F(L) < θ für alle β ≥ β₁
  have hF : ∀ β, β₁ ≤ β → F β L < θ := by
    intro β hβ
    rcases le_or_lt θ (F β L) with h1 | h1
    · exact absurd ⟨β, hβ, h1⟩ h
    · exact h1
  -- ein Würfel mit c·M ≥ (γ + 1)·L + c
  obtain ⟨j, hj⟩ := hK c (fun h0 => Geordnet.nicht_selbst (0 : K) (by rwa [h0] at hc))
  obtain ⟨N, hN⟩ := ende ((γ + 1) * alsK L * j + 1)
  obtain ⟨M, hM, hart⟩ := gross (N + 2 * L)
  obtain ⟨β₀, hβ₀⟩ := grenze M hart 1 (one_pos e)
  -- ein gemeinsames β
  obtain ⟨β, h1, h2⟩ : ∃ β, β₁ ≤ β ∧ β₀ ≤ β := by
    rcases le_or_lt β₁ β₀ with h | h
    · exact ⟨β₀, h, le_refl _⟩
    · exact ⟨β₁, le_refl _, le_of_lt h⟩
  have a1 := folgt β L M hL (hF β h1) hart (by omega)
  have a2 := hβ₀ β h2
  -- c·M ≤ M·L·Lücke ≤ L(γ + 1), aber c·M ≥ L(γ + 1) + c
  have b1 := mul_le_left (zahl_nonneg (K := K) M) a1
  have b2 := mul_le_left (zahl_nonneg (K := K) L) a2
  have b3 := mul_le_left (le_of_lt hc) (le_trans hN (zahl_le (K := K) (show N ≤ M by omega)))
  have b4 : c * ((γ + 1) * alsK L * j + 1) = (γ + 1) * alsK L + c := by
    have : c * ((γ + 1) * alsK L * j + 1) = (γ + 1) * alsK L * (c * j) + c := by
      generalize (alsK L : K) = l
      clear hj hN a1 a2 b1 b2 b3; grind +ring
    rw [this, hj, CommRing.mul_one]
  rw [b4] at b3
  have b5 : (γ + 1) * alsK L + c ≤ alsK L * (γ + 1) := by
    refine le_trans b3 (le_trans (le_trans (le_aus (le_refl 0) ?_) b1) (le_trans (le_aus (le_refl 0) ?_) b2))
    · show alsK M * c - c * alsK M = 0
      generalize (alsK M : K) = m
      clear hj hN a1 a2 b1 b2 b3 b4; grind +ring
    · show alsK L * (alsK M * luecke β M) - alsK M * (alsK L * luecke β M) = 0
      generalize (alsK M : K) = m
      generalize (alsK L : K) = l
      clear hj hN a1 a2 b1 b2 b3 b4; grind +ring
  have b6 : c ≤ 0 := le_aus (sub_nonneg.2 b5) (by
    generalize (alsK L : K) = l
    clear hj hN a1 a2 b1 b2 b3 b4 b5; grind +ring)
  exact not_lt_of_le b6 hc

/-- Satz 7 mit dem Grenzwert F∞(L): Kommt F(L) für β → ∞ einer Zahl F∞ beliebig nahe, so ist F∞ ≥ θ. -/
theorem Satz7_Grenzwert (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (ende : OhneEnde K) (F : K → Nat → K)
    (luecke : K → Nat → K) (art : Nat → Prop) (gross : ∀ N : Nat, ∃ M, N ≤ M ∧ art M) (θ c γ : K)
    (hc : 0 < c)
    (folgt : ∀ (β : K) (L M : Nat), 0 < L → F β L < θ → art M → 2 * L ≤ M → c ≤ alsK L * luecke β M)
    (grenze : ∀ M, art M → ∀ ε : K, 0 < ε → ∃ β₀, ∀ β, β₀ ≤ β → alsK M * luecke β M ≤ γ + ε)
    (L : Nat) (hL : 0 < L) (Fu : K) (hFu : ∀ ε : K, 0 < ε → ∃ β₀, ∀ β, β₀ ≤ β → F β L ≤ Fu + ε) :
    θ ≤ Fu := by
  have h : θ - Fu ≤ 0 := by
    refine le_null_aus hK e (one_pos e) (fun ε hε => ?_)
    obtain ⟨β₀, h0⟩ := hFu ε hε
    obtain ⟨β, h1, h2⟩ := Satz7 hK e ende F luecke art gross θ c γ hc folgt grenze L hL β₀
    refine le_aus (sub_nonneg.2 (le_trans h2 (h0 β h1))) ?_
    grind +ring
  refine le_aus (sub_nonneg.2 h) ?_
  grind +ring

end

/-! ## Satz 8: Aus den Verhältnissen allein folgt keine Lücke -/

section
open FfgftPilot.Ordnung FfgftPilot.Dok425
variable {K : Type} [CommRing K] [Geordnet K]

/-- Aus x² ≤ y·y' folgt 2x ≤ y + y', wenn y und y' nicht negativ sind. -/
theorem Mitte {x y y' : K} (hy : 0 ≤ y) (hy' : 0 ≤ y') (h : x * x ≤ y * y') : 2 * x ≤ y + y' := by
  apply le_of_pow_le (add_nonneg hy hy') 2 (by decide)
  rw [CommRing.pow_succ, CommRing.pow_succ, CommRing.pow_zero, CommRing.one_mul, CommRing.pow_succ,
    CommRing.pow_succ, CommRing.pow_zero, CommRing.one_mul]
  refine le_aus (add_nonneg (quadrat (y - y')) (mul_nonneg (zahl_nonneg (K := K) 4) (sub_nonneg.2 h))) ?_
  show _ = (y - y') * (y - y') + 4 * (y * y' - x * x)
  clear h hy hy'; grind +ring

/-- Zwei Felder nebeneinander, die nicht aufeinander wirken: Die Zustandssummen werden malgenommen. Die übrigen
    Zustände sind die des einen, die des anderen und alle Paare. -/
def neben (S S' : FeineZustandssumme K) : FeineZustandssumme K where
  Z a b c d := S.Z a b c d * S'.Z a b c d
  tausch a b c d := by rw [S.tausch a b, S'.tausch a b]
  reihum a b c d := by rw [S.reihum a b c d, S'.reihum a b c d]
  vak a b c := S.vak a b c * S'.vak a b c
  vak_pos a b c := Geordnet.mal _ _ (S.vak_pos a b c) (S'.vak_pos a b c)
  R t a b c := S.R t a b c + S'.R t a b c + S.R t a b c * S'.R t a b c
  summe t a b c ht := by
    rw [S.summe t a b c ht, S'.summe t a b c ht, mal_pot]
    generalize S.vak a b c ^ t = v
    generalize S'.vak a b c ^ t = v'
    grind +ring
  R_nonneg t a b c ht := by
    have h1 := S.R_nonneg t a b c ht
    have h2 := S'.R_nonneg t a b c ht
    exact add_nonneg (add_nonneg h1 h2) (mul_nonneg h1 h2)
  R_faellt t t' a b c ht h := by
    have h1 := S.R_nonneg t' a b c (by omega)
    have h2 := S'.R_nonneg t' a b c (by omega)
    have h3 := S.R_faellt t t' a b c ht h
    have h4 := S'.R_faellt t t' a b c ht h
    exact add_le (add_le h3 h4) (mul_le h1 h3 h2 h4)
  R_doppelt t a b c ht := by
    have h1 := S.R_nonneg t a b c ht
    have h2 := S'.R_nonneg t a b c ht
    have h3 := S.R_doppelt t a b c ht
    have h4 := S'.R_doppelt t a b c ht
    have h5 := S.R_nonneg (2 * t) a b c (by omega)
    have h6 := S'.R_nonneg (2 * t) a b c (by omega)
    have h7 := add_le (add_le h3 h4) (mul_le h5 h3 h6 h4)
    refine le_trans h7 ?_
    generalize S.R t a b c = x at *
    generalize S'.R t a b c = y at *
    have p := mul_nonneg h1 h2
    refine le_aus (mul_nonneg (mul_nonneg (zahl_nonneg (K := K) 2) p) (add_nonneg one_nonneg (add_nonneg h1 h2))) ?_
    show _ = 2 * (x * y) * (1 + (x + y))
    clear h1 h2 h3 h4 h5 h6 h7 p; grind +ring
  R_schwarz t a b c ht := by
    have a0 := S.R_nonneg t a b c ht
    have a1 := S.R_nonneg (t + 1) a b c (by omega)
    have a2 := S.R_nonneg (t + 2) a b c (by omega)
    have b0 := S'.R_nonneg t a b c ht
    have b1 := S'.R_nonneg (t + 1) a b c (by omega)
    have b2 := S'.R_nonneg (t + 2) a b c (by omega)
    have ha := S.R_schwarz t a b c ht
    have hb := S'.R_schwarz t a b c ht
    generalize S.R t a b c = x0 at *
    generalize S.R (t + 1) a b c = x1 at *
    generalize S.R (t + 2) a b c = x2 at *
    generalize S'.R t a b c = y0 at *
    generalize S'.R (t + 1) a b c = y1 at *
    generalize S'.R (t + 2) a b c = y2 at *
    -- die gemischten Glieder
    have hab := mul_le (mul_nonneg a1 a1) ha (mul_nonneg b1 b1) hb
    have m1 := Mitte (x := x1 * y1) (mul_nonneg a0 b2) (mul_nonneg a2 b0) (by
      refine le_trans (le_trans (le_aus (le_refl 0) ?_) hab) (le_aus (le_refl 0) ?_) <;> (clear ha hb hab; grind +ring))
    have m2 := mul_le (mul_nonneg a1 a1) ha (mul_nonneg (zahl_nonneg (K := K) 2) b1) (Mitte b0 b2 hb)
    have m3 := mul_le (mul_nonneg b1 b1) hb (mul_nonneg (zahl_nonneg (K := K) 2) a1) (Mitte a0 a2 ha)
    have s1 := add_nonneg (add_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (add_nonneg (sub_nonneg.2 hab)
      (add_nonneg (sub_nonneg.2 m1) (add_nonneg (sub_nonneg.2 m2) (sub_nonneg.2 m3))))
    refine le_aus s1 ?_
    show _ = x0 * x2 - x1 * x1 + (y0 * y2 - y1 * y1) + (x0 * x2 * (y0 * y2) - x1 * x1 * (y1 * y1) +
      (x0 * y2 + x2 * y0 - 2 * (x1 * y1) + (x0 * x2 * (y0 + y2) - x1 * x1 * (2 * y1) +
        (y0 * y2 * (x0 + x2) - y1 * y1 * (2 * x1)))))
    clear ha hb hab m1 m2 m3 s1; grind +ring

/-- **Satz 8.** S sei eine Zustandssumme mit den Eigenschaften, die Satz 1 benutzt, und Zn i seien die
    Zustandssummen mit Fluss, beliebig viele. Zu jedem Würfel M und jeder Zahl g < 1 gibt es eine andere
    Zustandssumme S' mit denselben Eigenschaften und Zustandssummen Zn' i mit Fluss, sodass in allen Kästen
    dieselben Verhältnisse Zn/Z stehen und im Würfel M ein weiterer Zustand je Zeitschritt mindestens g wiegt.
    Aus den Eigenschaften und den Verhältnissen allein folgt also keine Schranke g < 1 und damit keine Lücke.
    Wie im Dokument wird ein zweites Feld daneben gestellt, das nicht auf das erste wirkt; hier ist es das
    Beispiel aus Dok. 425 mit einem einzigen weiteren Zustand statt des freien Felds. -/
theorem Satz8 (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (S : FeineZustandssumme K) {I : Type}
    (Zn : I → Nat → Nat → Nat → Nat → K) (M : Nat) (hM : 0 < M) (g : K) (hg : 0 ≤ g) (hg1 : g < 1) :
    ∃ (S' : FeineZustandssumme K) (Zn' : I → Nat → Nat → Nat → Nat → K) (w : K),
      (∀ i a b c d, Zn' i a b c d * S.Z a b c d = Zn i a b c d * S'.Z a b c d) ∧
      g ≤ w ∧ w ≤ 1 ∧ ∀ t, 0 < t → w ^ t ≤ S'.R t M M M := by
  have hM3 : 0 < M * M * M := Nat.mul_pos (Nat.mul_pos hM hM) hM
  obtain ⟨T, hT⟩ := hK (alsK (M * M * M) : K) (fun h => Geordnet.nicht_selbst (0 : K) (by
    have := alsK_pos (K := K) e hM3; rwa [h] at this))
  obtain ⟨T0, hTk⟩ := kehr e hM3 hT
  have T1 : T ≤ 1 := by
    have := hTk 1 (by omega)
    rwa [show (alsK 1 : K) * T = T from CommRing.one_mul T] at this
  -- v = 1 − (1 − g)/M³ und w = v^(M³) ≥ g
  have g0 := sub_nonneg.2 (le_of_lt hg1)
  have p1 := mul_nonneg g0 T0
  have v1 : 1 + -((1 - g) * T) ≤ 1 := le_aus p1 (by clear hT; grind +ring)
  have v0 : 0 ≤ 1 + -((1 - g) * T) := by
    have h1 := mul_le g0 (le_aus hg (by clear hT; grind +ring) : 1 - g ≤ 1) T0 T1
    rw [CommRing.mul_one] at h1
    exact le_trans (sub_nonneg.2 h1) (le_aus (le_refl 0) (by clear hT h1; grind +ring))
  have hB := Potenz_linear v0 (M * M * M)
  have e1 : 1 + alsK (M * M * M) * -((1 - g) * T) = g := by
    have : 1 + alsK (M * M * M) * -((1 - g) * T) = 1 - (1 - g) * (alsK (M * M * M) * T) := by
      generalize (alsK (M * M * M) : K) = n; clear hT hB; grind +ring
    rw [this, hT]; clear hT hB this; grind +ring
  rw [e1] at hB
  generalize hv : 1 + -((1 - g) * T) = v at *
  refine ⟨neben S (FeinesBeispiel e v v0 v1), fun i a b c d => Zn i a b c d * (FeinesBeispiel e v v0 v1).Z a b c d,
    v ^ (M * M * M), ?_, hB, pow_le_eins v0 v1 _, ?_⟩
  · intro i a b c d
    show Zn i a b c d * (FeinesBeispiel e v v0 v1).Z a b c d * S.Z a b c d =
      Zn i a b c d * (S.Z a b c d * (FeinesBeispiel e v v0 v1).Z a b c d)
    rw [CommRing.mul_assoc, CommRing.mul_comm (S.Z a b c d)]
  · intro t ht
    show _ ≤ S.R t M M M + v ^ (t * M * M * M) + S.R t M M M * v ^ (t * M * M * M)
    have h1 := S.R_nonneg t M M M ht
    have h2 : (v ^ (M * M * M)) ^ t = v ^ (t * M * M * M) := by
      rw [← FfgftPilot.Dok421Winkel.pot_mal]
      congr 1
      rw [Nat.mul_comm, Nat.mul_assoc t, Nat.mul_assoc t]
    rw [h2]
    have h3 := pow_nonneg v0 (t * M * M * M)
    refine le_aus (add_nonneg h1 (mul_nonneg h1 h3)) ?_
    generalize v ^ (t * M * M * M) = x
    generalize S.R t M M M = y
    clear hT hB e1 hv h1 h2 h3; grind +ring

end

/-! ## Der verschobene Kasten -/

section
open FfgftPilot.GitterD4 (V dot roots)
open FfgftPilot.Dok431Torus (D4 V_ext vielf)

/-- Die Punkte, an denen man wieder am Anfang ist, in Einheiten von L; die erste Zahl ist die Zeit, die drei
    anderen sind der Ort. Eine Raumseite ist 2 lang. k-mal die Zeit L mit je einer halben Seite Verschiebung in
    jeder Raumrichtung, dazu a, b und c Umläufe um die Raumseiten. -/
def Anfang (v : V) : Prop := ∃ k a b c : Int, v = ⟨k, k + 2 * a, k + 2 * b, k + 2 * c⟩

/-- Die Punkte des gerade geschlossenen Kastens mit der Zeitseite L. -/
def Gerade (v : V) : Prop := ∃ k a b c : Int, v = ⟨k, 2 * a, 2 * b, 2 * c⟩

/-- Es sind genau die Punkte, bei denen alle vier Zahlen gerade oder alle vier ungerade sind. -/
theorem Anfang_iff (v : V) : Anfang v ↔ v.a % 2 = v.b % 2 ∧ v.a % 2 = v.c % 2 ∧ v.a % 2 = v.d % 2 := by
  constructor
  · rintro ⟨k, a, b, c, rfl⟩
    refine ⟨?_, ?_, ?_⟩ <;> simp only <;> omega
  · rintro ⟨h1, h2, h3⟩
    refine ⟨v.a, (v.b - v.a) / 2, (v.c - v.a) / 2, (v.d - v.a) / 2, V_ext rfl ?_ ?_ ?_⟩ <;>
      simp only <;> omega

/-- Zeit und Raum zählen gleich: Tauscht man die Zeit mit einer Raumrichtung, so bleibt die Menge der
    Punkte dieselbe. Beim gerade geschlossenen Kasten ist das nicht so. -/
theorem Zeit_wie_Raum :
    (∀ t x y w, Anfang ⟨t, x, y, w⟩ ↔ Anfang ⟨x, t, y, w⟩) ∧
    (∀ t x y w, Anfang ⟨t, x, y, w⟩ ↔ Anfang ⟨y, x, t, w⟩) ∧
    (∀ t x y w, Anfang ⟨t, x, y, w⟩ ↔ Anfang ⟨w, x, y, t⟩) ∧
    (Gerade ⟨1, 0, 0, 0⟩ ∧ ¬ Gerade ⟨0, 1, 0, 0⟩) := by
  refine ⟨?_, ?_, ?_, ⟨1, 0, 0, 0, rfl⟩, ?_⟩
  · intro t x y w; rw [Anfang_iff, Anfang_iff]; simp only; omega
  · intro t x y w; rw [Anfang_iff, Anfang_iff]; simp only; omega
  · intro t x y w; rw [Anfang_iff, Anfang_iff]; simp only; omega
  · rintro ⟨k, a, b, c, h⟩
    have := congrArg V.b h
    simp only at this
    omega

/-- Die sechzehn schrägen Wege: die Zeit L und in jeder Raumrichtung eine halbe Seite, vor oder zurück. -/
def schraeg : List V :=
  [1, -1].flatMap fun t => [1, -1].flatMap fun x => [1, -1].flatMap fun y => [1, -1].map fun w => (⟨t, x, y, w⟩ : V)
/-- Die sechs Wege einmal um eine Raumseite. -/
def umRaum : List V := [⟨0, 2, 0, 0⟩, ⟨0, -2, 0, 0⟩, ⟨0, 0, 2, 0⟩, ⟨0, 0, -2, 0⟩, ⟨0, 0, 0, 2⟩, ⟨0, 0, 0, -2⟩]
/-- Die zwei Wege nur durch die Zeit, die doppelte Strecke. -/
def durchZeit : List V := [⟨2, 0, 0, 0⟩, ⟨-2, 0, 0, 0⟩]

/-- **Vierundzwanzig gleich lange Wege.** Jeder Punkt außer dem Anfang selbst hat mindestens die Länge einer
    Raumseite, 2 (Längenquadrat 4). Genau so lang sind die 16 schrägen, die 6 um den Raum und die 2 durch die
    Zeit, zusammen 24 verschiedene, und keine anderen. -/
theorem Vierundzwanzig :
    (∀ v, Anfang v → v ≠ ⟨0, 0, 0, 0⟩ → 4 ≤ dot v v) ∧
    (∀ v, Anfang v ∧ dot v v = 4 ↔ v ∈ schraeg ++ umRaum ++ durchZeit) ∧
    schraeg.length = 16 ∧ umRaum.length = 6 ∧ durchZeit.length = 2 ∧
    (schraeg ++ umRaum ++ durchZeit).Nodup ∧ (schraeg ++ umRaum ++ durchZeit).length = 24 := by
  -- ein Quadrat a² < 9 gibt −2 ≤ a ≤ 2
  have klein : ∀ a b c d : Int, a * a + b * b + c * c + d * d ≤ 4 → -2 ≤ a ∧ a ≤ 2 := by
    intro a b c d h
    have q : ∀ x : Int, 0 ≤ x * x := by
      intro x
      rcases Int.le_total 0 x with h | h
      · exact Int.mul_nonneg h h
      · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
    have h1 := q b; have h2 := q c; have h3 := q d
    constructor
    · rcases Int.lt_or_le a (-2) with h4 | h4
      · have h5 : 0 ≤ (-3 - a) * (3 - a) := Int.mul_nonneg (by omega) (by omega)
        have h6 : (-3 - a) * (3 - a) = a * a - 9 := by grind +ring
        omega
      · exact h4
    · rcases Int.lt_or_le 2 a with h4 | h4
      · have h5 : 0 ≤ (a - 3) * (a + 3) := Int.mul_nonneg (by omega) (by omega)
        have h6 : (a - 3) * (a + 3) = a * a - 9 := by grind +ring
        omega
      · exact h4
  -- also liegen alle in Frage kommenden Punkte unter den 5⁴ mit Zahlen von −2 bis 2
  have alle : ∀ t ∈ [-2, -1, 0, 1, 2], ∀ x ∈ [-2, -1, 0, 1, 2], ∀ y ∈ [-2, -1, 0, 1, 2],
      ∀ w ∈ [-2, -1, 0, 1, (2 : Int)],
      (t % 2 = x % 2 ∧ t % 2 = y % 2 ∧ t % 2 = w % 2 ∧ t * t + x * x + y * y + w * w ≤ 4) →
      ((⟨t, x, y, w⟩ : V) = ⟨0, 0, 0, 0⟩ ∨
        (t * t + x * x + y * y + w * w = 4 ∧ (⟨t, x, y, w⟩ : V) ∈ schraeg ++ umRaum ++ durchZeit)) := by
    decide +kernel
  have bereich : ∀ v, Anfang v → dot v v ≤ 4 →
      v = ⟨0, 0, 0, 0⟩ ∨ (dot v v = 4 ∧ v ∈ schraeg ++ umRaum ++ durchZeit) := by
    rintro ⟨t, x, y, w⟩ hv h
    rw [Anfang_iff] at hv
    simp only [dot] at h hv ⊢
    have h1 := klein t x y w h
    have h2 := klein x t y w (by omega)
    have h3 := klein y t x w (by omega)
    have h4 := klein w t x y (by omega)
    have mem : ∀ a : Int, -2 ≤ a ∧ a ≤ 2 → a ∈ [-2, -1, 0, 1, (2 : Int)] := by
      intro a ha
      simp only [List.mem_cons, List.not_mem_nil, or_false]
      omega
    exact alle t (mem t h1) x (mem x h2) y (mem y h3) w (mem w h4) ⟨hv.1, hv.2.1, hv.2.2, h⟩
  have liste : ∀ v ∈ schraeg ++ umRaum ++ durchZeit,
      (v.a % 2 = v.b % 2 ∧ v.a % 2 = v.c % 2 ∧ v.a % 2 = v.d % 2) ∧ dot v v = 4 := by decide +kernel
  refine ⟨?_, ?_, by decide, by decide, by decide, by decide +kernel, by decide⟩
  · intro v hv h0
    rcases Int.lt_or_le (dot v v) 4 with h | h
    · rcases bereich v hv (by omega) with h1 | h1
      · exact absurd h1 h0
      · omega
    · exact h
  · intro v
    constructor
    · rintro ⟨hv, h⟩
      rcases bereich v hv (by omega) with h1 | h1
      · subst h1; exact absurd h (by decide)
      · exact h1.2
    · intro h
      have := liste v h
      exact ⟨(Anfang_iff v).2 this.1, this.2⟩

/-- Die Abbildung (a, b, c, d) ↦ (a + b, a − b, c + d, c − d): eine Drehspiegelung, die alle Längen um √2
    streckt. -/
def dreh2 (x : V) : V := ⟨x.a + x.b, x.a - x.b, x.c + x.d, x.c - x.d⟩

/-- **Die Punkte bilden das Gitter D4.** `dreh2` bildet D4 umkehrbar auf die Punkte ab, an denen man wieder am
    Anfang ist, und das Skalarprodukt zweier Punkte ist das Doppelte des Skalarprodukts ihrer Urbilder. Die 24
    kürzesten Wege sind genau die Bilder der 24 kürzesten Vektoren von D4. -/
theorem Anfang_ist_D4 :
    (∀ v, Anfang v ↔ ∃ x, D4 x ∧ dreh2 x = v) ∧ (∀ x y, dreh2 x = dreh2 y → x = y) ∧
    (∀ x y, dreh2 (x.add y) = (dreh2 x).add (dreh2 y)) ∧ (∀ x y, dot (dreh2 x) (dreh2 y) = 2 * dot x y) ∧
    (∀ v, v ∈ schraeg ++ umRaum ++ durchZeit ↔ v ∈ roots.map dreh2) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro v
    rw [Anfang_iff]
    constructor
    · rintro ⟨h1, h2, h3⟩
      refine ⟨⟨(v.a + v.b) / 2, (v.a - v.b) / 2, (v.c + v.d) / 2, (v.c - v.d) / 2⟩, ?_, ?_⟩
      · simp only [D4]; omega
      · apply V_ext <;> simp only [dreh2] <;> omega
    · rintro ⟨x, hx, rfl⟩
      simp only [D4] at hx
      simp only [dreh2]
      omega
  · intro x y h
    have h1 := congrArg V.a h
    have h2 := congrArg V.b h
    have h3 := congrArg V.c h
    have h4 := congrArg V.d h
    simp only [dreh2] at h1 h2 h3 h4
    apply V_ext <;> omega
  · intro x y
    apply V_ext <;> simp only [dreh2, V.add] <;> omega
  · intro x y
    simp only [dreh2, dot]
    grind +ring
  · intro v
    constructor
    · intro h
      exact (by decide +kernel : ∀ v ∈ schraeg ++ umRaum ++ durchZeit, v ∈ roots.map dreh2) v h
    · intro h
      exact (by decide +kernel : ∀ v ∈ roots.map dreh2, v ∈ schraeg ++ umRaum ++ durchZeit) v h

/-- Die Abbildung zum verschobenen Kasten, mit einer einzigen Raumrichtung: Die Punkte sind (k, k + 2a). Es
    gibt genau vier kürzeste Wege, (±1, ±1), und eine Vierteldrehung (t, x) ↦ (−x, t) lässt das Muster gleich. Beim
    gerade geschlossenen Kasten, (k, 2a), sind es nur zwei, (±1, 0), und die Vierteldrehung ändert das Muster. -/
theorem Bild_eine_Raumrichtung :
    (∀ t x : Int, t % 2 = x % 2 → (t, x) ≠ (0, 0) → 2 ≤ t * t + x * x) ∧
    (∀ t x : Int, (t % 2 = x % 2 ∧ t * t + x * x = 2) ↔ (t, x) ∈ [(1, 1), (1, -1), (-1, 1), (-1, -1)]) ∧
    (∀ t x : Int, t % 2 = x % 2 ↔ (-x) % 2 = t % 2) ∧
    (∀ t x : Int, x % 2 = 0 → (t, x) ≠ (0, 0) → 1 ≤ t * t + x * x) ∧
    (∀ t x : Int, (x % 2 = 0 ∧ t * t + x * x = 1) ↔ (t, x) ∈ [(1, 0), (-1, 0)]) ∧
    ¬ ∀ t x : Int, x % 2 = 0 ↔ t % 2 = 0 := by
  have q : ∀ x : Int, 0 ≤ x * x := by
    intro x
    rcases Int.le_total 0 x with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  -- x² ≥ 4, sobald x außerhalb von −1, 0, 1 liegt
  have g : ∀ x : Int, x = -1 ∨ x = 0 ∨ x = 1 ∨ (x ≠ -1 ∧ x ≠ 0 ∧ x ≠ 1 ∧ 4 ≤ x * x) := by
    intro x
    rcases Int.lt_or_le x (-1) with h | h
    · have h1 : 0 ≤ (-2 - x) * (2 - x) := Int.mul_nonneg (by omega) (by omega)
      have h2 : (-2 - x) * (2 - x) = x * x - 4 := by grind +ring
      omega
    · rcases Int.lt_or_le 1 x with h' | h'
      · have h1 : 0 ≤ (x - 2) * (x + 2) := Int.mul_nonneg (by omega) (by omega)
        have h2 : (x - 2) * (x + 2) = x * x - 4 := by grind +ring
        omega
      · omega
  have haupt : ∀ t x : Int, (t % 2 = x % 2 → (t, x) ≠ (0, 0) → 2 ≤ t * t + x * x) ∧
      ((t % 2 = x % 2 ∧ t * t + x * x = 2) ↔ (t, x) ∈ [(1, 1), (1, -1), (-1, 1), (-1, -1)]) ∧
      (x % 2 = 0 → (t, x) ≠ (0, 0) → 1 ≤ t * t + x * x) ∧
      ((x % 2 = 0 ∧ t * t + x * x = 1) ↔ (t, x) ∈ [(1, 0), (-1, 0)]) := by
    intro t x
    have h1 := q t; have h2 := q x
    simp only [List.mem_cons, Prod.mk.injEq, List.not_mem_nil, or_false, ne_eq, _root_.not_and]
    rcases g t with rfl | rfl | rfl | ht <;> rcases g x with rfl | rfl | rfl | hx <;>
      refine ⟨?_, ?_, ?_, ?_⟩ <;> omega
  refine ⟨fun t x => (haupt t x).1, fun t x => (haupt t x).2.1, fun t x => by omega,
    fun t x => (haupt t x).2.2.1, fun t x => (haupt t x).2.2.2, fun h => ?_⟩
  have := h 1 0
  omega

end

/-! ## Anhang B, zwei Vakua: der strenge Fall -/

section
open FfgftPilot.Ordnung FfgftPilot.Dok425
variable {K : Type} [CommRing K] [Geordnet K]

/-- Bleibt neben den beiden gleich schweren Vakua noch etwas übrig, ist also R > 1, so ist
    Z(L)² > 2·Z(2L) und damit x(L) streng größer als ln 2. -/
theorem Zwei_Vakua_streng (S : FeineZustandssumme K) (t s₁ s₂ s₃ : Nat) (ht : 0 < t)
    (h : 1 < S.R t s₁ s₂ s₃) :
    2 * S.Z (2 * t) s₁ s₂ s₃ < S.Z t s₁ s₂ s₃ * S.Z t s₁ s₂ s₃ := by
  have e : (1 : K) ≠ 0 := by
    intro h1
    have h2 := Geordnet.mal _ _ (sub_pos.2 h) (sub_pos.2 h)
    have h3 : (S.R t s₁ s₂ s₃ - 1) * (S.R t s₁ s₂ s₃ - 1) = 0 := by
      have : ∀ x : K, x = 1 * x := fun x => by grind +ring
      rw [this ((S.R t s₁ s₂ s₃ - 1) * (S.R t s₁ s₂ s₃ - 1)), h1]; grind +ring
    rw [h3] at h2; exact Geordnet.nicht_selbst 0 h2
  rw [S.summe t _ _ _ ht, S.summe (2 * t) _ _ _ (by omega), Nat.two_mul t, CommRing.pow_add,
    ← Nat.two_mul t]
  have hv := pow_pos e (S.vak_pos s₁ s₂ s₃) t
  have h1 := S.R_faellt t (2 * t) s₁ s₂ s₃ ht (by omega)
  have h0 := S.R_nonneg t s₁ s₂ s₃ ht
  generalize S.vak s₁ s₂ s₃ ^ t = v at *
  generalize S.R t s₁ s₂ s₃ = a at *
  generalize S.R (2 * t) s₁ s₂ s₃ = b at *
  have ha : (0 : K) < 1 + a := by
    have h2 := lt_of_lt_of_le (one_pos e) (show (1 : K) ≤ 1 + a from le_aus h0 (by clear h h1 h0 hv e; grind +ring))
    exact h2
  have p := Geordnet.mal _ _ (Geordnet.mal _ _ hv hv) (Geordnet.mal _ _ ha (sub_pos.2 h))
  have q := mul_nonneg (le_of_lt (Geordnet.mal _ _ hv hv)) (mul_nonneg (zahl_nonneg (K := K) 2) (sub_nonneg.2 h1))
  have q' : v * v * ((1 + a) * (a - 1)) ≤ v * v * ((1 + a) * (a - 1)) + v * v * (2 * (a - b)) :=
    le_aus q (by clear p q ha h h1 h0 hv e; grind +ring)
  apply sub_pos.1
  have e1 : v * (1 + a) * (v * (1 + a)) - 2 * (v * v * (1 + b)) =
      v * v * ((1 + a) * (a - 1)) + v * v * (2 * (a - b)) := by clear p q q' ha h h1 h0 hv e; grind +ring
  rw [e1]; exact lt_of_lt_of_le p q'

end

end FfgftPilot.Dok428
