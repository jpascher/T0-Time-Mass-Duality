#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Check the local distance normalization in Docs. 026/280 and R137.

This computes the corpus-calibrated low-z requirement only. It does not
pretend to solve the missing multi-scale FFGFT field profile.
"""

from math import exp

H0_KM_S_MPC = 66.82
C_KM_S = 299_792.458
R_H_MPC = C_KM_S / H0_KM_S_MPC
SLOPE_PER_MPC = 1.0 / R_H_MPC

print(f"H0 = {H0_KM_S_MPC:.8f} km s^-1 Mpc^-1 [calibrated scale]")
print(f"c  = {C_KM_S:.3f} km s^-1")
print(f"R_H = c/H0 = {R_H_MPC:.9f} Mpc")
print(f"1/R_H = {SLOPE_PER_MPC:.12e} Mpc^-1")
print("d [Mpc]   z ~= d/R_H       DeltaL ~= d*z [Mpc]   exp(z)-linear z")
for d in (1.0, 10.0, 100.0, 500.0):
    x = d / R_H_MPC
    z_linear = x
    delta_l = d * z_linear
    z_exp = exp(x) - 1.0
    print(f"{d:7.1f}   {z_linear:.12e}   {delta_l:.12e}   {z_exp-z_linear:.12e}")

# Algebra: matching the small-distance slope of 1+z=exp(xi*x) requires
# xi*x=d/R_H, so its unique normalized continuation is exp(d/R_H).
print("Normalized exponential continuation: 1+z=exp(d/R_H) [tested and rejected globally, Doc. 392/R153].")
