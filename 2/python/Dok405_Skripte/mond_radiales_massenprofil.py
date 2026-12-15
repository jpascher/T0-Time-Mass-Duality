"""Conditional radial-profile audit for a finite-core FFGFT mass scale.

Tests two different corpus-inspired routes without identifying them:
1) Newton-like force law with a locally running G proportional to 1/m(r).
2) The Dok. 392 mass-gradient acceleration a=-c^2 grad(log m).

These routes require a common field equation before they can be combined.
"""

from math import isclose

C_GRAV_MASS = 1.0   # proportionality in G(r) m(r) = C_GRAV_MASS
M_SOURCE = 1.0      # dimensionless exterior enclosed source mass
C_PROFILE = 4.0     # choose m(r)=C_PROFILE/r on the exterior test interval
C_LIGHT = 1.0       # natural-unit demonstration for the mass-gradient sign
V_FLAT = 0.02       # illustrative dimensionless circular speed, not a fit


def running_g_speed_squared(radius: float) -> float:
    mass_scale = C_PROFILE / radius
    g_local = C_GRAV_MASS / mass_scale
    return g_local * M_SOURCE / radius


def mass_gradient_acceleration(radius: float, exponent: float) -> float:
    """Radial component for m~r^p and a=-c^2 d(ln m)/dr."""
    return -(C_LIGHT**2) * exponent / radius


def finite_core_profile(radius: float, core_radius: float, background: float, amplitude: float) -> float:
    """Illustrative bounded m(r)=m_inf+C/sqrt(r^2+r_c^2)."""
    return background + amplitude / (radius**2 + core_radius**2) ** 0.5


def main() -> None:
    radii = (2.0, 5.0, 10.0, 25.0)
    speeds2 = [running_g_speed_squared(r) for r in radii]
    assert all(isclose(v2, speeds2[0], rel_tol=1e-14) for v2 in speeds2)
    print("Route 1: G(r)~1/m(r), m(r)=C/r, exterior M_enc=constant")
    for r, v2 in zip(radii, speeds2):
        print(f"  r={r:5.1f}: v^2={v2:.6f} (constant)")
    print("  Algebra: v^2=G(r)M/r=C_GRAV_MASS*M/C_PROFILE")

    # A flat inward orbit under the Dok.392 force law requires m~r^p,
    # with p=(v/c)^2. The 1/r profile instead has p=-1 and points outward.
    p_flat = (V_FLAT / C_LIGHT) ** 2
    inward_flat = mass_gradient_acceleration(10.0, p_flat)
    outward_inverse_r = mass_gradient_acceleration(10.0, -1.0)
    assert inward_flat < 0 and outward_inverse_r > 0
    print("Route 2: Dok. 392 a_r=-c^2 d(ln m)/dr")
    print(f"  m~r^p for inward flat v={V_FLAT}: p=(v/c)^2={p_flat:.6g}")
    print(f"  m~1/r gives a_r={outward_inverse_r:+.6f} (outward; sign mismatch)")

    rc, m_inf, amplitude = 1.0, 1.0, 4.0
    core = finite_core_profile(0.0, rc, m_inf, amplitude)
    outer = finite_core_profile(100.0, rc, m_inf, amplitude)
    assert core > outer > 0
    print("Finite-core illustrative profile:")
    print(f"  m(0)={core:.6f}, m(100)={outer:.6f}; finite and decreases outward")
    print("STATUS: conditional scaling result only; common FFGFT radial field equation is open.")


if __name__ == "__main__":
    main()
