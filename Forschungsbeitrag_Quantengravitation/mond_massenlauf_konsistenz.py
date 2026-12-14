"""Scaling audit for MOND under an FFGFT mass run.

Uses the corpus relation M_b ~ s and G ~ 1/s (Dok. 350/384). The scaling
of a0 in the galactic sector is left as an explicit exponent because the
corpus does not specify it. This is a dimensional consistency audit, not a
derivation of the MOND field equation from FFGFT.
"""

from math import isclose


def velocity_exponent(mass_exp: float, gravity_exp: float, a0_exp: float) -> float:
    """From v^4=G M_b a0, return exponent q where v~s^q."""
    return (mass_exp + gravity_exp + a0_exp) / 4.0


def main() -> None:
    # Corpus scaling: baryonic masses follow s; G runs inversely with m.
    p_mass = 1.0
    q_gravity = -1.0
    print("Assumed FFGFT scaling: M_b ~ s^1, G ~ s^-1")
    print("From v^4 = G M_b a0:")
    print(f"  exponent(G M_b) = {p_mass + q_gravity:+.1f} (GM_b invariant)")

    for r_a0 in (0.0, 1.0):
        q_v = velocity_exponent(p_mass, q_gravity, r_a0)
        print(f"  if a0 ~ s^{r_a0:.0f}, then v ~ s^{q_v:.2f}")

    assert isclose(p_mass + q_gravity, 0.0)
    assert isclose(velocity_exponent(p_mass, q_gravity, 0.0), 0.0)
    assert isclose(velocity_exponent(p_mass, q_gravity, 1.0), 0.25)
    print("CHECK: s-dependence cancels from GM_b under the corpus G~1/m rule.")
    print("CHECK: predicted epoch scaling of v depends on the still-unspecified a0(s).")
    print("SCOPE: no expansion term; no derivation of MOND mu(x) or a0(s).")


if __name__ == "__main__":
    main()
