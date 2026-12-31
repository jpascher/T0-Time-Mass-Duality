/-
  Dok. 434, Sätze 14 bis 20 (Farbe und Generation, Energie des Feldes, gemeinsame Kopplung)

  Bewiesen (im Lean-Prüfkern, ohne Mathlib), für jeden kommutativen Ring oder jeden geordneten Ring:
  * Satz 14: Dreiheit D und Phase S vertauschen bis auf eine dritte Einheitswurzel. Was mit beiden
    vertauscht, wirkt in jedem Farbeintrag als Zahl, also auf alle drei Generationen gleich (a). Was
    zusätzlich zur Farbe die Dreiheit achtet, ist c₀ + c₁D + c₂D², und zwei solche Matrizen vertauschen
    miteinander (b). Ist es außerdem diagonal in den Lagen, so ist es eine Zahl (c).
  * Satz 15: Die neun Paare von Phasen sind verschieden, und eine Form, die beide Symmetrien achtet, hat
    keine gemischten Glieder. Die Phasen von D^aS^b lassen sich in die Zustände hineinnehmen.
  * Satz 16 für endlich viele Stellen: Gradient und Potential zusammen sind mindestens n·min V, und
    Gleichheit gilt nur, wenn überall der Gradient null und V im Minimum ist.
  * Satz 17: Σ|x_j|² = 3Σ|y_a|²; aus der Stützgeraden folgt Σh(t_j) ≤ 3h(Mittel); Σg_a²N_a ≤ g_q²ΣN_a.
  * Satz 18: Summe und Produkt der Massenquadrate mit einer Verbindung; die Reihenfolge
    c₁₂ ≥ c₁₃ ≥ c₂₃ der Mittelwerte einer Größe mit fallender Steigung.
  * Satz 19: det K; die Formel für det[H_u,H_d]; der gemeinsame masselose Zustand.
  * Satz 20: A⁻¹VB = R_u⁻¹N_u⁻¹N_dR_d in jeder Gruppe; die Spalten einer zirkulanten Matrix haben gleiche
    Längen und gleiche Skalarprodukte.

  Nicht Gegenstand des Beweises: die Wellen auf dem Torus und dass die Dreiheit an den Lagen aus Dok. 433
  so wirkt wie hier angesetzt (nach dem Kürzen ihrer Phasen); Integrale statt Summen bei Satz 16; dass h
  eine Stützgerade hat und die Ableitung in Satz 18; Singulärwertzerlegungen; alle Zahlen und Vergleiche
  mit Messwerten. Satz 21 (Intervallrechnung) steht nur im Prüfskript.
-/
import FfgftPilot.Dok434Leer
import FfgftPilot.Ordnung

namespace FfgftPilot.Dok434Auswahl
open Lean.Grind
open FfgftPilot.Dok434Leer
set_option grind.warning false
set_option maxHeartbeats 4000000

section Ring
variable {α : Type} [CommRing α]

/-! ## Satz 14 -/

/-- Durch 3 darf gekürzt werden. In den komplexen Zahlen gilt das. -/
def Drei (α : Type) [CommRing α] : Prop := ∀ a : α, 3 * a = 0 → a = 0

/-- Aus w·x = x folgt x = 0, wenn w eine echte dritte Einheitswurzel ist. -/
theorem phase_weg (h3 : Drei α) (w x : α) (hw : w ^ 2 + w + 1 = 0) (h : w * x = x) : x = 0 := by
  apply h3; grind +ring

/-- Dasselbe mit w². -/
theorem phase_weg2 (h3 : Drei α) (w x : α) (hw : w ^ 2 + w + 1 = 0) (h : w ^ 2 * x = x) : x = 0 := by
  apply h3; grind +ring

/-- Die Phase S zählt die Lage: 1, w, w². -/
def phaseS (w : α) : M3 α := diag 1 w (w ^ 2)

/-- D·S und S·D unterscheiden sich um den Faktor w² (das ist 1/w). -/
theorem Satz14_vertausch (w : α) (hw : w ^ 2 + w + 1 = 0) :
    (weiter : M3 α).mal (phaseS w) = (diag (w ^ 2) (w ^ 2) (w ^ 2)).mal ((phaseS w).mal weiter) := by
  simp only [M3.mal, weiter, phaseS, diag, M3.mk.injEq]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind +ring

/-- Was mit D und S vertauscht, ist eine Zahl mal die Eins. -/
theorem Satz14_zahl (h3 : Drei α) (w : α) (hw : w ^ 2 + w + 1 = 0) (M : M3 α)
    (hD : (weiter : M3 α).mal M = M.mal weiter) (hS : (phaseS w).mal M = M.mal (phaseS w)) :
    ∃ c, M = diag c c c := by
  obtain ⟨c₀, c₁, c₂, rfl⟩ := (Satz3_a M).1 hD
  simp only [zirkulant, phaseS, diag, M3.mal, M3.mk.injEq] at hS
  obtain ⟨-, h1, h2, -, -, -, -, -, -⟩ := hS
  have e2 : c₂ = 0 := phase_weg h3 w c₂ hw (by grind +ring)
  have e1 : c₁ = 0 := phase_weg2 h3 w c₁ hw (by grind +ring)
  subst e1; subst e2
  exact ⟨c₀, rfl⟩

/-- Satz 14 (a): Eine Matrix auf den neun Zuständen sei nach Farbeinträgen (a,b) zerlegt, C a b wirkt auf die
    Generationen. Vertauscht sie mit D und S, so ist jeder Eintrag eine Zahl: eine Farbmatrix c a b,
    gleich für alle drei Generationen. -/
theorem Satz14_a (h3 : Drei α) (w : α) (hw : w ^ 2 + w + 1 = 0) (C : Fin 3 → Fin 3 → M3 α)
    (hD : ∀ a b, (weiter : M3 α).mal (C a b) = (C a b).mal weiter)
    (hS : ∀ a b, (phaseS w).mal (C a b) = (C a b).mal (phaseS w)) :
    ∃ c : Fin 3 → Fin 3 → α, ∀ a b, C a b = diag (c a b) (c a b) (c a b) :=
  ⟨fun a b => Classical.choose (Satz14_zahl h3 w hw _ (hD a b) (hS a b)),
   fun a b => Classical.choose_spec (Satz14_zahl h3 w hw _ (hD a b) (hS a b))⟩

/-- Satz 14 (a), Takt: Er lässt p stehen und macht q zum Gittervektor. Von den Phasen a·m + b·n bleiben
    genau die mit b = 0. -/
theorem Satz14_takt : ∀ a b : Fin 3, (∀ m n : Fin 3, a * m + b * n = a * m) ↔ b = 0 := by decide

/-- Satz 14 (b): Zwei Kopplungen, die die Dreiheit achten, vertauschen miteinander: keine Mischung. -/
theorem Satz14_b (M N : M3 α) (hM : (weiter : M3 α).mal M = M.mal weiter)
    (hN : (weiter : M3 α).mal N = N.mal weiter) : M.mal N = N.mal M := by
  obtain ⟨a₀, a₁, a₂, rfl⟩ := (Satz3_a M).1 hM
  obtain ⟨b₀, b₁, b₂, rfl⟩ := (Satz3_a N).1 hN
  simp only [zirkulant, M3.mal, M3.mk.injEq]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind +ring

/-- Satz 14 (c): Lässt sie außerdem die Lage stehen, so gibt sie allen drei Generationen dieselbe Masse. -/
theorem Satz14_c (d₀ d₁ d₂ : α)
    (h : (weiter : M3 α).mal (diag d₀ d₁ d₂) = (diag d₀ d₁ d₂).mal weiter) : d₀ = d₁ ∧ d₁ = d₂ := by
  obtain ⟨c₀, c₁, c₂, h⟩ := (Satz3_a _).1 h
  simp only [zirkulant, diag, M3.mk.injEq] at h
  obtain ⟨rfl, -, -, -, rfl, -, -, -, rfl⟩ := h
  exact ⟨rfl, rfl⟩

/-! ## Satz 15 -/

/-- w^k für k = 0, 1, 2. -/
def hoch (w : α) (k : Fin 3) : α := if k = 0 then 1 else if k = 1 then w else w ^ 2

/-- Beim Vertauschen mit D bekommt D^aS^b die Phase b, mit S die Phase −a. Die Paare sind verschieden. -/
theorem Satz15_paare : ∀ a b a' b' : Fin 3, (b = b' ∧ 0 - a = 0 - a') → (a = a' ∧ b = b') := by decide

theorem nichtNull : ∀ k : Fin 3, k ≠ 0 → k = 1 ∨ k = 2 := by decide

/-- Satz 15: E sei die Form der Energie zwischen den Kopplungen (a,b) und (a',b'). Achtet sie beide
    Symmetrien, so verschwinden alle gemischten Glieder. -/
theorem Satz15 (h3 : Drei α) (w : α) (hw : w ^ 2 + w + 1 = 0) (E : Fin 3 × Fin 3 → Fin 3 × Fin 3 → α)
    (hD : ∀ x y, hoch w (x.2 - y.2) * E x y = E x y) (hS : ∀ x y, hoch w (y.1 - x.1) * E x y = E x y) :
    ∀ x y, x ≠ y → E x y = 0 := by
  have key : ∀ (k : Fin 3) (e : α), k ≠ 0 → hoch w k * e = e → e = 0 := by
    intro k e hk h
    have hk' : k = 1 ∨ k = 2 := nichtNull k hk
    rcases hk' with rfl | rfl
    · exact phase_weg h3 w e hw (by simpa [hoch] using h)
    · exact phase_weg2 h3 w e hw (by simpa [hoch] using h)
  have hz : ∀ i j : Fin 3, i - j = 0 → i = j := by decide
  intro x y hne
  by_cases h2 : x.2 = y.2
  · have h1 : y.1 - x.1 ≠ 0 := fun h => hne (Prod.ext (hz _ _ h).symm h2)
    exact key _ _ h1 (hS x y)
  · exact key _ _ (fun h => h2 (hz _ _ h)) (hD x y)

/-- Die Phasen a·i eines einzelnen D^aS lassen sich in die Zustände nehmen (p), übrig bleibt eine
    gemeinsame Phase k. -/
theorem Satz15_phasen : ∀ a : Fin 3, ∃ (p : Fin 3 → Fin 3) (k : Fin 3), ∀ i, a * i = p (i + 1) - p i + k := by
  intro a
  refine ⟨fun i => a * i * (i - 1) * 2, 0, ?_⟩
  revert a; decide

/-! ## Satz 17, der algebraische Teil -/

/-- Σ|x_j|² = 3Σ|y_a|² für x_j = y₀ + w^j y₁ + w^(−j) y₂. Der Strich steht für das konjugierte. -/
theorem Satz17_summe (w y0 y1 y2 z0 z1 z2 : α) (hw : w ^ 2 + w + 1 = 0) :
    (y0 + y1 + y2) * (z0 + z1 + z2) + (y0 + w * y1 + w ^ 2 * y2) * (z0 + w ^ 2 * z1 + w * z2)
      + (y0 + w ^ 2 * y1 + w * y2) * (z0 + w * z1 + w ^ 2 * z2) = 3 * (y0 * z0 + y1 * z1 + y2 * z2) := by
  grind +ring

/-! ## Satz 18, der algebraische Teil -/

/-- M = (m₁, x; 0, m₂): Die Spur von M·M† ist m₁² + m₂² + |x|², die Determinante bleibt (m₁m₂)². -/
theorem Satz18_zwei (m1 m2 x y : α) :
    (m1 * m1 + x * y) + m2 * m2 = m1 * m1 + m2 * m2 + x * y ∧
    (m1 * m1 + x * y) * (m2 * m2) - (x * m2) * (m2 * y) = (m1 * m2) * (m1 * m2) := by
  constructor <;> grind +ring

/-! ## Satz 19 -/

/-- K = 1 + uX + vX^T, v steht für das konjugierte von u. -/
def kopplung (u v : α) : M3 α := ⟨1, u, v, v, 1, u, u, v, 1⟩
def det (M : M3 α) : α :=
  M.a00 * (M.a11 * M.a22 - M.a12 * M.a21) - M.a01 * (M.a10 * M.a22 - M.a12 * M.a20)
    + M.a02 * (M.a10 * M.a21 - M.a11 * M.a20)
def minus (A B : M3 α) : M3 α :=
  ⟨A.a00 - B.a00, A.a01 - B.a01, A.a02 - B.a02, A.a10 - B.a10, A.a11 - B.a11, A.a12 - B.a12,
   A.a20 - B.a20, A.a21 - B.a21, A.a22 - B.a22⟩

/-- det K = 1 + u³ + ū³ − 3|u|². -/
theorem Satz19_detK (u v : α) : det (kopplung u v) = 1 + u ^ 3 + v ^ 3 - 3 * (u * v) := by
  simp only [det, kopplung]; grind +ring

/-- Der Kommutator in den drei Differenzen p = n₀d₁−n₁d₀, q = n₀d₂−n₂d₀, r = n₁d₂−n₂d₁. -/
def komm (u v Q0 Q1 Q2 p q r : α) : M3 α :=
  ⟨(-Q2*u^3 + Q2*v^3)*p + (Q1*u^3 - Q1*v^3)*q + (Q1*u^3 - Q1*v^3 + Q2*u^3 - Q2*v^3)*r,
   (-Q0*u^2*v + Q0*u - Q1*u^2*v + Q1*u - Q2*u^4 + Q2*v^2)*p + (-Q0*u^2*v + Q0*v^2 + Q1*u^2*v - Q1*u*v^3 - Q2*u^2*v + Q2*v^2)*q + (-Q0*u^2*v + Q0*u*v^3 + Q1*u^2*v - Q1*v^2 + Q2*u^2*v - Q2*v^2)*r,
   (Q0*u^2 - Q0*u*v^2 + Q1*u^2 - Q1*u*v^2 - Q2*u^3*v + Q2*u*v^2)*p + (-Q0*u*v^2 + Q0*v + Q1*u^2 - Q1*v^4 - Q2*u*v^2 + Q2*v)*q + (-Q0*u^3*v + Q0*u*v^2 + Q1*u^2 - Q1*u*v^2 + Q2*u^2 - Q2*u*v^2)*r,
   (Q0*u*v^2 - Q0*v + Q1*u*v^2 - Q1*v - Q2*u^2 + Q2*v^4)*p + (-Q0*u^2 + Q0*u*v^2 + Q1*u^3*v - Q1*u*v^2 - Q2*u^2 + Q2*u*v^2)*q + (-Q0*u^3*v + Q0*u*v^2 + Q1*u^2 - Q1*u*v^2 + Q2*u^2 - Q2*u*v^2)*r,
   (-Q2*u^3 + Q2*v^3)*p + (-Q0*u^3 + Q0*v^3 - Q2*u^3 + Q2*v^3)*q + (-Q0*u^3 + Q0*v^3)*r,
   (Q0*u^2*v - Q0*v^2 + Q1*u^2*v - Q1*v^2 - Q2*u^2*v + Q2*u*v^3)*p + (-Q0*u^2*v + Q0*v^2 + Q1*u^2*v - Q1*u*v^3 - Q2*u^2*v + Q2*v^2)*q + (-Q0*u^4 + Q0*v^2 - Q1*u^2*v + Q1*u - Q2*u^2*v + Q2*u)*r,
   (Q0*u^2*v - Q0*v^2 + Q1*u^2*v - Q1*v^2 - Q2*u^2*v + Q2*u*v^3)*p + (Q0*u^2*v - Q0*u + Q1*u^4 - Q1*v^2 + Q2*u^2*v - Q2*u)*q + (-Q0*u^2*v + Q0*u*v^3 + Q1*u^2*v - Q1*v^2 + Q2*u^2*v - Q2*v^2)*r,
   (Q0*u^2 - Q0*u*v^2 + Q1*u^2 - Q1*u*v^2 - Q2*u^3*v + Q2*u*v^2)*p + (-Q0*u^2 + Q0*u*v^2 + Q1*u^3*v - Q1*u*v^2 - Q2*u^2 + Q2*u*v^2)*q + (-Q0*u^2 + Q0*v^4 + Q1*u*v^2 - Q1*v + Q2*u*v^2 - Q2*v)*r,
   (Q0*u^3 - Q0*v^3 + Q1*u^3 - Q1*v^3)*p + (Q1*u^3 - Q1*v^3)*q + (-Q0*u^3 + Q0*v^3)*r⟩

/-- K·N·K für eine Quarksorte, n die Quadrate der rechten Normierung. -/
def sorteH (u v n0 n1 n2 : α) : M3 α := ((kopplung u v).mal (diag n0 n1 n2)).mal (kopplung u v)

/-- Erster Schritt: A·Q·B − B·Q·A hängt nur von den drei Differenzen ab, Q die Quadrate der linken
    Normierung. -/
theorem Satz19_komm (u v Q0 Q1 Q2 n0 n1 n2 d0 d1 d2 : α) :
    minus (((sorteH u v n0 n1 n2).mal (diag Q0 Q1 Q2)).mal (sorteH u v d0 d1 d2))
          (((sorteH u v d0 d1 d2).mal (diag Q0 Q1 Q2)).mal (sorteH u v n0 n1 n2))
      = komm u v Q0 Q1 Q2 (n0 * d1 - n1 * d0) (n0 * d2 - n2 * d0) (n1 * d2 - n2 * d1) := by
  simp only [minus, sorteH, komm, M3.mal, diag, kopplung, M3.mk.injEq]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind +ring

/-- Zweiter Schritt: die Determinante. -/
theorem Satz19_det (u v Q0 Q1 Q2 p q r : α) :
    det (komm u v Q0 Q1 Q2 p q r)
      = p * q * r * (u ^ 3 - v ^ 3) * (1 + u ^ 3 + v ^ 3 - 3 * (u * v)) ^ 2
        * ((u * v - 1) * (Q0 ^ 2 * Q1 + Q0 ^ 2 * Q2 + Q1 ^ 2 * Q0 + Q1 ^ 2 * Q2 + Q2 ^ 2 * Q0 + Q2 ^ 2 * Q1)
           + Q0 * Q1 * Q2 * (u ^ 3 + v ^ 3 - 2)) := by
  simp only [det, komm]; grind +ring

/-- Die linken Faktoren q_i gehen aus jeder Zeile und jeder Spalte heraus. -/
theorem Satz19_links (q0 q1 q2 : α) (M : M3 α) :
    det (((diag q0 q1 q2).mal M).mal (diag q0 q1 q2)) = (q0 * q1 * q2) ^ 2 * det M := by
  simp only [det, M3.mal, diag]; grind +ring

/-- Ist u³ = ū³, also u³ reell, so gibt es keine CP-Verletzung. -/
theorem Satz19_reell (u v Q0 Q1 Q2 p q r : α) (h : u ^ 3 = v ^ 3) : det (komm u v Q0 Q1 Q2 p q r) = 0 := by
  rw [Satz19_det]; grind +ring

/-- Matrix mal Spalte. -/
def M3.auf (M : M3 α) (x y z : α) : α × α × α :=
  (M.a00 * x + M.a01 * y + M.a02 * z, M.a10 * x + M.a11 * y + M.a12 * z, M.a20 * x + M.a21 * y + M.a22 * z)

/-- Satz 19 (b): Ist K·f = 0, so ist (N·K·Q)·(Q⁻¹f) = 0 für jede rechte Normierung N. Der masselose
    Zustand ist also für beide Sorten derselbe. (e_i ist der Kehrwert von q_i.) -/
theorem Satz19_b (u v q0 q1 q2 e0 e1 e2 f0 f1 f2 n0 n1 n2 : α) (h0 : q0 * e0 = 1) (h1 : q1 * e1 = 1)
    (h2 : q2 * e2 = 1) (hf : M3.auf (kopplung u v) f0 f1 f2 = (0, 0, 0)) :
    M3.auf (((diag n0 n1 n2).mal (kopplung u v)).mal (diag q0 q1 q2)) (e0 * f0) (e1 * f1) (e2 * f2)
      = (0, 0, 0) := by
  simp only [M3.auf, kopplung, diag, M3.mal, Prod.mk.injEq] at hf ⊢
  obtain ⟨a, b, c⟩ := hf
  have g0 : q0 * (e0 * f0) = f0 := by grind +ring
  have g1 : q1 * (e1 * f1) = f1 := by grind +ring
  have g2 : q2 * (e2 * f2) = f2 := by grind +ring
  refine ⟨?_, ?_, ?_⟩ <;> grind +ring

/-! ## Satz 20 -/

/-- Skalarprodukt zweier Spalten, die erste konjugiert (gestrichene Zahlen). -/
def spalten (a b c x y z : α) : α := a * x + b * y + c * z

/-- Die Spalten von x + yX + zX² haben gleiche Längen und gleiche Skalarprodukte nebeneinander. -/
theorem Satz20_spalten (x y z x' y' z' : α) :
    let K := zirkulant x y z; let L := zirkulant x' y' z'
    spalten L.a00 L.a10 L.a20 K.a00 K.a10 K.a20 = spalten L.a01 L.a11 L.a21 K.a01 K.a11 K.a21 ∧
    spalten L.a01 L.a11 L.a21 K.a01 K.a11 K.a21 = spalten L.a02 L.a12 L.a22 K.a02 K.a12 K.a22 ∧
    spalten L.a00 L.a10 L.a20 K.a01 K.a11 K.a21 = spalten L.a01 L.a11 L.a21 K.a02 K.a12 K.a22 ∧
    spalten L.a01 L.a11 L.a21 K.a02 K.a12 K.a22 = spalten L.a02 L.a12 L.a22 K.a00 K.a10 K.a20 := by
  simp only [zirkulant, spalten]
  refine ⟨?_, ?_, ?_, ?_⟩ <;> grind +ring

end Ring

/-- Eine Gruppe, zum Beispiel die umkehrbaren Matrizen. -/
class Gruppe (G : Type) where
  mal : G → G → G
  eins : G
  inv : G → G
  assoz : ∀ a b c, mal (mal a b) c = mal a (mal b c)
  eins_mal : ∀ a, mal eins a = a
  mal_eins : ∀ a, mal a eins = a
  inv_mal : ∀ a, mal (inv a) a = eins
  mal_inv : ∀ a, mal a (inv a) = eins

section Gruppen
variable {G : Type} [Gruppe G]
local infixl:70 " ⬝ " => Gruppe.mal
local postfix:max "⁻" => Gruppe.inv

theorem kuerzen (a b : G) : a⁻ ⬝ (a ⬝ b) = b := by rw [← Gruppe.assoz, Gruppe.inv_mal, Gruppe.eins_mal]
theorem kuerzen2 (a b : G) : a ⬝ (a⁻ ⬝ b) = b := by rw [← Gruppe.assoz, Gruppe.mal_inv, Gruppe.eins_mal]

/-- Satz 20: Aus K·N_u = U_u·A·R_u⁻¹ und K·N_d = U_d·B·R_d⁻¹ folgt A⁻¹·(U_u⁻¹U_d)·B = R_u⁻¹·N_u⁻¹·N_d·R_d.
    Die Kopplung K kommt nicht mehr vor. -/
theorem Satz20_ohneK (K Nu Nd Uu Ud A B Ru Rd : G) (hu : K ⬝ Nu = Uu ⬝ (A ⬝ Ru⁻)) (hd : K ⬝ Nd = Ud ⬝ (B ⬝ Rd⁻)) :
    A⁻ ⬝ ((Uu⁻ ⬝ Ud) ⬝ B) = Ru⁻ ⬝ (Nu⁻ ⬝ (Nd ⬝ Rd)) := by
  have h1 : Ud ⬝ B = K ⬝ (Nd ⬝ Rd) := by
    rw [← Gruppe.assoz K, hd]; simp only [Gruppe.assoz, Gruppe.inv_mal, Gruppe.mal_eins]
  have h2 : K = Uu ⬝ (A ⬝ (Ru⁻ ⬝ Nu⁻)) := by
    have : K = (K ⬝ Nu) ⬝ Nu⁻ := by rw [Gruppe.assoz, Gruppe.mal_inv, Gruppe.mal_eins]
    rw [this, hu]; simp only [Gruppe.assoz]
  rw [Gruppe.assoz, h1, h2]
  simp only [Gruppe.assoz, kuerzen]

/-- Satz 20, zweiter Teil: A·R_u⁻¹ = U_u⁻¹·K·N_u. Bis auf Drehung und Normierung stehen dort die Spalten
    von K. -/
theorem Satz20_spaltenK (K Nu Uu A Ru : G) (hu : K ⬝ Nu = Uu ⬝ (A ⬝ Ru⁻)) : A ⬝ Ru⁻ = Uu⁻ ⬝ (K ⬝ Nu) := by
  rw [hu, kuerzen]
end Gruppen

section Ordnung
open FfgftPilot.Ordnung
variable {K : Type} [CommRing K] [Geordnet K]

/-! ## Satz 16 -/

/-- Summe von Gradient und Potential über endlich viele Stellen; jede Stelle ist ein Paar (g, V). -/
def energie : List (K × K) → K
  | [] => 0
  | s :: l => (s.1 + s.2) + energie l
/-- Die Energie des konstanten Feldes im Minimum m, für ebenso viele Stellen. -/
def konstant (m : K) : List (K × K) → K
  | [] => 0
  | _ :: l => m + konstant m l

/-- Satz 16: Ist überall g ≥ 0 und V ≥ m, so ist die Energie mindestens die des konstanten Feldes. -/
theorem Satz16 (m : K) : ∀ l : List (K × K), (∀ s ∈ l, 0 ≤ s.1 ∧ m ≤ s.2) → konstant m l ≤ energie l
  | [], _ => le_refl 0
  | s :: l, h => by
    have h1 := h s (List.mem_cons_self ..)
    have h2 := Satz16 m l (fun t ht => h t (List.mem_cons_of_mem _ ht))
    have h3 := add_le h1.1 h1.2
    have h4 : (0 : K) + m = m := by grind +ring
    rw [h4] at h3
    exact add_le h3 h2

/-- Aus a ≤ b, c ≤ d und a + c = b + d folgen a = b und c = d. -/
theorem gleich_teile {a b c d : K} (h1 : a ≤ b) (h2 : c ≤ d) (h : a + c = b + d) : a = b ∧ c = d := by
  have key : ∀ {a b c d : K}, a ≤ b → c ≤ d → a + c = b + d → a = b := by
    intro a b c d h1 h2 h
    rcases (Geordnet.kleiner_gleich a b).1 h1 with h3 | h3
    · exfalso
      have h4 := Geordnet.plus a b c h3
      have h5 := add_le (le_refl b) h2
      have h6 := lt_of_lt_of_le h4 h5
      rw [h] at h6
      exact Geordnet.nicht_selbst _ h6
    · exact h3
  refine ⟨key h1 h2 h, key h2 h1 ?_⟩
  grind +ring

/-- Satz 16, Eindeutigkeit: Ist die Energie gleich der des konstanten Feldes, so ist an jeder Stelle der
    Gradient null und V im Minimum. -/
theorem Satz16_eindeutig (m : K) : ∀ l : List (K × K), (∀ s ∈ l, 0 ≤ s.1 ∧ m ≤ s.2) →
    konstant m l = energie l → ∀ s ∈ l, s.1 = 0 ∧ s.2 = m
  | [], _, _ => by intro s hs; cases hs
  | t :: l, h, he => by
    have h1 := h t (List.mem_cons_self ..)
    have hl := fun s hs => h s (List.mem_cons_of_mem _ hs)
    have h3 := add_le h1.1 h1.2
    have h4 : (0 : K) + m = m := by grind +ring
    rw [h4] at h3
    obtain ⟨e1, e2⟩ := gleich_teile h3 (Satz16 m l hl) he
    obtain ⟨g1, g2⟩ := gleich_teile h1.1 h1.2 (by rw [h4]; exact e1)
    intro s hs
    rcases List.mem_cons.1 hs with rfl | hs
    · exact ⟨g1.symm, g2.symm⟩
    · exact Satz16_eindeutig m l hl e2 s hs

/-! ## Satz 17 -/

/-- h habe bei s eine Stützgerade mit der Steigung k. Dann ist der Gewinn höchstens der von drei gleichen
    Verbindungen. -/
theorem Satz17_gewinn (h : K → K) (s k t0 t1 t2 : K) (hk : ∀ t, h t ≤ h s + k * (t - s))
    (hs : t0 + t1 + t2 = 3 * s) : h t0 + h t1 + h t2 ≤ 3 * h s := by
  have a := add_le (add_le (hk t0) (hk t1)) (hk t2)
  have e : h s + k * (t0 - s) + (h s + k * (t1 - s)) + (h s + k * (t2 - s)) = 3 * h s := by grind +ring
  rw [e] at a; exact a

/-- Die Summe der g_a²N_a ist höchstens g_q² mal die Summe der N_a, wenn g_q² das größte ist. -/
theorem Satz17_kopplung (gq g1 g2 Nq N1 N2 : K) (h1 : g1 ≤ gq) (h2 : g2 ≤ gq) (n1 : 0 ≤ N1) (n2 : 0 ≤ N2) :
    gq * Nq + g1 * N1 + g2 * N2 ≤ gq * (Nq + N1 + N2) := by
  have a := add_le (add_le (le_refl (gq * Nq)) (mul_le_right n1 h1)) (mul_le_right n2 h2)
  have e : gq * Nq + gq * N1 + gq * N2 = gq * (Nq + N1 + N2) := by grind +ring
  rw [e] at a; exact a

/-! ## Satz 18 -/

/-- Satz 18, Reihenfolge: a und b sind die Abstände der Massenquadrate 1–2 und 2–3, p und q die Zuwächse
    von t·h′(t). Fällt die Steigung (p/a ≥ q/b), so ist p/a ≥ (p+q)/(a+b) ≥ q/b. Ohne Brüche geschrieben. -/
theorem Satz18_reihe (a b p q : K) (h : q * a ≤ p * b) :
    (p + q) * a ≤ p * (a + b) ∧ q * (a + b) ≤ (p + q) * b := by
  constructor
  · have x := add_le (le_refl (p * a)) h
    have e1 : p * a + q * a = (p + q) * a := by grind +ring
    have e2 : p * a + p * b = p * (a + b) := by grind +ring
    rw [e1, e2] at x; exact x
  · have x := add_le h (le_refl (q * b))
    have e1 : q * a + q * b = q * (a + b) := by grind +ring
    have e2 : p * b + q * b = (p + q) * b := by grind +ring
    rw [e1, e2] at x; exact x
end Ordnung

end FfgftPilot.Dok434Auswahl
