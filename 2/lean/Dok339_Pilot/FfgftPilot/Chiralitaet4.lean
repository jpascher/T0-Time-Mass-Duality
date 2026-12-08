/-
  Chiralität auf T⁴/Z₃ — Ausrollen, 2-Formen, diskrete Anomalien, Index
  (Fortsetzung von `FfgftPilot.Chiralitaet3`)

  Bewiesen wird endliche Arithmetik, wieder mit M = 2A:
  * C1: A bildet die Erzeuger von D4 nach D4 ab. Der Lift von Z₃ auf die
    Überlagerung ℝ⁴ → T⁴ = ℝ⁴/D4 ist also dieselbe Matrix; mit det A = 1
    (`Z3Chiralitaet.det_eins`) bleiben Orientierung und isokline Seite beim
    Typ-III-Pullback erhalten.
  * C2: Auf den 2-Formen wirkt A trivial auf den drei selbstdualen und zyklisch
    auf den drei antiselbstdualen; invariant sind 4, invariante 1-Formen gibt es
    keine. Mit 18 Ausnahmekurven folgen b₂ = 22, Euler-Zahl 24, Signatur −16,
    Â = 2 und Todd-Geschlecht 2.
  * C3: Die diskreten Z₃-Anomalien (Z₃–SU(3)², Z₃–SU(2)_L², Z₃–Gravitation)
    verschwinden für die Zuordnung in SU(2)_R und für die Ladung 3Y.
  * C4: Index 3 statt 2 verlangt ein Linienbündel mit c₁² = 2 oder ein
    Bündel vom Rang 3 mit c₁ = 0, c₂ = 3.

  Nicht Gegenstand des Beweises und als etablierte Mathematik [E] benutzt:
  die Charakterformel für Fixräume, die Auflösung der neun A₂-Punkte durch je
  zwei (−2)-Kurven, Â = −σ/8 und die Indexformel ind = ∫ ch(V) Â. Welche Lesart
  von T⁴ gilt, entscheidet der Beweis nicht.
-/
import FfgftPilot.Z3Chiralitaet

namespace FfgftPilot.Chiralitaet4
open FfgftPilot.Z3Chiralitaet

/-! ## C1: Ausrollen — A erhält das Gitter D4 -/

/-- Matrix mal Vektor (4 Zeilen). -/
def mv (A : Mat) (v : List Int) : List Int :=
  (List.range 4).map (fun i => skalar (zeile A i) v)

/-- Erzeuger von D4 = {x ∈ ℤ⁴ : Σ xᵢ gerade}. -/
def d4 : List (List Int) := [[1, 1, 0, 0], [1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1]]

/-- w = M·g = 2·(A·g); A·g liegt in D4, wenn alle Einträge von w gerade sind
    und Σ w / 2 gerade ist. -/
def inD4doppelt (w : List Int) : Bool :=
  w.all (fun x => x % 2 == 0) && ((w.foldl (· + ·) 0) / 2) % 2 == 0

theorem A_erhaelt_D4 : d4.all (fun g => inD4doppelt (mv M g)) = true := by
  decide +kernel

/-! ## C2: 2-Formen, Betti-Zahlen und Signatur -/

def paare : List (Nat × Nat) := [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

def ew (X : Mat) (i j : Nat) : Int := (zeile X i).getD j 0

/-- Zweite äußere Potenz Λ²X in der Basis e₀₁, e₀₂, e₀₃, e₁₂, e₁₃, e₂₃. -/
def L2 (X : Mat) : Mat :=
  paare.map (fun ab => paare.map (fun cd =>
    ew X ab.1 cd.1 * ew X ab.2 cd.2 - ew X ab.1 cd.2 * ew X ab.2 cd.1))

def mv6 (A : Mat) (v : List Int) : List Int :=
  (List.range 6).map (fun i => skalar (zeile A i) v)
def mm6 (A B : Mat) : Mat :=
  (List.range 6).map (fun i => (List.range 6).map (fun j => skalar (zeile A i) (spalte B j)))
def spur6 (A : Mat) : Int := (List.range 6).foldl (fun s i => s + (zeile A i).getD i 0) 0

def mal (c : Int) (v : List Int) : List Int := v.map (fun x => c * x)

/-- Selbstduale 2-Formen e₀₁ + e₂₃, e₀₂ − e₁₃, e₀₃ + e₁₂. -/
def sd : List (List Int) := [[1, 0, 0, 0, 0, 1], [0, 1, 0, 0, -1, 0], [0, 0, 1, 1, 0, 0]]
/-- Antiselbstduale 2-Formen e₀₁ − e₂₃, e₀₂ + e₁₃, e₀₃ − e₁₂. -/
def asd : List (List Int) := [[1, 0, 0, 0, 0, -1], [0, 1, 0, 0, 1, 0], [0, 0, 1, -1, 0, 0]]

/-- Λ²M = 4·Λ²A: A wirkt trivial auf allen selbstdualen 2-Formen. -/
theorem selbstdual_invariant :
    sd.all (fun v => mv6 (L2 M) v == mal 4 v) = true := by
  decide +kernel

/-- Auf den antiselbstdualen 2-Formen permutiert A zyklisch; invariant ist nur die Summe. -/
theorem antiselbstdual_zyklisch :
    (mv6 (L2 M) (asd.getD 0 []) == mal 4 (asd.getD 2 []) &&
     mv6 (L2 M) (asd.getD 1 []) == mal 4 (asd.getD 0 []) &&
     mv6 (L2 M) (asd.getD 2 []) == mal 4 (asd.getD 1 []) &&
     mv6 (L2 M) [1, 1, 1, -1, 1, -1] == mal 4 [1, 1, 1, -1, 1, -1]) = true := by
  decide +kernel

/-- Charakterformel dim Fix = (Spur 1 + Spur g + Spur g²)/3 mit Spur Λ²A = Spur Λ²M / 4,
    Spur Λ²A² = Spur (Λ²M)² / 16: 16·(6 + 3 + 3) = 16·3·4, also 4 invariante 2-Formen. -/
theorem vier_invariante_2Formen :
    16 * 6 + 4 * spur6 (L2 M) + spur6 (mm6 (L2 M) (L2 M)) = 16 * 3 * 4 := by
  decide +kernel

/-- Invariante 1-Formen: 4·(4 + Spur A + Spur A²) = 16 + 2·Spur M + Spur M² = 0. -/
theorem keine_invarianten_1Formen : 16 + 2 * spur M + spur (mm M M) = 0 := by
  decide +kernel

/-- Mit b₂⁺ = 3 (selbstdual), b₂⁻ = 1 + 2·9 (antiselbstdual und Ausnahmekurven):
    b₂ = 22, χ = 24 (auch (0 − 9)/3 + 9·3), σ = −16, Â = −σ/8 = 2, (χ + σ)/4 = 2. -/
def bPlus : Int := 3
def bMinus : Int := 1 + 2 * 9
def euler : Int := 1 + 0 + (bPlus + bMinus) + 0 + 1
def signatur : Int := bPlus - bMinus

theorem K3_Zahlen :
    (bPlus + bMinus == 22 && euler == 24 && 3 * euler == (0 - 9) + 3 * 9 * 3 &&
     signatur == -16 && -signatur == 8 * 2 && euler + signatur == 4 * 2) = true := by
  decide +kernel

/-! ## C3: Diskrete Z₃-Anomalien -/

/-- Feld als (Farbdimension, schwache Dimension, Z₃-Ladung); alle linkshändig:
    q, uᶜ, dᶜ, ℓ, eᶜ, νᶜ. -/
abbrev Feld := Int × Int × Int

/-- Z₃ in SU(2)_R: Ladung 2T₃R. -/
def su2r : List Feld := [(3, 2, 0), (3, 1, 1), (3, 1, -1), (1, 2, 0), (1, 1, -1), (1, 1, 1)]
/-- Z₃ aus der Hyperladung: Ladung 3Y (Dok. 400). -/
def hyp : List Feld := [(3, 2, 1), (3, 1, -4), (3, 1, 2), (1, 2, -3), (1, 1, 6), (1, 1, 0)]

def summe (l : List Int) : Int := l.foldl (· + ·) 0
def anSU3 (fs : List Feld) : Int := summe (fs.map (fun f => if f.1 == 3 then f.2.2 * f.2.1 else 0))
def anSU2 (fs : List Feld) : Int := summe (fs.map (fun f => if f.2.1 == 2 then f.2.2 * f.1 else 0))
def anGrav (fs : List Feld) : Int := summe (fs.map (fun f => f.2.2 * f.1 * f.2.1))

theorem Anomalien_SU2R : (anSU3 su2r, anSU2 su2r, anGrav su2r) = ((0 : Int), (0 : Int), (0 : Int)) := by
  decide +kernel

theorem Anomalien_3Y : (anSU3 hyp, anSU2 hyp, anGrav hyp) = ((0 : Int), (0 : Int), (0 : Int)) := by
  decide +kernel

/-! ## C4: Index 3 statt 2 -/

/-- Linienbündel (c₁² = 2k, gerades Gitter): ind = 2 + k = 3 nur für k = 1;
    Rang 3 mit c₁ = 0: ind = 6 − c₂ = 3 nur für c₂ = 3. -/
theorem Index_drei_Optionen :
    ((List.range 20).filter (fun k => 2 + k == 3) == [1] &&
     (List.range 20).filter (fun c2 => 2 * 3 == c2 + 3) == [3]) = true := by
  decide +kernel

end FfgftPilot.Chiralitaet4
