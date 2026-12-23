#!/usr/bin/env python3
"""
Prüfskript zu Dok. 186/187 (Kohärenzzeit in TFLN) und Dok. 055 (Bell-Schranke 2 + epsilon).

Teil A  Lebensdauer eines Photons im Resonator, tau = Q lambda / (2 pi c), aus gemessenen Güten;
        nötige Güte für 1 ms; Gegenprobe über die Dämpfung; Vergleich mit der besten Faser;
        Phasendiffusion eines schmalbandigen Lasers.
Teil B  epsilon aus Dok. 055 für 810/1550 nm; alle 16 lokalen Strategien; nötiger Anteil p
        fernabhängiger Läufe, S <= 2 + 2p; simuliertes Experiment lokal gegen gekoppelt (Dok. 401).

Messwerte (Quellen):
  Q = 2,932e7 bei 1574 nm, 6,4 MHz, 1,3 dB/m   Zhu u. a. 2024, arXiv:2402.16161
  Q ~ 1e8 bei 1550 nm                          Gao u. a. 2021, arXiv:2106.14407
  Materialgrenze 1,63e8                        angegeben in Zhu u. a. 2024
  0,091 dB/km Hohlkernfaser, 0,14 dB/km Quarz  Petrovich u. a. 2025, doi:10.1038/s41566-025-01747-5
  Laserlinie 550 Hz (intrinsisch)              arXiv:2407.00269
  S = 2,757(8) bei 810/1550 nm                 Stuart u. a. 2013, doi:10.1103/PhysRevA.88.012301
  S = 2,0747(33), lückenlos                    Storz u. a. 2023, doi:10.1038/s41586-023-05885-0
Annahmen: Gruppenindex 2,2 (TFLN), 1,468 (Quarz), 1,0 (Hohlkern); Ring mit 100 GHz Umlauffrequenz.

Aufruf: python3 pruef_186_055_kohaerenz_bell.py   (numpy; wenige Sekunden)
"""
import itertools
import math
import sys

import numpy as np

rng = np.random.default_rng(186055)
c, G, HBAR, EV = 299792458.0, 6.67430e-11, 1.054571817e-34, 1.602176634e-19
EP_EV, HC_EVNM = 1.220890e28, 1239.841984
ergebnisse = []


def pruefe(name, ok, info=""):
    ergebnisse.append(bool(ok))
    print(f"  [{'OK ' if ok else 'FEHLER'}] {name}" + (f"  ({info})" if info else ""))


def lebensdauer(q, lam):
    return q * lam / (2 * math.pi * c)


def tau_aus_daempfung(db_pro_m, n_g):
    return 10 / math.log(10) / db_pro_m * n_g / c


print("Teil A: Lebensdauer im Resonator (Dok. 186, 187)")
t186, tzhu = lebensdauer(1e6, 1550e-9), lebensdauer(2.932e7, 1574e-9)
tgao, tmat = lebensdauer(1e8, 1550e-9), lebensdauer(1.63e8, 1550e-9)
pruefe("A1 Güte aus Dok. 186 (1e6): unter 1 ns", t186 < 1e-9, f"{t186*1e9:.2f} ns")
pruefe("A2 Zhu 2024: 24,5 ns, Linienbreite passt zu gemessenen 6,4 MHz",
       abs(1 / (2 * math.pi * tzhu) / 6.4e6 - 1) < 0.03, f"{tzhu*1e9:.1f} ns")
pruefe("A3 Gegenprobe über 1,3 dB/m", abs(tau_aus_daempfung(1.3, 2.2) / tzhu - 1) < 0.1,
       f"{tau_aus_daempfung(1.3, 2.2)*1e9:.1f} ns")
pruefe("A4 Q = 1e8 und Materialgrenze bleiben unter 0,2 µs", tgao < tmat < 2e-7,
       f"{tgao*1e9:.0f} und {tmat*1e9:.0f} ns")
q_ms = 2 * math.pi * c * 1e-3 / 1550e-9
pruefe("A5 1 ms verlangt mehr als das 1000-fache der Materialgrenze", q_ms / 1.63e8 > 1000,
       f"Q = {q_ms:.2e}, Faktor {q_ms/1.63e8:.0f}")
hohl, quarz = tau_aus_daempfung(0.091e-3, 1.0), tau_aus_daempfung(0.14e-3, 1.468)
pruefe("A6 auch die beste Faser bleibt unter 1 ms", max(hohl, quarz) < 1e-3,
       f"{hohl*1e6:.0f} und {quarz*1e6:.0f} µs")
umlauf = 1 / 100e9
leben = rng.geometric(1 - math.exp(-umlauf / tzhu), 1_000_000) * umlauf
pruefe("A7 Simulation, 1e6 Photonen Umlauf für Umlauf", abs(leben.mean() / tzhu - 1) < 0.005,
       f"Mittel {leben.mean()*1e9:.2f} ns, längstes {leben.max()*1e9:.0f} ns")
t = np.linspace(0, 2e-3, 401)
phase = np.cumsum(rng.normal(0, math.sqrt(2 * math.pi * 550 * (t[1] - t[0])), (20000, 400)), axis=1)
koh = np.abs(np.exp(1j * phase).mean(axis=0))
t_laser = t[1:][np.argmax(koh < math.exp(-1))]
pruefe("A8 Laserphase bei 550 Hz: rund 0,6 ms (Trägerwelle, kein gespeichertes Photon)",
       abs(t_laser * math.pi * 550 - 1) < 0.05, f"{t_laser*1e3:.2f} ms")

print("Teil B: Bell-Schranke 2 + epsilon (Dok. 055)")
beta = 2 * G * 1e-3 / (10 * c**2)                       # 1 g in 10 m Abstand wie in Dok. 055
dT = abs(810 - 1550) / HC_EVNM                          # |1/w1 - 1/w2| in 1/eV
eps = dT * beta                                         # alpha_corr = 1 eV
pruefe("B1 epsilon bei 810/1550 nm unter 1e-30", eps < 1e-30, f"{eps:.1e} für alpha_corr = 1 eV")
pruefe("B2 alpha_corr müsste für S = 2,757 weit über der Planck-Energie liegen",
       0.757 / eps / EP_EV > 100, f"{0.757/eps/EP_EV:.0f} E_P")
pruefe("B3 Zeitverzögerung aus Dok. 055", abs(beta / 2 * HBAR / EV / 5e-47 - 1) < 0.05,
       f"{beta/2*HBAR/EV:.1e} s")


def form(e):
    """Linke Seite der Ungleichung in Dok. 055."""
    return abs(e[0, 0] - e[0, 1]) + abs(e[1, 0] + e[1, 1])


vorz = list(itertools.product((1, -1), repeat=2))
werte = {int(form(np.outer(a, b))) for a in vorz for b in vorz}
pruefe("B4 alle 16 lokalen Strategien geben genau 2", werte == {2}, str(werte))


def s_mit_fernanteil(p, n=1_000_000):
    e = np.ones((2, 2))
    e[0, 1] = np.where(rng.random(n) < p, -1, 1).mean()
    return form(e)


for name, s in (("Storz 2023", 2.0747), ("Stuart 2013", 2.757), ("Tsirelson", 2 * math.sqrt(2))):
    p = (s - 2) / 2
    s_sim = s_mit_fernanteil(p)
    pruefe(f"B5 {name}: S = {s:.4f} braucht mindestens den Anteil p = {p:.3f}", abs(s_sim - s) < 0.006,
           f"Simulation {s_sim:.4f}")

winkel = [(0, math.pi / 4), (0, 3 * math.pi / 4), (math.pi / 2, math.pi / 4), (math.pi / 2, 3 * math.pi / 4)]
V, n = 2.757 / (2 * math.sqrt(2)), 32808                # n je Einstellung: Fehler 0,008 wie bei Stuart


def experiment(gekoppelt):
    e = []
    for a, b in winkel:
        if gekoppelt:                                   # Dok. 230/401: B = sgn(z - lambda)
            A = np.where(rng.random(n) < 0.5, 1, -1)
            B = np.where(-A * V * math.cos(a - b) > rng.uniform(-1, 1, n), 1, -1)
        else:
            phi = rng.uniform(0, 2 * math.pi, n)
            A, B = np.sign(np.cos(a - phi)), -np.sign(np.cos(b - phi))
        e.append((A * B).mean())
    return abs(e[0] - e[1]) + abs(e[2] + e[3])


lokal = np.array([experiment(False) for _ in range(200)])
gekop = np.array([experiment(True) for _ in range(200)])
pruefe("B6 lokales Modell: kein Lauf in der Nähe von 2,757", lokal.max() < 2.05,
       f"Mittel {lokal.mean():.3f}, größter Wert {lokal.max():.3f}")
pruefe("B7 Kopplungsregel aus Dok. 401 mit Sichtbarkeit 0,975 trifft 2,757", abs(gekop.mean() - 2.757) < 0.003,
       f"Mittel {gekop.mean():.3f} ± {gekop.std():.3f}")

print(f"\nErgebnis: {sum(ergebnisse)}/{len(ergebnisse)} bestanden")
sys.exit(0 if all(ergebnisse) else 1)
