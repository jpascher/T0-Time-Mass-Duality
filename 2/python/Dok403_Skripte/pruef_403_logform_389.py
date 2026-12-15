"""Dok. 403 Abschnitt 8 / Dok. 405 Abschnitt 4 / A142-Vermerk:
logarithmische Massengleichung aus Dok. 389 gegen das lineare A142-Profil.

  Dok. 389:  m = m0 exp(Phi/c^2),  lap(ln m) = 4 pi G rho / c^2,  g00 = (m/m0)^2
  A142:      lap(m) = 4 pi G rho m,  Profil m = m0 (1 + 2u)
Einheiten c = 1, u = GM/r.
"""
import sympy as sp

ok = tot = 0


def check(name, cond):
    global ok, tot
    tot += 1
    ok += bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


r, G, M, m0, u = sp.symbols("r G M m0 u", positive=True)
lap = lambda f: sp.diff(r**2 * sp.diff(f, r), r) / r**2
m = sp.Function("m")(r)

check("Identitaet lap(m)/m = lap(ln m) + |grad ln m|^2",
      sp.simplify(lap(m) / m - lap(sp.log(m)) - sp.diff(sp.log(m), r) ** 2) == 0)

q = sp.log(m0) - G * M / r          # Aussenloesung der logarithmischen Gleichung
check("ln m = ln m0 - GM/r ist ausserhalb harmonisch", sp.simplify(lap(q)) == 0)
check("Fluss der Punktquelle = 4 pi G M", sp.simplify(4 * sp.pi * r**2 * sp.diff(q, r) - 4 * sp.pi * G * M) == 0)

g00_log = sp.series(sp.exp(-2 * u), u, 0, 3).removeO()       # (m/m0)^2 mit m = m0 e^{-u}
check("logarithmische Form: g00 = 1 - 2u + 2u^2 -> beta = 1", g00_log.coeff(u, 2) / 2 == 1)
g00_lin = sp.expand((1 - u) ** 2)                               # lineare Form m = m0 (1 + Phi)
check("lineare Form m0(1+Phi): g00 = 1 - 2u + u^2 -> beta = 1/2 (Dok. 392)", g00_lin.coeff(u, 2) / 2 == sp.Rational(1, 2))
g00_pow = sp.series((1 + 2 * u) ** -1, u, 0, 3).removeO()     # A142-Potenzzuordnung a = 1/2, quadriert
check("A142-Profil mit a = 1/2: g00 = 1 - 2u + 4u^2 -> beta = 2", g00_pow.coeff(u, 2) / 2 == 2)

# A142-Profil = Naeherung erster Ordnung: 1/(m/m0) der log-Loesung bis O(u)
check("A142-Profil 1+2u stimmt in erster Ordnung mit exp(2u) ueberein",
      sp.series(sp.exp(2 * u) - (1 + 2 * u), u, 0, 2).removeO() == 0)

# A142-Feld = (m0/m)^2 der log-Loesung: e^{2u}; Wurzelzuordnung N = (e^{2u})^{-1/2} = e^{-u}
N_exp = (sp.exp(2 * u)) ** sp.Rational(-1, 2)
check("e^{2u} = (m0/m)^2 mit m/m0 = e^{-u}", sp.simplify(sp.exp(2 * u) - (1 / sp.exp(-u)) ** 2) == 0)
check("Wurzelzuordnung auf e^{2u}: N = e^{-u}, g00 = 1 - 2u + 2u^2 (beta = 1)",
      sp.series(N_exp**2, u, 0, 3).removeO().coeff(u, 2) == 2)

# Torus: Integral von lap(ln m) verschwindet -> Quelle mittelwertfrei -> Lambda_T = -4 pi G <rho>
x = sp.symbols("x")
qper = sp.Function("q")
L = sp.symbols("L", positive=True)
expr = sp.integrate(sp.diff(sp.sin(2 * sp.pi * x / L) + sp.cos(4 * sp.pi * x / L), x, 2), (x, 0, L))
check("periodisch: Integral des Laplace-Terms = 0 (Quelle mittelwertfrei, Lambda_T = -4 pi G <rho>)",
      sp.simplify(expr) == 0)

# Rueckfuehrung auf das Gaussche Gesetz (Dok. 389, Vermerk 15.12.2026):
# a = -c^2 grad ln m  =>  div a = -c^2 lap ln m; log-Form <=> div a = -4 pi G rho
x, y, z = sp.symbols("x y z")
mf = sp.Function("m")(x, y, z)
a_vec = [-sp.diff(sp.log(mf), v) for v in (x, y, z)]          # c = 1
div_a = sum(sp.diff(a_vec[i], v) for i, v in enumerate((x, y, z)))
lap_ln = sum(sp.diff(sp.log(mf), v, 2) for v in (x, y, z))
check("div a = -lap(ln m) fuer a = -grad ln m", sp.simplify(div_a + lap_ln) == 0)
# lineare (A142-)Form lap m / m = 4 pi G rho  <=>  div a = -4 pi G rho + |a|^2
rho_s = sp.symbols("rho_s")
lap_m_over_m = sum(sp.diff(mf, v, 2) for v in (x, y, z)) / mf
a2 = sum(ai**2 for ai in a_vec)
check("lineare Form entspricht div a = -4 pi G rho + |a|^2/c^2",
      sp.simplify((-lap_m_over_m + a2) - div_a) == 0)

print(f"\n{ok}/{tot} PASS")
