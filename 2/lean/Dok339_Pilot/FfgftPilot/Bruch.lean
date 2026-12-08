/-
  Hilfsmodul: Brüche als Paare natürlicher Zahlen (Zähler, Nenner).

  Gleichheit wird über Kreuzmultiplikation geprüft. Damit bleiben alle
  Bruchaussagen der Module Dok338, Dok317 und Dok158 Rechnungen mit
  natürlichen Zahlen, die der Lean-Prüfkern mit `decide` vollständig
  nachrechnet — ohne Mathlib und ohne eigene Bruch-Normalisierung.
-/

namespace FfgftPilot.Bruch

/-- Ein Bruch a/b als Paar (a, b); verwendet werden nur Nenner b ≠ 0. -/
abbrev B := Nat × Nat

/-- a/b = c/d genau dann, wenn a·d = c·b. -/
def gleich (x y : B) : Bool := x.1 * y.2 == y.1 * x.2

def mal (x y : B) : B := (x.1 * y.1, x.2 * y.2)
def durch (x y : B) : B := (x.1 * y.2, x.2 * y.1)
def plus (x y : B) : B := (x.1 * y.2 + y.1 * x.2, x.2 * y.2)

/-- Differenz x − y; nur für x ≥ y verwendet (sonst kappt `Nat` bei 0). -/
def minus (x y : B) : B := (x.1 * y.2 - y.1 * x.2, x.2 * y.2)

def quadrat (x : B) : B := mal x x
def ganz (n : Nat) : B := (n, 1)

/-- Plausibilitätsprüfung der Kreuzmultiplikation. -/
theorem gleich_Beispiele :
    (gleich (4, 30000) (1, 7500) && gleich (6, 4) (3, 2) &&
     !gleich (2, 3) (3, 2)) = true := by
  decide +kernel

end FfgftPilot.Bruch
