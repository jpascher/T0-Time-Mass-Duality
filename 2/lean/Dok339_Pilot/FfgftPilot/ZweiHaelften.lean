import FfgftPilot.GitterD4
/-
  Dok. 407 — Eine Dreiheit, zwei Händigkeiten

  Baut auf `GitterD4.lean` auf (Isometrien als 2M, ganzzahlig).

  Bewiesen (vollständige Durchrechnung im Lean-Prüfkern, ohne Mathlib):
  * Die 16 Elemente der Ordnung 3 mit Spur −2 zerfallen in zwei Händigkeiten zu je acht;
    jedes der einen vertauscht mit jedem der anderen.
  * Die 64 Produkte sind paarweise verschieden und genau die 64 Elemente mit Spur 1.
  * τ (Dok. 321) ist ein solches Produkt; A aus Dok. 330/349 ist zu seiner Hälfte gleichwertig.
  * Für jedes der 64 Paare sind genau 3 der 9 Fixpunkte gemeinsam.
  * Die 24 Wurzeln und 4 Richtungen bilden mit dem Vorzeichen ε eine Lie-Algebra
    (Jacobi-Identität auf allen Basistripeln).
  * Die Bahnsummen von A bilden darin eine Unteralgebra der Dimension 8 mit nicht entarteter
    Killing-Form.
-/

namespace FfgftPilot.ZweiHaelften
open FfgftPilot.GitterD4

/-- Der antisymmetrische Teil von 2M ist selbstdual bzw. antiselbstdual. -/
def sd (m : M) : Bool :=
  m.c2.a - m.c1.b == m.c4.c - m.c3.d && m.c3.a - m.c1.c == m.c2.d - m.c4.b &&
  m.c4.a - m.c1.d == m.c3.b - m.c2.c
def asd (m : M) : Bool :=
  m.c2.a - m.c1.b == m.c3.d - m.c4.c && m.c3.a - m.c1.c == m.c4.b - m.c2.d &&
  m.c4.a - m.c1.d == m.c2.c - m.c3.b

def typA : List M := ord3.filter fun m => spur2 m == -4
def typT : List M := ord3.filter fun m => spur2 m == 2
def H1 : List M := typA.filter sd
def H2 : List M := typA.filter asd

theorem zwei_haendigkeiten : H1.length = 8 ∧ H2.length = 8 ∧ typA.length = 16 := by
  decide +kernel

theorem vertauschen : H1.all (fun a => H2.all fun b => a.mul b == b.mul a) = true := by
  decide +kernel

def produkte : List M := H1.flatMap fun a => H2.map fun b => a.mul b

/-- Jedes der 64 Elemente mit Spur 1 ist auf genau eine Weise ein Produkt. -/
theorem jedes_genau_einmal :
    produkte.length = 64 ∧ typT.length = 64 ∧
      typT.all (fun t => (produkte.filter fun p => p == t).length == 1) = true := by
  decide +kernel

/-- Die beiden Hälften von τ, spaltenweise als 2M. -/
def hA : M := ⟨⟨-1,-1,1,1⟩, ⟨1,-1,-1,1⟩, ⟨-1,1,-1,1⟩, ⟨-1,-1,-1,-1⟩⟩
def hB : M := ⟨⟨-1,-1,1,-1⟩, ⟨1,-1,-1,-1⟩, ⟨-1,1,-1,-1⟩, ⟨1,1,1,-1⟩⟩

/-- τ (Dok. 321) ist das Produkt hA·hB zweier Hälften verschiedener Händigkeit. -/
theorem tau_ist_AB : hA.mul hB = tau ∧ hB.mul hA = tau ∧
    ((hA ∈ H1 ∧ hB ∈ H2) ∨ (hA ∈ H2 ∧ hB ∈ H1)) := by
  decide +kernel

/-- `elA` aus Dok. 330/349 hat dieselbe Händigkeit wie hA und geht durch eine Gitterisometrie
    in hA über: g·elA = hA·g. -/
theorem elA_gleichwertig : (elA ∈ H1 ↔ hA ∈ H1) ∧
    auts.any (fun g => g.mul elA == hA.mul g) = true := by
  decide +kernel

/-! ### Fixpunkte
Aus 1 + A + Aᵀ = 0 folgt (1−A)(1−Aᵀ) = 3: Die Fixpunkte auf ℝ⁴/D4 sind x = (1−Aᵀ)v/3 mit v ∈ D4.
v und v' geben denselben Punkt, wenn v − v' ∈ (1−A)D4; wegen 3·D4 ⊂ (1−A)D4 ⊂ D4 mit Index 9
gehören zu jedem der neun Punkte genau neun der 81 Vertreter v modulo 3·D4. -/

def smul (k : Int) (v : V) : V := ⟨k * v.a, k * v.b, k * v.c, k * v.d⟩
def z3 : List Int := [0, 1, 2]
def vertreter : List V :=
  z3.flatMap fun p => z3.flatMap fun q => z3.flatMap fun r => z3.map fun s =>
    ((smul p ⟨1,-1,0,0⟩).add (smul q ⟨0,1,-1,0⟩)).add ((smul r ⟨0,0,1,-1⟩).add (smul s ⟨0,0,1,1⟩))

/-- 2Mᵀ·v. -/
def appT (m : M) (v : V) : V := ⟨dot m.c1 v, dot m.c2 v, dot m.c3 v, dot m.c4 v⟩
/-- 6x für x = (1−Mᵀ)v/3. -/
def x6 (m : M) (v : V) : V := v.dbl.sub (appT m v)
/-- w/12 liegt in D4. -/
def inD4 (w : V) : Bool :=
  w.a % 12 == 0 && w.b % 12 == 0 && w.c % 12 == 0 && w.d % 12 == 0 &&
    (w.a + w.b + w.c + w.d) % 24 == 0
/-- x ist unter n fest modulo D4; gerechnet mit 12(1−N)x = (2−2N)·6x. -/
def fest (n : M) (y : V) : Bool := inD4 (y.dbl.sub (n.app y))

theorem alle_fest : H1.all (fun a => vertreter.all fun v => fest a (x6 a v)) = true := by
  decide +kernel

/-- 27 = 3·9 der 81 Vertreter: drei der neun Punkte sind auch unter der anderen Hälfte fest. -/
theorem drei_gemeinsame : vertreter.length = 81 ∧
    H1.all (fun a => H2.all fun b =>
      (vertreter.filter fun v => fest b (x6 a v)).length == 27) = true := by
  decide +kernel

/-! ### Verschiebungsalgebra
Basis: 0–3 die Richtungen, 4–27 die Wurzeln in der Reihenfolge von `roots`.
Elemente sind Listen von Paaren (Index, Koeffizient). -/

abbrev El := List (Nat × Int)

def pos (v : V) : Nat := (roots.findIdx fun r => r == v) + 4
def wurzel (k : Nat) : V := roots.getD (k - 4) ⟨0,0,0,0⟩
def komp (v : V) (i : Nat) : Int :=
  match i with | 0 => v.a | 1 => v.b | 2 => v.c | _ => v.d

/-- Vorzeichen ε(u,v) = (−1)^Q(u,v), bilinear in den Koordinaten der einfachen Wurzeln. -/
def ep (u v : V) : Int :=
  let a1 := u.a; let a2 := u.a + u.b
  let a3 := (u.a + u.b + u.c - u.d) / 2; let a4 := (u.a + u.b + u.c + u.d) / 2
  let b1 := v.a; let b2 := v.a + v.b
  let b3 := (v.a + v.b + v.c - v.d) / 2; let b4 := (v.a + v.b + v.c + v.d) / 2
  if (a1*b1 + a2*b2 + a3*b3 + a4*b4 + a2*b1 + a3*b2 + a4*b2) % 2 == 0 then 1 else -1

def brB (i j : Nat) : El :=
  if i < 4 then
    if j < 4 then [] else [(j, komp (wurzel j) i)]
  else if j < 4 then [(i, - komp (wurzel i) j)]
  else
    let u := wurzel i; let v := wurzel j
    let s := dot u v
    if s == -1 then [(pos (u.add v), ep u v)]
    else if s == -2 then
      [(0, ep u v * u.a), (1, ep u v * u.b), (2, ep u v * u.c), (3, ep u v * u.d)]
    else []

def br (x y : El) : El :=
  x.flatMap fun p => y.flatMap fun q => (brB p.1 q.1).map fun r => (r.1, p.2 * q.2 * r.2)

def coef (x : El) (k : Nat) : Int := (x.map fun p => if p.1 == k then p.2 else 0).sum
def null (x : El) : Bool := x.all fun p => coef x p.1 == 0

theorem jacobi : (List.range 28).all (fun i => (List.range i).all fun j => (List.range j).all fun k =>
    null (br [(i,1)] (brB j k) ++ br [(j,1)] (brB k i) ++ br [(k,1)] (brB i j))) = true := by
  decide +kernel

theorem antisymmetrisch : (List.range 28).all (fun i => (List.range 28).all fun j =>
    null (brB i j ++ brB j i)) = true := by
  decide +kernel

/-! ### Was unter A bleibt
A wirkt auf den Wurzeln als Permutation mit Vorzeichen u(v). Weil A keine Wurzel fest lässt,
bleiben genau die acht Bahnsummen. Die Vorzeichen auf jeder Bahn folgen aus der Forderung, dass
A die Klammer erhält; auf den einfachen Wurzeln ist u = 1 gesetzt. -/

/-- Bild der Wurzel Nr. k (4–27) unter hA. -/
def bild (k : Nat) : Nat := pos (half (hA.app (wurzel k)))

/-- Vorzeichen u, Reihenfolge wie `roots`. -/
def vz : List Int := [1, 1, 1, 1, -1, 1, 1, -1, 1, -1, -1, 1, -1, 1, 1, -1, -1, 1, 1, -1, 1, 1, 1, 1]

def bahnen : List El :=
  [[(4, 1), (22, 1), (15, 1)],
   [(5, 1), (10, 1), (17, 1)],
   [(6, 1), (9, 1), (18, 1)],
   [(7, 1), (21, 1), (12, 1)],
   [(8, 1), (14, -1), (27, 1)],
   [(11, 1), (13, -1), (24, 1)],
   [(16, 1), (26, -1), (23, -1)],
   [(19, 1), (25, -1), (20, -1)]]

def spalte (i : Nat) : V :=
  match i with | 0 => hA.c1 | 1 => hA.c2 | 2 => hA.c3 | _ => hA.c4

def wirkt (x : El) : El := x.flatMap fun p =>
  if p.1 < 4 then
    [(0, p.2 * (spalte p.1).a), (1, p.2 * (spalte p.1).b),
     (2, p.2 * (spalte p.1).c), (3, p.2 * (spalte p.1).d)]
  else [(bild p.1, 2 * p.2 * vz.getD (p.1 - 4) 0)]
/-- `wirkt` ist das Doppelte der Wirkung; deshalb die Faktoren 2 und 4. -/
def mal (c : Int) (x : El) : El := x.map fun p => (p.1, c * p.2)

theorem automorphismus : (List.range 28).all (fun i => (List.range i).all fun j =>
    null (br (wirkt [(i,1)]) (wirkt [(j,1)]) ++ mal (-2) (wirkt (brB i j)))) = true := by
  decide +kernel

theorem ordnung_drei : (List.range 28).all (fun i =>
    null (wirkt (wirkt (wirkt [(i,1)])) ++ [(i,-8)])) = true := by
  decide +kernel

/-- Die acht Bahnsummen. -/
def bs (i : Nat) : El := bahnen.getD i []
def ids : List Nat := List.range 8

theorem bahnsummen_fest : ids.all (fun i => null (wirkt (bs i) ++ mal (-2) (bs i))) = true := by
  decide +kernel

/-- Strukturkonstanten der Bahnsummen: abgelesen am ersten Glied jeder Bahn. -/
def sk (i j k : Nat) : Int :=
  coef (br (bs i) (bs j)) ((bs k).headD (0,0)).1 * ((bs k).headD (0,0)).2

/-- Abgeschlossen: [Xᵢ,Xⱼ] ist eine ganzzahlige Kombination der acht. -/
theorem abgeschlossen : ids.all (fun i => ids.all fun j =>
    null (br (bs i) (bs j) ++ ids.flatMap fun k => mal (- sk i j k) (bs k))) = true := by
  decide +kernel

/-- Killing-Form der acht: K(X,Y) = Spur(ad X ∘ ad Y). -/
def tab : List (List (List Int)) := ids.map fun i => ids.map fun j => ids.map fun k => sk i j k
def tk (i j k : Nat) : Int := ((tab.getD i []).getD j []).getD k 0
def kil (i j : Nat) : Int := (ids.map fun c => (ids.map fun d => tk i c d * tk j d c).sum).sum

/-- Das 6-Fache der inversen Matrix. -/
def kinv : List (List Int) :=
  [[0, 0, 0, -1, 0, 0, 0, 0], [0, 0, -1, 0, 0, 0, 0, 0], [0, -1, 0, 0, 0, 0, 0, 0], [-1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1, 0, 0], [0, 0, 0, 0, -1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 0, 0, -1, 0]]

/-- Die Killing-Form ist umkehrbar. Die Algebra ist damit halbeinfach und hat Dimension 8;
    die einzige halbeinfache Algebra dieser Dimension ist über ℂ vom Typ A₂, also su(3) [E]. -/
theorem killing_umkehrbar : ids.all (fun i => ids.all fun j =>
    (ids.map fun k => kil i k * ((kinv.getD k []).getD j 0)).sum == if i == j then 6 else 0) = true := by
  decide +kernel


end FfgftPilot.ZweiHaelften
