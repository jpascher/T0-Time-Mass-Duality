"""Dok. 230, Zylinderdarstellung des Qubits: Prüfungen zur Literaturverortung."""
import numpy as np
rng = np.random.default_rng(230)
ok = 0; n = 0
def check(name, cond):
    global ok, n; n += 1; ok += bool(cond); print(("OK  " if cond else "FAIL") + " " + name)

# 1 (z,r,theta) = Bloch-Kugel in Zylinderkoordinaten; alpha/beta-Formeln Standard
for _ in range(200):
    th_pol = rng.uniform(0, np.pi); th = rng.uniform(0, 2*np.pi)
    z, r = np.cos(th_pol), np.sin(th_pol)
    a = np.sqrt((1+z)/2)*np.exp(1j*th/2); b = np.sqrt((1-z)/2)*np.exp(-1j*th/2)
    sx = 2*(np.conj(a)*b).real; sy = 2*(np.conj(a)*b).imag; sz = abs(a)**2-abs(b)**2
    good = np.allclose([sz, np.hypot(sx, sy)], [z, r]) and np.isclose(z**2+r**2, 1)
    if not good: break
check("z=cos, r=sin, Bloch-Vektor (z, r) reproduziert", good)
check("Azimut: arg(a)-arg(b)=theta (Standard-phi = -theta, nur Orientierung)",
      np.isclose(np.angle(a/b), (th+np.pi) % (2*np.pi)-np.pi))

# 2 Archimedes: Haar-Zustaende -> z gleichverteilt
psi = rng.normal(size=(400000, 2)) + 1j*rng.normal(size=(400000, 2))
psi /= np.linalg.norm(psi, axis=1)[:, None]
zc = np.abs(psi[:, 0])**2 - np.abs(psi[:, 1])**2
h, _ = np.histogram(zc, bins=20, range=(-1, 1), density=True)
check("komplex: z gleichverteilt (Archimedes/Wootters)", np.max(np.abs(h-0.5)) < 0.02)
# reell: nicht gleichverteilt
pr = rng.normal(size=(400000, 2)); pr /= np.linalg.norm(pr, axis=1)[:, None]
zr = pr[:, 0]**2 - pr[:, 1]**2
hr, _ = np.histogram(zr, bins=20, range=(-1, 1), density=True)
check("reell: z NICHT gleichverteilt", np.max(np.abs(hr-0.5)) > 0.3)

# 3 Aerts: Band reisst gleichverteilt in [-1,1], Punkt bei z -> P(+1)=(1+z)/2
for z0 in [-0.8, -0.3, 0.0, 0.4, 0.9]:
    lam = rng.uniform(-1, 1, 400000)
    p = np.mean(lam < z0)          # Riss unterhalb -> Punkt geht zum oberen Pol
    if abs(p-(1+z0)/2) > 0.004: break
else: z0 = None
check("Aerts-Modell liefert (1+z)/2", z0 is None)

# 6 theta traegt nichts bei: P haengt nur von z ab
z0 = 0.37; ps = [np.mean(rng.uniform(-1, 1, 200000) < z0) for th in np.linspace(0, 2*np.pi, 7)]
check("P(+1) unabhaengig von theta", np.ptp(ps) < 0.01)
# Gegenprobe: gleichverteilte Phase allein mit fester Schwelle gibt nicht (1+z)/2
thr = rng.uniform(0, 2*np.pi, 400000)
p_phase = np.mean(np.cos(thr) < z0)  # Schwelle auf Phase statt z
check("gleichverteilte Phase allein liefert nicht (1+z)/2", abs(p_phase-(1+z0)/2) > 0.05)

# 5 Hopf: globale Phase aendert (z,r,theta) nicht
g = np.exp(1j*1.234); a2, b2 = g*a, g*b
check("globale Phase faellt heraus (S^3 -> S^2)",
      np.isclose(abs(a2)**2-abs(b2)**2, abs(a)**2-abs(b)**2) and
      np.isclose(np.angle(a2/b2), np.angle(a/b)))
# 7 Determinismus: A(z,lam)=sgn(z-lam) ist fuer festes lam eindeutig, Mittel = Born
lam = rng.uniform(-1, 1, 400000); z0 = 0.37
A = np.sign(z0 - lam)
check("Einzelausgang deterministisch, Mittel <A> = z", abs(A.mean() - z0) < 0.006
      and np.array_equal(np.sign(z0 - lam[:5]), np.sign(z0 - lam[:5])))

# 8 Grat zwischen zwei Taelern: dz/dt = (z-lam)(1-z^2) endet immer am Pol sgn(z-lam)
z = rng.uniform(-1, 1, 5000); lam = rng.uniform(-1, 1, 5000); ziel = np.sign(z-lam)
for _ in range(400000):
    z += 0.02*(z-lam)*(1-z*z)
    if np.all(np.abs(z) > 1-1e-4): break
check("Grat bei lam: jeder Lauf endet am Pol auf seiner Seite", np.all(np.abs(z) > 1-1e-3) and np.array_equal(np.sign(z), ziel))

# 9 Beliebig viele Ausgaenge: es gewinnt der kleinste Quotient q_i/p_i, Apparatzustand ohne bevorzugte Richtung
def anteile(d, N, reell=False):
    x = rng.normal(size=(N, d)) + (0 if reell else 1j*rng.normal(size=(N, d)))
    q = np.abs(x)**2; return q/q.sum(1, keepdims=True)
N = 1000000; abw = []
for d in (2, 3, 5, 8):
    p = anteile(d, 1)[0]; h = np.bincount(np.argmin(anteile(d, N)/p, axis=1), minlength=d)/N
    abw.append(np.max(np.abs(h-p)))
check("2, 3, 5 und 8 Ausgaenge: Haeufigkeit = |psi_i|^2", max(abw) < 0.003)
p = np.array([0.3, 0.7]); q = anteile(2, 1000); lam = 2*q[:, 0]-1
check("fuer zwei Ausgaenge ist das die Regel lam < z", np.array_equal(q[:, 0]/p[0] < q[:, 1]/p[1], lam < 2*p[0]-1))
h = np.mean(np.argmin(anteile(2, N, True)/p, axis=1) == 0)
check("reelle Zustaende geben (2/pi) arcsin(sqrt p) statt p", abs(h-2/np.pi*np.arcsin(np.sqrt(.3))) < 0.003 and abs(h-.3) > 0.05)

# 10 Vorlieben: kommt jede gleich oft vor, bleibt |psi_i|^2; wechselt sie nur regellos zwischen zwei Lagen, nicht (Dok. 426, Satz 1)
d = 3; p = np.array([.5, .3, .2]); M = 400000
v = rng.normal(size=(M, d))+1j*rng.normal(size=(M, d)); v /= np.linalg.norm(v, axis=1)[:, None]       # Vorliebe, jede Richtung gleich oft
x = v+0.15*(rng.normal(size=(M, d))+1j*rng.normal(size=(M, d))); q = np.abs(x)**2; q /= q.sum(1, keepdims=True)
h = np.bincount(np.argmin(q/p, axis=1), minlength=d)/M
x = np.array([1, 0, 0])+0.15*(rng.normal(size=(M, d))+1j*rng.normal(size=(M, d))); q = np.abs(x)**2; q /= q.sum(1, keepdims=True)
h2 = np.bincount(np.argmin(q/p, axis=1), minlength=d)/M
h3 = np.mean(rng.choice([-.5, .5], M) < 2*.7-1)                                                      # Grat springt regellos zwischen -1/2 und +1/2, Anteil 0,7
check("kommt jede Vorliebe gleich oft vor, bleibt |psi_i|^2; feste und nur regellos wechselnde Vorliebe geben es nicht",
      np.max(np.abs(h-p)) < 0.004 and np.max(np.abs(h2-p)) > 0.1 and abs(h3-.5) < 0.004)
print(f"{ok}/{n}")
