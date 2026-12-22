/-
  Dok. 400 – Hyperladung aus Anomaliefreiheit und Neutralität des Neutrinos

  Eingänge (nicht bewiesen, im Dokument [E]): Darstellungsinhalt einer Generation,
  die vier Anomaliebedingungen, die chirale Zuordnung.
  Bewiesen wird die Lösung der Gleichungen, und zwar vollständig:

  1. Die vier Gleichungen haben über ℝ genau drei Lösungszweige:
     y_q ≠ 0: (y_u, y_d) = (4, −2)·y_q oder (−2, 4)·y_q, y_ℓ = −3y_q, y_e = −6y_q;
     y_q = 0: y_ℓ = y_e = 0, y_u = −y_d beliebig.
  2. Neutrales linkshändiges Neutrino (1/2 + λy_ℓ = 0) schließt den Zweig y_q = 0 aus
     und legt Y = 2λy fest: Y_ℓ = −1, Y_e = −2, Y_q = 1/3, {Y_u, Y_d} = {4/3, −2/3}.
  3. Mit Neutrinosingulett: Ein-Parameter-Familie (B−L); y_ν = 0 führt auf 1. zurück.
  4. Higgs: y_q − y_d = y_u − y_q = y_ℓ − y_e = 3y_q, also Y_H = 1.
  5. n₄ = 3Y ist ganzzahlig und ≡ Farbklasse mod 3.
-/
import Mathlib

namespace FfgftMathlib.Anomaliefreiheit

/-- Die vier Anomaliebedingungen einer Generation ohne Neutrinosingulett. -/
structure Anomaliefrei (q u d l e : ℝ) : Prop where
  farbe  : 2 * q - u - d = 0
  isospin : 3 * q + l = 0
  gravitation : 6 * q - 3 * u - 3 * d + 2 * l - e = 0
  kubisch : 6 * q ^ 3 - 3 * u ^ 3 - 3 * d ^ 3 + 2 * l ^ 3 - e ^ 3 = 0

/-- Satz A von Dok. 400, vollständige Lösungsmenge. -/
theorem loesungsmenge (q u d l e : ℝ) :
    Anomaliefrei q u d l e ↔
      l = -3 * q ∧ e = -6 * q ∧ u + d = 2 * q ∧
        ((u = 4 * q ∧ d = -2 * q) ∨ (u = -2 * q ∧ d = 4 * q) ∨ q = 0) := by
  constructor
  · rintro ⟨h1, h2, h3, h4⟩
    have hl : l = -3 * q := by linarith
    have hd : d = 2 * q - u := by linarith
    have he : e = -6 * q := by rw [hl, hd] at h3; linarith
    refine ⟨hl, he, by linarith, ?_⟩
    subst hl; subst he; subst hd
    -- die kubische Bedingung zerfällt in Linearfaktoren
    have h5 : q * ((u - 4 * q) * (u + 2 * q)) = 0 := by linear_combination (-1 / 18) * h4
    rcases mul_eq_zero.mp h5 with h | h
    · exact Or.inr (Or.inr h)
    · rcases mul_eq_zero.mp h with h | h
      · left; constructor <;> linarith
      · right; left; constructor <;> linarith
  · rintro ⟨hl, he, hud, h⟩
    subst hl; subst he
    rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | rfl
    · constructor <;> ring
    · constructor <;> ring
    · have : d = -u := by linarith
      subst this
      constructor <;> ring

/-- Für y_q ≠ 0 ist die Lösung bis auf u ↔ d eindeutig. -/
theorem eindeutig_bis_auf_tausch {q u d l e : ℝ} (h : Anomaliefrei q u d l e) (hq : q ≠ 0) :
    l = -3 * q ∧ e = -6 * q ∧ ((u = 4 * q ∧ d = -2 * q) ∨ (u = -2 * q ∧ d = 4 * q)) := by
  obtain ⟨hl, he, -, h⟩ := (loesungsmenge q u d l e).mp h
  refine ⟨hl, he, ?_⟩
  rcases h with h | h | h
  · exact Or.inl h
  · exact Or.inr h
  · exact absurd h hq

/-- Satz B: Neutralität von ν_L (I₃ + λy_ℓ = 0 mit I₃ = 1/2) legt alle Hyperladungen Y = 2λy fest. -/
theorem hyperladungen {q u d l e lam : ℝ} (h : Anomaliefrei q u d l e)
    (hnu : 1 / 2 + lam * l = 0) :
    2 * lam * l = -1 ∧ 2 * lam * e = -2 ∧ 2 * lam * q = 1 / 3 ∧
      ((2 * lam * u = 4 / 3 ∧ 2 * lam * d = -2 / 3) ∨
       (2 * lam * u = -2 / 3 ∧ 2 * lam * d = 4 / 3)) := by
  obtain ⟨hl, he, -, hc⟩ := (loesungsmenge q u d l e).mp h
  have hlq : lam * q = 1 / 6 := by rw [hl] at hnu; linarith
  have hq : q ≠ 0 := by rintro rfl; norm_num at hlq
  refine ⟨by linarith, by rw [he]; linarith, by linarith, ?_⟩
  rcases hc with ⟨hu, hd⟩ | ⟨hu, hd⟩ | h0
  · left; rw [hu, hd]; constructor <;> linarith
  · right; rw [hu, hd]; constructor <;> linarith
  · exact absurd h0 hq

/-- Der triviale Zweig y_q = 0 ist mit einem neutralen ν_L unverträglich. -/
theorem trivialer_zweig_ausgeschlossen {u d l e lam : ℝ} (h : Anomaliefrei 0 u d l e) :
    1 / 2 + lam * l ≠ 0 := by
  obtain ⟨hl, -, -, -⟩ := (loesungsmenge 0 u d l e).mp h
  rw [hl]; norm_num

/-! ## Mit Neutrinosingulett -/

/-- Die Anomaliebedingungen mit Singulett ν der Ladung n. -/
structure AnomaliefreiNu (q u d l e n : ℝ) : Prop where
  farbe  : 2 * q - u - d = 0
  isospin : 3 * q + l = 0
  gravitation : 6 * q - 3 * u - 3 * d + 2 * l - e - n = 0
  kubisch : 6 * q ^ 3 - 3 * u ^ 3 - 3 * d ^ 3 + 2 * l ^ 3 - e ^ 3 - n ^ 3 = 0

/-- Die im Dokument angegebene Familie (Beimischung von B−L) löst die Gleichungen. -/
theorem familie_B_minus_L (q n : ℝ) :
    AnomaliefreiNu q (4 * q + n) (-2 * q - n) (-3 * q) (-6 * q - n) n := by
  constructor <;> ring

/-- Umgekehrt: alle Lösungen mit Neutrinosingulett (bis auf u ↔ d), für 2-dim. Parameterraum. -/
theorem familie_vollstaendig {q u d l e n : ℝ} (h : AnomaliefreiNu q u d l e n) :
    l = -3 * q ∧ e = -6 * q - n ∧
      ((u = 4 * q + n ∧ d = -2 * q - n) ∨ (u = -2 * q - n ∧ d = 4 * q + n) ∨ q = 0) := by
  obtain ⟨h1, h2, h3, h4⟩ := h
  have hl : l = -3 * q := by linarith
  have hd : d = 2 * q - u := by linarith
  have he : e = -6 * q - n := by rw [hl, hd] at h3; linarith
  refine ⟨hl, he, ?_⟩
  subst hl; subst he; subst hd
  have h5 : q * ((u - (4 * q + n)) * (u + (2 * q + n))) = 0 := by
    linear_combination (-1 / 18) * h4
  rcases mul_eq_zero.mp h5 with h | h
  · exact Or.inr (Or.inr h)
  · rcases mul_eq_zero.mp h with h | h
    · left; constructor <;> linarith
    · right; left; constructor <;> linarith

/-- Ein neutrales Neutrinosingulett (n = 0) führt auf die Gleichungen ohne Singulett zurück. -/
theorem neutrales_singulett {q u d l e : ℝ} (h : AnomaliefreiNu q u d l e 0) :
    Anomaliefrei q u d l e :=
  ⟨h.farbe, h.isospin, by linarith [h.gravitation], by linarith [h.kubisch]⟩

/-! ## Higgs und vierte Wicklungszahl -/

/-- Alle drei Yukawa-Bedingungen verlangen dieselbe Higgs-Ladung 3y_q. -/
theorem higgs (q : ℝ) :
    q - (-2 * q) = 3 * q ∧ 4 * q - q = 3 * q ∧ -3 * q - (-6 * q) = 3 * q := by
  refine ⟨?_, ?_, ?_⟩ <;> ring

/-- Mit Y_q = 1/3 folgt Y_H = 1 und Q = −1/2 + Y_H/2 = 0 für die untere Komponente. -/
theorem higgs_hyperladung : 3 * (1 / 3 : ℚ) = 1 ∧ (-1 / 2 : ℚ) + 1 / 2 = 0 := by norm_num

/-- n₄ = 3Y: ganzzahlig, Farbsinguletts ≡ 0, Farbtripletts ≡ 1 (mod 3). -/
theorem n4_farbklasse :
    ((3 * (-1 : ℚ) = (-3 : ℤ)) ∧ (3 * (-2 : ℚ) = (-6 : ℤ)) ∧ (3 * (1 / 3 : ℚ) = (1 : ℤ)) ∧
      (3 * (4 / 3 : ℚ) = (4 : ℤ)) ∧ (3 * (-2 / 3 : ℚ) = (-2 : ℤ))) ∧
    ((-3 : ℤ) % 3 = 0 ∧ (-6 : ℤ) % 3 = 0 ∧ (1 : ℤ) % 3 = 1 ∧ (4 : ℤ) % 3 = 1 ∧ (-2 : ℤ) % 3 = 1) := by
  norm_num

end FfgftMathlib.Anomaliefreiheit
