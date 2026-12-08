/-
  Dok. 317 (Abschnitt „ξ als Galois-Zahl“) — Wicklungszahlen aus GF(3ⁿ)

  Baut auf `FfgftPilot.Dok338` (Primteiler, neuer Primteiler 5) und
  `FfgftPilot.Bruch` auf.

  Die Wicklungszahlen werden hier nicht als Tabelle eingegeben, sondern
  aus ihren Galois-Herkünften berechnet: n_θ,1 = char = 3,
  n_φ,1 = |GF(3)*| = 2, n_θ,g = n_θ,g−1 + n_φ,g−1, n_φ,2 = φ(5),
  n_φ,3 = einziger neuer Primteiler von |GF(81)*| = 80. Bewiesen wird,
  dass daraus (3, 2), (5, 4), (9, 5) und r_i = 4/3, 16/5, 25/9 folgen.
  Ebenso wird festgehalten, dass n_φ keiner einheitlichen φ-Regel folgt
  (φ(9) = 6 ≠ 5) und dass 5 nicht der kleinste Primteiler von 80 ist.
-/
import FfgftPilot.Dok338
import FfgftPilot.Bruch

namespace FfgftPilot.Dok317
open FfgftPilot.Bruch

/-! ## Eulersche φ-Funktion (allgemein definiert, ohne ggT-Funktion) -/

/-- k und n haben keinen gemeinsamen Teiler d ≥ 2. -/
def teilerfremd (k n : Nat) : Bool :=
  (List.range (n + 1)).all (fun d => d < 2 || k % d != 0 || n % d != 0)

/-- φ(n) = Anzahl der k ∈ {1, …, n} mit ggT(k, n) = 1. -/
def phi (n : Nat) : Nat :=
  ((List.range' 1 n).filter (fun k => teilerfremd k n)).length

theorem phi_Werte :
    (phi 1 == 1 && phi 2 == 1 && phi 3 == 2 && phi 5 == 4 && phi 9 == 6 &&
     phi 13 == 12 && phi 26 == 12 && phi 27 == 18 && phi 80 == 32) = true := by
  decide +kernel

/-! ## Wicklungszahlen aus ihren Galois-Herkünften -/

/-- Charakteristik 3 und |GF(3)*| = Anzahl der Einheiten von {0, 1, 2}. -/
def n_theta1 : Nat := 3
def n_phi1 : Nat := ((List.range 3).filter (· != 0)).length

/-- Rekursion n_θ,g = n_θ,g−1 + n_φ,g−1. -/
def n_theta2 : Nat := n_theta1 + n_phi1
def n_phi2 : Nat := phi n_theta2
def n_theta3 : Nat := n_theta2 + n_phi2

/-- n_φ,3: der einzige neue Primteiler von |GF(81)*| = 80. -/
def n_phi3 : Nat :=
  ((FfgftPilot.Dok338.primteiler 80).filter FfgftPilot.Dok338.neu).headD 0

theorem Wicklungszahlen :
    ((n_theta1, n_phi1) == (3, 2) && (n_theta2, n_phi2) == (5, 4) &&
     (n_theta3, n_phi3) == (9, 5)) = true := by
  decide +kernel

/-- Zusammenhänge der Tabelle: n_θ,2 = n_φ,3 = 5 (Rekursion trifft den neuen
    Primteiler), n_θ,3 = 3² = char². -/
theorem Querbezuege :
    (n_theta2 == n_phi3 && n_theta3 == 3 ^ 2) = true := by
  decide +kernel

/-- Abgrenzung: n_φ folgt keiner einheitlichen φ-Regel (φ(n_θ,3) = φ(9) = 6,
    n_φ,3 = 5), und 5 ist der kleinste Primteiler von 80 nur unter den
    Primteilern > 3 bzw. den neuen; der kleinste Primteiler von 80 ist 2. -/
theorem Abgrenzung :
    (phi n_theta3 == 6 && phi n_theta3 != n_phi3 &&
     (FfgftPilot.Dok338.primteiler 80).headD 0 == 2 &&
     ((FfgftPilot.Dok338.primteiler 80).filter (fun q => 3 < q)).headD 0 == 5) = true := by
  decide +kernel

/-! ## r_i = n_φ²/n_θ -/

def r (nt np : Nat) : B := (np ^ 2, nt)

theorem r_Werte :
    (gleich (r n_theta1 n_phi1) (4, 3) &&
     gleich (r n_theta2 n_phi2) (16, 5) &&
     gleich (r n_theta3 n_phi3) (25, 9) &&
     gleich (r n_theta1 n_phi1) FfgftPilot.Dok338.r_e &&
     gleich (r n_theta2 n_phi2) FfgftPilot.Dok338.r_mu) = true := by
  decide +kernel

end FfgftPilot.Dok317
