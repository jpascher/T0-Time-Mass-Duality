/-
  Dok. 426 — Zwei Geräte, eine Tafel: wann das Messgerät |ψ|² liefert und wie verschränkte Teilchen
  verbunden sind

  Gerechnet wird mit Zahlen aus einem beliebigen geordneten Körper K, also auch mit den reellen Zahlen.
  Viele Läufe stehen als `Laeufe`: Aussagen über Läufe haben Anteile, keiner ist negativ, alle Läufe
  zusammen sind 1, und bei zwei Aussagen, die nie zugleich gelten, addieren sich die Anteile. Mehr wird
  von Häufigkeiten nicht verlangt. Wie ein Gerät bei Gleichstand entscheidet, ist beliebig; nur in den
  Sätzen für genau zwei Ausgänge kommt der erste, wie im Dokument, genau bei λ < z.

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Regel (426regel): Bei zwei Ausgängen ist der erste Quotient genau dann der kleinere, wenn λ < z ist.
    Das Hochrechnen einer Zeile ändert nicht, welcher Quotient der kleinste ist.
  * Satz 1, für jede Zahl von Ausgängen: Der Ausgang i hat genau dann den kleinsten Quotienten, wenn q in
    dem Teilkörper liegt, bei dem die Ecke e_i durch p ersetzt ist, und dessen Determinante ist p_i. Sind
    die Lagen gleichmäßig verteilt, so kommt jeder Ausgang genau im Anteil p_i. Kommt umgekehrt jeder
    Ausgang bei jedem Zustand im Anteil p_i, so entfällt auf jeden solchen Teilkörper genau sein
    Rauminhalt. Für zwei Ausgänge ist der Satz damit vollständig.
  * Satz 2 ganz: die Kürzung (426kette), und aus (G) und der Regel, dass jede Zusammenstellung genau im
    Anteil ihres Feldes kommt, für beliebig viele Teilchen und Ausgänge und in jeder Reihenfolge.
  * Satz 3, für jede Zahl n, m ≥ 2 von Ausgängen: (N) gilt genau dann, wenn jede Häufigkeit gleich dem
    Anteil ist (Schritte 1, 2 und 4). Aus (G) folgt (N), und aus (N) folgt (G) für alle Teilkörper wie in
    Satz 1 (Schritt 3). Für zwei Ausgänge an jedem Gerät sind (N) und (G) vollständig gleichwertig.
    Vorausgesetzt ist dabei und in Satz 7, dass es in K zu jeder positiven Zahl ein n mit 1/n darunter
    gibt (`Archimedisch`); die reellen Zahlen erfüllen das.
  * Satz 5 ganz, für jede Zahl von Ausgängen, mit einem kürzeren Beweis: Schon zwei Tafeln widersprechen
    einander.
  * Satz 6 ganz: |S| ≤ |v + v'| + |v − v'| und S² ≤ 8 für Pfeile mit beliebig vielen Koordinaten, der Wert
    8 wird erreicht, und beim voll verschränkten Paar ist E(a,b) = −a·b. Dazu die Zustandskugel und die
    Schranke 2 für mitgebrachte Antworten.
  * Satz 7 ganz, und schärfer: Aus einem Signal von höchstens ε folgen 2ε und 3ε statt 4ε und 5ε.
  * „Was A bei B mindestens bewirkt“: mindestens die halbe Summe der Abstände, und genau so viel, wenn B
    zwei Ausgänge hat.
  * Satz 8, der Rechenkern: Rollt eine Kugel, so ist jedes Feld der gekippten Tafel genau bei σ² = k ein
    faires Spiel. Bei beliebig vielen Kugeln zugleich ist es das, wenn σ² = k an jedem Gerät gilt, und
    ebenso bei mehr als zwei Ausgängen. Dazu die Gleichung für F(z) und ihre Lösung, wenn κ eine ganze
    Zahl ist.
  * Rechenbeispiele des Dokuments und Gegenbeispiele, die zeigen, welche Voraussetzung nötig ist. Leer
    sind die Voraussetzungen nicht: In jedem geordneten Körper gibt es Läufe mit zwei Geräten, deren Lagen
    gleichmäßig verteilt und voneinander unabhängig sind.

  Nicht Gegenstand des Beweises: dass der Rauminhalt eines Teilkörpers der Betrag der Determinante seiner
  Ecken ist (bekannt; „gleichmäßig verteilt“ ist hier gleich so erklärt); dass es solche Lagen auch bei
  mehr als zwei Ausgängen gibt (bekannt für die reellen Zahlen) und dass dort die Anteile der Teilkörper,
  bei denen eine Ecke ersetzt ist, die ganze Verteilung festlegen (bekannt); dass die Tafeln die der
  Quantenmechanik sind und zu jeder Tafel ein Zustand gehört; bei Satz 3, Schritt 5, dass bei mehr als
  zwei Teilchen alle Geräte gemeinsam unabhängig sind; Satz 4; bei Satz 8, dass die Tafel nach (426spiel)
  kippt, dass 2k·z·f' + σ²·f'' die doppelte mittlere Änderung ist und dass ein faires Spiel jedes Feld so
  oft trifft, wie es sein Anteil am Anfang sagt (bekannt); die Setzungen des Dokuments; und die Zahlen aus
  Programmläufen und Versuchen.
-/
import FfgftPilot.Determinante
import FfgftPilot.Ordnung
import FfgftPilot.Dok430

namespace FfgftPilot.Dok426
open Lean.Grind FfgftPilot.Ordnung
open FfgftPilot.Determinante (summe summe_gleich summe_null summe_plus summe_mal summe_tausch
  summe_eines summe_minus summe_fest eins zahl Mat Det det zeilen rest vz det_wechselnd Det_eins)
open FfgftPilot.Dok430 (Ableitung ohne_Nullteiler zahl_pos)
set_option grind.warning false

/-! ## Rechnen mit Ungleichungen und Summen -/

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Ist b − a gleich einer nicht negativen Zahl s, so ist a ≤ b. -/
theorem le_aus {a b : K} (s : K) (h : 0 ≤ s) (e : b - a = s) : a ≤ b := sub_nonneg.1 (e ▸ h)

/-- Ist b − a gleich einer positiven Zahl s, so ist a < b. -/
theorem lt_aus {a b : K} (s : K) (h : 0 < s) (e : b - a = s) : a < b := sub_pos.1 (e ▸ h)

/-- a ≤ b und b ≤ a geben a = b. -/
theorem le_antisymm {a b : K} (h1 : a ≤ b) (h2 : b ≤ a) : a = b := by
  rcases (Geordnet.kleiner_gleich a b).1 h1 with h | h
  · exact absurd h (not_lt_of_le h2)
  · exact h

/-- Ist a < b nicht richtig, so ist b ≤ a. -/
theorem le_of_not_lt {a b : K} (h : ¬ a < b) : b ≤ a := (le_or_lt b a).resolve_right h

/-- x + x ist genau dann positiv, wenn x es ist. -/
theorem doppelt_pos {x : K} : 0 < x + x ↔ 0 < x := by
  constructor
  · intro h
    rcases le_or_lt x 0 with h1 | h1
    · have h2 := add_le h1 h1
      rw [CommRing.add_zero] at h2
      exact absurd h (not_lt_of_le h2)
    · exact h1
  · intro h
    have h1 := Geordnet.plus _ _ x h
    rw [CommRing.zero_add] at h1
    exact Geordnet.weiter _ _ _ h h1

/-- Der Kehrwert einer positiven Zahl ist positiv. -/
theorem kehrwert_pos (e : (1 : K) ≠ 0) {a u : K} (ha : 0 < a) (h : a * u = 1) : 0 < u := by
  rcases le_or_lt u 0 with h1 | h1
  · have h2 := mul_le_left (le_of_lt ha) h1
    rw [h, CommRing.mul_zero] at h2
    exact absurd (one_pos e) (not_lt_of_le h2)
  · exact h1

/-- In einem Körper hat eine positive Zahl einen positiven Kehrwert. -/
theorem kehrwert (hK : Kehrwerte K) (e : (1 : K) ≠ 0) {a : K} (ha : 0 < a) :
    ∃ u, a * u = 1 ∧ 0 < u := by
  obtain ⟨u, hu⟩ := hK a (fun h => Geordnet.nicht_selbst (0 : K) (by rwa [h] at ha))
  exact ⟨u, hu, kehrwert_pos e ha hu⟩

/-- Eine Summe nicht negativer Glieder ist nicht negativ. -/
theorem summe_nonneg (n : Nat) (f : Nat → K) (h : ∀ i, i < n → 0 ≤ f i) : 0 ≤ summe n f := by
  induction n with
  | zero => exact le_refl 0
  | succ n ih => exact add_nonneg (ih (fun i hi => h i (by omega))) (h n (by omega))

/-- Gliedweise kleiner heißt auch in der Summe kleiner. -/
theorem summe_le (n : Nat) (f g : Nat → K) (h : ∀ i, i < n → f i ≤ g i) : summe n f ≤ summe n g := by
  induction n with
  | zero => exact le_refl 0
  | succ n ih => exact add_le (ih (fun i hi => h i (by omega))) (h n (by omega))

/-- Ist eine Summe nicht negativer Glieder null, so ist jedes Glied null. -/
theorem summe_null_glied (n : Nat) (f : Nat → K) (h : ∀ i, i < n → 0 ≤ f i) (h0 : summe n f = 0) :
    ∀ i, i < n → f i = 0 := by
  induction n with
  | zero => intro i hi; omega
  | succ n ih =>
    have h1 := summe_nonneg n f (fun i hi => h i (by omega))
    have h2 := h n (by omega)
    have h3 : summe n f + f n = 0 := h0
    have h4 : f n ≤ 0 := by
      have := add_le h1 (le_refl (f n)); rwa [h3, CommRing.zero_add] at this
    have h5 : summe n f ≤ 0 := by
      have := add_le (le_refl (summe n f)) h2; rwa [h3, CommRing.add_zero] at this
    intro i hi
    by_cases hin : i = n
    · rw [hin]; exact le_antisymm h4 h2
    · exact ih (fun i hi => h i (by omega)) (le_antisymm h5 h1) i (by omega)

/-- Der Betrag |x|. -/
noncomputable def betrag (x : K) : K := open Classical in if 0 ≤ x then x else -x

/-- |x| ≤ s heißt −s ≤ x ≤ s. -/
theorem betrag_le {x s : K} : betrag x ≤ s ↔ -s ≤ x ∧ x ≤ s := by
  have neg : ∀ {a b : K}, a ≤ b → -b ≤ -a := by
    intro a b h
    exact le_aus (b - a) (sub_nonneg.2 h) (by clear h; grind +ring)
  unfold betrag
  by_cases h : 0 ≤ x
  · simp only [if_pos h]
    constructor
    · intro h1
      refine ⟨le_trans (b := 0) ?_ h, h1⟩
      have := neg (le_trans h h1)
      rwa [CommRing.neg_zero] at this
    · exact fun h1 => h1.2
  · simp only [if_neg h]
    have h0 : x ≤ 0 := (le_or_lt 0 x).elim (fun h1 => absurd h1 h) le_of_lt
    constructor
    · intro h1
      have h2 := neg h1
      rw [CommRing.neg_neg] at h2
      have h3 := neg h0
      rw [CommRing.neg_zero] at h3
      exact ⟨h2, le_trans h0 (le_trans h3 h1)⟩
    · intro h1
      have h2 := neg h1.1
      rwa [CommRing.neg_neg] at h2

/-- Ein Betrag ist nicht negativ. -/
theorem betrag_nonneg (x : K) : 0 ≤ betrag x := by
  have h := betrag_le.1 (le_refl (betrag x))
  have h1 := add_le h.1 h.2
  rcases le_or_lt 0 (betrag x) with h2 | h2
  · exact h2
  · have h3 : (0 : K) < -betrag x := lt_aus (0 - betrag x) (sub_pos.2 h2) (by grind +ring)
    exact absurd (lt_of_lt_of_le h3 (le_trans h.1 h.2)) (not_lt_of_le (le_of_lt h2))

/-- |x| = x, wenn x nicht negativ ist. -/
theorem betrag_pos {x : K} (h : 0 ≤ x) : betrag x = x := by unfold betrag; exact if_pos h

/-- |x| ≤ s und |y| ≤ t geben |x + y| ≤ s + t. -/
theorem betrag_add {x y s t : K} (hx : betrag x ≤ s) (hy : betrag y ≤ t) :
    betrag (x + y) ≤ s + t := by
  have h1 := betrag_le.1 hx
  have h2 := betrag_le.1 hy
  refine betrag_le.2 ⟨?_, add_le h1.2 h2.2⟩
  have h3 := add_le h1.1 h2.1
  have e1 : -(s + t) = -s + -t := by clear h1 h2 h3 hx hy; grind +ring
  rwa [e1]

/-- |x| ≤ s gibt |−x| ≤ s. -/
theorem betrag_neg {x s : K} (hx : betrag x ≤ s) : betrag (-x) ≤ s := by
  have h1 := betrag_le.1 hx
  refine betrag_le.2 ⟨?_, ?_⟩
  · exact le_aus (s - x) (sub_nonneg.2 h1.2) (by clear h1 hx; grind +ring)
  · exact le_aus (x - -s) (sub_nonneg.2 h1.1) (by clear h1 hx; grind +ring)

end

section
variable {K : Type} [CommRing K] [Geordnet K]

/-! ## Die Regel (426regel) -/

/-- Anteile an n Ausgängen: keiner ist negativ, zusammen sind sie 1. Ausgänge ab n gibt es nicht, dort
    steht 0. -/
structure Anteile (n : Nat) (p : Nat → K) : Prop where
  nonneg : ∀ i, i < n → 0 ≤ p i
  eins : summe n p = 1
  sonst : ∀ i, n ≤ i → p i = 0

/-- Die Aufteilung e_j, ganz auf dem Ausgang j. -/
theorem ecke_Anteile (n j : Nat) (hj : j < n) : Anteile n (eins j : Nat → K) := by
  refine ⟨fun i _ => ?_, ?_, fun i hi => if_neg (by omega)⟩
  · unfold eins; split
    · exact one_nonneg
    · exact le_refl 0
  · rw [summe_eines n j (eins j) hj (fun i _ h => if_neg h)]; exact if_pos rfl

/-- Der Ausgang i hat unter n Ausgängen den kleinsten Quotienten q_i/p_i. Über Kreuz malgenommen heißt
    das q_i·p_j ≤ q_j·p_i, und so stimmt es auch, wenn ein anderer Anteil p_j null ist. Ist p_i selbst
    null, so kommt der Ausgang nie. -/
def Kleinster (n : Nat) (q p : Nat → K) (i : Nat) : Prop :=
  0 < p i ∧ ∀ j, j < n → q i * p j ≤ q j * p i

/-- Das ist wirklich der Vergleich der Quotienten: Sind u und v die Kehrwerte von p_i und p_j, so ist
    q_i·p_j ≤ q_j·p_i dasselbe wie q_i/p_i ≤ q_j/p_j. -/
theorem Regel_als_Quotient (e : (1 : K) ≠ 0) (qi qj pi pj u v : K) (hi : 0 < pi) (hj : 0 < pj)
    (hu : pi * u = 1) (hv : pj * v = 1) : qi * pj ≤ qj * pi ↔ qi * u ≤ qj * v := by
  have u0 := le_of_lt (kehrwert_pos e hi hu)
  have v0 := le_of_lt (kehrwert_pos e hj hv)
  constructor
  · intro h
    have h1 := mul_le_right (mul_nonneg u0 v0) h
    have e1 : qi * pj * (u * v) = qi * u * (pj * v) := by clear h h1 hu hv; grind +ring
    have e2 : qj * pi * (u * v) = qj * v * (pi * u) := by clear h h1 hu hv; grind +ring
    rwa [e1, e2, hu, hv, CommRing.mul_one, CommRing.mul_one] at h1
  · intro h
    have h1 := mul_le_right (mul_nonneg (le_of_lt hi) (le_of_lt hj)) h
    have e1 : qi * u * (pi * pj) = qi * pj * (pi * u) := by clear h h1 hu hv; grind +ring
    have e2 : qj * v * (pi * pj) = qj * pi * (pj * v) := by clear h h1 hu hv; grind +ring
    rwa [e1, e2, hu, hv, CommRing.mul_one, CommRing.mul_one] at h1

/-- Regel (426regel) bei zwei Ausgängen, mit den Anteilen p₁ und 1 − p₁ beim Teilchen, q₁ und 1 − q₁
    beim Gerät: Der erste Quotient ist genau dann der kleinere, wenn λ < z ist, mit z = 2p₁ − 1 und
    λ = 2q₁ − 1. Gleichstand ist genau bei λ = z. -/
theorem Regel_zwei (p q : K) :
    (q * (1 - p) < (1 - q) * p ↔ 2 * q - 1 < 2 * p - 1) ∧
      (q * (1 - p) = (1 - q) * p ↔ 2 * q - 1 = 2 * p - 1) := by
  have e1 : (1 - q) * p - q * (1 - p) = p - q := by grind +ring
  have e2 : 2 * p - 1 - (2 * q - 1) = (p - q) + (p - q) := by grind +ring
  constructor
  · rw [← sub_pos, e1, ← sub_pos (a := 2 * q - 1), e2, doppelt_pos]
  · constructor
    · intro h
      have h1 : p - q = 0 := by rw [← e1, h, CommRing.sub_self]
      rw [h1, CommRing.add_zero] at e2
      exact (CommRing.sub_eq_zero_iff.1 e2).symm
    · intro h
      have h2 : (p - q) + (p - q) = 0 := by rw [← e2, h, CommRing.sub_self]
      have h1 : p - q = 0 := by
        rcases Geordnet.vergleich (p - q) 0 with h3 | h3 | h3
        · have h4 : 0 < (q - p) + (q - p) := doppelt_pos.2 (lt_aus (0 - (p - q)) (sub_pos.2 h3)
            (by clear h h2 h3 e1 e2; grind +ring))
          have h5 : (q - p) + (q - p) = -((p - q) + (p - q)) := by clear h h2 h3 h4 e1 e2; grind +ring
          rw [h5, h2, CommRing.neg_zero] at h4
          exact absurd h4 (Geordnet.nicht_selbst 0)
        · exact h3
        · have h4 := doppelt_pos.2 h3
          rw [h2] at h4
          exact absurd h4 (Geordnet.nicht_selbst 0)
      rw [h1] at e1
      exact (CommRing.sub_eq_zero_iff.1 e1).symm

/-- Zu Satz 2: Rechnet man eine Zeile hoch, nimmt man also alle ihre Einträge mit derselben positiven
    Zahl c mal, so ändert das nicht, welcher Quotient der kleinste ist. -/
theorem Regel_hochrechnen (n : Nat) (q p : Nat → K) (c : K) (hc : 0 < c) (i : Nat) :
    Kleinster n q (fun j => c * p j) i ↔ Kleinster n q p i := by
  have e1 : ∀ a b : K, a * (c * b) = c * (a * b) := by intro a b; clear hc; grind +ring
  have h0 : 0 < c * p i ↔ 0 < p i := by
    constructor
    · intro h
      rcases le_or_lt (p i) 0 with h1 | h1
      · have h2 := mul_le_left (le_of_lt hc) h1
        rw [CommRing.mul_zero] at h2
        exact absurd h (not_lt_of_le h2)
      · exact h1
    · exact Geordnet.mal _ _ hc
  constructor
  · rintro ⟨h1, h2⟩
    refine ⟨h0.1 h1, fun j hj => ?_⟩
    have h3 := h2 j hj
    simp only [e1] at h3
    exact le_of_mul_le hc h3
  · rintro ⟨h1, h2⟩
    refine ⟨h0.2 h1, fun j hj => ?_⟩
    simp only [e1]
    exact mul_le_left (le_of_lt hc) (h2 j hj)

/-- Die Regel legt immer einen Ausgang fest: Unter n Ausgängen, von denen wenigstens einer einen
    positiven Anteil hat, gibt es einen mit kleinstem Quotienten. -/
theorem Regel_gibt_Ausgang (n : Nat) (q p : Nat → K) (hq : ∀ i, i < n → 0 ≤ q i)
    (hp : ∀ i, i < n → 0 ≤ p i) (h : ∃ i, i < n ∧ 0 < p i) : ∃ i, i < n ∧ Kleinster n q p i := by
  induction n with
  | zero => obtain ⟨i, hi, _⟩ := h; omega
  | succ n ih =>
    have hz : ∀ a : K, a * 0 = 0 := CommRing.mul_zero
    by_cases h1 : ∃ i, i < n ∧ 0 < p i
    · obtain ⟨i, hi, hpi, hm⟩ := ih (fun i hi => hq i (by omega)) (fun i hi => hp i (by omega)) h1
      rcases le_or_lt (q i * p n) (q n * p i) with h2 | h2
      · refine ⟨i, by omega, hpi, fun j hj => ?_⟩
        by_cases hjn : j = n
        · rw [hjn]; exact h2
        · exact hm j (by omega)
      · -- der neue Ausgang n hat den kleineren Quotienten
        have hpn : 0 < p n := by
          rcases (Geordnet.kleiner_gleich _ _).1 (hp n (by omega)) with h3 | h3
          · exact h3
          · rw [← h3, hz] at h2
            exact absurd h2 (not_lt_of_le (mul_nonneg (hq n (by omega)) (le_of_lt hpi)))
        refine ⟨n, by omega, hpn, fun j hj => ?_⟩
        by_cases hjn : j = n
        · rw [hjn]; exact le_refl _
        · have h3 := mul_le_right (hp j (by omega)) (le_of_lt h2)
          have h4 := mul_le_right (le_of_lt hpn) (hm j (by omega))
          apply le_of_mul_le hpi
          have e1 : p i * (q n * p j) = q n * p i * p j := by clear h1 h2 h3 h4; grind +ring
          have e2 : p i * (q j * p n) = q j * p i * p n := by clear h1 h2 h3 h4; grind +ring
          have e3 : q i * p n * p j = q i * p j * p n := by clear h1 h2 h3 h4; grind +ring
          rw [e1, e2]
          rw [e3] at h3
          exact le_trans h3 h4
    · obtain ⟨i, hi, hpi⟩ := h
      have hin : i = n := by
        rcases Nat.lt_or_ge i n with h2 | h2
        · exact absurd ⟨i, h2, hpi⟩ h1
        · omega
      subst hin
      refine ⟨i, by omega, hpi, fun j hj => ?_⟩
      by_cases hji : j = i
      · rw [hji]; exact le_refl _
      · have h3 : p j = 0 := by
          rcases (Geordnet.kleiner_gleich _ _).1 (hp j (by omega)) with h3 | h3
          · exact absurd ⟨j, by omega, h3⟩ h1
          · exact h3.symm
        rw [h3, hz]
        exact mul_nonneg (hq j (by omega)) (le_of_lt hpi)

/-! ## Satz 1, Schritt 1: gleichmäßig genügt -/

/-- Die Vorzahlen c_j für j ≠ i; an der Stelle i steht null. -/
def ohne (i : Nat) (c : Nat → K) : Nat → K := fun j => if j = i then 0 else c j

omit [Geordnet K] in
/-- Σ über j ≠ i ist die ganze Summe ohne das Glied i. -/
theorem summe_ohne (n : Nat) (i : Nat) (hi : i < n) (c : Nat → K) :
    summe n (ohne i c) = summe n c - c i := by
  have h1 := summe_eines n i (fun j => if j = i then c i else 0) hi (fun j _ h => if_neg h)
  have h2 : summe n c = summe n (fun j => ohne i c j + if j = i then c i else 0) :=
    summe_gleich n _ _ (fun j _ => by
      by_cases h : j = i
      · subst h; simp only [ohne, if_true]; grind +ring
      · simp only [ohne, if_neg h]; grind +ring)
  rw [h2, summe_plus, h1]
  simp only [if_true]
  grind +ring

omit [Geordnet K] in
/-- An der Stelle k bleibt von Σ_{j≠i} c_j e_j nur c_k übrig, und nichts bei k = i. -/
theorem summe_ecken (n : Nat) (i k : Nat) (hk : k < n) (c : Nat → K) :
    summe n (fun j => ohne i c j * eins j k) = ohne i c k := by
  rw [summe_eines n k _ hk (fun j _ h => by
    simp only [eins, if_neg (fun h' : k = j => h h'.symm)]; exact CommRing.mul_zero _)]
  simp only [eins, if_true]
  exact CommRing.mul_one _

/-- Satz 1, Schritt 1, für jede Zahl n von Ausgängen: Der Ausgang i hat genau dann den kleinsten
    Quotienten, wenn q in dem Teilkörper liegt, bei dem die Ecke e_i durch p ersetzt ist, wenn also
    q = t·p + Σ_{j≠i} c_j·e_j ist mit Vorzahlen t, c_j ≥ 0, die zusammen 1 geben. -/
theorem Satz1_Stueck (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (n : Nat) (p q : Nat → K)
    (hp : Anteile n p) (hq : Anteile n q) (i : Nat) (hi : i < n) (h0 : 0 < p i) :
    Kleinster n q p i ↔ ∃ (t : K) (c : Nat → K), 0 ≤ t ∧ (∀ j, j < n → 0 ≤ c j) ∧
      t + summe n (ohne i c) = 1 ∧
      ∀ k, k < n → q k = t * p k + summe n (fun j => ohne i c j * eins j k) := by
  constructor
  · rintro ⟨_, hm⟩
    obtain ⟨u, hu, hu0⟩ := kehrwert hK e h0
    -- t = q_i/p_i und c_j = q_j − t·p_j
    have ht : q i * u * p i = q i := by
      have : q i * u * p i = q i * (p i * u) := by clear hu hm; grind +ring
      rw [this, hu, CommRing.mul_one]
    refine ⟨q i * u, fun j => q j - q i * u * p j, mul_nonneg (hq.nonneg i hi) (le_of_lt hu0),
      fun j hj => ?_, ?_, fun k hk => ?_⟩
    · apply sub_nonneg.2
      apply le_of_mul_le h0
      have e1 : p i * (q i * u * p j) = q i * u * p i * p j := by clear hu hm ht; grind +ring
      rw [e1, ht, CommRing.mul_comm (p i)]
      exact hm j hj
    · rw [summe_ohne n i hi, summe_minus, summe_mal, hp.eins, hq.eins, ht]
      clear hu hm ht; grind +ring
    · rw [summe_ecken n i k hk]
      by_cases hki : k = i
      · subst hki; simp only [ohne, if_true]; rw [ht, CommRing.add_zero]
      · simp only [ohne, if_neg hki]; clear hu hm ht; grind +ring
  · rintro ⟨t, c, _, hc, _, hk⟩
    refine ⟨h0, fun j hj => ?_⟩
    have h1 := hk i hi
    have h2 := hk j hj
    rw [summe_ecken n i i hi] at h1
    rw [summe_ecken n i j hj] at h2
    have h3 : 0 ≤ ohne i c j := by
      unfold ohne; split
      · exact le_refl 0
      · exact hc j hj
    simp only [ohne, if_true] at h1
    rw [h1, h2]
    refine le_aus (ohne i c j * p i) (mul_nonneg h3 (le_of_lt h0)) ?_
    generalize ohne i c j = x
    clear h1 h2 h3; grind +ring

end

section
variable {α : Type} [CommRing α]

/-- Die Matrix mit den Spalten e_0, …, e_{n−1}, in der die Spalte e_i durch p ersetzt ist. -/
def ersetzt (i : Nat) (p : Nat → α) : Mat α := fun k j => if j = i then p k else eins k j

omit [CommRing α] in
/-- Die Zeilenliste einer Matrix zerfällt an jeder Stelle. -/
theorem zeilen_teilen (A : Mat α) (k a b : Nat) :
    zeilen A k (a + b) = zeilen A k a ++ zeilen A (k + a) b := by
  induction a generalizing k with
  | zero => simp only [Nat.zero_add, zeilen, List.nil_append, Nat.add_zero]
  | succ a ih =>
    rw [show a + 1 + b = (a + b) + 1 by omega]
    simp only [zeilen, List.cons_append]
    rw [ih, show k + 1 + a = k + (a + 1) by omega]

/-- Satz 1, Schritt 1, der Rauminhalt: Ersetzt man unter den Ecken e_0, …, e_{n−1} die Ecke e_i durch p,
    so ist die Determinante p_i, für jede Größe n und in jedem kommutativen Ring. Dass sich der
    Rauminhalt mit der Determinante ändert, ist bekannt und hier vorausgesetzt. -/
theorem Satz1_Determinante (n : Nat) (p : Nat → α) (i : Nat) (hi : i < n) :
    Det n (ersetzt i p) = p i := by
  have hd := det_wechselnd (α := α) n 0
  obtain ⟨m, rfl⟩ : ∃ m, n = i + (m + 1) := ⟨n - i - 1, by omega⟩
  -- außerhalb der Zeile i unterscheiden sich beide Matrizen nur in der Spalte i
  have gl : ∀ k j, ¬ k = i → rest i (ersetzt i p k) j = rest i (eins k) j := by
    intro k j hk
    unfold rest ersetzt
    split
    · rfl
    · next h => simp only [if_neg h]
  have map : ∀ k a, (k + a ≤ i ∨ i < k) → (zeilen (ersetzt i p) k a).map (rest i) =
      (zeilen eins k a).map (rest i) := by
    intro k a
    induction a generalizing k with
    | zero => intro _; rfl
    | succ a ih =>
      intro h
      simp only [zeilen, List.map_cons]
      rw [ih (k + 1) (by omega), show rest i (ersetzt i p k) = rest i (eins k) from
        funext (fun j => gl k j (by omega))]
  have zi : ersetzt i p i = fun j => p i * eins i j := by
    funext j
    by_cases h : j = i
    · simp only [ersetzt, eins, if_pos h]; exact (CommRing.mul_one _).symm
    · simp only [ersetzt, eins, if_neg h]; exact (CommRing.mul_zero _).symm
  have h1 := Det_eins (α := α) (i + (m + 1))
  unfold Det at h1 ⊢
  rw [zeilen_teilen, zeilen] at h1 ⊢
  rw [Nat.zero_add] at h1 ⊢
  rw [zi, hd.mal, hd.nach_vorn]
  rw [hd.nach_vorn] at h1
  have h2 := hd.hinter_eins i [] (zeilen (ersetzt i p) 0 i ++ zeilen (ersetzt i p) (i + 1) m)
  have h3 := hd.hinter_eins i [] (zeilen eins 0 i ++ zeilen eins (i + 1) m)
  simp only [List.nil_append, List.map_append] at h2 h3
  rw [map 0 i (by omega), map (i + 1) m (by omega)] at h2
  rw [h2, ← h3, FfgftPilot.Determinante.zeilen_laenge]
  rw [FfgftPilot.Determinante.zeilen_laenge] at h1
  rw [h1, CommRing.mul_one]

end

section
variable {K : Type} [CommRing K] [Geordnet K]

/-! ## Läufe und ihre Anteile -/

/-- Viele Läufe einer Messung. L sind die Läufe, `hat A` heißt, dass die Aussage A über Läufe einen
    Anteil hat, und `anteil A` ist der Anteil der Läufe, in denen sie gilt. Verlangt ist nur: Anteile
    sind nicht negativ, alle Läufe zusammen sind 1, und bei zwei Aussagen, die nie zugleich gelten,
    addieren sich die Anteile. -/
structure Laeufe (L K : Type) [CommRing K] [Geordnet K] where
  hat : (L → Prop) → Prop
  anteil : (L → Prop) → K
  hat_alle : hat (fun _ => True)
  nicht : ∀ A, hat A → hat (fun l => ¬ A l)
  und : ∀ A B, hat A → hat B → hat (fun l => A l ∧ B l)
  nonneg : ∀ A, hat A → 0 ≤ anteil A
  alle : anteil (fun _ => True) = 1
  plus : ∀ A B, hat A → hat B → (∀ l, A l → ¬ B l) →
    anteil (fun l => A l ∨ B l) = anteil A + anteil B

/-- Ein Beispiel: n Läufe mit den Gewichten w_0, …, w_{n−1}, die zusammen 1 geben. -/
noncomputable def endlich (n : Nat) (w : Nat → K) (hw : Anteile n w) : Laeufe Nat K where
  hat _ := True
  hat_alle := trivial
  anteil A := open Classical in summe n (fun i => if A i then w i else 0)
  nicht _ _ := trivial
  und _ _ _ _ := trivial
  nonneg A _ := summe_nonneg n _ (fun i hi => by
    split
    · exact hw.nonneg i hi
    · exact le_refl 0)
  alle := by simp only [if_true]; exact hw.eins
  plus A B _ _ h := by
    rw [← summe_plus]
    refine summe_gleich n _ _ (fun i _ => ?_)
    by_cases h1 : A i
    · simp only [h1, h i h1, true_or, if_true, if_false, CommRing.add_zero]
    · by_cases h2 : B i
      · simp only [h1, h2, or_true, if_true, if_false, CommRing.zero_add]
      · simp only [h1, h2, or_false, if_false, CommRing.add_zero]

namespace Laeufe
variable {L : Type} (M : Laeufe L K)

omit [Geordnet K] in
/-- Aussagen, die für dieselben Läufe gelten, sind gleich. -/
theorem ext' {L : Type} {A B : L → Prop} (h : ∀ l, A l ↔ B l) : A = B := funext (fun l => propext (h l))

/-- Gilt B für dieselben Läufe wie A, so hat mit A auch B einen Anteil. -/
theorem hat_wie {A B : L → Prop} (h : ∀ l, A l ↔ B l) (hA : M.hat A) : M.hat B := ext' h ▸ hA

/-- Gilt B für dieselben Läufe wie A, so sind die Anteile gleich. -/
theorem wie {A B : L → Prop} (h : ∀ l, A l ↔ B l) : M.anteil A = M.anteil B := by rw [ext' h]

/-- Auch „A oder B“ hat einen Anteil. -/
theorem oder {A B : L → Prop} (hA : M.hat A) (hB : M.hat B) : M.hat (fun l => A l ∨ B l) := by
  refine M.hat_wie (fun l => ?_) (M.nicht _ (M.und _ _ (M.nicht _ hA) (M.nicht _ hB)))
  constructor
  · intro h1
    by_cases ha : A l
    · exact Or.inl ha
    · by_cases hb : B l
      · exact Or.inr hb
      · exact absurd ⟨ha, hb⟩ h1
  · rintro (h1 | h1) ⟨h2, h3⟩
    · exact h2 h1
    · exact h3 h1

/-- Was nie gilt, hat den Anteil null. -/
theorem nie {A : L → Prop} (hA : M.hat A) (h : ∀ l, ¬ A l) : M.anteil A = 0 := by
  have h1 := M.plus A A hA hA (fun l h1 => absurd h1 (h l))
  rw [ext' (B := A) (fun l => ⟨fun h => h.elim id id, Or.inl⟩)] at h1
  generalize M.anteil A = a at *
  grind +ring

/-- Was immer gilt, hat den Anteil 1. -/
theorem immer {A : L → Prop} (h : ∀ l, A l) : M.anteil A = 1 := by
  rw [ext' (A := A) (B := fun _ => True) (fun l => ⟨fun _ => trivial, fun _ => h l⟩)]
  exact M.alle

/-- Ein Anteil zerfällt in den Teil, in dem auch B gilt, und den Rest. -/
theorem teilen {A B : L → Prop} (hA : M.hat A) (hB : M.hat B) :
    M.anteil A = M.anteil (fun l => A l ∧ B l) + M.anteil (fun l => A l ∧ ¬ B l) := by
  rw [← M.plus _ _ (M.und _ _ hA hB) (M.und _ _ hA (M.nicht _ hB)) (fun l h1 h2 => h2.2 h1.2)]
  congr 1
  refine ext' (fun l => ⟨fun h => ?_, fun h => h.elim (·.1) (·.1)⟩)
  by_cases hb : B l
  · exact Or.inl ⟨h, hb⟩
  · exact Or.inr ⟨h, hb⟩

/-- „Nicht A“ hat den Anteil 1 − A. -/
theorem gegenteil {A : L → Prop} (hA : M.hat A) : M.anteil (fun l => ¬ A l) = 1 - M.anteil A := by
  have h1 := M.plus _ _ hA (M.nicht _ hA) (fun l h1 h2 => h2 h1)
  rw [M.immer (fun l => Classical.em (A l))] at h1
  generalize M.anteil A = a at *
  generalize M.anteil (fun l => ¬ A l) = b at *
  grind +ring

/-- Folgt B aus A, so ist der Anteil von A höchstens der von B. -/
theorem monoton {A B : L → Prop} (hA : M.hat A) (hB : M.hat B) (h : ∀ l, A l → B l) :
    M.anteil A ≤ M.anteil B := by
  have h1 := M.teilen hB hA
  rw [ext' (A := fun l => B l ∧ A l) (B := A) (fun l => ⟨(·.2), fun h' => ⟨h l h', h'⟩⟩)] at h1
  have h2 := M.nonneg _ (M.und _ _ hB (M.nicht _ hA))
  rw [h1]
  have h3 := add_le (le_refl (M.anteil A)) h2
  rwa [CommRing.add_zero] at h3

/-- Kein Anteil ist größer als 1. -/
theorem hoechstens_eins {A : L → Prop} (hA : M.hat A) : M.anteil A ≤ 1 := by
  have h1 := M.nonneg _ (M.nicht _ hA)
  rw [M.gegenteil hA] at h1
  exact sub_nonneg.1 h1

/-- „A oder B“ hat höchstens die Summe der Anteile. -/
theorem oder_le {A B : L → Prop} (hA : M.hat A) (hB : M.hat B) :
    M.anteil (fun l => A l ∨ B l) ≤ M.anteil A + M.anteil B := by
  have h1 := M.plus _ _ hA (M.und _ _ hB (M.nicht _ hA)) (fun l h1 h2 => h2.2 h1)
  have h2 : M.anteil (fun l => A l ∨ (B l ∧ ¬ A l)) = M.anteil (fun l => A l ∨ B l) := by
    refine M.wie (fun l => ⟨fun h => h.imp id (·.1), fun h => ?_⟩)
    by_cases ha : A l
    · exact Or.inl ha
    · exact Or.inr ⟨h.resolve_left ha, ha⟩
  rw [← h2, h1]
  exact add_le (le_refl _) (M.monoton (M.und _ _ hB (M.nicht _ hA)) hB (fun l h => h.1))

/-- Zeigt X in den Läufen mit A einen der Werte 0, …, n − 1, so ist der Anteil von A die Summe über
    diese Werte. -/
theorem zerlegen {A : L → Prop} (hA : M.hat A) (X : L → Nat) (n : Nat)
    (hX : ∀ i, i < n → M.hat (fun l => X l = i)) (h : ∀ l, A l → X l < n) :
    summe n (fun i => M.anteil (fun l => A l ∧ X l = i)) = M.anteil A := by
  have key : ∀ m, m ≤ n → M.hat (fun l => A l ∧ X l < m) ∧
      summe m (fun i => M.anteil (fun l => A l ∧ X l = i)) =
        M.anteil (fun l => A l ∧ X l < m) := by
    intro m
    induction m with
    | zero =>
      intro _
      have h0 : M.hat (fun l => A l ∧ X l < 0) :=
        M.hat_wie (fun l => ⟨fun h => absurd h.1 h.2, fun h => absurd h.2 (Nat.not_lt_zero _)⟩)
          (M.und _ _ hA (M.nicht _ hA))
      exact ⟨h0, (M.nie h0 (fun l h => Nat.not_lt_zero _ h.2)).symm⟩
    | succ m ih =>
      intro hm
      obtain ⟨h1, h2⟩ := ih (by omega)
      have h3 := M.und _ _ hA (hX m (by omega))
      have e : (fun l => (A l ∧ X l < m) ∨ (A l ∧ X l = m)) = fun l => A l ∧ X l < m + 1 :=
        ext' (fun l => by
          constructor
          · rintro (⟨h, h'⟩ | ⟨h, h'⟩) <;> exact ⟨h, by omega⟩
          · rintro ⟨h, h'⟩
            rcases Nat.lt_or_ge (X l) m with h'' | h''
            · exact Or.inl ⟨h, h''⟩
            · exact Or.inr ⟨h, by omega⟩)
      refine ⟨e ▸ M.oder h1 h3, ?_⟩
      show summe m _ + _ = _
      rw [h2, ← M.plus _ _ h1 h3 (fun l h h' => by have := h.2; have := h'.2; omega), e]
  rw [(key n (Nat.le_refl n)).2]
  congr 1
  exact ext' (fun l => ⟨(·.1), fun h' => ⟨h', h l h'⟩⟩)

/-- Dass wenigstens eine von n Aussagen gilt, hat höchstens die Summe ihrer Anteile. -/
theorem eine_von (n : Nat) (E : Nat → L → Prop)
    (hE : ∀ i, i < n → M.hat (E i)) : M.hat (fun l => ∃ i, i < n ∧ E i l) ∧
      M.anteil (fun l => ∃ i, i < n ∧ E i l) ≤ summe n (fun i => M.anteil (E i)) := by
  induction n with
  | zero =>
    have h1 : M.hat (fun l => ∃ i, i < 0 ∧ E i l) :=
      M.hat_wie (fun l => ⟨fun h => absurd trivial h, fun ⟨i, h, _⟩ => absurd h (Nat.not_lt_zero i)⟩)
        (M.nicht _ M.hat_alle)
    refine ⟨h1, ?_⟩
    rw [M.nie h1 (fun l ⟨i, h, _⟩ => Nat.not_lt_zero i h)]
    exact le_refl 0
  | succ n ih =>
    obtain ⟨h1, h2⟩ := ih (fun i hi => hE i (by omega))
    have h3 := hE n (by omega)
    have e : ∀ l, ((∃ i, i < n ∧ E i l) ∨ E n l) ↔ ∃ i, i < n + 1 ∧ E i l := by
      intro l
      constructor
      · rintro (⟨i, hi, h⟩ | h)
        · exact ⟨i, by omega, h⟩
        · exact ⟨n, by omega, h⟩
      · rintro ⟨i, hi, h⟩
        by_cases hin : i = n
        · exact Or.inr (hin ▸ h)
        · exact Or.inl ⟨i, by omega, h⟩
    refine ⟨M.hat_wie e (M.oder h1 h3), ?_⟩
    rw [← M.wie e]
    exact le_trans (M.oder_le h1 h3) (add_le h2 (le_refl _))

/-- Zeigt X in jedem Lauf einen der Werte 0, …, n − 1, und hängt die Aussage B davon ab, welcher es ist,
    so zerfällt ihr Anteil in die Summe über diese Werte. -/
theorem stueckweise (X : L → Nat) (n : Nat)
    (B : Nat → L → Prop) (hX : ∀ i, i < n → M.hat (fun l => X l = i)) (hB : ∀ i, i < n → M.hat (B i))
    (h : ∀ l, X l < n) (h0 : 0 < n) : M.hat (fun l => B (X l) l) ∧
      M.anteil (fun l => B (X l) l) = summe n (fun i => M.anteil (fun l => X l = i ∧ B i l)) := by
  have key : ∀ m, m ≤ n → M.hat (fun l => X l < m ∧ B (X l) l) ∧
      M.anteil (fun l => X l < m ∧ B (X l) l) =
        summe m (fun i => M.anteil (fun l => X l = i ∧ B i l)) := by
    intro m
    induction m with
    | zero =>
      intro _
      have h1 : M.hat (fun l => X l < 0 ∧ B (X l) l) :=
        M.hat_wie (fun l => ⟨fun h => absurd h.1 h.2, fun h => absurd h.1 (Nat.not_lt_zero _)⟩)
          (M.und _ _ (hX 0 h0) (M.nicht _ (hX 0 h0)))
      exact ⟨h1, M.nie h1 (fun l h => Nat.not_lt_zero _ h.1)⟩
    | succ m ih =>
      intro hm
      obtain ⟨h1, h2⟩ := ih (by omega)
      have h3 := M.und _ _ (hX m (by omega)) (hB m (by omega))
      have e : ∀ l, (X l < m ∧ B (X l) l) ∨ (X l = m ∧ B m l) ↔ X l < m + 1 ∧ B (X l) l := by
        intro l
        constructor
        · rintro (⟨h, h'⟩ | ⟨h, h'⟩)
          · exact ⟨by omega, h'⟩
          · exact ⟨by omega, h.symm ▸ h'⟩
        · rintro ⟨h, h'⟩
          rcases Nat.lt_or_ge (X l) m with h'' | h''
          · exact Or.inl ⟨h'', h'⟩
          · have : X l = m := by omega
            exact Or.inr ⟨this, this ▸ h'⟩
      refine ⟨M.hat_wie e (M.oder h1 h3), ?_⟩
      rw [← M.wie e, M.plus _ _ h1 h3 (fun l h h' => by have := h.1; have := h'.1; omega), h2]
      rfl
  obtain ⟨h1, h2⟩ := key n (Nat.le_refl n)
  exact ⟨M.hat_wie (fun l => ⟨(·.2), fun h' => ⟨h l, h'⟩⟩) h1,
    (M.wie (fun l => ⟨fun h' => ⟨h l, h'⟩, (·.2)⟩)).trans h2⟩

end Laeufe

/-! ## Satz 1 für zwei Ausgänge, beide Richtungen -/

/-- Eine Lage x von 0 bis 1 ist gleichmäßig verteilt: Auf jedes Stück von u bis v entfällt der Anteil
    v − u der Läufe. -/
def Gleichmaessig {L : Type} (M : Laeufe L K) (x : L → K) : Prop :=
  ∀ u v, 0 ≤ u → u ≤ v → v ≤ 1 → M.anteil (fun l => u ≤ x l ∧ x l < v) = v - u

/-- Satz 1 für zwei Ausgänge, vollständig. x ist der innere Anteil des Geräts am ersten Ausgang, von 0
    bis 1, am zweiten also 1 − x; das Teilchen hat die Anteile p und 1 − p. Nach der Regel kommt der
    erste Ausgang, wenn x/p < (1 − x)/(1 − p) ist, sonst der zweite. Beide Ausgänge kommen genau dann
    bei jedem Zustand in den Anteilen p und 1 − p, wenn die Lage x gleichmäßig verteilt ist. -/
theorem Satz1_zwei {L : Type} (M : Laeufe L K) (x : L → K) (hx : ∀ l, 0 ≤ x l)
    (hat : ∀ p, M.hat (fun l => x l < p)) :
    (∀ p, 0 ≤ p → p ≤ 1 → M.anteil (fun l => x l * (1 - p) < (1 - x l) * p) = p ∧
      M.anteil (fun l => ¬ x l * (1 - p) < (1 - x l) * p) = 1 - p) ↔ Gleichmaessig M x := by
  -- die Regel ist x < p
  have regel : ∀ p, (fun l => x l * (1 - p) < (1 - x l) * p) = fun l => x l < p := by
    intro p
    refine Laeufe.ext' (fun l => ?_)
    have e1 : (1 - x l) * p - x l * (1 - p) = p - x l := by grind +ring
    rw [← sub_pos, e1, sub_pos]
  constructor
  · intro h u v hu huv hv
    have h1 := (h u hu (le_trans huv hv)).1
    have h2 := (h v (le_trans hu huv) hv).1
    rw [regel] at h1 h2
    have h3 := M.teilen (hat v) (hat u)
    rw [Laeufe.ext' (A := fun l => x l < v ∧ x l < u) (B := fun l => x l < u)
      (fun l => ⟨(·.2), fun h' => ⟨lt_of_lt_of_le h' huv, h'⟩⟩), h1, h2,
      Laeufe.ext' (A := fun l => x l < v ∧ ¬ x l < u) (B := fun l => u ≤ x l ∧ x l < v)
      (fun l => ⟨fun h' => ⟨le_of_not_lt h'.2, h'.1⟩, fun h' => ⟨h'.2, not_lt_of_le h'.1⟩⟩)] at h3
    generalize M.anteil (fun l => u ≤ x l ∧ x l < v) = a at *
    rw [h3]; grind +ring
  · intro h p hp0 hp1
    have h1 := h 0 p (le_refl 0) hp0 hp1
    rw [Laeufe.ext' (A := fun l => 0 ≤ x l ∧ x l < p) (B := fun l => x l < p)
      (fun l => ⟨(·.2), fun h' => ⟨hx l, h'⟩⟩)] at h1
    have h2 : M.anteil (fun l => x l < p) = p := by rw [h1]; grind +ring
    have h3 := M.gegenteil (hat p)
    rw [regel]
    have h4 : (fun l => ¬ x l * (1 - p) < (1 - x l) * p) = fun l => ¬ x l < p := by
      have := regel p
      funext l
      rw [congrFun this l]
    rw [h4, h3, h2]
    exact ⟨rfl, rfl⟩

end

/-! ## Gleichmäßig verteilte Lagen bei n Ausgängen -/

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Der Punkt q liegt in dem Teilkörper mit den Ecken v_0, …, v_{n−1}: Er ist eine Mischung der Ecken
    mit nicht negativen Vorzahlen, die zusammen 1 geben. Die Ecke v_j steht in der Spalte j von V. -/
def ImTeil (n : Nat) (V : Mat K) (q : Nat → K) : Prop :=
  ∃ c : Nat → K, (∀ j, j < n → 0 ≤ c j) ∧ summe n c = 1 ∧
    ∀ k, k < n → q k = summe n (fun j => c j * V k j)

/-- Gleichmäßig verteilt bei n Ausgängen: Auf jeden Teilkörper entfällt der Anteil der Läufe, der seinem
    Rauminhalt entspricht, das Ganze zu 1 gerechnet. Dass dieser Rauminhalt der Betrag der Determinante
    der Ecken ist, ist bekannt; hier steht deshalb gleich die Determinante. -/
def Gleichmaessig_n {L : Type} (M : Laeufe L K) (n : Nat) (q : L → Nat → K) : Prop :=
  ∀ V : Mat K, (∀ j, j < n → Anteile n (fun k => V k j)) →
    M.hat (fun l => ImTeil n V (q l)) ∧ M.anteil (fun l => ImTeil n V (q l)) = betrag (Det n V)

/-- Satz 1, Schritt 1, in dieser Sprache: Der Ausgang i hat genau dann den kleinsten Quotienten, wenn q
    in dem Teilkörper liegt, bei dem die Ecke e_i durch p ersetzt ist. -/
theorem Kleinster_ist_Teil (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (n : Nat) (p q : Nat → K)
    (hp : Anteile n p) (hq : Anteile n q) (i : Nat) (hi : i < n) (h0 : 0 < p i) :
    Kleinster n q p i ↔ ImTeil n (ersetzt i p) q := by
  -- die Vorzahl t bei der Ecke p und c_j bei den Ecken e_j
  have glied : ∀ (c : Nat → K) (k : Nat), summe n (fun j => c j * ersetzt i p k j) =
      c i * p k + summe n (fun j => ohne i c j * eins j k) := by
    intro c k
    have h1 : summe n (fun j => c j * ersetzt i p k j) =
        summe n (fun j => (if j = i then c i * p k else 0) + ohne i c j * eins j k) :=
      summe_gleich n _ _ (fun j _ => by
        by_cases hj : j = i
        · subst hj
          simp only [ersetzt, ohne, if_true, CommRing.zero_mul, CommRing.add_zero]
        · simp only [ersetzt, ohne, if_neg hj, CommRing.zero_add]
          by_cases hk : j = k
          · subst hk; simp only [eins, if_true]
          · simp only [eins, if_neg hk, if_neg (fun h : k = j => hk h.symm)])
    rw [h1, summe_plus, summe_eines n i _ hi (fun j _ hj => if_neg hj)]
    simp only [if_true]
  rw [Satz1_Stueck hK e n p q hp hq i hi h0]
  constructor
  · rintro ⟨t, c, ht, hc, h1, h2⟩
    have hoi : ohne i (fun j => if j = i then t else c j) = ohne i c := by
      funext j
      by_cases hj : j = i
      · simp only [ohne, if_pos hj]
      · simp only [ohne, if_neg hj]
    refine ⟨fun j => if j = i then t else c j, fun j hj => ?_, ?_, fun k hk => ?_⟩
    · simp only; split
      · exact ht
      · exact hc j hj
    · have h3 := summe_ohne n i hi (fun j => if j = i then t else c j)
      simp only [if_true, hoi] at h3
      rw [← h1, h3]
      generalize summe n (fun j => if j = i then t else c j) = x
      clear h1 h2 h3; grind +ring
    · rw [glied, hoi]
      simp only [if_true]
      exact h2 k hk
  · rintro ⟨c, hc, h1, h2⟩
    refine ⟨c i, c, hc i hi, hc, ?_, fun k hk => ?_⟩
    · rw [summe_ohne n i hi, h1]; clear h1 h2; grind +ring
    · rw [h2 k hk, glied]

/-- Die Ecken dieses Teilkörpers sind Aufteilungen der Eins. -/
theorem ersetzt_Ecken (n : Nat) (p : Nat → K) (hp : Anteile n p) (i : Nat) :
    ∀ j, j < n → Anteile n (fun k => ersetzt i p k j) := by
  intro j hj
  by_cases h : j = i
  · simp only [ersetzt, if_pos h]; exact hp
  · have h1 : (fun k => ersetzt i p k j) = eins j := by
      funext k
      simp only [ersetzt, if_neg h, eins]
      by_cases hk : j = k
      · subst hk; rfl
      · rw [if_neg hk, if_neg (fun h : k = j => hk h.symm)]
    rw [h1]; exact ecke_Anteile n j hj

/-- Sind die Glieder einzeln höchstens so groß und die Summen gleich, so sind alle Glieder gleich. -/
theorem summe_gleich_einzeln (n : Nat) (f g : Nat → K) (h : ∀ i, i < n → f i ≤ g i)
    (hs : summe n f = summe n g) : ∀ i, i < n → f i = g i := by
  intro i hi
  have h1 := summe_null_glied n (fun i => g i - f i) (fun i hi => sub_nonneg.2 (h i hi))
    (by rw [summe_minus, hs, CommRing.sub_self]) i hi
  exact (CommRing.sub_eq_zero_iff.1 h1).symm

/-- **Satz 1, „gleichmäßig genügt“, für jede Zahl n von Ausgängen**: Sind die inneren Anteile q des
    Geräts gleichmäßig verteilt und entscheidet es nach der Regel, so kommt bei jedem Zustand p jeder
    Ausgang i genau im Anteil p_i. Wie Gleichstände entschieden werden, ist gleichgültig. -/
theorem Satz1_genuegt {L : Type} (M : Laeufe L K) (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (n : Nat)
    (q : L → Nat → K) (hq : ∀ l, Anteile n (q l)) (G : Gleichmaessig_n M n q)
    (z : L → (Nat → K) → Nat)
    (regel : ∀ l p, Anteile n p → z l p < n ∧ Kleinster n (q l) p (z l p))
    (hat : ∀ p i, Anteile n p → M.hat (fun l => z l p = i)) (p : Nat → K) (hp : Anteile n p) :
    ∀ i, i < n → M.anteil (fun l => z l p = i) = p i := by
  refine summe_gleich_einzeln n _ _ (fun i hi => ?_) ?_
  · rcases (Geordnet.kleiner_gleich _ _).1 (hp.nonneg i hi) with h0 | h0
    · obtain ⟨g1, g2⟩ := G (ersetzt i p) (ersetzt_Ecken n p hp i)
      rw [Satz1_Determinante n p i hi, betrag_pos (hp.nonneg i hi)] at g2
      rw [← g2]
      refine M.monoton (hat p i hp) g1 (fun l hl => ?_)
      have h1 := (regel l p hp).2
      rw [hl] at h1
      exact (Kleinster_ist_Teil hK e n p (q l) hp (hq l) i hi h0).1 h1
    · rw [M.nie (hat p i hp) (fun l hl => by
        have h1 := (regel l p hp).2.1
        rw [hl, ← h0] at h1
        exact Geordnet.nicht_selbst 0 h1)]
      exact hp.nonneg i hi
  · rw [hp.eins, ← M.alle, ← M.zerlegen M.hat_alle (fun l => z l p) n (fun i _ => hat p i hp)
      (fun l _ => (regel l p hp).1)]
    exact summe_gleich n _ _ (fun i _ => M.wie (fun l => ⟨fun h => ⟨trivial, h⟩, (·.2)⟩))

end

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Mehr als null viele Einsen geben mindestens 1. -/
theorem zahl_ab_eins (n : Nat) (hn : 0 < n) : (1 : K) ≤ zahl n := by
  obtain ⟨k, rfl⟩ : ∃ j, n = j + 1 := ⟨n - 1, by omega⟩
  have := add_le (summe_nonneg k (fun _ => (1 : K)) (fun _ _ => one_nonneg)) (le_refl (1 : K))
  rwa [CommRing.zero_add] at this

/-- Satz 1, Schritt 2, für jede Zahl n von Ausgängen, soweit er ohne den Rauminhalt beliebiger Körper
    auskommt: Kommt jeder Ausgang bei jedem Zustand p im Anteil p_i, so entfällt auf jeden Teilkörper, bei
    dem eine Ecke e_i durch einen Punkt p ersetzt ist, genau sein Rauminhalt, das ist p_i. Damit liegen
    alle Anteile fest, mit denen die Quotienten q_j/q_i über beliebigen Schranken a_j = p_j/p_i liegen,
    und Gleichstände haben den Anteil null. Dass diese Zahlen die ganze Verteilung festlegen, ist bekannt
    und nicht Teil des Satzes. -/
theorem Satz1_noetig {L : Type} (M : Laeufe L K) (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (n : Nat)
    (q : L → Nat → K) (hq : ∀ l, Anteile n (q l)) (z : L → (Nat → K) → Nat)
    (regel : ∀ l p, Anteile n p → z l p < n ∧ Kleinster n (q l) p (z l p))
    (hat : ∀ p i, Anteile n p → M.hat (fun l => z l p = i))
    (hatT : ∀ p i, Anteile n p → M.hat (fun l => Kleinster n (q l) p i))
    (H : ∀ p i, Anteile n p → i < n → M.anteil (fun l => z l p = i) = p i) (p : Nat → K)
    (hp : Anteile n p) (i : Nat) (hi : i < n) (h0 : 0 < p i) :
    M.anteil (fun l => Kleinster n (q l) p i) = p i ∧
      M.anteil (fun l => ImTeil n (ersetzt i p) (q l)) = betrag (Det n (ersetzt i p)) := by
  have key : M.anteil (fun l => Kleinster n (q l) p i) = p i := by
    have unten : p i ≤ M.anteil (fun l => Kleinster n (q l) p i) := by
      rw [← H p i hp hi]
      exact M.monoton (hat p i hp) (hatT p i hp) (fun l hl => by
        have := (regel l p hp).2; rwa [hl] at this)
    refine le_antisymm ?_ unten
    rcases le_or_lt (M.anteil (fun l => Kleinster n (q l) p i)) (p i) with h | h
    · exact h
    · -- g ist der angebliche Überschuss; η = g/4 und δ = g/(4n²)
      exfalso
      have hg := sub_pos.2 h
      have hg1 : M.anteil (fun l => Kleinster n (q l) p i) - p i ≤ 1 := by
        refine le_aus _ (add_nonneg (sub_nonneg.2 (M.hoechstens_eins (hatT p i hp))) (le_of_lt h0)) ?_
        clear h hg unten; grind +ring
      generalize hG : M.anteil (fun l => Kleinster n (q l) p i) - p i = g at *
      have hn : 0 < n := by omega
      have z1 := zahl_ab_eins (K := K) n hn
      have z0 := lt_of_lt_of_le (one_pos e) z1
      obtain ⟨r, hr, hr0⟩ := kehrwert hK e (zahl_pos (K := K) e 4 (by decide))
      obtain ⟨u, hu, hu0⟩ := kehrwert hK e (Geordnet.mal _ _ z0 z0)
      have hr' : (4 : K) * r = 1 := hr
      have hη0 : 0 < g * r := Geordnet.mal _ _ hg hr0
      have hr1 : r ≤ 1 := by
        rw [← hr']
        exact le_aus _ (mul_nonneg (zahl_nonneg 3) (le_of_lt hr0)) (by
          show _ = (3 : K) * r; clear hr hr' hu h hg hg1 unten hG; grind +ring)
      have hη1 : g * r ≤ 1 := by
        have := mul_le (le_of_lt hg) hg1 (le_of_lt hr0) hr1
        rwa [CommRing.mul_one] at this
      have hδ0 : 0 < g * r * u := Geordnet.mal _ _ hη0 hu0
      -- der Zustand p' = (1 − η)p + η·e_i
      have hp' : Anteile n (fun j => (1 - g * r) * p j + g * r * eins i j) := by
        have he := ecke_Anteile (K := K) n i hi
        refine ⟨fun j hj => add_nonneg (mul_nonneg (sub_nonneg.2 hη1) (hp.nonneg j hj))
          (mul_nonneg (le_of_lt hη0) (he.nonneg j hj)), ?_, fun j hj => ?_⟩
        · rw [summe_plus, summe_mal, summe_mal, hp.eins, he.eins]
          clear hr hr' hu h hg hg1 unten hG; grind +ring
        · rw [hp.sonst j hj, he.sonst j hj, CommRing.mul_zero, CommRing.mul_zero, CommRing.add_zero]
      -- die Zustände s_c: überall δ, bei c der ganze Rest t
      have hnδ : zahl n * (g * r * u) ≤ 1 := by
        have h1 := mul_le_right (mul_nonneg (le_of_lt z0) (le_of_lt hδ0)) z1
        rw [CommRing.one_mul] at h1
        refine le_trans h1 ?_
        have h2 : zahl n * (zahl n * (g * r * u)) = g * r * (zahl n * zahl n * u) := by
          clear hr hr' hu h hg hg1 unten hG h1; grind +ring
        rw [h2, hu, CommRing.mul_one]; exact hη1
      have hs : ∀ c, c < n → Anteile n (fun j => if j < n then
          g * r * u + (if j = c then 1 - zahl n * (g * r * u) else 0) else 0) := by
        intro c hc
        refine ⟨fun j hj => ?_, ?_, fun j hj => if_neg (by omega)⟩
        · simp only [if_pos hj]
          refine add_nonneg (le_of_lt hδ0) ?_
          split
          · exact sub_nonneg.2 hnδ
          · exact le_refl 0
        · rw [summe_gleich n _ (fun j => g * r * u + (if j = c then 1 - zahl n * (g * r * u) else 0))
            (fun j hj => if_pos hj), summe_plus, summe_fest,
            summe_eines n c _ hc (fun j _ hj => if_neg hj)]
          simp only [if_true]
          clear hr hr' hu h hg hg1 unten hG hnδ; grind +ring
      have schlecht := M.eine_von n (fun c l => ¬ z l (fun j => if j < n then
          g * r * u + (if j = c then 1 - zahl n * (g * r * u) else 0) else 0) = c)
        (fun c hc => M.nicht _ (hat _ c (hs c hc)))
      have hsum : M.anteil (fun l => ∃ c, c < n ∧ ¬ z l (fun j => if j < n then
          g * r * u + (if j = c then 1 - zahl n * (g * r * u) else 0) else 0) = c) ≤ g * r := by
        refine le_trans schlecht.2 (le_trans (summe_le n _ (fun _ => zahl n * (g * r * u))
          (fun c hc => ?_)) ?_)
        · rw [M.gegenteil (hat _ c (hs c hc)), H _ c (hs c hc) hc]
          simp only [if_pos hc, if_true]
          refine le_aus (g * r * u) (le_of_lt hδ0) ?_
          clear hr hr' hu h hg hg1 unten hG hnδ; grind +ring
        · rw [summe_fest]
          have h2 : zahl n * (zahl n * (g * r * u)) = g * r * (zahl n * zahl n * u) := by
            clear hr hr' hu h hg hg1 unten hG hnδ; grind +ring
          rw [h2, hu, CommRing.mul_one]; exact le_refl _
      -- jeder Lauf des Teilkörpers zeigt bei p' den Ausgang i oder ist einer der schlechten
      have h1 := M.monoton (hatT p i hp) (M.oder (hat _ i hp') schlecht.1) (fun l hl => by
        by_cases hb : ∃ c, c < n ∧ ¬ z l (fun j => if j < n then
            g * r * u + (if j = c then 1 - zahl n * (g * r * u) else 0) else 0) = c
        · exact Or.inr hb
        · refine Or.inl ?_
          by_cases hj : z l (fun j => (1 - g * r) * p j + g * r * eins i j) = i
          · exact hj
          · exfalso
            obtain ⟨hjn, hj0, hjm⟩ := regel l _ hp'
            generalize z l (fun j => (1 - g * r) * p j + g * r * eins i j) = j at *
            have he : (eins i j : K) = 0 := if_neg hj
            have he' : (eins i i : K) = 1 := if_pos rfl
            simp only [he, CommRing.mul_zero, CommRing.add_zero] at hj0 hjm
            have h3 := hjm i hi
            rw [he', CommRing.mul_one] at h3
            have h4 := mul_le_left (sub_nonneg.2 hη1) (hl.2 j hjn)
            have qj := (hq l).nonneg j hjn
            have qi := (hq l).nonneg i hi
            -- q_j·η ≤ 0, also q_j = 0 und dann q_i = 0
            have h5 : q l j * (g * r) ≤ 0 := by
              refine le_aus _ (add_nonneg (sub_nonneg.2 h3) (sub_nonneg.2 h4)) ?_
              clear hr hr' hu h hg hg1 unten hG hnδ h3 h4; grind +ring
            have h6 : q l j = 0 := le_antisymm (le_of_mul_le hη0 (by
              rw [CommRing.mul_zero, CommRing.mul_comm]; exact h5)) qj
            have h7 : 0 < p j := by
              rcases (Geordnet.kleiner_gleich _ _).1 (hp.nonneg j hjn) with h8 | h8
              · exact h8
              · rw [← h8, CommRing.mul_zero] at hj0
                exact absurd hj0 (Geordnet.nicht_selbst 0)
            have h8 := hl.2 j hjn
            rw [h6, CommRing.zero_mul] at h8
            have h9 : q l i = 0 := le_antisymm (le_of_mul_le h7 (by
              rw [CommRing.mul_zero, CommRing.mul_comm]; exact h8)) qi
            -- dann sind alle inneren Anteile null
            have h10 : ∀ c, c < n → q l c = 0 := by
              intro c hc
              have hz : z l (fun j => if j < n then
                  g * r * u + (if j = c then 1 - zahl n * (g * r * u) else 0) else 0) = c := by
                by_cases hz : z l (fun j => if j < n then
                    g * r * u + (if j = c then 1 - zahl n * (g * r * u) else 0) else 0) = c
                · exact hz
                · exact absurd ⟨c, hc, hz⟩ hb
              have h11 := (regel l _ (hs c hc)).2.2 i hi
              rw [hz, h9, CommRing.zero_mul] at h11
              have h12 : 0 < (fun j => if j < n then
                  g * r * u + (if j = c then 1 - zahl n * (g * r * u) else 0) else 0) i := by
                simp only [if_pos hi]
                have h13 := add_le (le_refl (g * r * u)) (c := 0)
                  (d := if i = c then 1 - zahl n * (g * r * u) else 0) (by
                    split
                    · exact sub_nonneg.2 hnδ
                    · exact le_refl 0)
                rw [CommRing.add_zero] at h13
                exact lt_of_lt_of_le hδ0 h13
              exact le_antisymm (le_of_mul_le h12 (by
                rw [CommRing.mul_zero, CommRing.mul_comm]; exact h11)) ((hq l).nonneg c hc)
            have h11 := (hq l).eins
            rw [summe_gleich n _ (fun _ => 0) h10, summe_null] at h11
            exact e h11.symm)
      have h2 := le_trans h1 (le_trans (M.oder_le (hat _ i hp') schlecht.1) (add_le (le_refl _) hsum))
      rw [H _ i hp' hi] at h2
      simp only [show (eins i i : K) = 1 from if_pos rfl, CommRing.mul_one] at h2
      -- p_i + g ≤ p_i + g/2 widerspricht g > 0
      have h3 : M.anteil (fun l => Kleinster n (q l) p i) = p i + g := by
        rw [← hG]; generalize M.anteil (fun l => Kleinster n (q l) p i) = a
        clear hr hr' hu h hg hg1 unten hG hnδ h1 h2; grind +ring
      rw [h3] at h2
      have h4 := add_nonneg (sub_nonneg.2 h2) (mul_nonneg (le_of_lt hη0) (le_of_lt h0))
      have h5 : (1 - g * r) * p i + g * r + g * r - (p i + g) + g * r * p i = -(g * (2 * r)) := by
        have h6 : g = g * (4 * r) := by rw [hr', CommRing.mul_one]
        have h7 : (1 - g * r) * p i + g * r + g * r - (p i + g) + g * r * p i = g * (2 * r) - g := by
          clear hr hr' hu h hg hg1 unten hG hnδ h1 h2 h3 h4 h6; grind +ring
        rw [h7]
        have h8 : g * (2 * r) - g * (4 * r) = -(g * (2 * r)) := by
          clear hr hr' hu h hg hg1 unten hG hnδ h1 h2 h3 h4 h6 h7; grind +ring
        rw [← h8, ← h6]
      rw [h5] at h4
      have h6 : 0 < g * (2 * r) := Geordnet.mal _ _ hg (Geordnet.mal _ _ (zahl_pos e 2 (by decide)) hr0)
      have h7 := add_le h4 (le_refl (g * (2 * r)))
      rw [CommRing.zero_add, CommRing.neg_add_cancel] at h7
      exact absurd h6 (not_lt_of_le h7)
  refine ⟨key, ?_⟩
  rw [Satz1_Determinante n p i hi, betrag_pos (hp.nonneg i hi), ← key]
  exact M.wie (fun l => (Kleinster_ist_Teil hK e n p (q l) hp (hq l) i hi h0).symm)

end

/-! ## Satz 2: jede Zusammenstellung kommt so oft, wie es ihr Feld in der Tafel sagt

  Die Teilchen sind numeriert, das Teilchen m hat die Ausgänge 0, …, d m − 1. Eine Zusammenstellung k
  sagt für jedes Teilchen, welcher Ausgang kam; die Tafel p gibt zu jeder Zusammenstellung ihr Feld. -/

section
variable {α : Type} [CommRing α]

/-- P 0 · f 0 · f 1 ⋯ f (n − 1). -/
def kette (f : Nat → α) (anfang : α) : Nat → α
  | 0 => anfang
  | n + 1 => kette f anfang n * f n

/-- Gleichung (426kette) für beliebig viele Teilchen: P m ist der Anteil, der zu den ersten m
    Ausgängen zusammen gehört, und u m sein Kehrwert. Im Produkt der Quotienten P(m+1)/P(m) kürzt sich
    alles bis auf den Anteil aller n Ausgänge; am Anfang steht P 0 = 1. -/
theorem Satz2_Kette (P u : Nat → α) (n : Nat) (h : ∀ m, m < n → P m * u m = 1) (h0 : P 0 = 1) :
    kette (fun m => P (m + 1) * u m) 1 n = P n := by
  induction n with
  | zero => exact h0.symm
  | succ n ih =>
    show kette _ 1 n * (P (n + 1) * u n) = P (n + 1)
    rw [ih (fun m hm => h m (by omega))]
    have h1 := h n (by omega)
    have e1 : P n * (P (n + 1) * u n) = P (n + 1) * (P n * u n) := by clear h1 h h0 ih; grind +ring
    rw [e1, h1, CommRing.mul_one]

/-- Die Zusammenstellung k, in der das Teilchen m den Ausgang a hat. -/
def setze (k : Nat → Nat) (m a : Nat) : Nat → Nat := fun x => if x = m then a else k x

/-- Der Anteil, der zu den Ausgängen der schon fertigen Teilchen in k gehört: Über alle Ausgänge der
    noch offenen Teilchen wird summiert. -/
def rand (d : Nat → Nat) (p : (Nat → Nat) → α) : List Nat → (Nat → Nat) → α
  | [], k => p k
  | m :: offen, k => summe (d m) (fun a => rand d p offen (setze k m a))

/-- Die Zeile, die für das Teilchen m noch zählt, wenn die früheren Ausgänge in k stehen und nach ihm
    noch die Teilchen `offen` kommen: Der Eintrag a ist der Anteil, der auch zum Ausgang a gehört. -/
def zeile (d : Nat → Nat) (p : (Nat → Nat) → α) (m : Nat) (offen : List Nat) (k : Nat → Nat) :
    Nat → α := fun a => rand d p offen (setze k m a)

/-- Was k für die offenen Teilchen sagt, spielt keine Rolle. -/
theorem rand_egal (d : Nat → Nat) (p : (Nat → Nat) → α) (offen : List Nat) (k k' : Nat → Nat)
    (h : ∀ x, x ∉ offen → k x = k' x) : rand d p offen k = rand d p offen k' := by
  induction offen generalizing k k' with
  | nil =>
    have : k = k' := funext (fun x => h x (by simp))
    rw [this]
  | cons m offen ih =>
    refine summe_gleich _ _ _ (fun a _ => ih _ _ (fun x hx => ?_))
    unfold setze
    split
    · rfl
    · next h1 => exact h x (by simp [h1, hx])

/-- Die Reihenfolge der offenen Teilchen spielt keine Rolle: Die Tafel hängt nicht von ihr ab. -/
theorem rand_umordnen (d : Nat → Nat) (p : (Nat → Nat) → α) {offen offen' : List Nat}
    (h : offen.Perm offen') : ∀ k, rand d p offen k = rand d p offen' k := by
  induction h with
  | nil => intro k; rfl
  | cons m _ ih => intro k; exact summe_gleich _ _ _ (fun a _ => ih _)
  | swap m m' l =>
    intro k
    by_cases hm : m = m'
    · subst hm; rfl
    · simp only [rand]
      rw [summe_tausch]
      refine summe_gleich _ _ _ (fun a _ => summe_gleich _ _ _ (fun b _ => ?_))
      congr 1
      funext x
      unfold setze
      by_cases h1 : x = m
      · subst h1; simp only [if_true, if_neg hm]
      · simp only [if_neg h1]
  | trans _ _ ih1 ih2 => intro k; rw [ih1 k, ih2 k]

/-- Die Tafelregel für den Lauf l: Die Teilchen schließen der Reihe nach ab. Das Gerät des Teilchens m
    bekommt die Zeile vorgelegt, die nach den früheren Abschlüssen noch zählt, auf 1 hochgerechnet, und
    zeigt darin den Ausgang z m l (…). -/
def lauf {L : Type} (hoch : Nat → (Nat → α) → Nat → α) (d : Nat → Nat) (p : (Nat → Nat) → α)
    (z : Nat → L → (Nat → α) → Nat) (l : L) : List Nat → (Nat → Nat) → (Nat → Nat)
  | [], k => k
  | m :: offen, k => lauf hoch d p z l offen (setze k m (z m l (hoch (d m) (zeile d p m offen k))))

/-- Was die Geräte zeigen müssen, damit am Ende k herauskommt: für jedes Teilchen die vorgelegte
    Zeile und der verlangte Ausgang. -/
def schritte (hoch : Nat → (Nat → α) → Nat → α) (d : Nat → Nat) (p : (Nat → Nat) → α)
    (k : Nat → Nat) : List Nat → List (Nat × (Nat → α) × Nat)
  | [] => []
  | m :: offen => (m, hoch (d m) (zeile d p m offen k), k m) :: schritte hoch d p k offen

/-- Das Produkt der Anteile r_m(j_m). -/
def produkt : List (Nat × (Nat → α) × Nat) → α
  | [] => 1
  | t :: s => t.2.1 t.2.2 * produkt s

/-- Ein Teilchen, das nicht mehr an der Reihe ist, behält seinen Ausgang. -/
theorem lauf_bleibt {L : Type} (hoch : Nat → (Nat → α) → Nat → α) (d : Nat → Nat)
    (p : (Nat → Nat) → α) (z : Nat → L → (Nat → α) → Nat) (l : L) (offen : List Nat) (k : Nat → Nat)
    (x : Nat) (hx : x ∉ offen) : lauf hoch d p z l offen k x = k x := by
  induction offen generalizing k with
  | nil => rfl
  | cons m offen ih =>
    have h1 : x ≠ m := fun h => hx (by simp [h])
    rw [lauf, ih _ (fun h => hx (by simp [h]))]
    simp only [setze, if_neg h1]

/-- Am Ende steht genau dann k, wenn jedes Gerät in seiner Zeile den Ausgang aus k zeigt. -/
theorem lauf_genau {L : Type} (hoch : Nat → (Nat → α) → Nat → α) (d : Nat → Nat)
    (p : (Nat → Nat) → α) (z : Nat → L → (Nat → α) → Nat) (l : L) (k : Nat → Nat) (folge : List Nat)
    (hf : folge.Nodup) (k0 : Nat → Nat) (hk : ∀ x, x ∉ folge → k0 x = k x) :
    lauf hoch d p z l folge k0 = k ↔
      ∀ t ∈ schritte hoch d p k folge, z t.1 l t.2.1 = t.2.2 := by
  induction folge generalizing k0 with
  | nil =>
    simp only [schritte, lauf]
    exact ⟨fun _ t ht => (by cases ht), fun _ => funext (fun x => hk x (by simp))⟩
  | cons m offen ih =>
    obtain ⟨hm, hf'⟩ := List.nodup_cons.1 hf
    have hz : zeile d p m offen k0 = zeile d p m offen k := by
      funext a
      refine rand_egal d p offen _ _ (fun x hx => ?_)
      unfold setze
      split
      · rfl
      · next h1 => exact hk x (by simp [h1, hx])
    simp only [lauf, schritte, List.mem_cons, forall_eq_or_imp]
    rw [hz]
    generalize z m l (hoch (d m) (zeile d p m offen k)) = a
    by_cases ha : a = k m
    · rw [ih hf' _ (fun x hx => ?_)]
      · exact ⟨fun h => ⟨ha, h⟩, fun h => h.2⟩
      · unfold setze
        split
        · next h1 => rw [h1, ha]
        · next h1 => exact hk x (by simp [h1, hx])
    · constructor
      · intro h
        have h1 := lauf_bleibt hoch d p z l offen (setze k0 m a) m hm
        rw [h] at h1
        simp only [setze, if_true] at h1
        exact absurd h1.symm ha
      · intro h; exact absurd h.1 ha

end

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Nicht negative Felder geben nicht negative Zeilen. -/
theorem rand_nonneg (d : Nat → Nat) (p : (Nat → Nat) → K) (hp : ∀ k, 0 ≤ p k) (offen : List Nat)
    (k : Nat → Nat) : 0 ≤ rand d p offen k := by
  induction offen generalizing k with
  | nil => exact hp k
  | cons m offen ih => exact summe_nonneg _ _ (fun a _ => ih _)

/-- r ist die Zeile v, auf 1 hochgerechnet: Der Eintrag r(a) mal die Summe der Zeile ist v(a). Ist die
    ganze Zeile null, so kommt sie nie vor, und r darf eine beliebige Aufteilung der Eins sein. -/
def Hochgerechnet (n : Nat) (v r : Nat → K) : Prop :=
  Anteile n r ∧ ∀ a, a < n → r a * summe n v = v a

/-- In einem geordneten Körper lässt sich jede Zeile hochrechnen. -/
theorem hochrechnen_geht (hK : Kehrwerte K) (e : (1 : K) ≠ 0) :
    ∃ hoch : Nat → (Nat → K) → Nat → K, ∀ n v, 0 < n → (∀ a, a < n → 0 ≤ v a) →
      Hochgerechnet n v (hoch n v) := by
  have key : ∀ n v, ∃ r : Nat → K, 0 < n → (∀ a, a < n → 0 ≤ v a) → Hochgerechnet n v r := by
    intro n v
    by_cases hv : 0 < n ∧ ∀ a, a < n → 0 ≤ v a
    · rcases (Geordnet.kleiner_gleich _ _).1 (summe_nonneg n v hv.2) with h1 | h1
      · obtain ⟨u, hu, hu0⟩ := kehrwert hK e h1
        refine ⟨fun a => if a < n then u * v a else 0, fun _ _ => ⟨⟨fun a ha => ?_, ?_, ?_⟩,
          fun a ha => ?_⟩⟩
        · simp only [if_pos ha]; exact mul_nonneg (le_of_lt hu0) (hv.2 a ha)
        · rw [summe_gleich n _ (fun a => u * v a) (fun a ha => if_pos ha), summe_mal,
            CommRing.mul_comm, hu]
        · intro a ha; exact if_neg (by omega)
        · simp only [if_pos ha]
          have e1 : u * v a * summe n v = v a * (summe n v * u) := by clear hu h1; grind +ring
          rw [e1, hu, CommRing.mul_one]
      · refine ⟨eins 0, fun _ _ => ⟨⟨fun a _ => ?_, ?_, ?_⟩, fun a ha => ?_⟩⟩
        · unfold eins; split
          · exact one_nonneg
          · exact le_refl 0
        · rw [summe_eines n 0 (eins 0) hv.1 (fun a _ h => if_neg h)]; rfl
        · intro a ha; exact if_neg (by omega)
        · rw [← h1, summe_null_glied n v hv.2 h1.symm a ha, CommRing.mul_zero]
    · exact ⟨fun _ => 0, fun h1 h2 => absurd ⟨h1, h2⟩ hv⟩
  exact ⟨fun n v => Classical.choose (key n v), fun n v => Classical.choose_spec (key n v)⟩

/-- (G) in der Form, die Satz 1 daraus macht: Legt man verschiedenen Geräten feste Anteile r_m vor, so
    zeigen sie die Ausgänge j_m zusammen im Anteil ∏ r_m(j_m) der Läufe. -/
def Unabhaengig {L : Type} (M : Laeufe L K) (d : Nat → Nat) (z : Nat → L → (Nat → K) → Nat) : Prop :=
  ∀ s : List (Nat × (Nat → K) × Nat), (s.map (·.1)).Nodup →
    (∀ t ∈ s, Anteile (d t.1) t.2.1 ∧ t.2.2 < d t.1) →
    M.anteil (fun l => ∀ t ∈ s, z t.1 l t.2.1 = t.2.2) = produkt s

/-- Die Kürzung (426kette) in der Tafel: Das Produkt der Häufigkeiten, mit denen die Teilchen in der
    noch zählenden Zeile ihren Ausgang treffen, mal die Summe der ganzen Tafel ist das eine Feld. -/
theorem Satz2_Kuerzung (hoch : Nat → (Nat → K) → Nat → K) (hh : ∀ n v, 0 < n →
    (∀ a, a < n → 0 ≤ v a) → Hochgerechnet n v (hoch n v)) (d : Nat → Nat) (p : (Nat → Nat) → K)
    (hp : ∀ k, 0 ≤ p k) (k : Nat → Nat) (folge : List Nat) (hk : ∀ m ∈ folge, k m < d m) :
    produkt (schritte hoch d p k folge) * rand d p folge k = p k := by
  induction folge with
  | nil => exact CommRing.one_mul _
  | cons m offen ih =>
    have hm := hk m (List.mem_cons_self ..)
    have h1 := (hh (d m) (zeile d p m offen k) (by omega)
      (fun a _ => rand_nonneg d p hp offen _)).2 (k m) hm
    have h2 : zeile d p m offen k (k m) = rand d p offen k :=
      rand_egal d p offen _ _ (fun x _ => by unfold setze; split <;> simp_all)
    rw [h2] at h1
    have h3 := ih (fun x hx => hk x (List.mem_cons_of_mem _ hx))
    show hoch (d m) (zeile d p m offen k) (k m) * produkt (schritte hoch d p k offen) *
      summe (d m) (zeile d p m offen k) = p k
    rw [← h3, ← h1]
    generalize hoch (d m) (zeile d p m offen k) (k m) = a
    generalize summe (d m) (zeile d p m offen k) = b
    generalize produkt (schritte hoch d p k offen) = c
    clear h1 h2 h3 ih
    grind +ring

/-- **Satz 2.** Beliebig viele Teilchen mit beliebig vielen Ausgängen schließen in der Reihenfolge
    `folge` nacheinander ab, jedes mit seinem eigenen Gerät und in der Zeile, die nach den früheren
    Abschlüssen noch zählt. Gilt (G), so kommt jede Zusammenstellung k genau in dem Anteil p(k), der in
    der Tafel steht. Vorausgesetzt ist, dass alle Felder zusammen 1 ergeben. -/
theorem Satz2 {L : Type} (M : Laeufe L K) (d : Nat → Nat) (z : Nat → L → (Nat → K) → Nat)
    (G : Unabhaengig M d z) (hoch : Nat → (Nat → K) → Nat → K) (hh : ∀ n v, 0 < n →
    (∀ a, a < n → 0 ≤ v a) → Hochgerechnet n v (hoch n v)) (p : (Nat → Nat) → K) (hp : ∀ k, 0 ≤ p k)
    (folge : List Nat) (hf : folge.Nodup) (k0 k : Nat → Nat) (h0 : ∀ m, m ∉ folge → k0 m = k m)
    (hk : ∀ m ∈ folge, k m < d m) (alle : rand d p folge k0 = 1) :
    M.anteil (fun l => lauf hoch d p z l folge k0 = k) = p k := by
  rw [M.wie (fun l => lauf_genau hoch d p z l k folge hf k0 h0), G]
  · have h1 := Satz2_Kuerzung hoch hh d p hp k folge hk
    rw [← rand_egal d p folge k0 k h0, alle, CommRing.mul_one] at h1
    exact h1
  · have : (schritte hoch d p k folge).map (·.1) = folge := by
      clear hf h0 hk alle
      induction folge with
      | nil => rfl
      | cons m offen ih => simp only [schritte, List.map_cons, ih]
    rw [this]; exact hf
  · intro t ht
    clear hf h0 alle
    induction folge with
    | nil => cases ht
    | cons m offen ih =>
      have hm := hk m (List.mem_cons_self ..)
      simp only [schritte, List.mem_cons] at ht
      rcases ht with rfl | ht
      · exact ⟨(hh (d m) (zeile d p m offen k) (by omega)
          (fun a _ => rand_nonneg d p hp offen _)).1, hm⟩
      · exact ih (fun x hx => hk x (List.mem_cons_of_mem _ hx)) ht

/-- Satz 2, „gleich in welcher Reihenfolge“: Schließen dieselben Teilchen in einer anderen Reihenfolge
    ab, so kommt jede Zusammenstellung gleich oft. -/
theorem Satz2_Reihenfolge {L : Type} (M : Laeufe L K) (d : Nat → Nat)
    (z : Nat → L → (Nat → K) → Nat) (G : Unabhaengig M d z) (hoch : Nat → (Nat → K) → Nat → K)
    (hh : ∀ n v, 0 < n → (∀ a, a < n → 0 ≤ v a) → Hochgerechnet n v (hoch n v))
    (p : (Nat → Nat) → K) (hp : ∀ k, 0 ≤ p k) (folge folge' : List Nat) (hf : folge.Nodup)
    (hff : folge.Perm folge') (k0 k : Nat → Nat) (h0 : ∀ m, m ∉ folge → k0 m = k m)
    (hk : ∀ m ∈ folge, k m < d m) (alle : rand d p folge k0 = 1) :
    M.anteil (fun l => lauf hoch d p z l folge k0 = k) =
      M.anteil (fun l => lauf hoch d p z l folge' k0 = k) := by
  rw [Satz2 M d z G hoch hh p hp folge hf k0 k h0 hk alle,
    Satz2 M d z G hoch hh p hp folge' (hff.nodup_iff.1 hf) k0 k
      (fun m hm => h0 m (fun h => hm (hff.mem_iff.1 h)))
      (fun m hm => hk m (hff.mem_iff.2 hm)) (by rw [← rand_umordnen d p hff]; exact alle)]

end

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Das Produkt der Rauminhalte |det V|. -/
noncomputable def inhalte (d : Nat → Nat) : List (Nat × Mat K) → K
  | [] => 1
  | t :: s => betrag (Det (d t.1) t.2) * inhalte d s

/-- (G) für beliebig viele Geräte: Die Lagen sind gleichmäßig verteilt und voneinander unabhängig. Für
    verschiedene Geräte m und beliebige Teilkörper V_m ist der Anteil der Läufe, in denen jede Lage in
    ihrem Teilkörper liegt, das Produkt der Rauminhalte. -/
def Gleichmaessig_unabhaengig {L : Type} (M : Laeufe L K) (d : Nat → Nat) (q : Nat → L → Nat → K) :
    Prop :=
  ∀ s : List (Nat × Mat K), (s.map (·.1)).Nodup →
    (∀ t ∈ s, ∀ j, j < d t.1 → Anteile (d t.1) (fun k => t.2 k j)) →
    M.hat (fun l => ∀ t ∈ s, ImTeil (d t.1) t.2 (q t.1 l)) ∧
      M.anteil (fun l => ∀ t ∈ s, ImTeil (d t.1) t.2 (q t.1 l)) = inhalte d s

/-- Aus (G) folgt die Form, die Satz 2 braucht: Legt man verschiedenen Geräten, die nach der Regel
    entscheiden, feste Anteile r_m vor, so zeigen sie die Ausgänge j_m zusammen im Anteil ∏ r_m(j_m). -/
theorem G_gibt_Produkt {L : Type} (M : Laeufe L K) (hK : Kehrwerte K) (e : (1 : K) ≠ 0)
    (d : Nat → Nat) (q : Nat → L → Nat → K) (hq : ∀ m l, Anteile (d m) (q m l))
    (G : Gleichmaessig_unabhaengig M d q) (z : Nat → L → (Nat → K) → Nat)
    (regel : ∀ m l p, Anteile (d m) p → z m l p < d m ∧ Kleinster (d m) (q m l) p (z m l p))
    (hat : ∀ m p i, Anteile (d m) p → M.hat (fun l => z m l p = i)) : Unabhaengig M d z := by
  -- die Aussagen haben einen Anteil
  have hats : ∀ s : List (Nat × (Nat → K) × Nat), (∀ t ∈ s, Anteile (d t.1) t.2.1 ∧ t.2.2 < d t.1) →
      M.hat (fun l => ∀ t ∈ s, z t.1 l t.2.1 = t.2.2) := by
    intro s
    induction s with
    | nil => intro _; exact M.hat_wie (fun l => ⟨fun _ t ht => (by cases ht), fun _ => trivial⟩) M.hat_alle
    | cons t s ih =>
      intro hs
      refine M.hat_wie (fun l => ?_) (M.und _ _ (hat t.1 t.2.1 t.2.2 (hs t (List.mem_cons_self ..)).1)
        (ih (fun t' ht' => hs t' (List.mem_cons_of_mem _ ht'))))
      simp only [List.mem_cons, forall_eq_or_imp]
  have prod_nonneg : ∀ s : List (Nat × (Nat → K) × Nat),
      (∀ t ∈ s, Anteile (d t.1) t.2.1 ∧ t.2.2 < d t.1) → 0 ≤ produkt s := by
    intro s
    induction s with
    | nil => intro _; exact one_nonneg
    | cons t s ih =>
      intro hs
      have ht := hs t (List.mem_cons_self ..)
      exact mul_nonneg (ht.1.nonneg _ ht.2) (ih (fun t' ht' => hs t' (List.mem_cons_of_mem _ ht')))
  -- höchstens das Produkt, denn jede Lage liegt in ihrem Teilkörper
  have oben : ∀ s : List (Nat × (Nat → K) × Nat), (s.map (·.1)).Nodup →
      (∀ t ∈ s, Anteile (d t.1) t.2.1 ∧ t.2.2 < d t.1) →
      M.anteil (fun l => ∀ t ∈ s, z t.1 l t.2.1 = t.2.2) ≤ produkt s := by
    intro s hnd hs
    by_cases h0 : ∀ t ∈ s, 0 < t.2.1 t.2.2
    · have h1 := G (s.map (fun t => (t.1, ersetzt t.2.2 t.2.1))) (by
        rw [List.map_map]; exact hnd) (by
        intro t' ht'
        obtain ⟨t, ht, rfl⟩ := List.mem_map.1 ht'
        exact ersetzt_Ecken _ _ (hs t ht).1 _)
      have h2 : ∀ s : List (Nat × (Nat → K) × Nat), (∀ t ∈ s, Anteile (d t.1) t.2.1 ∧ t.2.2 < d t.1) →
          inhalte d (s.map (fun t => (t.1, ersetzt t.2.2 t.2.1))) = produkt s := by
        intro s
        induction s with
        | nil => intro _; rfl
        | cons t s ih =>
          intro hs
          have ht := hs t (List.mem_cons_self ..)
          show betrag (Det (d t.1) (ersetzt t.2.2 t.2.1)) * _ = t.2.1 t.2.2 * produkt s
          rw [Satz1_Determinante _ _ _ ht.2, betrag_pos (ht.1.nonneg _ ht.2),
            ih (fun t' ht' => hs t' (List.mem_cons_of_mem _ ht'))]
      rw [h2 s hs] at h1
      rw [← h1.2]
      refine M.monoton (hats s hs) h1.1 (fun l hl t' ht' => ?_)
      obtain ⟨t, ht, rfl⟩ := List.mem_map.1 ht'
      have h3 := (regel t.1 l t.2.1 (hs t ht).1).2
      rw [hl t ht] at h3
      exact (Kleinster_ist_Teil hK e _ _ _ (hs t ht).1 (hq t.1 l) _ (hs t ht).2 (h0 t ht)).1 h3
    · -- ein Ausgang mit dem Anteil null kommt nie
      rw [M.nie (hats s hs) (fun l hl => h0 (fun t ht => by
        have h3 := (regel t.1 l t.2.1 (hs t ht).1).2.1
        rwa [hl t ht] at h3))]
      exact prod_nonneg s hs
  intro s
  induction s with
  | nil => intro _ _; exact M.immer (fun l t ht => by cases ht)
  | cons t s ih =>
    intro hnd hs
    obtain ⟨m, r, j⟩ := t
    have hs' : ∀ t ∈ s, Anteile (d t.1) t.2.1 ∧ t.2.2 < d t.1 :=
      fun t' ht' => hs t' (List.mem_cons_of_mem _ ht')
    obtain ⟨hr, hj⟩ := hs (m, r, j) (List.mem_cons_self ..)
    simp only at hr hj
    have hnd' : (s.map (·.1)).Nodup := by
      simp only [List.map_cons] at hnd; exact (List.nodup_cons.1 hnd).2
    -- über die Ausgänge des Geräts m summiert, sind beide Seiten gleich
    have h1 := summe_gleich_einzeln (d m)
      (fun a => M.anteil (fun l => ∀ t ∈ ((m, r, a) :: s), z t.1 l t.2.1 = t.2.2))
      (fun a => produkt ((m, r, a) :: s)) (fun a ha => oben _ (by
        simp only [List.map_cons] at hnd ⊢; exact hnd) (by
        intro t' ht'
        rcases List.mem_cons.1 ht' with rfl | ht'
        · exact ⟨hr, ha⟩
        · exact hs' t' ht')) (by
        have h2 := M.zerlegen (hats s hs') (fun l => z m l r) (d m) (fun a _ => hat m r a hr)
          (fun l _ => (regel m l r hr).1)
        rw [ih hnd' hs'] at h2
        rw [summe_gleich (d m) (fun a => produkt ((m, r, a) :: s)) (fun a => produkt s * r a)
          (fun a _ => CommRing.mul_comm _ _), summe_mal, hr.eins, CommRing.mul_one, ← h2]
        refine summe_gleich _ _ _ (fun a _ => M.wie (fun l => ?_))
        simp only [List.mem_cons, forall_eq_or_imp]
        exact And.comm)
    exact h1 j hj

/-- **Satz 2 aus (G)**: Entscheiden alle Geräte nach der Regel (426regel), sind ihre Lagen gleichmäßig
    verteilt und voneinander unabhängig, und schließen die Teilchen in der Reihenfolge `folge` ab, jedes
    in der Zeile, die nach den früheren Abschlüssen noch zählt, so kommt jede Zusammenstellung k genau in
    dem Anteil p(k), der in der Tafel steht. -/
theorem Satz2_aus_G {L : Type} (M : Laeufe L K) (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (d : Nat → Nat)
    (q : Nat → L → Nat → K) (hq : ∀ m l, Anteile (d m) (q m l)) (G : Gleichmaessig_unabhaengig M d q)
    (z : Nat → L → (Nat → K) → Nat)
    (regel : ∀ m l p, Anteile (d m) p → z m l p < d m ∧ Kleinster (d m) (q m l) p (z m l p))
    (hat : ∀ m p i, Anteile (d m) p → M.hat (fun l => z m l p = i))
    (hoch : Nat → (Nat → K) → Nat → K) (hh : ∀ n v, 0 < n → (∀ a, a < n → 0 ≤ v a) →
      Hochgerechnet n v (hoch n v)) (p : (Nat → Nat) → K) (hp : ∀ k, 0 ≤ p k) (folge : List Nat)
    (hf : folge.Nodup) (k0 k : Nat → Nat) (h0 : ∀ m, m ∉ folge → k0 m = k m)
    (hk : ∀ m ∈ folge, k m < d m) (alle : rand d p folge k0 = 1) :
    M.anteil (fun l => lauf hoch d p z l folge k0 = k) = p k :=
  Satz2 M d z (G_gibt_Produkt M hK e d q hq G z regel hat) hoch hh p hp folge hf k0 k h0 hk alle

end

/-! ## Satz 7: Wie viel ein kleines Signal verrät

  Er steht hier vor Satz 3, weil dessen Schritt 2 derselbe Schluss mit ε = 0 ist. -/

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- „Zu jeder positiven Zahl a gibt es ein n mit 1/n < a“, also 1 < n·a. Die reellen und die
    rationalen Zahlen erfüllen das. -/
def Archimedisch (K : Type) [CommRing K] [Geordnet K] : Prop :=
  ∀ a : K, 0 < a → ∃ n : Nat, 1 < zahl n * a

/-- Schritt 3 zu Satz 7, der Kern: D sei von 0 bis 1 erklärt, dem Betrag nach höchstens 1, bei 0 null und
    reihum bis auf δ additiv, das heißt, was bei x + y über 1 hinausgeht, wird abgezogen. Dann ist
    |D(x)| ≤ δ. Der Beweis geht wie im Dokument von x zu den Vielfachen n·x über: D(nx) weicht von
    n·D(x) höchstens um n·δ ab, und |D| ≤ 1. -/
theorem reihum_additiv (arch : Archimedisch K) (D : K → K) (δ : K) (h0 : D 0 = 0)
    (hb : ∀ x, 0 ≤ x → x ≤ 1 → betrag (D x) ≤ 1)
    (ha : ∀ x y, 0 ≤ x → 0 ≤ y → x + y ≤ 1 → betrag (D (x + y) - D x - D y) ≤ δ)
    (hu : ∀ x y, x ≤ 1 → y ≤ 1 → 1 ≤ x + y → betrag (D (x + y - 1) - D x - D y) ≤ δ) (x : K)
    (hx0 : 0 ≤ x) (hx1 : x ≤ 1) : betrag (D x) ≤ δ := by
  have key : ∀ n : Nat, ∃ w, 0 ≤ w ∧ w ≤ 1 ∧ betrag (D w - zahl n * D x) ≤ zahl n * δ := by
    intro n
    induction n with
    | zero =>
      refine ⟨0, le_refl 0, one_nonneg, ?_⟩
      have e1 : D 0 - zahl 0 * D x = 0 := by
        rw [h0]; show (0 : K) - 0 * D x = 0; rw [CommRing.zero_mul, CommRing.sub_self]
      have e2 : zahl 0 * δ = 0 := by show (0 : K) * δ = 0; exact CommRing.zero_mul _
      rw [e1, e2]
      exact betrag_le.2 ⟨by rw [CommRing.neg_zero]; exact le_refl 0, le_refl 0⟩
    | succ n ih =>
      obtain ⟨w, hw0, hw1, hw⟩ := ih
      have zs : (zahl (n + 1) : K) = zahl n + 1 := rfl
      -- ein Schritt weiter: w' ist w + x oder w + x − 1
      obtain ⟨w', hw0', hw1', hw'⟩ : ∃ w', 0 ≤ w' ∧ w' ≤ 1 ∧ betrag (D w' - D w - D x) ≤ δ := by
        rcases le_or_lt (w + x) 1 with h2 | h2
        · exact ⟨w + x, add_nonneg hw0 hx0, h2, ha w x hw0 hx0 h2⟩
        · refine ⟨w + x - 1, sub_nonneg.2 (le_of_lt h2), ?_, hu w x hw1 hx1 (le_of_lt h2)⟩
          refine le_aus ((1 - w) + (1 - x)) (add_nonneg (sub_nonneg.2 hw1) (sub_nonneg.2 hx1)) ?_
          clear hw h2 ha hb hu; grind +ring
      refine ⟨w', hw0', hw1', ?_⟩
      have h4 := betrag_add hw' hw
      have e1 : D w' - D w - D x + (D w - zahl n * D x) = D w' - zahl (n + 1) * D x := by
        rw [zs]; clear hw hw' ha hb hu h4; grind +ring
      have e2 : δ + zahl n * δ = zahl (n + 1) * δ := by
        rw [zs]; clear hw hw' ha hb hu h4; grind +ring
      rwa [e1, e2] at h4
  have schluss : ∀ y : K, (∀ n : Nat, ∃ s, s ≤ 1 ∧ zahl n * y ≤ s) → y ≤ 0 := by
    intro y hy
    rcases le_or_lt y 0 with h2 | h2
    · exact h2
    · obtain ⟨n, hn⟩ := arch y h2
      obtain ⟨s, hs, h3⟩ := hy n
      exact absurd hn (not_lt_of_le (le_trans h3 hs))
  apply betrag_le.2
  constructor
  · -- n·(−D(x) − δ) ≤ −D(w) ≤ 1
    have h2 := schluss (-D x - δ) (fun n => by
      obtain ⟨w, hw0, hw1, hw⟩ := key n
      refine ⟨-D w, (betrag_le.1 (betrag_neg (hb w hw0 hw1))).2, ?_⟩
      have h3 := (betrag_le.1 hw).2
      refine le_aus (zahl n * δ - (D w - zahl n * D x)) (sub_nonneg.2 h3) ?_
      generalize (zahl n : K) = z
      clear h3 hw ha hb hu; grind +ring)
    exact le_aus (0 - (-D x - δ)) (sub_nonneg.2 h2) (by clear h2 ha hb hu; grind +ring)
  · have h2 := schluss (D x - δ) (fun n => by
      obtain ⟨w, hw0, hw1, hw⟩ := key n
      refine ⟨D w, (betrag_le.1 (hb w hw0 hw1)).2, ?_⟩
      have h3 := (betrag_le.1 hw).1
      refine le_aus (D w - zahl n * D x - -(zahl n * δ)) (sub_nonneg.2 h3) ?_
      generalize (zahl n : K) = z
      clear h3 hw ha hb hu; grind +ring)
    exact le_aus (0 - (D x - δ)) (sub_nonneg.2 h2) (by clear h2 ha hb hu; grind +ring)

/-- Schritte 2 und 3 zu Satz 7, wie sie im Dokument stehen: Ist D an beiden Enden null und nur für
    x + y ≤ 1 bis auf δ additiv, so gilt es reihum mit 2δ, denn für x + y = 1 + w benutzt man es einmal
    für (1 − x) + w = y und einmal für x + (1 − x) = 1. Also ist |D(x)| ≤ 2δ. -/
theorem fast_additiv (arch : Archimedisch K) (D : K → K) (δ : K) (h0 : D 0 = 0) (h1 : D 1 = 0)
    (hb : ∀ x, 0 ≤ x → x ≤ 1 → betrag (D x) ≤ 1)
    (ha : ∀ x y, 0 ≤ x → 0 ≤ y → x + y ≤ 1 → betrag (D (x + y) - D x - D y) ≤ δ) (x : K)
    (hx0 : 0 ≤ x) (hx1 : x ≤ 1) : betrag (D x) ≤ δ + δ := by
  have hδ : 0 ≤ δ := le_trans (betrag_nonneg _) (ha x 0 hx0 (le_refl 0) (by rwa [CommRing.add_zero]))
  refine reihum_additiv arch D (δ + δ) h0 hb (fun y z hy hz hyz => le_trans (ha y z hy hz hyz) ?_)
    (fun y z hy hz hyz => ?_) x hx0 hx1
  · have := add_le (le_refl δ) hδ
    rwa [CommRing.add_zero] at this
  · have e1 : 1 - z + (y + z - 1) = y := by clear hyz ha hb; grind +ring
    have e2 : z + (1 - z) = 1 := by clear hyz ha hb; grind +ring
    have hz0 : 0 ≤ z := le_aus ((y + z - 1) + (1 - y)) (add_nonneg (sub_nonneg.2 hyz)
      (sub_nonneg.2 hy)) (by clear hyz ha hb; grind +ring)
    have a1 := ha (1 - z) (y + z - 1) (sub_nonneg.2 hz) (sub_nonneg.2 hyz) (by rw [e1]; exact hy)
    have a2 := ha z (1 - z) hz0 (sub_nonneg.2 hz) (by rw [e2]; exact le_refl 1)
    rw [e1] at a1
    rw [e2, h1] at a2
    have a3 := betrag_add (betrag_neg a1) a2
    have e3 : -(D y - D (1 - z) - D (y + z - 1)) + (0 - D z - D (1 - z)) =
        D (y + z - 1) - D y - D z := by
      clear hyz ha hb a1 a2 a3; grind +ring
    rwa [e3] at a3

/-- Satz 7, der Rechenkern, mit den Bezeichnungen des Anhangs: G(x) ist der Anteil der Läufe, in denen B
    mit dem Anteil x für + auch + zeigt, H(p, u) der Anteil, in denen A mit p und B mit u beide + zeigen.
    Ist |H(p,u) + G(v) − H(p,v) − G(pu + (1−p)v)| ≤ ε für alle p, u, v von 0 bis 1, so ist
    |G(x) − x| ≤ 2ε und |H(p,u) − pu| ≤ 3ε. Das ist schärfer als im Dokument (4ε und 5ε): Schritt 1 gibt
    die Ungleichung auch für Bs Ausgang −, und damit gilt sie reihum schon mit 2ε. -/
theorem Satz7_Kern (hK : Kehrwerte K) (arch : Archimedisch K) (e : (1 : K) ≠ 0) (G : K → K)
    (H : K → K → K) (ε : K) (G0 : G 0 = 0) (G1 : G 1 = 1)
    (Gb : ∀ x, 0 ≤ x → x ≤ 1 → 0 ≤ G x ∧ G x ≤ 1) (H0 : ∀ p, 0 ≤ p → p ≤ 1 → H p 0 = 0)
    (hs : ∀ p u v, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 → 0 ≤ v → v ≤ 1 →
      betrag (H p u + G v - H p v - G (p * u + (1 - p) * v)) ≤ ε) :
    (∀ x, 0 ≤ x → x ≤ 1 → betrag (G x - x) ≤ 2 * ε) ∧
      ∀ p u, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 → betrag (H p u - p * u) ≤ 3 * ε := by
  have n0 := le_refl (0 : K)
  have n1 := one_nonneg (K := K)
  have l1 := le_refl (1 : K)
  -- Schritt 1: v = 0 und u = 0
  have s1 : ∀ p u, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 → betrag (H p u - G (p * u)) ≤ ε := by
    intro p u hp0 hp1 hu0 hu1
    have h1 := hs p u 0 hp0 hp1 hu0 hu1 n0 n1
    rw [G0, H0 p hp0 hp1, CommRing.mul_zero, CommRing.add_zero, CommRing.add_zero] at h1
    have e1 : H p u - 0 - G (p * u) = H p u - G (p * u) := by clear h1 hs Gb H0; grind +ring
    rwa [e1] at h1
  have hε : 0 ≤ ε := le_trans (betrag_nonneg _) (s1 0 0 n0 n1 n0 n1)
  -- zwei Abweichungen zusammen; X + Y ist jeweils die gesuchte Größe
  have zwei_mal : ∀ {X Y Z : K}, betrag X ≤ ε → betrag Y ≤ ε → X + Y = Z → betrag Z ≤ ε + ε :=
    fun hX hY h => h ▸ betrag_add hX hY
  -- eine Zahl a zwischen 0 und c ist p·c mit einem Anteil p
  have teiler : ∀ a c : K, 0 ≤ a → a ≤ c → ∃ p, 0 ≤ p ∧ p ≤ 1 ∧ p * c = a := by
    intro a c ha hc
    rcases (Geordnet.kleiner_gleich _ _).1 (le_trans ha hc) with h1 | h1
    · obtain ⟨u, hu, hu0⟩ := kehrwert hK e h1
      have h2 : a * u * c = a := by
        have : a * u * c = a * (c * u) := by clear hu h1 hs Gb H0 s1; grind +ring
        rw [this, hu, CommRing.mul_one]
      refine ⟨a * u, mul_nonneg ha (le_of_lt hu0), ?_, h2⟩
      apply le_of_mul_le h1
      rwa [CommRing.mul_one, CommRing.mul_comm, h2]
    · refine ⟨0, n0, n1, ?_⟩
      rw [CommRing.zero_mul]
      rw [← h1] at hc
      exact le_antisymm ha hc
  -- für den Ausgang +: G(x + y) − G(x) − G(y)
  have s3 : ∀ x y, 0 ≤ x → 0 ≤ y → x + y ≤ 1 → betrag (G (x + y) - G x - G y) ≤ ε + ε := by
    intro x y hx hy hxy
    have hv := add_nonneg hx hy
    obtain ⟨p, hp0, hp1, hpv⟩ := teiler x (x + y) hx (by
      have := add_le (le_refl x) hy; rwa [CommRing.add_zero] at this)
    have hqv : (1 - p) * (x + y) = y := by
      have : (1 - p) * (x + y) = x + y - p * (x + y) := by clear hxy hs Gb H0 hpv s1; grind +ring
      rw [this, hpv]; clear hxy hs Gb H0 hpv s1 this; grind +ring
    have h2 := s1 p (x + y) hp0 hp1 hv hxy
    have h3 := hs p 0 (x + y) hp0 hp1 n0 n1 hv hxy
    rw [hpv] at h2
    rw [H0 p hp0 hp1, CommRing.mul_zero, CommRing.zero_add, CommRing.zero_add, hqv] at h3
    exact zwei_mal h2 h3 (by
      generalize H p (x + y) = a
      clear h3 h2 hxy hs Gb H0 hpv hqv s1; grind +ring)
  -- für den Ausgang −, mit u = 1 und v = 1: 1 + G(x + y − 1) − G(x) − G(y)
  have s4 : ∀ x y, x ≤ 1 → y ≤ 1 → 1 ≤ x + y →
      betrag (1 + G (x + y - 1) - G x - G y) ≤ ε + ε := by
    intro x y hx hy hxy
    have hw0 := sub_nonneg.2 hxy
    have hw1 : x + y - 1 ≤ 1 := by
      refine le_aus ((1 - x) + (1 - y)) (add_nonneg (sub_nonneg.2 hx) (sub_nonneg.2 hy)) ?_
      clear hxy hs Gb H0 s1; grind +ring
    -- 1 − x = p·c mit c = (1 − x) + (1 − y)
    obtain ⟨p, hp0, hp1, hpc⟩ := teiler (1 - x) ((1 - x) + (1 - y)) (sub_nonneg.2 hx) (by
      have := add_le (le_refl (1 - x)) (sub_nonneg.2 hy); rwa [CommRing.add_zero] at this)
    have e1 : p * (x + y - 1) + (1 - p) * 1 = x := by
      have : p * (x + y - 1) + (1 - p) * 1 = 1 - p * ((1 - x) + (1 - y)) := by
        clear hxy hs Gb H0 s1 hpc hw0 hw1; grind +ring
      rw [this, hpc]; clear hxy hs Gb H0 s1 hpc hw0 hw1 this; grind +ring
    have e2 : p * 1 + (1 - p) * (x + y - 1) = y := by
      have : p * 1 + (1 - p) * (x + y - 1) = p * ((1 - x) + (1 - y)) + (x + y - 1) := by
        clear hxy hs Gb H0 s1 hpc hw0 hw1 e1; grind +ring
      rw [this, hpc]; clear hxy hs Gb H0 s1 hpc hw0 hw1 this e1; grind +ring
    have h2 := hs p (x + y - 1) 1 hp0 hp1 hw0 hw1 n1 l1
    have h3 := hs p 1 (x + y - 1) hp0 hp1 n1 l1 hw0 hw1
    rw [e1, G1] at h2
    rw [e2] at h3
    exact zwei_mal h2 h3 (by
      generalize H p (x + y - 1) = a
      generalize H p 1 = b
      generalize G (x + y - 1) = c
      clear h3 h2 hxy hs Gb H0 hpc e1 e2 s1 hw0 hw1; grind +ring)
  -- Schritte 2 und 3 für D(x) = G(x) − x
  have s5 : ∀ x, 0 ≤ x → x ≤ 1 → betrag (G x - x) ≤ 2 * ε := by
    intro x hx0 hx1
    have h1 := reihum_additiv arch (fun x => G x - x) (ε + ε) (by
        show G 0 - 0 = 0; rw [G0, CommRing.sub_self]) (fun y hy0 hy1 => by
        obtain ⟨h2, h3⟩ := Gb y hy0 hy1
        refine betrag_le.2 ⟨?_, ?_⟩
        · refine le_aus (G y + (1 - y)) (add_nonneg h2 (sub_nonneg.2 hy1)) ?_
          clear h2 h3 hs Gb H0 s1 s3 s4; grind +ring
        · refine le_aus ((1 - G y) + y) (add_nonneg (sub_nonneg.2 h3) hy0) ?_
          clear h2 h3 hs Gb H0 s1 s3 s4; grind +ring) (fun y z hy hz hyz => by
        have h2 := s3 y z hy hz hyz
        have e1 : G (y + z) - (y + z) - (G y - y) - (G z - z) = G (y + z) - G y - G z := by
          clear h2 hs Gb H0 s1 s3 s4; grind +ring
        rwa [e1]) (fun y z hy hz hyz => by
        have h2 := s4 y z hy hz hyz
        have e1 : G (y + z - 1) - (y + z - 1) - (G y - y) - (G z - z) =
            1 + G (y + z - 1) - G y - G z := by
          clear h2 hs Gb H0 s1 s3 s4; grind +ring
        rwa [e1]) x hx0 hx1
    have e1 : ε + ε = 2 * ε := by clear h1 hs Gb H0 s1 s3 s4; grind +ring
    rwa [e1] at h1
  refine ⟨s5, fun p u hp0 hp1 hu0 hu1 => ?_⟩
  have h1 := s1 p u hp0 hp1 hu0 hu1
  have h2 := s5 (p * u) (mul_nonneg hp0 hu0) (by
    have := mul_le hp0 hp1 hu0 hu1; rwa [CommRing.mul_one] at this)
  have h3 := betrag_add h1 h2
  have e1 : H p u - G (p * u) + (G (p * u) - p * u) = H p u - p * u := by
    generalize G (p * u) = a
    generalize H p u = b
    clear h1 h2 h3 hs Gb H0 s1 s3 s4 s5; grind +ring
  have e2 : ε + 2 * ε = 3 * ε := by clear h1 h2 h3 hs Gb H0 s1 s3 s4 s5; grind +ring
  rwa [e1, e2] at h3

end

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Satz 7 für einen Ausgang + bei jedem der beiden Geräte. `A l p` heißt: Im Lauf l zeigt das Gerät bei
    A den Ausgang +, wenn er den Anteil p hat; ebenso B. Bs Ausgang + hat, je nachdem was A zeigt, den
    Anteil u oder v; ohne Messung bei A hat er den Anteil pu + (1−p)v. -/
theorem Satz7_plus {L : Type} (M : Laeufe L K) (hK : Kehrwerte K) (arch : Archimedisch K)
    (e : (1 : K) ≠ 0) (A B : L → K → Prop) (hatA : ∀ p, M.hat (fun l => A l p))
    (hatB : ∀ u, M.hat (fun l => B l u)) (B0 : ∀ l, ¬ B l 0) (B1 : ∀ l, B l 1) (ε : K)
    (signal : ∀ p u v, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 → 0 ≤ v → v ≤ 1 →
      betrag (M.anteil (fun l => (A l p ∧ B l u) ∨ (¬ A l p ∧ B l v)) -
        M.anteil (fun l => B l (p * u + (1 - p) * v))) ≤ ε) :
    (∀ x, 0 ≤ x → x ≤ 1 → betrag (M.anteil (fun l => B l x) - x) ≤ 2 * ε) ∧
      ∀ p u, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 →
        betrag (M.anteil (fun l => A l p ∧ B l u) - p * u) ≤ 3 * ε := by
  refine Satz7_Kern hK arch e (fun x => M.anteil (fun l => B l x))
    (fun p u => M.anteil (fun l => A l p ∧ B l u)) ε (M.nie (hatB 0) B0) (M.immer B1)
    (fun x _ _ => ⟨M.nonneg _ (hatB x), M.hoechstens_eins (hatB x)⟩)
    (fun p _ _ => M.nie (M.und _ _ (hatA p) (hatB 0)) (fun l h => B0 l h.2)) ?_
  intro p u v hp0 hp1 hu0 hu1 hv0 hv1
  have h1 := signal p u v hp0 hp1 hu0 hu1 hv0 hv1
  -- B zeigt + nach As Messung: H(p,u) + (G(v) − H(p,v))
  rw [M.plus _ _ (M.und _ _ (hatA p) (hatB u)) (M.und _ _ (M.nicht _ (hatA p)) (hatB v))
    (fun l h h' => h'.1 h.1)] at h1
  have h2 := M.teilen (hatB v) (hatA p)
  rw [M.wie (B := fun l => A l p ∧ B l v) (fun l => And.comm),
    M.wie (A := fun l => B l v ∧ ¬ A l p) (B := fun l => ¬ A l p ∧ B l v) (fun l => And.comm)] at h2
  show betrag (M.anteil (fun l => A l p ∧ B l u) + M.anteil (fun l => B l v) -
    M.anteil (fun l => A l p ∧ B l v) - M.anteil (fun l => B l (p * u + (1 - p) * v))) ≤ ε
  rw [h2]
  generalize M.anteil (fun l => A l p ∧ B l u) = a at *
  generalize M.anteil (fun l => A l p ∧ B l v) = b at *
  generalize M.anteil (fun l => ¬ A l p ∧ B l v) = c at *
  generalize M.anteil (fun l => B l (p * u + (1 - p) * v)) = g at *
  have e1 : a + (b + c) - b - g = a + c - g := by clear h1 h2 signal; grind +ring
  rwa [e1]

/-- **Satz 7, schärfer als im Dokument.** Beide Messungen haben zwei Ausgänge, + und −. `A l p` heißt: Im
    Lauf l zeigt das Gerät bei A den Ausgang +, wenn er den Anteil p hat; sonst zeigt es −. Ebenso B. Bs
    Ausgang mit dem Anteil null kommt nie. Bs Ausgang + hat den Anteil u, wenn A + zeigt, und v, wenn A −
    zeigt; misst A nicht, so hat er den Anteil pu + (1−p)v. Ist das Signal, der Unterschied dieser
    Häufigkeiten bei B, nie größer als ε, so weicht bei B jede Häufigkeit um höchstens 2ε vom Anteil ab, bei
    A um höchstens 3ε, und die Häufigkeit jedes Paars von Ausgängen um höchstens 3ε von der Tafel. -/
theorem Satz7_schaerfer {L : Type} (M : Laeufe L K) (hK : Kehrwerte K) (arch : Archimedisch K)
    (e : (1 : K) ≠ 0) (A B : L → K → Prop) (hatA : ∀ p, M.hat (fun l => A l p))
    (hatB : ∀ u, M.hat (fun l => B l u)) (B0 : ∀ l, ¬ B l 0) (B1 : ∀ l, B l 1) (ε : K)
    (signal : ∀ p u v, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 → 0 ≤ v → v ≤ 1 →
      betrag (M.anteil (fun l => (A l p ∧ B l u) ∨ (¬ A l p ∧ B l v)) -
        M.anteil (fun l => B l (p * u + (1 - p) * v))) ≤ ε) :
    (∀ x, 0 ≤ x → x ≤ 1 → betrag (M.anteil (fun l => B l x) - x) ≤ 2 * ε ∧
      betrag (M.anteil (fun l => ¬ B l x) - (1 - x)) ≤ 2 * ε ∧
      betrag (M.anteil (fun l => A l x) - x) ≤ 3 * ε ∧
      betrag (M.anteil (fun l => ¬ A l x) - (1 - x)) ≤ 3 * ε) ∧
    ∀ p u, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 →
      betrag (M.anteil (fun l => A l p ∧ B l u) - p * u) ≤ 3 * ε ∧
      betrag (M.anteil (fun l => A l p ∧ ¬ B l u) - p * (1 - u)) ≤ 3 * ε ∧
      betrag (M.anteil (fun l => ¬ A l p ∧ B l u) - (1 - p) * u) ≤ 3 * ε ∧
      betrag (M.anteil (fun l => ¬ A l p ∧ ¬ B l u) - (1 - p) * (1 - u)) ≤ 3 * ε := by
  -- Vertauschen der Zeichen: Der Anteil x für + wird zum Anteil 1 − x für −
  have um : ∀ x : K, 1 - (1 - x) = x := by intro x; clear signal; grind +ring
  have m0 : ∀ x : K, x ≤ 1 → 0 ≤ 1 - x := fun x h => sub_nonneg.2 h
  have m1 : ∀ x : K, 0 ≤ x → 1 - x ≤ 1 := by
    intro x h; exact le_aus x h (um x)
  have nichtnicht : ∀ (P : Prop), ¬ ¬ P ↔ P := fun P => Classical.not_not
  -- bei A vertauscht
  have sA : ∀ p u v, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 → 0 ≤ v → v ≤ 1 →
      betrag (M.anteil (fun l => (¬ A l (1 - p) ∧ B l u) ∨ (¬ ¬ A l (1 - p) ∧ B l v)) -
        M.anteil (fun l => B l (p * u + (1 - p) * v))) ≤ ε := by
    intro p u v hp0 hp1 hu0 hu1 hv0 hv1
    have h1 := signal (1 - p) v u (m0 p hp1) (m1 p hp0) hv0 hv1 hu0 hu1
    have e1 : (1 - p) * v + (1 - (1 - p)) * u = p * u + (1 - p) * v := by
      clear h1 signal; grind +ring
    rw [e1] at h1
    rwa [M.wie (B := fun l => (A l (1 - p) ∧ B l v) ∨ (¬ A l (1 - p) ∧ B l u)) (fun l => by
      rw [nichtnicht]; exact Or.comm)]
  -- bei B vertauscht, für jedes Gerät bei A
  have sB : ∀ C : L → K → Prop, (∀ p, M.hat (fun l => C l p)) →
      (∀ p u v, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 → 0 ≤ v → v ≤ 1 →
        betrag (M.anteil (fun l => (C l p ∧ B l u) ∨ (¬ C l p ∧ B l v)) -
          M.anteil (fun l => B l (p * u + (1 - p) * v))) ≤ ε) →
      ∀ p u v, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 → 0 ≤ v → v ≤ 1 →
        betrag (M.anteil (fun l => (C l p ∧ ¬ B l (1 - u)) ∨ (¬ C l p ∧ ¬ B l (1 - v))) -
          M.anteil (fun l => ¬ B l (1 - (p * u + (1 - p) * v)))) ≤ ε := by
    intro C hatC sig p u v hp0 hp1 hu0 hu1 hv0 hv1
    have h1 := betrag_neg (sig p (1 - u) (1 - v) hp0 hp1 (m0 u hu1) (m1 u hu0) (m0 v hv1) (m1 v hv0))
    have e1 : p * (1 - u) + (1 - p) * (1 - v) = 1 - (p * u + (1 - p) * v) := by
      clear h1 signal sig; grind +ring
    rw [e1] at h1
    rw [M.wie (B := fun l => ¬ ((C l p ∧ B l (1 - u)) ∨ (¬ C l p ∧ B l (1 - v)))) (fun l => by
      by_cases h : C l p <;> simp [h]), M.gegenteil (hatB _),
      M.gegenteil (M.oder (M.und _ _ (hatC p) (hatB _)) (M.und _ _ (M.nicht _ (hatC p)) (hatB _)))]
    generalize M.anteil (fun l => (C l p ∧ B l (1 - u)) ∨ (¬ C l p ∧ B l (1 - v))) = a at *
    generalize M.anteil (fun l => B l (1 - (p * u + (1 - p) * v))) = b at *
    have e2 : 1 - a - (1 - b) = -(a - b) := by clear h1 signal sig e1; grind +ring
    rwa [e2]
  have hatA' : ∀ p, M.hat (fun l => ¬ A l (1 - p)) := fun p => M.nicht _ (hatA _)
  have hatB' : ∀ p, M.hat (fun l => ¬ B l (1 - p)) := fun p => M.nicht _ (hatB _)
  have B0' : ∀ l, ¬ ¬ B l (1 - 0) := by
    intro l; rw [nichtnicht, CommRing.sub_eq_add_neg, CommRing.neg_zero, CommRing.add_zero]; exact B1 l
  have B1' : ∀ l, ¬ B l (1 - 1) := by intro l; rw [CommRing.sub_self]; exact B0 l
  have t1 := Satz7_plus M hK arch e A B hatA hatB B0 B1 ε signal
  have t2 := Satz7_plus M hK arch e A (fun l u => ¬ B l (1 - u)) hatA hatB' B0' B1' ε
    (sB A hatA signal)
  have t3 := Satz7_plus M hK arch e (fun l p => ¬ A l (1 - p)) B hatA' hatB B0 B1 ε sA
  have t4 := Satz7_plus M hK arch e (fun l p => ¬ A l (1 - p)) (fun l u => ¬ B l (1 - u)) hatA' hatB'
    B0' B1' ε (sB (fun l p => ¬ A l (1 - p)) hatA' sA)
  have n1 := one_nonneg (K := K)
  have l1 := le_refl (1 : K)
  refine ⟨fun x hx0 hx1 => ⟨t1.1 x hx0 hx1, ?_, ?_, ?_⟩, fun p u hp0 hp1 hu0 hu1 =>
    ⟨t1.2 p u hp0 hp1 hu0 hu1, ?_, ?_, ?_⟩⟩
  · have h := t2.1 (1 - x) (m0 x hx1) (m1 x hx0)
    simpa only [um] using h
  · -- bei A: Paare, in denen B den Anteil 1 hat
    have h := t1.2 x 1 hx0 hx1 n1 l1
    rwa [M.wie (B := fun l => A l x) (fun l => ⟨(·.1), fun h' => ⟨h', B1 l⟩⟩), CommRing.mul_one] at h
  · have h := t3.2 (1 - x) 1 (m0 x hx1) (m1 x hx0) n1 l1
    simp only [um] at h
    rwa [M.wie (B := fun l => ¬ A l x) (fun l => ⟨(·.1), fun h' => ⟨h', B1 l⟩⟩), CommRing.mul_one] at h
  · have h := t2.2 p (1 - u) hp0 hp1 (m0 u hu1) (m1 u hu0)
    simpa only [um] using h
  · have h := t3.2 (1 - p) u (m0 p hp1) (m1 p hp0) hu0 hu1
    simpa only [um] using h
  · have h := t4.2 (1 - p) (1 - u) (m0 p hp1) (m1 p hp0) (m0 u hu1) (m1 u hu0)
    simpa only [um] using h

/-- **Satz 7**, wie er im Dokument steht: Ist das größte Signal bei B gleich ε, so weicht die Häufigkeit
    jedes Ausgangs, bei A und bei B, um höchstens 4ε vom Anteil ab und die Häufigkeit jedes Paars von
    Ausgängen um höchstens 5ε von der Tafel. -/
theorem Satz7 {L : Type} (M : Laeufe L K) (hK : Kehrwerte K) (arch : Archimedisch K)
    (e : (1 : K) ≠ 0) (A B : L → K → Prop) (hatA : ∀ p, M.hat (fun l => A l p))
    (hatB : ∀ u, M.hat (fun l => B l u)) (B0 : ∀ l, ¬ B l 0) (B1 : ∀ l, B l 1) (ε : K)
    (signal : ∀ p u v, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 → 0 ≤ v → v ≤ 1 →
      betrag (M.anteil (fun l => (A l p ∧ B l u) ∨ (¬ A l p ∧ B l v)) -
        M.anteil (fun l => B l (p * u + (1 - p) * v))) ≤ ε) :
    (∀ x, 0 ≤ x → x ≤ 1 → betrag (M.anteil (fun l => B l x) - x) ≤ 4 * ε ∧
      betrag (M.anteil (fun l => ¬ B l x) - (1 - x)) ≤ 4 * ε ∧
      betrag (M.anteil (fun l => A l x) - x) ≤ 4 * ε ∧
      betrag (M.anteil (fun l => ¬ A l x) - (1 - x)) ≤ 4 * ε) ∧
    ∀ p u, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 →
      betrag (M.anteil (fun l => A l p ∧ B l u) - p * u) ≤ 5 * ε ∧
      betrag (M.anteil (fun l => A l p ∧ ¬ B l u) - p * (1 - u)) ≤ 5 * ε ∧
      betrag (M.anteil (fun l => ¬ A l p ∧ B l u) - (1 - p) * u) ≤ 5 * ε ∧
      betrag (M.anteil (fun l => ¬ A l p ∧ ¬ B l u) - (1 - p) * (1 - u)) ≤ 5 * ε := by
  obtain ⟨h1, h2⟩ := Satz7_schaerfer M hK arch e A B hatA hatB B0 B1 ε signal
  have hε : 0 ≤ ε := le_trans (betrag_nonneg _)
    (signal 0 0 0 (le_refl 0) one_nonneg (le_refl 0) one_nonneg (le_refl 0) one_nonneg)
  have w : ∀ a b : Nat, a ≤ b → (OfNat.ofNat (α := K) a) * ε ≤ OfNat.ofNat (α := K) b * ε :=
    fun a b h => mul_le_right hε (zahl_le h)
  have w1 : 2 * ε ≤ 4 * ε := w 2 4 (by decide)
  have w2 : 3 * ε ≤ 4 * ε := w 3 4 (by decide)
  have w3 : 3 * ε ≤ 5 * ε := w 3 5 (by decide)
  refine ⟨fun x hx0 hx1 => ?_, fun p u hp0 hp1 hu0 hu1 => ?_⟩
  · obtain ⟨a, b, c, d⟩ := h1 x hx0 hx1
    exact ⟨le_trans a w1, le_trans b w1, le_trans c w2, le_trans d w2⟩
  · obtain ⟨a, b, c, d⟩ := h2 p u hp0 hp1 hu0 hu1
    exact ⟨le_trans a w3, le_trans b w3, le_trans c w3, le_trans d w3⟩

end

/-! ## Satz 3 (Hauptsatz) -/

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Ein Gerät mit n Ausgängen: z l p ist der Ausgang, den es im Lauf l zeigt, wenn ihm die Anteile p
    vorliegen. Verlangt ist nur, was aus der Regel (426regel) folgt: Es zeigt einen der n Ausgänge und
    nie einen mit dem Anteil null. -/
def Geraet {L : Type} (n : Nat) (z : L → (Nat → K) → Nat) : Prop :=
  ∀ l p, Anteile n p → z l p < n ∧ 0 < p (z l p)

/-- Wer nach der Regel entscheidet, ist ein solches Gerät, gleich wie Gleichstände entschieden
    werden; q l sind die inneren Anteile im Lauf l. -/
theorem Regel_ist_Geraet {L : Type} (n : Nat) (q : L → Nat → K) (z : L → (Nat → K) → Nat)
    (h : ∀ l p, Anteile n p → z l p < n ∧ Kleinster n (q l) p (z l p)) : Geraet n z :=
  fun l p hp => ⟨(h l p hp).1, (h l p hp).2.1⟩

/-- (N): Am zweiten Teilchen ist bei keinem Zustand zu merken, ob am ersten schon gemessen wurde. Die
    Tafel hat die Zeilensummen p_i und die hochgerechneten Zeilen r_i. In den Läufen M misst A zuerst und
    zeigt zA l p, dann entscheidet Bs Gerät in dieser Zeile. In den Läufen M' misst A nicht, und Bs Gerät
    entscheidet mit den Spaltensummen Σ_i p_i·r_i. Verlangt ist für jeden Ausgang j bei B dieselbe
    Häufigkeit, das ist Gleichung (426N). -/
def KeinSignal {L L' : Type} (M : Laeufe L K) (M' : Laeufe L' K) (n m : Nat)
    (zA zB : L → (Nat → K) → Nat) (zB' : L' → (Nat → K) → Nat) : Prop :=
  ∀ (p : Nat → K) (r : Nat → Nat → K), Anteile n p → (∀ i, i < n → Anteile m (r i)) →
    ∀ j, j < m → M.anteil (fun l => zB l (r (zA l p)) = j) =
      M'.anteil (fun l => zB' l (fun b => summe n (fun i => p i * r i b)) = j)

/-- Die Aufteilung (x, 1 − x, 0, …, 0). -/
def zwei (x : K) : Nat → K := fun i => if i = 0 then x else if i = 1 then 1 - x else 0

/-- Sie ist eine Aufteilung der Eins, sobald es wenigstens zwei Ausgänge gibt. -/
theorem zwei_Anteile (n : Nat) (hn : 2 ≤ n) (x : K) (h0 : 0 ≤ x) (h1 : x ≤ 1) :
    Anteile n (zwei x) := by
  refine ⟨fun i _ => ?_, ?_, fun i hi => ?_⟩
  · unfold zwei; split
    · exact h0
    · split
      · exact sub_nonneg.2 h1
      · exact le_refl 0
  · obtain ⟨m, rfl⟩ : ∃ m, n = m + 2 := ⟨n - 2, by omega⟩
    clear hn
    induction m with
    | zero =>
      show (0 : K) + x + (1 - x) = 1
      clear h0 h1; grind +ring
    | succ m ih =>
      show summe (m + 2) (zwei x) + zwei x (m + 2) = 1
      rw [ih]
      exact CommRing.add_zero _
  · show (if i = 0 then x else if i = 1 then 1 - x else 0) = 0
    rw [if_neg (by omega), if_neg (by omega)]

/-- Mischt man Zeilen mit den Gewichten p, so entsteht wieder eine Aufteilung der Eins. -/
theorem mischen (n m : Nat) (p : Nat → K) (r : Nat → Nat → K) (hp : Anteile n p)
    (hr : ∀ i, i < n → Anteile m (r i)) : Anteile m (fun b => summe n (fun i => p i * r i b)) := by
  refine ⟨fun b hb => summe_nonneg n _ (fun i hi => mul_nonneg (hp.nonneg i hi) ((hr i hi).nonneg b hb)),
    ?_, fun b hb => ?_⟩
  · rw [summe_tausch, ← hp.eins]
    exact summe_gleich n _ _ (fun i hi => by rw [summe_mal, (hr i hi).eins, CommRing.mul_one])
  · refine (summe_gleich n _ (fun _ => 0) (fun i hi => ?_)).trans (summe_null n)
    rw [(hr i hi).sonst b hb, CommRing.mul_zero]

omit [Geordnet K] in
/-- Hat nur der Ausgang a einen anderen Wert als die übrigen, so ist die Mischung p_a·u + (1 − p_a)·v. -/
theorem summe_wahl (n : Nat) (p : Nat → K) (hp : summe n p = 1) (a : Nat) (ha : a < n) (u v : K) :
    summe n (fun i => p i * if i = a then u else v) = p a * u + (1 - p a) * v := by
  have h1 : summe n (fun i => p i * if i = a then u else v) =
      summe n (fun i => v * p i + if i = a then p a * (u - v) else 0) :=
    summe_gleich n _ _ (fun i _ => by
      by_cases h : i = a
      · subst h; simp only [if_true]; clear hp; grind +ring
      · simp only [if_neg h]; clear hp; grind +ring)
  rw [h1, summe_plus, summe_mal, hp, summe_eines n a _ ha (fun i _ h => if_neg h)]
  simp only [if_true]
  clear hp h1
  grind +ring

/-- Kein Anteil ist größer als 1. -/
theorem Anteile.le_eins {n : Nat} {p : Nat → K} (hp : Anteile n p) (a : Nat) (ha : a < n) : p a ≤ 1 := by
  have h1 := summe_nonneg n (ohne a p) (fun i hi => by
    unfold ohne; split
    · exact le_refl 0
    · exact hp.nonneg i hi)
  rw [summe_ohne n a ha, hp.eins] at h1
  exact sub_nonneg.1 h1

/-- Jede Aufteilung s ist eine Mischung aus e_j mit dem Gewicht s_j und einer Aufteilung, die bei j
    null hat. -/
theorem abspalten (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (m : Nat) (hm : 2 ≤ m) (s : Nat → K)
    (hs : Anteile m s) (j : Nat) (hj : j < m) : ∃ s', Anteile m s' ∧ s' j = 0 ∧
      ∀ b, s j * eins j b + (1 - s j) * s' b = s b := by
  have h1 := summe_ohne m j hj s
  rw [hs.eins] at h1
  have h2 : ∀ i, i < m → 0 ≤ ohne j s i := fun i hi => by
    unfold ohne; split
    · exact le_refl 0
    · exact hs.nonneg i hi
  rcases (Geordnet.kleiner_gleich _ _).1 (sub_nonneg.2 (hs.le_eins j hj)) with h3 | h3
  · obtain ⟨u, hu, hu0⟩ := kehrwert hK e h3
    refine ⟨fun b => u * ohne j s b, ⟨fun i hi => mul_nonneg (le_of_lt hu0) (h2 i hi), ?_, ?_⟩, ?_, ?_⟩
    · rw [summe_mal, h1, CommRing.mul_comm, hu]
    · intro i hi
      have : ohne j s i = 0 := by unfold ohne; split; rfl; exact hs.sonst i hi
      rw [this, CommRing.mul_zero]
    · simp only [ohne, if_true, CommRing.mul_zero]
    · intro b
      by_cases hb : b = j
      · subst hb
        simp only [ohne, eins, if_true, CommRing.mul_zero, CommRing.mul_one, CommRing.add_zero]
      · simp only [ohne, eins, if_neg hb, CommRing.mul_zero, CommRing.zero_add]
        rw [← CommRing.mul_assoc, hu, CommRing.one_mul]
  · -- der ganze Anteil liegt bei j
    have h4 := summe_null_glied m (ohne j s) h2 (by rw [h1]; exact h3.symm)
    have hsj : s j = 1 := (CommRing.sub_eq_zero_iff.1 h3.symm).symm
    obtain ⟨j', hj', hjj⟩ : ∃ j', j' < m ∧ j ≠ j' := by
      by_cases h : j = 0
      · exact ⟨1, by omega, by omega⟩
      · exact ⟨0, by omega, h⟩
    refine ⟨eins j', ecke_Anteile m j' hj', if_neg hjj, fun b => ?_⟩
    rw [← h3, CommRing.zero_mul, CommRing.add_zero, hsj, CommRing.one_mul]
    by_cases hb : b = j
    · subst hb; rw [hsj]; exact if_pos rfl
    · rw [show (eins j b : K) = 0 from if_neg hb]
      rcases Nat.lt_or_ge b m with h5 | h5
      · have := h4 b h5
        simp only [ohne, if_neg hb] at this
        exact this.symm
      · exact (hs.sonst b h5).symm

section
variable {L L' : Type} {M : Laeufe L K} {M' : Laeufe L' K} {n m : Nat}
  {zA zB : L → (Nat → K) → Nat} {zB' : L' → (Nat → K) → Nat}

/-- Schritt 1, erster Teil: Hat die Zeile a ihren ganzen Anteil bei j und haben alle anderen Zeilen dort
    null, so zeigt B genau dann j, wenn A a zeigt. Also ist die Häufigkeit des Ausgangs a bei A gleich der
    Häufigkeit des Ausgangs j bei B, sobald die beiden Anteile gleich sind. -/
theorem Satz3_Vergleich (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (hm : 2 ≤ m) (gB : Geraet m zB)
    (N : KeinSignal M M' n m zA zB zB') (p s : Nat → K) (hp : Anteile n p) (hs : Anteile m s)
    (a j : Nat) (ha : a < n) (hj : j < m) (h : p a = s j) :
    M.anteil (fun l => zA l p = a) = M'.anteil (fun l => zB' l s = j) := by
  obtain ⟨s', hs', hs'j, hmix⟩ := abspalten hK e m hm s hs j hj
  have h1 := N p (fun i => if i = a then eins j else s') hp (fun i _ => by
    simp only; split
    · exact ecke_Anteile m j hj
    · exact hs') j hj
  have h2 : (fun b => summe n (fun i => p i * (if i = a then eins j else s') b)) = s := by
    funext b
    rw [← hmix b, ← h, ← summe_wahl n p hp.eins a ha]
    exact summe_gleich n _ _ (fun i _ => by split <;> rfl)
  rw [h2] at h1
  rw [← h1]
  refine M.wie (fun l => ?_)
  by_cases hl : zA l p = a
  · simp only [if_pos hl]
    have h3 := (gB l _ (ecke_Anteile m j hj)).2
    refine ⟨fun _ => ?_, fun _ => hl⟩
    by_cases h4 : zB l (eins j) = j
    · exact h4
    · rw [show (eins j (zB l (eins j)) : K) = 0 from if_neg h4] at h3
      exact absurd h3 (Geordnet.nicht_selbst 0)
  · simp only [if_neg hl]
    refine ⟨fun h' => absurd h' hl, fun h4 => ?_⟩
    have h3 := (gB l _ hs').2
    rw [h4, hs'j] at h3
    exact absurd h3 (Geordnet.nicht_selbst 0)

/-- Schritt 1, zweiter Teil: Haben alle Zeilen außer a bei j null, so bleibt links in (426N) nur
    K_aj(p; r), und rechts steht Bs Häufigkeit für eine Aufteilung mit dem Eintrag p_a·r_j bei j. -/
theorem Satz3_eine_Zeile (hm : 2 ≤ m) (gB : Geraet m zB) (N : KeinSignal M M' n m zA zB zB')
    (p r : Nat → K) (hp : Anteile n p) (hr : Anteile m r) (a j : Nat) (ha : a < n) (hj : j < m) :
    ∃ s, Anteile m s ∧ s j = p a * r j ∧
      M.anteil (fun l => zA l p = a ∧ zB l r = j) = M'.anteil (fun l => zB' l s = j) := by
  obtain ⟨j', hj', hjj⟩ : ∃ j', j' < m ∧ j ≠ j' := by
    by_cases h : j = 0
    · exact ⟨1, by omega, by omega⟩
    · exact ⟨0, by omega, h⟩
  have hrow : ∀ i, i < n → Anteile m ((fun i => if i = a then r else eins j') i) := fun i _ => by
    simp only; split
    · exact hr
    · exact ecke_Anteile m j' hj'
  have h1 := N p (fun i => if i = a then r else eins j') hp hrow j hj
  refine ⟨_, mischen n m p _ hp hrow, ?_, ?_⟩
  · rw [summe_gleich n _ (fun i => p i * if i = a then r j else 0) (fun i _ => by
      by_cases hi : i = a
      · simp only [if_pos hi]
      · simp only [if_neg hi]
        rw [show (eins j' j : K) = 0 from if_neg hjj]), summe_wahl n p hp.eins a ha,
      CommRing.mul_zero, CommRing.add_zero]
  · rw [← h1]
    refine M.wie (fun l => ?_)
    by_cases hl : zA l p = a
    · simp only [hl, if_true, true_and]
    · simp only [hl, if_false, false_and, false_iff]
      intro h4
      have h3 := (gB l _ (ecke_Anteile m j' hj')).2
      rw [h4, show (eins j' j : K) = 0 from if_neg hjj] at h3
      exact absurd h3 (Geordnet.nicht_selbst 0)

/-- Satz 3, Schritt 1: Nur der eigene Anteil zählt. Es gibt eine Funktion g, sodass jeder Ausgang bei A
    und jeder bei B mit dem Anteil x in g(x) der Läufe kommt und K_ij(p; r) = g(p_i·r_j) ist. -/
theorem Satz3_Schritt1 (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (hn : 2 ≤ n) (hm : 2 ≤ m)
    (gB : Geraet m zB) (N : KeinSignal M M' n m zA zB zB') : ∃ g : K → K,
      (g = fun x => M'.anteil (fun l => zB' l (zwei x) = 0)) ∧
      (∀ p a, Anteile n p → a < n → M.anteil (fun l => zA l p = a) = g (p a)) ∧
      (∀ s j, Anteile m s → j < m → M'.anteil (fun l => zB' l s = j) = g (s j)) ∧
      ∀ p r a j, Anteile n p → Anteile m r → a < n → j < m →
        M.anteil (fun l => zA l p = a ∧ zB l r = j) = g (p a * r j) := by
  have hA : ∀ p a, Anteile n p → a < n →
      M.anteil (fun l => zA l p = a) = M'.anteil (fun l => zB' l (zwei (p a)) = 0) :=
    fun p a hp ha => Satz3_Vergleich hK e hm gB N p (zwei (p a)) hp
      (zwei_Anteile m hm _ (hp.nonneg a ha) (hp.le_eins a ha)) a 0 ha (by omega) rfl
  have hB : ∀ s j, Anteile m s → j < m →
      M'.anteil (fun l => zB' l s = j) = M'.anteil (fun l => zB' l (zwei (s j)) = 0) := by
    intro s j hs hj
    have hx := zwei_Anteile n hn (s j) (hs.nonneg j hj) (hs.le_eins j hj)
    rw [← Satz3_Vergleich hK e hm gB N (zwei (s j)) s hx hs 0 j (by omega) hj rfl]
    exact hA _ 0 hx (by omega)
  refine ⟨_, rfl, hA, hB, fun p r a j hp hr ha hj => ?_⟩
  obtain ⟨s, hs, h1, h2⟩ := Satz3_eine_Zeile hm gB N p r hp hr a j ha hj
  rw [h2, hB s j hs hj, h1]

/-- Satz 3, Schritte 1 und 2: Aus (N) folgt, dass jede Häufigkeit gleich dem Anteil ist. Misst A, so
    zeigen A den Ausgang i und B den Ausgang j zusammen im Anteil p_i·r_j; misst A nicht, so zeigt B den
    Ausgang j im Anteil r_j. Dafür braucht es g(x) + g(y) = g(x + y), 0 ≤ g ≤ 1 und g(1) = 1, aber keine
    Stetigkeit. Von A ist nur verlangt, dass es einen der n Ausgänge zeigt und nie einen mit dem Anteil
    null; A darf deshalb auch für mehrere frühere Teilchen zusammen stehen (Schritt 5). -/
theorem Satz3_Schritt2 (hK : Kehrwerte K) (arch : Archimedisch K) (e : (1 : K) ≠ 0) (hn : 2 ≤ n)
    (hm : 2 ≤ m) (gA : Geraet n zA) (gB : Geraet m zB) (gB' : Geraet m zB')
    (hatA : ∀ p i, Anteile n p → M.hat (fun l => zA l p = i))
    (hatB : ∀ r j, Anteile m r → M.hat (fun l => zB l r = j))
    (hatB' : ∀ r j, Anteile m r → M'.hat (fun l => zB' l r = j))
    (N : KeinSignal M M' n m zA zB zB') :
    (∀ p r i j, Anteile n p → Anteile m r → i < n → j < m →
      M.anteil (fun l => zA l p = i ∧ zB l r = j) = p i * r j) ∧
    ∀ r j, Anteile m r → j < m → M'.anteil (fun l => zB' l r = j) = r j := by
  obtain ⟨g, hg, hA, hB, hAB⟩ := Satz3_Schritt1 hK e hn hm gB N
  have n0 := le_refl (0 : K)
  have n1 := one_nonneg (K := K)
  have z0 : ∀ x : K, zwei x 0 = x := fun x => rfl
  have g0 : g 0 = 0 := by
    rw [hg]
    have hx := zwei_Anteile m hm (0 : K) n0 n1
    refine M'.nie (hatB' _ 0 hx) (fun l h => ?_)
    have h1 := (gB' l _ hx).2
    rw [h, z0] at h1
    exact Geordnet.nicht_selbst 0 h1
  have g1 : g 1 = 1 := by
    rw [hg]
    have hx := zwei_Anteile m hm (1 : K) n1 (le_refl 1)
    refine M'.immer (fun l => ?_)
    have h1 := (gB' l _ hx).2
    by_cases h2 : zB' l (zwei 1) = 0
    · exact h2
    · have h3 : (zwei 1 (zB' l (zwei 1)) : K) = 0 := by
        show (if _ then _ else if _ then _ else _) = _
        rw [if_neg h2]; split
        · exact CommRing.sub_self 1
        · rfl
      rw [h3] at h1
      exact absurd h1 (Geordnet.nicht_selbst 0)
  have gb : ∀ x, 0 ≤ x → x ≤ 1 → 0 ≤ g x ∧ g x ≤ 1 := by
    intro x hx0 hx1
    rw [hg]
    have h := hatB' _ 0 (zwei_Anteile m hm x hx0 hx1)
    exact ⟨M'.nonneg _ h, M'.hoechstens_eins h⟩
  -- g(x) + g(y) = g(x + y)
  have gadd : ∀ x y, 0 ≤ x → 0 ≤ y → x + y ≤ 1 → g (x + y) = g x + g y := by
    intro x y hx hy hxy
    have hx1 : x ≤ 1 := by
      have := add_le (le_refl x) hy; rw [CommRing.add_zero] at this; exact le_trans this hxy
    have hy1 : y ≤ 1 - x := le_aus (1 - (x + y)) (sub_nonneg.2 hxy) (by
      clear hxy gb g0 g1 hA hB hAB hg; grind +ring)
    obtain ⟨t, ht0, ht1, ht⟩ : ∃ t, 0 ≤ t ∧ t ≤ 1 ∧ (1 - x) * t = y := by
      rcases (Geordnet.kleiner_gleich _ _).1 (sub_nonneg.2 hx1) with h1 | h1
      · obtain ⟨u, hu, hu0⟩ := kehrwert hK e h1
        have h2 : (1 - x) * (u * y) = y := by rw [← CommRing.mul_assoc, hu, CommRing.one_mul]
        refine ⟨u * y, mul_nonneg (le_of_lt hu0) hy, ?_, h2⟩
        apply le_of_mul_le h1
        rwa [h2, CommRing.mul_one]
      · refine ⟨0, n0, n1, ?_⟩
        rw [CommRing.mul_zero]
        rw [← h1] at hy1
        exact (le_antisymm hy1 hy).symm
    -- zwei Zeilen: e_0 mit dem Gewicht x und (t, 1 − t) mit dem Gewicht 1 − x
    have hp := zwei_Anteile n hn x hx hx1
    have ht' := zwei_Anteile m hm t ht0 ht1
    have he := ecke_Anteile (K := K) m 0 (by omega)
    have hrow : ∀ i, i < n → Anteile m ((fun i => if i = 0 then eins 0 else zwei t) i) :=
      fun i _ => by
        simp only; split
        · exact he
        · exact ht'
    have h1 := N (zwei x) (fun i => if i = 0 then eins 0 else zwei t) hp hrow 0 (by omega)
    rw [hB _ 0 (mischen n m _ _ hp hrow) (by omega)] at h1
    have h2 : summe n (fun i => zwei x i * (if i = 0 then eins 0 else zwei t) 0) = x + y := by
      rw [summe_gleich n _ (fun i => zwei x i * if i = 0 then 1 else t) (fun i _ => by
        by_cases hi : i = 0
        · simp only [if_pos hi]; rfl
        · simp only [if_neg hi]; rfl), summe_wahl n _ hp.eins 0 (by omega), z0, ht, CommRing.mul_one]
    rw [h2] at h1
    rw [← h1]
    have h3 := hAB (zwei x) (eins 0) 0 0 hp he (by omega) (by omega)
    have h4 := hAB (zwei x) (zwei t) 1 0 hp ht' (by omega) (by omega)
    rw [show (eins 0 0 : K) = 1 from rfl, z0, CommRing.mul_one] at h3
    rw [z0, show zwei x 1 = 1 - x from rfl, ht] at h4
    rw [← h3, ← h4, ← M.plus _ _ (M.und _ _ (hatA _ 0 hp) (hatB _ 0 he))
      (M.und _ _ (hatA _ 1 hp) (hatB _ 0 ht')) (fun l h h' => by have := h.1; have := h'.1; omega)]
    refine M.wie (fun l => ?_)
    have h5 := (gA l _ hp).2
    have h6 : zA l (zwei x) = 0 ∨ zA l (zwei x) = 1 := by
      by_cases a0 : zA l (zwei x) = 0
      · exact Or.inl a0
      · by_cases a1 : zA l (zwei x) = 1
        · exact Or.inr a1
        · rw [show (zwei x (zA l (zwei x)) : K) = 0 by
            show (if _ then _ else if _ then _ else _) = _
            rw [if_neg a0, if_neg a1]] at h5
          exact absurd h5 (Geordnet.nicht_selbst 0)
    rcases h6 with h6 | h6 <;> simp [h6]
  -- also g(x) = x
  have gx : ∀ x, 0 ≤ x → x ≤ 1 → g x = x := by
    intro x hx0 hx1
    have h1 := fast_additiv arch (fun x => g x - x) 0 (by show g 0 - 0 = 0; rw [g0, CommRing.sub_self])
      (by show g 1 - 1 = 0; rw [g1, CommRing.sub_self]) (fun y hy0 hy1 => by
        obtain ⟨h2, h3⟩ := gb y hy0 hy1
        refine betrag_le.2 ⟨?_, ?_⟩
        · refine le_aus (g y + (1 - y)) (add_nonneg h2 (sub_nonneg.2 hy1)) ?_
          clear h2 h3 gb g0 g1 hA hB hAB hg gadd; grind +ring
        · refine le_aus ((1 - g y) + y) (add_nonneg (sub_nonneg.2 h3) hy0) ?_
          clear h2 h3 gb g0 g1 hA hB hAB hg gadd; grind +ring) (fun y z hy hz hyz => by
        have e1 : g (y + z) - (y + z) - (g y - y) - (g z - z) = 0 := by
          rw [gadd y z hy hz hyz]
          clear gb g0 g1 hA hB hAB hg gadd; grind +ring
        rw [e1]
        exact betrag_le.2 ⟨by rw [CommRing.neg_zero]; exact n0, n0⟩) x hx0 hx1
    have h2 := betrag_le.1 h1
    rw [CommRing.add_zero, CommRing.neg_zero] at h2
    exact CommRing.sub_eq_zero_iff.1 (le_antisymm h2.2 h2.1)
  constructor
  · intro p r i j hp hr hi hj
    rw [hAB p r i j hp hr hi hj]
    refine gx _ (mul_nonneg (hp.nonneg i hi) (hr.nonneg j hj)) ?_
    have := mul_le (hp.nonneg i hi) (hp.le_eins i hi) (hr.nonneg j hj) (hr.le_eins j hj)
    rwa [CommRing.mul_one] at this
  · intro r j hr hj
    rw [hB r j hr hj]
    exact gx _ (hr.nonneg j hj) (hr.le_eins j hj)

end
end

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Satz 3, Schritt 4: Ist bei A und B jede Häufigkeit gleich dem Anteil, p_i·r_j für beide zusammen und
    r_j für B allein, so gilt (N), denn die Anteile addieren sich von selbst. -/
theorem Satz3_Schritt4 {L L' : Type} (M : Laeufe L K) (M' : Laeufe L' K) (n m : Nat)
    (zA zB : L → (Nat → K) → Nat) (zB' : L' → (Nat → K) → Nat) (hn : 0 < n) (gA : Geraet n zA)
    (hatA : ∀ p i, Anteile n p → M.hat (fun l => zA l p = i))
    (hatB : ∀ r j, Anteile m r → M.hat (fun l => zB l r = j))
    (h1 : ∀ p r i j, Anteile n p → Anteile m r → i < n → j < m →
      M.anteil (fun l => zA l p = i ∧ zB l r = j) = p i * r j)
    (h2 : ∀ r j, Anteile m r → j < m → M'.anteil (fun l => zB' l r = j) = r j) :
    KeinSignal M M' n m zA zB zB' := by
  intro p r hp hr j hj
  rw [h2 _ j (mischen n m p r hp hr) hj]
  rw [(M.stueckweise (fun l => zA l p) n (fun i l => zB l (r i) = j) (fun i _ => hatA p i hp)
    (fun i hi => hatB (r i) j (hr i hi)) (fun l => (gA l p hp).1) hn).2]
  exact summe_gleich n _ _ (fun i hi => h1 p (r i) i j hp (hr i hi) hi hj)

/-- **Satz 3** für jede Zahl n ≥ 2 und m ≥ 2 von Ausgängen, in Häufigkeiten: (N) gilt genau dann, wenn
    die Geräte jede Häufigkeit gleich dem Anteil machen, bei A und B zusammen p_i·r_j und bei B allein
    r_j. Von rechts nach links ist das Schritt 4, von links nach rechts sind es die Schritte 1 und 2. -/
theorem Satz3 {L L' : Type} (M : Laeufe L K) (M' : Laeufe L' K) (n m : Nat)
    (zA zB : L → (Nat → K) → Nat) (zB' : L' → (Nat → K) → Nat) (hK : Kehrwerte K)
    (arch : Archimedisch K) (e : (1 : K) ≠ 0) (hn : 2 ≤ n)
    (hm : 2 ≤ m) (gA : Geraet n zA) (gB : Geraet m zB) (gB' : Geraet m zB')
    (hatA : ∀ p i, Anteile n p → M.hat (fun l => zA l p = i))
    (hatB : ∀ r j, Anteile m r → M.hat (fun l => zB l r = j))
    (hatB' : ∀ r j, Anteile m r → M'.hat (fun l => zB' l r = j)) :
    KeinSignal M M' n m zA zB zB' ↔
      (∀ p r i j, Anteile n p → Anteile m r → i < n → j < m →
        M.anteil (fun l => zA l p = i ∧ zB l r = j) = p i * r j) ∧
      ∀ r j, Anteile m r → j < m → M'.anteil (fun l => zB' l r = j) = r j := by
  exact ⟨Satz3_Schritt2 hK arch e hn hm gA gB gB' hatA hatB hatB',
    fun h => Satz3_Schritt4 M M' n m zA zB zB' (by omega) gA hatA hatB h.1 h.2⟩

/-- Satz 3, Schritt 4, für jede Zahl von Ausgängen: Sind die Lagen der beiden Geräte gleichmäßig verteilt
    und voneinander unabhängig, in den Läufen M' ohne Messung bei A ebenso die von B, so ist bei B nie zu
    merken, ob A gemessen hat, es gilt also (N). Das Gerät bei A hat die Nummer 0, das bei B die 1. -/
theorem Satz3_G_gibt_N {L L' : Type} (M : Laeufe L K) (M' : Laeufe L' K) (hK : Kehrwerte K)
    (e : (1 : K) ≠ 0) (d : Nat → Nat) (hn : 0 < d 0)
    (q : Nat → L → Nat → K) (hq : ∀ m l, Anteile (d m) (q m l)) (G : Gleichmaessig_unabhaengig M d q)
    (q' : L' → Nat → K) (hq' : ∀ l, Anteile (d 1) (q' l)) (G' : Gleichmaessig_n M' (d 1) q')
    (z : Nat → L → (Nat → K) → Nat) (z' : L' → (Nat → K) → Nat)
    (regel : ∀ m l p, Anteile (d m) p → z m l p < d m ∧ Kleinster (d m) (q m l) p (z m l p))
    (regel' : ∀ l p, Anteile (d 1) p → z' l p < d 1 ∧ Kleinster (d 1) (q' l) p (z' l p))
    (hat : ∀ m p i, Anteile (d m) p → M.hat (fun l => z m l p = i))
    (hat' : ∀ p i, Anteile (d 1) p → M'.hat (fun l => z' l p = i)) :
    KeinSignal M M' (d 0) (d 1) (z 0) (z 1) z' := by
  have U := G_gibt_Produkt M hK e d q hq G z regel hat
  refine Satz3_Schritt4 M M' (d 0) (d 1) (z 0) (z 1) z' hn (Regel_ist_Geraet _ _ _ (regel 0)) (hat 0)
    (hat 1) (fun p r i j hp hr hi hj => ?_) (fun r j hr hj =>
      Satz1_genuegt M' hK e (d 1) q' hq' G' z' regel' hat' r hr j hj)
  have h1 := U [(0, p, i), (1, r, j)] (by show [0, 1].Nodup; decide) (by
    intro t ht
    simp only [List.mem_cons, List.not_mem_nil, or_false] at ht
    rcases ht with rfl | rfl
    · exact ⟨hp, hi⟩
    · exact ⟨hr, hj⟩)
  rw [show produkt [(0, p, i), (1, r, j)] = p i * (r j * 1) from rfl, CommRing.mul_one] at h1
  rw [← h1]
  refine M.wie (fun l => ?_)
  simp only [List.mem_cons, List.not_mem_nil, or_false, forall_eq_or_imp, forall_eq]

/-- Satz 3, Schritt 3, für jede Zahl von Ausgängen, soweit er ohne den Rauminhalt beliebiger Körper
    auskommt: Gilt (N), so liegen die inneren Anteile q bei A und y bei B zusammen genau im Anteil
    p_i·r_j der Läufe in den Teilkörpern, bei denen die Ecke e_i durch p und die Ecke e_j durch r ersetzt
    ist. Das ist das Produkt der beiden Rauminhalte, also gleichmäßig verteilt und unabhängig für alle
    solchen Teilkörper. In den Läufen M', in denen A nicht misst, gilt für Bs Lagen y' dasselbe allein. -/
theorem Satz3_Schritt3 {L L' : Type} (M : Laeufe L K) (M' : Laeufe L' K) (hK : Kehrwerte K)
    (arch : Archimedisch K) (e : (1 : K) ≠ 0) (n m : Nat) (hn : 2 ≤ n) (hm : 2 ≤ m)
    (q y : L → Nat → K) (y' : L' → Nat → K) (hq : ∀ l, Anteile n (q l)) (hy : ∀ l, Anteile m (y l))
    (hy' : ∀ l, Anteile m (y' l)) (zA zB : L → (Nat → K) → Nat) (zB' : L' → (Nat → K) → Nat)
    (rA : ∀ l p, Anteile n p → zA l p < n ∧ Kleinster n (q l) p (zA l p))
    (rB : ∀ l p, Anteile m p → zB l p < m ∧ Kleinster m (y l) p (zB l p))
    (rB' : ∀ l p, Anteile m p → zB' l p < m ∧ Kleinster m (y' l) p (zB' l p))
    (hatA : ∀ p i, Anteile n p → M.hat (fun l => zA l p = i))
    (hatB : ∀ r j, Anteile m r → M.hat (fun l => zB l r = j))
    (hatB' : ∀ r j, Anteile m r → M'.hat (fun l => zB' l r = j))
    (tA : ∀ p i, Anteile n p → M.hat (fun l => Kleinster n (q l) p i))
    (tB : ∀ r j, Anteile m r → M.hat (fun l => Kleinster m (y l) r j))
    (tB' : ∀ r j, Anteile m r → M'.hat (fun l => Kleinster m (y' l) r j))
    (N : KeinSignal M M' n m zA zB zB') :
    (∀ p r i j, Anteile n p → Anteile m r → i < n → j < m → 0 < p i → 0 < r j →
      M.anteil (fun l => ImTeil n (ersetzt i p) (q l) ∧ ImTeil m (ersetzt j r) (y l)) =
        betrag (Det n (ersetzt i p)) * betrag (Det m (ersetzt j r))) ∧
    ∀ r j, Anteile m r → j < m → 0 < r j →
      M'.anteil (fun l => ImTeil m (ersetzt j r) (y' l)) = betrag (Det m (ersetzt j r)) := by
  obtain ⟨h1, h2⟩ := Satz3_Schritt2 hK arch e hn hm (Regel_ist_Geraet n q zA rA)
    (Regel_ist_Geraet m y zB rB) (Regel_ist_Geraet m y' zB' rB') hatA hatB hatB' N
  -- jedes Gerät für sich
  have hA : ∀ p i, Anteile n p → i < n → M.anteil (fun l => zA l p = i) = p i := by
    intro p i hp hi
    have hr := ecke_Anteile (K := K) m 0 (by omega)
    rw [← M.zerlegen (hatA p i hp) (fun l => zB l (eins 0)) m (fun j _ => hatB _ j hr)
      (fun l _ => (rB l _ hr).1), summe_gleich m _ (fun j => p i * eins 0 j)
      (fun j hj => h1 p _ i j hp hr hi hj), summe_mal, hr.eins, CommRing.mul_one]
  have hB : ∀ r j, Anteile m r → j < m → M.anteil (fun l => zB l r = j) = r j := by
    intro r j hr hj
    have hp := ecke_Anteile (K := K) n 0 (by omega)
    rw [← M.zerlegen (hatB r j hr) (fun l => zA l (eins 0)) n (fun i _ => hatA _ i hp)
      (fun l _ => (rA l _ hp).1), summe_gleich n _ (fun i => r j * eins 0 i) (fun i hi =>
        (M.wie (fun l => And.comm)).trans ((h1 _ r i j hp hr hi hj).trans (CommRing.mul_comm _ _))),
      summe_mal, hp.eins, CommRing.mul_one]
  refine ⟨fun p r i j hp hr hi hj hpi hrj => ?_, fun r j hr hj hrj =>
    (Satz1_noetig M' hK e m y' hy' zB' rB' hatB' tB' (fun r j hr hj => h2 r j hr hj) r hr j hj hrj).2⟩
  have a1 := (Satz1_noetig M hK e n q hq zA rA hatA tA hA p hp i hi hpi).1
  have b1 := (Satz1_noetig M hK e m y hy zB rB hatB tB hB r hr j hj hrj).1
  rw [Satz1_Determinante n p i hi, Satz1_Determinante m r j hj, betrag_pos (hp.nonneg i hi),
    betrag_pos (hr.nonneg j hj), ← h1 p r i j hp hr hi hj,
    M.wie (B := fun l => Kleinster n (q l) p i ∧ Kleinster m (y l) r j) (fun l =>
      and_congr (Kleinster_ist_Teil hK e n p (q l) hp (hq l) i hi hpi).symm
        (Kleinster_ist_Teil hK e m r (y l) hr (hy l) j hj hrj).symm)]
  have hT := M.und _ _ (tA p i hp) (tB r j hr)
  have hZ := M.und _ _ (hatA p i hp) (hatB r j hr)
  -- was zeigt, liegt auch im Teilkörper
  have inA : ∀ l, zA l p = i → Kleinster n (q l) p i := fun l hl => by
    have := (rA l p hp).2; rwa [hl] at this
  have inB : ∀ l, zB l r = j → Kleinster m (y l) r j := fun l hl => by
    have := (rB l r hr).2; rwa [hl] at this
  -- Gleichstände haben den Anteil null
  have a2 := M.teilen (tA p i hp) (hatA p i hp)
  rw [M.wie (A := fun l => Kleinster n (q l) p i ∧ zA l p = i) (B := fun l => zA l p = i)
    (fun l => ⟨(·.2), fun h => ⟨inA l h, h⟩⟩), a1, hA p i hp hi] at a2
  have b2 := M.teilen (tB r j hr) (hatB r j hr)
  rw [M.wie (A := fun l => Kleinster m (y l) r j ∧ zB l r = j) (B := fun l => zB l r = j)
    (fun l => ⟨(·.2), fun h => ⟨inB l h, h⟩⟩), b1, hB r j hr hj] at b2
  have a3 : M.anteil (fun l => Kleinster n (q l) p i ∧ ¬ zA l p = i) = 0 := by
    generalize M.anteil (fun l => Kleinster n (q l) p i ∧ ¬ zA l p = i) = x at *
    clear a1 b1 b2 h1 h2 hA hB hT hZ; grind +ring
  have b3 : M.anteil (fun l => Kleinster m (y l) r j ∧ ¬ zB l r = j) = 0 := by
    generalize M.anteil (fun l => Kleinster m (y l) r j ∧ ¬ zB l r = j) = x at *
    clear a1 b1 a2 a3 h1 h2 hA hB hT hZ; grind +ring
  have hA' := M.und _ _ (tA p i hp) (M.nicht _ (hatA p i hp))
  have hB' := M.und _ _ (tB r j hr) (M.nicht _ (hatB r j hr))
  refine le_antisymm ?_ (M.monoton hZ hT (fun l hl => ⟨inA l hl.1, inB l hl.2⟩))
  refine le_trans (M.monoton hT (M.oder (M.oder hZ hA') hB') (fun l hl => ?_))
    (le_trans (M.oder_le (M.oder hZ hA') hB') ?_)
  · by_cases c1 : zA l p = i
    · by_cases c2 : zB l r = j
      · exact Or.inl (Or.inl ⟨c1, c2⟩)
      · exact Or.inr ⟨hl.2, c2⟩
    · exact Or.inl (Or.inr ⟨hl.1, c1⟩)
  · rw [b3, CommRing.add_zero]
    refine le_trans (M.oder_le hZ hA') ?_
    rw [a3, CommRing.add_zero]
    exact le_refl _

/-! ### Zwei Ausgänge an jedem Gerät: die Lagen selbst -/

/-- (N) für zwei Ausgänge an jedem Gerät, mit den Lagen x und y der beiden Grate als Anteilen von 0 bis
    1: A zeigt den ersten Ausgang, wenn x < p ist, danach B den ersten, wenn y < u oder y < v ist, je
    nachdem was A zeigt. Misst A nicht, so liegt Bs Grat bei y', und seine Schwelle ist pu + (1−p)v. -/
def KeinSignal_zwei {L L' : Type} (M : Laeufe L K) (M' : Laeufe L' K) (x y : L → K) (y' : L' → K) :
    Prop :=
  ∀ p u v, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 → 0 ≤ v → v ≤ 1 →
    M.anteil (fun l => (x l < p ∧ y l < u) ∨ (¬ x l < p ∧ y l < v)) =
      M'.anteil (fun l => y' l < p * u + (1 - p) * v)

/-- (G) für zwei Ausgänge an jedem Gerät: Auf jedes Rechteck von Lagen (x, y) entfällt der Anteil der
    Läufe, der seiner Fläche entspricht; das heißt gleichmäßig verteilt und voneinander unabhängig.
    Misst A nicht, so ist Bs Lage y' ebenfalls gleichmäßig verteilt. -/
def Gleichverteilt_unabhaengig {L L' : Type} (M : Laeufe L K) (M' : Laeufe L' K) (x y : L → K)
    (y' : L' → K) : Prop :=
  (∀ a b c d, 0 ≤ a → a ≤ b → b ≤ 1 → 0 ≤ c → c ≤ d → d ≤ 1 →
    M.anteil (fun l => (a ≤ x l ∧ x l < b) ∧ (c ≤ y l ∧ y l < d)) = (b - a) * (d - c)) ∧
  Gleichmaessig M' y'

/-- **Satz 3 (Hauptsatz) für zwei Ausgänge an jedem Gerät, vollständig**: (N) und (G) sind gleichwertig.
    Die Lagen sind Anteile von 0 bis unter 1. Was die Lagen angeht, wird nichts weiter vorausgesetzt, als
    dass Aussagen der Form „der Grat liegt unter p“ einen Anteil an den Läufen haben. -/
theorem Satz3_zwei {L L' : Type} (M : Laeufe L K) (M' : Laeufe L' K) (hK : Kehrwerte K)
    (arch : Archimedisch K) (e : (1 : K) ≠ 0) (x y : L → K) (y' : L' → K)
    (hx : ∀ l, 0 ≤ x l ∧ x l < 1) (hy : ∀ l, 0 ≤ y l ∧ y l < 1) (hy' : ∀ l, 0 ≤ y' l ∧ y' l < 1)
    (hatx : ∀ p, M.hat (fun l => x l < p)) (haty : ∀ p, M.hat (fun l => y l < p))
    (haty' : ∀ p, M'.hat (fun l => y' l < p)) :
    KeinSignal_zwei M M' x y y' ↔ Gleichverteilt_unabhaengig M M' x y y' := by
  have n0 := le_refl (0 : K)
  have n1 := one_nonneg (K := K)
  have l1 := le_refl (1 : K)
  constructor
  · intro N
    -- B allein: ob A misst oder nicht
    have hGG : ∀ v, 0 ≤ v → v ≤ 1 → M.anteil (fun l => y l < v) = M'.anteil (fun l => y' l < v) := by
      intro v hv0 hv1
      have h1 := N 0 v v n0 n1 hv0 hv1 hv0 hv1
      have e1 : 0 * v + (1 - 0) * v = v := by clear h1 N; grind +ring
      rw [e1] at h1
      rw [← h1]
      refine M.wie (fun l => ⟨fun h => Or.inr ⟨not_lt_of_le (hx l).1, h⟩, fun h => h.elim (·.2) (·.2)⟩)
    have hs : ∀ p u v, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 → 0 ≤ v → v ≤ 1 →
        betrag (M.anteil (fun l => x l < p ∧ y l < u) + M'.anteil (fun l => y' l < v) -
          M.anteil (fun l => x l < p ∧ y l < v) - M'.anteil (fun l => y' l < p * u + (1 - p) * v)) ≤
            0 := by
      intro p u v hp0 hp1 hu0 hu1 hv0 hv1
      have h1 := N p u v hp0 hp1 hu0 hu1 hv0 hv1
      rw [M.plus _ _ (M.und _ _ (hatx p) (haty u)) (M.und _ _ (M.nicht _ (hatx p)) (haty v))
        (fun l h h' => h'.1 h.1)] at h1
      have h2 := M.teilen (haty v) (hatx p)
      rw [M.wie (B := fun l => x l < p ∧ y l < v) (fun l => And.comm),
        M.wie (A := fun l => y l < v ∧ ¬ x l < p) (B := fun l => ¬ x l < p ∧ y l < v)
          (fun l => And.comm)] at h2
      rw [← hGG v hv0 hv1, h2, ← h1]
      generalize M.anteil (fun l => x l < p ∧ y l < u) = a at *
      generalize M.anteil (fun l => x l < p ∧ y l < v) = b at *
      generalize M.anteil (fun l => ¬ x l < p ∧ y l < v) = c at *
      have e1 : a + (b + c) - b - (a + c) = 0 := by clear h1 h2 N hGG; grind +ring
      rw [e1]
      exact betrag_le.2 ⟨by rw [CommRing.neg_zero]; exact n0, n0⟩
    obtain ⟨k1, k2⟩ := Satz7_Kern hK arch e (fun u => M'.anteil (fun l => y' l < u))
      (fun p u => M.anteil (fun l => x l < p ∧ y l < u)) 0
      (M'.nie (haty' 0) (fun l => not_lt_of_le (hy' l).1)) (M'.immer (fun l => (hy' l).2))
      (fun u _ _ => ⟨M'.nonneg _ (haty' u), M'.hoechstens_eins (haty' u)⟩)
      (fun p _ _ => M.nie (M.und _ _ (hatx p) (haty 0)) (fun l h => not_lt_of_le (hy l).1 h.2)) hs
    have null : ∀ (z : K) (k : K), betrag z ≤ k * 0 → z = 0 := by
      intro z k h
      have h1 := betrag_le.1 h
      rw [CommRing.mul_zero, CommRing.neg_zero] at h1
      exact le_antisymm h1.2 h1.1
    have G : ∀ u, 0 ≤ u → u ≤ 1 → M'.anteil (fun l => y' l < u) = u := fun u h0 h1 =>
      CommRing.sub_eq_zero_iff.1 (null _ _ (k1 u h0 h1))
    have H : ∀ p u, 0 ≤ p → p ≤ 1 → 0 ≤ u → u ≤ 1 →
        M.anteil (fun l => x l < p ∧ y l < u) = p * u := fun p u h0 h1 h2 h3 =>
      CommRing.sub_eq_zero_iff.1 (null _ _ (k2 p u h0 h1 h2 h3))
    refine ⟨fun a b c d ha hab hb hc hcd hd => ?_, fun u v hu huv hv => ?_⟩
    · -- ein Rechteck aus vier Ecken
      have t1 := M.teilen (M.und _ _ (hatx b) (haty d)) (hatx a)
      have t2 := M.teilen (M.und _ _ (hatx b) (haty c)) (hatx a)
      have t3 := M.teilen (M.und _ _ (M.und _ _ (hatx b) (haty d)) (M.nicht _ (hatx a))) (haty c)
      have w1 : M.anteil (fun l => (x l < b ∧ y l < d) ∧ x l < a) = a * d := by
        rw [← H a d ha (le_trans hab hb) (le_trans hc hcd) hd]
        exact M.wie (fun l => ⟨fun h => ⟨h.2, h.1.2⟩, fun h => ⟨⟨lt_of_lt_of_le h.1 hab, h.2⟩, h.1⟩⟩)
      have w2 : M.anteil (fun l => (x l < b ∧ y l < c) ∧ x l < a) = a * c := by
        rw [← H a c ha (le_trans hab hb) hc (le_trans hcd hd)]
        exact M.wie (fun l => ⟨fun h => ⟨h.2, h.1.2⟩, fun h => ⟨⟨lt_of_lt_of_le h.1 hab, h.2⟩, h.1⟩⟩)
      have w3 : M.anteil (fun l => ((x l < b ∧ y l < d) ∧ ¬ x l < a) ∧ y l < c) =
          M.anteil (fun l => (x l < b ∧ y l < c) ∧ ¬ x l < a) :=
        M.wie (fun l => ⟨fun h => ⟨⟨h.1.1.1, h.2⟩, h.1.2⟩,
          fun h => ⟨⟨⟨h.1.1, lt_of_lt_of_le h.1.2 hcd⟩, h.2⟩, h.1.2⟩⟩)
      have w4 : M.anteil (fun l => ((x l < b ∧ y l < d) ∧ ¬ x l < a) ∧ ¬ y l < c) =
          M.anteil (fun l => (a ≤ x l ∧ x l < b) ∧ (c ≤ y l ∧ y l < d)) :=
        M.wie (fun l => ⟨fun h => ⟨⟨le_of_not_lt h.1.2, h.1.1.1⟩, ⟨le_of_not_lt h.2, h.1.1.2⟩⟩,
          fun h => ⟨⟨⟨h.1.2, h.2.2⟩, not_lt_of_le h.1.1⟩, not_lt_of_le h.2.1⟩⟩)
      rw [H b d (le_trans ha hab) hb (le_trans hc hcd) hd, w1] at t1
      rw [H b c (le_trans ha hab) hb hc (le_trans hcd hd), w2] at t2
      rw [w3, w4] at t3
      generalize M.anteil (fun l => (x l < b ∧ y l < c) ∧ ¬ x l < a) = r1 at *
      generalize M.anteil (fun l => (x l < b ∧ y l < d) ∧ ¬ x l < a) = r2 at *
      generalize M.anteil (fun l => (a ≤ x l ∧ x l < b) ∧ (c ≤ y l ∧ y l < d)) = r3 at *
      clear w1 w2 w3 w4 H G k1 k2 hs hGG N null
      grind +ring
    · have t1 := M'.teilen (haty' v) (haty' u)
      rw [M'.wie (A := fun l => y' l < v ∧ y' l < u) (B := fun l => y' l < u)
          (fun l => ⟨(·.2), fun h => ⟨lt_of_lt_of_le h huv, h⟩⟩),
        G v (le_trans hu huv) hv, G u hu (le_trans huv hv),
        M'.wie (B := fun l => u ≤ y' l ∧ y' l < v) (fun l => ⟨fun h => ⟨le_of_not_lt h.2, h.1⟩,
          fun h => ⟨h.2, not_lt_of_le h.1⟩⟩)] at t1
      generalize M'.anteil (fun l => u ≤ y' l ∧ y' l < v) = r at *
      clear H G k1 k2 hs hGG N null
      grind +ring
  · -- Schritt 4: aus (G) folgt (N)
    rintro ⟨G1, G2⟩ p u v hp0 hp1 hu0 hu1 hv0 hv1
    rw [M.plus _ _ (M.und _ _ (hatx p) (haty u)) (M.und _ _ (M.nicht _ (hatx p)) (haty v))
      (fun l h h' => h'.1 h.1)]
    have h1 := G1 0 p 0 u n0 hp0 hp1 n0 hu0 hu1
    have h2 := G1 p 1 0 v hp0 hp1 l1 n0 hv0 hv1
    have hq0 : 0 ≤ p * u + (1 - p) * v :=
      add_nonneg (mul_nonneg hp0 hu0) (mul_nonneg (sub_nonneg.2 hp1) hv0)
    have hq1 : p * u + (1 - p) * v ≤ 1 := by
      refine le_aus (p * (1 - u) + (1 - p) * (1 - v)) (add_nonneg (mul_nonneg hp0 (sub_nonneg.2 hu1))
        (mul_nonneg (sub_nonneg.2 hp1) (sub_nonneg.2 hv1))) ?_
      clear h1 h2 G1 G2; grind +ring
    have h3 := G2 0 _ n0 hq0 hq1
    rw [M.wie (B := fun l => x l < p ∧ y l < u) (fun l => ⟨fun h => ⟨h.1.2, h.2.2⟩,
      fun h => ⟨⟨(hx l).1, h.1⟩, ⟨(hy l).1, h.2⟩⟩⟩)] at h1
    rw [M.wie (B := fun l => ¬ x l < p ∧ y l < v) (fun l => ⟨fun h => ⟨not_lt_of_le h.1.1, h.2.2⟩,
      fun h => ⟨⟨le_of_not_lt h.1, (hx l).2⟩, ⟨(hy l).1, h.2⟩⟩⟩)] at h2
    rw [M'.wie (B := fun l => y' l < p * u + (1 - p) * v) (fun l => ⟨(·.2),
      fun h => ⟨(hy' l).1, h⟩⟩)] at h3
    rw [h1, h2, h3]
    clear h1 h2 h3 G1 G2
    grind +ring

/-- Beide Erklärungen von „gleichmäßig verteilt“ passen zusammen: Bei zwei Ausgängen ist der Teilkörper
    mit den Ecken (v, 1 − v) und (u, 1 − u) die Strecke von u bis v, und seine Determinante ist v − u. Wer
    nach der Erklärung für n Ausgänge gleichmäßig verteilt ist, ist es also auch nach der für Strecken. -/
theorem Gleichmaessig_bei_zwei {L : Type} (M : Laeufe L K) (hK : Kehrwerte K) (e : (1 : K) ≠ 0)
    (q : L → Nat → K) (hq : ∀ l, Anteile 2 (q l)) (G : Gleichmaessig_n M 2 q) :
    Gleichmaessig M (fun l => q l 0) := by
  -- die Strecke von u bis v mit beiden Enden
  have strecke : ∀ u v, 0 ≤ u → u ≤ v → v ≤ 1 → M.hat (fun l => u ≤ q l 0 ∧ q l 0 ≤ v) ∧
      M.anteil (fun l => u ≤ q l 0 ∧ q l 0 ≤ v) = v - u := by
    intro u v hu huv hv
    have hzv := zwei_Anteile 2 (Nat.le_refl 2) v (le_trans hu huv) hv
    have hzu := zwei_Anteile 2 (Nat.le_refl 2) u hu (le_trans huv hv)
    obtain ⟨g1, g2⟩ := G (fun k j => if j = 0 then zwei v k else zwei u k) (fun j _ => by
      by_cases h : j = 0
      · simp only [if_pos h]; exact hzv
      · simp only [if_neg h]; exact hzu)
    have hdet : Det 2 (fun k j => if j = 0 then zwei v k else zwei u k) = v - u := by
      rw [(FfgftPilot.Determinante.Det_klein _).2.1]
      show v * (1 - u) - u * (1 - v) = v - u
      clear g1 g2; grind +ring
    have hin : ∀ l, ImTeil 2 (fun k j => if j = 0 then zwei v k else zwei u k) (q l) ↔
        u ≤ q l 0 ∧ q l 0 ≤ v := by
      intro l
      have q1 : q l 1 = 1 - q l 0 := by
        have h1 : 0 + q l 0 + q l 1 = 1 := (hq l).eins
        clear g1 g2 hdet; grind +ring
      constructor
      · rintro ⟨c, hc, h1, h2⟩
        have h3 : 0 + c 0 + c 1 = 1 := h1
        have h4 : q l 0 = 0 + c 0 * v + c 1 * u := h2 0 (by decide)
        have h5 : c 1 = 1 - c 0 := by clear g1 g2 hdet h2 h4; grind +ring
        have d := sub_nonneg.2 huv
        refine ⟨le_aus _ (mul_nonneg (hc 0 (by decide)) d) ?_, le_aus _ (mul_nonneg (hc 1 (by decide)) d) ?_⟩
        · rw [h4, h5]; clear g1 g2 hdet h1 h2 h3 h4 h5; grind +ring
        · rw [h4, h5]; clear g1 g2 hdet h1 h2 h3 h4 h5; grind +ring
      · rintro ⟨h1, h2⟩
        have schluss : ∀ c0 : K, 0 ≤ c0 → 0 ≤ 1 - c0 → q l 0 = c0 * v + (1 - c0) * u →
            ImTeil 2 (fun k j => if j = 0 then zwei v k else zwei u k) (q l) := by
          intro c0 h3 h4 h5
          refine ⟨fun j => if j = 0 then c0 else 1 - c0, fun j _ => ?_, ?_, fun k hk => ?_⟩
          · simp only; split
            · exact h3
            · exact h4
          · show 0 + c0 + (1 - c0) = 1
            clear g1 g2 hdet h5; grind +ring
          · have : k = 0 ∨ k = 1 := by omega
            rcases this with rfl | rfl
            · show q l 0 = 0 + c0 * v + (1 - c0) * u
              rw [h5]; clear g1 g2 hdet h5; grind +ring
            · show q l 1 = 0 + c0 * (1 - v) + (1 - c0) * (1 - u)
              rw [q1, h5]; clear g1 g2 hdet h5 q1; grind +ring
        rcases (Geordnet.kleiner_gleich _ _).1 huv with h3 | h3
        · obtain ⟨w, hw, hw0⟩ := kehrwert hK e (sub_pos.2 h3)
          refine schluss ((q l 0 - u) * w) (mul_nonneg (sub_nonneg.2 h1) (le_of_lt hw0)) ?_ ?_
          · have h4 := mul_nonneg (sub_nonneg.2 h2) (le_of_lt hw0)
            have h5 : 1 - (q l 0 - u) * w = (v - q l 0) * w := by
              rw [← hw]; clear g1 g2 hdet h4 hw; grind +ring
            rwa [h5]
          · have h5 : (q l 0 - u) * w * v + (1 - (q l 0 - u) * w) * u = (q l 0 - u) * ((v - u) * w) + u := by
              clear g1 g2 hdet hw; grind +ring
            rw [h5, hw]; clear g1 g2 hdet hw h5; grind +ring
        · subst h3
          refine schluss 1 one_nonneg (by rw [CommRing.sub_self]; exact le_refl 0) ?_
          rw [le_antisymm h2 h1]; clear g1 g2 hdet; grind +ring
    rw [hdet, betrag_pos (sub_nonneg.2 huv), M.wie hin] at g2
    exact ⟨M.hat_wie hin g1, g2⟩
  intro u v hu huv hv
  obtain ⟨a1, a2⟩ := strecke u v hu huv hv
  obtain ⟨b1, b2⟩ := strecke v v (le_trans hu huv) (le_refl v) hv
  have h1 := M.teilen a1 b1
  rw [M.wie (A := fun l => (u ≤ q l 0 ∧ q l 0 ≤ v) ∧ v ≤ q l 0 ∧ q l 0 ≤ v)
    (B := fun l => v ≤ q l 0 ∧ q l 0 ≤ v) (fun l => ⟨(·.2), fun h => ⟨⟨le_trans huv h.1, h.2⟩, h⟩⟩),
    a2, b2, M.wie (A := fun l => (u ≤ q l 0 ∧ q l 0 ≤ v) ∧ ¬ (v ≤ q l 0 ∧ q l 0 ≤ v))
    (B := fun l => u ≤ q l 0 ∧ q l 0 < v) (fun l => ⟨fun h => ⟨h.1.1, by
      rcases le_or_lt v (q l 0) with h2 | h2
      · exact absurd ⟨h2, h.1.2⟩ h.2
      · exact h2⟩, fun h => ⟨⟨h.1, le_of_lt h.2⟩, fun h2 => not_lt_of_le h2.1 h.2⟩⟩)] at h1
  rw [h1]; grind +ring

end

/-! ## Satz 5: zugleich geht es nicht -/

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Eine Tafel mit n Zeilen und m Spalten: kein Feld ist negativ, alle zusammen sind 1. -/
structure Tafel (n m : Nat) (p : Nat → Nat → K) : Prop where
  nonneg : ∀ i j, i < n → j < m → 0 ≤ p i j
  eins : summe n (fun i => summe m (p i)) = 1

/-- Zwei Geräte mit den inneren Anteilen q und q' entscheiden zugleich: Es kommt das Feld f mit dem
    kleinsten Quotienten q_i·q'_j/p_ij, wieder über Kreuz geschrieben. Ein Feld mit dem Anteil null kommt
    nie. -/
def Zugleich (n m : Nat) (q q' : Nat → K) (p : Nat → Nat → K) (f : Nat × Nat) : Prop :=
  f.1 < n ∧ f.2 < m ∧ 0 < p f.1 f.2 ∧
    ∀ i j, i < n → j < m → q f.1 * q' f.2 * p i j ≤ q i * q' j * p f.1 f.2

/-- Die Tafel mit den vier Feldern a, b, c, d links oben und sonst Nullen. -/
def vier (a b c d : K) : Nat → Nat → K := fun i j =>
  if i = 0 then (if j = 0 then a else if j = 1 then b else 0)
  else if i = 1 then (if j = 0 then c else if j = 1 then d else 0) else 0

/-- Die Tafel, die überall δ hat und im Feld (a, b) noch t dazu. -/
def spitz (t δ : K) (a b : Nat) : Nat → Nat → K := fun i j =>
  δ + if i = a then (if j = b then t else 0) else 0

omit [Geordnet K] in
/-- Sind nur die ersten beiden Glieder von null verschieden, so ist die Summe f 0 + f 1. -/
theorem summe_zwei_Glieder (n : Nat) (hn : 2 ≤ n) (f : Nat → K) (h : ∀ i, 2 ≤ i → f i = 0) :
    summe n f = f 0 + f 1 := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 2 := ⟨n - 2, by omega⟩
  clear hn
  induction k with
  | zero => show (0 : K) + f 0 + f 1 = _; rw [CommRing.zero_add]
  | succ k ih =>
    show summe (k + 2) f + f (k + 2) = _
    rw [ih, h (k + 2) (by omega), CommRing.add_zero]

/-- `vier` ist eine Tafel, wenn die vier Zahlen nicht negativ sind und zusammen 1 geben. -/
theorem vier_Tafel (n m : Nat) (hn : 2 ≤ n) (hm : 2 ≤ m) (a b c d : K) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (h : a + b + (c + d) = 1) : Tafel n m (vier a b c d) := by
  refine ⟨fun i j _ _ => ?_, ?_⟩
  · unfold vier
    split
    · split
      · exact ha
      · split
        · exact hb
        · exact le_refl 0
    · split
      · split
        · exact hc
        · split
          · exact hd
          · exact le_refl 0
      · exact le_refl 0
  · have h1 : ∀ i, summe m (vier a b c d i) = vier a b c d i 0 + vier a b c d i 1 := by
      intro i
      refine summe_zwei_Glieder m hm _ (fun j hj => ?_)
      have j0 : ¬ j = 0 := by omega
      have j1 : ¬ j = 1 := by omega
      simp only [vier, if_neg j0, if_neg j1]
      split
      · rfl
      · split <;> rfl
    rw [summe_gleich n _ _ (fun i _ => h1 i), summe_zwei_Glieder n hn _ (fun i hi => ?_)]
    · exact h
    · have i0 : ¬ i = 0 := by omega
      have i1 : ¬ i = 1 := by omega
      simp only [vier, if_neg i0, if_neg i1]
      exact CommRing.add_zero 0

/-- `spitz` ist eine Tafel, wenn t = 1 − n·m·δ ist. -/
theorem spitz_Tafel (n m : Nat) (t δ : K) (a b : Nat) (ha : a < n) (hb : b < m) (hδ : 0 ≤ δ)
    (ht : 0 ≤ t) (h : zahl n * (zahl m * δ) + t = 1) : Tafel n m (spitz t δ a b) := by
  refine ⟨fun i j _ _ => add_nonneg hδ ?_, ?_⟩
  · split
    · split
      · exact ht
      · exact le_refl 0
    · exact le_refl 0
  · have h1 : ∀ i, summe m (spitz t δ a b i) = zahl m * δ + if i = a then t else 0 := by
      intro i
      unfold spitz
      rw [summe_plus, summe_fest]
      by_cases hi : i = a
      · simp only [if_pos hi]
        rw [summe_eines m b _ hb (fun j _ hj => if_neg hj)]
        simp only [if_true]
      · simp only [if_neg hi]
        rw [summe_null]
    rw [summe_gleich n _ _ (fun i _ => h1 i), summe_plus, summe_fest,
      summe_eines n a _ ha (fun i _ hi => if_neg hi)]
    simp only [if_true]
    exact h

/-- In einem Lauf, in dem bei der Tafel (10, 10, 10, 1)/31 das Feld links oben kommt, kommt es auch bei
    der Tafel (6, 5, 5, 5)/21, sofern kein Produkt q_i·q'_j null ist. u ist 1/31 und v ist 1/21. -/
theorem Satz5_Lauf (n m : Nat) (hn : 2 ≤ n) (hm : 2 ≤ m) (q q' : Nat → K) (u v : K) (hu : 0 < u)
    (hv : 0 < v) (hQ : ∀ i j, i < n → j < m → 0 < q i * q' j) (hq : ∀ i, i < n → 0 ≤ q i)
    (hq' : ∀ j, j < m → 0 ≤ q' j)
    (h1 : Zugleich n m q q' (vier (10 * u) (10 * u) (10 * u) u) (0, 0)) (f : Nat × Nat)
    (h2 : Zugleich n m q q' (vier (6 * v) (5 * v) (5 * v) (5 * v)) f) : f = (0, 0) := by
  obtain ⟨_, _, _, h1⟩ := h1
  obtain ⟨f1, f2⟩ := f
  obtain ⟨hf1, hf2, hf, h2⟩ := h2
  simp only at hf1 hf2 hf h2 h1
  have k1 := h1 0 1 (by omega) (by omega)
  have k2 := h1 1 0 (by omega) (by omega)
  have k3 := h2 0 0 (by omega) (by omega)
  have p1 := hQ 0 1 (by omega) (by omega)
  have p2 := hQ 1 0 (by omega) (by omega)
  have p3 := hQ 1 1 (by omega) (by omega)
  have a0 := hq 0 (by omega)
  have a1 := hq 1 (by omega)
  have b0 := hq' 0 (by omega)
  have b1 := hq' 1 (by omega)
  have p0 := hQ 0 0 (by omega) (by omega)
  -- aus q₀q'₀ ≤ q₀q'₁ und q₀q'₀ ≤ q₁q'₀ folgt q₀q'₀ ≤ q₁q'₁
  have w1 : vier (10 * u) (10 * u) (10 * u) u 0 1 = 10 * u := rfl
  have w2 : vier (10 * u) (10 * u) (10 * u) u 1 0 = 10 * u := rfl
  have w3 : vier (10 * u) (10 * u) (10 * u) u 0 0 = 10 * u := rfl
  have w4 : vier (6 * v) (5 * v) (5 * v) (5 * v) 0 0 = 6 * v := rfl
  rw [w1, w3] at k1
  rw [w2, w3] at k2
  rw [w4] at k3
  have e0 : (1 : K) ≠ 0 := fun h => Geordnet.nicht_selbst (0 : K) (by
    have : u = 0 := by rw [← CommRing.mul_one u, h, CommRing.mul_zero]
    rwa [this] at hu)
  have hu10 : 0 < 10 * u := Geordnet.mal _ _ (FfgftPilot.Dok430.zahl_pos e0 10 (by decide)) hu
  have l1 : q 0 * q' 0 ≤ q 0 * q' 1 := le_of_mul_le hu10 (by
    rwa [CommRing.mul_comm (10 * u), CommRing.mul_comm (10 * u)])
  have l2 : q 0 * q' 0 ≤ q 1 * q' 0 := le_of_mul_le hu10 (by
    rwa [CommRing.mul_comm (10 * u), CommRing.mul_comm (10 * u)])
  have pos : ∀ {x y : K}, 0 ≤ x → 0 < x * y → 0 < x := by
    intro x y hx hxy
    rcases (Geordnet.kleiner_gleich _ _).1 hx with h | h
    · exact h
    · rw [← h, CommRing.zero_mul] at hxy
      exact absurd hxy (Geordnet.nicht_selbst 0)
  have q0 := pos a0 p0
  have l3 : q' 0 ≤ q' 1 := le_of_mul_le q0 l1
  have l4 : q 0 * q' 0 ≤ q 1 * q' 1 := le_trans l2 (mul_le_left a1 l3)
  -- wäre f ein anderes Feld, so wäre 6x ≤ 5x für ein positives x
  have falsch : ∀ x : K, 0 < x → q 0 * q' 0 ≤ x → ¬ x * (6 * v) ≤ q 0 * q' 0 * (5 * v) := by
    intro x hx h3 h4
    have h5 := le_trans h4 (mul_le_right (mul_nonneg (zahl_nonneg 5) (le_of_lt hv)) h3)
    have h6 := Geordnet.mal _ _ hx hv
    have h7 : x * (5 * v) < x * (6 * v) := lt_aus _ h6 (by
      clear h3 h4 h5 h6 k1 k2 k3 w1 w2 w3 w4 l1 l2 l3 l4 hf h1 h2 hQ; grind +ring)
    exact absurd h7 (not_lt_of_le h5)
  by_cases f10 : f1 = 0
  · subst f10
    by_cases f20 : f2 = 0
    · subst f20; rfl
    · by_cases f21 : f2 = 1
      · subst f21
        exact absurd k3 (falsch _ p1 l1)
      · have : vier (6 * v) (5 * v) (5 * v) (5 * v) 0 f2 = 0 := by simp [vier, f20, f21]
        rw [this] at hf
        exact absurd hf (Geordnet.nicht_selbst 0)
  · by_cases f11 : f1 = 1
    · subst f11
      by_cases f20 : f2 = 0
      · subst f20
        exact absurd k3 (falsch _ p2 l2)
      · by_cases f21 : f2 = 1
        · subst f21
          exact absurd k3 (falsch _ p3 l4)
        · have : vier (6 * v) (5 * v) (5 * v) (5 * v) 1 f2 = 0 := by simp [vier, f20, f21]
          rw [this] at hf
          exact absurd hf (Geordnet.nicht_selbst 0)
    · have : vier (6 * v) (5 * v) (5 * v) (5 * v) f1 f2 = 0 := by simp [vier, f10, f11]
      rw [this] at hf
      exact absurd hf (Geordnet.nicht_selbst 0)

/-- **Satz 5** für jede Zahl n ≥ 2 und m ≥ 2 von Ausgängen: Entscheiden zwei Geräte mit eigenen inneren
    Anteilen q und q' zugleich, so gibt es keine Verteilung ihrer Lagen, bei der jede Tafel richtig
    herauskommt, gleich wie Gleichstände entschieden werden. Der Beweis braucht keinen Rauminhalt, sondern
    nur zwei Tafeln: Wo bei (10, 10, 10, 1)/31 das erste Feld kommt, kommt es auch bei (6, 5, 5, 5)/21.
    Es müsste aber im ersten Fall in 10/31 der Läufe kommen und im zweiten nur in 6/21. Die übrigen Tafeln
    im Beweis zeigen, dass Läufe, in denen ein innerer Anteil null ist, dabei nichts retten. -/
theorem Satz5 {L : Type} (M : Laeufe L K) (hK : Kehrwerte K) (e : (1 : K) ≠ 0) (n m : Nat)
    (hn : 2 ≤ n) (hm : 2 ≤ m) (q q' : L → Nat → K) (hq : ∀ l, Anteile n (q l))
    (hq' : ∀ l, Anteile m (q' l)) (feld : L → (Nat → Nat → K) → Nat × Nat)
    (regel : ∀ l p, Tafel n m p → Zugleich n m (q l) (q' l) p (feld l p))
    (hat : ∀ p f, Tafel n m p → M.hat (fun l => feld l p = f)) :
    ¬ ∀ p, Tafel n m p → ∀ i j, i < n → j < m → M.anteil (fun l => feld l p = (i, j)) = p i j := by
  intro alle
  have zp := fun k (hk : 0 < k) => FfgftPilot.Dok430.zahl_pos (K := K) e k hk
  have zpos : ∀ k, 0 < k → (0 : K) < zahl k := by
    intro k hk
    obtain ⟨k, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
    exact lt_of_lt_of_le (one_pos e) (by
      have := add_le (summe_nonneg k (fun _ => (1 : K)) (fun _ _ => one_nonneg)) (le_refl (1 : K))
      rwa [CommRing.zero_add] at this)
  obtain ⟨u, hu, hu0⟩ := kehrwert hK e (zp 31 (by decide))
  obtain ⟨v, hv, hv0⟩ := kehrwert hK e (zp 21 (by decide))
  -- δ = 1/(28·N²) mit N = n·m
  have hN : (0 : K) < zahl n * zahl m := Geordnet.mal _ _ (zpos n (by omega)) (zpos m (by omega))
  obtain ⟨δ, hδ, hδ0⟩ := kehrwert hK e (Geordnet.mal _ _ (zp 28 (by decide)) (Geordnet.mal _ _ hN hN))
  have N1 : (1 : K) ≤ zahl n * zahl m := by
    have z1 : ∀ k, 0 < k → (1 : K) ≤ zahl k := by
      intro k hk
      obtain ⟨k, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
      have := add_le (summe_nonneg k (fun _ => (1 : K)) (fun _ _ => one_nonneg)) (le_refl (1 : K))
      rwa [CommRing.zero_add] at this
    have := mul_le one_nonneg (z1 n (by omega)) one_nonneg (z1 m (by omega))
    rwa [CommRing.mul_one] at this
  have w0 : 0 ≤ zahl n * zahl m * (zahl n * zahl m * δ) :=
    mul_nonneg (le_of_lt hN) (mul_nonneg (le_of_lt hN) (le_of_lt hδ0))
  have w1 : 28 * (zahl n * zahl m * (zahl n * zahl m * δ)) = 1 := by
    rw [← hδ]
    show (28 : K) * _ = 28 * _ * δ
    generalize (zahl n * zahl m : K) = N
    clear hδ hN N1 w0 alle hu hv; grind +ring
  have w2 : zahl n * zahl m * δ ≤ 1 := by
    have h1 := mul_le_right (mul_nonneg (le_of_lt hN) (le_of_lt hδ0)) N1
    rw [CommRing.one_mul] at h1
    refine le_trans h1 ?_
    rw [← w1]
    refine le_aus _ (mul_nonneg (zahl_nonneg 27) w0) ?_
    show _ = (27 : K) * _
    generalize (zahl n * zahl m * (zahl n * zahl m * δ) : K) = x
    clear hδ hN N1 w0 alle hu hv w1 h1; grind +ring
  have ht : 0 ≤ 1 - zahl n * (zahl m * δ) := by
    rw [← CommRing.mul_assoc]; exact sub_nonneg.2 w2
  have hS : ∀ a b, a < n → b < m → Tafel n m (spitz (1 - zahl n * (zahl m * δ)) δ a b) :=
    fun a b ha hb => spitz_Tafel n m _ δ a b ha hb (le_of_lt hδ0) ht (by
      clear hδ hN N1 w0 w1 w2 alle hu hv; grind +ring)
  -- das Feld (a, b) der Tafel `spitz`
  have wert : ∀ a b, spitz (1 - zahl n * (zahl m * δ)) δ a b a b = δ + (1 - zahl n * (zahl m * δ)) := by
    intro a b; simp only [spitz, if_true]
  -- schlechte Läufe: bei einer der Tafeln `spitz` kommt nicht das große Feld
  have schlecht : ∀ a b, a < n → b < m →
      M.hat (fun l => ¬ feld l (spitz (1 - zahl n * (zahl m * δ)) δ a b) = (a, b)) ∧
      M.anteil (fun l => ¬ feld l (spitz (1 - zahl n * (zahl m * δ)) δ a b) = (a, b)) ≤
        zahl n * zahl m * δ := by
    intro a b ha hb
    have h1 := hat _ (a, b) (hS a b ha hb)
    refine ⟨M.nicht _ h1, ?_⟩
    rw [M.gegenteil h1, alle _ (hS a b ha hb) a b ha hb, wert]
    refine le_aus δ (le_of_lt hδ0) ?_
    clear hδ hN N1 w0 w1 w2 alle hu hv h1; grind +ring
  have reihe := fun a (ha : a < n) => M.eine_von m
    (fun b l => ¬ feld l (spitz (1 - zahl n * (zahl m * δ)) δ a b) = (a, b))
    (fun b hb => (schlecht a b ha hb).1)
  have ganz := M.eine_von n (fun a l => ∃ b, b < m ∧
    ¬ feld l (spitz (1 - zahl n * (zahl m * δ)) δ a b) = (a, b)) (fun a ha => (reihe a ha).1)
  have summe_schlecht : M.anteil (fun l => ∃ a, a < n ∧ ∃ b, b < m ∧
      ¬ feld l (spitz (1 - zahl n * (zahl m * δ)) δ a b) = (a, b)) ≤
        zahl n * zahl m * (zahl n * zahl m * δ) := by
    refine le_trans ganz.2 (le_trans (summe_le n _ (fun _ => zahl m * (zahl n * zahl m * δ))
      (fun a ha => ?_)) ?_)
    · refine le_trans (reihe a ha).2 (le_trans (summe_le m _ (fun _ => zahl n * zahl m * δ)
        (fun b hb => (schlecht a b ha hb).2)) ?_)
      rw [summe_fest]; exact le_refl _
    · rw [summe_fest, ← CommRing.mul_assoc (zahl n) (zahl m)]; exact le_refl _
  -- in den übrigen Läufen ist kein Produkt null
  have gut : ∀ l, (¬ ∃ a, a < n ∧ ∃ b, b < m ∧
      ¬ feld l (spitz (1 - zahl n * (zahl m * δ)) δ a b) = (a, b)) →
      ∀ i j, i < n → j < m → 0 < q l i * q' l j := by
    intro l hl i j hi hj
    have hQ0 := mul_nonneg ((hq l).nonneg i hi) ((hq' l).nonneg j hj)
    rcases (Geordnet.kleiner_gleich _ _).1 hQ0 with h1 | h1
    · exact h1
    · have h2 : ∀ c, c < n → ∀ b, b < m → q l c * q' l b = 0 := by
        intro c hc b hb
        have h3 : feld l (spitz (1 - zahl n * (zahl m * δ)) δ c b) = (c, b) := by
          by_cases h4 : feld l (spitz (1 - zahl n * (zahl m * δ)) δ c b) = (c, b)
          · exact h4
          · exact absurd ⟨c, hc, b, hb, h4⟩ hl
        have h5 := regel l _ (hS c b hc hb)
        rw [h3] at h5
        have h6 := h5.2.2.2 i j hi hj
        simp only at h6
        rw [← h1, CommRing.zero_mul] at h6
        have h7 : 0 < spitz (1 - zahl n * (zahl m * δ)) δ c b i j := by
          unfold spitz
          have h8 := add_le (le_refl δ) (b := δ)
            (c := 0) (d := if i = c then (if j = b then 1 - zahl n * (zahl m * δ) else 0) else 0) (by
            split
            · split
              · exact ht
              · exact le_refl 0
            · exact le_refl 0)
          rw [CommRing.add_zero] at h8
          exact lt_of_lt_of_le hδ0 h8
        have h8 : q l c * q' l b ≤ 0 := le_of_mul_le h7 (by
          rw [CommRing.mul_zero, CommRing.mul_comm]; exact h6)
        exact le_antisymm h8 (mul_nonneg ((hq l).nonneg c hc) ((hq' l).nonneg b hb))
      have h3 : summe n (fun c => summe m (fun b => q l c * q' l b)) = 1 := by
        rw [summe_gleich n _ (fun c => q l c) (fun c _ => by
          rw [summe_mal, (hq' l).eins, CommRing.mul_one])]
        exact (hq l).eins
      have h4 : summe n (fun c => summe m (fun b => q l c * q' l b)) = 0 :=
        (summe_gleich n _ (fun _ => 0) (fun c hc =>
          (summe_gleich m _ (fun _ => 0) (fun b hb => h2 c hc b hb)).trans (summe_null m))).trans
            (summe_null n)
      exact absurd (h3.symm.trans h4) e
  -- der Vergleich der beiden Tafeln
  have u10 : (0 : K) ≤ 10 * u := mul_nonneg (zahl_nonneg 10) (le_of_lt hu0)
  have v6 : (0 : K) ≤ 6 * v := mul_nonneg (zahl_nonneg 6) (le_of_lt hv0)
  have v5 : (0 : K) ≤ 5 * v := mul_nonneg (zahl_nonneg 5) (le_of_lt hv0)
  have T1 : Tafel n m (vier (10 * u) (10 * u) (10 * u) u) :=
    vier_Tafel n m hn hm _ _ _ _ u10 u10 u10 (le_of_lt hu0) (by
      rw [← hu]
      show _ = (31 : K) * u
      clear hδ hN N1 w0 w1 w2 alle hu hv; grind +ring)
  have T2 : Tafel n m (vier (6 * v) (5 * v) (5 * v) (5 * v)) :=
    vier_Tafel n m hn hm _ _ _ _ v6 v5 v5 v5 (by
      rw [← hv]
      show _ = (21 : K) * v
      clear hδ hN N1 w0 w1 w2 alle hu hv; grind +ring)
  have h1 := M.monoton (hat _ (0, 0) T1) (M.oder (hat _ (0, 0) T2) ganz.1) (fun l hl => by
    by_cases hb : ∃ a, a < n ∧ ∃ b, b < m ∧
        ¬ feld l (spitz (1 - zahl n * (zahl m * δ)) δ a b) = (a, b)
    · exact Or.inr hb
    · refine Or.inl (Satz5_Lauf n m hn hm (q l) (q' l) u v hu0 hv0 (gut l hb) (hq l).nonneg
        (hq' l).nonneg ?_ _ (regel l _ T2))
      have := regel l _ T1
      rwa [hl] at this)
  have h2 := le_trans h1 (le_trans (M.oder_le (hat _ (0, 0) T2) ganz.1)
    (add_le (le_refl _) summe_schlecht))
  rw [alle _ T1 0 0 (by omega) (by omega), alle _ T2 0 0 (by omega) (by omega)] at h2
  have h3 : 10 * u ≤ 6 * v + zahl n * zahl m * (zahl n * zahl m * δ) := h2
  -- 10/31 ≤ 6/21 + 1/28 ist falsch
  have h4 := mul_nonneg (zahl_nonneg (K := K) 18228) (sub_nonneg.2 h3)
  have hu' : (31 : K) * u = 1 := hu
  have hv' : (21 : K) * v = 1 := hv
  have h5 : (OfNat.ofNat (α := K) 18228) * (6 * v + zahl n * zahl m * (zahl n * zahl m * δ) - 10 * u) =
      -21 := by
    show (18228 : K) * _ = _
    generalize (zahl n * zahl m * (zahl n * zahl m * δ) : K) = x at *
    have h6 : (18228 : K) * (6 * v + x - 10 * u) = 5208 * (21 * v) + 651 * (28 * x) - 5880 * (31 * u) := by
      clear hδ hN N1 w0 w1 w2 alle hu hv hu' hv' h1 h2 h3 h4 gut summe_schlecht ganz reihe schlecht
      grind +ring
    rw [h6, hu', hv', w1]
    clear hδ hN N1 w0 w1 w2 alle hu hv hu' hv' h1 h2 h3 h4 h6 gut summe_schlecht ganz reihe schlecht
    grind +ring
  rw [h5] at h4
  have h6 := zp 21 (by decide)
  have h7 : (0 : K) < -21 + 21 := by
    have := add_le h4 (le_refl (OfNat.ofNat (α := K) 21))
    rw [CommRing.zero_add] at this
    exact lt_of_lt_of_le h6 this
  rw [CommRing.neg_add_cancel] at h7
  exact Geordnet.nicht_selbst 0 h7

end

/-! ## Satz 6: warum bei 2√2 Schluss ist -/

section
variable {K : Type} [CommRing K]

/-- Das Produkt a·b zweier Pfeile mit n Koordinaten, Σ a_i·b_i. -/
def punkt (n : Nat) (a b : Nat → K) : K := summe n (fun i => a i * b i)

/-- a·b = b·a. -/
theorem punkt_komm (n : Nat) (a b : Nat → K) : punkt n a b = punkt n b a :=
  summe_gleich n _ _ (fun _ _ => CommRing.mul_comm _ _)

/-- b·(s·x + t·y) = s·(b·x) + t·(b·y). -/
theorem punkt_linear (n : Nat) (b x y : Nat → K) (s t : K) :
    punkt n b (fun i => s * x i + t * y i) = s * punkt n b x + t * punkt n b y := by
  unfold punkt
  induction n with
  | zero => simp only [summe]; grind +ring
  | succ n ih => simp only [summe]; rw [ih]; grind +ring

/-- |s·x + t·y|² = s²|x|² + 2st·(x·y) + t²|y|². -/
theorem laenge_linear (n : Nat) (x y : Nat → K) (s t : K) :
    punkt n (fun i => s * x i + t * y i) (fun i => s * x i + t * y i) =
      s * s * punkt n x x + 2 * (s * t) * punkt n x y + t * t * punkt n y y := by
  unfold punkt
  induction n with
  | zero => simp only [summe]; grind +ring
  | succ n ih => simp only [summe]; rw [ih]; grind +ring

/-- Die Quadrate der beiden Diagonalen eines Parallelogramms geben zusammen 2(|v|² + |v'|²). -/
theorem Parallelogramm (n : Nat) (v v' : Nat → K) :
    punkt n (fun i => v i + v' i) (fun i => v i + v' i) +
      punkt n (fun i => v' i - v i) (fun i => v' i - v i) = 2 * (punkt n v v + punkt n v' v') := by
  unfold punkt
  induction n with
  | zero => simp only [summe]; grind +ring
  | succ n ih =>
    simp only [summe]
    generalize summe n (fun i => (v i + v' i) * (v i + v' i)) = a at *
    generalize summe n (fun i => (v' i - v i) * (v' i - v i)) = b at *
    generalize summe n (fun i => v i * v i) = c at *
    generalize summe n (fun i => v' i * v' i) = d at *
    grind +ring

variable [Geordnet K]

/-- |a|² ist nie negativ. -/
theorem laenge_nonneg (n : Nat) (a : Nat → K) : 0 ≤ punkt n a a :=
  summe_nonneg n _ (fun _ _ => quadrat _)

/-- Ein Pfeil b, höchstens so lang wie 1, sieht von jedem Pfeil P höchstens dessen Länge:
    (b·P)² ≤ |P|². -/
theorem hoechstens_Laenge (n : Nat) (b P : Nat → K) (hb : punkt n b b ≤ 1) :
    punkt n b P * punkt n b P ≤ punkt n P P := by
  -- |P − (b·P)b|² ≥ 0
  have h1 := laenge_nonneg n (fun i => 1 * P i + -(punkt n b P) * b i)
  rw [laenge_linear, punkt_komm n P b] at h1
  have h3 := mul_nonneg (quadrat (punkt n b P)) (sub_nonneg.2 hb)
  generalize punkt n b P = c at *
  generalize punkt n b b = d at *
  generalize punkt n P P = q at *
  refine le_aus _ (add_nonneg h1 h3) ?_
  clear h1 h3 hb; grind +ring

/-- Aus x² ≤ s² mit s ≥ 0 folgt |x| ≤ s. -/
theorem betrag_aus_Quadrat {x s : K} (hs : 0 ≤ s) (h : x * x ≤ s * s) : betrag x ≤ s := by
  have key : ∀ y : K, y * y ≤ s * s → y ≤ s := by
    intro y hy
    apply le_of_pow_le hs 2 (by decide)
    rwa [CommRing.pow_succ, CommRing.pow_succ, CommRing.pow_zero, CommRing.one_mul, CommRing.pow_succ,
      CommRing.pow_succ, CommRing.pow_zero, CommRing.one_mul]
  have h1 := key (-x) (by rwa [CommRing.neg_mul, CommRing.mul_neg, CommRing.neg_neg])
  exact betrag_le.2 ⟨le_aus (s - -x) (sub_nonneg.2 h1) (by clear h h1 key; grind +ring), key x h⟩

/-- Zwei Strecken, deren Quadrate zusammen höchstens 4 geben, sind zusammen höchstens 2√2 lang:
    (s + t)² ≤ 8. -/
theorem zwei_Strecken {s t : K} (h : s * s + t * t ≤ 4) : (s + t) * (s + t) ≤ 8 := by
  refine le_aus ((s - t) * (s - t) + ((4 - (s * s + t * t)) + (4 - (s * s + t * t))))
    (add_nonneg (quadrat _) (add_nonneg (sub_nonneg.2 h) (sub_nonneg.2 h))) ?_
  clear h; grind +ring

/-- Gleichung (426tsir) und der Schluss von Satz 6, für Pfeile mit beliebig vielen Koordinaten in jedem
    geordneten Körper. b und b' haben höchstens die Länge 1, ebenso v und v'. s und t sind die Längen der
    beiden Diagonalen, s = |v + v'| und t = |v − v'|. Dann ist |S| ≤ s + t für
    S = b·(v + v') + b'·(v' − v), und S² ≤ 8 sowie (s + t)² ≤ 8, also |S| ≤ s + t ≤ 2√2. -/
theorem Satz6_Pfeile (n : Nat) (b b' v v' : Nat → K) (hb : punkt n b b ≤ 1) (hb' : punkt n b' b' ≤ 1)
    (hv : punkt n v v ≤ 1) (hv' : punkt n v' v' ≤ 1) :
    (punkt n b (fun i => v i + v' i) + punkt n b' (fun i => v' i - v i)) *
        (punkt n b (fun i => v i + v' i) + punkt n b' (fun i => v' i - v i)) ≤ 8 ∧
      ∀ s t : K, 0 ≤ s → 0 ≤ t → s * s = punkt n (fun i => v i + v' i) (fun i => v i + v' i) →
        t * t = punkt n (fun i => v' i - v i) (fun i => v' i - v i) →
        betrag (punkt n b (fun i => v i + v' i) + punkt n b' (fun i => v' i - v i)) ≤ s + t ∧
          (s + t) * (s + t) ≤ 8 := by
  have h1 := hoechstens_Laenge n b (fun i => v i + v' i) hb
  have h2 := hoechstens_Laenge n b' (fun i => v' i - v i) hb'
  have h3 := Parallelogramm n v v'
  have h4 := add_le hv hv'
  have h5 : punkt n (fun i => v i + v' i) (fun i => v i + v' i) +
      punkt n (fun i => v' i - v i) (fun i => v' i - v i) ≤ 4 := by
    rw [h3]
    refine le_aus _ (add_nonneg (sub_nonneg.2 h4) (sub_nonneg.2 h4)) ?_
    clear h1 h2 h3 h4; grind +ring
  refine ⟨zwei_Strecken (le_trans (add_le h1 h2) h5), fun s t hs ht es et => ⟨?_, ?_⟩⟩
  · rw [← es] at h1
    rw [← et] at h2
    exact betrag_add (betrag_aus_Quadrat hs h1) (betrag_aus_Quadrat ht h2)
  · rw [← es, ← et] at h5
    exact zwei_Strecken h5

/-- As Ausgang hinzugenommen und gemittelt, v = p·r₊ − (1−p)·r₋: Der Pfeil v ist höchstens 1 lang, wenn
    r₊ und r₋ in der Kugel liegen. -/
theorem Mittel_in_Kugel (n : Nat) (p : K) (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (x y : Nat → K)
    (hx : punkt n x x ≤ 1) (hy : punkt n y y ≤ 1) :
    punkt n (fun i => p * x i + -(1 - p) * y i) (fun i => p * x i + -(1 - p) * y i) ≤ 1 := by
  have h1 := laenge_nonneg n (fun i => 1 * x i + 1 * y i)
  rw [laenge_linear] at h1 ⊢
  have hq := sub_nonneg.2 hp1
  have h3 := mul_nonneg (mul_nonneg hp0 hq) h1
  have h4 := mul_nonneg hp0 (sub_nonneg.2 hx)
  have h5 := mul_nonneg hq (sub_nonneg.2 hy)
  generalize punkt n x x = a at *
  generalize punkt n y y = b at *
  generalize punkt n x y = c at *
  refine le_aus _ (add_nonneg h3 (add_nonneg h4 h5)) ?_
  clear h1 h3 h4 h5 hx hy hp0 hp1 hq; grind +ring

/-- Anteil gleicher minus Anteil verschiedener Ausgänge bei zwei Messungen X und Y, die in jedem Lauf +
    (die Aussage gilt) oder − (sie gilt nicht) zeigen. -/
def E {L : Type} (M : Laeufe L K) (X Y : L → Prop) : K :=
  M.anteil (fun l => X l ↔ Y l) - M.anteil (fun l => ¬ (X l ↔ Y l))

omit [Geordnet K] in
/-- „Gleiche Ausgänge“ heißt: beide + oder beide −. -/
theorem gleich_heisst {L : Type} (X Y : L → Prop) (l : L) :
    ((X l ∧ Y l) ∨ (¬ X l ∧ ¬ Y l)) ↔ (X l ↔ Y l) := by
  by_cases h1 : X l <;> by_cases h2 : Y l <;> simp [h1, h2]

/-- Auch „gleiche Ausgänge“ hat einen Anteil. -/
theorem gleich_hat {L : Type} (M : Laeufe L K) {X Y : L → Prop} (hX : M.hat X) (hY : M.hat Y) :
    M.hat (fun l => X l ↔ Y l) :=
  M.hat_wie (gleich_heisst X Y) (M.oder (M.und _ _ hX hY) (M.und _ _ (M.nicht _ hX) (M.nicht _ hY)))

/-- Was B nach As Abschluss zeigt: Hat A +, so liegt das zweite Teilchen bei r₊, sonst bei r₋. Bs Lage
    in der Richtung b ist die Höhe b·r, also hat + den Anteil (1 + b·r)/2, und B zeigt + genau dann, wenn
    sein Grat y darunter liegt. h ist die Zahl ½. -/
def zeigtB {L : Type} (n : Nat) (h : K) (y : L → K) (A : L → Prop) (rp rm b : Nat → K) (l : L) : Prop :=
  (A l ∧ y l < (1 + punkt n b rp) * h) ∨ (¬ A l ∧ y l < (1 + punkt n b rm) * h)

/-- Zu Satz 6: Ist Bs Grat gleichmäßig verteilt und von As Gerät unabhängig, so ist E(a,b) = b·v mit dem
    Pfeil v = p·r₊ − (1−p)·r₋, der nur an As Messung hängt; p ist der Anteil, in dem A + zeigt. -/
theorem Satz6_Mittel {L : Type} (M : Laeufe L K) (n : Nat) (h : K) (hh : 2 * h = 1) (h0 : 0 ≤ h)
    (y : L → K) (haty : ∀ u, M.hat (fun l => y l < u)) (A : L → Prop) (hatA : M.hat A)
    (frei : ∀ u, 0 ≤ u → u ≤ 1 → M.anteil (fun l => A l ∧ y l < u) = M.anteil A * u ∧
      M.anteil (fun l => ¬ A l ∧ y l < u) = M.anteil (fun l => ¬ A l) * u)
    (rp rm : Nat → K) (hrp : punkt n rp rp ≤ 1) (hrm : punkt n rm rm ≤ 1) (b : Nat → K)
    (hb : punkt n b b ≤ 1) : E M A (zeigtB n h y A rp rm b) =
      punkt n b (fun i => M.anteil A * rp i + -(1 - M.anteil A) * rm i) := by
  -- die Schwellen liegen zwischen 0 und 1
  have schwelle : ∀ r : Nat → K, punkt n r r ≤ 1 →
      0 ≤ (1 + punkt n b r) * h ∧ (1 + punkt n b r) * h ≤ 1 := by
    intro r hr
    have h1 := betrag_le.1 (betrag_aus_Quadrat (x := punkt n b r) (s := 1) one_nonneg (by
      rw [CommRing.mul_one]; exact le_trans (hoechstens_Laenge n b r hb) hr))
    refine ⟨mul_nonneg ?_ h0, ?_⟩
    · exact le_aus _ (sub_nonneg.2 h1.1) (by clear h1 frei hb hrp hrm hr hh; grind +ring)
    · have h2 := mul_nonneg h0 (sub_nonneg.2 h1.2)
      refine le_aus _ h2 ?_
      have : (1 : K) = 2 * h := hh.symm
      generalize punkt n b r = c at *
      clear h1 h2 frei hb hrp hrm hr
      grind +ring
  obtain ⟨u0, u1⟩ := schwelle rp hrp
  obtain ⟨v0, v1⟩ := schwelle rm hrm
  have f1 := (frei _ u0 u1).1
  have f2 := (frei _ v0 v1).2
  -- gleich: (A und y < u) oder (nicht A und nicht y < v)
  have g1 : M.anteil (fun l => A l ↔ zeigtB n h y A rp rm b l) =
      M.anteil (fun l => A l ∧ y l < (1 + punkt n b rp) * h) +
        M.anteil (fun l => ¬ A l ∧ ¬ y l < (1 + punkt n b rm) * h) := by
    rw [← M.plus _ _ (M.und _ _ hatA (haty _)) (M.und _ _ (M.nicht _ hatA) (M.nicht _ (haty _)))
      (fun l h1 h2 => h2.1 h1.1)]
    refine M.wie (fun l => ?_)
    unfold zeigtB
    by_cases ha : A l <;> simp [ha]
  have g2 := M.teilen (M.nicht _ hatA) (haty ((1 + punkt n b rm) * h))
  have g3 := M.gegenteil (M.hat_wie (B := fun l => A l ↔ zeigtB n h y A rp rm b l) (fun l => by
    unfold zeigtB
    by_cases ha : A l <;> simp [ha]) (M.oder (M.und _ _ hatA (haty ((1 + punkt n b rp) * h)))
      (M.und _ _ (M.nicht _ hatA) (M.nicht _ (haty ((1 + punkt n b rm) * h))))))
  unfold E
  rw [g3, g1, f1, punkt_linear]
  rw [f2, M.gegenteil hatA] at g2
  generalize M.anteil (fun l => ¬ A l ∧ ¬ y l < (1 + punkt n b rm) * h) = z at *
  generalize M.anteil A = w at *
  generalize punkt n b rp = c at *
  generalize punkt n b rm = d at *
  have e1 : z = (1 - w) - (1 - w) * ((1 + d) * h) := by
    generalize (1 - w) * ((1 + d) * h) = t at *
    clear g1 g3 f1 f2 u0 u1 v0 v1 frei schwelle hh; grind +ring
  rw [e1]
  have e2 : w * ((1 + c) * h) + (1 - w - (1 - w) * ((1 + d) * h)) -
      (1 - (w * ((1 + c) * h) + (1 - w - (1 - w) * ((1 + d) * h)))) =
      w * (1 + c) * (2 * h) + 1 - 2 * w - (1 - w) * (1 + d) * (2 * h) := by
    clear g1 g2 g3 f1 f2 u0 u1 v0 v1 frei schwelle hh e1; grind +ring
  rw [e2, hh]
  clear g1 g2 g3 f1 f2 u0 u1 v0 v1 frei schwelle hh e1 e2
  grind +ring

/-- **Satz 6.** A misst in einer von zwei Richtungen; A und A' sagen, ob es dabei + zeigt. Danach liegt
    das zweite Teilchen je nach As Ausgang bei r₊ oder r₋ (bei der anderen Richtung r₊', r₋'), auf der
    Zustandskugel oder in ihr, und dieser Punkt hängt nicht von Bs Richtung b oder b' ab. Bs Grat y ist
    gleichmäßig verteilt und von As Gerät unabhängig. Dann ist S² ≤ 8, also |S| ≤ 2√2, für
    S = E(a,b) − E(a,b') + E(a',b) + E(a',b'). Die Pfeile dürfen beliebig viele Koordinaten haben. -/
theorem Satz6 {L : Type} (M : Laeufe L K) (n : Nat) (h : K) (hh : 2 * h = 1) (h0 : 0 ≤ h) (y : L → K)
    (haty : ∀ u, M.hat (fun l => y l < u)) (A A' : L → Prop) (hatA : M.hat A) (hatA' : M.hat A')
    (frei : ∀ u, 0 ≤ u → u ≤ 1 → M.anteil (fun l => A l ∧ y l < u) = M.anteil A * u ∧
      M.anteil (fun l => ¬ A l ∧ y l < u) = M.anteil (fun l => ¬ A l) * u)
    (frei' : ∀ u, 0 ≤ u → u ≤ 1 → M.anteil (fun l => A' l ∧ y l < u) = M.anteil A' * u ∧
      M.anteil (fun l => ¬ A' l ∧ y l < u) = M.anteil (fun l => ¬ A' l) * u)
    (rp rm rp' rm' : Nat → K) (hrp : punkt n rp rp ≤ 1) (hrm : punkt n rm rm ≤ 1)
    (hrp' : punkt n rp' rp' ≤ 1) (hrm' : punkt n rm' rm' ≤ 1) (b b' : Nat → K)
    (hb : punkt n b b ≤ 1) (hb' : punkt n b' b' ≤ 1) (S : K)
    (hS : S = E M A (zeigtB n h y A rp rm b) - E M A (zeigtB n h y A rp rm b') +
      E M A' (zeigtB n h y A' rp' rm' b) + E M A' (zeigtB n h y A' rp' rm' b')) :
    S * S ≤ 8 := by
  have hv := Mittel_in_Kugel n _ (M.nonneg _ hatA) (M.hoechstens_eins hatA) rp rm hrp hrm
  have hv' := Mittel_in_Kugel n _ (M.nonneg _ hatA') (M.hoechstens_eins hatA') rp' rm' hrp' hrm'
  rw [Satz6_Mittel M n h hh h0 y haty A hatA frei rp rm hrp hrm b hb,
    Satz6_Mittel M n h hh h0 y haty A hatA frei rp rm hrp hrm b' hb',
    Satz6_Mittel M n h hh h0 y haty A' hatA' frei' rp' rm' hrp' hrm' b hb,
    Satz6_Mittel M n h hh h0 y haty A' hatA' frei' rp' rm' hrp' hrm' b' hb'] at hS
  generalize (fun i => M.anteil A * rp i + -(1 - M.anteil A) * rm i) = v at *
  generalize (fun i => M.anteil A' * rp' i + -(1 - M.anteil A') * rm' i) = v' at *
  have h1 := (Satz6_Pfeile n b b' v v' hb hb' hv hv').1
  have p1 : punkt n b (fun i => v i + v' i) = punkt n b v + punkt n b v' := by
    have := punkt_linear n b v v' 1 1
    simp only [CommRing.one_mul] at this
    exact this
  have p2 : punkt n b' (fun i => v' i - v i) = punkt n b' v' - punkt n b' v := by
    have h2 := punkt_linear n b' v' v 1 (-1)
    have h3 : (fun i => (1 : K) * v' i + -1 * v i) = fun i => v' i - v i := by
      funext i; clear h1 h2 hS; grind +ring
    rw [h3] at h2
    rw [h2]
    clear h1 h2 h3 hS; grind +ring
  rw [p1, p2] at h1
  have e1 : S = punkt n b v + punkt n b v' + (punkt n b' v' - punkt n b' v) := by
    rw [hS]; clear h1 hS p1 p2; grind +ring
  rwa [e1]

end

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Zum voll verschränkten Paar: Ist a ein Pfeil der Länge 1 und liegt r in der Kugel und hat längs a die
    Höhe −1, so liegt r genau gegenüber, r = −a. Dafür muss man nicht voraussetzen, dass das Paar keine
    Richtung bevorzugt. -/
theorem genau_gegenueber (n : Nat) (a r : Nat → K) (ha : punkt n a a = 1) (hr : punkt n r r ≤ 1)
    (h : punkt n a r = -1) : ∀ i, i < n → r i = -(a i) := by
  have h1 := laenge_linear n a r 1 1
  have h2 := laenge_nonneg n (fun i => 1 * a i + 1 * r i)
  have h3 : punkt n (fun i => 1 * a i + 1 * r i) (fun i => 1 * a i + 1 * r i) ≤ 0 := by
    rw [h1, ha, h]
    refine le_aus (1 - punkt n r r) (sub_nonneg.2 hr) ?_
    generalize punkt n r r = q
    clear h1 h2 ha hr h; grind +ring
  have h4 := summe_null_glied n _ (fun i _ => quadrat (1 * a i + 1 * r i)) (le_antisymm h3 h2)
  intro i hi
  have h5 : 1 * a i + 1 * r i = 0 := (ohne_Nullteiler _ _ (h4 i hi)).elim id id
  have h6 : r i = 1 * a i + 1 * r i - a i := by clear h1 h2 h3 h4 h5 ha hr h; grind +ring
  rw [h6, h5]
  clear h1 h2 h3 h4 h5 h6 ha hr h; grind +ring

/-- Zu Satz 6, die ganze Kurve: Zeigen beide Teilchen bei gleicher Richtung immer Entgegengesetztes, hat
    also das zweite nach As Ausgang + längs a die Höhe −1 und nach − die Höhe +1, so ist
    E(a,b) = −a·b, das ist −cos θ. Der Pfeil v = p·r₊ − (1−p)·r₋ aus `Satz6_Mittel` ist dann −a, gleich
    wie oft A + zeigt. -/
theorem Satz6_Kurve (n : Nat) (a rp rm b : Nat → K) (p : K) (ha : punkt n a a = 1)
    (hrp : punkt n rp rp ≤ 1) (hrm : punkt n rm rm ≤ 1) (h1 : punkt n a rp = -1)
    (h2 : punkt n a rm = 1) :
    punkt n b (fun i => p * rp i + -(1 - p) * rm i) = -punkt n a b := by
  have g1 := genau_gegenueber n a rp ha hrp h1
  -- für r₋ dasselbe mit −a
  have ha' : punkt n (fun i => -(a i)) (fun i => -(a i)) = 1 := by
    rw [← ha]
    exact summe_gleich n _ _ (fun i _ => by clear h1 h2 ha hrp hrm g1; grind +ring)
  have h2' : punkt n (fun i => -(a i)) rm = -1 := by
    rw [← h2]
    have h3 : punkt n (fun i => -(a i)) rm = summe n (fun i => (-1 : K) * (a i * rm i)) :=
      summe_gleich n _ _ (fun i _ => by clear h1 h2 ha hrp hrm g1; grind +ring)
    rw [h3, summe_mal]
    show -1 * punkt n a rm = -punkt n a rm
    clear h1 h2 h3 ha hrp hrm g1 ha'; grind +ring
  have g2 := genau_gegenueber n _ rm ha' hrm h2'
  have h3 : punkt n b (fun i => p * rp i + -(1 - p) * rm i) = summe n (fun i => (-1 : K) * (a i * b i)) :=
    summe_gleich n _ _ (fun i hi => by
      simp only
      rw [g1 i hi, g2 i hi]
      clear h1 h2 ha hrp hrm g1 g2 ha' h2'; grind +ring)
  rw [h3, summe_mal]
  show -1 * punkt n a b = -punkt n a b
  clear h1 h2 h3 ha hrp hrm g1 g2 ha' h2'; grind +ring

omit [Geordnet K] in
/-- Satz 6, der größte Wert wird erreicht: Ist c = 1/√2, also 2c² = 1, so geben vier Richtungen der Länge
    1 in einer Ebene, a ⊥ a' und b, b' unter 45° dazwischen, mit E(a,b) = −a·b genau S² = 8. -/
theorem Satz6_erreicht (c : K) (hc : 2 * (c * c) = 1) :
    ∃ a a' b b' : Nat → K, punkt 3 a a = 1 ∧ punkt 3 a' a' = 1 ∧ punkt 3 b b = 1 ∧ punkt 3 b' b' = 1 ∧
      punkt 3 a a' = 0 ∧
      (-punkt 3 a b - -punkt 3 a b' + -punkt 3 a' b + -punkt 3 a' b') *
        (-punkt 3 a b - -punkt 3 a b' + -punkt 3 a' b + -punkt 3 a' b') = 8 := by
  refine ⟨fun i => if i = 0 then 1 else 0, fun i => if i = 1 then 1 else 0,
    fun i => if i = 0 then c else if i = 1 then c else 0,
    fun i => if i = 0 then -c else if i = 1 then c else 0, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    simp [punkt, summe] <;> grind +ring

/-! ### Woher die Kugel kommt

  Die beiden Stärken α = a₁ + i·a₂ und β = b₁ + i·b₂ einer Überlagerung stehen hier mit Realteil und
  Imaginärteil, denn die komplexen Zahlen über K sind nichts anderes als solche Paare. -/

/-- Der Punkt r = (2 Re ᾱβ, 2 Im ᾱβ, |α|² − |β|²) zur Überlagerung α·ψ₊ + β·ψ₋. -/
def kugelpunkt (a₁ a₂ b₁ b₂ : K) : Nat → K := fun i =>
  if i = 0 then 2 * (a₁ * b₁ + a₂ * b₂) else if i = 1 then 2 * (a₁ * b₂ - a₂ * b₁)
  else a₁ * a₁ + a₂ * a₂ - (b₁ * b₁ + b₂ * b₂)

omit [Geordnet K] in
/-- Zustandskugel: |r|² = (|α|² + |β|²)². Ist die Energie |α|² + |β|² = 1, so liegt r auf der Kugel mit
    dem Radius 1. Eine gemeinsame Phase e₁ + i·e₂ der Länge 1 ändert r nicht. -/
theorem Zustandskugel (a₁ a₂ b₁ b₂ : K) :
    punkt 3 (kugelpunkt a₁ a₂ b₁ b₂) (kugelpunkt a₁ a₂ b₁ b₂) =
      (a₁ * a₁ + a₂ * a₂ + (b₁ * b₁ + b₂ * b₂)) * (a₁ * a₁ + a₂ * a₂ + (b₁ * b₁ + b₂ * b₂)) ∧
    ∀ e₁ e₂ : K, e₁ * e₁ + e₂ * e₂ = 1 →
      kugelpunkt (e₁ * a₁ - e₂ * a₂) (e₁ * a₂ + e₂ * a₁) (e₁ * b₁ - e₂ * b₂) (e₁ * b₂ + e₂ * b₁) =
        kugelpunkt a₁ a₂ b₁ b₂ := by
  constructor
  · simp [punkt, summe, kugelpunkt]; grind +ring
  · intro e₁ e₂ h
    have k1 : ∀ x y z w : K, 2 * ((e₁ * x - e₂ * y) * (e₁ * z - e₂ * w) +
        (e₁ * y + e₂ * x) * (e₁ * w + e₂ * z)) =
        2 * (x * z + y * w) * (e₁ * e₁ + e₂ * e₂) := by intro x y z w; clear h; grind +ring
    have k2 : ∀ x y z w : K, 2 * ((e₁ * x - e₂ * y) * (e₁ * w + e₂ * z) -
        (e₁ * y + e₂ * x) * (e₁ * z - e₂ * w)) =
        2 * (x * w - y * z) * (e₁ * e₁ + e₂ * e₂) := by intro x y z w; clear h; grind +ring
    have k3 : ∀ x y : K, (e₁ * x - e₂ * y) * (e₁ * x - e₂ * y) + (e₁ * y + e₂ * x) * (e₁ * y + e₂ * x) =
        (x * x + y * y) * (e₁ * e₁ + e₂ * e₂) := by intro x y; clear h; grind +ring
    funext i
    simp only [kugelpunkt, k1, k2, k3, h, CommRing.mul_one]

omit [Geordnet K] in
/-- Zustandskugel, der Energieanteil: Zu χ = γψ₊ + δψ₋ gehört ebenso ein Punkt a. Haben χ und Ψ beide die
    Energie 1, so ist der Anteil |γ̄α + δ̄β|² von χ an Ψ gleich ½(1 + a·r); hier steht er mit 2
    malgenommen. Er hängt nur an der Höhe a·r. -/
theorem Zustandskugel_Anteil (a₁ a₂ b₁ b₂ g₁ g₂ d₁ d₂ : K) (hψ : a₁ * a₁ + a₂ * a₂ + (b₁ * b₁ + b₂ * b₂) = 1)
    (hχ : g₁ * g₁ + g₂ * g₂ + (d₁ * d₁ + d₂ * d₂) = 1) :
    2 * ((g₁ * a₁ + g₂ * a₂ + (d₁ * b₁ + d₂ * b₂)) * (g₁ * a₁ + g₂ * a₂ + (d₁ * b₁ + d₂ * b₂)) +
      (g₁ * a₂ - g₂ * a₁ + (d₁ * b₂ - d₂ * b₁)) * (g₁ * a₂ - g₂ * a₁ + (d₁ * b₂ - d₂ * b₁))) =
      1 + punkt 3 (kugelpunkt g₁ g₂ d₁ d₂) (kugelpunkt a₁ a₂ b₁ b₂) := by
  have h1 : (1 : K) = (g₁ * g₁ + g₂ * g₂ + (d₁ * d₁ + d₂ * d₂)) *
      (a₁ * a₁ + a₂ * a₂ + (b₁ * b₁ + b₂ * b₂)) := by rw [hψ, hχ, CommRing.mul_one]
  rw [h1]
  clear hψ hχ h1
  simp [punkt, summe, kugelpunkt]
  grind +ring

omit [Geordnet K] in
/-- Zustandskugel, „jeder Punkt der Kugelfläche kommt vor“: Zu (x, y, z) mit x² + y² + z² = 1 gehört
    α = s, β = (x + iy)/(2s) mit s = √((1+z)/2). Verlangt ist nur, dass es diese Wurzel gibt, wie in den
    reellen Zahlen, und dass sie nicht null ist; u ist 1/(2s). Beim Pol z = −1 nimmt man α = 0, β = 1.
    Halbieren muss man können. -/
theorem Zustandskugel_alle (halb : ∀ a b : K, 2 * a = 2 * b → a = b) (x y z s u : K)
    (h : x * x + y * y + z * z = 1) (hs : 2 * (s * s) = 1 + z) (hu : 2 * (s * u) = 1) :
    (∀ i, i < 3 → kugelpunkt s 0 (x * u) (y * u) i = if i = 0 then x else if i = 1 then y else z) ∧
      s * s + 0 * 0 + (x * u * (x * u) + y * u * (y * u)) = 1 ∧
      ∀ i, i < 3 → kugelpunkt (0 : K) 0 1 0 i = if i = 0 then 0 else if i = 1 then 0 else -1 := by
  have hx : 2 * (s * (x * u) + 0 * (y * u)) = x := by
    have : 2 * (s * (x * u) + 0 * (y * u)) = x * (2 * (s * u)) := by clear h hs hu; grind +ring
    rw [this, hu, CommRing.mul_one]
  have hy : 2 * (s * (y * u) - 0 * (x * u)) = y := by
    have : 2 * (s * (y * u) - 0 * (x * u)) = y * (2 * (s * u)) := by clear h hs hu hx; grind +ring
    rw [this, hu, CommRing.mul_one]
  -- |β|² = (1 − z)/2
  have hb : 2 * (x * u * (x * u) + y * u * (y * u)) = 1 - z := by
    have h1 : x * x + y * y = (1 - z) * (1 + z) := by clear hs hu hx hy; grind +ring
    have h2 : 2 * (x * u * (x * u) + y * u * (y * u)) = 2 * ((x * x + y * y) * (u * u)) := by
      clear h hs hu hx hy h1; grind +ring
    rw [h2, h1, ← hs]
    have h3 : 2 * ((1 - z) * (2 * (s * s)) * (u * u)) = (1 - z) * ((2 * (s * u)) * (2 * (s * u))) := by
      clear h hs hu hx hy h1 h2; grind +ring
    rw [h3, hu, CommRing.mul_one, CommRing.mul_one]
  have hz : s * s + 0 * 0 - (x * u * (x * u) + y * u * (y * u)) = z := by
    apply halb
    have : 2 * (s * s + 0 * 0 - (x * u * (x * u) + y * u * (y * u))) =
        2 * (s * s) - 2 * (x * u * (x * u) + y * u * (y * u)) := by clear h hs hu hx hy hb; grind +ring
    rw [this, hs, hb]
    clear h hs hu hx hy hb this; grind +ring
  refine ⟨fun i hi => ?_, ?_, fun i hi => ?_⟩
  · have : i = 0 ∨ i = 1 ∨ i = 2 := by omega
    rcases this with rfl | rfl | rfl
    · exact hx
    · exact hy
    · exact hz
  · apply halb
    have : 2 * (s * s + 0 * 0 + (x * u * (x * u) + y * u * (y * u))) =
        2 * (s * s) + 2 * (x * u * (x * u) + y * u * (y * u)) := by clear h hs hu hx hy hb hz; grind +ring
    rw [this, hs, hb]
    clear h hs hu hx hy hb hz this; grind +ring
  · have : i = 0 ∨ i = 1 ∨ i = 2 := by omega
    rcases this with rfl | rfl | rfl <;> simp [kugelpunkt] <;> grind +ring

/-! ### Die Schranke 2 für mitgebrachte Antworten -/

omit [Geordnet K] in
/-- Der einzelne Lauf: Sind A, A', B, B' jeweils +1 oder −1, so ist A(B − B') + A'(B + B') immer +2 oder
    −2. -/
theorem Bell_im_Lauf (A A' B B' : K) (hA : A = 1 ∨ A = -1) (hA' : A' = 1 ∨ A' = -1)
    (hB : B = 1 ∨ B = -1) (hB' : B' = 1 ∨ B' = -1) :
    A * (B - B') + A' * (B + B') = 2 ∨ A * (B - B') + A' * (B + B') = -2 := by
  rcases hA with rfl | rfl <;> rcases hA' with rfl | rfl <;> rcases hB with rfl | rfl <;>
    rcases hB' with rfl | rfl <;> first | (left; grind +ring) | (right; grind +ring)

/-- Die Schranke 2 über viele Läufe: Trägt jedes Teilchen seine Antworten bei sich, stehen also in jedem
    Lauf A, A', B und B' fest, so ist −2 ≤ S ≤ 2 für S = E(a,b) − E(a,b') + E(a',b) + E(a',b'), gleich wie
    die Antworten verteilt sind. -/
theorem Bell {L : Type} (M : Laeufe L K) (A A' B B' : L → Prop) (hA : M.hat A) (hA' : M.hat A')
    (hB : M.hat B) (hB' : M.hat B') : betrag (E M A B - E M A B' + E M A' B + E M A' B') ≤ 2 := by
  have h1 := gleich_hat M hA hB
  have h2 := gleich_hat M hA hB'
  have h3 := gleich_hat M hA' hB
  have h4 := gleich_hat M hA' hB'
  have g1 := M.gegenteil h1
  have g2 := M.gegenteil h2
  have g3 := M.gegenteil h3
  have g4 := M.gegenteil h4
  -- immer gilt A≠B oder A=B' oder A'≠B oder A'≠B'
  have o1 := M.oder_le (M.oder (M.nicht _ h1) h2) (M.oder (M.nicht _ h3) (M.nicht _ h4))
  have o2 := add_le (M.oder_le (M.nicht _ h1) h2) (M.oder_le (M.nicht _ h3) (M.nicht _ h4))
  have o3 := le_trans o1 o2
  rw [M.immer (fun l => by
    by_cases a : A l <;> by_cases a' : A' l <;> by_cases b : B l <;> by_cases b' : B' l <;>
      simp [a, a', b, b'])] at o3
  -- aus A=B' folgt A=B oder A'=B oder A'=B'
  have u1 := le_trans (M.oder_le (M.oder h1 h3) h4) (add_le (M.oder_le h1 h3) (le_refl _))
  have u2 := le_trans (M.monoton h2 (M.oder (M.oder h1 h3) h4) (fun l => by
    by_cases a : A l <;> by_cases a' : A' l <;> by_cases b : B l <;> by_cases b' : B' l <;>
      simp [a, a', b, b'])) u1
  unfold E
  rw [g1, g2, g3, g4]
  rw [g1, g3, g4] at o3
  clear g1 g2 g3 g4 o1 o2 u1 h1 h2 h3 h4
  generalize M.anteil (fun l => A l ↔ B l) = e1 at *
  generalize M.anteil (fun l => A l ↔ B' l) = e2 at *
  generalize M.anteil (fun l => A' l ↔ B l) = e3 at *
  generalize M.anteil (fun l => A' l ↔ B' l) = e4 at *
  refine betrag_le.2 ⟨?_, ?_⟩
  · refine le_aus _ (add_nonneg (sub_nonneg.2 u2) (sub_nonneg.2 u2)) ?_
    clear u2 o3; grind +ring
  · refine le_aus _ (add_nonneg (sub_nonneg.2 o3) (sub_nonneg.2 o3)) ?_
    clear u2 o3; grind +ring

end

/-! ## Was A bei B mindestens bewirkt -/

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Der Kern: Zwei Größen B und B₀ gehen mindestens in der halben Summe der Abstände ihrer Häufigkeiten
    auseinander, hier gemeinsam mit einer dritten Größe A gezählt:
    Σ_ij |Anteil(A=i, B=j) − Anteil(A=i, B₀=j)| ≤ 2·Anteil(B ≠ B₀). A hat n Werte, B und B₀ haben m. -/
theorem Auseinander_mit {L : Type} (M : Laeufe L K) (n m : Nat) (hm : 0 < m) (A B B₀ : L → Nat)
    (hatA : ∀ i, M.hat (fun l => A l = i)) (hatB : ∀ j, M.hat (fun l => B l = j))
    (hatB₀ : ∀ j, M.hat (fun l => B₀ l = j)) (hA : ∀ l, A l < n) (hB : ∀ l, B l < m)
    (hB₀ : ∀ l, B₀ l < m) :
    summe n (fun i => summe m (fun j => betrag (M.anteil (fun l => A l = i ∧ B l = j) -
      M.anteil (fun l => A l = i ∧ B₀ l = j)))) ≤ 2 * M.anteil (fun l => B l ≠ B₀ l) := by
  have hne : M.hat (fun l => B l ≠ B₀ l) :=
    M.hat_wie (A := fun l => ¬ B₀ l = B l) (fun l => ⟨fun h h' => h h'.symm, fun h h' => h h'.symm⟩)
      (M.nicht _ (M.stueckweise B m (fun j l => B₀ l = j) (fun j _ => hatB j) (fun j _ => hatB₀ j)
        hB hm).1)
  -- jedes Glied einzeln
  have glied : ∀ i j, betrag (M.anteil (fun l => A l = i ∧ B l = j) -
      M.anteil (fun l => A l = i ∧ B₀ l = j)) ≤
      M.anteil (fun l => (B l ≠ B₀ l ∧ A l = i) ∧ B l = j) +
        M.anteil (fun l => (B l ≠ B₀ l ∧ A l = i) ∧ B₀ l = j) := by
    intro i j
    have h1 := M.teilen (M.und _ _ (hatA i) (hatB j)) (hatB₀ j)
    have h2 := M.teilen (M.und _ _ (hatA i) (hatB₀ j)) (hatB j)
    have w1 : M.anteil (fun l => (A l = i ∧ B₀ l = j) ∧ B l = j) =
        M.anteil (fun l => (A l = i ∧ B l = j) ∧ B₀ l = j) :=
      M.wie (fun l => ⟨fun h => ⟨⟨h.1.1, h.2⟩, h.1.2⟩, fun h => ⟨⟨h.1.1, h.2⟩, h.1.2⟩⟩)
    have w2 : M.anteil (fun l => (A l = i ∧ B l = j) ∧ ¬ B₀ l = j) =
        M.anteil (fun l => (B l ≠ B₀ l ∧ A l = i) ∧ B l = j) :=
      M.wie (fun l => ⟨fun h => ⟨⟨fun h' => h.2 (h' ▸ h.1.2), h.1.1⟩, h.1.2⟩,
        fun h => ⟨⟨h.1.2, h.2⟩, fun h' => h.1.1 (h.2.trans h'.symm)⟩⟩)
    have w3 : M.anteil (fun l => (A l = i ∧ B₀ l = j) ∧ ¬ B l = j) =
        M.anteil (fun l => (B l ≠ B₀ l ∧ A l = i) ∧ B₀ l = j) :=
      M.wie (fun l => ⟨fun h => ⟨⟨fun h' => h.2 (h'.trans h.1.2), h.1.1⟩, h.1.2⟩,
        fun h => ⟨⟨h.1.2, h.2⟩, fun h' => h.1.1 (h'.trans h.2.symm)⟩⟩)
    have n1 := M.nonneg _ (M.und _ _ (M.und _ _ hne (hatA i)) (hatB j))
    have n2 := M.nonneg _ (M.und _ _ (M.und _ _ hne (hatA i)) (hatB₀ j))
    rw [w2] at h1
    rw [w1, w3] at h2
    rw [h1, h2]
    generalize M.anteil (fun l => (A l = i ∧ B l = j) ∧ B₀ l = j) = a at *
    generalize M.anteil (fun l => (B l ≠ B₀ l ∧ A l = i) ∧ B l = j) = b at *
    generalize M.anteil (fun l => (B l ≠ B₀ l ∧ A l = i) ∧ B₀ l = j) = c at *
    clear h1 h2 w1 w2 w3
    refine betrag_le.2 ⟨?_, ?_⟩
    · exact le_aus _ (add_nonneg n1 n1) (by clear n1 n2; grind +ring)
    · exact le_aus _ (add_nonneg n2 n2) (by clear n1 n2; grind +ring)
  refine le_trans (summe_le n _ _ (fun i _ => summe_le m _ _ (fun j _ => glied i j))) ?_
  -- über j und i zusammengezählt
  have h3 : ∀ i, i < n → summe m (fun j => M.anteil (fun l => (B l ≠ B₀ l ∧ A l = i) ∧ B l = j) +
      M.anteil (fun l => (B l ≠ B₀ l ∧ A l = i) ∧ B₀ l = j)) =
      2 * M.anteil (fun l => B l ≠ B₀ l ∧ A l = i) := by
    intro i _
    have h4 := M.und _ _ hne (hatA i)
    rw [summe_plus, M.zerlegen h4 B m (fun j _ => hatB j) (fun l _ => hB l),
      M.zerlegen h4 B₀ m (fun j _ => hatB₀ j) (fun l _ => hB₀ l)]
    generalize M.anteil (fun l => B l ≠ B₀ l ∧ A l = i) = a
    clear glied; grind +ring
  rw [summe_gleich n _ _ h3, summe_mal, M.zerlegen hne A n (fun i _ => hatA i) (fun l _ => hA l)]
  exact le_refl _

/-- Zwei Größen X und Y mit den Werten 0, …, m − 1 gehen mindestens in der halben Summe der Abstände
    ihrer Häufigkeiten auseinander, gleich wie sie zusammenhängen: Σ_j |Anteil(X=j) − Anteil(Y=j)| ist
    höchstens das Doppelte des Anteils der Läufe mit X ≠ Y. -/
theorem Auseinander {L : Type} (M : Laeufe L K) (m : Nat) (hm : 0 < m) (X Y : L → Nat)
    (hatX : ∀ j, M.hat (fun l => X l = j)) (hatY : ∀ j, M.hat (fun l => Y l = j))
    (hX : ∀ l, X l < m) (hY : ∀ l, Y l < m) :
    summe m (fun j => betrag (M.anteil (fun l => X l = j) - M.anteil (fun l => Y l = j))) ≤
      2 * M.anteil (fun l => X l ≠ Y l) := by
  have hz : M.hat (fun _ : L => (0 : Nat) = 0) :=
    M.hat_wie (fun l => ⟨fun _ => rfl, fun _ => trivial⟩) M.hat_alle
  have h1 := Auseinander_mit M 1 m hm (fun _ => 0) X Y (fun i => by
    by_cases h : i = 0
    · subst h; exact hz
    · exact M.hat_wie (fun l => ⟨fun h' => absurd rfl h', fun h' => absurd h'.symm h⟩) (M.nicht _ hz))
    hatX hatY (fun _ => Nat.zero_lt_one) hX hY
  have h2 : ∀ (Z : L → Nat) j, M.anteil (fun l => (0 : Nat) = 0 ∧ Z l = j) = M.anteil (fun l => Z l = j) :=
    fun Z j => M.wie (fun l => ⟨(·.2), fun h => ⟨rfl, h⟩⟩)
  have h3 : summe 1 (fun i => summe m (fun j => betrag (M.anteil (fun l => (0 : Nat) = i ∧ X l = j) -
      M.anteil (fun l => (0 : Nat) = i ∧ Y l = j)))) =
      summe m (fun j => betrag (M.anteil (fun l => X l = j) - M.anteil (fun l => Y l = j))) := by
    show 0 + summe m _ = _
    rw [CommRing.zero_add]
    exact summe_gleich m _ _ (fun j _ => by rw [h2, h2])
  rw [← h3]
  exact h1

/-- „Was A bei B mindestens bewirkt“: B₀ ist der Ausgang, den Bs Gerät mit den Spaltensummen gezeigt
    hätte, B der wirkliche in der Zeile, die As Ausgang festlegt. Geben die Geräte jede Häufigkeit gleich
    dem Anteil (rechte Seite von Satz 3), so sind B und B₀ mindestens in ½·Σ_ij |p_ij − p_i^A·p_j^B| der
    Läufe verschieden, mit p_ij = p_i·r_ij. -/
theorem Was_A_bei_B_bewirkt {L : Type} (M : Laeufe L K) (n m : Nat) (zA zB : L → (Nat → K) → Nat)
    (gA : Geraet n zA) (gB : Geraet m zB) (hn : 0 < n) (hm : 0 < m)
    (hatA : ∀ p i, Anteile n p → M.hat (fun l => zA l p = i))
    (hatB : ∀ r j, Anteile m r → M.hat (fun l => zB l r = j))
    (G : ∀ p r i j, Anteile n p → Anteile m r → i < n → j < m →
      M.anteil (fun l => zA l p = i ∧ zB l r = j) = p i * r j)
    (p : Nat → K) (r : Nat → Nat → K) (hp : Anteile n p) (hr : ∀ i, i < n → Anteile m (r i)) :
    summe n (fun i => summe m (fun j => betrag (p i * r i j - p i * summe n (fun k => p k * r k j)))) ≤
      2 * M.anteil (fun l => zB l (r (zA l p)) ≠ zB l (fun j => summe n (fun k => p k * r k j))) := by
  have hmix := mischen n m p r hp hr
  have h1 := Auseinander_mit M n m hm (fun l => zA l p) (fun l => zB l (r (zA l p)))
    (fun l => zB l (fun j => summe n (fun k => p k * r k j))) (fun i => hatA p i hp)
    (fun j => (M.stueckweise (fun l => zA l p) n (fun i l => zB l (r i) = j) (fun i _ => hatA p i hp)
      (fun i hi => hatB (r i) j (hr i hi)) (fun l => (gA l p hp).1) hn).1)
    (fun j => hatB _ j hmix) (fun l => (gA l p hp).1)
    (fun l => (gB l _ (hr _ (gA l p hp).1)).1) (fun l => (gB l _ hmix).1)
  refine le_trans ?_ h1
  refine summe_le n _ _ (fun i hi => summe_le m _ _ (fun j hj => ?_))
  have h2 : M.anteil (fun l => zA l p = i ∧ zB l (r (zA l p)) = j) = p i * r i j := by
    rw [← G p (r i) i j hp (hr i hi) hi hj]
    exact M.wie (fun l => ⟨fun h => ⟨h.1, h.1 ▸ h.2⟩, fun h => ⟨h.1, h.1.symm ▸ h.2⟩⟩)
  rw [h2, G p _ i j hp hmix hi hj]
  exact le_refl _

/-- Hat B zwei Ausgänge, so ist es genau dieser Wert: In der Zeile i zeigt B den ersten Ausgang, wenn
    sein Grat y unter der Schwelle u_i liegt, vorher war die Schwelle u₀. Betroffen ist in der Zeile i
    genau der Bereich zwischen beiden, zusammen also Σ_i p_i·|u_i − u₀| der Läufe. Das ist die halbe Summe
    der Abstände, denn für den zweiten Ausgang ist der Abstand derselbe. -/
theorem Genau_bei_zwei {L : Type} (M : Laeufe L K) (n : Nat) (hn : 0 < n) (A : L → Nat) (y : L → K)
    (hatA : ∀ i, M.hat (fun l => A l = i)) (haty : ∀ u, M.hat (fun l => y l < u)) (hA : ∀ l, A l < n)
    (p u : Nat → K) (u₀ : K)
    (frei : ∀ i, i < n → ∀ a b, a ≤ b → (a = u i ∨ a = u₀) → (b = u i ∨ b = u₀) →
      M.anteil (fun l => A l = i ∧ (a ≤ y l ∧ y l < b)) = p i * (b - a)) :
    M.anteil (fun l => ¬ (y l < u (A l) ↔ y l < u₀)) = summe n (fun i => p i * betrag (u i - u₀)) ∧
      ∀ i, 2 * betrag (p i * u i - p i * u₀) =
        betrag (p i * u i - p i * u₀) + betrag (p i * (1 - u i) - p i * (1 - u₀)) := by
  have hatXor : ∀ i, M.hat (fun l => ¬ (y l < u i ↔ y l < u₀)) := fun i =>
    M.nicht _ (gleich_hat M (haty _) (haty _))
  constructor
  · rw [(M.stueckweise A n (fun i l => ¬ (y l < u i ↔ y l < u₀)) (fun i _ => hatA i)
      (fun i _ => hatXor i) hA hn).2]
    refine summe_gleich n _ _ (fun i hi => ?_)
    rcases le_or_lt (u i) u₀ with h | h
    · -- u_i ≤ u₀
      have h1 := frei i hi (u i) u₀ h (Or.inl rfl) (Or.inr rfl)
      rw [M.wie (B := fun l => A l = i ∧ ¬ (y l < u i ↔ y l < u₀)) (fun l => by
        constructor
        · rintro ⟨h2, h3, h4⟩
          exact ⟨h2, fun h5 => not_lt_of_le h3 (h5.2 h4)⟩
        · rintro ⟨h2, h3⟩
          refine ⟨h2, ?_⟩
          rcases le_or_lt (u i) (y l) with h4 | h4
          · refine ⟨h4, ?_⟩
            rcases le_or_lt u₀ (y l) with h5 | h5
            · exact absurd ⟨fun h6 => absurd h6 (not_lt_of_le h4), fun h6 => absurd h6 (not_lt_of_le h5)⟩ h3
            · exact h5
          · exact absurd ⟨fun _ => lt_of_lt_of_le h4 h, fun _ => h4⟩ h3)] at h1
      rw [h1]
      have h2 : betrag (u i - u₀) = u₀ - u i := by
        refine le_antisymm (betrag_le.2 ⟨?_, ?_⟩) ?_
        · exact le_aus 0 (le_refl 0) (by clear h1 h frei; grind +ring)
        · refine le_aus _ (add_nonneg (sub_nonneg.2 h) (sub_nonneg.2 h)) (by clear h1 h frei; grind +ring)
        · have h3 := (betrag_le.1 (le_refl (betrag (u i - u₀)))).1
          refine le_aus _ (sub_nonneg.2 h3) ?_
          generalize betrag (u i - u₀) = t
          clear h1 h h3 frei; grind +ring
      rw [h2]
    · -- u₀ < u_i
      have h0 := le_of_lt h
      have h1 := frei i hi u₀ (u i) h0 (Or.inr rfl) (Or.inl rfl)
      rw [M.wie (B := fun l => A l = i ∧ ¬ (y l < u i ↔ y l < u₀)) (fun l => by
        constructor
        · rintro ⟨h2, h3, h4⟩
          exact ⟨h2, fun h5 => not_lt_of_le h3 (h5.1 h4)⟩
        · rintro ⟨h2, h3⟩
          refine ⟨h2, ?_⟩
          rcases le_or_lt u₀ (y l) with h4 | h4
          · refine ⟨h4, ?_⟩
            rcases le_or_lt (u i) (y l) with h5 | h5
            · exact absurd ⟨fun h6 => absurd h6 (not_lt_of_le h5), fun h6 => absurd h6 (not_lt_of_le h4)⟩ h3
            · exact h5
          · exact absurd ⟨fun _ => h4, fun _ => Geordnet.weiter _ _ _ h4 h⟩ h3)] at h1
      rw [h1]
      have h2 : betrag (u i - u₀) = u i - u₀ := by unfold betrag; exact if_pos (sub_nonneg.2 h0)
      rw [h2]
  · intro i
    have h1 : p i * (1 - u i) - p i * (1 - u₀) = -(p i * u i - p i * u₀) := by clear frei; grind +ring
    have h2 : betrag (-(p i * u i - p i * u₀)) = betrag (p i * u i - p i * u₀) := by
      refine le_antisymm (betrag_neg (le_refl _)) ?_
      have h3 := betrag_neg (le_refl (betrag (-(p i * u i - p i * u₀))))
      rwa [CommRing.neg_neg] at h3
    rw [h1, h2]
    generalize betrag (p i * u i - p i * u₀) = t
    clear h1 h2 frei; grind +ring

end

/-! ## Satz 8, der Rechenkern: ein faires Spiel genau bei σ² = k

  Für dx = k·z·dt + σ·dW ist k·z·f' + ½σ²·f'' die mittlere Änderung einer Größe f(x) je Zeit (bekannt).
  Ist sie null, so ist f ein faires Spiel. Hier steht sie mit 2 malgenommen, 2k·z·f' + σ²·f''. Die
  Ableitung nach x ist eine Abbildung d auf den Größen, von der nur Summenregel und Produktregel gebraucht
  werden. Die Voraussetzungen der Sätze erfüllen zum Beispiel die beliebig oft ableitbaren Funktionen
  einer reellen Zahl x mit d = d/dx und den Gewichten w_f = p_f·e^{s_f·x}, p_f > 0. -/

section
variable {α : Type} [CommRing α]

/-- Die Ableitung der Null ist null. -/
theorem Ableitung.null {d : α → α} (h : Ableitung d) : d 0 = 0 := by
  have h1 := h.plus 0 0
  rw [CommRing.add_zero] at h1
  generalize d 0 = x at *
  grind +ring

/-- Die Ableitung einer Summe ist die Summe der Ableitungen. -/
theorem Ableitung.summe {d : α → α} (h : Ableitung d) (n : Nat) (f : Nat → α) :
    d (summe n f) = FfgftPilot.Determinante.summe n (fun i => d (f i)) := by
  induction n with
  | zero => exact Ableitung.null h
  | succ n ih =>
    show d (FfgftPilot.Determinante.summe n f + f n) = _
    rw [h.plus, ih]; rfl

/-- Die doppelte mittlere Änderung von f je Zeit bei der Bewegung dx = k·z·dt + σ·dW. -/
def spiel (d : α → α) (k σ2 z f : α) : α := 2 * (k * z * d f) + σ2 * d (d f)

/-- Satz 8, der Rechenkern für ein Gerät. Die gekippte Tafel hat beliebig viele Felder f < n mit den
    Gewichten w_f; im Dokument ist w_ij = p_ij·e^{ix+jy}. s_f = ±1 ist der Ausgang, den das Gerät im Feld
    f hat, also ist d(w_f) = s_f·w_f. N ist die Summe aller Gewichte, M = 1/N, das Feld hat den Anteil
    P_f = w_f/N, und z = Σ s_f·P_f ist die augenblickliche Lage. Dann ist P_f' = P_f·(s_f − z),
    z' = 1 − z², und jedes Feld ändert sich im Mittel mit (k − σ²)·z·P_f·(s_f − z), hier verdoppelt. -/
theorem Satz8_Feld (d : α → α) (h : Ableitung d) (n : Nat) (w s : Nat → α) (M z : α)
    (hN : summe n w * M = 1) (hs : ∀ f, f < n → s f * s f = 1) (hsd : ∀ f, f < n → d (s f) = 0)
    (hw : ∀ f, f < n → d (w f) = s f * w f) (hz : z = summe n (fun f => s f * (w f * M))) :
    d z = 1 - z * z ∧ ∀ f, f < n → d (w f * M) = w f * M * (s f - z) ∧
      ∀ k σ2, spiel d k σ2 z (w f * M) = 2 * ((k - σ2) * (z * (w f * M * (s f - z)))) := by
  -- N' = z·N, also M' = −z·M
  have h1 : d (summe n w) = summe n (fun f => s f * w f) := by
    rw [Ableitung.summe h]; exact summe_gleich n _ _ hw
  have h2 : z = summe n (fun f => s f * w f) * M := by
    rw [hz, CommRing.mul_comm _ M, ← summe_mal]
    exact summe_gleich n _ _ (fun f _ => by clear hN hz h1; grind +ring)
  have h3 : d M = -(z * M) := by
    rw [h.kehrwert _ M hN, h1, h2]
    generalize summe n (fun f => s f * w f) = a
    clear hN hz h1 h2; grind +ring
  have h4 : ∀ f, f < n → d (w f * M) = w f * M * (s f - z) := by
    intro f hf
    rw [h.mal, hw f hf, h3]
    clear hN hz h1 h2 h3; grind +ring
  have h5 : d z = 1 - z * z := by
    have e1 : d z = summe n (fun f => w f * M + -z * (s f * (w f * M))) := by
      rw [hz, Ableitung.summe h, ← hz]
      refine summe_gleich n _ _ (fun f hf => ?_)
      rw [h.mal, hsd f hf, h4 f hf]
      have e2 : 0 * (w f * M) + s f * (w f * M * (s f - z)) =
          s f * s f * (w f * M) - z * (s f * (w f * M)) := by clear hN hz h1 h2 h3 h4; grind +ring
      rw [e2, hs f hf]
      clear hN hz h1 h2 h3 h4 e2; grind +ring
    rw [e1, summe_plus, summe_mal, ← hz]
    have e3 : summe n (fun f => w f * M) = 1 := by
      rw [← hN, CommRing.mul_comm _ M, ← summe_mal]
      exact summe_gleich n _ _ (fun f _ => CommRing.mul_comm _ _)
    rw [e3]
    clear hN hz h1 h2 h3 h4 e1 e3; grind +ring
  refine ⟨h5, fun f hf => ⟨h4 f hf, fun k σ2 => ?_⟩⟩
  have hm : d (s f - z) = -(1 - z * z) := by
    have e1 : s f - z = s f + -1 * z := by clear hN hz h1 h2 h3 h4 h5; grind +ring
    have e2 : d (-1) = 0 := by
      have e3 := h.plus 1 (-1)
      rw [CommRing.add_neg_cancel, Ableitung.null h, h.eins, CommRing.zero_add] at e3
      exact e3.symm
    rw [e1, h.plus, h.mal, hsd f hf, e2, h5]
    clear hN hz h1 h2 h3 h4 h5 e1 e2; grind +ring
  unfold spiel
  rw [h4 f hf, h.mal, h4 f hf, hm]
  have e4 := hs f hf
  generalize w f * M = P at *
  generalize s f = t at *
  have e5 : 2 * (k * z * (P * (t - z))) + σ2 * (P * (t - z) * (t - z) + P * -(1 - z * z)) =
      2 * ((k - σ2) * (z * (P * (t - z)))) + σ2 * P * (t * t - 1) := by
    clear hN hz h1 h2 h3 h4 h5 hm e4; grind +ring
  rw [e5, e4]
  clear hN hz h1 h2 h3 h4 h5 hm e4 e5; grind +ring

/-- **Satz 8, der Rechenkern**: Ist σ² = k, so ist jedes Feld ein faires Spiel. Und umgekehrt: Ist ein
    Feld ein faires Spiel, bei dem z·P_f·(s_f − z) sich kürzen lässt, das Teilchen also weder genau in der
    Mitte liegt noch schon entschieden ist, so ist σ² = k. -/
theorem Satz8_genau (d : α → α) (h : Ableitung d) (n : Nat) (w s : Nat → α) (M z k σ2 : α)
    (hN : summe n w * M = 1) (hs : ∀ f, f < n → s f * s f = 1) (hsd : ∀ f, f < n → d (s f) = 0)
    (hw : ∀ f, f < n → d (w f) = s f * w f) (hz : z = summe n (fun f => s f * (w f * M)))
    (zweimal : ∀ x : α, 2 * x = 0 → x = 0) :
    (σ2 = k → ∀ f, f < n → spiel d k σ2 z (w f * M) = 0) ∧
      ∀ f, f < n → (∀ x, x * (z * (w f * M * (s f - z))) = 0 → x = 0) →
        (spiel d k σ2 z (w f * M) = 0 ↔ σ2 = k) := by
  have key := (Satz8_Feld d h n w s M z hN hs hsd hw hz).2
  have h1 : ∀ f, f < n → σ2 = k → spiel d k σ2 z (w f * M) = 0 := by
    intro f hf hk
    rw [(key f hf).2 k σ2, hk, CommRing.sub_self, CommRing.zero_mul, CommRing.mul_zero]
  refine ⟨fun hk f hf => h1 f hf hk, fun f hf kuerzen => ⟨fun h2 => ?_, h1 f hf⟩⟩
  rw [(key f hf).2 k σ2] at h2
  exact (CommRing.sub_eq_zero_iff.1 (kuerzen _ (zweimal _ h2))).symm

/-- Satz 8 für beliebig viele Geräte zugleich: Das Gerät m hat seine eigene Größe x_m, die Ableitung d m
    danach, sein eigenes k m und σ²_m, und im Feld f den Ausgang s m f. Weil die Geräte unabhängig
    schwanken, addieren sich die Beiträge. Ist bei jedem Gerät σ²_m = k_m, so ist jedes Feld der Tafel ein
    faires Spiel, auch wenn die Geräte verschieden schnell sind und zugleich rollen. -/
theorem Satz8_viele_Geraete (g : Nat) (d : Nat → α → α) (h : ∀ m, m < g → Ableitung (d m)) (n : Nat)
    (w : Nat → α) (s : Nat → Nat → α) (M : α) (z k σ2 : Nat → α) (hN : summe n w * M = 1)
    (hs : ∀ m, m < g → ∀ f, f < n → s m f * s m f = 1)
    (hsd : ∀ m, m < g → ∀ f, f < n → d m (s m f) = 0)
    (hw : ∀ m, m < g → ∀ f, f < n → d m (w f) = s m f * w f)
    (hz : ∀ m, m < g → z m = summe n (fun f => s m f * (w f * M))) (hk : ∀ m, m < g → σ2 m = k m) :
    ∀ f, f < n → summe g (fun m => spiel (d m) (k m) (σ2 m) (z m) (w f * M)) = 0 := by
  intro f hf
  refine (summe_gleich g _ (fun _ => 0) (fun m hm => ?_)).trans (summe_null g)
  rw [((Satz8_Feld (d m) (h m hm) n w (s m) M (z m) hN (hs m hm) (hsd m hm) (hw m hm)
    (hz m hm)).2 f hf).2, hk m hm, CommRing.sub_self, CommRing.zero_mul, CommRing.mul_zero]

/-- Satz 8 für ein Gerät mit n Ausgängen: Zu jedem Zeiger i gehört eine Größe y_i mit
    dy_i = h²·P_i·dt + h·dW_i, und P_j ist proportional zu p_j·e^{y_j}. Dann ist auch hier jeder Anteil P_j
    ein faires Spiel; der Faktor h² ist herausgekürzt. -/
theorem Satz8_mehr_Ausgaenge (n : Nat) (d : Nat → α → α) (h : ∀ i, i < n → Ableitung (d i))
    (w : Nat → α) (M : α) (hN : summe n w * M = 1)
    (hw : ∀ i, i < n → ∀ j, j < n → d i (w j) = if j = i then w j else 0) :
    ∀ j, j < n → summe n (fun i => 2 * (w i * M * d i (w j * M)) + d i (d i (w j * M))) = 0 := by
  -- d_i(P_j) = P_j·(δ_ij − P_i)
  have h1 : ∀ i, i < n → d i M = -(w i * M * M) := by
    intro i hi
    rw [(h i hi).kehrwert _ M hN, Ableitung.summe (h i hi), summe_gleich n _ _ (hw i hi),
      summe_eines n i _ hi (fun j _ hj => if_neg hj)]
    simp only [if_true]
    clear hN hw; grind +ring
  have h2 : ∀ i, i < n → ∀ j, j < n → d i (w j * M) = (if j = i then w j * M else 0) - w j * M * (w i * M) := by
    intro i hi j hj
    rw [(h i hi).mal, hw i hi j hj, h1 i hi]
    split <;> (clear hN hw h1; grind +ring)
  intro j hj
  have h3 : ∀ i, i < n → 2 * (w i * M * d i (w j * M)) + d i (d i (w j * M)) =
      (if i = j then w j * M else 0) + -(w j * M) * (w i * M) := by
    intro i hi
    have hi' := h i hi
    have hd : ∀ x y, d i (x - y) = d i x - d i y := by
      intro x y
      have e1 := hi'.plus (x - y) y
      rw [show x - y + y = x by clear hN hw h1 h2; grind +ring] at e1
      rw [e1]; clear hN hw h1 h2 e1; grind +ring
    have e2 := h2 i hi j hj
    have e3 := h2 i hi i hi
    simp only [if_true] at e3
    by_cases hij : i = j
    · subst hij
      simp only [if_true]
      rw [e3, hd, hi'.mal (w i * M) (w i * M), e3]
      generalize w i * M = P
      clear hN hw h1 h2 e2 e3 hd; grind +ring
    · have hji : ¬ j = i := fun h => hij h.symm
      simp only [if_neg hji] at e2
      simp only [if_neg hij]
      rw [e2, hd, hi'.mal (w j * M) (w i * M), e2, e3, Ableitung.null hi']
      generalize w i * M = P
      generalize w j * M = Q
      clear hN hw h1 h2 e2 e3 hd; grind +ring
  rw [summe_gleich n _ _ h3, summe_plus, summe_eines n j _ hj (fun i _ hi => if_neg hi), summe_mal]
  have h4 : summe n (fun i => w i * M) = 1 := by
    rw [← hN, CommRing.mul_comm _ M, ← summe_mal]
    exact summe_gleich n _ _ (fun f _ => CommRing.mul_comm _ _)
  rw [h4]
  simp only [if_true]
  clear hN hw h1 h2 h3 h4; grind +ring

/-- Satz 8, Schritt 3, die Gleichung für die Häufigkeit F(z), mit der ein Gerät von der Lage z aus bei +
    endet: Mit z' = 1 − z² ist die mittlere Änderung von F die linke Seite der Gleichung im Dokument,
    ½σ²(1−z²)²F'' + (k−σ²)·z·(1−z²)·F', hier mit 2 malgenommen. F₁ und F₂ stehen für F' und F''. -/
theorem Satz8_Gleichung (d : α → α) (h : Ableitung d) (z F F₁ F₂ k σ2 : α) (hz : d z = 1 - z * z)
    (h1 : d F = F₁ * (1 - z * z)) (h2 : d F₁ = F₂ * (1 - z * z)) :
    spiel d k σ2 z F = σ2 * ((1 - z * z) * (1 - z * z)) * F₂ +
      2 * ((k - σ2) * z * (1 - z * z) * F₁) := by
  have e1 : d (1 - z * z) = -(2 * z * (1 - z * z)) := by
    have e2 : 1 - z * z = 1 + -1 * (z * z) := by clear hz h1 h2; grind +ring
    have e3 := h.plus 1 (-1)
    rw [CommRing.add_neg_cancel, Ableitung.null h, h.eins, CommRing.zero_add] at e3
    rw [e2, h.plus, h.mal, h.mal, h.eins, ← e3, hz]
    clear hz h1 h2 e2 e3; grind +ring
  unfold spiel
  rw [h1, h.mal, h2, e1]
  clear hz h1 h2 e1; grind +ring

/-- Satz 8, Schritt 3, die Lösung für ganzzahliges κ = m + 1: Mit F' = (1 − z²)^m, abgeleitet nach z
    selbst, ist die Gleichung genau dann erfüllt, wenn k = (m+1)·σ² ist, also κ = k/σ²; dafür muss man
    2z(1 − z²)^(m+1) kürzen können. Für m = 0 ist F' fest, das ist die gleichmäßige Verteilung der Lagen,
    und das verlangt σ² = k. -/
theorem Satz8_Loesung (d : α → α) (h : Ableitung d) (z k σ2 : α) (hz : d z = 1) (m : Nat)
    (kuerzen : ∀ x, x * (2 * z * (1 - z * z) ^ (m + 1)) = 0 → x = 0) :
    σ2 * ((1 - z * z) * (1 - z * z)) * d ((1 - z * z) ^ m) +
        2 * ((k - σ2) * z * (1 - z * z) * (1 - z * z) ^ m) = 0 ↔ k = OfNat.ofNat (m + 1) * σ2 := by
  have e1 : d (1 - z * z) = -(2 * z) := by
    have e2 : 1 - z * z = 1 + -1 * (z * z) := by clear hz kuerzen; grind +ring
    have e3 := h.plus 1 (-1)
    rw [CommRing.add_neg_cancel, Ableitung.null h, h.eins, CommRing.zero_add] at e3
    rw [e2, h.plus, h.mal, h.mal, h.eins, ← e3, hz]
    clear hz e2 e3 kuerzen; grind +ring
  -- (1−z²)·((1−z²)^m)' = −2m·z·(1−z²)^m
  have e4 : ∀ m : Nat, (1 - z * z) * d ((1 - z * z) ^ m) =
      -(2 * z * (OfNat.ofNat (α := α) m * (1 - z * z) ^ m)) := by
    intro m
    induction m with
    | zero =>
      rw [CommRing.pow_zero, h.eins]
      have : (OfNat.ofNat (α := α) 0) = (0 : α) := rfl
      rw [this]
      clear hz e1 kuerzen; grind +ring
    | succ m ih =>
      rw [CommRing.pow_succ, h.mal, e1, CommRing.ofNat_succ m]
      have e5 : (1 - z * z) * (d ((1 - z * z) ^ m) * (1 - z * z) + (1 - z * z) ^ m * -(2 * z)) =
          (1 - z * z) * d ((1 - z * z) ^ m) * (1 - z * z) - (1 - z * z) * (1 - z * z) ^ m * (2 * z) := by
        generalize d ((1 - z * z) ^ m) = a
        generalize (1 - z * z) ^ m = b
        clear hz e1 ih kuerzen; grind +ring
      rw [e5, ih]
      generalize (1 - z * z) ^ m = b
      generalize (OfNat.ofNat (α := α) m) = c
      clear hz e1 ih e5 kuerzen; grind +ring
  have e6 : σ2 * ((1 - z * z) * (1 - z * z)) * d ((1 - z * z) ^ m) +
      2 * ((k - σ2) * z * (1 - z * z) * (1 - z * z) ^ m) =
      (k - OfNat.ofNat (α := α) (m + 1) * σ2) * (2 * z * (1 - z * z) ^ (m + 1)) := by
    have e7 : σ2 * ((1 - z * z) * (1 - z * z)) * d ((1 - z * z) ^ m) =
        σ2 * (1 - z * z) * ((1 - z * z) * d ((1 - z * z) ^ m)) := by
      generalize d ((1 - z * z) ^ m) = a
      clear hz e1 e4 kuerzen; grind +ring
    rw [e7, e4, CommRing.pow_succ, CommRing.ofNat_succ m]
    generalize (1 - z * z) ^ m = b
    generalize (OfNat.ofNat (α := α) m) = c
    clear hz e1 e4 e7 kuerzen; grind +ring
  rw [e6]
  constructor
  · intro h1; exact CommRing.sub_eq_zero_iff.1 (kuerzen _ h1)
  · intro h1; rw [h1, CommRing.sub_self, CommRing.zero_mul]

end

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Satz 8, der letzte Satz: Bei der Lage z zwischen 0 und 1 hat + den größeren Anteil P = (1+z)/2. Er
    wächst im Mittel genau dann, wenn schwächer geschüttelt wird, σ² < k, und schrumpft genau dann, wenn
    stärker geschüttelt wird. Der Ausdruck ist der aus `Satz8_Feld` mit s = +1. -/
theorem Satz8_Vorzeichen (e : (1 : K) ≠ 0) (z P k σ2 : K) (hz0 : 0 < z) (hz1 : z < 1)
    (hP : 2 * P = 1 + z) :
    (0 < 2 * ((k - σ2) * (z * (P * (1 - z)))) ↔ σ2 < k) ∧
      (2 * ((k - σ2) * (z * (P * (1 - z)))) < 0 ↔ k < σ2) := by
  have h1 : ∀ x : K, 2 * (x * (z * (P * (1 - z)))) = x * (z * ((1 + z) * (1 - z))) := by
    intro x; rw [← hP]; clear hP; grind +ring
  have hc : 0 < z * ((1 + z) * (1 - z)) :=
    Geordnet.mal _ _ hz0 (Geordnet.mal _ _ (Geordnet.weiter _ _ _ (one_pos e) (by
      have := Geordnet.plus _ _ 1 hz0
      rwa [CommRing.zero_add, CommRing.add_comm] at this)) (sub_pos.2 hz1))
  rw [h1]
  generalize z * ((1 + z) * (1 - z)) = c at *
  have key : ∀ x : K, 0 < x * c ↔ 0 < x := by
    intro x
    constructor
    · intro h
      rcases le_or_lt x 0 with h2 | h2
      · have h3 := mul_le_right (le_of_lt hc) h2
        rw [CommRing.zero_mul] at h3
        exact absurd h (not_lt_of_le h3)
      · exact h2
    · intro h; exact Geordnet.mal _ _ h hc
  refine ⟨by rw [key, sub_pos], ?_⟩
  have h2 : 0 - (k - σ2) * c = (σ2 - k) * c := by clear hP h1 key hc; grind +ring
  rw [← sub_pos, h2, key, sub_pos]

end

/-! ## Beispiele und Gegenbeispiele

  Die Rechenbeispiele des Dokuments, und warum sich die Sätze nicht verschärfen lassen. -/

section
variable {K : Type} [CommRing K] [Geordnet K]

/-- Das Rechenbeispiel aus dem Abschnitt über die Tafel, in ganzen Zahlen: Die Felder sind 40, 10, 5 und
    45 %, das Gerät bei A hat innen 3 zu 7, das bei B 7 zu 3; der Ausgang 0 ist +, der Ausgang 1 ist −.
    Schließt A zuerst ab, so kommt + und dann in der Zeile 40 zu 10 wieder +. Schließt B zuerst ab, so
    kommt − und dann in der Spalte 10 zu 45 wieder −. -/
theorem Rechenbeispiel :
    let zahlen := fun (a b : Int) (i : Nat) => if i = 0 then a else if i = 1 then b else 0
    (Kleinster 2 (zahlen 3 7) (zahlen 50 50) 0 ∧ Kleinster 2 (zahlen 7 3) (zahlen 40 10) 0) ∧
      (Kleinster 2 (zahlen 7 3) (zahlen 45 55) 1 ∧ Kleinster 2 (zahlen 3 7) (zahlen 10 45) 1) := by
  refine ⟨⟨?_, ?_⟩, ?_, ?_⟩ <;> refine ⟨by decide, fun j hj => ?_⟩ <;>
    (have : j = 0 ∨ j = 1 := by omega) <;> rcases this with rfl | rfl <;> decide

/-- „Regellos genügt nicht“: Springt der Grat zwischen −½ und +½, liegt er also je in der Hälfte der
    Läufe bei x = ¼ und bei x = ¾, so kommt ein Ausgang mit dem Anteil 0,7 nur in der Hälfte der Läufe.
    Hier ist t = 1/20: Die beiden Gewichte 10t geben zusammen 1. -/
theorem Regellos_genuegt_nicht (e : (1 : K) ≠ 0) (t : K) (ht0 : 0 < t)
    (hw : Anteile 2 (fun i => if i < 2 then 10 * t else 0)) :
    (endlich 2 _ hw).anteil (fun l => (if l = 0 then 5 * t else 15 * t) < 14 * t) = 10 * t ∧
      10 * t ≠ 14 * t := by
  have pos := fun k (hk : 0 < k) => Geordnet.mal _ _ (zahl_pos (K := K) e k hk) ht0
  have h1 : (5 : K) * t < 14 * t := lt_aus _ (pos 9 (by decide)) (by
    show _ = (9 : K) * t; clear hw; grind +ring)
  have h2 : ¬ (15 : K) * t < 14 * t := by
    refine not_lt_of_le (le_aus t (le_of_lt ht0) ?_)
    clear hw h1; grind +ring
  constructor
  · have h3 : (if (0 : Nat) = 0 then 5 * t else 15 * t) < 14 * t := by simpa using h1
    have h4 : ¬ (if (1 : Nat) = 0 then 5 * t else 15 * t) < 14 * t := by simpa using h2
    unfold endlich
    simp only [summe]
    rw [if_pos h3, if_neg h4]
    simp only [show (0 : Nat) < 2 by decide, if_true]
    clear hw h1 h2 h3 h4; grind +ring
  · intro h
    have h3 := pos 4 (by decide)
    have h4 : (OfNat.ofNat (α := K) 4) * t = 14 * t - 10 * t := by
      show (4 : K) * t = _; clear hw h1 h2 h; grind +ring
    rw [h4, h, CommRing.sub_self] at h3
    exact Geordnet.nicht_selbst 0 h3

/-- „Auch unabhängig müssen die Geräte sein“: Liegt der Grat in beiden Geräten an derselben, gleichmäßig
    verteilten Stelle x, so zeigt B im Rechenbeispiel (p = ½, u = 0,8, v = 0,1) nach As Messung in der
    Hälfte der Läufe +, ohne sie in 45 %. Die Unabhängigkeit in Satz 3 ist also nötig. t ist 1/20. -/
theorem Gleicher_Grat {L : Type} (M : Laeufe L K) (e : (1 : K) ≠ 0) (x : L → K) (hx : ∀ l, 0 ≤ x l)
    (G : Gleichmaessig M x) (t : K) (ht : 20 * t = 1) (ht0 : 0 < t) :
    M.anteil (fun l => (x l < 10 * t ∧ x l < 16 * t) ∨ (¬ x l < 10 * t ∧ x l < 2 * t)) = 10 * t ∧
      10 * t * (16 * t) + (1 - 10 * t) * (2 * t) = 9 * t ∧ 10 * t ≠ 9 * t := by
  have pos := fun k (hk : 0 < k) => Geordnet.mal _ _ (zahl_pos (K := K) e k hk) ht0
  have h1 : (10 : K) * t < 16 * t := lt_aus _ (pos 6 (by decide)) (by
    show _ = (6 : K) * t; clear G ht; grind +ring)
  have h2 : (2 : K) * t < 10 * t := lt_aus _ (pos 8 (by decide)) (by
    show _ = (8 : K) * t; clear G ht h1; grind +ring)
  have h3 : (10 : K) * t ≤ 1 := by
    rw [← ht]; exact le_aus _ (le_of_lt (pos 10 (by decide))) (by
      show _ = (10 : K) * t; clear G h1 h2; grind +ring)
  refine ⟨?_, ?_, ?_⟩
  · have h4 := G 0 (10 * t) (le_refl 0) (le_of_lt (pos 10 (by decide))) h3
    rw [M.wie (A := fun l => (x l < 10 * t ∧ x l < 16 * t) ∨ (¬ x l < 10 * t ∧ x l < 2 * t))
      (B := fun l => 0 ≤ x l ∧ x l < 10 * t) (fun l => by
        constructor
        · rintro (h | h)
          · exact ⟨hx l, h.1⟩
          · exact absurd (Geordnet.weiter _ _ _ h.2 h2) h.1
        · intro h; exact Or.inl ⟨h.2, Geordnet.weiter _ _ _ h.2 h1⟩), h4]
    clear G h1 h2 h3 h4 ht; grind +ring
  · have h5 : 10 * t * (16 * t) + (1 - 10 * t) * (2 * t) = 7 * (20 * t) * t + 2 * t := by
      clear G h1 h2 h3 ht; grind +ring
    rw [h5, ht]; clear G h1 h2 h3 ht h5; grind +ring
  · intro h
    have h6 : t = 10 * t - 9 * t := by clear G h1 h2 h3 ht h; grind +ring
    rw [h, CommRing.sub_self] at h6
    rw [h6] at ht0
    exact Geordnet.nicht_selbst 0 ht0

/-- Zu Satz 7: Kleiner als ε kann die Schranke für B nicht sein. Zeigen beide Geräte in jedem Lauf +,
    außer wenn der Anteil null ist, so ist das Signal nie größer als ε = 1, und die Häufigkeit von + bei B
    weicht beim Anteil x > 0 um 1 − x ab, bei kleinem x also um fast ε. -/
theorem Satz7_nicht_unter_eins {L : Type} (M : Laeufe L K) :
    (∀ p u v : K, betrag (M.anteil (fun _ => (p ≠ 0 ∧ u ≠ 0) ∨ (¬ p ≠ 0 ∧ v ≠ 0)) -
      M.anteil (fun _ => p * u + (1 - p) * v ≠ 0)) ≤ 1) ∧
    ∀ x : K, 0 < x → M.anteil (fun _ => x ≠ 0) - x = 1 - x := by
  have fest : ∀ A : Prop, M.hat (fun _ => A) := fun A => by
    by_cases h : A
    · exact M.hat_wie (fun _ => ⟨fun _ => h, fun _ => trivial⟩) M.hat_alle
    · exact M.hat_wie (fun _ => ⟨fun h' => absurd trivial h', fun h' => absurd h' h⟩)
        (M.nicht _ M.hat_alle)
  constructor
  · intro p u v
    have a0 := M.nonneg _ (fest ((p ≠ 0 ∧ u ≠ 0) ∨ (¬ p ≠ 0 ∧ v ≠ 0)))
    have a1 := M.hoechstens_eins (fest ((p ≠ 0 ∧ u ≠ 0) ∨ (¬ p ≠ 0 ∧ v ≠ 0)))
    have b0 := M.nonneg _ (fest (p * u + (1 - p) * v ≠ 0))
    have b1 := M.hoechstens_eins (fest (p * u + (1 - p) * v ≠ 0))
    generalize M.anteil (fun _ => (p ≠ 0 ∧ u ≠ 0) ∨ (¬ p ≠ 0 ∧ v ≠ 0)) = a at *
    generalize M.anteil (fun _ => p * u + (1 - p) * v ≠ 0) = b at *
    refine betrag_le.2 ⟨?_, ?_⟩
    · exact le_aus _ (add_nonneg a0 (sub_nonneg.2 b1)) (by clear a0 a1 b0 b1; grind +ring)
    · exact le_aus _ (add_nonneg (sub_nonneg.2 a1) b0) (by clear a0 a1 b0 b1; grind +ring)
  · intro x hx
    rw [M.immer (fun _ h => Geordnet.nicht_selbst (0 : K) (by rwa [h] at hx))]

/-- Zu Satz 5: Ohne das Produkt q_i·q'_j ist der Schluss falsch. Mit einem einzigen inneren Zustand für
    beide Geräte, hier mit den vier Zahlen 5, 5, 5, 1, kommt bei der Tafel (10, 10, 10, 1) das erste Feld,
    bei (6, 5, 5, 5) aber das letzte. -/
theorem Satz5_nur_mit_Produkt :
    ((5 : Int) * 10 ≤ 5 * 10 ∧ (5 : Int) * 1 ≤ 1 * 10) ∧ (1 : Int) * 6 < 5 * 5 ∧ (1 : Int) * 5 < 5 * 5 := by
  decide

omit [Geordnet K] in
/-- Zu Satz 6: S² ≤ 7 wäre falsch. Zwei Pfeile v ⊥ v' der Länge 1 und zwei Richtungen aus dem
    rechtwinkligen Dreieck 3, 4, 5 geben S = 14/5, also 25·S² = 196 > 175. i ist 1/5. -/
theorem Satz6_nicht_kleiner (i : K) (hi : 5 * i = 1) : ∃ b b' v v' : Nat → K,
    punkt 2 b b = 1 ∧ punkt 2 b' b' = 1 ∧ punkt 2 v v = 1 ∧ punkt 2 v' v' = 1 ∧
      25 * ((punkt 2 b (fun i => v i + v' i) + punkt 2 b' (fun i => v' i - v i)) *
        (punkt 2 b (fun i => v i + v' i) + punkt 2 b' (fun i => v' i - v i))) = 196 := by
  refine ⟨fun j => if j = 0 then 3 * i else 4 * i, fun j => if j = 0 then -(3 * i) else 4 * i,
    fun j => if j = 0 then 1 else 0, fun j => if j = 0 then 0 else 1, ?_, ?_, ?_, ?_, ?_⟩ <;>
    simp [punkt, summe] <;> grind +ring

/-- Zur Schranke 2: Sie wird erreicht. Zeigen beide Teilchen in jedem Lauf immer +, so ist S = 2. -/
theorem Bell_wird_erreicht {L : Type} (M : Laeufe L K) :
    E M (fun _ => True) (fun _ => True) - E M (fun _ => True) (fun _ => True) +
      E M (fun _ => True) (fun _ => True) + E M (fun _ => True) (fun _ => True) = 2 := by
  have h1 : E M (fun _ => True) (fun _ => True) = 1 := by
    unfold E
    rw [M.immer (fun _ => Iff.rfl), M.nie (M.hat_wie (fun l => ⟨fun h => absurd trivial h,
      fun h => absurd Iff.rfl h⟩) (M.nicht _ M.hat_alle)) (fun l h => h Iff.rfl)]
    grind +ring
  rw [h1]; grind +ring

/-- Zu „Was A bei B mindestens bewirkt“: Ohne das Halbieren wäre die Schranke falsch. Ist immer X = 0 und
    Y = 1, so sind sie in allen Läufen verschieden, die Summe der Abstände ist aber 2. -/
theorem Auseinander_wird_erreicht {L : Type} (M : Laeufe L K) :
    summe 2 (fun j => betrag (M.anteil (fun _ => (0 : Nat) = j) - M.anteil (fun _ => (1 : Nat) = j))) = 2 ∧
      M.anteil (fun _ => (0 : Nat) ≠ 1) = 1 := by
  have h0 : ∀ A : Prop, ¬ A → M.anteil (fun _ => A) = 0 := fun A h =>
    M.nie (M.hat_wie (fun l => ⟨fun h' => absurd trivial h', fun h' => absurd h' h⟩)
      (M.nicht _ M.hat_alle)) (fun _ => h)
  refine ⟨?_, M.immer (fun _ => by decide)⟩
  show 0 + betrag _ + betrag _ = _
  rw [M.immer (A := fun _ => (0 : Nat) = 0) (fun _ => rfl), h0 _ (by decide), h0 _ (by decide),
    M.immer (A := fun _ => (1 : Nat) = 1) (fun _ => rfl)]
  have h1 : betrag ((1 : K) - 0) = 1 := by
    rw [show (1 : K) - 0 = 1 by grind +ring]; exact betrag_pos one_nonneg
  have h2 : betrag ((0 : K) - 1) = 1 := by
    refine le_antisymm ?_ ?_
    · have := betrag_neg (le_refl (betrag ((1 : K) - 0)))
      rw [h1] at this
      rwa [show (0 : K) - 1 = -(1 - 0) by grind +ring]
    · have := betrag_neg (le_refl (betrag ((0 : K) - 1)))
      rw [show -((0 : K) - 1) = 1 - 0 by grind +ring, h1] at this
      exact this
  rw [h1, h2]; grind +ring

end

section
variable {α : Type} [CommRing α]

/-- Zu Satz 8: Mit σ² = 2k statt σ² = k ist kein Feld ein faires Spiel, außer wenn k = 0 ist und sich gar
    nichts bewegt. -/
theorem Satz8_nicht_doppelt (d : α → α) (h : Ableitung d) (n : Nat) (w s : Nat → α) (M z k : α)
    (hN : summe n w * M = 1) (hs : ∀ f, f < n → s f * s f = 1) (hsd : ∀ f, f < n → d (s f) = 0)
    (hw : ∀ f, f < n → d (w f) = s f * w f) (hz : z = summe n (fun f => s f * (w f * M)))
    (zweimal : ∀ x : α, 2 * x = 0 → x = 0) (f : Nat) (hf : f < n)
    (kuerzen : ∀ x, x * (z * (w f * M * (s f - z))) = 0 → x = 0)
    (fair : spiel d k (2 * k) z (w f * M) = 0) : k = 0 := by
  have h1 := ((Satz8_genau d h n w s M z k (2 * k) hN hs hsd hw hz zweimal).2 f hf kuerzen).1 fair
  have h2 : k = 2 * k - k := by clear h1 fair hN hz kuerzen; grind +ring
  rw [h2, h1, CommRing.sub_self]

end

/-! ### Es gibt Läufe mit gleichmäßig verteilten, unabhängigen Lagen

  Zu gegebenen Läufen M kommt hier eine neue Lage x hinzu, gleichmäßig verteilt von 0 bis 1 und von allem
  in M unabhängig. Aussagen haben einen Anteil, wenn man die Strecke von 0 bis 1 in endlich viele Stücke
  teilen kann, auf denen sie nicht von x abhängen; gerechnet wird Länge mal Anteil in M. -/

section
variable {K : Type} [CommRing K] [Geordnet K] {L : Type}

/-- Für x von a bis b hat die Aussage A zusammen den Anteil s: Auf einem Stück, auf dem A nicht von x
    abhängt, ist es Länge mal Anteil, und aufeinanderfolgende Stücke addieren sich. -/
inductive Stueck (M : Laeufe L K) (A : K → L → Prop) : K → K → K → Prop
  | eines (a b : K) (C : L → Prop) (h : a ≤ b) (hC : M.hat C)
      (gl : ∀ x, a ≤ x → x < b → ∀ l, A x l ↔ C l) : Stueck M A a b ((b - a) * M.anteil C)
  | weiter (a m b s t : K) (h1 : Stueck M A a m s) (h2 : Stueck M A m b t) : Stueck M A a b (s + t)

variable {M : Laeufe L K} {A B : K → L → Prop}

/-- Das Ende liegt nicht vor dem Anfang. -/
theorem Stueck.le {a b s : K} (h : Stueck M A a b s) : a ≤ b := by
  induction h with
  | eines a b C h _ _ => exact h
  | weiter a m b s t _ _ ih1 ih2 => exact le_trans ih1 ih2

/-- Kein Anteil ist negativ. -/
theorem Stueck.nonneg {a b s : K} (h : Stueck M A a b s) : 0 ≤ s := by
  induction h with
  | eines a b C h hC _ => exact mul_nonneg (sub_nonneg.2 h) (M.nonneg C hC)
  | weiter a m b s t _ _ ih1 ih2 => exact add_nonneg ih1 ih2

/-- An jeder Zwischenstelle darf man teilen. -/
theorem Stueck.teilen {a c s : K} (h : Stueck M A a c s) : ∀ b, a ≤ b → b ≤ c →
    ∃ s1 s2, Stueck M A a b s1 ∧ Stueck M A b c s2 ∧ s = s1 + s2 := by
  induction h with
  | eines a c C h hC gl =>
    intro b h1 h2
    refine ⟨_, _, .eines a b C h1 hC (fun x hx hx' => gl x hx (lt_of_lt_of_le hx' h2)),
      .eines b c C h2 hC (fun x hx hx' => gl x (le_trans h1 hx) hx'), ?_⟩
    clear gl; grind +ring
  | weiter a m c s t g1 g2 ih1 ih2 =>
    intro b h1 h2
    rcases le_or_lt b m with h3 | h3
    · obtain ⟨s1, s2, k1, k2, k3⟩ := ih1 b h1 h3
      refine ⟨s1, s2 + t, k1, .weiter _ _ _ _ _ k2 g2, ?_⟩
      rw [k3, CommRing.add_assoc]
    · obtain ⟨s1, s2, k1, k2, k3⟩ := ih2 b (le_of_lt h3) h2
      refine ⟨s + s1, s2, .weiter _ _ _ _ _ g1 k1, k2, ?_⟩
      rw [k3, CommRing.add_assoc]

/-- Hängt A auf der ganzen Strecke nicht von x ab, so ist der Anteil Länge mal Anteil, gleich wie man
    geteilt hat. -/
theorem Stueck.fest {a b s : K} (h : Stueck M A a b s) : ∀ C, M.hat C →
    (∀ x, a ≤ x → x < b → ∀ l, A x l ↔ C l) → s = (b - a) * M.anteil C := by
  induction h with
  | eines a b C' h hC' gl' =>
    intro C hC gl
    rcases (Geordnet.kleiner_gleich _ _).1 h with h1 | h1
    · rw [M.wie (fun l => (gl' a (le_refl a) h1 l).symm.trans (gl a (le_refl a) h1 l))]
    · subst h1; rw [CommRing.sub_self, CommRing.zero_mul, CommRing.zero_mul]
  | weiter a m b s t g1 g2 ih1 ih2 =>
    intro C hC gl
    rw [ih1 C hC (fun x hx hx' => gl x hx (lt_of_lt_of_le hx' g2.le)),
      ih2 C hC (fun x hx hx' => gl x (le_trans g1.le hx) hx')]
    clear gl ih1 ih2; grind +ring

/-- Der Anteil hängt nicht davon ab, wie man geteilt hat. -/
theorem Stueck.eindeutig {a b s : K} (h : Stueck M A a b s) : ∀ t, Stueck M A a b t → s = t := by
  induction h with
  | eines a b C h hC gl => intro t ht; exact (ht.fest C hC gl).symm
  | weiter a m b s t g1 g2 ih1 ih2 =>
    intro r hr
    obtain ⟨r1, r2, k1, k2, k3⟩ := hr.teilen m g1.le g2.le
    rw [k3, ih1 r1 k1, ih2 r2 k2]

/-- Eine Aussage, die für dieselben x und l gilt, hat denselben Anteil. -/
theorem Stueck.wie {a b s : K} (h : Stueck M A a b s) :
    (∀ x, a ≤ x → x < b → ∀ l, A x l ↔ B x l) → Stueck M B a b s := by
  induction h with
  | eines a b C h hC gl =>
    intro hAB
    exact .eines a b C h hC (fun x hx hx' l => (hAB x hx hx' l).symm.trans (gl x hx hx' l))
  | weiter a m b s t g1 g2 ih1 ih2 =>
    intro hAB
    exact .weiter _ _ _ _ _ (ih1 (fun x hx hx' => hAB x hx (lt_of_lt_of_le hx' g2.le)))
      (ih2 (fun x hx hx' => hAB x (le_trans g1.le hx) hx'))

/-- Auch „nicht A“ hat einen Anteil. -/
theorem Stueck.nicht {a b s : K} (h : Stueck M A a b s) : ∃ t, Stueck M (fun x l => ¬ A x l) a b t := by
  induction h with
  | eines a b C h hC gl =>
    exact ⟨_, .eines a b _ h (M.nicht C hC) (fun x hx hx' l => not_congr (gl x hx hx' l))⟩
  | weiter a m b s t _ _ ih1 ih2 =>
    obtain ⟨t1, k1⟩ := ih1
    obtain ⟨t2, k2⟩ := ih2
    exact ⟨_, .weiter _ _ _ _ _ k1 k2⟩

/-- Auch „A und B“ hat einen Anteil. -/
theorem Stueck.und {a b s : K} (h : Stueck M A a b s) : ∀ t, Stueck M B a b t →
    ∃ r, Stueck M (fun x l => A x l ∧ B x l) a b r := by
  -- erst mit einem A, das nicht von x abhängt
  have key : ∀ {a b t : K} (C : L → Prop), M.hat C → Stueck M B a b t →
      (∀ x, a ≤ x → x < b → ∀ l, A x l ↔ C l) → ∃ r, Stueck M (fun x l => A x l ∧ B x l) a b r := by
    intro a b t C hC hB
    induction hB with
    | eines a b C' h hC' gl' =>
      intro gl
      exact ⟨_, .eines a b _ h (M.und C C' hC hC')
        (fun x hx hx' l => and_congr (gl x hx hx' l) (gl' x hx hx' l))⟩
    | weiter a m b s t g1 g2 ih1 ih2 =>
      intro gl
      obtain ⟨t1, k1⟩ := ih1 (fun x hx hx' => gl x hx (lt_of_lt_of_le hx' g2.le))
      obtain ⟨t2, k2⟩ := ih2 (fun x hx hx' => gl x (le_trans g1.le hx) hx')
      exact ⟨_, .weiter _ _ _ _ _ k1 k2⟩
  induction h with
  | eines a b C h hC gl => intro t ht; exact key C hC ht gl
  | weiter a m b s t g1 g2 ih1 ih2 =>
    intro r hr
    obtain ⟨r1, r2, k1, k2, _⟩ := hr.teilen m g1.le g2.le
    obtain ⟨t1, l1⟩ := ih1 r1 k1
    obtain ⟨t2, l2⟩ := ih2 r2 k2
    exact ⟨_, .weiter _ _ _ _ _ l1 l2⟩

/-- Gelten A und B nie zugleich, so addieren sich die Anteile. -/
theorem Stueck.oder {a b s : K} (h : Stueck M A a b s) : ∀ t, Stueck M B a b t →
    (∀ x, a ≤ x → x < b → ∀ l, A x l → ¬ B x l) → Stueck M (fun x l => A x l ∨ B x l) a b (s + t) := by
  have key : ∀ {a b t : K} (C : L → Prop), M.hat C → Stueck M B a b t →
      (∀ x, a ≤ x → x < b → ∀ l, A x l ↔ C l) → (∀ x, a ≤ x → x < b → ∀ l, A x l → ¬ B x l) →
      Stueck M (fun x l => A x l ∨ B x l) a b ((b - a) * M.anteil C + t) := by
    intro a b t C hC hB
    induction hB with
    | eines a b C' h hC' gl' =>
      intro gl dis
      have h1 := Stueck.eines (M := M) (A := fun x l => A x l ∨ B x l) a b _ h (M.oder hC hC')
        (fun x hx hx' l => or_congr (gl x hx hx' l) (gl' x hx hx' l))
      have h2 : (b - a) * M.anteil (fun l => C l ∨ C' l) =
          (b - a) * M.anteil C + (b - a) * M.anteil C' := by
        rcases (Geordnet.kleiner_gleich _ _).1 h with h3 | h3
        · rw [M.plus _ _ hC hC' (fun l h4 h5 => dis a (le_refl a) h3 l
            ((gl a (le_refl a) h3 l).2 h4) ((gl' a (le_refl a) h3 l).2 h5)), CommRing.left_distrib]
        · subst h3
          rw [CommRing.sub_self, CommRing.zero_mul, CommRing.zero_mul, CommRing.zero_mul, CommRing.add_zero]
      rwa [h2] at h1
    | weiter a m b s t g1 g2 ih1 ih2 =>
      intro gl dis
      have k1 := ih1 (fun x hx hx' => gl x hx (lt_of_lt_of_le hx' g2.le))
        (fun x hx hx' => dis x hx (lt_of_lt_of_le hx' g2.le))
      have k2 := ih2 (fun x hx hx' => gl x (le_trans g1.le hx) hx')
        (fun x hx hx' => dis x (le_trans g1.le hx) hx')
      have k3 := Stueck.weiter _ _ _ _ _ k1 k2
      have e1 : (m - a) * M.anteil C + s + ((b - m) * M.anteil C + t) = (b - a) * M.anteil C + (s + t) := by
        generalize M.anteil C = c
        clear gl dis ih1 ih2 k1 k2 k3 g1 g2; grind +ring
      rwa [e1] at k3
  induction h with
  | eines a b C h hC gl => intro t ht dis; exact key C hC ht gl dis
  | weiter a m b s t g1 g2 ih1 ih2 =>
    intro r hr dis
    obtain ⟨r1, r2, k1, k2, k3⟩ := hr.teilen m g1.le g2.le
    have l3 := Stueck.weiter _ _ _ _ _
      (ih1 r1 k1 (fun x hx hx' => dis x hx (lt_of_lt_of_le hx' g2.le)))
      (ih2 r2 k2 (fun x hx hx' => dis x (le_trans g1.le hx) hx'))
    have e1 : s + r1 + (t + r2) = s + t + r := by
      rw [k3]; clear dis ih1 ih2 l3 k1 k2 k3 g1 g2 hr; grind +ring
    rwa [e1] at l3

/-- Der Anteil einer Aussage über Paare (x, l), auf irgendeine Weise in Stücken ausgerechnet; null, wenn
    das nicht geht. -/
noncomputable def stueckAnteil (M : Laeufe L K) (A : K × L → Prop) : K :=
  open Classical in if h : ∃ s, Stueck M (fun x l => A (x, l)) 0 1 s then h.choose else 0

/-- Jede Weise, in Stücken zu rechnen, gibt diesen Anteil. -/
theorem stueckAnteil_wert {M : Laeufe L K} {A : K × L → Prop} {s : K}
    (h : Stueck M (fun x l => A (x, l)) 0 1 s) : stueckAnteil M A = s := by
  have h1 : ∃ s, Stueck M (fun x l => A (x, l)) 0 1 s := ⟨s, h⟩
  unfold stueckAnteil
  rw [dif_pos h1]
  exact h1.choose_spec.eindeutig s h

/-- Zu den Läufen M kommt eine neue, gleichmäßig verteilte und unabhängige Lage hinzu. Ein Lauf ist jetzt
    ein Paar (x, l). -/
noncomputable def mitLage (M : Laeufe L K) : Laeufe (K × L) K where
  hat A := ∃ s, Stueck M (fun x l => A (x, l)) 0 1 s
  anteil A := stueckAnteil M A
  hat_alle := ⟨_, .eines 0 1 (fun _ => True) one_nonneg M.hat_alle (fun _ _ _ _ => Iff.rfl)⟩
  nicht A := fun ⟨_, h⟩ => h.nicht
  und A B := fun ⟨_, hA⟩ ⟨_, hB⟩ => hA.und _ hB
  nonneg A := fun ⟨_, h⟩ => by rw [stueckAnteil_wert h]; exact h.nonneg
  alle := by
    rw [stueckAnteil_wert (.eines 0 1 (fun _ => True) one_nonneg M.hat_alle (fun _ _ _ _ => Iff.rfl)),
      M.alle]
    grind +ring
  plus A B := fun ⟨_, hA⟩ ⟨_, hB⟩ dis => by
    rw [stueckAnteil_wert hA, stueckAnteil_wert hB]
    exact stueckAnteil_wert (hA.oder _ hB (fun x _ _ l => dis (x, l)))

/-- Die neue Lage: x selbst, wenn x von 0 bis unter 1 liegt; andere x kommen nicht vor. -/
noncomputable def lage (z : K × L) : K := open Classical in if 0 ≤ z.1 ∧ z.1 < 1 then z.1 else 0

/-- Die neue Lage ist gleichmäßig verteilt und von allem in M unabhängig: Zugleich mit einer Aussage C
    über M liegt sie im Anteil (v − u)·Anteil(C) der Läufe zwischen u und v. -/
theorem mitLage_unabhaengig (M : Laeufe L K) (C : L → Prop) (hC : M.hat C) (u v : K)
    (hu : 0 ≤ u) (huv : u ≤ v) (hv : v ≤ 1) :
    (mitLage M).hat (fun z => (u ≤ lage z ∧ lage z < v) ∧ C z.2) ∧
      (mitLage M).anteil (fun z => (u ≤ lage z ∧ lage z < v) ∧ C z.2) = (v - u) * M.anteil C := by
  have hF : M.hat (fun _ => False) :=
    M.hat_wie (fun _ => ⟨fun h => absurd trivial h, fun h => h.elim⟩) (M.nicht _ M.hat_alle)
  have hl : ∀ x : K, 0 ≤ x → x < 1 → ∀ l : L, lage (x, l) = x := fun x h0 h1 l => if_pos ⟨h0, h1⟩
  have h1 := Stueck.weiter (M := M) (A := fun x l => (u ≤ lage (x, l) ∧ lage (x, l) < v) ∧ C l) _ _ _ _ _
    (Stueck.weiter _ _ _ _ _
      (.eines 0 u (fun _ => False) hu hF (fun x hx hx' l => by
        rw [hl x hx (lt_of_lt_of_le hx' (le_trans huv hv))]
        exact ⟨fun h => not_lt_of_le h.1.1 hx', fun h => h.elim⟩))
      (.eines u v C huv hC (fun x hx hx' l => by
        rw [hl x (le_trans hu hx) (lt_of_lt_of_le hx' hv)]
        exact ⟨(·.2), fun h => ⟨⟨hx, hx'⟩, h⟩⟩)))
    (.eines v 1 (fun _ => False) hv hF (fun x hx hx' l => by
      rw [hl x (le_trans (le_trans hu huv) hx) hx']
      exact ⟨fun h => not_lt_of_le hx h.1.2, fun h => h.elim⟩))
  have k2 : stueckAnteil M (fun z => (u ≤ lage z ∧ lage z < v) ∧ C z.2) = _ := stueckAnteil_wert h1
  refine ⟨⟨_, h1⟩, k2.trans ?_⟩
  rw [M.nie hF (fun _ h => h)]
  generalize M.anteil C = c
  clear h1 k2 hl; grind +ring

/-- Die neue Lage liegt immer von 0 bis unter 1. -/
theorem lage_bereich (e : (1 : K) ≠ 0) (z : K × L) : 0 ≤ lage z ∧ lage z < 1 := by
  unfold lage
  by_cases h : 0 ≤ z.1 ∧ z.1 < 1
  · rw [if_pos h]; exact h
  · rw [if_neg h]; exact ⟨le_refl 0, one_pos e⟩

/-- **Die Voraussetzungen sind nicht leer**: In jedem geordneten Körper gibt es Läufe mit zwei Lagen x und
    y, die gleichmäßig verteilt und voneinander unabhängig sind. Für sie gilt (G) aus `Satz3_zwei`, mit
    denselben Läufen auch für Bs Gerät allein, und damit auch (N). -/
theorem Beispiel_zwei_Geraete (hK : Kehrwerte K) (arch : Archimedisch K) (e : (1 : K) ≠ 0) :
    ∃ (L : Type) (M : Laeufe L K) (x y : L → K),
      (∀ l, 0 ≤ x l ∧ x l < 1) ∧ (∀ l, 0 ≤ y l ∧ y l < 1) ∧
      Gleichverteilt_unabhaengig M M x y y ∧ KeinSignal_zwei M M x y y := by
  -- ein einziger Lauf, dazu nacheinander die Lagen y und x
  let M0 : Laeufe Nat K := endlich 1 (eins 0) (ecke_Anteile 1 0 (by decide))
  let M1 := mitLage M0
  let M2 := mitLage M1
  have b1 : ∀ z : K × Nat, 0 ≤ lage z ∧ lage z < 1 := lage_bereich e
  have b2 : ∀ z : K × (K × Nat), 0 ≤ lage z ∧ lage z < 1 := lage_bereich e
  have n1 := one_nonneg (K := K)
  have l1 := le_refl (1 : K)
  -- y in M1
  have hy : ∀ c d, 0 ≤ c → c ≤ d → d ≤ 1 → M1.hat (fun l => c ≤ lage l ∧ lage l < d) ∧
      M1.anteil (fun l => c ≤ lage l ∧ lage l < d) = d - c := by
    intro c d hc hcd hd
    obtain ⟨h1, h2⟩ := mitLage_unabhaengig M0 (fun _ => True) M0.hat_alle c d hc hcd hd
    have h3 : ∀ z : K × Nat, ((c ≤ lage z ∧ lage z < d) ∧ True) ↔ (c ≤ lage z ∧ lage z < d) :=
      fun z => ⟨(·.1), fun h => ⟨h, trivial⟩⟩
    refine ⟨M1.hat_wie h3 h1, ?_⟩
    rw [← M1.wie h3]
    refine h2.trans ?_
    rw [M0.alle, CommRing.mul_one]
  have G1 : ∀ a b c d, 0 ≤ a → a ≤ b → b ≤ 1 → 0 ≤ c → c ≤ d → d ≤ 1 →
      M2.hat (fun l => (a ≤ lage l ∧ lage l < b) ∧ (c ≤ lage l.2 ∧ lage l.2 < d)) ∧
      M2.anteil (fun l => (a ≤ lage l ∧ lage l < b) ∧ (c ≤ lage l.2 ∧ lage l.2 < d)) =
        (b - a) * (d - c) := by
    intro a b c d ha hab hb hc hcd hd
    obtain ⟨h1, h2⟩ := hy c d hc hcd hd
    obtain ⟨h3, h4⟩ := mitLage_unabhaengig M1 _ h1 a b ha hab hb
    exact ⟨h3, h4.trans (by rw [h2])⟩
  have G : Gleichverteilt_unabhaengig M2 M2 (fun l => lage l) (fun l => lage l.2) (fun l => lage l.2) := by
    refine ⟨fun a b c d ha hab hb hc hcd hd => (G1 a b c d ha hab hb hc hcd hd).2,
      fun c d hc hcd hd => ?_⟩
    have h1 := (G1 0 1 c d (le_refl 0) n1 l1 hc hcd hd).2
    rw [M2.wie (B := fun l => c ≤ lage l.2 ∧ lage l.2 < d) (fun l => ⟨(·.2), fun h => ⟨b2 l, h⟩⟩)] at h1
    rw [h1]; grind +ring
  -- Aussagen „der Grat liegt unter p“ haben einen Anteil, auch für p außerhalb von 0 bis 1
  have unter : ∀ (x : K × (K × Nat) → K), (∀ l, 0 ≤ x l ∧ x l < 1) →
      (∀ p, 0 ≤ p → p ≤ 1 → M2.hat (fun l => x l < p)) → ∀ p, M2.hat (fun l => x l < p) := by
    intro x hx h p
    rcases le_or_lt 0 p with h1 | h1
    · rcases le_or_lt p 1 with h2 | h2
      · exact h p h1 h2
      · exact M2.hat_wie (fun l => ⟨fun _ => lt_of_lt_of_le (hx l).2 (le_of_lt h2), fun _ => trivial⟩)
          M2.hat_alle
    · exact M2.hat_wie (fun l => ⟨fun h' => absurd trivial h',
        fun h' => absurd (lt_of_le_of_lt (hx l).1 h') (not_lt_of_le (le_of_lt h1))⟩) (M2.nicht _ M2.hat_alle)
  have hatx := unter (fun l => lage l) b2 (fun p h0 h1 =>
    M2.hat_wie (fun l => ⟨(·.1.2), fun h => ⟨⟨(b2 l).1, h⟩, b1 l.2⟩⟩)
      (G1 0 p 0 1 (le_refl 0) h0 h1 (le_refl 0) n1 l1).1)
  have haty := unter (fun l => lage l.2) (fun l => b1 l.2) (fun p h0 h1 =>
    M2.hat_wie (fun l => ⟨(·.2.2), fun h => ⟨b2 l, ⟨(b1 l.2).1, h⟩⟩⟩)
      (G1 0 1 0 p (le_refl 0) n1 l1 (le_refl 0) h0 h1).1)
  exact ⟨_, M2, fun l => lage l, fun l => lage l.2, b2, fun l => b1 l.2, G,
    (Satz3_zwei M2 M2 hK arch e _ _ _ b2 (fun l => b1 l.2) (fun l => b1 l.2) hatx haty haty).2 G⟩

end

end FfgftPilot.Dok426
