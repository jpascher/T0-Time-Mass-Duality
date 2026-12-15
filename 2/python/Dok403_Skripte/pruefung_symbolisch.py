"""Symbolic cross-checks of the derivations (SymPy 1.13.1)."""
import sympy as sp


def zero(expr):
    result = sp.simplify(sp.expand(expr))
    if result != 0:
        raise AssertionError(result)


t, x, u = sp.symbols("t x u", real=True)
m, hbar, gravitational_constant = sp.symbols("m hbar G", positive=True)
amplitude = sp.Function("A", real=True)(x, t)
phase = sp.Function("S", real=True)(x, t)
potential = sp.Function("V", real=True)(x, t)
psi = amplitude * sp.exp(sp.I * phase / hbar)
residual = sp.expand(
    (sp.I*hbar*psi.diff(t) + hbar**2*psi.diff(x, 2)/(2*m) - potential*psi)
    * sp.exp(-sp.I*phase/hbar)
)
real_jets = {derivative: sp.Dummy(real=True) for derivative in residual.atoms(sp.Derivative)}
inverse_jets = {symbol: derivative for derivative, symbol in real_jets.items()}
real, imag = (part.xreplace(inverse_jets) for part in residual.xreplace(real_jets).as_real_imag())
zero(real + amplitude*(phase.diff(t)+phase.diff(x)**2/(2*m)+potential)
     - hbar**2*amplitude.diff(x, 2)/(2*m))
zero(2*amplitude*imag/hbar - (amplitude**2).diff(t)
     - (amplitude**2*phase.diff(x)/m).diff(x))

a, norm, b = sp.symbols("a norm b", positive=True)
adot = sp.symbols("adot", real=True)
zero(adot*norm + a*(-2*b*adot*norm/a) - (1-2*b)*adot*norm)

mass_scale = sp.symbols("mu0", positive=True)
rho = sp.Function("rho", real=True)(x)
q = sp.Function("q", real=True)(x)
mu = mass_scale*sp.exp(-q)
zero(mu.diff(x, 2)/mu + q.diff(x, 2) - q.diff(x)**2)
static_density = (mu.diff(x)**2 + 4*sp.pi*gravitational_constant*rho*mu**2)/2
euler_q = sp.diff(static_density, q) - sp.diff(sp.diff(static_density, q.diff(x)), x)
zero(euler_q - mu*(mu.diff(x, 2)-4*sp.pi*gravitational_constant*rho*mu))

a_exponent = sp.symbols("a_exponent", real=True)
lapse = (1 + 2*u)**(-a_exponent)
zero(lapse.diff(u).subs(u, 0) + 2*a_exponent)
zero(sp.series(lapse.subs(a_exponent, sp.Rational(1, 2))**2, u, 0, 3).removeO()
     - (1-2*u+4*u**2))

w, n = sp.symbols("w n", positive=True)
p = sp.symbols("p", real=True)
zero((w*w - (n*n+p*p)).subs(w, sp.sqrt(n*n+p*p)))
zero(sp.series(sp.sqrt(n*n+p*p)-n, p, 0, 5).removeO()
     - (p**2/(2*n)-p**4/(8*n**3)))

print("SymPy: Polarform, gewichtete Norm, reziproke Variation, PPN und KG-Limes bestanden.")
