#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a075_modefunktionen.py -- Pruefskript zu A075.
Orthonormalitaet der Fourierfaktoren auf T^3 fuer (1,0,0), (1,1,0), (1,1,1);
Tabelle des Bindungsbilds; Kopplung g_T gegen Newton; Nichtabschluss gegen die
Modetabelle der geladenen Fermionen (A100, A150)."""
import itertools
import math

import numpy as np

XI = 4 / 30000
M_P = 1.220890e19                                   # GeV
M = {"e": 0.51099895e-3, "mu": 105.6583755e-3, "tau": 1.77686}   # GeV
K = {"e": (1, 0, 0), "mu": (1, 1, 0), "tau": (1, 1, 1)}
OK = True


def pruefe(name, gut, info=""):
    global OK
    OK = OK and bool(gut)
    print("   %-52s %s %s" % (name, "BESTANDEN" if gut else "FEHLGESCHLAGEN", info))


print("1  Orthonormalitaet auf T^3 (V=1)")
n = 16
x = np.arange(n) / n
X = np.meshgrid(x, x, x, indexing="ij")
phi = {l: np.exp(2j * np.pi * sum(k * c for k, c in zip(kk, X))) for l, kk in K.items()}
gram = np.array([[np.mean(np.conj(phi[a]) * phi[b]) for b in K] for a in K])
pruefe("int phi_i* phi_j d^3x = delta_ij", np.allclose(gram, np.eye(3), atol=1e-12))

print("2  Torusperiode und Bindungsbild")
LT = 1 / (M_P * XI)
pruefe("L_T = ell_P/xi = 7500 ell_P = 6,14e-16 GeV^-1", abs(LT / 6.14e-16 - 1) < 1e-3)
kin = (2 * math.pi / LT) ** 2
for (l, kk), soll in zip(K.items(), (2.5e-39, 5.3e-35, 1.0e-32)):
    nn = sum(k * k for k in kk)
    q = M[l] ** 2 / (kin * nn)
    pruefe("%-3s n=%d  kin=%.3e GeV^2  m^2/kin=%.1e" % (l, nn, kin * nn, q),
           abs(q / soll - 1) < 0.02)

print("3  Kopplung g_T = sqrt(pi) xi m/m_char, m_char = xi m_P/2")
mc = XI * M_P / 2
pruefe("m_char = %.3e GeV" % mc, abs(mc / 8.14e14 - 1) < 1e-3)
g = {l: math.sqrt(math.pi) * XI * m / mc for l, m in M.items()}
for l, m in M.items():
    pruefe("g_T(%s)^2/(4 pi) = G m^2" % l,
           abs(g[l] ** 2 / (4 * math.pi) / (m / M_P) ** 2 - 1) < 1e-12)
pruefe("g_T(mu)/g_T(e) = m_mu/m_e", abs(g["mu"] / g["e"] / (M["mu"] / M["e"]) - 1) < 1e-12)

print("4  Nichtabschluss gegen die Tabelle (9 geladene Fermionen)")
T = {"e": (4 / 3, 1.5), "mu": (16 / 5, 1), "tau": (25 / 9, 2 / 3),
     "u": (5.703, 1.5), "c": (1.978, 2 / 3), "t": (1 / 28, -1 / 3),
     "d": (12.33, 1.5), "s": (2.85, 1), "b": (1.47, 0.5)}
treffer = []
for a, b in itertools.combinations(T, 2):
    r, p = T[a][0] * T[b][0], T[a][1] + T[b][1]
    for c, (rc, pc) in T.items():
        if abs(p - pc) < 1e-9 and abs(r / rc - 1) < 0.02:
            treffer.append((a, b, c))
pruefe("(r_i r_j, p_i+p_j) trifft keine Mode (36 Paare)", not treffer, str(treffer or ""))
pruefe("m_e m_mu = %.2f MeV^2" % (M["e"] * M["mu"] * 1e6),
       abs(M["e"] * M["mu"] * 1e6 - 54.0) < 0.05)

print("\nERGEBNIS:", "BESTANDEN" if OK else "FEHLGESCHLAGEN")
raise SystemExit(0 if OK else 1)
