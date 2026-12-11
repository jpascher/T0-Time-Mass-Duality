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


if __name__ == "__main__":
    torus_ground_state()
    mode_and_branch_models()
    weak_action()
    relativistic_models()
    uv_scaling()
