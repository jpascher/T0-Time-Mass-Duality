"""Dok. 421, Satz D: Rueckstellkraft des ueberall gleichen Gluonfelds.

H = 1/2 sum_i |E_i|^2 + g^2/2 sum_{i<j} |[A_i,A_j]|^2,  drei Richtungen i, je acht Farben, g = 1.
Braucht numpy und scipy; Sekunden.
"""
import numpy as np, itertools
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.optimize import minimize_scalar
ok = []
def check(n, b, z=""):
    ok.append(bool(b)); print("  [" + ("OK" if b else "FEHLER") + "]  ", n, z)
rng = np.random.default_rng(421)

print("1  Kette gekoppelter Kreise")
N, g = 200, .7
def kette(w0): return np.sqrt(np.abs(np.linalg.eigvalsh((w0**2 + 2*g)*np.eye(N) - g*(np.roll(np.eye(N), 1, 0) + np.roll(np.eye(N), -1, 0)))))
k = 2*np.pi*np.arange(N)/N
check("w^2 = w0^2 + 4g sin^2(k/2)", np.allclose(np.sort(np.sqrt(.09 + 4*g*np.sin(k/2)**2)), kette(.3)))
check("ohne eigene Rueckstellkraft ist die tiefste Frequenz null", kette(0)[0] < 1e-6 and abs(kette(.3)[0] - .3) < 1e-6)

print("2  Farbschritte")
w = np.exp(2j*np.pi/3); X = np.roll(np.eye(3), 1, 0); Z = np.diag([1, w, w*w]); T = []
for a, b in itertools.product(range(3), repeat=2):
    if (a, b) != (0, 0):
        M = np.linalg.matrix_power(X, a)@np.linalg.matrix_power(Z, b)
        for H in (M + M.conj().T, 1j*(M - M.conj().T)):
            v = H - sum(2*np.trace(H@t)*t for t in T)
            n = np.sqrt(abs(2*np.trace(v@v)))
            if n > 1e-9: T.append(v/n)
check("acht Farbschritte aus X und Z, tr(TaTb) = 1/2", len(T) == 8 and np.allclose([[np.trace(p@q) for q in T] for p in T], np.eye(8)/2))
f = np.array([[[(-2j*np.trace((p@q - q@p)@r)).real for r in T] for q in T] for p in T])
CA = np.einsum('acd,bcd->ab', f, f); check("sum f f = C_A = 3", np.allclose(CA, 3*np.eye(8)))

print("3  Steifigkeit quer zu einem Feld A")
schlecht = 0; klein = 9
for _ in range(20000):
    A = rng.normal(size=8); ad = np.einsum('abc,a->bc', f, A); e = np.linalg.eigvalsh(1j*ad)
    if abs((e**2).sum() - 3*A@A) > 1e-9: schlecht += 1
    klein = min(klein, np.abs(e).sum()/np.sqrt(3*A@A))
check("Quadratsumme der sechs Steifigkeiten = C_A |A|^2", schlecht == 0)
la = np.array([1, 1, -2]); rand = sum(abs(x - y) for x in la for y in la)/np.sqrt(3*2*(la@la))
check("Summe der Betraege >= 2 sqrt(C_A) |A|, Gleichheit bei zwei gleichen Farben", klein >= 2 - 1e-9 and abs(rand - 2) < 1e-12, (klein, rand))
a = rng.normal(size=(2, 8)); K = np.einsum('abc,a,b->c', f, a[0], a[1]); K2 = np.einsum('abc,a,b->c', f, a[1], a[1])
check("in einer Richtung (gleiches Feld) keine Energie", np.allclose(K2, 0) and K@K > 0)

print("4  Untergrenze und Obergrenze der Grundenergie, Einheit g^(2/3) hbar c/L")
def linear(d, n=4000, R=16):
    """tiefster Eigenwert von -Delta + |r| in d Dimensionen, Drehimpuls null"""
    h = R/(n+1); r = h*np.arange(1, n+1); m = (d-1)*(d-3)/4
    return eigh_tridiagonal(2/h**2 + m/r**2 + r, -np.ones(n-1)/h**2, select='i', select_range=(0, 0))[0][0]
e8 = linear(8); check("d=3 gibt die Airy-Nullstelle 2,33811", abs(linear(3) - 2.33811) < 1e-4)
unten = lambda t: 3*(t/2)**(1/3)*((1-t)*3)**(1/3)*e8
best = minimize_scalar(lambda t: -unten(t), bounds=(.01, .99), method='bounded'); u = -best.fun
o = min(6*x + 9/x**2 for x in np.linspace(1, 2, 10001))
check("Untergrenze bei theta = 1/2", abs(best.x - .5) < 1e-3 and u < o, (u, o))
check("Mittel von |[A1,A2]|^2 bei Gauss-Verteilung: 24 sigma^4", abs(np.mean([np.sum(np.einsum('abc,a,b->c', f, *rng.normal(size=(2, 8)))**2) for _ in range(40000)])/24 - 1) < .02)

print("5  Zwei Zahlen statt Matrizen: H = (p^2+q^2)/2 + x^2 y^2/2")
def zwei(L, n):
    h = 2*L/(n+1); x = -L + h*np.arange(1, n+1); D = (2*np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1))/h**2/2
    from scipy.sparse import kron, csr_matrix, identity, diags
    from scipy.sparse.linalg import eigsh
    M = kron(csr_matrix(D), identity(n)) + kron(identity(n), csr_matrix(D)) + diags(np.outer(x*x, x*x).ravel()/2)
    return np.sort(eigsh(M.tocsc(), k=3, sigma=0)[0])
E = {L: zwei(L, int(20*L)) for L in (8, 12)}
check("Stufen aendern sich mit der Groesse des Rechengebiets nicht", np.allclose(E[8], E[12], atol=2e-3), E[12])
unt2 = 2*(1/4)**(1/3)*(1/4)**(2/3)*1.01879
check("Untergrenze aus der Rueckstellkraft liegt darunter", unt2 < E[12][0], (unt2, E[12][0]))

print("6  Verbindung zum Kastentest (Dok. 425)")
lc = lambda y: np.log(1/np.tanh(y/2))
y = 2.7; Z = lambda t: np.exp(-y*t/2)/(1 - np.exp(-y*t))
check("ein Kreis: x = 2 ln Z(L) - ln Z(2L) = ln coth(wL/2c)", abs(2*np.log(Z(1)) - np.log(Z(2)) - lc(y)) < 1e-12)
q = lambda D: (1 - np.sqrt(1 - (np.exp(D) - 1)**2))/(np.exp(D) - 1)
check("q(D) loest D = 2 ln(1+q) - ln(1+q^2)", abs(2*np.log(1 + q(.2)) - np.log(1 + q(.2)**2) - .2) < 1e-12)
check("noetig E L/(hbar c) >= 4,45 bei 0,0231 und 2,19 bei 0,2", abs(-np.log(q(.0231)) - 4.4494) < 1e-3 and abs(-np.log(q(.2)) - 2.188) < 2e-3, (-np.log(q(.0231)), -np.log(q(.2)), lc(.0231), lc(.2)))
check("bei L = 0,93 fm sind das 0,95 GeV", abs(-np.log(q(.0231))*.19733/.93 - .945) < 3e-3)
print(f"\n{sum(ok)}/{len(ok)}")
