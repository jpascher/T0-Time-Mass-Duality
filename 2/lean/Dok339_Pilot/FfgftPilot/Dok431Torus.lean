/-
  Dok. 431 (FFGFT pur) — Der Torus außen: D4 mit Dreiheit und Takt, zwölf Symmetrien, 7500

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Satz 4, Seite von D4: Die Dreiheit x ↦ q·x und der Takt x ↦ x·h bilden D4 in sich ab und
    vertauschen; aus dem einen Vektor (0, −1, 0, 1) entsteht damit das ganze Gitter, jeder Vektor auf
    genau eine Weise. In dieser Basis sind sie dieselben Matrizen A und F wie auf dem Gitter mit der
    Basis 1, ω, λ, ωλ. Die Dreiheit lässt alle Längen, der Takt streckt sie um √3.
  * Symmetrische Formen mit dieser Eigenschaft hängen von genau zwei Zahlen ab. Eine längentreue
    Abbildung von D4, die mit dem Takt vertauscht und die Dreiheit umkehrt, gibt es nicht. In der
    ganzen Schar erhält bis auf den Maßstab genau eine Form alle zwölf Symmetrien; ihr kürzester
    Vektor hat das Längenquadrat 4 bei der Determinante 121, der von D4 das Längenquadrat 2 bei der
    Determinante 4. Sie ist also lockerer gepackt, im Verhältnis 8 zu 11.
  * Die zwölf Symmetrien sind auf T⁴ zwölf verschiedene ganzzahlige Matrizen, abgeschlossen, und
    vertauschen mit dem Takt.
  * Satz 6: Die Rundensumme ist das Malnehmen mit −5. Für jeden Nenner 5N hat 5x = 0 genau 5⁴ = 625
    Lösungen, und sind die Rundensummen der zwölf Bilder eines Punkts verschieden, so haben genau
    7500 Punkte eine davon. An einem ausgerechneten Punkt ist das der Fall.
  * Für die 5625 Plätze der Viererrunde sind es nur 625, 1250 oder 3750. Von den neun Fixpunkten der
    Dreiheit lässt auch der Takt drei stehen, den Start und ein Paar.

  Nicht Gegenstand des Beweises: dass der Torus der Grundgleichung das Gitter mit der Basis
  1, ω, λ, ωλ hat (Serre und Tate, eindeutige Zerlegung in Primzahlen) und U dort das Umkehren der
  Vorzeichen ist; dass D4 die dichteste Packung ist; dass 1/7500 das ξ des Korpus bedeutet.
-/
import FfgftPilot.Dok431Takt
import FfgftPilot.GitterD4
import FfgftPilot.Z3Chiralitaet

namespace FfgftPilot.Dok431Torus
open FfgftPilot.GitterD4
set_option grind.warning false

/-! ## Satz 4: D4 trägt Dreiheit und Takt zugleich

  Ein Vektor (a, b, c, d) ist das Quaternion a + bi + cj + dk. Weil q und h halbe Einträge haben,
  stehen hier q₂ = 2q und h₂ = 2h. -/

/-- Hamilton-Produkt. -/
def ham (u v : V) : V :=
  ⟨u.a * v.a - u.b * v.b - u.c * v.c - u.d * v.d,
   u.a * v.b + u.b * v.a + u.c * v.d - u.d * v.c,
   u.a * v.c - u.b * v.d + u.c * v.a + u.d * v.b,
   u.a * v.d + u.b * v.c - u.c * v.b + u.d * v.a⟩

def vielf (k : Int) (v : V) : V := ⟨k * v.a, k * v.b, k * v.c, k * v.d⟩

/-- 2q mit q = ½(−1 + i + j + k), die Dreiheit x ↦ q·x. -/
def q2 : V := ⟨-1, 1, 1, 1⟩
/-- 2h mit h = ½(1 + 3i + j + k), der Takt x ↦ x·h. -/
def h2 : V := ⟨1, 3, 1, 1⟩

/-- q² + q + 1 = 0 und h² − h + 3 = 0 (mit 4 malgenommen). -/
theorem Gleichungen :
    ((ham q2 q2).add (vielf 2 q2)).add ⟨4, 0, 0, 0⟩ = ⟨0, 0, 0, 0⟩ ∧
    ((ham h2 h2).add (vielf (-2) h2)).add ⟨12, 0, 0, 0⟩ = ⟨0, 0, 0, 0⟩ := by decide

theorem V_ext {u v : V} (h1 : u.a = v.a) (h2 : u.b = v.b) (h3 : u.c = v.c) (h4 : u.d = v.d) :
    u = v := by cases u; cases v; simp_all

/-- Links und rechts vertauschen: q·(x·h) = (q·x)·h für jedes x. -/
theorem vertauschen (x : V) : ham q2 (ham x h2) = ham (ham q2 x) h2 := by
  apply V_ext <;> simp only [ham, q2, h2] <;> omega

/-- Das Gitter D4: ganze Zahlen mit gerader Summe. -/
def D4 (v : V) : Prop := (v.a + v.b + v.c + v.d) % 2 = 0

/-- Beide bilden D4 in sich ab. -/
theorem bleibt_im_Gitter (x : V) (hx : D4 x) :
    (∃ y, D4 y ∧ ham q2 x = vielf 2 y) ∧ (∃ y, D4 y ∧ ham x h2 = vielf 2 y) := by
  unfold D4 at hx
  constructor
  · refine ⟨⟨(-x.a - x.b - x.c - x.d) / 2, (x.a - x.b + x.d - x.c) / 2,
      (x.a - x.d - x.c + x.b) / 2, (x.a + x.c - x.b - x.d) / 2⟩, ?_, ?_⟩
    · simp only [D4]; omega
    · apply V_ext <;> simp only [ham, q2, vielf] <;> omega
  · refine ⟨⟨(x.a - 3 * x.b - x.c - x.d) / 2, (3 * x.a + x.b + x.c - x.d) / 2,
      (x.a - x.b + x.c + 3 * x.d) / 2, (x.a + x.b - 3 * x.c + x.d) / 2⟩, ?_, ?_⟩
    · simp only [D4]; omega
    · apply V_ext <;> simp only [ham, h2, vielf] <;> omega

/-- Die Dreiheit lässt alle Längen, der Takt streckt alle Längen zum Quadrat auf das Dreifache
    (4·1 und 4·3, weil 2q und 2h statt q und h stehen). -/
theorem Laengen (x : V) :
    dot (ham q2 x) (ham q2 x) = 4 * dot x x ∧ dot (ham x h2) (ham x h2) = 12 * dot x x := by
  constructor <;> simp only [dot, ham, q2, h2] <;> grind +ring

/-- v und die drei Bilder qv, vh, qvh. -/
def v0 : V := ⟨0, -1, 0, 1⟩
def v1 : V := ⟨0, 1, -1, 0⟩
def v2 : V := ⟨1, -1, 2, 0⟩
def v3 : V := ⟨-1, 0, -1, 2⟩
theorem Bilder_von_v : ham q2 v0 = vielf 2 v1 ∧ ham v0 h2 = vielf 2 v2 ∧
    ham (ham q2 v0) h2 = vielf 4 v3 := by decide

/-- Satz 4: Aus dem einen Vektor v entsteht mit v, qv, vh und qvh das ganze Gitter D4, und jeder
    Gittervektor auf genau eine Weise. -/
theorem Satz4 (x : V) (hx : D4 x) :
    ∃ k l m n : Int, x = ((vielf k v0).add (vielf l v1)).add ((vielf m v2).add (vielf n v3)) ∧
      ∀ k' l' m' n' : Int,
        x = ((vielf k' v0).add (vielf l' v1)).add ((vielf m' v2).add (vielf n' v3)) →
        k' = k ∧ l' = l ∧ m' = m ∧ n' = n := by
  unfold D4 at hx
  refine ⟨x.a - x.b - x.c, (3 * x.a + x.b - x.c + x.d) / 2, (x.a + x.b + x.c + x.d) / 2,
    (-x.a + x.b + x.c + x.d) / 2, ?_, ?_⟩
  · apply V_ext <;> simp only [vielf, V.add, v0, v1, v2, v3] <;> omega
  · intro k l m n h
    have ha := congrArg V.a h
    have hb := congrArg V.b h
    have hc := congrArg V.c h
    have hd := congrArg V.d h
    simp only [vielf, V.add, v0, v1, v2, v3] at ha hb hc hd
    omega

/-- Der Takt auf D4 ist das Malnehmen mit λ: h erfüllt dieselbe Gleichung, und |a + bh|² ist
    das |a + bλ|² aus `Dok431Takt`. -/
theorem Norm_wie_aussen (a b : Int) :
    dot ⟨2 * a + b, 3 * b, b, b⟩ ⟨2 * a + b, 3 * b, b, b⟩ = 4 * Dok431Takt.betrag2 ⟨a, b⟩ := by
  simp only [dot, Dok431Takt.betrag2]
  grind +ring

/-! ### Die Schar der verträglichen Maße -/

/-- Ein Maß auf dem Gitter mit den Basisvektoren 1, ω, λ, ωλ ist eine symmetrische Matrix G.
    Lässt die Dreiheit alle Längen und streckt der Takt alle Längen zum Quadrat auf das Dreifache
    (AᵀGA = G, FᵀGF = 3G, ausgeschrieben), so ist G durch zwei Zahlen s und t festgelegt. Damit G
    wirklich Längen gibt, muss es außerdem positiv sein; das schränkt das Verhältnis t/s ein und ist
    hier nicht verlangt. -/
theorem Schar (g11 g12 g13 g14 g22 g23 g24 g33 g34 g44 : Int)
    -- AᵀGA = G für A: 1 ↦ ω, ω ↦ −1 − ω, λ ↦ ωλ, ωλ ↦ −λ − ωλ
    (hA : g22 = g11 ∧ -g12 - g22 = g12 ∧ g24 = g13 ∧ -g23 - g24 = g14 ∧
      g11 + 2 * g12 + g22 = g22 ∧ -g14 - g24 = g23 ∧ g13 + g14 + g23 + g24 = g24 ∧
      g44 = g33 ∧ -g34 - g44 = g34 ∧ g33 + 2 * g34 + g44 = g44)
    -- FᵀGF = 3G für F: 1 ↦ λ, ω ↦ ωλ, λ ↦ λ − 3, ωλ ↦ ωλ − 3ω
    (hF : g33 = 3 * g11 ∧ g34 = 3 * g12 ∧ -3 * g13 + g33 = 3 * g13 ∧ -3 * g23 + g34 = 3 * g14 ∧
      g44 = 3 * g22 ∧ -3 * g14 + g34 = 3 * g23 ∧ -3 * g24 + g44 = 3 * g24 ∧
      9 * g11 - 6 * g13 + g33 = 3 * g33 ∧ 9 * g12 - 3 * g14 - 3 * g23 + g34 = 3 * g34 ∧
      9 * g22 - 6 * g24 + g44 = 3 * g44) :
    ∃ s t : Int, g11 = 2 * s ∧ g12 = -s ∧ g13 = s ∧ g14 = t ∧ g22 = 2 * s ∧ g23 = -s - t ∧
      g24 = s ∧ g33 = 6 * s ∧ g34 = -3 * s ∧ g44 = 6 * s := ⟨g13, g14, by omega⟩

/-- Umgekehrt erfüllt jedes solche G alle zwanzig Bedingungen. -/
theorem Schar_umgekehrt (s t : Int) :
    let g11 := 2 * s; let g12 := -s; let g13 := s; let g14 := t; let g22 := 2 * s
    let g23 := -s - t; let g24 := s; let g33 := 6 * s; let g34 := -3 * s; let g44 := 6 * s
    (g22 = g11 ∧ -g12 - g22 = g12 ∧ g24 = g13 ∧ -g23 - g24 = g14 ∧
      g11 + 2 * g12 + g22 = g22 ∧ -g14 - g24 = g23 ∧ g13 + g14 + g23 + g24 = g24 ∧
      g44 = g33 ∧ -g34 - g44 = g34 ∧ g33 + 2 * g34 + g44 = g44) ∧
    (g33 = 3 * g11 ∧ g34 = 3 * g12 ∧ -3 * g13 + g33 = 3 * g13 ∧ -3 * g23 + g34 = 3 * g14 ∧
      g44 = 3 * g22 ∧ -3 * g14 + g34 = 3 * g23 ∧ -3 * g24 + g44 = 3 * g24 ∧
      9 * g11 - 6 * g13 + g33 = 3 * g33 ∧ 9 * g12 - 3 * g14 - 3 * g23 + g34 = 3 * g34 ∧
      9 * g22 - 6 * g24 + g44 = 3 * g44) := by
  intros
  and_intros <;> omega

/-- D4 gehört zu dieser Schar: Skalarprodukte von v, qv, vh, qvh, also g₁₃ = 1 und g₁₄ = 2. -/
theorem D4_in_der_Schar :
    [dot v0 v0, dot v0 v1, dot v0 v2, dot v0 v3, dot v1 v1, dot v1 v2, dot v1 v3,
      dot v2 v2, dot v2 v3, dot v3 v3] = [2, -1, 1, 2, 2, -3, 1, 6, -3, 6] := by decide

/-! ### Das Umkehren aller Vorzeichen ändert auf D4 Längen -/

/-- Als Matrizen (mit 2 malgenommen, wie in `GitterD4`): Dreiheit und Takt. -/
def mq : M := ⟨ham q2 ⟨1,0,0,0⟩, ham q2 ⟨0,1,0,0⟩, ham q2 ⟨0,0,1,0⟩, ham q2 ⟨0,0,0,1⟩⟩
def mh : M := ⟨ham ⟨1,0,0,0⟩ h2, ham ⟨0,1,0,0⟩ h2, ham ⟨0,0,1,0⟩ h2, ham ⟨0,0,0,1⟩ h2⟩

/-- Unter den 1152 längentreuen Abbildungen von D4 vertauschen 24 mit dem Takt, und keine davon
    kehrt die Dreiheit um (S·q·S⁻¹ = q², also S·q = q²·S). In der Grundgleichung tut das Umkehren
    aller Vorzeichen beides (`Dok431Innen.Umkehren_und_Verschieben`). Überträgt man es auf den Torus,
    so ist es auf D4 also nicht längentreu. -/
theorem keine_laengentreue_Umkehr :
    let T := auts.filter fun s => s.mul mh == mh.mul s
    T.length = 24 ∧ (T.all fun s => s.mul mq != (mq.mul mq).mul s) = true := by
  decide +kernel

/-- Die zweite Dreiheit τ (Dok. 321, 407) hat die Spur 1 und hält eine Ebene fest. Keine der 64
    längentreuen Abbildungen dieser Art vertauscht mit dem Takt. -/
theorem tau_nicht_mit_dem_Takt :
    let T := ord3.filter fun s => spur2 s == 2
    T.length = 64 ∧ (T.all fun s => s.mul mh != mh.mul s) = true := by
  decide +kernel

/-! ## Die zwölf Symmetrien auf T⁴

  Der entstandene Torus hat das Gitter mit der Basis 1, ω, λ, ωλ. Matrizen wirken auf Spalten. -/

open FfgftPilot.Z3Chiralitaet (Mat mm transp ein det4 minus)

/-- Dreiheit: Malnehmen mit ω. -/
def A : Mat := [[0, -1, 0, 0], [1, -1, 0, 0], [0, 0, 0, -1], [0, 0, 1, -1]]
/-- Takt: Malnehmen mit λ. -/
def F : Mat := [[0, 0, -3, 0], [0, 0, 0, -3], [1, 0, 1, 0], [0, 1, 0, 1]]
/-- Umkehren aller Vorzeichen in der Grundgleichung. Dass es auf dem Torus diese Matrix ist, wird
    hier nicht bewiesen; `Torus_Gleichungen`, `Enden_bleiben` und `Flaechenform` zeigen die
    Eigenschaften, an denen man sie erkennt. -/
def U : Mat := [[4, -1, 0, 6], [3, -4, 6, 0], [0, -2, 4, -3], [-2, 0, 1, -4]]

def pl (X Y : Mat) : Mat := List.zipWith (List.zipWith (· + ·)) X Y
def vf (k : Int) (X : Mat) : Mat := X.map (·.map (k * ·))

/-- A² + A + 1 = 0 mit |det(1 − A)| = 9 Fixpunkten, F² − F + 3 = 0, und beide vertauschen. Das
    Umkehren der Vorzeichen, zweimal ausgeführt, ist nichts; es vertauscht mit dem Takt und kehrt
    die Dreiheit um. -/
theorem Torus_Gleichungen :
    pl (pl (mm A A) A) (ein 1) = ein 0 ∧ det4 (minus (ein 1) A) = 9 ∧
    pl (minus (mm F F) F) (ein 3) = ein 0 ∧ mm A F = mm F A ∧
    mm U U = ein 1 ∧ mm U F = mm F U ∧ mm (mm U A) U = mm A A := by
  decide +kernel

/-- In der Basis v, qv, vh, qvh von D4 sind q· und ·h genau die Matrizen A und F (die j-te Spalte
    gibt das Bild des j-ten Basisvektors). -/
theorem A_und_F_auf_D4 :
    let b := [v0, v1, v2, v3]
    let komb := fun (X : Mat) (j : Nat) => (List.range 4).foldl (fun s i =>
      s.add (vielf ((X.getD i []).getD j 0) (b.getD i ⟨0, 0, 0, 0⟩))) ⟨0, 0, 0, 0⟩
    ((List.range 4).all fun j => ham q2 (b.getD j ⟨0, 0, 0, 0⟩) == vielf 2 (komb A j)) = true ∧
    ((List.range 4).all fun j => ham (b.getD j ⟨0, 0, 0, 0⟩) h2 == vielf 2 (komb F j)) = true := by
  decide +kernel

/-- ±Aⁱ und ±AⁱU: Verschieben um eine Ziffer ist A, der Tausch von T und m ist −1. -/
def zwoelf : List Mat :=
  [ein 1, A, mm A A].flatMap fun X => [X, vf (-1) X, mm X U, vf (-1) (mm X U)]

/-- Die zwölf Symmetrien sind auf T⁴ verschieden, bilden unter dem Hintereinanderausführen eine
    abgeschlossene Menge und vertauschen alle mit dem Takt. -/
theorem zwoelf_auf_dem_Torus :
    zwoelf.length = 12 ∧ zwoelf.Nodup ∧
    (zwoelf.all fun X => mm X F == mm F X && zwoelf.all fun Y => zwoelf.contains (mm X Y)) = true := by
  decide +kernel

/-- Das Maß, das die Längen unter allen zwölf Symmetrien gleich lässt. -/
def G0 : Mat := [[8, -4, 4, 9], [-4, 8, -13, 4], [4, -13, 24, -12], [9, 4, -12, 24]]

theorem G0_passt : mm (mm (transp A) G0) A = G0 ∧ mm (mm (transp F) G0) F = vf 3 G0 ∧
    mm (mm (transp U) G0) U = G0 ∧ det4 G0 = 121 := by decide +kernel

/-- Zu G0 gehört eine ganzzahlige schiefe Form E der Determinante 1: Mit W = 2F − 1, W² = −11, ist
    WᵀG0 = 11·E. Eine solche Form bringt der Torus jeder Fläche mit (bekannt, hier nicht bewiesen). -/
def E : Mat := [[0, -2, 4, -3], [2, 0, -1, 4], [-4, 1, 0, -6], [3, -4, 6, 0]]
theorem Flaechenform :
    let W := minus (vf 2 F) (ein 1)
    mm W W = ein (-11) ∧ mm (transp W) G0 = vf 11 E ∧ transp E = vf (-1) E ∧ det4 E = 1 := by
  decide +kernel

/-- Die Schar aus dem Satz `Schar` als Matrix. -/
def mass (s t : Int) : Mat :=
  [[2 * s, -s, s, t], [-s, 2 * s, -s - t, s], [s, -s - t, 6 * s, -3 * s], [t, s, -3 * s, 6 * s]]

/-- In der ganzen Schar lässt U die Längen genau dann gleich, wenn 9s = 4t ist. Damit ist das Maß
    bis auf den Maßstab eindeutig (s = 4, t = 9 gibt G0). D4 hat s = 1 und t = 2 und gehört nicht
    dazu. -/
theorem ein_Mass (s t : Int) :
    mm (mm (transp U) (mass s t)) U = mass s t ↔ 9 * s = 4 * t := by
  constructor
  · intro h
    have h1 := congrArg (fun X : Mat => (X.getD 0 []).getD 0 0) h
    simp [mm, mass, U, transp, Z3Chiralitaet.zeile, Z3Chiralitaet.spalte, Z3Chiralitaet.skalar,
      List.range, List.range.loop] at h1
    omega
  · intro h
    simp [mm, mass, U, transp, Z3Chiralitaet.zeile, Z3Chiralitaet.spalte, Z3Chiralitaet.skalar,
      List.range, List.range.loop]
    omega

theorem mass_Werte : mass 4 9 = G0 ∧ mm (mm (transp U) (mass 1 2)) U ≠ mass 1 2 := by
  decide +kernel

/-- Die drei Beziehungen zu Dreiheit und Takt legen U noch nicht fest: C erfüllt sie auch und lässt
    ein anderes Maß der Schar gleich (s = 2, t = −1). Dessen schiefe Form hat aber die Determinante 9
    und nicht 1, gehört also nicht zu einer Fläche. -/
def C : Mat := [[1, -1, 0, 0], [0, -1, 0, 0], [0, 0, 1, -1], [0, 0, 0, -1]]
def EC : Mat := [[0, 0, 2, -1], [0, 0, -1, 2], [-2, 1, 0, 0], [1, -2, 0, 0]]
theorem andere_Umkehr :
    mm C C = ein 1 ∧ mm C F = mm F C ∧ mm (mm C A) C = mm A A ∧
    mm (mm (transp C) (mass 2 (-1))) C = mass 2 (-1) ∧
    mm (transp (minus (vf 2 F) (ein 1))) (mass 2 (-1)) = vf 11 EC ∧ det4 EC = 9 := by
  decide +kernel

/-! ### Kleinste Längen und Packung -/

/-- Länge zum Quadrat im Maß G0. -/
def laenge0 (a b c d : Int) : Int :=
  8 * (a * a) + 8 * (b * b) + 24 * (c * c) + 24 * (d * d) - 8 * (a * b) + 8 * (a * c) + 18 * (a * d)
    - 26 * (b * c) + 8 * (b * d) - 24 * (c * d)

theorem quadrat (x : Int) : 0 ≤ x * x := by
  rw [← Int.natAbs_mul_self]; exact Int.ofNat_nonneg _

theorem klein (x k : Int) (hk : 0 ≤ k) (h : x * x < (k + 1) * (k + 1)) : -k ≤ x ∧ x ≤ k := by
  constructor
  · by_cases h1 : -k ≤ x
    · exact h1
    · have h2 : (k + 1) * (k + 1) ≤ -x * -x := Int.mul_le_mul (by omega) (by omega) (by omega) (by omega)
      rw [Int.neg_mul_neg] at h2
      omega
  · by_cases h1 : x ≤ k
    · exact h1
    · have h2 : (k + 1) * (k + 1) ≤ x * x := Int.mul_le_mul (by omega) (by omega) (by omega) (by omega)
      omega

/-- Der kürzeste Vektor hat im Maß G0 das Längenquadrat 4. -/
theorem kleinste_Laenge (a b c d : Int) (h : laenge0 a b c d < 4) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 := by
  have q := h
  have e1 : 552 * laenge0 a b c d = 69 * ((8*b-4*a-13*c+4*d) * (8*b-4*a-13*c+4*d)) +
      3 * ((23*c-20*a-44*d) * (23*c-20*a-44*d)) + 11 * ((13*a+24*d) * (13*a+24*d)) + 253 * (a * a) := by
    unfold laenge0; grind +ring
  have e2 : 24 * laenge0 a b c d = 3 * ((8*a-4*b+4*c+9*d) * (8*a-4*b+4*c+9*d)) +
      33 * ((4*c-2*b-3*d) * (4*c-2*b-3*d)) + (6*d+b) * (6*d+b) + 11 * (b * b) := by
    unfold laenge0; grind +ring
  have e3 : 24 * laenge0 a b c d = 3 * ((8*a-4*b+4*c+9*d) * (8*a-4*b+4*c+9*d)) +
      (12*b-22*c+17*d) * (12*b-22*c+17*d) + 11 * ((2*d-c) * (2*d-c)) + 33 * (c * c) := by
    unfold laenge0; grind +ring
  have e4 : 24 * laenge0 a b c d = 3 * ((8*a-4*b+4*c+9*d) * (8*a-4*b+4*c+9*d)) +
      (12*b-22*c+17*d) * (12*b-22*c+17*d) + 11 * ((2*c-d) * (2*c-d)) + 33 * (d * d) := by
    unfold laenge0; grind +ring
  have n := quadrat
  have ha := klein a 2 (by omega) (by
    have := n (8*b-4*a-13*c+4*d); have := n (23*c-20*a-44*d); have := n (13*a+24*d); omega)
  have hb := klein b 2 (by omega) (by
    have := n (8*a-4*b+4*c+9*d); have := n (4*c-2*b-3*d); have := n (6*d+b); omega)
  have hc := klein c 1 (by omega) (by
    have := n (8*a-4*b+4*c+9*d); have := n (12*b-22*c+17*d); have := n (2*d-c); omega)
  have hd := klein d 1 (by omega) (by
    have := n (8*a-4*b+4*c+9*d); have := n (12*b-22*c+17*d); have := n (2*c-d); omega)
  have tafel : ∀ i j : Fin 5, ∀ k l : Fin 3,
      laenge0 ((i.val : Int) - 2) ((j.val : Int) - 2) ((k.val : Int) - 1) ((l.val : Int) - 1) < 4 →
      i.val = 2 ∧ j.val = 2 ∧ k.val = 1 ∧ l.val = 1 := by decide +kernel
  obtain ⟨i, hi⟩ := Int.eq_ofNat_of_zero_le (show 0 ≤ a + 2 by omega)
  obtain ⟨j, hj⟩ := Int.eq_ofNat_of_zero_le (show 0 ≤ b + 2 by omega)
  obtain ⟨k, hk⟩ := Int.eq_ofNat_of_zero_le (show 0 ≤ c + 1 by omega)
  obtain ⟨l, hl⟩ := Int.eq_ofNat_of_zero_le (show 0 ≤ d + 1 by omega)
  have ea : a = (i : Int) - 2 := by omega
  have eb : b = (j : Int) - 2 := by omega
  have ec : c = (k : Int) - 1 := by omega
  have ed : d = (l : Int) - 1 := by omega
  subst ea eb ec ed
  have := tafel ⟨i, by omega⟩ ⟨j, by omega⟩ ⟨k, by omega⟩ ⟨l, by omega⟩ q
  simp only at this
  omega

/-- laenge0 ist das Maß G0, und das Längenquadrat 4 kommt vor. -/
theorem laenge0_ist_G0 (a b c d : Int) : laenge0 a b c d =
    a * (8*a + -4*b + 4*c + 9*d) + b * (-4*a + 8*b + -13*c + 4*d) +
    c * (4*a + -13*b + 24*c + -12*d) + d * (9*a + 4*b + -12*c + 24*d) := by
  unfold laenge0; grind +ring

/-- In D4 hat der kürzeste Vektor das Längenquadrat 2. -/
theorem kleinste_Laenge_D4 (x : V) (hx : D4 x) (h : dot x x < 2) : x = ⟨0, 0, 0, 0⟩ := by
  unfold D4 at hx
  have n := quadrat
  have g : ∀ t : Int, t * t % 2 = t % 2 := by
    intro t
    rcases Int.emod_two_eq t with h | h <;> rw [Int.mul_emod, h] <;> decide
  have ga := g x.a; have gb := g x.b; have gc := g x.c; have gd := g x.d
  have na := n x.a; have nb := n x.b; have nc := n x.c; have nd := n x.d
  simp only [dot] at h
  have h0 : x.a * x.a = 0 ∧ x.b * x.b = 0 ∧ x.c * x.c = 0 ∧ x.d * x.d = 0 := by omega
  apply V_ext <;> simp only
  · exact (Int.mul_eq_zero.1 h0.1).elim id id
  · exact (Int.mul_eq_zero.1 h0.2.1).elim id id
  · exact (Int.mul_eq_zero.1 h0.2.2.1).elim id id
  · exact (Int.mul_eq_zero.1 h0.2.2.2).elim id id

/-- Die Packungsdichte ist π²/32 mal (kleinstes Längenquadrat)²/√det: bei D4 2²/√4 = 2, bei G0
    4²/√121 = 16/11. D4 ist also dichter gepackt, im Verhältnis 11 zu 8. -/
theorem lockerer_gepackt : laenge0 0 2 1 0 = 4 ∧ dot v0 v0 = 2 ∧ det4 (mass 1 2) = 2 * 2 ∧
    det4 G0 = 11 * 11 ∧ 4 ^ 2 * 2 < 2 ^ 2 * 11 := by decide +kernel

/-! ## Satz 6: 625 und 7500 -/

/-- Die Rundensumme 1 + F + F² + F³ ist auf ganz T⁴ das Malnehmen mit −5. -/
theorem Rundensumme : pl (pl (ein 1) F) (pl (mm F F) (mm F (mm F F))) = ein (-5) := by
  decide +kernel

/-- Eine Gruppe mit Plus, wie der Torus T⁴. -/
structure Gruppe (T : Type) where
  pl : T → T → T
  o : T
  neg : T → T
  assoz : ∀ x y z, pl (pl x y) z = pl x (pl y z)
  komm : ∀ x y, pl x y = pl y x
  pl_o : ∀ x, pl x o = x
  pl_neg : ∀ x, pl x (neg x) = o

namespace Gruppe
variable {T : Type} (G : Gruppe T)

/-- 5x. -/
def fuenf (x : T) : T := G.pl (G.pl (G.pl (G.pl x x) x) x) x

theorem fuenf_pl (x y : T) : G.fuenf (G.pl x y) = G.pl (G.fuenf x) (G.fuenf y) := by
  have : Std.Associative G.pl := ⟨G.assoz⟩
  have : Std.Commutative G.pl := ⟨G.komm⟩
  unfold fuenf
  ac_rfl

theorem fuenf_o : G.fuenf G.o = G.o := by simp only [fuenf, G.pl_o]

/-- x + (y + (−x)) = y. -/
theorem zurueck (x y : T) : G.pl x (G.pl y (G.neg x)) = y := by
  rw [G.komm y, ← G.assoz, G.pl_neg, G.komm, G.pl_o]

theorem kuerzen {x y z : T} (h : G.pl x y = G.pl x z) : y = z := by
  have h1 := congrArg (G.pl (G.neg x)) h
  rw [← G.assoz, ← G.assoz, G.komm (G.neg x) x, G.pl_neg, G.komm G.o, G.komm G.o, G.pl_o,
    G.pl_o] at h1
  exact h1

/-- Satz 6, die Zählung: K seien die Punkte mit 5k = 0, B die Bilder eines Punkts P unter den
    Symmetrien, und ihre Fünffachen seien alle verschieden. Dann sind die Punkte b + k alle
    verschieden, es sind |B|·|K| Stück, und es sind genau die Punkte, deren Fünffaches (bis auf das
    Vorzeichen die Rundensumme) mit dem eines Bilds übereinstimmt. -/
theorem zaehlung (K : List T) (hK : K.Nodup) (hK5 : ∀ y, G.fuenf y = G.o ↔ y ∈ K) (B : List T)
    (hB : (B.map G.fuenf).Nodup) :
    (B.flatMap fun b => K.map (G.pl b)).Nodup ∧
    (B.flatMap fun b => K.map (G.pl b)).length = B.length * K.length ∧
    ∀ y, y ∈ (B.flatMap fun b => K.map (G.pl b)) ↔ ∃ b ∈ B, G.fuenf y = G.fuenf b := by
  have h5 : ∀ b k, k ∈ K → G.fuenf (G.pl b k) = G.fuenf b := by
    intro b k hk
    rw [fuenf_pl, (hK5 k).2 hk, G.pl_o]
  have hm : ∀ C : List T, ∀ y, y ∈ (C.flatMap fun b => K.map (G.pl b)) ↔
      ∃ b ∈ C, G.fuenf y = G.fuenf b := by
    intro C y
    simp only [List.mem_flatMap, List.mem_map]
    constructor
    · rintro ⟨b, hb, k, hk, rfl⟩
      exact ⟨b, hb, h5 b k hk⟩
    · rintro ⟨b, hb, h⟩
      refine ⟨b, hb, G.pl y (G.neg b), ?_, G.zurueck b y⟩
      rw [← hK5, fuenf_pl, h, ← fuenf_pl, G.pl_neg, fuenf_o]
  refine ⟨?_, ?_, hm B⟩
  · induction B with
    | nil => simp
    | cons b B ih =>
      rw [List.map_cons, List.nodup_cons] at hB
      unfold List.Nodup at ih ⊢
      rw [List.flatMap_cons, List.pairwise_append]
      refine ⟨?_, ih hB.2, ?_⟩
      · unfold List.Nodup at hK
        rw [List.pairwise_map]
        exact hK.imp fun hne h => hne (G.kuerzen h)
      · intro x hx y hy hxy
        subst hxy
        obtain ⟨k, hk, rfl⟩ := List.mem_map.1 hx
        obtain ⟨b', hb', h⟩ := (hm B _).1 hy
        rw [h5 b k hk] at h
        exact hB.1 (List.mem_map.2 ⟨b', hb', h.symm⟩)
  · clear hm hB
    induction B with
    | nil => simp
    | cons b B ih =>
      rw [List.flatMap_cons, List.length_append, ih, List.length_map, List.length_cons,
        Nat.succ_mul, Nat.add_comm]

/-- Mit zwölf Bildern und 625 Punkten sind es 7500. -/
theorem siebentausendfuenfhundert (K : List T) (hK : K.Nodup) (hK5 : ∀ y, G.fuenf y = G.o ↔ y ∈ K)
    (h625 : K.length = 5 ^ 4) (B : List T) (hB : (B.map G.fuenf).Nodup) (h12 : B.length = 12) :
    (B.flatMap fun b => K.map (G.pl b)).length = 7500 := by
  rw [(G.zaehlung K hK hK5 B hB).2.1, h625, h12]

end Gruppe

/-! ### T⁴ mit gewöhnlichen Brüchen als Koordinaten -/

/-- Ein Punkt von T⁴, dessen Koordinaten den Nenner 5N haben: (a, b, c, d)/(5N). -/
structure Pkt (N : Nat) where
  a : Nat
  b : Nat
  c : Nat
  d : Nat
  ha : a < 5 * N
  hb : b < 5 * N
  hc : c < 5 * N
  hd : d < 5 * N
deriving DecidableEq

theorem Pkt.ext' {N : Nat} {x y : Pkt N} (h1 : x.a = y.a) (h2 : x.b = y.b) (h3 : x.c = y.c)
    (h4 : x.d = y.d) : x = y := by cases x; cases y; simp_all

/-- Der Punkt mit den gegebenen Zählern, ganze Umläufe weggelassen. -/
def pkt {N : Nat} (h : 0 < 5 * N) (a b c d : Nat) : Pkt N :=
  ⟨a % (5 * N), b % (5 * N), c % (5 * N), d % (5 * N), Nat.mod_lt _ h, Nat.mod_lt _ h,
    Nat.mod_lt _ h, Nat.mod_lt _ h⟩

/-- Das gewöhnliche Plus auf T⁴, für jeden Nenner 5N. -/
def T4 (N : Nat) (h : 0 < 5 * N) : Gruppe (Pkt N) where
  pl x y := pkt h (x.a + y.a) (x.b + y.b) (x.c + y.c) (x.d + y.d)
  o := pkt h 0 0 0 0
  neg x := pkt h (5 * N - x.a) (5 * N - x.b) (5 * N - x.c) (5 * N - x.d)
  assoz x y z := by
    apply Pkt.ext' <;> simp only [pkt, Nat.mod_add_mod, Nat.add_mod_mod, Nat.add_assoc]
  komm x y := by
    apply Pkt.ext' <;> simp only [pkt, Nat.add_comm]
  pl_o x := by
    apply Pkt.ext' <;> simp only [pkt, Nat.zero_mod, Nat.add_zero]
    · exact Nat.mod_eq_of_lt x.ha
    · exact Nat.mod_eq_of_lt x.hb
    · exact Nat.mod_eq_of_lt x.hc
    · exact Nat.mod_eq_of_lt x.hd
  pl_neg x := by
    have e : ∀ a, a < 5 * N → (a + (5 * N - a)) % (5 * N) = 0 := by
      intro a h
      rw [Nat.add_sub_cancel' (Nat.le_of_lt h), Nat.mod_self]
    apply Pkt.ext' <;> simp only [pkt, Nat.add_mod_mod, Nat.zero_mod]
    · exact e _ x.ha
    · exact e _ x.hb
    · exact e _ x.hc
    · exact e _ x.hd

/-- Je Richtung hat kx = 0 genau k Lösungen, die Vielfachen von 1/k. -/
theorem je_Richtung (k N x : Nat) (hk : 0 < k) (hx : x < k * N) :
    k * x % (k * N) = 0 ↔ ∃ j, j < k ∧ x = j * N := by
  rw [Nat.mul_mod_mul_left]
  constructor
  · intro h
    have h1 : x % N = 0 := by
      rcases Nat.mul_eq_zero.1 h with h2 | h2
      · omega
      · exact h2
    obtain ⟨t, rfl⟩ := Nat.dvd_of_mod_eq_zero h1
    exact ⟨t, Nat.lt_of_mul_lt_mul_left (a := N) (by rw [Nat.mul_comm N k]; exact hx),
      Nat.mul_comm _ _⟩
  · rintro ⟨j, _, rfl⟩
    simp

/-- Die Punkte (j₁, j₂, j₃, j₄)/5 mit jᵢ = 0, …, 4, durchgezählt von 0 bis 624. -/
def fuenftel (N : Nat) (h : 0 < 5 * N) : List (Pkt N) :=
  (List.range 625).map fun i => pkt h (i % 5 * N) (i / 5 % 5 * N) (i / 25 % 5 * N) (i / 125 % 5 * N)

theorem unter (N j : Nat) (hN : 0 < N) (hj : j < 5) : j * N % (5 * N) = j * N :=
  Nat.mod_eq_of_lt (Nat.mul_lt_mul_of_pos_right hj hN)

theorem fuenftel_verschieden (N : Nat) (hN : 0 < N) : (fuenftel N (by omega)).Nodup := by
  unfold List.Nodup fuenftel
  rw [List.pairwise_map]
  refine List.Pairwise.imp_of_mem ?_ (List.nodup_range (n := 625))
  intro i j hi hj hne h
  have hi' := List.mem_range.1 hi
  have hj' := List.mem_range.1 hj
  have ka := congrArg Pkt.a h
  have kb := congrArg Pkt.b h
  have kc := congrArg Pkt.c h
  have kd := congrArg Pkt.d h
  simp only [pkt] at ka kb kc kd
  rw [unter N _ hN (Nat.mod_lt _ (by decide)), unter N _ hN (Nat.mod_lt _ (by decide))] at ka kb kc kd
  have ka := Nat.eq_of_mul_eq_mul_right hN ka
  have kb := Nat.eq_of_mul_eq_mul_right hN kb
  have kc := Nat.eq_of_mul_eq_mul_right hN kc
  have kd := Nat.eq_of_mul_eq_mul_right hN kd
  omega

theorem fuenf_Koordinaten (N : Nat) (h : 0 < 5 * N) (y : Pkt N) :
    (T4 N h).fuenf y = pkt h (5 * y.a) (5 * y.b) (5 * y.c) (5 * y.d) := by
  apply Pkt.ext' <;> simp only [Gruppe.fuenf, T4, pkt, Nat.mod_add_mod] <;> congr 1 <;> omega

/-- 5y = 0 gilt genau für diese 625 Punkte. -/
theorem genau_die_fuenftel (N : Nat) (hN : 0 < N) (y : Pkt N) :
    (T4 N (by omega)).fuenf y = (T4 N (by omega)).o ↔ y ∈ fuenftel N (by omega) := by
  rw [fuenf_Koordinaten]
  constructor
  · intro h
    have ka := congrArg Pkt.a h
    have kb := congrArg Pkt.b h
    have kc := congrArg Pkt.c h
    have kd := congrArg Pkt.d h
    simp only [pkt, T4, Nat.zero_mod] at ka kb kc kd
    obtain ⟨i, hi, ea⟩ := (je_Richtung 5 N y.a (by decide) y.ha).1 ka
    obtain ⟨j, hj, eb⟩ := (je_Richtung 5 N y.b (by decide) y.hb).1 kb
    obtain ⟨k, hk, ec⟩ := (je_Richtung 5 N y.c (by decide) y.hc).1 kc
    obtain ⟨l, hl, ed⟩ := (je_Richtung 5 N y.d (by decide) y.hd).1 kd
    refine List.mem_map.2 ⟨i + 5 * j + 25 * k + 125 * l, List.mem_range.2 (by omega), ?_⟩
    have e1 : (i + 5 * j + 25 * k + 125 * l) % 5 = i := by omega
    have e2 : (i + 5 * j + 25 * k + 125 * l) / 5 % 5 = j := by omega
    have e3 : (i + 5 * j + 25 * k + 125 * l) / 25 % 5 = k := by omega
    have e4 : (i + 5 * j + 25 * k + 125 * l) / 125 % 5 = l := by omega
    apply Pkt.ext' <;> simp only [pkt, e1, e2, e3, e4]
    · rw [unter N i hN hi, ea]
    · rw [unter N j hN hj, eb]
    · rw [unter N k hN hk, ec]
    · rw [unter N l hN hl, ed]
  · intro h
    obtain ⟨i, _, rfl⟩ := List.mem_map.1 h
    have e : ∀ t, t < 5 → 5 * (t * N % (5 * N)) % (5 * N) = 0 := by
      intro t ht
      rw [unter N t hN ht, ← Nat.mul_assoc, Nat.mul_comm 5 t, Nat.mul_assoc]
      simp
    apply Pkt.ext' <;> simp only [pkt, T4, Nat.zero_mod] <;> exact e _ (Nat.mod_lt _ (by decide))

/-- Satz 6 auf T⁴, für jeden Nenner 5N: Sind die Rundensummen der zwölf Bilder B eines Punkts
    verschieden, so haben genau 12·5⁴ = 7500 Punkte eine davon. -/
theorem Satz6 (N : Nat) (hN : 0 < N) (B : List (Pkt N)) (h12 : B.length = 12)
    (hB : (B.map (T4 N (by omega)).fuenf).Nodup) :
    ∃ L : List (Pkt N), L.Nodup ∧ L.length = 7500 ∧
      ∀ y, y ∈ L ↔ ∃ b ∈ B, (T4 N (by omega)).fuenf y = (T4 N (by omega)).fuenf b := by
  have h := (T4 N (by omega)).zaehlung (fuenftel N (by omega)) (fuenftel_verschieden N hN)
    (genau_die_fuenftel N hN) B hB
  refine ⟨_, h.1, ?_, h.2.2⟩
  rw [h.2.1, h12]
  simp [fuenftel]

/-- Bild eines Punkts unter einer der zwölf Symmetrien. -/
def bild {N : Nat} (h : 0 < 5 * N) (X : Mat) (x : Pkt N) : Pkt N :=
  let z := fun i => (Z3Chiralitaet.skalar (Z3Chiralitaet.zeile X i)
    [x.a, x.b, x.c, x.d] % ((5 * N : Nat) : Int)).toNat
  pkt h (z 0) (z 1) (z 2) (z 3)

/-- Ein Punkt mit dem Nenner 5045 = 5·1009, an dem alle zwölf Rundensummen verschieden sind. -/
def P0 : Pkt 1009 := pkt (by decide) 17 1234 3001 4444

theorem zwoelf_verschiedene_Rundensummen :
    ((zwoelf.map fun X => bild (by decide) X P0).map (T4 1009 (by decide)).fuenf).Nodup := by
  decide +kernel

/-- Zu diesem Punkt gehören wirklich 7500 Punkte: alle, deren Rundensumme durch eine der zwölf
    Symmetrien aus seiner hervorgeht. -/
theorem es_sind_7500 : ∃ L : List (Pkt 1009), L.Nodup ∧ L.length = 7500 ∧
    ∀ y, y ∈ L ↔ ∃ X ∈ zwoelf, (T4 1009 (by decide)).fuenf y =
      (T4 1009 (by decide)).fuenf (bild (by decide) X P0) := by
  obtain ⟨L, h1, h2, h3⟩ := Satz6 1009 (by decide) (zwoelf.map fun X => bild (by decide) X P0)
    (by decide +kernel) zwoelf_verschiedene_Rundensummen
  refine ⟨L, h1, h2, fun y => ?_⟩
  rw [h3]
  constructor
  · rintro ⟨b, hb, h⟩
    obtain ⟨X, hX, rfl⟩ := List.mem_map.1 hb
    exact ⟨X, hX, h⟩
  · rintro ⟨X, hX, h⟩
    exact ⟨_, List.mem_map.2 ⟨X, hX, rfl⟩, h⟩

/-! ### Die Plätze der Viererrunde und die neun Fixpunkte -/

/-- Die 81 Punkte von T⁴ mit dem Nenner 3, als Zähler. -/
def drittel : List (List Int) :=
  let z : List Int := [0, 1, 2]
  z.flatMap fun a => z.flatMap fun b => z.flatMap fun c => z.map fun d => [a, b, c, d]

def app3 (X : Mat) (v : List Int) : List Int :=
  (List.range 4).map fun i => Z3Chiralitaet.skalar (Z3Chiralitaet.zeile X i) v % 3

/-- Zahl der verschiedenen Bilder eines Punkts unter den zwölf Symmetrien. -/
def bahn (v : List Int) : Nat := (zwoelf.map fun X => app3 X v).eraseDups.length

/-- Die Plätze der Viererrunde auf T⁴ sind die Punkte mit F⁴x = x.
    (1) Es sind |det(F⁴ − 1)| = 5625 = 75².
    (2) F⁴ − 1 = −5(F − 1): Ein Punkt ist genau dann ein Platz, wenn seine Rundensumme unter einem
        Takt fest bleibt. Wegen F(F − 1) = −3 haben diese Rundensummen den Nenner 3 und die Plätze
        den Nenner 15.
    (3) Es sind neun Rundensummen, und die zwölf Symmetrien fassen sie zu Gruppen von 1, 2 und 6
        zusammen.
    (4) Zu jeder gehören je Richtung 5 der 15 Zähler, zusammen 5⁴ = 625 Plätze. Damit sind es
        Gruppen von 625, 1250 und 3750 Plätzen, zusammen 5625. -/
theorem Plaetze_der_Viererrunde :
    det4 (minus (mm F (mm F (mm F F))) (ein 1)) = 75 * 75 ∧
    minus (mm F (mm F (mm F F))) (ein 1) = vf (-5) (minus F (ein 1)) ∧
    mm F (minus F (ein 1)) = ein (-3) ∧ drittel.length = 81 ∧
    (drittel.filter fun v => app3 F v == v).length = 9 ∧
    [1, 2, 6].map (fun k => ((drittel.filter fun v => app3 F v == v).map bahn).count k) = [1, 2, 6] ∧
    ([0, 1, 2].all fun k => ((List.range 15).countP fun y => y % 3 == k) == 5) = true ∧
    [5 ^ 4 * 1, 5 ^ 4 * 2, 5 ^ 4 * 6] = [625, 1250, 3750] ∧ 625 + 1250 + 3750 = 75 * 75 := by
  decide +kernel

/-- Die Dreiheit lässt neun Punkte stehen. Drei davon lässt auch der Takt stehen, den Start und ein
    Paar x, −x; das Paar sind zwei von neun. -/
theorem zwei_von_neun :
    let fA := drittel.filter fun v => app3 A v == v
    let fAF := fA.filter fun v => app3 F v == v
    fA.length = 9 ∧ fAF.map bahn = [1, 2, 2] ∧ fAF.contains [0, 0, 0, 0] = true ∧
    (fAF.all fun v => fAF.contains (app3 (ein (-1)) v)) = true := by
  decide +kernel

/-- Das Umkehren der Vorzeichen U lässt diese drei Punkte stehen, der Tausch −1 vertauscht das Paar.
    So verhält sich der Abstand der beiden Enden T = 0 und m = 0: Das Umkehren lässt jedes Ende
    stehen, der Tausch vertauscht sie. -/
theorem Enden_bleiben :
    let fAF := drittel.filter fun v => app3 A v == v && app3 F v == v
    fAF.length = 3 ∧ (fAF.all fun v => app3 U v == v) = true ∧
    (fAF.countP fun v => app3 (ein (-1)) v == v) = 1 := by
  decide +kernel

/-! ## Die Zahlen -/

/-- Nur Rechnung: 12 = 4·3, 5 = 3 + 3 − 1, 4 = 2·(3 − 1); 12·5⁴ = 7500, und 4/30000 = 1/7500;
    100 = 7500/75. Auf einem Ring mit zwei Richtungen hat 10x = 0 nach `je_Richtung` 10² = 100
    Lösungen; das sind die Punkte, deren Rundensumme −5x der Tausch x ↦ −x nicht ändert. -/
theorem Zahlen :
    4 * 3 = 12 ∧ 3 + 3 - 1 = 5 ∧ 2 * (3 - 1) = 4 ∧ 12 * 5 ^ 4 = 7500 ∧ 4 * 7500 = 30000 ∧
    100 * 75 = 7500 ∧ 10 ^ 2 = 100 := by decide

end FfgftPilot.Dok431Torus
