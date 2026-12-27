"""Dok. 091, Abbildung 1: xi(gamma) aus dem Skalierungsansatz L_xi = L_P xi^gamma.

Zwei Gleichungen des Textes (d = 3):
  (1) xi^(1-4 gamma) = C (k_B T_CMB L_P / (hbar c))^4,  C = pi^2/15   -> enthaelt kein alpha
  (2) xi = A_3 alpha^4,  A_3 = 1/(16 pi^2)
alpha verbreitert die Kurve (1) also nicht zu einem Band, sondern waehlt einen Punkt auf ihr:
  gamma = (1 - ln X / ln xi) / 4,  X = rechte Seite von (1).
Aufruf: python3 abb_091_xi_gamma.py [Zielordner]
"""
import sys, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

hbar, c, G, kB, T = 1.054571817e-34, 299792458.0, 6.67430e-11, 1.380649e-23, 2.725
LP = np.sqrt(hbar*G/c**3); lnX = np.log(np.pi**2/15) + 4*np.log(kB*T*LP/(hbar*c)); A3 = 1/(16*np.pi**2)
xi_g = lambda g: np.exp(lnX/(1-4*g))
g_xi = lambda x: (1 - lnX/np.log(x))/4

if __name__ == "__main__":
    ziel = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../Sources/figures")
    print("ln X = %.3f" % lnX)
    P = {}
    for n, a in (("alpha=0.5", .5), ("alpha=1", 1.), ("alpha=2", 2.), ("xi=4/30000", (4/30000/A3)**.25)):
        x = A3*a**4; g = g_xi(x); P[n] = (g, x); assert abs(np.log(xi_g(g)/x)) < 1e-9
        rho = x*hbar*c/(LP*x**g)**4; assert abs(rho/(np.pi**2/15*(kB*T)**4/(hbar*c)**3) - 1) < 1e-9
        print("%-11s alpha = %.4f  xi = %.4e  gamma = %.3f  L_xi = %.3e m" % (n, a, x, g, LP*x**g))
    g = np.linspace(-40, -4, 1500)
    t = np.linspace(P["alpha=0.5"][0], P["alpha=2"][0], 300)
    for l, s in (("De", (r"$\xi(\gamma)$ aus $T_{\mathrm{CMB}}$", r"Abschnitt $\alpha\in[0{,}5;\,2]$", r"$\alpha=1$", r"$\xi=4/30000$ ($\alpha\approx0{,}38$)")),
                 ("En", (r"$\xi(\gamma)$ from $T_{\mathrm{CMB}}$", r"segment $\alpha\in[0.5,\,2]$", r"$\alpha=1$", r"$\xi=4/30000$ ($\alpha\approx0.38$)"))):
        fig, ax = plt.subplots(figsize=(5.6, 3.3)); ax.semilogy(g, xi_g(g), lw=1.6, color="#1F3A5F", label=s[0])
        ax.semilogy(t, xi_g(t), lw=5, alpha=.45, color="#C05A00", label=s[1], solid_capstyle="butt")
        ax.plot(*P["alpha=1"], "o", color="#C05A00", label=s[2]); ax.plot(*P["xi=4/30000"], "s", color="#1E7A46", label=s[3])
        ax.set_xlabel(r"$\gamma$"); ax.set_ylabel(r"$\xi(\gamma)$"); ax.set_xlim(-40, -4); ax.set_ylim(1e-8, 1); ax.grid(alpha=.3); ax.legend(frameon=False, loc="lower left", fontsize=8.5)
        fig.tight_layout(); fig.savefig(os.path.join(ziel, f"091_xi_gamma_{l}.pdf"), metadata={"CreationDate": None}); fig.savefig(f"/tmp/091g_{l}.png", dpi=80)
