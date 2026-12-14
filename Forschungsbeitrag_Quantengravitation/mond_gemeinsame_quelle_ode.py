"""Solve A142 and Dok. 389 radial mass equations for one common cored source.

The source is chosen by reverse reconstruction from a flat-curve target in
Dok. 389. This is a consistency comparison, not a forward source prediction.
Dimensionless x=r/r_c, epsilon=v_flat^2/c^2, q=ln(m/m(0)).
"""
from math import exp, log, sqrt
from scipy.integrate import solve_ivp

EPS = (200_000.0 / 299_792_458.0) ** 2
X0 = 1e-5
XMAX = 100.0


def source_operator(x: float) -> float:
    # (4 pi G rho/c^2) r_c^2 for rho from the finite-core Dok.389 profile
    return EPS * (x*x + 3.0) / (x*x + 1.0)**2


def rhs_a142(x, y):
    u, du = y
    return du, source_operator(x) * u - 2.0 * du / x


def q_dok389(x: float) -> float:
    return 0.5 * EPS * log(1.0 + x*x)


def qprime_dok389(x: float) -> float:
    return EPS * x / (1.0 + x*x)


def main():
    # Regular-center series for u'' + 2 u'/x = S(x) u.
    a2 = EPS / 2.0
    a4 = EPS * (3.0 * a2 - 5.0) / 20.0
    u0 = 1.0 + a2 * X0**2 + a4 * X0**4
    du0 = 2.0 * a2 * X0 + 4.0 * a4 * X0**3
    sol = solve_ivp(rhs_a142, (X0, XMAX), (u0, du0), dense_output=True,
                    rtol=2e-12, atol=1e-24, max_step=0.05)
    if not sol.success:
        raise RuntimeError(sol.message)

    print(f"epsilon=v_flat^2/c^2 = {EPS:.12e}")
    print("common source: rho = v_flat^2/(4 pi G) (r^2+3 rc^2)/(r^2+rc^2)^2")
    print("BC both: m(0)/m0=1, regular center derivative 0")
    print("x=r/rc | m389/m0 | m142/m0 | vc389 [km/s] | vc142 [km/s] | delta vc^2/vf^2")
    vf = 200.0
    for x in (0.1, 1.0, 5.0, 10.0, 50.0, 100.0):
        u, du = sol.sol(x)
        q142 = log(u)
        qp142 = du / u
        q389 = q_dok389(x)
        qp389 = qprime_dok389(x)
        vc2_389 = x * qp389
        vc2_142 = x * qp142
        vc389 = vf * sqrt(vc2_389 / EPS)
        vc142 = vf * sqrt(vc2_142 / EPS)
        print(f"{x:7.1f} | {exp(q389):.12f} | {u:.12f} | {vc389:12.6f} | {vc142:12.6f} | {(vc2_142/vc2_389-1):+.6e}")

    # The profiles must differ away from the origin, while both stay positive.
    u, du = sol.sol(10.0)
    assert u > 0 and du > 0
    assert abs(log(u) - q_dok389(10.0)) > 0
    print("Result: same source and center BC produce distinct m(r) profiles.")
    print("Limit: the shared source itself was reverse-engineered from a flat curve.")


if __name__ == '__main__':
    main()
