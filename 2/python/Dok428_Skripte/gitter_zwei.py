#!/usr/bin/env python3
"""Dok. 428, Anhang D: Auswertung der Ausgabe von gitter_zwei.cu: r = Tr[G(0)^-1 G(n)] <= R(n), Schranke x >= 2 ln(1+r) - ln(1+r^2). Fehler: Jackknife ueber die 8 Gruppen je beta.
Aufruf: python3 gitter_zwei.py aus1.bin aus2.bin ..."""
import numpy as np, sys
def lies(fn):
    b = open(fn, "rb").read(); Ns, Nt, n, NL, GR, nb, nr, nin = np.frombuffer(b, "i4", 8); be = np.frombuffer(b, "f4", nb, 32); o = 32+4*nb; V = Ns**3; NG = 3*NL; out = []
    for s in ((nb, GR, 2, NG, NG, Ns, Ns, Ns),)*2+((nb, GR, 3, NL, NL, Ns, Ns),)*2+((nb, GR, NG),)*2:
        c = int(np.prod(s)); out.append(np.frombuffer(b, "f8", c, o).reshape(s)); o += 8*c
    return be, V, NG, NL, out, dict(Ns=Ns, Nt=Nt, n=n, nr=nr, nin=nin)
def spur(D0, D, E0, E, M0, M, V, lev):
    ig = [3*l+e for l in lev for e in range(3)]; il = list(lev); her = lambda a: .5*(a+np.conj(np.swapaxes(a, -1, -2)))
    def f(A0, A, i, ax): X, Y = [np.moveaxis(np.fft.fftn(a[..., i, :, *[slice(None)]*len(ax)][..., :, i, *[slice(None)]*len(ax)], axes=ax), (-len(ax)-2, -len(ax)-1), (-2, -1)) for a in (A0, A)]; return X, Y
    X, Y = f(D0, D, ig, (-3, -2, -1)); X = X.copy(); Y = Y.copy(); X[0, 0, 0, 0] -= V*V*np.outer(M0[ig], M0[ig]); Y[0, 0, 0, 0] -= V*V*np.outer(M[ig], M[ig])
    g = np.einsum("...ab,...ba->...", np.linalg.inv(her(X)), her(Y)).real; X, Y = f(E0, E, il, (-2, -1)); w = np.einsum("...ab,...ba->...", np.linalg.inv(her(X)), her(Y)).real
    a = np.array([g[0].sum(), g[1].sum(), 2*w.sum()]); return np.append(a, a.sum())
def jack(T, V, lev):
    n = len(T[0]); al = spur(*[t.mean(0) for t in T], V, lev); J = np.array([spur(*[np.delete(t, k, 0).mean(0) for t in T], V, lev) for k in range(n)]); return al-(n-1)*(J.mean(0)-al), np.sqrt((n-1)/n*((J-J.mean(0))**2).sum(0))
d = lambda R: 2*np.log1p(R)-np.log1p(R*R)
if __name__ == "__main__":
    for fn in sys.argv[1:]:
        be, V, NG, NL, T, h = lies(fn); print("#", fn, h)
        for lev in ([0], [0, 1]):
            print(f"# Stufen {lev}   beta    Kugeln C=+       Kugeln C=-       Straenge         r               x >=")
            for i, b in enumerate(be): v, s = jack([t[i] for t in T], V, lev); print(f"   {b:.4f}   "+"  ".join(f"{a:.5f}({e:.5f})" for a, e in zip(v, s))+f"   {d(v[3]):.4f} +- {2*s[3]*(1-v[3])/(1+v[3])/(1+v[3]**2):.4f}")
