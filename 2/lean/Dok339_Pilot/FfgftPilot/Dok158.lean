/-
  Dok. 158 — Exponenten als geometrische Folge und gleiche Schrittweite 1/3

  Baut auf `FfgftPilot.Dok317` (r_i aus den Wicklungszahlen) und
  `FfgftPilot.Bruch` auf.

  Bewiesen wird die Bruchrechnung: (p_e, p_μ, p_τ) = (3/2, 1, 2/3) ist
  geometrisch mit q = 2/3, die Schritte sind 1/2 und 1/3 mit
  p·(1 − q) = Schritt, die g−2-Exponenten 5/3, 4/3 haben dieselbe
  Differenz 1/3, und der rationale Brückenfaktor ist r_μ/r_τ = 144/125.
  Das Verhältnis q = 2/3 selbst ist im Dokument eine Setzung; Koide-Wert
  und Massen sind empirische Aussagen und nicht Gegenstand des Beweises.
-/
import FfgftPilot.Dok317
import FfgftPilot.Bruch

namespace FfgftPilot.Dok158
open FfgftPilot.Bruch

def p_e : B := (3, 2)
def p_mu : B := (1, 1)
def p_tau : B := (2, 3)
def q : B := (2, 3)

theorem geometrische_Folge :
    (gleich (mal p_e q) p_mu && gleich (mal p_mu q) p_tau) = true := by
  decide +kernel

/-- Δp(e→μ) = 1/2 = p_e·(1 − q),  Δp(μ→τ) = 1/3 = p_μ·(1 − q). -/
theorem Schrittweiten :
    (gleich (minus p_e p_mu) (1, 2) &&
     gleich (mal p_e (minus (ganz 1) q)) (1, 2) &&
     gleich (minus p_mu p_tau) (1, 3) &&
     gleich (mal p_mu (minus (ganz 1) q)) (1, 3)) = true := by
  decide +kernel

/-- g−2-Exponenten q_μ = 5/3, q_τ = 4/3: dieselbe Differenz 1/3 wie
    p_μ − p_τ. -/
def q_mu_g2 : B := (5, 3)
def q_tau_g2 : B := (4, 3)

theorem gleiche_Schrittweite :
    (gleich (minus q_mu_g2 q_tau_g2) (1, 3) &&
     gleich (minus q_mu_g2 q_tau_g2) (minus p_mu p_tau)) = true := by
  decide +kernel

/-- Rationaler Teil der Brückenformel: m_τ/m_μ = (r_τ/r_μ)·f^{1/3} mit
    r_τ/r_μ = (25/9)/(16/5) = 125/144, also Δa-Verhältnis
    = (144/125)·m_τ/m_μ. -/
theorem Brueckenfaktor :
    (gleich (durch (FfgftPilot.Dok317.r FfgftPilot.Dok317.n_theta3 FfgftPilot.Dok317.n_phi3)
                   (FfgftPilot.Dok317.r FfgftPilot.Dok317.n_theta2 FfgftPilot.Dok317.n_phi2))
            (125, 144) &&
     gleich (durch (FfgftPilot.Dok317.r FfgftPilot.Dok317.n_theta2 FfgftPilot.Dok317.n_phi2)
                   (FfgftPilot.Dok317.r FfgftPilot.Dok317.n_theta3 FfgftPilot.Dok317.n_phi3))
            (144, 125)) = true := by
  decide +kernel

end FfgftPilot.Dok158
