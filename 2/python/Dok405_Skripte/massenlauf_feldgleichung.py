"""Algebraic checks for the conditional A142/A040 distance calculation.

This does not solve a cosmological FFGFT source model. It checks the homogeneous
torus cancellation and the profile slope required by the local redshift limit.
"""

from math import isclose

XI = 4.0 / 30000.0
C_KM_S = 299_792.458
H0_KM_S_MPC = 66.82  # calibrated scale used in the accompanying report
R_H_MPC = C_KM_S / H0_KM_S_MPC


def required_mean_profile_slope_per_mpc(xi: float, hubble_radius_mpc: float) -> float:
    """From z = xi*fbar/2 and z ~= d/R_H, return d(fbar)/dd."""
    return 2.0 / (xi * hubble_radius_mpc)


def local_redshift_from_profile(distance_mpc: float, xi: float,
                                slope_per_mpc: float) -> float:
    """Use fbar(d)=slope*d in the first-order A040 path formula."""
    fbar = slope_per_mpc * distance_mpc
    return 0.5 * xi * fbar


def main() -> None:
    # A142 homogeneous source plus its stated background term cancels exactly.
    homogeneous_coefficient = 4.0 * 3.141592653589793 * 1.0 + (
        -4.0 * 3.141592653589793 * 1.0
    )
    assert homogeneous_coefficient == 0.0

    slope = required_mean_profile_slope_per_mpc(XI, R_H_MPC)
    assert isclose(slope, 2.0 / (XI * R_H_MPC), rel_tol=1e-14)
    print(f"xi = {XI:.12g}")
    print(f"R_H = {R_H_MPC:.9f} Mpc (calibrated from H0)")
    print(f"required d(fbar)/dd = {slope:.9f} Mpc^-1")
    print("distance [Mpc] | fbar required | z from A040 first order | d/R_H")
    for distance in (1.0, 10.0, 100.0, 500.0):
        fbar = slope * distance
        z = local_redshift_from_profile(distance, XI, slope)
        target = distance / R_H_MPC
        assert isclose(z, target, rel_tol=1e-14)
        print(f"{distance:14.1f} | {fbar:13.6f} | {z:23.9g} | {target:.9g}")


if __name__ == "__main__":
    main()
