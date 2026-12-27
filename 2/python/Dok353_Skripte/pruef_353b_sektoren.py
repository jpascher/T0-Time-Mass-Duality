#!/usr/bin/env python3
"""
pruef_353b_sektoren.py
Koide-Amplitude d/c = sqrt(2) als Gleichverteilung je reellem Z3-Sektor
(Fortsetzung von pruef_353_koide_amplitude.py; Lean-Gegenstueck:
2/lean/Dok339_Pilot/FfgftPilot/Koide.lean)
Johann Pascher, 8. Dezember 2026

Prueft:
  S1  Q = 2/3  <=>  symmetrischer Anteil = nicht-trivialer Anteil von sqrt(m)
  S2  PDG 2024: Anteil des symmetrischen Sektors = 1/2 bis auf 0,01 xi
  S3  Zaehlweisen: je Charakter / je reellem FG (Phase frei) -> Q = 1,
      je reellem Sektor / je freier Amplitude (Phase fest) -> Q = 2/3
  S4  Z_N: r = floor(N/2)+1 reelle Sektoren, gleiches Gewicht je Sektor -> Q = r/N
      (numerisch mit zufaelligen Phasen), Q = 2/3 nur fuer N = 3, 6 (N <= 12)
  S5  Phase egal: bei gleichen Sektoranteilen ist Q = 2/3 fuer jedes theta
  S6  Nulltest: zufaellige positive Tripel treffen Q = 2/3 auf 0,01 xi selten
  S7  2 ist keine Eisenstein-Norm; a^2 = 2 N(b) ohne Loesung in Z[omega] (Abstieg)
  S8  Hurwitz-Gitter D4: 24 Elemente der Norm 1, 24 der Norm 2, (1+i) bildet
      die erste Schale auf die zweite ab
  S9  Massenart: Leptonen erfuellen Q = 2/3 mit Polmassen, nicht mit laufenden
      Massen bei M_Z; Quark-Tripletts gleicher Ladung bleiben in allen Schemata
      weit von 2/3, gemischte Tripletts haengen am Schema
  S10 Gemeinsame Energie: Die starke Kraft aendert alle Massen um denselben Faktor, Q bleibt;
      verschiedene Faktoren aendern Q (Dok. 422)
  S11 Drei Farben: im freien Farbmittel verschwindet der ruhende Teil genau bei d/c = sqrt(2) (Dok. 422)
Dokument: Dok. 402 (Koide-Amplitude als Sektor-Setzung)
"""
import itertools
import math
import numpy as np

xi = 4 / 30000
ok = 0


def check(bed, text):
    global ok
    assert bed, text
    ok += 1
    print(f"OK {ok}: {text}")


# S1 -------------------------------------------------------------------
rng = np.random.default_rng(353)
for _ in range(1000):
    x = rng.uniform(0.1, 5, 3)
    s, q = x.sum(), (x * x).sum()
    sym = np.full(3, s / 3)
    nt = x - sym
    assert abs(sym @ nt) < 1e-12
    Q = q / s**2
    gleich = (sym @ sym) / (sym @ sym + nt @ nt)
    assert abs(Q - 1 / (3 * gleich)) < 1e-12        # Q = 1/(3 p_sym)
check(True, "Q = 1/(3 p_sym): Q = 2/3 genau bei p_sym = 1/2; Anteile senkrecht [B]")

# S2 -------------------------------------------------------------------
m24 = np.array([0.51099895, 105.6583755, 1776.93])   # PDG 2024 [Q]
r = np.sqrt(m24)
psym = 3 * r.mean() ** 2 / (r @ r)
check(abs(psym - 0.5) / xi < 0.05,
      f"PDG 2024: p_sym = {psym:.8f}, Abweichung von 1/2 = {(psym-0.5)/xi:+.4f} xi [K]")

# S3 -------------------------------------------------------------------
regeln = {"je komplexem Charakter": (1, 2), "je reellem FG, Phase frei": (1, 2),
          "je reellem Sektor": (1, 1), "je freier Amplitude, Phase fest": (1, 1)}
Qs = {k: (t + n) / (3 * t) for k, (t, n) in regeln.items()}
check([round(v, 12) for v in Qs.values()] == [1.0, 1.0, round(2 / 3, 12), round(2 / 3, 12)],
      "Zaehlweisen: nur je reellem Sektor bzw. je freier Amplitude gibt Q = 2/3 [B]")

# S4 -------------------------------------------------------------------
treffer = []
for N in range(2, 13):
    bahnen = {frozenset({k, (-k) % N}) for k in range(N)}
    rN = len(bahnen)
    assert rN == N // 2 + 1
    for wdh in range(20):
        F = np.zeros(N, complex)
        for b in bahnen:
            b = sorted(b)
            if len(b) == 1:
                F[b[0]] = (1 if b[0] == 0 else rng.choice([-1, 1])) * math.sqrt(N)
            else:
                ph = np.exp(1j * rng.uniform(0, 2 * np.pi))
                F[b[0]] = ph * math.sqrt(N / 2)
                F[b[1]] = np.conj(F[b[0]])
        x = np.real(np.fft.ifft(F)) * N
        assert abs((x @ x) / x.sum() ** 2 - rN / N) < 1e-12
    if abs(rN / N - 2 / 3) < 1e-12:
        treffer.append(N)
check(treffer == [3, 6], "Z_N: Q = r/N mit r = floor(N/2)+1; Q = 2/3 nur fuer N = 3, 6 (N <= 12) [B]")

# S5 -------------------------------------------------------------------
for th in np.linspace(0, 2 * np.pi, 37):
    c = 1.0
    d = math.sqrt(2) * c
    x = c + d * np.cos(th + 2 * np.pi * np.arange(3) / 3)
    assert abs((x @ x) / x.sum() ** 2 - 2 / 3) < 1e-12
check(True, "Gleiche Sektoranteile geben Q = 2/3 fuer jede Phase theta; theta = 2/9 bleibt eigene Aussage [B]")

# S6 Nulltest ------------------------------------------------------------
z = rng.uniform(0, 1, (200000, 3)) ** 2
Qz = (z.sum(1)) / (np.sqrt(z).sum(1)) ** 2
anteil = np.mean(np.abs(Qz - 2 / 3) < 0.05 * xi)
check(anteil < 1e-3, f"Nulltest: Anteil zufaelliger Tripel mit |Q-2/3| < 0,05 xi = {anteil:.2e} [K]")

# S7 -------------------------------------------------------------------
def eN(x, y):
    return x * x - x * y + y * y
check(all(eN(x, y) != 2 for x in range(-3, 4) for y in range(-3, 4)),
      "2 ist keine Eisenstein-Norm: (2x-y)^2 + 3y^2 = 8 hat keine ganzzahlige Loesung [B]")
loes = [(a, x, y) for a in range(1, 31) for x in range(-30, 31) for y in range(-30, 31)
        if a * a == 2 * eN(x, y)]
check(loes == [], "a^2 = 2 N(b) ohne Loesung in Z[omega] (Abstieg: x, y gerade, dann a gerade) [B]")
check(2 * 2 == 2 * (1 + 1), "in Z[i] dagegen: 2^2 = 2 (1^2 + 1^2) [B]")

# S8 -------------------------------------------------------------------
H = [v for v in itertools.product(range(-2, 3), repeat=4) if len({t % 2 for t in v}) == 1]
s1 = [v for v in H if sum(t * t for t in v) == 4]
s2 = [v for v in H if sum(t * t for t in v) == 8]


def qm(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
            a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2)


bild = {tuple(t // 2 for t in qm((2, 2, 0, 0), u)) for u in s1}
check(len(s1) == 24 and len(s2) == 24 and bild == set(s2),
      "D4 (Hurwitz): 24 Elemente Norm 1, 24 Norm 2, (1+i)-Multiplikation bildet Schale 1 auf Schale 2 ab [B]")

# S9 Massenart ----------------------------------------------------------
# Polmassen der Leptonen PDG 2024, 2026 unveraendert [Q]; laufende Massen MS-bar: Huang & Zhou,
# PRD 103, 016010 (2021) [Q]; leichte Quarks bei 2 GeV, m_c(m_c), m_b(m_b), Top direkt: PDG 2026 [Q]
def Qf(m, sig=(1, 1, 1)):
    m = np.array(m, float)
    w = np.array(sig) * np.sqrt(m)
    return m.sum() / w.sum() ** 2
lep_pol = Qf([0.51099895, 105.6583755, 1776.93])
lep_mz = Qf([0.48307, 101.766, 1728.56])
down = [Qf([4.70, 92.9, 4186]), Qf([2.67, 53.16, 2839]), Qf([1.24, 24.76, 1194])]
up = [Qf([2.16, 1272.9, 172600]), Qf([1.23, 620, 168260]), Qf([0.56, 283, 85070])]
check(abs(lep_pol - 2/3) / xi < 0.05 and (lep_mz - 2/3) / xi > 5,
      f"Leptonen: Q(Pol) - 2/3 = {(lep_pol-2/3)/xi:+.2f} xi, Q(laufend, M_Z) - 2/3 = {(lep_mz-2/3)/xi:+.1f} xi [K]")
spanne = max(max(down) - min(down), max(up) - min(up))
abstand = min(min(down), min(up)) - 2/3
check(round(min(down), 3) == 0.732 and round(min(up), 3) == 0.849 and round(abstand, 3) == 0.065 and round(spanne, 3) == 0.044,
      f"Quarks gleicher Ladung: Q(d,s,b) = {min(down):.3f}..{max(down):.3f}, Q(u,c,t) = {min(up):.3f}..{max(up):.3f}; "
      f"Schema-Spanne {spanne:.3f} < Abstand {abstand:.3f} [K]")
gem = [(Qf([92.9, 1272.9, 4186], (-1, 1, 1)), Qf([53.16, 620, 2839], (-1, 1, 1))),
       (Qf([1272.9, 4186, 172600]), Qf([620, 2839, 168260]))]
check([round(x, 3) for a in gem for x in a] == [0.674, 0.699, 0.669, 0.720],
      f"gemischte Tripletts: (-s,c,b) {gem[0][0]:.3f} -> {gem[0][1]:.3f}, (c,b,t) {gem[1][0]:.3f} -> {gem[1][1]:.3f} bei M_Z: schemaabhaengig [K]")

# S10 Gemeinsame Energie --------------------------------------------------
scb = np.array([53.16, 620, 2839])                                          # strange, charm, bottom bei M_Z
fest = [Qf(z * scb, (-1, 1, 1)) for z in np.exp(rng.uniform(-3, 3, 50))]    # ein Faktor fuer alle
lose = [Qf(np.exp(rng.uniform(-.3, .3, 3)) * scb, (-1, 1, 1)) for _ in range(50)]
gleich = c + math.sqrt(2) * c * np.cos(0.7 + 2 * np.pi * np.arange(3) / 3)  # eine Gleichverteilung
check(np.ptp(fest) < 1e-12 and round(fest[0], 2) == 0.70 and np.ptp(lose) > 0.01
      and all(abs(Qf(z * gleich**2, np.sign(gleich)) - 2/3) < 1e-12 for z in (0.5, 0.9, 2.0)),
      f"gemeinsamer Faktor laesst Q, hier {fest[0]:.3f}, und eine Gleichverteilung unveraendert; verschiedene Faktoren nicht [B]")

# S11 Drei Farben ---------------------------------------------------------
win = 2 * np.pi * np.arange(16) / 16                                        # Mittel ueber alle Farbdrehungen: Klassen
wa, wb = np.meshgrid(win, win)                                              # mit den Winkeln a, b, -a-b
ph3 = np.array([wa, wb, -wa - wb])
mass = abs((np.exp(1j*ph3[0]) - np.exp(1j*ph3[1])) * (np.exp(1j*ph3[0]) - np.exp(1j*ph3[2])) * (np.exp(1j*ph3[1]) - np.exp(1j*ph3[2])))**2 / 6


def farbmittel(rr, th):                                                     # drei Quarks zusammen, Schritt 1 + r cos
    return (mass * np.prod(1 + rr * np.cos(th + ph3), 0)).mean()


def ruhend(rr):                                                             # Teil ohne die Phase
    return np.mean([farbmittel(rr, t) for t in win])


check(abs(mass.mean() - 1) < 1e-12 and abs(ruhend(math.sqrt(2))) < 1e-12 and all(abs(ruhend(x) - (1 - x*x/2)) < 1e-12 for x in (0.5, 1.0, 1.4, 1.42, 2.0))
      and abs(farbmittel(math.sqrt(2), 0.4) - math.cos(1.2) / math.sqrt(2)) < 1e-12,
      "drei Farben: ruhender Teil des Farbmittels 1 - r^2/2, null genau bei r = d/c = sqrt(2) [B]")

print(f"\n=== pruef_353b_sektoren.py: {ok}/{ok} bestanden ===")
