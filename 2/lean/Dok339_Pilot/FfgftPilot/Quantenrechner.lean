/-
  Quantenrechner-Sektor (Dok. 147, 175, 074) — exakte Arithmetik

  Bewiesen wird endliche Arithmetik:
  * Q1: NOT, CNOT und Toffoli sind ihre eigene Umkehrung, also Bijektionen.
    Mit √2·H ganzzahlig: (√2H)² = 2, (√2H)Z(√2H) = 2X, (√2H)X(√2H) = 2Z; die
    Bell-Schaltung erzeugt |00⟩ + |11⟩. Auf der Bloch-Kugel ist H eine Drehung
    (orthogonal, det 1, Quadrat 1). Die T0-Hadamard-Abbildung aus Dok. 147,
    (z, r, θ) ↦ (r, z, θ + π/2), bildet |+⟩ und |+i⟩ auf denselben Zustand ab
    und ist zweimal angewandt nicht die Identität.
  * Q2: Lokal-deterministische Strategien geben |S| = 2; hängen die Ausgänge
    von beiden Einstellungen ab, wird |S| = 4 erreicht. Am Bell-Zustand ist
    S² = 8, und C² = 4 − [A₀,A₁]⊗[B₀,B₁] gilt exakt. Der Messwert 2,74 liegt
    zwischen 2 und 2√2. Ein multiplikativer Überschuss (1 + ξ) an optimalen
    Winkeln läge über 2√2; der additive Wert 1,33·10⁻⁴ aus Dok. 074 sind relativ
    etwa 56 ppm. Der Dämpfungsfaktor aus Dok. 175 ist 359981/359984.
  * Q3: Die Ordnungen der Benchmark-Tabelle von Dok. 147 sind minimal, gerade,
    teilen lcm(p − 1, q − 1), liegen unter 100 und liefern über den ggT die
    Faktoren; für N = 33 versagt die Basis 2 (2⁵ ≡ −1), die Basis 5 nicht.
  * Q4: φⁿ = (Lₙ + Fₙ√5)/2 mit Fₙ ≥ 1, also nie ganzzahlig; |φᵏ − r| < 1/2
    für r ∈ [2, 100] genau bei 2, 3, 4, 7, 11, 18, 29, 47, 76; die
    Kettenbruchbedingung des Hauptsatzes gilt nur für r = 2. Die DFT der Größe 8
    ist in ℤ[ζ₈] exakt unitär, und periodische Zustände mit r | 8 geben Spitzen
    genau bei den Vielfachen von 8/r.

  * Q5: Die korrigierte T0-Hadamard ist die Hadamard-Drehung; sie trennt |+⟩
    und |+i⟩. Die ξ-Dämpfung ist ein eigener Schritt v ↦ d·v, vertauscht mit der
    Drehung und ist als Kanal vollständig positiv (Choi-Matrix für d = 99/100).
  * Q6: Bernstein-Vazirani liefert für n = 3 und 4 und jedes Geheimwort s in
    einem einzigen Lauf genau |s⟩, ohne Mittelwert. Photonisch ist die
    Hadamard-Transformation eine Folge von Lagen aus 50:50-Strahlteilern; drei
    Lagen auf acht Lichtwegen ergeben sie exakt.
  * Q7: Die Messregel A = sgn(z − λ) aus Dok. 230 gibt für jeden Lauf einen
    festen Ausgang; der Anteil der Apparatlagen zum Pol +1 ist (1 + z)/2. Lokal
    überlagerte Phasen mit festem Ausgang je Lauf erreichen an den optimalen
    Winkeln |S| = 2; gekoppelte Phasen geben E = −cos(a − b) exakt.
  * Q8: Das Bernstein-Vazirani-Orakel zerfällt in Einzel-Bit-Phasen; n getrennte
    Interferometer mit je zwei Wegen lesen das Geheimwort aus (2n Wege, nicht 2ⁿ).
    Ein nichtlineares Orakel (UND) zerfällt nicht.
  * Q9: Kopplungsvorschrift für das Singulett: Erster Polübergang nach Dok. 230 legt die
    gemeinsame Achse fest, der zweite folgt derselben Regel. E = −cos(a − b) exakt, keine
    Signalübertragung, Reihenfolge ohne Einfluss.

  Nicht Gegenstand des Beweises: die Lesart von r² als Energiedichte, die
  deterministische Auslese, die ξ-Vorhersagen und die Hardware-Messungen.
  Die Tsirelson-Schranke im Allgemeinen, ‖[A₀,A₁]‖ ≤ 2 und die lineare
  Unabhängigkeit von 1, ζ, ζ², ζ³ sind etablierte Mathematik [E].
-/

namespace FfgftPilot.Quantenrechner

/-! ## Matrizen beliebiger Größe -/

abbrev Mat := List (List Int)

def zeile (A : Mat) (i : Nat) : List Int := A.getD i []
def spalte (A : Mat) (j : Nat) : List Int := A.map (fun z => z.getD j 0)
def skalar (u v : List Int) : Int := (List.zipWith (· * ·) u v).foldl (· + ·) 0
def mmN (n : Nat) (A B : Mat) : Mat :=
  (List.range n).map (fun i => (List.range n).map (fun j => skalar (zeile A i) (spalte B j)))
def mvN (n : Nat) (A : Mat) (v : List Int) : List Int :=
  (List.range n).map (fun i => skalar (zeile A i) v)
def einN (n : Nat) (c : Int) : Mat :=
  (List.range n).map (fun i => (List.range n).map (fun j => if i == j then c else 0))
def mal (c : Int) (A : Mat) : Mat := A.map (fun z => z.map (fun x => c * x))
def plus (A B : Mat) : Mat := List.zipWith (List.zipWith (· + ·)) A B
def minus (A B : Mat) : Mat := List.zipWith (List.zipWith (· - ·)) A B
def eintrag (A : Mat) (i j : Nat) : Int := (zeile A i).getD j 0
/-- Kronecker-Produkt zweier 2×2-Matrizen. -/
def kron (A B : Mat) : Mat :=
  (List.range 4).map (fun i => (List.range 4).map (fun j =>
    eintrag A (i / 2) (j / 2) * eintrag B (i % 2) (j % 2)))
def komm (n : Nat) (A B : Mat) : Mat := minus (mmN n A B) (mmN n B A)

/-! ## Q1: Deterministische Gatter -/

def bitsN (n : Nat) : List (List Nat) :=
  (List.range (2 ^ n)).map (fun m => (List.range n).map (fun i => (m / 2 ^ i) % 2))

def notG (b : List Nat) : List Nat := [1 - b.getD 0 0]
def cnot (b : List Nat) : List Nat := [b.getD 0 0, (b.getD 1 0 + b.getD 0 0) % 2]
def toff (b : List Nat) : List Nat :=
  [b.getD 0 0, b.getD 1 0, (b.getD 2 0 + b.getD 0 0 * b.getD 1 0) % 2]

/-- Jedes Gatter ist seine eigene Umkehrung und trifft jedes Ergebnis: Bijektion. -/
theorem Gatter_umkehrbar :
    ((bitsN 1).all (fun b => notG (notG b) == b) &&
     (bitsN 2).all (fun b => cnot (cnot b) == b) &&
     (bitsN 3).all (fun b => toff (toff b) == b) &&
     (bitsN 3).all (fun c => (bitsN 3).any (fun b => toff b == c))) = true := by
  decide +kernel

def H2 : Mat := [[1, 1], [1, -1]]
def Zm : Mat := [[1, 0], [0, -1]]
def Xm : Mat := [[0, 1], [1, 0]]
def I2 : Mat := [[1, 0], [0, 1]]

/-- (√2H)² = 2, (√2H)Z(√2H) = 2X, (√2H)X(√2H) = 2Z. -/
theorem Hadamard_Identitaeten :
    (mmN 2 H2 H2 == einN 2 2 &&
     mmN 2 (mmN 2 H2 Zm) H2 == mal 2 Xm &&
     mmN 2 (mmN 2 H2 Xm) H2 == mal 2 Zm) = true := by
  decide +kernel

def CN : Mat := [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]

/-- CNOT·(H ⊗ 1)|00⟩ = (|00⟩ + |11⟩)/√2, ganzzahlig skaliert. -/
theorem Bell_Schaltung : mvN 4 CN (mvN 4 (kron H2 I2) [1, 0, 0, 0]) = [1, 0, 0, 1] := by
  decide +kernel

/-- Hadamard auf der Bloch-Kugel: (x, y, z) ↦ (z, −y, x). -/
def RH : Mat := [[0, 0, 1], [0, -1, 0], [1, 0, 0]]
def transp3 (A : Mat) : Mat := (List.range 3).map (fun j => spalte A j)
def det3 (A : Mat) : Int :=
  let a := fun i j => eintrag A i j
  a 0 0 * (a 1 1 * a 2 2 - a 1 2 * a 2 1)
  - a 0 1 * (a 1 0 * a 2 2 - a 1 2 * a 2 0)
  + a 0 2 * (a 1 0 * a 2 1 - a 1 1 * a 2 0)

theorem Hadamard_ist_Drehung :
    (mmN 3 (transp3 RH) RH == einN 3 1 && det3 RH == 1 && mmN 3 RH RH == einN 3 1) = true := by
  decide +kernel

/-- T0-Hadamard aus Dok. 147 ohne Dämpfung: (z, r, k) ↦ (r, z, k + 1),
    k in Vierteldrehungen von θ. -/
def t0h (s : Int × Int × Nat) : Int × Int × Nat := (s.2.1, s.1, (s.2.2 + 1) % 4)
/-- Gleicher Zustand; bei r = 0 ist die Phase ohne Bedeutung. -/
def gleich (s t : Int × Int × Nat) : Bool :=
  s.1 == t.1 && s.2.1 == t.2.1 && (s.2.1 == 0 || s.2.2 == t.2.2)

def zPlus : Int × Int × Nat := (0, 1, 0)
def zPlusI : Int × Int × Nat := (0, 1, 1)

/-- |+⟩ und |+i⟩ sind verschieden, landen aber beide auf |0⟩: nicht umkehrbar. -/
theorem T0H_nicht_umkehrbar :
    (!(gleich zPlus zPlusI) && gleich (t0h zPlus) (t0h zPlusI) &&
     gleich (t0h zPlus) (1, 0, 0)) = true := by
  decide +kernel

/-- Zweimal angewandt wird |+⟩ zu |−⟩ (Phase + π), nicht zu |+⟩. -/
theorem T0H_Quadrat : (t0h (t0h zPlus) == (0, 1, 2) && !(gleich (t0h (t0h zPlus)) zPlus)) = true := by
  decide +kernel

/-! ## Q2: CHSH -/

def pm : List Int := [-1, 1]

/-- Alle 16 lokal-deterministischen Strategien: S = ±2. -/
theorem CHSH_lokal :
    pm.all (fun a0 => pm.all (fun a1 => pm.all (fun b0 => pm.all (fun b1 =>
      let s := a0 * b0 + a0 * b1 + a1 * b0 - a1 * b1
      s == 2 || s == -2)))) = true := by
  decide +kernel

/-- Ausgänge, die von beiden Einstellungen abhängen (nichtlokal): |S| bis 4. -/
def pm4 : List (List Int) :=
  pm.foldr (fun a acc => pm.foldr (fun b acc2 => pm.foldr (fun c acc3 =>
    pm.foldr (fun d acc4 => [a, b, c, d] :: acc4) acc3) acc2) acc) []
def sNL (A B : List Int) : Int :=
  A.getD 0 0 * B.getD 0 0 + A.getD 1 0 * B.getD 1 0 + A.getD 2 0 * B.getD 2 0
  - A.getD 3 0 * B.getD 3 0

theorem CHSH_nichtlokal_vier :
    (pm4.all (fun A => pm4.all (fun B => decide (sNL A B ≤ 4))) &&
     pm4.any (fun A => pm4.any (fun B => sNL A B == 4))) = true := by
  decide +kernel

/-- A₀ = Z, A₁ = X, √2·B₀ = Z + X, √2·B₁ = Z − X; sC = √2·C. -/
def sB0 : Mat := plus Zm Xm
def sB1 : Mat := minus Zm Xm
def sC : Mat := plus (kron Zm (plus sB0 sB1)) (kron Xm (minus sB0 sB1))
def phiB : List Int := [1, 0, 0, 1]

/-- ⟨Φ⁺|√2C|Φ⁺⟩ = 8 bei ⟨Φ⁺|Φ⁺⟩ = 2, also ⟨C⟩ = 2√2 und S² = 8. -/
theorem CHSH_Bell_Zustand : (skalar phiB (mvN 4 sC phiB) == 8 && skalar phiB phiB == 2) = true := by
  decide +kernel

/-- 2C² = 8 − [A₀,A₁] ⊗ [√2B₀,√2B₁], d. h. C² = 4 − [A₀,A₁] ⊗ [B₀,B₁]. -/
theorem CHSH_Operatoridentitaet :
    mmN 4 sC sC = minus (einN 4 8) (kron (komm 2 Zm Xm) (komm 2 sB0 sB1)) := by
  decide +kernel

/-- Messwerte 2,74 und 2,7244: über 2, unter 2√2. -/
theorem CHSH_Messwerte :
    (decide ((274 : Int) > 200) && decide ((274 : Int) * 274 < 8 * 100 * 100) &&
     decide ((27244 : Int) * 27244 < 8 * 10000 * 10000)) = true := by
  decide +kernel

/-- Dok. 074: 1,33·10⁻⁴ auf 2,389 sind relativ zwischen 55 und 56 ppm, nicht 133 ppm. -/
theorem Dok074_relativ : (decide ((55 : Int) * 2389 < 133 * 1000) && decide ((133 : Int) * 1000 < 56 * 2389)) = true := by
  decide +kernel

/-- Mit ξ = 4/30000: 8·(1 + ξ)² > 8 — ein multiplikativer Überschuss an
    optimalen Winkeln läge über der Tsirelson-Schranke. -/
theorem Ueberschuss_jenseits_Tsirelson : (8 * 30004 * 30004 : Int) > 8 * 30000 * 30000 := by
  decide +kernel

/-- Dok. 175: 3ξ/(16D) mit D = 3 − ξ ist 12/(16·89996) = 3/359984. -/
theorem Faktor_Dok175 : (12 * 359984 : Int) = 3 * (16 * 89996) := by
  decide +kernel

/-! ## Q3: Shor-Arithmetik -/

def powMod (a k n : Nat) : Nat := (List.range k).foldl (fun acc _ => acc * a % n) (1 % n)

def ordnungIst (a r n : Nat) : Bool :=
  powMod a r n == 1 && (List.range r).all (fun k => k == 0 || powMod a k n != 1)

/-- (N, a, r, p, q) der Benchmark-Tabelle von Dok. 147; für N = 33 die Basis 5. -/
def tabelle : List (Nat × Nat × Nat × Nat × Nat) :=
  [(15, 2, 4, 3, 5), (21, 8, 2, 3, 7), (33, 5, 10, 3, 11), (35, 2, 12, 5, 7),
   (77, 2, 30, 7, 11), (143, 2, 60, 11, 13)]

def shorOK (e : Nat × Nat × Nat × Nat × Nat) : Bool :=
  let n := e.1; let a := e.2.1; let r := e.2.2.1; let p := e.2.2.2.1; let q := e.2.2.2.2
  let h := powMod a (r / 2) n
  ordnungIst a r n && r % 2 == 0 && h != n - 1 &&
  ((Nat.gcd (h - 1) n == p && Nat.gcd (h + 1) n == q) ||
   (Nat.gcd (h - 1) n == q && Nat.gcd (h + 1) n == p)) &&
  Nat.lcm (p - 1) (q - 1) % r == 0 && decide (r ≤ 100) && p * q == n

theorem Shor_Tabelle : tabelle.all shorOK = true := by
  decide +kernel

/-- N = 33 mit Basis 2: Ordnung 10, aber 2⁵ ≡ −1, der ggT gibt nur 1 und 33. -/
theorem N33_Basis2_versagt :
    (ordnungIst 2 10 33 && powMod 2 5 33 == 32 &&
     Nat.gcd 31 33 == 1 && Nat.gcd 33 33 == 33) = true := by
  decide +kernel

/-- N = 21 mit Basis 2: Ordnung 6, liefert ebenfalls 3 und 7. -/
theorem N21_Basis2 :
    (ordnungIst 2 6 21 && Nat.gcd (powMod 2 3 21 - 1) 21 == 7 &&
     Nat.gcd (powMod 2 3 21 + 1) 21 == 3) = true := by
  decide +kernel

/-! ## Q4: φ-QFT -/

/-- (a, b) steht für (a + b√5)/2. -/
def zmul5 (x y : Int × Int) : Int × Int :=
  ((x.1 * y.1 + 5 * x.2 * y.2) / 2, (x.1 * y.2 + x.2 * y.1) / 2)
def phiPow (k : Nat) : Int × Int := (List.range k).foldl (fun acc _ => zmul5 acc (1, 1)) (2, 0)

def lucas (n : Nat) : Int := ((List.range n).foldl (fun p _ => (p.2, p.1 + p.2)) ((2 : Int), (1 : Int))).1
def fibo (n : Nat) : Int := ((List.range n).foldl (fun p _ => (p.2, p.1 + p.2)) ((0 : Int), (1 : Int))).1

/-- φⁿ = (Lₙ + Fₙ√5)/2 mit Fₙ ≥ 1 für n = 1 … 40: φⁿ ist nie ganzzahlig. -/
theorem phi_nie_ganzzahlig :
    (List.range 41).all (fun n => phiPow n == (lucas n, fibo n) && (n == 0 || decide (fibo n ≥ 1))) = true := by
  decide +kernel

/-- b√5 < y bzw. b√5 > y für ganze b, y. -/
def ltS (b y : Int) : Bool :=
  if b ≥ 0 then (decide (y > 0) && decide (5 * b * b < y * y))
  else (decide (y ≥ 0) || decide (5 * b * b > y * y))
def gtS (b y : Int) : Bool := ltS (-b) (-y)
/-- |φᵏ − r| < 1/2 ⟺ −1 < (Lₖ − 2r) + Fₖ√5 < 1. -/
def nah (r k : Nat) : Bool :=
  let s := (phiPow k).1 - 2 * (r : Int)
  let b := (phiPow k).2
  ltS b (1 - s) && gtS b (-1 - s)

theorem Lucas_Liste :
    (List.range 101).filter (fun r => decide (r ≥ 2) && (List.range 15).any (fun k => nah r k))
      = [2, 3, 4, 7, 11, 18, 29, 47, 76] := by
  decide +kernel

/-- 0,2/r < 1/(2r²) ⟺ 4r² < 10r: nur r = 2. -/
theorem Kettenbruch_nur_r2 :
    (List.range 101).filter (fun r => decide (r ≥ 2) && decide (4 * r * r < 10 * r)) = [2] := by
  decide +kernel

/-- ℤ[ζ₈] mit Basis 1, ζ, ζ², ζ³ und ζ⁴ = −1. -/
def zeta (k : Nat) : List Int :=
  let m := k % 8
  if m < 4 then (List.range 4).map (fun i => if i == m then 1 else 0)
  else (List.range 4).map (fun i => if i == m - 4 then -1 else 0)
def vadd (u v : List Int) : List Int := List.zipWith (· + ·) u v
def vsum (l : List (List Int)) : List Int := l.foldl vadd [0, 0, 0, 0]

/-- (F F†)ₓᵧ = Σⱼ ζ^((x − y) j) = 8 δₓᵧ: die DFT auf drei Qubits ist unitär. -/
theorem DFT8_unitaer :
    (List.range 8).all (fun x => (List.range 8).all (fun y =>
      vsum ((List.range 8).map (fun j => zeta ((x + 8 - y) * j)))
        == (if x == y then [8, 0, 0, 0] else [0, 0, 0, 0]))) = true := by
  decide +kernel

/-- Amplitude bei y für den Zustand Σ_{x ≡ 0 mod r} |x⟩. -/
def amp (r y : Nat) : List Int := vsum (((List.range 8).filter (fun x => x % r == 0)).map (fun x => zeta (x * y)))

/-- r | 8: Spitzen genau bei Vielfachen von 8/r, sonst exakt 0; r = 3: Leckage. -/
theorem DFT8_Spitzen :
    ([1, 2, 4, 8].all (fun r => (List.range 8).all (fun y =>
        (amp r y != [0, 0, 0, 0]) == (y % (8 / r) == 0))) &&
     decide (((List.range 8).filter (fun y => amp 3 y != [0, 0, 0, 0])).length > 3)) = true := by
  decide +kernel

/-! ## Q5: Korrigierte T0-Hadamard -/

/-- Bloch-Vektoren von |+⟩ und |+i⟩. -/
def bPlus : List Int := [1, 0, 0]
def bPlusI : List Int := [0, 1, 0]

/-- Die Hadamard-Drehung trennt |+⟩ und |+i⟩ und ist ihre eigene Umkehrung. -/
theorem H_korrigiert_trennt :
    (mvN 3 RH bPlus == [0, 0, 1] && mvN 3 RH bPlusI == [0, -1, 0] &&
     mvN 3 RH (mvN 3 RH bPlus) == bPlus && mvN 3 RH (mvN 3 RH bPlusI) == bPlusI) = true := by
  decide +kernel

/-- Die Dämpfung v ↦ d·v (hier d = 99/100, mal 100) vertauscht mit der Drehung. -/
theorem Daempfung_vertauscht : mmN 3 RH (einN 3 99) = mmN 3 (einN 3 99) RH := by
  decide +kernel

/-- Choi-Matrix des Dämpfungskanals für d = 99/100 (mal 100): Eigenvektoren
    (1,0,0,1), (1,0,0,−1), e₁, e₂ mit Eigenwerten 397, 1, 1, 1 ≥ 0. Der Kanal ist
    vollständig positiv, also physikalisch zulässig. -/
def choi : Mat := [[199, 0, 0, 198], [0, 1, 0, 0], [0, 0, 1, 0], [198, 0, 0, 199]]
theorem Kanal_zulaessig :
    (mvN 4 choi [1, 0, 0, 1] == [397, 0, 0, 397] && mvN 4 choi [1, 0, 0, -1] == [1, 0, 0, -1] &&
     mvN 4 choi [0, 1, 0, 0] == [0, 1, 0, 0] && mvN 4 choi [0, 0, 1, 0] == [0, 0, 1, 0]) = true := by
  decide +kernel

/-- Mit gedämpften Korrelationen d·E ist S² = 8 d² < 8 für jedes d < 1 (hier 99/100). -/
theorem CHSH_gedaempft : (8 * 99 * 99 : Int) < 8 * 100 * 100 := by
  decide +kernel

/-! ## Q6: Bernstein-Vazirani, photonisch als Überlagerung von Lichtwegen -/

/-- Kronecker-Produkt H₂ ⊗ A für eine quadratische Matrix A. -/
def kronH (A : Mat) : Mat :=
  let m := A.length
  (List.range (2 * m)).map (fun i => (List.range (2 * m)).map (fun j =>
    eintrag H2 (i / m) (j / m) * eintrag A (i % m) (j % m)))

/-- √(2ⁿ)·H^⊗n, ganzzahlig (Sylvester). -/
def hadN : Nat → Mat
  | 0 => [[1]]
  | n + 1 => kronH (hadN n)

def bitAt (x t : Nat) : Nat := (x / 2 ^ t) % 2
/-- s·x mod 2 auf n Bits. -/
def punkt (s x n : Nat) : Nat := ((List.range n).foldl (fun acc t => acc + bitAt s t * bitAt x t) 0) % 2

/-- Nach H^⊗n|0⟩ und dem Orakel (Phasenschieber 0 oder π): Vorzeichen (−1)^(s·x). -/
def orakel (s n : Nat) : List Int :=
  (List.range (2 ^ n)).map (fun x => if punkt s x n == 0 then 1 else -1)

/-- Ein einziger Lauf: H^⊗n · Orakel · H^⊗n |0⟩ = |s⟩ (mal 2ⁿ), für jedes s. -/
def bvRichtig (n : Nat) : Bool :=
  (List.range (2 ^ n)).all (fun s =>
    mvN (2 ^ n) (hadN n) (orakel s n) ==
      (List.range (2 ^ n)).map (fun y => if y == s then (2 ^ n : Int) else 0))

theorem Bernstein_Vazirani_drei_Bit : bvRichtig 3 = true := by
  decide +kernel

theorem Bernstein_Vazirani_vier_Bit : bvRichtig 4 = true := by
  decide +kernel

/-- Lage k aus 50:50-Strahlteilern: mischt nur Wege, die sich im Bit k unterscheiden. -/
def lage (k n : Nat) : Mat :=
  (List.range (2 ^ n)).map (fun i => (List.range (2 ^ n)).map (fun j =>
    if (List.range n).all (fun t => t == k || bitAt i t == bitAt j t)
    then eintrag H2 (bitAt i k) (bitAt j k) else 0))

/-- Drei Strahlteiler-Lagen auf acht Wegen ergeben genau die Hadamard-Transformation. -/
theorem Strahlteiler_ergeben_Hadamard :
    mmN 8 (lage 0 3) (mmN 8 (lage 1 3) (lage 2 3)) = hadN 3 := by
  decide +kernel

/-! ## Q7: Deterministischer Einzellauf nach Dok. 230 -/

/-- Regel aus Dok. 230: A(z, λ) = sgn(z − λ). Mit N Apparatlagen λⱼ = (2j + 1 − N)/N
    und z = (2m − N)/N führen genau m der N Lagen zum Pol +1, also der Anteil
    (1 + z)/2 = m/N — ein geometrischer Anteil, für jeden Einzellauf fest. -/
def anteilPlus (n m : Nat) : Nat := ((List.range n).filter (fun j => decide (2 * j + 1 < 2 * m))).length

theorem Dok230_Anteil : (List.range 13).all (fun m => anteilPlus 12 m == m) = true := by
  decide +kernel

/-- Vorzeichen von cos x, x in halben Grad (720 = Vollkreis). -/
def sgnCos (x : Int) : Int :=
  let y := x % 720
  if decide (y < 180) || decide (y > 540) then 1 else -1

/-- Lokal überlagerte Phase, jeder Lauf fest: A = sgn cos(a − λ), B = −sgn cos(b − λ),
    λ auf 36 Lagen im Abstand von 10° (versetzt um ½°, damit kein Ausgang auf eine
    Nullstelle fällt). Summe über alle Läufe (S mal 36). -/
def lagen : List Int := (List.range 36).map (fun j => 20 * Int.ofNat j + 1)

def lokalSumme (a b : Int) : Int :=
  skalar (lagen.map (fun l => sgnCos (2 * a - l))) (lagen.map (fun l => -sgnCos (2 * b - l)))

/-- An den optimalen Winkeln 0°/90°, 45°/135°: |S| = 2, nicht mehr. -/
theorem Lokal_Phasen_S2 :
    lokalSumme 0 45 - lokalSumme 0 135 + lokalSumme 90 45 + lokalSumme 90 135 = -72 := by
  decide +kernel

/-- Gekoppelte Phasen (Dok. 230: Korrelation als Eigenschaft der geschlossenen
    Geometrie): B = −A in einem Anteil p = (1 + cos(a − b))/2 der Läufe, sonst B = A.
    Mit vier festen Lagen μ und p = k/4 ist E = 1 − 2p = −cos(a − b) exakt, für
    cos ∈ {1, ½, 0, −½, −1}. -/
def gekoppeltB (k : Nat) : Nat := ((List.range 4).filter (fun i => decide (2 * i + 1 < 2 * k))).length

theorem Gekoppelt_E :
    (List.range 5).all (fun k => gekoppeltB k == k) = true := by
  decide +kernel

/-! ## Q8: Bernstein-Vazirani als n getrennte Interferometer -/

/-- Das Orakel x ↦ (−1)^(s·x) als Produkt der Einzel-Bit-Phasen (−1)^(sₜ·xₜ). -/
def produktPhase (s x n : Nat) : Int :=
  ((List.range n).map (fun t => if bitAt s t * bitAt x t == 1 then (-1 : Int) else 1)).foldl (· * ·) 1

/-- Für drei und vier Bit und jedes Geheimwort zerfällt das Orakel in Einzel-Bit-Phasen:
    Bernstein-Vazirani braucht keine Kopplung zwischen den Bits. -/
theorem Orakel_zerfaellt :
    ((List.range 8).all (fun s => orakel s 3 == (List.range 8).map (fun x => produktPhase s x 3)) &&
     (List.range 16).all (fun s => orakel s 4 == (List.range 16).map (fun x => produktPhase s x 4))) = true := by
  decide +kernel

/-- Ein einzelnes Interferometer mit zwei Wegen: H · Zᵇ · H |0⟩ = 2·|b⟩ (Phasenschieber 0
    oder π zwischen zwei 50:50-Strahlteilern). n solche Interferometer, eines je Bit, lesen
    das Geheimwort in einem Durchlauf aus: 2n Wege statt 2ⁿ. -/
def zPot (b : Nat) : Mat := if b == 0 then I2 else Zm

theorem Einzelinterferometer :
    (mvN 2 H2 (mvN 2 (zPot 0) (mvN 2 H2 [1, 0])) == [2, 0] &&
     mvN 2 H2 (mvN 2 (zPot 1) (mvN 2 H2 [1, 0])) == [0, 2]) = true := by
  decide +kernel

/-- Ein nichtlineares Orakel (UND auf zwei Bit, Vorzeichen [1, 1, 1, −1]) zerfällt nicht:
    Die 2×2-Anordnung hat Determinante −2 ≠ 0, also Rang 2. Solche Orakel brauchen
    gekoppelte Träger oder 2ⁿ Wege. -/
theorem UND_zerfaellt_nicht : (1 * (-1) - 1 * 1 : Int) = -2 := by
  decide +kernel

/-! ## Q9: Kopplungsvorschrift für zwei Qubits (Singulett)

  Regel: Der erste Polübergang folgt Dok. 230, A = sgn(z_A − λ), mit der Lage z_A = 0
  des einzelnen Qubits im Singulett. Er legt die gemeinsame Achse fest; das zweite Qubit
  sieht danach die Lage z_B = −A·cos(a − b) und folgt derselben Regel, B = sgn(z_B − μ).
  Alle Größen mal 4: λ ∈ {−2, 2}, μ ∈ {−3, −1, 1, 3}, c₄ = 4·cos(a − b) ∈ {4, 2, 0, −2, −4}. -/

def lamA : List Int := [-2, 2]
def muB : List Int := [-3, -1, 1, 3]
def sgnGt (x y : Int) : Int := if decide (x > y) then 1 else -1
def ausA (l : Int) : Int := sgnGt 0 l
def ausB (a c4 m : Int) : Int := sgnGt (-a * c4) m
def isumme (l : List Int) : Int := l.foldl (· + ·) 0

/-- Summe von A·B über alle acht Läufe; E = Summe/8. -/
def korrSumme (c4 : Int) : Int :=
  isumme (lamA.map (fun l => isumme (muB.map (fun m => ausA l * ausB (ausA l) c4 m))))

/-- Jeder Lauf hat einen festen Ausgang, und E = −cos(a − b) exakt (Summe = −2·c₄). -/
theorem Singulett_E :
    ([4, 2, 0, -2, -4] : List Int).all (fun c4 => korrSumme c4 == -2 * c4) = true := by
  decide +kernel

/-- B allein ist 50:50, gleich welchen Winkel A wählt: keine Signalübertragung. -/
def margB (c4 : Int) : Int :=
  isumme (lamA.map (fun l => isumme (muB.map (fun m => ausB (ausA l) c4 m))))

theorem kein_Signal : ([4, 2, 0, -2, -4] : List Int).all (fun c4 => margB c4 == 0) = true := by
  decide +kernel

/-- Häufigkeit des Paars (A, B) = (s, t), einmal mit A zuerst, einmal mit B zuerst. -/
def zaehleAB (c4 s t : Int) : Nat :=
  (lamA.map (fun l => (muB.filter (fun m => ausA l == s && ausB (ausA l) c4 m == t)).length)).foldl (· + ·) 0
def zaehleBA (c4 s t : Int) : Nat :=
  (lamA.map (fun l => (muB.filter (fun m => ausB (ausA l) c4 m == s && ausA l == t)).length)).foldl (· + ·) 0

/-- Die Reihenfolge der beiden Polübergänge ändert die Paarstatistik nicht. -/
theorem Reihenfolge_egal :
    ([4, 2, 0, -2, -4] : List Int).all (fun c4 => ([1, -1] : List Int).all (fun s => ([1, -1] : List Int).all (fun t =>
      zaehleAB c4 s t == zaehleBA c4 s t))) = true := by
  decide +kernel

end FfgftPilot.Quantenrechner
