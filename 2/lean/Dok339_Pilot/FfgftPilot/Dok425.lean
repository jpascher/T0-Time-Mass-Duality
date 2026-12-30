/-
  Dok. 425 — Ein Kasten genügt: der Tausch von Raum und Zeit und die Fixpunkte der Dreiheit

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Satz 1 im Ganzen, in jedem geordneten Körper, also auch in den reellen Zahlen: Ist in einem
    einzigen Kasten x(L) < 0,0231, so liegt in jedem würfelförmigen Raum mit einer Seite M ≥ 2L jeder
    andere Zustand um mindestens (ħc/L)·ln(ε*/ε) über dem Vakuum, mit ε = e^x(L) − 1 und ε* = 0,02339.
    Die Schranke hängt nicht von M ab. Der Beweis folgt den Schritten 1 bis 7 des Dokuments; statt mit
    Logarithmen rechnet er mit deren Exponentialen, alle Zwischenzahlen sind Brüche.
  * Gleichung (425tausch) für jede Funktion der vier Seiten, die Zeit- und Raumseite nicht
    unterscheidet, mit Werten in einem beliebigen Ring.
  * Schritte 5 und 6 für sich: Gilt unter der Schwelle x(2L) ≤ x(L)²/x*, so fällt x mit jeder
    Verdopplung, und nach n Verdopplungen ist x ≤ x*·(x(L)/x*)^(2ⁿ).
  * Satz 3 für jedes Gitter mit einer Dreiheit A, 1 + A + A² = 0: (1 − A)² = −3A und
    (1 − A)ᵀ(1 − A) = 3. Die Fixpunkte bilden wieder ein solches Gitter; 1 − A bildet es umkehrbar auf
    das alte ab und streckt dabei alle Längen um √3. Zwei Schritte geben genau den Faktor 3. Hat das
    Gitter vier Richtungen, so sind es neun Fixpunkte je Zelle. Für D4 mit der Dreiheit aus Dok. 407
    sind alle Voraussetzungen nachgerechnet.

  Nicht Gegenstand des Beweises: dass die Zustandssumme eines Gitterfelds die Eigenschaften hat, die
  Satz 1 von ihr verlangt (Osterwalder und Seiler; für endlich viele Zustände ist es gezeigt); dass
  ein Kasten mit x(L) < 0,0231 bei der Kopplung der kleinsten Länge vorkommt, das ist die offene
  Ungleichung des Dokuments; Satz 2 (Flächengesetz) und Satz 4 (Rechnung mit Fehlerschranken).
-/
import FfgftPilot.Dok429
import FfgftPilot.Dok431Torus
import FfgftPilot.Ordnung

namespace FfgftPilot.Dok425
open Lean.Grind FfgftPilot.Dok421Winkel FfgftPilot.Dok429
open FfgftPilot.FarbeFixpunkte (E)
set_option grind.warning false

/-! ## Satz 3: Die Fixpunkte der Dreiheit -/

section
variable {T : Type}

/-- Eine Dreiheit auf einer Gruppe T von Punkten: A vertauscht mit dem Zusammenzählen, und es ist
    1 + A + A² = 0. T ist zum Beispiel der ganze Raum ℝ⁴. -/
structure Dreiheit (R : Raum Int T) (A : T → T) : Prop where
  linear : R.Linear A
  drei : ∀ x, R.pl (R.pl (A (A x)) (A x)) x = R.o

/-- Dreimal gedreht ist nicht gedreht, und A²x = −x − Ax. -/
theorem Dreiheit.zweimal {R : Raum Int T} {A : T → T} (h : Dreiheit R A) (x : T) :
    A (A x) = R.pl (R.ml (-1) x) (R.ml (-1) (A x)) := by
  have : Std.Associative R.pl := ⟨R.assoz⟩
  have : Std.Commutative R.pl := ⟨R.komm⟩
  have h0 : ∀ y, R.pl y (R.ml (-1) y) = R.o := by
    intro y
    have h1 := R.pl_ml 1 (-1) y
    rw [R.eins_ml] at h1
    rw [← h1]
    exact R.null_ml y
  have h1 := congrArg (fun y => R.pl y (R.pl (R.ml (-1) x) (R.ml (-1) (A x)))) (h.drei x)
  simp only at h1
  have h2 : R.pl (R.pl (R.pl (A (A x)) (A x)) x) (R.pl (R.ml (-1) x) (R.ml (-1) (A x))) =
      R.pl (A (A x)) (R.pl (R.pl x (R.ml (-1) x)) (R.pl (A x) (R.ml (-1) (A x)))) := by ac_rfl
  rw [h2, h0, h0, R.pl_o, R.pl_o, R.komm, R.pl_o] at h1
  exact h1

/-- Mit einer Dreiheit kann man die Punkte mit den Zahlen a + b·ω malnehmen: (a + bω)·x = ax + b·Ax.
    ω wirkt als Drehung A. -/
def alsE (R : Raum Int T) (A : T → T) (h : Dreiheit R A) : Raum E T where
  pl := R.pl
  o := R.o
  ml z x := R.pl (R.ml z.a x) (R.ml z.b (A x))
  assoz := R.assoz
  komm := R.komm
  pl_o := R.pl_o
  ml_pl z u v := by
    have : Std.Associative R.pl := ⟨R.assoz⟩
    have : Std.Commutative R.pl := ⟨R.komm⟩
    simp only [h.linear.plus, R.ml_pl]
    ac_rfl
  pl_ml z z' v := by
    have : Std.Associative R.pl := ⟨R.assoz⟩
    have : Std.Commutative R.pl := ⟨R.komm⟩
    have e1 : (z + z').a = z.a + z'.a := rfl
    have e2 : (z + z').b = z.b + z'.b := rfl
    rw [e1, e2, R.pl_ml, R.pl_ml]
    ac_rfl
  ml_ml z z' v := by
    have : Std.Associative R.pl := ⟨R.assoz⟩
    have : Std.Commutative R.pl := ⟨R.komm⟩
    have e1 : (z * z').a = z.a * z'.a + z.b * (z'.b * -1) := by
      show z.a * z'.a - z.b * z'.b = _
      grind +ring
    have e2 : (z * z').b = z.a * z'.b + (z.b * z'.a + z.b * (z'.b * -1)) := by
      show z.a * z'.b + z.b * z'.a - z.b * z'.b = _
      grind +ring
    rw [e1, e2]
    simp only [h.linear.plus, h.linear.mal, h.zweimal, R.ml_pl, R.pl_ml, R.ml_ml]
    ac_rfl
  eins_ml v := by
    have e1 : (1 : E).a = 1 := rfl
    have e2 : (1 : E).b = 0 := rfl
    rw [e1, e2]
    have h1 : R.ml 0 (A v) = R.o := R.null_ml _
    have h2 : R.ml 1 v = v := R.eins_ml _
    rw [h1, h2, R.pl_o]
  null_ml v := by
    have e1 : (0 : E).a = 0 := rfl
    have e2 : (0 : E).b = 0 := rfl
    rw [e1, e2]
    have h1 : ∀ x, R.ml 0 x = R.o := R.null_ml
    rw [h1, h1, R.pl_o]

/-- (1 − A)x = x − Ax. -/
def ohne (R : Raum Int T) (A : T → T) (x : T) : T := R.pl x (R.ml (-1) (A x))

/-- In den Zahlen a + b·ω ist das Malnehmen mit 1 − ω. -/
theorem ohne_ist (R : Raum Int T) (A : T → T) (h : Dreiheit R A) (x : T) :
    ohne R A x = (alsE R A h).ml ⟨1, -1⟩ x := by
  show R.pl x (R.ml (-1) (A x)) = R.pl (R.ml 1 x) (R.ml (-1) (A x))
  have : R.ml 1 x = x := R.eins_ml x
  rw [this]

/-- Die Drehung ist das Malnehmen mit ω, und ganze Vielfache bleiben ganze Vielfache. -/
theorem A_ist (R : Raum Int T) (A : T → T) (h : Dreiheit R A) (k : Int) (x : T) :
    A x = (alsE R A h).ml ⟨0, 1⟩ x ∧ R.ml k x = (alsE R A h).ml ⟨k, 0⟩ x := by
  constructor
  · show A x = R.pl (R.ml 0 x) (R.ml 1 (A x))
    have h1 : R.ml 0 x = R.o := R.null_ml x
    have h2 : R.ml 1 (A x) = A x := R.eins_ml _
    rw [h1, h2, R.komm, R.pl_o]
  · show R.ml k x = R.pl (R.ml k x) (R.ml 0 (A x))
    have h1 : R.ml 0 (A x) = R.o := R.null_ml _
    rw [h1, R.pl_o]

/-- Satz 3, die beiden Gleichungen: Aus 1 + A + A² = 0 folgt (1 − A)² = −3A und
    (1 − A²)(1 − A) = (1 − A)(1 − A²) = 3. Lässt A alle Längen gleich, so ist Aᵀ = A⁻¹ = A², und die
    zweite Gleichung heißt (1 − A)ᵀ(1 − A) = 3. -/
theorem Satz3_Gleichungen (R : Raum Int T) (A : T → T) (h : Dreiheit R A) (x : T) :
    ohne R A (ohne R A x) = R.ml (-3) (A x) ∧
    ohne R (fun y => A (A y)) (ohne R A x) = R.ml 3 x ∧
    ohne R A (ohne R (fun y => A (A y)) x) = R.ml 3 x := by
  have h2 : ∀ y, ohne R (fun y => A (A y)) y = (alsE R A h).ml ⟨2, 1⟩ y := by
    intro y
    have e1 : ohne R (fun y => A (A y)) y =
        (alsE R A h).pl ((alsE R A h).ml 1 y) ((alsE R A h).ml ⟨-1, 0⟩ ((alsE R A h).ml ⟨0, 1⟩
          ((alsE R A h).ml ⟨0, 1⟩ y))) := by
      rw [← (A_ist R A h 0 y).1, ← (A_ist R A h 0 (A y)).1, ← (A_ist R A h (-1) (A (A y))).2,
        (alsE R A h).eins_ml]
      rfl
    rw [e1, ← (alsE R A h).ml_ml, ← (alsE R A h).ml_ml, ← (alsE R A h).pl_ml]
    congr 1
  refine ⟨?_, ?_, ?_⟩
  · rw [ohne_ist R A h, ohne_ist R A h, (A_ist R A h (-3) (A x)).2, (A_ist R A h 0 x).1,
      ← (alsE R A h).ml_ml, ← (alsE R A h).ml_ml]
    congr 1
  · rw [h2, ohne_ist R A h, (A_ist R A h 3 x).2, ← (alsE R A h).ml_ml]
    congr 1
  · rw [h2, ohne_ist R A h, (A_ist R A h 3 x).2, ← (alsE R A h).ml_ml]
    congr 1

/-- Ein Längenmaß: B(x, y) ist in beiden Stellen additiv, symmetrisch und ändert sich nicht, wenn man
    beide Punkte dreht. Die Werte liegen in einem beliebigen kommutativen Ring. -/
structure Laenge {K : Type} [CommRing K] (R : Raum Int T) (A : T → T) (B : T → T → K) : Prop where
  plus : ∀ x x' y, B (R.pl x x') y = B x y + B x' y
  symm : ∀ x y, B x y = B y x
  dreht : ∀ x y, B (A x) (A y) = B x y

/-- Satz 3, in Längen: 1 − A dreht und streckt alle Längen zum Quadrat auf das Dreifache, also um √3. -/
theorem Satz3_Laenge {K : Type} [CommRing K] (R : Raum Int T) (A : T → T) (h : Dreiheit R A)
    (B : T → T → K) (hB : Laenge R A B) (x y : T) :
    B (ohne R A x) (ohne R A y) = 3 * B x y := by
  have hr : ∀ x y y', B x (R.pl y y') = B x y + B x y' := by
    intro x y y'
    rw [hB.symm, hB.plus, hB.symm y, hB.symm y']
  have ho : ∀ y, B R.o y = 0 := by
    intro y
    have h1 := hB.plus R.o R.o y
    rw [R.pl_o] at h1
    generalize B R.o y = b at *
    grind +ring
  have hm : ∀ x y, B (R.ml (-1) x) y = -B x y := by
    intro x y
    have h1 := R.pl_ml 1 (-1) x
    have h2 : R.ml (1 + -1) x = R.o := R.null_ml x
    have h3 : R.ml 1 x = x := R.eins_ml x
    rw [h2, h3] at h1
    have h4 := hB.plus x (R.ml (-1) x) y
    rw [← h1, ho] at h4
    generalize B (R.ml (-1) x) y = b at *
    generalize B x y = c at *
    grind +ring
  have hmr : ∀ x y, B x (R.ml (-1) y) = -B x y := by
    intro x y
    rw [hB.symm, hm, hB.symm]
  -- B(Ax, y) + B(x, Ay) = −B(x, y)
  have hk : B (A x) y = -B x (A y) - B x y := by
    rw [← hB.dreht (A x) y, h.zweimal x, hB.plus, hm, hm, hB.dreht]
    grind +ring
  unfold ohne
  rw [hB.plus, hr, hr, hm, hm, hmr, hmr, hB.dreht, hk]
  generalize B x (A y) = b at *
  generalize B x y = c at *
  clear hk
  grind +ring

/-- Ein Gitter L in T, das die Dreiheit auf sich abbildet: Zusammenzählen, ganze Vielfache und A
    führen nicht aus ihm heraus. -/
structure Gitter (R : Raum Int T) (A : T → T) (L : T → Prop) : Prop where
  o : L R.o
  plus : ∀ x y, L x → L y → L (R.pl x y)
  mal : ∀ k x, L x → L (R.ml k x)
  dreht : ∀ x, L x → L (A x)

/-- Die Punkte, die A bis auf einen Gittervektor festhält: (1 − A)p liegt in L. -/
def fest (R : Raum Int T) (A : T → T) (L : T → Prop) : T → Prop := fun p => L (ohne R A p)

/-- Ein solches Gitter ist unter dem Malnehmen mit allen a + b·ω abgeschlossen. -/
theorem Gitter.malE {R : Raum Int T} {A : T → T} (h : Dreiheit R A) {L : T → Prop}
    (hL : Gitter R A L) (z : E) (x : T) (hx : L x) : L ((alsE R A h).ml z x) :=
  hL.plus _ _ (hL.mal _ _ hx) (hL.mal _ _ (hL.dreht _ hx))

/-- Satz 3: Die Fixpunkte bilden wieder ein solches Gitter, und es enthält das alte. -/
theorem Satz3_wieder_ein_Gitter (R : Raum Int T) (A : T → T) (h : Dreiheit R A) (L : T → Prop)
    (hL : Gitter R A L) : Gitter R A (fest R A L) ∧ ∀ x, L x → fest R A L x := by
  have key : ∀ z x, L (ohne R A x) → L (ohne R A ((alsE R A h).ml z x)) := by
    intro z x hx
    rw [ohne_ist R A h] at hx ⊢
    rw [← (alsE R A h).ml_ml, CommRing.mul_comm, (alsE R A h).ml_ml]
    exact hL.malE h z _ hx
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ?_⟩
  · show L (ohne R A R.o)
    rw [ohne_ist R A h, show R.o = (alsE R A h).o from rfl, (alsE R A h).ml_o]
    exact hL.o
  · intro x y hx hy
    show L (ohne R A (R.pl x y))
    rw [ohne_ist R A h, show R.pl x y = (alsE R A h).pl x y from rfl, (alsE R A h).ml_pl]
    rw [fest, ohne_ist R A h] at hx hy
    exact hL.plus _ _ hx hy
  · intro k x hx
    show L (ohne R A (R.ml k x))
    rw [(A_ist R A h k x).2]
    exact key _ x hx
  · intro x hx
    show L (ohne R A (A x))
    have := key ⟨0, 1⟩ x hx
    rwa [← (A_ist R A h 0 x).1] at this
  · intro x hx
    show L (ohne R A x)
    rw [ohne_ist R A h]
    exact hL.malE h _ _ hx

/-- Satz 3, zwei Schritte: Nimmt man von den Fixpunkten wieder die Fixpunkte, so sind es genau die
    Punkte p, für die 3p im Gitter liegt. Zwei Schritte geben also genau den Faktor 3. -/
theorem Satz3_zwei_Schritte (R : Raum Int T) (A : T → T) (h : Dreiheit R A) (L : T → Prop)
    (hL : Gitter R A L) (p : T) : fest R A (fest R A L) p ↔ L (R.ml 3 p) := by
  show L (ohne R A (ohne R A p)) ↔ _
  rw [(Satz3_Gleichungen R A h p).1, (A_ist R A h (-3) (A p)).2, (A_ist R A h 0 p).1,
    ← (alsE R A h).ml_ml, (A_ist R A h 3 p).2]
  constructor
  · intro h1
    have h2 := hL.malE h ⟨1, 1⟩ _ h1
    rw [← (alsE R A h).ml_ml] at h2
    exact h2
  · intro h1
    have h2 := hL.malE h ⟨0, -1⟩ _ h1
    rw [← (alsE R A h).ml_ml] at h2
    exact h2

/-- Satz 3, die Gestalt: 1 − A bildet die Fixpunkte umkehrbar auf das Gitter L ab. Zusammen mit
    `Satz3_Laenge` heißt das: Das Gitter der Fixpunkte ist L, gedreht und um √3 verkleinert.
    Voraussetzung ist nur, dass es in T zu jedem Gitterpunkt ein Drittel gibt und 3x = 0 nur für x = 0
    gilt, wie in ℝ⁴. -/
theorem Satz3_Gestalt (R : Raum Int T) (A : T → T) (h : Dreiheit R A) (L : T → Prop)
    (frei : ∀ x, R.ml 3 x = R.o → x = R.o) (drittel : ∀ v, L v → ∃ u, R.ml 3 u = v) :
    ∀ v, L v → ∃ p, fest R A L p ∧ ohne R A p = v ∧ ∀ p', ohne R A p' = v → p' = p := by
  intro v hv
  obtain ⟨u, hu⟩ := drittel v hv
  have h1 := (Satz3_Gleichungen R A h u).2.2
  rw [hu] at h1
  refine ⟨_, by rw [fest, h1]; exact hv, h1, fun p' hp' => ?_⟩
  generalize ohne R (fun y => A (A y)) u = p at *
  -- 3p' = 3p, also p' = p
  have h2 := (Satz3_Gleichungen R A h p').2.1
  have h3 := (Satz3_Gleichungen R A h p).2.1
  rw [hp'] at h2
  rw [h1] at h3
  have h4 : R.ml 3 (R.pl p' (R.ml (-1) p)) = R.o := by
    rw [R.ml_pl, ← h2, ← R.ml_ml, CommRing.mul_comm, R.ml_ml, ← h3, h2]
    have h5 := R.pl_ml 1 (-1) (R.ml 3 p')
    rw [R.eins_ml] at h5
    exact h5.symm.trans (R.null_ml _)
  have h5 := frei _ h4
  have h6 := congrArg (fun y => R.pl y p) h5
  simp only at h6
  have h7 : R.pl (R.ml (-1) p) p = R.o := by
    have h8 := R.pl_ml (-1) 1 p
    rw [R.eins_ml] at h8
    exact h8.symm.trans (R.null_ml _)
  rw [R.assoz, h7, R.pl_o, R.komm, R.pl_o] at h6
  exact h6

/-- Satz 3, die Zahl der Plätze: Hat das Gitter vier Richtungen, nämlich v, Av, u und Au (jeder
    Gitterpunkt ist auf genau eine Weise z₁·v + z₂·u mit Zahlen z = a + b·ω), so gibt es genau neun
    Fixpunkte je Zelle: Mit p und q, (1 − A)p = v und (1 − A)q = u, ist jeder Fixpunkt bis auf einen
    Gittervektor genau einer der neun Punkte j·p + k·q mit j, k = 0, 1, 2. -/
theorem Satz3_neun (R : Raum Int T) (A : T → T) (h : Dreiheit R A) (L : T → Prop)
    (hL : Gitter R A L) (frei : ∀ x, R.ml 3 x = R.o → x = R.o) (v u p q : T)
    (hv : L v) (hu : L u) (hp : ohne R A p = v) (hq : ohne R A q = u)
    (alle : ∀ x, L x → ∃ z₁ z₂, x = R.pl ((alsE R A h).ml z₁ v) ((alsE R A h).ml z₂ u))
    (eine : ∀ z₁ z₂, R.pl ((alsE R A h).ml z₁ v) ((alsE R A h).ml z₂ u) = R.o → z₁ = 0 ∧ z₂ = 0) :
    (∀ x, fest R A L x → ∃ j k : Int, (0 ≤ j ∧ j < 3) ∧ (0 ≤ k ∧ k < 3) ∧
      L (R.pl x (R.ml (-1) (R.pl (R.ml j p) (R.ml k q))))) ∧
    (∀ j k : Int, L (R.pl (R.ml j p) (R.ml k q)) → j % 3 = 0 ∧ k % 3 = 0) := by
  -- Rechnen mit Zahlen a + b·ω
  let M := alsE R A h
  have Np : M.ml ⟨1, -1⟩ p = v := by rw [← hp, ohne_ist R A h]
  have Nq : M.ml ⟨1, -1⟩ q = u := by rw [← hq, ohne_ist R A h]
  have kuerzen : ∀ x y, M.ml ⟨1, -1⟩ x = M.ml ⟨1, -1⟩ y → R.pl x (R.ml (-1) y) = R.o := by
    intro x y hxy
    apply frei
    have h1 : M.ml 3 x = M.ml 3 y := by
      have e : (3 : E) = (⟨2, 1⟩ : E) * ⟨1, -1⟩ := by decide
      rw [e, M.ml_ml, M.ml_ml, hxy]
    have h2 : ∀ y, R.ml 3 y = M.ml 3 y := fun y => (A_ist R A h 3 y).2
    rw [R.ml_pl, ← R.ml_ml, CommRing.mul_comm, R.ml_ml, h2, h2, h1]
    have h5 := R.pl_ml 1 (-1) (M.ml 3 y)
    rw [R.eins_ml] at h5
    exact h5.symm.trans (R.null_ml _)
  have : Std.Associative R.pl := ⟨R.assoz⟩
  have : Std.Commutative R.pl := ⟨R.komm⟩
  constructor
  · intro x hx
    rw [fest, ohne_ist R A h] at hx
    obtain ⟨z₁, z₂, hz⟩ := alle _ hx
    -- x = z₁p + z₂q
    have hx' : R.pl x (R.ml (-1) (R.pl (M.ml z₁ p) (M.ml z₂ q))) = R.o := by
      apply kuerzen
      show M.ml ⟨1, -1⟩ x = M.ml ⟨1, -1⟩ (M.pl (M.ml z₁ p) (M.ml z₂ q))
      rw [M.ml_pl, ← M.ml_ml, ← M.ml_ml, CommRing.mul_comm, M.ml_ml, CommRing.mul_comm _ z₂,
        M.ml_ml, Np, Nq]
      exact hz
    refine ⟨(z₁.a + z₁.b) % 3, (z₂.a + z₂.b) % 3, ⟨Int.emod_nonneg _ (by decide),
      Int.emod_lt_of_pos _ (by decide)⟩, ⟨Int.emod_nonneg _ (by decide),
      Int.emod_lt_of_pos _ (by decide)⟩, ?_⟩
    -- z = r + (1 − ω)·c mit r = (a + b) mod 3
    have teil : ∀ (z : E) (y : T), L (M.ml ⟨1, -1⟩ y) →
        L (R.pl (M.ml z y) (R.ml (-1) (R.ml ((z.a + z.b) % 3) y))) := by
      intro z y hy
      let t := (z.a + z.b) / 3
      have e : z = (⟨(z.a + z.b) % 3, 0⟩ : E) + (⟨2 * t, t⟩ - ⟨z.b, 0⟩) * ⟨1, -1⟩ := by
        have h3 := Int.emod_add_ediv (z.a + z.b) 3
        apply E_ext
        · show z.a = (z.a + z.b) % 3 + ((2 * t - z.b) * 1 - (t - 0) * -1)
          show z.a = (z.a + z.b) % 3 + ((2 * ((z.a + z.b) / 3) - z.b) * 1 - ((z.a + z.b) / 3 - 0) * -1)
          omega
        · show z.b = 0 + ((2 * t - z.b) * -1 + (t - 0) * 1 - (t - 0) * -1)
          show z.b = 0 + ((2 * ((z.a + z.b) / 3) - z.b) * -1 + ((z.a + z.b) / 3 - 0) * 1 -
            ((z.a + z.b) / 3 - 0) * -1)
          omega
      have e2 : R.pl (M.ml z y) (R.ml (-1) (R.ml ((z.a + z.b) % 3) y)) =
          M.ml (⟨2 * t, t⟩ - ⟨z.b, 0⟩) (M.ml ⟨1, -1⟩ y) := by
        have e3 : M.ml z y = R.pl (R.ml ((z.a + z.b) % 3) y)
            (M.ml (⟨2 * t, t⟩ - ⟨z.b, 0⟩) (M.ml ⟨1, -1⟩ y)) := by
          rw [(A_ist R A h ((z.a + z.b) % 3) y).2, ← M.ml_ml]
          exact (congrArg (fun z => M.ml z y) e).trans (M.pl_ml _ _ _)
        rw [e3]
        generalize M.ml (⟨2 * t, t⟩ - ⟨z.b, 0⟩) (M.ml ⟨1, -1⟩ y) = c
        generalize R.ml ((z.a + z.b) % 3) y = d
        have h5 := R.pl_ml 1 (-1) d
        rw [R.eins_ml] at h5
        have h6 : R.pl d (R.ml (-1) d) = R.o := h5.symm.trans (R.null_ml _)
        have h7 : R.pl (R.pl d c) (R.ml (-1) d) = R.pl c (R.pl d (R.ml (-1) d)) := by ac_rfl
        rw [h7, h6, R.pl_o]
      rw [e2]
      exact hL.malE h _ _ hy
    have t1 := teil z₁ p (by rw [Np]; exact hv)
    have t2 := teil z₂ q (by rw [Nq]; exact hu)
    have t3 := hL.plus _ _ (hL.plus _ _ (hx' ▸ hL.o : L (R.pl x _)) t1) t2
    have e4 : R.pl (R.pl (R.pl x (R.ml (-1) (R.pl (M.ml z₁ p) (M.ml z₂ q))))
        (R.pl (M.ml z₁ p) (R.ml (-1) (R.ml ((z₁.a + z₁.b) % 3) p))))
        (R.pl (M.ml z₂ q) (R.ml (-1) (R.ml ((z₂.a + z₂.b) % 3) q))) =
        R.pl x (R.ml (-1) (R.pl (R.ml ((z₁.a + z₁.b) % 3) p) (R.ml ((z₂.a + z₂.b) % 3) q))) := by
      generalize M.ml z₁ p = a
      generalize M.ml z₂ q = b
      have weg : ∀ d, R.pl d (R.ml (-1) d) = R.o := by
        intro d
        have h5 := R.pl_ml 1 (-1) d
        rw [R.eins_ml] at h5
        exact h5.symm.trans (R.null_ml _)
      rw [R.ml_pl, R.ml_pl]
      generalize R.ml (-1) (R.ml ((z₁.a + z₁.b) % 3) p) = c
      generalize R.ml (-1) (R.ml ((z₂.a + z₂.b) % 3) q) = d
      have : R.pl (R.pl (R.pl x (R.pl (R.ml (-1) a) (R.ml (-1) b))) (R.pl a c)) (R.pl b d) =
          R.pl (R.pl x (R.pl c d)) (R.pl (R.pl a (R.ml (-1) a)) (R.pl b (R.ml (-1) b))) := by ac_rfl
      rw [this, weg, weg, R.pl_o, R.pl_o]
    rw [e4] at t3
    exact t3
  · intro j k hjk
    obtain ⟨z₁, z₂, hz⟩ := alle _ hjk
    -- (1 − ω)(z₁v + z₂u) = jv + ku
    have h1 := congrArg (M.ml ⟨1, -1⟩) hz
    have h2 : R.pl (M.ml (⟨1, -1⟩ * z₁ - ⟨j, 0⟩) v) (M.ml (⟨1, -1⟩ * z₂ - ⟨k, 0⟩) u) = R.o := by
      have l : M.ml ⟨1, -1⟩ (R.pl (R.ml j p) (R.ml k q)) = R.pl (M.ml ⟨j, 0⟩ v) (M.ml ⟨k, 0⟩ u) := by
        rw [(A_ist R A h j p).2, (A_ist R A h k q).2]
        show M.ml ⟨1, -1⟩ (M.pl (M.ml _ p) (M.ml _ q)) = _
        rw [M.ml_pl, ← M.ml_ml, ← M.ml_ml, CommRing.mul_comm, M.ml_ml, CommRing.mul_comm _ (⟨k, 0⟩ : E),
          M.ml_ml, Np, Nq]
        rfl
      have r : M.ml ⟨1, -1⟩ (R.pl (M.ml z₁ v) (M.ml z₂ u)) =
          R.pl (M.ml (⟨1, -1⟩ * z₁) v) (M.ml (⟨1, -1⟩ * z₂) u) := by
        show M.ml ⟨1, -1⟩ (M.pl (M.ml _ v) (M.ml _ u)) = _
        rw [M.ml_pl, ← M.ml_ml, ← M.ml_ml]
        rfl
      rw [l] at h1
      rw [show R.pl ((alsE R A h).ml z₁ v) ((alsE R A h).ml z₂ u) = R.pl (M.ml z₁ v) (M.ml z₂ u)
        from rfl, r] at h1
      have minus : ∀ (a b : E) (y : T), M.ml (a - b) y = R.pl (M.ml a y) (M.ml (-1) (M.ml b y)) := by
        intro a b y
        rw [← M.ml_ml, show a - b = a + -1 * b by grind +ring]
        exact M.pl_ml _ _ _
      rw [minus, minus]
      have weg : ∀ d, R.pl d (M.ml (-1) d) = R.o := by
        intro d
        have h5 := M.pl_ml 1 (-1) d
        rw [M.eins_ml] at h5
        have h6 : M.ml (1 + -1) d = R.o := by
          rw [show (1 : E) + -1 = 0 by decide]; exact M.null_ml _
        exact h5.symm.trans h6
      have : R.pl (R.pl (M.ml (⟨1, -1⟩ * z₁) v) (M.ml (-1) (M.ml ⟨j, 0⟩ v)))
          (R.pl (M.ml (⟨1, -1⟩ * z₂) u) (M.ml (-1) (M.ml ⟨k, 0⟩ u))) =
          R.pl (R.pl (M.ml (⟨1, -1⟩ * z₁) v) (M.ml (⟨1, -1⟩ * z₂) u))
            (M.ml (-1) (R.pl (M.ml ⟨j, 0⟩ v) (M.ml ⟨k, 0⟩ u))) := by
        rw [show M.ml (-1) (R.pl (M.ml ⟨j, 0⟩ v) (M.ml ⟨k, 0⟩ u)) =
          R.pl (M.ml (-1) (M.ml ⟨j, 0⟩ v)) (M.ml (-1) (M.ml ⟨k, 0⟩ u)) from M.ml_pl _ _ _]
        ac_rfl
      rw [this, ← h1, weg]
    obtain ⟨h3, h4⟩ := eine _ _ h2
    have a1 := congrArg E.a h3
    have b1 := congrArg E.b h3
    have a2 := congrArg E.a h4
    have b2 := congrArg E.b h4
    have a1' : (1 * z₁.a - -1 * z₁.b) - j = 0 := a1
    have b1' : (1 * z₁.b + -1 * z₁.a - -1 * z₁.b) - 0 = 0 := b1
    have a2' : (1 * z₂.a - -1 * z₂.b) - k = 0 := a2
    have b2' : (1 * z₂.b + -1 * z₂.a - -1 * z₂.b) - 0 = 0 := b2
    omega

end

/-! ### D4 mit der Dreiheit aus Dok. 407

  Damit alles ganzzahlig bleibt, steht der Vektor w aus D4 für den Punkt w/3. Das genügt, denn jeder
  Fixpunkt p erfüllt 3p ∈ D4. In dieser Schreibweise besteht das Gitter D4 selbst aus den
  Dreifachen 3y. A ist die Drehung hA aus `ZweiHaelften.lean` (dort als 2A gespeichert). -/

open FfgftPilot.GitterD4 (V dot half)
open FfgftPilot.ZweiHaelften (hA)
open FfgftPilot.Dok431Torus (D4 V_ext vielf)

/-- Die Punkte w/3 mit w aus D4. -/
abbrev Punkt := {w : V // D4 w}

/-- Zwei Punkte sind gleich, wenn alle vier Koordinaten übereinstimmen. -/
theorem Punkt_ext {x y : Punkt} (h1 : x.1.a = y.1.a) (h2 : x.1.b = y.1.b) (h3 : x.1.c = y.1.c)
    (h4 : x.1.d = y.1.d) : x = y := Subtype.ext (V_ext h1 h2 h3 h4)

/-- Zusammenzählen und ganze Vielfache in D4. -/
def D4Raum : Raum Int Punkt where
  pl x y := ⟨x.1.add y.1, by have hx := x.2; have hy := y.2; simp only [D4, V.add] at *; omega⟩
  o := ⟨⟨0, 0, 0, 0⟩, by unfold D4; decide⟩
  ml k x := ⟨vielf k x.1, by
    have hx := x.2
    simp only [D4, vielf] at *
    have e : k * x.1.a + k * x.1.b + k * x.1.c + k * x.1.d =
        k * (x.1.a + x.1.b + x.1.c + x.1.d) := by simp only [Int.mul_add]
    rw [e, Int.mul_emod, hx]
    simp⟩
  assoz x y z := by apply Punkt_ext <;> simp only [V.add] <;> omega
  komm x y := by apply Punkt_ext <;> simp only [V.add] <;> omega
  pl_o x := by apply Punkt_ext <;> simp only [V.add] <;> omega
  ml_pl k x y := by apply Punkt_ext <;> simp only [V.add, vielf, Int.mul_add]
  pl_ml k l x := by apply Punkt_ext <;> simp only [V.add, vielf] <;> exact Int.add_mul _ _ _
  ml_ml k l x := by apply Punkt_ext <;> simp only [vielf] <;> exact Int.mul_assoc _ _ _
  eins_ml x := by apply Punkt_ext <;> simp only [vielf] <;> exact Int.one_mul _
  null_ml x := by apply Punkt_ext <;> simp only [vielf] <;> exact Int.zero_mul _

/-- Die Dreiheit A = ½·hA; sie bildet D4 in sich ab. -/
def drehA (x : Punkt) : Punkt := ⟨half (hA.app x.1), by
  have hx := x.2
  simp only [D4, half, FfgftPilot.GitterD4.M.app, hA] at *
  omega⟩

/-- A ist auf D4 eine Dreiheit: additiv und mit 1 + A + A² = 0. -/
theorem D4_Dreiheit : Dreiheit D4Raum drehA := by
  refine ⟨⟨fun x y => ?_, fun k x => ?_⟩, fun x => ?_⟩
  · have hx := x.2
    have hy := y.2
    simp only [D4] at hx hy
    apply Punkt_ext <;>
      simp only [D4Raum, drehA, half, FfgftPilot.GitterD4.M.app, hA, V.add] <;> omega
  · have hx := x.2
    simp only [D4] at hx
    have key : ∀ y : Int, y % 2 = 0 → k * y / 2 = k * (y / 2) := by
      intro y hy
      exact Int.mul_ediv_assoc k (Int.dvd_of_emod_eq_zero hy)
    apply Punkt_ext <;> simp only [D4Raum, drehA, half, FfgftPilot.GitterD4.M.app, hA, vielf] <;>
      rw [← key _ (by omega)] <;> congr 1 <;> grind +ring
  · have hx := x.2
    simp only [D4] at hx
    apply Punkt_ext <;>
      simp only [D4Raum, drehA, half, FfgftPilot.GitterD4.M.app, hA, V.add] <;> omega

/-- A lässt das Skalarprodukt gleich. -/
theorem D4_Laenge : Laenge D4Raum drehA (fun x y => dot x.1 y.1) := by
  refine ⟨fun x x' y => ?_, fun x y => ?_, fun x y => ?_⟩
  · simp only [D4Raum, dot, V.add]; grind +ring
  · simp only [dot]; grind +ring
  · have hx := x.2
    have hy := y.2
    have key : ∀ z : Int, z % 2 = 0 → 2 * (z / 2) = z := by omega
    simp only [D4] at hx hy
    have h4 : 4 * dot (drehA x).1 (drehA y).1 = dot (hA.app x.1) (hA.app y.1) := by
      have e : ∀ (z : V), (z.a + z.b + z.c + z.d) % 2 = 0 → vielf 2 (half (hA.app z)) = hA.app z := by
        intro z hz
        apply V_ext <;> simp only [vielf, half, FfgftPilot.GitterD4.M.app, hA] <;> omega
      rw [← e x.1 hx, ← e y.1 hy]
      show 4 * dot (half (hA.app x.1)) (half (hA.app y.1)) = _
      generalize half (hA.app x.1) = r
      generalize half (hA.app y.1) = s
      simp only [dot, vielf]
      grind +ring
    have h5 : dot (hA.app x.1) (hA.app y.1) = 4 * dot x.1 y.1 := by
      simp only [dot, FfgftPilot.GitterD4.M.app, hA]; grind +ring
    show dot (drehA x).1 (drehA y).1 = dot x.1 y.1
    omega

/-- Das Gitter D4 in dieser Schreibweise: die Punkte 3y/3. -/
def D4Gitter (x : Punkt) : Prop := ∃ y, x = D4Raum.ml 3 y

/-- D4 ist ein Gitter, das die Dreiheit auf sich abbildet. -/
theorem D4_Gitter : Gitter D4Raum drehA D4Gitter := by
  refine ⟨⟨D4Raum.o, (D4Raum.ml_o 3).symm⟩, ?_, ?_, ?_⟩
  · rintro x y ⟨x', rfl⟩ ⟨y', rfl⟩
    exact ⟨D4Raum.pl x' y', (D4Raum.ml_pl _ _ _).symm⟩
  · rintro k x ⟨x', rfl⟩
    refine ⟨D4Raum.ml k x', ?_⟩
    rw [← D4Raum.ml_ml, ← D4Raum.ml_ml, CommRing.mul_comm]
  · rintro x ⟨x', rfl⟩
    exact ⟨drehA x', D4_Dreiheit.linear.mal 3 x'⟩

/-- Die Grundvektoren v und u; mit Av und Au zusammen spannen sie D4 auf. -/
def gv : Punkt := ⟨⟨1, 1, 0, 0⟩, by unfold D4; decide⟩
def gu : Punkt := ⟨⟨1, 0, 1, 0⟩, by unfold D4; decide⟩

/-- Jeder Vektor aus D4 ist auf genau eine Weise k·v + l·Av + m·u + n·Au. -/
theorem D4_Basis (x : Punkt) : ∃ k l m n : Int,
    x = D4Raum.pl (D4Raum.pl (D4Raum.ml k gv) (D4Raum.ml l (drehA gv)))
      (D4Raum.pl (D4Raum.ml m gu) (D4Raum.ml n (drehA gu))) ∧
    ∀ k' l' m' n' : Int,
      x = D4Raum.pl (D4Raum.pl (D4Raum.ml k' gv) (D4Raum.ml l' (drehA gv)))
        (D4Raum.pl (D4Raum.ml m' gu) (D4Raum.ml n' (drehA gu))) →
      k' = k ∧ l' = l ∧ m' = m ∧ n' = n := by
  have hx := x.2
  simp only [D4] at hx
  have e1 : (drehA gv).1 = ⟨0, -1, 0, 1⟩ := by decide
  have e2 : (drehA gu).1 = ⟨-1, 0, 0, 1⟩ := by decide
  refine ⟨(x.1.a + x.1.b + x.1.c + x.1.d) / 2 - x.1.c,
    (x.1.a + x.1.b + x.1.c + x.1.d) / 2 - x.1.c - x.1.b, x.1.c,
    x.1.d - ((x.1.a + x.1.b + x.1.c + x.1.d) / 2 - x.1.c - x.1.b), ?_, ?_⟩
  · apply Punkt_ext <;> simp only [D4Raum, V.add, vielf, e1, e2] <;> simp only [gv, gu] <;> omega
  · intro k l m n h
    have h := congrArg Subtype.val h
    have ha := congrArg V.a h
    have hb := congrArg V.b h
    have hc := congrArg V.c h
    have hd := congrArg V.d h
    simp only [D4Raum, V.add, vielf, e1, e2] at ha hb hc hd
    simp only [gv, gu] at ha hb hc hd
    omega

/-- Satz 3 für D4: Es gibt zwei Fixpunkte p und q, sodass jeder Fixpunkt der Dreiheit bis auf einen
    Vektor aus D4 genau einer der neun Punkte j·p + k·q mit j, k = 0, 1, 2 ist. Längen zum Quadrat
    sind im Gitter der Fixpunkte ein Drittel so groß, |(1 − A)x|² = 3|x|². -/
theorem Satz3_D4 :
    (∃ p q, (∀ x, fest D4Raum drehA D4Gitter x → ∃ j k : Int, (0 ≤ j ∧ j < 3) ∧ (0 ≤ k ∧ k < 3) ∧
        D4Gitter (D4Raum.pl x (D4Raum.ml (-1) (D4Raum.pl (D4Raum.ml j p) (D4Raum.ml k q))))) ∧
      ∀ j k : Int, D4Gitter (D4Raum.pl (D4Raum.ml j p) (D4Raum.ml k q)) → j % 3 = 0 ∧ k % 3 = 0) ∧
    ∀ x, dot (ohne D4Raum drehA x).1 (ohne D4Raum drehA x).1 = 3 * dot x.1 x.1 := by
  have frei : ∀ x, D4Raum.ml 3 x = D4Raum.o → x = D4Raum.o := by
    intro x hx
    have h := congrArg Subtype.val hx
    have ha := congrArg V.a h
    have hb := congrArg V.b h
    have hc := congrArg V.c h
    have hd := congrArg V.d h
    simp only [D4Raum, vielf] at ha hb hc hd
    apply Punkt_ext <;> simp only [D4Raum] <;> omega
  refine ⟨⟨ohne D4Raum (fun y => drehA (drehA y)) gv, ohne D4Raum (fun y => drehA (drehA y)) gu,
    Satz3_neun D4Raum drehA D4_Dreiheit D4Gitter D4_Gitter frei (D4Raum.ml 3 gv) (D4Raum.ml 3 gu)
      _ _ ⟨gv, rfl⟩ ⟨gu, rfl⟩ (Satz3_Gleichungen D4Raum drehA D4_Dreiheit gv).2.2
      (Satz3_Gleichungen D4Raum drehA D4_Dreiheit gu).2.2 ?_ ?_⟩,
    fun x => Satz3_Laenge D4Raum drehA D4_Dreiheit _ D4_Laenge x x⟩
  · rintro x ⟨y, rfl⟩
    obtain ⟨k, l, m, n, h, _⟩ := D4_Basis y
    refine ⟨⟨k, l⟩, ⟨m, n⟩, ?_⟩
    show _ = D4Raum.pl (D4Raum.pl (D4Raum.ml k (D4Raum.ml 3 gv))
      (D4Raum.ml l (drehA (D4Raum.ml 3 gv)))) (D4Raum.pl (D4Raum.ml m (D4Raum.ml 3 gu))
      (D4Raum.ml n (drehA (D4Raum.ml 3 gu))))
    rw [D4_Dreiheit.linear.mal, D4_Dreiheit.linear.mal]
    have t : ∀ (k : Int) z, D4Raum.ml k (D4Raum.ml 3 z) = D4Raum.ml 3 (D4Raum.ml k z) := by
      intro k z
      rw [← D4Raum.ml_ml, ← D4Raum.ml_ml, CommRing.mul_comm]
    rw [t, t, t, t, ← D4Raum.ml_pl, ← D4Raum.ml_pl, ← D4Raum.ml_pl, ← h]
  · intro z₁ z₂ h
    have t : ∀ (k : Int) z, D4Raum.ml k (D4Raum.ml 3 z) = D4Raum.ml 3 (D4Raum.ml k z) := by
      intro k z
      rw [← D4Raum.ml_ml, ← D4Raum.ml_ml, CommRing.mul_comm]
    have h' : D4Raum.pl (D4Raum.pl (D4Raum.ml z₁.a (D4Raum.ml 3 gv))
      (D4Raum.ml z₁.b (drehA (D4Raum.ml 3 gv)))) (D4Raum.pl (D4Raum.ml z₂.a (D4Raum.ml 3 gu))
      (D4Raum.ml z₂.b (drehA (D4Raum.ml 3 gu)))) = D4Raum.o := h
    rw [D4_Dreiheit.linear.mal, D4_Dreiheit.linear.mal, t, t, t, t, ← D4Raum.ml_pl, ← D4Raum.ml_pl,
      ← D4Raum.ml_pl] at h'
    have h1 := frei _ h'
    obtain ⟨k, l, m, n, _, hu⟩ := D4_Basis D4Raum.o
    have g1 := hu _ _ _ _ h1.symm
    have g2 := hu 0 0 0 0 (by decide)
    constructor
    · apply E_ext
      · exact g1.1.trans g2.1.symm
      · exact g1.2.1.trans g2.2.1.symm
    · apply E_ext
      · exact g1.2.2.1.trans g2.2.2.1.symm
      · exact g1.2.2.2.trans g2.2.2.2.symm

/-! ## Satz 1: der Tausch von Raum und Zeit -/

section
variable {K : Type} [CommRing K]

/-- D(t|s₁, s₂, s₃) = 2·F(t; s) − F(2t; s) für eine Funktion F der vier Seiten; im Dokument ist
    F = ln Z. Die Seiten dürfen beliebige Größen sein, `doppelt` verdoppelt eine. -/
def D {Seite : Type} (doppelt : Seite → Seite) (F : Seite → Seite → Seite → Seite → K)
    (t s₁ s₂ s₃ : Seite) : K := 2 * F t s₁ s₂ s₃ - F (doppelt t) s₁ s₂ s₃

/-- Gleichung (425tausch): Unterscheidet F die vier Seiten nicht, so ist
    D(t|2s₁, r) = 2D(t|s₁, r) + D(s₁|2t, r) − 2D(s₁|t, r). Gebraucht wird nur, dass man die Zeitseite
    mit der ersten Raumseite vertauschen darf. Die Werte liegen in einem beliebigen Ring. -/
theorem Tausch {Seite : Type} (doppelt : Seite → Seite) (F : Seite → Seite → Seite → Seite → K)
    (sym : ∀ a b c d, F a b c d = F b a c d) (t s₁ s₂ s₃ : Seite) :
    D doppelt F t (doppelt s₁) s₂ s₃ =
      2 * D doppelt F t s₁ s₂ s₃ + D doppelt F s₁ (doppelt t) s₂ s₃ - 2 * D doppelt F s₁ t s₂ s₃ := by
  simp only [D]
  rw [sym s₁ (doppelt t), sym (doppelt s₁) (doppelt t), sym s₁ t, sym (doppelt s₁) t]
  grind +ring

end

/-! ## Satz 1: Unter der Schwelle fällt x mit jeder Verdopplung -/

section
open FfgftPilot.Ordnung
variable {K : Type} [CommRing K] [Geordnet K]

/-- Satz 1, Schritte 5 und 6, in jedem geordneten Körper: Für x ≤ x* gelte x(2L) ≤ x(L)²/x*, und es sei
    0 ≤ x(L) < x*. Dann bleibt x unter der Schwelle und fällt mit jeder Verdopplung, und nach n
    Verdopplungen ist x ≤ x*·(x(L)/x*)^(2ⁿ). Alle Ungleichungen sind mit x* malgenommen, damit kein
    Bruch vorkommt; x n steht für x(2ⁿL), xs für x*. -/
theorem Verdopplung (x : Nat → K) (xs : K) (hs : 0 < xs) (h0 : ∀ n, 0 ≤ x n) (hx : x 0 < xs)
    (h : ∀ n, x n ≤ xs → x (n + 1) * xs ≤ x n * x n) :
    ∀ n, x n < xs ∧ x (n + 1) ≤ x n ∧ (0 < x n → x (n + 1) < x n) ∧
      x n * xs ^ (2 ^ n) ≤ xs * x 0 ^ (2 ^ n) := by
  have eins : (1 : K) ≠ 0 := by
    intro e
    have : xs = 0 := by rw [← CommRing.mul_one xs, e, CommRing.mul_zero]
    exact Geordnet.nicht_selbst (0 : K) (by rwa [this] at hs)
  -- ein Schritt
  have schritt : ∀ n, x n < xs → x (n + 1) ≤ x n := by
    intro n hn
    apply le_of_mul_le hs
    rw [CommRing.mul_comm xs, CommRing.mul_comm xs]
    exact le_trans (h n (le_of_lt hn)) (mul_le_left (h0 n) (le_of_lt hn))
  have unter : ∀ n, x n < xs := by
    intro n
    induction n with
    | zero => exact hx
    | succ n ih => exact lt_of_le_of_lt (schritt n ih) ih
  intro n
  refine ⟨unter n, schritt n (unter n), fun hp => ?_, ?_⟩
  · rcases le_or_lt (x n) (x (n + 1)) with h1 | h1
    · -- x(n+1) ≥ x(n) > 0 widerspricht x(n)·x* > x(n)²
      have h2 := le_trans (mul_le_right (le_of_lt hs) h1) (h n (le_of_lt (unter n)))
      exact absurd (unter n) (not_lt_of_le (le_of_mul_le hp h2))
    · exact h1
  · induction n with
    | zero =>
      rw [Nat.pow_zero, CommRing.pow_succ, CommRing.pow_zero, CommRing.one_mul, CommRing.pow_succ,
        CommRing.pow_zero, CommRing.one_mul, CommRing.mul_comm]
      exact le_refl _
    | succ n ih =>
      -- x(n+1)·x*·P² ≤ (x(n)·P)² ≤ x*²·Q², dann x* kürzen
      have hP := pow_nonneg (le_of_lt hs) (2 ^ n)
      have hQ := pow_nonneg (h0 0) (2 ^ n)
      have e : ∀ a : K, a ^ (2 ^ (n + 1)) = a ^ (2 ^ n) * a ^ (2 ^ n) := by
        intro a
        rw [Nat.pow_succ, Nat.mul_two, CommRing.pow_add]
      rw [e, e]
      generalize xs ^ 2 ^ n = P at *
      generalize x 0 ^ 2 ^ n = Q at *
      have h1 := mul_le (mul_nonneg (h0 n) hP) ih (mul_nonneg (h0 n) hP) ih
      have h2 := mul_le_right (mul_nonneg hP hP) (h n (le_of_lt (unter n)))
      apply le_of_mul_le hs
      have e1 : xs * (x (n + 1) * (P * P)) = x (n + 1) * xs * (P * P) := by grind +ring
      have e2 : x n * x n * (P * P) = x n * P * (x n * P) := by grind +ring
      have e3 : xs * (xs * (Q * Q)) = xs * Q * (xs * Q) := by grind +ring
      rw [e1, e3]
      rw [e2] at h2
      exact le_trans h2 h1

/-- Schritt 7, der Schluss auf die Lücke: Wiegt ein einzelner Zustand nach n Verdopplungen höchstens
    x(2ⁿL), also w^(2ⁿ) ≤ x n mit w = e^(−ΔE·L/ħc), so ist w ≤ x(L)/x*, und das ist Gleichung
    (425gap). Die Größe 2ⁿL kommt in der Schranke nicht mehr vor. -/
theorem Luecke (x : Nat → K) (xs : K) (hs : 0 < xs) (hs1 : xs ≤ 1) (h0 : ∀ n, 0 ≤ x n)
    (hx : x 0 < xs) (h : ∀ n, x n ≤ xs → x (n + 1) * xs ≤ x n * x n) (w : K) (n : Nat)
    (hwn : w ^ (2 ^ n) ≤ x n) : w * xs ≤ x 0 := by
  have h1 := (Verdopplung x xs hs h0 hx h n).2.2.2
  have hP := pow_nonneg (le_of_lt hs) (2 ^ n)
  apply le_of_pow_le (h0 0) (2 ^ n) (Nat.pow_pos (by decide))
  have e : ∀ m : Nat, (w * xs) ^ m = w ^ m * xs ^ m := by
    intro m
    induction m with
    | zero => rw [CommRing.pow_zero, CommRing.pow_zero, CommRing.pow_zero, CommRing.mul_one]
    | succ m ih =>
      rw [CommRing.pow_succ, CommRing.pow_succ, CommRing.pow_succ, ih]
      generalize w ^ m = a
      generalize xs ^ m = b
      grind +ring
  rw [e]
  refine le_trans (mul_le_right hP hwn) (le_trans h1 ?_)
  have h2 := mul_le_right (pow_nonneg (h0 0) (2 ^ n)) hs1
  rwa [CommRing.one_mul] at h2

end

/-! ## Satz 1 im Ganzen: Ein Kasten genügt

  Der Beweis im Dokument rechnet mit D = ln E. Hier steht überall E − 1 = ε statt D, dann bleibt jeder
  Schritt eine Ungleichung zwischen Polynomen: x(L) = ln(1 + ε). Die Schwelle ist ε* = 0,02339, das ist
  x* = ln(1,02339) = 0,0231. -/

section
open FfgftPilot.Ordnung
variable {K : Type} [CommRing K] [Geordnet K]

/-- Was der Beweis von der Zustandssumme eines Kastens braucht. Z t s₁ s₂ s₃ gehört zum Kasten mit der
    Zeitseite t und den Raumseiten s₁, s₂, s₃, alle in Gitterschritten.
    * Z hängt nur von den vier Längen ab, nicht davon, welche man Zeit nennt.
    * Z = vakᵗ·(1 + R): vak ist das Gewicht des Vakuums je Zeitschritt und R(t) = Σ wᵢᵗ das Gewicht aller
      übrigen Zustände, das Vakuum zu 1 gerechnet. Weil 0 ≤ wᵢ ≤ 1 ist, ist R nicht negativ und fällt
      mit t, und es ist R(2t) = Σ (wᵢᵗ)² ≤ R(t)². Für endlich viele Zustände zeigt das
      `Gewichte_passen`. -/
structure Zustandssumme (K : Type) [CommRing K] [Geordnet K] where
  Z : Nat → Nat → Nat → Nat → K
  tausch : ∀ a b c d, Z a b c d = Z b a c d
  reihum : ∀ a b c d, Z a b c d = Z a c d b
  vak : Nat → Nat → Nat → K
  vak_pos : ∀ s₁ s₂ s₃, 0 < vak s₁ s₂ s₃
  R : Nat → Nat → Nat → Nat → K
  summe : ∀ t s₁ s₂ s₃, 0 < t → Z t s₁ s₂ s₃ = vak s₁ s₂ s₃ ^ t * (1 + R t s₁ s₂ s₃)
  R_nonneg : ∀ t s₁ s₂ s₃, 0 < t → 0 ≤ R t s₁ s₂ s₃
  R_faellt : ∀ t t' s₁ s₂ s₃, 0 < t → t ≤ t' → R t' s₁ s₂ s₃ ≤ R t s₁ s₂ s₃
  R_doppelt : ∀ t s₁ s₂ s₃, 0 < t → R (2 * t) s₁ s₂ s₃ ≤ R t s₁ s₂ s₃ * R t s₁ s₂ s₃

/-- Gewicht endlich vieler Zustände nach t Zeitschritten: Σ wᵗ. -/
def gewicht (l : List K) (t : Nat) : K := match l with
  | [] => 0
  | w :: l => w ^ t + gewicht l t

/-- Endlich viele Gewichte zwischen 0 und 1 haben die drei Eigenschaften, die `Zustandssumme` von R
    verlangt. -/
theorem Gewichte_passen (l : List K) (hl : ∀ w ∈ l, 0 ≤ w ∧ w ≤ 1) (t : Nat) :
    0 ≤ gewicht l t ∧ (∀ t', t ≤ t' → gewicht l t' ≤ gewicht l t) ∧
      gewicht l (2 * t) ≤ gewicht l t * gewicht l t := by
  induction l with
  | nil =>
    refine ⟨le_refl 0, fun _ _ => le_refl 0, ?_⟩
    show (0 : K) ≤ 0 * 0
    rw [CommRing.zero_mul]; exact le_refl 0
  | cons w l ih =>
    obtain ⟨h1, h2, h3⟩ := ih (fun w hw => hl w (List.mem_cons_of_mem _ hw))
    obtain ⟨w0, w1⟩ := hl w (List.mem_cons_self ..)
    have hp := pow_nonneg w0 t
    refine ⟨add_nonneg hp h1, fun t' ht => add_le ?_ (h2 t' ht), ?_⟩
    · obtain ⟨d, rfl⟩ : ∃ d, t' = t + d := ⟨t' - t, by omega⟩
      have h4 := pow_le w0 w1 d
      rw [eins_pot] at h4
      have h5 := mul_le_left hp h4
      rwa [CommRing.mul_one, ← CommRing.pow_add] at h5
    · show w ^ (2 * t) + gewicht l (2 * t) ≤ (w ^ t + gewicht l t) * (w ^ t + gewicht l t)
      rw [Nat.two_mul, CommRing.pow_add, ← Nat.two_mul]
      generalize w ^ t = a at *
      generalize gewicht l t = r at *
      refine le_trans (add_le (le_refl _) h3) ?_
      apply sub_nonneg.1
      have h5 := add_nonneg (mul_nonneg hp h1) (mul_nonneg hp h1)
      have h6 : (a + r) * (a + r) - (a * a + r * r) = a * r + a * r := by grind +ring
      rwa [h6]

/-- Für 0 ≤ w ≤ 1 fallen die Potenzen. -/
theorem pow_faellt {w : K} (w0 : 0 ≤ w) (w1 : w ≤ 1) {m n : Nat} (h : m ≤ n) : w ^ n ≤ w ^ m := by
  obtain ⟨d, rfl⟩ : ∃ d, n = m + d := ⟨n - m, by omega⟩
  have h4 := pow_le w0 w1 d
  rw [eins_pot] at h4
  have h5 := mul_le_left (pow_nonneg w0 m) h4
  rwa [CommRing.mul_one, ← CommRing.pow_add] at h5

/-- Ein Beispiel, damit die Voraussetzungen nicht leer sind: neben dem Vakuum ein einziger Zustand,
    dessen Energie mit dem Rauminhalt wächst, Z = 1 + w^(abcd). -/
def Beispiel (e : (1 : K) ≠ 0) (w : K) (w0 : 0 ≤ w) (w1 : w ≤ 1) : Zustandssumme K where
  Z a b c d := 1 + w ^ (a * b * c * d)
  tausch a b c d := by rw [Nat.mul_comm a b]
  reihum a b c d := by
    rw [show a * b * c * d = a * c * d * b by simp only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]]
  vak _ _ _ := 1
  vak_pos _ _ _ := one_pos e
  R t b c d := w ^ (t * b * c * d)
  summe t b c d _ := by rw [eins_pot, CommRing.one_mul]
  R_nonneg _ _ _ _ _ := pow_nonneg w0 _
  R_faellt t t' b c d _ ht := pow_faellt w0 w1
    (Nat.mul_le_mul_right d (Nat.mul_le_mul_right c (Nat.mul_le_mul_right b ht)))
  R_doppelt t b c d _ := by
    rw [← CommRing.pow_add, show 2 * t * b * c * d = t * b * c * d + t * b * c * d by
      rw [Nat.two_mul]; simp only [Nat.add_mul]]
    exact le_refl _

namespace Zustandssumme
variable (S : Zustandssumme K)

/-- Der Kasten (t; s₁, s₂, s₃) hat den Überschuss ε, also D(t|s) ≤ ln(1 + ε):
    Z(t; s)² ≤ (1 + ε)·Z(2t; s). -/
def Ueberschuss (ε : K) (t s₁ s₂ s₃ : Nat) : Prop :=
  S.Z t s₁ s₂ s₃ * S.Z t s₁ s₂ s₃ ≤ (1 + ε) * S.Z (2 * t) s₁ s₂ s₃

/-- Schritt 1: Das Gewicht R der übrigen Zustände ist durch den Überschuss beschränkt, R ≤ ε und
    2R ≤ ε(1 + R²). Die zweite Ungleichung ist im Dokument R ≤ q(D). -/
theorem Schritt1 (e : (1 : K) ≠ 0) (ε : K) (hε : 0 ≤ ε) (t s₁ s₂ s₃ : Nat) (ht : 0 < t)
    (h : S.Ueberschuss ε t s₁ s₂ s₃) : S.R t s₁ s₂ s₃ ≤ ε ∧
      2 * S.R t s₁ s₂ s₃ ≤ ε * (1 + S.R t s₁ s₂ s₃ * S.R t s₁ s₂ s₃) := by
  unfold Ueberschuss at h
  rw [S.summe t _ _ _ ht, S.summe (2 * t) _ _ _ (by omega), Nat.two_mul t, CommRing.pow_add,
    ← Nat.two_mul t] at h
  have hr := S.R_nonneg t s₁ s₂ s₃ ht
  have h1 := S.R_faellt t (2 * t) s₁ s₂ s₃ ht (by omega)
  have h2 := S.R_doppelt t s₁ s₂ s₃ ht
  have hv := pow_pos e (S.vak_pos s₁ s₂ s₃) t
  generalize S.vak s₁ s₂ s₃ ^ t = v at *
  generalize S.R t s₁ s₂ s₃ = r at *
  generalize S.R (2 * t) s₁ s₂ s₃ = r2 at *
  have hε1 : 0 ≤ 1 + ε := add_nonneg one_nonneg hε
  -- (1 + r)² ≤ (1 + ε)(1 + r2)
  have h3 : (1 + r) * (1 + r) ≤ (1 + ε) * (1 + r2) := by
    apply le_of_mul_le (Geordnet.mal _ _ hv hv)
    have e1 : v * v * ((1 + r) * (1 + r)) = v * (1 + r) * (v * (1 + r)) := by grind +ring
    have e2 : v * v * ((1 + ε) * (1 + r2)) = (1 + ε) * (v * v * (1 + r2)) := by grind +ring
    rwa [e1, e2]
  have hr1 : 0 < 1 + r := by
    have := add_le (le_refl (1 : K)) hr
    rw [CommRing.add_zero] at this
    exact lt_of_lt_of_le (one_pos e) this
  constructor
  · have h4 := le_trans h3 (mul_le_left hε1 (add_le (le_refl 1) h1))
    rw [CommRing.mul_comm (1 + ε)] at h4
    have h5 := sub_nonneg.2 (le_of_mul_le hr1 h4)
    apply sub_nonneg.1
    have : 1 + ε - (1 + r) = ε - r := by grind +ring
    rwa [this] at h5
  · have h4 := sub_nonneg.2 (le_trans h3 (mul_le_left hε1 (add_le (le_refl 1) h2)))
    apply sub_nonneg.1
    have : (1 + ε) * (1 + r * r) - (1 + r) * (1 + r) = ε * (1 + r * r) - 2 * r := by grind +ring
    rwa [this] at h4

/-- Schritte 3 und 7: Verlängert man eine Raumseite von 2t auf M mit 2t ≤ M ≤ 4t, so wird aus 1 + ε
    höchstens ((1 + ε)(1 + a²))². Dabei ist a eine Schranke für das Gewicht R im Ausgangskasten. Der
    Beweis liest die Raumseite als Zeit; für M = 4t ist das der Tausch aus Gleichung (425tausch). -/
theorem Raumseite (e : (1 : K) ≠ 0) (ε a : K) (hε : 0 ≤ ε) (t M s₂ s₃ : Nat) (ht : 0 < t)
    (h1 : 2 * t ≤ M) (h2 : M ≤ 4 * t) (h : S.Ueberschuss ε t (2 * t) s₂ s₃)
    (ha : S.R t (2 * t) s₂ s₃ ≤ a) :
    S.Z t M s₂ s₃ * S.Z t M s₂ s₃ ≤
      (1 + ε) * (1 + a * a) * ((1 + ε) * (1 + a * a)) * S.Z (2 * t) M s₂ s₃ := by
  have ha0 := le_trans (S.R_nonneg t (2 * t) s₂ s₃ ht) ha
  -- die Seite 2t oder M als Zeit gelesen
  unfold Ueberschuss at h
  rw [S.tausch t (2 * t), S.tausch (2 * t) (2 * t), S.summe (2 * t) t _ _ (by omega),
    S.summe (2 * t) (2 * t) _ _ (by omega)] at h
  rw [S.tausch t M, S.tausch (2 * t) M, S.summe M t _ _ (by omega), S.summe M (2 * t) _ _ (by omega)]
  have r1 := S.R_faellt (2 * t) M t s₂ s₃ (by omega) h1
  have r2 := S.R_nonneg M t s₂ s₃ (by omega)
  have r3 : S.R (2 * t) (2 * t) s₂ s₃ ≤ a * a :=
    le_trans (S.R_doppelt t (2 * t) s₂ s₃ ht) (mul_le (S.R_nonneg t _ _ _ ht) ha (S.R_nonneg t _ _ _ ht) ha)
  have r4 := S.R_nonneg M (2 * t) s₂ s₃ (by omega)
  have r5 := S.R_nonneg (2 * t) (2 * t) s₂ s₃ (by omega)
  have hu := Geordnet.mal _ _ (S.vak_pos t s₂ s₃) (S.vak_pos t s₂ s₃)
  have hv := S.vak_pos (2 * t) s₂ s₃
  have quad : ∀ (x : K) (m : Nat), x ^ m * x ^ m = (x * x) ^ m := by
    intro x m
    induction m with
    | zero => rw [CommRing.pow_zero, CommRing.pow_zero, CommRing.mul_one]
    | succ m ih =>
      rw [CommRing.pow_succ, CommRing.pow_succ, ← ih]
      generalize x ^ m = y
      grind +ring
  -- u = vak², c ≥ c' ≥ 1 und g = (1 + ε)(1 + a²)
  have key : ∀ (m : Nat) (r : K), S.vak t s₂ s₃ ^ m * (1 + r) * (S.vak t s₂ s₃ ^ m * (1 + r)) =
      (S.vak t s₂ s₃ * S.vak t s₂ s₃) ^ m * ((1 + r) * (1 + r)) := by
    intro m r
    rw [← quad]
    generalize S.vak t s₂ s₃ ^ m = y
    grind +ring
  rw [key] at h ⊢
  generalize S.vak t s₂ s₃ * S.vak t s₂ s₃ = u at *
  generalize S.vak (2 * t) s₂ s₃ = v at *
  generalize S.R (2 * t) t s₂ s₃ = c at *
  generalize S.R M t s₂ s₃ = c' at *
  generalize S.R (2 * t) (2 * t) s₂ s₃ = d at *
  generalize S.R M (2 * t) s₂ s₃ = d' at *
  have hc1 : (1 : K) ≤ 1 + c := by
    have := add_le (le_refl (1 : K)) (le_trans r2 r1); rwa [CommRing.add_zero] at this
  have hc'0 : 0 ≤ 1 + c' := add_nonneg one_nonneg r2
  have hc'c : 1 + c' ≤ 1 + c := add_le (le_refl 1) r1
  have hd' : (1 : K) ≤ 1 + d' := by
    have := add_le (le_refl (1 : K)) r4; rwa [CommRing.add_zero] at this
  have hε1 : (1 : K) ≤ 1 + ε := by
    have := add_le (le_refl (1 : K)) hε; rwa [CommRing.add_zero] at this
  have haa : (1 : K) ≤ 1 + a * a := by
    have := add_le (le_refl (1 : K)) (quadrat a); rwa [CommRing.add_zero] at this
  have hg1 : (1 : K) ≤ (1 + ε) * (1 + a * a) := by
    have := mul_le one_nonneg hε1 one_nonneg haa; rwa [CommRing.mul_one] at this
  have hg0 := le_trans one_nonneg hg1
  -- u^(2t)·(1 + c)² ≤ g·v^(2t)
  have h3 : u ^ (2 * t) * ((1 + c) * (1 + c)) ≤ (1 + ε) * (1 + a * a) * v ^ (2 * t) := by
    refine le_trans h ?_
    have h4 := mul_le_left (mul_nonneg (le_trans one_nonneg hε1) (pow_nonneg (le_of_lt hv) (2 * t)))
      (add_le (le_refl (1 : K)) r3)
    have e1 : (1 + ε) * (v ^ (2 * t) * (1 + d)) = (1 + ε) * v ^ (2 * t) * (1 + d) := by
      rw [CommRing.mul_assoc]
    have e2 : (1 + ε) * (1 + a * a) * v ^ (2 * t) = (1 + ε) * v ^ (2 * t) * (1 + a * a) := by
      generalize v ^ (2 * t) = y
      grind +ring
    rwa [e1, e2]
  generalize (1 + ε) * (1 + a * a) = g at *
  have hu0 := le_of_lt hu
  have hv0 := le_of_lt hv
  have hcc : (1 + c') * (1 + c') ≤ (1 + c) * (1 + c) := mul_le hc'0 hc'c hc'0 hc'c
  have ziel : u ^ M * ((1 + c') * (1 + c')) ≤ g * g * v ^ M := by
    rcases le_or_lt u v with huv | huv
    · -- u ≤ v
      obtain ⟨m, rfl⟩ : ∃ m, M = 2 * t + m := ⟨M - 2 * t, by omega⟩
      rw [CommRing.pow_add, CommRing.pow_add]
      have h4 := mul_le (mul_nonneg (pow_nonneg hu0 (2 * t)) (mul_nonneg hc'0 hc'0))
        (le_trans (mul_le_left (pow_nonneg hu0 (2 * t)) hcc) h3) (pow_nonneg hu0 m) (pow_le hu0 huv m)
      have h5 : g * v ^ (2 * t) * v ^ m ≤ g * g * v ^ (2 * t) * v ^ m := by
        have h6 := mul_le_left hg0 hg1
        rw [CommRing.mul_one] at h6
        exact mul_le_right (pow_nonneg hv0 m) (mul_le_right (pow_nonneg hv0 (2 * t)) h6)
      have e1 : u ^ (2 * t) * u ^ m * ((1 + c') * (1 + c')) =
          u ^ (2 * t) * ((1 + c') * (1 + c')) * u ^ m := by
        generalize u ^ (2 * t) = y
        generalize u ^ m = z
        grind +ring
      rw [e1, ← CommRing.mul_assoc (g * g)]
      exact le_trans h4 h5
    · -- v < u
      obtain ⟨m, hm⟩ : ∃ m, 4 * t = M + m := ⟨4 * t - M, by omega⟩
      have hvm := pow_pos e hv m
      apply le_of_mul_le hvm
      have h4 := mul_le (mul_nonneg (pow_nonneg hu0 (2 * t)) (mul_nonneg (le_trans one_nonneg hc1)
        (le_trans one_nonneg hc1))) h3 (mul_nonneg (pow_nonneg hu0 (2 * t)) (mul_nonneg
        (le_trans one_nonneg hc1) (le_trans one_nonneg hc1))) h3
      have p1 : ∀ x : K, x ^ (2 * t) * x ^ (2 * t) = x ^ m * x ^ M := by
        intro x
        rw [← CommRing.pow_add, show 2 * t + 2 * t = m + M by omega, CommRing.pow_add]
      have e1 : g * v ^ (2 * t) * (g * v ^ (2 * t)) = v ^ m * (g * g * v ^ M) := by
        have : g * v ^ (2 * t) * (g * v ^ (2 * t)) = g * g * (v ^ (2 * t) * v ^ (2 * t)) := by
          generalize v ^ (2 * t) = y
          grind +ring
        rw [this, p1]
        generalize v ^ m = y
        generalize v ^ M = z
        grind +ring
      rw [e1] at h4
      refine le_trans ?_ h4
      have e2 : u ^ (2 * t) * ((1 + c) * (1 + c)) * (u ^ (2 * t) * ((1 + c) * (1 + c))) =
          u ^ m * (u ^ M * ((1 + c) * (1 + c) * ((1 + c) * (1 + c)))) := by
        have : u ^ (2 * t) * ((1 + c) * (1 + c)) * (u ^ (2 * t) * ((1 + c) * (1 + c))) =
            u ^ (2 * t) * u ^ (2 * t) * ((1 + c) * (1 + c) * ((1 + c) * (1 + c))) := by
          generalize u ^ (2 * t) = y
          grind +ring
        rw [this, p1, CommRing.mul_assoc]
      rw [e2]
      refine mul_le (le_of_lt hvm) (pow_le hv0 (le_of_lt huv) m)
        (mul_nonneg (pow_nonneg hu0 M) (mul_nonneg hc'0 hc'0)) (mul_le_left (pow_nonneg hu0 M) ?_)
      have hcc1 : (1 : K) ≤ (1 + c) * (1 + c) := by
        have := mul_le one_nonneg hc1 one_nonneg hc1; rwa [CommRing.mul_one] at this
      have h7 := mul_le (mul_nonneg hc'0 hc'0) hcc one_nonneg hcc1
      rwa [CommRing.mul_one] at h7
  refine le_trans ziel ?_
  have h8 := mul_le_left (mul_nonneg (mul_nonneg hg0 hg0) (pow_nonneg hv0 M)) hd'
  rwa [CommRing.mul_one, CommRing.mul_assoc (g * g)] at h8

/-- Schritt 2: Bei doppelter Zeitseite steht w² statt w. Wiegen die übrigen Zustände nach der Zeit t
    höchstens a, so ist der Überschuss nach der Zeit 2t höchstens (1 + a²)² − 1. -/
theorem Zeitseite (a : K) (t s₁ s₂ s₃ : Nat) (ht : 0 < t)
    (ha : S.R t s₁ s₂ s₃ ≤ a) : S.Z (2 * t) s₁ s₂ s₃ * S.Z (2 * t) s₁ s₂ s₃ ≤
      (1 + a * a) * (1 + a * a) * S.Z (2 * (2 * t)) s₁ s₂ s₃ := by
  have r0 := S.R_nonneg t s₁ s₂ s₃ ht
  have r1 := le_trans (S.R_doppelt t s₁ s₂ s₃ ht) (mul_le r0 ha r0 ha)
  have r2 := S.R_nonneg (2 * t) s₁ s₂ s₃ (by omega)
  have r3 := S.R_nonneg (2 * (2 * t)) s₁ s₂ s₃ (by omega)
  rw [S.summe (2 * t) _ _ _ (by omega), S.summe (2 * (2 * t)) _ _ _ (by omega), Nat.two_mul (2 * t),
    CommRing.pow_add, ← Nat.two_mul (2 * t)]
  have hv := pow_nonneg (le_of_lt (S.vak_pos s₁ s₂ s₃)) (2 * t)
  generalize S.vak s₁ s₂ s₃ ^ (2 * t) = v at *
  generalize S.R (2 * t) s₁ s₂ s₃ = r at *
  generalize S.R (2 * (2 * t)) s₁ s₂ s₃ = r' at *
  have h1 := add_le (le_refl (1 : K)) r1
  have h0 := add_nonneg (one_nonneg (K := K)) r2
  have h2 := mul_le h0 h1 h0 h1
  have h3 : (1 : K) ≤ 1 + r' := by
    have := add_le (le_refl (1 : K)) r3; rwa [CommRing.add_zero] at this
  have haa := add_nonneg (one_nonneg (K := K)) (quadrat a)
  have h4 := mul_le (mul_nonneg h0 h0) h2 one_nonneg h3
  have h5 := mul_le_left (mul_nonneg hv hv) h4
  have e1 : v * v * ((1 + r) * (1 + r) * 1) = v * (1 + r) * (v * (1 + r)) := by grind +ring
  have e2 : v * v * ((1 + a * a) * (1 + a * a) * (1 + r')) =
      (1 + a * a) * (1 + a * a) * (v * v * (1 + r')) := by grind +ring
  rwa [e1, e2] at h5

end Zustandssumme

/-! ### Die Schwelle: Rechnen mit Dezimalzahlen

  Schritt 4 im Dokument sagt x(2L) ≤ Q(h(h(h(x(L))))) ≤ x(L)²/x*. Hier wird jede Zwischenzahl auf fünf
  Stellen nach oben gerundet; `dez i m` ist m/100000. -/

/-- m/100000, wenn i der Kehrwert von 100000 ist. -/
def dez (i : K) (m : Nat) : K := OfNat.ofNat (α := K) m * i

/-- Nicht negativ. -/
theorem dez_nonneg {i : K} (hi : 0 ≤ i) (m : Nat) : 0 ≤ dez i m := mul_nonneg (zahl_nonneg m) hi

/-- Größere Zähler geben größere Dezimalzahlen. -/
theorem dez_le {i : K} (hi : 0 ≤ i) {m n : Nat} (h : m ≤ n) : dez i m ≤ dez i n :=
  mul_le_right hi (zahl_le h)

omit [Geordnet K] in
/-- Zusammenzählen. -/
theorem dez_add (i : K) (m n : Nat) : dez i m + dez i n = dez i (m + n) := by
  unfold dez
  rw [CommRing.ofNat_add, CommRing.right_distrib]

/-- Malnehmen, nach oben gerundet. -/
theorem dez_mul {i : K} (hi : 0 ≤ i) (h1 : 100000 * i = 1) {m n k : Nat} (h : m * n ≤ k * 100000) :
    dez i m * dez i n ≤ dez i k := by
  have h2 := mul_le_right (mul_nonneg hi hi) (zahl_le (K := K) h)
  rw [CommRing.ofNat_mul, CommRing.ofNat_mul] at h2
  unfold dez
  have e1 : (OfNat.ofNat m : K) * i * (OfNat.ofNat n * i) = OfNat.ofNat m * OfNat.ofNat n * (i * i) := by
    generalize (OfNat.ofNat m : K) = a
    generalize (OfNat.ofNat n : K) = b
    clear h2 h1
    grind +ring
  have e2 : (OfNat.ofNat k : K) * (100000 : K) * (i * i) = OfNat.ofNat k * i * (100000 * i) := by
    generalize (OfNat.ofNat k : K) = a
    generalize (100000 : K) = b
    clear h2 h1
    grind +ring
  rw [e1]
  refine le_trans h2 ?_
  have e3 : (OfNat.ofNat (α := K) 100000) = (100000 : K) := rfl
  rw [e3, e2, h1, CommRing.mul_one]
  exact le_refl _

omit [Geordnet K] in
/-- 1 = 100000/100000. -/
theorem dez_eins {i : K} (h1 : 100000 * i = 1) : (1 : K) = dez i 100000 := h1.symm

/-- Aus 2x ≤ 2y folgt x ≤ y. -/
theorem halb (e : (1 : K) ≠ 0) {x y : K} (h : x + x ≤ y + y) : x ≤ y := by
  have h2 : (0 : K) < 1 + 1 := lt_of_lt_of_le (one_pos e) (by
    have := add_le (le_refl (1 : K)) (one_nonneg (K := K)); rwa [CommRing.add_zero] at this)
  apply le_of_mul_le h2
  have e1 : ∀ z : K, (1 + 1) * z = z + z := by intro z; grind +ring
  rwa [e1, e1]

/-- Eine Runde Einsetzen: Aus a ≤ A und 2a ≤ ε(1 + a²) mit ε ≤ P folgt eine bessere Schranke A' und
    eine Schranke im Verhältnis zu ε, a ≤ k·ε. -/
theorem einsetzen (e : (1 : K) ≠ 0) {i : K} (hi : 0 ≤ i) (h1 : 100000 * i = 1) {a ε : K} (ha : 0 ≤ a)
    (hε : 0 ≤ ε) (h2 : 2 * a ≤ ε * (1 + a * a)) {P A s A' k : Nat} (hP : ε ≤ dez i P)
    (hA : a ≤ dez i A) (n1 : A * A ≤ s * 100000) (n2 : P * (100000 + s) ≤ (A' + A') * 100000)
    (n3 : 100000 + s ≤ k + k) : a ≤ dez i A' ∧ a * a ≤ dez i s ∧ a ≤ dez i k * ε := by
  have q := le_trans (mul_le ha hA ha hA) (dez_mul hi h1 n1)
  have h3 : a + a ≤ ε * dez i (100000 + s) := by
    have e1 : a + a = 2 * a := by clear h2 h1; grind +ring
    rw [e1, ← dez_add, ← dez_eins h1]
    exact le_trans h2 (mul_le_left hε (add_le (le_refl 1) q))
  refine ⟨?_, q, ?_⟩
  · apply halb e
    rw [dez_add]
    exact le_trans h3 (le_trans (mul_le_right (dez_nonneg hi _) hP) (dez_mul hi h1 n2))
  · apply halb e
    have e1 : dez i k * ε + dez i k * ε = ε * dez i (k + k) := by
      rw [← dez_add]
      generalize dez i k = x
      clear h2 h1 h3
      grind +ring
    rw [e1]
    exact le_trans h3 (mul_le_left hε (dez_le hi n3))

/-- Der Zuwachs einer Runde: ((1 + ε)(1 + a²))² ≤ 1 + b·ε, mit Zahlen b, die nur von den Schranken
    abhängen. -/
theorem zuwachs {i : K} (hi : 0 ≤ i) (h1 : 100000 * i = 1) {a ε : K} (ha : 0 ≤ a) (hε : 0 ≤ ε)
    {P A s k u v z y b : Nat} (hP : ε ≤ dez i P) (hA : a ≤ dez i A) (hq : a * a ≤ dez i s)
    (hk : a ≤ dez i k * ε) (n1 : k * A ≤ u * 100000) (n2 : u * (200000 + s) ≤ v * 100000)
    (n3 : (200000 + P) * v ≤ z * 100000) (n4 : z * P ≤ y * 100000) (n5 : 200000 + P + v + y ≤ b) :
    (1 + ε) * (1 + a * a) * ((1 + ε) * (1 + a * a)) ≤ 1 + dez i b * ε := by
  have zwei : dez i 200000 = 1 + 1 := by
    rw [show 200000 = 100000 + 100000 by rfl, ← dez_add, ← dez_eins h1]
  -- a² ≤ u·ε
  have q1 : a * a ≤ dez i u * ε := by
    have h2 := mul_le ha hk ha hA
    refine le_trans h2 ?_
    have e1 : dez i k * ε * dez i A = dez i k * dez i A * ε := by
      generalize dez i k = x
      generalize dez i A = w
      clear h2 h1 hq hk hA
      grind +ring
    rw [e1]
    exact mul_le_right hε (dez_mul hi h1 n1)
  have qq := quadrat a
  generalize a * a = q at *
  -- (1 + q)² ≤ 1 + v·ε
  have h3 : (1 + q) * (1 + q) ≤ 1 + dez i v * ε := by
    have h4 := mul_le qq q1 (add_nonneg (add_nonneg one_nonneg one_nonneg) qq)
      (add_le (le_refl (1 + 1 : K)) hq)
    rw [← zwei, dez_add] at h4
    have h5 : dez i u * ε * dez i (200000 + s) ≤ dez i v * ε := by
      have e1 : dez i u * ε * dez i (200000 + s) = dez i u * dez i (200000 + s) * ε := by
        generalize dez i u = x
        generalize dez i (200000 + s) = w
        clear h4 h1
        grind +ring
      rw [e1]
      exact mul_le_right hε (dez_mul hi h1 n2)
    have h6 := add_le (le_refl (1 : K)) (le_trans h4 h5)
    have e2 : (1 + q) * (1 + q) = 1 + q * (dez i 200000 + q) := by
      rw [zwei]; clear h4 h5 h6 h1; grind +ring
    rwa [e2]
  -- (1 + ε)² ≤ 1 + (2 + P)·ε
  have h4 : (1 + ε) * (1 + ε) ≤ 1 + dez i (200000 + P) * ε := by
    have h5 := add_le (le_refl (1 : K)) (mul_le_right hε (add_le (le_refl (1 + 1 : K)) hP))
    rw [← zwei, dez_add] at h5
    have e2 : (1 + ε) * (1 + ε) = 1 + (dez i 200000 + ε) * ε := by
      rw [zwei]; clear h3 h5 h1; grind +ring
    rwa [e2]
  have h0 := add_nonneg (one_nonneg (K := K)) hε
  have h0' := add_nonneg (one_nonneg (K := K)) qq
  have h5 := mul_le (mul_nonneg h0 h0) h4 (mul_nonneg h0' h0') h3
  have e1 : (1 + ε) * (1 + ε) * ((1 + q) * (1 + q)) = (1 + ε) * (1 + q) * ((1 + ε) * (1 + q)) := by
    clear h3 h4 h5 h1; grind +ring
  rw [e1] at h5
  refine le_trans h5 ?_
  -- ausmultiplizieren
  have h6 : dez i (200000 + P) * dez i v * ε ≤ dez i y :=
    le_trans (mul_le (mul_nonneg (dez_nonneg hi _) (dez_nonneg hi _)) (dez_mul hi h1 n3) hε hP)
      (dez_mul hi h1 n4)
  have h7 := mul_le_right hε (add_le (le_refl (dez i (200000 + P) + dez i v)) h6)
  rw [dez_add, dez_add] at h7
  have h8 := add_le (le_refl (1 : K)) (le_trans h7 (mul_le_right hε (dez_le hi n5)))
  have e3 : (1 + dez i (200000 + P) * ε) * (1 + dez i v * ε) =
      1 + (dez i (200000 + P + v) + dez i (200000 + P) * dez i v * ε) * ε := by
    rw [← dez_add i (200000 + P) v]
    generalize dez i (200000 + P) = x
    generalize dez i v = w
    clear h3 h4 h5 h6 h7 h8 h1 e1 zwei
    grind +ring
  rwa [e3]

/-- Der Kehrwert einer positiven Zahl ist nicht negativ. -/
theorem kehrwert_nonneg {n i : K} (hn : 0 < n) (h1 : n * i = 1) : 0 ≤ i := by
  apply le_of_mul_le hn
  rw [CommRing.mul_zero, h1]
  exact one_nonneg

namespace Zustandssumme
variable (S : Zustandssumme K)

/-- Schritt 4, von einem Kasten zum nächsten. Der Kasten (t; 2t, 2t, 2t) habe den Überschuss
    ε ≤ 0,02339. Dann wiegen in jedem Kasten (t; M, M, M) mit 2t ≤ M ≤ 4t alle übrigen Zustände
    zusammen höchstens 4,60994·ε, und der doppelt so große Kasten (2t; 4t, 4t, 4t) hat höchstens den
    Überschuss 42,75090·ε². -/
theorem Schritt4 (e : (1 : K) ≠ 0) {i : K} (hi : 0 ≤ i) (h1 : 100000 * i = 1) (ε : K) (hε : 0 ≤ ε)
    (hP : ε ≤ dez i 2339) (t : Nat) (ht : 0 < t)
    (h : S.Ueberschuss ε t (2 * t) (2 * t) (2 * t)) :
    (∀ M, 2 * t ≤ M → M ≤ 4 * t → S.R t M M M ≤ dez i 460994 * ε) ∧
      S.Ueberschuss (dez i 4275090 * (ε * ε)) (2 * t) (2 * (2 * t)) (2 * (2 * t)) (2 * (2 * t)) := by
  -- eine Raumseite nach der anderen verlängern; r sind die beiden übrigen
  have runde : ∀ {ε : K} {P A₁ s₁ A₂ s₂ A₃ s₃ k u v z y b : Nat} (M r₁ r₂ : Nat), 0 ≤ ε →
      ε ≤ dez i P → 2 * t ≤ M → M ≤ 4 * t → S.Ueberschuss ε t (2 * t) r₁ r₂ →
      P * P ≤ s₁ * 100000 → P * (100000 + s₁) ≤ (A₁ + A₁) * 100000 →
      A₁ * A₁ ≤ s₂ * 100000 → P * (100000 + s₂) ≤ (A₂ + A₂) * 100000 →
      A₂ * A₂ ≤ s₃ * 100000 → P * (100000 + s₃) ≤ (A₃ + A₃) * 100000 → 100000 + s₃ ≤ k + k →
      k * A₃ ≤ u * 100000 → u * (200000 + s₃) ≤ v * 100000 → (200000 + P) * v ≤ z * 100000 →
      z * P ≤ y * 100000 → 200000 + P + v + y ≤ b → S.Ueberschuss (dez i b * ε) t M r₁ r₂ := by
    intro ε P A₁ s₁ A₂ s₂ A₃ s₃ k u v z y b M r₁ r₂ hε hP hM1 hM2 h a1 a2 a3 a4 a5 a6 a7 a8 a9 a10 a11 a12
    obtain ⟨g1, g2⟩ := S.Schritt1 e ε hε t (2 * t) r₁ r₂ ht h
    have g0 := S.R_nonneg t (2 * t) r₁ r₂ ht
    have b1 := (einsetzen (k := 100000 + s₁) e hi h1 g0 hε g2 hP (le_trans g1 hP) a1 a2 (by omega)).1
    have b2 := (einsetzen (k := 100000 + s₂) e hi h1 g0 hε g2 hP b1 a3 a4 (by omega)).1
    have b3 := einsetzen e hi h1 g0 hε g2 hP b2 a5 a6 a7
    have b4 := zuwachs hi h1 g0 hε hP b3.1 b3.2.1 b3.2.2 a8 a9 a10 a11 a12
    refine le_trans (S.Raumseite e ε _ hε t M r₁ r₂ ht hM1 hM2 h (le_refl _)) ?_
    refine mul_le_right ?_ b4
    rw [S.summe _ _ _ _ (by omega)]
    exact mul_nonneg (pow_nonneg (le_of_lt (S.vak_pos _ _ _)) _)
      (add_nonneg one_nonneg (S.R_nonneg _ _ _ _ (by omega)))
  -- die drei Raumseiten der Reihe nach
  have kette : ∀ M, 2 * t ≤ M → M ≤ 4 * t → ∃ ε', 0 ≤ ε' ∧ ε' ≤ dez i 21321 ∧
      ε' = dez i 215878 * (dez i 207382 * (dez i 203568 * ε)) ∧ S.Ueberschuss ε' t M M M := by
    intro M hM1 hM2
    have um : ∀ (ε : K) (a b c : Nat), S.Ueberschuss ε t a b c → S.Ueberschuss ε t c a b := by
      intro ε a b c h
      unfold Ueberschuss at h ⊢
      rwa [S.reihum t c a b, S.reihum (2 * t) c a b]
    have k0 := runde
      (A₁ := 1171) (s₁ := 55) (A₂ := 1170) (s₂ := 14) (A₃ := 1170) (s₃ := 14) (k := 50007) (u := 586) (v := 1173) (z := 2374) (y := 56) (b := 203568)
      M (2 * t) (2 * t) hε hP hM1 hM2 h
      (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    have p0 := mul_nonneg (dez_nonneg hi 203568) hε
    have P1 : dez i 203568 * ε ≤ dez i 4762 :=
      le_trans (mul_le_left (dez_nonneg hi _) hP) (dez_mul hi h1 (by decide))
    have k1 := runde
      (A₁ := 2387) (s₁ := 227) (A₂ := 2383) (s₂ := 57) (A₃ := 2383) (s₃ := 57) (k := 50029) (u := 1193) (v := 2387) (z := 4888) (y := 233) (b := 207382)
      M M (2 * t) p0 P1 hM1 hM2 (um _ _ _ _ k0)
      (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    have p1 := mul_nonneg (dez_nonneg hi 207382) p0
    have P2 : dez i 207382 * (dez i 203568 * ε) ≤ dez i 9876 :=
      le_trans (mul_le_left (dez_nonneg hi _) P1) (dez_mul hi h1 (by decide))
    have k2 := runde
      (A₁ := 4987) (s₁ := 976) (A₂ := 4951) (s₂ := 249) (A₃ := 4951) (s₃ := 246) (k := 50123) (u := 2482) (v := 4971) (z := 10433) (y := 1031) (b := 215878)
      M M M p1 P2 hM1 hM2 (um _ _ _ _ k1)
      (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    have p2 := mul_nonneg (dez_nonneg hi 215878) p1
    have P3 : dez i 215878 * (dez i 207382 * (dez i 203568 * ε)) ≤ dez i 21321 :=
      le_trans (mul_le_left (dez_nonneg hi _) P2) (dez_mul hi h1 (by decide))
    exact ⟨_, p2, P3, rfl, k2⟩
  -- das Gewicht der übrigen Zustände im Kasten (t; M, M, M)
  have gew : ∀ M, 2 * t ≤ M → M ≤ 4 * t → S.R t M M M ≤ dez i 460994 * ε ∧
      S.R t M M M * S.R t M M M ≤ dez i 1166 := by
    intro M hM1 hM2
    obtain ⟨ε', p, P, hε', hM⟩ := kette M hM1 hM2
    obtain ⟨g1, g2⟩ := S.Schritt1 e ε' p t M M M ht hM
    have g0 := S.R_nonneg t M M M ht
    have b1 := (einsetzen (k := 200000) (A' := 11146) (s := 4546) e hi h1 g0 p g2 P (le_trans g1 P)
      (by decide) (by decide) (by decide)).1
    have b2 := (einsetzen (k := 200000) (A' := 10794) (s := 1243) e hi h1 g0 p g2 P b1
      (by decide) (by decide) (by decide)).1
    have b3 := einsetzen (k := 50583) (A' := 10794) (s := 1166) e hi h1 g0 p g2 P b2
      (by decide) (by decide) (by decide)
    refine ⟨le_trans b3.2.2 ?_, b3.2.1⟩
    rw [hε']
    have e1 : dez i 50583 * (dez i 215878 * (dez i 207382 * (dez i 203568 * ε))) =
        dez i 50583 * (dez i 215878 * (dez i 207382 * dez i 203568)) * ε := by simp only [CommRing.mul_assoc]
    rw [e1]
    apply mul_le_right hε
    have m1 : dez i 207382 * dez i 203568 ≤ dez i 422164 := dez_mul hi h1 (by decide)
    have m2 : dez i 215878 * dez i 422164 ≤ dez i 911360 := dez_mul hi h1 (by decide)
    have m3 : dez i 50583 * dez i 911360 ≤ dez i 460994 := dez_mul hi h1 (by decide)
    exact le_trans (mul_le_left (dez_nonneg hi _) (le_trans (mul_le_left (dez_nonneg hi _) m1) m2)) m3
  refine ⟨fun M h1 h2 => (gew M h1 h2).1, ?_⟩
  -- und zuletzt die Zeitseite
  obtain ⟨g1, g2⟩ := gew (2 * (2 * t)) (by omega) (by omega)
  have g0 := S.R_nonneg t (2 * (2 * t)) (2 * (2 * t)) (2 * (2 * t)) ht
  refine le_trans (S.Zeitseite _ t _ _ _ ht (le_refl _)) ?_
  generalize S.R t (2 * (2 * t)) (2 * (2 * t)) (2 * (2 * t)) = a at *
  apply mul_le_right
  · rw [S.summe _ _ _ _ (by omega)]
    exact mul_nonneg (pow_nonneg (le_of_lt (S.vak_pos _ _ _)) _)
      (add_nonneg one_nonneg (S.R_nonneg _ _ _ _ (by omega)))
  · -- (1 + a²)² = 1 + a²(2 + a²)
    have zwei : dez i 200000 = 1 + 1 := by
      rw [show 200000 = 100000 + 100000 by rfl, ← dez_add, ← dez_eins h1]
    have m1 : a * a ≤ dez i 2125155 * (ε * ε) := by
      refine le_trans (mul_le g0 g1 g0 g1) ?_
      have e1 : dez i 460994 * ε * (dez i 460994 * ε) = dez i 460994 * dez i 460994 * (ε * ε) := by
        generalize dez i 460994 = x
        clear h1 g1 g2 hP zwei
        grind +ring
      rw [e1]
      exact mul_le_right (mul_nonneg hε hε) (dez_mul hi h1 (by decide))
    have m2 := mul_le (quadrat a) m1 (add_nonneg (add_nonneg one_nonneg one_nonneg) (quadrat a))
      (add_le (le_refl (1 + 1 : K)) g2)
    rw [← zwei, dez_add] at m2
    have m3 : dez i 2125155 * (ε * ε) * dez i (200000 + 1166) ≤ dez i 4275090 * (ε * ε) := by
      have e1 : dez i 2125155 * (ε * ε) * dez i (200000 + 1166) =
          dez i 2125155 * dez i (200000 + 1166) * (ε * ε) := by
        generalize dez i 2125155 = x
        generalize dez i (200000 + 1166) = w
        clear h1 g1 g2 hP zwei m1 m2
        grind +ring
      rw [e1]
      exact mul_le_right (mul_nonneg hε hε) (dez_mul hi h1 (by decide))
    have m4 := add_le (le_refl (1 : K)) (le_trans m2 m3)
    have e2 : (1 + a * a) * (1 + a * a) = 1 + a * a * (dez i 200000 + a * a) := by
      rw [zwei]
      clear h1 g1 g2 hP zwei m1 m2 m3 m4
      grind +ring
    rwa [e2]

/-- **Satz 1: Ein Kasten genügt.** In einem einzigen Kasten mit der Zeitseite L und den Raumseiten 2L
    sei Z(L; 2L)² ≤ (1 + ε)·Z(2L; 2L) mit ε < 0,02339, also x(L) = ln(1 + ε) < 0,0231. Dann gilt für
    jeden würfelförmigen Raum mit einer Seite M ≥ 2L und für jeden Zustand darin außer dem Vakuum:
    Ist w sein Gewicht je Zeitschritt, so ist w^L ≤ ε/0,02339. Mit w^L = e^(−ΔE·L/ħc) ist das
    ΔE ≥ (ħc/L)·ln(ε*/ε), gleich wie groß M ist. Alle Längen zählen in Gitterschritten; K ist ein
    beliebiger geordneter Körper, zum Beispiel ℝ. -/
theorem Satz1 (S : Zustandssumme K) (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (L : Nat) (hL : 0 < L)
    (ε : K) (hε : 0 ≤ ε) (hs : 100000 * ε < 2339)
    (hx : S.Z L (2 * L) (2 * L) (2 * L) * S.Z L (2 * L) (2 * L) (2 * L) ≤
      (1 + ε) * S.Z (2 * L) (2 * L) (2 * L) (2 * L))
    (M : Nat) (hM : 2 * L ≤ M) (w : K) (hwR : ∀ t, 0 < t → w ^ t ≤ S.R t M M M) :
    2339 * w ^ L ≤ 100000 * ε := by
  have pos : ∀ n : Nat, 0 < n → (0 : K) < OfNat.ofNat (α := K) n := by
    intro n hn
    exact lt_of_lt_of_le (one_pos e) (zahl_le (K := K) hn)
  obtain ⟨i, h1⟩ := hK (100000 : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by
    have := pos 100000 (by decide); rwa [show (OfNat.ofNat (α := K) 100000) = 0 from h0] at this))
  have hi : 0 ≤ i := kehrwert_nonneg (pos 100000 (by decide)) h1
  -- die Schwelle ε* und ihr Kehrwert
  have hs1 : ε < dez i 2339 := by
    rcases le_or_lt (dez i 2339) ε with h2 | h2
    · have h3 := mul_le_left (zahl_nonneg (K := K) 100000) h2
      have e1 : (OfNat.ofNat (α := K) 100000) * dez i 2339 = 2339 := by
        show (100000 : K) * (2339 * i) = 2339
        have : (100000 : K) * (2339 * i) = 2339 * (100000 * i) := by clear h1 h3 hs; grind +ring
        rw [this, h1, CommRing.mul_one]
      rw [e1] at h3
      exact absurd hs (not_lt_of_le h3)
    · exact h2
  have hsp : 0 < dez i 2339 := lt_of_le_of_lt hε hs1
  obtain ⟨g, hg⟩ := hK (dez i 2339) (fun h0 => Geordnet.nicht_selbst (0 : K) (by rwa [h0] at hsp))
  have hg0 := kehrwert_nonneg hsp hg
  have hgQ : dez i 4275090 ≤ g := by
    apply le_of_mul_le hsp
    rw [hg, dez_eins h1]
    exact dez_mul hi h1 (by decide)
  -- die Folge der Schranken x(2ⁿL)
  let x : Nat → K := fun n => Nat.rec ε (fun _ y => g * (y * y)) n
  have x0 : ∀ n, 0 ≤ x n := by
    intro n
    induction n with
    | zero => exact hε
    | succ n ih => exact mul_nonneg hg0 (mul_nonneg ih ih)
  have xs : ∀ n, x n ≤ dez i 2339 → x (n + 1) * dez i 2339 ≤ x n * x n := by
    intro n _
    show g * (x n * x n) * dez i 2339 ≤ x n * x n
    have : g * (x n * x n) * dez i 2339 = dez i 2339 * g * (x n * x n) := by
      generalize x n = y
      generalize dez i 2339 = z at *
      clear hg hs h1 hs1 hsp hgQ
      grind +ring
    rw [this, hg, CommRing.one_mul]
    exact le_refl _
  have V := Verdopplung x (dez i 2339) hsp x0 hs1 xs
  -- in jedem Kasten der Größe 2ⁿL gilt die Schranke
  have hk : ∀ n, S.Ueberschuss (x n) (2 ^ n * L) (2 * (2 ^ n * L)) (2 * (2 ^ n * L)) (2 * (2 ^ n * L)) := by
    intro n
    induction n with
    | zero =>
      show S.Ueberschuss ε (2 ^ 0 * L) _ _ _
      rw [Nat.pow_zero, Nat.one_mul]
      exact hx
    | succ n ih =>
      have h2 := (S.Schritt4 e hi h1 (x n) (x0 n) (le_of_lt (V n).1) (2 ^ n * L)
        (Nat.mul_pos (Nat.pow_pos (by decide)) hL) ih).2
      rw [show 2 * (2 ^ n * L) = 2 ^ (n + 1) * L by rw [Nat.pow_succ, Nat.mul_comm (2 ^ n) 2, Nat.mul_assoc]]
        at h2
      refine le_trans h2 (mul_le_right ?_ (add_le (le_refl 1) (mul_le_right (mul_nonneg (x0 n) (x0 n)) hgQ)))
      have ht : 0 < 2 * (2 ^ (n + 1) * L) := Nat.mul_pos (by decide) (Nat.mul_pos (Nat.pow_pos (by decide)) hL)
      rw [S.summe _ _ _ _ ht]
      exact mul_nonneg (pow_nonneg (le_of_lt (S.vak_pos _ _ _)) _)
        (add_nonneg one_nonneg (S.R_nonneg _ _ _ _ ht))
  -- n so wählen, dass 2·2ⁿL ≤ M ≤ 4·2ⁿL ist
  obtain ⟨n, hn1, hn2⟩ : ∃ n, 2 * (2 ^ n * L) ≤ M ∧ M ≤ 4 * (2 ^ n * L) := by
    have such : ∀ k, M ≤ 4 * (2 ^ k * L) → ∃ n, 2 * (2 ^ n * L) ≤ M ∧ M ≤ 4 * (2 ^ n * L) := by
      intro k
      induction k with
      | zero => intro h; exact ⟨0, by rw [Nat.pow_zero, Nat.one_mul]; exact hM, h⟩
      | succ k ih =>
        intro h
        by_cases h2 : M ≤ 4 * (2 ^ k * L)
        · exact ih h2
        · refine ⟨k + 1, ?_, h⟩
          rw [Nat.pow_succ, Nat.mul_comm (2 ^ k) 2, Nat.mul_assoc]
          omega
    apply such M
    have h2 : M < 2 ^ M := Nat.lt_two_pow_self
    have h3 : 2 ^ M * 1 ≤ 2 ^ M * L := Nat.mul_le_mul_left _ hL
    omega
  have ht : 0 < 2 ^ n * L := Nat.mul_pos (Nat.pow_pos (by decide)) hL
  -- das Gewicht des Zustands nach der Zeit 2ⁿL
  have h2 := le_trans (hwR _ ht) ((S.Schritt4 e hi h1 (x n) (x0 n) (le_of_lt (V n).1) (2 ^ n * L) ht
    (hk n)).1 M hn1 hn2)
  have hv := (V n).2.2.2
  -- (w^L·ε*)^(2ⁿ) ≤ ε^(2ⁿ)
  have hP := pow_nonneg (le_of_lt hsp) (2 ^ n)
  have hQ := pow_nonneg hε (2 ^ n)
  have h3 : w ^ L * dez i 2339 ≤ ε := by
    apply le_of_pow_le hε (2 ^ n) (Nat.pow_pos (by decide))
    have e1 : ∀ m : Nat, (w ^ L * dez i 2339) ^ m = (w ^ L) ^ m * dez i 2339 ^ m := by
      intro m
      induction m with
      | zero => rw [CommRing.pow_zero, CommRing.pow_zero, CommRing.pow_zero, CommRing.mul_one]
      | succ m ih =>
        rw [CommRing.pow_succ, CommRing.pow_succ (w ^ L), CommRing.pow_succ (dez i 2339), ih]
        generalize (w ^ L) ^ m = a
        generalize dez i 2339 ^ m = b
        generalize w ^ L = c
        generalize dez i 2339 = d
        clear h1 hs hs1 hsp hg hgQ V hv hP h2
        grind +ring
    rw [e1, ← pot_mal w L (2 ^ n), Nat.mul_comm L]
    have h4 := mul_le_right hP h2
    refine le_trans h4 ?_
    have h5 := mul_le_left (dez_nonneg hi 460994) hv
    have e2 : dez i 460994 * x n * dez i 2339 ^ 2 ^ n = dez i 460994 * (x n * dez i 2339 ^ 2 ^ n) := by
      rw [CommRing.mul_assoc]
    rw [e2]
    refine le_trans h5 ?_
    have e3 : dez i 460994 * (dez i 2339 * x 0 ^ 2 ^ n) = dez i 460994 * dez i 2339 * ε ^ 2 ^ n :=
      (CommRing.mul_assoc _ _ _).symm
    rw [e3]
    have h6 : dez i 460994 * dez i 2339 ≤ 1 := by
      rw [dez_eins h1]; exact dez_mul hi h1 (by decide)
    have h7 := mul_le_right hQ h6
    rwa [CommRing.one_mul] at h7
  -- mit 100000 malnehmen
  have h4 := mul_le_left (zahl_nonneg (K := K) 100000) h3
  have e4 : (OfNat.ofNat (α := K) 100000) * (w ^ L * dez i 2339) = 2339 * w ^ L := by
    show (100000 : K) * (w ^ L * (2339 * i)) = 2339 * w ^ L
    generalize w ^ L = c
    have : (100000 : K) * (c * (2339 * i)) = 2339 * c * (100000 * i) := by
      clear h1 h3 h4 hs hs1 hsp hg hgQ V hv hP h2; grind +ring
    rw [this, h1, CommRing.mul_one]
  rw [e4] at h4
  exact h4

/-- Satz 1 in Gewichten gesagt: Wiegen in dem einen Kasten alle übrigen Zustände zusammen höchstens
    1,1 % des Vakuums, so ist die Bedingung von Satz 1 erfüllt. In jedem würfelförmigen Raum mit einer
    Seite M ≥ 2L ist dann das Gewicht jedes anderen Zustands nach der Zeit L höchstens 2213/2339, also
    kleiner als 1, gleich wie groß M ist. -/
theorem Satz1_in_Gewichten (S : Zustandssumme K) (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (L : Nat)
    (hL : 0 < L) (hR : 1000 * S.R L (2 * L) (2 * L) (2 * L) ≤ 11)
    (M : Nat) (hM : 2 * L ≤ M) (w : K) (hwR : ∀ t, 0 < t → w ^ t ≤ S.R t M M M) :
    2339 * w ^ L ≤ 2213 := by
  have pos : (0 : K) < 100000 := lt_of_lt_of_le (one_pos e) (zahl_le (K := K) (by decide))
  obtain ⟨i, h1⟩ := hK (100000 : K) (fun h0 => Geordnet.nicht_selbst (0 : K) (by rwa [h0] at pos))
  have hi : 0 ≤ i := kehrwert_nonneg pos h1
  have r0 := S.R_nonneg L (2 * L) (2 * L) (2 * L) hL
  have r1 := S.R_nonneg (2 * L) (2 * L) (2 * L) (2 * L) (by omega)
  -- R ≤ 1100/100000
  have hr : S.R L (2 * L) (2 * L) (2 * L) ≤ dez i 1100 := by
    have h2 := mul_le_left (mul_nonneg (zahl_nonneg (K := K) 100) hi) hR
    have e1 : (OfNat.ofNat (α := K) 100) * i * (1000 * S.R L (2 * L) (2 * L) (2 * L)) =
        S.R L (2 * L) (2 * L) (2 * L) := by
      generalize S.R L (2 * L) (2 * L) (2 * L) = r
      have : (100 : K) * i * (1000 * r) = r * (100000 * i) := by clear h1 h2 hR hwR; grind +ring
      show (100 : K) * i * (1000 * r) = r
      rw [this, h1, CommRing.mul_one]
    have e2 : (OfNat.ofNat (α := K) 100) * i * 11 = dez i 1100 := by
      show (100 : K) * i * 11 = 1100 * i
      clear h1 h2 hR hwR; grind +ring
    rwa [e1, e2] at h2
  have hrr : S.R L (2 * L) (2 * L) (2 * L) * S.R L (2 * L) (2 * L) (2 * L) ≤ dez i 13 :=
    le_trans (le_trans (mul_le_left r0 hr) (mul_le_right (dez_nonneg hi 1100) hr)) (dez_mul hi h1 (by decide))
  -- also ist der Überschuss höchstens 2213/100000
  have h2 := Satz1 S hK e L hL (dez i 2213) (dez_nonneg hi 2213) (by
    have : (100000 : K) * dez i 2213 = 2213 := by
      show (100000 : K) * (2213 * i) = 2213
      have : (100000 : K) * (2213 * i) = 2213 * (100000 * i) := by clear h1 hR hwR hr hrr; grind +ring
      rw [this, h1, CommRing.mul_one]
    rw [this]
    have h2 := Geordnet.plus (0 : K) 1 2213 (one_pos e)
    rw [CommRing.zero_add, show (1 : K) + 2213 = 2214 by clear h2 this h1 hR hwR hr hrr; grind +ring] at h2
    exact lt_of_lt_of_le h2 (zahl_le (K := K) (by decide))) (by
    rw [S.summe L _ _ _ hL, S.summe (2 * L) _ _ _ (by omega), Nat.two_mul L, CommRing.pow_add,
      ← Nat.two_mul L]
    have hv := pow_pos e (S.vak_pos (2 * L) (2 * L) (2 * L)) L
    have h3 : S.R L (2 * L) (2 * L) (2 * L) + S.R L (2 * L) (2 * L) (2 * L) +
        S.R L (2 * L) (2 * L) (2 * L) * S.R L (2 * L) (2 * L) (2 * L) ≤ dez i 2213 := by
      have := add_le (add_le hr hr) hrr
      rwa [dez_add, dez_add] at this
    generalize S.vak (2 * L) (2 * L) (2 * L) ^ L = v at *
    generalize S.R L (2 * L) (2 * L) (2 * L) = r at *
    generalize S.R (2 * L) (2 * L) (2 * L) (2 * L) = s at *
    have h4 : 1 + (r + r + r * r) ≤ (1 + dez i 2213) * (1 + s) := by
      refine le_trans (add_le (le_refl 1) h3) ?_
      have h5 := mul_le_left (add_nonneg one_nonneg (dez_nonneg hi 2213)) (add_le (le_refl (1 : K)) r1)
      rwa [CommRing.add_zero, CommRing.mul_one] at h5
    have h6 := mul_le_left (mul_nonneg (le_of_lt hv) (le_of_lt hv)) h4
    have e3 : v * (1 + r) * (v * (1 + r)) = v * v * (1 + (r + r + r * r)) := by
      clear h1 hR hwR hr hrr h3 h4 h6 hv; grind +ring
    have e4 : (1 + dez i 2213) * (v * v * (1 + s)) = v * v * ((1 + dez i 2213) * (1 + s)) := by
      generalize dez i 2213 = d
      clear h1 hR hwR hr hrr h3 h4 h6 hv; grind +ring
    rw [e3, e4]
    exact h6) M hM w hwR
  have e5 : (100000 : K) * dez i 2213 = 2213 := by
    show (100000 : K) * (2213 * i) = 2213
    have : (100000 : K) * (2213 * i) = 2213 * (100000 * i) := by clear h1 h2 hR hwR hr hrr; grind +ring
    rw [this, h1, CommRing.mul_one]
  rwa [e5] at h2

end Zustandssumme

end

end FfgftPilot.Dok425
