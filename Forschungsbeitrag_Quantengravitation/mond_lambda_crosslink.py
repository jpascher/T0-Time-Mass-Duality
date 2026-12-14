"""Conditional dimensional cross-check: A142 homogeneous compensation vs Doc. 404.

This is not an FFGFT derivation: it assumes A142's rho_0 is identified with
the standard FLRW mass-equivalent density of Lambda_obs.
"""
from math import pi

C = 299_792_458.0
G = 6.67430e-11
H0 = 66.82 * 1000 / 3.085677581491367e22  # s^-1
RH = C / H0
LAMBDA_STAR = 1 / RH**2
KAPPAS = (2.10, 2.03, 2.06)


def main():
    print(f"H0 = {H0:.9e} s^-1; RH = {RH:.6e} m")
    print(f"Lambda* = 1/RH^2 = {LAMBDA_STAR:.6e} m^-2")
    for kappa in KAPPAS:
        lambda_obs = kappa * LAMBDA_STAR
        rho_equiv = lambda_obs * C**2 / (8*pi*G)
        lambda_t = -4*pi*G*rho_equiv / C**2
        print(f"kappa={kappa:.3f}: Lambda_obs={lambda_obs:.6e} m^-2")
        print(f"  rho_Lambda,eq={rho_equiv:.6e} kg/m^3")
        print(f"  Lambda_T={lambda_t:.6e} m^-2; |Lambda_T|/Lambda*={abs(lambda_t)/LAMBDA_STAR:.6f}")
        assert abs(lambda_t + lambda_obs/2) / lambda_obs < 1e-14
    print("CHECK: under rho_0=rho_Lambda,eq, Lambda_T=-Lambda_obs/2 identically.")
    print("STATUS: conditional identification only; no source/projection rule supplied by corpus.")


if __name__ == '__main__':
    main()
