#!/usr/bin/env python3
"""Dok. 408 - Wege vom Eingerollten zum Ausgerollten.
Prueft: (1) Zerlegung der Linie nach Schliessungsphasen, (2) Summe ueber Moden = Summe ueber
Umlaeufe, auch auf D4 mit Z3, (3) Schliessungsdefekt als Phase: K_frak = 74/75 als Eigenwert,
(4) laufender Defekt in logarithmischer Skala, (5) kuerzestes Bild und Halbzyklus,
(6) wo eine feste Schliessungsphase sitzen kann (tau gegen A), (7) Kreise zu phi und -phi und F,
(8) Produkte: Zusammensetzen, ein Kreis, Verhaeltnisse, (9) fernster Ort und Fall C."""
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
print(f"\nErgebnis: {ok}/{tot}")
raise SystemExit(0 if ok == tot else 1)
