"""
pruef_343f_zweite_schicht.py — Quantenzahlen der zweiten GF(27)*-Schicht {f₁, f₄}
Frage: Welche Quantenzahlen hätten Teilchen in der Schicht {f₁,f₄}, wenn {f₂,f₃} die Leptonen sind?
Methode: Alle Quantenzahlen aus der Galois-Algebra ableiten (Frobenius-Orbit, Z₂-Parität,
Sektorpaarung, Selbstinversion), ohne physikalische Annahme; dann interpretieren.
"""
import itertools
# Alle Aussagen leben im Exponentenraum Z₂₆ ≅ GF(27)* (Erzeuger g, Ordnung 26).
print('GF(27)* ≅ Z₂₆; Klassen nach Polynomtabelle Dok. 342\n')
# Elemente als Exponenten k ∈ Z₂₆ ; Frobenius: k → 3k ; Negation: k → k+13 ; Inversion: k → -k
frob=lambda k:(3*k)%26; neg=lambda k:(k+13)%26; inv=lambda k:(-k)%26
# Primitive Klassen = Frobenius-Orbits von Exponenten mit ggT(k,26)=1
from math import gcd
# Nummerierung nach Polynomtabelle Dok. 342: f1=x³+2x+1 {1,3,9}, f2=x³+2x²+1 {17,23,25},
# f3=x³+2x²+x+1 {5,15,19}, f4=x³+x²+2x+1 {7,11,21}
orbits=[]; names={}
for i,k in enumerate((1,17,5,7)):
    o=sorted({k,frob(k),frob(frob(k))}); orbits.append(o); names[tuple(o)]=f"f{i+1}"
print("Primitive Klassen (Frobenius-Orbits in Z₂₆*, Ordnung 26):")
for o in orbits: print(f"  {names[tuple(o)]} = {o}")
# Ordnung-13-Klassen
# g_i = Negationspartner von f_i (Polynomtabelle Dok. 342): g1=x³+2x+2, g2=x³+x²+2, g3=x³+x²+x+2, g4=x³+2x²+2x+2
orb13=[]
for i,k in enumerate((14,4,2,8)):
    o=sorted({k,frob(k),frob(frob(k))}); orb13.append(o); names[tuple(o)]=f"g{i+1}"
print("Ordnung-13-Klassen:")
for o in orb13: print(f"  {names[tuple(o)]} = {o}")

def cls(k):
    for o in orbits+orb13:
        if k in o: return names[tuple(o)]
    return "fix"
print("\nAbbildungen zwischen Klassen:")
print(f"{'Klasse':>7} {'Inversion k→−k':>16} {'Negation k→k+13':>17} {'Z₁₃-Orbit (k mod 13)':>22} {'Z₂-Parität (k mod 2)':>20}")
z13orb={1:"O1{1,3,9}",3:"O1{1,3,9}",9:"O1{1,3,9}",2:"O2{2,5,6}",5:"O2{2,5,6}",6:"O2{2,5,6}",4:"O3{4,10,12}",10:"O3{4,10,12}",12:"O3{4,10,12}",7:"O4{7,8,11}",8:"O4{7,8,11}",11:"O4{7,8,11}",0:"fix"}
for o in orbits:
    k=o[0]
    print(f"{cls(k):>7} {cls(inv(k)):>16} {cls(neg(k)):>17} {z13orb[k%13]:>22} {k%2:>20}")
print()
for o in orb13:
    k=o[0]
    print(f"{cls(k):>7} {cls(inv(k)):>16} {cls(neg(k)):>17} {z13orb[k%13]:>22} {k%2:>20}")

print("""
Ablesung [B]:
  Sektorpaarung (Inversion):  f1↔f2, f3↔f4 — zwei Paare (Dok. 343 D').
  Negation:                   f_i ↔ g_i — Ordnung 26 ↔ 13 (Dok. 343 D'').
  Z₂-Parität: alle f_i ungerade (k ungerade) → nicht im Frobenius-Fixkörper GF(3)*, aber
              im Z₂-Sektor 'Parität 1' — massiver Sektor nach Dok. 339 (Fixpunkte ±1 = Z₂).
  Z₁₃-Orbit:  f-Klassen verteilen sich auf die Z₁₃-Orbits O1..O4.
""")
# Welche Z13-Orbits tragen die beiden Schichten?
def z13set(o): return sorted({k%13 for k in o})
L=[o for o in orbits if cls(o[0]) in("f3","f4")]; S=[o for o in orbits if cls(o[0]) in("f1","f2")]
print("Schicht {f3,f4}: Z₁₃-Orbits", [z13orb[z13set(o)[0]] for o in L])
print("Schicht {f1,f2}: Z₁₃-Orbits", [z13orb[z13set(o)[0]] for o in S])
print()
# Involutionen: Sektorpaarung k→−k (GF(27)*-Inversion) und k→k⁻¹ mod 13 (Dok. 340, Majorana-Kriterium)
# Antiteilchen ist die Negation x -> -x (k -> k+13 mod 26) [SETZUNG]; k -> -k ist der Kehrwert (Dualitaet T~m=1)
orbs={"O1":[1,3,9],"O2":[2,5,6],"O3":[4,10,12],"O4":[7,8,11]}
def which(k): return next(n for n,o in orbs.items() if k%13 in o)
print("Z₁₃-Orbits unter beiden Involutionen:")
for n,o in orbs.items():
    neg=sorted({(-k)%13 for k in o}); mi=sorted({pow(k,-1,13) for k in o})
    print(f"  {n} {o}: k→−k → {which(neg[0])};   k→k⁻¹ → {which(mi[0])} {'selbstinvers' if mi==o else 'nicht selbstinvers'}")
assert sorted({pow(k,-1,13) for k in orbs["O1"]})==orbs["O1"]
assert sorted({pow(k,-1,13) for k in orbs["O3"]})==orbs["O3"]
assert sorted({pow(k,-1,13) for k in orbs["O2"]})==orbs["O4"]
print("  Kuriosität [S]: (max O1)²−1 =", 9*9-1, "= |GF(81)*|;  (max O4)²−1 =", 11*11-1, "= Δm²_atm/m_ν² (Dok. 340)")
print("""
Quantenzahlen aus der Algebra [B]:
  Schicht {f3,f4} ≙ Z₁₃-Orbits O2,O4 (zueinander invers unter k→k⁻¹)
  Schicht {f1,f2} ≙ Z₁₃-Orbits O1,O3 (selbstinvers unter k→k⁻¹)
  Beide Schichten: Z₂-Parität 1 (massiver Sektor, Dok. 339), drei Zustände je Klasse.
  Sektorpaarung k→−k (Kehrwert, Dualitaet): f1↔f2 (O1↔O3), f3↔f4 (O2↔O4).
  Antiteilchen (Negation): f_i↔g_i; keine Klasse faellt auf sich selbst → Hauptlesart Dirac,
  Majorana (k→k⁻¹) ist die zweite Lesart [S].
Zuordnung [SETZUNG] (Dok. 423):
  f1 = alle drei Neutrinos (einzige Klasse mit Spur null), f2 = Up-Quarks, f3 = Down-Quarks, f4 = geladene Leptonen.
  Dok. 340 liest an O1, O3, O4 nur die Zahlen der Neutrinomassen ab.
Korrektur: Dok. 341 legt für Leptonen nur Ordnung 26 fest, keine Klasse.
""")

print("="*66); print("Dirac oder Majorana (Dok. 340, 344, 423)"); print("="*66)
print("Alle drei Neutrinos sitzen in O1 (Dok. 423). O3 ist ebenfalls selbstinvers und traegt die geladenen")
print("Up-Quarks; die Selbstinversheit allein zeigt also kein Majorana-Teilchen an.")
print("Hauptlesart ist Dirac [S], Majorana die zweite Lesart [S].")
print("Alle vier Klassen sind besetzt: kein steriles Neutrino aus dieser Algebra.")
import math
mnu=4.54e-3
mv=[mnu, (14/3)**0.5*mnu, 11*mnu]
print("Massen (Dok. 340): "+", ".join(f"nu{i+1} {m*1000:.2f} meV" for i,m in enumerate(mv)))
mee=mv[0]*(1-0.307)*(1-0.022)+mv[1]*0.307*(1-0.022)
mee3=mee+mv[2]*0.022
assert abs(mee*1000-6.02)<0.02 and abs(mee3*1000-7.12)<0.02
print(f"m_ee zweite Lesart: {mee*1000:.1f} meV ohne nu3, {mee3*1000:.1f} meV mit allen drei (Phasen null); Hauptlesart Dirac: m_ee = 0")
print("Alle Assertions bestanden.")
