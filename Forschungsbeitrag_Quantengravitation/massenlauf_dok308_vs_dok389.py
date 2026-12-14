"""Compare Dok. 308's inertial law with Newtonian-equivalent/Dok. 389 profiles.

This is an algebraic consistency check for a spherical point-baryon exterior.
It does not identify the effective Newtonian density with a physical FFGFT source.
"""
import math

C = 299_792_458.0
G = 6.67430e-11
MPC_M = 3.0856775814913673e22
KPC_M = MPC_M / 1000.0
H0_KM_S_MPC = 66.82
H0_S = H0_KM_S_MPC * 1000.0 / MPC_M
A0 = C * H0_S / (2.0 * math.pi)
V_FLAT = 200_000.0  # illustrative reference speed, not a galaxy fit
EPSILON = (V_FLAT / C) ** 2
M_B = V_FLAT**4 / (G * A0)  # imposed BTFR equality for this comparison
R_M = math.sqrt(G * M_B / A0)


def rho_308_effective(r):
    """Newtonian-equivalent density from M_eff=r^2*a/G, for point M_B."""
    return M_B * A0 / (
        4.0 * math.pi * G * r * math.sqrt(M_B**2 + (M_B * A0 / G) * r**2)
    )


def rho_389_flat(r):
    """Dok. 389 source density reconstructed from a flat speed V_FLAT."""
    return V_FLAT**2 / (4.0 * math.pi * G * r**2)


def rho_142_same_profile(r):
    """A142 density for m proportional to r**epsilon (outer power profile)."""
    return (1.0 + EPSILON) * rho_389_flat(r)


def main():
    print(f"H0 = {H0_KM_S_MPC:.2f} km/s/Mpc (calibrated corpus value)")
    print(f"a0 = c H0/(2 pi) = {A0:.8e} m/s^2")
    print(f"illustrative Vflat = {V_FLAT/1000:.1f} km/s")
    print(f"M_b from imposed BTFR = {M_B/1.98847e30:.6g} solar masses")
    print(f"transition radius r_M = {R_M/KPC_M:.6g} kpc")
    print(f"epsilon = Vflat^2/c^2 = {EPSILON:.8e}")
    print("r/r_M | rho308_eff/rho389 | rho142/rho389")
    for q in (1.0, 10.0, 100.0):
        ratio_308 = rho_308_effective(q * R_M) / rho_389_flat(q * R_M)
        ratio_142 = rho_142_same_profile(q * R_M) / rho_389_flat(q * R_M)
        assert math.isclose(ratio_308, 1.0 / math.sqrt(1.0 + q**-2), rel_tol=1e-12)
        assert math.isclose(ratio_142, 1.0 + EPSILON, rel_tol=1e-12)
        print(f"{q:5.0f} | {ratio_308:.10f}       | {ratio_142:.10f}")
    print("As r/r_M -> infinity, rho308_eff/rho389 -> 1 exactly by the imposed BTFR.")
    print("The match is algebraic, not an independent observational confirmation.")


if __name__ == "__main__":
    main()
