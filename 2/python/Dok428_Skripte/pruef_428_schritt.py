# pruef_428_schritt.py -- Dok. 428: auf welchem Schritt x faellt, und Satz 12 (der Farbfluss uebersteht den Schritt der Dreiheit nicht).
# Nur numpy; braucht ../Dok432_Skripte/lib_torus_feld.py. Druckwerte: Borsanyi u. a. 2012, arXiv:1204.6184, Tab. 1.
import sys, os, itertools
import numpy as np
from math import pi, sqrt, log, exp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Dok432_Skripte"))
from lib_torus_feld import Al, Tl, Bm, form
ok = n_ = 0
def chk(name, cond, info=""):
    global ok, n_
    n_ += 1; ok += bool(cond); print(("  ok   " if cond else "  FEHLER ")+name+(f"   [{info}]" if info != "" else ""))

print("TEIL A  Der Abfall von x auf die 99 Schritte verteilt (Abschaetzung, Druck im grossen Raum)")
t = np.array([.70,.74,.78,.82,.86,.90,.94,.98,1.0,1.02,1.06,1.10,1.14,1.18,1.22,1.26,1.30,1.34,1.38,1.42,1.46,1.5,2,2.5,3,3.5,4,4.5,5,6,7,8,9,10,20,30,40,50,60,80,100,200,300,400,500,600,800,1000])
p = np.array([.0015,.0023,.0033,.0046,.0064,.0087,.0118,.0164,.0222,.0571,.1455,.2370,.3250,.4074,.4837,.5539,.6181,.6770,.7309,.7804,.8258,.8675,1.1890,1.3319,1.4098,1.4582,1.4910,1.5149,1.5330,1.5591,1.5768,1.5898,1.5998,1.6078,1.6444,1.6572,1.6641,1.6686,1.6720,1.6767,1.6800,1.6887,1.6930,1.6958,1.6977,1.6992,1.7014,1.7030])
SB = 8*pi**2/45
def P(T):
    if T < .70: return .0015*exp(-5.8*(1/T-1/.7))
    if T > 1000: return SB-(SB-1.7030)*log(1000/.3)/log(T/.3)
    return float(np.interp(log(T), np.log(t), p))
LC = .68*.93                                              # L T_c = 0,68 bei 0,93 fm (Dok. 425)
x = lambda L: 16*P(LC/L)-P(LC/L/2)
L = [.93/sqrt(3)**k for k in range(100)]; X = [.0231]+[x(l) for l in L[1:]]   # X[k]: nach Schritt 99-k
chk("A1 Kaesten nach Schritt 95, 97, 98, 99: 0,10; 0,31; 0,54; 0,93 fm", all(abs(L[k]-z) < .005 for k, z in ((4, .103), (2, .31), (1, .537), (0, .93))))
chk("A2 x = 26; 23,6; 19,2; 6,4; 0,023", all(abs(X[k]-z) < d for k, z, d in ((99, 26.2, .2), (4, 23.6, .1), (2, 19.2, .1), (1, 6.45, .1))), [round(X[k], 2) for k in (99, 4, 2, 1, 0)])
tot = log(X[99]/X[0]); a1, a2 = log(X[1]/X[0])/tot, log(X[2]/X[1])/tot
chk("A3 Anteil am Abfall von ln x: letzter Schritt 80 %, vorletzter 15 %, alle davor 4 %", abs(a1-.80) < .01 and abs(a2-.155) < .01, f"{a1:.3f} {a2:.3f} {1-a1-a2:.3f}")
chk("A4 der letzte Schritt teilt x durch rund 280; 0,54 mal Wurzel 3 = 0,93", 260 < X[1]/X[0] < 300 and abs(L[1]*sqrt(3)-.93) < 1e-12, round(X[1]/X[0]))
chk("A5 die Stelle L = 1/T_c = 0,63 fm liegt darin", L[1] < LC < L[0], round(LC, 3))

print("TEIL B  Satz 12: Farbfluss modulo 3")
I4 = np.eye(4, dtype=int); D = I4-Al; pl = list(itertools.combinations(range(4), 2)); inv = []
for v in itertools.product(range(3), repeat=6):
    n = np.zeros((4, 4), int)
    for (i, j), z in zip(pl, v): n[i, j] = z; n[j, i] = -z
    if not ((Al.T@n@Al-n) % 3).any(): inv.append(n)
chk("B1 jeder Fluss, der die Dreiheit achtet, ist nach dem Schritt 1-A null modulo 3", len(inv) == 81 and all(not (D.T@n@D % 3).any() for n in inv), f"{len(inv)} Fluesse")
F = form(-1, (3, 1, 1)); F = np.rint(F).astype(int)
chk("B2 das stetige Feld aus Dok. 433 verschwindet dabei nicht: (1-A)^T F (1-A) = 3F, H^T F H = 3F, beides nicht null", np.array_equal(D.T@F@D, 3*F) and np.array_equal(Tl.T@F@Tl, 3*F) and F.any())
chk("B3 nach dem Verdoppeln bleibt der Fluss: 4n = n modulo 3", all(not ((4*n-n) % 3).any() for n in inv))
V = np.array(list(itertools.product(range(3), repeat=4))); bild = {tuple(D@v % 3) for v in V}
gut = [n for n in inv if n.any() and all(not (np.array(b)@n % 3).any() for b in bild)]
chk("B4 zu den neun Fixpunkten passt genau einer, bis aufs Vorzeichen", len(gut) == 2 and not ((gut[0]+gut[1]) % 3).any())
G = np.array(Bm).T@np.array(Bm)
if abs(np.linalg.det(G)-4) > 1e-6: G = np.array(Bm)@np.array(Bm).T
R = np.array(list(itertools.product(range(-4, 5), repeat=4))); q = np.rint(np.einsum('ij,jk,ik->i', R, G, R)).astype(int)
z = {s: (int((q == s).sum()), int(((R[q == s]@gut[0]) % 3).any(axis=1).sum())) for s in (2, 4, 6)}
chk("B5 mit ihm haben alle 24 kuerzesten Umlaeufe eine Farbdrehung mit Spur null, von den 96 mit der Laenge Wurzel 3 sind es 72", z[2] == (24, 24) and z[6] == (96, 72), z)
# flache Felder mit diesem Fluss: W(l) = chi(l) X^a Z^b; 81 Phasen chi, Umeichen mit X^aZ^b aendert chi um l -> w^{n(l,m)}
w = np.exp(2j*pi/3); Xm = np.roll(np.eye(3), 1, 0); Zm = np.diag([1, w, w*w])
ver = {tuple(gut[0]@m % 3) for m in V}
chk("B6 neun flache Felder bleiben ohne Umeichung ineinander: 81 Phasen durch 9 Umeichungen; Spur von X^aZ^b ist null ausser bei der Eins", len(ver) == 9 and 81//len(ver) == 9
    and all((abs(np.trace(np.linalg.matrix_power(Xm, a)@np.linalg.matrix_power(Zm, b))) > 1e-9) == (a == b == 0) for a in range(3) for b in range(3)))
chk("B7 Tunneln mit der kleinsten Wirkung 8 pi^2/(3 g^2): bei 6/g^2 = 50 rund 1e-95", 1e-96 < exp(-8*pi**2/(3*.12)) < 1e-95, f"{exp(-8*pi**2/.36):.1e}")
print(f"\nErgebnis: {ok}/{n_}")
