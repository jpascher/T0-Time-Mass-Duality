"""SPARC component-based check of the Dok. 308 quadrature law.

Transcribed SPARC MassModels_Lelli2016c.mrt rows for DDO154 and NGC3198.
Columns: radius [kpc], Vobs [km/s], eVobs [km/s], Vgas [km/s], Vdisk [km/s].
SPARC Vgas includes the 1.33 helium factor; Vdisk is tabulated at M/L=1.
We set stellar M/L=0.5 explicitly. No galaxy mass is inferred from BTFR.

The calculation tests the stated acceleration law against the component
curves: Vbar^2 = Vgas^2 + 0.5*Vdisk^2, aN=Vbar^2/r, then
aFFGFT=sqrt(aN^2+aN*a0). Reported errors omit inclination systematics,
so the printed chi-square is descriptive, not a formal goodness-of-fit.
"""
from math import sqrt, sin, radians

A0 = 1.033e-10  # m/s^2, repository value from the xi^10 chain
KPC_M = 3.0856775814913673e19
ML = 0.5

# r, Vobs, eVobs, Vgas, Vdisk. Source: official SPARC Table2, rows DDO154.
DDO154 = [
    (0.49, 13.80, 1.60, 3.74, 12.31), (0.99, 21.60, 0.80, 7.46, 14.55),
    (1.48, 28.90, 0.70, 10.87, 12.95), (1.97, 34.30, 0.50, 13.32, 11.54),
    (2.47, 38.20, 0.40, 14.77, 10.18), (2.96, 42.00, 0.20, 16.20, 9.16),
    (3.46, 44.60, 0.20, 17.60, 8.37), (3.95, 46.30, 0.20, 17.91, 7.77),
    (4.44, 47.40, 0.30, 17.48, 7.29), (4.94, 48.20, 0.60, 16.93, 6.89),
    (5.43, 47.40, 0.70, 16.28, 6.55), (5.92, 45.50, 1.30, 15.64, 6.26),
]

# Source: official SPARC Table2, rows NGC3198.
NGC3198 = [
    (0.32,24.40,35.90,0.00,63.28),(0.64,43.30,16.30,0.00,73.66),
    (0.96,45.50,16.10,0.00,78.98),(1.28,58.50,15.40,0.35,82.70),
    (1.61,68.80,7.61,0.15,84.22),(1.93,76.90,10.30,-0.05,83.17),
    (2.24,82.00,8.09,-0.47,87.04),(2.57,86.90,7.60,-0.95,88.91),
    (2.89,97.60,3.03,-1.43,88.98),(3.21,100.00,5.31,-1.14,93.81),
    (3.54,107.00,7.51,-0.39,101.22),(3.85,113.00,7.32,0.36,108.53),
    (4.17,117.00,5.21,1.52,115.51),(4.50,119.00,5.67,3.07,120.51),
    (4.82,127.00,5.39,4.63,125.42),(5.15,132.00,4.34,6.02,129.40),
    (5.46,134.00,2.36,7.16,133.15),(5.78,137.00,0.89,8.31,136.45),
    (6.10,140.00,2.84,9.46,139.41),(6.43,142.00,0.88,10.61,141.85),
    (6.74,144.00,1.23,11.77,142.32),(7.06,146.00,1.57,12.87,140.94),
    (8.04,147.00,3.00,16.39,135.68),(9.04,148.00,3.00,20.03,130.79),
    (10.04,152.00,2.00,23.68,128.10),(11.04,155.00,2.00,27.08,126.67),
    (12.05,156.00,2.00,30.11,124.98),(14.05,157.00,2.00,34.48,118.12),
    (16.07,153.00,2.00,36.43,108.22),(18.13,153.00,2.00,37.76,101.10),
    (20.05,154.00,2.00,39.83,96.40),(22.12,153.00,2.00,40.92,91.56),
    (24.03,150.00,2.00,41.77,87.03),(26.10,149.00,2.00,43.71,82.67),
    (28.16,148.00,2.00,45.41,79.06),(30.08,146.00,2.00,45.29,76.07),
    (32.14,147.00,2.00,44.56,73.27),(34.06,148.00,2.00,44.81,70.91),
    (36.12,148.00,2.00,45.90,68.62),(38.19,149.00,2.00,46.75,66.59),
    (40.10,150.00,2.00,47.48,64.84),(42.17,150.00,3.00,48.93,63.10),
    (44.08,149.00,3.00,47.84,61.63),
]


def predicted_v(row, law="quadrature", ml=ML):
    r_kpc, _, _, vgas, vdisk = row
    # SPARC gas contributions can be negative where its radial force points
    # outward; preserve that sign in the squared-velocity contribution.
    vbar2 = vgas*abs(vgas) + ml * vdisk**2
    r_m = r_kpc * KPC_M
    a_n = vbar2 * 1.0e6 / r_m
    if law == "quadrature":
        a = sqrt(a_n*a_n + a_n*A0)
    elif law == "simple_mu":
        q = a_n / A0
        y2 = (q*q + sqrt(q**4 + 4*q*q)) / 2.0
        a = A0 * sqrt(y2)
    else:
        raise ValueError(law)
    return sqrt(a * r_m) / 1000.0, a_n/A0, sqrt(vbar2)


def predicted_v_with_mass_scale(row, scale):
    r_kpc, _, _, vgas, vdisk = row
    vbar2 = vgas*abs(vgas) + ML*vdisk**2
    r_m = r_kpc*KPC_M
    a_n = scale*vbar2*1.0e6/r_m
    return sqrt(sqrt(a_n*a_n+a_n*A0)*r_m)/1000.0


def solve_parameter(target, value_fn, upper=2.0):
    lo, hi = 0.0, upper
    for _ in range(70):
        mid = (lo+hi)/2
        if value_fn(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def summarize(name, rows):
    for law in ("quadrature", "simple_mu"):
        residuals = []
        for row in rows:
            pred, _, _ = predicted_v(row, law)
            residuals.append((pred-row[1])/row[2])
        chi2 = sum(x*x for x in residuals)
        print(f"{name} {law}: N={len(rows)}, chi2={chi2:.3f}, chi2/N={chi2/len(rows):.3f}, "
              f"rms_sigma={sqrt(chi2/len(rows)):.3f}")
    print("r[kpc]  Vobs  Vbar  aN/a0  Vquad  Vsimple")
    for row in rows:
        if (name == "DDO154" and row[0] in (2.96, 4.44, 5.92)) or \
           (name == "NGC3198" and row[0] in (10.04, 26.10, 44.08)):
            vq, q, vb = predicted_v(row, "quadrature")
            vs, _, _ = predicted_v(row, "simple_mu")
            print(f"{row[0]:5.2f} {row[1]:6.1f} {vb:6.1f} {q:6.3f} {vq:7.2f} {vs:7.2f}")


def profile_inclination_ml(rows, i_ref=73.0, i_sigma=3.0,
                           i_min=61.0, i_max=85.0, i_step=0.05,
                           ml_min=0.1, ml_max=1.0, ml_step=0.005):
    """Conditional profile over shared inclination and stellar M/L.

    The tabulated SPARC component curves stay fixed at their catalog geometry;
    only Vobs and its random error are rescaled by sin(i_ref)/sin(i).
    A Gaussian catalog-inclination penalty is included. This is diagnostic,
    not a full likelihood with component-geometry/covariance systematics.
    """
    best = (float("inf"), None, None, None)
    n_i = round((i_max-i_min)/i_step)
    n_ml = round((ml_max-ml_min)/ml_step)
    for ii in range(n_i+1):
        inclination = i_min + ii*i_step
        factor = sin(radians(i_ref))/sin(radians(inclination))
        prior = ((inclination-i_ref)/i_sigma)**2
        for jj in range(n_ml+1):
            ml = ml_min + jj*ml_step
            chi2 = prior
            for row in rows:
                prediction = predicted_v(row, ml=ml)[0]
                sigma = row[2]*factor
                observed = row[1]*factor
                chi2 += ((prediction-observed)/sigma)**2
            if chi2 < best[0]:
                best = (chi2, inclination, ml, factor)
    return best


def at_radius(data, radius):
    """Linear interpolation of tabulated data columns at a chosen radius."""
    for left, right in zip(data, data[1:]):
        if left[0] <= radius <= right[0]:
            t = (radius-left[0])/(right[0]-left[0])
            return tuple(x+t*(y-x) for x, y in zip(left, right))
    raise ValueError(f"radius {radius} outside data")


if __name__ == "__main__":
    # SPARC Table 1: L[3.6], M_HI, R_disk, V_flat; baryonic masses below
    # use M/L*=0.5 and M_gas=1.33*M_HI, with all masses in 10^9 Msun.
    for name, lum, mhi, repo_mb, rd_sp, rd_repo in [
        ("DDO154", 0.053, 0.275, 0.350, 0.37, 0.55),
        ("NGC3198", 38.279, 10.869, 15.000, 3.14, 3.17),
    ]:
        mb = ML*lum + 1.33*mhi
        print(f"{name}: SPARC Mb={mb:.3f}e9 Msun; repository Mb={repo_mb:.3f}e9; "
              f"SPARC Rd={rd_sp:.2f} kpc; repository Rd={rd_repo:.2f} kpc")
    summarize("DDO154", DDO154)
    summarize("NGC3198", NGC3198)
    prof = profile_inclination_ml(NGC3198)
    print("NGC3198 conditional profile (fixed catalog component geometry; shared i, M/L*):")
    print(f"chi2_plus_i_prior={prof[0]:.3f}, i={prof[1]:.2f} deg, "
          f"M/L*={prof[2]:.3f}, Vobs_scale={prof[3]:.5f}; "
          "not a full likelihood (component geometry/covariance systematics omitted)")
    print("Interpolated at eight SPARC stellar-disk scale lengths:")
    for name, data, rd in (("DDO154", DDO154, 0.37), ("NGC3198", NGC3198, 3.14)):
        row = at_radius(data, 8*rd)
        quad, q, vb = predicted_v(row, "quadrature")
        simple, _, _ = predicted_v(row, "simple_mu")
        print(f"{name}: r={8*rd:.2f} kpc, Vobs={row[1]:.2f}, Vbar={vb:.2f}, "
              f"aN/a0={q:.4f}, Vquad={quad:.2f}, Vsimple={simple:.2f} km/s")
    print("NGC3198 radial-shape diagnostic (fixed a0, M/L*=0.5):")
    for radius in (10.04, 26.10, 44.08):
        row = next(item for item in NGC3198 if item[0] == radius)
        v_pred, q, _ = predicted_v(row)
        r_m = row[0] * KPC_M
        vbar2 = row[3]*abs(row[3]) + ML*row[4]**2
        a_n = vbar2*1.0e6/r_m
        a_obs = row[1]**2*1.0e6/r_m
        a0_required = (a_obs*a_obs-a_n*a_n)/a_n
        mass_scale_required = (-A0 + sqrt(A0*A0 + 4*a_obs*a_obs)) / (2*a_n)
        mid = solve_parameter(row[1], lambda ml: predicted_v(row, ml=ml)[0])
        ml_interval = (
            solve_parameter(row[1]-row[2], lambda ml: predicted_v(row, ml=ml)[0]),
            solve_parameter(row[1]+row[2], lambda ml: predicted_v(row, ml=ml)[0]),
        )
        scale_interval = (
            solve_parameter(row[1]-row[2], lambda scale: predicted_v_with_mass_scale(row, scale), upper=5.0),
            solve_parameter(row[1]+row[2], lambda scale: predicted_v_with_mass_scale(row, scale), upper=5.0),
        )
        print(f"r={radius:.2f} kpc: Vpred={v_pred:.2f}, Vobs={row[1]:.2f}, "
              f"residual={(v_pred/row[1]-1)*100:.1f}%, "
              f"a0_required/a0={a0_required/A0:.3f}, "
              f"global_baryon_scale={mass_scale_required:.3f}, "
              f"M/L*_required={mid:.3f}, "
              f"M/L*_1sigma_range=({ml_interval[0]:.3f},{ml_interval[1]:.3f}), "
              f"scale_1sigma_range=({scale_interval[0]:.3f},{scale_interval[1]:.3f})")
