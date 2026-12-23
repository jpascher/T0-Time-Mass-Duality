"""Dok. 403, Abschnitt Endlichkeit: Krümmungsschranke bei begrenzter Dichte
und Halt des homogenen Kollapses an der Dichtegrenze.

Voraussetzungen (Status im Dokument):
  * Dichtegrenze rho_max = 3/(8 pi) xi^-2 aus der kleinsten Zeit T0 = xi t_P (Dok. 412)
  * homogenes Inneres (Oppenheimer-Snyder-Typ), k = 0
  * lokale Energieerhaltung  rho' = -3 H (rho + p)
  * effektive Friedmann-Gleichung  H^2 = (8 pi G/3) rho f(rho),
    f(0) = 1 (ART bei kleiner Dichte); die Form f = 1 - rho/rho_max folgt in Dok. 412.
Einheiten: G = c = 1 (Planck), rho_max = 3/(8 pi) xi^-2 mit xi = 4/30000.
"""
import sympy as sp
import numpy as np
from scipy.integrate import solve_ivp

ok = 0
tot = 0


def check(name, cond):
    global ok, tot
    tot += 1
    ok += bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


G, rho, rm, w, M, r = sp.symbols("G rho rho_max w M r", positive=True)
f = sp.Function("f")

# 1 Raychaudhuri-Form aus H^2 und Kontinuitätsgleichung
H = sp.Symbol("H")
H2 = sp.Rational(8, 3) * sp.pi * G * rho * f(rho)
rhodot = -3 * H * rho * (1 + w)
Hdot = sp.simplify(sp.diff(H2, rho) * rhodot / (2 * H))
target = -4 * sp.pi * G * rho * (1 + w) * (f(rho) + rho * sp.diff(f(rho), rho))
check("Hdot = -4 pi G (rho+p)(f + rho f')", sp.simplify(Hdot - target) == 0)

# 2 Halt: rho darf rho_max nicht überschreiten -> rho' = 0 dort -> H = 0 -> f(rho_max) = 0
check("rho' = 0 an der Grenze erzwingt H = 0 (rho+p > 0)",
      sp.solve(sp.Eq(rhodot.subs(rho, rm), 0), H) == [0])

# 3 Form aus Dok. 412, f = 1 - rho/rho_max: Umkehr mit Hdot > 0
fq = 1 - rho / rm
Hdot_q = target.subs(f(rho), fq).doit()
Hdot_b = sp.simplify(Hdot_q.subs(rho, rm))
check("Umkehr: Hdot(rho_max) = 4 pi G rho_max (1+w) > 0",
      sp.simplify(Hdot_b - 4 * sp.pi * G * rm * (1 + w)) == 0)

# 4 Kretschmann im Inneren (k=0): K = 12[(Hdot+H^2)^2 + H^4]; an der Umkehr fuer Staub
K_b = 12 * (Hdot_b.subs(w, 0)) ** 2
check("K_innen(Umkehr, Staub) = 192 pi^2 G^2 rho_max^2",
      sp.simplify(K_b - 192 * sp.pi**2 * G**2 * rm**2) == 0)

# 5 Aussen: Schwarzschild an der Oberflaeche einer Kugel der Dichte rho_max
K_aus = sp.simplify(48 * G**2 * (sp.Rational(4, 3) * sp.pi * rm * r**3) ** 2 / r**6)
check("K_aussen(Oberflaeche) = (256/3) pi^2 G^2 rho_max^2, massenunabhaengig",
      sp.simplify(K_aus - sp.Rational(256, 3) * sp.pi**2 * G**2 * rm**2) == 0)

# 6 Effektive NEC-Verletzung nahe der Grenze (noetig, um Penrose zu umgehen)
nec = sp.simplify((rho * (1 + w) * (fq + rho * sp.diff(fq, rho))))
check("rho_eff + p_eff < 0 fuer rho > rho_max/2 (Staub)",
      sp.simplify(nec.subs({w: 0, rho: sp.Rational(3, 4) * rm})) < 0)

# 7 Numerischer Kollaps (Staub, quadratische Form): rho bleibt <= rho_max, Umkehr, K beschraenkt
xi = 4 / 30000
rmax = 3 / (8 * np.pi) * xi ** -2


def rhs(t, y):
    a, Hh = y
    rh = (1.0 / a**3)
    return [a * Hh, -4 * np.pi * rh * (1 - 2 * rh / rmax)]


a0 = (1.0 / (1e-6 * rmax)) ** (1 / 3)  # Start bei rho = 1e-6 rho_max
H0 = -np.sqrt(8 * np.pi / 3 * 1e-6 * rmax * (1 - 1e-6))
T = 4 * abs(1 / H0)
sol = solve_ivp(rhs, [0, T], [a0, H0], rtol=1e-11, atol=1e-30, max_step=T / 4000)
a, Hh = sol.y
rh = 1 / a**3
Hd = -4 * np.pi * rh * (1 - 2 * rh / rmax)
K = 12 * ((Hd + Hh**2) ** 2 + Hh**4)
check("rho_max wird nicht ueberschritten (num.)", rh.max() <= rmax * (1 + 1e-6))
check("Umkehr: H wechselt von < 0 nach > 0 (num.)", Hh[0] < 0 and Hh[-1] > 0)
Kb = 192 * np.pi**2 * rmax**2
check("K_max = 192 pi^2 rho_max^2 an der Umkehr (num., 1e-4)",
      abs(K.max() / Kb - 1) < 1e-4)
print(f"   rho_max = {rmax:.4e}, K_max(innen) = {K.max():.4e}, "
      f"K_aussen = {256/3*np.pi**2*rmax**2:.4e} (Planck-Einheiten)")
check("Schranken in xi: innen 27 xi^-4, aussen 12 xi^-4",
      abs(Kb * xi**4 - 27) < 1e-9 and abs(256 / 3 * np.pi**2 * rmax**2 * xi**4 - 12) < 1e-9)

# 8 Grenzmasse: Kugel der Dichte rho_max liegt ab M_krit in ihrem Horizont
Mk = sp.solve(sp.Eq((3 * M / (4 * sp.pi * rm)) ** sp.Rational(1, 3), 2 * G * M), M)[0]
mk = float(Mk.subs({G: 1, rm: rmax})) * 2.176434e-8
print(f"   M_krit = {mk:.3e} kg")
check("M_krit = xi/2 Planckmassen, 1,5e-12 kg", abs(mk / 2.176434e-8 / (xi / 2) - 1) < 1e-9)

# 9 Kernmodell aus Abschnitt 8: m(r) = b r^3/(r^2+a^2)^(3/2), rho(0) = 3M/(4 pi a^3)
a_, rr = sp.symbols("a r_", positive=True)
mfun = G * M * rr**3 / (rr**2 + a_**2) ** sp.Rational(3, 2)
rho_r = sp.diff(mfun, rr) / (4 * sp.pi * G * rr**2)
rho0 = sp.limit(rho_r, rr, 0)
check("Kernmodell: rho(0) = 3M/(4 pi a^3)", sp.simplify(rho0 - 3 * M / (4 * sp.pi * a_**3)) == 0)
amin = (3 * M / (4 * sp.pi * rm)) ** sp.Rational(1, 3)
Kc = sp.simplify((96 * (G * M) ** 2 / a_**6).subs(a_, amin))
check("Zentralkruemmung bei a_min = (512/3) pi^2 G^2 rho_max^2, massenunabhaengig",
      sp.simplify(Kc - sp.Rational(512, 3) * sp.pi**2 * G**2 * rm**2) == 0)

# 10 Allgemeine Form: K an der Umkehr = 192 pi^2 G^2 rho_max^2 (1+w)^2 (rho_max |f'(rho_max)|)^2
fn = 1 - (rho / rm) ** 2  # Beispiel n = 2
Hd_n = sp.simplify(target.subs(f(rho), fn).doit().subs(rho, rm))
check("K(Umkehr) skaliert mit (rho_max f')^2: n=2 gibt Faktor 4",
      sp.simplify(12 * Hd_n**2 - 192 * sp.pi**2 * G**2 * rm**2 * (1 + w) ** 2 * 4) == 0)

# 11 Misner-Sharp-Masse an der Oberflaeche des homogenen Balls: m = R^3 H^2/(2G) = M f(rho)
R_ = (3 * M / (4 * sp.pi * rho)) ** sp.Rational(1, 3)
m_ms = sp.simplify(R_**3 * sp.Rational(8, 3) * sp.pi * G * rho * fq / (2 * G))
check("Misner-Sharp-Masse = M f(rho) -> 0 an der Grenze", sp.simplify(m_ms - M * fq) == 0)

# 12 Horizont waehrend des Kollapses: 2 G m/R >= 1; Maximum bei rho = rho_max/4
x = sp.symbols("x", positive=True)
gx = sp.simplify((2 * G * m_ms / R_).subs(rho, x * rm))
check("2Gm/R maximal bei rho = rho_max/4", sp.solve(sp.diff(gx, x), x) == [sp.Rational(1, 4)])
Mtr = sp.solve(sp.Eq(gx.subs(x, sp.Rational(1, 4)), 1), M)[0]
mtr = float(Mtr.subs({G: 1, rm: rmax})) * 2.176434e-8
print(f"   Horizontschwelle M = {mtr:.3e} kg")
check("Horizont bildet sich erst ab 8/(3 sqrt 3) xi = 1,54 xi Planckmassen, 4,5e-12 kg",
      abs(mtr / 2.176434e-8 / (8 / (3 * np.sqrt(3)) * xi) - 1) < 1e-9)
from scipy.optimize import brentq
Ms = 1.98847e30 / 2.176434e-8
g = lambda d: 2 * Ms * d * (4 * np.pi * (1 - d) * rmax / (3 * Ms)) ** (1 / 3)      # d = 1 - rho/rho_max
lin = brentq(lambda L: g(10**L) - 1, -60, np.log10(0.75))
print(f"   1 Sonnenmasse: innerer Horizont bei 1 - rho/rho_max = {10**lin:.1e}")
check("Sonnenmasse: innerer Horizont kurz vor der Umkehr, 1 - rho/rho_max = 8e-29", 7.9e-29 < 10**lin < 8.3e-29)

print(f"\n{ok}/{tot} PASS")
