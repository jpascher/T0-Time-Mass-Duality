#!/usr/bin/env python3
"""Geometric re-projection of Begeman's NGC 3198 HI profile.

Source values are transcribed from Begeman (1989), Table 2 (ring inclinations)
and Table 3 (HI surface density). The table-3 profile ends at 11.5 arcmin,
where Table 2 has no inclination; that final row is retained but not projected.

This script changes only the thin-layer surface-density inclination factor:
    Sigma_HI,new = Sigma_HI,old * cos(i_new) / cos(i_old).
It does NOT recompute a disk potential, a Poisson solution, stellar components,
or a rotation-curve likelihood. Such a comparison needs those separate steps.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path


DATA = Path(__file__).with_name("ngc3198_begeman1989_hi.csv")
SHIFTS_DEG = (-3.0, 0.0, 3.0)
HELIUM_FACTOR = 1.4  # Begeman (1989); SPARC products use 1.33.


def main() -> None:
    with DATA.open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))

    print("R_arcmin,Sigma_HI_old_Msun_pc2,i_old_deg," + ",".join(
        f"Sigma_HI_delta_{delta:+g}deg" for delta in SHIFTS_DEG
    ) + ",Sigma_gas_He1.4_at_delta0")
    factors: dict[float, list[float]] = {delta: [] for delta in SHIFTS_DEG}
    for row in rows:
        radius = float(row["radius_arcmin"])
        sigma = float(row["sigma_hi_msun_pc2"])
        if not row["i_begeman_deg"]:
            print(f"{radius:.1f},{sigma:.3f},,,,")
            continue
        inclination = float(row["i_begeman_deg"])
        projected = []
        for delta in SHIFTS_DEG:
            ratio = math.cos(math.radians(inclination + delta)) / math.cos(
                math.radians(inclination)
            )
            factors[delta].append(ratio)
            projected.append(sigma * ratio)
        gas_with_helium = HELIUM_FACTOR * sigma
        print(
            f"{radius:.1f},{sigma:.3f},{inclination:.1f},"
            + ",".join(f"{value:.6f}" for value in projected)
            + f",{gas_with_helium:.6f}"
        )

    print("\nSummary of Sigma_HI scale factors cos(i+delta)/cos(i):")
    for delta in SHIFTS_DEG:
        values = factors[delta]
        print(
            f"delta={delta:+g} deg: min={min(values):.6f}, "
            f"max={max(values):.6f}"
        )

    # Trapezoidal integral of 2*pi*R*Sigma(R) through the last radius that
    # has a tabulated inclination (11 arcmin); use Begeman's 9.4 Mpc scale.
    usable = [row for row in rows if row["i_begeman_deg"]]
    radii_pc = [float(row["radius_arcmin"]) * 2720.0 for row in usable]
    sigma0 = [float(row["sigma_hi_msun_pc2"]) for row in usable]
    inclination0 = [float(row["i_begeman_deg"]) for row in usable]
    print("\nAxisymmetric thin-disk HI mass integral through 11 arcmin:")
    for delta in SHIFTS_DEG:
        sigma_new = [
            density
            * math.cos(math.radians(angle + delta))
            / math.cos(math.radians(angle))
            for density, angle in zip(sigma0, inclination0)
        ]
        integral = 0.0
        for index in range(len(radii_pc) - 1):
            r0, r1 = radii_pc[index : index + 2]
            y0 = sigma_new[index] * r0
            y1 = sigma_new[index + 1] * r1
            integral += (r1 - r0) * (y0 + y1) / 2.0
        mass = 2.0 * math.pi * integral
        print(
            f"delta={delta:+g} deg: M_HI={mass:.6e} Msun, "
            f"M_gas(He x1.4)={HELIUM_FACTOR * mass:.6e} Msun"
        )


if __name__ == "__main__":
    main()
