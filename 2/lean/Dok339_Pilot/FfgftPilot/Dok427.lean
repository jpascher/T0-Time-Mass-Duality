/-
  Dok. 427 — Überall dieselbe Richtung: Materieparität, Windungszahlen und das Verbot des
  Majorana-Terms

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Satz 7 für alle Anzahlen: Eine farblose Verbindung besteht genau dann aus einer geraden Zahl von
    Teilchen, wenn B − L gerade ist. Dass „farblos“ ein ganzes B verlangt, folgt aus dem Farbzentrum.
    Dazu: Ein Feld mit B − L = 3 ist keine Verbindung der Moden und koppelt an kein Paar; bei sechs
    Teilchen mit |B − L| = 6 und Y = 0 sind es sechs rechte Neutrinos (oder ihre Antiteilchen).
  * Satz über die Windungszahlen, für den Träger ℝ⁴/D4: Vier ganze Zahlen legen eine Welle fest. Hat
    sie an jedem Ort denselben Wert wie am Ort, den A daraus macht, so ist sie ohne Windung. Gilt das
    für A und B zusammen, so bleiben genau zwei unabhängige Windungszahlen. Der erste Teil gilt für
    jeden Raum mit einer Dreiheit 1 + A + A² = 0.
  * Zu Satz 1 bis 3: welche überall gleichen Moden bei den vier möglichen Drehregeln bleiben, nämlich
    alle vier, keine, keine und zwei Komponenten, auch für reelle und komplexe Moden.
  * Satz 4 für alle Verbindungen von Feldern: Ist die Hyperladung (oder die elektrische Ladung) null,
    so lässt die Dreiheit eine Verbindung genau dann stehen, wenn B − L durch drei teilbar ist. Der
    Majorana-Term bekommt die Phase ω² und ist verboten; ein zweites Vakuumfeld hebt das Verbot genau
    dann auf, wenn sein B − L nicht durch drei teilbar ist.
  * Satz 6, der Rechenweg: Setzt man das rechte Feld in seinem Minimum ein, so bleibt für das linke der
    Massenterm λ'R₀ und die Selbstkopplung −λ'(1 + λ'/2λ₀).
  * Satz 8, zwei Teile: Die Verbindung, in der jeder von 2G Zuständen einmal vorkommt, ist bis auf einen
    Faktor eindeutig (für jedes G), und die Dreiheit lässt sie genau für G = 3, 6, … stehen.

  Nicht Gegenstand des Beweises: dass ein gedrehter Ort ein anderer ist (Setzung); dass die Regeln aus
  Dok. 409 gelten; welche Vakuumfelder es gibt; dass D unter Drehungen von Raum, Zeit und
  Generationen gleich bleibt; und alle Zahlen für M_R, M_U, v und die Masse des Higgs-Teilchens.
-/
import FfgftPilot.Dok424
import FfgftPilot.Dok425

namespace FfgftPilot.Dok427
open Lean.Grind FfgftPilot.Determinante FfgftPilot.Dok421Winkel FfgftPilot.Dok429 FfgftPilot.Dok425
set_option grind.warning false

/-! ## Satz 7: gerade und ungerade Zahl von Teilchen -/

/-- Satz 7. Eine Verbindung bestehe aus q Quarks, r Antiquarks, l Leptonen und k Antileptonen. Sie sei
    farblos, also B = (q − r)/3 eine ganze Zahl. Dann ist die Zahl aller Teilchen genau dann gerade,
    wenn B − L mit L = l − k gerade ist. -/
theorem Satz7 (q r l k : Nat) (B L : Int) (hB : (q : Int) - r = 3 * B) (hL : L = (l : Int) - k) :
    (q + r + l + k) % 2 = 0 ↔ (B - L) % 2 = 0 := by omega

section
variable {α : Type} [CommRing α]

/-- p Zustände mit der Phase ω und m mit der Gegenphase ω² bekommen zusammen genau dann keine Phase,
    wenn p − m durch drei teilbar ist; in jedem Ring mit 3 ≠ 0. -/
theorem Phase_eins (h3 : (3 : α) ≠ 0) (w : α) (hw : w * w + w + 1 = 0) (p m : Nat) :
    w ^ p * (w * w) ^ m = 1 ↔ ((p : Int) - m) % 3 = 0 := by
  -- ω = (ω²)²
  have e1 : w ^ p * (w * w) ^ m = (w * w) ^ (2 * p + m) := by
    rw [CommRing.pow_add, pot_mal (w * w) 2 p]
    congr 2
    grind +ring
  rw [e1, Gegenphase h3 w hw]
  omega

/-- Farblos heißt: Das Farbzentrum, das jedem Quark die Phase ω und jedem Antiquark ω² gibt, ändert die
    Verbindung nicht. Ist sie nicht null, so ist q − r durch drei teilbar, B also eine ganze Zahl. -/
theorem farblos (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (h3 : (3 : α) ≠ 0) (w : α)
    (hw : w * w + w + 1 = 0) (q r : Nat) (verbindung : α) (h0 : verbindung ≠ 0)
    (h : w ^ q * (w * w) ^ r * verbindung = verbindung) : ∃ B : Int, (q : Int) - r = 3 * B := by
  have h1 : (w ^ q * (w * w) ^ r - 1) * verbindung = 0 := by
    generalize w ^ q * (w * w) ^ r = x at *
    clear hw
    grind +ring
  rcases nullteiler _ _ h1 with h2 | h2
  · have := (Phase_eins h3 w hw q r).1 (CommRing.sub_eq_zero_iff.1 h2)
    exact ⟨((q : Int) - r) / 3, by omega⟩
  · exact absurd h2 h0

end

/-- Folgerung: Ein Feld mit B − L = 3 (das rechte Viererfeld) ist keine Verbindung aus einer geraden
    Zahl von Teilchen. -/
theorem kein_Viererfeld (q r l k : Nat) (B L : Int) (hB : (q : Int) - r = 3 * B)
    (hL : L = (l : Int) - k) (h : B - L = 3) : (q + r + l + k) % 2 = 1 := by omega

/-- Zwei Teilchen haben |B − L| = 0, 2/3, 4/3 oder 2, und jeder dieser Werte kommt vor. Gezählt ist in
    Dritteln: Quark 1, Antiquark −1, Lepton −3, Antilepton 3. An ein Feld mit B − L = 3 (neun Drittel)
    kann ein Paar deshalb nicht koppeln. -/
theorem Paare :
    ([1, -1, -3, 3].all fun a : Int => [1, -1, -3, 3].all fun b : Int =>
      [0, 2, 4, 6].contains (a + b).natAbs) = true ∧
    ([0, 2, 4, 6].all fun n : Nat => [1, -1, -3, 3].any fun a : Int => [1, -1, -3, 3].any fun b : Int =>
      (a + b).natAbs == n) = true := by decide

/-- Gilt auch die Dreiheit genau (B − L durch drei teilbar, Satz 4), so ist B − L bei einer geraden Zahl
    von Teilchen durch sechs teilbar; ungleich null also mindestens 6. -/
theorem durch_sechs (q r l k : Nat) (B L : Int) (hB : (q : Int) - r = 3 * B)
    (hL : L = (l : Int) - k) (gerade : (q + r + l + k) % 2 = 0) (h3 : (B - L) % 3 = 0) :
    (B - L) % 6 = 0 ∧ (B - L ≠ 0 → 6 ≤ (B - L).natAbs) := by omega

/-- Sechs Teilchen mit |B − L| = 6: q Quarks, r Antiquarks, dazu n rechte Neutrinos, e rechte Elektronen
    und d Zustände aus linken Paaren, mit Strich die Antiteilchen. Alle sind dann Leptonen (oder alle
    Antileptonen). Ihre Hyperladungen sind 0, −2 und −1; ist die Summe null, so sind es sechs rechte
    Neutrinos (oder ihre sechs Antiteilchen). -/
theorem sechs_Neutrinos (q r n e d n' e' d' : Nat) (B : Int) (hB : (q : Int) - r = 3 * B)
    (sechs : q + r + n + e + d + n' + e' + d' = 6)
    (h : B - ((n : Int) + e + d - n' - e' - d') = 6 ∨ B - ((n : Int) + e + d - n' - e' - d') = -6)
    (hY : q = 0 → r = 0 → -2 * (e : Int) - d + 2 * e' + d' = 0) : n = 6 ∨ n' = 6 := by omega

/-! ## Der Satz über die Windungszahlen -/

section
variable {T : Type} {K : Type} [CommRing K]

/-- Eine Welle χ auf T ist eine Phase mit χ(x + y) = χ(x)·χ(y), etwa χ(x) = e^(2πi k·x). Hat sie an
    jedem Ort x denselben Wert wie am gedrehten Ort Ax, so ist sie überall 1, sie hat keine Windung.
    Gebraucht wird nur 1 + A + A² = 0 und dass sich jeder Ort durch 3 teilen lässt, wie in ℝ⁴. -/
theorem keine_Windung (R : Raum Int T) (A : T → T) (h : Dreiheit R A) (chi : T → K)
    (welle : ∀ x y, chi (R.pl x y) = chi x * chi y) (start : chi R.o = 1)
    (gleich : ∀ x, chi (A x) = chi x) (teilbar : ∀ x, ∃ y, R.ml 3 y = x) : ∀ x, chi x = 1 := by
  intro x
  obtain ⟨y, rfl⟩ := teilbar x
  -- χ(y)³ = χ(y + Ay + A²y) = 1 und χ(3y) = χ(y)³
  have h1 := congrArg chi (h.drei y)
  rw [welle, welle, gleich, gleich, start] at h1
  have h2 : R.ml 3 y = R.pl (R.pl y y) y := by
    have e1 := R.pl_ml 1 1 y
    have e2 := R.pl_ml (1 + 1) 1 y
    rw [e1, R.eins_ml] at e2
    exact e2
  rw [h2, welle, welle]
  exact h1

end

open FfgftPilot.GitterD4 (V dot M tau)
open FfgftPilot.ZweiHaelften (hA hB)
open FfgftPilot.Dok431Torus (V_ext ham)

/-- Die Wellen e^(2πi k·x) auf dem Träger ℝ⁴/D4: Damit sie sich schließen, muss k·x für jeden Vektor x
    aus D4 eine ganze Zahl sein. Für m = 2k heißt das: Alle vier Einträge sind ganz und haben denselben
    Rest beim Teilen durch 2. -/
def Welle (m : V) : Prop := m.a % 2 = m.b % 2 ∧ m.b % 2 = m.c % 2 ∧ m.c % 2 = m.d % 2

/-- Das ist wirklich diese Bedingung: k·x ist genau dann für alle x aus D4 ganz. -/
theorem Welle_schliesst (m : V) :
    Welle m ↔ ∀ x : V, Dok431Torus.D4 x → dot m x % 2 = 0 := by
  constructor
  · intro ⟨h1, h2, h3⟩ x hx
    have key : ∀ a b : Int, a * b % 2 = (a % 2) * (b % 2) % 2 := fun a b => Int.mul_emod a b 2
    simp only [dot, Dok431Torus.D4] at *
    have k1 := key m.a x.a
    have k2 := key m.b x.b
    have k3 := key m.c x.c
    have k4 := key m.d x.d
    rw [h1, h2, h3] at k1
    rw [h2, h3] at k2
    rw [h3] at k3
    rcases Int.emod_two_eq m.d with h | h <;> rw [h] at k1 k2 k3 k4 <;> omega
  · intro h
    have h1 := h ⟨1, 1, 0, 0⟩ (by unfold Dok431Torus.D4; decide)
    have h2 := h ⟨0, 1, 1, 0⟩ (by unfold Dok431Torus.D4; decide)
    have h3 := h ⟨0, 0, 1, 1⟩ (by unfold Dok431Torus.D4; decide)
    simp only [dot] at h1 h2 h3
    unfold Welle
    omega

/-- Ist ein gedrehter Ort ein anderer Ort, so gibt es keine Bedingung, und eine Welle hat vier
    Windungszahlen: Zu je vier ganzen Zahlen gibt es genau eine Welle, die auf den vier Grundvektoren
    von D4 (den Kreisen) so oft schwingt. -/
theorem vier_Windungszahlen (n₁ n₂ n₃ n₄ : Int) : ∃ m : V, Welle m ∧
    (dot m ⟨1, 1, 0, 0⟩ = 2 * n₁ ∧ dot m ⟨0, -1, 0, 1⟩ = 2 * n₂ ∧ dot m ⟨1, 0, 1, 0⟩ = 2 * n₃ ∧
      dot m ⟨-1, 0, 0, 1⟩ = 2 * n₄) ∧
    ∀ m' : V, dot m' ⟨1, 1, 0, 0⟩ = 2 * n₁ → dot m' ⟨0, -1, 0, 1⟩ = 2 * n₂ →
      dot m' ⟨1, 0, 1, 0⟩ = 2 * n₃ → dot m' ⟨-1, 0, 0, 1⟩ = 2 * n₄ → m' = m := by
  refine ⟨⟨n₁ + n₂ - n₄, n₁ - n₂ + n₄, 2 * n₃ - n₁ - n₂ + n₄, n₁ + n₂ + n₄⟩, ?_, ?_, ?_⟩
  · simp only [Welle]; omega
  · simp only [dot]; omega
  · intro m' h1 h2 h3 h4
    simp only [dot] at h1 h2 h3 h4
    apply V_ext <;> simp only <;> omega

/-- „Gedrehte Orte gelten als derselbe Ort“: Die Welle mit 2k = m hat am Ort x und am Ort, den die
    Drehung D daraus macht, denselben Wert, für jeden Ort x = y/N mit ganzen Zahlen. D ist wie in
    `GitterD4` als 2D gespeichert, deshalb steht hier 4N statt N. -/
def gleiche_Welle (D : M) (m : V) : Prop :=
  ∀ N : Nat, 0 < N → ∀ y : V, (4 * (N : Int)) ∣ (dot m (D.app y) - 2 * dot m y)

/-- Dann ist schon k·Dy = k·y für alle y, denn eine Zahl, die durch beliebig große Zahlen teilbar ist,
    ist null. -/
theorem gleiche_Welle_genau (D : M) (m : V) (h : gleiche_Welle D m) (y : V) :
    dot m (D.app y) = 2 * dot m y := by
  have h1 := h ((dot m (D.app y) - 2 * dot m y).natAbs + 1) (by omega) y
  have h0 : dot m (D.app y) - 2 * dot m y = 0 := by
    generalize dot m (D.app y) - 2 * dot m y = z at h1 ⊢
    obtain ⟨c, hc⟩ := h1
    by_cases hc0 : c = 0
    · rw [hc, hc0, Int.mul_zero]
    · have h2 := congrArg Int.natAbs hc
      rw [Int.natAbs_mul] at h2
      have h3 : (4 * ((z.natAbs + 1 : Nat) : Int)).natAbs * 1 ≤
          (4 * ((z.natAbs + 1 : Nat) : Int)).natAbs * c.natAbs :=
        Nat.mul_le_mul_left _ (by omega)
      omega
  omega

/-- Gälten Orte, die A ineinander dreht, als derselbe Ort, so bliebe keine Windungszahl: Nur die Welle
    ohne Windung hat an beiden Orten denselben Wert. -/
theorem Windungszahlen_A (m : V) : gleiche_Welle hA m ↔ m = ⟨0, 0, 0, 0⟩ := by
  constructor
  · intro h
    have h1 := gleiche_Welle_genau hA m h ⟨1, 0, 0, 0⟩
    have h2 := gleiche_Welle_genau hA m h ⟨0, 1, 0, 0⟩
    have h3 := gleiche_Welle_genau hA m h ⟨0, 0, 1, 0⟩
    have h4 := gleiche_Welle_genau hA m h ⟨0, 0, 0, 1⟩
    simp only [dot, M.app, hA] at h1 h2 h3 h4
    apply V_ext <;> simp only <;> omega
  · rintro rfl N _ y
    simp [dot]

/-- Gälten Orte, die A und B zusammen ineinander drehen (AB = τ vertauscht x₁, x₂, x₃ reihum und hält x₄
    fest), als derselbe Ort, so blieben genau zwei: Die Wellen sind dann
    k = r·(½, ½, ½, ½) + s·(0, 0, 0, 1) mit zwei ganzen Zahlen r und s, die eindeutig sind. -/
theorem Windungszahlen_AB (m : V) (hm : Welle m) : hA.mul hB = tau ∧
    (gleiche_Welle tau m ↔ ∃ r s : Int, m = ⟨r, r, r, r + 2 * s⟩ ∧
      ∀ r' s' : Int, m = ⟨r', r', r', r' + 2 * s'⟩ → r' = r ∧ s' = s) := by
  refine ⟨by decide +kernel, ?_⟩
  constructor
  · intro h
    have h1 := gleiche_Welle_genau tau m h ⟨1, 0, 0, 0⟩
    have h2 := gleiche_Welle_genau tau m h ⟨0, 1, 0, 0⟩
    simp only [dot, M.app, tau] at h1 h2
    simp only [Welle] at hm
    refine ⟨m.a, (m.d - m.a) / 2, ?_, ?_⟩
    · apply V_ext <;> simp only <;> omega
    · intro r' s' h'
      have ha := congrArg V.a h'
      have hd := congrArg V.d h'
      simp only at ha hd
      omega
  · rintro ⟨r, s, rfl, _⟩ N _ y
    refine ⟨0, ?_⟩
    have e1 : dot ⟨r, r, r, r + 2 * s⟩ (tau.app y) = 2 * dot ⟨r, r, r, r + 2 * s⟩ y := by
      simp only [dot, M.app, tau]
      grind +ring
    omega

/-- Zu Satz 1 bis 3, überall gleiche Moden: Eine Drehung wirkt auf die vier Komponenten Ψ eines Paars
    als Ψ ↦ a·Ψ·c̄, wobei a und c entweder 1 oder q̄ sind, q = ½(−1 − i − j − k). Überall gleich darf nur
    sein, was die Drehung nicht ändert. Ist nur c = q̄ (Ψ = Ψq) oder nur a = q̄ (Ψ = q̄Ψ), so bleibt
    nichts; sind es beide (Ψ = q̄Ψq), so bleiben zwei Komponenten, x₄ und eine längs der Achse
    (1, 1, 1). Ohne Drehung bleiben alle vier. Hier stehen 2q und 2q̄. -/
theorem ueberall_gleiche_Moden (x : V) :
    (ham x ⟨-1, -1, -1, -1⟩ = Dok431Torus.vielf 2 x → x = ⟨0, 0, 0, 0⟩) ∧
    (ham ⟨-1, 1, 1, 1⟩ x = Dok431Torus.vielf 2 x → x = ⟨0, 0, 0, 0⟩) ∧
    (ham (ham ⟨-1, 1, 1, 1⟩ x) ⟨-1, -1, -1, -1⟩ = Dok431Torus.vielf 4 x ↔ x.b = x.c ∧ x.c = x.d) := by
  refine ⟨?_, ?_, ?_⟩
  · intro h
    have ha := congrArg V.a h
    have hb := congrArg V.b h
    have hc := congrArg V.c h
    have hd := congrArg V.d h
    simp only [ham, Dok431Torus.vielf] at ha hb hc hd
    apply V_ext <;> simp only <;> omega
  · intro h
    have ha := congrArg V.a h
    have hb := congrArg V.b h
    have hc := congrArg V.c h
    have hd := congrArg V.d h
    simp only [ham, Dok431Torus.vielf] at ha hb hc hd
    apply V_ext <;> simp only <;> omega
  · constructor
    · intro h
      have hb := congrArg V.b h
      have hc := congrArg V.c h
      have hd := congrArg V.d h
      simp only [ham, Dok431Torus.vielf] at hb hc hd
      omega
    · intro ⟨h1, h2⟩
      apply V_ext <;> simp only [ham, Dok431Torus.vielf] <;> omega

/-- Dasselbe für Komponenten aus einem beliebigen kommutativen Ring, in dem man 2 und 3 kürzen darf, also
    auch für reelle und komplexe Moden. Ist Ψ = Ψq oder Ψ = q̄Ψ, so ist Ψ = 0; ist Ψ = q̄Ψq, so sind genau
    die drei Komponenten zu i, j und k gleich, und zwei Zahlen bleiben frei. Hier stehen wieder 2q und 2q̄. -/
theorem ueberall_gleiche_Moden_allgemein {K : Type} [CommRing K] (zwei : ∀ s : K, 2 * s = 0 → s = 0)
    (drei : ∀ s : K, 3 * s = 0 → s = 0) (p : Dok424.H K) :
    (Dok424.H.mal p ⟨-1, -1, -1, -1⟩ = Dok424.H.vielf 2 p → p = Dok424.H.null) ∧
    (Dok424.H.mal ⟨-1, 1, 1, 1⟩ p = Dok424.H.vielf 2 p → p = Dok424.H.null) ∧
    (Dok424.H.mal (Dok424.H.mal ⟨-1, 1, 1, 1⟩ p) ⟨-1, -1, -1, -1⟩ = Dok424.H.vielf 4 p ↔
      p.x = p.y ∧ p.y = p.z) := by
  have vier : ∀ s : K, 4 * s = 0 → s = 0 := fun s h => zwei s (zwei _ (by rw [← h]; grind +ring))
  have zwoelf : ∀ s : K, 12 * s = 0 → s = 0 := fun s h => drei s (vier _ (by rw [← h]; grind +ring))
  obtain ⟨r, x, y, z⟩ := p
  refine ⟨?_, ?_, ?_⟩
  · intro h
    -- von rechts mit 2q̄ − 2 malnehmen: (2q − 2)(2q̄ − 2) = 12
    have h' := congrArg (fun s => Dok424.H.mal s ⟨-3, 1, 1, 1⟩) h
    simp only [Dok424.H.mal, Dok424.H.vielf, Dok424.H.mk.injEq] at h'
    obtain ⟨h1, h2, h3, h4⟩ := h'
    simp only [Dok424.H.null, Dok424.H.mk.injEq]
    refine ⟨zwoelf r ?_, zwoelf x ?_, zwoelf y ?_, zwoelf z ?_⟩ <;> clear zwei drei vier zwoelf h
    · clear h2 h3 h4; grind +ring
    · clear h1 h3 h4; grind +ring
    · clear h1 h2 h4; grind +ring
    · clear h1 h2 h3; grind +ring
  · intro h
    -- von links mit 2q − 2 malnehmen
    have h' := congrArg (fun s => Dok424.H.mal ⟨-3, -1, -1, -1⟩ s) h
    simp only [Dok424.H.mal, Dok424.H.vielf, Dok424.H.mk.injEq] at h'
    obtain ⟨h1, h2, h3, h4⟩ := h'
    simp only [Dok424.H.null, Dok424.H.mk.injEq]
    refine ⟨zwoelf r ?_, zwoelf x ?_, zwoelf y ?_, zwoelf z ?_⟩ <;> clear zwei drei vier zwoelf h
    · clear h2 h3 h4; grind +ring
    · clear h1 h3 h4; grind +ring
    · clear h1 h2 h4; grind +ring
    · clear h1 h2 h3; grind +ring
  · simp only [Dok424.H.mal, Dok424.H.vielf, Dok424.H.mk.injEq]
    constructor
    · intro ⟨h1, h2, h3, h4⟩
      -- die drei Komponenten rücken reihum weiter
      have e1 : x - y = 0 := vier _ (by clear zwei drei vier zwoelf h1; first | (clear h3 h4; grind +ring) | (clear h2 h4; grind +ring) | (clear h2 h3; grind +ring))
      have e2 : y - z = 0 := vier _ (by clear zwei drei vier zwoelf h1 e1; first | (clear h3 h4; grind +ring) | (clear h2 h4; grind +ring) | (clear h2 h3; grind +ring))
      exact ⟨CommRing.sub_eq_zero_iff.1 e1, CommRing.sub_eq_zero_iff.1 e2⟩
    · intro ⟨h1, h2⟩
      subst h1; subst h2
      clear zwei drei vier zwoelf
      refine ⟨?_, ?_, ?_, ?_⟩ <;> grind +ring

/-! ## Satz 4: Dirac oder Majorana -/

section
variable {α : Type} [CommRing α]

/-- Satz 4. Dreht die Dreiheit den zweiten Index mit, so bekommt jedes Feld mit T₃ = ½ die Phase ω und
    jedes mit T₃ = −½ die Phase ω² (T₃ ist T₃R in der ersten Lesart, T₃L oder T₃R in der dritten). Eine
    Verbindung habe p Felder der ersten und m der zweiten Art und zusammen B − L = z. Ihre Hyperladung
    2T₃R + (B − L), in der dritten Lesart das Doppelte der elektrischen Ladung, sei null:
    p − m + z = 0. Dann lässt die Dreiheit sie genau dann stehen, wenn z durch drei teilbar ist.
    B − L bleibt also modulo 3 erhalten. -/
theorem Satz4 (h3 : (3 : α) ≠ 0) (w : α) (hw : w * w + w + 1 = 0) (p m : Nat) (z : Int)
    (neutral : (p : Int) - m + z = 0) : w ^ p * (w * w) ^ m = 1 ↔ z % 3 = 0 := by
  rw [Phase_eins h3 w hw]
  omega

/-- Die Phase selbst ist (ω²)^z, also e^(−2πi(B − L)/3), hier für z ≥ 0. -/
theorem Satz4_Phase (w : α) (hw : w * w + w + 1 = 0) (p m z : Nat)
    (neutral : (p : Int) - m + z = 0) : w ^ p * (w * w) ^ m = (w * w) ^ z := by
  obtain rfl : m = p + z := by omega
  have h : ∀ n : Nat, w ^ n * (w * w) ^ n = 1 := by
    intro n
    induction n with
    | zero => rw [CommRing.pow_zero, CommRing.pow_zero, CommRing.mul_one]
    | succ n ih =>
      rw [CommRing.pow_succ, CommRing.pow_succ]
      generalize w ^ n = x at *
      generalize (w * w) ^ n = y at *
      have : x * w * (y * (w * w)) = x * y * (w * w * w) := by grind +ring
      rw [this, ih]
      grind +ring
  rw [CommRing.pow_add, ← CommRing.mul_assoc, h, CommRing.one_mul]

/-- Der Majorana-Term verbindet zwei rechte Neutrinos (T₃R = ½, B − L = −1). Er ist neutral, bekommt
    aber die Phase ω² ≠ 1 und ist deshalb verboten. -/
theorem Majorana_verboten (h3 : (3 : α) ≠ 0) (w : α) (hw : w * w + w + 1 = 0) :
    w ^ 2 * (w * w) ^ 0 ≠ 1 := by
  intro h
  have := (Satz4 h3 w hw 2 0 (-2) (by decide)).1 h
  exact absurd this (by decide)

end

/-- Satz 4, zweite Lesart: Dreht die Dreiheit den zweiten Index nicht mit, so bekommt jedes Feld die
    Phase 1 und damit auch jede Verbindung, gleich aus wie vielen Feldern. Der Majorana-Term aus zwei
    rechten Neutrinos bleibt dann stehen, er ist erlaubt. -/
theorem Satz4_ohne_Mitdrehen {α : Type} [CommRing α] (p m : Nat) : (1 : α) ^ p * ((1 : α) * 1) ^ m = 1 := by
  rw [CommRing.mul_one, eins_pot, eins_pot, CommRing.mul_one]

/-- Ein zweites Vakuumfeld mit B − L = c und Hyperladung null darf in den Majorana-Term beliebig oft
    eingesetzt werden. Es hebt das Verbot genau dann auf, wenn c nicht durch drei teilbar ist, also zum
    Beispiel für c = 1 oder 2, aber nicht für c = 3. -/
theorem zweites_Vakuumfeld (c : Int) : (∃ n : Nat, (-2 + n * c) % 3 = 0) ↔ c % 3 ≠ 0 := by
  constructor
  · rintro ⟨n, h⟩ hc
    have : ((n : Int) * c) % 3 = 0 := by rw [Int.mul_emod, hc, Int.mul_zero, Int.zero_emod]
    omega
  · intro h
    have h1 : c % 3 = 1 ∨ c % 3 = 2 := by omega
    rcases h1 with h1 | h1
    · exact ⟨2, by omega⟩
    · exact ⟨1, by omega⟩

/-! ## Satz 6 und Satz 8: die algebraischen Teile -/

section
variable {α : Type} [CommRing α]

/-- Das Potential aus Satz 6 mit L = |n_L|², R = |n_R|² und m² = λ₀R₀; mit 2 malgenommen. -/
def V2 (l0 ls R0 L R : α) : α :=
  -(2 * (l0 * R0) * (L + R)) + l0 * ((L + R) * (L + R)) + 2 * (ls * (L * R))

/-- Satz 6, der Rechenweg. Bei festem L liegt das Minimum bei R = R₀ − L − (λ'/λ₀)L. Setzt man das ein,
    so bleibt V = const + λ'R₀·L − λ'(1 + λ'/(2λ₀))·L²: Die Selbstkopplung des linken Felds ist −λ' bis
    auf ein kleines Glied und verschwindet mit λ'. Alles ist mit 2λ₀ malgenommen. -/
theorem Satz6_Einsetzen (l0 ls R0 L R : α) (hR : l0 * R = l0 * R0 - l0 * L - ls * L) :
    l0 * V2 l0 ls R0 L R =
      -(l0 * l0 * (R0 * R0)) + 2 * (l0 * ls * R0) * L - ls * (2 * l0 + ls) * (L * L) := by
  have e : l0 * V2 l0 ls R0 L R = -(2 * (l0 * R0) * (l0 * L + l0 * R)) +
      (l0 * L + l0 * R) * (l0 * L + l0 * R) + 2 * (ls * (L * (l0 * R))) := by
    clear hR
    unfold V2
    grind +ring
  rw [e, hR]
  clear hR e
  grind +ring

/-- Dass dort das Minimum liegt: Weicht R um r davon ab, so wächst das Potential um λ₀r². -/
theorem Satz6_Minimum (l0 ls R0 L R r : α) (hR : l0 * R = l0 * R0 - l0 * L - ls * L) :
    V2 l0 ls R0 L (R + r) = V2 l0 ls R0 L R + l0 * (r * r) := by
  have e : V2 l0 ls R0 L (R + r) - V2 l0 ls R0 L R - l0 * (r * r) =
      2 * r * (l0 * R - (l0 * R0 - l0 * L - ls * L)) := by
    clear hR
    unfold V2
    grind +ring
  rw [hR, CommRing.sub_self, CommRing.mul_zero] at e
  generalize V2 l0 ls R0 L (R + r) = x at *
  generalize V2 l0 ls R0 L R = y at *
  clear hR
  grind +ring

/-- Satz 8, die Eindeutigkeit, für jedes G: Eine Verbindung von 2G Teilchen, die in jedem linear ist und
    null wird, wenn zwei benachbarte im selben Zustand sind, ist auf 2G Zuständen bis auf einen Faktor
    die Determinante. Der Faktor ist ihr Wert, wenn jeder Zustand genau einmal vorkommt. -/
theorem Satz8_eindeutig (G : Nat) (F : List (Nat → α) → α) (hF : Wechselnd F)
    (teilchen : List (Nat → α)) (h2G : teilchen.length = 2 * G)
    (hz : ∀ v ∈ teilchen, ∀ j, 2 * G ≤ j → v j = 0) :
    F teilchen = det (2 * G) 0 teilchen * F (zeilen eins 0 (2 * G)) :=
  det_eindeutig (2 * G) 0 hF teilchen (fun v hv j hj => hz v hv j (by omega)) (by omega)

/-- Satz 8, die Dreiheit: Jedes der 2G rechten Neutrinos bekommt die Phase ω. Zusammen ist sie genau
    dann eins, wenn G durch drei teilbar ist. -/
theorem Satz8_Dreiheit (h3 : (3 : α) ≠ 0) (w : α) (hw : w * w + w + 1 = 0) (G : Nat) :
    w ^ (2 * G) = 1 ↔ G % 3 = 0 := by
  have h := Phase_eins h3 w hw (2 * G) 0
  rw [CommRing.pow_zero, CommRing.mul_one] at h
  rw [h]
  omega

end

end FfgftPilot.Dok427
