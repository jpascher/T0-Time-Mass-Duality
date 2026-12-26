#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a075_bruecke.py -- Pruefskript zu A075.
Brueckenformel fuer zufaellige Koeffizienten (endlicher Sektor, euklidische
Signatur, verschwindender Randterm), Schroedinger-Limes der Dispersion und der
Skalenlauf der Kopplung."""
import numpy as np

XI = 4 / 30000
OK = True


def pruefe(name, gut, info=""):
    global OK
    OK = OK and bool(gut)
    print("   %-52s %s %s" % (name, "BESTANDEN" if gut else "FEHLGESCHLAGEN", info))


print("1  Brueckenformel: 1/2 int (d delta_m)^2 = 1/2 <psi|Phi^2|psi>")
# Eigenmoden sqrt(2) cos(m_i x) auf [0, 2 pi]: normiert, -d^2 phi = m_i^2 phi,
# Randterm null (periodisch).
rng = np.random.default_rng(75)
N = 4096
x = 2 * np.pi * np.arange(N) / N
m = np.array([1, 2, 3, 5, 8])
phi = np.sqrt(2) * np.cos(np.outer(m, x))
pruefe("Moden orthonormal", np.allclose(phi @ phi.T / N, np.eye(len(m))))
worst = 0.0
for _ in range(200):
    a = rng.normal(size=len(m))
    feld = a @ phi
    abl = np.fft.irfft(1j * np.arange(N // 2 + 1) * np.fft.rfft(feld), N)
    links = 0.5 * np.mean(abl ** 2)
    Phi = np.diag(m.astype(float))
    rechts = 0.5 * a @ Phi @ Phi @ a
    worst = max(worst, abs(links / rechts - 1))
pruefe("200 zufaellige Saetze (a_i)", worst < 1e-10, "max. rel. Fehler %.1e" % worst)

print("2  Schroedinger-Limes: sqrt(k^2+m^2) -> m + k^2/(2m)")
me = 0.511
for k in (0.01, 0.1, 0.5):
    rel, nr = np.hypot(k, me), me + k * k / (2 * me)
    print("   k=%.2f MeV: relativ %.6f, Naeherung %.6f, Abw. %.1e" % (k, rel, nr, nr / rel - 1))
pruefe("k << m: Abweichung < 1e-6", abs((me + 1e-4 / (2 * me)) / np.hypot(0.01, me) - 1) < 1e-6)

print("3  Skalenlauf: Loesung von d(1/alpha)/dL = -b0/(2 pi) (1 + xi L)")
b0, L = 4 / 3, np.linspace(0, 12, 200001)
f = b0 / (2 * np.pi) * (1 + XI * L)
num = -np.sum((f[1:] + f[:-1]) / 2 * np.diff(L))
formel = -b0 / (2 * np.pi) * L[-1] - b0 * XI / (4 * np.pi) * L[-1] ** 2
pruefe("Formel in A075 = numerisches Integral", abs(num / formel - 1) < 1e-9)

print("\nERGEBNIS:", "BESTANDEN" if OK else "FEHLGESCHLAGEN")
raise SystemExit(0 if OK else 1)
