/-
  Dok. 434, Abschnitt 6, Sätze 8 bis 13 (Kopienwechsel). Lean 4.20.0, nur Std.
  Alle Summen in der Wellenbasis sind ohne den Vorfaktor 1/3 angegeben.
  (x,y) steht für x + y w mit w^2 = -1-w. Wir rechnen die Koeffizienten
  der freien Parameter einzeln aus. Kein numerischer Beweis mit Gleitkomma.
  Eingaben sind die Moden, die Randphasen des Flusses, die Weyl-Darstellung
  und bei Satz 11, dass Lepton und Quark dieselbe Kopplung spüren.
  Keine Aussage über die Auswahl einer Wirkung oder eines Vakuums.
-/
import Std

namespace FfgftPilot.Dok434Produkte
set_option maxHeartbeats 2000000
abbrev T := Fin 3
abbrev E := Int × Int

def root (t : T) : E :=
  if t = 0 then (1,0) else if t = 1 then (0,1) else (-1,-1)
def times (n : Int) (z : E) : E := (n*z.1, n*z.2)
def plus (x y : E) : E := (x.1 + y.1, x.2 + y.2)
def sum3 (f : T → E) : E := plus (plus (f 0) (f 1)) (f 2)

def fft (f : T → T → Int) (r s : T) : E :=
  sum3 fun i => sum3 fun j => times (f i j) (root (s*j - r*i))
def d (i : T) : Int := if i = 0 then 2 else -1
def diagD (i j : T) : Int := if i = j then d i else 0
def otherE (i j : T) : Int := if i = j then 0 else d (0-i-j)

/-- Jeweils der Zähler vor der Division durch 3. Die beiden Spalten
    liefern 1-κ, 1-κ, 1+2κ. Ein Quotient setzt κ ≠ 1 voraus. -/
theorem satz8 : ∀ r s : T,
    fft diagD r s = (if r = s then (0,0) else (3,0)) ∧
    fft otherE r s = (if r = s then (0,0) else
                   if r = 0 ∨ s = 0 then (-3,0) else (6,0)) := by decide

/-- Spur von X^a Z^b in der Kopienbasis. -/
def trXZ (a b : T) : E := sum3 (fun m =>
  if m + a = m then root (b*m) else (0,0))

theorem satz9_spur : ∀ a b : T,
    trXZ a b = (if a = 0 ∧ b = 0 then (3,0) else (0,0)) := by decide

/-- Matrixelement der Summe über k von w^(h*k*b) X^k Z^b.
    h=0 bedeutet geordnete Produkte, h=2 symmetrische Weyl-Phase.
    j geht auf j+k, die Feldphase ist b*j. -/
def threeSteps (h b r s : T) : E :=
  sum3 fun k => sum3 fun j => root (h*k*b + b*j + s*j - r*(j+k))

theorem satz9_einZweig : ∀ b r s : T,
    threeSteps 0 b r s = (if r = 0 ∧ s+b = 0 then (9,0) else (0,0)) := by decide

/-- In der symmetrischen Konvention überleben für beide Vorzeichen
    nur die Einträge zwischen den Wellen 1 und 2. -/
theorem satz9_weyl : ∀ b r s : T,
    threeSteps 2 b r s = (if r = 2*b ∧ s = b then (9,0) else (0,0)) := by decide

/-- Warnung: In der unsymmetrisierten Schreibweise mit zwei selbständig
    gleich gewichteten Zweigen entsteht im Allgemeinen ein zweites Paar. -/
theorem satz9_zweiZweige : ∀ r s : T,
    plus (threeSteps 0 1 r s) (threeSteps 0 2 r s) =
      (if r = 0 ∧ s ≠ 0 then (9,0) else (0,0)) := by decide

/-- B^t F B aus 433 auf dreifache Verschiebungen mod 3 angewendet.
    Die Vektoren 3p und 3q in Gitterkoordinaten sind (1,1,-1,-1)
    und (1,1,1,0). Die konjugierte Konvention negiert alle Einträge. -/
abbrev V := T × T × T × T
def flux (x y z t : T) : V :=
  (y-z+t, 0-x-t, x+2*t, 0-x+y-2*z)
def hol (a b : T) : V := flux (a+b) (a+b) (b-a) (0-a)

theorem satz10_injektiv : ∀ a b c d' : T,
    (hol a b = hol c d' ↔ a = c ∧ b = d') := by decide

theorem satz10_periodisch : ∀ i j : T,
    (hol (j-i) 0 = (0,0,0,0) ↔ i = j) := by decide

/-- Ein periodischer Faktor mit Kopienladung b liefert w^(b*j)
    auf Lage j. Seine Fouriermatrix ist ein einziger zyklischer Schritt.
    b=0 ist der gemeinsame, in C aufnehmbare Term. -/
def diagPhase (b r s : T) : E := sum3 fun j => root (b*j+s*j-r*j)
theorem satz10_wellen : ∀ b r s : T,
    diagPhase b r s = (if r = s+b then (3,0) else (0,0)) := by decide

/-- Exponent in W(m,n) W(a,b) relativ zu W(m+a,n+b).
    W(m,n) = w^(2mn) X^m Z^n. -/
def rightPhase (m n a b : T) : T :=
  2*m*n + 2*a*b + n*a - 2*(m+a)*(n+b)

theorem satz11_phase : ∀ m n a b : T,
    rightPhase m n a b = m*b-n*a ∧
    rightPhase (m+1) n a b - rightPhase m n a b = b := by decide

theorem satz11 : ∀ m n a b : T,
    n+b = n → rightPhase (m+1) n a b = rightPhase m n a b := by decide

/-- Der Exponent in der geordneten Basis X^m Z^n allein hängt NICHT von m ab. -/
theorem ohneWeylphase : ∀ m n a b : T,
    0*m*n + 0*a*b + n*a - 0*(m+a)*(n+b) = n*a := by decide

/-- Beliebiges Matrixelement der vollen Quarkmatrix mit Ausgabe (i,n)
    und Eingabe (j,l). Die lineare Farbsymmetrie unter X ist in Komponenten
    M(i+1,n;j+1,l)=w^(n-l) M(i,n;j,l), denn X W(i,n)=w^n W(i+1,n).
    Auch unterschiedliche n,l sind zugelassen. -/
theorem linksX : ∀ i n : T, 2*i*n - 2*(i+1)*n = n := by decide

def ColourX {A : Type} (phase : T → A → A) (M : T → T → T → T → A) : Prop :=
  ∀ i n j l, M (i+1) n (j+1) l = phase (n-l) (M i n j l)

theorem zyklisch {A : Type} (m : T → T → A)
    (h : ∀ i j, m (i+1) (j+1) = m i j) (i j : T) :
    m i j = m (i-j) 0 := by
  have hh : ∀ a b : T, m (a+b) b = m a 0 := by
    intro a b
    have h1 := h a 0
    have h2 := h (a+1) (0+1)
    have h3 := h2.trans h1
    have aa : ∀ x : T, x + 0 = x := by decide
    have bb : ∀ x : T, x + 1 + 1 = x + 2 := by decide
    have cases3 : ∀ x : T, x = 0 ∨ x = 1 ∨ x = 2 := by decide
    rcases cases3 b with hb | hb | hb
    · rw [hb, aa]
    · rw [hb]
      exact h1
    · rw [hb, ← bb]
      exact h3
  have cc : ∀ x y : T, (x-y)+y = x := by decide
  simpa only [cc] using hh (i-j) j

/-- Satz 11. Es reicht ein beliebiger
    farbneutraler Gesamtoperator, sofern der Leptonoperator derselbe
    Block auf einer festen Linie ist. A ist ein beliebiger Koeffiziententyp. -/
theorem satz11_summe {A : Type} (phase : T → A → A)
    (h0 : ∀ x, phase 0 x = x) (M : T → T → T → T → A)
    (h : ColourX phase M) (n i j : T) :
    M i n j n = M (i-j) n 0 n := by
  have sub : ∀ x : T, x-x = 0 := by decide
  apply zyklisch (fun a b => M a n b n)
  intro a b
  rw [h a n b n, sub, h0]

/-- Für jede der drei unabhängigen Koeffizientenmatrizen eines
    zirkulanten Blocks sind sämtliche Nebendiagonaleinträge null. -/
theorem satz11_diagonal : ∀ a r s : T,
    fft (fun i j => if i-j = a then 1 else 0) r s =
      (if r = s then times 3 (root (0-r*a)) else (0,0)) := by decide

/-- Produkte der Materiewellen: die Restphase des Faktors
    psi_i* psi_j ist die Gegenphase zum Übergang j -> i. -/
theorem produktPhase : ∀ i j n l : T,
    hol (j-i) (l-n) = hol (0-(i-j)) (0-(n-l)) := by decide


/- Zwei verschiedene Orientierungen nach 433, Satz 4(b).
   In Gitterkoordinaten, mod 3, steht P für 3p, V0 für 3v.
   3q ist der zweite Fixpunktgenerator. -/
def P : V := (1,1,2,2)
def Q : V := (1,1,1,0)
def V0 : V := (0,1,1,2)
def Vadd (x y : V) : V :=
  (x.1+y.1, x.2.1+y.2.1, x.2.2.1+y.2.2.1, x.2.2.2+y.2.2.2)
def rot (s : V) : V :=
  let (x,y,z,t) := s
  (y,0-x-y,0-x-y-t,0-y+z-t)
theorem lage : rot P = P ∧ rot Q = Q ∧ rot V0 = Vadd V0 P := by decide

/-- Feld aus den Wellen der Leptonen. K i j ist die Überdeckung von Quarkdichte i auf einer festen Linie
    und Leptonendichte j der anderen Orientierung. Die beiden Symmetrien
    (Translation und gemeinsame Drehung) sind hier die Eingaben.
    Ihre Kombination erzwingt gleiches Gewicht für alle drei Leptonen. -/
theorem gegenrichtung {A : Type} (K : T → T → A)
    (translation : ∀ i j, K (i+1) (j+1) = K i j)
    (drehung : ∀ i j, K (i+1) (j-1) = K i j) :
    ∀ i j, K i j = K i 0 := by
  have t : ∀ j : T, j+1+1 = j-1 := by decide
  have h : ∀ i j, K i (j+1) = K i j := by
    intro i j
    rw [← translation i (j+1), t, drehung]
  intro i j
  have cases3 : ∀ x : T, x = 0 ∨ x = 1 ∨ x = 2 := by decide
  rcases cases3 j with hj | hj | hj
  · rw [hj]
  · rw [hj]
    exact h i 0
  · rw [hj]
    exact (h i (0+1)).trans (h i 0)

/-- Zählt für die Quelle (2,-1,-1) die Koeffizienten von K(0) und
    K(p) auf der eigenen Linie. Auf der Gegenlinie ist ihre Summe null. -/
theorem dichteQuelle : ∀ i : T,
    sum3 (fun j => times (d j) (if i = j then (1,0) else (0,1))) =
      (d i, -d i) ∧ sum3 (fun j => times (d j) (1,0)) = (0,0) := by decide

/-! ## Satz 13: keine Zerlegung in Farbe und Kopie, die Dreiheit und Takt achten -/

abbrev V4 := T × T × T × T
def skal (c : T) (x : V4) : V4 := (c*x.1, c*x.2.1, c*x.2.2.1, c*x.2.2.2)
def summe (x y : V4) : V4 := (x.1+y.1, x.2.1+y.2.1, x.2.2.1+y.2.2.1, x.2.2.2+y.2.2.2)

/-- Schritte (s1,s2) zwischen den Lagen und Phasen (f1,f2) an ihnen. -/
def paar (x y : V4) : T := x.2.2.1*y.1 + x.2.2.2*y.2.1 - y.2.2.1*x.1 - y.2.2.2*x.2.1
/-- Die Dreiheit lässt die Schritte stehen und ändert nur die Phase. -/
def dreiheit (x : V4) : V4 := (x.1, x.2.1, x.2.2.1 - x.2.1, x.2.2.2 - x.1)

theorem dreiheit_achtet_paar : ∀ a b c d e f : T,
    paar (dreiheit (a,b,c,d)) (dreiheit (e,f,0,0)) = paar (a,b,c,d) (e,f,0,0) := by
  decide +kernel

/-- (a) Trägt jeder Schritt Farbe, so gibt es im Farbteil eine Funktion
    Schritt ↦ Phase. Kein solcher Teil bleibt unter der Dreiheit. -/
theorem satz13a (U : V4 → Prop) (f g : T → T → T)
    (h : ∀ a b c d : T, U (a,b,c,d) ↔ (c = f a b ∧ d = g a b)) :
    ¬ (∀ x, U x → U (dreiheit x)) := by
  intro hU
  have h1 : U (1,0,f 1 0,g 1 0) := (h 1 0 _ _).2 ⟨rfl, rfl⟩
  have h2 := hU _ h1
  have h3 := ((h 1 0 _ _).1 h2).2
  have k : ∀ x : T, x - 1 ≠ x := by decide
  exact k _ h3

/-- Basis q, z (Kern des Takts), p, v (Fixpunkte des Takts); Paarung des Felds 3F. -/
def paar3 (x y : V4) : T :=
  x.1*y.2.2.2 - x.2.2.2*y.1 + 2*(x.2.1*y.2.2.1) - 2*(x.2.2.1*y.2.1) + x.2.1*y.2.2.2 - x.2.2.2*y.2.1
def dreiheit3 (x : V4) : V4 := (x.1 + x.2.1, x.2.1, x.2.2.1 + x.2.2.2, x.2.2.2)
def takt3 (x : V4) : V4 := (0, 0, x.2.2.1, x.2.2.2)
/-- w liegt in der von x und y aufgespannten Ebene (gilt so, wenn paar3 x y ≠ 0). -/
def inEbene (w x y : V4) : Bool :=
  skal (paar3 x y) w == summe (skal (paar3 w y) x) (skal (paar3 x w) y)

/-- (b) Eine Ebene mit nichtverschwindender Paarung, die der Takt achtet,
    wird von a·q+b·z und c·p+d·v aufgespannt. Keine bleibt unter der Dreiheit. -/
theorem satz13b : ∀ a b c d : T,
    paar3 (a,b,0,0) (0,0,c,d) ≠ 0 →
    ¬ (inEbene (dreiheit3 (a,b,0,0)) (a,b,0,0) (0,0,c,d) = true ∧
       inEbene (dreiheit3 (0,0,c,d)) (a,b,0,0) (0,0,c,d) = true) := by decide +kernel

/-- Der Takt ist auf den 81 Elementen ein Projektor: H² = H. -/
theorem takt_projektor : ∀ a b c d : T, takt3 (takt3 (a,b,c,d)) = takt3 (a,b,c,d) := by decide +kernel

/-- Achtet der Takt eine Ebene mit nichtverschwindender Paarung, so bleibt sie unter der Dreiheit nicht
    bestehen. Geprüft für jede von zwei Elementen x, y aufgespannte Ebene, ohne Annahme über ihre Lage
    (alle 81·81 Paare). -/
theorem satz13b_alle : ∀ a b c d a' b' c' d' : T,
    paar3 (a,b,c,d) (a',b',c',d') ≠ 0 →
    ¬ ((inEbene (takt3 (a,b,c,d)) (a,b,c,d) (a',b',c',d') &&
        inEbene (takt3 (a',b',c',d')) (a,b,c,d) (a',b',c',d') &&
        inEbene (dreiheit3 (a,b,c,d)) (a,b,c,d) (a',b',c',d') &&
        inEbene (dreiheit3 (a',b',c',d')) (a,b,c,d) (a',b',c',d')) = true) := by decide +kernel

end FfgftPilot.Dok434Produkte
