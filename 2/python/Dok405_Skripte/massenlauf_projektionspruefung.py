#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rekonstruiert den DESI-Ziel-Massenlauf aus Dok. 392/404.

Dies ist eine bedingte Rueckrechnung, keine native FFGFT-Vorhersage:
E_kappa(z) wird als Zielabbildung eingesetzt und m/m0 = 1/(1+z)
folgt aus der Massenlesart.
"""

from math import sqrt

KAPPA = 2.10
A = 1.0 - KAPPA / 3.0
B = KAPPA / 3.0
Z_VALUES = (0.510, 0.706, 0.934, 1.321, 1.484, 2.330)
DESI = (
    (0.510, 0.622, 0.017),
    (0.706, 0.892, 0.021),
    (0.934, 1.223, 0.019),
    (1.321, 1.948, 0.045),
    (1.484, 2.386, 0.136),
    (2.330, 4.518, 0.097),
)


def e_of_z(z: float) -> float:
    """Dimensionslose Zielrate E(z)=H(z)/H0 aus dem Materie-Lambda-Template."""
    return sqrt(A * (1.0 + z) ** 3 + B)


def theta_of_z(z: float, intervals: int = 20_000) -> float:
    """Simpson-Quadratur von integral_0^z du/E(u); intervals muss gerade sein."""
    if intervals <= 0 or intervals % 2:
        raise ValueError("intervals muss eine positive gerade Zahl sein")
    h = z / intervals
    total = 1.0 / e_of_z(0.0) + 1.0 / e_of_z(z)
    for i in range(1, intervals):
        weight = 4.0 if i % 2 else 2.0
        total += weight / e_of_z(i * h)
    return total * h / 3.0


def mass_slope(z: float) -> float:
    """(1/m0) dm/dtheta bei m/m0=1/(1+z) und dtheta/dz=1/E."""
    return -e_of_z(z) / (1.0 + z) ** 2


def recursive_spiral_ap() -> tuple[list[tuple[float, float]], float]:
    """AP-Kandidat aus Dok. 295 unter den expliziten Identifikationen
    z=n/75 und theta=2*pi*D(n). Linear interpoliert wird d_n=100*xi_n.
    Diese Zuordnungen sind [S], nicht aus dem Korpus bewiesene Projektionen.
    """
    max_n = int(75 * max(z for z, _, _ in DESI)) + 2
    xi = [1.0 / 7500.0]
    for _ in range(max_n):
        xi.append(xi[-1] * (1.0 - 100.0 * xi[-1]))
    defect = [100.0 * value for value in xi]
    cumulative = [0.0]
    for left, right in zip(defect, defect[1:]):
        cumulative.append(cumulative[-1] + (left + right) / 2.0)

    rows = []
    chi2 = 0.0
    for z, observed, sigma in DESI:
        n = 75.0 * z
        index = int(n)
        fraction = n - index
        d_interp = defect[index] + fraction * (defect[index + 1] - defect[index])
        d_total = cumulative[index] + fraction * defect[index] + 0.5 * fraction**2 * (
            defect[index + 1] - defect[index]
        )
        # theta/(dtheta/dz); theta=2*pi*D(n), n=75*z.
        prediction = d_total / (75.0 * d_interp)
        chi2 += ((prediction - observed) / sigma) ** 2
        rows.append((z, prediction))
    return rows, chi2


def main() -> None:
    second_derivative_today = (1.0 + KAPPA) / 2.0
    print(f"kappa={KAPPA:.2f}; A={A:.8f}; B={B:.8f}")
    print("z       delta_theta       m/m0          (1/m0) dm/dtheta")
    for z in Z_VALUES:
        print(
            f"{z:5.3f}   {theta_of_z(z):.9f}   "
            f"{1.0 / (1.0 + z):.9f}   {mass_slope(z):+.9f}"
        )
    print(f"d(m/m0)/dtheta at z=0 = -1")
    print(f"d2(m/m0)/dtheta2 at z=0 = {second_derivative_today:.9f}")
    print(
        "near today: m/m0 = 1 - delta_theta + "
        f"{second_derivative_today / 2.0:.9f} delta_theta^2 + O(delta_theta^3)"
    )

    rows, chi2 = recursive_spiral_ap()
    print("\nDok. 295 candidate; assumptions z=n/75 and theta=2*pi*D(n) [S]")
    for z, prediction in rows:
        print(f"z={z:.3f}: D_M/D_H={prediction:.9f}")
    print(f"DESI chi2 (six diagonal errors) = {chi2:.6f}")


if __name__ == "__main__":
    main()
