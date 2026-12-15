"""Reconstruct a finite-core source profile from the FFGFT mass-gradient law.

Uses Dok. 389 equations a=-c^2 grad(log m) and
laplacian(log m)=4*pi*G*rho/c^2. The chosen flat-curve target is an inverse
reconstruction, not a forward prediction of the FFGFT source dynamics.
"""

from math import exp, isclose, log, sqrt

G = 6.67430e-11                 # m^3 kg^-1 s^-2
C = 299_792_458.0              # m/s
V_FLAT = 200_000.0              # illustrative target speed, m/s
KPC = 3.085677581491367e19      # m
R_CORE = 2.0 * KPC              # illustrative finite core radius
EPSILON = (V_FLAT / C) ** 2


def log_mass_ratio(radius_m: float) -> float:
    return 0.5 * EPSILON * log(1.0 + (radius_m / R_CORE) ** 2)


def inward_acceleration_magnitude(radius_m: float) -> float:
    return V_FLAT**2 * radius_m / (radius_m**2 + R_CORE**2)


def circular_speed(radius_m: float) -> float:
    return sqrt(radius_m * inward_acceleration_magnitude(radius_m))


def source_density(radius_m: float) -> float:
    r2, c2 = radius_m**2, R_CORE**2
    return V_FLAT**2 / (4.0 * 3.141592653589793 * G) * (r2 + 3.0 * c2) / (r2 + c2) ** 2


def enclosed_source_mass(radius_m: float) -> float:
    return V_FLAT**2 * radius_m**3 / (G * (radius_m**2 + R_CORE**2))


def main() -> None:
    print("Assumptions: Dok. 389 mass-gradient + Poisson equations; target flat speed")
    print(f"v_f={V_FLAT/1000:.1f} km/s, r_c={R_CORE/KPC:.1f} kpc, v_f^2/c^2={EPSILON:.6e}")
    print("r [kpc] | m(r)/m(0) | rho [kg/m^3] | v_c [km/s] | M_enc [Msun]")
    m_sun = 1.98847e30
    for r_kpc in (0.0, 2.0, 5.0, 10.0, 20.0, 50.0):
        r = r_kpc * KPC
        mass_ratio = 1.0 if r == 0 else exp(log_mass_ratio(r))
        speed = 0.0 if r == 0 else circular_speed(r) / 1000.0
        enclosed = enclosed_source_mass(r) / m_sun
        print(f"{r_kpc:7.1f} | {mass_ratio:.9f} | {source_density(r):.6e} | {speed:10.3f} | {enclosed:.4e}")

    # Check Newton/Poisson source equivalence at representative radii.
    for r_kpc in (0.2, 2.0, 10.0, 50.0):
        r = r_kpc * KPC
        acceleration_from_mass_gradient = inward_acceleration_magnitude(r)
        acceleration_from_enclosed_source = G * enclosed_source_mass(r) / r**2
        assert isclose(acceleration_from_mass_gradient, acceleration_from_enclosed_source, rel_tol=1e-12)

    central_density = source_density(0.0)
    assert all(source_density(r * KPC) < central_density for r in (0.5, 2.0, 10.0))
    assert circular_speed(0.1 * R_CORE) < circular_speed(20.0 * R_CORE)
    assert abs(circular_speed(20.0 * R_CORE) / V_FLAT - 1.0) < 0.002
    ratio_100 = 100.0**EPSILON
    print(f"m(100 r)/m(r) on outer power-law profile = {ratio_100:.9f}")
    print("CHECK: mass-gradient acceleration and enclosed-source force agree.")
    print("CHECK: source density is finite/maximal at the center and tends to r^-2.")
    print("STATUS: reconstructed consistency profile; source selection remains open.")


if __name__ == "__main__":
    main()
