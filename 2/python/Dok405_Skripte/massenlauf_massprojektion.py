"""Algebraic check of the existing Dok. 392 mass-to-redshift projection.

No mass profile is fitted or assumed here. The script verifies only the
Taylor expansion for an arbitrary differentiable profile at the observer.
"""

import sympy as sp


def main() -> None:
    m_obs, m_prime, m_second, distance, c = sp.symbols(
        "m_obs m_prime m_second d c", positive=True
    )
    m_em = (
        m_obs
        - m_prime * distance / c
        + m_second * distance**2 / (2 * c**2)
    )
    z = m_obs / m_em - 1
    series = sp.series(z, distance, 0, 3).removeO().expand()
    expected = (
        m_prime / m_obs * distance / c
        + (
            m_prime**2 / m_obs**2
            - m_second / (2 * m_obs)
        )
        * distance**2
        / c**2
    )
    assert sp.simplify(series - expected) == 0

    omega = sp.symbols("Omega", positive=True)
    xi = sp.symbols("xi", positive=True)
    f = sp.solve(sp.Eq(1 + xi * sp.Symbol("f"), omega**2),
                 sp.Symbol("f"))[0]
    assert sp.simplify(f - (omega**2 - 1) / xi) == 0

    print("Dok. 392 projection: 1+z(d)=m_obs/m(eta_obs-d/c)")
    print(f"Taylor expansion: z(d) = {sp.factor(series)} + O(d^3)")
    print("A040/Dok. 392 conformal-factor identification is algebraically conditional:")
    print("  if 1+xi*f = Omega^2, then f = (Omega^2-1)/xi")
    print("No native FFGFT profile m(eta) is supplied or inferred by this script.")


if __name__ == "__main__":
    main()
