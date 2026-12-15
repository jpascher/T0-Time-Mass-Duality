"""Compare A142's Laplacian-of-mass equation with Dok. 389's log-mass equation.

Profiles are reconstructed from a chosen flat-rotation target. This checks internal
algebra only; it is not a FFGFT prediction selecting a galactic source profile.
"""
from math import isclose, pi

C = 299_792_458.0
G = 6.67430e-11
V = 200_000.0
EPS = (V / C) ** 2
RC = 2.0 * 3.085677581491367e19


def rho_389(r):
    # Dok. 389: laplacian(log m) = 4 pi G rho / c^2
    return C**2 * EPS / (4 * pi * G * (r*r + RC*RC)) * 3 if r == 0 else None


def rho_389_core(r):
    return C**2 * EPS / (4*pi*G) * (r*r + 3*RC*RC) / (r*r + RC*RC)**2


def rho_142_core(r):
    # A142: laplacian(m) = (4 pi G/c^2) rho m in SI
    return C**2 * EPS / (4*pi*G) * (3*RC*RC + (1+EPS)*r*r) / (r*r + RC*RC)**2


def main():
    print(f"epsilon=v^2/c^2 = {EPS:.12e}")
    # For m=r^epsilon in three spatial dimensions:
    # Delta(log m)=epsilon/r^2 (not epsilon^2/r^2),
    # |grad(log m)|^2=epsilon^2/r^2,
    # Delta(m)/m=epsilon(1+epsilon)/r^2.
    rho389_power_coefficient = EPS
    rho142_power_coefficient = EPS * (1 + EPS)
    assert isclose(rho142_power_coefficient, EPS + EPS**2, rel_tol=1e-14)
    print(f"power profile: Delta(log m)*r^2 = {rho389_power_coefficient:.12e}")
    print(f"power profile: |grad(log m)|^2*r^2 = {EPS**2:.12e}")
    print(f"power profile: [Delta(m)/m]*r^2 = {rho142_power_coefficient:.12e}")
    print(f"outer rho_142/rho_389 = {1+EPS:.12e}; relative difference={EPS:.6e}")
    print("r [kpc] | rho_389 [kg/m^3] | rho_142 [kg/m^3] | relative difference")
    for rkpc in (0.0, 2.0, 10.0, 100.0):
        r = rkpc * RC / 2.0
        a, b = rho_389_core(r), rho_142_core(r)
        print(f"{rkpc:7.1f} | {a:.8e} | {b:.8e} | {(b/a-1):.8e}")
        assert b >= a
    # The origin values coincide; the difference tends to epsilon asymptotically.
    assert isclose(rho_142_core(0)/rho_389_core(0), 1.0, rel_tol=1e-14)
    outer_r = 1e8 * RC
    assert isclose(rho_142_core(outer_r)/rho_389_core(outer_r), 1+EPS, rel_tol=1e-10)
    print("CHECK: regular-core formulas agree at the center and approach 1+epsilon outside.")
    print("STATUS: conditional profile comparison; neither equation independently selects rho(r).")


if __name__ == "__main__":
    main()
