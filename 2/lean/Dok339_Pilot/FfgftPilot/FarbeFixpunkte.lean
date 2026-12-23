import FfgftPilot.ZweiHaelften
import FfgftPilot.Dok342
/-
  Dok. 408 bis 411 — Ein Vorzeichen aus der Dreiheit, Farbe aus den Fixpunkten

  Baut auf `ZweiHaelften.lean` auf (A als 2A = hA, die 24 Wurzeln von D4, Basis mit 28 Moden).

  Bewiesen (vollständige Durchrechnung im Lean-Prüfkern, ohne Mathlib):
  * Dok. 409: u·Av ist ganz, und u·Av + v·Au = −u·v. Das Vorzeichen ε(u,v) = (−1)^(u·Av)
    erfüllt alle Regeln aus Dok. 407. Die 28 Moden bilden damit eine Lie-Algebra
    (Jacobi-Identität auf allen Basistripeln), und A wirkt darauf ohne jede Zusatzphase.
  * Die acht Bahnsummen sind fest, bilden eine Unteralgebra und haben eine nicht entartete
    Killing-Form.
  * Verlangt man, dass A·B die Richtung x₄ festhält, bleibt genau ein Partner B übrig. Eine
    Phase längs x₄ allein verträgt sich mit A nur, wenn sie verschwindet (Dok. 408).
  * Dok. 410, Satz A: Die acht Bahnen füllen die acht von null verschiedenen Klassen von
    D4/(1−A)D4. Mit acht monomialen 3×3-Matrizen T über ℤ[ω] gilt
    TᵢTⱼ − TⱼTᵢ = i√3·Σ fᵢⱼₖTₖ. Also ist E ↦ T/(i√3) ein Triplett mit |c| = 1/√3. Die neun
    Weyl-Matrizen sind paarweise orthogonal und spannen alle 3×3-Matrizen auf; das Triplett
    ist damit irreduzibel.
  * Verschiebungen auf dem Triplett vertauschen bis auf eine dritte Einheitswurzel; zu festem
    f ≠ 0 kommen alle drei Werte vor.
  * Dok. 411, Satz A: Die Frobenius-Orbits f₂, f₃, f₄ sind Basen von GF(27) über GF(3), die
    drei Elemente von f₁ haben die Summe null.

  Nicht Gegenstand des Beweises: dass die acht Moden Gluonen und die drei Kopien Generationen
  sind.
-/

namespace FfgftPilot.FarbeFixpunkte
open FfgftPilot.GitterD4 FfgftPilot.ZweiHaelften

/-! ### 1. Das Vorzeichen (Dok. 409) -/

/-- 2·(u·Av). -/
def uAv (u v : V) : Int := dot u (hA.app v)

/-- ε(u,v) = (−1)^(u·Av). -/
def eps (u v : V) : Int := if (uAv u v / 2) % 2 == 0 then 1 else -1

theorem zerlegung : roots.all (fun u => roots.all fun v =>
    uAv u v % 2 == 0 && uAv u v + uAv v u == -2 * dot u v) = true := by
  decide +kernel

/-- Tausch gibt (−1)^(u·v), auf den Wurzeln ist ε(u,u) = −1, und A ändert ε nicht. -/
theorem regeln : roots.all (fun u => eps u u == -1 && roots.all fun v =>
    eps u v * eps v u == (if dot u v % 2 == 0 then 1 else -1) &&
      eps (half (hA.app u)) (half (hA.app v)) == eps u v) = true := by
  decide +kernel

/-- ε ist in beiden Argumenten multiplikativ. -/
theorem multiplikativ : roots.all (fun u => roots.all fun v => roots.all fun w =>
    eps (u.add v) w == eps u w * eps v w && eps w (u.add v) == eps w u * eps w v) = true := by
  decide +kernel

/-! ### 2. Die Algebra der 28 Moden mit diesem Vorzeichen -/

def brE (i j : Nat) : El :=
  if i < 4 then
    if j < 4 then [] else [(j, komp (wurzel j) i)]
  else if j < 4 then [(i, - komp (wurzel i) j)]
  else
    let u := wurzel i; let v := wurzel j
    let s := dot u v
    if s == -1 then [(pos (u.add v), eps u v)]
    else if s == -2 then
      [(0, eps u v * u.a), (1, eps u v * u.b), (2, eps u v * u.c), (3, eps u v * u.d)]
    else []

def klE (x y : El) : El :=
  x.flatMap fun p => y.flatMap fun q => (brE p.1 q.1).map fun r => (r.1, p.2 * q.2 * r.2)

theorem jacobi : (List.range 28).all (fun i => (List.range i).all fun j => (List.range j).all fun k =>
    null (klE [(i,1)] (brE j k) ++ klE [(j,1)] (brE k i) ++ klE [(k,1)] (brE i j))) = true := by
  decide +kernel

theorem antisymmetrisch : (List.range 28).all (fun i => (List.range 28).all fun j =>
    null (brE i j ++ brE j i)) = true := by
  decide +kernel

/-- Wirkung von A, verdoppelt, ohne Vorzeichen auf den Wurzeln. -/
def wirktE (x : El) : El := x.flatMap fun p =>
  if p.1 < 4 then
    [(0, p.2 * (spalte p.1).a), (1, p.2 * (spalte p.1).b),
     (2, p.2 * (spalte p.1).c), (3, p.2 * (spalte p.1).d)]
  else [(bild p.1, 2 * p.2)]

theorem ohne_zusatzphase : (List.range 28).all (fun i => (List.range i).all fun j =>
    null (klE (wirktE [(i,1)]) (wirktE [(j,1)]) ++ mal (-2) (wirktE (brE i j)))) = true := by
  decide +kernel

/-! ### 3. Die acht festen Moden -/

/-- Die acht Dreierbahnen von A auf den Wurzeln (Nummern 4–27). -/
def bahn : List (List Nat) :=
  [[4,22,15], [5,10,17], [6,9,18], [7,21,12], [8,14,27], [11,13,24], [16,26,23], [19,25,20]]

theorem bahnen_vollstaendig :
    bahn.all (fun o => o.all fun k => o.contains (bild k)) = true ∧
      (List.range 24).all (fun k => (bahn.filter fun o => o.contains (k + 4)).length == 1) = true := by
  decide +kernel

/-- E_[α] = E_α + E_{Aα} + E_{A²α}. -/
def bsE (i : Nat) : El := (bahn.getD i []).map fun k => (k, 1)

theorem bahnsummen_fest : ids.all (fun i => null (wirktE (bsE i) ++ mal (-2) (bsE i))) = true := by
  decide +kernel

/-- Strukturkonstanten, abgelesen am ersten Glied jeder Bahn. -/
def fk (i j k : Nat) : Int := coef (klE (bsE i) (bsE j)) ((bahn.getD k []).headD 0)

theorem abgeschlossen : ids.all (fun i => ids.all fun j =>
    null (klE (bsE i) (bsE j) ++ ids.flatMap fun k => mal (- fk i j k) (bsE k))) = true := by
  decide +kernel

def tabE : List (List (List Int)) := ids.map fun i => ids.map fun j => ids.map fun k => fk i j k
def f (i j k : Nat) : Int := ((tabE.getD i []).getD j []).getD k 0
def kilE (i j : Nat) : Int := (ids.map fun c => (ids.map fun d => f i c d * f j d c).sum).sum

/-- Jede Zeile der Killing-Form hat genau einen Eintrag, ±6, in verschiedenen Spalten: Sie ist
    umkehrbar, die Algebra also halbeinfach von der Dimension 8, vom Typ su(3) [E]. -/
theorem killing_umkehrbar :
    ids.all (fun i => (ids.filter fun j => kilE i j != 0).length == 1 &&
      (ids.filter fun j => kilE j i != 0).length == 1 &&
      ids.all fun j => kilE i j == 0 || kilE i j == 6 || kilE i j == -6) = true := by
  decide +kernel

/-- Von den acht Drehungen der anderen Händigkeit lässt genau eine das Produkt A·B die
    Richtung x₄ festhalten. -/
theorem partner_eindeutig :
    ((if hA ∈ H1 then H2 else H1).filter fun b => (hA.mul b).c4 == ⟨0,0,0,2⟩) = [hB] := by
  decide +kernel

/-- Dok. 408: Für jede der 16 Drehungen vom Typ A gibt es eine Wurzel v mit (Av)₄ − v₄ = 1. Eine
    Phase e^{iφv₄} längs x₄ allein, die A nicht ändert, erfüllt also e^{iφ} = 1. -/
theorem laengs_x4 : typA.all (fun a => roots.any fun v => (a.app v).d - 2 * v.d == 2) = true := by
  decide +kernel

/-! ### 4. Bahnen und Fixpunkte (Dok. 410) -/

/-- v liegt in (1−A)D4 genau dann, wenn (1−Aᵀ)v/3 in D4 liegt, denn (1−A)(1−Aᵀ) = 3. -/
def nullklasse (v : V) : Bool :=
  let y := x6 hA v
  y.a % 6 == 0 && y.b % 6 == 0 && y.c % 6 == 0 && y.d % 6 == 0 && (y.a + y.b + y.c + y.d) % 12 == 0

/-- Neun Klassen: 9 der 81 Vertreter von D4/3D4 liegen in (1−A)D4. -/
theorem neun_klassen : vertreter.length = 81 ∧ (vertreter.filter nullklasse).length = 9 := by
  decide +kernel

/-- Keine Wurzel liegt in der Nullklasse, und zwei Wurzeln liegen genau dann in derselben
    Klasse, wenn sie zur selben Bahn gehören. -/
theorem acht_klassen : (List.range 24).all (fun i => !(nullklasse (wurzel (i + 4))) &&
    (List.range 24).all fun j => nullklasse ((wurzel (i + 4)).sub (wurzel (j + 4))) ==
      bahn.any fun o => o.contains (i + 4) && o.contains (j + 4)) = true := by
  decide +kernel

/-- Beim Kommutator addieren sich die Klassen. -/
theorem klassen_addieren : ids.all (fun i => ids.all fun j => ids.all fun k => f i j k == 0 ||
    nullklasse (((wurzel ((bahn.getD i []).headD 0)).add (wurzel ((bahn.getD j []).headD 0))).sub
      (wurzel ((bahn.getD k []).headD 0)))) = true := by
  decide +kernel

/-! ### 5. Das Triplett, exakt über ℤ[ω] -/

/-- a + bω mit ω² = −1 − ω. -/
structure E where
  a : Int
  b : Int
deriving DecidableEq

def E.add (x y : E) : E := ⟨x.a + y.a, x.b + y.b⟩
def E.sub (x y : E) : E := ⟨x.a - y.a, x.b - y.b⟩
def E.mul (x y : E) : E := ⟨x.a * y.a - x.b * y.b, x.a * y.b + x.b * y.a - x.b * y.b⟩
/-- Komplexe Konjugation: ω ↦ ω² = −1 − ω. -/
def E.konj (x : E) : E := ⟨x.a - x.b, -x.b⟩

/-- 3×3-Matrizen als Funktion auf Indizes 0, 1, 2. -/
abbrev Mat := List (List E)
def el (m : Mat) (i j : Nat) : E := (m.getD i []).getD j ⟨0,0⟩
def idx : List Nat := [0, 1, 2]
def mk (g : Nat → Nat → E) : Mat := idx.map fun i => idx.map fun j => g i j
def summe (l : List E) : E := l.foldl E.add ⟨0,0⟩
def mmul (x y : Mat) : Mat := mk fun i j => summe (idx.map fun k => (el x i k).mul (el y k j))
def msub (x y : Mat) : Mat := mk fun i j => (el x i j).sub (el y i j)
def mskal (c : E) (x : Mat) : Mat := mk fun i j => c.mul (el x i j)
def spur (x : Mat) : E := summe (idx.map fun i => el x i i)
def adj (x : Mat) : Mat := mk fun i j => (el x j i).konj

/-- i√3 = 1 + 2ω. -/
def theta : E := ⟨1, 2⟩
theorem theta_quadrat : theta.mul theta = ⟨-3, 0⟩ := by decide

/-- Die acht Matrizen, Reihenfolge wie `bahn`. -/
def T : List Mat :=
  [[[⟨0,0⟩,⟨0,0⟩,⟨-1,0⟩], [⟨-1,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨0,0⟩,⟨-1,0⟩,⟨0,0⟩]],
   [[⟨-1,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨0,0⟩,⟨0,-1⟩,⟨0,0⟩], [⟨0,0⟩,⟨0,0⟩,⟨1,1⟩]],
   [[⟨-1,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨0,0⟩,⟨1,1⟩,⟨0,0⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,-1⟩]],
   [[⟨0,0⟩,⟨-1,0⟩,⟨0,0⟩], [⟨0,0⟩,⟨0,0⟩,⟨-1,0⟩], [⟨-1,0⟩,⟨0,0⟩,⟨0,0⟩]],
   [[⟨0,0⟩,⟨0,0⟩,⟨1,1⟩], [⟨0,-1⟩,⟨0,0⟩,⟨0,0⟩], [⟨0,0⟩,⟨-1,0⟩,⟨0,0⟩]],
   [[⟨0,0⟩,⟨1,1⟩,⟨0,0⟩], [⟨0,0⟩,⟨0,0⟩,⟨-1,0⟩], [⟨0,-1⟩,⟨0,0⟩,⟨0,0⟩]],
   [[⟨0,0⟩,⟨0,0⟩,⟨0,-1⟩], [⟨1,1⟩,⟨0,0⟩,⟨0,0⟩], [⟨0,0⟩,⟨-1,0⟩,⟨0,0⟩]],
   [[⟨0,0⟩,⟨0,-1⟩,⟨0,0⟩], [⟨0,0⟩,⟨0,0⟩,⟨-1,0⟩], [⟨1,1⟩,⟨0,0⟩,⟨0,0⟩]]]
def t (i : Nat) : Mat := T.getD i []

/-- TᵢTⱼ − TⱼTᵢ = i√3·Σₖ fᵢⱼₖTₖ für alle 64 Paare: E_[α] ↦ T/(i√3) erfüllt alle Klammern. -/
theorem triplett : ids.all (fun i => ids.all fun j =>
    msub (mmul (t i) (t j)) (mmul (t j) (t i)) ==
      mskal theta (mk fun r s => summe (ids.map fun k => (⟨f i j k, 0⟩ : E).mul (el (t k) r s)))) =
    true := by
  decide +kernel

/-- Jede Matrix ist unitär, hat also nur Einträge vom Betrag 0 oder 1 (|c| = 1/√3), und ist
    spurfrei. Verschiedene sind orthogonal, Spur(Tₐ†T_b) = 3δ: Zusammen mit der Eins sind es
    neun unabhängige 3×3-Matrizen, also alle. Das Triplett ist treu und irreduzibel. -/
theorem weyl_orthogonal : ids.all (fun i => spur (t i) == ⟨0,0⟩ &&
    mmul (adj (t i)) (t i) == mk (fun r s => if r == s then ⟨1,0⟩ else ⟨0,0⟩) &&
    ids.all fun j => spur (mmul (adj (t i)) (t j)) == if i == j then ⟨3,0⟩ else ⟨0,0⟩) = true := by
  decide +kernel

/-! ### 6. Verschiebungen von Fixpunkt zu Fixpunkt -/

/-- ω^n. -/
def om (n : Nat) : E := match n % 3 with | 0 => ⟨1,0⟩ | 1 => ⟨0,1⟩ | _ => ⟨-1,-1⟩
/-- XᵐZⁿ mit X der zyklischen Vertauschung und Z = diag(1, ω, ω²). -/
def weyl (m n : Nat) : Mat := mk fun i j => if (j + m) % 3 == i then om (n * j) else ⟨0,0⟩

/-- T_fT_g = ω^⟨f,g⟩T_gT_f mit ⟨f,g⟩ = nm' − mn' (mod 3). -/
theorem verschiebungen : idx.all (fun m => idx.all fun n => idx.all fun p => idx.all fun q =>
    mmul (weyl m n) (weyl p q) ==
      mskal (om (n * p + 2 * m * q)) (mmul (weyl p q) (weyl m n))) = true := by
  decide +kernel

/-- Für festes f ≠ 0 kommen alle drei Werte vor, je dreimal. -/
theorem alle_drei_werte : idx.all (fun m => idx.all fun n => (m == 0 && n == 0) ||
    idx.all fun w => ((idx.flatMap fun p => idx.map fun q => (n * p + 2 * m * q) % 3).filter
      fun x => x == w).length == 3) = true := by
  decide +kernel

/-! ### 7. Frobenius-Orbits als Basen (Dok. 411) -/

open FfgftPilot.GF27 in
/-- Drei Elemente gˡ sind über GF(3) unabhängig: Nur die Null-Kombination gibt null. -/
def basis (K : List Nat) : Bool :=
  let g := fun i => FfgftPilot.GF27.pow 3 (K.getD i 0)
  idx.all fun a => idx.all fun b => idx.all fun c =>
    (add (mul a (g 0)) (add (mul b (g 1)) (mul c (g 2))) == 0) == (a == 0 && b == 0 && c == 0)

open FfgftPilot.GF27 in
/-- f₁ hat die Summe null und ist keine Basis; f₂, f₃ und f₄ sind Basen. -/
theorem orbits_als_basen :
    add (FfgftPilot.GF27.pow 3 1) (add (FfgftPilot.GF27.pow 3 3) (FfgftPilot.GF27.pow 3 9)) = 0 ∧
      basis [1, 3, 9] = false ∧ basis [17, 25, 23] = true ∧ basis [5, 15, 19] = true ∧
      basis [7, 21, 11] = true := by
  decide +kernel

/-- Der Frobenius (Exponent mal 3) vertauscht die drei Elemente jedes Orbits reihum. -/
theorem frobenius_reihum : [[1,3,9],[17,25,23],[5,15,19],[7,21,11]].all (fun K =>
    K.map (fun k => 3 * k % 26) == [K.getD 1 0, K.getD 2 0, K.getD 0 0]) = true := by
  decide +kernel

end FfgftPilot.FarbeFixpunkte
