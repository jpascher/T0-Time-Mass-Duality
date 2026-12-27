"""Dok. 091, Abbildung 2: Loesungen von xi = A_{3 + beta ln xi} fuer beta in [-1, 1].

A_d = pi^(-d/2) / (2^d Gamma(d/2) (d+1)), wie im Text (Regularisierung / Matching).
Mit u = ln xi und d = 3 + beta u ist jede Loesung durch d gegeben: u = ln A_d, beta = (d-3)/u.
Damit ist die ganze Kurve ohne Nullstellensuche bekannt. Aufruf: python3 abb_091_xi_beta.py [Zielordner]
"""
import sys, os
import numpy as np
from scipy.special import gammaln
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def lnA(d): return -d/2*np.log(np.pi) - d*np.log(2) - gammaln(d/2) - np.log(d+1)

if __name__ == "__main__":
    ziel = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../Sources/figures")
    d = np.linspace(0.05, 400, 800001); u = lnA(d); b = (d-3)/u; m = (b >= -1) & (b <= 1) & (u < 0)
    d, u, b = d[m], u[m], b[m]
    assert np.max(np.abs(lnA(3+b*u) - u)) < 1e-9                       # implizite Gleichung erfuellt
    A3 = np.exp(lnA(3.0)); assert abs(A3 - 1/(16*np.pi**2)) < 1e-15     # beta = 0
    k = np.argmin(b); print("A_3 = 1/(16 pi^2) = %.6f; kleinstes beta %.4f bei xi = %.2e; beta = 1: xi = %.4f" % (A3, b[k], np.exp(u[k]), np.exp(u[np.argmax(b)])))
    for l, x0 in (("De", r"$A_3$ (bei $\beta=0$)"), ("En", r"$A_3$ (at $\beta=0$)")):
        fig, ax = plt.subplots(figsize=(5.6, 3.3)); ax.semilogy(b, np.exp(u), lw=2, color="#1F3A5F")
        ax.plot([0], [A3], "o", color="#C05A00", label=x0); ax.set_xlabel(r"$\beta$"); ax.set_ylabel(r"$\xi(\beta)$"); ax.set_xlim(-1, 1); ax.set_ylim(1e-20, 1); ax.grid(alpha=.3); ax.legend(frameon=False)
        fig.tight_layout(); fig.savefig(os.path.join(ziel, f"091_xi_beta_{l}.pdf"), metadata={"CreationDate": None}); fig.savefig(f"/tmp/091_{l}.png", dpi=80)
