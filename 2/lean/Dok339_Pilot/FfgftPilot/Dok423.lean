/-
  Dok. 423 — Wo die Neutrinos sitzen: Spur, Ladungsstufe und Fixpunkte

  Baut auf `GF27` (Körpermodell, Erzeuger x kodiert als 3, −1 als 2), `Dok340` (Orbits
  O₁–O₄ in ℤ₁₃), `Dok342` (Minimalpolynome), `Dok346` (quadratische Reste), `Dok348` (Spur)
  und `FarbeFixpunkte` (D4, Dreiheit A, Partner B) auf.

  Bewiesen (vollständige Durchrechnung im Lean-Prüfkern, ohne Mathlib):
  * Mit D = φ − 1 (Schritt von einer Generation zur nächsten) ist D² die Spur und D³ = 0.
    D löscht drei Elemente (0, ±1), D² löscht neun. Die 27 Elemente zerfallen nach der Spur
    in drei Ebenen zu je neun.
  * Unter den vier primitiven Klassen hat nur f₁ die Spur null, für jeden der zwölf Erzeuger.
    Genau dann, wenn die Spur null ist, liegen die drei Elemente eines Orbits auf einer Geraden;
    auf f₁ ist der Frobenius die Verschiebung um −1.
  * Die neun Klassen von D4/(1−A)D4 und die neun Elemente mit Spur null haben dieselbe
    Struktur: Addition, Partner B ↔ Frobenius, Punktspiegelung ↔ Negation.
  * 2 ist Primitivwurzel modulo 13, vier Schritte „mal 2" sind ein Frobenius-Schritt. Die Stufe
    N = log₂ k (mod 4) ist auf jedem Orbit fest: 0, 1, 2, 3 für O₁, O₂, O₃, O₄. Quadratischer
    Rest heißt gerade Stufe, der Kehrwert schiebt die Stufe um 2.
  * Spur (als Vorzeichen) mal Stufe gibt auf den 24 beweglichen Elementen die Werte
    0, ±1, ±2, ±3 (Ladung in Dritteln), ist auf jedem Orbit fest und wechselt mit der Negation
    das Vorzeichen.
  * Von den 24 Zuordnungen der Ladungsstufen 0, 1, 2, 3 zu den vier Orbits sind genau zwei mit
    der Multiplikation der Exponenten verträglich; sie unterscheiden sich durch O₂ ↔ O₄.
  * Die Kopplungsmatrix der Spurform zwischen f₂ und f₃ ist I − J (Dok. 348).

  Nicht Gegenstand des Beweises: dass die Orbits Neutrinos, Quarks und Leptonen sind und dass
  die Zahl „Spur mal Stufe" die elektrische Ladung ist.
-/
import FfgftPilot.Dok346
import FfgftPilot.Dok348
import FfgftPilot.FarbeFixpunkte

namespace FfgftPilot.Dok423
open FfgftPilot.GF27 FfgftPilot.Dok342 FfgftPilot.Dok348 FfgftPilot.Dok340

/-! ## 1. Zweite Differenz und Spur -/

/-- −a = 2a. -/
def neg (a : Nat) : Nat := mul 2 a

/-- D = φ − 1: der Unterschied zur nächsten Generation. -/
def diff (a : Nat) : Nat := add (frob a) (neg a)

/-- D² = Spur, denn (φ − 1)² = φ² + φ + 1 in Charakteristik 3. -/
theorem zweite_Differenz_ist_Spur :
    elems.all (fun a => diff (diff a) == spur a) = true := by
  decide +kernel

theorem dritte_Differenz_null :
    elems.all (fun a => diff (diff (diff a)) == 0) = true := by
  decide +kernel

/-- D löscht genau 0, 1, −1; D² löscht genau die neun Elemente a₀ + a₁x. -/
theorem Schichten :
    elems.filter (fun a => diff a == 0) = [0, 1, 2] ∧
    elems.filter (fun a => spur a == 0) = List.range 9 := by
  decide +kernel

/-- Drei Ebenen zu je neun Elementen: Spur 0, 1 und −1. -/
theorem drei_Ebenen :
    [0, 1, 2].all (fun t => (elems.filter (fun a => spur a == t)).length == 9) = true := by
  decide +kernel

/-- Die drei Elemente eines Orbits liegen genau dann auf einer Geraden (gleicher Schritt), wenn
    die Spur null ist. -/
theorem Gerade_genau_bei_Spur_null :
    elems.all (fun a => (diff (frob a) == diff a) == (spur a == 0)) = true := by
  decide +kernel

/-! ## 2. Nur f₁ hat die Spur null -/

def F2 : List Nat := [17, 25, 23]

theorem Spur_je_Klasse :
    (F1.all (fun k => spur (pow 3 k) == 0) && F2.all (fun k => spur (pow 3 k) == 1) &&
     F3.all (fun k => spur (pow 3 k) == 1) && F4.all (fun k => spur (pow 3 k) == 2)) = true := by
  decide +kernel

/-- Exponenten der zwölf Erzeuger. -/
def einheiten : List Nat := (List.range 26).filter (fun m => Nat.gcd m 26 == 1)

/-- Für jeden der zwölf Erzeuger h = xᵐ: Unter seinen primitiven Potenzen haben genau die
    Wurzeln von f₁ die Spur null. -/
theorem unabhaengig_vom_Erzeuger :
    (einheiten.length == 12 && einheiten.all (fun m => einheiten.all (fun k =>
      let y := pow 3 (m * k % 26)
      (spur y == 0) == (minpoly y == f1)))) = true := by
  decide +kernel

/-- Auf f₁ ist der Frobenius die Verschiebung um −1, auf −f₁ die um +1. -/
theorem Frobenius_verschiebt :
    (F1.all (fun k => frob (pow 3 k) == add (pow 3 k) 2) &&
     F1.all (fun k => frob (neg (pow 3 k)) == add (neg (pow 3 k)) 1)) = true := by
  decide +kernel

/-! ## 3. Die neun Fixpunkte -/

open FfgftPilot.GitterD4 FfgftPilot.ZweiHaelften FfgftPilot.FarbeFixpunkte in
/-- Gittervektor ↦ Element mit Spur null: a₀ = v₁ + 2v₃ + v₄, a₁ = v₁ + v₂ + v₃ (mod 3). -/
def bildE (v : V) : Nat :=
  ((v.a + 2 * v.c + v.d) % 3).toNat + 3 * ((v.a + v.b + v.c) % 3).toNat

open FfgftPilot.GitterD4 FfgftPilot.ZweiHaelften FfgftPilot.FarbeFixpunkte in
/-- Verträglich mit der Addition, dem Partner B und der Punktspiegelung. -/
theorem Fixpunkte_wie_Spur_null :
    roots.all (fun u =>
      bildE (half (hB.app u)) == frob (bildE u) &&
      bildE (half (hA.app u)) == bildE u &&
      bildE (smul (-1) u) == neg (bildE u) &&
      roots.all (fun v => bildE (u.add v) == add (bildE u) (bildE v))) = true := by
  decide +kernel

open FfgftPilot.GitterD4 FfgftPilot.ZweiHaelften FfgftPilot.FarbeFixpunkte in
/-- Null heraus kommt genau auf (1−A)D4, und alle neun Elemente kommen vor: Die Abbildung ist
    auf den neun Klassen umkehrbar. -/
theorem Fixpunkte_umkehrbar :
    (vertreter.all (fun v => (bildE v == 0) == nullklasse v) &&
     (List.range 9).all (fun a => vertreter.any (fun v => bildE v == a))) = true := by
  decide +kernel

/-! ## 4. Die Stufe -/

/-- n mit 2ⁿ ≡ k (mod 13). -/
def lg (k : Nat) : Nat := (List.range 12).findIdx (fun n => 2 ^ n % 13 == k % 13)

def stufe (k : Nat) : Nat := lg k % 4

/-- Die Reste 1 bis 12. -/
def reste : List Nat := (List.range 13).filter (· != 0)

theorem zwei_ist_Primitivwurzel :
    (List.range 12).map (fun n => 2 ^ n % 13) = [1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7] ∧
    2 ^ 12 % 13 = 1 ∧ 2 ^ 4 % 13 = 3 := by
  decide +kernel

theorem Stufe_je_Orbit :
    (O1.all (fun k => stufe k == 0) && O2.all (fun k => stufe k == 1) &&
     O3.all (fun k => stufe k == 2) && O4.all (fun k => stufe k == 3)) = true := by
  decide +kernel

/-- Der Frobenius (k ↦ 3k) hält die Stufe, k ↦ 2k erhöht sie um 1, der Kehrwert (k ↦ −k)
    um 2; das Majorana-Kriterium k ↦ k⁻¹ kehrt sie um. -/
theorem Schritte :
    reste.all (fun k => stufe (3 * k % 13) == stufe k && stufe (2 * k % 13) == (stufe k + 1) % 4 &&
      stufe (12 * k % 13) == (stufe k + 2) % 4 &&
      reste.all (fun j => j * k % 13 != 1 || (stufe j + stufe k) % 4 == 0)) = true := by
  decide +kernel

/-- Beim Multiplizieren der Exponenten addieren sich die Stufen. -/
theorem Stufen_addieren :
    reste.all (fun a => reste.all (fun b =>
      stufe (a * b % 13) == (stufe a + stufe b) % 4)) = true := by
  decide +kernel

/-- Quadratischer Rest heißt gerade Stufe. -/
theorem Rest_heisst_gerade :
    reste.all (fun k => FfgftPilot.Dok346.istQR k == (stufe k % 2 == 0)) = true := by
  decide +kernel

/-! ## 5. Spur mal Stufe -/

/-- Spur als Vorzeichen: 0, 1, 2 ↦ 0, 1, −1. -/
def vz (t : Nat) : Int := if t == 0 then 0 else if t == 1 then 1 else -1

/-- Spur mal Stufe für xᵉ (Ladung in Dritteln). -/
def ladung3 (e : Nat) : Int := vz (spur (pow 3 e)) * (stufe (e % 13) : Int)

/-- Exponenten der 24 beweglichen Elemente. -/
def beweglich : List Nat := (List.range 26).filter (fun e => e % 13 != 0)

theorem Ladungen :
    beweglich.length = 24 ∧
    ([0, 1, 2, 3, -1, -2, -3] : List Int).map
      (fun q => (beweglich.filter (fun e => ladung3 e == q)).length) = [6, 3, 3, 3, 3, 3, 3] := by
  decide +kernel

/-- Fest auf jedem Orbit; die Negation (e ↦ e + 13) kehrt das Vorzeichen um. -/
theorem Orbit_und_Negation :
    beweglich.all (fun e => ladung3 (3 * e % 26) == ladung3 e &&
      ladung3 ((e + 13) % 26) == - ladung3 e) = true := by
  decide +kernel

/-- Die beiden festen Elemente ±1 haben die Spur null. -/
theorem Eins_ist_neutral : spur 1 = 0 ∧ spur 2 = 0 := by
  decide +kernel

/-! ## 6. Zwei von 24 Zuordnungen -/

/-- Alle Anordnungen der Stufen 0, 1, 2, 3 auf O₁, O₂, O₃, O₄. -/
def anordnungen : List (List Nat) :=
  (List.range 4).flatMap fun a => (List.range 4).flatMap fun b => (List.range 4).flatMap fun c =>
    (List.range 4).flatMap fun d =>
      if a != b && a != c && a != d && b != c && b != d && c != d then [[a, b, c, d]] else []

def orbitNr (k : Nat) : Nat := [O1, O2, O3, O4].findIdx (fun o => o.contains (k % 13))

def vertraeglich (z : List Nat) : Bool :=
  reste.all fun a => reste.all fun b =>
    z.getD (orbitNr (a * b % 13)) 9 == (z.getD (orbitNr a) 9 + z.getD (orbitNr b) 9) % 4

theorem zwei_von_24 :
    anordnungen.length = 24 ∧ anordnungen.filter vertraeglich = [[0, 1, 2, 3], [0, 3, 2, 1]] := by
  decide +kernel

/-! ## 7. Isospin und Hyperladung aus der Stufe -/

/-- (−1)ᴺ. -/
def s (n : Nat) : Int := if n % 2 == 0 then 1 else -1

/-- 3Q = (−1)ᴺ·N, 2I₃ = (−1)ᴺ, 3Y = (−1)ᴺ·(2N − 3). Dann ist Q = I₃ + Y/2 (hier mal 6), 3Y hat
    die Werte −3, 1, 1, −3 und 3Q die Werte 0, −1, 2, −3. -/
theorem GellMann_Nishijima :
    ((List.range 4).all (fun n => 2 * (s n * (n : Int)) == 3 * s n + s n * (2 * (n : Int) - 3)) &&
     (List.range 4).map (fun n => s n * (2 * (n : Int) - 3)) == [-3, 1, 1, -3] &&
     (List.range 4).map (fun n => s n * (n : Int)) == [0, -1, 2, -3]) = true := by
  decide +kernel

/-- Auch mit u in O₃ und d in O₂ ist die Hyperladung keine Funktion des Restbits allein
    (Dok. 347, Satz A). -/
theorem keine_Hyperladung_aus_dem_Restbit (f : Bool → Int) :
    ¬ (f (FfgftPilot.Dok346.istQR 1) = -3 ∧ f (FfgftPilot.Dok346.istQR 7) = -3 ∧
       f (FfgftPilot.Dok346.istQR 4) = 1 ∧ f (FfgftPilot.Dok346.istQR 2) = 1) := by
  intro h
  have hgleich : FfgftPilot.Dok346.istQR 4 = FfgftPilot.Dok346.istQR 1 := by decide +kernel
  have h1 := h.1
  have h2 := h.2.2.1
  rw [hgleich] at h2
  omega

/-! ## 8. Kopplungen der Orbits (Dok. 348) -/

/-- Up-Quarks (f₂) mal Down-Quarks (f₃): 0 auf der Diagonale, sonst −1, also I − J.
    Neutrinos (f₁) mal geladene Leptonen (f₄): je Zeile und Spalte genau zwei Einträge ±1. -/
theorem Kopplungen :
    kopplung F2 F3 = [[0, 2, 2], [2, 0, 2], [2, 2, 0]] ∧
    kopplung F1 F4 = [[1, 0, 2], [2, 1, 0], [0, 2, 1]] := by
  decide +kernel

end FfgftPilot.Dok423
