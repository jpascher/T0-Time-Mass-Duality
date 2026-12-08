/-
  Dok. 346 (Satz A, Anmerkung zur externen Prüfung) und Dok. 347 (Satz A)
  — Lean-Prüfung

  Baut auf `FfgftPilot.Dok340` (Orbits O₁–O₄ in ℤ₁₃) auf.

  Bewiesen wird die Arithmetik in ℤ₁₃: die quadratischen Reste, das
  Euler-Kriterium k⁶ ≡ ±1 als Legendre-Symbol, die Lage der vier Orbits
  (O₁, O₃ ⊂ QR, O₂, O₄ ⊂ NQR), dass N = k mod 3 innerhalb eines Orbits nicht
  konstant ist, und (Dok. 347, Satz A) dass bei der Orbit-Zuordnung von
  Dok. 346 keine Funktion Y = f(QR/NQR-Bit) die Werte Y = −1 für das
  Leptondublett und Y = +1/3 für das Quarkdublett liefern kann.
  Die Zuordnung der Orbits zu Teilchen und die Ladungswerte selbst sind
  nicht Gegenstand des Beweises.
-/
import FfgftPilot.Dok340

namespace FfgftPilot.Dok346
open FfgftPilot.Dok340

/-! ## Quadratische Reste mod 13 und Legendre-Symbol -/

/-- k ist quadratischer Rest mod 13 (k ≠ 0): k ≡ x² für ein x. -/
def istQR (k : Nat) : Bool := (List.range 13).any (fun x => x * x % 13 == k % 13)

def QR13 : List Nat := (List.range 13).filter (fun k => k != 0 && istQR k)
def NQR13 : List Nat := (List.range 13).filter (fun k => k != 0 && !istQR k)

theorem Reste_und_Nichtreste :
    (QR13 == [1, 3, 4, 9, 10, 12] && NQR13 == [2, 5, 6, 7, 8, 11]) = true := by
  decide +kernel

/-- Euler-Kriterium: (k/13) ≡ k⁶ (mod 13), also k⁶ ≡ 1 für Reste und
    k⁶ ≡ 12 ≡ −1 für Nichtreste. Das Legendre-Symbol ist damit eine
    Rechnung, keine Tabelle. -/
theorem Euler_Kriterium :
    ((List.range 13).all (fun k => k == 0 ||
      (istQR k && k ^ 6 % 13 == 1) || (!istQR k && k ^ 6 % 13 == 12))) = true := by
  decide +kernel

/-! ## Satz A (Dok. 346): Lage der vier Orbits -/

theorem Satz_A_Orbits :
    (O1.all istQR && O3.all istQR &&
     O2.all (fun k => !istQR k) && O4.all (fun k => !istQR k)) = true := by
  decide +kernel

/-! ## Anmerkung zur externen Prüfung (Dok. 346): N = k mod 3 -/

/-- N(gᵏ) = k mod 3 ist innerhalb eines Orbits nicht konstant
    (O₁ = {1, 3, 9} ergibt 1, 0, 0); eine elementweise Ladung Q = N/3 ist
    daher keine Orbit-Eigenschaft. -/
theorem N_nicht_orbitkonstant :
    (O1.map (· % 3) == [1, 0, 0] &&
     [O1, O2, O3, O4].all (fun o => !(o.all (fun k => k % 3 == o.headD 0 % 3)))) = true := by
  decide +kernel

/-! ## Satz A (Dok. 347): Y ist keine Funktion des QR/NQR-Bits -/

/-- Mit der Orbit-Zuordnung von Dok. 346 (Neutrino in O₁, Elektron in O₄,
    up-Quark in O₂; Y in Dritteln: −1 = −3/3, +1/3) gibt es keine Funktion
    f vom QR/NQR-Bit, die Y = −1 für beide Partner des Leptondubletts und
    Y = +1/3 für das Quarkdublett liefert. -/
theorem keine_Hyperladung_aus_QR_Bit (f : Bool → Int) :
    ¬ (f (istQR 1) = -3 ∧ f (istQR 7) = -3 ∧ f (istQR 2) = 1) := by
  intro h
  have hgleich : istQR 7 = istQR 2 := by decide +kernel
  have h1 := h.2.1
  have h2 := h.2.2
  rw [hgleich] at h1
  omega

end FfgftPilot.Dok346
