/-
  Dok. 429 — Farbe als Phase: drei Zustände, acht Gluonen, drei Kopien und 2/9

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Satz 1, erster Teil, über jedem Körper mit 3 ≠ 0 und einer Zahl ω mit ω² + ω + 1 = 0: Schließen
    zwei Verschiebungen X und Z je nach drei Schritten, ist ZX = ω·XZ und lassen sie keinen Teil der
    Zustände für sich, so gibt es genau drei Zustände, und X und Z sind die Matrizen aus Dok. 410.
    Diese Matrizen lassen auch wirklich keinen Teil für sich.
  * Satz 1, zweiter Teil, über jedem kommutativen Ring mit einem solchen ω: Die Vertauscher der acht
    Produkte XᵐZⁿ sind wieder Vielfache solcher Produkte, mit Vorzahlen aus ω allein, und die Eins
    kommt nicht vor. Jede 3×3-Matrix ist, mit 3 malgenommen, eine Summe der neun Produkte; die Eins
    tritt darin genau mit der Spur auf. Die neun sind unabhängig, und was mit X und Z vertauscht, ist
    ein Vielfaches der Eins (beides, wenn aus 3x = 0 folgt x = 0).
  * Kopien, die eine Gegenphase tragen, gibt es nur in Vielfachen von drei, und in jedem.
  * Satz 2: Vertauscht ein Operator auf neun Zuständen (Farbe mal Kopie) mit den Farbschritten und mit
    einem Schritt „Farbschritt mal Kopienschritt“, so ist er c₀ + c₁S + c₂S² auf den Kopien. Ist er
    hermitesch, so ist c₀ reell und c₂ konjugiert zu c₁, das sind drei reelle Zahlen, und seine
    Werte sind c₀ + 2·Re(c₁ωᵏ). Auf drei beliebige Werte passt diese Form immer. Mit beiden
    Kopienschritten bleibt nur ein gemeinsamer Wert.
  * Satz 3: 1/12·(3 − 1/3) = 2/9, für n Stränge 1/12·(n − 1/n) = (n² − 1)/(12n). Dieselbe Zahl geben
    für jedes n die Gewichte ½·(k/n)·(1 − k/n), über k summiert.
  * Warum 2/9: Der Tausch der Stränge gibt jeder richtigen Mischung nur eine Phase, und die Summe der
    Quadrate dieser Phasen ist für jedes n derselbe Wert, bei drei Strängen (1/3)² + 0 + (1/3)².
    Getauschte Stränge und Stränge mit diesen Phasen auf einem Dreiecksgitter haben bis zur Energie 10
    auf jeder Stufe gleich viele Zustände.
  * Drei reihum gekoppelte Kreise: Die Phasen der Kopplungen zählen nur als Summe über den ganzen
    Rundgang. Wirkt die Kopplung in beide Richtungen gleich, so sind zwei Werte gleich.
    Energieunterschiede zwischen den drei Zuständen geben auf dem Rundgang null.
  * Dasselbe Drittel: Das Quadrat des Unterschieds zwischen einer Welle mit der Phase ωᵘ und einer ohne
    ist 3, 3, 0 und so fort. Für jedes n ist n/12·(1 − 1/n²) = (n² − 1)/(12n), mit C_F also C_F/6.
  * Satz 4: Drei Stränge mit zwei Querrichtungen sind dieselbe Drehung wie 1₂ ⊕ A.
  * Zwei Gruppen von Strängen zu einer zu verbinden erhöht den Zuschlag immer.
  * Die Spiegelung des Raums macht aus A den Partner B, lässt τ stehen und tauscht p und −p.

  Nicht Gegenstand des Beweises: dass die acht Produkte die Gluonen und die drei Kopien die
  Generationen sind; dass die Phasenregel gilt; die Grundenergie −1/12·hc/L einer geschlossenen
  Saite; dass die Energie mit dem Quadrat der Phase geht; dass die Unterschiede der Stränge sich auf
  einem Dreiecksgitter schließen; und dass 2/9 der Winkel der Leptonen ist.
-/
import FfgftPilot.Dok421Winkel

namespace FfgftPilot.Dok429
open Lean.Grind FfgftPilot.Determinante FfgftPilot.Dok421Winkel
set_option grind.warning false

/-! ## Satz 1: genau drei Zustände -/

section
variable {K : Type} [CommRing K]

/-- Ein Raum von Zuständen: Man kann sie zusammenzählen und mit Zahlen aus K malnehmen. -/
structure Raum (K V : Type) [CommRing K] where
  pl : V → V → V
  o : V
  ml : K → V → V
  assoz : ∀ u v w, pl (pl u v) w = pl u (pl v w)
  komm : ∀ u v, pl u v = pl v u
  pl_o : ∀ v, pl v o = v
  ml_pl : ∀ a u v, ml a (pl u v) = pl (ml a u) (ml a v)
  pl_ml : ∀ a b v, ml (a + b) v = pl (ml a v) (ml b v)
  ml_ml : ∀ a b v, ml (a * b) v = ml a (ml b v)
  eins_ml : ∀ v, ml 1 v = v
  null_ml : ∀ v, ml 0 v = o

namespace Raum
variable {V : Type} (R : Raum K V)

/-- a·o = o. -/
theorem ml_o (a : K) : R.ml a R.o = R.o := by
  rw [← R.null_ml R.o, ← R.ml_ml, CommRing.mul_zero]

/-- a·u + b·v + c·w. -/
def komb (u v w : V) (a b c : K) : V := R.pl (R.ml a u) (R.pl (R.ml b v) (R.ml c w))

/-- Zwei solche Summen werden Zahl für Zahl zusammengezählt. -/
theorem komb_pl (u v w : V) (a b c a' b' c' : K) :
    R.pl (R.komb u v w a b c) (R.komb u v w a' b' c') = R.komb u v w (a + a') (b + b') (c + c') := by
  have : Std.Associative R.pl := ⟨R.assoz⟩
  have : Std.Commutative R.pl := ⟨R.komm⟩
  simp only [komb, R.pl_ml]
  ac_rfl

/-- Ein Vielfaches einer solchen Summe. -/
theorem komb_ml (u v w : V) (r a b c : K) :
    R.ml r (R.komb u v w a b c) = R.komb u v w (r * a) (r * b) (r * c) := by
  simp only [komb, R.ml_pl, R.ml_ml]

/-- X ist linear. -/
structure Linear (X : V → V) : Prop where
  plus : ∀ u v, X (R.pl u v) = R.pl (X u) (X v)
  mal : ∀ a v, X (R.ml a v) = R.ml a (X v)

/-- Eine lineare Abbildung einer solchen Summe. -/
theorem Linear.komb {R : Raum K V} {X : V → V} (h : R.Linear X) (u v w : V) (a b c : K) :
    X (R.komb u v w a b c) = R.komb (X u) (X v) (X w) a b c := by
  simp only [Raum.komb, h.plus, h.mal]

/-- Ein Teil der Zustände, den X und Z für sich lassen: Zusammenzählen, Malnehmen und beide
    Verschiebungen führen nicht aus ihm heraus. -/
structure Teil (X Z : V → V) (U : V → Prop) : Prop where
  o : U R.o
  plus : ∀ u v, U u → U v → U (R.pl u v)
  mal : ∀ a v, U v → U (R.ml a v)
  x : ∀ v, U v → U (X v)
  z : ∀ v, U v → U (Z v)

/-- Satz 1, erster Teil. K sei ein Körper mit 3 ≠ 0 und ω² + ω + 1 = 0. Zwei Verschiebungen X und Z
    sollen je nach drei Schritten schließen, ZX = ω·XZ erfüllen und keinen Teil der Zustände für sich
    lassen; es gebe wenigstens einen Zustand außer der Null. Dann gibt es genau drei: Mit einem
    Zustand e sind e, Xe und X²e eine Basis, jeder Zustand ist auf genau eine Weise
    a·e + b·Xe + c·X²e. In dieser Basis schiebt X reihum, und Z gibt die Phasen 1, ω, ω². -/
theorem Satz1_drei_Zustaende (kehrwert : ∀ a : K, a ≠ 0 → ∃ b, a * b = 1) (h3 : (3 : K) ≠ 0)
    (w : K) (hw : w * w + w + 1 = 0) (X Z : V → V) (hX : R.Linear X) (hZ : R.Linear Z)
    (X3 : ∀ v, X (X (X v)) = v) (Z3 : ∀ v, Z (Z (Z v)) = v)
    (ZX : ∀ v, Z (X v) = R.ml w (X (Z v))) (nicht_leer : ∃ v, v ≠ R.o)
    (kein_Teil : ∀ U : V → Prop, R.Teil X Z U → (∀ v, U v → v = R.o) ∨ ∀ v, U v) :
    ∃ e, Z e = e ∧ Z (X e) = R.ml w (X e) ∧ Z (X (X e)) = R.ml (w * w) (X (X e)) ∧
      X (X (X e)) = e ∧ ∀ v, ∃ a b c, v = R.komb e (X e) (X (X e)) a b c ∧
        ∀ a' b' c', v = R.komb e (X e) (X (X e)) a' b' c' → a' = a ∧ b' = b ∧ c' = c := by
  have w3 : w * w * w = 1 := by grind +ring
  have w4 : w * (w * w) = 1 := by grind +ring
  have Xo : X R.o = R.o := by rw [← R.null_ml R.o, hX.mal, R.null_ml, R.null_ml]
  -- ein von null verschiedener Zustand mit Z e = e
  obtain ⟨e, he, Ze⟩ : ∃ e, e ≠ R.o ∧ Z e = e := by
    obtain ⟨v, hv⟩ := nicht_leer
    -- die drei Teile von v zu den Phasen 1, ω und ω²
    let p := fun b c => R.komb v (Z v) (Z (Z v)) 1 b c
    have hp : ∀ b c, Z (p b c) = R.komb v (Z v) (Z (Z v)) c 1 b := by
      intro b c
      have : Std.Associative R.pl := ⟨R.assoz⟩
      have : Std.Commutative R.pl := ⟨R.komm⟩
      show Z (R.komb v (Z v) (Z (Z v)) 1 b c) = _
      rw [hZ.komb, Z3]
      simp only [Raum.komb]
      ac_rfl
    have summe3 : R.pl (R.pl (p 1 1) (p (w * w) w)) (p w (w * w)) = R.ml 3 v := by
      show R.pl (R.pl (R.komb _ _ _ _ _ _) (R.komb _ _ _ _ _ _)) (R.komb _ _ _ _ _ _) = _
      rw [R.komb_pl, R.komb_pl, show (1 : K) + 1 + 1 = 3 by grind +ring,
        show 1 + w * w + w = 0 by grind +ring, show 1 + w + w * w = 0 by grind +ring]
      simp only [Raum.komb, R.null_ml, R.pl_o]
    have h30 : R.ml 3 v ≠ R.o := by
      intro h
      obtain ⟨b, hb⟩ := kehrwert 3 h3
      apply hv
      rw [← R.eins_ml v, ← hb, CommRing.mul_comm, R.ml_ml, h, R.ml_o]
    by_cases h0 : p 1 1 = R.o
    · by_cases h1 : p (w * w) w = R.o
      · by_cases h2 : p w (w * w) = R.o
        · exact absurd (by rw [← summe3, h0, h1, h2, R.pl_o, R.pl_o]) h30
        · -- Z p = ω²·p, also Z (X p) = X p
          refine ⟨X (p w (w * w)), fun h => h2 ?_, ?_⟩
          · rw [← X3 (p w (w * w)), h, Xo, Xo]
          · have : Z (p w (w * w)) = R.ml (w * w) (p w (w * w)) := by
              rw [hp]
              show _ = R.ml (w * w) (R.komb _ _ _ _ _ _)
              rw [R.komb_ml, CommRing.mul_one, w3, show w * w * (w * w) = w by grind +ring]
            rw [ZX, this, hX.mal, ← R.ml_ml, w4, R.eins_ml]
      · -- Z p = ω·p, also Z (X² p) = X² p
        refine ⟨X (X (p (w * w) w)), fun h => h1 ?_, ?_⟩
        · rw [← X3 (p (w * w) w), h, Xo]
        · have : Z (p (w * w) w) = R.ml w (p (w * w) w) := by
            rw [hp]
            show _ = R.ml w (R.komb _ _ _ _ _ _)
            rw [R.komb_ml, CommRing.mul_one, w4]
          rw [ZX, ZX, this, hX.mal, hX.mal, hX.mal, ← R.ml_ml, ← R.ml_ml, w3, R.eins_ml]
    · refine ⟨p 1 1, h0, ?_⟩
      rw [hp]
  have ZXe : Z (X e) = R.ml w (X e) := by rw [ZX, Ze]
  have ZXXe : Z (X (X e)) = R.ml (w * w) (X (X e)) := by rw [ZX, ZXe, hX.mal, ← R.ml_ml]
  -- Wirkung auf a·e + b·Xe + c·X²e
  let L := fun a b c => R.komb e (X e) (X (X e)) a b c
  have XL : ∀ a b c, X (L a b c) = L c a b := by
    intro a b c
    have : Std.Associative R.pl := ⟨R.assoz⟩
    have : Std.Commutative R.pl := ⟨R.komm⟩
    show X (R.komb _ _ _ a b c) = R.komb _ _ _ c a b
    rw [hX.komb, X3]
    simp only [Raum.komb]
    ac_rfl
  have ZL : ∀ a b c, Z (L a b c) = L a (w * b) (w * w * c) := by
    intro a b c
    show Z (R.komb _ _ _ a b c) = R.komb _ _ _ _ _ _
    rw [hZ.komb, Ze, ZXe, ZXXe]
    simp only [Raum.komb, ← R.ml_ml, CommRing.mul_comm]
  have eL : e = L 1 0 0 := by
    show e = R.komb _ _ _ 1 0 0
    simp only [Raum.komb, R.null_ml, R.pl_o, R.eins_ml]
  have oL : R.o = L 0 0 0 := by
    show R.o = R.komb _ _ _ 0 0 0
    simp only [Raum.komb, R.null_ml, R.pl_o]
  -- diese Summen bilden einen Teil, der für sich bleibt, also sind es alle Zustände
  have alle : ∀ v, ∃ a b c, v = L a b c := by
    rcases kein_Teil (fun v => ∃ a b c, v = L a b c)
      ⟨⟨0, 0, 0, oL⟩,
        fun u v ⟨a, b, c, h⟩ ⟨a', b', c', h'⟩ => ⟨a + a', b + b', c + c', by
          rw [h, h']; exact R.komb_pl _ _ _ _ _ _ _ _ _⟩,
        fun r v ⟨a, b, c, h⟩ => ⟨r * a, r * b, r * c, by rw [h]; exact R.komb_ml _ _ _ _ _ _ _⟩,
        fun v ⟨a, b, c, h⟩ => ⟨c, a, b, by rw [h, XL]⟩,
        fun v ⟨a, b, c, h⟩ => ⟨a, w * b, w * w * c, by rw [h, ZL]⟩⟩ with h | h
    · exact absurd (h e ⟨1, 0, 0, eL⟩) he
    · exact h
  -- a·e = o nur für a = 0
  have frei : ∀ a, R.ml a e = R.o → a = 0 := by
    intro a h
    by_cases ha : a = 0
    · exact ha
    · obtain ⟨b, hb⟩ := kehrwert a ha
      exact absurd (by rw [← R.eins_ml e, ← hb, CommRing.mul_comm, R.ml_ml, h, R.ml_o]) he
  have drei_frei : ∀ a : K, 3 * a = 0 → a = 0 := by
    intro a h
    obtain ⟨b, hb⟩ := kehrwert 3 h3
    have : a = b * (3 * a) := by rw [← CommRing.mul_assoc, CommRing.mul_comm b, hb, CommRing.one_mul]
    rw [this, h, CommRing.mul_zero]
  -- ist eine solche Summe null, so sind es alle drei Vorzahlen
  have erste : ∀ a b c, L a b c = R.o → a = 0 := by
    intro a b c h
    have h1 : Z (L a b c) = R.o := by rw [h, oL, ZL]; congr 1 <;> grind +ring
    have h2 : Z (Z (L a b c)) = R.o := by rw [h1, oL, ZL]; congr 1 <;> grind +ring
    have h4 : R.pl (R.pl (L a b c) (Z (L a b c))) (Z (Z (L a b c))) = R.ml (3 * a) e := by
      rw [ZL, ZL]
      show R.pl (R.pl (R.komb _ _ _ _ _ _) (R.komb _ _ _ _ _ _)) (R.komb _ _ _ _ _ _) = _
      rw [R.komb_pl, R.komb_pl, show a + a + a = 3 * a by grind +ring,
        show b + w * b + w * (w * b) = 0 by grind +ring,
        show c + w * w * c + w * w * (w * w * c) = 0 by grind +ring]
      simp only [Raum.komb, R.null_ml, R.pl_o]
    rw [h2, h1, h, R.pl_o, R.pl_o] at h4
    exact drei_frei a (frei _ h4.symm)
  refine ⟨e, Ze, ZXe, ZXXe, X3 e, fun v => ?_⟩
  obtain ⟨a, b, c, h⟩ := alle v
  refine ⟨a, b, c, h, fun a' b' c' h' => ?_⟩
  -- der Unterschied zweier Darstellungen ist null
  have hd : L (a' + -1 * a) (b' + -1 * b) (c' + -1 * c) = R.o := by
    have h1 : L a' b' c' = L a b c := h'.symm.trans h
    have h2 : R.pl (L a' b' c') (R.ml (-1) (L a b c)) = L (a' + -1 * a) (b' + -1 * b) (c' + -1 * c) := by
      show R.pl (R.komb _ _ _ _ _ _) (R.ml _ (R.komb _ _ _ _ _ _)) = _
      rw [R.komb_ml, R.komb_pl]
    rw [← h2, h1]
    show R.pl (R.komb _ _ _ _ _ _) (R.ml _ (R.komb _ _ _ _ _ _)) = _
    rw [R.komb_ml, R.komb_pl, oL]
    show R.komb _ _ _ _ _ _ = R.komb _ _ _ _ _ _
    congr 1 <;> grind +ring
  have hX1 : L (c' + -1 * c) (a' + -1 * a) (b' + -1 * b) = R.o := by rw [← XL, hd, Xo]
  have hX2 : L (b' + -1 * b) (c' + -1 * c) (a' + -1 * a) = R.o := by rw [← XL, hX1, Xo]
  have ha := erste _ _ _ hd
  have hb := erste _ _ _ hX2
  have hc := erste _ _ _ hX1
  refine ⟨?_, ?_, ?_⟩ <;> grind +ring

end Raum

/-- Drei Zustände mit Vorzahlen a, b, c. -/
def dreier : Raum K (K × K × K) where
  pl u v := (u.1 + v.1, u.2.1 + v.2.1, u.2.2 + v.2.2)
  o := (0, 0, 0)
  ml a v := (a * v.1, a * v.2.1, a * v.2.2)
  assoz u v w := by simp only [CommRing.add_assoc]
  komm u v := by simp only [CommRing.add_comm]
  pl_o v := by simp only [CommRing.add_zero]
  ml_pl a u v := by simp only [CommRing.left_distrib]
  pl_ml a b v := by simp only [CommRing.right_distrib]
  ml_ml a b v := by simp only [CommRing.mul_assoc]
  eins_ml v := by simp only [CommRing.one_mul]
  null_ml v := by simp only [CommRing.zero_mul]

/-- Umgekehrt lassen die Verschiebung X: (a, b, c) ↦ (c, a, b) und die Phasen Z: (a, b, c) ↦
    (a, ωb, ω²c) auf drei Zuständen keinen Teil für sich. Sie erfüllen auch alle anderen
    Voraussetzungen, der erste Teil von Satz 1 ist also nicht leer. -/
theorem Satz1_kein_Teil (kehrwert : ∀ a : K, a ≠ 0 → ∃ b, a * b = 1) (h3 : (3 : K) ≠ 0)
    (w : K) (hw : w * w + w + 1 = 0) :
    let X := fun v : K × K × K => (v.2.2, v.1, v.2.1)
    let Z := fun v : K × K × K => (v.1, w * v.2.1, w * w * v.2.2)
    (dreier (K := K)).Linear X ∧ (dreier (K := K)).Linear Z ∧ (∀ v, X (X (X v)) = v) ∧
      (∀ v, Z (Z (Z v)) = v) ∧ (∀ v, Z (X v) = dreier.ml w (X (Z v))) ∧
      ∀ U : K × K × K → Prop, dreier.Teil X Z U → (∀ v, U v → v = dreier.o) ∨ ∀ v, U v := by
  intro X Z
  refine ⟨⟨fun _ _ => rfl, fun _ _ => rfl⟩, ⟨fun u v => ?_, fun a v => ?_⟩, fun _ => rfl,
    fun v => ?_, fun v => ?_, fun U hU => ?_⟩
  · simp only [Z, dreier, Prod.mk.injEq]
    refine ⟨trivial, ?_, ?_⟩ <;> grind +ring
  · simp only [Z, dreier, Prod.mk.injEq]
    refine ⟨trivial, ?_, ?_⟩ <;> grind +ring
  · obtain ⟨a, b, c⟩ := v
    simp only [Z, Prod.mk.injEq]
    refine ⟨trivial, ?_, ?_⟩ <;> grind +ring
  · obtain ⟨a, b, c⟩ := v
    simp only [X, Z, dreier, Prod.mk.injEq]
    refine ⟨?_, trivial, ?_⟩ <;> grind +ring
  · -- enthält U einen Zustand mit erster Vorzahl a ≠ 0, so enthält U alles
    have key : ∀ a b c, a ≠ 0 → U (a, b, c) → ∀ v, U v := by
      intro a b c ha hv
      have h1 := hU.plus _ _ (hU.plus _ _ hv (hU.z _ hv)) (hU.z _ (hU.z _ hv))
      have h30 : (3 : K) * a ≠ 0 := by
        intro h
        obtain ⟨r, hr⟩ := kehrwert a ha
        exact h3 (by rw [← CommRing.mul_one (3 : K), ← hr, ← CommRing.mul_assoc, h, CommRing.zero_mul])
      obtain ⟨r, hr⟩ := kehrwert _ h30
      have h2 := hU.mal r _ h1
      have e1 : (1, 0, 0) = dreier.ml r (dreier.pl (dreier.pl (a, b, c) (Z (a, b, c)))
          (Z (Z (a, b, c)))) := by
        simp only [Z, dreier, Prod.mk.injEq]
        refine ⟨?_, ?_, ?_⟩ <;> grind +ring
      rw [← e1] at h2
      intro v
      obtain ⟨x, y, z⟩ := v
      have h4 := hU.plus _ _ (hU.plus _ _ (hU.mal x _ h2) (hU.mal y _ (hU.x _ h2)))
        (hU.mal z _ (hU.x _ (hU.x _ h2)))
      have e2 : (x, y, z) = dreier.pl (dreier.pl (dreier.ml x (1, 0, 0)) (dreier.ml y (X (1, 0, 0))))
          (dreier.ml z (X (X (1, 0, 0)))) := by
        simp only [X, dreier, Prod.mk.injEq]
        refine ⟨?_, ?_, ?_⟩ <;> grind +ring
      rw [e2]
      exact h4
    by_cases h : ∀ v, U v → v = dreier.o
    · exact Or.inl h
    · right
      obtain ⟨v, hv⟩ := Classical.not_forall.1 h
      obtain ⟨h1, h2⟩ := Classical.not_imp.1 hv
      obtain ⟨a, b, c⟩ := v
      by_cases ha : a = 0
      · by_cases hb : b = 0
        · by_cases hc : c = 0
          · subst ha hb hc; exact absurd rfl h2
          · exact key c a b hc (hU.x _ h1)
        · exact key b c a hb (hU.x _ (hU.x _ h1))
      · exact key a b c ha h1

end

/-! ## Satz 1: die Algebra der acht Produkte -/

section
variable {α : Type} [CommRing α]

/-- „3 kürzen“: Aus 3x = 0 folgt x = 0. Das gilt in den reellen und den komplexen Zahlen. -/
def Drei_kuerzbar (α : Type) [CommRing α] : Prop := ∀ x : α, 3 * x = 0 → x = 0

/-- Der Schritt XᵃZᵇ hängt nur von den Resten von a und b beim Teilen durch 3 ab. -/
theorem J_Reste (w : α) (hw : w * w + w + 1 = 0) (a b : Nat) :
    Gleich 3 (J w 3 a b) (J w 3 (a % 3) (b % 3)) := by
  intro i _ j _
  have h1 : (j + a % 3) % 3 = (j + a) % 3 := by omega
  have h2 : w ^ (b % 3 * j) = w ^ (b * j) := by
    rw [Nat.mul_comm, pot_rest (drittel w hw), Nat.mul_comm]
  simp only [J, h1, h2]

/-- Satz 1, die Regel selbst: X³ = Z³ = 1 und ZX = ω·XZ. -/
theorem Satz1_Regel (w : α) (hw : w * w + w + 1 = 0) :
    Gleich 3 (pot 3 (J w 3 1 0) 3) eins ∧ Gleich 3 (pot 3 (J w 3 0 1) 3) eins ∧
    Gleich 3 (mal 3 (J w 3 0 1) (J w 3 1 0)) (skal w (mal 3 (J w 3 1 0) (J w 3 0 1))) := by
  have hq := drittel w hw
  have h1 := J_ist_Produkt hq 3 0
  have h2 := J_ist_Produkt hq 0 3
  refine ⟨?_, ?_, ?_⟩
  · exact (mal_eins 3 _).symm.trans (h1.trans (J_eins hq).2.1)
  · exact (eins_mal 3 _).symm.trans (h2.trans (J_eins hq).2.2)
  · intro i hi j hj
    have h1 := J_mal hq 0 1 1 0 i hi j hj
    have h2 := J_mal hq 1 0 0 1 i hi j hj
    simp only [skal] at h1 h2 ⊢
    rw [h1, h2]
    grind +ring

/-- Satz 1: Die acht Produkte sind unter Vertauschern abgeschlossen. Der Vertauscher zweier von
    ihnen ist (ωˢ − ωᵗ) mal ein Produkt, das wieder zu den acht gehört, oder er ist null. Die
    Vorzahl hängt nur von ω und den Nummern ab. -/
theorem Satz1_abgeschlossen (w : α) (hw : w * w + w + 1 = 0) : ∀ m ∈ acht, ∀ l ∈ acht,
    let k := ((m.1 + l.1) % 3, (m.2 + l.2) % 3)
    Gleich 3 (vert 3 (J w 3 m.1 m.2) (J w 3 l.1 l.2))
      (skal (w ^ (m.2 * l.1) - w ^ (l.2 * m.1)) (J w 3 k.1 k.2)) ∧
    (k ∈ acht ∨ w ^ (m.2 * l.1) - w ^ (l.2 * m.1) = 0) := by
  intro m hm l hl k
  constructor
  · refine (SatzC_b_Unterschied (drittel w hw) m.1 m.2 l.1 l.2).trans ?_
    intro i hi j hj
    simp only [skal]
    rw [J_Reste w hw _ _ i hi j hj]
  · have tafel : ∀ m ∈ acht, ∀ l ∈ acht, ((m.1 + l.1) % 3, (m.2 + l.2) % 3) ∈ acht ∨
        m.2 * l.1 % 3 = l.2 * m.1 % 3 := by decide +kernel
    rcases tafel m hm l hl with h | h
    · exact Or.inl h
    · right
      have e1 := pot_rest (drittel w hw) 1 (m.2 * l.1)
      have e2 := pot_rest (drittel w hw) 1 (l.2 * m.1)
      rw [Nat.one_mul, Nat.one_mul] at e1 e2
      rw [← e1, ← e2, h]
      grind +ring

/-- Vorzahl des Produkts XᵃZᵇ in einer Matrix M: Spur(J†M). -/
def vorzahl (w : α) (M : Mat α) (a b : Nat) : α := spur 3 (mal 3 (Jd (w * w) 3 a b) M)

/-- Satz 1: Die neun Produkte geben alle 3×3-Matrizen. Für jede Matrix M ist
    3·M = Σ Spur(J†M)·J, summiert über alle neun. -/
theorem Satz1_alle (w : α) (hw : w * w + w + 1 = 0) (M : Mat α) :
    Gleich 3 (skal 3 M) (fun i j =>
      summe 3 fun a => summe 3 fun b => vorzahl w M a b * J w 3 a b i j) := by
  have h3 : ∀ i, i < 3 → i = 0 ∨ i = 1 ∨ i = 2 := by omega
  intro i hi j hj
  rcases h3 i hi with rfl | rfl | rfl <;> rcases h3 j hj with rfl | rfl | rfl <;>
    simp [skal, summe, vorzahl, spur, mal, Jd, J, CommRing.pow_zero] <;> grind +ring

/-- Die Vorzahl der Eins ist die Spur. Die acht übrigen Produkte geben also (bis auf den Faktor 3)
    genau die spurlosen Matrizen. -/
theorem Satz1_Eins_ist_Spur (w : α) (M : Mat α) : vorzahl w M 0 0 = spur 3 M := by
  simp [vorzahl, spur, summe, mal, Jd, CommRing.pow_zero]
  grind +ring

/-- Satz 1: Die neun Produkte sind linear unabhängig. Ist Σ c(a, b)·XᵃZᵇ = 0, so ist jede der neun
    Vorzahlen null; vorausgesetzt ist nur, dass man 3 kürzen darf. -/
theorem Satz1_unabhaengig (kuerzen : Drei_kuerzbar α) (w : α) (hw : w * w + w + 1 = 0)
    (c : Nat → Nat → α)
    (h : Gleich 3 (fun i j => summe 3 fun a => summe 3 fun b => c a b * J w 3 a b i j)
      (fun _ _ => 0)) : ∀ a, a < 3 → ∀ b, b < 3 → c a b = 0 := by
  have h3 : ∀ i, i < 3 → i = 0 ∨ i = 1 ∨ i = 2 := by omega
  -- in jeder der drei Schrägzeilen stehen drei der Vorzahlen
  have key : ∀ a, a < 3 → ∀ j, j < 3 → c a 0 + c a 1 * w ^ j + c a 2 * w ^ (2 * j) = 0 := by
    intro a ha j hj
    have h1 := h ((j + a) % 3) (Nat.mod_lt _ (by decide)) j hj
    rcases h3 a ha with rfl | rfl | rfl <;> rcases h3 j hj with rfl | rfl | rfl <;>
      simp [summe, J, CommRing.pow_zero] at h1 ⊢ <;> grind +ring
  intro a ha b hb
  have k0 := key a ha 0 (by decide)
  have k1 := key a ha 1 (by decide)
  have k2 := key a ha 2 (by decide)
  simp [CommRing.pow_zero] at k0 k1 k2
  have ziel : 3 * c a 0 = 0 ∧ 3 * c a 1 = 0 ∧ 3 * c a 2 = 0 := by
    clear key h h3
    generalize c a 0 = x at *
    generalize c a 1 = y at *
    generalize c a 2 = z at *
    -- jede Vorzahl, dreimal genommen, ist eine Summe der drei Gleichungen
    have e0 : 3 * x = (x + y * 1 + z * 1) + (x + y * w ^ 1 + z * w ^ 2) +
        (x + y * w ^ 2 + z * w ^ 4) := by clear k0 k1 k2; grind +ring
    have e1 : 3 * y = (x + y * 1 + z * 1) + w * w * (x + y * w ^ 1 + z * w ^ 2) +
        w * (x + y * w ^ 2 + z * w ^ 4) := by clear k0 k1 k2; grind +ring
    have e2 : 3 * z = (x + y * 1 + z * 1) + w * (x + y * w ^ 1 + z * w ^ 2) +
        w * w * (x + y * w ^ 2 + z * w ^ 4) := by clear k0 k1 k2; grind +ring
    rw [e0, e1, e2, k0, k1, k2]
    refine ⟨?_, ?_, ?_⟩ <;> grind +ring
  apply kuerzen
  rcases h3 b hb with rfl | rfl | rfl
  · exact ziel.1
  · exact ziel.2.1
  · exact ziel.2.2

/-- Was mit der Verschiebung X vertauscht, hat auf jeder Schrägzeile nur einen Wert. -/
theorem vertauscht_mit_X (w : α) (M : Mat α)
    (h : Gleich 3 (mal 3 M (J w 3 1 0)) (mal 3 (J w 3 1 0) M)) :
    M 1 1 = M 0 0 ∧ M 2 2 = M 0 0 ∧ M 2 1 = M 1 0 ∧ M 0 2 = M 1 0 ∧ M 0 1 = M 2 0 ∧
      M 1 2 = M 2 0 := by
  have e := fun i hi j hj => h i hi j hj
  have e00 := e 1 (by decide) 0 (by decide)
  have e10 := e 2 (by decide) 1 (by decide)
  have e20 := e 2 (by decide) 0 (by decide)
  have e21 := e 0 (by decide) 1 (by decide)
  have e22 := e 0 (by decide) 0 (by decide)
  have e02 := e 1 (by decide) 1 (by decide)
  simp [mal, summe, J, CommRing.pow_zero] at e00 e10 e20 e21 e22 e02
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind +ring

/-- Satz 1: Was mit X und mit Z vertauscht, ist ein Vielfaches der Eins (wenn man 3 kürzen darf). -/
theorem Satz1_nur_Zahlen (kuerzen : Drei_kuerzbar α) (w : α) (hw : w * w + w + 1 = 0) (M : Mat α)
    (hX : Gleich 3 (mal 3 M (J w 3 1 0)) (mal 3 (J w 3 1 0) M))
    (hZ : Gleich 3 (mal 3 M (J w 3 0 1)) (mal 3 (J w 3 0 1) M)) :
    Gleich 3 M (skal (M 0 0) eins) := by
  obtain ⟨x1, x2, x3, x4, x5, x6⟩ := vertauscht_mit_X w M hX
  have e10 := hZ 1 (by decide) 0 (by decide)
  have e20 := hZ 2 (by decide) 0 (by decide)
  simp [mal, summe, J, CommRing.pow_zero] at e10 e20
  have m10 : M 1 0 = 0 := kuerzen _ (by grind +ring)
  have m20 : M 2 0 = 0 := kuerzen _ (by grind +ring)
  have h3 : ∀ i, i < 3 → i = 0 ∨ i = 1 ∨ i = 2 := by omega
  intro i hi j hj
  rcases h3 i hi with rfl | rfl | rfl <;> rcases h3 j hj with rfl | rfl | rfl <;>
    simp [skal, eins] <;> grind +ring

/-- Der Farbfaktor eines Quarks, C_F = 4/3: Σ J†J über die acht Schritte ist 8·1, mit T = J/√6 also
    8/6·1. Den Faktor C_A = 3 der Gluonen gibt `Dok421Winkel.SatzC_b_CA`. -/
theorem Farbfaktor_CF (w : α) (hw : w * w + w + 1 = 0) :
    Gleich 3 (fun i j => summeL (fun l : Nat × Nat =>
      mal 3 (Jd (w * w) 3 l.1 l.2) (J w 3 l.1 l.2) i j) acht) (skal 8 eins) ∧
    Bruch.gleich (8, 6) (4, 3) = true := by
  refine ⟨?_, by decide⟩
  intro i hi j hj
  have h := fun l hl => (SatzC_b_Mass w hw l hl).1 i hi j hj
  simp only [summeL, acht]
  rw [h (0, 1) (by decide), h (0, 2) (by decide), h (1, 0) (by decide), h (1, 1) (by decide),
    h (1, 2) (by decide), h (2, 0) (by decide), h (2, 1) (by decide), h (2, 2) (by decide)]
  simp only [skal]
  generalize (eins i j : α) = x
  clear h hw
  grind +ring

/-! ## Kopien gibt es nur in Vielfachen von drei -/

/-- (ω²)ᴺ = 1 gilt genau für die Vielfachen von 3, in jedem Ring mit 3 ≠ 0. -/
theorem Gegenphase (h3 : (3 : α) ≠ 0) (w : α) (hw : w * w + w + 1 = 0) (N : Nat) :
    (w * w) ^ N = 1 ↔ N % 3 = 0 := by
  have h4 : (w * w) ^ 3 = 1 := by grind +ring
  have e := pot_rest h4 1 N
  rw [Nat.one_mul, Nat.one_mul] at e
  rw [← e]
  have hr : N % 3 = 0 ∨ N % 3 = 1 ∨ N % 3 = 2 := by omega
  constructor
  · intro h
    rcases hr with hr | hr | hr
    · exact hr
    · rw [hr] at h
      exact absurd (by clear e; grind +ring) h3
    · rw [hr] at h
      have h1 : w = 1 := by rw [← h]; clear e h h4; grind +ring
      rw [h1] at hw
      exact absurd (by rw [← hw]; grind +ring) h3
  · intro h
    rw [h, CommRing.pow_zero]

/-- Tragen N Kopien die Gegenphase ω², gibt es auf ihnen also zwei umkehrbare Schritte P und Q mit
    QP = ω²·PQ, so ist N ein Vielfaches von drei. Zu jedem Vielfachen von drei gibt es solche
    Schritte. -/
theorem Kopien (h3 : (3 : α) ≠ 0) (w : α) (hw : w * w + w + 1 = 0) (N : Nat) (hN : 0 < N) :
    Kommt_vor N (w * w) ↔ N % 3 = 0 := by
  rw [SatzC_a_genau N hN, Gegenphase h3 w hw]

/-! ## Satz 2: Was die Farbe an der Massenformel festlegt -/

/-- Operatoren auf neun Zuständen, Farbe mal Kopie: M i k j l führt von Farbe j, Kopie l zu Farbe i,
    Kopie k. -/
abbrev Mat9 (α : Type) := Nat → Nat → Nat → Nat → α

/-- Gleichheit als Operatoren auf den neun Zuständen. -/
def Gleich9 (A B : Mat9 α) : Prop :=
  ∀ i, i < 3 → ∀ k, k < 3 → ∀ j, j < 3 → ∀ l, l < 3 → A i k j l = B i k j l

def mal9 (A B : Mat9 α) : Mat9 α := fun i k j l =>
  summe 3 fun t => summe 3 fun s => A i k t s * B t s j l

/-- Farbschritt C mal Kopienschritt K. -/
def kron (C K : Mat α) : Mat9 α := fun i k j l => C i j * K k l

/-- Der Kopienschritt S vertauscht die drei Kopien reihum (Dok. 411). -/
def S : Mat α := J 1 3 1 0

/-- c₀ + c₁S + c₂S². -/
def zyklisch (c0 c1 c2 : α) : Mat α := plus (skal c0 eins) (plus (skal c1 S) (skal c2 (mal 3 S S)))

/-- Was mit einem Farbschritt vertauscht, der die Kopien stehen lässt, vertauscht mit ihm für jedes
    Paar von Kopien einzeln. -/
theorem Paar_von_Kopien (M : Mat9 α) (C : Mat α)
    (h : Gleich9 (mal9 M (kron C eins)) (mal9 (kron C eins) M)) (k l : Nat) (hk : k < 3) (hl : l < 3) :
    Gleich 3 (mal 3 (fun i j => M i k j l) C) (mal 3 C (fun i j => M i k j l)) := by
  intro i hi j hj
  have h1 := h i hi k hk j hj l hl
  have e1 : mal9 M (kron C eins) i k j l = mal 3 (fun i j => M i k j l) C i j :=
    summe_gleich 3 _ _ (fun t _ => by
      rw [summe_eines 3 l _ hl (fun s _ hs => by
        simp only [kron, eins, if_neg (fun e : l = s => hs e.symm)]; grind +ring)]
      simp only [kron, eins, if_true]
      grind +ring)
  have e2 : mal9 (kron C eins) M i k j l = mal 3 C (fun i j => M i k j l) i j :=
    summe_gleich 3 _ _ (fun t _ => by
      rw [summe_eines 3 k _ hk (fun s _ hs => by simp only [kron, eins, if_neg hs]; grind +ring)]
      simp only [kron, eins, if_true]
      grind +ring)
  rw [← e1, ← e2, h1]

/-- Ungebrochene Farbe: Was mit den beiden Farbschritten X und Z vertauscht (also erst recht, was mit
    jeder Farbdrehung vertauscht), wirkt nur auf die Kopien. -/
theorem Satz2_nur_Kopien (kuerzen : Drei_kuerzbar α) (w : α) (hw : w * w + w + 1 = 0) (M : Mat9 α)
    (hX : Gleich9 (mal9 M (kron (J w 3 1 0) eins)) (mal9 (kron (J w 3 1 0) eins) M))
    (hZ : Gleich9 (mal9 M (kron (J w 3 0 1) eins)) (mal9 (kron (J w 3 0 1) eins) M)) :
    Gleich9 M (kron eins (fun k l => M 0 k 0 l)) := by
  intro i hi k hk j hj l hl
  have h := Satz1_nur_Zahlen kuerzen w hw _ (Paar_von_Kopien M _ hX k l hk hl)
    (Paar_von_Kopien M _ hZ k l hk hl) i hi j hj
  simp only [skal] at h
  rw [h, kron, CommRing.mul_comm]

/-- Vertauscht der Operator auch mit „Farbschritt XᵃZᵇ mal Kopienschritt T“, so vertauscht sein Teil
    auf den Kopien mit T allein. -/
theorem Satz2_Kopienschritt (kuerzen : Drei_kuerzbar α) (w : α) (hw : w * w + w + 1 = 0)
    (M : Mat9 α) (T : Mat α) (a b : Nat)
    (hX : Gleich9 (mal9 M (kron (J w 3 1 0) eins)) (mal9 (kron (J w 3 1 0) eins) M))
    (hZ : Gleich9 (mal9 M (kron (J w 3 0 1) eins)) (mal9 (kron (J w 3 0 1) eins) M))
    (hp : Gleich9 (mal9 M (kron (J w 3 a b) T)) (mal9 (kron (J w 3 a b) T) M)) :
    Gleich 3 (mal 3 (fun k l => M 0 k 0 l) T) (mal 3 T (fun k l => M 0 k 0 l)) := by
  have hM := Satz2_nur_Kopien kuerzen w hw M hX hZ
  intro k hk l hl
  have hi : (0 + a) % 3 < 3 := Nat.mod_lt _ (by decide)
  have h1 := hp _ hi k hk 0 (by decide) l hl
  have e1 : mal9 M (kron (J w 3 a b) T) ((0 + a) % 3) k 0 l =
      mal 3 (fun k l => M 0 k 0 l) T k l := by
    rw [mal9, summe_eines 3 ((0 + a) % 3) _ hi (fun t ht hne => by
      rw [summe_gleich 3 _ (fun _ => 0) (fun s hs => by
        rw [hM _ hi k hk t ht s hs]
        simp only [kron, eins, if_neg hne]; grind +ring), summe_null])]
    exact summe_gleich 3 _ _ (fun s hs => by
      rw [hM _ hi k hk _ hi s hs]
      simp only [kron, eins, J, if_true, Nat.mul_zero, CommRing.pow_zero]; grind +ring)
  have e2 : mal9 (kron (J w 3 a b) T) M ((0 + a) % 3) k 0 l =
      mal 3 T (fun k l => M 0 k 0 l) k l := by
    rw [mal9, summe_eines 3 0 _ (by decide) (fun t ht hne => by
      rw [summe_gleich 3 _ (fun _ => 0) (fun s hs => by
        rw [hM t ht s hs 0 (by decide) l hl]
        simp only [kron, eins, if_neg (fun e : 0 = t => hne e.symm)]; grind +ring), summe_null])]
    exact summe_gleich 3 _ _ (fun s hs => by
      simp only [kron, J, if_true, Nat.mul_zero, CommRing.pow_zero]; grind +ring)
  rw [← e1, ← e2, h1]

/-- Satz 2: Der Operator M vertausche mit den Farbschritten (ungebrochene Farbe) und mit der
    Verschiebung um p, das ist ein Farbschritt mal der Kopienschritt S. Dann enthält er nur
    Kopienschritte: M = 1 ⊗ (c₀ + c₁S + c₂S²). -/
theorem Satz2 (kuerzen : Drei_kuerzbar α) (w : α) (hw : w * w + w + 1 = 0) (M : Mat9 α) (a b : Nat)
    (hX : Gleich9 (mal9 M (kron (J w 3 1 0) eins)) (mal9 (kron (J w 3 1 0) eins) M))
    (hZ : Gleich9 (mal9 M (kron (J w 3 0 1) eins)) (mal9 (kron (J w 3 0 1) eins) M))
    (hp : Gleich9 (mal9 M (kron (J w 3 a b) S)) (mal9 (kron (J w 3 a b) S) M)) :
    Gleich9 M (kron eins (zyklisch (M 0 0 0 0) (M 0 1 0 0) (M 0 2 0 0))) := by
  have hK := Satz2_Kopienschritt kuerzen w hw M S a b hX hZ hp
  obtain ⟨x1, x2, x3, x4, x5, x6⟩ := vertauscht_mit_X 1 _ hK
  have h3 : ∀ i, i < 3 → i = 0 ∨ i = 1 ∨ i = 2 := by omega
  intro i hi k hk j hj l hl
  rw [Satz2_nur_Kopien kuerzen w hw M hX hZ i hi k hk j hj l hl]
  simp only [kron]
  congr 1
  clear hX hZ hp hK hw
  rcases h3 k hk with rfl | rfl | rfl <;> rcases h3 l hl with rfl | rfl | rfl <;>
    simp [zyklisch, plus, skal, eins, S, mal, summe, J, CommRing.pow_zero] <;> grind +ring

/-- Verlangt man dasselbe für beide Kopienschritte, S und die Phasen Z, so wirkt der Operator als eine
    einzige Zahl: Alle drei Massen wären gleich. -/
theorem Satz2_beide_Schritte (kuerzen : Drei_kuerzbar α) (w : α) (hw : w * w + w + 1 = 0)
    (M : Mat9 α) (a b c d : Nat)
    (hX : Gleich9 (mal9 M (kron (J w 3 1 0) eins)) (mal9 (kron (J w 3 1 0) eins) M))
    (hZ : Gleich9 (mal9 M (kron (J w 3 0 1) eins)) (mal9 (kron (J w 3 0 1) eins) M))
    (h1 : Gleich9 (mal9 M (kron (J w 3 a b) (J w 3 1 0))) (mal9 (kron (J w 3 a b) (J w 3 1 0)) M))
    (h2 : Gleich9 (mal9 M (kron (J w 3 c d) (J w 3 0 1))) (mal9 (kron (J w 3 c d) (J w 3 0 1)) M)) :
    Gleich9 M (kron eins (skal (M 0 0 0 0) eins)) := by
  have hK := Satz1_nur_Zahlen kuerzen w hw _ (Satz2_Kopienschritt kuerzen w hw M _ a b hX hZ h1)
    (Satz2_Kopienschritt kuerzen w hw M _ c d hX hZ h2)
  intro i hi k hk j hj l hl
  rw [Satz2_nur_Kopien kuerzen w hw M hX hZ i hi k hk j hj l hl]
  exact congrArg (eins i j * ·) (hK k hk l hl)

/-- Die drei Werte: Zu c₀ + c₁S + c₂S² gehören die drei Wellen vₖ = (1, ω⁻ᵏ, ω⁻²ᵏ) auf den Kopien, und
    der Wert auf vₖ ist c₀ + c₁ωᵏ + c₂ω²ᵏ. -/
theorem Satz2_Werte (w : α) (hw : w * w + w + 1 = 0) (c0 c1 c2 : α) (k : Nat) (hk : k < 3) :
    ∀ i, i < 3 → summe 3 (fun j => zyklisch c0 c1 c2 i j * w ^ (2 * k * j)) =
      (c0 + c1 * w ^ k + c2 * w ^ (2 * k)) * w ^ (2 * k * i) := by
  have h3 : ∀ i, i < 3 → i = 0 ∨ i = 1 ∨ i = 2 := by omega
  intro i hi
  rcases h3 k hk with rfl | rfl | rfl <;> rcases h3 i hi with rfl | rfl | rfl <;>
    simp [zyklisch, plus, skal, eins, S, mal, summe, J, CommRing.pow_zero] <;> grind +ring

/-- Konjugieren: vertauscht mit Plus und Mal, ist seine eigene Umkehrung und macht aus ω die
    Gegenphase ω². -/
structure Konjugieren (w : α) (quer : α → α) : Prop where
  plus : ∀ x y, quer (x + y) = quer x + quer y
  mal : ∀ x y, quer (x * y) = quer x * quer y
  zweimal : ∀ x, quer (quer x) = x
  phase : quer w = w * w

/-- Hermitesche Vorzahlen: Ist M außerdem hermitesch, so ist c₀ reell und c₂ das Konjugierte von c₁.
    Übrig sind drei reelle Zahlen, c₀ und die beiden Teile von c₁. -/
theorem Satz2_drei_Zahlen (kuerzen : Drei_kuerzbar α) (w : α) (hw : w * w + w + 1 = 0)
    (quer : α → α) (M : Mat9 α) (hM : ∀ i k j l, M j l i k = quer (M i k j l)) (a b : Nat)
    (hX : Gleich9 (mal9 M (kron (J w 3 1 0) eins)) (mal9 (kron (J w 3 1 0) eins) M))
    (hZ : Gleich9 (mal9 M (kron (J w 3 0 1) eins)) (mal9 (kron (J w 3 0 1) eins) M))
    (hp : Gleich9 (mal9 M (kron (J w 3 a b) S)) (mal9 (kron (J w 3 a b) S) M)) :
    quer (M 0 0 0 0) = M 0 0 0 0 ∧ M 0 2 0 0 = quer (M 0 1 0 0) := by
  have hK := Satz2_Kopienschritt kuerzen w hw M S a b hX hZ hp
  obtain ⟨_, _, _, _, x5, _⟩ := vertauscht_mit_X 1 _ hK
  exact ⟨(hM 0 0 0 0).symm, x5.symm.trans (hM 0 1 0 0)⟩

/-- Mit c₂ = konjugiertes c₁ ist der Wert auf der k-ten Welle c₀ + z + z̄ mit z = c₁ωᵏ, also reell.
    Schreibt man c₁ = (d/2)·e^(iθ), so ist das c + d·cos(θ + k·120°), die Form aus Dok. 411. -/
theorem Satz2_Form (w : α) (quer : α → α) (h : Konjugieren w quer) (c0 c1 : α)
    (h0 : quer c0 = c0) (k : Nat) :
    c0 + c1 * w ^ k + quer c1 * w ^ (2 * k) = c0 + c1 * w ^ k + quer (c1 * w ^ k) ∧
    quer (c0 + c1 * w ^ k + quer (c1 * w ^ k)) = c0 + c1 * w ^ k + quer (c1 * w ^ k) := by
  have q1 : quer 1 = 1 := by
    have e1 : quer 1 * quer 1 = quer 1 := by rw [← h.mal, CommRing.mul_one]
    have e2 : quer (quer 1) = 1 := h.zweimal 1
    have e3 : quer (quer 1) * quer 1 = quer (quer 1) := by
      rw [← h.mal]; rw [CommRing.mul_one]
    rw [e2, CommRing.one_mul] at e3
    exact e3
  have qk : quer (w ^ k) = w ^ (2 * k) := by
    induction k with
    | zero => rw [Nat.mul_zero, CommRing.pow_zero, q1]
    | succ k ih =>
      rw [CommRing.pow_succ, h.mal, ih, h.phase, Nat.mul_succ, CommRing.pow_add]
      grind +ring
  refine ⟨by rw [h.mal, qk], ?_⟩
  rw [h.plus, h.plus, h.zweimal, h0]
  grind +ring

/-- Drei Zahlen passen auf drei beliebige Werte: Zu jeden λ₀, λ₁, λ₂ gibt es Vorzahlen, für die die
    Form (mit 3 malgenommen) genau diese Werte annimmt. Der Satz erklärt also keine Masse. -/
theorem Satz2_passt_immer (w : α) (hw : w * w + w + 1 = 0) (l0 l1 l2 : α) :
    let c0 := l0 + l1 + l2
    let c1 := l0 + w * w * l1 + w * l2
    let c2 := l0 + w * l1 + w * w * l2
    c0 + c1 * w ^ 0 + c2 * w ^ (2 * 0) = 3 * l0 ∧ c0 + c1 * w ^ 1 + c2 * w ^ (2 * 1) = 3 * l1 ∧
      c0 + c1 * w ^ 2 + c2 * w ^ (2 * 2) = 3 * l2 := by
  intro c0 c1 c2
  simp only [CommRing.pow_zero, Nat.mul_zero, c0, c1, c2]
  refine ⟨?_, ?_, ?_⟩ <;> grind +ring

/-! ## Gleich viele Generationen von Quarks und Leptonen -/

/-- Auf eine Generation von Leptonen kommen r Generationen von Quarks, mit den Hyperladungen a und b
    der linken Paare und a ± 1, b ± 1 der rechten einzelnen Zustände. Alle Summen, die sich aufheben
    müssen, sind Vielfache von 3ra + b oder von selbst null. Es gibt also für jedes r eine Lösung. -/
theorem Anomalien (r a b : α) :
    2 * a - (a + 1) - (a - 1) = 0 ∧
    r * (6 * a - 3 * (a + 1) - 3 * (a - 1)) + (2 * b - (b + 1) - (b - 1)) = 0 ∧
    r * (6 * (a * a * a) - 3 * ((a + 1) * (a + 1) * (a + 1)) - 3 * ((a - 1) * (a - 1) * (a - 1))) +
      (2 * (b * b * b) - (b + 1) * (b + 1) * (b + 1) - (b - 1) * (b - 1) * (b - 1)) =
      -6 * (3 * r * a + b) := by
  refine ⟨?_, ?_, ?_⟩ <;> grind +ring

/-- Mit 3ra + b = 0 und neutralen Neutrinos (b = −1) hat das Proton (zwei up, ein down) die Ladung
    Q = (3a + 1)/2, und das ist (r + 1)/(2r). Q = 1 gibt es nur für r = 1. -/
theorem Proton (r a b Q : α) (h1 : 3 * r * a + b = 0) (h2 : b = -1) (h3 : 2 * Q = 3 * a + 1) :
    2 * r * Q = r + 1 ∧ (Q = 1 → r = 1) := by
  have h : 2 * r * Q = r + 1 := by
    have : 2 * r * Q = r * (2 * Q) := by grind +ring
    rw [this, h3]; grind +ring
  refine ⟨h, fun hQ => ?_⟩
  rw [hQ] at h
  grind +ring

end

/-! ## Satz 3: 2/9 am Seil -/

/-- Satz 3: Drei Stränge einzeln haben −3/12, reihum verbunden −1/36, in Einheiten von hc/L. Der
    Unterschied ist 1/12·(3 − 1/3) = 8/36 = 2/9. -/
theorem Satz3 : Bruch.gleich (Bruch.mal (1, 12) (Bruch.minus (3, 1) (1, 3))) (2, 9) = true ∧
    Bruch.gleich (Bruch.minus (3, 12) (1, 36)) (8, 36) = true ∧
    Bruch.gleich (8, 36) (2, 9) = true := by decide

/-- Für n Stränge: 1/12·(n − 1/n) = (n² − 1)/(12n). -/
theorem Satz3_allgemein (n : Nat) :
    Bruch.gleich (Bruch.mal (1, 12) (Bruch.minus (n, 1) (1, n))) (n * n - 1, 12 * n) = true := by
  simp [Bruch.gleich, Bruch.mal, Bruch.minus]

/-- Σ k(n − k) über k = 0, …, m − 1, mit 6 malgenommen. -/
theorem Teilsumme (n : Int) (m : Nat) :
    6 * summe m (fun k => (k : Int) * (n - k)) = m * (m - 1) * (3 * n - 2 * m + 1) := by
  induction m with
  | zero => simp [summe]
  | succ m ih =>
    simp only [summe, Int.natCast_add, Int.natCast_one] at ih ⊢
    generalize summe m (fun k => (k : Int) * (n - k)) = x at *
    generalize (m : Int) = y at *
    grind +ring

/-- Dasselbe auf anderem Weg, für jede Zahl n von Strängen: Eine Saite, die sich beim Umlauf um den
    Bruchteil k/n verdreht, bekommt das Gewicht ½·(k/n)·(1 − k/n) = k(n − k)/(2n²). Über
    k = 0, …, n − 1 summiert ist das (n² − 1)/(12n), hier über Kreuz malgenommen. -/
theorem Satz3_Verdrehungen (n : Nat) :
    summe n (fun k => (k : Int) * (n - k)) * (12 * n) = (n * n - 1) * (2 * (n * n)) := by
  have h := Teilsumme n n
  generalize summe n (fun k => (k : Int) * (n - k)) = x at *
  generalize (n : Int) = y at *
  have : x * (12 * y) = 6 * x * (2 * y) := by grind +ring
  rw [this, h]
  grind +ring

/-- Für n = 3 tragen k = 1 und k = 2 je ½·⅓·⅔ = 1/9 bei, zusammen 2/9; eine ganze Drehung trägt nichts
    bei. Mit zwei verdrehten Ebenen (A statt τ) wären es 4/9. Rückt man um einen Strang weiter, so
    kommt 1/3 dazu: 2/9 + 1/3 = 5/9. -/
theorem Satz3_Neuntel :
    Bruch.gleich (Bruch.mal (1, 2) (Bruch.mal (1, 3) (2, 3))) (1, 9) = true ∧
    Bruch.gleich (Bruch.plus (1, 9) (1, 9)) (2, 9) = true ∧
    Bruch.gleich (Bruch.plus (2, 9) (2, 9)) (4, 9) = true ∧
    Bruch.gleich (Bruch.plus (2, 9) (1, 3)) (5, 9) = true := by decide

/-! ## Warum 2/9: der Tausch der Stränge als Drehung um 120° -/

/-- Hilfssatz: 3·Σ_{j<m}(2j + c)², ausmultipliziert. -/
theorem Quadratsumme (c : Int) (m : Nat) :
    3 * summe m (fun j => (2 * (j : Int) + c) * (2 * (j : Int) + c)) =
      2 * m * (m - 1) * (2 * m - 1) + 6 * c * m * (m - 1) + 3 * m * (c * c) := by
  induction m with
  | zero => simp [summe]
  | succ m ih =>
    simp only [summe, Int.natCast_add, Int.natCast_one] at ih ⊢
    generalize summe m (fun j => (2 * (j : Int) + c) * (2 * (j : Int) + c)) = x at *
    generalize (m : Int) = y at *
    grind +ring

/-- Mischt man n reihum getauschte Stränge richtig, so bekommt jede Mischung nur eine Phase,
    (2j + 1 − n)/(2n) Umlauf für j = 0, …, n − 1, von der Mitte aus gemessen (bei geradem n bis auf eine
    gemeinsame Phase). Die Summe der Quadrate ist (n² − 1)/(12n), hier mit
    12n² malgenommen: 3·Σ(2j + 1 − n)² = n·(n² − 1). Das ist der Wert aus Satz 3. -/
theorem Satz3_Phasen (n : Nat) :
    3 * summe n (fun j => (2 * (j : Int) + (1 - n)) * (2 * (j : Int) + (1 - n))) =
      n * (n * n - 1) := by
  rw [Quadratsumme]
  generalize (n : Int) = y
  grind +ring

/-- Drei Stränge: (1/3)² + 0 + (1/3)² = 2/9 = 8/3·1/12. Dieselben 8/3 stehen in C_F = 8/3·1/2 = 4/3. -/
theorem Satz3_drei_Phasen :
    Bruch.gleich (Bruch.plus (Bruch.quadrat (1, 3)) (Bruch.quadrat (1, 3))) (2, 9) = true ∧
    Bruch.gleich (Bruch.mal (8, 3) (1, 12)) (2, 9) = true ∧
    Bruch.gleich (Bruch.mal (8, 3) (1, 2)) (4, 3) = true := by decide

/-- Die Mischung k hat auf dem Strang j den Anteil w^(k·j). Rückt man um einen Strang weiter, so ändert
    sie sich nur um den Faktor w^k, auch beim Übergang vom letzten zum ersten Strang. -/
theorem Tausch_gibt_Phase {α : Type} [Lean.Grind.CommRing α] (w : α) (n k : Nat) (hw : w ^ n = 1) :
    (∀ j, w ^ (k * (j + 1)) = w ^ k * w ^ (k * j)) ∧ w ^ (k * n) = w ^ (k * 0) := by
  constructor
  · intro j
    rw [Nat.mul_add, Nat.mul_one, CommRing.pow_add, CommRing.mul_comm]
  · have e : ∀ m, w ^ (n * m) = 1 := by
      intro m
      induction m with
      | zero => rw [Nat.mul_zero, CommRing.pow_zero]
      | succ m ih => rw [Nat.mul_add, Nat.mul_one, CommRing.pow_add, ih, hw, CommRing.mul_one]
    rw [Nat.mul_comm, e, Nat.mul_zero, CommRing.pow_zero]

/-- Eine Liste von Anzahlen je Stufe (in Dritteln), um eine Schwingung der Höhe h erweitert. -/
def schwingung (M h : Nat) (l : List Nat) : List Nat :=
  ((List.range (M + 1)).foldl (fun (r : Array Nat) i =>
    r.push (l.getD i 0 + (if h ≤ i then r.getD (i - h) 0 else 0))) #[]).toList

/-- Reihum getauschte Stränge ohne ihren gemeinsamen Schwerpunkt: Schwingungen in allen Dritteln, die
    nicht ganz sind. -/
def getauscht (M : Nat) : List Nat :=
  ((List.range (M + 1)).filter (fun h => h % 3 != 0)).foldl (fun l h => schwingung M h l)
    (1 :: List.replicate M 0)

/-- Stränge mit den Phasen 1/3, 0, −1/3 auf dem Dreiecksgitter: Die Lage (a, b − a, −b) gibt die Stufe
    3·(½·|Lage + Phase|² − 1/9) = 3(a² − ab + b²) + a + b, dazu zwei Sorten ganzer Schwingungen. -/
def gedreht3 (M g : Nat) : List Nat :=
  let p : List Int := (List.range (2 * g + 1)).map (fun i : Nat => (i : Int) - g)
  let e := p.flatMap (fun a => p.map (fun b => 3 * (a * a - a * b + b * b) + a + b))
  let l := (List.range (M + 1)).map (fun i : Nat => e.count (i : Int))
  ((List.range (M / 3)).foldl (fun l h => schwingung M (3 * (h + 1)) (schwingung M (3 * (h + 1)) l)) l)

/-- Beide Beschreibungen haben auf allen Stufen bis zur Energie 10 gleich viele Zustände. Die Lagen
    sind dafür bis ±5 gezählt. -/
theorem gleiche_Stufen : getauscht 30 = gedreht3 30 5 := by decide +kernel

/-! ## Drei reihum gekoppelte Kreise -/

/-- Die Determinante von x·1 − K für drei reihum gekoppelte gleiche Kreise, x vom gemeinsamen Wert aus
    gezählt. Vorwärts stehen die Kopplungen g·a, g·b, g·c, rückwärts g·a', g·b', g·c' mit den
    Kehrwerten a', b', c'. In die Werte gehen die drei Phasen nur über das Produkt a·b·c und dessen
    Kehrwert ein, also nur über den ganzen Rundgang. -/
theorem nur_der_Rundgang {α : Type} [Lean.Grind.CommRing α] (x g a b c a' b' c' : α)
    (ha : a * a' = 1) (hb : b * b' = 1) (hc : c * c' = 1) :
    x * (x * x - (-(g * b')) * (-(g * b)))
      - (-(g * a')) * ((-(g * a)) * x - (-(g * b')) * (-(g * c')))
      + (-(g * c)) * ((-(g * a)) * (-(g * b)) - x * (-(g * c'))) =
    x ^ 3 - 3 * g ^ 2 * x - g ^ 3 * (a * b * c + a' * b' * c') := by
  have e : x * (x * x - (-(g * b')) * (-(g * b)))
      - (-(g * a')) * ((-(g * a)) * x - (-(g * b')) * (-(g * c')))
      + (-(g * c)) * ((-(g * a)) * (-(g * b)) - x * (-(g * c'))) =
      x ^ 3 - g ^ 2 * x * (a * a' + b * b' + c * c') - g ^ 3 * (a * b * c + a' * b' * c') := by
    clear ha hb hc; grind +ring
  rw [e, ha, hb, hc]; clear e ha hb hc; grind +ring

/-- Wirkt die Kopplung in beide Richtungen gleich (Rundgang 1), so sind zwei der drei Werte gleich:
    x³ − 3g²x − 2g³ = (x + g)²(x − 2g). Elektron und Myon wären dann gleich schwer. -/
theorem gewoehnliche_Kopplung {α : Type} [Lean.Grind.CommRing α] (x g : α) :
    x ^ 3 - 3 * g ^ 2 * x - g ^ 3 * 2 = (x + g) ^ 2 * (x - 2 * g) := by grind +ring

/-- Energieunterschiede zwischen drei Zuständen heben sich auf dem Rundgang auf. Ein Zuschlag d, der
    bei jedem Schritt gleich dazukommt, bleibt dreifach stehen. -/
theorem Unterschiede_heben_sich_auf (e0 e1 e2 d : Int) :
    (e1 - e0) + (e2 - e1) + (e0 - e2) = 0 ∧
    (e1 - e0 + d) + (e2 - e1 + d) + (e0 - e2 + d) = 3 * d := by omega

/-! ## Dasselbe Drittel bei Strängen und Gluonen; die Spiegelung des Raums -/

/-- Das Quadrat des Unterschieds zwischen einer Welle mit der Phase ωᵘ und einer ohne, also
    (1 − ωᵘ)(1 − ω²ᵘ): Nach u Umläufen ist es 3, und 0, wenn u durch drei teilbar ist. -/
theorem Umlauf_Quadrat {α : Type} [Lean.Grind.CommRing α] (w : α) (hw : w * w + w + 1 = 0) (m : Nat) :
    (1 - w ^ (3 * m)) * (1 - (w ^ 2) ^ (3 * m)) = 0 ∧
    (1 - w ^ (3 * m + 1)) * (1 - (w ^ 2) ^ (3 * m + 1)) = 3 ∧
    (1 - w ^ (3 * m + 2)) * (1 - (w ^ 2) ^ (3 * m + 2)) = 3 := by
  have h3 : w ^ 3 = 1 := by grind +ring
  have h6 : (w ^ 2) ^ 3 = 1 := by grind +ring
  have e : ∀ x : α, x ^ 3 = 1 → ∀ k : Nat, x ^ (3 * k) = 1 := by
    intro x hx k
    induction k with
    | zero => rw [Nat.mul_zero, CommRing.pow_zero]
    | succ k ih => rw [Nat.mul_add, Nat.mul_one, CommRing.pow_add, ih, hx, CommRing.mul_one]
  have a := e w h3 m
  have b := e (w ^ 2) h6 m
  refine ⟨?_, ?_, ?_⟩
  · rw [a, b]; grind +ring
  · rw [CommRing.pow_add, CommRing.pow_add, a, b]; clear a b e; grind +ring
  · rw [CommRing.pow_add, CommRing.pow_add, a, b]; clear a b e; grind +ring

/-- Für jede Zahl n von Strängen oder Farben, mit C_A = n und C_F = (n² − 1)/(2n):
    C_A/12·(1 − 1/n²) = (n² − 1)/(12n) = C_F/6. Kreuzweise malgenommen. -/
theorem Zuschlag_und_Farbstaerke (n : Int) :
    (n * (n * n - 1)) * (12 * n) = (n * n - 1) * (12 * (n * n)) ∧
    (n * n - 1) * ((2 * n) * 6) = (n * n - 1) * (12 * n) := by
  constructor <;> grind +ring

/-- Verbinden kostet immer: Für S(n) = (n² − 1)/(12n) ist S(a+b) − S(a) − S(b) = (a² + ab + b²)/(12ab(a+b)),
    mit 12ab(a+b) malgenommen, und der Zähler ist für a, b > 0 positiv. -/
theorem Verbinden_kostet (a b : Int) (ha : 0 < a) (hb : 0 < b) :
    ((a + b) * (a + b) - 1) * (a * b) - (a * a - 1) * (b * (a + b)) - (b * b - 1) * (a * (a + b)) =
      a * a + a * b + b * b ∧ 0 < a * a + a * b + b * b := by
  refine ⟨by clear ha hb; grind +ring, ?_⟩
  have h1 := Int.mul_pos ha ha
  have h2 := Int.mul_pos ha hb
  have h3 := Int.mul_pos hb hb
  omega

/-- Zeile mal Spalte für 4×4-Matrizen aus ganzen Zahlen. -/
def mal4 (a b : List (List Int)) : List (List Int) :=
  a.map (fun z => (List.range 4).map (fun j => ((List.range 4).map (fun k => z.getD k 0 * (b.getD k []).getD j 0)).sum))

/-- Matrix mal Spalte. -/
def mit4 (a : List (List Int)) (v : List Int) : List Int :=
  a.map (fun z => ((List.range 4).map (fun k => z.getD k 0 * v.getD k 0)).sum)

/-- Spiegelung von x₁, x₂, x₃ bei festem x₄. Die Reihenfolge ist hier x₄, x₁, x₂, x₃. -/
def Spiegel : List (List Int) := [[1,0,0,0],[0,-1,0,0],[0,0,-1,0],[0,0,0,-1]]
/-- Das Doppelte der Dreiheit A, Multiplikation von rechts mit (−1, −1, −1, −1)/2. -/
def zweiA : List (List Int) := [[-1,1,1,1],[-1,-1,-1,1],[-1,1,-1,-1],[-1,-1,1,-1]]
/-- Das Doppelte des Partners B. -/
def zweiB : List (List Int) := [[-1,-1,-1,-1],[1,-1,-1,1],[1,1,-1,-1],[1,-1,1,-1]]

/-- Die Spiegelung des Raums macht aus A den Partner B, lässt die Vertauschung AB = τ stehen und führt
    p = (1; −1/3, −1/3, −1/3) in −p über, bis auf den Gittervektor (2; 0, 0, 0). Die letzte Zeile rechnet mit 3p. -/
theorem Spiegelung_des_Raums :
    mal4 (mal4 Spiegel zweiA) Spiegel = zweiB ∧ zweiA ≠ zweiB ∧
    mal4 zweiA zweiB = [[4,0,0,0],[0,0,4,0],[0,0,0,4],[0,4,0,0]] ∧
    mal4 (mal4 Spiegel (mal4 zweiA zweiB)) Spiegel = mal4 zweiA zweiB ∧
    mit4 Spiegel [3,-1,-1,-1] = List.zipWith (· + ·) [-3,1,1,1] [6,0,0,0] := by decide

/-! ## Satz 4: Drei Stränge mit zwei Querrichtungen und die Dreiheit A -/

/-- Zeile mal Spalte für 6×6-Matrizen aus ganzen Zahlen. -/
def mal6 (a b : List (List Int)) : List (List Int) :=
  a.map (fun z => (List.range 6).map (fun j => ((List.range 6).map (fun k => z.getD k 0 * (b.getD k []).getD j 0)).sum))

/-- Das k-Fache der Einheitsmatrix. -/
def eins6 (k : Int) : List (List Int) :=
  (List.range 6).map (fun i => (List.range 6).map (fun j => if i = j then k else 0))

/-- P ⊕ P: drei Stränge reihum vertauscht, in zwei Querrichtungen. -/
def PplusP : List (List Int) := [[0,0,1,0,0,0],[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,0,0,0,1],[0,0,0,1,0,0],[0,0,0,0,1,0]]
/-- Das Doppelte von 1₂ ⊕ A, mit der Matrix `zweiA` im unteren Block. -/
def zweiEinsA : List (List Int) := [[2,0,0,0,0,0],[0,2,0,0,0,0]] ++ zweiA.map ([0,0] ++ ·)
/-- Die Umrechnung M der Koordinaten und das Sechsfache ihrer Umkehrung. -/
def umM : List (List Int) := [[1,1,1,0,0,0],[0,0,0,1,1,1],[-1,0,1,-1,0,1],[-1,1,0,0,1,-1],[0,0,0,-1,1,0],[0,1,-1,0,0,0]]
def umN : List (List Int) := [[2,0,-2,-2,2,0],[2,0,1,1,-1,3],[2,0,1,1,-1,-3],[0,2,-1,1,-3,-1],[0,2,-1,1,3,-1],[0,2,2,-2,0,2]]

/-- Satz 4: M·(P ⊕ P) = (1₂ ⊕ A)·M, und M ist umkehrbar. Beide sind also dieselbe Drehung in
    verschiedenen Koordinaten, und damit auch alle ihre Potenzen. -/
theorem Straenge_und_A :
    mal6 (mal6 (eins6 2) umM) PplusP = mal6 zweiEinsA umM ∧
    mal6 umM umN = eins6 6 ∧ mal6 umN umM = eins6 6 := by decide

end FfgftPilot.Dok429
