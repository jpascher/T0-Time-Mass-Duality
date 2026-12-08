/-
  Dok. 338 — Massenidentität, ξ und α als exakte Bruchrechnung

  Baut auf `FfgftPilot.GF27` (|GF(27)| = 27, |GF(27)*| = 26),
  `FfgftPilot.Dok342` (Primzahltest) und `FfgftPilot.Bruch` auf.

  Bewiesen wird nur die Arithmetik: (r_μ/r_e)²/ξ = 43200 = 8²·5²·27,
  ξ = 1/7500 = 4/30000 aus dieser Identität, 5 als einziger neuer
  Primteiler von |GF(81)*| = 80 und die Bruchrechnung 1/α = 3700/27 bei
  gegebenem E₀² = 54 und K_frak = 74/75. Dass r_e, r_μ Massenfaktoren sind
  und E₀², K_frak die physikalischen Eingänge, ist nicht Gegenstand des
  Beweises.
-/
import FfgftPilot.GF27
import FfgftPilot.Dok342
import FfgftPilot.Bruch

namespace FfgftPilot.Dok338
open FfgftPilot.Bruch

/-! ## Massenfaktoren und ξ -/

/-- r_i = n_φ² / n_θ mit (n_θ, n_φ) = (3, 2) bzw. (5, 4). -/
def r_e : B := (2 ^ 2, 3)
def r_mu : B := (4 ^ 2, 5)

/-- ξ = 4/30000. -/
def xi : B := (4, 30000)

theorem r_Werte : (gleich r_e (4, 3) && gleich r_mu (16, 5)) = true := by
  decide +kernel

/-! ## Kernidentität (r_μ/r_e)²/ξ = 43200 = |GF(9)*|²·5²·|GF(27)| -/

theorem Massenidentitaet :
    gleich (durch (quadrat (durch r_mu r_e)) xi) (ganz 43200) = true := by
  decide +kernel

/-- Galois-Seite: |GF(9)*| = 3² − 1 = 8, |GF(27)| = 27 (Länge der
    Elementliste des Körpermodells), 8²·5²·27 = 43200; dazu |GF(27)*| = 26. -/
theorem Galois_Seite :
    (3 ^ 2 - 1 == 8 &&
     FfgftPilot.GF27.elems.length == 27 &&
     FfgftPilot.GF27.units.length == 26 &&
     (3 ^ 2 - 1) ^ 2 * 5 ^ 2 * FfgftPilot.GF27.elems.length == 43200) = true := by
  decide +kernel

/-- ξ folgt aus der Identität: ξ = (r_μ/r_e)²/43200 = 1/7500 = (4/3)·10⁻⁴. -/
theorem xi_aus_Identitaet :
    (gleich (durch (quadrat (durch r_mu r_e)) (ganz 43200)) xi &&
     gleich xi (1, 7500) &&
     gleich xi (mal (4, 3) (1, 10 ^ 4))) = true := by
  decide +kernel

/-! ## Der Faktor 5: neuer Primteiler von |GF(81)*| = 80 -/

/-- Primteiler von n (aufsteigend). -/
def primteiler (n : Nat) : List Nat :=
  (List.range (n + 1)).filter (fun q => FfgftPilot.Dok342.prim q && n % q == 0)

/-- Primteiler der Gruppenordnungen |GF(3ᵏ)*| = 3ᵏ − 1 für k = 1 … 4. -/
theorem Primteiler_der_Stufen :
    (primteiler 2 == [2] && primteiler 8 == [2] &&
     primteiler 26 == [2, 13] && primteiler 80 == [2, 5]) = true := by
  decide +kernel

/-- Neu gegenüber den Stufen k = 1, 2, 3. -/
def neu (q : Nat) : Bool := 2 % q != 0 && 8 % q != 0 && 26 % q != 0

/-- 5 ist der einzige neue Primteiler von 80; der kleinste Primteiler
    von 80 ist dagegen 2. -/
theorem fuenf_einziger_neuer_Primteiler :
    ((primteiler 80).filter neu == [5] &&
     (primteiler 80).headD 0 == 2) = true := by
  decide +kernel

/-! ## α aus ξ, E₀² und K_frak -/

/-- Eingänge (keine Galois-Aussagen): E₀² = 54 (in MeV²), K_frak = 74/75. -/
def E0_quadrat : B := ganz 54
def K_frak : B := (74, 75)

/-- α = ξ·E₀²/K_frak. -/
def alpha : B := durch (mal xi E0_quadrat) K_frak

theorem alpha_Wert :
    (gleich alpha (27, 3700) && gleich (durch (ganz 1) alpha) (3700, 27)) = true := by
  decide +kernel

/-- |GF(27)| kürzt sich heraus: mit 54 = |GF(3)*|·|GF(27)| und
    ξ = (12/5)²/(8²·5²·27) ist
    α = |GF(3)*|·27·(12/5)² / (8²·5²·27) / K_frak
      = |GF(3)*|·(12/5)² / (8²·5²) / K_frak = 27/3700. -/
theorem GF27_kuerzt_sich :
    (gleich (durch (mal (durch (ganz (2 * 27)) (ganz (8 ^ 2 * 5 ^ 2 * 27)))
                        (quadrat (12, 5))) K_frak) (27, 3700) &&
     gleich (durch (mal (durch (ganz 2) (ganz (8 ^ 2 * 5 ^ 2)))
                        (quadrat (12, 5))) K_frak) (27, 3700)) = true := by
  decide +kernel

end FfgftPilot.Dok338
