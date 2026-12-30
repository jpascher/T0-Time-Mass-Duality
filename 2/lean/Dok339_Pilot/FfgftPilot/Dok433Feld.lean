/-
  Dok. 433 (FFGFT) — Das Feld des Torus: ein gemeinsames Feld ohne eigene Ladung

  Bewiesen (im Lean-Prüfkern, ohne Mathlib):
  * Satz 1: In der Gitterbasis v, qv, vh, qvh von D4 erfüllen Dreiheit A und Takt H die Gleichungen
    A² + A + 1 = 0, H² − H + 3 = 0, AH = HA. Jede ganzzahlige schiefe Form, die die Dreiheit achtet
    und beim Takt dreimal so stark wird, ist ein Viertel von a·F_L + b·F_R mit ganzen a, b und
    a + b durch vier teilbar, und ihre Stärke ist (11b² − 3a²)/8 (für alle a, b). Die Stärke −1
    kommt für keine ganzen Zahlen vor. Alle ganzzahligen Felder der Stärke 1 entstehen aus
    (a, b) = (−1, 1) durch Wiederholen einer Abbildung (Abstieg zur Einheit 23 + 4√33) und durch
    das Vorzeichen; zu jeder gibt es eine umkehrbare Gitterabbildung, die mit A und H vertauscht und
    F_θ in das Feld überführt. Unter allen Lösungen hat (−1, 1) die kleinste Summe der Quadrate.
  * Satz 2, Teile: die Zustandszahlen 1, 16, 4, 9, 36 der Hyperladung; gleich viele Zustände genau
    bei gleichem Betrag der Ladung; mit Quark +1, Betrag 1 und ungeladenem Higgs-Feld bleiben genau
    3B + L und 3B − L; ihre Reste 4 und 2 bei der linken Drehung; aus 3q + l = 0 folgt l² = 9q²,
    und mit gleichem Betrag q = 0.
  * Satz 3, Teile: det F_θ = 1; jeder Fixpunkt der Dreiheit ist ein Drittelpunkt, und es sind neun;
    führt eine Abbildung drei Zustände reihum, so gehört zu jeder der drei Phasen 1, ω, ω² genau
    eine Richtung, und die drei zusammen sind unabhängig und erschöpfen alles (über ℤ[ω]).
  * Satz 4 (a) bis (d) und Satz 5: die allgemeinen Schlüsse für jede abelsche Gruppe mit einer
    additiven Abbildung A, A² + A + 1 = 0 (also für den Torus selbst, nicht nur für Punkte mit
    kleinem Nenner), und die Zählungen an den 16 halben, 81 Drittel- und 1296 Sechstelpunkten.
  * Gemeinsame Ladung: Majorana-Term ±2, Proton nach Positron und Pion −4 oder −2, Kopplung an das
    Higgs-Feld 0, zweites Vakuumfeld erst ab |B − L| = 2 oder 4.

  Nicht Gegenstand des Beweises: dass die Zahl der Zustände ohne Masse Ladung zum Quadrat mal
  Stärke ist (Indexsatz; hier Voraussetzung) und die Zählung an 27 Lagen als Gittersummen; in
  welcher Hälfte und mit welcher Spinrichtung die Zustände liegen (Gamma-Matrizen, Wurzeln); die
  Feldstärken f₁, f₂ selbst; dass F_θ die Schnittzahl der Schleifen der Fläche aus Dok. 431 ist
  (gezeigt ist nur, dass es bis aufs Vorzeichen die Form `Dok431Torus.E` ist); dass eine Kraft mit
  einem Rest in sich nicht stimmig ist; alles zu Farbe, Gluonen, Dok. 411, 427, 429, 430; und jede
  physikalische Lesart, auch die drei Setzungen selbst.

  Zum Vorzeichen: Die Basis v, qv, vh, qvh ist gegenüber 1, i, j, k rechtshändig (Determinante +2),
  die Basis der Prüfskripte linkshändig (Determinante −2). Die Stärke des Dokuments ist die
  Pfaffsche in der Basis der Skripte; hier ist sie deshalb das Negative der Pfaffschen.
-/
import FfgftPilot.Dok431Torus

namespace FfgftPilot.Dok433Feld
open FfgftPilot.GitterD4 (V dot)
open FfgftPilot.Dok431Torus (ham vielf V_ext q2 h2)
open FfgftPilot.Z3Chiralitaet (Mat det4)
set_option grind.warning false

/-! ## Satz 1: die Klasse des Felds -/

/-- Dreiheit in Gitterkoordinaten (Basis v, qv, vh, qvh). -/
def Af (x : V) : V := ⟨-x.b, x.a - x.b, -x.d, x.c - x.d⟩
/-- Takt in Gitterkoordinaten. -/
def Hf (x : V) : V := ⟨-3 * x.c, -3 * x.d, x.a + x.c, x.b + x.d⟩
/-- Der Gittervektor mit den Koordinaten x, rechtwinklig geschrieben:
    x.a·v + x.b·qv + x.c·vh + x.d·qvh mit v = (0, −1, 0, 1). -/
def ort (x : V) : V :=
  ⟨x.c - x.d, -x.a + x.b - x.c, -x.b + 2 * x.c - x.d, x.a + 2 * x.d⟩

def e0 : V := ⟨1, 0, 0, 0⟩
def e1 : V := ⟨0, 1, 0, 0⟩
def e2 : V := ⟨0, 0, 1, 0⟩
def e3 : V := ⟨0, 0, 0, 1⟩

/-- Die Matrix einer Abbildung: in der j-ten Spalte steht das Bild des j-ten Basisvektors. -/
def matrix (g : V → V) : Mat :=
  [[(g e0).a, (g e1).a, (g e2).a, (g e3).a], [(g e0).b, (g e1).b, (g e2).b, (g e3).b],
   [(g e0).c, (g e1).c, (g e2).c, (g e3).c], [(g e0).d, (g e1).d, (g e2).d, (g e3).d]]

/-- Af und Hf sind das Malnehmen mit q von links und mit h von rechts (2q und 2h, deshalb der
    Faktor 2), und ihre Matrizen sind die aus `Dok431Torus`. Die Basis ist rechtshändig und
    spannt eine Zelle vom Volumen 2 auf. -/
theorem Gitter_Dreiheit_Takt (x : V) :
    ham q2 (ort x) = vielf 2 (ort (Af x)) ∧ ham (ort x) h2 = vielf 2 (ort (Hf x)) := by
  constructor <;> apply V_ext <;> simp only [ham, q2, h2, ort, Af, Hf, vielf] <;> omega

theorem Matrizen_wie_431 :
    matrix Af = Dok431Torus.A ∧ matrix Hf = Dok431Torus.F ∧ det4 (matrix ort) = 2 := by
  decide +kernel

/-- Satz 1, Formelzeichen: A² + A + 1 = 0, H² − H + 3 = 0 und AH = HA, für jeden Gittervektor. -/
theorem Satz1_Gleichungen (x : V) :
    ((Af (Af x)).add (Af x)).add x = ⟨0, 0, 0, 0⟩ ∧
    ((Hf (Hf x)).sub (Hf x)).add (vielf 3 x) = ⟨0, 0, 0, 0⟩ ∧
    Af (Hf x) = Hf (Af x) := by
  refine ⟨?_, ?_, ?_⟩ <;> apply V_ext <;>
    simp only [Af, Hf, V.add, V.sub, vielf] <;> omega

/-- Eine ganzzahlige schiefe Form auf dem Gitter ist durch sechs ganze Zahlen gegeben. -/
structure Sechs where
  f01 : Int
  f02 : Int
  f03 : Int
  f12 : Int
  f13 : Int
  f23 : Int

/-- E(x, y) = Σ f_ij (x_i y_j − x_j y_i): die Flusszahl durch die Fläche, die x und y aufspannen. -/
def form (f : Sechs) (x y : V) : Int :=
  f.f01 * (x.a * y.b - x.b * y.a) + f.f02 * (x.a * y.c - x.c * y.a) +
  f.f03 * (x.a * y.d - x.d * y.a) + f.f12 * (x.b * y.c - x.c * y.b) +
  f.f13 * (x.b * y.d - x.d * y.b) + f.f23 * (x.c * y.d - x.d * y.c)

/-- Die Pfaffsche in der Basis v, qv, vh, qvh. -/
def pf (f : Sechs) : Int := f.f01 * f.f23 - f.f02 * f.f13 + f.f03 * f.f12
/-- Die Stärke des Dokuments: Pfaffsche in der Basis der Prüfskripte, hier also −pf. -/
def staerke (f : Sechs) : Int := -pf f

/-- F_L: ⟨x, (i + j + k)·y⟩, längs der Achse der Dreiheit. -/
def EL (x y : V) : Int := dot (ort x) (ham ⟨0, 1, 1, 1⟩ (ort y))
/-- F_R: ⟨x, y·(3i + j + k)⟩, längs der Achse des Takts. -/
def ER (x y : V) : Int := dot (ort x) (ham (ort y) ⟨0, 3, 1, 1⟩)
/-- a·F_L + b·F_R, das Vierfache des Felds mit den Zahlen (a, b). -/
def feld (a b : Int) (x y : V) : Int := a * EL x y + b * ER x y

def FLs : Sechs := ⟨-3, 5, -4, -1, 5, -9⟩
def FRs : Sechs := ⟨5, -11, 8, 3, -11, 15⟩

theorem ham_ijk (v : V) :
    ham ⟨0, 1, 1, 1⟩ v = ⟨-v.b - v.c - v.d, v.a + v.d - v.c, v.a - v.d + v.b, v.a + v.c - v.b⟩ := by
  apply V_ext <;> simp only [ham] <;> omega
theorem EL_Form (x y : V) : EL x y = form FLs x y := by
  simp only [EL, ham_ijk, form, FLs, dot, ort]; grind +ring
theorem ER_Form (x y : V) : ER x y = form FRs x y := by
  simp only [ER, form, FRs, dot, ham, ort]; grind +ring

/-- Satz 1, erste Aussage. Jede ganzzahlige schiefe Form, die die Dreiheit achtet und beim Takt
    genau dreimal so stark wird, ist ein Viertel von a·F_L + b·F_R mit ganzen a und b, a + b durch
    vier teilbar, und hat die Stärke (11b² − 3a²)/8. -/
theorem Satz1_Gestalt (f : Sechs)
    (hA : ∀ x y, form f (Af x) (Af y) = form f x y)
    (hH : ∀ x y, form f (Hf x) (Hf y) = 3 * form f x y) :
    ∃ a b : Int, (a + b) % 4 = 0 ∧ (∀ x y, 4 * form f x y = feld a b x y) ∧
      8 * staerke f = 11 * (b * b) - 3 * (a * a) := by
  obtain ⟨f01, f02, f03, f12, f13, f23⟩ := f
  have a1 := hA e0 e1
  have a2 := hA e0 e2
  have a3 := hA e0 e3
  have a4 := hA e1 e2
  have a5 := hA e1 e3
  have a6 := hA e2 e3
  have b1 := hH e0 e1
  have b2 := hH e0 e2
  have b3 := hH e0 e3
  have b4 := hH e1 e2
  have b5 := hH e1 e3
  have b6 := hH e2 e3
  simp only [form, Af, Hf, e0, e1, e2, e3] at a1 a2 a3 a4 a5 a6 b1 b2 b3 b4 b5 b6
  obtain ⟨d, hd⟩ : ∃ d, 2 * d = -(5 * f01 + 3 * f13) := ⟨-(5 * f01 + 3 * f13) / 2, by omega⟩
  obtain ⟨c, hc⟩ : ∃ c, c = -f13 - 2 * f01 := ⟨_, rfl⟩
  have g01 : f01 = -3 * c + 2 * d := by omega
  have g02 : f02 = 5 * c - 4 * d := by omega
  have g03 : f03 = -4 * c + 3 * d := by omega
  have g12 : f12 = -c + d := by omega
  have g13 : f13 = 5 * c - 4 * d := by omega
  have g23 : f23 = -9 * c + 6 * d := by omega
  refine ⟨4 * c - d, d, by omega, ?_, ?_⟩
  · intro x y
    simp only [feld, EL_Form, ER_Form, form, FLs, FRs, g01, g02, g03, g12, g13, g23]
    grind +ring
  · simp only [staerke, pf, g01, g02, g03, g12, g13, g23]
    grind +ring

/-- Umgekehrt achtet jedes a·F_L + b·F_R die Dreiheit und wird beim Takt dreimal so stark. -/
theorem Satz1_Umkehrung (a b : Int) (x y : V) :
    feld a b (Af x) (Af y) = feld a b x y ∧ feld a b (Hf x) (Hf y) = 3 * feld a b x y := by
  constructor <;> simp only [feld, EL_Form, ER_Form, form, FLs, FRs, Af, Hf] <;> grind +ring

/-- Das Viertel von a·F_L + b·F_R ist genau dann ganzzahlig, wenn a + b durch vier teilbar ist. -/
theorem Satz1_ganzzahlig (a b : Int) :
    (∃ f : Sechs, ∀ x y, 4 * form f x y = feld a b x y) ↔ (a + b) % 4 = 0 := by
  constructor
  · rintro ⟨⟨f01, f02, f03, f12, f13, f23⟩, h⟩
    have h1 := h e0 e1
    simp only [feld, EL_Form, ER_Form, form, FLs, FRs, e0, e1] at h1
    omega
  · intro h
    obtain ⟨c, hc⟩ : ∃ c, a = 4 * c - b := ⟨(a + b) / 4, by omega⟩
    subst hc
    refine ⟨⟨-3 * c + 2 * b, 5 * c - 4 * b, -4 * c + 3 * b, -c + b, 5 * c - 4 * b,
      -9 * c + 6 * b⟩, ?_⟩
    intro x y
    simp only [feld, EL_Form, ER_Form, form, FLs, FRs]
    grind +ring

/-- (1, 1) gäbe die Stärke 1, ist aber kein ganzzahliges Feld. -/
theorem eins_eins_nicht_ganz :
    11 * (1 * 1) - 3 * (1 * 1) = (8 : Int) ∧ ¬ ∃ f : Sechs, ∀ x y, 4 * form f x y = feld 1 1 x y := by
  refine ⟨by decide, ?_⟩
  rw [Satz1_ganzzahlig]; decide

/-- Quadrate lassen beim Teilen durch drei den Rest 0 oder 1. -/
theorem quadrat_mod3 (b : Int) : b * b % 3 = 0 ∨ b * b % 3 = 1 := by
  have h := Int.mul_emod b b 3
  have h3 : b % 3 = 0 ∨ b % 3 = 1 ∨ b % 3 = 2 := by omega
  rcases h3 with h1 | h1 | h1 <;> rw [h1] at h <;> omega

/-- Quadrate lassen beim Teilen durch vier den Rest 0 oder 1. -/
theorem quadrat_mod4 (b : Int) : b * b % 4 = 0 ∨ b * b % 4 = 1 := by
  have h := Int.mul_emod b b 4
  have h3 : b % 4 = 0 ∨ b % 4 = 1 ∨ b % 4 = 2 ∨ b % 4 = 3 := by omega
  rcases h3 with h1 | h1 | h1 | h1 <;> rw [h1] at h <;> omega

/-- Satz 1: Die Stärke −1 kommt nicht vor, für keine ganzen Zahlen a und b. Es müsste 2b² beim
    Teilen durch drei den Rest 1 lassen. -/
theorem Satz1_keine_Staerke_minus_eins (a b : Int) : 11 * (b * b) - 3 * (a * a) ≠ -8 := by
  have h := quadrat_mod3 b
  omega

/-- F_θ, das Feld mit (a, b) = (−1, 1). -/
def Fth : Sechs := ⟨2, -4, 3, 1, -4, 6⟩

/-- F_θ ist ganzzahlig, gehört zu (−1, 1) und hat die Stärke 1. -/
theorem Ftheta (x y : V) : 4 * form Fth x y = feld (-1) 1 x y ∧ staerke Fth = 1 := by
  refine ⟨?_, by decide⟩
  simp only [feld, EL_Form, ER_Form, form, FLs, FRs, Fth]; grind +ring

/-- Die Matrix einer Form. -/
def formmatrix (f : Sechs) : Mat :=
  [[0, f.f01, f.f02, f.f03], [-f.f01, 0, f.f12, f.f13], [-f.f02, -f.f12, 0, f.f23],
   [-f.f03, -f.f13, -f.f23, 0]]

/-- Satz 3, Beweis: Die Determinante von F_θ ist 1. Bis aufs Vorzeichen ist F_θ die Form E, die
    `Dok431Torus.Flaechenform` aus dem Maß der zwölf Symmetrien gewinnt. -/
theorem det_Ftheta :
    det4 (formmatrix Fth) = 1 ∧ formmatrix Fth = Dok431Torus.vf (-1) Dok431Torus.E := by
  decide +kernel

/-- Die Gegenabbildung der Dreiheit bezüglich F_θ ist A⁻¹ = A², die des Takts 1 − H, und
    H(1 − H) = 3. -/
theorem Gegenabbildungen (x y : V) :
    form Fth (Af x) y = form Fth x (Af (Af y)) ∧
    form Fth (Hf x) y = form Fth x (y.sub (Hf y)) ∧
    Hf (x.sub (Hf x)) = vielf 3 x := by
  refine ⟨?_, ?_, ?_⟩
  · simp only [form, Fth, Af]; grind +ring
  · simp only [form, Fth, Hf, V.sub]; grind +ring
  · apply V_ext <;> simp only [Hf, V.sub, vielf] <;> omega

/-! ### Die Lösungen der Stärke 1 -/

/-- Die Gitterabbildung U = −4 − 3A + 2AH und ihre Umkehrung. -/
def Uf (x : V) : V :=
  ⟨-4 * x.a + 3 * x.b + 6 * x.d, -3 * x.a - x.b - 6 * x.c + 6 * x.d,
   -2 * x.b - 4 * x.c + x.d, 2 * x.a - 2 * x.b - x.c - 3 * x.d⟩
def Ui (x : V) : V :=
  ⟨-x.a - 3 * x.b + 6 * x.c - 6 * x.d, 3 * x.a - 4 * x.b + 6 * x.c,
   -2 * x.a + 2 * x.b - 3 * x.c - x.d, -2 * x.a + x.c - 4 * x.d⟩

theorem U_aus_A_und_H (x : V) :
    Uf x = ((vielf (-4) x).add (vielf (-3) (Af x))).add (vielf 2 (Af (Hf x))) := by
  apply V_ext <;> simp only [Uf, Af, Hf, V.add, vielf] <;> omega
theorem Uf_add (x y : V) : Uf (x.add y) = (Uf x).add (Uf y) := by
  apply V_ext <;> simp only [Uf, V.add] <;> omega
theorem Ui_add (x y : V) : Ui (x.add y) = (Ui x).add (Ui y) := by
  apply V_ext <;> simp only [Ui, V.add] <;> omega
theorem U_Ui (x : V) : Uf (Ui x) = x := by
  apply V_ext <;> simp only [Uf, Ui] <;> omega
theorem Ui_U (x : V) : Ui (Uf x) = x := by
  apply V_ext <;> simp only [Uf, Ui] <;> omega
theorem U_A (x : V) : Uf (Af x) = Af (Uf x) := by
  apply V_ext <;> simp only [Uf, Af] <;> omega
theorem U_H (x : V) : Uf (Hf x) = Hf (Uf x) := by
  apply V_ext <;> simp only [Uf, Hf] <;> omega
theorem Ui_A (x : V) : Ui (Af x) = Af (Ui x) := by
  apply V_ext <;> simp only [Ui, Af] <;> omega
theorem Ui_H (x : V) : Ui (Hf x) = Hf (Ui x) := by
  apply V_ext <;> simp only [Ui, Hf] <;> omega

/-- U führt das Feld (a, b) in das Feld (23a + 44b, 12a + 23b) über, für alle a und b. Das ist
    das Malnehmen von a√3 + b√11 mit 23 + 4√33. -/
theorem U_Feld (a b : Int) (x y : V) :
    feld a b (Uf x) (Uf y) = feld (23 * a + 44 * b) (12 * a + 23 * b) x y := by
  simp only [feld, EL_Form, ER_Form, form, FLs, FRs, Uf]; grind +ring
theorem Ui_Feld (a b : Int) (x y : V) :
    feld a b (Ui x) (Ui y) = feld (23 * a - 44 * b) (-12 * a + 23 * b) x y := by
  simp only [feld, EL_Form, ER_Form, form, FLs, FRs, Ui]; grind +ring

/-- Alles, was aus (−1, 1) durch Wiederholen der Abbildung oder ihrer Umkehrung entsteht. -/
inductive Bahn : Int → Int → Prop
  | start : Bahn (-1) 1
  | vor {a b : Int} : Bahn a b → Bahn (23 * a + 44 * b) (12 * a + 23 * b)
  | zurueck {a b : Int} : Bahn a b → Bahn (23 * a - 44 * b) (-12 * a + 23 * b)

theorem Bahn_gleich {a b a' b' : Int} (h : Bahn a b) (ha : a = a') (hb : b = b') : Bahn a' b' :=
  ha ▸ hb ▸ h

/-- Die vier Lösungen des Dokuments: (−1, 1), (21, 11), (−67, 35) und (967, 505). -/
theorem vier_Loesungen : Bahn (-1) 1 ∧ Bahn 21 11 ∧ Bahn (-67) 35 ∧ Bahn 967 505 :=
  ⟨.start, Bahn_gleich (.vor .start) (by decide) (by decide),
    Bahn_gleich (.zurueck .start) (by decide) (by decide),
    Bahn_gleich (.vor (.vor .start)) (by decide) (by decide)⟩

/-- Jedes Paar der Bahn ist eine ganzzahlige Lösung der Stärke 1. -/
theorem Bahn_Loesung {a b : Int} (h : Bahn a b) :
    11 * (b * b) - 3 * (a * a) = 8 ∧ (a + b) % 4 = 0 := by
  induction h with
  | start => decide
  | @vor a b _ ih =>
    have e : 11 * ((12 * a + 23 * b) * (12 * a + 23 * b)) -
        3 * ((23 * a + 44 * b) * (23 * a + 44 * b)) = 11 * (b * b) - 3 * (a * a) := by grind +ring
    omega
  | @zurueck a b _ ih =>
    have e : 11 * ((-12 * a + 23 * b) * (-12 * a + 23 * b)) -
        3 * ((23 * a - 44 * b) * (23 * a - 44 * b)) = 11 * (b * b) - 3 * (a * a) := by grind +ring
    omega

/-- Satz 1: Zu jedem Paar der Bahn gibt es eine umkehrbare Gitterabbildung W, die mit Dreiheit und
    Takt vertauscht und F_θ in das Feld (a, b) überführt. -/
theorem Bahn_Gitterabbildung {a b : Int} (h : Bahn a b) :
    ∃ W W' : V → V, (∀ x y, W (x.add y) = (W x).add (W y)) ∧ (∀ x, W (W' x) = x) ∧
      (∀ x, W' (W x) = x) ∧ (∀ x, W (Af x) = Af (W x)) ∧ (∀ x, W (Hf x) = Hf (W x)) ∧
      ∀ x y, feld (-1) 1 (W x) (W y) = feld a b x y := by
  induction h with
  | start =>
    exact ⟨id, id, fun _ _ => rfl, fun _ => rfl, fun _ => rfl, fun _ => rfl, fun _ => rfl,
      fun _ _ => rfl⟩
  | vor _ ih =>
    obtain ⟨W, W', h1, h2, h3, h4, h5, h6⟩ := ih
    refine ⟨fun x => W (Uf x), fun x => Ui (W' x), ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro x y; show W (Uf (x.add y)) = _; rw [Uf_add, h1]
    · intro x; show W (Uf (Ui (W' x))) = x; rw [U_Ui, h2]
    · intro x; show Ui (W' (W (Uf x))) = x; rw [h3, Ui_U]
    · intro x; show W (Uf (Af x)) = Af (W (Uf x)); rw [U_A, h4]
    · intro x; show W (Uf (Hf x)) = Hf (W (Uf x)); rw [U_H, h5]
    · intro x y; show feld (-1) 1 (W (Uf x)) (W (Uf y)) = _; rw [h6, U_Feld]
  | zurueck _ ih =>
    obtain ⟨W, W', h1, h2, h3, h4, h5, h6⟩ := ih
    refine ⟨fun x => W (Ui x), fun x => Uf (W' x), ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro x y; show W (Ui (x.add y)) = _; rw [Ui_add, h1]
    · intro x; show W (Ui (Uf (W' x))) = x; rw [Ui_U, h2]
    · intro x; show Uf (W' (W (Ui x))) = x; rw [h3, U_Ui]
    · intro x; show W (Ui (Af x)) = Af (W (Ui x)); rw [Ui_A, h4]
    · intro x; show W (Ui (Hf x)) = Hf (W (Ui x)); rw [Ui_H, h5]
    · intro x y; show feld (-1) 1 (W (Ui x)) (W (Ui y)) = _; rw [h6, Ui_Feld]

theorem Schritt_vor (a b : Int) : 11 * ((12 * a + 23 * b) * (12 * a + 23 * b)) -
    3 * ((23 * a + 44 * b) * (23 * a + 44 * b)) = 11 * (b * b) - 3 * (a * a) := by grind +ring
theorem Schritt_zurueck (a b : Int) : 11 * ((-12 * a + 23 * b) * (-12 * a + 23 * b)) -
    3 * ((23 * a - 44 * b) * (23 * a - 44 * b)) = 11 * (b * b) - 3 * (a * a) := by grind +ring
theorem quad_skal (k x : Int) : (k * x) * (k * x) = k * k * (x * x) := by grind +ring

theorem quad_le {x y : Int} (h0 : 0 ≤ x) (h : x ≤ y) : x * x ≤ y * y :=
  Int.mul_le_mul h h h0 (by omega)

/-- Abstieg, kleine b: Mit b = 1 oder 2 bleibt nur b = 1 und a = ±1. -/
theorem Abstieg_klein (a b : Int) (hb : 0 < b) (hk : b ≤ 2)
    (h : 11 * (b * b) - 3 * (a * a) = 8) : b = 1 ∧ (a = -1 ∨ a = 1) := by
  have hb' : b = 1 ∨ b = 2 := by omega
  rcases hb' with rfl | rfl
  · have hk := Dok431Torus.klein a 1 (by omega) (by omega)
    have h3 : a = -1 ∨ a = 0 ∨ a = 1 := by omega
    rcases h3 with rfl | rfl | rfl <;> omega
  · have hk := Dok431Torus.klein a 3 (by omega) (by omega)
    have h3 : a = -3 ∨ a = -2 ∨ a = -1 ∨ a = 0 ∨ a = 1 ∨ a = 2 ∨ a = 3 := by omega
    rcases h3 with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> omega

/-- Abstieg, ein Schritt: Ist b mindestens 3 und a positiv, so liegt 23b − 12a echt zwischen 0
    und b. -/
theorem Abstieg_Schritt (a b : Int) (hb : 3 ≤ b) (ha : 0 < a)
    (h : 11 * (b * b) - 3 * (a * a) = 8) : 0 < -12 * a + 23 * b ∧ -12 * a + 23 * b < b := by
  have hs := quad_le (x := 3) (y := b) (by omega) (by omega)
  have u1 : 12 * a < 23 * b := by
    by_cases g : 12 * a < 23 * b
    · exact g
    · have q := quad_le (x := 23 * b) (y := 12 * a) (by omega) (by omega)
      have c1 := quad_skal 23 b
      have c2 := quad_skal 12 a
      omega
  have u2 : 11 * b < 6 * a := by
    by_cases g : 11 * b < 6 * a
    · exact g
    · have q := quad_le (x := 6 * a) (y := 11 * b) (by omega) (by omega)
      have c1 := quad_skal 11 b
      have c2 := quad_skal 6 a
      omega
  omega

/-- Der Abstieg. Ist 11b² − 3a² = 8 mit b > 0, so macht ein Schritt der Abbildung b kleiner,
    solange b mindestens 3 ist; am Ende steht (±1, 1). -/
theorem Abstieg : ∀ (n : Nat) (a b : Int), 0 < b → b ≤ (n : Int) →
    11 * (b * b) - 3 * (a * a) = 8 → Bahn a b ∨ Bahn (-a) b := by
  intro n
  induction n with
  | zero => intro a b h1 h2; omega
  | succ n ih =>
    intro a b hb hn h
    by_cases hk : b ≤ 2
    · obtain ⟨rfl, rfl | rfl⟩ := Abstieg_klein a b hb hk h
      · exact Or.inl Bahn.start
      · exact Or.inr Bahn.start
    · by_cases ha : 0 < a
      · have u := Abstieg_Schritt a b (by omega) ha h
        have e := Schritt_zurueck a b
        rcases ih (23 * a - 44 * b) (-12 * a + 23 * b) (by omega) (by omega) (by omega) with r | r
        · exact Or.inl (Bahn_gleich (.vor r) (by omega) (by omega))
        · exact Or.inr (Bahn_gleich (.zurueck r) (by omega) (by omega))
      · by_cases ha0 : a = 0
        · subst ha0; omega
        · have u := Abstieg_Schritt (-a) b (by omega) (by omega)
            (by rw [Int.neg_mul_neg]; exact h)
          have e := Schritt_vor a b
          rcases ih (23 * a + 44 * b) (12 * a + 23 * b) (by omega) (by omega) (by omega) with r | r
          · exact Or.inl (Bahn_gleich (.zurueck r) (by omega) (by omega))
          · exact Or.inr (Bahn_gleich (.vor r) (by omega) (by omega))

/-- Derselbe Abstieg mit einer Schranke: Bis b = 1608 gibt es nur b = 1, 11, 35 und 505. -/
theorem Abstieg_Schranke : ∀ (n : Nat) (a b : Int), 0 < b → b ≤ (n : Int) → b ≤ 1608 →
    11 * (b * b) - 3 * (a * a) = 8 →
    (b = 1 ∧ (a = 1 ∨ a = -1)) ∨ (b = 11 ∧ (a = 21 ∨ a = -21)) ∨
    (b = 35 ∧ (a = 67 ∨ a = -67)) ∨ (b = 505 ∧ (a = 967 ∨ a = -967)) := by
  intro n
  induction n with
  | zero => intro a b h1 h2; omega
  | succ n ih =>
    intro a b hb hn hs h
    by_cases hk : b ≤ 2
    · have := Abstieg_klein a b hb hk h
      omega
    · by_cases ha : 0 < a
      · have u := Abstieg_Schritt a b (by omega) ha h
        have e := Schritt_zurueck a b
        have r := ih (23 * a - 44 * b) (-12 * a + 23 * b) (by omega) (by omega) (by omega)
          (by omega)
        rcases r with ⟨r1, r2 | r2⟩ | ⟨r1, r2 | r2⟩ | ⟨r1, r2 | r2⟩ | ⟨r1, r2 | r2⟩ <;> omega
      · by_cases ha0 : a = 0
        · subst ha0; omega
        · have u := Abstieg_Schritt (-a) b (by omega) (by omega)
            (by rw [Int.neg_mul_neg]; exact h)
          have e := Schritt_vor a b
          have r := ih (23 * a + 44 * b) (12 * a + 23 * b) (by omega) (by omega) (by omega)
            (by omega)
          rcases r with ⟨r1, r2 | r2⟩ | ⟨r1, r2 | r2⟩ | ⟨r1, r2 | r2⟩ | ⟨r1, r2 | r2⟩ <;> omega

/-- Satz 1, Beweis: Bis |a| ≤ 3000 sind die ganzzahligen Felder der Stärke 1 mit b > 0 genau
    (−1, 1), (21, 11), (−67, 35) und (967, 505). -/
theorem Satz1_bis_3000 (a b : Int) (h : 11 * (b * b) - 3 * (a * a) = 8) (hg : (a + b) % 4 = 0)
    (hb : 0 < b) (ha : -3000 ≤ a ∧ a ≤ 3000) :
    (a = -1 ∧ b = 1) ∨ (a = 21 ∧ b = 11) ∨ (a = -67 ∧ b = 35) ∨ (a = 967 ∧ b = 505) := by
  have hq : a * a ≤ 3000 * 3000 := by
    by_cases h0 : 0 ≤ a
    · exact quad_le h0 ha.2
    · have := quad_le (x := -a) (y := 3000) (by omega) (by omega)
      rw [Int.neg_mul_neg] at this
      exact this
  have hs : b ≤ 1608 := by
    by_cases g : b ≤ 1608
    · exact g
    · have := quad_le (x := 1609) (y := b) (by omega) (by omega)
      omega
  have r := Abstieg_Schranke b.toNat a b hb (by omega) hs h
  omega

/-- Satz 1: Jede Lösung von 11b² − 3a² = 8 in ganzen Zahlen mit b > 0 entsteht aus (−1, 1) oder aus
    (1, 1) durch Wiederholen der Abbildung. -/
theorem Satz1_Abstieg (a b : Int) (hb : 0 < b) (h : 11 * (b * b) - 3 * (a * a) = 8) :
    Bahn a b ∨ Bahn (-a) b :=
  Abstieg b.toNat a b hb (by omega) h

/-- Satz 1: Alle ganzzahligen Felder der Stärke 1 (a + b durch vier teilbar) entstehen aus
    F_θ mit (a, b) = (−1, 1) durch die Abbildung, bis auf das Vorzeichen. -/
theorem Satz1_eine_Klasse (a b : Int) (h : 11 * (b * b) - 3 * (a * a) = 8)
    (hg : (a + b) % 4 = 0) : Bahn a b ∨ Bahn (-a) (-b) := by
  have nicht : ∀ a b : Int, 11 * (b * b) - 3 * (a * a) = 8 → (a + b) % 4 = 0 →
      ¬ Bahn (-a) b := by
    intro a b h hg r
    have r2 := (Bahn_Loesung r).2
    obtain ⟨k, hk⟩ : ∃ k, a = 2 * k := ⟨a / 2, by omega⟩
    obtain ⟨l, hl⟩ : ∃ l, b = 2 * l := ⟨b / 2, by omega⟩
    subst hk; subst hl
    have c1 : (2 * l) * (2 * l) = 4 * (l * l) := by grind +ring
    have c2 : (2 * k) * (2 * k) = 4 * (k * k) := by grind +ring
    have m1 := quadrat_mod4 l
    have m2 := quadrat_mod4 k
    omega
  by_cases hb : 0 < b
  · rcases Satz1_Abstieg a b hb h with r | r
    · exact Or.inl r
    · exact absurd r (nicht a b h hg)
  · by_cases hb0 : b = 0
    · subst hb0
      have := Dok431Torus.quadrat a
      omega
    · have h' : 11 * (-b * -b) - 3 * (-a * -a) = 8 := by rw [Int.neg_mul_neg, Int.neg_mul_neg]; exact h
      rcases Satz1_Abstieg (-a) (-b) (by omega) h' with r | r
      · exact Or.inr r
      · exact absurd r (nicht (-a) (-b) h' (by omega))

/-- Die Einträge des Felds in rechtwinkligen Koordinaten, mit vier malgenommen. -/
def eintrag (a b : Int) (u v : V) : Int :=
  a * dot u (ham ⟨0, 1, 1, 1⟩ v) + b * dot u (ham v ⟨0, 3, 1, 1⟩)

/-- Summe der Quadrate der sechs Einträge (mal 16). Die Summe der Quadrate der Feldstärken über
    den Torus ist das Zellvolumen 2 mal diese Summe durch 16. -/
def qsum (a b : Int) : Int :=
  eintrag a b e0 e1 * eintrag a b e0 e1 + eintrag a b e0 e2 * eintrag a b e0 e2 +
  eintrag a b e0 e3 * eintrag a b e0 e3 + eintrag a b e1 e2 * eintrag a b e1 e2 +
  eintrag a b e1 e3 * eintrag a b e1 e3 + eintrag a b e2 e3 * eintrag a b e2 e3

/-- Die Summe der Quadrate ist (3a² + 11b²)/4, hier als qsum = 2(3a² + 11b²), für alle a und b.
    Für (−1, 1) ist sie 3,5 und für (21, 11) ist sie 663,5. -/
theorem Quadratsumme (a b : Int) : qsum a b = 2 * (3 * (a * a) + 11 * (b * b)) := by
  simp only [qsum, eintrag, dot, ham, e0, e1, e2, e3]; grind +ring

theorem feld_eintrag (a b : Int) (x y : V) : feld a b x y = eintrag a b (ort x) (ort y) := rfl

theorem Quadratsumme_Werte : 2 * qsum (-1) 1 = 8 * 7 ∧ 2 * qsum 21 11 = 8 * 1327 := by
  rw [Quadratsumme, Quadratsumme]; decide

/-- Satz 1, letzte Aussage: Unter allen Lösungen der Stärke 1 hat (−1, 1) die kleinste Summe der
    Quadrate, und unter den ganzzahligen Feldern nur (−1, 1) und sein Negatives. -/
theorem Satz1_kleinste_Summe (a b : Int) (h : 11 * (b * b) - 3 * (a * a) = 8) :
    qsum (-1) 1 ≤ qsum a b ∧
    (qsum a b = qsum (-1) 1 → (a + b) % 4 = 0 → (a = -1 ∧ b = 1) ∨ (a = 1 ∧ b = -1)) := by
  rw [Quadratsumme, Quadratsumme]
  have qa := Dok431Torus.quadrat a
  have qb := Dok431Torus.quadrat b
  have ha : a * a ≠ 0 := by omega
  refine ⟨by omega, ?_⟩
  intro hq hg
  have ka := Dok431Torus.klein a 1 (by omega) (by omega)
  have kb := Dok431Torus.klein b 1 (by omega) (by omega)
  have ha3 : a = -1 ∨ a = 0 ∨ a = 1 := by omega
  have hb3 : b = -1 ∨ b = 0 ∨ b = 1 := by omega
  rcases ha3 with rfl | rfl | rfl <;> rcases hb3 with rfl | rfl | rfl <;> omega

/-- Auf dem großen Gitter (1 − A)·D4 vom neunfachen Volumen ist jedes Feld der Schar dreimal so
    groß; die Stärke, eine Pfaffsche, wird also neunmal so groß: 9 = 3 Farben mal 3 Kopien. -/
theorem grosses_Gitter (a b : Int) (x y : V) :
    feld a b (x.sub (Af x)) (y.sub (Af y)) = 3 * feld a b x y ∧
    staerke ⟨3 * Fth.f01, 3 * Fth.f02, 3 * Fth.f03, 3 * Fth.f12, 3 * Fth.f13, 3 * Fth.f23⟩ = 9 := by
  refine ⟨?_, by decide⟩
  simp only [feld, EL_Form, ER_Form, form, FLs, FRs, Af, V.sub]; grind +ring

/-! ## Satz 2: Ladungen (die Zahl der Zustände = Ladung² · Stärke ist Voraussetzung) -/

/-- 3X für X = a·B + b·L + c·2T₃R, für das linke Quarkpaar, u, d, das linke Leptonenpaar und e
    (die rechten als Gegenstücke gezählt). -/
def lad (a b c : Int) : List Int := [a, -(a + 3 * c), -(a - 3 * c), 3 * b, -(3 * b - 3 * c)]

/-- Mit den Hyperladungen 3Y = 1, −4, 2, −3, 6 und der Stärke 1 wären es 1, 16, 4, 9 und 36
    Zustände. -/
theorem Satz2_Hyperladung :
    lad 1 (-1) 1 = [1, -4, 2, -3, 6] ∧ (lad 1 (-1) 1).map (fun n => n * n * 1) = [1, 16, 4, 9, 36] := by
  decide

/-- Satz 2: Gleich viele Zustände gibt es genau dann, wenn der Betrag der Ladung gleich ist. -/
theorem Satz2_gleicher_Betrag (c1 c2 s : Int) (hs : s ≠ 0) :
    c1 * c1 * s = c2 * c2 * s ↔ (c1 = c2 ∨ c1 = -c2) := by
  constructor
  · intro h
    have h1 : c1 * c1 = c2 * c2 := Int.eq_of_mul_eq_mul_right hs h
    have h2 : (c1 - c2) * (c1 + c2) = 0 := by
      have : (c1 - c2) * (c1 + c2) = c1 * c1 - c2 * c2 := by grind +ring
      omega
    rcases Int.mul_eq_zero.mp h2 with h3 | h3
    · exact Or.inl (by omega)
    · exact Or.inr (by omega)
  · rintro (rfl | rfl)
    · rfl
    · rw [Int.neg_mul_neg]

/-- Satz 2: Haben Quarks die Ladung +1, die Leptonen den Betrag 1 und ist das Higgs-Feld ungeladen
    (Quarkpaar mit u, Quarkpaar mit d, Leptonenpaar mit e geben zusammen null), so bleiben genau
    zwei Ladungen: 3B + L und 3B − L. -/
theorem Satz2_nur_zwei (q u d l e : Int) (hq : q = 1) (hl : l * l = 1)
    (hu : q + u = 0) (hd : q + d = 0) (he : l + e = 0) :
    [q, u, d, l, e] = [1, -1, -1, 1, -1] ∨ [q, u, d, l, e] = [1, -1, -1, -1, 1] := by
  have k := Dok431Torus.klein l 1 (by omega) (by omega)
  have h3 : l = -1 ∨ l = 0 ∨ l = 1 := by omega
  subst hq
  obtain rfl : u = -1 := by omega
  obtain rfl : d = -1 := by omega
  rcases h3 with rfl | rfl | rfl
  · obtain rfl : e = 1 := by omega
    exact Or.inr rfl
  · omega
  · obtain rfl : e = -1 := by omega
    exact Or.inl rfl

/-- Satz 2: Mit der linken Drehung bleibt je Generation der Rest 3q + l (drei Farben mal Quarkpaar
    plus Leptonenpaar): 4 bei 3B + L und 2 bei 3B − L. -/
theorem Satz2_Reste : 3 * 1 + 1 = (4 : Int) ∧ 3 * 1 + (-1) = (2 : Int) := by decide

/-- Satz 2: Verschwindet der Rest, 3q + l = 0, so ist l² = 9q²: Leptonenpaare hätten neunmal so
    viele Zustände wie Quarkpaare. Bei gleichem Betrag bleibt nur q = 0. Keine Ladung mit überall
    gleichem Betrag verträgt sich also mit der linken Drehung. -/
theorem Satz2_linke_Drehung (q l : Int) (h : 3 * q + l = 0) :
    l * l = 9 * (q * q) ∧ (l * l = q * q → q = 0) := by
  have hl : l = -3 * q := by omega
  subst hl
  have e : (-3 * q) * (-3 * q) = 9 * (q * q) := by grind +ring
  refine ⟨e, ?_⟩
  intro h2
  have h3 : q * q = 0 := by omega
  rcases Int.mul_eq_zero.mp h3 with h4 | h4 <;> exact h4

/-! ## Die gemeinsame Ladung C = 3B + s·L mit s = ±1 -/

/-- C aus dem Dreifachen der Baryonenzahl und der Leptonenzahl; s = +1 ist 3B + L, s = −1 ist
    3B − L. -/
def C (s B3 L : Int) : Int := B3 + s * L

/-- Der Majorana-Term zweier Neutrinos hat C = ±2 und geht nicht auf. -/
theorem Majorana (s : Int) (hs : s = 1 ∨ s = -1) :
    (C s 0 (-1) + C s 0 (-1) = 2 ∨ C s 0 (-1) + C s 0 (-1) = -2) ∧
    C s 0 (-1) + C s 0 (-1) ≠ 0 := by
  rcases hs with rfl | rfl <;> decide

/-- Proton (3B = 3) nach Positron (L = −1) und Pion: C ändert sich um −4 bei 3B + L und um −2 bei
    3B − L. -/
theorem Protonzerfall :
    (C 1 0 (-1) + C 1 0 0) - C 1 3 0 = -4 ∧ (C (-1) 0 (-1) + C (-1) 0 0) - C (-1) 3 0 = -2 := by
  decide

/-- Linkes Quarkpaar und Antiquark, linkes Leptonenpaar und Antilepton: zusammen C = 0, bei beiden
    Vorzeichen. Das Higgs-Feld bleibt ungeladen. -/
theorem Higgs_ungeladen (s : Int) : C s 1 0 + C s (-1) 0 = 0 ∧ C s 0 1 + C s 0 (-1) = 0 := by
  simp only [C]; constructor <;> omega

/-- Ein Vakuumfeld mit C = 0 und B − L ≠ 0 braucht Baryonenzahl: |B − L| ist mindestens 2 bei
    3B − L und mindestens 4 bei 3B + L. -/
theorem zweites_Vakuumfeld (B L : Int) (h : B - L ≠ 0) :
    (C (-1) (3 * B) L = 0 → B ≠ 0 ∧ (2 ≤ B - L ∨ B - L ≤ -2)) ∧
    (C 1 (3 * B) L = 0 → B ≠ 0 ∧ (4 ≤ B - L ∨ B - L ≤ -4)) := by
  simp only [C]; constructor <;> intro h1 <;> omega

/-! ## Satz 3: drei Zustände reihum -/

/-- a + bω mit ω² = −1 − ω. -/
structure Eis where
  re : Int
  om : Int
deriving DecidableEq

def Eis.mul (x y : Eis) : Eis :=
  ⟨x.re * y.re - x.om * y.om, x.re * y.om + x.om * y.re - x.om * y.om⟩
def Eis.add (x y : Eis) : Eis := ⟨x.re + y.re, x.om + y.om⟩

/-- Drei Zustände mit Vorfaktoren aus ℤ[ω]. -/
structure Drei where
  x : Eis
  y : Eis
  z : Eis

/-- Die Abbildung führt den ersten Zustand in den zweiten, den zweiten in den dritten und den
    dritten in den ersten. -/
def reihum (v : Drei) : Drei := ⟨v.z, v.x, v.y⟩
def Drei.mal (c : Eis) (v : Drei) : Drei := ⟨c.mul v.x, c.mul v.y, c.mul v.z⟩
def Drei.add (v w : Drei) : Drei := ⟨v.x.add w.x, v.y.add w.y, v.z.add w.z⟩

def w0 : Eis := ⟨1, 0⟩
def w1 : Eis := ⟨0, 1⟩
def w2 : Eis := ⟨-1, -1⟩
/-- Die Richtung zur Phase φ: (1, φ², φ). -/
def r0 : Drei := ⟨w0, w0, w0⟩
def r1 : Drei := ⟨w0, w2, w1⟩
def r2 : Drei := ⟨w0, w1, w2⟩

theorem Drei_ext {v w : Drei} (h1 : v.x.re = w.x.re) (h2 : v.x.om = w.x.om) (h3 : v.y.re = w.y.re)
    (h4 : v.y.om = w.y.om) (h5 : v.z.re = w.z.re) (h6 : v.z.om = w.z.om) : v = w := by
  obtain ⟨⟨_, _⟩, ⟨_, _⟩, ⟨_, _⟩⟩ := v
  obtain ⟨⟨_, _⟩, ⟨_, _⟩, ⟨_, _⟩⟩ := w
  simp_all

theorem Drei_teile {v w : Drei} (h : v = w) :
    v.x.re = w.x.re ∧ v.x.om = w.x.om ∧ v.y.re = w.y.re ∧ v.y.om = w.y.om ∧ v.z.re = w.z.re ∧
      v.z.om = w.z.om := by
  subst h; exact ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- Satz 3, Beweis: Führt eine Abbildung der Ordnung drei drei Zustände reihum, so gehört zu jeder
    der drei Phasen 1, ω, ω² genau eine Richtung: Die Zustände mit der Phase φ sind genau die
    Vielfachen von (1, φ², φ). -/
theorem Satz3_jede_Phase_einmal (v : Drei) :
    (reihum v = Drei.mal w0 v ↔ v = Drei.mal v.x r0) ∧
    (reihum v = Drei.mal w1 v ↔ v = Drei.mal v.x r1) ∧
    (reihum v = Drei.mal w2 v ↔ v = Drei.mal v.x r2) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩ <;> intro h <;> have t := Drei_teile h <;>
    simp only [reihum, Drei.mal, Eis.mul, w0, w1, w2, r0, r1, r2] at t <;>
    apply Drei_ext <;> simp only [reihum, Drei.mal, Eis.mul, w0, w1, w2, r0, r1, r2] <;> omega

/-- Die drei Richtungen erschöpfen alles: Das Dreifache jedes Zustands ist eine Summe aus den
    dreien, mit den Vorfaktoren x + y + z, x + ωy + ω²z und x + ω²y + ωz. -/
theorem Satz3_erschoepfend (v : Drei) :
    Drei.mal ⟨3, 0⟩ v =
      ((Drei.mal ((v.x.add v.y).add v.z) r0).add
        (Drei.mal ((v.x.add (w1.mul v.y)).add (w2.mul v.z)) r1)).add
        (Drei.mal ((v.x.add (w2.mul v.y)).add (w1.mul v.z)) r2) := by
  apply Drei_ext <;> simp only [Drei.mal, Drei.add, Eis.mul, Eis.add, w0, w1, w2, r0, r1, r2] <;>
    omega

/-- Die drei Richtungen sind unabhängig: Eine Summe aus ihnen ist nur null, wenn alle drei
    Vorfaktoren null sind. Zusammen: jede Phase kommt genau einmal vor. -/
theorem Satz3_unabhaengig (c0 c1 c2 : Eis)
    (h : ((Drei.mal c0 r0).add (Drei.mal c1 r1)).add (Drei.mal c2 r2) = ⟨⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩⟩) :
    c0 = ⟨0, 0⟩ ∧ c1 = ⟨0, 0⟩ ∧ c2 = ⟨0, 0⟩ := by
  have t := Drei_teile h
  obtain ⟨a0, b0⟩ := c0
  obtain ⟨a1, b1⟩ := c1
  obtain ⟨a2, b2⟩ := c2
  simp only [Drei.mal, Drei.add, Eis.mul, Eis.add, w0, w1, w2, r0, r1, r2] at t
  simp only [Eis.mk.injEq]
  omega

/-! ## Sätze 4 und 5, allgemein: für jede abelsche Gruppe mit einer additiven Abbildung A

  T ist der Torus (oder irgendeine abelsche Gruppe), pl das Zusammenzählen, o die Null. Von A wird
  nur gebraucht, dass es additiv ist und A² + A + 1 = 0 erfüllt. Abziehen kommt nicht vor:
  „Av − v = p“ steht als Av = v + p und „Av − v = −p“ als Av + p = v. -/

/-- Satz 3: Jeder Fixpunkt der Dreiheit ist ein Drittelpunkt, 3f = 0. -/
theorem Fixpunkt_ist_Drittel {T : Type} (pl : T → T → T) (o : T) (A : T → T)
    (hA3 : ∀ x, pl (pl (A (A x)) (A x)) x = o) (f : T) (hf : A f = f) : pl (pl f f) f = o := by
  have h := hA3 f
  rw [hf, hf] at h
  exact h

/-- Satz 4, Beweis: Führen Dreiheit und Verschiebung um p dieselben Lagen, Av = v ± p, mit einem
    Punkt p, den die Dreiheit fest lässt, so ist 3v = 0: Das Zentrum ist ein Drittelpunkt. -/
theorem Satz4_b_Drittel {T : Type} (pl : T → T → T) (o : T)
    (ass : ∀ x y z, pl (pl x y) z = pl x (pl y z)) (kom : ∀ x y, pl x y = pl y x)
    (null : ∀ x, pl o x = x)
    (A : T → T) (hA : ∀ x y, A (pl x y) = pl (A x) (A y))
    (hA3 : ∀ x, pl (pl (A (A x)) (A x)) x = o)
    (p v : T) (hp : A p = p)
    (h : A v = pl v p ∨ pl (A v) p = v) : pl (pl v v) v = o := by
  haveI : Std.Associative pl := ⟨ass⟩
  haveI : Std.Commutative pl := ⟨kom⟩
  have hp3 := Fixpunkt_ist_Drittel pl o A hA3 p hp
  have h3 := hA3 v
  rcases h with h | h
  · have h2 : A (A v) = pl (pl v p) p := by rw [h, hA, hp, h]
    rw [h2, h] at h3
    have e : pl (pl (pl (pl v p) p) (pl v p)) v = pl (pl (pl p p) p) (pl (pl v v) v) := by ac_rfl
    rw [e, hp3, null] at h3
    exact h3
  · have h2 : A v = pl (A (A v)) p := by
      have := congrArg A h
      rw [hA, hp] at this
      exact this.symm
    have e1 : pl (pl v v) v = pl (pl (pl (A v) p) (pl (A v) p)) v := by rw [h]
    have e2 : pl (pl (pl (A v) p) (pl (A v) p)) v =
        pl (pl (pl (pl (A (A v)) p) p) (pl (A v) p)) v := by rw [← h2]
    have e3 : pl (pl (pl (pl (A (A v)) p) p) (pl (A v) p)) v =
        pl (pl (pl p p) p) (pl (pl (A (A v)) (A v)) v) := by ac_rfl
    rw [e1, e2, e3, hp3, h3, null]

/-- Satz 4 (b), letzter Satz: Der Tausch (v wird −v) führt eine Lage mit Av = v + p in eine der
    Gegenrichtung über, A(−v) = (−v) − p. -/
theorem Satz4_b_Tausch {T : Type} (pl : T → T → T) (o : T)
    (ass : ∀ x y z, pl (pl x y) z = pl x (pl y z)) (kom : ∀ x y, pl x y = pl y x)
    (null : ∀ x, pl o x = x)
    (A : T → T) (hA : ∀ x y, A (pl x y) = pl (A x) (A y)) (hA0 : A o = o)
    (p v w : T) (hw : pl v w = o) (h : A v = pl v p) : pl (A w) p = w := by
  haveI : Std.Associative pl := ⟨ass⟩
  haveI : Std.Commutative pl := ⟨kom⟩
  have h1 : pl (A v) (A w) = o := by rw [← hA, hw, hA0]
  rw [h] at h1
  have e : pl (A w) p = pl (pl v w) (pl (A w) p) := by rw [hw, null]
  have e2 : pl (pl v w) (pl (A w) p) = pl (pl (pl v p) (A w)) w := by ac_rfl
  rw [e, e2, h1, null]

/-- Satz 4 (c): Keine Lage, die die Dreiheit bewegt, achtet beides. Achtet sie den Tausch, 2v = 0,
    und ist Av = v ± p mit 3p = 0, so ist p = 0: Die Dreiheit lässt die Lage dann fest. Das gilt
    für jeden Punkt des Torus, nicht nur für Sechstelpunkte. -/
theorem Satz4_c {T : Type} (pl : T → T → T) (o : T)
    (ass : ∀ x y z, pl (pl x y) z = pl x (pl y z)) (kom : ∀ x y, pl x y = pl y x)
    (null : ∀ x, pl o x = x)
    (A : T → T) (hA : ∀ x y, A (pl x y) = pl (A x) (A y)) (hA0 : A o = o)
    (p v : T) (hv : pl v v = o) (hp : pl (pl p p) p = o)
    (h : A v = pl v p ∨ pl (A v) p = v) : p = o := by
  haveI : Std.Associative pl := ⟨ass⟩
  haveI : Std.Commutative pl := ⟨kom⟩
  have hpp : pl p p = o := by
    rcases h with h | h
    · have h1 : pl (pl v p) (pl v p) = o := by rw [← h, ← hA, hv, hA0]
      have e : pl (pl v p) (pl v p) = pl (pl v v) (pl p p) := by ac_rfl
      rw [e, hv, null] at h1
      exact h1
    · have h1 : pl (pl (A v) p) (pl (A v) p) = o := by rw [h, hv]
      have e : pl (pl (A v) p) (pl (A v) p) = pl (pl (A v) (A v)) (pl p p) := by ac_rfl
      rw [e, ← hA, hv, hA0, null] at h1
      exact h1
  rw [hpp, null] at hp
  exact hp

/-- Satz 5: Die Dreiheit führt die Lagen v + f, f Fixpunkt, genau dann in sich, wenn 3v = 0 ist,
    für jeden Punkt v des Torus. -/
theorem Satz5_allgemein {T : Type} (pl : T → T → T) (o : T)
    (ass : ∀ x y z, pl (pl x y) z = pl x (pl y z)) (kom : ∀ x y, pl x y = pl y x)
    (null : ∀ x, pl o x = x)
    (A : T → T) (hA : ∀ x y, A (pl x y) = pl (A x) (A y)) (hA0 : A o = o)
    (hA3 : ∀ x, pl (pl (A (A x)) (A x)) x = o)
    (v : T) :
    (∀ f, A f = f → ∃ g, A g = g ∧ A (pl v f) = pl v g) ↔ pl (pl v v) v = o := by
  haveI : Std.Associative pl := ⟨ass⟩
  haveI : Std.Commutative pl := ⟨kom⟩
  have null' : ∀ x, pl x o = x := fun x => by rw [kom, null]
  constructor
  · intro h
    obtain ⟨g, hg, h1⟩ := h o hA0
    rw [null'] at h1
    exact Satz4_b_Drittel pl o ass kom null A hA hA3 g v hg (Or.inl h1)
  · intro h3 f hf
    have hv := hA3 v
    refine ⟨pl (pl (A v) (pl v v)) f, ?_, ?_⟩
    · rw [hA, hA, hA, hf]
      have e1 : pl (pl (A (A v)) (pl (A v) (A v))) f =
          pl (pl (pl (A (A v)) (pl (A v) (A v))) f) (pl (pl v v) v) := by rw [h3, null']
      have e2 : pl (pl (pl (A (A v)) (pl (A v) (A v))) f) (pl (pl v v) v) =
          pl (pl (pl (A (A v)) (A v)) v) (pl (pl (A v) (pl v v)) f) := by ac_rfl
      rw [e1, e2, hv, null]
    · rw [hA]
      have e1 : pl v (pl (pl (A v) (pl v v)) f) = pl (pl (pl v v) v) (pl (A v) f) := by ac_rfl
      rw [e1, h3, null, hf]


/-- Dreimal die Dreiheit ist nichts: A³ = 1 folgt aus A² + A + 1 = 0. -/
theorem Dreiheit_hoch_drei {T : Type} (pl : T → T → T) (o : T)
    (ass : ∀ x y z, pl (pl x y) z = pl x (pl y z)) (kom : ∀ x y, pl x y = pl y x)
    (null : ∀ x, pl o x = x) (A : T → T)
    (hA3 : ∀ x, pl (pl (A (A x)) (A x)) x = o) (x : T) : A (A (A x)) = x := by
  haveI : Std.Associative pl := ⟨ass⟩
  haveI : Std.Commutative pl := ⟨kom⟩
  have h1 := hA3 (A x)
  have h2 := hA3 x
  have e : pl (pl (pl (A (A x)) (A x)) x) (A (A (A x))) =
      pl (pl (pl (A (A (A x))) (A (A x))) (A x)) x := by ac_rfl
  rw [h2, null, h1, null] at e
  exact e

/-- Hilfssatz: Ist Au + f = u + g mit Fixpunkten f und g, so ist 3u = 0. -/
theorem Nebenklasse_Drittel {T : Type} (pl : T → T → T) (o : T)
    (ass : ∀ x y z, pl (pl x y) z = pl x (pl y z)) (kom : ∀ x y, pl x y = pl y x)
    (null : ∀ x, pl o x = x)
    (A : T → T) (hA : ∀ x y, A (pl x y) = pl (A x) (A y))
    (hA3 : ∀ x, pl (pl (A (A x)) (A x)) x = o)
    (u f g : T) (hf : A f = f) (hg : A g = g) (h : pl (A u) f = pl u g) :
    pl (pl u u) u = o := by
  haveI : Std.Associative pl := ⟨ass⟩
  haveI : Std.Commutative pl := ⟨kom⟩
  have null' : ∀ x, pl x o = x := fun x => by rw [kom, null]
  have hf3 := Fixpunkt_ist_Drittel pl o A hA3 f hf
  have hg3 := Fixpunkt_ist_Drittel pl o A hA3 g hg
  have a1 : pl (A (A u)) f = pl (A u) g := by
    have := congrArg A h
    rw [hA, hf, hA, hg] at this
    exact this
  have e1 : pl (pl u u) u = pl (pl (pl (pl u g) g) (pl u g)) u := by
    have : pl (pl (pl (pl u g) g) (pl u g)) u = pl (pl (pl u u) u) (pl (pl g g) g) := by ac_rfl
    rw [this, hg3, null']
  have e2 : pl (pl (pl (pl u g) g) (pl u g)) u = pl (pl (pl (pl (A u) f) g) (pl (A u) f)) u := by
    rw [h]
  have e3 : pl (pl (pl (pl (A u) f) g) (pl (A u) f)) u =
      pl (pl (pl (pl (A u) g) f) (pl (A u) f)) u := by ac_rfl
  have e4 : pl (pl (pl (pl (A u) g) f) (pl (A u) f)) u =
      pl (pl (pl (pl (A (A u)) f) f) (pl (A u) f)) u := by rw [a1]
  have e5 : pl (pl (pl (pl (A (A u)) f) f) (pl (A u) f)) u =
      pl (pl (pl (A (A u)) (A u)) u) (pl (pl f f) f) := by ac_rfl
  rw [e1, e2, e3, e4, e5, hA3 u, hf3, null]

/-- Satz 5, Beweis: Ist das Zentrum kein Drittelpunkt, so gibt die Dreiheit dreimal neun
    verschiedene Lagen. Genauer, für jeden Punkt v des Torus: Haben zwei der drei Mengen v + f,
    Av + f, A²v + f (f Fixpunkt) eine Lage gemeinsam, so ist 3v = 0. Mit neun Fixpunkten sind es
    sonst also 27 Lagen. -/
theorem Satz5_dreimal_neun {T : Type} (pl : T → T → T) (o : T)
    (ass : ∀ x y z, pl (pl x y) z = pl x (pl y z)) (kom : ∀ x y, pl x y = pl y x)
    (null : ∀ x, pl o x = x)
    (A : T → T) (hA : ∀ x y, A (pl x y) = pl (A x) (A y)) (hA0 : A o = o)
    (hA3 : ∀ x, pl (pl (A (A x)) (A x)) x = o)
    (v f g : T) (hf : A f = f) (hg : A g = g)
    (h : pl (A v) f = pl v g ∨ pl (A (A v)) f = pl (A v) g ∨ pl (A (A v)) f = pl v g) :
    pl (pl v v) v = o := by
  have hoch := Dreiheit_hoch_drei pl o ass kom null A hA3
  have drei : ∀ x, A (pl (pl x x) x) = pl (pl (A x) (A x)) (A x) := fun x => by rw [hA, hA]
  rcases h with h | h | h
  · exact Nebenklasse_Drittel pl o ass kom null A hA hA3 v f g hf hg h
  · have h3 := Nebenklasse_Drittel pl o ass kom null A hA hA3 (A v) f g hf hg h
    rw [← drei] at h3
    have h4 := congrArg (fun x => A (A x)) h3
    simp only [hoch, hA0] at h4
    exact h4
  · have h' : pl (A (A (A v))) g = pl (A (A v)) f := by rw [hoch]; exact h.symm
    have h3 := Nebenklasse_Drittel pl o ass kom null A hA hA3 (A (A v)) g f hg hf h'
    rw [← drei, ← drei] at h3
    have h4 := congrArg A h3
    rw [hoch, hA0] at h4
    exact h4

/-- Satz 5, Beweis: (A − 1)² = −3A auf dem Gitter. -/
theorem Satz5_Quadrat (x : V) :
    (Af ((Af x).sub x)).sub ((Af x).sub x) = vielf (-3) (Af x) := by
  apply V_ext <;> simp only [Af, V.sub, vielf] <;> omega

/-! ## Sätze 4 und 5, gezählt: Punkte n/N des Torus -/

/-- Der Punkt n/N in Gitterkoordinaten, n mit Einträgen von 0 bis N − 1. -/
structure Pt where
  a : Nat
  b : Nat
  c : Nat
  d : Nat
deriving DecidableEq

def alle (N : Nat) : List Pt :=
  (List.range N).flatMap fun a => (List.range N).flatMap fun b =>
    (List.range N).flatMap fun c => (List.range N).map fun d => ⟨a, b, c, d⟩
/-- Dreiheit, Takt, Zusammenzählen, Tausch und Vielfaches auf den Punkten mit Nenner N. -/
def Am (N : Nat) (x : Pt) : Pt :=
  ⟨(N - x.b) % N, (x.a + (N - x.b)) % N, (N - x.d) % N, (x.c + (N - x.d)) % N⟩
def Hm (N : Nat) (x : Pt) : Pt :=
  ⟨3 * (N - x.c) % N, 3 * (N - x.d) % N, (x.a + x.c) % N, (x.b + x.d) % N⟩
def plus (N : Nat) (x y : Pt) : Pt :=
  ⟨(x.a + y.a) % N, (x.b + y.b) % N, (x.c + y.c) % N, (x.d + y.d) % N⟩
def gegen (N : Nat) (x : Pt) : Pt := ⟨(N - x.a) % N, (N - x.b) % N, (N - x.c) % N, (N - x.d) % N⟩
def mal (k N : Nat) (x : Pt) : Pt := ⟨k * x.a % N, k * x.b % N, k * x.c % N, k * x.d % N⟩
def code (N : Nat) (x : Pt) : Nat := ((x.a * N + x.b) * N + x.c) * N + x.d
/-- Der erste der drei Punkte v, Av, A²v in der Reihenfolge der Aufzählung. Unter den Punkten, die
    die Dreiheit bewegt, zählt er die Dreiergruppen. -/
def erster (N : Nat) (x : Pt) : Bool :=
  Nat.ble (code N x) (code N (Am N x)) && Nat.ble (code N x) (code N (Am N (Am N x)))
/-- Der Rest eines Gittervektors beim Teilen durch N. -/
def rest (N : Int) (x : V) : Pt := ⟨(x.a % N).toNat, (x.b % N).toNat, (x.c % N).toNat, (x.d % N).toNat⟩

/-- Am und Hm sind Dreiheit und Takt, auf Reste übertragen (für die Nenner 2, 3 und 6). -/
theorem Reste_passen (x : V) :
    (rest 2 (Af x) = Am 2 (rest 2 x) ∧ rest 2 (Hf x) = Hm 2 (rest 2 x)) ∧
    (rest 3 (Af x) = Am 3 (rest 3 x) ∧ rest 3 (Hf x) = Hm 3 (rest 3 x)) ∧
    (rest 6 (Af x) = Am 6 (rest 6 x) ∧ rest 6 (Hf x) = Hm 6 (rest 6 x)) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩ <;>
    simp only [rest, Am, Hm, Af, Hf, Pt.mk.injEq] <;> omega

/-- Satz 4 (a): Es gibt 16 halbe Gitterpunkte. Einen lässt die Dreiheit fest, die übrigen 15 führt
    sie in fünf Dreiergruppen. -/
theorem Satz4_a :
    (alle 2).length = 16 ∧ ((alle 2).filter fun v => Am 2 v == v) = [⟨0, 0, 0, 0⟩] ∧
    ((alle 2).all fun v => Am 2 (Am 2 (Am 2 v)) == v) = true ∧
    ((alle 2).filter fun v => Am 2 v != v).length = 15 ∧
    ((alle 2).filter fun v => Am 2 v != v && erster 2 v).length = 5 := by
  decide +kernel

/-- Der Punkt p als Drittelpunkt; 0, p und −p sind genau die Drittelpunkte, die Dreiheit und Takt
    beide fest lassen. -/
def p3 : Pt := ⟨0, 0, 1, 2⟩
/-- Av = v + p (hin) und Av = v − p (her). -/
def hin (v : Pt) : Bool := Am 3 v == plus 3 v p3
def her (v : Pt) : Bool := Am 3 v == plus 3 v (gegen 3 p3)

/-- Satz 3: Unter den 81 Drittelpunkten lässt die Dreiheit genau neun fest, der Takt neun, beide
    zusammen genau 0, p und −p. Nach `Fixpunkt_ist_Drittel` sind das alle Fixpunkte. -/
theorem neun_Fixpunkte :
    (alle 3).length = 81 ∧ ((alle 3).filter fun v => Am 3 v == v).length = 9 ∧
    ((alle 3).filter fun v => Hm 3 v == v).length = 9 ∧
    ((alle 3).filter fun v => Am 3 v == v && Hm 3 v == v) = [⟨0, 0, 0, 0⟩, p3, gegen 3 p3] := by
  decide +kernel

/-- Satz 4 (b): Genau 18 Drittelpunkte erfüllen Av = v ± p, neun je Richtung; mit den neun
    Fixpunkten sind es 9 + 9 + 9 = 27. Die 18 bilden sechs Dreiergruppen, drei je Richtung, und
    der Tausch führt jede Lage in eine der Gegenrichtung über. -/
theorem Satz4_b :
    ((alle 3).filter hin).length = 9 ∧ ((alle 3).filter her).length = 9 ∧
    ((alle 3).filter fun v => hin v && her v).length = 0 ∧
    ((alle 3).filter fun v => hin v && erster 3 v).length = 3 ∧
    ((alle 3).filter fun v => her v && erster 3 v).length = 3 ∧
    ((alle 3).all fun v => !hin v || (hin (Am 3 v) && Am 3 v != v && her (gegen 3 v))) = true := by
  decide +kernel

/-- Satz 4 (d): Je Richtung lässt der Takt genau drei der neun Lagen fest, und diese drei sind eine
    Dreiergruppe der Dreiheit. Der Tausch führt die eine taktfeste Dreiergruppe in die andere über. -/
theorem Satz4_d :
    let fh := (alle 3).filter fun v => hin v && Hm 3 v == v
    let fr := (alle 3).filter fun v => her v && Hm 3 v == v
    fh.length = 3 ∧ fr.length = 3 ∧
    (fh.all fun v => fh.contains (Am 3 v) && fr.contains (gegen 3 v)) = true ∧
    (fr.all fun v => fr.contains (Am 3 v) && fh.contains (gegen 3 v)) = true ∧
    ((alle 3).filter fun v => hin v && erster 3 v && Hm 3 v == v).length = 1 ∧
    ((alle 3).filter fun v => her v && erster 3 v && Hm 3 v == v).length = 1 := by
  decide +kernel

/-- Die neun Fixpunkte der Dreiheit als Sechstelpunkte. -/
def fix6 : List Pt :=
  [⟨0, 0, 0, 0⟩, ⟨0, 0, 2, 4⟩, ⟨0, 0, 4, 2⟩, ⟨2, 4, 0, 0⟩, ⟨2, 4, 2, 4⟩, ⟨2, 4, 4, 2⟩,
   ⟨4, 2, 0, 0⟩, ⟨4, 2, 2, 4⟩, ⟨4, 2, 4, 2⟩]

def versch : List Nat → List Nat
  | [] => []
  | x :: xs => if xs.contains x then versch xs else x :: versch xs

/-- Alle Lagen, über die sich ein Quark verteilt: v, Av, A²v, jeweils um jeden der neun Fixpunkte
    verschoben, ohne Wiederholung. -/
def lagen (v : Pt) : List Nat :=
  versch (fix6.flatMap fun f =>
    [code 6 (plus 6 v f), code 6 (plus 6 (Am 6 v) f), code 6 (plus 6 (Am 6 (Am 6 v)) f)])

theorem fix6_stimmt : ((alle 6).filter fun v => Am 6 v == v) = fix6 := by decide +kernel

/-- Satz 5, ausgezählt über alle 1296 Sechstelpunkte: Av − v ist ein Fixpunkt genau für die 81
    Drittelpunkte. Für jeden der 15 halben Gitterpunkte außer 0 sind es 27 verschiedene Lagen, für
    jeden Drittelpunkt neun. Für die übrigen Sechstelpunkte folgen die 27 aus
    `Satz5_dreimal_neun`. -/
theorem Satz5_Sechstel :
    (alle 6).length = 1296 ∧
    ((alle 6).all fun v =>
      (Am 6 (plus 6 (Am 6 v) (gegen 6 v)) == plus 6 (Am 6 v) (gegen 6 v)) ==
        (mal 3 6 v == ⟨0, 0, 0, 0⟩)) = true ∧
    ((alle 6).filter fun v => mal 3 6 v == ⟨0, 0, 0, 0⟩).length = 81 ∧
    (((alle 2).filter fun v => v != ⟨0, 0, 0, 0⟩).map fun v => (lagen (mal 3 6 v)).length) =
      List.replicate 15 27 ∧
    ((alle 3).all fun v => (lagen (mal 2 6 v)).length == 9) = true := by
  decide +kernel

/-- Satz 5: Bei einer Lage aus Satz 4 (b) sind die neun Lagen genau die neun einer Richtung, also
    deren drei Dreiergruppen (als Sechstelpunkte: das Doppelte der Drittelpunkte). -/
theorem Satz5_eine_Richtung :
    ((alle 3).all fun v => !hin v ||
      ((lagen (mal 2 6 v)).length == 9 &&
        ((alle 3).filter hin).all fun w => (lagen (mal 2 6 v)).contains (code 6 (mal 2 6 w)))) =
      true := by
  decide +kernel

end FfgftPilot.Dok433Feld
