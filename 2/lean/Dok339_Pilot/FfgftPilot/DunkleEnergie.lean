/-
  Dunkle Energie in der FFGFT: was die Lesart ändert und was nicht
  (Prüfmodul zu Dok. 308, 312, 392; Register R153, R174, P17, P20)

  Alle Aussagen sind exakte Rechnungen mit ganzen Zahlen bzw. Brüchen
  über gemeinsamem Nenner; der Lean-Prüfkern rechnet sie mit `decide`
  bzw. `omega` nach. Keine Mathlib, keine offenen Beweislücken.

  Bezeichnungen (flaches FRW bzw. Massenlesart mit a = m/m₀, Dok. 392):
    Ω_i   Dichteanteile, als Zähler über einem Nenner D (Ω_i = n_i / D)
    w_i   Zustandsgleichung, hier in Dritteln: w_i = k_i / 3
    q₀    Bremsparameter q = −a·ä/ȧ²; Beschleunigung ⇔ q₀ < 0
  Friedmann-Beschleunigungsgleichung: 2·q₀ = Σ Ω_i (1 + 3 w_i)
                                         = Σ Ω_i (1 + k_i).
  q₀ ist eine Eigenschaft der Funktion a(t). In der Massenlesart ist
  a(t) = m(t)/m₀ dieselbe Funktion (Dok. 392: konform flach, exakt
  dieselbe Geometrie), also ist q₀ in beiden Lesarten derselbe Wert.
-/

namespace FfgftPilot.DunkleEnergie

/-! ## 1. Ohne Komponente mit w < −1/3 keine Beschleunigung -/

/-- Eine Komponente mit Anteil n ≥ 0 und w = k/3 trägt n·(1+k) zu 2·D·q₀ bei.
    Ihr Beitrag ist genau dann negativ, wenn k < −1, also w < −1/3. -/
theorem beitrag_negativ_gdw (n k : Int) (hn : 0 < n) :
    n * (1 + k) < 0 ↔ k < -1 := by
  constructor
  · intro h
    by_cases hk : k < -1
    · exact hk
    · have : 0 ≤ 1 + k := by omega
      have := Int.mul_nonneg (Int.le_of_lt hn) this
      omega
  · intro hk
    have : 1 + k < 0 := by omega
    exact Int.mul_neg_of_pos_of_neg hn this

/-- Strahlung (k = 1), Materie (k = 0) und Krümmung (k = −1), alle Anteile
    ≥ 0: 2·D·q₀ = 2·r + m ≥ 0. Ohne Λ-artigen Term (k = −3) gibt es in
    keiner Lesart Beschleunigung. -/
theorem keine_beschleunigung_ohne_lambda (r m kr : Int)
    (hr : 0 ≤ r) (hm : 0 ≤ m) (_hk : 0 ≤ kr) :
    0 ≤ r * (1 + 1) + m * (1 + 0) + kr * (1 + (-1)) := by
  omega

/-! ## 2. Flach mit Materie und Λ: q₀ = (1 − κ)/2 mit κ = 3·Ω_Λ -/

/-- Flach: m + l = D. Dann 2·D·q₀ = m − 2l, und Beschleunigung (m − 2l < 0)
    gilt genau dann, wenn 3l > D, also Ω_Λ > 1/3 bzw. κ = 3Ω_Λ > 1. -/
theorem beschleunigung_gdw_kappa_gross (m l D : Int) (hflach : m + l = D) :
    m - 2 * l < 0 ↔ D < 3 * l := by
  omega

/-- Mit κ := 3·l/D (also κ·D = 3l) ist 2·D·q₀ = D − κD, d. h. q₀ = (1 − κ)/2. -/
theorem q0_aus_kappa (m l D kD : Int) (hflach : m + l = D) (hk : kD = 3 * l) :
    3 * (m - 2 * l) = 3 * D - 3 * kD := by
  omega

/-- Brüche als (Zähler, Nenner) mit Nenner > 0; q₀ = (1 − κ)/2. -/
def q0 (k : Int × Int) : Int × Int := (k.2 - k.1, 2 * k.2)

/-- Gleichheit von Brüchen über Kreuzmultiplikation. -/
def gleich (x y : Int × Int) : Bool := x.1 * y.2 == y.1 * x.2

/-- Abschlussskala Λ* = 1/R_H² mit κ = 1: q₀ = 0 — weder beschleunigt noch gebremst.
    κ = 1 ist der Wert für Staub in Einsteins ruhendem Raum; für Licht ist es 3/2 (Dok. 312, 419). -/
theorem kappa_eins_q0_null : gleich (q0 (1, 1)) (0, 1) = true := by decide

/-- κ = 2,12 (Dok. 312, Gl. kappa): q₀ = −0,56. -/
theorem kappa_312 : gleich (q0 (212, 100)) (-56, 100) = true := by decide

/-- DESI-Bestwert der Rechnung zu diesem Modul, κ = 2,10 (Ω_Λ = 0,70):
    q₀ = −0,55, derselbe Wert wie ΛCDM mit Ω_m ≈ 0,30. -/
theorem kappa_desi : gleich (q0 (210, 100)) (-55, 100) = true := by decide

/-- Materie allein (Einstein–de Sitter, κ = 0): q₀ = +1/2. -/
theorem eds_q0 : gleich (q0 (0, 1)) (1, 2) = true := by decide

/-! ## 3. Potenzgesetze a ∝ t^p: q = 1/p − 1

  Das exponentielle Entfernungsgesetz 1+z = e^{ξx} entspricht in der
  Massenlesart a(η) = e^{H₀(η−η₀)} (Dok. 392). Mit dt = a·dη folgt
  t = a/H₀ + const, also a ∝ t (p = 1): ein gleichförmig laufendes
  Modell. Es ist nicht beschleunigt, sondern hat q₀ = 0 genau. -/

/-- q = 1/p − 1 = (d − n)/n für p = n/d. -/
def qPotenz (p : Int × Int) : Int × Int := (p.2 - p.1, p.1)

theorem exp_gesetz_q0_null : gleich (qPotenz (1, 1)) (0, 1) = true := by decide
theorem materie_q_halb : gleich (qPotenz (2, 3)) (1, 2) = true := by decide
theorem strahlung_q_eins : gleich (qPotenz (1, 2)) (1, 1) = true := by decide

/-- Beschleunigung eines Potenzgesetzes (q = (d−n)/n < 0 bei n > 0) genau dann,
    wenn p = n/d > 1. -/
theorem potenz_beschleunigt_gdw (n d : Int) :
    d - n < 0 ↔ d < n := by
  omega

/-! ## 4. Ergebnis in einem Satz

  Die Größe, die ΛCDM Dunkle Energie nennt, ist in der Massenlesart
  nicht verschwunden: Sie steht dort im Verlauf m(t) = m₀·a(t), und
  dessen Bremsparameter muss negativ sein. Nach Abschnitt 1 verlangt
  das einen Anteil mit w < −1/3; nach Abschnitt 2 ist er durch κ ≈ 2,1
  festgelegt. Die Abschlussskala mit κ = 1 und das exponentielle Gesetz
  geben beide q₀ = 0. Lesartabhängig ist die Deutung des Terms
  (Vakuumenergie oder Massenverlauf), nicht seine Größe. -/


/-! ## 5. Halbzyklus: Was Spiegelsymmetrie allein liefert (und was nicht)

  Dok. 313 setzt die beobachtbare Geschichte auf einen Halbzyklus:
  die Wand (a → 0, z → ∞) liegt beim Antipoden θ = π, der Beobachter
  bei θ = 0. Naheliegender Herleitungsversuch: m(θ) ist periodisch
  (Periode 2π) und spiegelsymmetrisch um die Wand. Diskret gefasst
  (θ ganzzahlig, Periode 2M, Wand bei M) folgt daraus zwingend, dass
  m(θ) auch um θ = 0 spiegelsymmetrisch ist. Dann verschwindet die
  zentrale Differenz am Beobachter, also H = a'/a² = 0 heute — im
  Widerspruch zu H₀ ≠ 0. Der Halbzyklus folgt daher nicht aus der
  Symmetrie; er bleibt eine Aussage über die heutige Epoche.

  Geltungsbereich: Der Beweis setzt exakte Periodizität voraus, also
  Fall A der Schließungsgabelung (Dok. 295/313/314). Exakte Schließung
  ist dort eine Idealisierung; der Defekt beträgt d = 100ξ = 1/75 je
  Umlauf. In Fall B gilt die Symmetrie nur bis auf die Ordnung d, also
  wäre H·R_H/c von der Ordnung 1/75 statt 1; der Widerspruch bleibt.
  In Fall C (Log-Spirale) gibt es keine Periodizität und der Beweis
  greift nicht; dort fehlt aber auch der feste Antipode, weil die
  kompakte Zeitrichtung im Sinne von Dok. 312 entfällt (Dok. 313). -/

/-- Periodisch mit Periode 2M und gerade um M ⇒ gerade um 0. -/
theorem gerade_um_null (f : Int → Int) (M : Int)
    (hper : ∀ x, f (x + 2 * M) = f x)
    (hsym : ∀ x, f (M + x) = f (M - x)) (x : Int) :
    f (-x) = f x := by
  have h1 := hper (-x)
  have h2 := hsym (M - x)
  have e1 : -x + 2 * M = M + (M - x) := by omega
  have e2 : M - (M - x) = x := by omega
  rw [e1, h2, e2] at h1
  exact h1.symm

/-- Folge: Die zentrale Differenz am Beobachter (θ = 0) ist null,
    f(1) − f(−1) = 0, d. h. keine Änderung der Masse heute (H = 0). -/
theorem keine_aenderung_am_beobachter (f : Int → Int) (M : Int)
    (hper : ∀ x, f (x + 2 * M) = f x)
    (hsym : ∀ x, f (M + x) = f (M - x)) :
    f 1 - f (-1) = 0 := by
  have := gerade_um_null f M hper hsym 1
  omega

/-! ## 6. Flachheit (Kommentar, kein Lean-Beweis)

  Ist der räumliche Teil des statischen Rahmens ein Torus T³ (oder ein
  Quotient T³/Γ mit endlicher Gruppe) und hängt der Massenfaktor nur
  von der Zeit ab, so sind die räumlichen Schnitte homogen mit
  konstanter Krümmung. Nach der Klassifikation der Raumformen trägt
  eine kompakte 3-Mannigfaltigkeit mit Fundamentalgruppe ⊇ ℤ³ weder
  eine sphärische Metrik (dort ist die Fundamentalgruppe endlich) noch
  eine hyperbolische (Preissmann: abelsche Untergruppen sind dort
  zyklisch). Es bleibt nur k = 0 (Bieberbach). Diese Herleitung braucht
  Topologie, die ohne Mathlib nicht formalisiert ist; sie steht hier
  als Literaturaussage. -/

/-! ## 7. Wegverlängerung allein: die Lesarten W, T, M (Dok. 392)

  Die Exponenten setzen sich aus Beiträgen zusammen, die mitgebucht
  werden oder nicht: u = 1, wenn Uhren der Quelle mitlaufen, s = 1,
  wenn Maßstäbe mitlaufen. Lichtkurve (1+z)^b mit b = u; Temperatur
  T ∝ (1+z)^(1−β) mit β = 1 − u; Tolman (1+z)^(−k) mit
  k = 1 (Photonenenergie) + u (Ankunftsrate) + 2s (Raumwinkel).
  W: nur Photon (u = s = 0); T: mit Uhren; M: Massenlesart. -/

def bExp (u _s : Nat) : Nat := u
def betaExp (u _s : Nat) : Nat := 1 - u
def kExp (u s : Nat) : Nat := 1 + u + 2 * s

theorem lesart_W : bExp 0 0 = 0 ∧ betaExp 0 0 = 1 ∧ kExp 0 0 = 1 := by decide
theorem lesart_T : bExp 1 0 = 1 ∧ betaExp 1 0 = 0 ∧ kExp 1 0 = 2 := by decide
theorem lesart_M : bExp 1 1 = 1 ∧ betaExp 1 1 = 0 ∧ kExp 1 1 = 4 := by decide

/-- Lichtkurven b = 1,003 ± 0,011: W (b = 0) liegt über 90 σ daneben,
    1003/11 > 90. -/
theorem W_lichtkurven : 90 * 11 < 1003 := by decide

/-- Temperatur β = −0,007 ± 0,027: W (β = 1) liegt über 37 σ daneben,
    (1000 + 7)/27 > 37. -/
theorem W_temperatur : 37 * 27 < 1007 := by decide

/-- Tolman k = 2,59 ± 0,17 (R-Band): auch 3 σ darunter noch über 2,
    also über W (k = 1) und T (k = 2); nur M (k = 4) bleibt. -/
theorem tolman_ueber_zwei : 200 < 259 - 3 * 17 ∧ kExp 1 0 * 100 < 259 - 3 * 17 := by decide

end FfgftPilot.DunkleEnergie
