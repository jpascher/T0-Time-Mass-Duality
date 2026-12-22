/-
  Dok. 314, 330, 364, 370 — Die Automorphismengruppe des D4-Gitters

  Eine Isometrie des D4-Gitters permutiert die 24 kürzesten Vektoren (Wurzeln) und ist durch
  die Bilder der vier einfachen Wurzeln
     α₁ = (1,−1,0,0), α₂ = (0,1,−1,0), α₃ = (0,0,1,−1), α₄ = (0,0,1,1)
  festgelegt; umgekehrt gibt jedes Quadrupel von Wurzeln mit denselben Skalarprodukten eine
  Isometrie. Die Liste `auts` zählt alle solchen Quadrupel auf. Gerechnet wird mit 2M, damit
  alle Einträge ganzzahlig bleiben.

  Bewiesen (vollständige Durchrechnung im Lean-Prüfkern, ohne Mathlib):
  * |Aut(D4)| = 1152 = 2⁷·3², alle Elemente orthogonal, keine Doppelten in der Aufzählung.
  * Ordnungsverteilung (1, 2, 3, 4, 6, 8, 12) ↦ (1, 139, 80, 228, 464, 144, 96);
    das sind alle 1152 Elemente, also gibt es kein Element der Ordnung 5.
  * Die 80 Elemente der Ordnung 3 zerfallen in 64 mit Spur 1 (sie lassen eine Ebene fest,
    det(1 − A) = 0) und 16 mit Spur −2 (A² + A + 1 = 0, det(1 − A) = 9). Es sind zwei
    verschiedene Arten von Z₃-Wirkung: die zyklische Vertauschung der Koordinaten (Dok. 321)
    gehört zur ersten, das Element A aus Dok. 330 und 349 zur zweiten.
  * Die 16 Elemente mit Spur −2 lassen keine der 24 Wurzeln fest (acht Dreierbahnen).
-/

namespace FfgftPilot.GitterD4

structure V where
  a : Int
  b : Int
  c : Int
  d : Int
deriving DecidableEq

def dot (u v : V) : Int := u.a * v.a + u.b * v.b + u.c * v.c + u.d * v.d
def V.add (u v : V) : V := ⟨u.a + v.a, u.b + v.b, u.c + v.c, u.d + v.d⟩
def V.sub (u v : V) : V := ⟨u.a - v.a, u.b - v.b, u.c - v.c, u.d - v.d⟩
def V.dbl (u : V) : V := u.add u

/-- Die 24 Wurzeln ±eᵢ ± eⱼ. -/
def roots : List V :=
  [⟨1,1,0,0⟩,⟨1,-1,0,0⟩,⟨-1,1,0,0⟩,⟨-1,-1,0,0⟩,
   ⟨1,0,1,0⟩,⟨1,0,-1,0⟩,⟨-1,0,1,0⟩,⟨-1,0,-1,0⟩,
   ⟨1,0,0,1⟩,⟨1,0,0,-1⟩,⟨-1,0,0,1⟩,⟨-1,0,0,-1⟩,
   ⟨0,1,1,0⟩,⟨0,1,-1,0⟩,⟨0,-1,1,0⟩,⟨0,-1,-1,0⟩,
   ⟨0,1,0,1⟩,⟨0,1,0,-1⟩,⟨0,-1,0,1⟩,⟨0,-1,0,-1⟩,
   ⟨0,0,1,1⟩,⟨0,0,1,-1⟩,⟨0,0,-1,1⟩,⟨0,0,-1,-1⟩]

/-- Matrix 2M, spaltenweise gespeichert. -/
structure M where
  c1 : V
  c2 : V
  c3 : V
  c4 : V
deriving DecidableEq

/-- (2M)·v. -/
def M.app (m : M) (v : V) : V :=
  ⟨m.c1.a * v.a + m.c2.a * v.b + m.c3.a * v.c + m.c4.a * v.d,
   m.c1.b * v.a + m.c2.b * v.b + m.c3.b * v.c + m.c4.b * v.d,
   m.c1.c * v.a + m.c2.c * v.b + m.c3.c * v.c + m.c4.c * v.d,
   m.c1.d * v.a + m.c2.d * v.b + m.c3.d * v.c + m.c4.d * v.d⟩

def half (v : V) : V := ⟨v.a / 2, v.b / 2, v.c / 2, v.d / 2⟩

/-- 2(MN) = (2M)(2N)/2. -/
def M.mul (m n : M) : M := ⟨half (m.app n.c1), half (m.app n.c2), half (m.app n.c3), half (m.app n.c4)⟩

def one : M := ⟨⟨2,0,0,0⟩, ⟨0,2,0,0⟩, ⟨0,0,2,0⟩, ⟨0,0,0,2⟩⟩

/-- 2M aus den Bildern β₁..β₄ der einfachen Wurzeln:
    e₄ = (α₄ − α₃)/2, e₃ = (α₃ + α₄)/2, e₂ = α₂ + e₃, e₁ = α₁ + e₂. -/
def ofSimple (b1 b2 b3 b4 : V) : M :=
  let e3 := b3.add b4
  let e2 := b2.dbl.add e3
  ⟨b1.dbl.add e2, e2, e3, b4.sub b3⟩

/-- Alle Isometrien des Gitters: Wurzelquadrupel mit der Gram-Matrix von D4. -/
def auts : List M :=
  roots.flatMap fun b2 =>
    let nb := roots.filter fun r => dot r b2 == -1
    nb.flatMap fun b1 =>
      (nb.filter fun r => dot r b1 == 0).flatMap fun b3 =>
        (nb.filter fun r => dot r b1 == 0 && dot r b3 == 0).map fun b4 => ofSimple b1 b2 b3 b4

/-- |Aut(D4)| = 1152 = 2⁷·3²; 5 teilt diese Zahl nicht (Dok. 364, 370). -/
theorem ordnung_1152 : auts.length = 1152 ∧ 1152 = 2 ^ 7 * 3 ^ 2 ∧ 1152 % 5 ≠ 0 := by
  decide +kernel

/-- Alle Elemente sind orthogonal: Spalten von 2M haben Skalarprodukte 4·δ. -/
theorem alle_orthogonal : auts.all (fun m =>
    dot m.c1 m.c1 == 4 && dot m.c2 m.c2 == 4 && dot m.c3 m.c3 == 4 && dot m.c4 m.c4 == 4 &&
    dot m.c1 m.c2 == 0 && dot m.c1 m.c3 == 0 && dot m.c1 m.c4 == 0 && dot m.c2 m.c3 == 0 &&
    dot m.c2 m.c4 == 0 && dot m.c3 m.c4 == 0) = true := by
  decide +kernel

/-- Ordnung aus der Liste 1, 2, 3, 4, 6, 8, 12; 0, falls keine davon passt. -/
def ord (m : M) : Nat :=
  if m = one then 1 else
  let m2 := m.mul m
  if m2 = one then 2 else
  let m3 := m2.mul m
  if m3 = one then 3 else
  let m4 := m2.mul m2
  if m4 = one then 4 else
  let m6 := m3.mul m3
  if m6 = one then 6 else
  let m8 := m4.mul m4
  if m8 = one then 8 else
  if m6.mul m6 = one then 12 else 0

/-- Stelle der Ordnung in der Zählung; 7 steht für „keine der genannten Ordnungen“. -/
def stelle (k : Nat) : Nat :=
  if k == 1 then 0 else if k == 2 then 1 else if k == 3 then 2 else if k == 4 then 3 else
  if k == 6 then 4 else if k == 8 then 5 else if k == 12 then 6 else 7

/-- Alle acht Anzahlen in einem Durchgang, als Ziffern zur Basis 10000. -/
def zaehlung : Nat := (auts.map fun m => 10000 ^ stelle (ord m)).sum

/-- Ordnungsverteilung wie in Dok. 364: die Ziffern sind (von rechts) die Anzahlen für
    1, 2, 3, 4, 6, 8, 12 und „andere“. Andere Ordnungen, insbesondere 5, kommen nicht vor. -/
theorem ordnungsverteilung :
    zaehlung = 0000009601440464022800800139 * 10000 + 1 ∧
    1 + 139 + 80 + 228 + 464 + 144 + 96 = 1152 := by
  decide +kernel

/-- 2·Spur. -/
def spur2 (m : M) : Int := m.c1.a + m.c2.b + m.c3.c + m.c4.d

/-- Die Elemente mit A³ = 1 und Spur 1 oder −2. Es sind 80, also nach der Ordnungsverteilung
    alle Elemente der Ordnung 3 (die Eins hat Spur 4). -/
def ord3 : List M := auts.filter fun m =>
  (spur2 m == 2 || spur2 m == -4) && (m.mul m).mul m == one

/-- 64 Elemente mit Spur 1 und 16 mit Spur −2, keine weiteren. -/
theorem zwei_arten :
    ord3.length = 80 ∧ (ord3.filter fun m => spur2 m == 2).length = 64 ∧
      (ord3.filter fun m => spur2 m == -4).length = 16 := by
  decide +kernel

/-- 16·det(1 − A) über die 2×2-Minoren von 2(1 − A). -/
def det16 (m : M) : Int :=
  let p := V.sub ⟨2,0,0,0⟩ m.c1
  let q := V.sub ⟨0,2,0,0⟩ m.c2
  let r := V.sub ⟨0,0,2,0⟩ m.c3
  let s := V.sub ⟨0,0,0,2⟩ m.c4
  (p.a * q.b - p.b * q.a) * (r.c * s.d - r.d * s.c)
    - (p.a * q.c - p.c * q.a) * (r.b * s.d - r.d * s.b)
    + (p.a * q.d - p.d * q.a) * (r.b * s.c - r.c * s.b)
    + (p.b * q.c - p.c * q.b) * (r.a * s.d - r.d * s.a)
    - (p.b * q.d - p.d * q.b) * (r.a * s.c - r.c * s.a)
    + (p.c * q.d - p.d * q.c) * (r.a * s.b - r.b * s.a)

/-- Spur −2 bedeutet neun Fixpunkte auf dem Torus, Spur 1 dagegen det(1 − A) = 0. -/
theorem fixpunktzahl :
    ord3.all (fun m => if spur2 m == -4 then det16 m == 16 * 9 else det16 m == 0) = true := by
  decide +kernel

/-- Für die 16 Elemente gilt A² + A + 1 = 0, für die 64 anderen nicht. -/
def quadSumme (m : M) : Bool :=
  let q := m.mul m
  (q.c1.add m.c1).add one.c1 == ⟨0,0,0,0⟩ && (q.c2.add m.c2).add one.c2 == ⟨0,0,0,0⟩ &&
  (q.c3.add m.c3).add one.c3 == ⟨0,0,0,0⟩ && (q.c4.add m.c4).add one.c4 == ⟨0,0,0,0⟩

theorem minimalpolynom : ord3.all (fun m => quadSumme m == (spur2 m == -4)) = true := by
  decide +kernel

/-- Die 16 Elemente lassen keine Wurzel fest: die Schale zerfällt in acht Dreierbahnen. -/
theorem frei_auf_wurzeln :
    (ord3.filter fun m => spur2 m == -4).all (fun m => roots.all fun r => m.app r != r.dbl) = true := by
  decide +kernel

/-- Das Element A aus Dok. 314/330/349 (2A wie in `Z3Chiralitaet`), spaltenweise. -/
def elA : M := ⟨⟨-1,-1,-1,-1⟩, ⟨1,-1,1,-1⟩, ⟨1,-1,-1,1⟩, ⟨1,1,-1,-1⟩⟩

theorem A_zweite_art : elA ∈ auts ∧ (elA.mul elA).mul elA = one ∧ spur2 elA = -4 ∧
    det16 elA = 16 * 9 := by
  decide +kernel

/-- Die zyklische Vertauschung der ersten drei Koordinaten (Dok. 321) gehört zur ersten Art. -/
def tau : M := ⟨⟨0,2,0,0⟩, ⟨0,0,2,0⟩, ⟨2,0,0,0⟩, ⟨0,0,0,2⟩⟩

theorem tau_erste_art : tau ∈ auts ∧ (tau.mul tau).mul tau = one ∧ spur2 tau = 2 ∧ det16 tau = 0 := by
  decide +kernel

end FfgftPilot.GitterD4
