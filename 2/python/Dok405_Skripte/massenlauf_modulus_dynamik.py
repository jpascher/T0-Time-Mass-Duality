#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Conditional modulus dynamics for the toy potential in Doc. 312 C1.

No corpus file is modified. The effective inertia M_mod=V(L*)/c**2 is an
explicit extra assumption, not a FFGFT result.
"""

from math import pi, isclose

C = 299_792_458.0  # m/s
HBAR = 1.054_571_817e-34  # J s
MPC = 3.085_677_581_491_367e22  # m
H0_KM_S_MPC = 66.82
H0 = H0_KM_S_MPC * 1000.0 / MPC  # s^-1

N_W = 1
N_K = 1
L_STAR = 2.0 * pi * C / H0
T_W = HBAR * H0**2 / (2.0 * pi * C)  # N, inferred from chosen L_star
V_WINDING = N_W * T_W * L_STAR
V_MOMENTUM = N_K * 2.0 * pi * HBAR * C / L_STAR
V_STAR = V_WINDING + V_MOMENTUM
M_MOD = V_STAR / C**2  # additional illustrative assumption

# Equilibrium and stability checks for V = A L + B/L.
A = N_W * T_W
B = 2.0 * pi * N_K * HBAR * C
assert isclose(A, B / L_STAR**2, rel_tol=1e-14)
assert isclose(V_WINDING, V_MOMENTUM, rel_tol=1e-14)
v_second = 2.0 * B / L_STAR**3
assert v_second > 0.0

omega2 = v_second / M_MOD
omega = omega2**0.5
period_s = 2.0 * pi / omega
gyr_s = 365.25 * 24.0 * 3600.0 * 1.0e9

# Dimensionless equation q'' + lambda*(1-q^-2)=0;
# its linearized frequency squared is 2*lambda.
lambda_dimless = A / (M_MOD * L_STAR * H0**2)
assert isclose(lambda_dimless, 1.0 / (8.0 * pi**2), rel_tol=1e-13)
assert isclose(omega / H0, 1.0 / (2.0 * pi), rel_tol=1e-13)

print("Doc. 312 C1 effective modulus toy model [S]")
print("Canonical kinetic term and M_mod=V(L*)/c^2 are additional assumptions.")
print(f"H0 = {H0:.12e} s^-1")
print(f"L_star = {L_STAR:.12e} m")
print(f"T_w = {T_W:.12e} N")
print(f"V_winding = V_momentum = {V_WINDING:.12e} J")
print(f"M_mod = V(L*)/c^2 = {M_MOD:.12e} kg [SETZUNG]")
print(f"lambda = {lambda_dimless:.12e}")
print(f"omega/H0 = {omega / H0:.12e}")
print(f"omega = {omega:.12e} s^-1")
print(f"small-oscillation period = {period_s / gyr_s:.6f} Gyr")
