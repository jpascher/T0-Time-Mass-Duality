/-
  Dok. 423, Satz D und der Versatz um eine Generation

  In einer Basis (e, φe, φ²e) von GF(27) verschiebt der Frobenius nur die Koordinaten a, b, c.
  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Die Determinante aus y, φy, φ²y ist a + b + c, also bis auf ein festes Vorzeichen die Spur.
  * Die Negation und das Vertauschen zweier Generationen kehren ihr Vorzeichen um.
  * Eine lineare Größe, die beim Generationswechsel gleich bleibt, ist ein Vielfaches von a + b + c.
  * Auf den Exponenten mod 13 ist der Kehrwert die doppelte Verdopplung mal einem Generationsschritt.

  Nicht Gegenstand des Beweises: dass GF(27) eine solche Basis hat, und die Lesart als Ladung.
-/
namespace FfgftPilot.Dok423Volumen

def vol (a b c : Fin 3) : Fin 3 := a*(a*a - b*c) - b*(c*a - b*b) + c*(c*c - a*b)

theorem volumen_ist_summe : ∀ a b c : Fin 3, vol a b c = a + b + c := by decide

theorem volumen_negation : ∀ a b c : Fin 3, vol (0-a) (0-b) (0-c) = 0 - vol a b c := by decide

theorem volumen_tausch : ∀ a b c : Fin 3,
    a*(b*c - a*a) - b*(b*b - c*a) + c*(a*b - c*c) = 0 - vol a b c := by decide

theorem linear_nur_spur : ∀ u v w : Fin 3,
    (∀ a b c : Fin 3, u*a + v*b + w*c = u*c + v*a + w*b) → u = v ∧ v = w := by decide

theorem versatz : ∀ k : Fin 13, 0 - k = 3 * (2 * (2 * k)) := by decide

/-- Zwei Spiegelungen auf dem Orbit des Down-Quarks: 4/k hält 2 fest, −1/k hält 5 fest. -/
theorem spiegelungen_down :
    (2 * 2 : Fin 13) = 4 ∧ (6 * 5 : Fin 13) = 4 ∧ (5 * 5 : Fin 13) = 12 ∧ (2 * 6 : Fin 13) = 12 := by decide

end FfgftPilot.Dok423Volumen
