"""Verify the discrete mass profile implied by the FFGFT xi recursion.

The check is conditional on the corpus step rule T[n+1]=K[n]T[n],
m[n+1]=m[n]/K[n]. It does not assign physical conformal time to n.
"""

from math import exp, isclose, pi


def main() -> None:
    xi0 = 1.0 / 7500.0
    xi = xi0
    mass_ratio = 1.0
    defect = 0.0
    rows = {0: (xi, mass_ratio, defect)}
    for n in range(1, 1001):
        k = 1 - 100 * xi
        mass_ratio /= k
        defect += 100.0 * float(xi)
        xi *= k
        # Numerically check the exact invariant m_n/m_0 = xi_0/xi_n.
        assert isclose(mass_ratio, xi0 / xi, rel_tol=2e-12)
        if n in (1, 10, 100, 1000):
            rows[n] = (xi, mass_ratio, defect)

    print("n | xi_n | exact m_n/m_0 | exp(D_n) | relative difference")
    for n, (xi_n, ratio, d_n) in rows.items():
        ratio_float = ratio
        exp_defect = exp(d_n)
        rel = ratio_float / exp_defect - 1.0
        print(
            f"{n:4d} | {float(xi_n):.10e} | {ratio_float:.10g} | "
            f"{exp_defect:.10g} | {rel:+.6e}"
        )

    print(f"beta increment convention: beta = 2*pi*D; 2*pi = {2*pi:.12g}")
    print("Exact result: m_n/m_0 = xi_0/xi_n.")
    print("No n-to-conformal-time mapping is assumed.")


if __name__ == "__main__":
    main()
