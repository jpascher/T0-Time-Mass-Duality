#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Adiabatic KK-mode projection of the Dok.-295 log spiral.

This checks a natural candidate, not an independently derived cosmology:
instantaneous KK frequency scales as 1/P; identify P with the spiral radius
rho, and identify its phase beta with the dimensionless radial path.
"""

from __future__ import annotations

import math

from massenlauf_projektionspruefung import DESI, recursive_spiral_ap


def main() -> None:
    print("Adiabatic compact-mode relation:")
    print("  omega_n(t)=2*pi*n/P(t), m_n*c^2=hbar*omega_n")
    print("  m_n/m_n0=P0/P(t); adiabatic condition |dP/dt|/(2*pi*n) << 1")
    print("Candidate [S]: P/P0=rho/75 and beta=chi/R_H.")
    print("Dok. 295: rho/75=exp(beta/(2*pi)); hence 1+z=exp(beta/(2*pi)).")
    print("Then D_M/D_H=beta*(dz/dbeta)=(1+z)*ln(1+z).")

    chi2_smooth = 0.0
    print("\nSmooth spiral compared with DESI DR2 AP points:")
    print("z       prediction      observed       pull")
    for z, observed, sigma in DESI:
        prediction = (1.0 + z) * math.log(1.0 + z)
        pull = (prediction - observed) / sigma
        chi2_smooth += pull**2
        print(f"{z:5.3f}   {prediction:.6f}      {observed:.6f}      {pull:+.3f}")
    print(f"chi2 smooth = {chi2_smooth:.6f} / {len(DESI)} points")

    rows, chi2_recursive = recursive_spiral_ap()
    print("\nExact Dok.-295 recursion (same candidate map):")
    for (z, prediction), (_, observed, sigma) in zip(rows, DESI):
        print(f"z={z:.3f}: prediction={prediction:.6f}, observed={observed:.6f}, pull={(prediction-observed)/sigma:+.3f}")
    print(f"chi2 recursion = {chi2_recursive:.6f} / {len(DESI)} points")
    print("Conclusion: isotropic adiabatic scaling is possible as a model choice, but this natural log-spiral map fails the high-z AP point.")
    print("The FFGFT corpus supplies no equation of motion selecting P(t) or validating beta=chi/R_H.")


if __name__ == "__main__":
    main()
