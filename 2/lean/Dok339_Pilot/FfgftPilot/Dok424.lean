/-
  Dok. 424 — Warum das Vakuum nicht leer ist: eine Masse braucht eine ausgezeichnete Richtung

  Gerechnet wird wie in Dok. 427 mit Quaternionen, hier mit Einträgen aus einem beliebigen kommutativen
  Ring K. Mit K = ℝ sind das die Richtungen n in vier Dimensionen, mit K = ℂ alle 2×2-Matrizen, also auch
  die allgemeinen Massenterme. Eine gerade Form besteht aus einem linken Teil Ψ_L und einem rechten Ψ_R,
  jeder ein Quaternion. Drehungen des ersten Index (Raum und Zeit) wirken von links, Drehungen des zweiten
  (innere) von rechts. Eine Drehung aus SU(2)_L ist ein Quaternion c der Länge 1 und wirkt nur auf Ψ_L.

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Satz A: Die Massenterme, die am ersten Index keine Richtung bevorzugen, sind genau die Abbildungen
    Ψ_L ↦ Ψ_L·X₁, Ψ_R ↦ Ψ_R·X₂. Lässt auch nur eine einzige linke Drehung c ≠ 1 das Vakuum gleich, so sind
    X₁ und X₂ null. Mit Paaren auch rechts gäbe es dagegen Massen ohne ausgezeichnete Richtung.
  * Satz B: Eine Richtung n ≠ 0 lässt von den vier Drehungen genau die Vielfachen einer einzigen übrig,
    gleich wohin n zeigt. Der Erzeuger ist die Ladung: links 2T₃L + (B − L), rechts 2T₃R + (B − L). Jedes
    Teilchen trägt links und rechts dieselbe Ladung.
  * Eine zweite Richtung lässt entweder dieselbe Drehung stehen, oder es bleibt gar keine übrig.
  * Satz C: Eine Richtung genügt für alle Teilchen, denn B − L hebt sich heraus. Down, up und das geladene
    Lepton verlangen Y = +1. Alle Massen haben denselben Maßstab, m = y·v.

  Nicht Gegenstand des Beweises: dass die Moden gerade Formen sind und sich der zweite Index für sich
  drehen lässt (Setzungen aus Dok. 409 und 410); dass zu jeder Drehung ein Kraftfeld gehört und die Felder
  der drei anderen Drehungen eine Masse bekommen; Massen, die ein rechtes Neutrino mit seinem eigenen
  Antiteilchen verbinden (sie sind nicht linear, siehe Dok. 427, Satz 4); dass das Vakuum in die
  Massenrichtung zeigt; und die Größe von v.
-/
import FfgftPilot.Dok430

namespace FfgftPilot.Dok424
open Lean.Grind FfgftPilot.Ordnung
set_option grind.warning false

/-- Ein Quaternion r + x·i + y·j + z·k mit Einträgen aus K. -/
structure H (K : Type) where
  r : K
  x : K
  y : K
  z : K

section
variable {K : Type} [CommRing K]

omit [CommRing K] in
/-- Zwei Quaternionen sind gleich, wenn alle vier Einträge übereinstimmen. -/
theorem H.ext' {p q : H K} (h1 : p.r = q.r) (h2 : p.x = q.x) (h3 : p.y = q.y) (h4 : p.z = q.z) :
    p = q := by cases p; cases q; simp_all

namespace H

/-- Summe. -/
def plus (p q : H K) : H K := ⟨p.r + q.r, p.x + q.x, p.y + q.y, p.z + q.z⟩
/-- Produkt nach Hamilton: i² = j² = k² = −1, ij = k. -/
def mal (p q : H K) : H K :=
  ⟨p.r * q.r - p.x * q.x - p.y * q.y - p.z * q.z, p.r * q.x + p.x * q.r + p.y * q.z - p.z * q.y,
   p.r * q.y - p.x * q.z + p.y * q.r + p.z * q.x, p.r * q.z + p.x * q.y - p.y * q.x + p.z * q.r⟩
/-- Vielfaches mit einer Zahl s. -/
def vielf (s : K) (p : H K) : H K := ⟨s * p.r, s * p.x, s * p.y, s * p.z⟩
def null : H K := ⟨0, 0, 0, 0⟩
def eins : H K := ⟨1, 0, 0, 0⟩
def minus_eins : H K := ⟨-1, 0, 0, 0⟩
def i : H K := ⟨0, 1, 0, 0⟩
def j : H K := ⟨0, 0, 1, 0⟩
/-- p̄: Die drei Einträge zu i, j, k wechseln das Vorzeichen. -/
def quer (p : H K) : H K := ⟨p.r, -p.x, -p.y, -p.z⟩
/-- Länge zum Quadrat, |p|². -/
def norm (p : H K) : K := p.r * p.r + p.x * p.x + p.y * p.y + p.z * p.z

/-- (pq)s = p(qs). -/
theorem assoz (p q s : H K) : mal (mal p q) s = mal p (mal q s) := by
  apply ext' <;> simp only [mal] <;> grind +ring

/-- 1·p = p und p·1 = p. -/
theorem eins_mal (p : H K) : mal eins p = p ∧ mal p eins = p := by
  constructor <;> apply ext' <;> simp only [mal, eins] <;> grind +ring

/-- 0·p = 0 und p·0 = 0. -/
theorem null_mal (p : H K) : mal null p = null ∧ mal p null = null := by
  constructor <;> apply ext' <;> simp only [mal, null] <;> grind +ring

/-- p̄·p = |p|² und p·p̄ = |p|². -/
theorem quer_mal (p : H K) : mal (quer p) p = vielf (norm p) eins ∧
    mal p (quer p) = vielf (norm p) eins := by
  constructor <;> apply ext' <;> simp only [mal, quer, vielf, norm, eins] <;> grind +ring

/-- Zahlen darf man aus einem Produkt herausziehen. -/
theorem vielf_mal (s : K) (p q : H K) : mal (vielf s p) q = vielf s (mal p q) ∧
    mal p (vielf s q) = vielf s (mal p q) := by
  constructor <;> apply ext' <;> simp only [mal, vielf] <;> grind +ring

/-- s·(t·p) = (st)·p. -/
theorem vielf_vielf (s t : K) (p : H K) : vielf s (vielf t p) = vielf (s * t) p := by
  apply ext' <;> simp only [vielf] <;> grind +ring

/-- Mit der Zahl 1 malgenommen bleibt p, mit der Zahl 0 bleibt nichts. -/
theorem vielf_eins (p : H K) : vielf 1 p = p ∧ vielf 0 p = null := by
  constructor <;> apply ext' <;> simp only [vielf, null] <;> grind +ring

/-- |pq|² = |p|²·|q|². -/
theorem norm_mal (p q : H K) : norm (mal p q) = norm p * norm q := by
  simp only [norm, mal]; grind +ring

/-- |p̄|² = |p|² und |s·p|² = s²·|p|². -/
theorem norm_quer (s : K) (p : H K) : norm (quer p) = norm p ∧ norm (vielf s p) = s * s * norm p := by
  constructor <;> simp only [norm, quer, vielf] <;> grind +ring

/-- Ist p·q = 0 oder q·p = 0 und lässt sich |p|² kürzen, so ist q = 0. -/
theorem kuerzen (p q : H K) (kuerzbar : ∀ s, norm p * s = 0 → s = 0) :
    (mal p q = null → q = null) ∧ (mal q p = null → q = null) := by
  have key : vielf (norm p) q = null → q = null := fun h =>
    ext' (kuerzbar _ (congrArg H.r h)) (kuerzbar _ (congrArg H.x h)) (kuerzbar _ (congrArg H.y h))
      (kuerzbar _ (congrArg H.z h))
  constructor
  · intro h
    apply key
    have h1 : mal (quer p) (mal p q) = vielf (norm p) q := by
      rw [← assoz, (quer_mal p).1, (vielf_mal _ _ _).1, (eins_mal q).1]
    rw [← h1, h, (null_mal _).2]
  · intro h
    apply key
    have h1 : mal (mal q p) (quer p) = vielf (norm p) q := by
      rw [assoz, (quer_mal p).2, (vielf_mal _ _ _).2, (eins_mal q).2]
    rw [← h1, h, (null_mal _).1]

/-- In einem geordneten Körper, zum Beispiel ℝ, hat nur das Quaternion 0 die Länge 0. Für p ≠ 0 lässt
    sich |p|² deshalb kürzen. -/
theorem norm_kuerzbar [Geordnet K] (p : H K) (hp : p ≠ null) : ∀ s, norm p * s = 0 → s = 0 := by
  have summe : ∀ a b : K, 0 ≤ a → 0 ≤ b → a + b = 0 → a = 0 ∧ b = 0 := by
    intro a b ha hb h
    have h1 : a = 0 := by
      rcases (Geordnet.kleiner_gleich 0 a).1 ha with h1 | h1
      · have h2 := Geordnet.plus 0 a b h1
        rw [h, CommRing.zero_add] at h2
        exact absurd h2 (not_lt_of_le hb)
      · exact h1.symm
    rw [h1, CommRing.zero_add] at h
    exact ⟨h1, h⟩
  have wurzel : ∀ a : K, a * a = 0 → a = 0 := fun a h =>
    (Dok430.ohne_Nullteiler a a h).elim id id
  intro s hs
  rcases Dok430.ohne_Nullteiler _ _ hs with h | h
  · exfalso
    apply hp
    unfold norm at h
    obtain ⟨h1, hz⟩ := summe _ _ (add_nonneg (add_nonneg (quadrat _) (quadrat _)) (quadrat _))
      (quadrat _) h
    obtain ⟨h2, hy⟩ := summe _ _ (add_nonneg (quadrat _) (quadrat _)) (quadrat _) h1
    obtain ⟨hr, hx⟩ := summe _ _ (quadrat _) (quadrat _) h2
    exact ext' (wurzel _ hr) (wurzel _ hx) (wurzel _ hy) (wurzel _ hz)
  · exact h

end H

open H

/-! ## Satz A -/

/-- Ein Teil eines Massenterms. Er macht aus der geraden Form (Ψ_L, Ψ_R) einen Teil einer ungeraden und ist
    linear. Dreht man den ersten Index, links um a und rechts um b, so dreht sich das Ergebnis mit, und
    zwar um `welche a b`, also um a oder um b. Das heißt: In Raum und Zeit ist keine Richtung bevorzugt.
    Verlangt wird es nur für a, b = 1, −1, i, j; das genügt schon. -/
structure Massenterm (f : H K → H K → H K) (welche : H K → H K → H K) : Prop where
  plus : ∀ l l' r r', f (H.plus l l') (H.plus r r') = H.plus (f l r) (f l' r')
  mal : ∀ s l r, f (vielf s l) (vielf s r) = vielf s (f l r)
  dreht : ∀ a ∈ [eins, minus_eins, i, j], ∀ b ∈ [eins, minus_eins, i, j], ∀ l r,
    f (H.mal a l) (H.mal b r) = H.mal (welche a b) (f l r)

/-- Aus p = −p folgt p = 0, wenn sich die 2 kürzen lässt. -/
theorem halb_null (zwei : ∀ s : K, 2 * s = 0 → s = 0) (p : H K) (h : p = vielf (-1) p) : p = null := by
  have h1 := congrArg H.r h
  have h2 := congrArg H.x h
  have h3 := congrArg H.y h
  have h4 := congrArg H.z h
  simp only [vielf] at h1 h2 h3 h4
  apply H.ext' <;> simp only [null] <;> apply zwei
  · clear h2 h3 h4 h; grind +ring
  · clear h1 h3 h4 h; grind +ring
  · clear h1 h2 h4 h; grind +ring
  · clear h1 h2 h3 h; grind +ring

/-- Satz A, die Form des Massenterms, erster Teil: Was sich am ersten Index wie Ψ_L dreht, ist genau
    Ψ_L ↦ Ψ_L·X mit einem festen X. Ψ_R kommt darin nicht vor, und der erste Index bleibt unberührt. -/
theorem SatzA_Form_links (zwei : ∀ s : K, 2 * s = 0 → s = 0) (f : H K → H K → H K) :
    Massenterm f (fun a _ => a) ↔ ∃ X, ∀ l r, f l r = mal l X := by
  constructor
  · intro h
    refine ⟨f eins null, fun l r => ?_⟩
    have v0 : ∀ s : K, vielf s null = null := by
      intro s; apply H.ext' <;> simp only [vielf, null] <;> grind +ring
    have p0 : ∀ a : H K, H.plus a null = a ∧ H.plus null a = a := by
      intro a; constructor <;> apply H.ext' <;> simp only [H.plus, null] <;> grind +ring
    have me : ∀ a : H K, mal minus_eins a = vielf (-1) a := by
      intro a; apply H.ext' <;> simp only [mal, minus_eins, vielf] <;> grind +ring
    -- Ψ_R kommt nicht vor: Dreht man nur Ψ_R um 360°, so wechselt es das Vorzeichen, das Ergebnis nicht
    have hr : f null r = null := by
      have h1 := h.dreht eins (by simp) minus_eins (by simp) null r
      have h2 := h.mal (-1) null r
      rw [(null_mal _).2, (eins_mal _).1, me] at h1
      rw [v0, h1] at h2
      exact halb_null zwei _ h2
    have h1 := h.plus l null null r
    rw [(p0 l).1, (p0 r).2, hr, (p0 _).1] at h1
    rw [h1]
    -- Ψ_L aus 1, i, j und ij zusammensetzen
    have d := fun a ha l => h.dreht a ha eins (by simp) l null
    have ei := d i (by simp) eins
    have ej := d j (by simp) eins
    have ek := d i (by simp) (mal j eins)
    simp only [(null_mal _).2] at ei ej ek
    rw [ej] at ek
    have e : l = H.plus (H.plus (vielf l.r eins) (vielf l.x (mal i eins)))
        (H.plus (vielf l.y (mal j eins)) (vielf l.z (mal i (mal j eins)))) := by
      apply H.ext' <;> simp only [H.plus, vielf, mal, eins, i, j] <;> grind +ring
    have pl := fun a b => h.plus a b null null
    have ml := fun s a => h.mal s a null
    simp only [(p0 null).1] at pl
    simp only [v0] at ml
    have h2 : f l null = f (H.plus (H.plus (vielf l.r eins) (vielf l.x (mal i eins)))
        (H.plus (vielf l.y (mal j eins)) (vielf l.z (mal i (mal j eins))))) null := congrArg (f · null) e
    rw [h2, pl, pl, pl, ml, ml, ml, ml, ei, ej, ek]
    generalize f eins null = X
    apply H.ext' <;> simp only [H.plus, vielf, mal, i, j] <;> grind +ring
  · rintro ⟨X, h⟩
    refine ⟨fun l l' r r' => ?_, fun s l r => ?_, fun a _ b _ l r => ?_⟩
    · rw [h, h, h]; apply H.ext' <;> simp only [H.plus, mal] <;> grind +ring
    · rw [h, h, (vielf_mal _ _ _).1]
    · rw [h, h, assoz]

/-- Satz A, die Form des Massenterms, zweiter Teil: Was sich am ersten Index wie Ψ_R dreht, ist genau
    Ψ_R ↦ Ψ_R·X mit einem festen X. -/
theorem SatzA_Form_rechts (zwei : ∀ s : K, 2 * s = 0 → s = 0) (f : H K → H K → H K) :
    Massenterm f (fun _ b => b) ↔ ∃ X, ∀ l r, f l r = mal r X := by
  have tausch : ∀ g : H K → H K → H K, Massenterm g (fun _ b => b) →
      Massenterm (fun r l => g l r) (fun a _ => a) := fun g h =>
    ⟨fun l l' r r' => h.plus r r' l l', fun s l r => h.mal s r l,
      fun a ha b hb l r => h.dreht b hb a ha r l⟩
  constructor
  · intro h
    obtain ⟨X, hX⟩ := (SatzA_Form_links zwei _).1 (tausch f h)
    exact ⟨X, fun l r => hX r l⟩
  · rintro ⟨X, h⟩
    have h1 := (SatzA_Form_links zwei (fun r l => f l r)).2 ⟨X, fun r l => h l r⟩
    exact ⟨fun l l' r r' => h1.plus r r' l l', fun s l r => h1.mal s r l,
      fun a ha b hb l r => h1.dreht b hb a ha r l⟩

/-- Satz A, der Kern: Unter einer linken Drehung wird aus X entweder g·X oder X·g. Bleibt X auch nur unter
    einem einzigen g gleich, bei dem sich |g − 1|² kürzen lässt, so ist X = 0. -/
theorem SatzA_Null (g X : H K) (kuerzbar : ∀ s, norm (H.plus g minus_eins) * s = 0 → s = 0) :
    (mal g X = X → X = null) ∧ (mal X g = X → X = null) := by
  constructor
  · intro h
    apply (H.kuerzen _ _ kuerzbar).1
    have e : mal (H.plus g minus_eins) X = H.plus (mal g X) (vielf (-1) X) := by
      apply H.ext' <;> simp only [mal, H.plus, minus_eins, vielf] <;> grind +ring
    rw [e, h]
    apply H.ext' <;> simp only [H.plus, vielf, null] <;> grind +ring
  · intro h
    apply (H.kuerzen _ _ kuerzbar).2
    have e : mal X (H.plus g minus_eins) = H.plus (mal X g) (vielf (-1) X) := by
      apply H.ext' <;> simp only [mal, H.plus, minus_eins, vielf] <;> grind +ring
    rw [e, h]
    apply H.ext' <;> simp only [H.plus, vielf, null] <;> grind +ring

/-- Satz A. Eine linke Drehung c macht aus Ψ_L am zweiten Index Ψ_L·c̄ und lässt Ψ_R stehen. Der Teil f₁
    des Massenterms endet am zweiten Index rechts und bleibt stehen, der Teil f₂ endet links und dreht sich
    mit. Lässt auch nur eine einzige solche Drehung das Vakuum gleich, bei der sich |c̄ − 1|² kürzen lässt
    (für c aus SU(2) heißt das: c ≠ 1), so ist der ganze Massenterm null. Hat umgekehrt auch nur eine Mode
    eine Masse, so zeichnet das Vakuum im zweiten Index eine Richtung aus. -/
theorem SatzA (zwei : ∀ s : K, 2 * s = 0 → s = 0) (f₁ f₂ : H K → H K → H K)
    (h₁ : Massenterm f₁ (fun a _ => a)) (h₂ : Massenterm f₂ (fun _ b => b)) (c : H K)
    (kuerzbar : ∀ s, norm (H.plus (quer c) minus_eins) * s = 0 → s = 0)
    (gleich₁ : ∀ l r, f₁ (mal l (quer c)) r = f₁ l r)
    (gleich₂ : ∀ l r, f₂ (mal l (quer c)) r = mal (f₂ l r) (quer c)) (l r : H K) :
    f₁ l r = null ∧ f₂ l r = null := by
  obtain ⟨X₁, h₁⟩ := (SatzA_Form_links zwei f₁).1 h₁
  obtain ⟨X₂, h₂⟩ := (SatzA_Form_rechts zwei f₂).1 h₂
  constructor
  · have h := gleich₁ eins null
    rw [h₁, h₁, (eins_mal _).1, (eins_mal _).1] at h
    rw [h₁, (SatzA_Null _ _ kuerzbar).1 h, (null_mal _).2]
  · have h := gleich₂ null eins
    rw [h₂, h₂, (eins_mal _).1] at h
    rw [h₂, (SatzA_Null _ _ kuerzbar).2 h.symm, (null_mal _).2]

/-- Satz A in einem geordneten Körper, zum Beispiel ℝ: Dort genügt c ≠ 1. -/
theorem SatzA_reell [Geordnet K] (e : (1 : K) ≠ 0) (f₁ f₂ : H K → H K → H K)
    (h₁ : Massenterm f₁ (fun a _ => a)) (h₂ : Massenterm f₂ (fun _ b => b)) (c : H K) (hc : c ≠ eins)
    (gleich₁ : ∀ l r, f₁ (mal l (quer c)) r = f₁ l r)
    (gleich₂ : ∀ l r, f₂ (mal l (quer c)) r = mal (f₂ l r) (quer c)) (l r : H K) :
    f₁ l r = null ∧ f₂ l r = null := by
  refine SatzA (fun s hs => Dok430.zahl_kuerzen e 2 (by decide) s hs) f₁ f₂ h₁ h₂ c
    (H.norm_kuerzbar _ ?_) gleich₁ gleich₂ l r
  intro h
  apply hc
  have h1 := congrArg H.r h
  have h2 := congrArg H.x h
  have h3 := congrArg H.y h
  have h4 := congrArg H.z h
  simp only [H.plus, quer, minus_eins, null] at h1 h2 h3 h4
  apply H.ext' <;> simp only [eins]
  · clear h2 h3 h4 h hc gleich₁ gleich₂ h₁ h₂; grind +ring
  · clear h1 h3 h4 h hc gleich₁ gleich₂ h₁ h₂; grind +ring
  · clear h1 h2 h4 h hc gleich₁ gleich₂ h₁ h₂; grind +ring
  · clear h1 h2 h3 h hc gleich₁ gleich₂ h₁ h₂; grind +ring

/-- Die Gegenprobe des Dokuments: Stünden auch rechts Paare, die dieselbe Drehung c spüren, so müsste sich
    auch f₁ am zweiten Index mitdrehen. Die Masse Ψ_L ↦ m·Ψ_L tut das für jedes c. Es gäbe also Massen
    m ≠ 0 ohne ausgezeichnete Richtung. -/
theorem SatzA_Gegenprobe (m : K) (l c : H K) :
    mal (mal l (quer c)) (vielf m eins) = mal (mal l (vielf m eins)) (quer c) := by
  rw [(vielf_mal _ _ _).2, (vielf_mal _ _ _).2, (eins_mal _).2, (eins_mal _).2, (vielf_mal _ _ _).1]

/-! ## Satz B -/

/-- Ein Erzeuger einer Drehung ist ein Quaternion ohne reellen Teil, also drei Zahlen. -/
def rein (t : H K) : Prop := t.r = 0

/-- Satz B. Auf die Richtung n wirken die drei linken Drehungen durch t·n und die eine rechte, mit der
    Achse u, durch s·n·u. Zusammen sind das vier Zahlen, (t, s). Die Richtung bleibt stehen, wenn sich beides
    aufhebt, t·n = s·n·u. Hat |n|² einen Kehrwert, so sind das genau die Vielfachen einer einzigen Drehung
    (t₁, 1), gleich wohin n zeigt. Sie dreht links genauso weit wie rechts, |t₁| = |u|. -/
theorem SatzB (n u : H K) (hu : rein u) (m : K) (hm : norm n * m = 1) :
    ∃ t₁, rein t₁ ∧ norm t₁ = norm u ∧ ∀ t s, mal t n = vielf s (mal n u) ↔ t = vielf s t₁ := by
  have hm' : m * norm n = 1 := by rw [CommRing.mul_comm, hm]
  refine ⟨vielf m (mal (mal n u) (quer n)), ?_, ?_, fun t s => ⟨fun h => ?_, fun h => ?_⟩⟩
  · -- n·u·n̄ hat keinen reellen Teil
    have h1 : (mal (mal n u) (quer n)).r = norm n * u.r := by
      simp only [mal, quer, norm]; grind +ring
    unfold rein at hu ⊢
    show m * (mal (mal n u) (quer n)).r = 0
    rw [h1, hu, CommRing.mul_zero, CommRing.mul_zero]
  · rw [(norm_quer _ _).2, norm_mal, norm_mal, (norm_quer 0 n).1]
    have h1 : m * m * (norm n * norm u * norm n) = (norm n * m) * (norm n * m) * norm u := by
      clear hm hm' hu; grind +ring
    rw [h1, hm, CommRing.one_mul, CommRing.one_mul]
  · have h1 : mal (mal t n) (quer n) = vielf (norm n) t := by
      rw [assoz, (quer_mal n).2, (vielf_mal _ _ _).2, (eins_mal t).2]
    rw [h, (vielf_mal _ _ _).1] at h1
    have h2 := congrArg (vielf m) h1
    rw [vielf_vielf, vielf_vielf, hm', (vielf_eins t).1] at h2
    rw [← h2, vielf_vielf, CommRing.mul_comm]
  · rw [h, (vielf_mal _ _ _).1, (vielf_mal _ _ _).1, assoz (mal n u), (quer_mal n).1,
      (vielf_mal _ _ _).2, (eins_mal _).2, vielf_vielf m, hm', (vielf_eins _).1]

/-- Satz B in einem geordneten Körper, zum Beispiel ℝ: Dort genügt n ≠ 0. -/
theorem SatzB_reell [Geordnet K] (e : (1 : K) ≠ 0) (hK : Kehrwerte K) (n u : H K) (hu : rein u)
    (hn : n ≠ null) :
    ∃ t₁, rein t₁ ∧ norm t₁ = norm u ∧ ∀ t s, mal t n = vielf s (mal n u) ↔ t = vielf s t₁ := by
  have h0 : norm n ≠ 0 := by
    intro h
    exact e (H.norm_kuerzbar n hn 1 (by rw [h, CommRing.zero_mul]))
  obtain ⟨m, hm⟩ := hK _ h0
  exact SatzB n u hu m hm

/-- Satz B, der Erzeuger ist die Ladung. Mit b = B − L steht links 2T₃L + (B − L), also t₁ + b, und rechts
    2T₃R + (B − L), also u + b, beide bis auf denselben Faktor i. Für jedes b ist (t₁ + b)·n = n·(u + b): Die
    Richtung und damit der Massenterm sind elektrisch neutral. Vertauscht n mit der Achse u, zum Beispiel in
    der Massenrichtung n = v·1, so ist t₁ = u, und links und rechts wird um dieselbe Achse gedreht. -/
theorem SatzB_Ladung (n u t₁ : H K) (kuerzbar : ∀ s, norm n * s = 0 → s = 0)
    (h : mal t₁ n = mal n u) :
    (∀ b, mal (H.plus t₁ (vielf b eins)) n = mal n (H.plus u (vielf b eins))) ∧
    (mal n u = mal u n → t₁ = u) := by
  constructor
  · intro b
    have e1 : mal (H.plus t₁ (vielf b eins)) n = H.plus (mal t₁ n) (vielf b n) := by
      apply H.ext' <;> simp only [mal, H.plus, vielf, eins] <;> grind +ring
    have e2 : mal n (H.plus u (vielf b eins)) = H.plus (mal n u) (vielf b n) := by
      apply H.ext' <;> simp only [mal, H.plus, vielf, eins] <;> grind +ring
    rw [e1, e2, h]
  · intro hu
    have h1 : mal (H.plus t₁ (vielf (-1) u)) n = null := by
      have e1 : mal (H.plus t₁ (vielf (-1) u)) n = H.plus (mal t₁ n) (vielf (-1) (mal u n)) := by
        apply H.ext' <;> simp only [mal, H.plus, vielf] <;> grind +ring
      rw [e1, h, hu]
      apply H.ext' <;> simp only [H.plus, vielf, null] <;> grind +ring
    have h2 := (H.kuerzen n _ kuerzbar).2 h1
    have a1 := congrArg H.r h2
    have a2 := congrArg H.x h2
    have a3 := congrArg H.y h2
    have a4 := congrArg H.z h2
    simp only [H.plus, vielf, null] at a1 a2 a3 a4
    clear h1 h2 hu h kuerzbar
    apply H.ext'
    · clear a2 a3 a4; grind +ring
    · clear a1 a3 a4; grind +ring
    · clear a1 a2 a4; grind +ring
    · clear a1 a2 a3; grind +ring

/-- Eine zweite Richtung n': Entweder lässt sie dieselbe Drehung (t₁, 1) stehen wie n, ist also ebenfalls
    elektrisch neutral, oder es bleibt gar keine Drehung übrig, und das Licht hätte eine Masse. -/
theorem zweite_Richtung [Geordnet K] (e : (1 : K) ≠ 0) (hK : Kehrwerte K) (n n' u : H K) (hu : rein u)
    (hn : n ≠ null) (t₁ : H K) (h₁ : mal t₁ n = mal n u) :
    mal t₁ n' = mal n' u ∨
    ∀ t s, mal t n = vielf s (mal n u) → mal t n' = vielf s (mal n' u) → t = null ∧ s = 0 := by
  obtain ⟨t₂, _, _, h⟩ := SatzB_reell e hK n u hu hn
  have h2 : t₁ = t₂ := by
    rw [(h t₁ 1).1 (by rw [h₁, (vielf_eins _).1]), (vielf_eins _).1]
  by_cases hs : ∃ t s, mal t n = vielf s (mal n u) ∧ mal t n' = vielf s (mal n' u) ∧ s ≠ 0
  · left
    obtain ⟨t, s, a, b, c⟩ := hs
    obtain ⟨m, hm⟩ := hK s c
    rw [(h t s).1 a, ← h2, (vielf_mal _ _ _).1] at b
    have b2 := congrArg (vielf m) b
    rwa [vielf_vielf, vielf_vielf, CommRing.mul_comm m, hm, (vielf_eins _).1, (vielf_eins _).1] at b2
  · right
    intro t s a b
    have hs0 : s = 0 := Classical.byContradiction fun c => hs ⟨t, s, a, b, c⟩
    refine ⟨?_, hs0⟩
    rw [(h t s).1 a, hs0, (vielf_eins _).2]

/-! ## Satz C -/

/-- Satz C, eine Richtung genügt. Setzt sich der Massenterm aus der Richtung n und den Kopplungen y der
    beiden rechten Zustände zusammen, X = n·y, wobei jeder der beiden seine eigene behält (y vertauscht mit
    der Achse u), so ändert er sich unter jeder der vier Drehungen genau wie n: δX = (δn)·y. Die Zahl
    b = B − L hebt sich heraus. Quarks und Leptonen, obere und untere, brauchen also dieselbe Richtung. -/
theorem SatzC_eine_Richtung (n y u t : H K) (s b : K) (hy : mal y u = mal u y) :
    H.plus (mal (H.plus t (vielf (s * b) eins)) (mal n y))
      (vielf (-1) (mal (mal n y) (vielf s (H.plus u (vielf b eins))))) =
    mal (H.plus (mal t n) (vielf (-1) (vielf s (mal n u)))) y := by
  have e1 : H.plus (mal (H.plus t (vielf (s * b) eins)) (mal n y))
      (vielf (-1) (mal (mal n y) (vielf s (H.plus u (vielf b eins))))) =
      H.plus (mal t (mal n y)) (vielf (-1 * s) (mal n (mal y u))) := by
    clear hy
    rw [← assoz n y u]
    generalize mal n y = q
    apply H.ext' <;> simp only [mal, H.plus, vielf, eins] <;> grind +ring
  have e2 : mal (H.plus (mal t n) (vielf (-1) (vielf s (mal n u)))) y =
      H.plus (mal (mal t n) y) (vielf (-1 * s) (mal (mal n u) y)) := by
    clear hy e1
    generalize mal t n = p
    generalize mal n u = q
    apply H.ext' <;> simp only [mal, H.plus, vielf] <;> grind +ring
  rw [e1, e2, hy, assoz, assoz]

/-- Satz C, die Massen: Mit y' für das hermitesch Konjugierte von y ist X†X = y'·n̄·n·y = |n|²·y'y. Die
    Massen zum Quadrat sind also |n|² mal die Quadrate der Kopplungen. Alle hängen am selben Maßstab
    v = |n|, m = y·v. -/
theorem SatzC_Massen (n y y' : H K) :
    mal (mal y' (quer n)) (mal n y) = vielf (norm n) (mal y' y) := by
  have h : mal (mal y' (quer n)) (mal n y) = mal y' (mal (mal (quer n) n) y) := by simp only [assoz]
  rw [h, (quer_mal n).1, (vielf_mal _ _ _).1, (eins_mal y).1, (vielf_mal _ _ _).2]

/-- Satz C, die Hyperladung: Links ist Y = B − L = b, rechts Y = 2T₃R + b, also b − 1 für die unteren
    Teilchen und b + 1 für die oberen. Die Richtung muss den Unterschied tragen; bei den oberen geht sie
    umgekehrt ein. Beide Male ist Y = +1, für jedes b. -/
theorem SatzC_Hyperladung (b : K) : b - (b - 1) = 1 ∧ -(b - (b + 1)) = 1 := by
  constructor <;> grind +ring

end

/-- Satz C mit den Werten aus Dok. 400, in Dritteln: q = 1, u = 4, d = −2, l = −3, e = −6. Down, up und das
    geladene Lepton verlangen alle Y = 3/3 = +1. -/
theorem SatzC_Werte : (1 : Int) - (-2) = 3 ∧ -((1 : Int) - 4) = 3 ∧ (-3 : Int) - (-6) = 3 := by decide

/-- Jedes Teilchen trägt links und rechts dieselbe Ladung, Q = T₃L + ½Y. In Sechsteln, 6Q = 3·(2T₃L) + 3Y,
    mit den Werten aus Dok. 400: up 4 (also 2/3), down −2 (−1/3), Neutrino 0, geladenes Lepton −6 (−1). -/
theorem Ladung_links_rechts :
    (3 * 1 + 1 = (4 : Int) ∧ 3 * 0 + 4 = (4 : Int)) ∧ (3 * (-1) + 1 = (-2 : Int) ∧ 3 * 0 + -2 = (-2 : Int)) ∧
    (3 * 1 + -3 = (0 : Int) ∧ 3 * 0 + 0 = (0 : Int)) ∧
    (3 * (-1) + -3 = (-6 : Int) ∧ 3 * 0 + -6 = (-6 : Int)) := by decide

end FfgftPilot.Dok424
