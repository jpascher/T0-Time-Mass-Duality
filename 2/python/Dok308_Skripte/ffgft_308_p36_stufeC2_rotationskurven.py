#!/usr/bin/env python3
# ffgft_308_p36_stufeC2_rotationskurven.py  --  Dok. 308, P36 Stufe C (2/2)
# ============================================================
# Rotationskurven aus FFGFT: a_0 aus Stufe A (xi^10-Kette) und das Gesetz
# der zwei Seiten in geschlossener Form (Dok. 416),
#     a = sqrt(a_N^2 + a_N * a_0).
# Es beschreibt eine Galaxie als Ganzes; keine freien Parameter, kein Fit.
#   Fuer a_N << a_0: a -> sqrt(a_N a_0), also v^4 = G*M_b*a_0.
#
# Testfaelle (externe deklarierte Referenzen):
#   DDO 154      M_b=3.5e8 Msun,  R_d=0.55 kpc, v_obs=47 km/s
#   NGC 3198     M_b=3.4e10 Msun, R_d=3.17 kpc, v_obs=150 km/s  (SPARC, M/L = 0,5)
#   Milchstrasse M_b=6.0e10 Msun, R_d=2.15 kpc, v_obs=220 km/s
# ============================================================
import numpy as np

G    = 6.67430e-11
kpc  = 3.08568e19
Msun = 1.98892e30

# a_0 aus FFGFT Stufe A -- xi^10-Kette, kein freier Parameter
a_0  = 1.033e-10   # m/s^2  [= c*H0/(2*pi), H0=66.82 km/s/Mpc]

def M_disk(r, M_b, R_d):
    """Exponentielles Scheibenprofil M(<r)."""
    x = r / R_d
    return M_b * (1.0 - np.exp(-x) * (1.0 + x))

def v_c_newton(r, M_b, R_d):
    return np.sqrt(G * M_disk(r, M_b, R_d) / r)

def v_c_ffgft(r, M_b, R_d):
    """Gesetz der zwei Seiten: a = sqrt(a_N^2 + a_N a_0)."""
    a_N = G * M_disk(r, M_b, R_d) / r**2
    return np.sqrt(np.sqrt(a_N**2 + a_N * a_0) * r)

cases = [
    ("DDO 154",      3.5e8,  0.55,  47.0, "Carignan+Purton 1998"),
    ("NGC 3198",     3.4e10, 3.17, 150.0, "SPARC, Lelli+2016; van Albada+1985"),
    ("Milchstrasse", 6.0e10, 2.15, 220.0, "Bland-Hawthorn+Gerhard 2016"),
]

print("=" * 78)
print(" P36 Stufe C -- Rotationskurven: a_0 aus FFGFT Stufe A (xi^10, kein Fit)")
print("=" * 78)
print(f"  a_0 = c*H0/(2pi) = {a_0:.3e} m/s^2,  H0 = 66.82 km/s/Mpc")
print("  a = sqrt(a_N^2 + a_N a_0), ausgewertet bei r = 8 R_d")
print()
print(f"{'Galaxie':<14} {'r[kpc]':>7} {'v_Newton':>9} {'v_FFGFT':>9} {'v_obs':>7} {'ratio':>7} {'v_aussen':>9}  Referenz")
print("-" * 100)
for name, M_b_sol, R_d_kpc, v_obs, ref in cases:
    M_b, R_d = M_b_sol * Msun, R_d_kpc * kpc
    r_ev = 8.0 * R_d
    v_N  = v_c_newton(r_ev, M_b, R_d) / 1e3
    v_F  = v_c_ffgft(r_ev, M_b, R_d) / 1e3
    v_l  = (G * M_b * a_0)**0.25 / 1e3          # aeusserer Grenzfall
    print(f"{name:<14} {8*R_d_kpc:>7.1f} {v_N:>9.1f} {v_F:>9.1f} {v_obs:>7.1f} {v_F/v_obs:>7.3f} {v_l:>9.1f}  {ref}")

print()
print("Detailkurve DDO 154 -- gasdominierter Zwerg (sauberster Testfall):")
print(f"  {'r[kpc]':>7} {'v_Newton':>10} {'v_FFGFT':>10}")
M_b, R_d = 3.5e8 * Msun, 0.55 * kpc
for r_kpc in [0.3, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0]:
    r = r_kpc * kpc
    print(f"  {r_kpc:>7.1f} {v_c_newton(r, M_b, R_d)/1e3:>10.2f} {v_c_ffgft(r, M_b, R_d)/1e3:>10.2f}")

print()
print("BEFUND:")
print("  DDO 154 und NGC 3198 treffen auf 1 %, die Milchstrasse liegt 18 % zu tief.")
print("  Bei v ~ M_b^(1/4) macht eine Unsicherheit von 30 % in M_b nur 7 bis 9 % in v aus;")
print("  fuer die Milchstrasse ist der Test damit offen.")
print("  Ganze Kurven von 153 Galaxien: ../Dok416_Skripte/pruef_416_gleichgewicht.py")
