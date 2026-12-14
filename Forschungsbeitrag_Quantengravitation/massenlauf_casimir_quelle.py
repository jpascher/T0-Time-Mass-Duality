"""Reproduce the corpus Casimir/CMB density comparison.

The script checks dimensions through SI units and algebraic identities only.
It does not identify this homogeneous density with A142's source or assume a
cosmic volume.
"""

from cmath import exp
from itertools import product
from math import isclose, pi, sqrt

XI = 4.0 / 30000.0
T_CMB_K = 2.72548
HBAR_J_S = 1.054_571_817e-34
C_M_S = 299_792_458.0
K_B_J_K = 1.380_649e-23


def main() -> None:
    thermal_energy = K_B_J_K * T_CMB_K
    hbar_c = HBAR_J_S * C_M_S
    l_xi_m = (15.0 * XI / pi**2) ** 0.25 * hbar_c / thermal_energy

    rho_cmb = (pi**2 / 15.0) * thermal_energy**4 / hbar_c**3
    rho_vac_t0 = XI * hbar_c / l_xi_m**4
    rho_casimir_plates = pi**2 * hbar_c / (720.0 * l_xi_m**4)
    rho_mass_equivalent = rho_vac_t0 / C_M_S**2

    assert isclose(rho_vac_t0, rho_cmb, rel_tol=1e-14)
    assert isclose(rho_casimir_plates / rho_cmb,
                   pi**2 / (720.0 * XI), rel_tol=1e-14)

    # Finite-cutoff check of the A075 plane-wave result |phi_k(x)|^2 = 1/V.
    # This is an illustration of spatial uniformity, not the full FFGFT sum.
    side_m = 1.0e-3
    volume_m3 = side_m**3
    lattice = [n for n in product(range(-1, 2), repeat=3) if n != (0, 0, 0)]
    sample_points = [
        (0.0, 0.0, 0.0),
        (0.13 * side_m, 0.37 * side_m, 0.81 * side_m),
        (0.5 * side_m, 0.5 * side_m, 0.5 * side_m),
    ]
    mode_densities = []
    for point in sample_points:
        rho_point = 0.0
        for n in lattice:
            k = tuple(2.0 * pi * ni / side_m for ni in n)
            omega = C_M_S * sqrt(sum(ki**2 for ki in k))
            phase = sum(ki * xi for ki, xi in zip(k, point))
            phi = exp(1j * phase) / sqrt(volume_m3)
            rho_point += 0.5 * HBAR_J_S * omega * abs(phi) ** 2
        mode_densities.append(rho_point)
    assert max(mode_densities) - min(mode_densities) <= 1e-13 * max(mode_densities)

    print(f"xi = {XI:.12g}")
    print(f"T_CMB = {T_CMB_K:.5f} K")
    print(f"L_xi = {l_xi_m * 1e6:.6f} micrometres")
    print(f"rho_CMB (blackbody) = {rho_cmb:.9e} J/m^3")
    print(f"rho_vac^T0 = xi*hbar*c/L_xi^4 = {rho_vac_t0:.9e} J/m^3")
    print(f"rho_vac^T0/c^2 = {rho_mass_equivalent:.9e} kg/m^3")
    print(f"|rho_Casimir(L_xi)| = {rho_casimir_plates:.9e} J/m^3")
    print(f"|rho_Casimir|/rho_CMB = {rho_casimir_plates/rho_cmb:.9f}")
    print("Finite Fourier-lattice density at 3 positions (J/m^3):")
    for rho_point in mode_densities:
        print(f"  {rho_point:.9e}")
    print("A142 homogeneous substitution: (4*pi*G*rho0 + Lambda_T) = 0")
    print("Total cosmic mass not evaluated: corpus does not set the spatial volume.")


if __name__ == "__main__":
    main()
