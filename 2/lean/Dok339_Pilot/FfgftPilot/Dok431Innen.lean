/-
  Dok. 431 (FFGFT pur) — Die Innenwelt: T·m = 1 und die Ziffern 0, +1, −1 mit 1 + 1 + 1 = 0

  Bewiesen (im Lean-Prüfkern, ohne Mathlib), für jede Zahl von Ziffern:
  * Satz 1: Eine Abbildung nach außen, die Plus erhält, schickt alles auf null; eine Abbildung in
    die positiven Zahlen, die Mal erhält, gibt jeder Zahl den Wert 1.
  * Grundgleichung z³ − z = T + m: Verschieben, Tauschen und Umkehren der Vorzeichen sind
    Symmetrien. Mit x = z² − 1 und y = T − m liegt jede Lösung auf der Kurve E.
  * Ohne Nullteiler: Ihr eigener Partner ist eine Zahl nur bei +1 und −1; x³ = 1 gilt nur für x = 1;
    unter den Größen uT + vm ändern sich nur die mit u = v beim Tausch nicht.
  Abgezählt:
  * bis vier Ziffern: Paare, Gruppen unter dem Takt, Lösungen von z³ − z = s; die Spur ist bis auf
    das Vorzeichen die einzige von null verschiedene Größe, die sich beim Zusammenzählen mitzählt
    und die der Takt nicht ändert (2 bis 4 Ziffern);
  * bis sechs Ziffern: Phasensummen −1, 5, 8, −7, −31, −10, gleich −(λⁿ + λ̄ⁿ), und Satz 3 mit den
    Platzzahlen 3, 15, 36, 75, 213, 720, innen gezählt und außen gemessen;
  * bei vier Ziffern: zwölf verschiedene Symmetrien der 66 Lösungen; die Rundensumme der 75 Plätze
    ist ihr −5-Faches und bei 25 Plätzen null, jeder Weg aus gleichen Schritten ist nach höchstens
    15 zurück; 54 der 81 Zahlen haben eine Spur ungleich null; Gegenproben mit T·m = a und T − m;
  * von den 720 Umordnungen der sechs Stellen mit T = m erhalten genau sechs alle Doppelverhältnisse.

  Nicht Gegenstand des Beweises: dass zur Grundgleichung eine Fläche mit zwei Löchern und ein Torus
  mit vier Richtungen gehört (Satz 2); dass jede Symmetrie der Fläche, vom Takt abgesehen, von einer
  gebrochen linearen Abbildung der z-Geraden kommt; Satz 3 für alle n (Moisio, Hasse); dass die
  Formeln für Sehne und Tangente auf E eine Gruppe geben; und jede physikalische Lesart, etwa dass
  3700/27 gleich 1/α ist.
-/
import FfgftPilot.Dok431Takt

namespace FfgftPilot.Dok431Innen

/-! ## Satz 1: kein glatter Weg nach außen (für jede Zahl von Ziffern) -/

/-- Satz 1 (a). Innen ist x + x + x = 0. Eine Abbildung f, die Plus erhält, schickt dann alles auf
    null, sobald außen r + r = r nur für r = 0 gilt und r + r + r = 0 nur für r = 0. Beides gilt
    in den ganzen, rationalen, reellen und komplexen Zahlen. -/
theorem Satz1a {K R : Type} (pl : K → K → K) (o : K) (PL : R → R → R) (O : R)
    (innen : ∀ x, pl (pl x x) x = o) (oo : pl o o = o)
    (aussen2 : ∀ r, PL r r = r → r = O) (aussen3 : ∀ r, PL (PL r r) r = O → r = O)
    (f : K → R) (hf : ∀ x y, f (pl x y) = PL (f x) (f y)) : ∀ x, f x = O := by
  intro x
  have h0 : f o = O := aussen2 _ (by rw [← hf, oo])
  exact aussen3 _ (by rw [← hf, ← hf, innen, h0])

/-- Dasselbe für die ganzen Zahlen ohne weitere Annahmen. -/
theorem Satz1a_ganz {K : Type} (pl : K → K → K) (o : K) (innen : ∀ x, pl (pl x x) x = o)
    (oo : pl o o = o) (f : K → Int) (hf : ∀ x y, f (pl x y) = f x + f y) : ∀ x, f x = 0 :=
  Satz1a pl o (· + ·) 0 innen oo (fun r h => by simp only at h; omega)
    (fun r h => by simp only at h; omega) f hf

/-- Was man von den positiven Zahlen braucht: Malnehmen, die Eins und eine Ordnung, die beim
    Malnehmen erhalten bleibt. -/
structure Positiv (R : Type) where
  mal : R → R → R
  eins : R
  kleiner : R → R → Prop
  mal_eins : ∀ r, mal r eins = r
  nicht_selbst : ∀ r, ¬ kleiner r r
  weiter : ∀ r s t, kleiner r s → kleiner s t → kleiner r t
  dreiteilung : ∀ r, kleiner r eins ∨ r = eins ∨ kleiner eins r
  mitgehen : ∀ t r s, kleiner r s → kleiner (mal t r) (mal t s)

/-- rᵏ⁺¹. -/
def Positiv.pot {R : Type} (P : Positiv R) (r : R) : Nat → R
  | 0 => r
  | k + 1 => P.mal (P.pot r k) r

/-- Unter den positiven Zahlen hat nur die 1 eine Potenz, die 1 ist. -/
theorem Positiv.nur_eins {R : Type} (P : Positiv R) (r : R) (k : Nat) (h : P.pot r k = P.eins) :
    r = P.eins := by
  have auf : P.kleiner P.eins r → ∀ k, P.kleiner P.eins (P.pot r k) := by
    intro h1 k
    induction k with
    | zero => exact h1
    | succ k ih =>
      have := P.mitgehen (P.pot r k) _ _ h1
      rw [P.mal_eins] at this
      exact P.weiter _ _ _ ih this
  have ab : P.kleiner r P.eins → ∀ k, P.kleiner (P.pot r k) P.eins := by
    intro h1 k
    induction k with
    | zero => exact h1
    | succ k ih =>
      have := P.mitgehen (P.pot r k) _ _ h1
      rw [P.mal_eins] at this
      exact P.weiter _ _ _ this ih
  rcases P.dreiteilung r with h1 | h1 | h1
  · exact absurd (h ▸ ab h1 k) (P.nicht_selbst _)
  · exact h1
  · exact absurd (h ▸ auf h1 k) (P.nicht_selbst _)

/-- xᵏ⁺¹ innen. -/
def potK {K : Type} (ml : K → K → K) (x : K) : Nat → K
  | 0 => x
  | k + 1 => ml (potK ml x k) x

/-- Satz 1 (b). Hat x innen eine Potenz, die 1 ist (das gilt in jeder endlichen Welt für jedes
    x ≠ 0), so gibt eine Abbildung in die positiven Zahlen, die Mal erhält, ihm den Wert 1. -/
theorem Satz1b {K R : Type} (ml : K → K → K) (e : K) (P : Positiv R) (ee : ml e e = e)
    (f : K → R) (hf : ∀ x y, f (ml x y) = P.mal (f x) (f y))
    (x : K) (k : Nat) (hx : potK ml x k = e) : f x = P.eins := by
  have hp : ∀ k, f (potK ml x k) = P.pot (f x) k := by
    intro k
    induction k with
    | zero => rfl
    | succ k ih => rw [potK, hf, ih, Positiv.pot]
  have he : f e = P.eins := by
    have h2 : P.mal (f e) (f e) = f e := by rw [← hf, ee]
    rcases P.dreiteilung (f e) with h1 | h1 | h1
    · have := P.mitgehen (f e) _ _ h1
      rw [P.mal_eins, h2] at this
      exact absurd this (P.nicht_selbst _)
    · exact h1
    · have := P.mitgehen (f e) _ _ h1
      rw [P.mal_eins, h2] at this
      exact absurd this (P.nicht_selbst _)
  exact P.nur_eins _ k (by rw [← hp, hx, he])

/-- Die Annahmen sind erfüllbar: Über den Logarithmus sind die Potenzen einer festen Zahl die
    ganzen Zahlen mit Plus. -/
def Positiv.beispiel : Positiv Int where
  mal := (· + ·)
  eins := 0
  kleiner := (· < ·)
  mal_eins := Int.add_zero
  nicht_selbst := by intro r; omega
  weiter := by intro r s t h1 h2; omega
  dreiteilung := by intro r; omega
  mitgehen := fun t _ _ h => Int.add_lt_add_left h t

/-! ## Die Grundgleichung z³ − z = T + m in jeder Welt mit 1 + 1 + 1 = 0 -/

section
open Lean.Grind
set_option grind.warning false

variable {α : Type} [CommRing α] [IsCharP α 3]

/-- Der Takt x ↦ x³ verträgt sich mit Plus und Mal. -/
theorem Takt_Plus (x y : α) : (x + y) ^ 3 = x ^ 3 + y ^ 3 := by grind +ring
theorem Takt_Mal (x y : α) : (x * y) ^ 3 = x ^ 3 * y ^ 3 := by grind +ring

/-- Die drei Arten von Symmetrien: z um eine Ziffer verschieben, T und m tauschen, alle Vorzeichen
    umkehren. -/
theorem Symmetrie_Verschieben (z s : α) (h : z ^ 3 - z = s) : (z + 1) ^ 3 - (z + 1) = s := by
  grind +ring
theorem Symmetrie_Tausch (T m z : α) (h1 : T * m = 1) (h2 : z ^ 3 - z = T + m) :
    m * T = 1 ∧ z ^ 3 - z = m + T := by grind +ring
theorem Symmetrie_Vorzeichen (T m z : α) (h1 : T * m = 1) (h2 : z ^ 3 - z = T + m) :
    -T * -m = 1 ∧ (-z) ^ 3 - -z = -T + -m := by grind +ring

/-- Umkehren und Verschieben: −(−z + 1) = z − 1 (hier z + 1 + 1). Das Umkehren macht aus dem Schritt
    um +1 den um −1, und es verträgt sich mit dem Takt. -/
theorem Umkehren_und_Verschieben (z : α) :
    -(-z + 1) = z + 1 + 1 ∧ ((-z) ^ 3 : α) = -(z ^ 3 : α) := by
  constructor <;> grind +ring

/-- Jede Lösung der Grundgleichung gibt mit x = z² − 1 und y = T − m einen Punkt der Kurve E,
    y² = x³ + x² − 1. -/
theorem Weg_nach_E (T m z : α) (h1 : T * m = 1) (h2 : z ^ 3 - z = T + m) :
    (T - m) ^ 2 = (z ^ 2 - 1) ^ 3 + (z ^ 2 - 1) ^ 2 - 1 := by grind +ring

/-- Dreimal um eine Ziffer verschoben, ist man wieder bei z. -/
theorem drei_Loesungen (z : α) : (z + 1 + 1 + 1) = z := by grind +ring

/-- Ihr eigener Partner ist eine Zahl nur, wenn sie +1 oder −1 ist; in jeder Welt, in der ein Produkt
    nur null ist, wenn ein Faktor null ist. -/
theorem eigener_Partner (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (x : α)
    (h : x * x = 1) : x = 1 ∨ x = -1 := by
  have h1 : (x - 1) * (x + 1) = 0 := by grind +ring
  rcases nullteiler _ _ h1 with h2 | h2
  · left; grind +ring
  · right; grind +ring

/-- Eine Drittelphase gibt es innen nicht: x³ = 1 nur für x = 1. -/
theorem keine_Drittelphase_allgemein (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (x : α)
    (h : x ^ 3 = 1) : x = 1 := by
  have h1 : (x - 1) * ((x - 1) * (x - 1)) = 0 := by grind +ring
  have h2 : x - 1 = 0 := by
    rcases nullteiler _ _ h1 with h2 | h2
    · exact h2
    · rcases nullteiler _ _ h2 with h3 | h3 <;> exact h3
  grind +ring

/-- Unter den Größen u·T + v·m mit Ziffern u, v ändern sich genau die mit u = v beim Tausch nicht. -/
theorem nur_die_Summe (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (T m u v : α)
    (hTm : T - m ≠ 0) (h : u * T + v * m = u * m + v * T) : u = v := by
  have h1 : (u - v) * (T - m) = 0 := by grind +ring
  rcases nullteiler _ _ h1 with h2 | h2
  · grind +ring
  · exact absurd h2 hTm

end

/-! ## Rechnen mit n Ziffern -/

/-- Eine Zahl der Welt mit n Ziffern ist a₀ + a₁x + … + aₙ₋₁xⁿ⁻¹ mit Ziffern 0, 1, 2 (2 steht
    für −1), gespeichert als a₀ + a₁·256 + a₂·256² + …; x ist also 256. Die Rechenregel ist
    xⁿ = x + c mit c = 2 für n = 3 und 5 und c = 1 für n = 2, 4 und 6. -/
def c : Nat → Nat
  | 3 => 2
  | 5 => 2
  | _ => 1

/-- Jede der n Stellen durch ihren Rest beim Teilen durch 3 ersetzen. -/
def rest : Nat → Nat → Nat
  | 0, _ => 0
  | n + 1, a => Nat.add (Nat.mod (Nat.mod a 256) 3) (Nat.mul 256 (rest n (Nat.div a 256)))

def plus (n a b : Nat) : Nat := rest n (Nat.add a b)
def neg (n a : Nat) : Nat := rest n (Nat.mul 2 a)

/-- a·b: Das Produkt der gespeicherten Zahlen enthält die Produktsummen der Ziffern ohne
    Übertrag. Der Teil ab xⁿ wird mit xⁿ = x + c zurückgerechnet. -/
def mal (n a b : Nat) : Nat :=
  let p := Nat.mul a b
  let h := Nat.div p (Nat.pow 256 n)
  rest n (Nat.add (Nat.mod p (Nat.pow 256 n)) (Nat.mul h (Nat.add 256 (c n))))

/-- Der Takt. -/
def takt (n a : Nat) : Nat := mal n a (mal n a a)

/-- Spur: Summe über alle n Takte einer Runde. -/
def spurAb (n : Nat) : Nat → Nat → Nat
  | 0, _ => 0
  | k + 1, a => plus n a (spurAb n k (takt n a))
def spur (n a : Nat) : Nat := spurAb n n a

/-- Erzeuger: x, bei einer Ziffer −1. -/
def g : Nat → Nat
  | 1 => 2
  | _ => 256

def potenzen (n : Nat) : Nat → Nat → List Nat
  | 0, _ => []
  | k + 1, a => a :: potenzen n k (mal n a (g n))

/-- Die 3ⁿ − 1 von null verschiedenen Zahlen als 1, g, g², … -/
def einheiten (n : Nat) : List Nat := potenzen n (3 ^ n - 1) 1
/-- Alle 3ⁿ Zahlen. -/
def welt (n : Nat) : List Nat := 0 :: einheiten n
/-- Zu jeder Zahl T = gᵏ das m = g⁻ᵏ, in derselben Reihenfolge. -/
def partner (n : Nat) : List Nat := 1 :: ((einheiten n).drop 1).reverse
/-- Alle Paare (T, m). -/
def paare (n : Nat) : List (Nat × Nat) := (einheiten n).zip (partner n)

def zaehle (l : List Nat) (a : Nat) : Nat := l.countP (Nat.beq a)

/-- g hat genau die Ordnung 3ⁿ − 1: Unter 1, g, g², … kommt die 1 vor der letzten Potenz nicht wieder
    und die 0 nie, und danach folgt wieder 1. Alle Zahlen außer 0 sind also Potenzen von g und haben
    einen Kehrwert; zusammen mit den Rechengesetzen ist die Welt der Körper mit 3ⁿ Zahlen. -/
theorem Ordnung_von_g : [1, 2, 3, 4, 5, 6].all (fun n =>
    (einheiten n).length == 3 ^ n - 1 && zaehle (einheiten n) 1 == 1 && zaehle (einheiten n) 0 == 0 &&
    mal n ((einheiten n).getLastD 0) (g n) == 1) = true := by
  decide +kernel

/-- Alle Rechengesetze für Plus und Mal bis drei Ziffern, dazu 1 + 1 + 1 = 0. -/
theorem Rechengesetze : [1, 2, 3].all (fun n => (welt n).all fun a =>
    plus n a 0 == a && mal n 1 a == a && plus n a (neg n a) == 0 && plus n (plus n a a) a == 0 &&
    (welt n).all fun b => mal n a b == mal n b a && plus n a b == plus n b a &&
      (welt n).all fun d => mal n (mal n a b) d == mal n a (mal n b d) &&
        plus n (plus n a b) d == plus n a (plus n b d) &&
        mal n a (plus n b d) == plus n (mal n a b) (mal n a d)) = true := by
  decide +kernel

/-- Bei vier Ziffern genügt es, die Gesetze für das Malnehmen mit x zu prüfen, denn jede Zahl außer
    0 ist eine Potenz von x. Bei fünf und sechs Ziffern sind es die Gesetze für das Rechnen mit
    Polynomen modulo xⁿ − x − c; sie sind hier nicht eigens geprüft. -/
theorem Rechengesetze_81 : (welt 4).all (fun a => (welt 4).all fun b =>
    mal 4 a b == mal 4 b a && mal 4 (mal 4 256 a) b == mal 4 256 (mal 4 a b) &&
    mal 4 256 (plus 4 a b) == plus 4 (mal 4 256 a) (mal 4 256 b)) = true := by
  decide +kernel

/-! ## Paare, Takt und Spur -/

/-- T·m = 1 für alle Paare (bis sechs Ziffern). Bis vier Ziffern: T = m nur für +1 und −1, und es
    bleiben 0, 3, 12 und 39 Paare mit T ≠ m, wenn (T, m) und (m, T) als eines zählen. -/
theorem Paare : [1, 2, 3, 4, 5, 6].all (fun n => (paare n).all fun p => mal n p.1 p.2 == 1) = true ∧
    [1, 2, 3, 4].map (fun n => ((paare n).filter fun p => p.1 == p.2).map (·.1)) =
      [[1, 2], [1, 2], [1, 2], [1, 2]] ∧
    [1, 2, 3, 4].map (fun n => ((paare n).countP fun p => p.1 != p.2) / 2) = [0, 3, 12, 39] := by
  decide +kernel

/-- Nach n Takten ist jede Zahl wieder an ihrer Stelle (bis sechs Ziffern). Bis vier Ziffern lässt
    der Takt genau drei Zahlen stehen; bei vier Ziffern sind nach zwei Takten neun zurück. Daraus
    folgen die Gruppen 9 = 3 + 3·2, 27 = 3 + 8·3, 81 = 3 + 3·2 + 18·4. -/
theorem Takt_Gruppen :
    [1, 2, 3, 4, 5, 6].all (fun n => (welt n).all fun a => (Nat.repeat (takt n) n a) == a) = true ∧
    [1, 2, 3, 4].map (fun n => (welt n).countP fun a => takt n a == a) = [3, 3, 3, 3] ∧
    (welt 4).countP (fun a => takt 4 (takt 4 a) == a) = 9 := by
  decide +kernel

/-- Bis vier Ziffern abgezählt: x³ = 1 nur für x = 1 (allgemein: `keine_Drittelphase_allgemein`). -/
theorem keine_Drittelphase :
    [1, 2, 3, 4].map (fun n => (welt n).filter fun a => takt n a == 1) = [[1], [1], [1], [1]] := by
  decide +kernel

/-- i² = −1 gibt es bei 9 und 81 Zahlen, nicht bei 27. -/
theorem Zahl_i : [1, 2, 3, 4].map (fun n => (welt n).countP fun a => mal n a a == 2) = [0, 2, 0, 2] := by
  decide +kernel

/-- Die Spur ist eine Ziffer (bis vier Ziffern). -/
theorem Spur_ist_Ziffer : [1, 2, 3, 4].all (fun n => (welt n).all fun a => spur n a < 3) = true := by
  decide +kernel

/-- Eine Größe, die sich beim Zusammenzählen mitzählt, ist durch ihre Werte f₀, …, fₙ₋₁ auf
    1, x, …, xⁿ⁻¹ festgelegt; f ist wie eine Zahl gespeichert. -/
def groesse : Nat → Nat → Nat → Nat
  | 0, _, _ => 0
  | n + 1, f, a => Nat.mod (Nat.add (Nat.mul (Nat.mod f 256) (Nat.mod a 256))
      (groesse n (Nat.div f 256) (Nat.div a 256))) 3

/-- Bei 2, 3 und 4 Ziffern: Von den 3ⁿ Größen dieser Art lässt der Takt genau drei unverändert, 0 und
    ± die Spur. -/
theorem Spur_einzig : [2, 3, 4].all (fun n =>
    let fest := (welt n).filter fun f => (List.range n).all fun i =>
      groesse n f (takt n (256 ^ i)) == groesse n f (256 ^ i)
    fest.length == 3 && (welt n).any fun f => fest.contains f && fest.contains (neg n f) &&
      (welt n).all fun a => groesse n f a == spur n a) = true := by
  decide +kernel

/-! ## Die Phasensummen und die Zahl der Lösungen -/

/-- Zahl der Paare, deren Summe T + m die Spur 0, +1, −1 hat. -/
def verteilung (n : Nat) : List Nat :=
  let sp := (paare n).map fun p => spur n (plus n p.1 p.2)
  [zaehle sp 0, zaehle sp 1, zaehle sp 2]

/-- Phasensumme Pₙ = Σ ω^Spur(T+m) = c₀ + c₁ω + c₂ω²; wegen c₁ = c₂ und ω + ω² = −1 ist das
    c₀ − c₁. -/
def P (n : Nat) : Int :=
  let v := verteilung n
  (v.getD 0 0 : Int) - (v.getD 1 0 : Int)

theorem Phasensummen :
    [1, 2, 3, 4, 5, 6].map verteilung =
      [[0, 1, 1], [6, 1, 1], [14, 6, 6], [22, 29, 29], [60, 91, 91], [236, 246, 246]] ∧
    [1, 2, 3, 4, 5, 6].map P = [-1, 5, 8, -7, -31, -10] := by
  decide +kernel

/-- Dieselben Zahlen, außen gerechnet: Pₙ = −(λⁿ + λ̄ⁿ) für n = 1 bis 6. -/
theorem innen_gleich_aussen :
    [1, 2, 3, 4, 5, 6].all (fun n => P n == -Dok431Takt.S n) = true := by
  decide +kernel

/-- Zuwachs z³ − z eines Takts. -/
def zuwachs (n z : Nat) : Nat := plus n (takt n z) (neg n z)

/-- z³ − z = s hat genau drei Lösungen, wenn die Spur von s null ist, und sonst keine (bis vier
    Ziffern). -/
theorem drei_oder_keine : [1, 2, 3, 4].all (fun n =>
    let bild := (welt n).map (zuwachs n)
    (welt n).all fun s => zaehle bild s == if spur n s == 0 then 3 else 0) = true := by
  decide +kernel

/-- Alle Lösungen (T, m, z) der Grundgleichung. -/
def loesungen (n : Nat) : List (Nat × Nat × Nat) :=
  let zz := (welt n).map fun z => (z, zuwachs n z)
  (paare n).flatMap fun p =>
    let s := plus n p.1 p.2
    (zz.filter fun q => Nat.beq q.2 s).map fun q => (p.1, p.2, q.1)

/-! ## Die zwölf Symmetrien -/

/-- Verschiebung um b, Tausch t, Vorzeichen v. -/
def sym (n : Nat) (b : Nat) (t v : Bool) (x : Nat × Nat × Nat) : Nat × Nat × Nat :=
  let y := if t then (x.2.1, x.1, plus n x.2.2 b) else (x.1, x.2.1, plus n x.2.2 b)
  if v then (neg n y.1, neg n y.2.1, neg n y.2.2) else y

def alle_sym : List (Nat × Bool × Bool) :=
  [0, 1, 2].flatMap fun b => [false, true].flatMap fun t => [false, true].map fun v => (b, t, v)

def gleich (x y : Nat × Nat × Nat) : Bool :=
  Nat.beq x.1 y.1 && Nat.beq x.2.1 y.2.1 && Nat.beq x.2.2 y.2.2

/-- Bei vier Ziffern hat die Grundgleichung 66 Lösungen. Jede der zwölf Symmetrien ordnet sie um,
    und keine zwei wirken gleich. -/
theorem zwoelf_Symmetrien :
    let L := loesungen 4
    L.length = 66 ∧ alle_sym.length = 12 ∧
    (alle_sym.all fun s => L.all fun x => L.any fun y => gleich (sym 4 s.1 s.2.1 s.2.2 x) y) = true ∧
    (alle_sym.all fun s => alle_sym.all fun r => s == r ||
      L.any fun x => !gleich (sym 4 s.1 s.2.1 s.2.2 x) (sym 4 r.1 r.2.1 r.2.2 x)) = true := by
  decide +kernel

/-- Zu jedem z gehören zwei Lösungen, die der Tausch ineinander überführt; nur an sechs Stellen
    fallen sie zusammen, nämlich für z³ − z = ±1 (T = m = ∓1). Alle sechs liegen in der Welt mit
    drei Ziffern. -/
def stellen : List Nat := (welt 3).filter fun z => mal 3 (zuwachs 3 z) (zuwachs 3 z) == 1

def minus (n a b : Nat) : Nat := plus n a (neg n b)

/-- Alle Umordnungen einer Liste. -/
def einfuegen (a : Nat) : List Nat → List (List Nat)
  | [] => [[a]]
  | b :: l => (a :: b :: l) :: (einfuegen a l).map (b :: ·)
def umordnungen : List Nat → List (List Nat)
  | [] => [[]]
  | a :: l => (umordnungen l).flatMap (einfuegen a)

/-- Haben die Punkte (z₀, z₁, z₂, zᵢ) und (w₀, w₁, w₂, wᵢ) dasselbe Doppelverhältnis? -/
def doppel (z w : List Nat) (i : Nat) : Bool :=
  let d := fun (l : List Nat) j k => minus 3 (l.getD j 0) (l.getD k 0)
  Nat.beq (mal 3 (mal 3 (d z 0 2) (d z 1 i)) (mal 3 (d w 0 i) (d w 1 2)))
    (mal 3 (mal 3 (d z 0 i) (d z 1 2)) (mal 3 (d w 0 2) (d w 1 i)))

/-- Von den 720 Umordnungen der sechs Stellen erhalten genau sechs alle Doppelverhältnisse. Gebrochen
    lineare Abbildungen der z-Geraden erhalten sie immer, es gibt also höchstens sechs, die die
    sechs Stellen auf sich abbilden. Dass jede Symmetrie der Fläche, vom Takt abgesehen, bis auf den
    Tausch von einer solchen Abbildung kommt, ist bekannt und hier nicht bewiesen; damit sind es
    2·6 = 12. -/
theorem genau_sechs_auf_der_Geraden :
    stellen.length = 6 ∧ (umordnungen stellen).length = 720 ∧
    ((umordnungen stellen).countP fun w =>
      doppel stellen w 3 && doppel stellen w 4 && doppel stellen w 5) = 6 := by
  decide +kernel

/-! ## Satz 3, linke Seite: die Plätze auf E -/

/-- Zahl der Plätze auf E, der Kurve y² = x³ + x² − 1, bei n Ziffern, mit dem Start. -/
def plaetze (n : Nat) : Nat :=
  let quadrate := (welt n).map fun y => mal n y y
  1 + ((welt n).map fun x => zaehle quadrate (plus n (takt n x) (plus n (mal n x x) 2))).sum

/-- Satz 3 für n = 1 bis 6: innen gezählt, mit der Phasensumme gerechnet und außen gemessen. -/
theorem Satz3 : [1, 2, 3, 4, 5, 6].map plaetze = [3, 15, 36, 75, 213, 720] ∧
    [1, 2, 3, 4, 5, 6].map (fun n => 3 ^ n + 1 + P n) = [3, 15, 36, 75, 213, 720] ∧
    [1, 2, 3, 4, 5, 6].map Dok431Takt.N = [3, 15, 36, 75, 213, 720] := by
  decide +kernel

/-! ### Die 75 Plätze der Viererrunde -/

/-- Kehrwert bei vier Ziffern: a⁷⁹ mit 79 = 64 + 8 + 4 + 2 + 1. -/
def quad (a : Nat) : Nat := mal 4 a a
def kehr (a : Nat) : Nat :=
  let a2 := quad a; let a4 := quad a2; let a8 := quad a4; let a64 := quad (quad (quad a8))
  mal 4 a64 (mal 4 a8 (mal 4 a4 (mal 4 a2 a)))

/-- Punkte von E, `none` ist der Start. -/
abbrev Punkt := Option (Nat × Nat)
def negP : Punkt → Punkt
  | none => none
  | some (x, y) => some (x, neg 4 y)
def taktP : Punkt → Punkt
  | none => none
  | some (x, y) => some (takt 4 x, takt 4 y)
/-- Zusammenzählen auf E mit Sehne und Tangente: Steigung l = (y₂ − y₁)/(x₂ − x₁) oder, bei gleichen
    Punkten, 2x/(2y) = x/y; x₃ = l² − 1 − x₁ − x₂, y₃ = l(x₁ − x₃) − y₁. -/
def plusP : Punkt → Punkt → Punkt
  | none, q => q
  | p, none => p
  | some (x1, y1), some (x2, y2) =>
    let auf := fun (l : Nat) =>
      let x3 := minus 4 (plus 4 (quad l) 2) (plus 4 x1 x2)
      some (x3, minus 4 (mal 4 l (minus 4 x1 x3)) y1)
    if Nat.beq x1 x2 then
      if Nat.beq (plus 4 y1 y2) 0 then none else auf (mal 4 x1 (kehr y1))
    else auf (mal 4 (minus 4 y2 y1) (kehr (minus 4 x2 x1)))
def beqP : Punkt → Punkt → Bool
  | none, none => true
  | some (a, b), some (c, d) => Nat.beq a c && Nat.beq b d
  | _, _ => false

/-- Alle Punkte von E bei vier Ziffern. -/
def E81 : List Punkt :=
  let w := (welt 4).map fun y => (y, quad y)
  none :: (welt 4).flatMap fun x =>
    let r := plus 4 (takt 4 x) (plus 4 (quad x) 2)
    (w.filter fun q => Nat.beq q.2 r).map fun q => some (x, q.1)

/-- P + Takt P + Takt² P + Takt³ P. -/
def rundensumme (p : Punkt) : Punkt :=
  let q := plusP p (taktP p)
  plusP q (taktP (taktP q))
def fuenf (p : Punkt) : Punkt := let q := plusP p p; plusP (plusP q q) p

/-- Auf allen 75 Plätzen gilt Takt² − Takt + 3 = 0, und die Rundensumme ist das −5-Fache. -/
theorem Takt_auf_E : E81.length = 75 ∧
    (E81.all fun p => beqP (plusP (taktP (taktP p)) (plusP p (plusP p p))) (taktP p)) = true ∧
    (E81.all fun p => beqP (rundensumme p) (negP (fuenf p))) = true := by
  decide +kernel

/-- 75 = 25·3: Bei 25 Plätzen heben sich die vier Takte auf. Die Rundensummen sind die drei Plätze,
    die schon der Takt stehen lässt, jeder kommt 25-mal vor. -/
theorem fuenfundzwanzig_mal_drei :
    (E81.countP fun p => beqP (rundensumme p) none) = 25 ∧
    (E81.filter fun p => beqP (taktP p) p).length = 3 ∧
    ((E81.filter fun p => beqP (taktP p) p).all fun q =>
      (E81.countP fun p => beqP (rundensumme p) q) == 25) = true := by
  decide +kernel

/-- Jeder Weg aus gleichen Schritten ist nach höchstens 15 Schritten zurück: 15P ist immer der
    Start, und es gibt Plätze, bei denen weder 3P noch 5P der Start ist. -/
theorem hoechstens_fuenfzehn :
    (E81.all fun p => let q := fuenf p; beqP (plusP q (plusP q q)) none) = true ∧
    (E81.any fun p => !beqP (fuenf p) none && !beqP (plusP p (plusP p p)) none) = true := by
  decide +kernel

/-! ## Zahlen, die nach außen etwas zeigen, und Gegenproben -/

/-- Von den 81 Zahlen mit vier Ziffern haben 27 die Spur null, 54 = 2·3³ nicht. -/
theorem vierundfuenfzig :
    (welt 4).countP (fun a => Nat.beq (spur 4 a) 0) = 27 ∧
    (welt 4).countP (fun a => !Nat.beq (spur 4 a) 0) = 54 ∧ 54 = 2 * 3 ^ 3 := by
  decide +kernel

/-- Zählt man statt der Zahlen die 80 Paare (T, m), so haben 58 Summen eine Spur ungleich null. -/
theorem achtundfuenfzig : (paare 4).length = 80 ∧
    ((paare 4).countP fun p => !Nat.beq (spur 4 (plus 4 p.1 p.2)) 0) = 58 := by
  decide +kernel

/-- (74/75)·(7500/54) = 3700/27, über Kreuz malgenommen. Dass das 1/α ist, ist eine Setzung. -/
theorem siebenunddreissighundert : 74 * 7500 * 27 = 3700 * (75 * 54) := by decide

/-- Platzzahl der Viererrunde für Paare mit T·m = gˢ statt T·m = 1, nach der Formel
    3⁴ + 1 + c₀ − c₁ aus Satz 3 (nicht auf einer Kurve abgezählt). -/
def platzzahl (t : List Nat) (s : Nat) : Nat :=
  let sp := (List.range 80).map fun k =>
    Nat.mod (Nat.add (t.getD k 0) (t.getD (Nat.mod (Nat.sub (Nat.add s 80) k) 80) 0)) 3
  82 + zaehle sp 0 - zaehle sp 1

/-- Gegenprobe: Es kommen nur Vielfache von 3 zwischen 66 und 99 vor, und die 75 bei fünf der
    80 möglichen Produkte. -/
theorem andere_Produkte :
    let t := (einheiten 4).map (spur 4)
    let l := (List.range 80).map (platzzahl t)
    l.getD 0 0 = 75 ∧ (l.all fun k => k % 3 == 0 && 66 ≤ k && k ≤ 99) = true ∧ l.count 75 = 5 := by
  decide +kernel

/-- Gegenprobe: Mit T − m statt T + m hätte die Viererrunde nach derselben Formel 96 Plätze. Bei
    einer Ziffer ist T − m für beide Paare null, die Phasensumme also 2 = −t; das gibt t = −2 und
    die Rundensumme 4 (`Dok431Takt.Differenz_statt_Summe`). -/
theorem Differenz_statt_Summe :
    let sp := fun n => (paare n).map fun p => spur n (minus n p.1 p.2)
    82 + zaehle (sp 4) 0 - zaehle (sp 4) 1 = 96 ∧ zaehle (sp 4) 1 = zaehle (sp 4) 2 ∧
    sp 1 = [0, 0] := by
  decide +kernel

end FfgftPilot.Dok431Innen
