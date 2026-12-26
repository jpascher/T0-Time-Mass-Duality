"""A015: xi-Ursprung -- Higgs-Begruendung, kappa/K, L0, L_T, K_frak."""
import math
xi = 4/30000
ell_P = 1.616255e-35

print("=== A015: xi-Ursprung ===")
# 1. Higgs-Begruendung: xi_H = lam^2 v^2/(16 pi^3 mh^2) = mh^2/(64 pi^3 v^2)
print("Higgs-Weg (ohne xi, ohne Leptonmasse):")
for mh, v in ((125.20, 246.22), (125.25, 246.22), (125.10, 246.20)):
    lam = mh**2/(2*v**2)
    a = lam**2*v**2/(16*math.pi**3*mh**2)
    b = mh**2/(64*math.pi**3*v**2)
    c = lam/(32*math.pi**3)
    assert abs(a/b - 1) < 1e-12 and abs(c/b - 1) < 1e-12
    print(f"  mh={mh:.2f} v={v:.2f}: lam={lam:.4f} xi_H={b:.4e}  Abstand {100*(b/xi-1):+.2f} %")
    assert 0.021 < 1 - b/xi < 0.025
# Vorfaktor: 16 pi^3 = S^2 * 2 S^3
assert abs(16*math.pi**3 - (4*math.pi)*(2*2*math.pi**2)) < 1e-9
# Vakuumformel = xi_H * alpha (SI)
e, eps0, hbar, cl = 1.602176634e-19, 8.8541878188e-12, 1.054571817e-34, 299792458.0
alpha = e**2/(4*math.pi*eps0*hbar*cl)
mh, v = 125.20, 246.22
lam = mh**2/(2*v**2)
xiH = mh**2/(64*math.pi**3*v**2)
vak = lam**2*v**2*e**2/(64*math.pi**4*eps0*hbar*cl*mh**2)
assert abs(vak/(xiH*alpha) - 1) < 1e-12
print(f"  Vakuumformel = {vak:.3e} = xi_H*alpha")

# 2. Massenverhaeltnisse: kappa ist Wahl der Zerlegung
R = 1836.15267343
print("kappa  245*(4/3)^kappa  Fehler   passendes K")
for k in (6, 7, 8):
    p = 245*(4/3)**k
    print(f"  {k}     {p:8.1f}      {100*abs(p/R-1):5.2f} %   {R/(4/3)**k:6.1f}")
assert abs(245*(4/3)**7 - 1835.4) < 0.05
print(f"  Quinte: {245*1.5**7:.1f}   Terz: {245*1.25**7:.1f}")
assert abs(245*(4/3)**7/206.768283 - 8.877) < 5e-4
assert abs(12/5*xi**-0.5 - 207.85) < 0.01
assert abs(125/144*xi**(-1/3) - 16.99) < 0.005
assert abs(1 + 10*xi - 1.001333) < 1e-6

# 3. L0, L_T, K_frak
L0 = xi*ell_P
L_T = ell_P/xi
print(f"L0 = {L0:.3e} m, L_T = {L_T/ell_P:.0f} ell_P")
assert abs(L0/2.155e-39 - 1) < 1e-3 and abs(L_T/ell_P - 7500) < 1e-6
K_frak = 1 - 100*xi
assert abs(K_frak - 74/75) < 1e-12
print(f"K_frak = 1-100xi = {K_frak:.8f} = 74/75")
print("\nAlle Checks bestanden.")
