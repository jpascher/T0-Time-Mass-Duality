/-
  Dok. 432 (Der Teilchenzoo) — Materie oder Kraft, zwei Umrundungen, Zustandszahlen im Feld

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Punkt „Z und Higgs“: Unter allen Regeln, die aus den drei Fragen von Satz 2 Materie oder Kraft
    machen, gibt es genau eine, die zu den bekannten Sorten passt (N, E, D Materie; L, K Kraft) und
    bei den Knoten aufgeht: Materie ist genau, was das Produkt − hat. Bewiesen ist das für jede
    Funktion der drei Antworten und zusätzlich als Zählung: Von 256 Regeln passen acht zu den
    bekannten Sorten, mit den Knoten bleibt eine. Sie geht in allen 17 Zeilen der Tabelle „Knoten“
    auf. Keine Funktion des Platzes trennt Spin 0 von Spin 1, weil Photon, Z und der vierte Teil
    des Higgs-Felds am selben Platz stehen.
  * Punkt „Händigkeit“: Von den 16 Möglichkeiten, auf welchen Wegen um den Torus sich das
    Vorzeichen umkehrt, lässt die Dreiheit eine fest; die übrigen bilden fünf Dreiergruppen. Es
    sind dieselben wie die 16 Lagen des Felds in halben Gitterpunkten (Dok. 433, Satz 4), und die
    Dreiheit führt beide gleich. Aus der Fixpunktformel mit neun Fixpunkten zu je einem Drittel
    folgt ohne Feld der Überschuss 2, −1, −1, zusammen null.
  * Dok. 429, Aufzählung nach „Warum genau drei“: Mit den Hyperladungen 3Y und der kleinsten
    Pfaffschen 3 gibt die Formel 1, 16, 4, 3 und 12 Zustände; 3Y lässt bei allen Quarks den Rest
    eins und bei allen Leptonen den Rest null; jede Ladung mit 3q + l = 0 gibt den Leptonenpaaren
    neunmal so viele Zustände wie den Quarkpaaren je Farbe.

  Nicht Gegenstand des Beweises: welches Teilchen welche Sorte ist und welchen Spin es hat (die
  Sollwerte sind Eingaben); dass die Zahl der Zustände ohne Masse für Quarks n²·P/3 und für
  Leptonen (n/3)²·P ist (Indexsatz, hier Voraussetzung); die Werte der Fixpunktformel (neun
  Fixpunkte mal ein Drittel) und dass eine Dreiergruppe von Vorzeichenwahlen keinen Überschuss und
  keine masselosen Zustände hat (Dirac-Operator, numerisch im Prüfskript); die Gleichsetzung mit
  den zwei Umrundungen aus Dok. 051 und 210.
-/
import FfgftPilot.Dok432Schritte
import FfgftPilot.Dok433Feld

namespace FfgftPilot.Dok432Spin
open FfgftPilot.Dok432Runden (Sorte dinge sorte produkt summeZeit summeMasse)
open FfgftPilot.Dok432Schritte (knoten)
open FfgftPilot.Dok433Feld (Pt alle Am code Eis w0 w1 w2)

/-! ## Materie oder Kraft: genau eine Regel aus den drei Fragen -/

/-- Die drei Antworten einer Sorte: Ist das Produkt −? Ist Σ(T + m) nicht null? Ist Σ(T − m) nicht
    null? -/
def antwort : Sorte → Bool × Bool × Bool
  | .N => (true, false, false)
  | .E => (true, false, true)
  | .D => (true, true, true)
  | .X => (true, true, false)
  | .L => (false, false, false)
  | .K => (false, false, true)
  | .S => (false, true, true)
  | .P => (false, true, false)

/-- Die Antworten sind die von Satz 2, an allen 21 Runden nachgezählt. -/
theorem Fragen_wie_Satz2 :
    (dinge.all fun o => antwort (sorte o) ==
      (!Nat.beq (produkt o) 1,
       !Nat.beq (Dok431Innen.plus 4 (summeZeit o) (summeMasse o)) 0,
       !Nat.beq (Dok431Innen.minus 4 (summeZeit o) (summeMasse o)) 0)) = true := by
  decide +kernel

/-- Eine Regel f aus den drei Antworten, auf eine Sorte angewandt: wahr heißt Materie. -/
def urteil (f : Bool → Bool → Bool → Bool) (s : Sorte) : Bool :=
  f (antwort s).1 (antwort s).2.1 (antwort s).2.2

/-- Die vier Knoten, die das Prüfskript benutzt, stehen in der Tabelle „Knoten“
    (`Dok432Schritte.Knoten`): D gibt K ab und wird X, D gibt S ab und wird N, D gibt P ab und wird
    D, E gibt K ab und wird N. -/
theorem vier_Knoten :
    ([(Sorte.D, Sorte.X, Sorte.K), (.D, .N, .S), (.D, .D, .P), (.E, .N, .K)].all
      fun t => knoten.contains t) = true := by
  decide

/-- Punkt „Z und Higgs“: Passt eine Regel aus den drei Fragen zu den bekannten Sorten (Neutrino,
    Elektron und Quark sind Materie, Licht und W sind Kraft) und geht sie bei den Knoten auf (wer
    abgibt, ist genau dann Materie, wenn von den beiden danach genau eines Materie ist), so ist sie
    die Regel „Materie genau bei Produkt −“. Gebraucht werden nur drei Knoten. -/
theorem Regel_eindeutig (f : Bool → Bool → Bool → Bool)
    (hN : urteil f .N = true) (hE : urteil f .E = true) (hD : urteil f .D = true)
    (hL : urteil f .L = false) (hK : urteil f .K = false)
    (k1 : urteil f .D = xor (urteil f .X) (urteil f .K))
    (k2 : urteil f .D = xor (urteil f .N) (urteil f .S))
    (k3 : urteil f .D = xor (urteil f .D) (urteil f .P)) :
    ∀ a b c, f a b c = a := by
  simp only [urteil, antwort] at hN hE hD hL hK k1 k2 k3
  rw [hD, hK] at k1
  rw [hD, hN] at k2
  rw [hD] at k3
  have hX : f true true false = true := by
    cases h : f true true false
    · rw [h] at k1; exact absurd k1 (by decide)
    · rfl
  have hS : f false true true = false := by
    cases h : f false true true
    · rfl
    · rw [h] at k2; exact absurd k2 (by decide)
  have hP : f false true false = false := by
    cases h : f false true false
    · rfl
    · rw [h] at k3; exact absurd k3 (by decide)
  intro a b c
  cases a <;> cases b <;> cases c <;> assumption

/-- Umgekehrt passt diese Regel zu den bekannten Sorten und geht in allen 17 Zeilen der Tabelle
    „Knoten“ auf. -/
theorem Regel_passt :
    let f : Bool → Bool → Bool → Bool := fun a _ _ => a
    urteil f .N = true ∧ urteil f .E = true ∧ urteil f .D = true ∧ urteil f .L = false ∧
    urteil f .K = false ∧
    (knoten.all fun t => urteil f t.1 == xor (urteil f t.2.1) (urteil f t.2.2)) = true := by
  decide

/-- Alle Regeln als Tafeln: acht Einträge wahr oder falsch, einer je Sorte in der Reihenfolge
    N, E, D, X, L, K, S, P. Das sind 2⁸ = 256. -/
def tafeln : Nat → List (List Bool)
  | 0 => [[]]
  | n + 1 => (tafeln n).flatMap fun t => [false :: t, true :: t]

def stelle : Sorte → Nat
  | .N => 0 | .E => 1 | .D => 2 | .X => 3 | .L => 4 | .K => 5 | .S => 6 | .P => 7
def wert (t : List Bool) (s : Sorte) : Bool := t.getD (stelle s) false
def bekannt (t : List Bool) : Bool :=
  wert t .N && wert t .E && wert t .D && !wert t .L && !wert t .K
def geht_auf (t : List Bool) : Bool :=
  [(Sorte.D, Sorte.X, Sorte.K), (.D, .N, .S), (.D, .D, .P), (.E, .N, .K)].all
    fun k => wert t k.1 == xor (wert t k.2.1) (wert t k.2.2)

/-- Dasselbe als Zählung wie im Prüfskript: Von 256 Regeln passen acht zu den bekannten Sorten (X,
    S und P bleiben frei), mit den Knoten bleibt genau eine, und sie nennt genau N, E, D und X
    Materie. -/
theorem Regel_gezaehlt :
    (tafeln 8).length = 256 ∧ ((tafeln 8).filter bekannt).length = 8 ∧
    ((tafeln 8).filter fun t => bekannt t && geht_auf t) =
      [[true, true, true, true, false, false, false, false]] := by
  decide +kernel

/-- Die Kraftteilchen des Punkts „Z und Higgs“. -/
inductive Teilchen | Photon | Z | Higgs | W | HiggsGeladen
deriving DecidableEq

/-- Der Platz in der Zählung: Sorte und Welle r. Photon, Z und der vierte Teil des Higgs-Felds
    stehen bei L mit r = 0, das W und der geladene Teil des Higgs-Felds bei K mit r = 0. -/
def platz : Teilchen → Sorte × Int
  | .Photon => (.L, 0) | .Z => (.L, 0) | .Higgs => (.L, 0)
  | .W => (.K, 0) | .HiggsGeladen => (.K, 0)
/-- Das Doppelte des Spins (Sollwert, Eingabe). -/
def spin2 : Teilchen → Nat
  | .Photon => 2 | .Z => 2 | .Higgs => 0 | .W => 2 | .HiggsGeladen => 0

/-- Punkt „Z und Higgs“, letzter Satz: Keine Regel aus den Ziffern, also keine Funktion des
    Platzes, gibt den Wert des Spins. Zwei Teilchen am selben Platz bekommen von jeder Funktion
    denselben Wert, und Photon und Higgs-Feld stehen am selben Platz mit verschiedenem Spin. -/
theorem Spin_folgt_nicht {W : Type} (g : Sorte × Int → W) :
    g (platz .Photon) = g (platz .Higgs) ∧ g (platz .Z) = g (platz .Higgs) ∧
    g (platz .W) = g (platz .HiggsGeladen) :=
  ⟨rfl, rfl, rfl⟩

theorem keine_Spinregel : ¬ ∃ g : Sorte × Int → Nat, ∀ t, g (platz t) = spin2 t := by
  rintro ⟨g, h⟩
  have h1 := h .Photon
  have h2 := h .Higgs
  simp only [platz, spin2] at h1 h2
  omega

/-! ## Händigkeit: die 16 Vorzeichenwahlen der zwei Umrundungen -/

/-- Eine Vorzeichenwahl sagt für jeden der vier Grundwege, ob sich das Vorzeichen umkehrt (1) oder
    nicht (0). Die Dreiheit macht aus ε die Wahl ε∘A. -/
def At (e : Pt) : Pt := ⟨e.b % 2, (e.a + e.b) % 2, e.d % 2, (e.c + e.d) % 2⟩

/-- At ist ε∘A: Die j-te Stelle von At ε ist ε, angewandt auf das Bild des j-ten Grundwegs. -/
theorem At_ist_Rueckzug :
    ((alle 2).all fun e =>
      let auf := fun (x : GitterD4.V) =>
        ((e.a : Int) * x.a + (e.b : Int) * x.b + (e.c : Int) * x.c + (e.d : Int) * x.d) % 2
      At e == ⟨(auf (Dok433Feld.Af Dok433Feld.e0)).toNat, (auf (Dok433Feld.Af Dok433Feld.e1)).toNat,
        (auf (Dok433Feld.Af Dok433Feld.e2)).toNat, (auf (Dok433Feld.Af Dok433Feld.e3)).toNat⟩) =
      true := by
  decide +kernel

/-- Punkt „Händigkeit“: Es gibt 16 Vorzeichenwahlen. Eine bleibt unter der Dreiheit fest, die
    übrigen 15 bilden fünf Dreiergruppen. -/
theorem Sechzehn_Vorzeichenwahlen :
    (alle 2).length = 16 ∧ ((alle 2).filter fun e => At e == e) = [⟨0, 0, 0, 0⟩] ∧
    ((alle 2).all fun e => At (At (At e)) == e) = true ∧
    ((alle 2).filter fun e => At e != e && Nat.ble (code 2 e) (code 2 (At e)) &&
      Nat.ble (code 2 e) (code 2 (At (At e)))).length = 5 := by
  decide +kernel

/-- Die Vorzeichenwahl zum halben Gitterpunkt h: Auf dem Weg l kehrt sich das Vorzeichen um, wenn
    F_θ(h, l) ungerade ist. -/
def wahl (h : Pt) : Pt :=
  let hv : GitterD4.V := ⟨h.a, h.b, h.c, h.d⟩
  let f := fun l => (Dok433Feld.form Dok433Feld.Fth hv l % 2).toNat
  ⟨f Dok433Feld.e0, f Dok433Feld.e1, f Dok433Feld.e2, f Dok433Feld.e3⟩

/-- Die 16 Vorzeichenwahlen sind genau die 16 Lagen in halben Gitterpunkten: h ↦ wahl h trifft
    jede Wahl genau einmal, und rückt die Dreiheit h weiter, so rückt sie die Wahl zurück. Eine
    Lage fest und fünf Dreiergruppen gibt es also auf beiden Seiten. -/
theorem Vorzeichenwahlen_sind_Halbe :
    ((alle 2).all fun e => ((alle 2).filter fun h => wahl h == e).length == 1) = true ∧
    ((alle 2).all fun h => At (wahl (Am 2 h)) == wahl h) = true := by
  decide +kernel

/-- Die Fixpunktformel (ind(1) + ω⁻ʳ·ind(g) + ωʳ·ind(g²))/3 mit ind(1) = 0 und
    ind(g) = ind(g²) = 3 (neun Fixpunkte mal ein Drittel) gibt für r = 0, 1, 2 den Überschuss
    2, −1, −1; zusammen ist das null. -/
theorem Ueberschuss_ohne_Feld :
    w0.add w0 = ⟨2, 0⟩ ∧ w2.add w1 = ⟨-1, 0⟩ ∧ w1.add w2 = ⟨-1, 0⟩ ∧ 2 + (-1) + (-1) = (0 : Int) := by
  decide

/-! ## Dok. 429: Zustandszahlen im Feld der Hyperladung -/

/-- 3Y für das linke Quarkpaar, u, d, das linke Leptonenpaar und e. -/
def Y3 : List Int := [1, 4, -2, -3, -6]

/-- 3Y lässt bei allen Quarks den Rest eins, wenn man durch drei teilt, und bei allen Leptonen
    den Rest null. -/
theorem Hyperladung_Reste : Y3.map (· % 3) = [1, 1, 1, 0, 0] := by decide

/-- Die vorausgesetzte Formel: Ein Quark (drei Farben, Ladung n) hat im Feld mit der Pfaffschen P
    zusammen n²·P/3 Zustände, ein Lepton (n durch drei teilbar) hat (n/3)²·P. -/
def quarkzahl (n P : Int) : Int := n * n * P / 3
def leptonzahl (n P : Int) : Int := (n / 3) * (n / 3) * P

/-- Mit der kleinsten Pfaffschen 3 wären es für das linke Quarkpaar, u, d, das linke Leptonenpaar
    und e 1, 16, 4, 3 und 12 Zustände. -/
theorem Zustandszahlen_Hyperladung :
    [quarkzahl 1 3, quarkzahl 4 3, quarkzahl (-2) 3, leptonzahl (-3) 3, leptonzahl (-6) 3] =
      [1, 16, 4, 3, 12] := by
  decide

/-- Jede Ladung, die sich mit der linken Drehung verträgt (3q + l = 0), gibt den Leptonenpaaren
    neunmal so viele Zustände wie den Quarkpaaren je Farbe, bei jedem Feld: Ist Z die Zahl für das
    Quarkpaar mit allen drei Farben, 3Z = q²P, so hat das Leptonenpaar 3Z = 9·(Z/3). -/
theorem neunmal_so_viele (q l P Z : Int) (h : 3 * q + l = 0) (hZ : 3 * Z = q * q * P) :
    leptonzahl l P = 9 * Z / 3 := by
  have hl : l = 3 * -q := by omega
  subst hl
  have e : 3 * -q / 3 = -q := Int.mul_ediv_cancel_left _ (by decide)
  simp only [leptonzahl, e, Int.neg_mul_neg]
  omega

end FfgftPilot.Dok432Spin
