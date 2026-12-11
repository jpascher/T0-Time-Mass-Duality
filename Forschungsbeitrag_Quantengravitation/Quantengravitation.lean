import Lean

/-!
# Formaler Begleiter zur FFGFT-Quantengravitation

Die Aussagen betreffen exakte Arithmetik und algebraische
Konsistenzbedingungen. Spektralsatz, partielle Differentialgleichungen
und physikalische Modellannahmen sind keine Voraussetzungen dieser Datei.
-/

namespace FFGFT.Quantengravitation

-- q0 + q1 u + q2 u² ist der abgeschnittene Quotient n/d bei d0 = 1.
def quotient2 (n1 n2 d1 d2 : Int) : Int × Int :=
  let q1 := n1 - d1
  (q1, n2 - d2 - d1 * q1)

/-- Eindeutigkeit des quadratischen Quotienten aus dem
   Koeffizientenvergleich nach Multiplikation mit dem Nenner. -/
theorem quotient2_unique (n1 n2 d1 d2 q1 q2 : Int)
    (linear : q1 + d1 = n1)
    (quadratic : q2 + d1 * q1 + d2 = n2) :
    (q1, q2) = quotient2 n1 n2 d1 d2 := by
  have h1 : q1 = n1 - d1 := by omega
  have h2 : q2 = n2 - d2 - d1 * q1 := by omega
  change (q1, q2) = (n1 - d1, n2 - d2 - d1 * (n1 - d1))
  rw [← h1, ← h2]

/-- Mit x = u/2 hat N² = (1-x)²/(1+x)² die Koeffizienten -4, 8.
    In der Variablen u sind das -2, 2. -/
theorem schwarzschild_lapse_coefficients :
    quotient2 (-2) 1 2 1 = (-4, 8) := by decide

/-- Das allein durch den linearen Taktabgleich bestimmte Quadrat
    N² = 1/(1+2u) hat die Koeffizienten -2, 4. -/
theorem a142_power_lapse_coefficients :
    quotient2 0 0 2 0 = (-2, 4) := by decide

/-- Abgleich der Normbilanz ohne Brüche: b = bNum/bDen und
    1-2b=0 implizieren bNum/bDen=1/2. -/
theorem unique_weighted_norm_coefficient (bNum bDen : Int)
    (balance : bDen - 2 * bNum = 0) : bDen = 2 * bNum := by
  omega

/-- Der isotrope Teil auf einem zweidimensionalen transversalen
    Schirm verschwindet nach Abzug der halben Spur.
    Für bruchfreie Rechnung wird das Resultat mit zwei multipliziert. -/
theorem scalar_screen_has_zero_tt (a : Int) :
    (2 * a - (a + a), 2 * a - (a + a)) = (0, 0) := by
  have h : 2 * a - (a + a) = 0 := by omega
  simp [h]

/-- Oberflächlicher gewichteter Divergenzgrad des z=3-Modells,
    wenn die graphentheoretische Relation eines verbundenen Graphen gilt. -/
theorem weighted_degree (loops internal vertices : Int)
    (connected : loops = internal - vertices + 1) :
    6 * loops - 6 * internal = 6 * (1 - vertices) := by
  omega

/-- Alle verbundenen Graphen mit zwei oder mehr Vertizes haben
    im Modell negativen oberflächlichen Grad. -/
theorem weighted_degree_negative (loops internal vertices : Int)
    (connected : loops = internal - vertices + 1)
    (enough_vertices : 2 ≤ vertices) :
    6 * loops - 6 * internal < 0 := by
  rw [weighted_degree loops internal vertices connected]
  omega

/-- Das Schließungskomma nach Motivationswahl 100, exakt gekreuzt. -/
theorem closing_factor :
    (7500 - 100 : Nat) * 75 = 74 * 7500 := by decide

/-- Eine gleichgewichtete Superposition aus Massenwerten 1 und 2 liefert
    beim Komprimieren ein Produkt 9/8 statt 1, bruchfrei geprüft. -/
theorem compression_counterexample :
    (3 : Nat) * 3 = 9 ∧ (2 : Nat) * 4 = 8 ∧ (8 : Nat) < 9 := by decide

/-- Bruchfreie Identität hinter der reziproken Kompression für zwei
    gleich gewichtete positive rationale Massen nach Skalierung auf Int. -/
theorem two_mode_compression_gap (a b : Int) :
    (a + b) * (a + b) - 4 * (a * b) = (a - b) * (a - b) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  rw [Int.mul_comm b a]
  omega

theorem two_mode_compression_equality (a b : Int)
    (balance : (a + b) * (a + b) = 4 * (a * b)) : a = b := by
  have zero := two_mode_compression_gap a b
  rw [balance, Int.sub_self] at zero
  rcases Int.mul_eq_zero.mp zero.symm with h | h <;> omega

end FFGFT.Quantengravitation

/- Für die Reproduktion gibt der Lean-Lauf das Axiomregister aus. -/
#print axioms FFGFT.Quantengravitation.quotient2_unique
#print axioms FFGFT.Quantengravitation.schwarzschild_lapse_coefficients
#print axioms FFGFT.Quantengravitation.a142_power_lapse_coefficients
#print axioms FFGFT.Quantengravitation.unique_weighted_norm_coefficient
#print axioms FFGFT.Quantengravitation.scalar_screen_has_zero_tt
#print axioms FFGFT.Quantengravitation.weighted_degree
#print axioms FFGFT.Quantengravitation.weighted_degree_negative
#print axioms FFGFT.Quantengravitation.closing_factor
#print axioms FFGFT.Quantengravitation.compression_counterexample
#print axioms FFGFT.Quantengravitation.two_mode_compression_gap
#print axioms FFGFT.Quantengravitation.two_mode_compression_equality
