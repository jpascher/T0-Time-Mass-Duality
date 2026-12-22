#!/usr/bin/env python3
"""Dok. 408 - Wege vom Eingerollten zum Ausgerollten.
Prueft: (1) Zerlegung der Linie nach Schliessungsphasen, (2) Summe ueber Moden = Summe ueber
Umlaeufe, auch auf D4 mit Z3, (3) Schliessungsdefekt als Phase: K_frak = 74/75 als Eigenwert,
(4) laufender Defekt in logarithmischer Skala, (5) kuerzestes Bild und Halbzyklus,
(6) wo eine feste Schliessungsphase sitzen kann (tau gegen A), (7) Kreise zu phi und -phi und F,
(8) Produkte: Zusammensetzen, ein Kreis, Verhaeltnisse, (9) fernster Ort und Fall C,
(10) Vertraeglichkeit mit Dok. 314: ganzzahlige Windung auf der 75-fachen Ueberlagerung,
(11) Phasen von F und reelle Felder, (12) Bezugsskala ueber Epochen, (13) z -> chi ohne
Lambda-Form unterhalb z = 2,33, (14) laufender Defekt und Zeit.
Messwerte [Q]: DESI DR2, arXiv:2503.14738, Tab. IV; sie dienen nur der Pruefung."""
from fractions import Fraction as F
from itertools import product
import numpy as np

ok = tot = 0
def check(name, cond, info=""):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (f"   [{info}]" if info else ""))

rng = np.random.default_rng(408)
# ---------- 1  Zerlegung nach Phasen (endliche Fassung: N Umlaeufe, M Punkte je Umlauf)
N, M = 75, 16
f = rng.normal(size=N*M) + 1j*rng.normal(size=N*M)
a = f.reshape(N, M)                                     # Umlauf k, Ort x
j = np.arange(N)
W = np.exp(-2j*np.pi*np.outer(j, j)/N)/np.sqrt(N)
z = W @ a                                               # Phase j/N, Ort x
back = (W.conj().T @ z).reshape(-1)
check("1a Zerlegung nach Phasen umkehrbar", np.allclose(back, f))
check("1b Norm erhalten", np.isclose(np.linalg.norm(z), np.linalg.norm(f)))
g = np.tile(a[0], N)                                    # rein periodisch = Typ III
zg = W @ g.reshape(N, M)
check("1c periodische Funktion liegt allein in Phase 0", np.allclose(zg[1:], 0) and np.linalg.norm(zg[0]) > 0)
F_all = np.fft.fft(f)                                   # Frequenz q = N*n + j  <-> q/N = n + j/N
rek = np.array([np.fft.fft(z[jj]*np.exp(-2j*np.pi*jj*np.arange(M)/(N*M)))*np.sqrt(N) for jj in range(N)])
check("1d Frequenz = Windung n + Phasenrest j/N", all(np.allclose(rek[jj], F_all[jj::N]) for jj in range(N)))
Q = [F(q, N) for q in range(-300, 300)]
check("1e Windung aus der Frequenz lesbar (ganzer Teil + Rest)", all(q == (q.numerator//q.denominator) + (q % 1) for q in Q))
zv = z.copy(); zv[1:] = 0
check("1f ohne die Phasen fehlt fast alles", np.linalg.norm(zv)**2/np.linalg.norm(f)**2 < 0.05,
      f"Anteil Phase 0: {np.linalg.norm(zv)**2/np.linalg.norm(f)**2:.4f}")

# ---------- 2  Moden gegen Umlaeufe
def moden(t, phi, n=np.arange(-400, 401)):   # Umfang 1
    return np.exp(-(2*np.pi*n + phi)**2*t).sum()
def umlaeufe(t, phi, w=np.arange(-400, 401)):
    return (np.exp(-w**2/(4*t))*np.cos(w*phi)).sum()/np.sqrt(4*np.pi*t)
fehler = max(abs(moden(t, p)/umlaeufe(t, p) - 1) for t in (1e-3, .01, 1/(4*np.pi), .2, 1.) for p in (0, -2*np.pi/75, 2*np.pi/3))
check("2a Modensumme = Umlaufsumme, auch mit Phase", fehler < 1e-10, f"max. rel. Fehler {fehler:.1e}")
ts = 1/(4*np.pi)
check("2b Wechselpunkt t* = L^2/(4 pi): beide Reihen gleich",
      np.isclose(np.exp(-(2*np.pi)**2*ts), np.exp(-1/(4*ts))), f"beide {np.exp(-np.pi):.4f}")
R = 6
Z = np.array([v for v in product(range(-R, R+1), repeat=4)], float)
D4 = Z[(Z.sum(1) % 2) == 0]
D4s = np.vstack([Z, Z + .5]); vol = 2.0
for t in (.05, .15):
    l = np.exp(-4*np.pi**2*(D4s**2).sum(1)*t).sum(); r = vol*np.exp(-(D4**2).sum(1)/(4*t)).sum()/(4*np.pi*t)**2
    check(f"2c D4: Moden (dual) = Umlaeufe, t={t}", np.isclose(l, r, rtol=1e-6), f"{l:.6f} / {r:.6f}")
def schalen(L, k):
    v, c = np.unique(np.round((L**2).sum(1), 6), return_counts=True); m = v > 0
    return (v[m]/v[m][0])[:k], c[m][:k]
s1, s2 = schalen(D4, 5), schalen(D4s, 5)
check("2d Schalen von D4 und dualem D4 bis auf Skala gleich", np.allclose(s1[0], s2[0]) and (s1[1] == s2[1]).all(), f"{s1[1]}")
A = .5*np.array([[-1,-1,-1,-1],[1,-1,-1,1],[1,1,-1,-1],[1,-1,1,-1]])
check("2e A: Ordnung 3, Spur -2, erhaelt D4", np.allclose(A@A@A, np.eye(4)) and np.isclose(np.trace(A), -2)
      and all((abs(w-np.round(w)) < 1e-9).all() and round(w.sum()) % 2 == 0 for w in (D4[:400]@A.T)))
fix = round(abs(np.linalg.det(np.eye(4)-A)))
fixm = int(sum(np.allclose(A@k, k) for k in D4s))      # Modenseite: Spur zaehlt nur feste Moden
check("2f Z3-Spur: Modenseite 1 = Umlaufseite 9 Fixpunkte x 1/9", fixm == 1 and fix == 9 and F(fix, 9) == 1)

# ---------- 3  Defekt als Schliessungsphase
xi = F(4, 30000); d = 100*xi; K = 1 - d
check("3a d = 1/75, K_frak = 74/75", d == F(1, 75) and K == F(74, 75))
freq = lambda n, s=-d: n + s
check("3b Grundmode n=1 mit Phase -2 pi d hat Frequenz K_frak", freq(1) == K)
n0 = 4096; h = 1/n0                                     # unabhaengig: Operator -i d/dx numerisch, nur Randbedingung geaendert
x = np.arange(n0)*h
def eig(n, phase):
    e = np.exp(1j*(2*np.pi*n + phase)*x)
    nxt = np.append(e[1:], e[0]*np.exp(1j*phase)); prv = np.insert(e[:-1], 0, e[-1]*np.exp(-1j*phase))
    lam = (-1j*(nxt - prv)/(2*h))/e
    return lam.real.mean()/(2*np.pi), np.ptp(lam.real) + np.ptp(lam.imag)
lam, rest = eig(1, -2*np.pi/75)
check("3c derselbe Operator, nur andere Schliessung: Eigenwert 74/75", abs(lam - 74/75) < 1e-5 and rest < 1e-6, f"{lam:.7f}")
check("3d schliesst nach genau 75 Umlaeufen", min(k for k in range(1, 200) if (k*d) % 1 == 0) == 75)
check("3e Obertoene: Verschiebung fest, Faktor (n-1/75)/n nicht K_frak", [freq(n)/n for n in (1, 2, 3)] == [F(74,75), F(149,150), F(224,225)])
check("3f gleiche Phase, Gegenrichtung n=-1: 76/75", abs(freq(-1)) == F(76, 75))
check("3g Gegenrichtung mit gespiegelter Phase: wieder 74/75", abs(freq(-1, d)) == K)
check("3h 25 Umlaeufe sammeln 1/3 (Teilbarkeit 75 = 3*25)", 25*d == F(1, 3))
check("3i Massenverhaeltnisse zweier Grundmoden unveraendert", (K*F(7))/(K*F(3)) == F(7, 3))

# Nichtschliessung: Produkte und Schliessungszahl
g1 = lambda x: np.exp(2j*np.pi*float(K)*x)
xx = np.linspace(0, 1, 101)
check("3j Produkt zweier Grundmoden hat Phase -2/75, liegt nicht auf dem Kreis -1/75",
      np.allclose(g1(xx+1)**2, np.exp(-4j*np.pi/75)*g1(xx)**2) and 2*K == 2 - F(2, 75) and 2*K != freq(2))
zu = lambda ph: next((k for k in range(1, 100000) if (k*ph) % 1 == 0), None)
check("3k Schliessung nach q Umlaeufen genau bei Phase p/q", (zu(F(0)), zu(-d), zu(-2*d), zu(F(1, 3))) == (1, 75, 75, 3))
check("3l nur Phase 0 ist unter Multiplikation abgeschlossen", [p for p in range(75) if (2*p - p) % 75 == 0] == [0])
# ---------- 4  laufender Defekt
xs = [float(xi)]
for _ in range(400000): xs.append(xs[-1]*(1-100*xs[-1]))
dn = 100*np.array(xs); D = np.cumsum(dn)
check("4a Defekt je Umlauf nicht konstant: keine feste Phase", dn[0] > dn[1] > dn[1000])
ab = 2*np.pi*(np.arange(1, 2001)/75 - D[:2000])
Nk = int(np.argmax(ab > 1))
check("4b feste Phase gilt naeherungsweise fuer begrenzt viele Umlaeufe", 40 < Nk < 60, f"Phasenfehler 1 rad nach {Nk} Umlaeufen")
k = np.arange(1, len(D)+1); lr = np.log(1 + k/75)
r = []
for m in range(1, 8):
    i0, i1 = np.searchsorted(D, m), np.searchsorted(D, m+1); r.append(lr[i1]-lr[i0])
check("4c in ln(rho) rueckt jede Praezessionsrunde um 1 vor", abs(r[-1]-1) < 2e-3 and abs(r[-1]-1) < abs(r[0]-1), " ".join(f"{v:.4f}" for v in r))
s = np.linspace(0, 5, 5001)
check("4d Moden rho^(2 pi i n) kehren bei rho -> e rho zurueck", all(np.allclose(np.exp(2j*np.pi*n*s), np.exp(2j*np.pi*n*(s+1))) for n in range(-3, 4)))

check("4e Radius kehrt nicht zurueck: Faktor e je Runde, Gesamtphase waechst wie ln(1+k/75)",
      np.isclose(np.exp(r[-1]), np.e, rtol=2e-3) and abs(D[-1]-lr[-1]) < 0.02 and (np.diff(D) > 0).all(), f"D(4e5)={D[-1]:.3f}")
# ---------- 5  kuerzestes Bild
th = np.linspace(-20, 20, 40001)
dist = np.min([abs(th - 2*np.pi*w) for w in range(-6, 7)], axis=0)
check("5a kuerzester Weg auf dem Kreis hoechstens pi", np.isclose(dist.max(), np.pi, atol=2e-3), f"{dist.max():.4f}")
check("5b Phase am halben Umlauf: pi*74/75; Phase pi erst bei pi/K_frak", K*F(1, 2) == F(37, 75) and F(1, 2)/K == F(75, 148))

# ---------- 6  Schliessungsphasen auf T^4/Z3: welche sind mit A, welche mit tau vertraeglich
Ah = .5*np.array([[-1,1,-1,-1],[-1,-1,1,-1],[1,-1,-1,-1],[1,1,1,-1]])   # Spalten wie hA in ZweiHaelften.lean
check("6a A hat Ordnung 3, Spur -2, erhaelt D4, 1+A+A^T=0", np.allclose(np.linalg.matrix_power(Ah,3), np.eye(4)) and np.isclose(np.trace(Ah), -2)
      and np.allclose(np.eye(4)+Ah+Ah.T, 0))
def in_D4s(v):                     # duales Gitter Z^4 u (Z^4 + 1/2)
    v = np.asarray(v, float); return np.allclose(v, np.round(v)) or np.allclose(v-.5, np.round(v-.5))
def red(v):                        # kanonischer Vertreter modulo D4* = Z^4 u (Z^4 + (1/2,1/2,1/2,1/2))
    k1 = tuple(np.round(np.mod(v, 1.0)*6).astype(int) % 6)
    k2 = tuple(np.round(np.mod(v + .5, 1.0)*6).astype(int) % 6)
    return min(k1, k2)
kl = set()
for w in product(range(6), repeat=4):
    w = np.array(w)/6
    if in_D4s((np.eye(4)-Ah.T)@w): kl.add(red(w))
basisD4 = [np.array(b) for b in ([1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[0,0,1,1])]
drittel = all(abs(3*np.dot(np.array(c)/6, b) - round(3*np.dot(np.array(c)/6, b))) < 1e-9 for c in kl for b in basisD4)
check("6b mit A vertraegliche Schliessungsphasen: genau 9 Klassen, alle Phasen in Dritteln", len(kl) == 9 and drittel, f"{len(kl)} Klassen")
w75 = np.array([0, 0, 0, 1/150])                 # Phase 1/75 laengs (0,0,0,2)
vielf = [k for k in range(1, 301) if in_D4s((np.eye(4)-Ah.T)@(k*w75))]
check("6c Phase laengs S1_m allein: mit A nur vertraeglich, wenn sie verschwindet (k*w nur fuer k = 0 mod 150)",
      vielf == [150, 300] and np.isclose(150*np.dot(w75, [0,0,1,1]) % 1, 0) and np.isclose(np.dot(w75, [0,0,0,2]), 1/75),
      f"vertraeglich fuer k = {vielf}")
check("6d (1-A)(2+A) = 3: jede mit A vertraegliche Phase hat dritte Potenz 1", np.allclose((np.eye(4)-Ah)@(2*np.eye(4)+Ah), 3*np.eye(4)))
tau = np.array([[0,0,1,0],[1,0,0,0],[0,1,0,0],[0,0,0,1]], float)   # Dok. 321: x1->x2->x3, x4 fest
check("6e tau haelt x4 fest: jede Phase laengs S1_m ist mit tau vertraeglich",
      all(in_D4s((np.eye(4)-tau.T)@np.array([0,0,0,s])) for s in (1/150, .123, np.pi/10)))

# ---------- 7  Kreise zu phi und -phi: Selbstadjungiertheit und Spiegelung
def lap(phase, N=60):
    L = np.zeros((N, N), complex)
    for i in range(N):
        L[i, i] = 2; L[i, (i+1) % N] -= 1; L[(i+1) % N, i] -= 1
    L[N-1, 0] = -np.exp(1j*phase); L[0, N-1] = -np.exp(-1j*phase)   # Sprung um den Umlauf
    return L*N**2
ph = -2*np.pi/75
Lp, Lm = lap(ph), lap(-ph)
check("7a Laplace mit Schliessungsphase ist hermitesch, fuer phi und -phi", np.allclose(Lp, Lp.conj().T) and np.allclose(Lm, Lm.conj().T))
check("7b Spektren zu phi und -phi gleich (Spiegelung durch komplexe Konjugation)",
      np.allclose(np.sort(np.linalg.eigvalsh(Lp)), np.sort(np.linalg.eigvalsh(Lm))) and np.allclose(Lp.conj(), Lm))
r = np.array([.6, .3, .1]); th = np.array([.4, -.2, .9])          # Gewichte r_n, Phasen theta_n (Dok. 327)
fk = (r*np.exp(1j*th)).sum()
check("7c Realteil auf dem Paar = Kosinus-Form sum r_n cos theta_n", np.isclose(fk.real, (r*np.cos(th)).sum())
      and np.isclose(np.linalg.norm(np.diag([fk, np.conj(fk)]) - np.diag([fk, np.conj(fk)]).conj().T, 2), 2*abs(fk.imag)))
Fp = np.diag([fk, np.conj(fk)]); J = lambda M: np.array([[0,1],[1,0]]) @ M.conj() @ np.array([[0,1],[1,0]])
T = np.diag([np.exp(1j*ph), np.exp(-1j*ph)])
check("7d F auf einem geladenen Paar: normal, mit J vertauschbar, nicht hermitesch, wie die Verschiebung um einen Umlauf",
      np.allclose(Fp@Fp.conj().T, Fp.conj().T@Fp) and np.allclose(J(Fp), Fp) and not np.allclose(Fp, Fp.conj().T)
      and np.allclose(J(T), T) and not np.allclose(T, T.conj().T))

# ---------- 8  Produkte und Verhaeltnisse: Phase 2 phi und 0
phi = -d
Ri, Rj = F(3, 7), F(5, 11)                       # zwei Kreise (Perioden), Grundmoden mit Faktor K je Kreis
nu_prod = K/Ri + K/Rj                            # Frequenzen addieren sich beim Produkt
Rij = 1/(1/Ri + 1/Rj)                            # Kreis zur Summe der Massen (1/R ~ m)
check("8a Zusammensetzen: Produkt der Grundmoden zweier Kreise = Grundmode zur Summe der Massen, wieder Phase phi",
      nu_prod*Rij == K and nu_prod*Rij - 1 == phi)
check("8b Verhaeltnisse frei vom Defekt: (K m_i)/(K m_j) = m_i/m_j", (K/Ri)/(K/Rj) == Rj/Ri)
check("8c k Grundmoden desselben Kreises: Phase k phi, gleich phi nur fuer k = 1 + 75 m",
      [k for k in range(1, 200) if (k*phi - phi) % 1 == 0] == [1, 76, 151])
check("8d zwei Quanten 2 - 2/75 gegen Oberton 2 - 1/75: verschieden nur mit Defekt",
      2*K != 2 - d and 2*(1 - F(0)) == 2 - F(0))

# ---------- 9  Halbzyklus: fernster Ort und Fall C
Lk = lambda n: 1 - 100*xs[n]
check("9a fernster Ort auf dem Kreis: halber Umfang, jenseits davon spiegeln sich die Abstaende",
      np.isclose(dist.max(), np.pi, atol=2e-3) and np.allclose(np.min([abs((np.pi+.7) - 2*np.pi*w) for w in range(-3,4)]),
                                                              np.min([abs((np.pi-.7) - 2*np.pi*w) for w in range(-3,4)])))
drift = max(abs(np.pi/Lk(n) - np.pi/Lk(n+1)) for n in range(0, 2000))
check("9b Fall C: die Richtung bleibt ein Winkel, der Antipode wandert je Umlauf um weniger als 1e-3 gegen pi",
      drift < 1e-3 and abs(np.pi/Lk(100000) - np.pi) < 1e-4 < abs(np.pi/Lk(0) - np.pi),
      f"pi/K: {np.pi/Lk(0):.5f} -> {np.pi/Lk(1000):.5f} -> {np.pi/Lk(100000):.6f}")

# ---------- 10  Dok. 314: eingerollt nur ganze Windungen, der Defekt gehoert zum durchlaufenen Weg
x75 = np.arange(75*8)/8                                  # 75 Umlaeufe, 8 Punkte je Umlauf (R = 1)
weg = np.exp(2j*np.pi*float(K)*x75)
sp = np.fft.fft(weg)/len(weg)
check("10a Weg mit Frequenz 74/75 = eine Mode mit ganzer Windung 74 auf dem 75-fachen Kreis",
      np.argmax(abs(sp)) == 74 and np.isclose(abs(sp[74]), 1))
check("10b kein kuerzerer Kreis traegt ihn: q*74/75 ganz erst bei q = 75", min(q for q in range(1, 200) if (q*K).denominator == 1) == 75)
ein = np.exp(2j*np.pi*np.arange(8)/8)
check("10c eingerollte Mode bleibt ganzzahlig: Phase 0", np.isclose(np.argmax(abs(np.fft.fft(ein))), 1))
check("10d Gegenlauf: Defekt am durchlaufenen Weg kehrt mit um, Betrag 74/75", abs(-(1 - d)) == K)

# ---------- 11  Phasen von F
selbst = [p for p in np.arange(0, 1, 1/360) if np.isclose(np.exp(2j*np.pi*p), np.exp(-2j*np.pi*p))]
check("11a sich selbst konjugierte Kreise genau bei Phase 0 und pi = Nullsektoren von F (Dok. 327, F2)", np.allclose(selbst, [0, .5]))
sig = (r*np.exp(1j*th)).sum(); Fm = np.diag([sig, np.conj(sig)]); ReF = (Fm + Fm.conj().T)/2
reell = [np.array([c, np.conj(c)]) for c in rng.normal(size=50) + 1j*rng.normal(size=50)]
check("11b reelle Felder: <f,Ff> = <f,Re F f>, reell", all(np.isclose(v.conj()@Fm@v, v.conj()@ReF@v) and abs((v.conj()@Fm@v).imag) < 1e-12 for v in reell))
v = np.array([.8+.1j, .3-.2j])
check("11c sonst misst der Imaginaerteil den Unterschied der Paarhaelften",
      np.isclose((v.conj()@Fm@v).imag, sig.imag*(abs(v[0])**2 - abs(v[1])**2)))
check("11d F selbstadjungiert genau wenn alle Sektorwerte reell", not np.allclose(Fm, Fm.conj().T) and np.allclose(ReF, ReF.conj().T))

# ---------- 12  Bezugsskala
from scipy.integrate import quad
from scipy.optimize import brentq, least_squares, minimize_scalar
import math
OR = 9.37e-5                                             # Strahlung aus T_CMB, wie DunkleEnergie_Skripte
AP = [(0.510,0.622,0.017),(0.706,0.892,0.021),(0.934,1.223,0.019),(1.321,1.948,0.045),(1.484,2.386,0.136),(2.330,4.518,0.097)]
def chi2(E): return sum(((quad(lambda x: 1/E(x), 0, z)[0]*E(z) - m)/s)**2 for z, m, s in AP)
def eta(om, a1=1.0): return quad(lambda a: 1/math.sqrt(OR + om*a + (1-om-OR)*a**4), 0, a1, limit=400)[0]
om = brentq(lambda o: eta(o) - math.pi, .1, .6); ol = 1 - om - OR
Ea = lambda a: math.sqrt(OR/a**4 + om/a**3 + ol)
lage = {z: eta(om, 1/(1+z))*Ea(1/(1+z))/(1+z)/math.pi for z in (-.3, 0, 1, 10)}
check("12a Halbzyklus trifft nur in einer Epoche: eta*aH/pi laeuft", abs(lage[0]-1) < 1e-6 and lage[10] < lage[1] < 1 < lage[-.3],
      ", ".join(f"z={z}: {q:.2f}" for z, q in lage.items()))
w = (2/math.pi - 1)/3; q0 = (1 + 3*w)/2
c_jede = chi2(lambda z: (1+z)**(1 + q0))
check("12b 'in jeder Epoche' verlangt a ~ eta^pi: q0 = 1/pi > 0, durch DESI ausgeschlossen", np.isclose(q0, 1/math.pi) and c_jede > 100, f"w={w:.3f}, chi2={c_jede:.0f}")
fest = minimize_scalar(lambda o: chi2(lambda z: math.sqrt(o*(1+z)**3 + (1-o)*(1+z)**2)), bounds=(0, 1), method="bounded")
check("12c Skala fest im statischen Rahmen (Term ~ a^-2): ausgeschlossen (p < 1e-4 bei 5 Freiheitsgraden)", fest.fun > 25.7, f"bestes chi2={fest.fun:.0f} bei Om={fest.x:.2f}")
c_lok = chi2(lambda z: Ea(1/(1+z)))
check("12d Skala fest zum mitlaufenden Kammerton (Term konstant): vertraeglich", c_lok < 12.6, f"chi2={c_lok:.1f}, 6 Werte")
aa = np.logspace(-6, 2, 4000); HH = np.array([Ea(x) for x in aa])
check("12e H faellt monoton bis 0,82 c/R*: H = c/R* genau einmal", (np.diff(HH) < 0).all() and HH[-1] < 1 < HH[0], f"H_inf R*/c = {math.sqrt(ol):.3f}")

# ---------- 13  z -> chi
BAO = [(0.510,13.588,.167,21.863,.425,-.459),(0.706,17.351,.177,19.455,.330,-.404),(0.934,21.576,.152,17.641,.193,-.416),
       (1.321,27.601,.318,14.176,.221,-.434),(1.484,30.512,.760,12.817,.516,-.500),(2.330,38.988,.531,8.632,.101,-.431)]
def verlauf(p, z):                                       # ln E als Polynom in y = ln(1+z), keine Friedmann-Form
    L = lambda y: math.exp(sum(c*y**(k+1) for k, c in enumerate(p[1:])))
    return p[0]*quad(lambda y: math.exp(y)/L(y), 0, math.log(1+z))[0], p[0]/L(math.log(1+z))
def residuen(p):
    out = []
    for z, m, sm, h, sh, rho in BAO:
        A_, B_ = verlauf(p, z); u = (A_-m)/sm; vv = (B_-h)/sh; out += [u, (vv - rho*u)/math.sqrt(1-rho**2)]
    return out
def gesamt(p):
    dm, dh = verlauf(p, 2.33); e2 = (p[0]/dh)**2; mat = (e2 - OR*3.33**4)/3.33**3
    return dm/p[0] + quad(lambda a: 1/math.sqrt(OR + mat*a), 0, 1/3.33)[0]
erg = {}
for grad in (2, 3):
    s = least_squares(residuen, [29.5, .45, .2] + [0]*(grad-2)); C = np.linalg.inv(s.jac.T@s.jac)
    g = np.array([(gesamt(s.x + e) - gesamt(s.x - e))/(2*np.linalg.norm(e)) for e in np.eye(len(s.x))*1e-3])
    erg[grad] = (gesamt(s.x), math.sqrt(g@C@g), 2*s.cost)
check("13a gemessener Verlauf bis z=2,33, darueber nur Materie und Strahlung: eta0 H0/c vertraeglich mit pi (2 sigma)",
      all(abs(e - math.pi) < 2*u for e, u, _ in erg.values()), "; ".join(f"Grad {g_}: {e:.2f}+-{u:.2f}, chi2={c_:.1f}/12" for g_, (e, u, c_) in erg.items()))
dL = quad(lambda a: 1/math.sqrt(OR + om*a), 0, 1/3.33)[0] - eta(om, 1/3.33)
check("13b Lambda-Term oberhalb z=2,33 aendert eta0 um weniger als 0,3 Prozent", 0 < dL/math.pi < .003, f"{100*dL/math.pi:.2f} %")
# Gausssches Gesetz fuer homogenen Staub: 3 a''/a = -4 pi G rho  =>  a'^2/2 - (4 pi G/3) rho a^2 = const
y = [1.0, 1.3]; h = 1e-4; en = lambda y: y[1]**2/2 - 1/y[0]      # 4 pi G rho0/3 = 1
e0 = en(y)
for _ in range(20000):
    f_ = lambda y: np.array([y[1], -1/y[0]**2]); k1 = f_(y); k2 = f_(np.add(y, h/2*k1)); k3 = f_(np.add(y, h/2*k2)); k4 = f_(np.add(y, h*k3))
    y = np.add(y, h/6*(k1+2*k2+2*k3+k4))
check("13c Gausssches Gesetz (Dok. 389) gibt fuer Materie das Friedmann-Integral", abs(en(y) - e0) < 1e-9)

# ---------- 14  Laufender Defekt und Zeit
x0 = 1/7500; x1 = x0*(1 - 100*x0)
check("14a ein Rekursionsschritt aendert K um 1,8e-4; je Elektronumlauf waere K nach einer Sekunde 1", np.isclose(100*(x0-x1), 1.78e-4, rtol=.01)
      and 1/(75 + 1.2355899638e20) < 1e-19)
u_ = .5/75
check("14b in einem halben Umlauf unterscheiden sich log und linear um 0,33 Prozent", np.isclose(1 - math.log1p(u_)/u_, .0033, atol=1e-4))
check("14c eine Runde in ln(rho) braucht 129 Umlaeufe", math.ceil(75*(math.e - 1)) == 129)
print(f"\nErgebnis: {ok}/{tot}")
raise SystemExit(0 if ok == tot else 1)
