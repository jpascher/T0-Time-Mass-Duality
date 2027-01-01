/-
  Dok. 434 (Die leeren Plätze) — Zählungen und der algebraische Kern der Sätze 1 bis 7

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Satz 1 abgezählt: 63 Plätze, 27 besetzt, 36 leer; die Ladungen der leeren Plätze; leere Plätze mit
    Produkt − gibt es nur bei X; kein freier leerer Platz hat Produkt −.
  * Satz 2 abgezählt: Ladung null, kein Drittel und Produkt + haben genau die drei Wellen von L; leer
    sind r = +1 und r = −1, jede das Gegenstück der anderen. Für alle ganzen Zahlen: Aus Q = 0 folgt
    a = 2n, b = n, das Drittel ist dann von selbst null (`Ladung_null`).
  * Satz 3 für jeden kommutativen Ring: (a) Eine Matrix vertauscht genau dann mit dem Weiterrücken, wenn
    sie zirkulant ist. (b) Mit einer dritten Einheitswurzel ist jede zirkulante Matrix in der
    Wellenbasis diagonal. (c) Eine Diagonalmatrix mit drei verschiedenen Einträgen hat nur die
    Basisvektoren als Eigenvektoren.
  * Satz 4 für jeden kommutativen Ring: Summe null; Form in der Wellenbasis; Gesamtform.
  * Satz 7 für alle ganzen r mit drei verschiedenen Resten, dazu die Zählung über alle sechs Zuordnungen
    und alle 27 Endzustände.
  * Satz 5 (a), Kern: Bei reellem Vektor sind die Anteile der Wellen r = +1 und r = −1 konjugiert und haben
    dasselbe Betragsquadrat.
  * Satz 5 (b): die Form N₀₁ = N₂₂, N₀₂ = N₁₁ der symmetrischen Matrix in der Wellenbasis und die
    Gleichheit (NN†)₁₁ = (NN†)₂₂.
  * Satz 6: die sechs Minoren und die Quadratsumme Σ|aᵢu − v²|² = 3|c₀u − v²|² + 3|u|²(|c₁|² + |c₂|²).
  * Abschnitt 7: nur die Zählung (der einzige freie neutrale leere Platz).

  Nicht Gegenstand des Beweises: Welche Plätze besetzt sind, ist Eingabe (die Zuordnung aus Dok. 432).
  Bei Satz 2 ist nicht bewiesen, dass im Vakuum nur stehen darf, was Q = 0, t = 0 und Produkt + hat; für
  Zusammengesetztes reicht Q = 0 und t = 0 nicht (`Ladung_null`). Bei Satz 3 fehlt der Schritt von
  M·M† über den komplexen Zahlen (Existenz von Eigenvektoren, unitäre Matrizen); bewiesen sind die
  drei algebraischen Teile, und dass die gemessene Mischung keine Vertauschung ist, ist Messung. Bei
  Satz 4 ist die Voraussetzung (die Kopplung lässt die Kopie stehen) Eingabe. Bei Satz 5 (a) und Satz 5 (b) fehlen alle
  Zahlen (Massen, Winkel, die Schranke 0,498 bis 0,502), bei Satz 6 alles nach der Quadratsumme
  (Singulärwerte, die Schranke für die Mischung). Betragsquadrate sind als Produkt mit einer
  zweiten, frei wählbaren Zahl geschrieben; dass ein Betragsquadrat nicht negativ ist, kommt nicht
  vor. Die Zahlen aus den Abschnitten 4 bis 7 des Dokuments
  rechnet das Prüfskript.
-/
import FfgftPilot.Dok432Schritte

namespace FfgftPilot.Dok434Leer

open FfgftPilot.Dok432Runden (Sorte sorten dinge sorte)
open FfgftPilot.Dok432Schritte (abWerte)

/-! ## Die 63 Plätze -/

/-- Ein Platz: Sorte, die ganzen Zahlen (a, b) der Runde, die Nummer der Runde (nur bei N gibt es
    zwei Runden mit denselben Zahlen) und die Welle r. -/
structure Platz where
  s : Sorte
  a : Int
  b : Int
  nr : Nat
  r : Int
deriving DecidableEq

/-- Zahl der Runden mit denselben (a, b). -/
def anzahl : Sorte → Nat
  | .N => 2
  | _ => 1

/-- Alle Plätze: jede Runde mit jeder der drei Wellen. -/
def plaetze : List Platz := sorten.flatMap fun s => (abWerte s).flatMap fun x =>
  (List.range (anzahl s)).flatMap fun i => [0, 1, -1].map fun r => ⟨s, x.1, x.2, i, r⟩

/-- Das Dreifache der Ladung, 3Q = 2b − a. -/
def Q3 (p : Platz) : Int := 2 * p.b - p.a
/-- Das Drittel t = (a + b) mod 3. -/
def drittel (p : Platz) : Int := (p.a + p.b) % 3
/-- Produkt −. -/
def materie (p : Platz) : Bool := match p.s with
  | .N | .E | .D | .X => true
  | _ => false
/-- Besetzt sind alle Wellen von N, E und D und die Welle r = 0 von L und K. -/
def besetzt (p : Platz) : Bool := match p.s with
  | .N | .E | .D => true
  | .L | .K => p.r == 0
  | _ => false
def leer : List Platz := plaetze.filter fun p => !besetzt p
/-- Das Gegenstück: (−a, −b) und −r. -/
def gegen (p : Platz) : Platz := ⟨p.s, -p.a, -p.b, p.nr, -p.r⟩

/-- Die Liste der Plätze gehört zu den 21 Runden aus Dok. 432: Zu jeder Sorte gibt es dreimal so viele
    Plätze wie Runden. -/
theorem Plaetze_aus_Runden :
    sorten.map (fun s => 3 * dinge.countP fun o => sorte o = s) =
      sorten.map (fun s => plaetze.countP fun p => p.s = s) := by
  decide +kernel

/-! ## Satz 1: Der Steckbrief der leeren Plätze -/

/-- Satz 1: Es gibt 63 Plätze, 27 sind besetzt und 36 leer. Auf den leeren kommen genau die Ladungen
    0, ±1, ±1/3, ±2/3, ±4/3 und ±5/3 vor (hier als 3Q). Leere Plätze mit Produkt − sind nur die zwölf
    von X, mit den Ladungen ±4/3 und ±5/3. Mit Produkt + sind es 2 von L, 4 von K, 12 von S und 6 von
    P. Kein leerer Platz ohne Drittel hat Produkt −, und jeder Platz mit Produkt − ohne Drittel ist
    besetzt. -/
theorem Satz1 :
    plaetze.length = 63 ∧ (plaetze.filter besetzt).length = 27 ∧ leer.length = 36 ∧
    (∀ p ∈ leer, Q3 p ∈ [0, 3, -3, 1, -1, 2, -2, 4, -4, 5, -5]) ∧
    (∀ q ∈ [0, 3, -3, 1, -1, 2, -2, 4, -4, 5, -5], ∃ p ∈ leer, Q3 p = q) ∧
    (∀ p ∈ leer, materie p = true → p.s = .X ∧ Q3 p ∈ [4, -4, 5, -5]) ∧
    [Sorte.X, .L, .K, .S, .P].map (fun s => leer.countP fun p => p.s = s) = [12, 2, 4, 12, 6] ∧
    (∀ p ∈ leer, drittel p = 0 → materie p = false) ∧
    (∀ p ∈ plaetze, materie p = true → drittel p = 0 → besetzt p = true) := by
  decide +kernel

/-! ## Satz 2: Was im Vakuum stehen darf -/

/-- Für beliebige ganze Zahlen: Ist die Ladung null, so ist a = 2n und b = n mit einer ganzen Zahl n,
    und dann ist n die Baryonenzahl (a + b)/3. Das Drittel ist dabei von selbst null. Aus Q = 0 und
    t = 0 allein folgt also a = b = 0 nicht; dazu braucht es B = 0. -/
theorem Ladung_null (a b : Int) :
    (2 * b - a = 0 ↔ ∃ n : Int, a = 2 * n ∧ b = n) ∧
    (2 * b - a = 0 → (a + b) % 3 = 0 ∧ a + b = 3 * b) := by
  refine ⟨⟨fun h => ⟨b, by omega, rfl⟩, fun ⟨n, h1, h2⟩ => by omega⟩, fun h => by omega⟩

/-- Darf im Vakuum stehen: Ladung null, kein Drittel, Produkt +. -/
def vakuum (p : Platz) : Bool := Q3 p == 0 && drittel p == 0 && !materie p

/-- Satz 2: Von den 63 Plätzen dürfen genau die drei Wellen von L im Vakuum stehen. Auf den Plätzen folgt
    aus Q = 0 schon a = b = 0. Leer sind davon genau zwei, r = +1 und r = −1. Jede der beiden ist das
    Gegenstück der anderen, die Welle r = 0 ist ihr eigenes. -/
theorem Satz2 :
    plaetze.filter vakuum = [⟨.L, 0, 0, 0, 0⟩, ⟨.L, 0, 0, 0, 1⟩, ⟨.L, 0, 0, 0, -1⟩] ∧
    (∀ p ∈ plaetze, Q3 p = 0 → p.a = 0 ∧ p.b = 0) ∧
    (plaetze.filter fun p => vakuum p && !besetzt p) = [⟨.L, 0, 0, 0, 1⟩, ⟨.L, 0, 0, 0, -1⟩] ∧
    gegen ⟨.L, 0, 0, 0, 1⟩ = ⟨.L, 0, 0, 0, -1⟩ ∧ gegen ⟨.L, 0, 0, 0, -1⟩ = ⟨.L, 0, 0, 0, 1⟩ ∧
    gegen ⟨.L, 0, 0, 0, 0⟩ = ⟨.L, 0, 0, 0, 0⟩ := by
  decide +kernel

/-- Abschnitt 7, die Zählung: Der einzige leere Platz ohne Ladung und ohne Drittel ist L mit r = ±1. -/
theorem Neutral_Zaehlung :
    (leer.filter fun p => Q3 p == 0 && drittel p == 0) = [⟨.L, 0, 0, 0, 1⟩, ⟨.L, 0, 0, 0, -1⟩] := by
  decide +kernel

/-! ## Matrizen mit drei Zeilen und Spalten -/

section
open Lean.Grind
set_option grind.warning false
variable {α : Type} [CommRing α]

/-- Eine Matrix mit den Einträgen aᵢⱼ, i die Zeile. -/
structure M3 (α : Type) where
  a00 : α
  a01 : α
  a02 : α
  a10 : α
  a11 : α
  a12 : α
  a20 : α
  a21 : α
  a22 : α

/-- Das Matrizenprodukt. -/
def M3.mal (A B : M3 α) : M3 α :=
  ⟨A.a00 * B.a00 + A.a01 * B.a10 + A.a02 * B.a20, A.a00 * B.a01 + A.a01 * B.a11 + A.a02 * B.a21,
   A.a00 * B.a02 + A.a01 * B.a12 + A.a02 * B.a22,
   A.a10 * B.a00 + A.a11 * B.a10 + A.a12 * B.a20, A.a10 * B.a01 + A.a11 * B.a11 + A.a12 * B.a21,
   A.a10 * B.a02 + A.a11 * B.a12 + A.a12 * B.a22,
   A.a20 * B.a00 + A.a21 * B.a10 + A.a22 * B.a20, A.a20 * B.a01 + A.a21 * B.a11 + A.a22 * B.a21,
   A.a20 * B.a02 + A.a21 * B.a12 + A.a22 * B.a22⟩

/-- Das Weiterrücken: Kopie j wird Kopie j + 1. -/
def weiter : M3 α := ⟨0, 0, 1, 1, 0, 0, 0, 1, 0⟩
/-- c₀ + c₁·X + c₂·X² mit dem Weiterrücken X. -/
def zirkulant (c₀ c₁ c₂ : α) : M3 α := ⟨c₀, c₂, c₁, c₁, c₀, c₂, c₂, c₁, c₀⟩
def diag (d₀ d₁ d₂ : α) : M3 α := ⟨d₀, 0, 0, 0, d₁, 0, 0, 0, d₂⟩
/-- Die drei Wellen als Spalten: In der Welle r hat die Kopie j die Phase w^(rj). Die dritte Spalte
    ist r = 2, das ist r = −1. -/
def wellen (w : α) : M3 α := ⟨1, 1, 1, 1, w, w ^ 2, 1, w ^ 2, w⟩
/-- Dasselbe mit den umgekehrten Phasen, als Zeilen. -/
def wellenZurueck (w : α) : M3 α := ⟨1, 1, 1, 1, w ^ 2, w, 1, w, w ^ 2⟩

theorem gleich_aus_null (a b : α) (h : a - b = 0) : a = b := by grind +ring
theorem ausklammern (d l x : α) (h : d * x = l * x) : (d - l) * x = 0 := by grind +ring

/-! ## Satz 3: Ohne ein Feld mit r ≠ 0 keine Mischung -/

/-- Satz 3 (a), in jedem kommutativen Ring: Eine Matrix vertauscht genau dann mit dem Weiterrücken, wenn
    sie zirkulant ist. -/
theorem Satz3_a (M : M3 α) :
    (weiter : M3 α).mal M = M.mal weiter ↔ ∃ c₀ c₁ c₂ : α, M = zirkulant c₀ c₁ c₂ := by
  obtain ⟨a00, a01, a02, a10, a11, a12, a20, a21, a22⟩ := M
  constructor
  · intro h
    simp only [M3.mal, weiter, M3.mk.injEq] at h
    obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9⟩ := h
    refine ⟨a00, a10, a20, ?_⟩
    simp only [zirkulant, M3.mk.injEq]
    refine ⟨trivial, ?_, ?_, trivial, ?_, ?_, trivial, ?_, ?_⟩ <;> grind +ring
  · rintro ⟨c₀, c₁, c₂, h⟩
    simp only [zirkulant, M3.mk.injEq] at h
    obtain ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩ := h
    simp only [M3.mal, weiter, M3.mk.injEq]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind +ring

/-- Satz 3 (b): w sei eine echte dritte Einheitswurzel, w² + w + 1 = 0. In der Basis der Wellen ist jede
    zirkulante Matrix diagonal, und die drei Wellen sind unabhängig. Geteilt wird nicht, deshalb steht
    überall der Faktor 3. -/
theorem Satz3_b (w c₀ c₁ c₂ : α) (hw : w ^ 2 + w + 1 = 0) :
    ((wellenZurueck w).mal (zirkulant c₀ c₁ c₂)).mal (wellen w) =
      diag (3 * (c₀ + c₁ + c₂)) (3 * (c₀ + c₁ * w ^ 2 + c₂ * w)) (3 * (c₀ + c₁ * w + c₂ * w ^ 2)) ∧
    (wellenZurueck w).mal (wellen w) = diag 3 3 3 := by
  simp only [M3.mal, zirkulant, wellen, wellenZurueck, diag, M3.mk.injEq]
  refine ⟨⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind +ring

/-- Satz 3 (c): Sind die drei Einträge einer Diagonalmatrix verschieden und ist ein Produkt nur null,
    wenn ein Faktor null ist, so hat jeder Eigenvektor höchstens einen Eintrag ungleich null. Die
    Eigenvektoren sind also bis auf einen Faktor die Basisvektoren selbst. Haben zwei Leitern in der
    Wellenbasis diagonale Massenmatrizen mit verschiedenen Massen, so ist die Mischungsmatrix deshalb
    bis auf Phasen eine Vertauschung. -/
theorem Satz3_c (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (d₀ d₁ d₂ l x₀ x₁ x₂ : α)
    (h01 : d₀ ≠ d₁) (h02 : d₀ ≠ d₂) (h12 : d₁ ≠ d₂)
    (e₀ : d₀ * x₀ = l * x₀) (e₁ : d₁ * x₁ = l * x₁) (e₂ : d₂ * x₂ = l * x₂) :
    (x₁ = 0 ∧ x₂ = 0) ∨ (x₀ = 0 ∧ x₂ = 0) ∨ (x₀ = 0 ∧ x₁ = 0) := by
  have f₀ := nullteiler _ _ (ausklammern _ _ _ e₀)
  have f₁ := nullteiler _ _ (ausklammern _ _ _ e₁)
  have f₂ := nullteiler _ _ (ausklammern _ _ _ e₂)
  rcases f₀ with f₀ | f₀ <;> rcases f₁ with f₁ | f₁ <;> rcases f₂ with f₂ | f₂
  · exact absurd ((gleich_aus_null _ _ f₀).trans (gleich_aus_null _ _ f₁).symm) h01
  · exact absurd ((gleich_aus_null _ _ f₀).trans (gleich_aus_null _ _ f₁).symm) h01
  · exact absurd ((gleich_aus_null _ _ f₀).trans (gleich_aus_null _ _ f₂).symm) h02
  · exact Or.inl ⟨f₁, f₂⟩
  · exact absurd ((gleich_aus_null _ _ f₁).trans (gleich_aus_null _ _ f₂).symm) h12
  · exact Or.inr (Or.inl ⟨f₀, f₂⟩)
  · exact Or.inr (Or.inr ⟨f₀, f₁⟩)
  · exact Or.inl ⟨f₁, f₂⟩

/-! ## Satz 4: Die Form des Beitrags von φ -/

/-- Der Beitrag von φ in der Kopienbasis: diagonal, auf der Kopie j steht u·wʲ + v·w⁻ʲ. -/
def beitrag (w u v : α) : M3 α := diag (u + v) (u * w + v * w ^ 2) (u * w ^ 2 + v * w)

/-- Satz 4: Die Summe der drei Einträge ist null. In der Wellenbasis verbindet der Beitrag nur Wellen,
    deren r sich um eins unterscheidet: u steht dreimal bei r → r + 1 und v dreimal bei r → r − 1,
    die Diagonale ist null. -/
theorem Satz4 (w u v : α) (hw : w ^ 2 + w + 1 = 0) :
    (u + v) + (u * w + v * w ^ 2) + (u * w ^ 2 + v * w) = 0 ∧
    ((wellenZurueck w).mal (beitrag w u v)).mal (wellen w) =
      ⟨0, 3 * v, 3 * u, 3 * u, 0, 3 * v, 3 * v, 3 * u, 0⟩ := by
  simp only [M3.mal, beitrag, wellen, wellenZurueck, diag, M3.mk.injEq]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind +ring

/-- Satz 4, Gesamtform: Zirkulant plus Beitrag von φ gibt in der Wellenbasis die Matrix mit beliebiger
    Diagonale und je drei gleichen Gliedern daneben. -/
theorem Satz4_gesamt (w c₀ c₁ c₂ u v : α) (hw : w ^ 2 + w + 1 = 0) :
    ((wellenZurueck w).mal ⟨c₀ + (u + v), c₂, c₁, c₁, c₀ + (u * w + v * w ^ 2), c₂, c₂, c₁,
        c₀ + (u * w ^ 2 + v * w)⟩).mal (wellen w) =
      ⟨3 * (c₀ + c₁ + c₂), 3 * v, 3 * u, 3 * u, 3 * (c₀ + c₁ * w ^ 2 + c₂ * w), 3 * v, 3 * v, 3 * u,
        3 * (c₀ + c₁ * w + c₂ * w ^ 2)⟩ := by
  simp only [M3.mal, wellen, wellenZurueck, M3.mk.injEq]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind +ring

/-! ## Satz 5 (a): Reelle Vektoren und die Wellen r = +1 und r = −1

  Gerechnet wird mit Zahlen x + y·ω über einem beliebigen kommutativen Ring, ω² = −1 − ω. Für reelle
  x und y ist das Betragsquadrat x² − xy + y². -/

/-- (x + yω)(x' + y'ω). -/
def malW (z z' : α × α) : α × α := (z.1 * z'.1 - z.2 * z'.2, z.1 * z'.2 + z.2 * z'.1 - z.2 * z'.2)
/-- Die konjugierte Zahl: aus ω wird ω² = −1 − ω. -/
def konj (z : α × α) : α × α := (z.1 - z.2, -z.2)
/-- Das Betragsquadrat. -/
def betrag2 (z : α × α) : α := z.1 * z.1 - z.1 * z.2 + z.2 * z.2
/-- Der Anteil der Welle r = +1 am Vektor (x₀, x₁, x₂): x₀ + x₁ω² + x₂ω. -/
def anteilPlus (x₀ x₁ x₂ : α) : α × α := (x₀ - x₁, x₂ - x₁)
/-- Der Anteil der Welle r = −1: x₀ + x₁ω + x₂ω². -/
def anteilMinus (x₀ x₁ x₂ : α) : α × α := (x₀ - x₂, x₁ - x₂)

/-- Das Betragsquadrat ist die Zahl mal ihrer konjugierten, und beide haben dasselbe. -/
theorem betrag2_konj (z : α × α) :
    malW z (konj z) = (betrag2 z, 0) ∧ betrag2 (konj z) = betrag2 z := by
  obtain ⟨x, y⟩ := z
  simp only [malW, konj, betrag2, Prod.mk.injEq]
  refine ⟨⟨?_, ?_⟩, ?_⟩ <;> grind +ring

/-- Satz 5 (a), Kern: Bei einem Vektor mit reellen Einträgen in der Kopienbasis ist der Anteil der Welle
    r = −1 der konjugierte des Anteils der Welle r = +1. Beide haben deshalb dasselbe Betragsquadrat,
    nämlich x₀² + x₁² + x₂² − x₀x₁ − x₀x₂ − x₁x₂. Für die reellen Eigenvektoren einer reellen
    symmetrischen Matrix heißt das |U₊₁,ᵢ| = |U₋₁,ᵢ|. -/
theorem Satz5a_Kern (x₀ x₁ x₂ : α) :
    anteilMinus x₀ x₁ x₂ = konj (anteilPlus x₀ x₁ x₂) ∧
    betrag2 (anteilMinus x₀ x₁ x₂) = betrag2 (anteilPlus x₀ x₁ x₂) ∧
    betrag2 (anteilPlus x₀ x₁ x₂) =
      x₀ * x₀ + x₁ * x₁ + x₂ * x₂ - x₀ * x₁ - x₀ * x₂ - x₁ * x₂ := by
  simp only [anteilMinus, anteilPlus, konj, betrag2, Prod.mk.injEq]
  refine ⟨⟨?_, ?_⟩, ?_, ?_⟩ <;> grind +ring

/-! ## Satz 5 (b): Symmetrische Massenmatrix in der Wellenbasis -/

/-- Satz 5 (b), Form: Die symmetrische Matrix der Neutrinos ist in der Kopienbasis diagonal plus c mal der
    Matrix aus lauter Einsen. Bei symmetrischen Massen wird auf beiden Seiten mit den Wellen selbst
    gerechnet (nicht mit den umgekehrten Phasen). Das Ergebnis N ist symmetrisch, und es gilt
    N₀₁ = N₂₂ und N₀₂ = N₁₁; die Zahl c steht nur in N₀₀. Mit e = Welle 0, μ = Welle 1, τ = Welle 2
    heißt das N_eμ = N_ττ und N_eτ = N_μμ. -/
theorem Satz5b_Form (w e₀ e₁ e₂ c : α) (hw : w ^ 2 + w + 1 = 0) :
    let N := ((wellen w).mal ⟨e₀ + c, c, c, c, e₁ + c, c, c, c, e₂ + c⟩).mal (wellen w)
    N.a01 = N.a22 ∧ N.a02 = N.a11 ∧ N.a01 = N.a10 ∧ N.a02 = N.a20 ∧ N.a12 = N.a21 ∧
    N.a00 = N.a12 + 9 * c ∧ N.a01 = e₀ + e₁ * w + e₂ * w ^ 2 ∧ N.a02 = e₀ + e₁ * w ^ 2 + e₂ * w := by
  simp only [M3.mal, wellen]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind +ring

/-- Satz 5 (b), Beträge: N habe die Form aus `Satz5b_Form`, und a', u', v', b' seien die konjugierten Zahlen.
    Dann stehen in N·N† an den Stellen μμ und ττ dieselben Zahlen, und die Betragsquadrate von N_eμ
    und N_ττ sowie von N_eτ und N_μμ sind gleich. -/
theorem Satz5b_Betrag (a u v b a' u' v' b' : α) :
    let N : M3 α := ⟨a, u, v, u, v, b, v, b, u⟩
    let N' : M3 α := ⟨a', u', v', u', v', b', v', b', u'⟩
    (N.mal N').a11 = (N.mal N').a22 ∧ N.a01 * N'.a01 = N.a22 * N'.a22 ∧
    N.a02 * N'.a02 = N.a11 * N'.a11 := by
  simp only [M3.mal]
  refine ⟨?_, trivial, trivial⟩
  grind +ring

/-! ## Satz 6: Der algebraische Kern der Schranke für die Quarks -/

/-- Der Eintrag in Zeile i und Spalte j. -/
def eintrag (M : M3 α) : Nat → Nat → α
  | 0, 0 => M.a00 | 0, 1 => M.a01 | 0, 2 => M.a02
  | 1, 0 => M.a10 | 1, 1 => M.a11 | 1, 2 => M.a12
  | 2, 0 => M.a20 | 2, 1 => M.a21 | 2, 2 => M.a22
  | _, _ => 0
/-- Der Minor aus den Zeilen i, j und den Spalten k, l. -/
def minor (M : M3 α) (i j k l : Nat) : α :=
  eintrag M i k * eintrag M j l - eintrag M i l * eintrag M j k

/-- Satz 6, die sechs Minoren: In der Matrix mit der Diagonale a₀, a₁, a₂ und den Gliedern u (dreimal)
    und v (dreimal) daneben sind aᵢ·u − v² und aᵢ·v − u² für jedes i ein Minor, bis auf das
    Vorzeichen. -/
theorem Satz6_Minoren (a₀ a₁ a₂ u v : α) :
    let M : M3 α := ⟨a₀, v, u, u, a₁, v, v, u, a₂⟩
    minor M 0 2 0 1 = a₀ * u - v * v ∧ minor M 1 0 1 2 = a₁ * u - v * v ∧
    minor M 2 1 2 0 = a₂ * u - v * v ∧ minor M 0 1 0 2 = a₀ * v - u * u ∧
    minor M 1 2 1 0 = a₁ * v - u * u ∧ minor M 2 0 2 1 = a₂ * v - u * u := by
  simp only [minor, eintrag]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind +ring

/-- Satz 6, Quadratsumme: Die Diagonale sei aᵢ = c₀ + c₁wⁱ + c₂w²ⁱ (c₁ und c₂ sind die Glieder neben
    der Diagonale in der Kopienbasis). Gestrichene Buchstaben sind die konjugierten Zahlen, zu w
    gehört w². Dann ist die Summe der Betragsquadrate der drei Minoren aᵢu − v² gleich
    3|c₀u − v²|² + 3|u|²(|c₁|² + |c₂|²). Der erste Summand ist ein Betragsquadrat, also folgt
    Σ|aᵢu − v²|² ≥ 3|u|²t² mit t² = |c₁|² + |c₂|². Für aᵢv − u² gilt dasselbe mit u und v
    vertauscht. -/
theorem Satz6_Quadratsumme (w c₀ c₁ c₂ u v c₀' c₁' c₂' u' v' : α) (hw : w ^ 2 + w + 1 = 0) :
    ((c₀ + c₁ + c₂) * u - v * v) * ((c₀' + c₁' + c₂') * u' - v' * v') +
    ((c₀ + c₁ * w + c₂ * w ^ 2) * u - v * v) * ((c₀' + c₁' * w ^ 2 + c₂' * w) * u' - v' * v') +
    ((c₀ + c₁ * w ^ 2 + c₂ * w) * u - v * v) * ((c₀' + c₁' * w + c₂' * w ^ 2) * u' - v' * v') =
    3 * ((c₀ * u - v * v) * (c₀' * u' - v' * v')) + 3 * (u * u') * (c₁ * c₁' + c₂ * c₂') ∧
    ((c₀ + c₁ + c₂) * v - u * u) * ((c₀' + c₁' + c₂') * v' - u' * u') +
    ((c₀ + c₁ * w + c₂ * w ^ 2) * v - u * u) * ((c₀' + c₁' * w ^ 2 + c₂' * w) * v' - u' * u') +
    ((c₀ + c₁ * w ^ 2 + c₂ * w) * v - u * u) * ((c₀' + c₁' * w + c₂' * w ^ 2) * v' - u' * u') =
    3 * ((c₀ * v - u * u) * (c₀' * v' - u' * u')) + 3 * (v * v') * (c₁ * c₁' + c₂ * c₂') := by
  refine ⟨?_, ?_⟩ <;> grind +ring

end

/-! ## Satz 7: Auswahlregeln, wenn r erhalten bleibt -/

/-- Satz 7, für beliebige ganze Zahlen: Haben drei Generationen a, b, c drei verschiedene r (als Reste
    beim Teilen durch drei), so ist die Summe der drei durch drei teilbar. Zweimal derselbe Übergang
    a → b ist verboten, ebenso a → b mit Licht (r = 0), a → b b b̄ und a → b c c̄. Erlaubt sind
    a → b b c̄ und a → c c b̄. -/
theorem Satz7 (ra rb rc : Int) (hab : (ra - rb) % 3 ≠ 0) (hac : (ra - rc) % 3 ≠ 0)
    (hbc : (rb - rc) % 3 ≠ 0) :
    (ra + rb + rc) % 3 = 0 ∧ (2 * (ra - rb)) % 3 ≠ 0 ∧ (ra - (rb + 0)) % 3 ≠ 0 ∧
    (ra - (rb + rb - rb)) % 3 ≠ 0 ∧ (ra - (rb + rc - rc)) % 3 ≠ 0 ∧
    (ra - (rb + rb - rc)) % 3 = 0 ∧ (ra - (rc + rc - rb)) % 3 = 0 := by
  have ha : ra % 3 = 0 ∨ ra % 3 = 1 ∨ ra % 3 = 2 := by omega
  have hb : rb % 3 = 0 ∨ rb % 3 = 1 ∨ rb % 3 = 2 := by omega
  have hc : rc % 3 = 0 ∨ rc % 3 = 1 ∨ rc % 3 = 2 := by omega
  rcases ha with ha | ha | ha <;> rcases hb with hb | hb | hb <;> rcases hc with hc | hc | hc <;>
    omega

/-- Die sechs Zuordnungen der drei Wellen zu den Generationen a, b, c. -/
def zuordnungen : List (Int × Int × Int) :=
  [(0, 1, -1), (0, -1, 1), (1, 0, -1), (1, -1, 0), (-1, 0, 1), (-1, 1, 0)]
def rVon (z : Int × Int × Int) : Nat → Int
  | 0 => z.1
  | 1 => z.2.1
  | _ => z.2.2
/-- Alle 27 Endzustände x y z̄; 0, 1, 2 stehen für a, b, c. -/
def endzustaende : List (Nat × Nat × Nat) :=
  [0, 1, 2].flatMap fun x => [0, 1, 2].flatMap fun y => [0, 1, 2].map fun z => (x, y, z)
/-- Bleibt r beim Zerfall a → x y z̄ erhalten? -/
def erlaubt (z : Int × Int × Int) (t : Nat × Nat × Nat) : Bool :=
  (rVon z t.1 + rVon z t.2.1 - rVon z t.2.2 - rVon z 0) % 3 == 0

/-- Satz 7 (iii) als Zählung über alle Zuordnungen und alle 27 Endzustände: Erlaubt sind immer dieselben
    neun. Sieben davon enthalten a selbst. Ohne a im Endzustand bleiben von acht genau zwei,
    a → b b c̄ und a → c c b̄. -/
theorem Satz7_Zaehlung : ∀ z ∈ zuordnungen,
    endzustaende.filter (erlaubt z) =
      [(0, 0, 0), (0, 1, 1), (0, 2, 2), (1, 0, 1), (1, 1, 2), (1, 2, 0), (2, 0, 2), (2, 1, 0),
        (2, 2, 1)] ∧
    (endzustaende.filter fun t => t.1 != 0 && t.2.1 != 0 && t.2.2 != 0).length = 8 ∧
    (endzustaende.filter fun t => erlaubt z t && t.1 != 0 && t.2.1 != 0 && t.2.2 != 0) =
      [(1, 1, 2), (2, 2, 1)] := by
  decide +kernel

/-- Satz 4, die Form: Der Zusatz zerfällt in den Teil a von φ, der beim Weiterrücken um w wächst, und
    den Teil b des Gegenstücks, der um w⁻¹ = w² wächst. Dann steht auf der Kopie j der Wert
    u·wʲ + v·w⁻ʲ mit u = a 0 und v = b 0. -/
theorem Satz4_Form {α : Type} [Lean.Grind.CommRing α] (w : α) (a b : Nat → α) (hw : w ^ 2 + w + 1 = 0)
    (ha : ∀ j, a (j + 1) = w * a j) (hb : ∀ j, b (j + 1) = w ^ 2 * b j) :
    diag (a 0 + b 0) (a 1 + b 1) (a 2 + b 2) = beitrag w (a 0) (b 0) := by
  have h1 := ha 0; have h2 := ha 1; have h3 := hb 0; have h4 := hb 1
  simp only [Nat.zero_add] at h1 h3
  have h5 : w ^ 2 * w ^ 2 = w := by grind +ring
  unfold beitrag
  have e1 : a 1 + b 1 = a 0 * w + b 0 * w ^ 2 := by rw [h1, h3]; grind +ring
  have e2 : a 2 + b 2 = a 0 * w ^ 2 + b 0 * w := by
    show a (1 + 1) + b (1 + 1) = _
    rw [h2, h4, h1, h3]
    have : w ^ 2 * (w ^ 2 * b 0) = (w ^ 2 * w ^ 2) * b 0 := by grind +ring
    rw [this, h5]; grind +ring
  rw [e1, e2]

end FfgftPilot.Dok434Leer
