"""Independent-input audit of Dok. 308 galaxy rotation calculations.

Uses the baryonic masses, disk radii, and observed speeds declared in the
repository's P36 C2 script. Compares its Simple-mu interpolation with the
quadrature law written in Dok. 308's current text.
"""
import math

C = 299_792_458.0
G = 6.67430e-11
HBAR = 1.054571817e-34
M_E = 9.1093837015e-31
MPC_M = 3.0856775814913673e22
KPC_M = MPC_M / 1000.0
MSUN = 1.98892e30
XI = 4.0 / 30000.0
LAMBDA_E_BAR = HBAR / (M_E * C)
H0_S = C * (math.pi / 2.0) * XI**10 / LAMBDA_E_BAR
H0_KMS_MPC = H0_S * MPC_M / 1000.0
A0 = C * H0_S / (2.0 * math.pi)

CASES = [
    ("DDO 154", 3.5e8, 0.55, 47.0),
    ("NGC 3198", 1.5e10, 3.17, 150.0),
    ("Milky Way", 6.0e10, 2.15, 220.0),
]


def disk_mass_within(r, total_mass, scale_radius):
    x = r / scale_radius
    return total_mass * (1.0 - math.exp(-x) * (1.0 + x))


def simple_mu_acceleration(a_n):
    """Solve a*mu(a/a0)=a_n for mu(x)=x/sqrt(1+x^2)."""
    q = a_n / A0
    y = (q*q + math.sqrt(q**4 + 4.0*q*q)) / 2.0  # y=(a/a0)^2
    return A0 * math.sqrt(y)


def main():
    print(f"H0 correct conversion = {H0_KMS_MPC:.5f} km/s/Mpc")
    print(f"a0 = {A0:.8e} m/s^2")
    print("Galaxy | aN/a0 at 8Rd | vN | v quadrature | v simple-mu | vobs | ratio quad | ratio mu")
    print("------ | ------------ | -- | ------------ | ----------- | ---- | ---------- | --------")
    for name, mb_solar, rd_kpc, v_obs in CASES:
        mb = mb_solar * MSUN
        rd = rd_kpc * KPC_M
        r = 8.0 * rd
        m_enc = disk_mass_within(r, mb, rd)
        a_n = G * m_enc / r**2
        a_quad = math.sqrt(a_n*a_n + a_n*A0)
        a_mu = simple_mu_acceleration(a_n)
        v_n = math.sqrt(a_n*r) / 1000.0
        v_quad = math.sqrt(a_quad*r) / 1000.0
        v_mu = math.sqrt(a_mu*r) / 1000.0
        print(f"{name} | {a_n/A0:.5f} | {v_n:.1f} | {v_quad:.1f} | {v_mu:.1f} | {v_obs:.1f} | {v_quad/v_obs:.3f} | {v_mu/v_obs:.3f}")
    print("Input Mb and Rd are the repository's declared literature inputs, not TF-inferred.")
    print("Interpolation mu(x) is a declared setting (P36-B); the quadrature formula is separately compared.")


if __name__ == "__main__":
    main()
