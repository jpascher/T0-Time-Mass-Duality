/-
  Dok. 293, 364, 367, 368, 370, 372 — Die sechzig Drehungen des Ikosaeders

  Gerechnet wird in ℤ[φ], φ² = φ + 1; die Drehmatrizen haben Einträge in ½ℤ[φ], gespeichert
  ist deshalb S = 2R. Die Gruppe entsteht aus den zwölf ganzzahligen Drehungen (A₄:
  gerade Vorzeichenwechsel mal zyklische Vertauschung) und den fünf Potenzen der Drehung R₅
  um 72° um die Achse (0, 1, φ).

  Die Modenbasis ist v_k = (1, ωᵏ, ω²ᵏ)/√3. Für ⟨v_i|R|v_j⟩ = (a₀ + a₁ω + a₂ω²)/6 gilt
     36·|⟨v_i|R|v_j⟩|² = a₀² + a₁² + a₂² − a₀a₁ − a₁a₂ − a₂a₀,
  damit bleibt die ganze Rechnung in ℤ[φ].

  Bewiesen (vollständige Durchrechnung im Lean-Prüfkern, ohne Mathlib):
  * Es sind 60 verschiedene Drehungen, abgeschlossen unter den Erzeugern.
  * Reichweitensatz von Dok. 372: genau die acht Werte
    0, (5−3φ)/9, 1/9, 2/9, 4/9, 5/9, (2+3φ)/9, 1 kommen vor.
  * Gewichte von R₅ auf v₁: p₀ = 2/9, p₁ = (2+3φ)/9, p₂ = (5−3φ)/9, Summe 1.
  * p₁ = φ⁸·p₂ und p₀ = 2φ⁴·p₂ (Dok. 368).
  * Von den 24 Fünferdrehungen geben zwölf |⟨v₀|R|v₁⟩|² = 2/9 und zwölf 4/9. Der Wert 2/9
    gehört also zu einer diskreten Wahl der Achse und des Winkels (Dok. 293, P3).
  * Reduktion modulo 3: φ³ = 1 − φ in GF(9), φ hat Ordnung 8, und die sechzig Matrizen
    bleiben verschieden (Dok. 364).
  * Der Ikosaedergraph: 5-regulär, 30 Kanten, (A − 5)(A + 1)(A² − 5) = 0, Vielfachheiten
    1, 3, 5, 3 (Dok. 364).
-/

namespace FfgftPilot.Ikosaeder

/-- a + bφ. -/
structure G where
  a : Int
  b : Int
deriving DecidableEq

instance : Add G := ⟨fun x y => ⟨x.a + y.a, x.b + y.b⟩⟩
instance : Sub G := ⟨fun x y => ⟨x.a - y.a, x.b - y.b⟩⟩
instance : Neg G := ⟨fun x => ⟨-x.a, -x.b⟩⟩
instance : Mul G := ⟨fun x y => ⟨x.a * y.a + x.b * y.b, x.a * y.b + x.b * y.a + x.b * y.b⟩⟩

def phi : G := ⟨0, 1⟩
def z (n : Int) : G := ⟨n, 0⟩

/-- φ² = φ + 1. -/
theorem phi_quadrat : phi * phi = phi + z 1 := by decide

/-! ## Die Gruppe -/

/-- Matrix S = 2R, zeilenweise. -/
structure Mat where
  x11 : G
  x12 : G
  x13 : G
  x21 : G
  x22 : G
  x23 : G
  x31 : G
  x32 : G
  x33 : G
deriving DecidableEq

def halb (x : G) : G := ⟨x.a / 2, x.b / 2⟩

/-- 2(RR') = (2R)(2R')/2. -/
def Mat.mul (m n : Mat) : Mat :=
  ⟨halb (m.x11*n.x11 + m.x12*n.x21 + m.x13*n.x31), halb (m.x11*n.x12 + m.x12*n.x22 + m.x13*n.x32),
   halb (m.x11*n.x13 + m.x12*n.x23 + m.x13*n.x33),
   halb (m.x21*n.x11 + m.x22*n.x21 + m.x23*n.x31), halb (m.x21*n.x12 + m.x22*n.x22 + m.x23*n.x32),
   halb (m.x21*n.x13 + m.x22*n.x23 + m.x23*n.x33),
   halb (m.x31*n.x11 + m.x32*n.x21 + m.x33*n.x31), halb (m.x31*n.x12 + m.x32*n.x22 + m.x33*n.x32),
   halb (m.x31*n.x13 + m.x32*n.x23 + m.x33*n.x33)⟩

def o : G := z 0
def eins : Mat := ⟨z 2, o, o, o, z 2, o, o, o, z 2⟩

/-- Dreifachdrehung um (1,1,1): zyklische Vertauschung der Achsen. -/
def C3 : Mat := ⟨o, o, z 2, z 2, o, o, o, z 2, o⟩
/-- Halbdrehungen um die Koordinatenachsen. -/
def Dz : Mat := ⟨z (-2), o, o, o, z (-2), o, o, o, z 2⟩
def Dx : Mat := ⟨z 2, o, o, o, z (-2), o, o, o, z (-2)⟩

/-- 2R₅, Drehung um 72° um (0, 1, φ). -/
def R5 : Mat := ⟨⟨-1,1⟩, ⟨0,-1⟩, ⟨1,0⟩, ⟨0,1⟩, ⟨1,0⟩, ⟨-1,1⟩, ⟨-1,0⟩, ⟨-1,1⟩, ⟨0,1⟩⟩

def R52 : Mat := R5.mul R5
def R53 : Mat := R52.mul R5
def R54 : Mat := R53.mul R5

/-- R₅ ist orthogonal, hat Ordnung 5 und Spur φ (2R hat Spur 2φ). -/
theorem R5_ordnung : R54.mul R5 = eins ∧ R5 ≠ eins ∧ R5.x11 + R5.x22 + R5.x33 = ⟨0, 2⟩ := by
  decide +kernel

/-- Die Achse (0, 1, φ) bleibt fest: S·(0,1,φ) = 2·(0,1,φ). -/
theorem R5_achse : R5.x12 + R5.x13 * phi = o ∧ R5.x22 + R5.x23 * phi = z 2 ∧
    R5.x32 + R5.x33 * phi = z 2 * phi := by decide +kernel

def A4 : List Mat :=
  [eins, Dz, Dx, Dz.mul Dx].flatMap fun d => [d, d.mul C3, d.mul (C3.mul C3)]

/-- Alle Drehungen: A₄·R₅ᵏ. -/
def grp : List Mat := [eins, R5, R52, R53, R54].flatMap fun r => A4.map fun a => a.mul r

/-- Jede Matrix der Liste ist nur einmal vertreten. -/
def verschieden {α : Type} [DecidableEq α] : List α → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && verschieden xs

theorem sechzig : grp.length = 60 ∧ verschieden grp = true := by decide +kernel

/-- Abgeschlossen unter Rechtsmultiplikation mit den Erzeugern; mit der Eins in der Liste
    ist sie damit die von C₃, D_x, D_z und R₅ erzeugte Gruppe. -/
theorem abgeschlossen :
    grp.all (fun g => [C3, Dx, Dz, R5].all fun s => grp.contains (g.mul s)) = true := by
  decide +kernel

/-! ## Matrixelemente in der Modenbasis -/

/-- 36·|⟨v_i|R|v_j⟩|². Der Eintrag S_mn trägt die Phase ω^(j·n − i·m), m, n = 0, 1, 2. -/
def quad (s : Mat) (i j : Nat) : G :=
  let e : List (Nat × G) :=
    [(0, s.x11), (j, s.x12), (2*j, s.x13),
     (2*i, s.x21), (2*i + j, s.x22), (2*i + 2*j, s.x23),
     (i, s.x31), (i + j, s.x32), (i + 2*j, s.x33)]
  let summe (k : Nat) : G := (e.filter fun p => p.1 % 3 == k).foldr (fun p acc => p.2 + acc) o
  let a0 := summe 0
  let a1 := summe 1
  let a2 := summe 2
  a0*a0 + a1*a1 + a2*a2 - a0*a1 - a1*a2 - a2*a0

/-- Die acht Werte aus Dok. 372, mal 36. -/
def acht : List G := [z 0, ⟨20, -12⟩, z 4, z 8, z 16, z 20, ⟨8, 12⟩, z 36]

def paare : List (Nat × Nat) := [(0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0),(2,1),(2,2)]

/-- Reichweitensatz: jedes der 540 Betragsquadrate ist einer der acht Werte … -/
theorem reichweite :
    grp.all (fun g => paare.all fun p => acht.contains (quad g p.1 p.2)) = true := by
  decide +kernel

/-- … und jeder der acht Werte kommt vor. -/
theorem alle_acht :
    acht.all (fun w => grp.any fun g => paare.any fun p => quad g p.1 p.2 == w) = true := by
  decide +kernel

/-- Umverteilungsgewichte von R₅ auf v₁ (Dok. 293): p₀ = 8/36, p₁ = (8+12φ)/36, p₂ = (20−12φ)/36. -/
theorem gewichte : quad R5 0 1 = z 8 ∧ quad R5 1 1 = ⟨8, 12⟩ ∧ quad R5 2 1 = ⟨20, -12⟩ ∧
    quad R5 0 1 + quad R5 1 1 + quad R5 2 1 = z 36 := by decide +kernel

/-- Dok. 368: φ⁴ = 2 + 3φ, φ⁸ = 13 + 21φ, p₁ = φ⁸p₂, p₀ = 2φ⁴p₂; und 9p₁ = φ⁴, 9p₂·φ⁴ = 1. -/
theorem phi_skelett :
    let p4 := (phi * phi) * (phi * phi)
    p4 = ⟨2, 3⟩ ∧ p4 * p4 = ⟨13, 21⟩ ∧
    (⟨2, 3⟩ : G) = p4 * p4 * ⟨5, -3⟩ ∧ z 2 = z 2 * p4 * ⟨5, -3⟩ ∧ (⟨5, -3⟩ : G) * p4 = z 1 := by
  decide +kernel

/-! ## Die diskrete Achsenwahl -/

/-- Die Drehungen der Ordnung 5: Spur φ (72°) oder 1 − φ (144°), also 2φ oder 2 − 2φ für S. -/
def fuenfer : List Mat := grp.filter fun g =>
  let t := g.x11 + g.x22 + g.x33
  t == ⟨0, 2⟩ || t == ⟨2, -2⟩

/-- Zwölf der 24 Fünferdrehungen geben 2/9, die anderen zwölf 4/9. Bei fester Drehung um 72°
    sind es je sechs: die Zahl 2/9 setzt die Wahl der nahen Achse voraus. -/
theorem achsenwahl :
    fuenfer.length = 24 ∧
    (fuenfer.filter fun g => quad g 0 1 == z 8).length = 12 ∧
    (fuenfer.filter fun g => quad g 0 1 == z 16).length = 12 ∧
    (fuenfer.filter fun g => quad g 0 1 == z 8 && g.x11 + g.x22 + g.x33 == ⟨0, 2⟩).length = 6 ∧
    (fuenfer.filter fun g => quad g 0 1 == z 16 && g.x11 + g.x22 + g.x33 == ⟨0, 2⟩).length = 6 := by
  decide +kernel

/-! ## Reduktion modulo 3 -/

def mod3 (x : G) : G := ⟨x.a % 3, x.b % 3⟩

/-- In GF(9) = ℤ[φ]/3: φ³ = 1 − φ (Galois wird Frobenius), φ⁴ = −1, φ⁸ = 1. -/
theorem frobenius :
    mod3 (phi * phi * phi) = mod3 (z 1 - phi) ∧
    mod3 ((phi * phi) * (phi * phi)) = mod3 (z (-1)) ∧
    mod3 ((phi * phi) * (phi * phi) * ((phi * phi) * (phi * phi))) = z 1 := by decide

/-- x² − x − 1 hat keine Nullstelle modulo 3: 3 ist träge in ℤ[φ]. -/
theorem drei_traege : [0, 1, 2].all (fun x : Int => (x * x - x - 1) % 3 != 0) = true := by decide

def Mat.mod3 (m : Mat) : List G :=
  [Ikosaeder.mod3 m.x11, Ikosaeder.mod3 m.x12, Ikosaeder.mod3 m.x13,
   Ikosaeder.mod3 m.x21, Ikosaeder.mod3 m.x22, Ikosaeder.mod3 m.x23,
   Ikosaeder.mod3 m.x31, Ikosaeder.mod3 m.x32, Ikosaeder.mod3 m.x33]

/-- Die Reduktion ist treu: die sechzig Matrizen bleiben modulo 3 verschieden. -/
theorem reduktion_treu : verschieden (grp.map Mat.mod3) = true := by decide +kernel

/-! ## Gemeinsamer Kern mit D4 -/

/-- Genau zwölf der sechzig Drehungen sind ganzzahlig (Tetraedergruppe A₄). -/
def ganz (m : Mat) : Bool :=
  [m.x11, m.x12, m.x13, m.x21, m.x22, m.x23, m.x31, m.x32, m.x33].all fun x =>
    x.b == 0 && x.a % 2 == 0

theorem kern_A4 : (grp.filter ganz).length = 12 := by decide +kernel

/-! ## Der Ikosaedergraph -/

structure P where
  x : G
  y : G
  z : G
deriving DecidableEq

/-- Die zwölf Ecken (0, ±1, ±φ) und zyklisch. -/
def ecken : List P :=
  let p := phi
  let n := -phi
  let e := z 1
  let m := z (-1)
  [⟨o,e,p⟩, ⟨o,e,n⟩, ⟨o,m,p⟩, ⟨o,m,n⟩, ⟨p,o,e⟩, ⟨n,o,e⟩, ⟨p,o,m⟩, ⟨n,o,m⟩,
   ⟨e,p,o⟩, ⟨e,n,o⟩, ⟨m,p,o⟩, ⟨m,n,o⟩]

/-- Nachbarn: Skalarprodukt φ. -/
def adj (u v : P) : Int := if u.x*v.x + u.y*v.y + u.z*v.z = phi then 1 else 0

abbrev NM := List (List Int)
def Adj : NM := ecken.map fun u => ecken.map fun v => adj u v
def ip (u v : List Int) : Int := (List.zipWith (· * ·) u v).sum
/-- Produkt symmetrischer Matrizen (Zeile mal Zeile). -/
def mm (A B : NM) : NM := A.map fun r => B.map fun s => ip r s
def lin (A : NM) (c : Int) : NM :=
  (List.range 12).map fun i => (List.range 12).map fun j =>
    (A.getD i []).getD j 0 + if i = j then c else 0
def spur (A : NM) : Int := ((List.range 12).map fun i => (A.getD i []).getD i 0).sum

/-- 5-regulär mit 30 Kanten. -/
theorem graph : Adj.all (fun r => r.sum == 5) = true ∧ (Adj.map List.sum).sum = 2 * 30 := by
  decide +kernel

/-- (A² − 5)(A − 5)(A + 1) = 0: die Eigenwerte liegen in {5, −1, √5, −√5}. -/
theorem minimalpolynom :
    mm (lin (mm Adj Adj) (-5)) (mm (lin Adj (-5)) (lin Adj 1)) =
      List.replicate 12 (List.replicate 12 0) := by decide +kernel

theorem spuren : spur Adj = 0 ∧ spur (mm Adj Adj) = 60 ∧ spur (mm Adj (mm Adj Adj)) = 120 := by
  decide +kernel

/-- Aus den Spuren folgen die Vielfachheiten 1, 3, 3, 5 (m₀ zu 5, p zu √5, q zu −√5, r zu −1).
    Da √5 irrational ist, zerfällt tr A = 0 in p = q und 5m₀ = r. -/
theorem vielfachheiten (m0 p q r : Int) (h0 : m0 + p + q + r = 12) (hpq : p = q)
    (h1 : 5 * m0 - r = 0) (h3 : 125 * m0 - r = 120) : m0 = 1 ∧ p = 3 ∧ q = 3 ∧ r = 5 := by omega

end FfgftPilot.Ikosaeder
