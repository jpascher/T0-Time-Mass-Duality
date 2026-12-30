/-
  Dok. 432 (Der Teilchenzoo) — Die Runden: Vorzeichen und Drittel, acht Sorten, drei Kopien

  Bewiesen (im Lean-Prüfkern, ohne Mathlib), für jede Zahl n von Ziffern:
  * Satz 1 (a): Von den Phasen, bei denen zum Malnehmen das Malnehmen gehört, lässt der Takt genau
    zwei stehen, überall 1 und das Vorzeichen (−1)ᵏ von gᵏ. Das Produkt aller Massen einer Runde ist
    dieses Vorzeichen. (b): Die Phase ω^Spur(cx) lässt der Takt genau für c = 0, +1, −1 stehen.
  * Nach einer Runde ist die Wurzel w das w-Fache des Produkts der Runde, und der Zähler z ist um die
    Summe über die Runde weitergerückt; nach drei Runden ist er zurück.
  * Satz 3 (a) für jede Sammlung, (b) für die Zähler von u·T + v·m, (c) die drei Anfänge z, z + 1 und
    z + 2.
  * Satz 4, soweit er Rechnung ist: Aus z → z + 1 folgt k → k + q, beim Tausch von T und m wechseln q
    und k das Vorzeichen. Auf der T-Geraden geben die ersten zwei und die letzten zwei Vorzahlen des
    Produkts aller (x − T) genau das Produkt, ΣT und Σm.
  * Satz 8 (a): Die Wurzel eines Dings mit Produkt − hat ΣT = Σm = 0.
  Mit vier Ziffern abgezählt:
  * Satz 2 mit der ganzen Tabelle: 23 Runden, acht Sorten, 21 Gleichungen; die drei Fächer zu je
    sieben Runden; 80 = 16·5.
  * Satz 3 (b) und (c) für jede der 21 Runden; Satz 4: die Werte (q, k) aller 21 Runden auf der Fläche
    z³ − z = T + m; Satz 8 (b): Die Wurzel eines E ist immer ein N, und k_N = q_E.

  Nicht Gegenstand des Beweises: dass jede Phase, bei der zum Zusammenzählen das Malnehmen gehört, die
  Form ω^Spur(cx) hat (für 2 bis 4 Ziffern zählt das `Dok431Innen.Spur_einzig` nach). Von Satz 4 fehlt,
  dass genau n, das Produkt, q und k erhalten bleiben. Dafür müsste man die Umwandlungen als
  Funktionen auf der Fläche z³ − z = T + m einführen und zeigen, dass keine von ihnen diese Zahlen
  ändert und dass es neben ihnen keine weitere Ladung gibt (die Gruppe der Unterschiede hat neun
  Elemente). Ebenso fehlt bei der T-Geraden, dass eine Umwandlung an den Enden genau diese Vorzahlen
  stehen lässt. Offen bleibt auch jede Zuordnung zu Teilchen.
-/
import FfgftPilot.Dok431Innen

namespace FfgftPilot.Dok432Runden

/-! ## Rechnen in jeder Welt mit 1 + 1 + 1 = 0 -/

section
open Lean.Grind
set_option grind.warning false

variable {α : Type} [CommRing α]

/-- x nach n Takten. -/
def nach (x : α) : Nat → α
  | 0 => x
  | n + 1 => nach x n ^ 3

/-- Produkt über die ersten n Takte, x·x³·x⁹·…; bei einer Runde mit n Takten ist es ihr Produkt. -/
def rundenprodukt (x : α) : Nat → α
  | 0 => 1
  | n + 1 => rundenprodukt x n * nach x n

/-- Summe über die ersten n Takte, x + x³ + x⁹ + …; bei einer Runde mit n Takten ist es Σx. -/
def rundensumme (x : α) : Nat → α
  | 0 => 0
  | n + 1 => rundensumme x n + nach x n

/-! ### Hilfssätze -/

theorem pow_mul' (x : α) (a b : Nat) : x ^ (a * b) = (x ^ a) ^ b := by
  induction b with
  | zero => rw [Nat.mul_zero, CommRing.pow_zero, CommRing.pow_zero]
  | succ b ih => rw [Nat.mul_succ, CommRing.pow_add, ih, CommRing.pow_succ]

theorem eins_hoch (k : Nat) : (1 : α) ^ k = 1 := by
  induction k with
  | zero => exact CommRing.pow_zero _
  | succ k ih => rw [CommRing.pow_succ, ih, CommRing.mul_one]

theorem aus_minus_eins (x : α) (h : x - 1 = 0) : x = 1 := by grind +ring
theorem aus_plus_eins (x : α) (h : x + 1 = 0) : x = -1 := by grind +ring
theorem zerlegt_quadrat (x : α) (h : x = x * x) : x * (x - 1) = 0 := by grind +ring
theorem zerlegt_takt (x : α) (h : x ^ 3 = x) : x * ((x - 1) * (x + 1)) = 0 := by grind +ring

/-- Der Takt lässt das Vorzeichen stehen. -/
theorem vorzeichen_takt (k : Nat) : ((-1 : α) ^ k) ^ 3 = (-1) ^ k := by
  induction k with
  | zero => rw [CommRing.pow_zero, eins_hoch]
  | succ k ih =>
    have e : (-1 : α) ^ (k + 1) = (-1) ^ k * -1 := CommRing.pow_succ _ _
    rw [e]
    generalize (-1 : α) ^ k = y at ih ⊢
    grind +ring

/-- n Takte sind die Potenz mit 3ⁿ. -/
theorem nach_ist_Potenz (x : α) (n : Nat) : nach x n = x ^ (3 ^ n) := by
  induction n with
  | zero => simp only [nach, Nat.pow_zero]; grind +ring
  | succ n ih => rw [nach, ih, Nat.pow_succ, pow_mul']

theorem nach_mal (x y : α) (n : Nat) : nach (x * y) n = nach x n * nach y n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [nach, ih]; grind +ring

theorem nach_neg (x : α) (n : Nat) : nach (-x) n = -nach x n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [nach, ih]; grind +ring

theorem nach_eins (n : Nat) : nach (1 : α) n = 1 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [nach, ih, eins_hoch]

theorem nach_nach (x : α) (m n : Nat) : nach x (m + n) = nach (nach x m) n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [← Nat.add_assoc, nach, ih, nach]

theorem nach_takt (x : α) (n : Nat) : nach (x ^ 3) n = nach x n ^ 3 := by
  have h : x ^ 3 = nach x 1 := rfl
  rw [h, ← nach_nach, Nat.add_comm, nach_nach]
  rfl

theorem nach_fest (x : α) (h : x ^ 3 = x) (n : Nat) : nach x n = x := by
  induction n with
  | zero => rfl
  | succ n ih => rw [nach, ih, h]

theorem rundensumme_add (x : α) (m n : Nat) :
    rundensumme x (m + n) = rundensumme x m + rundensumme (nach x m) n := by
  induction n with
  | zero => simp only [Nat.add_zero, rundensumme]; grind +ring
  | succ n ih => rw [← Nat.add_assoc, rundensumme, ih, rundensumme, nach_nach]; grind +ring

theorem rundensumme_neg (x : α) (n : Nat) : rundensumme (-x) n = -rundensumme x n := by
  induction n with
  | zero => simp only [rundensumme]; grind +ring
  | succ n ih => simp only [rundensumme, ih, nach_neg]; grind +ring

/-- Eine Ziffer u (u³ = u) lässt sich aus der Summe herausziehen. -/
theorem rundensumme_ziffer (u x : α) (h : u ^ 3 = u) (n : Nat) :
    rundensumme (u * x) n = u * rundensumme x n := by
  induction n with
  | zero => simp only [rundensumme]; clear h; grind +ring
  | succ n ih =>
    simp only [rundensumme, ih, nach_mal, nach_fest u h]
    clear h ih; grind +ring

/-- Ist nach n Takten alles zurück, so ändert ein Takt die Summe über die Runde nicht. -/
theorem rundensumme_takt (x : α) (n : Nat) (h : nach x n = x) :
    rundensumme (x ^ 3) n = rundensumme x n := by
  have h1 := rundensumme_add x 1 n
  have h2 := rundensumme_add x n 1
  rw [Nat.add_comm] at h1
  rw [h1, h] at h2
  have h3 : rundensumme x 1 = x := by simp only [rundensumme, nach]; grind +ring
  have h4 : nach x 1 = x ^ 3 := rfl
  rw [h3, h4] at h2
  generalize rundensumme x n = a at *
  generalize rundensumme (x ^ 3) n = b at *
  clear h1 h3 h4 h
  grind +ring

/-! ## Satz 1 (a): Phasen, bei denen zum Malnehmen das Malnehmen gehört -/

/-- Die Exponentenrechnung im Beweis von Satz 1 (a), für jede Zahl n von Ziffern. Die Phase
    e^{2πijk/(3ⁿ−1)} hängt nur vom Rest von j·k beim Teilen durch 3ⁿ − 1 ab. Beim Schritt k → 3k
    bleibt sie genau dann für jedes k stehen, wenn 3ⁿ − 1 die Zahl 2j teilt. Unter den j von 0 bis
    3ⁿ − 2 sind das nur j = 0 und die Hälfte von 3ⁿ − 1. -/
theorem Satz1_a_Phasen (n j : Nat) :
    ((∀ k, j * (3 * k) % (3 ^ n - 1) = j * k % (3 ^ n - 1)) ↔ (3 ^ n - 1) ∣ 2 * j) ∧
    (j < 3 ^ n - 1 → ((3 ^ n - 1) ∣ 2 * j ↔ j = 0 ∨ 2 * j = 3 ^ n - 1)) := by
  generalize 3 ^ n - 1 = q
  have e : ∀ k, j * (3 * k) = j * k + k * (2 * j) := by
    intro k
    rw [Nat.mul_left_comm k 2 j, Nat.mul_comm k j, Nat.mul_left_comm j 3 k]
    omega
  refine ⟨⟨fun h => ?_, fun h k => ?_⟩, fun hj => ⟨fun h => ?_, fun h => ?_⟩⟩
  · have h1 := h 1
    have h2 : (j * 1 + 2 * j) % q = (j * 1) % q := by rw [← h1]; congr 1; omega
    have h3 := Nat.sub_mod_eq_zero_of_mod_eq h2
    have h4 : j * 1 + 2 * j - j * 1 = 2 * j := by omega
    rw [h4] at h3
    exact Nat.dvd_of_mod_eq_zero h3
  · rw [e]
    obtain ⟨t, ht⟩ := h
    rw [ht, Nat.mul_left_comm, Nat.add_mul_mod_self_left]
  · obtain ⟨t, ht⟩ := h
    have : t = 0 ∨ t = 1 := by
      rcases t with _ | _ | t
      · exact Or.inl rfl
      · exact Or.inr rfl
      · exfalso
        have h1 : q * (t + 1 + 1) = q * t + q + q := by simp only [Nat.mul_add, Nat.mul_one]
        have h2 : 0 ≤ q * t := Nat.zero_le _
        omega
    rcases this with rfl | rfl <;> omega
  · rcases h with rfl | h
    · simp
    · rw [h]; exact Nat.dvd_refl _

/-- Satz 1 (a), ohne die Phasen hinzuschreiben. Innen seien die von null verschiedenen Zahlen die
    Potenzen einer Zahl g. Außen (etwa in den komplexen Zahlen) sei ein Produkt nur null, wenn ein
    Faktor null ist. f gebe jeder Zahl außer der Null eine von null verschiedene Zahl außen, und zum
    Malnehmen gehöre das Malnehmen. Dann lässt der Takt f genau dann stehen, wenn f überall 1 ist oder
    das Vorzeichen, (−1)ᵏ bei gᵏ. -/
theorem Satz1_a {K A : Type} [CommRing K] [CommRing A]
    (nullteiler : ∀ a b : A, a * b = 0 → a = 0 ∨ b = 0)
    (g : K) (potenz : ∀ x : K, x ≠ 0 ↔ ∃ k : Nat, x = g ^ k)
    (f : K → A) (phase : ∀ x, x ≠ 0 → f x ≠ 0)
    (malnehmen : ∀ x y, x ≠ 0 → y ≠ 0 → f (x * y) = f x * f y) :
    (∀ x, x ≠ 0 → f (x ^ 3) = f x) ↔
      (∀ x, x ≠ 0 → f x = 1) ∨ ∀ k : Nat, f (g ^ k) = (-1) ^ k := by
  have hg : ∀ k : Nat, g ^ k ≠ 0 := fun k => (potenz _).2 ⟨k, rfl⟩
  have hg1 : g ≠ 0 :=
    (potenz _).2 ⟨1, by rw [CommRing.pow_succ, CommRing.pow_zero, CommRing.one_mul]⟩
  have h1 : f 1 = 1 := by
    have e : (1 : K) = g ^ 0 := by rw [CommRing.pow_zero]
    have n1 : (1 : K) ≠ 0 := e ▸ hg 0
    have h := malnehmen 1 1 n1 n1
    rw [CommRing.mul_one] at h
    exact aus_minus_eins _ ((nullteiler _ _ (zerlegt_quadrat _ h)).resolve_left (phase 1 n1))
  have hp : ∀ k : Nat, f (g ^ k) = f g ^ k := by
    intro k
    induction k with
    | zero => rw [CommRing.pow_zero, CommRing.pow_zero, h1]
    | succ k ih => rw [CommRing.pow_succ, malnehmen _ _ (hg k) hg1, ih, CommRing.pow_succ]
  constructor
  · intro h
    have h3 := h g hg1
    rw [hp 3] at h3
    rcases nullteiler _ _ ((nullteiler _ _ (zerlegt_takt _ h3)).resolve_left (phase g hg1)) with
      h6 | h6
    · left
      intro x hx
      obtain ⟨k, rfl⟩ := (potenz x).1 hx
      rw [hp, aus_minus_eins _ h6, eins_hoch]
    · right
      intro k
      rw [hp, aus_plus_eins _ h6]
  · intro h x hx
    obtain ⟨k, rfl⟩ := (potenz x).1 hx
    rw [← pow_mul', hp, hp, pow_mul']
    rcases h with h | h
    · rw [h g hg1, eins_hoch, eins_hoch]
    · rw [← hp, h, vorzeichen_takt]

/-- 1 + 3 + 9 + … + 3ⁿ⁻¹, die Hälfte von 3ⁿ − 1. -/
def haelfte : Nat → Nat
  | 0 => 0
  | n + 1 => haelfte n + 3 ^ n

theorem haelfte_doppelt (n : Nat) : 2 * haelfte n + 1 = 3 ^ n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [haelfte, Nat.pow_succ]; omega

theorem rundenprodukt_Potenz (x : α) (n : Nat) : rundenprodukt x n = x ^ haelfte n := by
  induction n with
  | zero => simp only [rundenprodukt, haelfte, CommRing.pow_zero]
  | succ n ih => rw [rundenprodukt, ih, nach_ist_Potenz, haelfte, CommRing.pow_add]

theorem quadrat_eins (x : α) (h : x * x = 1) : (x - 1) * (x + 1) = 0 := by grind +ring

/-- Satz 1 (a), letzter Teil, für jede Zahl n von Ziffern: Für eine Runde ist das Vorzeichen das
    Produkt aller ihrer Massen. Ist g eine Zahl, von der die Potenz 3ⁿ − 1 gleich 1 ist, die halbe aber
    nicht, so ist das Produkt der Runde von gᵏ gleich (−1)ᵏ. -/
theorem Satz1_a_Produkt (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (g : α) (n : Nat)
    (h1 : g ^ (3 ^ n - 1) = 1) (h2 : g ^ haelfte n ≠ 1) (k : Nat) :
    rundenprodukt (g ^ k) n = (-1) ^ k := by
  have h3 : g ^ haelfte n = -1 := by
    have h5 : g ^ haelfte n * g ^ haelfte n = 1 := by
      rw [← CommRing.pow_add, ← h1]
      congr 1
      have := haelfte_doppelt n
      omega
    rcases nullteiler _ _ (quadrat_eins _ h5) with h6 | h6
    · exact absurd (aus_minus_eins _ h6) h2
    · exact aus_plus_eins _ h6
  rw [rundenprodukt_Potenz, ← pow_mul', Nat.mul_comm, pow_mul', h3]

/-- „Das Vorzeichen“, für jeden kommutativen Ring und jede Zahl n von Takten: Zu m gehöre die Wurzel w,
    w² = m. Nach n Takten ist aus ihr w mal dem Produkt m·m³·…·m^(3ⁿ⁻¹) geworden, also w bei Produkt +1
    und −w bei Produkt −1. -/
theorem Wurzel_nach_einer_Runde (w m : α) (h : w * w = m) (n : Nat) :
    nach w n = w * rundenprodukt m n := by
  subst h
  induction n with
  | zero => simp only [nach, rundenprodukt]; grind +ring
  | succ n ih =>
    simp only [nach, rundenprodukt, nach_mal, ih]
    grind +ring

/-! ## Satz 1 (b): Phasen, bei denen zum Zusammenzählen das Malnehmen gehört -/

variable [IsCharP α 3]

theorem nach_plus (x y : α) (n : Nat) : nach (x + y) n = nach x n + nach y n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [nach, ih]; grind +ring

theorem rundensumme_plus (x y : α) (n : Nat) :
    rundensumme (x + y) n = rundensumme x n + rundensumme y n := by
  induction n with
  | zero => simp only [rundensumme]; grind +ring
  | succ n ih => simp only [rundensumme, ih, nach_plus]; grind +ring

theorem rundensumme_schieben (x : α) (n : Nat) :
    rundensumme x (n + 1) = x + rundensumme x n ^ 3 := by
  induction n with
  | zero => simp only [rundensumme, nach]; grind +ring
  | succ n ih =>
    have e1 : rundensumme x (n + 1 + 1) = rundensumme x (n + 1) + nach x n ^ 3 := rfl
    have e2 : rundensumme x (n + 1) = rundensumme x n + nach x n := rfl
    rw [e1]
    generalize nach x n = b at *
    generalize rundensumme x n = a at *
    generalize rundensumme x (n + 1) = d at *
    subst e2
    grind +ring

theorem zerlegt_ziffer (c : α) (h : c ^ 3 - c = 0) : c * ((c - 1) * (c + 1)) = 0 := by grind +ring
theorem wuerfel_teilen (c x : α) : (c * x) ^ 3 = (c ^ 3 - c) * x ^ 3 + c * x ^ 3 := by grind +ring
theorem weg_damit (a b : α) (h : a + b = b) : a = 0 := by grind +ring
theorem minus_eins_mal (y : α) : -1 * y = -y := by grind +ring

/-- Satz 1 (b), für jede Zahl n + 1 von Ziffern. Die Spur ist die Summe über alle n + 1 Takte, und die
    Phase ω^Spur(cx) hängt nur von Spur(cx) ab. Der Takt lässt sie genau dann für jedes x stehen, wenn
    c eine der drei Ziffern 0, +1, −1 ist. Gebraucht wird von der Welt: Jede Zahl außer 0 hat einen
    Kehrwert, nach n + 1 Takten ist jede zurück, und es gibt eine Zahl x₀ mit einer Spur ungleich null
    (bei vier Ziffern sind es 54, siehe `Dok431Innen.vierundfuenfzig`). -/
theorem Satz1_b (n : Nat) (kehrwert : ∀ a : α, a ≠ 0 → ∃ b, a * b = 1)
    (runde : ∀ x : α, nach x (n + 1) = x) (x₀ : α) (h₀ : rundensumme x₀ (n + 1) ≠ 0) (c : α) :
    (∀ x, rundensumme (c * x ^ 3) (n + 1) = rundensumme (c * x) (n + 1)) ↔
      c = 0 ∨ c = 1 ∨ c = -1 := by
  constructor
  · intro h
    have h1 : c ^ 3 - c = 0 := by
      apply Classical.byContradiction
      intro hd
      obtain ⟨b, hb⟩ := kehrwert _ hd
      have hy : nach (b * x₀) n ^ 3 = b * x₀ := runde _
      have h2 := h (nach (b * x₀) n)
      rw [← rundensumme_takt _ _ (runde (c * nach (b * x₀) n)), wuerfel_teilen, rundensumme_plus,
        hy] at h2
      have h3 := weg_damit _ _ h2.symm
      rw [← CommRing.mul_assoc, hb, CommRing.one_mul] at h3
      exact h₀ h3
    have nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0 := by
      intro a b hab
      by_cases ha : a = 0
      · exact Or.inl ha
      · obtain ⟨a', ha'⟩ := kehrwert a ha
        right
        have e : b = (a * a') * b := by rw [ha', CommRing.one_mul]
        rw [e, CommRing.mul_comm a a', CommRing.mul_assoc, hab, CommRing.mul_zero]
    rcases nullteiler _ _ (zerlegt_ziffer c h1) with h2 | h2
    · exact Or.inl h2
    · rcases nullteiler _ _ h2 with h3 | h3
      · exact Or.inr (Or.inl (aus_minus_eins _ h3))
      · exact Or.inr (Or.inr (aus_plus_eins _ h3))
  · rintro (rfl | rfl | rfl) x
    · rw [CommRing.zero_mul, CommRing.zero_mul]
    · rw [CommRing.one_mul, CommRing.one_mul, rundensumme_takt _ _ (runde x)]
    · rw [minus_eins_mal, minus_eins_mal, rundensumme_neg, rundensumme_neg,
        rundensumme_takt _ _ (runde x)]

/-- „Das Drittel“, für jede Zahl n von Takten: Der Zähler z mit z³ − z = s ist nach n Takten um die
    Summe s + s³ + … über diese Takte weitergerückt. Für s = T + m ist das Σ(T + m). -/
theorem Zaehler_nach_einer_Runde (z s : α) (h : z ^ 3 - z = s) (n : Nat) :
    nach z n = z + rundensumme s n := by
  induction n with
  | zero => simp only [nach, rundensumme]; clear h; grind +ring
  | succ n ih =>
    rw [nach, ih, rundensumme_schieben]
    generalize rundensumme s n = a
    clear ih
    grind +ring

/-- Ist s nach n Takten zurück, so steht der Zähler nach einer, zwei und drei Runden bei z + d,
    z + 2d und wieder bei z, mit d = Σs. Für d = 0 ist er schon nach einer Runde zurück, für d = ±1
    sind die drei Stellen verschieden. -/
theorem Zaehler_drei_Runden (z s : α) (h : z ^ 3 - z = s) (n : Nat) (hs : nach s n = s) :
    nach z n = z + rundensumme s n ∧
    nach z (n + n) = z + rundensumme s n + rundensumme s n ∧ nach z (n + n + n) = z := by
  have h2 : nach s (n + n) = s := by rw [nach_nach, hs, hs]
  refine ⟨Zaehler_nach_einer_Runde z s h n, ?_, ?_⟩
  · rw [Zaehler_nach_einer_Runde z s h, rundensumme_add, hs, CommRing.add_assoc]
  · rw [Zaehler_nach_einer_Runde z s h, rundensumme_add, h2, rundensumme_add, hs]
    generalize rundensumme s n = a
    clear h hs h2
    grind +ring

end

/-! ## Satz 2: Die 23 Runden mit vier Ziffern

  Gerechnet wird mit den Zahlen aus `Dok431Innen`. Die Ziffer −1 ist dort als 2 gespeichert, und
  `kehr m` ist die Zahl T mit T·m = 1. -/

open FfgftPilot.Dok431Innen (plus neg mal takt minus kehr quad einheiten welt paare loesungen zuwachs
  gleich)

/-- Die Runde einer Zahl: alle Zahlen, in die der Takt sie reihum überführt. -/
def rundeVon (m : Nat) : List Nat :=
  let a := takt 4 m
  let b := takt 4 a
  if Nat.beq a m then [m] else if Nat.beq b m then [m, a] else [m, a, b, takt 4 b]

def hat (o : List Nat) (m : Nat) : Bool := o.any (Nat.beq m)

def sammeln : List Nat → List (List Nat) → List (List Nat)
  | [], r => r.reverse
  | m :: l, r => if r.any (hat · m) then sammeln l r else sammeln l (rundeVon m :: r)

/-- Alle Runden, als Listen ihrer Massen. -/
def runden : List (List Nat) := sammeln (einheiten 4) []

/-- Führt der Takt jede Zahl der Liste in die nächste über und die letzte in die erste? -/
def reihum : List Nat → Bool
  | [] => false
  | m :: l => (List.zipWith (fun a b => Nat.beq (takt 4 a) b) (m :: l) (l ++ [m])).all id

/-- Satz 2, Anfang: Mit vier Ziffern gibt es 23 Runden, zwei mit einem Paar, drei mit zwei und achtzehn
    mit vier Paaren. Der Takt führt jede reihum in sich über, jede der 80 Zahlen liegt in genau einer,
    und die beiden Runden mit einem Paar sind die Ziffern T = m = ±1. -/
theorem Satz2_Runden :
    runden.length = 23 ∧ [1, 2, 4].map (fun k => runden.countP fun o => o.length == k) = [2, 3, 18] ∧
    runden.all reihum = true ∧
    ((einheiten 4).all fun m => runden.countP (hat · m) == 1 && mal 4 (kehr m) m == 1) = true ∧
    (runden.filter fun o => o.length == 1) = [[1], [2]] ∧ kehr 1 = 1 ∧ kehr 2 = 2 := by
  decide +kernel

/-- Produkt aller m, Σ T und Σ m einer Runde. -/
def produkt (o : List Nat) : Nat := o.foldl (mal 4) 1
def summeZeit (o : List Nat) : Nat := (o.map kehr).foldl (plus 4) 0
def summeMasse (o : List Nat) : Nat := o.foldl (plus 4) 0

inductive Sorte | N | E | D | X | L | K | S | P
deriving DecidableEq, Repr

/-- Die drei Fragen aus Satz 2: Ist das Produkt +1? Ist Σ(T + m) null? Ist Σ(T − m) null? -/
def sorte (o : List Nat) : Sorte :=
  match Nat.beq (produkt o) 1, Nat.beq (plus 4 (summeZeit o) (summeMasse o)) 0,
    Nat.beq (minus 4 (summeZeit o) (summeMasse o)) 0 with
  | false, true, true => .N
  | false, true, false => .E
  | false, false, false => .D
  | false, false, true => .X
  | true, true, true => .L
  | true, true, false => .K
  | true, false, false => .S
  | true, false, true => .P

/-- Die Runden mit mehr als einem Paar, im Dokument die Dinge. -/
def dinge : List (List Nat) := runden.filter fun o => Nat.blt 1 o.length

/-- Eine gespeicherte Ziffer als ganze Zahl 0, +1 oder −1. -/
def ziffer : Nat → Int
  | 0 => 0
  | 1 => 1
  | _ => -1

def sorten : List Sorte := [.N, .E, .D, .X, .L, .K, .S, .P]

/-- Die Tabelle nach Satz 2: Zahl der Runden zu jeder Sorte und jedem Wert von (ΣT, Σm). -/
def tabelle : Sorte → Int → Int → Nat
  | .N, 0, 0 => 2
  | .E, 1, -1 => 1 | .E, -1, 1 => 1
  | .D, 1, 0 => 1 | .D, -1, 0 => 1 | .D, 0, 1 => 1 | .D, 0, -1 => 1
  | .X, 1, 1 => 2 | .X, -1, -1 => 2
  | .L, 0, 0 => 1
  | .K, 1, -1 => 1 | .K, -1, 1 => 1
  | .S, 1, 0 => 1 | .S, -1, 0 => 1 | .S, 0, 1 => 1 | .S, 0, -1 => 1
  | .P, 1, 1 => 1 | .P, -1, -1 => 1
  | _, _, _ => 0

/-- Satz 2, Tabelle: Jeder der acht Fälle kommt vor, mit 2, 2, 4, 4, 1, 2, 4 und 2 Runden. Produkt,
    ΣT und Σm sind immer Ziffern, und die Werte (ΣT, Σm) sind die der Tabelle. L und E haben zwei
    Paare, alle anderen vier. -/
theorem Satz2_Tabelle :
    sorten.map (fun s => dinge.countP fun o => sorte o = s) = [2, 2, 4, 4, 1, 2, 4, 2] ∧
    (dinge.all fun o => [1, 2].contains (produkt o) && summeZeit o < 3 && summeMasse o < 3) = true ∧
    (∀ s ∈ sorten, ∀ t ∈ [0, 1, -1], ∀ m ∈ [0, 1, -1], (dinge.countP fun o =>
      sorte o = s ∧ ziffer (summeZeit o) = t ∧ ziffer (summeMasse o) = m) = tabelle s t m) ∧
    ∀ o ∈ dinge, o.length = if sorte o = .L ∨ sorte o = .E then 2 else 4 := by
  decide +kernel

/-- Die 21 Gleichungen der Tabelle als Bedingungen an T und m, jede mit ihrer Sorte. In `pm` stehen
    die beiden Vorzeichen +1 und −1. -/
def gleichungen : List (Sorte × (Nat → Nat → Bool)) :=
  let pm := [1, 2]
  let mi := minus 4
  let pl := plus 4
  pm.map (fun c => (.N, fun T m => Nat.beq (mi (quad T) (quad m)) c)) ++
  pm.map (fun c => (.E, fun T m => Nat.beq (mi T m) c)) ++
  pm.map (fun c => (.D, fun T m => Nat.beq (mi T (takt 4 m)) c)) ++
  pm.map (fun c => (.D, fun T m => Nat.beq (mi m (takt 4 T)) c)) ++
  pm.flatMap (fun e => pm.map fun c =>
    (.X, fun T m => Nat.beq (mal 4 (mi T m) (pl (pl T m) e)) c)) ++
  [(.L, fun T m => Nat.beq (pl T m) 0)] ++
  pm.map (fun c => (.K, fun T m => let y := mi T m; !Nat.beq y 0 && Nat.beq (mi y (kehr y)) c)) ++
  pm.map (fun c => (.S, fun T m => Nat.beq (pl (pl T m) (takt 4 m)) c)) ++
  pm.map (fun c => (.S, fun T m => Nat.beq (pl (pl T m) (takt 4 T)) c)) ++
  pm.map (fun c => (.P, fun T m => let u := pl T m; !Nat.beq u 0 && Nat.beq (mi u (kehr u)) c))

/-- Hat die Gleichung unter allen 80 Paaren (T, m) genau die Paare der Runde o als Lösungen? -/
def genau (e : Sorte × (Nat → Nat → Bool)) (o : List Nat) : Bool :=
  (paare 4).all fun p => e.2 p.1 p.2 == hat o p.2

/-- Satz 2, letzter Teil: Zu jeder der 21 Runden gehört genau eine der 21 Gleichungen, deren Lösungen
    genau ihre Paare sind, und sie steht in der Zeile ihrer Sorte. Umgekehrt gehört zu jeder Gleichung
    genau eine Runde. Stehen in der Tabelle zwei Gleichungen, so gehört eine Runde also zu einer von
    ihnen und nicht zu beiden. -/
theorem Satz2_Gleichungen : gleichungen.length = 21 ∧ dinge.length = 21 ∧
    (dinge.all fun o => (gleichungen.filter fun e => genau e o).map (·.1) == [sorte o]) = true ∧
    (gleichungen.all fun e => dinge.countP (genau e) == 1) = true := by
  decide +kernel

/-- „Drei Fächer“: Ordnet man die 21 Runden nach Σ(T + m) = 0, +1, −1, so liegen in jedem Fach sieben,
    und zwar jedes Mal mit Produkt − vier, bei denen Σ(T − m) gleich −1, 0, 0 und +1 ist, und mit
    Produkt + drei mit −1, 0 und +1. -/
theorem Drei_Faecher : ∀ s ∈ [0, 1, 2],
    let fach := dinge.filter fun o => plus 4 (summeZeit o) (summeMasse o) == s
    fach.length = 7 ∧
    [(2, 2), (2, 0), (2, 1), (1, 2), (1, 0), (1, 1)].map (fun q => fach.countP fun o =>
      (produkt o, minus 4 (summeZeit o) (summeMasse o)) == q) = [1, 2, 1, 1, 1, 1] := by
  decide +kernel

/-- m¹⁶ und m⁵. -/
def hoch16 (m : Nat) : Nat := quad (quad (quad (quad m)))
def hoch5 (m : Nat) : Nat := mal 4 (quad (quad m)) m
def istZiffer (m : Nat) : Bool := Nat.beq m 1 || Nat.beq m 2

/-- „Vier Grundstücke und eine Fünferrunde“, 80 = 16·5: Genau 16 Zahlen haben m¹⁶ = 1, die beiden
    Ziffern und die Zahlen aus L, E und N. Außer der 1 haben vier Zahlen m⁵ = 1, und sie bilden eine
    Runde der Sorte P. Jede der übrigen 64 Zahlen ist auf genau eine Weise das Produkt einer der 16 mit
    einer dieser vier. Dabei wird aus den Ziffern P, aus L wird K, aus E wird S, und aus N werden D
    und X. -/
theorem Vier_Grundstuecke :
    let W := (einheiten 4).filter fun m => hoch16 m == 1
    let V := (einheiten 4).filter fun m => hoch5 m == 1 && m != 1
    W.length = 16 ∧ V.length = 4 ∧
    ((einheiten 4).all fun m => (hoch16 m == 1) ==
      (istZiffer m || [Sorte.L, .E, .N].contains (sorte (rundeVon m)))) = true ∧
    (V.all fun v => V.all (hat (rundeVon v)) && sorte (rundeVon v) == .P) = true ∧
    ((einheiten 4).all fun m => (hoch16 m == 1) ||
      (W.map fun w => V.countP fun v => mal 4 w v == m).sum == 1) = true ∧
    (W.all fun w => V.all fun v =>
      match istZiffer w, sorte (rundeVon w), sorte (rundeVon (mal 4 w v)) with
      | true, _, .P => true
      | false, .L, .K => true
      | false, .E, .S => true
      | false, .N, .D => true
      | false, .N, .X => true
      | _, _, _ => false) = true := by
  decide +kernel

/-! ## Satz 3 (a): Welche Sammlungen kein Drittel zeigen -/

/-- Zu jedem Ding a gehört sein Drittel d(a). Eine Sammlung ist zerlegbar, wenn sie bis auf die
    Reihenfolge aus Dingen F ohne Drittel, Paaren P mit entgegengesetztem und Dreiern D mit gleichem
    Drittel besteht. -/
def Zerlegbar {α : Type} (d : α → Int) (l : List α) : Prop :=
  ∃ (F : List α) (P : List (α × α)) (D : List (α × α × α)),
    l.Perm (F ++ P.flatMap (fun p => [p.1, p.2]) ++ D.flatMap fun t => [t.1, t.2.1, t.2.2]) ∧
    (∀ a ∈ F, d a = 0) ∧ (∀ p ∈ P, d p.1 ≠ 0 ∧ d p.2 = -d p.1) ∧
    ∀ t ∈ D, d t.1 ≠ 0 ∧ d t.2.1 = d t.1 ∧ d t.2.2 = d t.1

namespace Zerlegbar
variable {α : Type} {d : α → Int}

theorem um {l l' : List α} (h : l.Perm l') : Zerlegbar d l' → Zerlegbar d l := by
  rintro ⟨F, P, D, h1, h2⟩
  exact ⟨F, P, D, h.trans h1, h2⟩

theorem leer : Zerlegbar d [] := ⟨[], [], [], by simp, by simp, by simp, by simp⟩

theorem frei {a : α} {l : List α} (ha : d a = 0) : Zerlegbar d l → Zerlegbar d (a :: l) := by
  rintro ⟨F, P, D, h1, h2, h3⟩
  refine ⟨a :: F, P, D, ?_, ?_, h3⟩
  · simpa using h1.cons a
  · intro b hb
    rcases List.mem_cons.1 hb with rfl | hb
    · exact ha
    · exact h2 b hb

theorem paar {a b : α} {l : List α} (ha : d a ≠ 0) (hb : d b = -d a) :
    Zerlegbar d l → Zerlegbar d (a :: b :: l) := by
  rintro ⟨F, P, D, h1, h2, h3, h4⟩
  refine ⟨F, (a, b) :: P, D, ?_, h2, ?_, h4⟩
  · refine ((h1.cons b).cons a).trans ?_
    simp only [List.flatMap_cons, List.append_assoc, List.cons_append, List.nil_append]
    exact (List.perm_middle.trans (List.perm_middle.cons a)).symm
  · intro p hp
    rcases List.mem_cons.1 hp with rfl | hp
    · exact ⟨ha, hb⟩
    · exact h3 p hp

theorem dreier {a b c : α} {l : List α} (ha : d a ≠ 0) (hb : d b = d a) (hc : d c = d a) :
    Zerlegbar d l → Zerlegbar d (a :: b :: c :: l) := by
  rintro ⟨F, P, D, h1, h2, h3, h4⟩
  refine ⟨F, P, (a, b, c) :: D, ?_, h2, h3, ?_⟩
  · refine (((h1.cons c).cons b).cons a).trans ?_
    simp only [List.flatMap_cons, List.cons_append, List.nil_append]
    exact (List.perm_middle.trans
      ((List.perm_middle.trans (List.perm_middle.cons b)).cons a)).symm
  · intro t ht
    rcases List.mem_cons.1 ht with rfl | ht
    · exact ⟨ha, hb, hc⟩
    · exact h4 t ht

/-- Aus A mit lauter +1 und B mit lauter −1: Erst heben sich Paare auf, der Rest geht in Dreiern auf,
    wenn die Differenz der Anzahlen durch drei teilbar ist. -/
theorem plus_minus : ∀ (n : Nat) (A B : List α), A.length + B.length ≤ n → (∀ a ∈ A, d a = 1) →
    (∀ b ∈ B, d b = -1) → ((A.length : Int) - B.length) % 3 = 0 → Zerlegbar d (A ++ B) := by
  intro n
  induction n with
  | zero =>
    intro A B hn _ _ _
    have hA : A = [] := List.eq_nil_of_length_eq_zero (by omega)
    have hB : B = [] := List.eq_nil_of_length_eq_zero (by omega)
    subst hA hB
    exact leer
  | succ n ih =>
    intro A B hn hA hB h
    match A, B with
    | a :: A, b :: B =>
      have h1 := ih A B (by simp at hn; omega) (fun x hx => hA x (by simp [hx]))
        (fun x hx => hB x (by simp [hx])) (by simp at h; omega)
      have ha := hA a (by simp)
      have hb := hB b (by simp)
      refine um ?_ (paar (a := a) (b := b) (by omega) (by omega) h1)
      simp
    | [], [] => exact leer
    | [], [_] => simp at h
    | [], [_, _] => simp at h
    | [], a :: b :: c :: B =>
      have h1 := ih [] B (by simp at hn ⊢; omega) (by simp) (fun x hx => hB x (by simp [hx]))
        (by simp at h ⊢; omega)
      have ha := hB a (by simp)
      have hb := hB b (by simp)
      have hc := hB c (by simp)
      exact dreier (by omega) (by omega) (by omega) h1
    | [_], [] => simp at h
    | [_, _], [] => simp at h
    | a :: b :: c :: A, [] =>
      have h1 := ih A [] (by simp at hn ⊢; omega) (fun x hx => hA x (by simp [hx])) (by simp)
        (by simp at h ⊢; omega)
      have ha := hA a (by simp)
      have hb := hA b (by simp)
      have hc := hA c (by simp)
      exact dreier (by omega) (by omega) (by omega) h1

end Zerlegbar

theorem summe_append (A B : List Int) : (A ++ B).sum = A.sum + B.sum := by
  induction A with
  | nil => simp
  | cons a A ih => simp only [List.cons_append, List.sum_cons, ih]; omega

theorem summe_Perm {A B : List Int} (h : A.Perm B) : A.sum = B.sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp only [List.sum_cons, ih]
  | swap _ _ _ => simp only [List.sum_cons]; omega
  | trans _ _ h1 h2 => exact h1.trans h2

/-- Satz 3 (a), für jede Sammlung beliebig vieler Dinge: Die Drittel geben zusammen genau dann null
    (ihre Summe ist durch drei teilbar), wenn sich die Sammlung in Dinge ohne Drittel, Paare mit
    entgegengesetztem und Dreier mit gleichem Drittel zerlegen lässt. -/
theorem Satz3_a {α : Type} (d : α → Int) (hd : ∀ a, d a = 0 ∨ d a = 1 ∨ d a = -1) (l : List α) :
    (l.map d).sum % 3 = 0 ↔ Zerlegbar d l := by
  constructor
  · intro h
    -- nach dem Drittel sortieren: F ohne, A mit +1, B mit −1
    have sortiert : ∀ l : List α, ∃ F A B : List α, l.Perm (F ++ (A ++ B)) ∧ (∀ a ∈ F, d a = 0) ∧
        (∀ a ∈ A, d a = 1) ∧ (∀ a ∈ B, d a = -1) ∧
        (l.map d).sum = (A.length : Int) - B.length := by
      intro l
      induction l with
      | nil => exact ⟨[], [], [], by simp⟩
      | cons x l ih =>
        obtain ⟨F, A, B, h1, h2, h3, h4, h5⟩ := ih
        rcases hd x with hx | hx | hx
        · refine ⟨x :: F, A, B, by simpa using h1.cons x, ?_, h3, h4, by simp [h5, hx]⟩
          intro a ha
          rcases List.mem_cons.1 ha with rfl | ha
          · exact hx
          · exact h2 a ha
        · refine ⟨F, x :: A, B, ?_, h2, ?_, h4, by simp [h5, hx]; omega⟩
          · refine (h1.cons x).trans ?_
            simp only [List.cons_append]
            exact List.perm_middle.symm
          · intro a ha
            rcases List.mem_cons.1 ha with rfl | ha
            · exact hx
            · exact h3 a ha
        · refine ⟨F, A, x :: B, ?_, h2, h3, ?_, by simp [h5, hx]; omega⟩
          · refine (h1.cons x).trans ?_
            rw [← List.append_assoc, ← List.append_assoc]
            exact List.perm_middle.symm
          · intro a ha
            rcases List.mem_cons.1 ha with rfl | ha
            · exact hx
            · exact h4 a ha
    obtain ⟨F, A, B, h1, h2, h3, h4, h5⟩ := sortiert l
    rw [h5] at h
    have h6 := Zerlegbar.plus_minus (d := d) _ A B (Nat.le_refl _) h3 h4 h
    refine Zerlegbar.um h1 ?_
    clear h1 h5
    induction F with
    | nil => exact h6
    | cons a F ih => exact Zerlegbar.frei (h2 a (by simp)) (ih fun b hb => h2 b (by simp [hb]))
  · rintro ⟨F, P, D, h1, h2, h3, h4⟩
    rw [summe_Perm (h1.map d)]
    clear h1
    have eF : (F.map d).sum = 0 := by
      induction F with
      | nil => rfl
      | cons a F ih => simp [h2 a (by simp), ih fun b hb => h2 b (by simp [hb])]
    have eP : ((P.flatMap fun p => [p.1, p.2]).map d).sum = 0 := by
      induction P with
      | nil => rfl
      | cons p P ih =>
        have := h3 p (by simp)
        have := ih fun q hq => h3 q (by simp [hq])
        simp only [List.flatMap_cons, List.map_append, summe_append, List.map_cons, List.map_nil,
          List.sum_cons, List.sum_nil]
        omega
    have eD : ((D.flatMap fun t => [t.1, t.2.1, t.2.2]).map d).sum % 3 = 0 := by
      induction D with
      | nil => rfl
      | cons t D ih =>
        have := h4 t (by simp)
        have := ih fun q hq => h4 q (by simp [hq])
        simp only [List.flatMap_cons, List.map_append, summe_append, List.map_cons, List.map_nil,
          List.sum_cons, List.sum_nil]
        omega
    simp only [List.map_append, summe_append]
    omega

/-- Dasselbe für Sammlungen der 23 Runden: d ist die Ziffer Σ(T + m). -/
theorem Satz3_a_Runden (l : List (List Nat)) :
    (l.map fun o => ziffer (plus 4 (summeZeit o) (summeMasse o))).sum % 3 = 0 ↔
      Zerlegbar (fun o => ziffer (plus 4 (summeZeit o) (summeMasse o))) l := by
  refine Satz3_a _ (fun o => ?_) l
  generalize plus 4 (summeZeit o) (summeMasse o) = x
  match x with
  | 0 => simp [ziffer]
  | 1 => simp [ziffer]
  | _ + 2 => simp [ziffer]

/-! ## Satz 3 (b) und (c): Vier Zähler, drei Kopien -/

section
open Lean.Grind
set_option grind.warning false
variable {α : Type} [CommRing α] [IsCharP α 3]

/-- Zu Satz 3 (b), für jede Zahl n von Takten: Der Zähler zu u·T + v·m mit Ziffern u und v rückt in
    n Takten um u·ΣT + v·Σm weiter. -/
theorem Zaehler_zu_uT_vm (T m z u v : α) (hu : u ^ 3 = u) (hv : v ^ 3 = v)
    (h : z ^ 3 - z = u * T + v * m) (n : Nat) :
    nach z n = z + (u * rundensumme T n + v * rundensumme m n) := by
  rw [Zaehler_nach_einer_Runde z _ h, rundensumme_plus, rundensumme_ziffer u T hu,
    rundensumme_ziffer v m hv]

theorem unterschied (z y : α) (h : y ^ 3 - y = z ^ 3 - z) : (y - z) ^ 3 - (y - z) = 0 := by
  grind +ring
theorem aus_unterschied (z y c : α) (h : y - z = c) : y = z + c := by grind +ring

/-- Satz 3 (c), in jeder Welt, in der ein Produkt nur null ist, wenn ein Faktor null ist: Zu einem
    Zähler gibt es genau drei Anfänge mit demselben z³ − z, nämlich z, z + 1 und z + 2, und sie sind
    verschieden. Ruht der Zähler (kommt z nach n Takten zurück), so ruhen alle drei. -/
theorem Satz3_c_allgemein (nullteiler : ∀ a b : α, a * b = 0 → a = 0 ∨ b = 0) (z : α) :
    (∀ y, y ^ 3 - y = z ^ 3 - z ↔ y = z ∨ y = z + 1 ∨ y = z + 1 + 1) ∧
    (z + 1 ≠ z ∧ z + 1 + 1 ≠ z ∧ z + 1 + 1 ≠ z + 1) ∧
    ∀ n, nach z n = z → nach (z + 1) n = z + 1 ∧ nach (z + 1 + 1) n = z + 1 + 1 := by
  refine ⟨fun y => ⟨fun h => ?_, ?_⟩, ?_, fun n hn => ?_⟩
  · rcases nullteiler _ _ (zerlegt_ziffer _ (unterschied z y h)) with h2 | h2
    · left; rw [aus_unterschied z y 0 h2, CommRing.add_zero]
    · rcases nullteiler _ _ h2 with h3 | h3
      · right; left; exact aus_unterschied z y 1 (aus_minus_eins _ h3)
      · right; right
        rw [aus_unterschied z y (-1) (aus_plus_eins _ h3)]
        clear h h2 h3; grind +ring
  · rintro (rfl | rfl | rfl)
    · rfl
    · grind +ring
    · grind +ring
  · have e1 : (1 : α) ≠ 0 := fun h => by
      have := (IsCharP.ofNat_eq_zero_iff (α := α) 3 1).1 h
      omega
    refine ⟨fun h => e1 ?_, fun h => e1 ?_, fun h => e1 ?_⟩ <;> clear nullteiler e1 <;> grind +ring
  · constructor
    · rw [nach_plus, hn, nach_eins]
    · rw [nach_plus, nach_plus, hn, nach_eins]
end

/-- Die vier Verbindungen u·T + v·m aus Satz 3 (b) als (u, v): T + m, T − m, T und m. -/
def zaehler : List (Nat × Nat) := [(1, 1), (1, 2), (1, 0), (0, 1)]

/-- Weiterrücken u·ΣT + v·Σm in einer Runde, und die Zähler, die dabei ruhen. -/
def ruck (o : List Nat) (w : Nat × Nat) : Nat :=
  plus 4 (mal 4 w.1 (summeZeit o)) (mal 4 w.2 (summeMasse o))
def ruhend (o : List Nat) : List (Nat × Nat) := zaehler.filter fun w => ruck o w == 0

/-- Der Schritt im Beweis von Satz 3 (b): Sind die Ziffern s und t nicht beide null, so ist genau eine
    der vier Verbindungen s + t, s − t, s und t null; sind beide null, so sind es alle vier. -/
theorem genau_ein_Zaehler : ∀ s ∈ [0, 1, 2], ∀ t ∈ [0, 1, 2],
    (zaehler.countP fun w => plus 4 (mal 4 w.1 s) (mal 4 w.2 t) == 0) =
      if s = 0 ∧ t = 0 then 4 else 1 := by
  decide +kernel

/-- Satz 3 (b): Bei L und N ruhen alle vier Zähler, bei jeder anderen Runde genau einer: bei E und K
    der von T + m, bei X und P der von T − m, bei D und S der von T oder der von m. -/
theorem Satz3_b :
    (∀ o ∈ dinge, sorte o = .L ∨ sorte o = .N → ruhend o = zaehler) ∧
    (∀ o ∈ dinge, sorte o = .E ∨ sorte o = .K → ruhend o = [(1, 1)]) ∧
    (∀ o ∈ dinge, sorte o = .X ∨ sorte o = .P → ruhend o = [(1, 2)]) ∧
    (∀ o ∈ dinge, sorte o = .D ∨ sorte o = .S → ruhend o = [(1, 0)] ∨ ruhend o = [(0, 1)]) := by
  decide +kernel

/-- Die Stellungen des Zählers zu u·T + v·m in der Welt mit vier Ziffern. -/
def stellungen (w : Nat × Nat) (m : Nat) : List Nat :=
  let s := plus 4 (mal 4 w.1 (kehr m)) (mal 4 w.2 m)
  (welt 4).filter fun z => zuwachs 4 z == s

/-- Satz 3 (c), für jede der 21 Runden, jeden ihrer Zähler und jedes ihrer Paare: Ruht der Zähler, so
    hat er genau drei Stellungen, mit z auch z + 1, und nach einer Runde ist jede zurück. Das sind die
    drei Kopien. Ruht er nicht, so hat er in der Welt mit vier Ziffern keine Stellung. -/
theorem Satz3_c : (dinge.all fun o => zaehler.all fun w => o.all fun m =>
    let zz := stellungen w m
    if ruck o w == 0 then
      zz.length == 3 &&
        zz.all fun z => hat zz (plus 4 z 1) && Nat.repeat (takt 4) o.length z == z
    else zz.isEmpty) = true := by
  decide +kernel

/-- „Das Gegenstück“: Der Tausch von T und m vertauscht ΣT und Σm, das Umkehren aller Vorzeichen kehrt
    beide um; Sorte und Produkt bleiben dabei stehen. Bei den freien Runden L, E, N, K leistet schon der
    Tausch das Umkehren beider Summen, bei den gebundenen nie: Dort lässt er Σ(T + m) stehen, und das
    ist nicht null. -/
theorem Gegenstueck : ∀ o ∈ dinge,
    let t := rundeVon (kehr (o.headD 0))
    let v := rundeVon (neg 4 (o.headD 0))
    (sorte t = sorte o ∧ produkt t = produkt o ∧ summeZeit t = summeMasse o ∧
      summeMasse t = summeZeit o) ∧
    (sorte v = sorte o ∧ produkt v = produkt o ∧ summeZeit v = neg 4 (summeZeit o) ∧
      summeMasse v = neg 4 (summeMasse o)) ∧
    ((summeZeit t = neg 4 (summeZeit o) ∧ summeMasse t = neg 4 (summeMasse o)) ↔
      sorte o = .L ∨ sorte o = .E ∨ sorte o = .N ∨ sorte o = .K) := by
  decide +kernel

/-! ## Satz 4, soweit er Rechnung ist -/

section
open Lean.Grind
set_option grind.warning false
variable {α : Type} [CommRing α]

/-- Die Ladung k = Σ(m² − z·m) + n über n Takte. -/
def ladung_k (m z : α) : Nat → α
  | 0 => 0
  | n + 1 => ladung_k m z n + (nach m n * nach m n - nach z n * nach m n + 1)

variable [IsCharP α 3]

theorem k_Schritt (m z : α) (n : Nat) : ladung_k m (z + 1) n = ladung_k m z n - rundensumme m n := by
  induction n with
  | zero => simp only [ladung_k, rundensumme]; grind +ring
  | succ n ih =>
    simp only [ladung_k, rundensumme, ih, nach_plus, nach_eins]
    grind +ring

theorem k_plus_q (k t m z : α) (h : z = z + (t + m)) : k - m = k + t := by grind +ring

/-- Satz 4, Weiterrücken, für jede Zahl n von Takten: Es sei z³ − z = T + m, und nach n Takten sei z
    zurück. Beim Schritt z → z + 1 bleibt q = ΣT, und aus k wird k + q. -/
theorem Satz4_Weiterruecken (T m z : α) (n : Nat) (h : z ^ 3 - z = T + m) (runde : nach z n = z) :
    ladung_k m (z + 1) n = ladung_k m z n + rundensumme T n := by
  have h1 := Zaehler_nach_einer_Runde z (T + m) h n
  rw [runde, rundensumme_plus] at h1
  rw [k_Schritt]
  exact k_plus_q _ _ _ _ h1

theorem k_Tausch_Schritt (a b d u v z : α) (h1 : a * b = 1) (h2 : d ^ 3 - d = a + b)
    (ih : u + v = d * d - z * z) :
    u + (b * b - d * b + 1) + (v + (a * a - d * a + 1)) = d ^ 3 * d ^ 3 - z * z := by grind +ring

/-- Altes und neues k zusammen sind die Änderung von z² in n Takten. -/
theorem k_Tausch (T m z : α) (n : Nat) (h1 : T * m = 1) (h : z ^ 3 - z = T + m) :
    ladung_k m z n + ladung_k T z n = nach z n * nach z n - z * z := by
  induction n with
  | zero => simp only [ladung_k, nach]; clear h h1; grind +ring
  | succ n ih =>
    have e1 : nach T n * nach m n = 1 := by rw [← nach_mal, h1, nach_eins]
    have e2 : nach z n ^ 3 - nach z n = nach T n + nach m n := by
      rw [← nach_plus, ← h]
      have e3 : z ^ 3 - z = z ^ 3 + -z := by clear h h1 ih e1; grind +ring
      rw [e3, nach_plus, nach_neg, nach_takt]
      clear h h1 ih e1 e3; grind +ring
    exact k_Tausch_Schritt _ _ _ _ _ _ e1 e2 ih

theorem ohne_Rest (a b z : α) (h : a + b = z * z - z * z) : b = -a := by grind +ring
theorem gegen (t m z : α) (h : z = z + (t + m)) : m = -t := by grind +ring

/-- Satz 4, Gegenstück, für jede Zahl n von Takten: Es sei T·m = 1, z³ − z = T + m, und nach n Takten
    sei z zurück. Tauscht man T und m, so wechseln q und k das Vorzeichen. -/
theorem Satz4_Tausch (T m z : α) (n : Nat) (h1 : T * m = 1) (h : z ^ 3 - z = T + m)
    (runde : nach z n = z) :
    rundensumme m n = -rundensumme T n ∧ ladung_k T z n = -ladung_k m z n := by
  constructor
  · have h2 := Zaehler_nach_einer_Runde z (T + m) h n
    rw [runde, rundensumme_plus] at h2
    exact gegen _ _ _ h2
  · have h3 := k_Tausch T m z n h1 h
    rw [runde] at h3
    exact ohne_Rest _ _ _ h3
end

/-- Eine Lösung (T, m, z) von z³ − z = T + m, ihr Takt und ihre Runde auf der Fläche. -/
abbrev Stelle := Nat × Nat × Nat
def taktS (x : Stelle) : Stelle := (takt 4 x.1, takt 4 x.2.1, takt 4 x.2.2)
def umlaufVon (x : Stelle) : List Stelle :=
  let a := taktS x
  let b := taktS a
  if gleich a x then [x] else if gleich b x then [x, a] else [x, a, b, taktS b]
def sammelnS : List Stelle → List (List Stelle) → List (List Stelle)
  | [], r => r.reverse
  | x :: l, r => if r.any (·.any (gleich x)) then sammelnS l r else sammelnS l (umlaufVon x :: r)

/-- Alle Runden auf der Fläche mit vier Ziffern: die freien Runden mit ihren Kopien. -/
def umlaeufe : List (List Stelle) := sammelnS (loesungen 4) []

def ladungQ (o : List Stelle) : Nat := (o.map (·.1)).foldl (plus 4) 0
def ladungK (o : List Stelle) : Nat :=
  (o.map fun x => plus 4 (minus 4 (quad x.2.1) (mal 4 x.2.2 x.2.1)) 1).foldl (plus 4) 0
def sorteS (o : List Stelle) : Sorte := sorte (o.map (·.2.1))

/-- Zahl der Runden auf der Fläche zu jeder Sorte und jedem Wert von (q, k). -/
def tabelle4 : Sorte → Int → Int → Nat
  | .L, 0, 0 => 3
  | .N, 0, 1 => 3 | .N, 0, -1 => 3
  | .E, 1, _ => 1 | .E, -1, _ => 1
  | .K, 1, _ => 1 | .K, -1, _ => 1
  | _, _, _ => 0

/-- Satz 4, die Werte: Auf der Fläche liegen 21 Runden, 3 mal L, 6 mal E, 6 mal N und 6 mal K. L hat
    (q, k) = (0, 0), N hat (0, ±1), je dreimal, und E und K haben alle sechs Werte mit q = ±1, jeden
    einmal. -/
theorem Satz4_Werte : umlaeufe.length = 21 ∧
    sorten.map (fun s => umlaeufe.countP fun o => sorteS o = s) = [6, 6, 0, 0, 3, 6, 0, 0] ∧
    ∀ s ∈ sorten, ∀ q ∈ [0, 1, -1], ∀ k ∈ [0, 1, -1], (umlaeufe.countP fun o =>
      sorteS o = s ∧ ziffer (ladungQ o) = q ∧ ziffer (ladungK o) = k) = tabelle4 s q k := by
  decide +kernel

/-- Zu Satz 4: Bei E ist die Kopie j = z − (T + m) eine Ziffer, und k = q·j. -/
theorem Satz4_Kopien_von_E : ∀ o ∈ umlaeufe, sorteS o = .E → ∀ x ∈ o,
    minus 4 x.2.2 (plus 4 x.1 x.2.1) < 3 ∧
    ladungK o = mal 4 (ladungQ o) (minus 4 x.2.2 (plus 4 x.1 x.2.1)) := by
  decide +kernel

/-! ### Die Enden der T-Geraden -/

section
open Lean.Grind
set_option grind.warning false
variable {α : Type} [CommRing α]

/-- Die Vorzahl von xᵏ im Produkt aller (x − T) über eine Sammlung von Paaren (T, m). -/
def vorzahl : List (α × α) → Nat → α
  | [], 0 => 1
  | [], _ + 1 => 0
  | p :: l, 0 => -(p.1 * vorzahl l 0)
  | p :: l, k + 1 => vorzahl l k - p.1 * vorzahl l (k + 1)

/-- ΣT, Σm und das Produkt aller m einer Sammlung. -/
def alleZeiten : List (α × α) → α
  | [] => 0
  | p :: l => p.1 + alleZeiten l
def alleMassen : List (α × α) → α
  | [] => 0
  | p :: l => p.2 + alleMassen l
def massenprodukt : List (α × α) → α
  | [] => 1
  | p :: l => p.2 * massenprodukt l

theorem vorzahl_oben (l : List (α × α)) :
    (∀ k, l.length < k → vorzahl l k = 0) ∧ vorzahl l l.length = 1 := by
  induction l with
  | nil =>
    refine ⟨fun k hk => ?_, rfl⟩
    cases k with
    | zero => simp at hk
    | succ k => rfl
  | cons p l ih =>
    refine ⟨fun k hk => ?_, ?_⟩
    · cases k with
      | zero => simp at hk
      | succ k =>
        simp only [List.length_cons] at hk
        rw [vorzahl, ih.1 k (by omega), ih.1 (k + 1) (by omega)]; grind +ring
    · rw [List.length_cons, vorzahl, ih.2, ih.1 _ (by omega)]; grind +ring

theorem vorzahl_Zeiten (p : α × α) (l : List (α × α)) :
    vorzahl (p :: l) l.length = -alleZeiten (p :: l) := by
  induction l generalizing p with
  | nil => simp only [List.length_nil, vorzahl, alleZeiten]; grind +ring
  | cons q l ih =>
    have h1 := ih q
    have h2 := (vorzahl_oben (q :: l)).2
    rw [List.length_cons] at h2 ⊢
    rw [vorzahl, h1, h2]
    show -alleZeiten (q :: l) - p.1 * 1 = -(p.1 + alleZeiten (q :: l))
    generalize alleZeiten (q :: l) = a
    clear ih h1 h2
    grind +ring

theorem vorzahl_unten (l : List (α × α)) (h : ∀ p ∈ l, p.1 * p.2 = 1) :
    vorzahl l 0 * massenprodukt l = (-1) ^ l.length ∧
    vorzahl l 1 = -(alleMassen l * vorzahl l 0) := by
  induction l with
  | nil =>
    simp only [vorzahl, massenprodukt, alleMassen, List.length_nil, CommRing.pow_zero]
    constructor <;> grind +ring
  | cons p l ih =>
    have h1 := ih fun q hq => h q (by simp [hq])
    have h2 := h p (by simp)
    have h3 : vorzahl (p :: l) 1 = vorzahl l 0 - p.1 * vorzahl l 1 := rfl
    rw [h3, vorzahl, massenprodukt, alleMassen, List.length_cons, CommRing.pow_succ, ← h1.1, h1.2]
    generalize vorzahl l 0 = a
    generalize massenprodukt l = b
    generalize alleMassen l = c
    clear ih h h1 h3
    constructor <;> grind +ring

theorem kuerzen (a b c d e : α) (h : a * b = c) (hc : c * c = 1) (h2 : d * a = e * a) : d = e := by
  grind +ring
theorem vorzeichen_quadrat (n : Nat) : ((-1 : α) ^ n) * (-1) ^ n = 1 := by
  induction n with
  | zero => rw [CommRing.pow_zero, CommRing.mul_one]
  | succ n ih =>
    rw [CommRing.pow_succ]
    generalize (-1 : α) ^ n = y at ih ⊢
    grind +ring
theorem vergleich_1 (u x y s : α) (h1 : u * x = s) (h2 : u * y = s) : x * u = y * u := by grind +ring
theorem vergleich_2 (u m m' : α) (h : -(m * u) = -(m' * u)) : m * u = m' * u := by grind +ring
theorem vergleich_3 (t t' : α) (h : -t = -t') : t = t' := by grind +ring
theorem vergleich_4 (u v x : α) (h : u * x = v * x) (y : α) (h1 : x * y * (x * y) = 1) : u = v := by
  have e : ∀ t : α, t = t * x * (y * (x * y)) := fun t => by
    have : t * x * (y * (x * y)) = t * (x * y * (x * y)) := by clear h h1; grind +ring
    rw [this, h1, CommRing.mul_one]
  rw [e u, h, ← e v]

/-- Zu Satz 4, gebundene Runden, für jede Zahl n + 1 von Paaren: Haben zwei Sammlungen A und B gleich
    viele Paare, so stimmen im Produkt aller (x − T) die ersten zwei und die letzten zwei Vorzahlen
    genau dann überein, wenn das Produkt aller m, ΣT und Σm übereinstimmen. -/
theorem Enden_der_Geraden (n : Nat) (A B : List (α × α)) (hA : ∀ p ∈ A, p.1 * p.2 = 1)
    (hB : ∀ p ∈ B, p.1 * p.2 = 1) (nA : A.length = n + 1) (nB : B.length = n + 1) :
    (vorzahl A 0 = vorzahl B 0 ∧ vorzahl A 1 = vorzahl B 1 ∧ vorzahl A n = vorzahl B n ∧
      vorzahl A (n + 1) = vorzahl B (n + 1)) ↔
    massenprodukt A = massenprodukt B ∧ alleZeiten A = alleZeiten B ∧
      alleMassen A = alleMassen B := by
  obtain ⟨a0, a1⟩ := vorzahl_unten A hA
  obtain ⟨b0, b1⟩ := vorzahl_unten B hB
  have a2 := (vorzahl_oben A).2
  have b2 := (vorzahl_oben B).2
  have a3 : vorzahl A n = -alleZeiten A := by
    match A, nA with
    | p :: l, nA => rw [← vorzahl_Zeiten]; congr 1; simp at nA; omega
  have b3 : vorzahl B n = -alleZeiten B := by
    match B, nB with
    | p :: l, nB => rw [← vorzahl_Zeiten]; congr 1; simp at nB; omega
  rw [nA] at a0 a2
  rw [nB] at b0 b2
  have q := vorzeichen_quadrat (α := α) (n + 1)
  rw [a1, b1, a2, b2, a3, b3]
  constructor
  · rintro ⟨h1, h2, h3, _⟩
    rw [← h1] at h2 b0
    exact ⟨kuerzen _ _ _ _ _ a0 q (vergleich_1 _ _ _ _ a0 b0), vergleich_3 _ _ h3,
      kuerzen _ _ _ _ _ a0 q (vergleich_2 _ _ _ h2)⟩
  · rintro ⟨h1, h2, h3⟩
    have h : vorzahl A 0 = vorzahl B 0 := by
      refine vergleich_4 _ _ (massenprodukt A) (by rw [a0, h1, b0]) (vorzahl A 0) ?_
      rw [CommRing.mul_comm (massenprodukt A), a0, q]
    exact ⟨h, by rw [h3, h], by rw [h2], rfl⟩
end

/-! ## Satz 8: Wurzeln -/

section
open Lean.Grind
set_option grind.warning false
variable {α : Type} [CommRing α] [IsCharP α 3]

omit [IsCharP α 3] in
theorem kehrwert_eindeutig (x y w : α) (h1 : x * w = 1) (h2 : y * w = 1) : x = y := by
  have h3 := CommRing.mul_left_comm x y w
  rw [h1, h2, CommRing.mul_one, CommRing.mul_one] at h3
  exact h3

/-- Satz 8 (a), für jede Zahl n von Takten: Es sei w² = m, v·w = 1, und das Produkt der Runde von m
    sei −1. Dann ist aus w nach einer Runde −w geworden, nach zwei Runden ist w zurück, und über diese
    2n Takte sind Σw und Σv null. Die Wurzel zeigt also kein Drittel, sie ist frei. -/
theorem Satz8_a (w v m : α) (n : Nat) (hm : w * w = m) (hv : v * w = 1)
    (hp : rundenprodukt m n = -1) :
    nach w n = -w ∧ nach w (n + n) = w ∧ rundensumme w (n + n) = 0 ∧ rundensumme v (n + n) = 0 := by
  have h1 : nach w n = -w := by
    rw [Wurzel_nach_einer_Runde w m hm, hp]
    clear hm hv hp; grind +ring
  have h2 : nach v n = -v := by
    have h3 : nach v n * nach w n = 1 := by rw [← nach_mal, hv, nach_eins]
    rw [h1] at h3
    exact kehrwert_eindeutig _ _ _ h3 (by rw [CommRing.neg_mul, CommRing.mul_neg, CommRing.neg_neg, hv])
  have h4 : ∀ x : α, x + -x = 0 := fun x => by grind +ring
  refine ⟨h1, ?_, ?_, ?_⟩
  · rw [nach_nach, h1, nach_neg, h1]; clear hm hv hp h1 h2 h4; grind +ring
  · rw [rundensumme_add, h1, rundensumme_neg, h4]
  · rw [rundensumme_add, h2, rundensumme_neg, h4]
end

/-- Alle Wurzeln einer Zahl in der Welt mit vier Ziffern. -/
def wurzeln (m : Nat) : List Nat := (einheiten 4).filter fun w => quad w == m

/-- Satz 8 (b): Jede Zahl eines E hat genau zwei Wurzeln, beide liegen in derselben Runde, und die ist
    ein N. Das Quadrat eines N ist ein E. Verschiedene N haben Quadrate in verschiedenen E. Auf der
    Fläche ist für jedes N die Ladung k_N gleich q_E = ΣT bei dem E, in dem seine Quadrate liegen. -/
theorem Satz8_b :
    (∀ o ∈ dinge, sorte o = .E → ∀ m ∈ o, (wurzeln m).length = 2 ∧
      ∀ w ∈ wurzeln m, sorte (rundeVon w) = .N ∧ (wurzeln m).all (hat (rundeVon w)) = true) ∧
    (∀ o ∈ dinge, sorte o = .N → ∀ w ∈ o, sorte (rundeVon (quad w)) = .E) ∧
    (∀ o ∈ dinge, ∀ o' ∈ dinge, sorte o = .N → sorte o' = .N →
      hat (rundeVon (quad (o.headD 0))) (quad (o'.headD 0)) = true → o = o') ∧
    (∀ o ∈ umlaeufe, sorteS o = .N → ∀ x ∈ o, ladungK o = summeZeit (rundeVon (quad x.2.1))) := by
  decide +kernel

/-- „Nur bei E liegt die Wurzel noch in der Welt mit vier Ziffern“: Zahlen aus N, D und X haben dort
    keine Wurzel. -/
theorem Wurzeln_nur_bei_E : ∀ o ∈ dinge, produkt o = 2 → ∀ m ∈ o,
    (wurzeln m = [] ↔ sorte o ≠ .E) := by
  decide +kernel

end FfgftPilot.Dok432Runden
