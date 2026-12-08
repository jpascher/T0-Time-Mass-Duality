/-
  Dok. 348 — Spur-Bilinearform und Kopplungsmatrizen in GF(27)

  Baut auf `FfgftPilot.GF27` (Körpermodell, Erzeuger x kodiert als 3) und
  `FfgftPilot.Dok342` (Polynome f₁, f₃, f₄, Minimalpolynome) auf.

  ⟨gᵏ, gʲ⟩ = Tr(gᵏ⁺ʲ) = gᵏ⁺ʲ + g³⁽ᵏ⁺ʲ⁾ + g⁹⁽ᵏ⁺ʲ⁾ ∈ GF(3). Die Werte stehen in
  der GF(3)-Kodierung 0, 1, 2; reell gelesen 0 ↦ 0, 1 ↦ +1, 2 ↦ −1.
  Bewiesen werden Satz B (M⁽³⁴⁾ = −I in Frobenius-Reihenfolge) und Satz C
  (M⁽¹³⁾ mit genau zwei Nicht-Null-Einträgen ±1 je Zeile und Spalte, also
  Zeilennorm² = 2 und normierte Einträge vom Betrag 1/√2). Die Zuordnung
  zu CKM bzw. PMNS ist nicht Gegenstand des Beweises.
-/
import FfgftPilot.GF27
import FfgftPilot.Dok342

namespace FfgftPilot.Dok348
open FfgftPilot.GF27 FfgftPilot.Dok342

/-- Spur GF(27) → GF(3): Tr(a) = a + a³ + a⁹. -/
def spur (a : Nat) : Nat := add a (add (frob a) (frob (frob a)))

/-- Die Spur liegt in GF(3) = {0, 1, 2} und ist additiv. -/
theorem Spur_Eigenschaften :
    (elems.all (fun a => spur a < 3) &&
     elems.all (fun a => elems.all (fun b =>
       spur (add a b) == add (spur a) (spur b)))) = true := by
  decide +kernel

/-- Exponenten in Frobenius-Reihenfolge (Generation = Position im Zyklus). -/
def F1 : List Nat := [1, 3, 9]
def F3 : List Nat := [5, 15, 19]
def F4 : List Nat := [7, 21, 11]

/-- Die drei Listen sind Frobenius-Zyklen k ↦ 3k (mod 26) und gehören zu
    f₁, f₃, f₄. -/
theorem Frobenius_Zyklen :
    (F1.map (fun k => 3 * k % 26) == [3, 9, 1] &&
     F3.map (fun k => 3 * k % 26) == [15, 19, 5] &&
     F4.map (fun k => 3 * k % 26) == [21, 11, 7] &&
     F1.all (fun k => minpoly (pow 3 k) == f1) &&
     F3.all (fun k => minpoly (pow 3 k) == f3) &&
     F4.all (fun k => minpoly (pow 3 k) == f4)) = true := by
  decide +kernel

/-- Kopplungsmatrix Mᵢⱼ = Tr(g^(kᵢ + jⱼ)). -/
def kopplung (K J : List Nat) : List (List Nat) :=
  K.map (fun k => J.map (fun j => spur (pow 3 (k + j))))

/-- Satz B: M⁽³⁴⁾ = −I (2 = −1 in GF(3)). -/
theorem Satz_B_M34 :
    kopplung F3 F4 = [[2, 0, 0], [0, 2, 0], [0, 0, 2]] := by
  decide +kernel

/-- In der sortierten Reihenfolge {7, 11, 21} erscheint die Vertauschung
    Gen. 2 ↔ Gen. 3 (Ordnungsartefakt). -/
theorem sortierte_Reihenfolge :
    kopplung F3 [7, 11, 21] = [[2, 0, 0], [0, 0, 2], [0, 2, 0]] := by
  decide +kernel

/-- Satz C: M⁽¹³⁾ = ((−1, 0, 1), (1, −1, 0), (0, 1, −1)). -/
theorem Satz_C_M13 :
    kopplung F1 F3 = [[2, 0, 1], [1, 2, 0], [0, 1, 2]] := by
  decide +kernel

/-- Je Zeile und je Spalte genau zwei Nicht-Null-Einträge (±1): Zeilen- und
    Spaltennorm² = 2, normierte Einträge vom Betrag 1/√2. -/
theorem M13_zwei_je_Zeile_und_Spalte :
    ((kopplung F1 F3).all (fun z => (z.filter (· != 0)).length == 2) &&
     [0, 1, 2].all (fun j =>
       ((kopplung F1 F3).filter (fun z => z.getD j 0 != 0)).length == 2)) = true := by
  decide +kernel

end FfgftPilot.Dok348
