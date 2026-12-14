#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lambda-unabhaengige CC-Probe fuer H(z)=H0(1+z).

Die Eingaben sind die 17 Zeilen mit Correlated=No aus der oeffentlichen
32-Punkte-Kompilation. H0 wird einmal aus diesen CC-Daten profiliert;
zusaetzlich wird die FFGFT-Strukturform H0=66.82 als extern kalibrierter
Vergleich gerechnet. Fehler werden diagonal behandelt; das ist eine
explorative Probe, keine vollstaendige Likelihood mit SPS-Kovarianz.
"""

from math import sqrt

# z, H(z) [km s^-1 Mpc^-1], sigma_H; CSV rows marked Correlated=No.
DATA = (
    (0.07, 69.0, 19.6),
    (0.09, 69.0, 12.0),
    (0.12, 68.6, 26.2),
    (0.17, 83.0, 8.0),
    (0.20, 72.9, 29.6),
    (0.27, 77.0, 14.0),
    (0.28, 88.8, 36.6),
    (0.40, 95.0, 17.0),
    (0.47, 89.0, 34.0),
    (0.48, 97.0, 62.0),
    (0.75, 98.8, 33.6),
    (0.88, 90.0, 40.0),
    (0.90, 117.0, 23.0),
    (1.30, 168.0, 17.0),
    (1.43, 177.0, 18.0),
    (1.53, 140.0, 14.0),
    (1.75, 202.0, 40.0),
)
# Fifteen Moresco points from the source repository's HzTable_MM_BC03.dat:
# z, H(z), total error, statistical error, metallicity contribution.
MORESCO = (
    (0.1791, 74.91, 3.8069262, 3.8, 0.5),
    (0.1993, 74.96, 4.9001352, 4.9, 0.6),
    (0.3519, 82.78, 13.94843, 13.0, 4.8),
    (0.3802, 83.00, 13.54, 4.3, 12.9),
    (0.4004, 76.97, 10.18, 2.1, 10.0),
    (0.4247, 87.08, 11.24, 2.4, 11.0),
    (0.4497, 92.78, 12.9, 4.5, 12.1),
    (0.4783, 80.91, 9.044, 2.1, 8.8),
    (0.5929, 103.8, 12.49752, 11.6, 4.5),
    (0.6797, 91.6, 7.961872, 6.4, 4.3),
    (0.7812, 104.5, 12.19515, 9.4, 6.1),
    (0.8754, 125.1, 16.70085, 15.3, 6.0),
    (1.037, 153.7, 19.6736, 13.6, 14.9),
    (1.363, 160.0, 32.63, 23.07, 23.07),
    (1.965, 186.5, 49.58, 35.05, 35.05),
)
# z, IMF [%], stellar-library [%], SPS [%], conservative SPS-o-o-o [%]
SYSTEMATICS = (
    (0.075, 0.47, 7.40, 15.86, 9.91), (0.125, 0.47, 7.40, 14.23, 6.98),
    (0.175, 0.47, 7.40, 13.34, 5.40), (0.225, 0.47, 7.40, 13.21, 5.40),
    (0.275, 0.47, 7.40, 13.29, 5.40), (0.325, 0.47, 7.40, 12.20, 5.40),
    (0.375, 0.47, 7.40, 12.99, 5.40), (0.425, 0.47, 7.40, 10.29, 6.20),
    (0.475, 0.46, 7.39, 8.91, 5.86), (0.525, 0.23, 7.40, 9.99, 6.51),
    (0.575, 0.28, 6.87, 10.09, 6.12), (0.625, 0.47, 6.65, 11.17, 6.21),
    (0.675, 0.47, 6.57, 11.12, 5.71), (0.725, 0.47, 5.90, 10.81, 5.16),
    (0.775, 0.45, 6.03, 10.75, 5.05), (0.825, 0.47, 6.10, 10.75, 5.05),
    (0.875, 0.47, 5.89, 9.08, 2.79), (0.925, 0.44, 5.80, 8.62, 3.70),
    (0.975, 0.40, 5.94, 7.32, 3.65), (1.025, 0.27, 6.07, 5.84, 3.37),
    (1.075, 0.20, 6.08, 6.02, 3.49), (1.125, 0.20, 6.07, 4.72, 2.33),
    (1.175, 0.19, 6.09, 4.31, 2.33), (1.225, 0.19, 6.09, 3.90, 2.33),
    (1.275, 0.19, 6.09, 3.90, 2.33), (1.325, 0.20, 6.09, 3.91, 2.34),
    (1.375, 0.19, 6.09, 3.90, 2.34), (1.425, 0.19, 6.09, 3.90, 2.33),
    (1.475, 0.20, 6.09, 3.91, 2.34),
)
H0_FFGFT_CALIBRATED = 66.82  # km s^-1 Mpc^-1; external calibration, not prediction.


def chi2(h0: float) -> float:
    return sum(((h0 * (1.0 + z) - hz) / sigma) ** 2 for z, hz, sigma in DATA)


def systematic_at(z: float, column: int) -> float:
    """Linear interpolation, matching numpy.interp endpoint behavior."""
    if z <= SYSTEMATICS[0][0]:
        return SYSTEMATICS[0][column] / 100.0
    if z >= SYSTEMATICS[-1][0]:
        return SYSTEMATICS[-1][column] / 100.0
    for left, right in zip(SYSTEMATICS, SYSTEMATICS[1:]):
        if left[0] <= z <= right[0]:
            fraction = (z - left[0]) / (right[0] - left[0])
            return (left[column] + fraction * (right[column] - left[column])) / 100.0
    raise AssertionError("interpolation interval not found")


def cholesky(matrix: list[list[float]]) -> list[list[float]]:
    n = len(matrix)
    lower = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            value = matrix[i][j] - sum(lower[i][k] * lower[j][k] for k in range(j))
            if i == j:
                if value <= 0.0:
                    raise ValueError("covariance matrix is not positive definite")
                lower[i][j] = sqrt(value)
            else:
                lower[i][j] = value / lower[j][j]
    return lower


def solve_cholesky(lower: list[list[float]], vector: list[float]) -> list[float]:
    n = len(vector)
    forward = [0.0] * n
    for i in range(n):
        forward[i] = (vector[i] - sum(lower[i][j] * forward[j] for j in range(i))) / lower[i][i]
    result = [0.0] * n
    for i in range(n - 1, -1, -1):
        result[i] = (forward[i] - sum(lower[j][i] * result[j] for j in range(i + 1, n))) / lower[i][i]
    return result


def covariance_fit(systematics: tuple[int, ...]) -> tuple[float, float, float, float]:
    """GLS fit with notebook covariance: diag(errHz^2) + correlated outer products.

    Systematics columns: 1=IMF, 2=stellar library, 3=SPS, 4=SPS-ooo.
    """
    # The authors' notebook calls numpy.interp, which carries endpoint values
    # beyond the systematic grid. Preserve that recipe, and flag the z=1.965
    # endpoint carry-forward as a limitation rather than an independently
    # measured high-z systematic.
    points = MORESCO
    n = len(points)
    covariance = [[0.0] * n for _ in range(n)]
    for i, (zi, hi, sigma, _, _) in enumerate(points):
        covariance[i][i] = sigma**2
        for j, (zj, hj, _, _, _) in enumerate(points):
            for column in systematics:
                covariance[i][j] += (
                    hi * systematic_at(zi, column) * hj * systematic_at(zj, column)
                )
    lower = cholesky(covariance)
    x = [1.0 + row[0] for row in points]
    y = [row[1] for row in points]
    inv_x = solve_cholesky(lower, x)
    inv_y = solve_cholesky(lower, y)
    dot = lambda first, second: sum(a * b for a, b in zip(first, second))
    h0 = dot(x, inv_y) / dot(x, inv_x)
    sigma_h0 = sqrt(1.0 / dot(x, inv_x))
    residual = [obs - h0 * model for obs, model in zip(y, x)]
    chi2_fit = dot(residual, solve_cholesky(lower, residual))
    residual_fixed = [obs - H0_FFGFT_CALIBRATED * model for obs, model in zip(y, x)]
    chi2_fixed = dot(residual_fixed, solve_cholesky(lower, residual_fixed))
    return h0, sigma_h0, chi2_fit, chi2_fixed


def main() -> None:
    numerator = sum((1.0 + z) * hz / sigma**2 for z, hz, sigma in DATA)
    denominator = sum((1.0 + z) ** 2 / sigma**2 for z, _, sigma in DATA)
    h0_fit = numerator / denominator
    sigma_h0 = 1.0 / sqrt(denominator)
    print("Cosmic chronometers: exponential mass-reading H(z)=H0(1+z)")
    print(f"uncorrelated points = {len(DATA)}")
    print(f"profiled H0 = {h0_fit:.3f} +/- {sigma_h0:.3f} km s^-1 Mpc^-1")
    print(f"chi2(H0 profiled) = {chi2(h0_fit):.3f} / {len(DATA)-1} dof")
    print(
        f"chi2(H0={H0_FFGFT_CALIBRATED:.2f}, external calibration) = "
        f"{chi2(H0_FFGFT_CALIBRATED):.3f} / {len(DATA)} dof"
    )
    print(
        "Scope: diagonal errors only; H0 in the second line is calibrated, "
        "not independently predicted by the FFGFT."
    )
    print("\nMoresco 15-point subset with published covariance recipe:")
    for name, columns in (
        ("suggested", (1, 4)),
        ("conservative", (1, 3, 4)),
        ("extra-conservative", (1, 2, 3)),
    ):
        h0, error, fit_chi2, fixed_chi2 = covariance_fit(columns)
        print(
            f"{name}: H0={h0:.3f}+/-{error:.3f}; "
            f"chi2_fit={fit_chi2:.3f}/14; chi2_H0_66.82={fixed_chi2:.3f}/15"
        )
    print("Scope: at z=1.965 numpy.interp carries the z=1.475 systematic endpoint; not a measured high-z covariance.")


if __name__ == "__main__":
    main()
