/-
  Hilfsmodul: n×n-Matrizen und ihre Determinante über jedem kommutativen Ring

  Die Module Dok421Winkel, Dok429 und Dok424 rechnen mit Matrizen über einem beliebigen kommutativen
  Ring (`Lean.Grind.CommRing`), also auch über den reellen und den komplexen Zahlen.

  Bewiesen (im Lean-Prüfkern, ohne Mathlib), für jede Größe n:
  * Malnehmen ist assoziativ, und unter der Spur darf man zwei Faktoren vertauschen.
  * Die Determinante, erklärt durch Entwickeln nach Spalten, ist in jeder Zeile linear und wechselt
    beim Tausch zweier Nachbarzeilen das Vorzeichen. Sie ist bis auf einen Faktor die einzige
    solche Zahl. Daraus folgt der Produktsatz det(AB) = det A · det B, dazu det(c·A) = cⁿ·det A und
    det 1 = 1.

  Nicht Gegenstand des Beweises: etwas aus der FFGFT; hier steht nur bekannte Mathematik.
-/

namespace FfgftPilot.Determinante
open Lean.Grind
set_option grind.warning false

section
variable {α : Type} [CommRing α]

/-! ## Endliche Summen und n×n-Matrizen -/

/-- f 0 + f 1 + … + f (n − 1). -/
def summe : Nat → (Nat → α) → α
  | 0, _ => 0
  | n + 1, f => summe n f + f n

/-- Gleiche Glieder geben gleiche Summen. -/
theorem summe_gleich (n : Nat) (f g : Nat → α) (h : ∀ i, i < n → f i = g i) :
    summe n f = summe n g := by
  induction n with
  | zero => rfl
  | succ n ih => rw [summe, summe, ih (fun i hi => h i (by omega)), h n (by omega)]

/-- Eine Summe aus Nullen ist null. -/
theorem summe_null (n : Nat) : summe n (fun _ => (0 : α)) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [summe, ih]; grind +ring

/-- Σ(f + g) = Σf + Σg. -/
theorem summe_plus (n : Nat) (f g : Nat → α) :
    summe n (fun i => f i + g i) = summe n f + summe n g := by
  induction n with
  | zero => simp only [summe]; grind +ring
  | succ n ih => simp only [summe, ih]; grind +ring

/-- Σ(c·f) = c·Σf. -/
theorem summe_mal (n : Nat) (c : α) (f : Nat → α) :
    summe n (fun i => c * f i) = c * summe n f := by
  induction n with
  | zero => simp only [summe]; grind +ring
  | succ n ih => simp only [summe, ih]; grind +ring

/-- Die Reihenfolge zweier Summen ist gleichgültig. -/
theorem summe_tausch (n m : Nat) (f : Nat → Nat → α) :
    summe n (fun i => summe m (fun j => f i j)) = summe m (fun j => summe n (fun i => f i j)) := by
  induction n with
  | zero => simp only [summe]; rw [summe_null]
  | succ n ih => simp only [summe, ih]; rw [← summe_plus]

/-- Ist nur ein Glied von null verschieden, so ist die Summe dieses Glied. -/
theorem summe_eines (n k : Nat) (f : Nat → α) (hk : k < n) (h : ∀ i, i < n → i ≠ k → f i = 0) :
    summe n f = f k := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [summe]
    by_cases hkn : k = n
    · subst hkn
      rw [summe_gleich k f (fun _ => 0) (fun i hi => h i (by omega) (by omega)), summe_null]
      grind +ring
    · rw [ih (by omega) (fun i hi => h i (by omega)), h n (by omega) (by omega)]
      grind +ring

/-- Σ(f − g) = Σf − Σg. -/
theorem summe_minus (n : Nat) (f g : Nat → α) :
    summe n (fun i => f i - g i) = summe n f - summe n g := by
  induction n with
  | zero => simp only [summe]; grind +ring
  | succ n ih => simp only [summe, ih]; grind +ring

/-- Eine Summe über alle Stellen ändert sich beim Umordnen nicht: g ordnet um, h ordnet zurück. -/
theorem summe_umordnen (n : Nat) (f : Nat → α) (g h : Nat → Nat)
    (hg : ∀ a, a < n → g a < n ∧ h (g a) = a) (hh : ∀ s, s < n → h s < n ∧ g (h s) = s) :
    summe n (fun a => f (g a)) = summe n f := by
  have h1 : summe n (fun a => f (g a)) =
      summe n (fun a => summe n (fun s => if s = g a then f s else 0)) :=
    summe_gleich n _ _ (fun a ha => by
      rw [summe_eines n (g a) _ (hg a ha).1 (fun s _ hs => by simp only [if_neg hs])]
      simp only [if_true])
  have h2 : summe n f = summe n (fun s => summe n (fun a => if s = g a then f s else 0)) :=
    summe_gleich n _ _ (fun s hs => by
      rw [summe_eines n (h s) _ (hh s hs).1 (fun a ha hne => by
        have : ¬ s = g a := fun h' => hne (by rw [h', (hg a ha).2])
        simp only [if_neg this])]
      simp only [(hh s hs).2, if_true])
  rw [h1, h2, summe_tausch]

/-- 1 + 1 + … + 1, n-mal. -/
def zahl (n : Nat) : α := summe n (fun _ => 1)

/-- Eine Summe aus n gleichen Gliedern. -/
theorem summe_fest (n : Nat) (c : α) : summe n (fun _ => c) = zahl n * c := by
  unfold zahl
  rw [CommRing.mul_comm, ← summe_mal]
  exact summe_gleich n _ _ (fun _ _ => (CommRing.mul_one c).symm)

/-- Eine Matrix ist eine Tabelle von Einträgen M i j, gezählt ab null. Für eine n×n-Matrix zählen
    nur die Einträge mit i, j < n. -/
abbrev Mat (α : Type) := Nat → Nat → α

/-- Gleichheit als n×n-Matrizen. -/
def Gleich (n : Nat) (A B : Mat α) : Prop := ∀ i, i < n → ∀ j, j < n → A i j = B i j

def mal (n : Nat) (A B : Mat α) : Mat α := fun i j => summe n (fun t => A i t * B t j)
/-- Die Eins; zugleich ist `eins k` der Zeilenvektor mit einer 1 an der Stelle k. -/
def eins : Mat α := fun k j => if j = k then 1 else 0
def skal (c : α) (A : Mat α) : Mat α := fun i j => c * A i j
def plus (A B : Mat α) : Mat α := fun i j => A i j + B i j
def minus (A B : Mat α) : Mat α := fun i j => A i j - B i j
def spur (n : Nat) (A : Mat α) : α := summe n (fun i => A i i)

omit [CommRing α] in
/-- Jede Matrix ist sich selbst gleich. -/
theorem Gleich.rfl' (n : Nat) (A : Mat α) : Gleich n A A := fun _ _ _ _ => rfl
omit [CommRing α] in
/-- Aus A = B folgt B = A. -/
theorem Gleich.symm {n : Nat} {A B : Mat α} (h : Gleich n A B) : Gleich n B A :=
  fun i hi j hj => (h i hi j hj).symm
omit [CommRing α] in
/-- Aus A = B und B = C folgt A = C. -/
theorem Gleich.trans {n : Nat} {A B C : Mat α} (h1 : Gleich n A B) (h2 : Gleich n B C) :
    Gleich n A C := fun i hi j hj => (h1 i hi j hj).trans (h2 i hi j hj)

/-- Gleiche Faktoren geben gleiche Produkte. -/
theorem mal_gleich {n : Nat} {A A' B B' : Mat α} (hA : Gleich n A A') (hB : Gleich n B B') :
    Gleich n (mal n A B) (mal n A' B') := fun i hi j hj =>
  summe_gleich n _ _ (fun t ht => by rw [hA i hi t ht, hB t ht j hj])

/-- (AB)C = A(BC). -/
theorem mal_assoz (n : Nat) (A B C : Mat α) : mal n (mal n A B) C = mal n A (mal n B C) := by
  funext i j
  have h1 : mal n (mal n A B) C i j =
      summe n (fun t => summe n (fun s => A i s * B s t * C t j)) :=
    summe_gleich n _ _ (fun t _ => by
      rw [CommRing.mul_comm, mal, ← summe_mal]
      exact summe_gleich n _ _ (fun s _ => CommRing.mul_comm _ _))
  have h2 : mal n A (mal n B C) i j =
      summe n (fun s => summe n (fun t => A i s * B s t * C t j)) :=
    summe_gleich n _ _ (fun s _ => by
      rw [mal, ← summe_mal]
      exact summe_gleich n _ _ (fun t _ => (CommRing.mul_assoc _ _ _).symm))
  rw [h1, h2, summe_tausch]

/-- 1·A = A. -/
theorem eins_mal (n : Nat) (A : Mat α) : Gleich n (mal n eins A) A := by
  intro i hi j hj
  rw [mal, summe_eines n i _ hi (fun t _ ht => by simp only [eins, if_neg ht]; grind +ring)]
  simp only [eins, if_true]
  grind +ring

/-- A·1 = A. -/
theorem mal_eins (n : Nat) (A : Mat α) : Gleich n (mal n A eins) A := by
  intro i hi j hj
  rw [mal, summe_eines n j _ hj (fun t _ ht => by
    simp only [eins, if_neg (fun h : j = t => ht h.symm)]; grind +ring)]
  simp only [eins, if_true]
  grind +ring

/-- Unter der Spur darf man zwei Faktoren vertauschen. -/
theorem spur_tausch (n : Nat) (A B : Mat α) : spur n (mal n A B) = spur n (mal n B A) := by
  unfold spur mal
  rw [summe_tausch]
  exact summe_gleich n _ _ (fun t _ => summe_gleich n _ _ (fun i _ => CommRing.mul_comm _ _))

/-- Gleiche Matrizen haben gleiche Spur. -/
theorem spur_gleich {n : Nat} {A B : Mat α} (h : Gleich n A B) : spur n A = spur n B :=
  summe_gleich n _ _ (fun i hi => h i hi i hi)

/-! ## Die Determinante beliebiger Größe

  Eine Matrix wird als Liste ihrer Zeilen gelesen. Entwickelt wird nach der ersten Spalte, danach
  nach der zweiten und so weiter. -/

/-- Entwickeln nach der Spalte k: Die Zeilen in `nach` tragen der Reihe nach mit wechselndem
    Vorzeichen bei, jede mit ihrem Eintrag in der Spalte k mal f der übrigen Zeilen. -/
def entwickeln (f : List (Nat → α) → α) (k : Nat) : List (Nat → α) → List (Nat → α) → α
  | _, [] => 0
  | vor, v :: nach => v k * f (vor ++ nach) - entwickeln f k (vor ++ [v]) nach

/-- Determinante von m Zeilen, gelesen in den Spalten k, …, k + m − 1. -/
def det : Nat → Nat → List (Nat → α) → α
  | 0, _, [] => 1
  | 0, _, _ :: _ => 0
  | m + 1, k, l => entwickeln (det m (k + 1)) k [] l

/-- Die Zeilen k, …, k + m − 1 einer Matrix. -/
def zeilen (A : Mat α) (k : Nat) : Nat → List (Nat → α)
  | 0 => []
  | m + 1 => A k :: zeilen A (k + 1) m

/-- Determinante einer n×n-Matrix. -/
def Det (n : Nat) (A : Mat α) : α := det n 0 (zeilen A 0 n)

/-- Für n = 1, 2 und 3 sind es die bekannten Formeln. -/
theorem Det_klein (A : Mat α) :
    Det 1 A = A 0 0 ∧ Det 2 A = A 0 0 * A 1 1 - A 0 1 * A 1 0 ∧
    Det 3 A = A 0 0 * (A 1 1 * A 2 2 - A 1 2 * A 2 1) - A 0 1 * (A 1 0 * A 2 2 - A 1 2 * A 2 0) +
      A 0 2 * (A 1 0 * A 2 1 - A 1 1 * A 2 0) := by
  refine ⟨?_, ?_, ?_⟩ <;>
    simp only [Det, zeilen, det, entwickeln, List.nil_append, List.cons_append] <;> grind +ring

/-- Eine Zahl zu einer Liste von Zeilen, die in jeder Zeile linear ist und null wird, wenn zwei
    Nachbarzeilen gleich sind. -/
structure Wechselnd (F : List (Nat → α) → α) : Prop where
  plus : ∀ (a b : List (Nat → α)) (u w : Nat → α),
    F (a ++ (fun j => u j + w j) :: b) = F (a ++ u :: b) + F (a ++ w :: b)
  mal : ∀ (a b : List (Nat → α)) (c : α) (u : Nat → α),
    F (a ++ (fun j => c * u j) :: b) = c * F (a ++ u :: b)
  gleich : ∀ (a b : List (Nat → α)) (u : Nat → α), F (a ++ u :: u :: b) = 0

/-! Die folgenden Sätze zeigen Schritt für Schritt: Hat f diese Eigenschaft, so hat sie auch das
  Entwickeln nach einer Spalte. -/

/-- Linear in den schon übergangenen Zeilen: Summen. -/
theorem entwickeln_vor_plus {f : List (Nat → α) → α} (hf : Wechselnd f) (k : Nat)
    (a b : List (Nat → α)) (u w : Nat → α) (nach : List (Nat → α)) :
    entwickeln f k (a ++ (fun j => u j + w j) :: b) nach =
      entwickeln f k (a ++ u :: b) nach + entwickeln f k (a ++ w :: b) nach := by
  induction nach generalizing b with
  | nil => simp only [entwickeln]; grind +ring
  | cons v nach ih =>
    simp only [entwickeln, List.append_assoc, List.cons_append] at ih ⊢
    rw [hf.plus, ih]; grind +ring

/-- Linear in den schon übergangenen Zeilen: Vielfache. -/
theorem entwickeln_vor_mal {f : List (Nat → α) → α} (hf : Wechselnd f) (k : Nat)
    (a b : List (Nat → α)) (c : α) (u : Nat → α) (nach : List (Nat → α)) :
    entwickeln f k (a ++ (fun j => c * u j) :: b) nach =
      c * entwickeln f k (a ++ u :: b) nach := by
  induction nach generalizing b with
  | nil => simp only [entwickeln]; grind +ring
  | cons v nach ih =>
    simp only [entwickeln, List.append_assoc, List.cons_append] at ih ⊢
    rw [hf.mal, ih]; grind +ring

/-- Zwei gleiche Nachbarn unter den übergangenen Zeilen geben null. -/
theorem entwickeln_vor_gleich {f : List (Nat → α) → α} (hf : Wechselnd f) (k : Nat)
    (a b : List (Nat → α)) (u : Nat → α) (nach : List (Nat → α)) :
    entwickeln f k (a ++ u :: u :: b) nach = 0 := by
  induction nach generalizing b with
  | nil => rfl
  | cons v nach ih =>
    simp only [entwickeln, List.append_assoc, List.cons_append] at ih ⊢
    rw [hf.gleich, ih]; grind +ring

/-- Das Entwickeln nach einer Spalte erhält die Eigenschaft. -/
theorem entwickeln_wechselnd {f : List (Nat → α) → α} (hf : Wechselnd f) (k : Nat)
    (vor : List (Nat → α)) : Wechselnd (entwickeln f k vor) := by
  constructor
  · intro a b u w
    induction a generalizing vor with
    | nil =>
      simp only [entwickeln, List.nil_append]
      rw [entwickeln_vor_plus hf k vor [] u w b]; grind +ring
    | cons x a ih =>
      simp only [entwickeln, List.cons_append]
      rw [ih, ← List.append_assoc, hf.plus]
      simp only [List.append_assoc]; grind +ring
  · intro a b c u
    induction a generalizing vor with
    | nil =>
      simp only [entwickeln, List.nil_append]
      rw [entwickeln_vor_mal hf k vor [] c u b]; grind +ring
    | cons x a ih =>
      simp only [entwickeln, List.cons_append]
      rw [ih, ← List.append_assoc, hf.mal]
      simp only [List.append_assoc]; grind +ring
  · intro a b u
    induction a generalizing vor with
    | nil =>
      have h := entwickeln_vor_gleich hf k vor [] u b
      simp only [entwickeln, List.append_assoc, List.cons_append, List.nil_append] at h ⊢
      rw [h]; grind +ring
    | cons x a ih =>
      simp only [entwickeln, List.cons_append]
      rw [ih, ← List.append_assoc, hf.gleich]; grind +ring

/-- Die Determinante ist in jeder Zeile linear und bei zwei gleichen Nachbarzeilen null. -/
theorem det_wechselnd (m k : Nat) : Wechselnd (det (α := α) m k) := by
  induction m generalizing k with
  | zero =>
    constructor
    · intro a b u w; cases a <;> simp only [det, List.nil_append, List.cons_append] <;> grind +ring
    · intro a b c u; cases a <;> simp only [det, List.nil_append, List.cons_append] <;> grind +ring
    · intro a b u; cases a <;> simp only [det, List.nil_append, List.cons_append]
  | succ m ih => exact entwickeln_wechselnd (ih (k + 1)) k []

/-- (−1)ⁿ. -/
def vz : Nat → α
  | 0 => 1
  | n + 1 => -vz n

/-- Eine feste erste Zeile ändert an der Eigenschaft nichts. -/
theorem Wechselnd.unter {F : List (Nat → α) → α} (hF : Wechselnd F) (x : Nat → α) :
    Wechselnd (fun l => F (x :: l)) :=
  ⟨fun a b u w => hF.plus (x :: a) b u w, fun a b c u => hF.mal (x :: a) b c u,
    fun a b u => hF.gleich (x :: a) b u⟩

/-- Tauscht man zwei Nachbarzeilen, so wechselt das Vorzeichen. -/
theorem Wechselnd.tausch {F : List (Nat → α) → α} (hF : Wechselnd F) (a b : List (Nat → α))
    (u w : Nat → α) : F (a ++ u :: w :: b) = -F (a ++ w :: u :: b) := by
  have h0 := hF.gleich a b (fun j => u j + w j)
  have h1 := hF.plus a ((fun j => u j + w j) :: b) u w
  have h2 := hF.plus (a ++ [u]) b u w
  have h3 := hF.plus (a ++ [w]) b u w
  have h4 := hF.gleich a b u
  have h5 := hF.gleich a b w
  simp only [List.append_assoc, List.cons_append, List.nil_append] at h2 h3
  rw [h1, h2, h3, h4, h5] at h0
  grind +ring

/-- Holt man die Zeile x nach vorn, so entsteht für jede übersprungene Zeile ein Vorzeichen. -/
theorem Wechselnd.nach_vorn {F : List (Nat → α) → α} (hF : Wechselnd F) (a b : List (Nat → α))
    (x : Nat → α) : F (a ++ x :: b) = vz a.length * F (x :: (a ++ b)) := by
  induction a generalizing F with
  | nil => simp only [List.nil_append, List.length_nil, vz]; grind +ring
  | cons y a ih =>
    have h1 := ih (hF.unter y)
    have h2 := hF.tausch [] (a ++ b) y x
    simp only [List.nil_append] at h2
    simp only [List.cons_append, List.length_cons, vz] at h1 ⊢
    rw [h1, h2]; grind +ring

/-- Dieselbe Zeile, in der Spalte k durch null ersetzt. -/
def rest (k : Nat) (v : Nat → α) : Nat → α := fun j => if j = k then 0 else v j

/-- Eine Zeile ist ihr Eintrag in der Spalte k mal `eins k` plus der Rest. -/
theorem zerlegt (k : Nat) (v : Nat → α) : v = fun j => v k * eins k j + rest k v j := by
  funext j
  by_cases h : j = k
  · subst h; simp only [eins, rest, if_true]; grind +ring
  · simp only [eins, rest, if_neg h]; grind +ring

/-- Entsprechend zerfällt die Zahl zu einer Liste von Zeilen. -/
theorem Wechselnd.teilen {F : List (Nat → α) → α} (hF : Wechselnd F) (a b : List (Nat → α))
    (k : Nat) (v : Nat → α) :
    F (a ++ v :: b) = v k * F (a ++ eins k :: b) + F (a ++ rest k v :: b) := by
  conv => lhs; rw [zerlegt k v]
  rw [hF.plus, hF.mal]

/-- Steht `eins k` schon vorn, so darf in den übrigen Zeilen die Spalte k weg. -/
theorem Wechselnd.hinter_eins {F : List (Nat → α) → α} (hF : Wechselnd F) (k : Nat)
    (a b : List (Nat → α)) : F (eins k :: (a ++ b)) = F (eins k :: (a ++ b.map (rest k))) := by
  induction b generalizing a with
  | nil => rfl
  | cons v b ih =>
    have h1 := hF.teilen (eins k :: a) b k v
    have h2 := (hF.unter (eins k)).nach_vorn a b (eins k)
    have h3 := hF.gleich [] (a ++ b) (eins k)
    have h4 := ih (a ++ [rest k v])
    simp only [List.nil_append] at h3
    simp only [List.append_assoc, List.cons_append, List.nil_append, List.map_cons] at h1 h2 h4 ⊢
    rw [h1, h2, h3, ← h4]; grind +ring

/-- Merkt f nicht, dass v durch v' ersetzt ist, so merkt es auch das Entwickeln nicht. -/
theorem entwickeln_zeile {f : List (Nat → α) → α} (k : Nat) (v v' : Nat → α)
    (hf : ∀ a b, f (a ++ v :: b) = f (a ++ v' :: b)) (nach a b : List (Nat → α)) :
    entwickeln f k (a ++ v :: b) nach = entwickeln f k (a ++ v' :: b) nach := by
  induction nach generalizing b with
  | nil => rfl
  | cons w nach ih =>
    have h := ih (b ++ [w])
    simp only [entwickeln, List.append_assoc, List.cons_append] at h ⊢
    rw [hf, h]

/-- det m k hängt nur von den Spalten k, …, k + m − 1 ab. -/
theorem det_zeile (m k : Nat) (a b : List (Nat → α)) (v v' : Nat → α)
    (h : ∀ j, k ≤ j → j < k + m → v j = v' j) : det m k (a ++ v :: b) = det m k (a ++ v' :: b) := by
  induction m generalizing k a b with
  | zero => cases a <;> rfl
  | succ m ih =>
    have hf := fun a b => ih (k + 1) a b (fun j h1 h2 => h j (by omega) (by omega))
    have key : ∀ a vor, entwickeln (det m (k + 1)) k vor (a ++ v :: b) =
        entwickeln (det m (k + 1)) k vor (a ++ v' :: b) := by
      intro a
      induction a with
      | nil =>
        intro vor
        simp only [entwickeln, List.nil_append]
        rw [h k (Nat.le_refl k) (by omega), entwickeln_zeile k v v' hf b vor []]
      | cons w a ih2 =>
        intro vor
        simp only [entwickeln, List.cons_append]
        rw [ih2, ← List.append_assoc, hf, List.append_assoc]
    exact key a []

/-- Dasselbe für alle Zeilen einer Liste zugleich. -/
theorem det_map (m k : Nat) (g : (Nat → α) → Nat → α)
    (h : ∀ v j, k ≤ j → j < k + m → g v j = v j) (a l : List (Nat → α)) :
    det m k (a ++ l.map g) = det m k (a ++ l) := by
  induction l generalizing a with
  | nil => rfl
  | cons v l ih =>
    have h1 := ih (a ++ [g v])
    simp only [List.append_assoc, List.cons_append, List.nil_append, List.map_cons] at h1 ⊢
    rw [h1, det_zeile m k a l (g v) v (h v)]

/-- Stimmt die Zahl der Zeilen nicht, so ist `det` null. -/
theorem det_laenge (m k : Nat) (l : List (Nat → α)) (h : l.length ≠ m) : det m k l = 0 := by
  induction m generalizing k l with
  | zero => cases l with
    | nil => exact absurd rfl h
    | cons v l => rfl
  | succ m ih =>
    have key : ∀ nach vor : List (Nat → α), vor.length + nach.length ≠ m + 1 →
        entwickeln (det m (k + 1)) k vor nach = 0 := by
      intro nach
      induction nach with
      | nil => intro vor _; rfl
      | cons v nach ih2 =>
        intro vor hl
        simp only [List.length_cons] at hl
        have h1 : (vor ++ [v]).length + nach.length ≠ m + 1 := by
          simp only [List.length_append, List.length_cons, List.length_nil]; omega
        have h2 : (vor ++ nach).length ≠ m := by simp only [List.length_append]; omega
        rw [entwickeln, ih2 _ h1, ih (k + 1) _ h2]
        grind +ring
    exact key l [] (by simp only [List.length_nil]; omega)

/-- Nur die Spalten k, …, k + m − 1 sind besetzt. -/
def Traeger (k m : Nat) (v : Nat → α) : Prop := ∀ j, j < k ∨ k + m ≤ j → v j = 0

/-- Jede solche Zahl ist bis auf einen Faktor die Determinante. -/
theorem det_eindeutig (m k : Nat) {F : List (Nat → α) → α} (hF : Wechselnd F)
    (l : List (Nat → α)) (hl : ∀ v ∈ l, Traeger k m v) (hm : m ≤ l.length) :
    F l = det m k l * F (zeilen eins k m) := by
  induction m generalizing k F l with
  | zero =>
    cases l with
    | nil => simp only [det, zeilen]; grind +ring
    | cons v l =>
      have h0 : v = fun j => 0 * v j := by
        funext j
        rw [hl v (List.mem_cons_self ..) j (by omega)]; grind +ring
      have h1 := hF.mal [] l 0 v
      simp only [List.nil_append] at h1
      rw [h0, h1]; simp only [det]; grind +ring
  | succ m ih =>
    have hrest : ∀ w : Nat → α, Traeger k (m + 1) w → Traeger (k + 1) m (rest k w) := by
      intro w hw j hj
      unfold rest
      split
      · rfl
      · exact hw j (by omega)
    have hd : ∀ v j, k + 1 ≤ j → j < k + 1 + m → rest (α := α) k v j = v j := by
      intro v j h1 _
      have : ¬ j = k := by omega
      simp only [rest, if_neg this]
    -- die Zeilen der Reihe nach in der Spalte k ausräumen
    have key : ∀ nach vor : List (Nat → α), (∀ v ∈ vor, Traeger (k + 1) m v) →
        (∀ v ∈ nach, Traeger k (m + 1) v) → m + 1 ≤ vor.length + nach.length →
        F (vor ++ nach) = vz vor.length * entwickeln (det m (k + 1)) k vor nach *
          F (eins k :: zeilen eins (k + 1) m) + F (vor ++ nach.map (rest k)) := by
      intro nach
      induction nach with
      | nil => intro vor _ _ _; simp only [entwickeln, List.map_nil]; grind +ring
      | cons v nach ih2 =>
        intro vor hv hn hl
        simp only [List.length_cons] at hl
        have h1 := hF.teilen vor nach k v
        have h2 := hF.nach_vorn vor nach (eins k)
        have h3 := hF.hinter_eins k vor nach
        have h4 := ih (k + 1) (hF.unter (eins k)) (vor ++ nach.map (rest k)) (by
          intro w hw
          rcases List.mem_append.1 hw with hw | hw
          · exact hv w hw
          · obtain ⟨u, hu, rfl⟩ := List.mem_map.1 hw
            exact hrest u (hn u (List.mem_cons_of_mem _ hu))) (by
          simp only [List.length_append, List.length_map]; omega)
        have h5 := det_map m (k + 1) (rest k) hd vor nach
        have h6 := ih2 (vor ++ [rest k v]) (by
          intro w hw
          rcases List.mem_append.1 hw with hw | hw
          · exact hv w hw
          · rw [List.mem_singleton.1 hw]
            exact hrest v (hn v (List.mem_cons_self ..)))
          (fun w hw => hn w (List.mem_cons_of_mem _ hw)) (by
            simp only [List.length_append, List.length_cons, List.length_nil]; omega)
        have h7 := entwickeln_zeile (f := det m (k + 1)) k (rest k v) v
          (fun a b => det_zeile m (k + 1) a b _ _ (hd v)) nach vor []
        rw [h7] at h6
        simp only [List.append_assoc, List.cons_append, List.nil_append, List.length_append,
          List.length_cons, List.length_nil, List.map_cons, vz] at h6 ⊢
        rw [h1, h2, h3, h4, h5, h6]
        simp only [entwickeln, vz]
        grind +ring
    have h1 := key l [] (by intro v hv; cases hv) hl (by simp only [List.length_nil]; omega)
    have h2 := ih (k + 1) hF (l.map (rest k)) (by
      intro w hw
      obtain ⟨u, hu, rfl⟩ := List.mem_map.1 hw
      exact hrest u (hl u hu)) (by simp only [List.length_map]; omega)
    have h3 := det_laenge m (k + 1) (l.map (rest k)) (by simp only [List.length_map]; omega)
    simp only [List.nil_append, List.length_nil, vz] at h1
    rw [h1, h2, h3]
    simp only [det, zeilen]
    grind +ring

omit [CommRing α] in
/-- Ändert man jede Zeile der Matrix, so ändert sich die Liste der Zeilen ebenso. -/
theorem zeilen_map (g : (Nat → α) → Nat → α) (A : Mat α) (k m : Nat) :
    zeilen (fun i => g (A i)) k m = (zeilen A k m).map g := by
  induction m generalizing k with
  | zero => rfl
  | succ m ih => simp only [zeilen, List.map_cons, ih]

omit [CommRing α] in
/-- Die Liste von m Zeilen hat die Länge m. -/
theorem zeilen_laenge (A : Mat α) (k m : Nat) : (zeilen A k m).length = m := by
  induction m generalizing k with
  | zero => rfl
  | succ m ih => simp only [zeilen, List.length_cons, ih]

/-- Gleiche n×n-Matrizen haben gleiche Determinante. -/
theorem Det_gleich {n : Nat} {A B : Mat α} (h : Gleich n A B) : Det n A = Det n B := by
  have key : ∀ m k a, k + m ≤ n → det n 0 (a ++ zeilen A k m) = det n 0 (a ++ zeilen B k m) := by
    intro m
    induction m with
    | zero => intro k a _; rfl
    | succ m ih =>
      intro k a hk
      have h1 := ih (k + 1) (a ++ [A k]) (by omega)
      simp only [List.append_assoc, List.cons_append, List.nil_append] at h1
      simp only [zeilen]
      rw [h1]
      exact det_zeile n 0 a _ _ _ (fun j _ hj => h k (by omega) j (by omega))
  exact key n 0 [] (by omega)

/-- Produktsatz: det(AB) = det A · det B, für jede Größe n. -/
theorem Det_mal (n : Nat) (A B : Mat α) : Det n (mal n A B) = Det n A * Det n B := by
  -- Zeile mal Matrix; `mal n A B` hat die Zeilen zm (A i)
  let zm : (Nat → α) → Nat → α := fun v j => summe n (fun t => v t * B t j)
  have hF : Wechselnd (fun l => det n 0 (l.map zm)) := by
    have hd := det_wechselnd (α := α) n 0
    constructor
    · intro a b u w
      have h : zm (fun j => u j + w j) = fun j => zm u j + zm w j := by
        funext j
        exact (summe_gleich n _ _ (fun t _ => CommRing.right_distrib _ _ _)).trans
          (summe_plus n _ _)
      simp only [List.map_append, List.map_cons, h]
      exact hd.plus _ _ _ _
    · intro a b c u
      have h : zm (fun j => c * u j) = fun j => c * zm u j := by
        funext j
        exact (summe_gleich n _ _ (fun t _ => CommRing.mul_assoc _ _ _)).trans (summe_mal n _ _)
      simp only [List.map_append, List.map_cons, h]
      exact hd.mal _ _ _ _
    · intro a b u
      simp only [List.map_append, List.map_cons]
      exact hd.gleich _ _ _
  -- die Spalten ab n zählen nicht mit
  let g : (Nat → α) → Nat → α := fun v j => if j < n then v j else 0
  have hg : ∀ v, zm (g v) = zm v := fun v => funext fun j =>
    summe_gleich n _ _ (fun t ht => by simp only [g, if_pos ht])
  have h1 := det_eindeutig n 0 hF ((zeilen A 0 n).map g) (by
    intro v hv j hj
    obtain ⟨u, _, rfl⟩ := List.mem_map.1 hv
    have : ¬ j < n := by omega
    simp only [g, if_neg this]) (by rw [List.length_map, zeilen_laenge]; exact Nat.le_refl n)
  have h2 : ((zeilen A 0 n).map g).map zm = zeilen (mal n A B) 0 n := by
    rw [List.map_map, show zm ∘ g = zm from funext hg]
    exact (zeilen_map zm A 0 n).symm
  have h3 := det_map n 0 g (fun v j _ hj => by
    have : j < n := by omega
    simp only [g, if_pos this]) [] (zeilen A 0 n)
  have h4 : ∀ m k, k + m ≤ n → (zeilen eins k m).map zm = zeilen B k m := by
    intro m
    induction m with
    | zero => intro k _; rfl
    | succ m ih =>
      intro k hk
      simp only [zeilen, List.map_cons]
      rw [ih (k + 1) (by omega)]
      congr 1
      funext j
      show summe n (fun t => eins k t * B t j) = B k j
      rw [summe_eines n k _ (by omega) (fun t _ ht => by
        simp only [eins, if_neg ht]; grind +ring)]
      simp only [eins, if_true]
      grind +ring
  simp only [List.nil_append] at h3
  simp only [h2, h3, h4 n 0 (by omega)] at h1
  exact h1

/-- det(c·A) = cⁿ·det A. -/
theorem Det_skal (n : Nat) (c : α) (A : Mat α) : Det n (skal c A) = c ^ n * Det n A := by
  have hd := det_wechselnd (α := α) n 0
  have key : ∀ m k a, det n 0 (a ++ zeilen (skal c A) k m) =
      c ^ m * det n 0 (a ++ zeilen A k m) := by
    intro m
    induction m with
    | zero => intro k a; simp only [zeilen, CommRing.pow_zero, CommRing.one_mul]
    | succ m ih =>
      intro k a
      have h1 := ih (k + 1) (a ++ [skal c A k])
      have h2 := hd.mal a (zeilen A (k + 1) m) c (A k)
      simp only [List.append_assoc, List.cons_append, List.nil_append] at h1
      simp only [zeilen]
      rw [h1]
      show c ^ m * det n 0 (a ++ (fun j => c * A k j) :: zeilen A (k + 1) m) = _
      rw [h2, CommRing.pow_succ, CommRing.mul_assoc]
  exact key n 0 []

/-- det 1 = 1. -/
theorem Det_eins (n : Nat) : Det (α := α) n eins = 1 := by
  have h0 : ∀ (r k k' : Nat) (f : List (Nat → α) → α) (vor : List (Nat → α)), k < k' →
      entwickeln f k vor (zeilen eins k' r) = 0 := by
    intro r
    induction r with
    | zero => intro _ _ _ _ _; rfl
    | succ r ih =>
      intro k k' f vor hk
      have h : ¬ k = k' := by omega
      simp only [zeilen, entwickeln]
      rw [ih _ _ _ _ (by omega)]
      simp only [eins, if_neg h]
      grind +ring
  have key : ∀ m k, det (α := α) m k (zeilen eins k m) = 1 := by
    intro m
    induction m with
    | zero => intro k; rfl
    | succ m ih =>
      intro k
      simp only [zeilen, det, entwickeln, List.nil_append]
      rw [ih, h0 m k (k + 1) _ _ (by omega)]
      simp only [eins, if_true]
      grind +ring
  exact key n 0

end

end FfgftPilot.Determinante
