# lib_torus_feld.py -- Hilfen fuer pruef_torus_feld.py (nur numpy)
import numpy as np, itertools, math, cmath
W3 = cmath.exp(2j*math.pi/3)
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
E4 = np.eye(4)
def Lm(q): return np.array([qmul(q, e) for e in E4]).T      # x -> q x
def Rm(h): return np.array([qmul(e, h) for e in E4]).T      # x -> x h
QI, QJ, QK = [np.array(v, float) for v in ([0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1])]
q3 = np.array([-1, 1, 1, 1])/2          # Dreiheit (431 Satz 4): x -> q x
h3 = np.array([1, 3, 1, 1])/2           # Takt: x -> x h
A = Lm(q3); T = Rm(h3)
Bm = np.array([[1, 1, 0, 0], [1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1]]).T.astype(float)   # D4-Basis (Spalten)
Bi = np.linalg.inv(Bm)
Al = np.rint(Bi@A@Bm).astype(int); Tl = np.rint(Bi@T@Bm).astype(int)
Ali = np.rint(np.linalg.inv(Al)).astype(int)
def lat(M): return Bm.T@M@Bm                      # Form in Gitterkoordinaten
def pf(F): return F[0, 1]*F[2, 3]-F[0, 2]*F[1, 3]+F[0, 3]*F[1, 2]
ML = Lm(QI)+Lm(QJ)+Lm(QK)                         # <x,(i+j+k)y>: links, Achse der Dreiheit
MRs = [Rm(QI), Rm(QJ), Rm(QK)]                    # <x,y n>: rechts
FL = np.rint(lat(ML)).astype(int); FRs = [np.rint(lat(M)).astype(int) for M in MRs]
FR = 3*FRs[0]+FRs[1]+FRs[2]                       # rechts, Achse des Takts
def form(a, b):                                   # (a,b) in Vierteln: (a*FL + b1*FR1 + ...)/4
    F4 = a*FL + sum(c*f for c, f in zip(b, FRs))
    assert np.all(F4 % 4 == 0), "nicht ganzzahlig"
    return F4//4
# ---------- Fixpunkte der Dreiheit ----------
def fixpunkte():
    inv = np.linalg.inv(np.eye(4)-A); pts = {}
    for n in itertools.product(range(3), repeat=4):
        p = inv@(Bm@np.array(n)); c = Bi@p; c = c-np.floor(c+1e-9)
        pts[tuple(np.rint(c*3).astype(int) % 3)] = Bm@c
    return list(pts.values())
FIX = fixpunkte()
# ---------- Halbcharakter ----------
def chi(Fl, al, n):                               # n: (...,4) ganzzahlig
    n = np.asarray(n); quad = np.zeros(n.shape[:-1])
    for i in range(4):
        for j in range(i+1, 4): quad = quad + n[..., i]*n[..., j]*Fl[i, j]
    return np.exp(1j*math.pi*quad + 2j*math.pi*(n@np.asarray(al, float)))
def lagen(Fl, den=6):                             # alle unter der Dreiheit festen Halbcharaktere
    out = []; test = np.vstack([np.eye(4, dtype=int), np.array([[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [1, 0, 1, 0], [1, 0, 0, 1], [0, 1, 0, 1], [1, 1, 1, 1], [2, 1, 0, 3]])])
    img = test@Al.T
    for a in itertools.product(range(den), repeat=4):
        al = np.array(a)/den
        if np.allclose(chi(Fl, al, img), chi(Fl, al, test), atol=1e-9): out.append(al)
    return out
def chi_fix(Fl, al):                              # Phase der Dreiheit auf der Faser ueber jedem Fixpunkt
    M = Bi.T@Fl@Bi; res = []
    for p in FIX:
        lam = np.linalg.inv(A)@p - p; n = np.rint(Bi@lam).astype(int)
        res.append(chi(Fl, al, n)*cmath.exp(1j*math.pi*(p@M@lam)))
    return np.array(res)
# ---------- Nullmoden als Gittersummen kohaerenter Zustaende ----------
class Feld:
    def __init__(self, Fl, al, basis=None, rcut=None):
        self.Fl = np.array(Fl); self.al = np.array(al, float)
        self.B = Bm if basis is None else basis           # Gitter (Spalten); Fl bezieht sich auf diese Basis
        Binv = np.linalg.inv(self.B); self.Binv = Binv
        self.M = Binv.T@self.Fl@Binv                      # E(x,y) = x^T M y
        self.J = None
        nR = np.array([np.sum(self.M*Mr)/4 for Mr in MRs])       # Anteil rechts
        cands = [Lm((QI+QJ+QK)/math.sqrt(3)), -Lm((QI+QJ+QK)/math.sqrt(3))]
        if np.linalg.norm(nR) > 1e-12:
            u = nR/np.linalg.norm(nR); Ju = Rm(np.concatenate([[0], u])); cands = [Ju, -Ju]+cands
        for J in cands:
            g = self.M@J
            if np.allclose(g, g.T, atol=1e-9) and np.all(np.linalg.eigvalsh((g+g.T)/2) > 1e-9):
                self.J = J; self.g = (g+g.T)/2; break
        assert self.J is not None, "keine passende komplexe Struktur"
        self.typ = "R" if np.allclose(self.J@A, A@self.J) and not np.allclose(abs(self.J), abs(cands[-1])) else "L"
        gmin = np.linalg.eigvalsh(self.g)[0]
        self.r = rcut if rcut else math.sqrt(2*30/(math.pi*gmin))+2.2     # exp(-30) Abschneiden
        rng = range(-int(self.r*2)-2, int(self.r*2)+3)
        N = np.array(list(itertools.product(rng, repeat=4)))
        X = N@self.B.T
        keep = np.einsum('ij,jk,ik->i', X, np.eye(4), X) <= (self.r+2.5)**2
        self.N = N[keep]; self.X = X[keep]
        self.chin = 1/chi(self.Fl, self.al, self.N)
    def psi(self, c, xs):                                  # Summe_lam U_lam phi_c, an Punkten xs (k,4)
        out = np.zeros(len(xs), complex)
        for k, x in enumerate(xs):
            y = x + self.X - c
            w = -0.5*math.pi*np.einsum('ij,jk,ik->i', y, self.g, y)
            m = w > -34
            ph = -(x@self.M@self.X[m].T) + ((x+self.X[m])@self.M@c)
            out[k] = np.sum(self.chin[m]*np.exp(w[m] + 1j*math.pi*ph))
        return out
    def raum(self, nc=14, npt=30, seed=3):
        rs = np.random.default_rng(seed)
        self.cs = (rs.random((nc, 4))-0.5)@self.B.T; self.xs = (rs.random((npt, 4))-0.5)@self.B.T*0.9
        V = np.array([self.psi(c, self.xs) for c in self.cs])
        U, S, Wh = np.linalg.svd(V, full_matrices=False)
        self.S = S; self.rank = int(np.sum(S > 1e-7*S[0])); self.C = U[:, :self.rank].conj().T
        self.Bx = self.C@V
        return self.rank
    def werte(self, xs): return self.C@np.array([self.psi(c, xs) for c in self.cs])
    def drehung(self):                                    # Matrix der Dreiheit auf den Nullmoden
        Ai = np.linalg.inv(A); B2 = self.werte(self.xs@Ai.T)
        MA = B2@np.linalg.pinv(self.Bx); res = np.linalg.norm(MA@self.Bx-B2)/np.linalg.norm(B2)
        return MA, res
    def randtest(self, k=6, seed=5):                      # verdrehte Randbedingung und Nullmoden-Gleichung
        rs = np.random.default_rng(seed); xs = (rs.random((k, 4))-0.5)@self.B.T
        n = rs.integers(-2, 3, size=4); lam = self.B@n
        v0 = self.werte(xs); v1 = self.werte(xs+lam)
        fac = chi(self.Fl, self.al, n)*np.exp(1j*math.pi*(xs@self.M@lam))
        e1 = np.max(abs(v1-v0*fac))/np.max(abs(v0))
        # (D_v + i D_{Jv}) psi = 0 mit D_v = d_v - i pi E(x,v) (symmetrische Eichung), fuer jede Richtung v
        h = 1e-4; e2 = 0
        for v in np.eye(4)[:2]:
            Jv = self.J@v
            def D(w):
                return (self.werte(xs+h*w)-self.werte(xs-h*w))/(2*h) + 1j*math.pi*(xs@self.M@w)*v0
            e2 = max(e2, np.max(abs(D(v)-1j*D(Jv)))/np.max(abs(v0)), 0)
            e2b = np.max(abs(D(v)+1j*D(Jv)))/np.max(abs(v0))
        return e1, e2, e2b
def mult(ev, tol=1e-5):                                   # Vielfachheiten der Eigenwerte 1, w, w^2
    m = [0, 0, 0]
    for e in ev:
        d = [abs(e-W3**r) for r in range(3)]
        assert min(d) < tol, ("kein Drittel", e)
        m[int(np.argmin(d))] += 1
    return tuple(m)
def typ(m): return tuple(sorted(m, reverse=True))
def wellen_formel(P, S3):                                 # n_r = (P + 2 Re(w^-r * S/3))/3
    return tuple(int(round((P + 2*(W3**(-r)*S3).real)/3)) for r in range(3))
