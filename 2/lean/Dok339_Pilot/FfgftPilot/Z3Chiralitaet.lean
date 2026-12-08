/-
  Z₃-Wirkung des Trägers T⁴/Z₃ auf Spinoren — Chiralität

  Element A der Ordnung 3 in Aut(D4) aus Dok. 314; A hat halbzahlige
  Einträge, deshalb wird durchgehend mit M = 2A ganzzahlig gerechnet.
  Quaternionen werden als ganzzahlige 4-Tupel (Real-, i-, j-, k-Teil)
  geführt, ebenfalls mit Faktor 2 skaliert: q₂ = 2q.

  Bewiesen wird reine Arithmetik:
  * A ist orthogonal, hat Ordnung 3, Spur −2 und |det(1 − A)| = 9.
  * A ist die Rechtsmultiplikation mit dem Quaternion q = (−1 − i − j − k)/2,
    q³ = 1 und q² + q + 1 = 0; der linke Faktor ist 1. A ist damit isoklin.
  * Mit umgekehrter Orientierung (Spiegelung der vierten Richtung) wird A zur
    Linksmultiplikation mit p = (−1 − i − j + k)/2; der Faktor wechselt die Seite.
  * Kopplung an eine innere Ladung ωᴺ: Die invarianten Fälle hängen an N mod 3.

  Dass die beiden Faktoren von Spin(4) = Sp(1) × Sp(1) die beiden Chiralitäten
  sind, ist etablierte Mathematik [E] und nicht Gegenstand des Beweises; ebenso
  die physikalische Lesart der inneren Ladung.
-/

namespace FfgftPilot.Z3Chiralitaet

/-! ## Matrizen als Listen ganzer Zahlen -/

abbrev Mat := List (List Int)

def zeile (A : Mat) (i : Nat) : List Int := A.getD i []
def spalte (A : Mat) (j : Nat) : List Int := A.map (fun z => z.getD j 0)
def skalar (u v : List Int) : Int := (List.zipWith (· * ·) u v).foldl (· + ·) 0
def mm (A B : Mat) : Mat :=
  (List.range 4).map (fun i => (List.range 4).map (fun j => skalar (zeile A i) (spalte B j)))
def transp (A : Mat) : Mat := (List.range 4).map (fun j => spalte A j)
def ein (c : Int) : Mat :=
  (List.range 4).map (fun i => (List.range 4).map (fun j => if i == j then c else 0))
def minus (A B : Mat) : Mat := List.zipWith (List.zipWith (· - ·)) A B
def spur (A : Mat) : Int := (List.range 4).foldl (fun s i => s + (zeile A i).getD i 0) 0

/-- Determinante einer 3×3-Matrix. -/
def det3 (A : Mat) : Int :=
  let a := fun i j => (zeile A i).getD j 0
  a 0 0 * (a 1 1 * a 2 2 - a 1 2 * a 2 1)
  - a 0 1 * (a 1 0 * a 2 2 - a 1 2 * a 2 0)
  + a 0 2 * (a 1 0 * a 2 1 - a 1 1 * a 2 0)

/-- Streicht Zeile 0 und Spalte j. -/
def minor0 (A : Mat) (j : Nat) : Mat :=
  ((A.drop 1).map (fun z => (List.range 4).filter (· != j) |>.map (fun k => z.getD k 0)))

/-- Determinante einer 4×4-Matrix (Entwicklung nach Zeile 0). -/
def det4 (A : Mat) : Int :=
  (List.range 4).foldl (fun s j =>
    s + (if j % 2 == 0 then 1 else -1) * (zeile A 0).getD j 0 * det3 (minor0 A j)) 0

/-- M = 2A, A aus Dok. 314 (Spur A = −2). -/
def M : Mat := [[-1, 1, 1, 1], [-1, -1, -1, 1], [-1, 1, -1, -1], [-1, -1, 1, -1]]

/-! ## A ist eine Drehung der Ordnung 3 mit neun Fixpunkten -/

/-- AᵀA = 1, also MᵀM = 4·1. -/
theorem orthogonal : mm (transp M) M = ein 4 := by decide +kernel

/-- det A = 1, also det M = 16. -/
theorem det_eins : det4 M = 16 := by decide +kernel

/-- A³ = 1, also M³ = 8·1. -/
theorem ordnung_drei : mm M (mm M M) = ein 8 := by decide +kernel

/-- A ≠ 1 (sonst wäre die Ordnung 1). -/
theorem nicht_eins : (M != ein 2) = true := by decide +kernel

/-- Spur A = −2: Eigenwerte {ω, ω̄, ω, ω̄}, Drehung um 120° in zwei Ebenen. -/
theorem spur_A : spur M = -4 := by decide +kernel

/-- |det(1 − A)| = 9 Fixpunkte; det(2·1 − M) = 2⁴·9 = 144. -/
theorem neun_Fixpunkte : det4 (minus (ein 2) M) = 144 := by decide +kernel

/-! ## Quaternionen (skaliert mit 2) -/

/-- Hamilton-Produkt; Tupel (a₀, a₁, a₂, a₃) = a₀ + a₁i + a₂j + a₃k. -/
def qmul (a b : List Int) : List Int :=
  let a0 := a.getD 0 0; let a1 := a.getD 1 0; let a2 := a.getD 2 0; let a3 := a.getD 3 0
  let b0 := b.getD 0 0; let b1 := b.getD 1 0; let b2 := b.getD 2 0; let b3 := b.getD 3 0
  [a0*b0 - a1*b1 - a2*b2 - a3*b3,
   a0*b1 + a1*b0 + a2*b3 - a3*b2,
   a0*b2 - a1*b3 + a2*b0 + a3*b1,
   a0*b3 + a1*b2 - a2*b1 + a3*b0]

/-- Basisquaternionen 1, i, j, k. -/
def basis (k : Nat) : List Int := (List.range 4).map (fun i => if i == k then 1 else 0)

/-- q₂ = 2q mit q = (−1 − i − j − k)/2. -/
def q2 : List Int := [-1, -1, -1, -1]

/-- A ist die Rechtsmultiplikation mit q: Spalte k von 2A ist eₖ·q₂. -/
theorem A_ist_Rechtsmultiplikation :
    (List.range 4).all (fun k => spalte M k == qmul (basis k) q2) = true := by
  decide +kernel

/-- q³ = 1: q₂³ = 8. -/
theorem q_Ordnung_drei : qmul q2 (qmul q2 q2) = [8, 0, 0, 0] := by decide +kernel

/-- q² + q + 1 = 0, skaliert: q₂² + 2q₂ + 4 = 0. Die Eigenwerte von q sind ω, ω̄. -/
theorem q_Minimalpolynom :
    List.zipWith (· + ·) (qmul q2 q2) (List.zipWith (· + ·) (q2.map (2 * ·)) [4, 0, 0, 0])
      = [0, 0, 0, 0] := by
  decide +kernel

/-- |q| = 1: q₂·q̄₂ = 4. -/
theorem q_Einheit : qmul q2 [-1, 1, 1, 1] = [4, 0, 0, 0] := by decide +kernel

/-! ## Orientierungsumkehr wechselt die Seite -/

/-- Spiegelung der vierten Richtung. -/
def R : Mat := [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, -1]]
def Mgesp : Mat := mm R (mm M R)

/-- p₂ = 2p mit p = (−1 − i − j + k)/2. -/
def p2 : List Int := [-1, -1, -1, 1]

/-- Mit umgekehrter Orientierung ist 2A die Linksmultiplikation mit p₂. -/
theorem gespiegelt_Linksmultiplikation :
    (List.range 4).all (fun k => spalte Mgesp k == qmul p2 (basis k)) = true := by
  decide +kernel

/-- Auch p hat Ordnung 3. -/
theorem p_Ordnung_drei : qmul p2 (qmul p2 p2) = [8, 0, 0, 0] := by decide +kernel

/-! ## Kopplung an eine innere Ladung ωᴺ

  Der gedrehte Faktor trägt die Phasen ω¹ und ω² (Exponenten 1, 2 in ℤ₃),
  der triviale Faktor die Phase ω⁰. Ein Zustand mit innerer Ladung ωᴺ ist
  invariant, wenn die Exponentensumme durch 3 teilbar ist. -/

/-- Anzahl invarianter Komponenten im gedrehten Faktor, N = 0, 1, 2, 3. -/
def gedreht (N : Nat) : Nat := ([1, 2].filter (fun s => (s + N) % 3 == 0)).length

/-- Ist der triviale Faktor invariant? -/
def trivialInv (N : Nat) : Bool := N % 3 == 0

/-- Für N = 0, 3 ist nur der triviale Faktor invariant (beide Komponenten),
    für N = 1, 2 nur je eine Komponente des gedrehten Faktors. -/
theorem Kopplung_N_mod_3 :
    ((List.range 4).map gedreht == [0, 1, 1, 0] &&
     (List.range 4).map trivialInv == [true, false, false, true]) = true := by
  decide +kernel

/-- Die Kopplung folgt N mod 3 und nicht der Zahlparität (−1)ᴺ: N = 0 und N = 2
    haben gleiche Parität, aber verschiedene invariante Faktoren. -/
theorem nicht_Paritaet : (trivialInv 0 != trivialInv 2) = true := by decide +kernel

end FfgftPilot.Z3Chiralitaet
