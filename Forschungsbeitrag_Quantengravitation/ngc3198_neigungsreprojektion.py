#!/usr/bin/env python3
"""Profile-based inclination reprojection for NGC 3198.

Inputs: Begeman (1989) HI surface-density and ring-inclination tables, plus
SPARC's tabulated observed curve and baseline baryonic component curves.

For stars, the SPARC rotation-curve procedure's face-on correction is applied
as a pure normalization change at fixed radial profile. Since the thin-disk
Poisson equation is linear in surface density, Vdisk^2 scales by the same
factor without needing to solve the stellar Poisson problem again.

For gas, the Begeman HI profile is reprojected ring-by-ring and its thin-disk
potential is recalculated from the axisymmetric profile. The observed rotation
curve is deprojected with one shared inclination i=73 deg + delta. This is a
controlled profile-model comparison, not a refit of the HI data cube. The
published gas profile is azimuthally averaged and has no pointwise error table.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path
from typing import Iterable

import numpy as np
from scipy.integrate import quad
from scipy.special import ellipk

from sparc_dok308_quadratur import A0, KPC_M, ML, NGC3198


HERE = Path(__file__).parent
HI_CSV = HERE / "ngc3198_begeman1989_hi.csv"
G_KPC = 4.30091e-6  # kpc (km/s)^2 / Msun
DISTANCE_MPC = 13.8  # SPARC Table 1
I_SP = 73.0          # SPARC Table 1 adopted inclination
I_SIGMA = 3.0        # SPARC quoted uncertainty; prior used diagnostically
HELIUM_SP = 1.33     # SPARC mass models
OUTER_TAPER_ARCMIN = 12.0


def load_hi_profile() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    with HI_CSV.open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    radius_arcmin = np.array([float(row["radius_arcmin"]) for row in rows])
    sigma_hi = np.array([float(row["sigma_hi_msun_pc2"]) for row in rows])
    inclinations = np.array([
        float(row["i_begeman_deg"]) if row["i_begeman_deg"] else np.nan
        for row in rows
    ])
    return radius_arcmin, sigma_hi, inclinations


R_ARCMIN, SIGMA_HI, I_RING = load_hi_profile()
KNOWN_I = np.isfinite(I_RING)
R_KPC_ARCMIN = DISTANCE_MPC * 1000.0 * math.pi / 10800.0
R_KPC = R_ARCMIN * R_KPC_ARCMIN
R_OUT = OUTER_TAPER_ARCMIN * R_KPC_ARCMIN


def inclination_at(radius_arcmin: float) -> float:
    # Table 2 reaches 11 arcmin. No extrapolation is made beyond that point.
    if radius_arcmin > float(R_ARCMIN[KNOWN_I][-1]):
        raise ValueError(f"Begeman inclination unavailable at {radius_arcmin:.3f} arcmin")
    return float(np.interp(radius_arcmin, R_ARCMIN[KNOWN_I], I_RING[KNOWN_I]))


def sigma_basis(kind: str) -> tuple[np.ndarray, np.ndarray]:
    """Basis profiles for Sigma(delta)=Sigma_cos*cos(delta)-Sigma_tan*sin(delta)+fixed."""
    scale = SIGMA_HI * HELIUM_SP * 1.0e6
    cos_part = np.zeros_like(scale)
    tan_part = np.zeros_like(scale)
    fixed_part = np.zeros_like(scale)
    for j, radius in enumerate(R_ARCMIN):
        if math.isfinite(I_RING[j]):
            angle = math.radians(I_RING[j])
            cos_part[j] = scale[j]
            tan_part[j] = scale[j] * math.tan(angle)
        else:
            # At 11.5 arcmin the HI density is tabulated, but its inclination
            # is not. Keep that one datum unchanged instead of extrapolating i.
            fixed_part[j] = scale[j]
    parts = {"cos": cos_part, "tan": tan_part, "fixed": fixed_part}
    if kind not in parts:
        raise ValueError(kind)
    # Each basis uses the same radial knots and linear taper to zero at 12'.
    sigma = np.append(parts[kind], 0.0)
    return np.append(R_KPC, R_OUT), sigma


def potential(radius: float, radii: np.ndarray, sigma: np.ndarray) -> float:
    """Mid-plane potential of a razor-thin axisymmetric disk (km^2/s^2)."""
    def density(a: float) -> float:
        return float(np.interp(a, radii, sigma, left=sigma[0], right=0.0))

    def kernel(a: float) -> float:
        if a <= 0.0:
            return 0.0
        m = 4.0 * a * radius / (a + radius) ** 2
        # Complete elliptic K has an integrable logarithmic singularity at a=R.
        m = min(max(m, 0.0), 1.0 - 1e-15)
        return -4.0 * G_KPC * a * density(a) * ellipk(m) / (a + radius)

    points = [float(x) for x in radii[1:-1] if 0.0 < x < R_OUT]
    if 0.0 < radius < R_OUT:
        points.append(radius)
    points.sort()
    return quad(kernel, 0.0, R_OUT, points=points, epsabs=2e-6,
                epsrel=2e-7, limit=500)[0]


def gas_v2_from_profile(radius: float, radii: np.ndarray, sigma: np.ndarray) -> float:
    step = max(0.002, 2e-4 * radius)
    derivative = (potential(radius + step, radii, sigma)
                  - potential(max(radius - step, 1e-6), radii, sigma))
    derivative /= (radius + step - max(radius - step, 1e-6))
    return radius * derivative


def stellar_density_scale(delta_deg: float, stellar_convention: str) -> float:
    inclination = I_SP + delta_deg
    c0 = math.cos(math.radians(I_SP))
    ci = math.cos(math.radians(inclination))
    if stellar_convention == "sparc_webpage_divide_cos":
        return c0 / ci
    if stellar_convention == "thin_disk_multiply_cos":
        return ci / c0
    raise ValueError(stellar_convention)


def transformed_row(row: tuple[float, ...], delta_deg: float,
                    gas2: float, stellar_convention: str) -> tuple[float, ...]:
    radius, vobs, eobs, _, vdisk = row
    inclination = I_SP + delta_deg
    observed_scale = math.sin(math.radians(I_SP)) / math.sin(math.radians(inclination))
    # For optically thin emission, the measured projected area is cos(i) times
    # the disk-plane area, so S_face=S_sky*cos(i). SPARC's procedure webpage
    # states the inverse factor; retain that literal branch as a source audit.
    stellar_sigma_scale = stellar_density_scale(delta_deg, stellar_convention)
    vdisk_new = vdisk * math.sqrt(stellar_sigma_scale)
    vgas_new = math.copysign(math.sqrt(abs(gas2)), gas2)
    return (radius, vobs * observed_scale, eobs * observed_scale, vgas_new, vdisk_new)


def ffgft_v(row: tuple[float, ...], ml: float = ML) -> float:
    radius, _, _, vgas, vdisk = row
    vbar2 = vgas * abs(vgas) + ml * vdisk**2
    a_n = vbar2 * 1.0e6 / (radius * KPC_M)
    if a_n <= 0.0:
        raise ValueError(f"Nonpositive total Newtonian acceleration at R={radius} kpc")
    acceleration = math.sqrt(a_n*a_n + a_n*A0)
    return math.sqrt(acceleration * radius * KPC_M) / 1000.0


def gas_basis_curves() -> dict[str, list[float]]:
    curves = {}
    for kind in ("cos", "tan", "fixed"):
        radii, sigma = sigma_basis(kind)
        curves[kind] = [gas_v2_from_profile(row[0], radii, sigma) for row in NGC3198]
    return curves


def make_rows(delta_deg: float, basis: dict[str, list[float]],
              stellar_convention: str) -> list[tuple[float, ...]]:
    delta = math.radians(delta_deg)
    rows = []
    for j, source in enumerate(NGC3198):
        gas2 = (basis["cos"][j] * math.cos(delta)
                - basis["tan"][j] * math.sin(delta)
                + basis["fixed"][j])
        rows.append(transformed_row(source, delta_deg, gas2, stellar_convention))
    return rows


def evaluate(delta_deg: float, basis: dict[str, list[float]],
             ml: float = ML,
             stellar_convention: str = "sparc_page_inverse_cos") -> tuple[float, list[tuple[float, ...]]]:
    rows = make_rows(delta_deg, basis, stellar_convention)
    chi2 = ((delta_deg / I_SIGMA) ** 2)
    for row in rows:
        prediction = ffgft_v(row, ml)
        chi2 += ((prediction - row[1]) / row[2]) ** 2
    return chi2, rows


def fit_inclination_and_ml(basis: dict[str, list[float]],
                           stellar_convention: str,
                           ml_min: float = 0.1,
                           ml_max: float = 1.0,
                           ml_step: float = 0.005) -> tuple[float, float, float]:
    """Grid profile for shared inclination and constant stellar M/L in i=70..76 deg."""
    ml_grid = np.arange(ml_min, ml_max + ml_step/2, ml_step)
    best = (float("inf"), 0.0, 0.0)
    for delta in np.arange(-3.0, 3.0001, 0.05):
        rows = make_rows(float(delta), basis, stellar_convention)
        radii_m = np.array([row[0] * KPC_M for row in rows])
        observed = np.array([row[1] for row in rows])
        errors = np.array([row[2] for row in rows])
        gas_v2 = np.array([row[3] * abs(row[3]) for row in rows])
        disk_v2 = np.array([row[4] ** 2 for row in rows])
        a_n = (gas_v2[None, :] + ml_grid[:, None] * disk_v2[None, :]) * 1.0e6 / radii_m[None, :]
        if np.any(a_n <= 0.0):
            continue
        acceleration = np.sqrt(a_n*a_n + a_n*A0)
        predicted = np.sqrt(acceleration * radii_m[None, :]) / 1000.0
        data_chi = np.sum(((predicted - observed[None, :]) / errors[None, :]) ** 2, axis=1)
        total_chi = data_chi + (float(delta) / I_SIGMA) ** 2
        index = int(np.argmin(total_chi))
        candidate = (float(total_chi[index]), float(delta), float(ml_grid[index]))
        if candidate[0] < best[0]:
            best = candidate
    return best


def main() -> None:
    print(f"SPARC radial points: {len(NGC3198)}; D={DISTANCE_MPC} Mpc; "
          f"R_per_arcmin={R_KPC_ARCMIN:.4f} kpc; M/L*={ML}; He={HELIUM_SP}")
    print("Building the three HI gravity-basis profiles (this is the expensive step)...")
    basis = gas_basis_curves()
    baseline_residuals = []
    for j, source_row in enumerate(NGC3198):
        modeled_v2 = basis["cos"][j] + basis["fixed"][j]
        modeled_vgas = math.copysign(math.sqrt(abs(modeled_v2)), modeled_v2)
        baseline_residuals.append((modeled_vgas - source_row[3], source_row[3]))
    outer = [(d, v) for d, v in baseline_residuals if abs(v) >= 5.0]
    rms_outer = math.sqrt(sum(d*d for d, _ in outer) / len(outer))
    print(f"Baseline gas Poisson check (SPARC points with |Vgas|>=5): "
          f"N={len(outer)}, RMS={rms_outer:.2f} km/s")

    print("\nConditional fits: fixed and profiled stellar M/L (not a full data-cube likelihood):")
    print("delta_i prior sigma=3 deg; formal SPARC errors only; no profile covariance")
    output = HERE / "ngc3198_neigungsreprojektion_ergebnisse.csv"
    with output.open("w", newline="", encoding="utf-8") as target:
        writer = csv.writer(target)
        writer.writerow(["stellar_correction", "fit_mode", "delta_i_deg", "i_deg", "M_L",
                         "stellar_density_scale", "effective_stellar_normalization", "radius_kpc",
                         "vobs_km_s", "vobs_error_km_s", "vgas_km_s", "vdisk_ML1_km_s",
                         "vffgft_km_s", "residual_km_s", "standardized_residual"])
        for convention in ("thin_disk_multiply_cos", "sparc_webpage_divide_cos"):
            fixed_candidates = []
            for delta in np.arange(-3.0, 3.0001, 0.05):
                chi2, _ = evaluate(float(delta), basis, ml=ML,
                                   stellar_convention=convention)
                fixed_candidates.append((chi2, float(delta)))
            free_chi, free_delta, free_ml = fit_inclination_and_ml(basis, convention)
            sps_chi, sps_delta, sps_ml = fit_inclination_and_ml(
                basis, convention, ml_min=0.4, ml_max=0.6, ml_step=0.005)
            fits = (
                ("fixed_ml_0p5", (*min(fixed_candidates), ML)),
                ("free_ml_0p1_to_1", (free_chi, free_delta, free_ml)),
                ("sps_ml_0p4_to_0p6", (sps_chi, sps_delta, sps_ml)),
            )
            for fit_mode, (best_chi, best_delta, fitted_ml) in fits:
                _, rows = evaluate(best_delta, basis, ml=fitted_ml,
                                    stellar_convention=convention)
                prior = (best_delta / I_SIGMA) ** 2
                data_chi = best_chi - prior
                residuals = []
                print(f"{convention} / {fit_mode}: delta_i={best_delta:+.2f} deg, "
                      f"i={I_SP+best_delta:.2f} deg, M/L*={fitted_ml:.3f}, "
                      f"M/L* x density_scale={fitted_ml*stellar_density_scale(best_delta, convention):.4f}, "
                      f"chi2_data={data_chi:.3f}, chi2_prior={prior:.3f}, "
                      f"chi2_total={best_chi:.3f}, chi2_data/N={data_chi/len(rows):.3f}")
                for row in rows:
                    prediction = ffgft_v(row, fitted_ml)
                    residual = prediction - row[1]
                    standardized = residual / row[2]
                    residuals.append(residual)
                    writer.writerow([convention, fit_mode, f"{best_delta:.3f}",
                                     f"{I_SP+best_delta:.3f}", fitted_ml,
                                     f"{stellar_density_scale(best_delta, convention):.7f}",
                                     f"{fitted_ml*stellar_density_scale(best_delta, convention):.7f}",
                                     f"{row[0]:.5f}", f"{row[1]:.5f}", f"{row[2]:.5f}",
                                     f"{row[3]:.5f}", f"{row[4]:.5f}", f"{prediction:.5f}",
                                     f"{residual:.5f}", f"{standardized:.5f}"])
                print(f"  unweighted RMS residual={math.sqrt(np.mean(np.square(residuals))):.3f} km/s")
    print(f"Full curve residuals (6 x 43 points): {output.name}")


if __name__ == "__main__":
    main()
