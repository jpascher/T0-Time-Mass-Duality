/-
  Dok. 431 (FFGFT pur) — Der Takt außen: Malnehmen mit λ, λ² = λ − 3

  Eine Zahl a + b·λ wird als Paar ganzer Zahlen (a, b) geführt. Alle Sätze gelten für beliebige
  Rundenlängen n, nicht nur für nachgerechnete.

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Satz 5: 1 + λ + λ² + λ³ = −5, und außer n = 4 gibt es kein n ≥ 2, für das
    1 + λ + … + λⁿ⁻¹ eine ganze Zahl ist. Der Beweis geht über die Primzahl 23 und gilt für
    alle n (Satz `nur_vier_Takte`).
  * Warum vier: für λ² = tλ − p ist die Summe über vier Takte (1 − p − tp) + (1 + t + t² − p)λ;
    bei t = 1 verschwindet der zweite Teil genau für p = 3.
  * Satz 3, rechte Seite: |λⁿ − 1|² = 3ⁿ + 1 − Sₙ mit S₀ = 2, S₁ = 1, Sₙ₊₂ = Sₙ₊₁ − 3Sₙ, für alle n.
    Die Werte für n = 1 bis 6 sind 3, 15, 36, 75, 213, 720.
  * Nichtschließung: λⁿ ist für n ≥ 1 nie reell, der Drehwinkel also kein Bruchteil des
    Vollkreises. Die Lücke nach vier Takten ist −5-mal die Lücke nach einem Takt.

  Nicht Gegenstand des Beweises: dass die Zahl der Plätze innen für jedes n gleich |λⁿ − 1|² ist
  (Moisio, Hasse); bis n = 6 zählt das `Dok431Innen.lean` nach. Die Formel für die Zahl der Löcher
  ist im Satz `Richtungen` eine Annahme.
-/

namespace FfgftPilot.Dok431Takt

/-- Die Zahl a + b·λ. -/
structure Z where
  a : Int
  b : Int
deriving DecidableEq, Repr

/-- Rechenregeln für ganze Zahlen ausmultiplizieren, der Rest ist linear. -/
macro "ausrechnen" : tactic => `(tactic|
  (simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_assoc, Int.mul_comm,
     Int.mul_left_comm, Int.neg_mul, Int.mul_neg, Int.mul_one, Int.one_mul, Int.mul_zero,
     Int.zero_mul, Int.zero_add, Int.add_zero, Int.reduceMul] <;> omega))

def add (u v : Z) : Z := ⟨u.a + v.a, u.b + v.b⟩
/-- (a + bλ)(c + dλ) mit λ² = λ − 3. -/
def mul (u v : Z) : Z := ⟨u.a * v.a - 3 * (u.b * v.b), u.a * v.b + u.b * v.a + u.b * v.b⟩
/-- Ganzzahliges Vielfaches. -/
def mal (k : Int) (u : Z) : Z := ⟨k * u.a, k * u.b⟩
def eins : Z := ⟨1, 0⟩
def lam : Z := ⟨0, 1⟩

theorem ext' {u v : Z} (h1 : u.a = v.a) (h2 : u.b = v.b) : u = v := by
  cases u; cases v; simp_all

theorem lam_Gleichung : mul lam lam = ⟨-3, 1⟩ := by decide

theorem mul_assoc' (u v w : Z) : mul (mul u v) w = mul u (mul v w) := by
  apply ext' <;> simp only [mul] <;> ausrechnen
theorem mul_comm' (u v : Z) : mul u v = mul v u := by
  apply ext' <;> simp only [mul] <;> ausrechnen
theorem mul_add' (u v w : Z) : mul u (add v w) = add (mul u v) (mul u w) := by
  apply ext' <;> simp only [mul, add] <;> ausrechnen
theorem mul_eins (u : Z) : mul u eins = u := by
  apply ext' <;> simp [mul, eins]
theorem eins_mul (u : Z) : mul eins u = u := by
  apply ext' <;> simp [mul, eins]
theorem add_assoc' (u v w : Z) : add (add u v) w = add u (add v w) := by
  apply ext' <;> simp only [add] <;> omega

/-- uᵏ. -/
def pot (u : Z) : Nat → Z
  | 0 => eins
  | k + 1 => mul (pot u k) u

/-- 1 + u + … + uᵏ⁻¹. -/
def reihe (u : Z) : Nat → Z
  | 0 => ⟨0, 0⟩
  | k + 1 => add (reihe u k) (pot u k)

/-- Rundensumme 1 + λ + … + λⁿ⁻¹ = xₙ + yₙλ. -/
def runde (n : Nat) : Z := reihe lam n

/-! ## Vier Takte -/

/-- Satz 5, erster Teil: 1 + λ + λ² + λ³ = −5. -/
theorem vier_Takte : runde 4 = ⟨-5, 0⟩ := by decide

/-- λ⁴ − 1 = −5(λ − 1): die Lücke nach vier Takten zeigt der nach einem Takt entgegen und ist
    fünfmal so lang. -/
theorem Luecke_vier : add (pot lam 4) ⟨-1, 0⟩ = mal (-5) (add lam ⟨-1, 0⟩) := by decide

/-! ## Potenzgesetze -/

theorem pot_add (u : Z) (m k : Nat) : pot u (m + k) = mul (pot u m) (pot u k) := by
  induction k with
  | zero => simp [pot, mul_eins]
  | succ k ih => rw [← Nat.add_assoc, pot, ih, pot, mul_assoc']

theorem pot_mul (u : Z) (m k : Nat) : pot u (m * k) = pot (pot u m) k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Nat.mul_succ, pot_add, ih, pot]

/-- Eine Reihe zerfällt in eine Teilreihe und den verschobenen Rest. -/
theorem reihe_add (u : Z) (m k : Nat) :
    reihe u (m + k) = add (reihe u m) (mul (pot u m) (reihe u k)) := by
  induction k with
  | zero => apply ext' <;> simp [reihe, add, mul]
  | succ k ih => rw [← Nat.add_assoc, reihe, ih, reihe, mul_add', pot_add, add_assoc']

/-- Eine Reihe aus k Blöcken der Länge m. -/
theorem reihe_mul (u : Z) (m k : Nat) :
    reihe u (m * k) = mul (reihe u m) (reihe (pot u m) k) := by
  induction k with
  | zero => apply ext' <;> simp [reihe, mul]
  | succ k ih =>
    rw [Nat.mul_succ, reihe_add, ih, reihe, mul_add', pot_mul]
    congr 1
    exact mul_comm' _ _

/-! ## Der Abstieg modulo 23 -/

/-- 0 + 1 + … + (k − 1). -/
def drei_eck : Nat → Int
  | 0 => 0
  | k + 1 => drei_eck k + k

/-- (1 + 23σ)ᵏ = 1 + 23kσ + 23²τ. -/
theorem pot_nahe_eins (s : Z) (k : Nat) :
    ∃ t : Z, pot (add eins (mal 23 s)) k = add eins (add (mal (23 * k) s) (mal 529 t)) := by
  induction k with
  | zero => exact ⟨⟨0, 0⟩, by apply ext' <;> simp [pot, eins, add, mal]⟩
  | succ k ih =>
    obtain ⟨t, ht⟩ := ih
    refine ⟨add (add (mal k (mul s s)) t) (mal 23 (mul t s)), ?_⟩
    rw [pot, ht]
    apply ext' <;> simp only [mul, add, mal, eins, Int.natCast_add, Int.natCast_one] <;> ausrechnen

/-- 1 + W + … + Wᵏ⁻¹ = k + 23·(0+1+…+(k−1))σ + 23²τ für W = 1 + 23σ. -/
theorem reihe_nahe_eins (s : Z) (k : Nat) :
    ∃ t : Z, reihe (add eins (mal 23 s)) k =
      add (mal k eins) (add (mal (23 * drei_eck k) s) (mal 529 t)) := by
  induction k with
  | zero => exact ⟨⟨0, 0⟩, by apply ext' <;> simp [reihe, eins, add, mal, drei_eck]⟩
  | succ k ih =>
    obtain ⟨t, ht⟩ := ih
    obtain ⟨r, hr⟩ := pot_nahe_eins s k
    refine ⟨add t r, ?_⟩
    rw [reihe, ht, hr]
    apply ext' <;> simp only [add, mal, eins, drei_eck, Int.natCast_add, Int.natCast_one] <;> ausrechnen

/-- 23 ist eine Primzahl: Teilt 23 ein Produkt, so teilt sie einen Faktor. -/
theorem prim23 (x y : Int) (h : (x * y) % 23 = 0) (hy : y % 23 ≠ 0) : x % 23 = 0 := by
  have tafel : ∀ i : Fin 23, ∀ j : Fin 23, (i.val * j.val) % 23 = 0 → j.val ≠ 0 → i.val = 0 := by
    decide
  have hx1 := Int.emod_nonneg x (by decide : (23 : Int) ≠ 0)
  have hx2 := Int.emod_lt_of_pos x (by decide : (0 : Int) < 23)
  have hy1 := Int.emod_nonneg y (by decide : (23 : Int) ≠ 0)
  have hy2 := Int.emod_lt_of_pos y (by decide : (0 : Int) < 23)
  rw [Int.mul_emod] at h
  obtain ⟨i, hi⟩ := Int.eq_ofNat_of_zero_le hx1
  obtain ⟨j, hj⟩ := Int.eq_ofNat_of_zero_le hy1
  rw [hi, hj] at h
  have := tafel ⟨i, by omega⟩ ⟨j, by omega⟩ (by simp only; exact_mod_cast h) (by simp only; omega)
  simp only at this
  omega

/-- Abstieg: Ist W = 1 + 23σ und der λ-Anteil von c nicht durch 23 teilbar, so hat
    c·(1 + W + … + Wᵏ⁻¹) nur für k = 0 den λ-Anteil null. -/
theorem abstieg : ∀ (k : Nat) (s c : Z), c.b % 23 ≠ 0 →
    (mul c (reihe (add eins (mal 23 s)) k)).b = 0 → k = 0 := by
  intro k
  induction k using Nat.strongRecOn with
  | ind k ih =>
    intro s c hc h0
    obtain ⟨t, ht⟩ := reihe_nahe_eins s k
    -- erster Schritt: 23 teilt k
    have h23 : ((k : Int) * c.b) % 23 = 0 := by
      rw [ht] at h0
      simp only [mul, add, mal, eins] at h0
      have : (k : Int) * c.b = 23 * (-(c.a * (drei_eck k * s.b) + c.b * (drei_eck k * s.a) +
          c.b * (drei_eck k * s.b)) - 23 * (c.a * t.b + c.b * t.a + c.b * t.b)) := by
        simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_assoc, Int.mul_comm,
          Int.mul_left_comm, Int.neg_mul, Int.mul_neg, Int.mul_one, Int.mul_zero, Int.zero_add,
          Int.add_zero, Int.one_mul, Int.zero_mul, Int.reduceMul] at h0 ⊢
        omega
      omega
    have hk := prim23 _ _ h23 hc
    obtain ⟨m, hm⟩ : ∃ m : Nat, k = 23 * m := ⟨k / 23, by omega⟩
    by_cases hm0 : m = 0
    · omega
    · -- zweiter Schritt: derselbe Schluss für W²³ und k/23
      exfalso
      obtain ⟨r, hr⟩ := pot_nahe_eins s 23
      obtain ⟨q, hq⟩ := reihe_nahe_eins s 23
      have hW : pot (add eins (mal 23 s)) 23 = add eins (mal 23 (add (mal 23 s) (mal 23 r))) := by
        rw [hr]
        apply ext' <;> (simp only [add, mal, eins]; try omega)
      have hS : reihe (add eins (mal 23 s)) 23 = mal 23 (add eins (mal 23 (add (mal 11 s) q))) := by
        rw [hq]
        have : drei_eck 23 = 253 := by decide
        rw [this]
        apply ext' <;> (simp only [add, mal, eins]; try omega)
      have hneu : (mul (mul c (add eins (mal 23 (add (mal 11 s) q))))
          (reihe (add eins (mal 23 (add (mal 23 s) (mal 23 r)))) m)).b = 0 := by
        rw [hm, reihe_mul, hW, hS] at h0
        generalize reihe (add eins (mal 23 (add (mal 23 s) (mal 23 r)))) m = R at h0 ⊢
        generalize add eins (mal 23 (add (mal 11 s) q)) = U at h0 ⊢
        rw [mul_assoc']
        have h1 : mul c (mul (mal 23 U) R) = mal 23 (mul c (mul U R)) := by
          apply ext' <;> simp only [mul, mal] <;> ausrechnen
        rw [h1] at h0
        simp only [mal] at h0
        omega
      have hcU : (mul c (add eins (mal 23 (add (mal 11 s) q)))).b % 23 ≠ 0 := by
        have : (mul c (add eins (mal 23 (add (mal 11 s) q)))).b =
            c.b + 23 * (mul c (add (mal 11 s) q)).b := by
          simp only [mul, add, mal, eins]
          ausrechnen
        omega
      exact hm0 (ih m (by omega) _ _ hcU hneu)

/-! ## Satz 5 für alle Rundenlängen -/

/-- λ²² = 1 + 23σ. -/
def sigma : Z := ⟨-7973, 737⟩
/-- 1 + λ + … + λ²¹ = 23ρ. -/
def rho : Z := ⟨737, 2412⟩

theorem pot_22 : pot lam 22 = add eins (mal 23 sigma) := by decide +kernel
theorem runde_22 : reihe lam 22 = mal 23 rho := by decide +kernel

/-- Rundensumme nach r + 22k Takten. -/
theorem runde_zerlegt (r k : Nat) : (runde (r + 22 * k)).b =
    (runde r).b + 23 * (mul (mul (pot lam r) rho) (reihe (add eins (mal 23 sigma)) k)).b := by
  unfold runde
  rw [reihe_add, reihe_mul, pot_22, runde_22]
  have h : mul (pot lam r) (mul (mal 23 rho) (reihe (add eins (mal 23 sigma)) k)) =
      mal 23 (mul (mul (pot lam r) rho) (reihe (add eins (mal 23 sigma)) k)) := by
    generalize reihe (add eins (mal 23 sigma)) k = R
    generalize pot lam r = P
    generalize rho = Q
    rw [mul_assoc']
    apply ext' <;> simp only [mul, mal] <;> ausrechnen
  rw [h]
  rfl

/-- Modulo 23 verschwindet der λ-Anteil im ersten Block nur für r = 0, 1, 4. -/
theorem reste_mod_23 : ∀ r : Fin 22, (runde r.val).b % 23 = 0 →
    r.val = 0 ∨ r.val = 1 ∨ r.val = 4 := by decide +kernel

/-- In diesen drei Klassen ist der Anfangswert null und der Faktor λʳρ nicht durch 23 teilbar. -/
theorem anfang : (runde 0).b = 0 ∧ (runde 1).b = 0 ∧ (runde 4).b = 0 ∧
    (mul (pot lam 0) rho).b % 23 ≠ 0 ∧ (mul (pot lam 1) rho).b % 23 ≠ 0 ∧
    (mul (pot lam 4) rho).b % 23 ≠ 0 := by decide +kernel

/-- Satz 5: Für n ≥ 2 ist 1 + λ + … + λⁿ⁻¹ nur bei n = 4 eine ganze Zahl. -/
theorem nur_vier_Takte (n : Nat) (hn : 2 ≤ n) (h : (runde n).b = 0) : n = 4 := by
  obtain ⟨r, k, hr, hnk⟩ : ∃ r k : Nat, r < 22 ∧ n = r + 22 * k := ⟨n % 22, n / 22, by omega, by omega⟩
  subst hnk
  have hz := runde_zerlegt r k
  rw [h] at hz
  have hmod : (runde r).b % 23 = 0 := by omega
  obtain ⟨h0, h1, h4, c0, c1, c4⟩ := anfang
  rcases reste_mod_23 ⟨r, hr⟩ hmod with hr' | hr' | hr' <;> simp only at hr' <;> subst hr'
  · have := abstieg k sigma _ c0 (by omega)
    omega
  · have := abstieg k sigma _ c1 (by omega)
    omega
  · have := abstieg k sigma _ c4 (by omega)
    omega

/-- Zusammengefasst: Die Rundensumme ist genau für n = 0, 1 und 4 eine ganze Zahl, und bei vier
    Takten ist sie −5. -/
theorem Satz5 : runde 4 = ⟨-5, 0⟩ ∧ ∀ n : Nat, (runde n).b = 0 ↔ n = 0 ∨ n = 1 ∨ n = 4 := by
  refine ⟨vier_Takte, fun n => ⟨fun h => ?_, ?_⟩⟩
  · by_cases hn : 2 ≤ n
    · exact Or.inr (Or.inr (nur_vier_Takte n hn h))
    · omega
  · rintro (h | h | h) <;> subst h <;> decide

/-! ## Warum gerade vier -/

/-- Für einen Takt mit λ² = tλ − p gilt 1 + λ + λ² + λ³ = (1 − p − tp) + (1 + t + t² − p)λ. Hier
    sind λ² = (−p, t) und λ³ = λ·λ² = (−pt, t² − p) schon eingesetzt. -/
theorem vier_Takte_allgemein (t p : Int) :
    let l2 : Z := ⟨-p, t⟩
    let l3 : Z := ⟨-(p * l2.b), l2.a + t * l2.b⟩
    add (add eins lam) (add l2 l3) = ⟨1 - p - t * p, 1 + t + t * t - p⟩ := by
  apply ext' <;> simp only [add, eins, lam] <;> ausrechnen

/-- Bei t = 1 verschwindet der λ-Anteil genau für p = 1 + 1 + 1. -/
theorem genau_bei_drei (p : Int) : (1 + 1 + 1 * 1 - p = 0) ↔ p = 3 := by omega

/-- Gegenprobe: Mit T − m statt T + m ist t = −2; die Rundensumme ist dann 4 statt −5, und statt
    5⁴ hätten 4⁴ Punkte dieselbe. -/
theorem Differenz_statt_Summe :
    1 - 3 - (-2) * 3 = (4 : Int) ∧ 1 + (-2) + (-2) * (-2) - 3 = (0 : Int) := by decide

/-- Gilt für p Ziffern die Formel 2g − 2 = p·(−2) + 2·2(p − 1) für die Zahl g der Löcher (sie ist
    hier vorausgesetzt), so hat der Torus 2g = 2(p − 1) Richtungen: 2, 4, 8 für p = 2, 3, 5. -/
theorem Richtungen (p g : Int) (h : 2 * g - 2 = p * (-2) + 2 * (2 * (p - 1))) :
    2 * g = 2 * (p - 1) := by omega

/-! ## Satz 3, rechte Seite: die Lücke zum Quadrat -/

/-- Quadrat der Länge: |a + bλ|² = a² + ab + 3b². -/
def betrag2 (u : Z) : Int := u.a * u.a + u.a * u.b + 3 * (u.b * u.b)

/-- Der Takt streckt um √3. -/
theorem lam_betrag : betrag2 lam = 3 := by decide

/-- Längen multiplizieren sich. -/
theorem betrag2_mul (u v : Z) : betrag2 (mul u v) = betrag2 u * betrag2 v := by
  simp only [betrag2, mul]
  ausrechnen

/-- |λⁿ|² = 3ⁿ. -/
theorem betrag2_pot (n : Nat) : betrag2 (pot lam n) = 3 ^ n := by
  induction n with
  | zero => decide
  | succ n ih => rw [pot, betrag2_mul, ih, lam_betrag, Int.pow_succ]

/-- Zahl der Plätze, außen gemessen: Nₙ = |λⁿ − 1|². -/
def N (n : Nat) : Int := betrag2 (add (pot lam n) ⟨-1, 0⟩)

/-- Spur Sₙ = λⁿ + λ̄ⁿ = 2a + b. -/
def S (n : Nat) : Int := 2 * (pot lam n).a + (pot lam n).b

/-- Nₙ = 3ⁿ + 1 − Sₙ, für jedes n. -/
theorem N_allgemein (n : Nat) : N n = 3 ^ n + 1 - S n := by
  have h := betrag2_pot n
  simp only [N, S, betrag2, add] at h ⊢
  generalize (pot lam n).a = a at h ⊢
  generalize (pot lam n).b = b at h ⊢
  rw [← h]
  ausrechnen

/-- Sₙ₊₂ = Sₙ₊₁ − 3Sₙ mit S₀ = 2 und S₁ = 1. -/
theorem S_Rekursion (n : Nat) : S (n + 2) = S (n + 1) - 3 * S n ∧ S 0 = 2 ∧ S 1 = 1 := by
  refine ⟨?_, by decide, by decide⟩
  simp only [S, pot, mul, lam]
  omega

/-- Die Phasensummen Pₙ = −Sₙ und die Platzzahlen für n = 1 bis 6. -/
theorem Werte :
    [1, 2, 3, 4, 5, 6].map (fun n => -S n) = [-1, 5, 8, -7, -31, -10] ∧
    [1, 2, 3, 4, 5, 6].map N = [3, 15, 36, 75, 213, 720] := by decide +kernel

/-- 75 = 25·3. Dass es auf dem Torus 75² = 5625 Plätze sind, steht in `Dok431Torus.lean`. -/
theorem fuenfundsiebzig : N 4 = 5 ^ 2 * N 1 ∧ N 4 = 75 := by decide +kernel

/-! ## Außen schließt keine Runde -/

/-- Der λ-Anteil von λⁿ lässt für n ≥ 1 beim Teilen durch 3 immer den Rest 1. -/
theorem lam_Anteil_mod_3 (n : Nat) : (pot lam (n + 1)).b % 3 = 1 := by
  induction n with
  | zero => decide
  | succ n ih =>
    have : (pot lam (n + 1 + 1)).b = (pot lam (n + 1)).a + (pot lam (n + 1)).b := by
      rw [pot]; simp only [mul, lam]; omega
    have h2 : (pot lam (n + 1)).a = -(3 * (pot lam n).b) := by
      rw [pot]; simp only [mul, lam]; omega
    omega

/-- Spiegelung λ ↦ λ̄ = 1 − λ. -/
def quer (u : Z) : Z := ⟨u.a + u.b, -u.b⟩

/-- Der Drehwinkel des Takts: x = λ/λ̄ löst 3x² + 5x + 3 = 0, mit λ̄² malgenommen
    3λ² + 5λλ̄ + 3λ̄² = 0. -/
theorem Drehwinkel : add (add (mal 3 (mul lam lam)) (mal 5 (mul lam (quer lam))))
    (mal 3 (mul (quer lam) (quer lam))) = ⟨0, 0⟩ := by decide

/-- λⁿ ist für n ≥ 1 von seinem Spiegelbild verschieden, also nie reell. Damit ist λ/λ̄ keine
    Einheitswurzel, und der Drehwinkel ist kein Bruchteil des Vollkreises. -/
theorem nie_geschlossen (n : Nat) (hn : 1 ≤ n) : pot lam n ≠ quer (pot lam n) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  intro h
  have h3 := lam_Anteil_mod_3 m
  have hb : (pot lam (m + 1)).b = -(pot lam (m + 1)).b := by
    have := congrArg Z.b h
    simpa [quer] using this
  omega

end FfgftPilot.Dok431Takt
