#!/usr/bin/env python3
"""Abbildungen zu Dok. 186 (Speicherzeiten) und Dok. 055 (Bell-Werte), De und En. Aufruf: python3 abb_186_055.py [Zielordner]"""
import math, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ZIEL = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "Sources" / "figures"
plt.rcParams.update({"font.size": 8, "axes.labelsize": 9, "axes.spines.top": False, "axes.spines.right": False, "savefig.bbox": "tight", "pdf.fonttype": 42})
C = 299792458.0
O, B, G = "#C4501A", "#1F5FA8", "#6B6B6B"
tau = lambda q, lam: q * lam / (2 * math.pi * C)
def zeiten(de):
    R = [("Photon im TFLN-Ring, $Q=10^6$", "Photon in a TFLN ring, $Q=10^6$", tau(1e6, 1550e-9), "0,8 ns", O, "o"),
         ("Photon im TFLN-Ring, $Q=2{,}9\\cdot10^7$ (Zhu 2024)", "Photon in a TFLN ring, $Q=2.9\\cdot10^7$ (Zhu 2024)", tau(2.932e7, 1574e-9), "24,5 ns", O, "o"),
         ("Photon in TFLN, Materialgrenze", "Photon in TFLN, material limit", tau(1.63e8, 1550e-9), "134 ns", O, "o"),
         ("Rydberg-Zustand (Picken 2018)", "Rydberg state (Picken 2018)", 17e-6, "17 µs", B, "^"),
         ("Laserphase, 550 Hz Linienbreite", "Laser phase, 550 Hz linewidth", 1 / (math.pi * 550), "0,6 ms", G, "s"),
         ("Neutralatom, Hyperfein (Manetsch 2025)", "Neutral atom, hyperfine (Manetsch 2025)", 12.6, "12,6 s", B, "^"),
         ("Yb-Ion, hochgerechnet (Wang 2021)", "Yb ion, extrapolated (Wang 2021)", 5500, "5500 s", B, "^")]
    fig, ax = plt.subplots(figsize=(6.3, 2.7), layout="constrained")
    for i, (d, e, t, x, f, m) in enumerate(R):
        ax.plot(t, i, m, color=f, ms=7)
        ax.annotate(x if de else x.replace(",", "."), (t, i), xytext=(8, 0), textcoords="offset points", va="center")
    ax.set_xscale("log"); ax.set_xlim(1e-10, 1e6); ax.set_ylim(len(R) - .5, -.6)
    ax.set_yticks(range(len(R)), [r[0] if de else r[1] for r in R])
    ax.set_xticks([1e-9, 1e-6, 1e-3, 1, 1e3], ["1 ns", "1 µs", "1 ms", "1 s", "1000 s"]); ax.minorticks_off()
    ax.set_xlabel("Lebensdauer oder Kohärenzzeit" if de else "Lifetime or coherence time")
    fig.savefig(ZIEL / f"186_speicherzeiten_{'De' if de else 'En'}.pdf")
def bell(de):
    R = [("NV-Zentren (Hensen 2015)", "NV centres (Hensen 2015)", 2.42, .20, "2,42"),
         ("Atome (Rosenfeld 2017)", "Atoms (Rosenfeld 2017)", 2.221, .033, "2,221"),
         ("Supraleiter (Storz 2023)", "Superconductors (Storz 2023)", 2.0747, .0033, "2,075"),
         ("Photonen 810/1550 nm (Stuart 2013)", "Photons 810/1550 nm (Stuart 2013)", 2.757, .008, "2,757"),
         ("Photonen, gleiche Wellenlänge (Poh 2015)", "Photons, equal wavelength (Poh 2015)", 2.8276, .00082, "2,828")]
    fig, ax = plt.subplots(figsize=(6.3, 2.4), layout="constrained")
    ax.plot([2, 2], [-.1, 4.6], color=O, lw=2); ax.plot([math.sqrt(8)] * 2, [-.1, 4.6], "--", color=G, lw=1.2)
    ax.text(2, -.35, "lokale Modelle: 2" if de else "local models: 2", ha="center", color="#A8410F"); ax.text(math.sqrt(8), -.35, "$2\\sqrt{2}$", ha="center", color=G)
    for i, (d, e, v, f, x) in enumerate(R):
        ax.errorbar(v, i + .35, xerr=f, fmt="o", color=B, ms=6, capsize=3); links = i > 2
        ax.annotate(x if de else x.replace(",", "."), (v, i + .35), xytext=(-9, 0) if links else (0, 6), textcoords="offset points", ha="right" if links else "center", va="center" if links else "bottom")
    ax.set_ylim(4.8, -.7); ax.set_xlim(1.85, 2.95); ax.set_yticks([i + .35 for i in range(5)], [r[0] if de else r[1] for r in R])
    t = [2, 2.2, 2.4, 2.6, 2.8]; ax.set_xticks(t, [str(q).replace(".", ",") if de else str(q) for q in t])
    ax.set_xlabel("gemessener CHSH-Wert $S$ (Balken: Standardfehler)" if de else "measured CHSH value $S$ (bars: standard error)")
    fig.savefig(ZIEL / f"055_bell_{'De' if de else 'En'}.pdf")
for de in (True, False):
    zeiten(de); bell(de)
