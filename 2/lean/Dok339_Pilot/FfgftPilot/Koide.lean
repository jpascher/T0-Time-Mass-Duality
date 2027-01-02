/-
  Koide-Amplitude d/c = √2 (Dok. 353, 402) — Lean-Prüfung

  Bewiesen wird endliche Arithmetik:
  * K1: Für √m = (x₀, x₁, x₂) ist die Koide-Bedingung Q = 2/3, also 3q = 2s² mit
    s = Σxₖ und q = Σxₖ², gleichbedeutend damit, dass der Z₃-symmetrische Anteil
    (Norm s²/3) und der nicht-triviale Anteil (Norm q − s²/3) gleich groß sind.
    Beide Anteile stehen senkrecht aufeinander.
  * K2: Von vier naheliegenden Zählweisen der Gleichverteilung (je komplexem
    Charakter, je reellem Freiheitsgrad bei freier Phase, je reellem Sektor,
    je freier Amplitude bei festgelegter Phase) geben genau die beiden letzten
    Q = 2/3; die ersten beiden geben Q = 1.
  * K3: Für Z_N ist die Zahl der reellen Sektoren (Bahnen von k ↦ −k) gleich
    ⌊N/2⌋ + 1, und gleiches Gewicht je Sektor gibt Q = r/N; Q = 2/3 ist das nur
    bei N = 3 und N = 6. Beides gilt für jedes N ≥ 2 (abgezählt bis 12, dann
    allgemein bewiesen).
  * K4: 2 ist keine Norm in ℤ[ω], und a² = 2·N(b) hat in ganzen Zahlen nur die
    Lösung a = 0 (abgezählt bis 10, dann mit dem Abstieg für alle ganzen Zahlen
    bewiesen); in ℤ[i] gibt es eine (2² = 2·(1² + 1²)).
  * K5: Im Hurwitz-Gitter D4 gibt es 24 Elemente der Norm 1 und 24 der Norm 2;
    Multiplikation mit 1 + i bildet die erste Schale genau auf die zweite ab.

  Nicht Gegenstand des Beweises: dass die Massen der geladenen Leptonen die
  Gleichverteilung je reellem Sektor erfüllen sollen (das ist die Setzung aus Dok. 402), die Messwerte und die Lesart der Gitterschalen.
-/

namespace FfgftPilot.Koide

/-! ## K1: Koide-Bedingung = gleiche Anteile der beiden Sektoren -/

/-- Mit S = s²: 3q = 2S genau dann, wenn S/3 = q − S/3, also S = 3q − S. -/
theorem Koide_gleiche_Anteile (q S : Int) : (3 * q = 2 * S) ↔ (S = 3 * q - S) := by
  omega

def gitter (k : Nat) : List Int :=
  (List.range (2 * k + 1)).map (fun i => Int.ofNat i - Int.ofNat k)

def drei (x0 x1 x2 : Int) : List Int := [x0, x1, x2]
def summe (v : List Int) : Int := v.foldl (· + ·) 0
def skalar (u v : List Int) : Int := (List.zipWith (· * ·) u v).foldl (· + ·) 0

/-- Symmetrischer Anteil (dreifach skaliert): s·(1,1,1); nicht-trivialer Anteil
    (dreifach skaliert): 3x − s·(1,1,1). Sie stehen senkrecht aufeinander, und
    ihre Normen addieren sich zu 9q. -/
def senkrecht (v : List Int) : Bool :=
  let s := summe v
  let sym := [s, s, s]
  let nt := v.map (fun x => 3 * x - s)
  skalar sym nt == 0 && skalar sym sym + skalar nt nt == 9 * skalar v v

theorem Zerlegung_senkrecht :
    (gitter 3).all (fun a => (gitter 3).all (fun b => (gitter 3).all
      (fun c => senkrecht (drei a b c)))) = true := by
  decide +kernel

/-! ## K2: Welche Zählweise der Gleichverteilung gibt Q = 2/3? -/

/-- (Gewicht symmetrisch, Gewicht nicht-trivial) je Zählweise:
    komplexe Charaktere (1, 2), reelle Freiheitsgrade bei freier Phase (1, 2),
    reelle Sektoren (1, 1), freie Amplituden bei festgelegter Phase (1, 1).
    Q = (t + n)/(3t). -/
def regeln : List (Nat × Nat) := [(1, 2), (1, 2), (1, 1), (1, 1)]

def istKoide (r : Nat × Nat) : Bool := 3 * (r.1 + r.2) == 2 * (3 * r.1)
def istEins (r : Nat × Nat) : Bool := r.1 + r.2 == 3 * r.1

theorem Zaehlweisen :
    (regeln.map istKoide == [false, false, true, true]
      && regeln.map istEins == [true, true, false, false]) = true := by
  decide

/-! ## K3: Reelle Sektoren von Z_N und Q = r/N -/

def negN (n k : Nat) : Nat := (n - k) % n

/-- Ein Vertreter je Bahn von k ↦ −k. -/
def sektoren (n : Nat) : Nat := ((List.range n).filter (fun k => k ≤ negN n k)).length

theorem Sektoren_Z3 : sektoren 3 = 2 := by decide

theorem Sektoren_Formel :
    (List.range 11).all (fun i => sektoren (i + 2) == (i + 2) / 2 + 1) = true := by
  decide

theorem Q_zwei_Drittel_nur_N3_N6 :
    ((List.range 11).filter (fun i => 3 * sektoren (i + 2) == 2 * (i + 2))).map (· + 2)
      = [3, 6] := by
  decide

/-! ## K4: √2 liegt nicht in der Eisenstein-Arithmetik -/

def eNorm (x y : Int) : Int := x * x - x * y + y * y

theorem Zwei_keine_Eisenstein_Norm :
    (gitter 3).all (fun x => (gitter 3).all (fun y => eNorm x y != 2)) = true := by
  decide +kernel

theorem Koide_nicht_in_Zomega :
    (List.range 10).all (fun a => (gitter 10).all (fun x => (gitter 10).all
      (fun y => Int.ofNat (a + 1) * Int.ofNat (a + 1) != 2 * eNorm x y))) = true := by
  decide +kernel

theorem Koide_in_Zi : (2 : Int) * 2 = 2 * (1 * 1 + 1 * 1) := by decide

/-! ## K5: Die beiden innersten Schalen des Hurwitz-Gitters D4 -/

def koord : List Int := [-2, -1, 0, 1, 2]

/-- Alle Vektoren mit Koordinaten in {−2, …, 2}; Hurwitz-Zahlen doppelt skaliert. -/
def alle4 : List (List Int) :=
  koord.flatMap fun a => koord.flatMap fun b => koord.flatMap fun c =>
    koord.map fun d => [a, b, c, d]

/-- Doppelt skaliert: alle Koordinaten gerade oder alle ungerade. -/
def hurwitz (v : List Int) : Bool :=
  v.all (fun x => x % 2 == 0) || v.all (fun x => x % 2 == 1)

/-- Norm 1 ↔ skalierte Norm 4, Norm 2 ↔ skalierte Norm 8. -/
def schale1 : List (List Int) := alle4.filter (fun v => hurwitz v && skalar v v == 4)
def schale2 : List (List Int) := alle4.filter (fun v => hurwitz v && skalar v v == 8)

def qmul (p q : List Int) : List Int :=
  let a1 := p.getD 0 0; let b1 := p.getD 1 0; let c1 := p.getD 2 0; let d1 := p.getD 3 0
  let a2 := q.getD 0 0; let b2 := q.getD 1 0; let c2 := q.getD 2 0; let d2 := q.getD 3 0
  [a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
   a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
   a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
   a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2]

/-- (1 + i)·u, wieder doppelt skaliert: (2 + 2i)·(2u)/2. -/
def malEinsPlusI (u : List Int) : List Int := (qmul [2, 2, 0, 0] u).map (fun x => x / 2)

theorem Schalen_24 : (schale1.length == 24 && schale2.length == 24) = true := by
  decide +kernel

theorem EinsPlusI_Schale1_auf_Schale2 :
    ((schale1.map malEinsPlusI).all (fun w => schale2.contains w)
      && schale2.all (fun w => (schale1.map malEinsPlusI).contains w)) = true := by
  decide +kernel

/-! ## K3 und K4 ohne Grenze -/

set_option grind.warning false

/-- Von den Zahlen 0, …, m − 1 sind min(m, h + 1) höchstens h. -/
theorem filter_bis (h m : Nat) :
    ((List.range m).filter (fun k => decide (k ≤ h))).length = min m (h + 1) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [List.range_succ, List.filter_append, List.length_append, ih]
    by_cases hk : m ≤ h
    · simp [hk]; omega
    · simp [hk]; omega

/-- K3 für jedes N: Die Zahl der Bahnen von k ↦ −k in Z_N ist ⌊N/2⌋ + 1. -/
theorem Sektoren_allgemein (n : Nat) (hn : 2 ≤ n) : sektoren n = n / 2 + 1 := by
  have h1 : (List.range n).filter (fun k => decide (k ≤ negN n k)) =
      (List.range n).filter (fun k => decide (k ≤ n / 2)) := by
    apply List.filter_congr
    intro k hk
    have hk' := List.mem_range.1 hk
    have : (k ≤ negN n k) ↔ (k ≤ n / 2) := by
      unfold negN
      rcases Nat.eq_zero_or_pos k with h0 | h0
      · subst h0; simp
      · rw [Nat.mod_eq_of_lt (by omega)]; omega
    simp only [this]
  unfold sektoren
  rw [h1, filter_bis]; omega

/-- Q = r/N ist für jedes N ≥ 2 nur bei N = 3 und N = 6 gleich 2/3. -/
theorem Q_zwei_Drittel_allgemein (n : Nat) (hn : 2 ≤ n) :
    3 * sektoren n = 2 * n ↔ n = 3 ∨ n = 6 := by
  rw [Sektoren_allgemein n hn]; omega

/-- Ist die Eisenstein-Norm gerade, so sind beide Koordinaten gerade. -/
theorem Norm_gerade (x y m : Int) (h : eNorm x y = 2 * m) : x % 2 = 0 ∧ y % 2 = 0 := by
  unfold eNorm at h
  have e : (x * x - x * y + y * y) % 2 = 0 := by omega
  rcases Int.emod_two_eq x with hx | hx <;> rcases Int.emod_two_eq y with hy | hy <;>
    simp [Int.add_emod, Int.sub_emod, Int.mul_emod, hx, hy] at e ⊢

/-- Doppelte Koordinaten geben die vierfache Norm. -/
theorem Norm_doppelt (x y : Int) : eNorm (2 * x) (2 * y) = 4 * eNorm x y := by
  unfold eNorm; grind +ring

/-- K4 für alle ganzen Zahlen: 2 ist keine Eisenstein-Norm. -/
theorem Zwei_nie_Norm (x y : Int) : eNorm x y ≠ 2 := by
  intro h
  obtain ⟨hx, hy⟩ := Norm_gerade x y 1 (by omega)
  obtain ⟨a, rfl⟩ : ∃ a, x = 2 * a := ⟨x / 2, by omega⟩
  obtain ⟨b, rfl⟩ : ∃ b, y = 2 * b := ⟨y / 2, by omega⟩
  rw [Norm_doppelt] at h; omega

/-- Der Abstieg: a² = 2·N(b) hat in ganzen Zahlen nur die Lösung a = 0. √2 ist also kein Quotient
    von Längen aus ℤ[ω]. -/
theorem Abstieg (a x y : Int) (h : a * a = 2 * eNorm x y) : a = 0 := by
  have key : ∀ n : Nat, ∀ a x y : Int, a.natAbs ≤ n → a * a = 2 * eNorm x y → a = 0 := by
    intro n
    induction n with
    | zero => intro a _ _ hn _; omega
    | succ n ih =>
      intro a x y hn h
      have ha : a % 2 = 0 := by
        have e : (a * a) % 2 = 0 := by omega
        rcases Int.emod_two_eq a with h0 | h0
        · exact h0
        · simp [Int.mul_emod, h0] at e
      obtain ⟨b, rfl⟩ : ∃ b, a = 2 * b := ⟨a / 2, by omega⟩
      have h2 : 2 * b * (2 * b) = 4 * (b * b) := by grind +ring
      obtain ⟨hx, hy⟩ := Norm_gerade x y (b * b) (by omega)
      obtain ⟨u, rfl⟩ : ∃ u, x = 2 * u := ⟨x / 2, by omega⟩
      obtain ⟨v, rfl⟩ : ∃ v, y = 2 * v := ⟨y / 2, by omega⟩
      rw [Norm_doppelt] at h
      by_cases hb : b = 0
      · omega
      · have := ih b u v (by omega) (by omega); omega
  exact key a.natAbs a x y (Nat.le_refl _) h

/-! ## K6 Zwei Schritte statt des Kehrwerts; die Ruhelage -/

/-- Bleiben hat das Gewicht c, jeder der beiden Schritte b, und im Kosinus stehen beide, also d = 2b.
    Sind beide Schritte zusammen so stark wie das Bleiben, b² + b² = c², so ist d² = 2c², und umgekehrt. -/
theorem Zwei_Schritte (b c d : Int) (hd : d = 2 * b) : b * b + b * b = c * c ↔ d * d = 2 * (c * c) := by
  subst hd
  have h : 2 * b * (2 * b) = 4 * (b * b) := by grind +ring
  rw [h]; omega

/-- Bei festem Produkt ist die Summe zweier Gewichte am kleinsten, wenn sie gleich sind, und nur dort. -/
theorem Ruhelage (a b : Int) :
    4 * (a * b) ≤ (a + b) * (a + b) ∧ ((a + b) * (a + b) = 4 * (a * b) ↔ a = b) := by
  have h : (a + b) * (a + b) = 4 * (a * b) + (a - b) * (a - b) := by grind +ring
  have h0 : 0 ≤ (a - b) * (a - b) := by
    rcases Int.le_total 0 (a - b) with h1 | h1
    · exact Int.mul_nonneg h1 h1
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h1 h1
  refine ⟨by omega, ?_, ?_⟩
  · intro e
    have : (a - b) * (a - b) = 0 := by omega
    rcases Int.mul_eq_zero.mp this with h1 | h1 <;> omega
  · intro e; subst e; grind +ring

end FfgftPilot.Koide
