#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fourier-Gegenprobe zur statischen FFGFT-Massengleichung auf T^3.

Eine einzelne sinusfoermige Dichteperturbation wird auf dem periodischen
Raum geloest. Die Rechnung ist eine kontrollierte Kleinamplitudenentwicklung;
Clock-/Optik-Exponenten werden danach nur bedingt eingesetzt.
"""

from __future__ import annotations

import math
import sympy as sp
import numpy as np


def main() -> None:
    x, delta, k = sp.symbols("x delta k", positive=True, real=True)

    # Units: g=4*pi*G and rho_0 are chosen so g*rho_0 = |k|^2.
    # rho/rho_0 = 1 - delta*sin(k.x), |delta| < 1 ensures rho > 0.
    # Lambda_T = -|k|^2 + delta^2 |k|^2/2 + O(delta^4).
    # Positive ground-state profile, normalized to mean 1 through O(delta^2).
    phase = k * x
    mu = 1 + delta * sp.sin(phase) - delta**2 * sp.cos(2 * phase) / 8
    source_factor = -delta * k**2 * sp.sin(phase) + delta**2 * k**2 / 2
    residual = sp.diff(mu, x, 2) - source_factor * mu
    residual_coefficients = [sp.simplify(sp.expand_trig(sp.diff(residual, delta, n).subs(delta, 0) / math.factorial(n)))
                             for n in range(3)]
    if any(value != 0 for value in residual_coefficients):
        raise AssertionError(f"Fourier perturbation does not solve the equation: {residual_coefficients}")

    print("Static torus equation: Laplacian(mu)=(4*pi*G*rho+Lambda_T)*mu")
    print("rho/rho0 = 1 - delta*sin(k.x), with 4*pi*G*rho0=|k|^2")
    print("Lambda_T = -|k|^2 + delta^2*|k|^2/2 + O(delta^4)")
    print("mu = 1 + delta*sin(k.x) - delta^2*cos(2 k.x)/8 + O(delta^3)")
    print("Residual coefficients at orders delta^0, delta^1, delta^2: 0, 0, 0")
    print("rho is positive for |delta|<1; profile is a Fourier mode, not a cosmological source prediction.")

    # Independent Fourier-matrix check of the principal eigenvalue on a 2*pi
    # circle (the 3-torus solution depends on this one coordinate only).
    delta_num = 0.01
    truncation = 16
    modes = np.arange(-truncation, truncation + 1)
    hamiltonian = np.zeros((len(modes), len(modes)), dtype=complex)
    for row, n in enumerate(modes):
        for column, m in enumerate(modes):
            if n == m:
                hamiltonian[row, column] += n**2 + 1.0
            if n - m == 1:
                hamiltonian[row, column] += 0.5j * delta_num
            elif n - m == -1:
                hamiltonian[row, column] -= 0.5j * delta_num
    eigenvalues = np.linalg.eigvalsh(hamiltonian)
    lambda_t_numeric = -eigenvalues[0]
    lambda_t_perturbative = -1.0 + delta_num**2 / 2.0
    print(
        f"Fourier eigensolve N={truncation}: Lambda_T={lambda_t_numeric:.12f}; "
        f"second-order={lambda_t_perturbative:.12f}; "
        f"difference={lambda_t_numeric-lambda_t_perturbative:.3e}"
    )

    # Conditional projection only: T=1/mu; choose N=(T/T_o)^(1/2),
    # B=(T/T_o)^(-1/2), matching gamma=1 at leading weak-field order.
    # The corpus notes that this exponent does not close the second-order PPN
    # coefficient, so these numbers are a diagnostic, not a native prediction.
    amplitude = 0.01
    k_abs = 1.0
    mu_ref = 1.0 - amplitude**2 / 8

    def mu_num(s: float) -> float:
        return 1.0 + amplitude * math.sin(k_abs * s) - amplitude**2 * math.cos(2 * k_abs * s) / 8

    def redshift(s: float, direction: float = 1.0) -> float:
        return math.sqrt(mu_num(direction * s) / mu_ref) - 1.0

    def optical_distance(s: float, direction: float = 1.0) -> float:
        # Integral of B/N = mu/mu_ref through order delta^2.
        q = direction * k_abs
        return s + amplitude * (1.0 - math.cos(q * s)) / q + amplitude**2 * (
            s / 8.0 - math.sin(2.0 * q * s) / (16.0 * q)
        )

    print("\nConditional line-of-sight projection (delta=0.01, |k|=1, clock exponent 1/2):")
    print("r       z(+k)          z(-k)          chi(+k)")
    for distance in (0.1, 0.5, math.pi / 2, math.pi):
        print(
            f"{distance:5.3f}  {redshift(distance): .8e}  "
            f"{redshift(distance, -1.0): .8e}  {optical_distance(distance): .8f}"
        )
    print("At small r: z ~= (delta/2)*(k_hat dot n)*r; the linear slope reverses under n -> -n.")
    print("An isotropic positive Hubble slope therefore cannot come from this smooth static scalar endpoint profile alone.")


if __name__ == "__main__":
    main()
