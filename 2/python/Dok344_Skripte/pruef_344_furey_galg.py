"""
pruef_344_furey_galg.py — Prüfung der GALG/Furey-Ergebnisse aus Dougs Mail (3. Sept. 2026)

Fassung vom 22. Dez. 2026 (R181): Die Sätze A, B, C, D und F werden jetzt in Cl(6) über
GF(9) nachgerechnet, statt Dougs Ausgabe nur auszudrucken. Darstellung und Vakua wie im
Lean-Modul 2/lean/Dok339_Pilot/FfgftPilot/CliffordGF9.lean (Witt-Paare (e1,e3), (e2,e6),
(e4,e5) auf je einem Tensorfaktor, Dougs Vorzeichen E7 = -e1...e6, jE7 = i*E7).
Satz E (Elektron-Ausnahme) bleibt Dougs Ausgabe; er ist hier nicht nachgerechnet.

Geprüft:
  A. N_k^2 = N_k (N_k = -1 + b_k, b_k = -i B_k), N1+N2+N3 = N
  B. N^3 = N, N^4 = N^2; N^2 rein vom Grad 4; X = N^2 - N erfüllt X^2 = -X
  C. (1+N)(1+jE7) = Vss[0]
  D. sigma (1->2->4, 3->6->5) hält Vss[0], Vss[2], Vss[4] fest, Vss[1]->Vss[3]->Vss[5]->Vss[1]
  F. mit P = (sum ap_k)(1+jE7): (Vss[k]+P)^2 = -Vss[k] genau für gerade k;
     mit P' = (sum ap_k)(1-jE7) genau für ungerade k; alle Vss erfüllen V^2 = -V
Aufruf: python3 2/python/Dok344_Skripte/pruef_344_furey_galg.py
"""
import sys
from itertools import combinations
import numpy as np

# ---------------------------------------------------------------- GF(9) = GF(3)[i]
class M:
    """8x8-Matrix über GF(9) als (Realteil, Imaginärteil) mod 3."""
    def __init__(self, re, im=None):
        self.re = np.array(re, dtype=np.int64) % 3
        self.im = np.zeros_like(self.re) if im is None else np.array(im, dtype=np.int64) % 3
    def __matmul__(s, o):
        return M(s.re @ o.re - s.im @ o.im, s.re @ o.im + s.im @ o.re)
    def __add__(s, o): return M(s.re + o.re, s.im + o.im)
    def __sub__(s, o): return M(s.re - o.re, s.im - o.im)
    def __neg__(s): return M(-s.re, -s.im)
    def __eq__(s, o): return np.array_equal(s.re, o.re) and np.array_equal(s.im, o.im)
    def c(s, k):
        """Multiplikation mit dem GF(9)-Element k = a + 3b (Kodierung wie im Lean-Modul)."""
        a, b = k % 3, k // 3
        return M(a * s.re - b * s.im, a * s.im + b * s.re)
    def kron(s, o):
        return M(np.kron(s.re, o.re) - np.kron(s.im, o.im), np.kron(s.re, o.im) + np.kron(s.im, o.re))
    def null(s): return not s.re.any() and not s.im.any()

I2 = M(np.eye(2)); X = M([[0, 1], [1, 0]]); Y = M([[0, 0], [0, 0]], [[0, 2], [1, 0]])
Z = M([[1, 0], [0, 2]])
ONE = M(np.eye(8)); NULL = M(np.zeros((8, 8)))
E = {1: X.kron(I2).kron(I2), 3: Y.kron(I2).kron(I2), 2: Z.kron(X).kron(I2),
     6: Z.kron(Y).kron(I2), 4: Z.kron(Z).kron(X), 5: Z.kron(Z).kron(Y)}

def blade(s):
    B = ONE
    for i in reversed(s):
        B = E[i] @ B
    return B
def elt(terms):
    R = NULL
    for s, k in terms:
        R = R + blade(s).c(k)
    return R

ok = 0; n = 0
def chk(cond, text):
    global ok, n
    n += 1; ok += bool(cond)
    print(("  OK    " if cond else "  FEHLER") + " " + text)

# Clifford-Relationen
print("Darstellung von Cl(6) über GF(9):")
chk(all((E[i] @ E[i]) == ONE for i in E) and
    all((E[i] @ E[j]) == -(E[j] @ E[i]) for i in E for j in E if i != j),
    "e_i^2 = 1, e_i e_j = -e_j e_i")

# Satz A
b = [blade([1, 3]).c(6), blade([2, 6]).c(6), blade([4, 5]).c(6)]   # b_k = -i B_k
N = b[0] + b[1] + b[2]
Nk = [ONE.c(2) + bk for bk in b]                                    # N_k = -1 + b_k
print("\nSatz A — N_k-Idempotente:")
chk(all((x @ x) == ONE for x in b), "b_k^2 = 1")
chk(all((b[i] @ b[j]) == (b[j] @ b[i]) for i in range(3) for j in range(3)), "b_k vertauschen paarweise")
chk(all((x @ x) == x for x in Nk), "N_k^2 = N_k  [B]")
chk((Nk[0] + Nk[1] + Nk[2]) == N, "N1+N2+N3 = N (Skalaranteil -3 = 0)  [B]")

# Satz B
N2 = N @ N
print("\nSatz B — N ist ein Tripotent:")
chk((N @ N2) == N and (N2 @ N2) == N2, "N^3 = N, N^4 = N^2  [B]")
chk(N2 == elt([([1, 2, 3, 6], 2), ([1, 3, 4, 5], 1), ([2, 4, 5, 6], 1)]),
    "N^2 = -(b1b2 + b1b3 + b2b3) ist rein vom Grad 4")
chk((Nk[0] @ Nk[1]) == elt([([], 1), ([1, 3], 3), ([2, 6], 3), ([1, 2, 3, 6], 1)]),
    "N1 N2 hat Anteile vom Grad 0, 2 und 4 (nicht nur Grad 4)")
Xs = N2 - N
chk((Xs @ Xs) == -Xs and not ((Xs @ Xs) == Xs), "X = N^2 - N erfüllt X^2 = -X (nicht idempotent)")

# Vakua (Dok. 341)
VSS = {
 0: [([],1),([1,3],6),([2,6],6),([4,5],6),([1,2,3,6],1),([1,3,4,5],2),([2,4,5,6],2),([1,2,3,4,5,6],6)],
 1: [([],1),([1,3],3),([2,5],3),([4,6],3),([1,2,3,5],1),([1,3,4,6],2),([2,4,5,6],1),([1,2,3,4,5,6],6)],
 2: [([],1),([1,5],6),([2,3],6),([4,6],6),([1,2,3,5],2),([1,4,5,6],1),([2,3,4,6],2),([1,2,3,4,5,6],6)],
 3: [([],1),([1,5],3),([2,6],3),([3,4],6),([1,2,5,6],1),([1,3,4,5],1),([2,3,4,6],1),([1,2,3,4,5,6],6)],
 4: [([],1),([1,6],6),([2,5],6),([3,4],3),([1,2,5,6],2),([1,3,4,6],1),([2,3,4,5],1),([1,2,3,4,5,6],6)],
 5: [([],1),([1,6],3),([2,3],3),([4,5],3),([1,2,3,6],2),([1,4,5,6],2),([2,3,4,5],2),([1,2,3,4,5,6],6)],
}
V = {k: elt(t) for k, t in VSS.items()}
jE7 = blade([1, 2, 3, 4, 5, 6]).c(6)

print("\nSatz C — Konstruktor des Vakuums:")
chk(((ONE + N) @ (ONE + jE7)) == V[0], "(1+N)(1+jE7) = Vss[0]  [B]")
chk(all((V[k] @ V[k]) == -V[k] and (V[k] @ jE7) == V[k] for k in V),
    "alle sechs Vakua: V^2 = -V und V jE7 = V")

print("\nSatz D — sigma auf den Vakua:")
sig = {1: 2, 2: 4, 4: 1, 3: 6, 6: 5, 5: 3}
VS = {k: elt([([sig[i] for i in s], c) for s, c in t]) for k, t in VSS.items()}
chk(VS[0] == V[0] and VS[2] == V[2] and VS[4] == V[4], "sigma hält Vss[0], Vss[2], Vss[4] fest  [B]")
chk(VS[1] == V[3] and VS[3] == V[5] and VS[5] == V[1], "sigma: Vss[1] -> Vss[3] -> Vss[5] -> Vss[1]  [B]")

print("\nSatz F — Kollaps mit P und mit P':")
def ap(a, c): return (E[a] + E[c].c(3)).c(2)          # (e_a + i e_c)/2, 1/2 = 2
apS = ap(1, 3) + ap(2, 6) + ap(4, 5)
P = apS @ (ONE + jE7); Pm = apS @ (ONE - jE7)
def kollaps(Vk, Q): w = Vk + Q; return (w @ w) == -Vk
chk(all(kollaps(V[k], P) == (k % 2 == 0) for k in V), "mit P = (sum ap_k)(1+jE7): (V+P)^2 = -V genau für k = 0, 2, 4  [B]")
chk(all(((V[k] + P) @ (V[k] + P) @ (V[k] + P)) == V[k] for k in (0, 2, 4)), "(V+P)^3 = V für k = 0, 2, 4")
chk(all(kollaps(V[k], Pm) == (k % 2 == 1) for k in V), "mit P' = (sum ap_k)(1-jE7): genau für k = 1, 3, 5")
chk(all((apS @ V[k]).null() == (k % 2 == 0) for k in V) and all((V[k] @ apS).null() == (k % 2 == 1) for k in V),
    "Grund: sum ap_k vernichtet gerade Vakua von links, ungerade von rechts")
print("  Lesart [S]: Die Trennung gerade/ungerade hängt an der Wahl des Vorzeichens in P;")
print("  die Gleichsetzung mit der Frobenius-Trennung aus Dok. 339 ist eine Lesart.")
print("  Die Fixpunkt-Eigenschaft der geraden Vakua unter sigma (Satz D) ist nachgerechnet.")

print("\nSatz E — jE7 und N_k als Projektoren (Dougs Ausgabe, hier NICHT nachgerechnet):")
print("  F·jE7 = +F für alle Su (8/8); F·jE7 = -F für Sd außer Sd[7] (Elektron);")
print("  F·N_k = F für Sd außer Sd[7]. Elektron-Ausnahme = Furey-Problem  [S]")

print(f"\n{'='*60}\n{ok}/{n} Prüfungen bestanden.")
print("Lean: 2/lean/Dok339_Pilot/FfgftPilot/CliffordGF9.lean (Sätze A, B, C, F und sigma).")
sys.exit(0 if ok == n else 1)
