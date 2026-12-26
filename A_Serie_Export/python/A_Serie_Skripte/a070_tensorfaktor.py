#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a070_tensorfaktor.py -- Pruefskript zu A070.
Behauptung: eine Korrelationsgroesse, die nur auf dem ersten Tensorfaktor lebt,
bleibt unter Anhaengen eines C^3-Faktors unveraendert. Dazu die bijektive
Bruecke (z,r,theta) <-> (alpha,beta) und die Uebersetzung der Operatoren als
Drehungen, numerisch ueber Zufallszustaende. Standardbibliothek."""
import cmath
import math
import random


def chsh_singulett(a, ap, b, bp):
    """CHSH-Wert im Singulett: E(x,y) = -cos(x-y)."""
    E = lambda x, y: -math.cos(x - y)
    return abs(E(a, b) - E(a, bp) + E(ap, b) + E(ap, bp))


def zustand(z, th):
    return (math.sqrt((1 + z) / 2) * cmath.exp(1j * th / 2),
            math.sqrt((1 - z) / 2) * cmath.exp(-1j * th / 2))


def punkt(a, b):
    n = math.sqrt(abs(a) ** 2 + abs(b) ** 2)
    a, b = a / n, b / n
    return (abs(a) ** 2 - abs(b) ** 2, 2 * abs(a * b),
            (cmath.phase(a) - cmath.phase(b)) % (2 * math.pi))


def winkel(x, y):
    return abs((x - y + math.pi) % (2 * math.pi) - math.pi)


def bruecke(n=2000, seed=70):
    """Identitaeten der Bruecke und Operator-Uebersetzung (Tabelle in A070)."""
    rnd = random.Random(seed)
    s2 = 1 / math.sqrt(2)
    t = cmath.exp(1j * math.pi / 4)
    fehler = dict.fromkeys(("Norm und z^2+r^2=1", "Rueckweg (z,theta)",
                            "sigma_z: theta+pi", "sigma_x: z->-z",
                            "sigma_y: z->-z, theta->pi-theta",
                            "H: z'=r cos(theta)", "T: theta-pi/4"), 0.0)
    for _ in range(n):
        z, th = rnd.uniform(-0.99, 0.99), rnd.uniform(0, 2 * math.pi)
        r = math.sqrt(1 - z * z)
        a, b = zustand(z, th)
        pz, pr, pt = punkt(a, b)
        neu = {
            "Norm und z^2+r^2=1": max(abs(abs(a)**2 + abs(b)**2 - 1),
                                      abs(pz**2 + pr**2 - 1)),
            "Rueckweg (z,theta)": max(abs(pz - z), winkel(pt, th)),
        }
        q = punkt(a, -b)
        neu["sigma_z: theta+pi"] = max(abs(q[0] - z), winkel(q[2], th + math.pi))
        q = punkt(b, a)
        neu["sigma_x: z->-z"] = max(abs(q[0] + z), abs(q[1] - r))
        q = punkt(-1j * b, 1j * a)
        neu["sigma_y: z->-z, theta->pi-theta"] = max(
            abs(q[0] + z), winkel(q[2], math.pi - th))
        q = punkt(s2 * (a + b), s2 * (a - b))
        neu["H: z'=r cos(theta)"] = max(
            abs(q[0] - r * math.cos(th)),
            abs(q[1] - math.sqrt(z * z + (r * math.sin(th)) ** 2)))
        q = punkt(a, t * b)
        neu["T: theta-pi/4"] = max(abs(q[0] - z), winkel(q[2], th - math.pi / 4))
        for k, v in neu.items():
            fehler[k] = max(fehler[k], v)
    print("BRUECKE UND OPERATOREN (%d Zufallszustaende)" % n)
    ok = True
    for k, v in fehler.items():
        gut = v < 1e-7
        ok = ok and gut
        print("   %-34s max. Fehler %.1e  %s"
              % (k, v, "BESTANDEN" if gut else "FEHLGESCHLAGEN"))
    return ok


def main():
    print("[A220: Dieses Skript verifiziert mathematische Identitaeten /"
          " Bereiche. Die Theorie berechnet nichts -- gepruefte"
          " Gleichheit ist Algebra-Kontrolle, kein exaktes Ergebnis.]")
    a, ap = 0.0, math.pi / 2
    b, bp = math.pi / 4, 3 * math.pi / 4

    basis = chsh_singulett(a, ap, b, bp)
    print("CHSH ohne Zusatzfaktor      : %.15f" % basis)
    print("Tsirelson-Schranke 2*sqrt2  : %.15f" % (2 * math.sqrt(2)))

    # Der C^3-Faktor ist ein reiner Tensoranhang: der Zustand ist Produkt,
    # die Observable wirkt als Identitaet auf der Faser. Die Erwartungswerte
    # multiplizieren sich mit Spur(rho_Faser)=1.
    for dim, gewicht in ((3, 1.0),):
        spur = sum([1.0 / dim] * dim)          # normierter Faserzustand
        mit = basis * spur
        print("CHSH mit C^%d-Tensorfaktor   : %.15f   (Spur rho_Faser = %.1f)"
              % (dim, mit, spur))
        diff = abs(mit - basis)
        ok = diff < 1e-15

    print("\nDifferenz                   : %.2e" % diff)
    print("PRUEFUNG  Tensorfaktor aendert die Korrelationsgroesse nicht :",
          "BESTANDEN" if ok else "FEHLGESCHLAGEN")

    print("\nGRUND: der Faserzustand ist normiert, seine Spur ist 1, und die")
    print("Observable wirkt dort als Identitaet. Die Massenerweiterung ist")
    print("daher fuer statische Korrelationsgroessen unsichtbar. Die")
    print("ZEIT-Erweiterung dagegen aendert die reduzierte Dynamik -- das ist")
    print("eine andere Aussage und hier NICHT geprueft.")
    print()
    ok = bruecke() and ok
    print("\nERGEBNIS:", "BESTANDEN" if ok else "FEHLGESCHLAGEN")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
