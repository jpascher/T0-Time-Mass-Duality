"""pruef_347_gell_mann.py — Gell-Mann-Nishijima aus der Galois-Struktur (Dok. 347)

Orbit-Zuordnung nach Dok. 346/423 (gesetzt): O1 Neutrinos, O2 Down-Quarks, O3 Up-Quarks,
O4 geladene Leptonen; Antiteilchen durch x -> -x im selben Orbit. Geprueft wird, dass die
Hyperladung Y keine Funktion des QR/NQR-Bits ist, aber aus der Stufe N = log_2 k mod 4 folgt.
Fassung vom 26.12.2026 (vorher O2 Quarks, O3 nu_2; siehe Dok. 190 R146, R206).
"""
from fractions import Fraction as F

QR13 = {k for k in range(1, 13) if any(j * j % 13 == k for j in range(1, 13))}
LOG2 = {pow(2, n, 13): n for n in range(12)}

def eindeutig(werte, name):
    assert len(werte) == 1, f"{name} nicht einheitlich: {werte}"
    return next(iter(werte))

ok = 0; n = 0
def check(cond, msg):
    global ok, n
    n += 1
    assert cond, msg
    ok += 1
    print(f"  [OK] {msg}")

# Orbits unter k -> 3k mod 13, Teilchen (gesetzt), I3, Y und Q der linkshaendigen Dubletts (SM)
ORBITS = {
    "O1": ([1, 3, 9],   "Neutrino",    F(1, 2),  F(-1),   F(0)),
    "O2": ([2, 6, 5],   "Down-Quark",  F(-1, 2), F(1, 3), F(-1, 3)),
    "O3": ([4, 12, 10], "Up-Quark",    F(1, 2),  F(1, 3), F(2, 3)),
    "O4": ([8, 11, 7],  "gel. Lepton", F(-1, 2), F(-1),   F(-1)),
}

print("Orbit-Struktur (Dok. 346)")
for name, (orb, *_) in ORBITS.items():
    check([(orb[0] * 3**i) % 13 for i in range(3)] == orb, f"{name}={orb} ist Frobenius-Orbit k->3k mod 13")
qr = {name: eindeutig({k in QR13 for k in o[0]}, name) for name, o in ORBITS.items()}
stufe = {name: eindeutig({LOG2[k] % 4 for k in o[0]}, name) for name, o in ORBITS.items()}
check(qr == {"O1": True, "O2": False, "O3": True, "O4": False}, "O1, O3 sind QR; O2, O4 sind NQR")
check(stufe == {"O1": 0, "O2": 1, "O3": 2, "O4": 3}, "Stufen N: O1 0, O2 1, O3 2, O4 3")

print("\nSatz A: Y ist keine Funktion des QR/NQR-Bits [B]")
bit = {}
for name, (_, _, _, Y, _) in ORBITS.items():
    bit.setdefault(qr[name], set()).add(Y)
check(bit[True] == {F(-1), F(1, 3)}, f"QR-Seite: Y in {sorted(map(str, bit[True]))} (Neutrino, Up-Quark)")
check(bit[False] == {F(-1), F(1, 3)}, f"NQR-Seite: Y in {sorted(map(str, bit[False]))} (gel. Lepton, Down-Quark)")
check(qr["O1"] != qr["O4"] and qr["O3"] != qr["O2"], "die Partner beider Dubletts liegen auf verschiedenen Seiten des Bits")
# dieselbe Aussage fuer die fruehere Zuordnung (Up-Quark in O2): Elektron und Up-Quark beide NQR
check(qr["O4"] == qr["O2"], "auch mit dem Up-Quark in O2 widersprechen sich Y=-1 und Y=1/3 auf der NQR-Seite")

print("\nSatz B: I3 aus dem Bit, wie Su/Sd [B]")
for name, (_, teil, I3, _, _) in ORBITS.items():
    check((F(1, 2) if qr[name] else F(-1, 2)) == I3, f"{teil:11s}: I3={I3}")

print("\nSatz C: Q = I3 + Y/2, Y als SM-Wert und aus der Stufe")
for name, (_, teil, I3, Y, Q) in ORBITS.items():
    N = stufe[name]; s = (-1)**N
    check(I3 + Y/2 == Q, f"{teil:11s}: I3={str(I3):>4}, Y={str(Y):>4}, Q={Q}")
    check((F(s, 2), F(s*(2*N-3), 3), F(s*N, 3)) == (I3, Y, Q), f"{'':11s}  aus N={N}: dieselben Werte")

print("\nSatz D: Orbit-Tabelle (Legendre, Teilchen, Y)")
for name, (orb, teil, _, Y, _) in ORBITS.items():
    print(f"  {name} {str(sorted(orb)):12} {'QR ' if qr[name] else 'NQR'} {teil:11s} Y={Y}")

print(f"\n{ok}/{n} Assertions bestanden.")
