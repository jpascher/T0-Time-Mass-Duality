"""Numerische und symbolische Gegenrechnungen der konstruktiven Teilmodelle."""

import math

import numpy as np
import sympy as sp
from scipy.integrate import quad


def exact(expression):
    result = sp.simplify(expression)
    if result != 0:
        raise AssertionError(result)


def close(actual, reference, tolerance=1e-10):
    if not math.isclose(actual, reference, rel_tol=tolerance, abs_tol=tolerance):
        raise AssertionError(f"{actual!r} != {reference!r}")


def torus_ground_state():
    # Units chosen so that 4πG = 1. Analytic Λ_T = -10.
    strength, epsilon = 10.0, 0.1
    errors = []
    for size in (16, 32, 64, 128):
        cosine = np.cos(2 * np.pi * np.arange(size) / size)
        analytic_mode = 1 + epsilon * cosine
        rho = strength - 4 * np.pi**2 * epsilon * cosine / analytic_mode
        identity = np.eye(size)
        laplace_negative = size**2 * (2 * identity - np.roll(identity, 1, 0)
                                      - np.roll(identity, -1, 0))
        eigenvalues, eigenvectors = np.linalg.eigh(laplace_negative + np.diag(rho))
        eigenvalue = eigenvalues[0]
        mode = eigenvectors[:, 0] * np.sign(eigenvectors[:, 0].sum())
        assert np.all(mode > 0) and rho.min() < eigenvalue < rho.mean()
        close(eigenvalue, rho @ mode / mode.sum())
        errors.append(abs(eigenvalue - strength))
        print(f"Torus N={size:3d}: Lambda_T={-eigenvalue:.10f}, Fehler={errors[-1]:.3g}")
    assert all(3.9 < earlier / later < 4.1 for earlier, later in zip(errors, errors[1:]))


def mode_and_branch_models():
    baseline = np.diag([0.0, 10.0, 10.0, 18.0])
    projector = np.diag([0.0, 1.0, 1.0, 0.0])
    for mass in (0.25, 0.75):
        modified = baseline + (mass**2 * np.eye(4) - baseline) @ projector
        assert np.allclose(np.linalg.eigvalsh(modified), [0, mass**2, mass**2, 18])
    for phase in (0.0, math.pi / 6, math.pi / 2, math.pi):
        state = np.exp(1j * phase * np.array([[1.0, 0.5], [0.5, 1.0]])) / 2
        close(2 * abs(np.linalg.det(state)), abs(math.sin(phase / 2)))
        local = np.outer(np.exp(1j * np.array([0.2, 0.7])),
                         np.exp(1j * np.array([0.3, 0.9]))) / 2
        close(abs(np.linalg.det(local)), 0)
    print("Inverse Spektralkonstruktion und branchenspezifische Concurrence geprüft.")


def weak_action():
    # One spatial period, fixed 4πG = 1. The source has a nonzero mean.
    x = sp.symbols("x", real=True)
    rho = 3 + sp.cos(2*sp.pi*x)
    phi = -sp.cos(2*sp.pi*x)/(4*sp.pi**2)
    exact(phi.diff(x, 2) - (rho-3))
    exact(sp.integrate(phi, (x, 0, 1)))
    hamiltonian = sp.integrate(rho*phi + phi.diff(x)**2/2, (x, 0, 1))
    exact(hamiltonian - sp.integrate(rho*phi/2, (x, 0, 1)))
    print("Periodische Poisson-Gleichung und Eliminierung in der schwachen Wirkung geprüft.")


def relativistic_models():
    r, a, b = sp.symbols("r a b", positive=True)
    u = sp.symbols("u", real=True)
    omega = 1 + 2*u
    lapse = (5-omega)/(3+omega)
    radial = ((3+omega)/4)**2
    exact(sp.series(lapse**2, u, 0, 3).removeO() - (1-2*u+2*u**2))
    exact(sp.series(radial, u, 0, 2).removeO() - (1+u))
    areal = r*(1+b/(2*r))**2
    exact(1-2*b/areal - lapse.subs(u, b/r)**2)
    exact(areal.diff(r)**2/(1-2*b/areal) - radial.subs(u, b/r)**2)
    enclosed = b*r**3/(r**2+a**2)**sp.Rational(3, 2)
    exact(enclosed.diff(r) - 3*b*a**2*r**2/(r**2+a**2)**sp.Rational(5, 2))
    exact(sp.limit(enclosed, r, sp.oo) - b)
    metric = 1-2*enclosed/r
    exact(metric.diff(r).subs(r, sp.sqrt(2)*a))
    exact(metric.subs(r, sp.sqrt(2)*a) - (1-4*b/(3*sp.sqrt(3)*a)))
    curvature = metric.diff(r, 2)**2 + 4*(metric.diff(r)/r)**2 + 4*((1-metric)/r**2)**2
    exact(sp.limit(curvature, r, 0) - 96*b**2/a**6)
    print("Schwarzschild-Abbildung, glatte Quelle, Horizontgrenze und Kernkrümmung geprüft.")


def uv_scaling():
    # Rescale k for M*=1 at fixed heat time before quadrature.
    for s in (1e-3, 1e-6, 1e-9):
        def weight(q):
            return q*q*math.exp(-q**6-s**(2/3)*q*q)

        integral = quad(weight, 0, 8, epsabs=1e-12)[0]
        moment = quad(lambda q: weight(q)*(q**6+s**(2/3)*q*q),
                      0, 8, epsabs=1e-12)[0]
        spectral_dimension = 1 + 2*moment/integral
        assert 2 < spectral_dimension < 2.01
        print(f"Kontinuum M*=1, s={s:.0e}: d_s={spectral_dimension:.9f}")
    # Frequency integration of the UV tadpole gives radial integral ∫dk/k.
    for cutoff in (10, 100, 1000):
        integral = quad(lambda k: 1/k, 1, cutoff)[0]
        close(integral, math.log(cutoff))


def source_rule_on_torus():
    """Self part of the quadratic source form on a periodic lattice.

    Operator-valued rule: <psi|rho(x)rho(y)|psi> = delta_xy |psi(x)|^2 in the
    one-particle sector, so the self energy is K(0)/2 for every state when K
    depends only on x-y. Mean-field rule: depends on the configuration.
    """
    rng = np.random.default_rng(403)
    size = 64
    x = np.arange(size)
    distance = np.minimum(x, size - x)
    kernel = -1.0/np.sqrt(distance**2 + 1.0)        # smoothed attractive kernel
    K = kernel[(x[:, None] - x[None, :]) % size]    # translation invariant
    operator_values, mean_field_values = [], []
    for _ in range(200):
        psi = rng.normal(size=size) + 1j*rng.normal(size=size)
        psi /= np.linalg.norm(psi)
        density = np.abs(psi)**2
        operator_values.append(0.5*np.sum(np.diag(K)*density))
        mean_field_values.append(0.5*density @ K @ density)
    for value in operator_values:
        close(value, 0.5*kernel[0])
    localized = np.zeros(size); localized[0] = 1.0
    spread = np.full(size, 1.0/size)
    assert abs(0.5*localized @ K @ localized - 0.5*spread @ K @ spread) > 0.1
    assert np.ptp(mean_field_values) > 1e-3
    print("Quellenregel auf dem Torus: Selbstanteil operatorwertig konstant "
          f"({0.5*kernel[0]:.6f}), Erwartungswertkopplung konfigurationsabhängig "
          f"(Spanne {np.ptp(mean_field_values):.3e}).")


def lattice_deformation_tensor():
    """Gravitational wave as deformation of the spatial period lattice.

    A symmetric deformation eps of the lattice basis changes the metric by
    h = 2 eps and every mode frequency by -h^{ab} k_a k_b (same rule for all
    modes). Its transverse-traceless part has two independent components.
    """
    e = sp.symbols('e11 e12 e13 e22 e23 e33')
    eps = sp.Matrix([[e[0], e[1], e[2]], [e[1], e[3], e[4]], [e[2], e[4], e[5]]])
    t = sp.symbols('t')
    basis = sp.eye(3) + t*eps
    metric = basis.T*basis
    assert sp.simplify(sp.diff(metric, t).subs(t, 0) - 2*eps).is_zero_matrix  # h = 2 eps
    k = sp.Matrix(sp.symbols('k1 k2 k3'))
    k_def = basis.inv().T*k                             # dual lattice
    omega2 = (k_def.T*k_def)[0]
    exact(sp.diff(omega2, t).subs(t, 0) + (k.T*(2*eps)*k)[0])
    # TT projection along z: rank of the projector on symmetric matrices.
    n = np.array([0.0, 0.0, 1.0])
    P = np.eye(3) - np.outer(n, n)
    basis_sym = []
    for i in range(3):
        for j in range(i, 3):
            m = np.zeros((3, 3)); m[i, j] = m[j, i] = 1.0
            basis_sym.append(m)
    images = [(P @ m @ P - 0.5*P*np.trace(P @ m)).ravel() for m in basis_sym]
    rank = np.linalg.matrix_rank(np.array(images))
    assert rank == 2
    # A single scalar (a delta + b kk) has no TT part.
    scalar = 0.7*np.eye(3) + 1.3*np.outer(n, n)
    assert np.allclose(P @ scalar @ P - 0.5*P*np.trace(P @ scalar), 0)
    print("Periodengitter: h=2*eps, Frequenzaenderung -h^ab k_a k_b fuer alle "
          f"Moden, TT-Anteil mit {rank} Polarisationen; Skalar ohne TT-Anteil.")


def uv_scale_from_carrier():
    """M* = E_P/xi equals 1/L0 and cuts the logarithmic tadpole."""
    xi, E_P = sp.Rational(4, 30000), sp.symbols('E_P', positive=True)
    L0 = xi/E_P                                         # xi * l_P, l_P = 1/E_P
    exact(1/L0 - E_P/xi)
    M_star = 1.220890e19*30000/4                        # GeV
    tadpole = quad(lambda q: 1/q, 0.000510999/M_star, 1, limit=200)[0]
    close(tadpole, math.log(M_star/0.000510999), 1e-8)
    print(f"UV-Skala: M*=E_P/xi={M_star:.3e} GeV = 1/L0, Tadpol bis M* "
          f"endlich, ln(M*/m_e)={tadpole:.2f}.")


if __name__ == "__main__":
    torus_ground_state()
    mode_and_branch_models()
    weak_action()
    relativistic_models()
    uv_scaling()
    source_rule_on_torus()
    lattice_deformation_tensor()
    uv_scale_from_carrier()
