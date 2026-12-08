/-
  Chiralität auf T⁴/Z₃ — Lift-Phasen, Fixpunkt-Arithmetik, Kommutant und
  SO(10)-Inhalt (Fortsetzung von `FfgftPilot.Z3Chiralitaet`)

  Bewiesen wird endliche Arithmetik:
  * T1: Für alle Lift-Phasen ωᵃ (a = 0, 1, 2) und alle inneren Z₃-Wirkungen
    ω^(c·n) auf drei Witt-Paaren bleibt je Zustand entweder ein voller linker
    Spinor oder genau eine rechte Komponente invariant; vollständig ist das
    Spektrum nur für a = 0, c = (0, 0, 0).
  * T2: Arithmetik in ℤ[ω]: (1 − ω)(1 − ω̄) = 3, ω + ω̄ = −1; Fixpunktbeitrag
    (2 − (−1))/9 = 1/3, Index (0 + 3 + 3)/3 = 2; Orbifold-Euler-Zahl 24.
  * T3a: Der Kommutant von A in so(4) enthält vier unabhängige Elemente,
    das Bild des Kommutators ist mindestens zweidimensional.
  * T3b: Der 16-zählige Spinor aus fünf Witt-Paaren trägt mit
    3Y = 3(n₄ + n₅) − 2N_Farbe genau die Hyperladungen von Dok. 400.

  Nicht Gegenstand des Beweises und als etablierte Mathematik [E] benutzt:
  Spin(4) = Sp(1) × Sp(1) mit den Chiralitäten als Faktoren, die
  Fixpunktformel von Atiyah–Bott, die Dimensionsformel (Kern + Bild = 6) und
  die Lesart der fünf Witt-Paare als Farbe und schwacher Isospin.
-/
import FfgftPilot.Z3Chiralitaet

namespace FfgftPilot.Chiralitaet3
open FfgftPilot.Z3Chiralitaet

/-! ## T1: Lift-Phasen und innere Z₃-Wirkungen -/

/-- Alle Besetzungen (n₁, n₂, n₃) dreier Witt-Paare. -/
def bits3 : List (List Nat) :=
  [[0,0,0],[0,0,1],[0,1,0],[0,1,1],[1,0,0],[1,0,1],[1,1,0],[1,1,1]]

/-- Alle inneren Z₃-Wirkungen c = (c₁, c₂, c₃) ∈ ℤ₃³. -/
def cs : List (List Nat) :=
  (List.range 3).foldl (fun acc x => acc ++ ((List.range 3).foldl
    (fun acc2 y => acc2 ++ ((List.range 3).map (fun z => [x, y, z]))) [])) []

/-- Exponent der inneren Phase ω^(c·n). -/
def t (c n : List Nat) : Nat :=
  (c.getD 0 0 * n.getD 0 0 + c.getD 1 0 * n.getD 1 0 + c.getD 2 0 * n.getD 2 0) % 3

/-- Invariante Komponenten im linken (trivialen) bzw. rechten (gedrehten)
    Faktor unter dem Lift ωᵃ·S kombiniert mit der inneren Phase ωᵗ. -/
def kl (a tt : Nat) : Nat := ([a, a].filter (fun x => (x + tt) % 3 == 0)).length
def kr (a tt : Nat) : Nat := ([a + 1, a + 2].filter (fun x => (x + tt) % 3 == 0)).length

theorem cs_Anzahl : cs.length = 27 := by decide +kernel

/-- T1a/b: je Zustand voller linker Spinor (2, 0) oder genau eine rechte
    Komponente (0, 1); ein voller rechter Spinor kommt nie vor. -/
theorem T1_links_oder_halb_rechts :
    (List.range 3).all (fun a => cs.all (fun c => bits3.all (fun n =>
      (kl a (t c n) == 2 && kr a (t c n) == 0) ||
      (kl a (t c n) == 0 && kr a (t c n) == 1)))) = true := by
  decide +kernel

/-- T1c: vollständig (alle Zustände voller Spinor) nur für a = 0, c = (0,0,0). -/
theorem T1_vollstaendig_nur_trivial :
    ((List.range 3).map (fun a =>
      cs.filter (fun c => bits3.all (fun n => kl a (t c n) == 2))))
      = [[[0, 0, 0]], [], []] := by
  decide +kernel

/-! ## T2: Arithmetik in ℤ[ω] und Euler-Zahl -/

/-- x + yω als (x, y); ω² = −1 − ω. -/
def zmul (p q : Int × Int) : Int × Int :=
  (p.1 * q.1 - p.2 * q.2, p.1 * q.2 + p.2 * q.1 - p.2 * q.2)

def omega : Int × Int := (0, 1)
def omega2 : Int × Int := zmul omega omega

theorem omega_Werte :
    (omega2 == (-1, -1) && zmul omega omega2 == (1, 0)) = true := by decide +kernel

/-- Spur von q auf dem gedrehten Faktor: ω + ω̄ = −1. -/
theorem Spur_rechts : (omega.1 + omega2.1, omega.2 + omega2.2) = ((-1 : Int), (0 : Int)) := by
  decide +kernel

/-- (1 − ω)(1 − ω̄) = 3, also |1 − ω|⁴ = 9 = det(1 − A). -/
theorem eins_minus_omega : zmul (1, -1) (1 - omega2.1, -omega2.2) = (3, 0) := by
  decide +kernel

/-- Fixpunktbeitrag (2 − (−1))/9 = 1/3; neun Fixpunkte geben 3; Index
    (0 + 3 + 3)/3 = 2; Orbifold-Euler-Zahl (0 + 8·9)/3 = 24; Auflösung
    −9/3 + 9·3 = 24. -/
theorem Fixpunkt_Arithmetik :
    (3 * 3 == 9 * 1 &&            -- (2 − (−1))/9 = 1/3
     9 * 1 == 3 * 3 &&            -- 9 · 1/3 = 3
     (0 + 3 + 3) / 3 == 2 &&
     (0 + 8 * 9) / 3 == 24 &&
     ((-9 : Int) / 3 + 9 * 3 == 24)) = true := by
  decide +kernel

/-! ## T3a: Kommutant von A in so(4) -/

/-- Linksmultiplikation mit i, j, k und Rechtsmultiplikation mit i + j + k. -/
def K1 : Mat := [[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]
def K2 : Mat := [[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]]
def K3 : Mat := [[0,0,0,-1],[0,0,-1,0],[0,1,0,0],[1,0,0,0]]
def K4 : Mat := [[0,-1,-1,-1],[1,0,1,-1],[1,-1,0,1],[1,1,-1,0]]

def antisym (K : Mat) : Bool := List.zipWith (List.zipWith (· + ·)) K (transp K) == ein 0

/-- Alle vier sind antisymmetrisch (in so(4)) und vertauschen mit M = 2A. -/
theorem Kommutant_enthaelt :
    ([K1, K2, K3, K4].all (fun K => antisym K && mm M K == mm K M)) = true := by
  decide +kernel

/-- Unabhängigkeit: Einträge (0,1), (0,2), (0,3), (1,2) der vier Elemente
    bilden eine 4×4-Matrix mit Determinante −2 ≠ 0. -/
def eintrag (K : Mat) (i j : Nat) : Int := (zeile K i).getD j 0
theorem Kommutant_unabhaengig :
    det4 ([K1, K2, K3, K4].map (fun K => [eintrag K 0 1, eintrag K 0 2, eintrag K 0 3, eintrag K 1 2]))
      = -2 := by
  decide +kernel

/-- Das Bild des Kommutators ist mindestens zweidimensional: [M, E₀₁] und
    [M, E₀₂] haben an den Stellen (0,1), (0,2) die Minore det = 1. -/
def E01 : Mat := [[0,1,0,0],[-1,0,0,0],[0,0,0,0],[0,0,0,0]]
def E02 : Mat := [[0,0,1,0],[0,0,0,0],[-1,0,0,0],[0,0,0,0]]
def komm (K : Mat) : Mat := minus (mm M K) (mm K M)
theorem Bild_mindestens_zwei :
    (eintrag (komm E01) 0 1 * eintrag (komm E02) 0 2
      - eintrag (komm E01) 0 2 * eintrag (komm E02) 0 1) ≠ 0 := by
  decide +kernel

/-! ## T3b: 16-zähliger Spinor aus fünf Witt-Paaren -/

def bits5 : List (List Nat) :=
  (List.range 32).map (fun m => (List.range 5).map (fun i => (m / 2 ^ i) % 2))

/-- Gerade Besetzung: eine Weyl-Hälfte. -/
def gerade : List (List Nat) := bits5.filter (fun n => (n.foldl (· + ·) 0) % 2 == 0)

def nFarbe (n : List Nat) : Int := (n.getD 0 0 + n.getD 1 0 + n.getD 2 0 : Nat)
def nSchwach (n : List Nat) : Int := (n.getD 3 0 + n.getD 4 0 : Nat)

/-- 3Y = 3(n₄ + n₅) − 2 N_Farbe, aus Y = 2T₃R + (B − L). -/
def y3 (n : List Nat) : Int := 3 * nSchwach n - 2 * nFarbe n
/-- 6Q = 3(n₄ − n₅) + 3Y mit Q = T₃L + Y/2. -/
def q6 (n : List Nat) : Int := 3 * ((n.getD 3 0 : Int) - (n.getD 4 0 : Int)) + y3 n

def zaehle (v : Int) : Nat := (gerade.filter (fun n => y3 n == v)).length

/-- 16 Zustände mit 3Y = 1 (×6, q), −4 (×3, uᶜ), 2 (×3, dᶜ), −3 (×2, ℓ),
    6 (×1, eᶜ), 0 (×1, νᶜ): genau die Werte von Dok. 400. -/
theorem SM_Inhalt :
    (gerade.length == 16 &&
     zaehle 1 == 6 && zaehle (-4) == 3 && zaehle 2 == 3 &&
     zaehle (-3) == 2 && zaehle 6 == 1 && zaehle 0 == 1) = true := by
  decide +kernel

/-- SU(2)_L-Dubletts (n₄ ≠ n₅) sind genau die Zustände mit 3Y ∈ {1, −3} (q, ℓ). -/
theorem Dubletts_q_und_l :
    gerade.all (fun n => (n.getD 3 0 != n.getD 4 0) == (y3 n == 1 || y3 n == -3)) = true := by
  decide +kernel

/-- Alle Ladungen in Dritteln (6Q gerade); es gibt einen neutralen Zustand mit Y = 0. -/
theorem Ladungen_Drittel :
    (gerade.all (fun n => q6 n % 2 == 0) &&
     gerade.any (fun n => y3 n == 0 && q6 n == 0)) = true := by
  decide +kernel

/-- T3e: Mit der Phase ω^(2T₃R) = ω^(n₄+n₅−1) bleiben nur die Dubletts invariant;
    uᶜ, dᶜ, eᶜ, νᶜ würden wegprojiziert. -/
theorem Z3_auf_SU2R_projiziert :
    gerade.all (fun n => (((n.getD 3 0 + n.getD 4 0 + 2) % 3) == 0) == (n.getD 3 0 != n.getD 4 0))
      = true := by
  decide +kernel

end FfgftPilot.Chiralitaet3
