/-
  Dok. 336, 341, 344 — Clifford-Algebra Cl(6) über GF(9)

  GF(9) = GF(3)[i], i² = −1; ein Element a + bi wird als a + 3b ∈ {0, …, 8} kodiert
  (−1 ↦ 2, i ↦ 3, −i ↦ 6). Cl(6) wird durch 8×8-Matrizen dargestellt (Pauli-Tensoren);
  die Paare (e₁,e₃), (e₂,e₆), (e₄,e₅) sitzen auf je einem Tensorfaktor.

  Bewiesen (vollständige Durchrechnung im Lean-Prüfkern, ohne Mathlib):
  * Clifford-Relationen; alle 63 nichttrivialen Blades haben Spur 0, die 64 Blades sind also
    linear unabhängig und die Darstellung ist treu.
  * Dok. 341: das 5-Blade-Element hat Ordnung genau 26, das reine Element ebenso, Y hat
    Ordnung genau 182 = 2·7·13, Y²⁶ hat Ordnung 7. In Cl(3) kann es keine Ordnung 13 geben.
  * Dok. 341: N₀ = e₁e₂ − e₁e₃ + e₂e₃ ist nilpotent, (1 + N₀)³ = 1.
  * Dok. 344, Sätze A und B: N_k² = N_k, N³ = N, N⁴ = N². Der Weg dahin ist etwas anders als
    dort notiert: N² = −(b₁b₂ + b₁b₃ + b₂b₃) mit b_k = −iB_k ist rein vom Grad 4; in der
    Zerlegung N² = N + X hat X auch einen Grad-2-Anteil und erfüllt X² = −X.
  * Dok. 344, Satz C: (1 + N)(1 + jE₇) = Vss[0] mit E₇ = −e₁⋯e₆.
  * Dok. 341: σ hält Vss[0], Vss[2], Vss[4] fest und vertauscht Vss[1] → Vss[3] → Vss[5] zyklisch.
  * Dok. 344, Satz F: mit P = Σ ap_k (1 + jE₇) gilt (V_k + P)² = −V_k genau für gerade k.
    Mit dem anderen Vorzeichen, P' = Σ ap_k (1 − jE₇), gilt dasselbe genau für ungerade k,
    und alle sechs Vakua erfüllen für sich V² = −V und V³ = V. Die Eigenschaft trennt also
    gerade und ungerade Vakua relativ zur Wahl von P: Σ ap_k vernichtet die geraden von links,
    die ungeraden von rechts.
-/

namespace FfgftPilot.CliffordGF9

/-! ## Körper und Matrizen -/

/-- Addition und Multiplikation in GF(9), wie sie definiert sind … -/
def gaddDef (x y : Nat) : Nat := (x % 3 + y % 3) % 3 + 3 * ((x / 3 + y / 3) % 3)
def gmulDef (x y : Nat) : Nat :=
  ((x % 3) * (y % 3) + 2 * ((x / 3) * (y / 3))) % 3 +
    3 * (((x % 3) * (y / 3) + (x / 3) * (y % 3)) % 3)

/-- … und als Tabellen (Ziffern zur Basis 9), damit der Prüfkern schneller rechnet. -/
def tabA : Nat := 96051920073429517465643282160833405478053728016721738867077621179668491191620
def tabM : Nat := 134933521601014739983835492958995385744646755219336662194622111016280497100512
def gadd (x y : Nat) : Nat := tabA / 9 ^ (9 * x + y) % 9
def gmul (x y : Nat) : Nat := tabM / 9 ^ (9 * x + y) % 9

/-- Die Tabellen stimmen in allen 81 Fällen mit der Definition überein. -/
theorem tabellen : (List.range 9).all (fun x => (List.range 9).all fun y =>
    gadd x y == gaddDef x y && gmul x y == gmulDef x y) = true := by decide +kernel

abbrev Mat := List (List Nat)

def dot (u v : List Nat) : Nat := (List.zipWith gmul u v).foldr gadd 0
def transp (B : Mat) (n : Nat) : Mat := (List.range n).map fun j => B.map fun r => r.getD j 0
def mm (A B : Mat) : Mat := let T := transp B 8; A.map fun r => T.map fun c => dot r c
def add (A B : Mat) : Mat := List.zipWith (List.zipWith gadd) A B
def smul (c : Nat) (A : Mat) : Mat := A.map fun r => r.map (gmul c)
def one : Mat := (List.range 8).map fun i => (List.range 8).map fun j => if i = j then 1 else 0
def null : Mat := List.replicate 8 (List.replicate 8 0)
def spur (A : Mat) : Nat := ((List.range 8).map fun i => (A.getD i []).getD i 0).foldr gadd 0

/-- Kronecker-Produkt dreier 2×2-Matrizen; Index i = 4i₁ + 2i₂ + i₃. -/
def kron3 (A B C : Mat) : Mat :=
  let g (M : Mat) (i j : Nat) := (M.getD i []).getD j 0
  (List.range 8).map fun i => (List.range 8).map fun j =>
    gmul (g A (i / 4) (j / 4)) (gmul (g B (i / 2 % 2) (j / 2 % 2)) (g C (i % 2) (j % 2)))

def I2 : Mat := [[1, 0], [0, 1]]
def X : Mat := [[0, 1], [1, 0]]
def Y : Mat := [[0, 6], [3, 0]]
def Z : Mat := [[1, 0], [0, 2]]

/-- Erzeuger e₁, …, e₆. -/
def e : Nat → Mat
  | 1 => kron3 X I2 I2
  | 3 => kron3 Y I2 I2
  | 2 => kron3 Z X I2
  | 6 => kron3 Z Y I2
  | 4 => kron3 Z Z X
  | 5 => kron3 Z Z Y
  | _ => null

/-- Clifford-Relationen: e_i² = 1, e_i e_j = −e_j e_i. -/
theorem clifford : [1,2,3,4,5,6].all (fun i => [1,2,3,4,5,6].all fun j =>
    if i = j then mm (e i) (e i) == one else mm (e i) (e j) == smul 2 (mm (e j) (e i))) = true := by
  decide +kernel

/-- Blade e_{i₁}e_{i₂}⋯ und Elemente als Liste (Blade, Koeffizient). -/
def blade (s : List Nat) : Mat := s.foldr (fun i acc => mm (e i) acc) one
def elt (t : List (List Nat × Nat)) : Mat :=
  t.foldr (fun p acc => add (smul p.2 (blade p.1)) acc) null

def teilmengen : List Nat → List (List Nat)
  | [] => [[]]
  | x :: xs => let r := teilmengen xs; r ++ r.map (x :: ·)

/-- Alle 63 nichttrivialen Blades haben Spur 0, die Eins hat Spur 8 = −1 ≠ 0. Weil Produkte
    zweier Blades bis aufs Vorzeichen wieder Blades sind, ist die Spurform auf den 64 Blades
    diagonal ohne Nullen: sie sind linear unabhängig, die Darstellung ist treu. -/
theorem blades_unabhaengig :
    (teilmengen [1,2,3,4,5,6]).length = 64 ∧
    (teilmengen [1,2,3,4,5,6]).all (fun s => if s = [] then spur (blade s) == 2
      else spur (blade s) == 0) = true := by
  decide +kernel

/-- Potenz durch wiederholtes Quadrieren (Bits von n, höchstes zuerst). -/
def pw (A : Mat) (bits : List Bool) : Mat :=
  bits.foldl (fun acc b => let q := mm acc acc; if b then mm q A else q) one

def b26 : List Bool := [true, true, false, true, false]
def b13 : List Bool := [true, true, false, true]
def b7 : List Bool := [true, true, true]
def bitsNat (b : List Bool) : Nat := b.foldl (fun s x => 2 * s + if x then 1 else 0) 0

theorem bits_ok : bitsNat b26 = 26 ∧ bitsNat b13 = 13 ∧ bitsNat b7 = 7 := by decide +kernel

/-! ## Elemente der Ordnung 26, 182 und 7 (Dok. 341) -/

/-- X = −(1+i)e₁e₂ + (1+i)e₁e₂e₃e₆ + (1−i)e₁e₂e₅e₆ + (1+i)e₁e₄e₅e₆ − e₁e₂e₃e₄e₆. -/
def r26 : Mat := elt [([1,2], 8), ([1,2,3,6], 4), ([1,2,5,6], 7), ([1,4,5,6], 4), ([1,2,3,4,6], 2)]

/-- Ordnung genau 26: X²⁶ = 1, X¹³ ≠ 1, X² ≠ 1. -/
theorem ordnung_26 : pw r26 b26 = one ∧ pw r26 b13 ≠ one ∧ mm r26 r26 ≠ one := by decide +kernel

/-- Reine Koeffizienten: X = i·e₃ + i·e₂e₅ + i·e₃e₆ + e₄e₆ + e₃e₅e₆, ebenfalls Ordnung 26. -/
def r26rein : Mat := elt [([3], 3), ([2,5], 3), ([3,6], 3), ([4,6], 1), ([3,5,6], 1)]

theorem ordnung_26_rein :
    pw r26rein b26 = one ∧ pw r26rein b13 ≠ one ∧ mm r26rein r26rein ≠ one := by decide +kernel

/-- Y = i·e₁e₂e₃ − e₁e₃e₆ + e₂e₃e₄ − e₂e₄e₆ − i·e₄e₅e₆ − e₁e₂e₄e₅. -/
def y : Mat :=
  elt [([1,2,3], 3), ([1,3,6], 2), ([2,3,4], 1), ([2,4,6], 2), ([4,5,6], 6), ([1,2,4,5], 2)]

/-- Ordnung genau 182 = 2·7·13: Y¹⁸² = 1, aber Y⁹¹, Y²⁶ und Y¹⁴ sind nicht 1.
    x7 = Y²⁶ hat damit Ordnung 7. -/
theorem ordnung_182 :
    let y26 := pw y b26
    pw y26 b7 = one ∧ y26 ≠ one ∧ mm (pw y b7) (pw y b7) ≠ one ∧ pw (pw y b13) b7 ≠ one := by
  decide +kernel

/-- Einheitengruppe von Cl(3) ≅ M₂(GF(9)) ⊕ M₂(GF(9)): |GL₂(GF(9))| = (81−1)(81−9) = 5760 ist
    nicht durch 13 teilbar; erst GL₃ bringt den Faktor 9³ − 1 = 728 = 8·7·13. -/
theorem keine_13_in_cl3 : (81 - 1) * (81 - 9) = 5760 ∧ 5760 % 13 ≠ 0 ∧ 9 ^ 3 - 1 = 8 * 7 * 13 := by
  decide +kernel

/-- Nilpotentes Element (a+b+c)(abc) = e₁e₂ − e₁e₃ + e₂e₃ und die unipotente Ordnung 3. -/
def n0 : Mat := elt [([1,2], 1), ([1,3], 2), ([2,3], 1)]

theorem unipotent :
    n0 = mm (add (e 1) (add (e 2) (e 3))) (blade [1,2,3]) ∧ mm n0 n0 = null ∧
    (let u := add one n0; mm u (mm u u) = one ∧ u ≠ one) ∧
    (let v := add (smul 2 one) n0; mm v (mm v v) = smul 2 one) ∧
    [4,5,6].all (fun i => mm n0 (e i) == mm (e i) n0) = true ∧ mm n0 (e 1) ≠ mm (e 1) n0 := by
  decide +kernel

/-! ## Zahloperator (Dok. 341, 344 Sätze A und B) -/

/-- b_k = −i·B_k für die Witt-Paare {1,3}, {2,6}, {4,5}. -/
def b1 : Mat := smul 6 (blade [1,3])
def b2 : Mat := smul 6 (blade [2,6])
def b3 : Mat := smul 6 (blade [4,5])
def N : Mat := add b1 (add b2 b3)
def Nk (b : Mat) : Mat := add (smul 2 one) b

theorem witt_paare : mm b1 b1 = one ∧ mm b2 b2 = one ∧ mm b3 b3 = one ∧
    mm b1 b2 = mm b2 b1 ∧ mm b1 b3 = mm b3 b1 ∧ mm b2 b3 = mm b3 b2 := by decide +kernel

/-- Satz A: N_k² = N_k, und N₁ + N₂ + N₃ = N, weil −3 = 0 ist. -/
theorem idempotente : [b1, b2, b3].all (fun b => mm (Nk b) (Nk b) == Nk b) = true ∧
    add (Nk b1) (add (Nk b2) (Nk b3)) = N := by decide +kernel

/-- Satz B: N³ = N und N⁴ = N². -/
theorem tripotent : mm N (mm N N) = N ∧ mm (mm N N) (mm N N) = mm N N := by decide +kernel

/-- N² ist rein vom Grad 4. Ein gemischtes Produkt N₁N₂ hat dagegen Anteile vom Grad 0, 2 und 4,
    und X = N² − N ist nicht idempotent, sondern erfüllt X² = −X. -/
theorem N_quadrat :
    mm N N = elt [([1,2,3,6], 2), ([1,3,4,5], 1), ([2,4,5,6], 1)] ∧
    mm (Nk b1) (Nk b2) = elt [([], 1), ([1,3], 3), ([2,6], 3), ([1,2,3,6], 1)] ∧
    (let x := add (mm N N) (smul 2 N); mm x x = smul 2 x ∧ mm x x ≠ x) := by
  decide +kernel

/-- N ist hier diagonal; die Eigenwerte 0, 1, −1 kommen 2-, 3- und 3-mal vor. -/
theorem eigenwerte :
    N = (List.range 8).map (fun i => (List.range 8).map fun j =>
      if i = j then [0, 1, 1, 2, 1, 2, 2, 0].getD i 0 else 0) := by decide +kernel

/-! ## Vakua (Dok. 341, 344 Sätze C und F) -/

/-- jE₇ = i·E₇ mit Dougs Vorzeichen E₇ = −e₁⋯e₆. -/
def jE7 : Mat := smul 6 (blade [1,2,3,4,5,6])

/-- Die sechs Vakua, wie in `pruef_341_vakuum_witt_z3.py` notiert (Indizes ab 1). -/
def vssL : Nat → List (List Nat × Nat)
  | 0 => [([],1),([1,3],6),([2,6],6),([4,5],6),([1,2,3,6],1),([1,3,4,5],2),([2,4,5,6],2),([1,2,3,4,5,6],6)]
  | 1 => [([],1),([1,3],3),([2,5],3),([4,6],3),([1,2,3,5],1),([1,3,4,6],2),([2,4,5,6],1),([1,2,3,4,5,6],6)]
  | 2 => [([],1),([1,5],6),([2,3],6),([4,6],6),([1,2,3,5],2),([1,4,5,6],1),([2,3,4,6],2),([1,2,3,4,5,6],6)]
  | 3 => [([],1),([1,5],3),([2,6],3),([3,4],6),([1,2,5,6],1),([1,3,4,5],1),([2,3,4,6],1),([1,2,3,4,5,6],6)]
  | 4 => [([],1),([1,6],6),([2,5],6),([3,4],3),([1,2,5,6],2),([1,3,4,6],1),([2,3,4,5],1),([1,2,3,4,5,6],6)]
  | 5 => [([],1),([1,6],3),([2,3],3),([4,5],3),([1,2,3,6],2),([1,4,5,6],2),([2,3,4,5],2),([1,2,3,4,5,6],6)]
  | _ => []

def vss (k : Nat) : Mat := elt (vssL k)
def sechs : List Nat := [0, 1, 2, 3, 4, 5]

/-- Satz C: (1 + N)(1 + jE₇) = Vss[0]. -/
theorem konstruktor : mm (add one N) (add one jE7) = vss 0 := by decide +kernel

/-- Alle sechs Vakua erfüllen V² = −V (also V³ = V) und V·jE₇ = V. -/
theorem vakua_projektoren :
    sechs.all (fun k => mm (vss k) (vss k) == smul 2 (vss k) && mm (vss k) jE7 == vss k) = true := by
  decide +kernel

/-- σ: e₁ → e₂ → e₄ → e₁, e₃ → e₆ → e₅ → e₃, angewandt auf die Blades. -/
def sig : Nat → Nat
  | 1 => 2 | 2 => 4 | 4 => 1 | 3 => 6 | 6 => 5 | 5 => 3 | n => n
def vssSig (k : Nat) : Mat := elt ((vssL k).map fun p => (p.1.map sig, p.2))

/-- Gerade Vakua sind fest, die ungeraden bilden einen Dreierzyklus 1 → 3 → 5 → 1. -/
theorem sigma_wirkung :
    vssSig 0 = vss 0 ∧ vssSig 2 = vss 2 ∧ vssSig 4 = vss 4 ∧
    vssSig 1 = vss 3 ∧ vssSig 3 = vss 5 ∧ vssSig 5 = vss 1 := by decide +kernel

/-- ap_k = (e_a + i·e_b)/2 für die drei Witt-Paare; 1/2 = 2 in Charakteristik 3. -/
def ap (a b : Nat) : Mat := smul 2 (add (e a) (smul 3 (e b)))
def apS : Mat := add (ap 1 3) (add (ap 2 6) (ap 4 5))

/-- Bilaterale verschieben N um 1: [N, ap_i ap_j] = ap_i ap_j. -/
theorem bilaterale :
    [(ap 1 3, ap 2 6), (ap 1 3, ap 4 5), (ap 2 6, ap 4 5)].all (fun p =>
      let q := mm p.1 p.2
      add (mm N q) (smul 2 (mm q N)) == q) = true := by decide +kernel

def P : Mat := mm apS (add one jE7)
def P' : Mat := mm apS (add one (smul 2 jE7))
def kollaps (V Q : Mat) : Bool := let w := add V Q; mm w w == smul 2 V

/-- Satz F und sein Spiegelbild: mit P kollabieren genau die geraden, mit P' genau die
    ungeraden Vakua. -/
theorem satz_F :
    sechs.all (fun k => kollaps (vss k) P == (k % 2 == 0)) = true ∧
    sechs.all (fun k => kollaps (vss k) P' == (k % 2 == 1)) = true := by decide +kernel

/-- Der Grund: Σ ap_k vernichtet gerade Vakua von links und ungerade von rechts. -/
theorem links_rechts :
    sechs.all (fun k => (mm apS (vss k) == null) == (k % 2 == 0)) = true ∧
    sechs.all (fun k => (mm (vss k) apS == null) == (k % 2 == 1)) = true := by decide +kernel

end FfgftPilot.CliffordGF9
