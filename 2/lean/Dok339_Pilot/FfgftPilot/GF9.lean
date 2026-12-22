/-
  Dok. 336 — GF(9) und die Sektorpaarung

  GF(9) = GF(3)[i], i² = −1, ein Element a + bi wird als a + 3b ∈ {0, …, 8} kodiert.

  Bewiesen (vollständige Durchrechnung im Lean-Prüfkern, ohne Mathlib):
  * Der Frobenius x ↦ x³ ist die Konjugation a + bi ↦ a − bi; Fixpunkte sind genau GF(3),
    die übrigen sechs Elemente bilden drei Paare.
  * √2 = i in GF(9), denn i² = −1 = 2.
  * Die Norm a² + b² teilt die acht Einheiten in {±1, ±i} (Norm 1) und {±1 ± i} (Norm −1);
    die zweite Klasse sind genau die Elemente der Ordnung 8, die erste die vierten
    Einheitswurzeln.
  * Der kubische Trine-Satz in Charakteristik 3: (1 + N)³ = 1 + N³ gilt, weil 3 ∣ C(3,1), C(3,2);
    in Charakteristik 0 bleibt 1 + 3N (Dok. 336, Punkt „Motivation“).
  * 1² = 2² = 1 modulo 3: als Quadrate sind die Windungen 1 und 2 nicht zu unterscheiden.
-/

namespace FfgftPilot.GF9

def add (x y : Nat) : Nat := (x % 3 + y % 3) % 3 + 3 * ((x / 3 + y / 3) % 3)
def mul (x y : Nat) : Nat :=
  ((x % 3) * (y % 3) + 2 * ((x / 3) * (y / 3))) % 3 +
    3 * (((x % 3) * (y / 3) + (x / 3) * (y % 3)) % 3)
def konj (x : Nat) : Nat := x % 3 + 3 * ((3 - x / 3) % 3)
def norm (x : Nat) : Nat := ((x % 3) * (x % 3) + (x / 3) * (x / 3)) % 3
def pw (x : Nat) : Nat → Nat
  | 0 => 1
  | n + 1 => mul (pw x n) x
def elems : List Nat := List.range 9
def units : List Nat := [1, 2, 3, 4, 5, 6, 7, 8]

/-- Jede Einheit ist invertierbar, und die Multiplikation ist assoziativ und distributiv. -/
theorem koerper :
    units.all (fun a => units.any fun b => mul a b == 1) = true ∧
    elems.all (fun a => elems.all fun b => elems.all fun c =>
      mul (mul a b) c == mul a (mul b c) && mul a (add b c) == add (mul a b) (mul a c)) = true := by
  decide +kernel

/-- Frobenius = Konjugation, und er ist ein Körperautomorphismus der Ordnung 2. -/
theorem frobenius :
    elems.all (fun x => pw x 3 == konj x && konj (konj x) == x) = true ∧
    elems.all (fun x => elems.all fun y =>
      konj (add x y) == add (konj x) (konj y) && konj (mul x y) == mul (konj x) (konj y)) = true := by
  decide +kernel

/-- Fixpunkte {0, 1, −1}, dazu die drei Paare (i, −i), (1+i, 1−i), (−1+i, −1−i). -/
theorem bahnen :
    (elems.filter fun x => konj x == x) = [0, 1, 2] ∧ konj 3 = 6 ∧ konj 4 = 7 ∧ konj 5 = 8 := by
  decide +kernel

theorem wurzel_zwei : mul 3 3 = 2 := by decide +kernel

/-- Normklassen: Norm 1 ⟺ x⁴ = 1; Norm −1 ⟺ Ordnung 8. -/
theorem normklassen :
    (units.filter fun x => norm x == 1) = [1, 2, 3, 6] ∧
    (units.filter fun x => norm x == 2) = [4, 5, 7, 8] ∧
    units.all (fun x => (pw x 4 == 1) == (norm x == 1) && pw x 8 == 1) = true := by
  decide +kernel

/-- Norm x = x·x̄ und multiplikativ. -/
theorem norm_mult : elems.all (fun x => mul x (konj x) == norm x &&
    elems.all fun y => norm (mul x y) == norm x * norm y % 3) = true := by decide +kernel

/-- (1 + n)³ = 1 + n³ in GF(9); über ℤ ist (1 + n)³ − 1 − n³ = 3n(n + 1). -/
theorem trine_char3 : elems.all (fun n => pw (add 1 n) 3 == add 1 (pw n 3)) = true := by
  decide +kernel

theorem quadrate_mod3 : 1 ^ 2 % 3 = 1 ∧ 2 ^ 2 % 3 = 1 := by decide

end FfgftPilot.GF9
