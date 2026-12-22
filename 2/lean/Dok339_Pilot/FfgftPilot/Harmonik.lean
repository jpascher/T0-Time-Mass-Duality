/-
  Dok. 358, 399 — Harmonik: Tonnetz-Torus, Spiegelachse, Dreiklang-Orbifold

  Bewiesen (vollständige Durchrechnung im Lean-Prüfkern, ohne Mathlib):
  * Das Gitter ⟨(4,−1), (0,−3)⟩ hat Determinante 12 und Smith-Normalform diag(1, 12); der
    temperierte Tonnetz-Torus ist also zyklisch, ℤ₁₂.
  * Die Spiegelung x ↦ −x auf ℤ₁₂ hat genau zwei Fixpunkte, 0 und 6 (D und Gis/As).
  * Dorisch ist der einzige der sieben diatonischen Modi mit palindromischem Intervallmuster.
  * Von den 120 spiegelsymmetrischen Siebentonmengen in ℤ₁₂ sind genau zwölf zusammenhängende
    Quintenstrecken.
  * Dok. 399: die zyklische Vertauschung der Stimmen wirkt auf die Intervalle als A mit A³ = 1,
    Spur −1, det(1 − A) = 3; der Stimmtausch S kehrt sie um (SAS = A⁻¹).
  * Fixpunkte auf (ℤ₁₂)²: (0,0), (4,8), (8,4). Für n von 1 bis 60 gibt es drei Fixpunkte genau
    dann, wenn 3 ∣ n (allgemeiner Beweis: `FfgftMathlib/Fixpunkte.lean`).
  * D4 als Z₃-Modul: mit A aus Dok. 314 ist (v₁, Av₁, v₂, Av₂) eine Gitterbasis von D4, in der
    A als Drehung ⊕ Drehung wirkt; A₂ ⊕ A₂ (Determinante 9) ist dagegen kein Teilgitter von
    D4 (Determinante 4) bei gleicher Minimalnorm, denn 9/4 = k² hat keine ganze Lösung k.
  * Vorzeichen der Restkommas: 3¹² > 2¹⁹, 3⁴¹ < 2⁶⁵, 3⁵³ > 2⁸⁴. Ragisma 4375/4374 und
    Archytas-Komma 64/63 (Dok. 316).
  * Dok. 359/360: 6087 gekürzte Brüche p/q mit p, q ≤ 100, davon 1453 mit Primfaktoren nur
    in {2, 3, 5, 7, 11, 13}; 8 von 9 einstelligen und 33 von 99 zweistelligen Dezimalwerten
    liegen im 5-Limit.
-/

namespace FfgftPilot.Harmonik

/-! ## Tonnetz -/

/-- U·M·V = diag(1, 12) mit M = [[4,−1],[0,−3]], U = [[−1,0],[3,−1]], V = [[0,1],[1,4]];
    det U = 1, det V = −1. -/
def mul2 (a b : Int × Int × Int × Int) : Int × Int × Int × Int :=
  (a.1 * b.1 + a.2.1 * b.2.2.1, a.1 * b.2.1 + a.2.1 * b.2.2.2,
   a.2.2.1 * b.1 + a.2.2.2 * b.2.2.1, a.2.2.1 * b.2.1 + a.2.2.2 * b.2.2.2)
def det2 (a : Int × Int × Int × Int) : Int := a.1 * a.2.2.2 - a.2.1 * a.2.2.1

theorem smith :
    det2 (4, -1, 0, -3) = -12 ∧ det2 (-1, 0, 3, -1) = 1 ∧ det2 (0, 1, 1, 4) = -1 ∧
    mul2 (mul2 (-1, 0, 3, -1) (4, -1, 0, -3)) (0, 1, 1, 4) = (1, 0, 0, 12) := by decide

/-- Zwei Fixpunkte der Spiegelung. -/
theorem spiegelung : ((List.range 12).filter fun x => (12 - x) % 12 == x) = [0, 6] := by decide

/-- Die sieben Modi als Drehungen von 2212221; nur 2122212 (dorisch) ist ein Palindrom. -/
def dur : List Nat := [2, 2, 1, 2, 2, 2, 1]
def modus (k : Nat) : List Nat := dur.drop k ++ dur.take k
theorem dorisch :
    ((List.range 7).filter fun k => modus k == (modus k).reverse) = [1] ∧
    modus 1 = [2, 1, 2, 2, 2, 1, 2] := by decide

/-! ## Siebentonmengen, als 12-Bit-Zahlen kodiert -/

def bit (s x : Nat) : Bool := s / 2 ^ x % 2 == 1
def groesse (s : Nat) : Nat := ((List.range 12).filter (bit s)).length
def symmetrisch (s : Nat) : Bool :=
  (List.range 12).any fun r => (List.range 12).all fun x => bit s x == bit s ((r + 12 - x) % 12)
/-- Zusammenhängende Quintenstrecke a, a+7, …, a+6·7. -/
def strecke (a : Nat) : Nat := ((List.range 7).map fun i => 2 ^ ((a + 7 * i) % 12)).sum
def strecken : List Nat := (List.range 12).map strecke

/-- Die Siebentonmengen, aufgezählt über die fehlenden fünf Töne a < b < c < d < e. -/
def siebener : List Nat :=
  (List.range 12).flatMap fun a => ((List.range 12).filter (a < ·)).flatMap fun b =>
    ((List.range 12).filter (b < ·)).flatMap fun c => ((List.range 12).filter (c < ·)).flatMap fun d =>
      ((List.range 12).filter (d < ·)).map fun e => 4095 - 2^a - 2^b - 2^c - 2^d - 2^e

def sym7 : List Nat := siebener.filter symmetrisch

theorem symmetrische_mengen :
    siebener.length = 792 ∧ sym7.length = 120 ∧
    (sym7.filter fun s => strecken.contains s).length = 12 ∧
    strecken.all (fun s => groesse s == 7) = true := by decide +kernel

/-! ## Dreiklang-Orbifold (Dok. 399) -/

abbrev M2 := Int × Int × Int × Int
def A : M2 := (-1, 1, -1, 0)
def S : M2 := (0, 1, 1, 0)

theorem A_eigenschaften :
    mul2 A (mul2 A A) = (1, 0, 0, 1) ∧ A.1 + A.2.2.2 = -1 ∧
    det2 (1 - A.1, 0 - A.2.1, 0 - A.2.2.1, 1 - A.2.2.2) = 3 ∧
    det2 S = -1 ∧ mul2 (mul2 S A) S = mul2 A A := by decide

/-- Fixpunkte von (a, b) ↦ (b − a, −a) auf (ℤ_n)². -/
def fixp (n : Nat) : List (Nat × Nat) :=
  (List.range n).flatMap fun a => ((List.range n).filter fun b =>
    (b + n - a) % n == a && (n - a) % n == b).map fun b => (a, b)

theorem fixpunkte_12 : fixp 12 = [(0, 0), (4, 8), (8, 4)] := by decide +kernel

theorem fixpunkte_n : ((List.range 61).drop 1).all (fun n =>
    (fixp n).length == if n % 3 == 0 then 3 else 1) = true := by decide +kernel

/-! ## D4 als Modul über ℤ[ω] -/

/-- 2A aus Dok. 314 (wie in `Z3Chiralitaet`), zeilenweise. -/
def A2 : List (List Int) := [[-1, 1, 1, 1], [-1, -1, -1, 1], [-1, 1, -1, -1], [-1, -1, 1, -1]]
def ip (u v : List Int) : Int := (List.zipWith (· * ·) u v).sum
def anw (v : List Int) : List Int := A2.map fun r => ip r v / 2
def v1 : List Int := [-1, -1, 0, 0]
def v2 : List Int := [-1, 0, -1, 0]

/-- Determinante über Entwicklung nach der ersten Zeile. -/
def det3 (a b c : List Int) (i j k : Nat) : Int :=
  let g (r : List Int) (n : Nat) := r.getD n 0
  g a i * (g b j * g c k - g b k * g c j) - g a j * (g b i * g c k - g b k * g c i)
    + g a k * (g b i * g c j - g b j * g c i)
def det4 (a b c d : List Int) : Int :=
  a.getD 0 0 * det3 b c d 1 2 3 - a.getD 1 0 * det3 b c d 0 2 3
    + a.getD 2 0 * det3 b c d 0 1 3 - a.getD 3 0 * det3 b c d 0 1 2

/-- (v₁, Av₁, v₂, Av₂) liegt in D4 (gerade Koordinatensumme) und hat Determinante ±2 wie eine
    Basis von D4; A²v = −v − Av gibt darauf die Blockform Drehung ⊕ Drehung. -/
theorem d4_basis :
    let b := [v1, anw v1, v2, anw v2]
    b.all (fun v => v.sum % 2 == 0) = true ∧ det4 v1 (anw v1) v2 (anw v2) = -2 ∧
    [v1, v2].all (fun v => anw (anw v) == List.zipWith (fun x y => -x - y) v (anw v)) = true := by
  decide +kernel

/-- Für ein Teilgitter vom Index k wäre 9 = 4·k²; das hat keine ganze Lösung. -/
theorem kein_teilgitter (k : Nat) : 4 * (k * k) ≠ 9 := by omega

/-! ## Restkommas -/

theorem kommas : 3 ^ 12 > 2 ^ 19 ∧ 3 ^ 41 < 2 ^ 65 ∧ 3 ^ 53 > 2 ^ 84 := by decide +kernel

/-- 7 = (4375/4374)·(2·3⁷/5⁴) und 64/9 = (64/63)·7, über Kreuz ausmultipliziert. -/
theorem ragisma : 7 * 4374 * 5 ^ 4 = 4375 * (2 * 3 ^ 7) ∧ 64 * 63 = 64 * 7 * 9 := by decide +kernel

/-! ## Nullmodelle (Dok. 359, 360) -/

/-- Teilt die Primzahlen der Liste vollständig heraus; Rest 1 heißt: nur diese Primfaktoren. -/
def rest (ps : List Nat) (n : Nat) : Nat :=
  ps.foldl (fun m p => m / Nat.gcd m (p ^ 7)) n

theorem bruchraster :
    let r := (List.range 101).drop 1
    let l := r.flatMap fun p => (r.filter fun q => Nat.gcd p q == 1).map fun q => p * q
    l.length = 6087 ∧ (l.filter fun n => rest [2, 3, 5, 7, 11, 13] n == 1).length = 1453 := by
  decide +kernel

theorem dezimalwerte :
    (((List.range 10).drop 1).filter fun n => rest [2, 3, 5] n == 1).length = 8 ∧
    (((List.range 100).drop 1).filter fun n => rest [2, 3, 5] n == 1).length = 33 := by
  decide +kernel

end FfgftPilot.Harmonik
