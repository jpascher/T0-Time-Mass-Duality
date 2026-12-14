"""Consistency checks for the Dok. 392 mass reading against flat matter+Lambda.

The reference profile is imported from a flat Friedmann template with kappa
chosen as in Dok. 404. This is a representation/consistency check, not an
independent FFGFT prediction.
"""

from math import exp, pi, sqrt

KAPPA = 2.10
OMEGA_M = 1.0 - KAPPA / 3.0
OMEGA_L = KAPPA / 3.0
XI = 4.0 / 30000.0
DESI = (
    (0.510, 0.622, 0.017),
    (0.706, 0.892, 0.021),
    (0.934, 1.223, 0.019),
    (1.321, 1.948, 0.045),
    (1.484, 2.386, 0.136),
    (2.330, 4.518, 0.097),
)


def e_of_z(z: float) -> float:
    return sqrt(OMEGA_M * (1.0 + z) ** 3 + OMEGA_L)


def u_of_z(z: float, intervals: int = 20_000) -> float:
    """Dimensionless conformal lookback u=H0(eta_obs-eta_em)."""
    if intervals % 2:
        raise ValueError("Simpson interval count must be even")
    h = z / intervals
    total = 1.0 / e_of_z(0.0) + 1.0 / e_of_z(z)
    for i in range(1, intervals):
        total += (4.0 if i % 2 else 2.0) / e_of_z(i * h)
    return total * h / 3.0


def main() -> None:
    chi2 = 0.0
    print(f"kappa={KAPPA:.2f}, Omega_m={OMEGA_M:.6f}, Omega_Lambda={OMEGA_L:.6f}")
    print(
        "z | u=H0*deta | m/m0 | T/T0=lambda_C/lambda_C0 | "
        "E(z) | DM/DH | exp(-u) | exp-profile residual"
    )
    for z, observed, sigma in DESI:
        u = u_of_z(z)
        mass = 1.0 / (1.0 + z)
        e = e_of_z(z)
        ap = u * e
        # If the spiral phase is identified linearly with conformal time,
        # m/m0=exp(-u); compare this candidate with the imported Lambda profile.
        exp_mass = exp(-u)
        residual = exp_mass / mass - 1.0
        chi2 += ((ap - observed) / sigma) ** 2
        print(
            f"{z:.3f} | {u:.9f} | {mass:.9f} | {1/mass:.6f} | "
            f"{e:.9f} | {ap:.6f} | {exp_mass:.9f} | {100*residual:+.3f}%"
        )
        # Conditional A040/Dok.392 same-metric test.
        xi_f = mass**2 - 1.0
        print(
            f"    conditional same-metric identification: xi*f={xi_f:+.6f}, "
            f"f={xi_f/XI:+.3f}"
        )

    print(f"DESI AP chi2 for the imported kappa template = {chi2:.6f}")
    print("This reproduces the Lambda-based target; it is not an independent FFGFT fit.")
    print("If beta/(2*pi)=u, the recursive asymptotic profile reduces to exp(-u).")
    print("The corpus does not derive that beta-to-conformal-time identification.")


if __name__ == "__main__":
    main()
