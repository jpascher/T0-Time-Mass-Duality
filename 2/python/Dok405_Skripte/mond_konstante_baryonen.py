"""Deep-MOND consistency calculation for a constant baryonic source mass.

This verifies the algebraic consequence of the modified Poisson law used in
the corpus. It does not derive that law from FFGFT torus dynamics.
"""

from math import sqrt

G = 6.67430e-11                 # m^3 kg^-1 s^-2
M_SUN = 1.98847e30              # kg
M_B = 3.5e8 * M_SUN             # DDO 154 corpus test input
A0 = 1.033e-10                  # m s^-2, Dok. 308 script value


def deep_mond_acceleration(radius_m: float, mass_kg: float = M_B) -> float:
    """a=sqrt(G M a0)/r for a constant point-source mass in deep MOND."""
    return sqrt(G * mass_kg * A0) / radius_m


def circular_speed(radius_m: float, mass_kg: float = M_B) -> float:
    """Circular speed from v^2/r=a; independent of r in the deep-MOND limit."""
    return sqrt(radius_m * deep_mond_acceleration(radius_m, mass_kg))


def main() -> None:
    v_asymptotic = (G * M_B * A0) ** 0.25
    print("Assumptions: constant baryonic mass; spherical source; deep-MOND mu(x)=x")
    print(f"M_b = {M_B:.6e} kg; a0 = {A0:.6e} m/s^2")
    print("r [kpc] | a_MOND [m/s^2] | v_c [km/s]")
    kpc = 3.085677581491367e19
    for radius_kpc in (10.0, 20.0, 40.0):
        radius = radius_kpc * kpc
        acceleration = deep_mond_acceleration(radius)
        speed = circular_speed(radius) / 1000.0
        print(f"{radius_kpc:7.1f} | {acceleration:.6e} | {speed:10.4f}")

    print(f"asymptotic v=(G M_b a0)^(1/4) = {v_asymptotic / 1000:.4f} km/s")
    # Algebraic and numerical invariants for the implemented formulas.
    speeds = [circular_speed(r * kpc) for r in (10.0, 20.0, 40.0)]
    assert max(speeds) - min(speeds) < 1e-10
    assert abs(speeds[0] - v_asymptotic) < 1e-10
    print("CHECK: v_c is radius-independent in the assumed deep-MOND limit.")
    print("CHECK: [G M a0] = m^4/s^4, hence v has units m/s.")
    print("SCOPE: this checks the MOND consequence, not its FFGFT derivation.")


if __name__ == "__main__":
    main()
