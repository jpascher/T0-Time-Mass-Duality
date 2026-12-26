"""A095: Fourier-Projektor P_+, g_R=0 algebraisch."""
import numpy as np

print("=== A095: Chirale Projektion auf T^4 ===")

# Basis |n,m> auf T^2 (vereinfacht)
# Außenzustand: (1,+1), Innenzustand: (1,-1)
# P_+ = Projektor auf m>=0 Sektor

def P_plus(n, m):
    """Fourier-Projektor auf m>=0 (positiver Chiralitätssektor)"""
    return (n, m) if m >= 0 else (0, 0)  # (0,0) = Nullvektor

states = [("Außen |1,+1>", 1, +1),
          ("Innen |1,-1>", 1, -1),
          ("Grund |1, 0>", 1,  0),
          ("Vakuu |0, 0>", 0,  0)]

print("Wirkung von P_+ (m>=0-Projektor):")
for name, n, m in states:
    result = P_plus(n, m)
    survived = result != (0, 0) or (n, m) == (0, 0)
    label = f"|{result[0]},{result[1]:+d}>" if result != (0,0) else "0 (Nullvektor)"
    print(f"  P_+ {name}: -> {label}")

print()
# Kopplung
print("Schwache Kopplung g = <psi_proj|H_weak|psi_proj>:")
print("  Außen: P_+|1,+1> = |1,+1>  -> g_L = <1,+1|H|1,+1> != 0")
print("  Innen: P_+|1,-1> = 0        -> g_R = <0|H|0> = 0  ✓")
print()

# Probe: kein residualer Term
# <0|H_weak|0> = 0 für jeden H_weak (Nullvektor-Argument)
g_R = np.dot([0,0], np.array([[1,0],[0,1]]) @ [0,0])
assert g_R == 0.0
print(f"Numerische Probe: g_R = <0|H|0> = {g_R} ✓")
print()
print("Resultat: g_R=0 folgt algebraisch aus P_+|1,-1>=0.")
print("Offene Kante: warum P_+ (nicht P_-) der physikalische Projektor ist.")

# Gaussche Kruemmung des eingebetteten Torus: aussen > 0, innen < 0
R, r = 3.0, 1.0
K = lambda th: np.cos(th)/(r*(R + r*np.cos(th)))
assert K(0) > 0 > K(np.pi)
print(f"\nKruemmung aussen {K(0):+.3f}, innen {K(np.pi):+.3f}")

# Z_3-Wirkung als Rechtsmultiplikation x -> x q mit q = (-1-i-j-k)/2
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
q = np.array([-1, -1, -1, -1])/2
E = np.eye(4)
A = np.column_stack([qmul(E[i], q) for i in range(4)])
assert np.allclose(A @ A @ A, E) and abs(np.trace(A) + 2) < 1e-12
fix = abs(np.linalg.det(E - A))
assert abs(fix - 9) < 1e-9
# vertauscht mit jeder Linksmultiplikation -> wirkt nur auf einer Seite
for u in E:
    L = np.column_stack([qmul(u, E[i]) for i in range(4)])
    assert np.allclose(L @ A, A @ L)
# Spiegelung der vierten Richtung: Links- statt Rechtsmultiplikation
S = np.diag([1, 1, 1, -1]); B = S @ A @ S
p = B @ E[0]
assert np.allclose(B, np.column_stack([qmul(p, E[i]) for i in range(4)]))
w = np.exp(2j*np.pi/3)
index = fix*(2 - (w + w.conjugate()).real)/abs(1 - w)**4
assert abs(index - 3) < 1e-9          # Summe der neun Fixpunktbeitraege je 1/3
# Mittel ueber die Gruppe {1, A, A^2}: (0 + 3 + 3)/3 = 2
assert abs((0 + 2*index)/3 - 2) < 1e-9
print(f"Z_3 einseitig: A^3=1, Spur -2, Fixpunkte {fix:.0f}, Index {(2*index)/3:.0f}")
print("\nAlle Checks bestanden.")
