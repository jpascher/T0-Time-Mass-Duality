/-
  Dok. 421, Satz D: Rückstellkraft des überall gleichen Gluonfelds

  Bewiesen (im Lean-Prüfkern, ohne Mathlib) ist der rechnerische Teil:
  * Bei einer Kette gleicher Kreise gibt die Kopplung für die gemeinsame Bewegung keine Kraft.
  * Für ein Feld mit den Farbeinträgen x, y, z und Summe null ist die Quadratsumme der sechs Steifigkeiten
    3·|A|², mit |A|² = 2(x² + y² + z²). Die 3 ist C_A.
  * Die Summe ihrer Beträge ist mindestens 2·√(C_A)·|A| (hier quadriert).
  * Ein Schwingkreis im Kasten: (1+w)²(1−w) = (1+w)(1−w²), also Z(L)²/Z(2L) = (1+w)/(1−w).

  Nicht Gegenstand des Beweises: die Nullpunktsenergie, dass die Energien des Gluonfelds dadurch getrennte
  Stufen haben, und jede Aussage über große Räume.
-/
import FfgftPilot.Ordnung

namespace FfgftPilot.Dok421Rueckstell
open Lean.Grind
open FfgftPilot.Ordnung
set_option grind.warning false

section Ring
variable {α : Type} [CommRing α]

theorem kette_gemeinsam (g x : α) : g * (2 * x - x - x) = 0 := by grind +ring

theorem quadratsumme (x y z : α) (h : x + y + z = 0) :
    2 * ((x - y) * (x - y) + (y - z) * (y - z) + (z - x) * (z - x)) = 3 * (2 * (x * x + y * y + z * z)) := by
  have hz : z = -(x + y) := by grind +ring
  subst hz; grind +ring

theorem kasten (w : α) : (1 + w) * (1 + w) * (1 - w) = (1 + w) * (1 - w * w) := by grind +ring
end Ring

/-- a und b sind die beiden kleineren Abstände der Farbeinträge, a + b der größte. Links steht 4·C_A·|A|²,
    rechts das Quadrat der Summe aller sechs Beträge. -/
theorem betragssumme {K : Type} [CommRing K] [Geordnet K] (a b : K) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    4 * (2 * (a * a + b * b + (a + b) * (a + b))) ≤ (2 * (a + b + (a + b))) * (2 * (a + b + (a + b))) := by
  apply sub_nonneg.1
  have h : (2 * (a + b + (a + b))) * (2 * (a + b + (a + b))) - 4 * (2 * (a * a + b * b + (a + b) * (a + b)))
      = 16 * (a * b) := by grind +ring
  rw [h]
  exact mul_nonneg (zahl_nonneg 16) (mul_nonneg ha hb)

end FfgftPilot.Dok421Rueckstell
