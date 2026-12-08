#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a165_phi_qft.py -- Pruefskript zu A165.
Prueft: die Periodenfindung fuer N = 15, 21, 33, 77, 143 als klassische
Ordnungssuche (Ordnung, ggT, Faktoren), das Versagen der Basis 2 bei N = 33,
die phi-Abdeckung der Perioden (nur Lucas-nahe Werte) und die
Kettenbruchbedingung des Hauptsatzes von Dok. 147 (nur r = 2).
Standardbibliothek."""
import math
from _bereich import identitaet

PHI = (1 + math.sqrt(5)) / 2


def ordnung(a, n):
    k = 1
    while pow(a, k, n) != 1:
        k += 1
    return k


def main():
    ok = True
    print("PRUEFUNG 1  Periodenfindung (klassische Ordnungssuche, r <= 100)")
    for n, a, p, q in [(15, 2, 3, 5), (21, 8, 3, 7), (33, 5, 3, 11), (77, 2, 7, 11), (143, 2, 11, 13)]:
        r = ordnung(a, n)
        h = pow(a, r // 2, n)
        fak = sorted({math.gcd(h - 1, n), math.gcd(h + 1, n)})
        print("   N=%4d  a=%d  r=%3d  Faktoren %s" % (n, a, r, fak))
        ok = identitaet("N=%d zerlegt" % n, float(fak == [p, q] and r <= 100), 1.0) and ok
    print("   Erfolgsquote 5/5 -- aus der klassischen Suche, nicht aus der phi-QFT")

    print("\nPRUEFUNG 2  N = 33 mit Basis 2")
    h = pow(2, 5, 33)
    print("   Ordnung %d, 2^5 mod 33 = %d (= -1), ggT %d und %d"
          % (ordnung(2, 33), h, math.gcd(h - 1, 33), math.gcd(h + 1, 33)))
    ok = identitaet("Basis 2 versagt bei N = 33", float(h == 32), 1.0) and ok

    print("\nPRUEFUNG 3  phi-Abdeckung: |phi^k - r| < 1/2 fuer r in [2, 100]")
    nah = sorted({r for r in range(2, 101) for k in range(15) if abs(PHI ** k - r) < 0.5})
    print("   getroffen:", nah, "(%d von 99)" % len(nah))
    ok = identitaet("nur Lucas-nahe Perioden", float(nah == [2, 3, 4, 7, 11, 18, 29, 47, 76]), 1.0) and ok

    print("\nPRUEFUNG 4  Kettenbruchbedingung 0,2/r < 1/(2 r^2)")
    gilt = [r for r in range(2, 101) if 0.2 / r < 1 / (2 * r * r)]
    print("   erfuellt fuer r =", gilt)
    ok = identitaet("nur r = 2", float(gilt == [2]), 1.0) and ok

    print("\nERGEBNIS:", "BESTANDEN" if ok else "FEHLGESCHLAGEN")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
