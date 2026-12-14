#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P1 finite-element ray probe in a wavelength-independent xi metric.

Doc. 026 does not supply a solved xi-field PDE. The smooth scalar metric used
here is therefore explicitly illustrative [SETZUNG], not a native FFGFT
prediction. The calculation isolates only geometric ray bending/path length.
"""

from math import hypot, pi, sin

XI = 4.0 / 30000.0


def solve_dense(matrix: list[list[float]], rhs: list[float]) -> list[float]:
    """Small pivoted Gaussian solver for the P1 finite-element system."""
    a = [row[:] + [value] for row, value in zip(matrix, rhs)]
    n = len(rhs)
    for col in range(n):
        pivot = max(range(col, n), key=lambda row: abs(a[row][col]))
        if abs(a[pivot][col]) < 1e-30:
            raise ArithmeticError("singular finite-element stiffness matrix")
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [v / scale for v in a[col]]
        for row in range(n):
            if row == col:
                continue
            factor = a[row][col]
            if factor:
                a[row] = [u - factor * v for u, v in zip(a[row], a[col])]
    return [a[i][-1] for i in range(n)]


def fem_path(nodes: int) -> tuple[float, float]:
    """Linearized Fermat ray in n(x,y)=1+xi sin(pi*x) sin(2*pi*y).

    The unperturbed ray is y=0, x in [0,1]. Linearized Euler-Lagrange gives
    y''=partial_y n(x,0)=2*pi*xi*sin(pi*x). P1 FEM solves its weak form with
    fixed endpoints. Return geometric arc length and max absolute deflection.
    """
    if nodes < 3:
        raise ValueError("at least three nodes are required")
    h = 1.0 / (nodes - 1)
    interior = nodes - 2
    stiffness = [[0.0] * interior for _ in range(interior)]
    rhs = [0.0] * interior

    # Four-point Gauss-Legendre on [-1,1], exact enough for the smooth load.
    gx = (-0.8611363115940526, -0.3399810435848563,
           0.3399810435848563,  0.8611363115940526)
    gw = (0.3478548451374538, 0.6521451548625461,
          0.6521451548625461, 0.3478548451374538)

    for elem in range(nodes - 1):
        left, right = elem, elem + 1
        local_k = ((1.0 / h, -1.0 / h), (-1.0 / h, 1.0 / h))
        local_f = [0.0, 0.0]
        for xi_g, weight in zip(gx, gw):
            s = (xi_g + 1.0) / 2.0
            x = (elem + s) * h
            shape = (1.0 - s, s)
            load = 2.0 * pi * XI * sin(pi * x)
            for a in range(2):
                # Weak form: integral(y' v') = - integral(load v).
                local_f[a] -= (h / 2.0) * weight * load * shape[a]
        for a, global_a in enumerate((left, right)):
            if global_a in (0, nodes - 1):
                continue
            ia = global_a - 1
            rhs[ia] += local_f[a]
            for b, global_b in enumerate((left, right)):
                if global_b in (0, nodes - 1):
                    continue
                ib = global_b - 1
                stiffness[ia][ib] += local_k[a][b]

    y = [0.0] + solve_dense(stiffness, rhs) + [0.0]
    arc = sum(hypot(h, y[i + 1] - y[i]) for i in range(nodes - 1))
    return arc, max(abs(value) for value in y)


def main() -> None:
    print("P1-FEM ray in an isotropic, wavelength-independent metric")
    print("n(x,y)=1+xi*sin(pi*x)*sin(2*pi*y), xi=4/30000 [SETZUNG]")
    print("Dimensionless chord length d=1; analytic small-xi excess/d ~= xi^2")
    print(" N       L_geom/d - 1          max |y|")
    for nodes in (21, 41, 81, 161, 321):
        length, deflection = fem_path(nodes)
        print(f"{nodes:3d}   {length - 1.0:.12e}   {deflection:.12e}")
    print(f"xi^2 = {XI**2:.12e}")
    print("The ray minimizes the same functional at every wavelength: same path.")
    print("This validates the geometric calculation, not the corpus field model.")


if __name__ == "__main__":
    main()
