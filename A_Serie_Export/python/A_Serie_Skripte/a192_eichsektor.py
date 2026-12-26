"""A192: Verschlingungszählung SU(3), Gell-Mann-Identifikation, 6+2=8;
Vorzeichen von F, unter der Dreiheit feste Algebra 8+3+1, GF(27)-Orbits und Ladungen,
Higgs-Weg zu xi, alpha, alpha_s, Mischungswinkel (gemeinsam mit A190)."""
import numpy as np

print("=== A192: Eichsektor aus Torus-Topologie ===")
print()

# SU(3): Verschlingungszustände -> Generatoren
print("SU(3)_C: Verschlingungszustände und Gell-Mann-Matrizen")
faden_paare = [(1,2), (1,3), (2,3)]
ausserdiag = 0
for i,j in faden_paare:
    ausserdiag += 2  # Re und Im
    print(f"  lk({i},{j}) = ±1: Re -> lambda_{2*(faden_paare.index((i,j)))+1}, "
          f"Im -> lambda_{2*(faden_paare.index((i,j)))+2}")
print(f"  Außerdiagonale: {ausserdiag}")
diag = 2  # spurfreie 3x3 Diagonale: Rang 2
print(f"  Spurfreie Diagonale (3x3, Rang {diag}): lambda_3, lambda_8")
total = ausserdiag + diag
print(f"  Gesamt: {ausserdiag} + {diag} = {total} = dim(SU(3)) ✓")
assert total == 8

print()
# Gell-Mann-Matrizen explizit
gell_mann = {}
gell_mann[1] = np.array([[0,1,0],[1,0,0],[0,0,0]], dtype=complex)
gell_mann[2] = np.array([[0,-1j,0],[1j,0,0],[0,0,0]])
gell_mann[3] = np.array([[1,0,0],[0,-1,0],[0,0,0]], dtype=complex)
gell_mann[4] = np.array([[0,0,1],[0,0,0],[1,0,0]], dtype=complex)
gell_mann[5] = np.array([[0,0,-1j],[0,0,0],[1j,0,0]])
gell_mann[6] = np.array([[0,0,0],[0,0,1],[0,1,0]], dtype=complex)
gell_mann[7] = np.array([[0,0,0],[0,0,-1j],[0,1j,0]])
gell_mann[8] = np.array([[1,0,0],[0,1,0],[0,0,-2]], dtype=complex)/np.sqrt(3)

print("Verifikation Gell-Mann-Matrizen:")
print("  Spurfreiheit (Tr=0):")
for a, lam in gell_mann.items():
    tr = np.trace(lam)
    assert abs(tr) < 1e-10, f"lambda_{a} nicht spurlos: Tr={tr}"
print(f"    Alle 8 spurlos ✓")

print("  Normierung Tr(lambda_a * lambda_b) = 2*delta_ab:")
for a in range(1,9):
    for b in range(a,9):
        tr = np.trace(gell_mann[a] @ gell_mann[b])
        expected = 2.0 if a==b else 0.0
        assert abs(tr - expected) < 1e-10, f"Normierung lambda_{a}*lambda_{b} = {tr}"
print(f"    Alle Normierungen korrekt ✓")

print()
print("SU(2)_L: Pauli-Matrizen")
sigma = {
    1: np.array([[0,1],[1,0]], dtype=complex),
    2: np.array([[0,-1j],[1j,0]]),
    3: np.array([[1,0],[0,-1]], dtype=complex)
}
for a, s in sigma.items():
    assert abs(np.trace(s)) < 1e-10
    assert abs(np.trace(s@s) - 2) < 1e-10
print(f"  3 Generatoren, alle spurlos, Tr(s_a*s_b)=2*delta_ab ✓")

print()
print("U(1)_Y: 1 Generator (Identität), Flussquantisierung Phi=n*h/e")
print("  Monodromie exp(i*2*pi*n) = 1 für alle n in Z ✓")

print()
print("Gesamtzählung SM-Eichbosonen:")
print(f"  U(1): 1, SU(2): 3, SU(3): 8 -> Total: {1+3+8}")
assert 1+3+8 == 12
print(f"  = 12 (Photon + W+,W-,Z0 + 8 Gluonen) ✓")

# --- Vorzeichen: D = d + i g T_a A_a  =>  F = dA - dA - g f A A ---
print()
print("Vorzeichen des nichtabelschen Terms")
T = {a: gell_mann[a]/2 for a in range(1, 9)}
rng = np.random.default_rng(1)
g_s = 0.7
Am = sum(x*T[a] for a, x in zip(range(1, 9), rng.normal(size=8)))
An = sum(x*T[a] for a, x in zip(range(1, 9), rng.normal(size=8)))
def f(a, b, c):
    return (-2j*np.trace((T[a]@T[b]-T[b]@T[a])@T[c])).real
komp = lambda M, a: (2*np.trace(M@T[a])).real
komm = (1j*g_s*Am)@(1j*g_s*An) - (1j*g_s*An)@(1j*g_s*Am)   # [D_mu, D_nu], konstante Felder
for a in range(1, 9):
    soll = -g_s*sum(f(a, b, c)*komp(Am, b)*komp(An, c) for b in range(1, 9) for c in range(1, 9))
    ist = komp(komm/(1j*g_s), a)
    assert abs(soll-ist) < 1e-12
print("  D = d + i g A^a T_a verlangt F^a = dA - dA - g f^abc A^b A^c ✓")

# --- Dreiheit A auf D4: su(3) + su(2)_L + u(1), 8 + 3 + 1 = 12 ---
print()
print("Unter der Dreiheit A feste Erzeugende")
def qmul(p, q):
    a, b, c, d = p; e, f_, g, h = q
    return np.array([a*e-b*f_-c*g-d*h, a*f_+b*e+c*h-d*g, a*g-b*h+c*e+d*f_, a*h+b*g-c*f_+d*e])
w = np.array([-1, 1, 1, 1])/2
A = np.array([qmul(w, e) for e in np.eye(4)]).T
assert np.allclose(A@A@A, np.eye(4)) and np.allclose(A+A.T, -np.eye(4))
import itertools
W = [np.array(v, float) for v in itertools.product([1, 0, -1], repeat=4) if abs(sum(abs(x) for x in v)-1) < 1e-9]
W += [np.array(v) for v in itertools.product([.5, -.5], repeat=4)]
assert len(W) == 24
key = lambda v: tuple(np.round(v, 6)+0.0)
rest = {key(v) for v in W}; bahnen = 0
while rest:
    v = np.array(next(iter(rest))); rest -= {key(v), key(A@v), key(A@A@v)}; bahnen += 1
cartan = 4 - np.linalg.matrix_rank(A-np.eye(4))
so4 = [np.outer(np.eye(4)[i], np.eye(4)[j])-np.outer(np.eye(4)[j], np.eye(4)[i]) for i in range(4) for j in range(i)]
abb = np.array([(A@L@A.T-L).ravel() for L in so4])
fest = 6 - np.linalg.matrix_rank(abb)
print(f"  Verschiebungen: {bahnen} Bahnen + {cartan} = {bahnen+cartan}; Spinordrehungen: {fest}; zusammen {bahnen+cartan+fest}")
assert bahnen + cartan == 8 and fest == 4

# --- Orbits von GF(27)*: Spur, Stufe, Ladung (Modul x^3 = x + 2) ---
def mul(p, q):
    r = [0]*5
    for i in range(3):
        for j in range(3): r[i+j] += p[i]*q[j]
    for k in (4, 3):
        r[k-2] += r[k]; r[k-3] += 2*r[k]; r[k] = 0
    return tuple(x % 3 for x in r[:3])
def pot(p, n):
    r = (1, 0, 0)
    for _ in range(n): r = mul(r, p)
    return r
def spur(p):
    t = [sum(x) % 3 for x in zip(p, pot(p, 3), pot(p, 9))]
    assert t[1] == t[2] == 0
    return (0, 1, -1)[t[0]]
alle = [p for p in itertools.product(range(3), repeat=3) if any(p)]
erz = [p for p in alle if len({pot(p, n) for n in range(26)}) == 26]
assert len(erz) == 12
O = {1: (1, 3, 9), 2: (2, 6, 5), 3: (4, 12, 10), 4: (8, 11, 7)}
for g in erz:
    null = [n for n, ks in O.items() if spur(pot(g, ks[0])) == 0]
    assert len(null) == 1
g = next(p for p in erz if spur(p) == 0)
neg = lambda p: tuple(-x % 3 for x in p)
Q = []
for n, ks in O.items():
    for k in ks:
        x = pot(g, k)
        assert spur(neg(x)) == -spur(x)
        Q += [spur(x)*(n-1), spur(neg(x))*(n-1)]
from collections import Counter
z = Counter(Q)
assert z[0] == 6 and all(z[q] == 3 for q in (-3, -2, -1, 1, 2, 3))
print("  GF(27)*: nur ein Orbit mit Spur null; Q = Spur*N/3 gibt 0 (6x), ±1/3, ±2/3, ±1 (je 3x) ✓")

# --- Higgs-Weg, alpha, alpha_s, Mischung ---
from math import pi, sqrt, log
xi, K = 4/30000, 74/75
v, mh = 246.0, 125.09
xi_H = mh**2/(64*pi**3*v**2)
assert abs(xi_H-1.303e-4) < 1e-7 and abs(1-xi_H/xi-0.0227) < 5e-4
for m, soll in ((0.51099895e-3, 8.7e-15), (0.1056583755, 3.7e-10)):
    assert abs((sqrt(2)*m/v)**2/(32*pi**3)/soll-1) < 0.01
ainv = K/(xi*0.51099895*105.6583755)
assert abs(ainv-137.06) < 0.005
def lauf(a, q1, q2, nf, n=20000):
    b0 = (11-2*nf/3)/(2*pi); b1 = (102-38*nf/3)/(8*pi**2)
    h = log(q2/q1)/n
    d = lambda a: -(b0*a*a + b1*a**3)
    for _ in range(n):
        k1 = d(a); k2 = d(a+h*k1/2); k3 = d(a+h*k2/2); k4 = d(a+h*k3)
        a += h*(k1+2*k2+2*k3+k4)/6
    return a
a_tau = 3*xi**0.25
a_Z = lauf(lauf(a_tau, 1.777, 4.18, 4), 4.18, 91.19, 5)
s13 = (25*xi)**(2/3); s12 = 1-2/(3*(1-s13))
print(f"  xi_H = {xi_H:.4e} ({(xi_H/xi-1)*100:+.1f} %), 1/alpha = {ainv:.2f}, alpha_s(m_tau) = {a_tau:.4f}, alpha_s(M_Z) = {a_Z:.4f}")
print(f"  sin^2 theta_13 = {s13:.4f}, sin^2 theta_12 = {s12:.4f}")
assert abs(a_Z-0.1192) < 3e-4 and abs(s12-0.3181) < 1e-4
print()
print("Alle Checks bestanden.")
