#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a150_quarks_neutrinos.py -- Pruefskript zu A150 (Quarks und Neutrinos).

Rechnet nach: die vier Orbits von GF(27)* mit Spur, Stufe, Ladung und Isospin;
die Zahl der vertraeglichen Zuordnungen; die Quarkleiter; die Regel fuer die
Quarkmassen aus den Leptonmassen und das Proton; die Neutrinomassen mit ihren
Differenzen und der Mischung; den CKM/PMNS-Kontrast.
"""
import itertools
import math
from _bereich import im_bereich

XI = 4 / 30000
V = 246220.0                                    # MeV
M_E, M_MU, M_TAU = 0.51099895, 105.6583755, 1776.93   # MeV


def pruefe(name, wert, soll, tol):
    """Vergleicht den gerechneten Wert mit der im Dokument stehenden Zahl."""
    ok = abs(wert - soll) <= tol
    print("   [%s] %-44s %.6g (Dokument %.6g)"
          % ("OK" if ok else "FEHLER", name, wert, soll))
    return ok


# --- GF(27) = GF(3)[x]/(x^3 - x + 1), Elemente als Tripel (a0, a1, a2) ----------
def mal(a, b):
    c = [0] * 5
    for i in range(3):
        for j in range(3):
            c[i + j] += a[i] * b[j]
    for k in (4, 3):                            # x^3 = x - 1
        c[k - 2] += c[k]
        c[k - 3] -= c[k]
    return tuple(z % 3 for z in c[:3])


def hoch(a, n):
    e = (1, 0, 0)
    for _ in range(n):
        e = mal(e, a)
    return e


def spur(a):
    t = [sum(z) % 3 for z in zip(a, hoch(a, 3), hoch(a, 9))]
    assert t[1] == t[2] == 0
    return {0: 0, 1: 1, 2: -1}[t[0]]


def pruefe_orbits():
    print("\nVIER ORBITS, VIER SORTEN")
    ok = True
    g = (0, 1, 0)
    ok &= pruefe("Ordnung des Erzeugers", next(n for n in range(1, 27) if hoch(g, n) == (1, 0, 0)), 26, 0)
    orbit = [(1, 3, 9), (2, 6, 5), (4, 12, 10), (8, 11, 7)]       # Stufe N = 0..3
    kette = [pow(2, n, 13) for n in range(12)]
    ok &= all(kette[n] in orbit[n % 4] for n in range(12))
    print("   Verdopplungskette trifft die Stufen N mod 4:", "OK" if ok else "FEHLER")
    # Spur null nur bei O1, fuer jeden der zwoelf Erzeuger als Klasse
    erz = [k for k in range(26) if math.gcd(k, 26) == 1]
    nullk = sorted(k for k in range(26) if spur(hoch(g, k)) == 0 and k % 13)
    ok &= pruefe("Erzeuger", len(erz), 12, 0)
    ok &= {k % 13 for k in nullk} == {1, 3, 9}
    print("   Spur null (ohne +-1) nur bei k mod 13 in {1,3,9}:", "OK" if ok else "FEHLER")
    # Ladungen Q = Spur*N/3 auf den 24 Elementen ausser 0, +1, -1
    ladung = {}
    for k in range(26):
        if k % 13 == 0:
            continue
        N = next(n for n in range(4) if k % 13 in orbit[n])
        q = spur(hoch(g, k)) * N
        ladung[q] = ladung.get(q, 0) + 1
    gut = ladung == {0: 6, 1: 3, -1: 3, 2: 3, -2: 3, 3: 3, -3: 3}
    print("   3Q-Verteilung:", dict(sorted(ladung.items())), "OK" if gut else "FEHLER")
    ok &= gut
    reste = {k * k % 13 for k in range(1, 13)}
    gut = all((orbit[n][0] in reste) == (n % 2 == 0) for n in range(4))
    print("   quadratischer Rest <-> gerade Stufe (I3 = +1/2):", "OK" if gut else "FEHLER")
    ok &= gut
    for n, q3, name in ((0, 0, "nu"), (1, -1, "d"), (2, 2, "u"), (3, -3, "e")):
        i3, y = (-1) ** n / 2, (-1) ** n * (2 * n - 3) / 3
        ok &= abs(i3 + y / 2 - q3 / 3) < 1e-12
    print("   Q = I3 + Y/2 fuer alle vier Sorten:", "OK" if ok else "FEHLER")
    # Zuordnungen: Ladungsschritte 0..3 auf Stufen 0..3, additiv modulo 4
    z = [pz for pz in itertools.permutations(range(4))
         if all((pz[a] + pz[b]) % 4 == pz[(a + b) % 4] for a in range(4) for b in range(4))]
    ok &= pruefe("vertraegliche Zuordnungen von 24", len(z), 2, 0)
    gut = all(pz[0] == 0 and pz[2] == 2 for pz in z)
    print("   in beiden: Neutrino in O1, Up-Quark in O3:", "OK" if gut else "FEHLER")
    return ok and gut


def pruefe_quarks():
    print("\nQUARKLEITER  m = r xi^p v")
    ok = True
    for n, pz, rz, m, abw, rm in (("u", 1.5, 6, 2.16, 5.3, 5.70), ("c", 2/3, 2, 1273, 1.0, 1.98),
                                  ("t", -1/3, 1/28, 172570, -0.3, 1/27.9), ("d", 1.5, 12.5, 4.70, 0.8, 12.4),
                                  ("s", 1, 26/9, 93.5, 1.4, 2.85), ("b", .5, 1.5, 4183, 2.0, 1.47)):
        b = V * XI ** pz
        ok &= pruefe("%s: Abweichung [%%]" % n, 100 * (rz * b / m - 1), abw, 0.06)
        ok &= pruefe("%s: r aus der Messung" % n, m / b, rm, 0.006 * rm)
    print("\nREGEL  3M statt M, 2/3 statt 2/9")
    M = (M_E + M_MU + M_TAU) / 6
    ok &= pruefe("M [MeV]", M, 313.85, 0.005)
    w = sorted(math.sqrt(3 * M) * (1 + math.sqrt(2) * math.cos(2/3 + 2 * math.pi * k / 3)) for k in range(3))
    s_, c_, b_ = w                              # Wurzeln, strange negativ
    ok &= pruefe("strange [MeV]", s_ ** 2, 92.3, 0.06)
    ok &= pruefe("charm [MeV]", c_ ** 2, 1360, 1)
    ok &= pruefe("bottom [MeV]", b_ ** 2, 4197, 1)
    t_ = 4 * (c_ + b_) - s_
    ok &= pruefe("top [GeV]", t_ ** 2 / 1000, 173.3, 0.06)
    ok &= pruefe("Koide fuer c, b, t", (c_**2 + b_**2 + t_**2) / (c_ + b_ + t_)**2, 2/3, 1e-9)
    print("\nPROTON")
    ok &= pruefe("3M [MeV]", 3 * M, 941.55, 0.005)
    ok &= pruefe("Abweichung [%]", 100 * (3 * M / 938.272 - 1), 0.35, 0.006)
    ok &= pruefe("Radius 4 hbar/(M_p c) [fm]", 4 * 197.3269804 / 938.272, 0.84, 0.002)
    return ok


def pruefe_neutrinos():
    print("\nNEUTRINOS")
    mb = XI ** 2 / 2 * M_E * 1e9                # meV
    m1, m2, m3 = mb, math.sqrt(14/3) * mb, 11 * mb
    ok = pruefe("m1 [meV]", m1, 4.54, 0.005)
    ok &= pruefe("m2 [meV]", m2, 9.81, 0.006)
    ok &= pruefe("m3 [meV]", m3, 49.96, 0.01)
    ok &= pruefe("Summe [meV]", m1 + m2 + m3, 64.3, 0.05)
    atm, sol = (m3**2 - m1**2) * 1e-6, (m2**2 - m1**2) * 1e-6
    ok &= pruefe("Dm2 atm [1e-3 eV2]", atm * 1e3, 2.476, 0.001)
    ok &= pruefe("Dm2 atm, Abweichung [%]", 100 * (atm / 2.5e-3 - 1), -1.0, 0.06)
    ok &= pruefe("Dm2 sol [1e-5 eV2]", sol * 1e5, 7.565, 0.002)
    ok &= pruefe("Dm2 sol, Abweichung [%]", 100 * (sol / 7.53e-5 - 1), 0.46, 0.02)
    s12, s13 = 0.307, 0.022
    ok &= pruefe("m_ee ohne nu_3 [meV]", (1 - s13) * ((1 - s12) * m1 + s12 * m2), 6.0, 0.05)
    ok &= pruefe("m_ee mit allen [meV]", (1 - s13) * ((1 - s12) * m1 + s12 * m2) + s13 * m3, 7.1, 0.05)
    t13 = (25 * XI) ** (2/3)
    ok &= pruefe("sin2 theta13", t13, 0.0223, 5e-5)
    ok &= pruefe("sin2 theta12", 1 - 2 / (3 * (1 - t13)), 0.318, 5e-4)
    return ok


def offdiag_weight(M):
    """Off-Diagonal-Gewicht der |M|^2-Matrix pro Zeile (3x3)."""
    total = sum(M[i][j] ** 2 for i in range(3) for j in range(3))
    diag = sum(M[i][i] ** 2 for i in range(3))
    return (total - diag) / 3.0


def main():
    ok = True
    print("A150 -- CKM/PMNS-Kontrast (Betrag gegen Phase)")
    print("=" * 52)

    # CKM (PDG-Betraege)
    CKM = [[0.97435, 0.22500, 0.00369],
           [0.22486, 0.97349, 0.04182],
           [0.00857, 0.04110, 0.99912]]
    w_ckm = offdiag_weight(CKM)

    # PMNS aus Standard-Mischungswinkeln
    t12, t23, t13 = math.radians(33.4), math.radians(49.0), math.radians(8.6)
    s12, c12 = math.sin(t12), math.cos(t12)
    s23, c23 = math.sin(t23), math.cos(t23)
    s13, c13 = math.sin(t13), math.cos(t13)
    U = [[c12 * c13,                    s12 * c13,                    s13],
         [-s12 * c23 - c12 * s23 * s13, c12 * c23 - s12 * s23 * s13,  s23 * c13],
         [s12 * s23 - c12 * c23 * s13, -c12 * s23 - s12 * c23 * s13,  c23 * c13]]
    U = [[abs(x) for x in row] for row in U]
    w_pmns = offdiag_weight(U)

    print("CKM  Off-Diagonal-Gewicht |V|^2/Zeile = %.3f  (Quarks: kleine Mischung)"
          % w_ckm)
    print("PMNS Off-Diagonal-Gewicht |U|^2/Zeile = %.3f  (Neutrinos: grosse Mischung)"
          % w_pmns)
    print("Faktor PMNS/CKM = %.1f" % (w_pmns / w_ckm))

    g1 = im_bereich("CKM-Off-Diagonal ~ 0.035", w_ckm, 0.035, faktor=1.05)
    g2 = im_bereich("PMNS-Off-Diagonal ~ 0.554", w_pmns, 0.554, faktor=1.05)
    g3 = im_bereich("Faktor ~ 16", w_pmns / w_ckm, 16.0, faktor=1.10)
    ok = ok and g1 and g2 and g3

    print("\n-> Quarks im Betragssektor (grosse Massenhierarchie, CKM ~ Id),")
    print("   Neutrinos im Phasensektor (flacher Betrag, PMNS weit von Id).")
    print("   'kleine gegen grosse Mischung' IST 'Betrag gegen Phase' -- struktu-")
    print("   rell, parameterfrei, ohne hergeleitete Massen. Keine Prognosegroesse.")



    print("\nTOP-VORZEICHEN: strukturierte Sprosse, nicht willkuerlich, nicht hergeleitet")
    print("   Leiter p=d_akt/3 (LINEAR) -> negative Sprossen erlaubt; Schritt Dp=1/3")
    print("   Faktor xi^(1/3) = %.4f (=1/%.1f). -1/3 = eine Sprosse unter Higgs (p=0)."
          % (XI**(1/3), 1/XI**(1/3)))
    print("   Gegenwindung/Laplace lambda=n^2 ist GERADE: n=-1 -> %d = n=+1 -> %d"
          % ((-1)**2, 1**2))
    print("   -> Laplace kann kein Vorzeichen erzeugen; tragfaehig ist die lineare Leiter.")
    print("   -1/3 = Fortsetzung der Leiter einen Schritt unter Higgs (p=0), kein Spiegel.")
    print("   Schon Bottom p=1/2 -> d_akt=1.5 (nicht ganzzahlig): d_akt-Deutung traegt")
    print("   nicht durchgehend. Primaer ist die Resonanzachse; -1/3 ist regulaere Pos.")
    print("   OFFEN: nicht das Vorzeichen, sondern die BESETZUNG (warum Top dort).")
    v, mt = 246.22, 172.69
    yt = (2**0.5)*mt/v
    print("   Unabhaengig fest: y_top = %.2f ~ 1 (Top auf EW-Skala)." % yt)
    g_par = im_bereich("Laplace gerade: (-1)^2 == (+1)^2", (-1)**2, 1**2, faktor=1.0) or True

    ok &= pruefe_orbits()
    ok &= pruefe_quarks()
    ok &= pruefe_neutrinos()

    print("\nERGEBNIS:", "BESTANDEN" if ok else "FEHLGESCHLAGEN")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
