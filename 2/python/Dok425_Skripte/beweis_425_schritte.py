#!/usr/bin/env python3
"""Rechenbeweis zu Satz 4 in Dok. 425: ganze Zahlen und Ballarithmetik (FLINT/Arb), jeder Rundungsfehler wird mitgefuehrt.
Regel:  f -> f^k punktweise,  c_r -> (c_r/c_0)^m,  mit k = m = 3 (Schritt Wurzel 3).

Teil SU(3): Vom Anfangsgewicht f_0 aus (Waermeleitungskern mit g^2 = 6/beta oder Wilson-Gewicht mit 6/g^2 = beta) wird s_n = f_n(1) - 1
nach oben beschraenkt. s_n (im Dokument Sigma) ist alles, was eine Flaeche durchlaesst, gegen das Vakuum gerechnet: Summe_r d_r^2 c_r ueber
alle Ladungen r ausser der neutralen. Liegt s_n unter s0, so faellt es von da an mit jedem Schritt: s' <= w (w/18)^2 mit w = (1+s)^3 - 1.
beta = 50 ist das Gewicht je Flaeche auf dem gewoehnlichen Gitter, beta = 25 das je Dreieck auf D4 bei derselben Kraft.
 (1) f^_n = Summe_{r in B_n} d_r c^_r chi_r mit c^_r = ganze Zahl/2^B >= 0, c^_0 = 1. Exakt.
 (2) Die Quadratur auf dem Torus mit N > k P_n + P+ + 3 Stuetzstellen je Richtung ist fuer die gebrauchten Koeffizienten exakt
     (trigonometrisches Polynom); ausgewertet wird sie in Ballarithmetik.
 (3) Rest ausserhalb des Lesekastens: alle Koeffizienten sind >= 0 und Summe_r d_r a_r(f^k) = f^(1)^k, also
     W = (f^(1)^k - Summe_Kasten d_r a_r)/F >= 0,  c~_r <= W/d_r^2,  Summe_ausserhalb d_r^2 c~_r^m <= W^m/dmin^(2m-2).
 (4) Abstand D(f,g) = max ln(f/g) - min ln(f/g):  D(Rf,Rg) <= km D(f,g).  Mit eta_n >= D(f_n, f^_n):
     eta_{n+1} <= km eta_n + ln((1+r)/(1-r)),  r = sigma/mu,  sigma = Summe d_r^2 |c^_r - c'_r| einschliesslich Rest,
     mu = exp(-Omega - km eta_n) <= min Rf^_n,  Omega = diam^2/(2 g^2) >= max ln f_{n+1} - min ln f_{n+1}: laengs jeder Kurve kruemmt sich
     -ln f hoechstens mit 1/g^2, und die Regel erhaelt diese Schranke fuer k = m.
 (5) Schluss: s_n = f_n(1) - 1 <= (1 + s^_n) e^eta_n - 1.

Teil Licht (U(1)): f = Summe_n c_n e^{i n theta}, Start c_n = exp(-e^2 n^2/2) mit e^2 = 4 pi/137,036, dasselbe mit halbem Gewicht (D4) und die
andere uebliche Form f = exp(cos(theta)/e^2). Abschneiden bei |n| <= P, der Rest geht als Schranke mit. Staerke nach n Schritten: -2 ln c_1.

Aufruf: python3 beweis_425_schritte.py licht                             (rund eine halbe Minute)
        python3 beweis_425_schritte.py waerme|wilson 25|50 [Zeitgrenze s]  (unter einer Minute bzw. rund 10 Minuten; Zwischenstand als .pkl)
Benoetigt python-flint. Ausgabe der Laeufe: beweis_425_schritte.txt"""
import sys, time, pickle, os
from math import log10, log2
from flint import arb, arb_mat, arb_poly, fmpz, ctx

def dim(p, q): return (p+1)*(q+1)*(p+q+2)//2

def cas3(p, q): return p*p+q*q+p*q+3*p+3*q                       # 3*C2, ganze Zahl

def pmax(K3):                                                    # groesstes s mit 3*C2(s,0) <= K3
    s = 0
    while cas3(s+1, 0) <= K3: s += 1
    return s

def smax(K3):                                                    # groesstes p+q im Kasten 3*C2(p,q) <= K3 (bei p ~ q!)
    s = 0
    while cas3((s+1)//2, s+1-(s+1)//2) <= K3: s += 1
    return s

def up(x): return arb(x.upper())                                 # obere Schranke als exakter Ball

def multiplicities(a, P):
    """a: dict (p,q)->ganze Zahl (Koeffizient von chi_pq). Rueckgabe: dominante Gewichtsvielfachheiten M[i][j]."""
    b = [[0]*(P+3) for _ in range(P+3)]
    for s in range(P, -1, -1):
        for p in range(s+1):
            q = s-p; b[p][q] = a.get((p, q), 0)+b[p+1][q+1]
    off = P+3; W = 2*P+6
    S = [[0]*(2*P+8) for _ in range(W)]
    for i in range(W):
        Si = S[i]; Sm = S[i-1] if i else None
        for j in range(P+2, -off, -1):
            v = b[i][j] if (0 <= j and i <= P and i+j <= P) else 0
            if i and j+2 <= P+2: v += Sm[j+2+off]
            Si[j+off] = v
    M = [[0]*(2*P+8) for _ in range(W+2)]
    for i in range(W-1, -1, -1):
        Mi = M[i]; Mp = M[i+2]; Si = S[i]
        for j in range(-off+1, P+2):
            Mi[j+off] = Si[j+off]+Mp[j-1+off]
    return [[M[i][j+off] if i+j <= P else 0 for j in range(P+1)] for i in range(P+1)]

class Trig:
    """Tafeln cos(2 pi i m/N), sin(2 pi i m/N) fuer i = 0..N/2, m = 0..P, und sin(pi k/N)"""
    def __init__(s, N, P):
        s.N, s.P = N, P
        pi = arb.pi(); H = N//2
        co = [(2*pi*k/N).cos() for k in range(N)]; si = [(2*pi*k/N).sin() for k in range(N)]
        s.cl = [[co[(i*m) % N] for m in range(P+1)] for i in range(H+1)]
        s.sl = [[si[(i*m) % N] for m in range(P+1)] for i in range(H+1)]
        s.half = [(pi*k/N).sin() for k in range(2*N)]

def values(c, P, T):
    """f^ auf dem Viertelgitter in Einheiten 2^-B: f(phi1,phi2) = U-V, f(phi1,-phi2) = U+V"""
    M = multiplicities({(p, q): dim(p, q)*v for (p, q), v in c.items() if v}, P)
    def dom_minus(i, j): return M[i][j-i] if j >= i else M[j][i-j]   # Vielfachheit des Gewichts (-i,j)
    EE = []; OO = []
    for i in range(P+1):
        for j in range(P+1):
            u = M[i][j] if i+j <= P else 0; v = dom_minus(i, j)
            EE.append((u if i == 0 else u+v)*(2 if j else 1)); OO.append((0 if i == 0 else u-v)*2 if j else 0)
    C = arb_mat([r[:P+1] for r in T.cl]); S = arb_mat([r[:P+1] for r in T.sl])
    U = (C*arb_mat(P+1, P+1, [fmpz(x) for x in EE]))*C.transpose()
    V = (S*arb_mat(P+1, P+1, [fmpz(x) for x in OO]))*S.transpose()
    U = U.entries(); V = V.entries()
    return [u-v for u, v in zip(U, V)], [u+v for u, v in zip(U, V)]

def project(gp, gm, P2, T):
    """a_lambda = Integral g chi_lambda dU, 0 <= p,q <= P2: Rueckgabe Matrix X und Faktor, a = (X[p,q]+X[q,p])*fac"""
    N = T.N; H = N//2; h = T.half; G = []; idx = 0; N2 = 2*N
    for i in range(H+1):
        wi = 1 if 0 < i < H else 0
        for j in range(H+1):
            w = wi+(1 if 0 < j < H else 0)                       # Vielfachheit des Gitterpunkts: 2^w/4 * 4
            sp = h[(2*i-j) % N2]*h[(2*j-i) % N2]*h[(i+j) % N2]
            sm = h[(2*i+j) % N2]*h[(-2*j-i) % N2]*h[(i-j) % N2]
            G.append((gp[idx]*sp+gm[idx]*sm)*(1 << w)); idx += 1
    S2 = arb_mat([r[1:P2+2] for r in T.sl]); C2 = arb_mat([r[1:P2+2] for r in T.cl])
    return S2.transpose()*(arb_mat(H+1, H+1, G)*C2), arb(-4)/(N*N)

def reduce_box(ct, W, F_ok, m, Pp, B2, sigma_dig):
    """aus c~ (Baelle) und Restschranke W die neuen Koeffizienten c^ (ganze Zahlen) und die Fehlersumme sigma"""
    dmin = (Pp+2)*(Pp+3)//2; tail = up(W**m/arb(dmin)**(2*m-2)); sc = arb(2)**B2
    lst = sorted(((cas3(p, q), p, q, x**m) for (p, q), x in ct.items()), key=lambda r: (-r[0], r[1]))
    target = arb(10)**(-sigma_dig); cut = arb(0); K3new = lst[0][0]
    for K, p, q, y in lst:                                       # Kasten B_{n+1}: weglassen, solange die Summe klein bleibt
        t = up(abs(y))*dim(p, q)**2*(1 if p == q else 2)
        if bool(cut+t < target/8): cut = up(cut+t); K3new = K-1
        else: break
    c2 = {}; sig = tail
    for K, p, q, y in lst:                                       # jede Darstellung wird genau einmal verbucht
        w = dim(p, q)**2*(1 if p == q else 2)
        if K > K3new: sig = up(sig+up(abs(y))*w); continue
        if (p, q) == (0, 0): c2[(0, 0)] = 2**B2; continue
        z = (y*sc).mid().floor().unique_fmpz(); v = max(0, int(z))
        sig = up(sig+up(abs(y-arb(fmpz(v))/sc))*w); c2[(p, q)] = v; c2[(q, p)] = v
    return c2, K3new, sig, tail

def ctilde(X, fac, k_unit_sum, K3p, Pp, unc=None):
    """c~_r = a_r/(d_r F) und W aus Summe_r d_r a_r = k_unit_sum"""
    F = (X[0, 0]*2)*fac+(unc if unc is not None else 0); W = k_unit_sum; ct = {}
    for p in range(Pp+1):
        for q in range(p+1):
            if cas3(p, q) > K3p: break
            a = (X[p, q]+X[q, p])*fac+(unc if unc is not None else 0)
            assert not (a < 0), "negativer Koeffizient"
            W = W-dim(p, q)*a*(1 if p == q else 2); ct[(p, q)] = a/(dim(p, q)*F)
    W = up(W/F); assert W >= 0
    return ct, W, F

def step(c, K3n, k, m, sigma_dig, Omega, eta, B2):
    # Gewichte von f^: |mu_i| <= p+q <= P; Lesekasten: p, q <= Pp.  f^^k*Delta hat Grad <= kP+2, gelesen wird bei <= Pp+1.
    P = smax(K3n); K3p = K3n*112//100+60; Pp = pmax(K3p); N = k*P+Pp+4; N += N % 2
    assert all(p+q <= P for p, q in c)
    T = Trig(N, max(P, Pp+1)); fp, fm = values(c, P, T)
    gp = [x**k for x in fp]; gm = [x**k for x in fm]
    X, fac = project(gp, gm, Pp, T)
    S1 = sum(dim(p, q)**2*v for (p, q), v in c.items())          # f^(1) in Einheiten 2^-B, exakt
    # Kontrolle: Gitterwert bei phi = 0 muss die exakte Summe f^(1) treffen (faengt jede vergessene Darstellung)
    dd = fp[0]-arb(fmpz(S1)); assert dd.contains(0) and up(abs(dd)) < arb(S1)*arb(2)**(-(ctx.prec-60)), "f^(1) stimmt nicht"
    ct, W, F = ctilde(X, fac, arb(fmpz(S1)**k), K3p, Pp)
    c2, K3new, sig, tail = reduce_box(ct, W, F, m, Pp, B2, sigma_dig)
    r = up(sig/(-(Omega+k*m*eta)).exp()); assert r < arb(1)/2, f"Fehler zu gross: sigma/mu = {r}"
    assert sig < arb(10)**(-sigma_dig), f"Schritt verfehlt das Fehlerbudget: sigma={sig}, Rest={tail}"
    return c2, K3new, up(k*m*eta+((1+r)/(1-r)).log()), dict(N=N, P=P, sigma=sig, tail=tail)

def wilson_first(beta, k, m, B2, sigma_dig, Omega, K3p):
    """Rf_0 fuer f_0 = exp(beta/3 Re tr U). Umklappfehler der Quadratur: g = f_0^k (g(1)=1) hat Gewichtskoeffizienten
    M[nu] >= 0 mit M[nu] <= e^{-y max|nu_i|} g(e^y), g(e^y) = exp(b (2 cosh y - 2)), b = k beta/3."""
    Pp = pmax(K3p); b = arb(k*beta)/3; N = 5*Pp+4; N += N % 2; y = arb(2)
    q = (-(y*N)).exp(); al = (-(y*(N-Pp-3))+b*(2*y.cosh()-2)).exp()
    alias = up(6*al*8/(1-q)**2)                                  # 6 Weyl-Terme, 8j Verschiebungen im Abstand j
    T = Trig(N, Pp+1); H = N//2; gp = []; gm = []
    for i in range(H+1):
        ci, si = T.cl[i][1], T.sl[i][1]
        for j in range(H+1):
            cc = ci*T.cl[j][1]; ss = si*T.sl[j][1]; z = ci+T.cl[j][1]-3
            gp.append((b*(z+cc+ss)).exp()); gm.append((b*(z+cc-ss)).exp())
    X, fac = project(gp, gm, Pp, T); unc = arb(0, alias)
    ct, W, F = ctilde(X, fac, arb(1), K3p, Pp, unc)
    c2, K3new, sig, tail = reduce_box(ct, W, F, m, Pp, B2, sigma_dig)
    r = up(sig/(-Omega).exp()); assert r < arb(1)/2, f"Fehler zu gross {r}"
    assert sig < arb(10)**(-sigma_dig), f"Startschritt verfehlt das Fehlerbudget: sigma={sig}, Rest={tail}, Umklappen={alias}"
    return c2, K3new, up(((1+r)/(1-r)).log()), dict(N=N, sigma=sig, tail=tail, alias=alias)

def heat_first(t, B2, sigma_dig, Omega, K3):
    """Waermeleitungskern c_r = exp(-t C2/2) = exp(-t*cas3/6), abgeschnitten; Rest streng"""
    P = smax(K3); sc = arb(2)**B2; c = {}; sig = arb(0)
    for p in range(P+1):
        for q in range(min(p, P-p)+1):                           # alle p+q <= P einzeln, p+q > P unten als Schranke
            K = cas3(p, q); w = dim(p, q)**2*(1 if p == q else 2); x = (-t*K/6).exp()
            if (p, q) == (0, 0): c[(0, 0)] = 2**B2; continue
            if K <= K3:
                v = int((x*sc).mid().floor().unique_fmpz()); c[(p, q)] = v; c[(q, p)] = v
                sig = up(sig+up(abs(x-arb(fmpz(v))/sc))*w)
            else: sig = up(sig+x*w)
    # p+q = s > P: (s+1) Darstellungen, d <= (s+2)^3/8, C2 >= s^2/4+s; Quotient aufeinanderfolgender Schranken faellt
    s = P+1; T0 = (s+1)*(arb(s+2)**3/8)**2*(-t*(arb(s)**2/4+s)/2).exp()
    q = up((arb(s+3)/(s+2))**7*(-t*(arb(2*s+1)/4+1)/2).exp()); assert q < 1
    sig = up(sig+up(T0)/(1-q)); r = up(sig/(-Omega).exp()); assert r < arb(1)/2
    return c, K3, up(((1+r)/(1-r)).log()), dict(sigma=sig)

def basin(k, m, w1=18):
    """s0: groesstes s mit w (w/18)^(m-1) <= s, w=(1+s)^k-1 (SU(3), c_r>=0, c_r = c_rquer)"""
    lo, hi = 1e-9, 3.0
    for _ in range(200):
        mid = (lo+hi)/2; w = (1+mid)**k-1
        if w*(w/w1)**(m-1) < mid: lo = mid
        else: hi = mid
    return lo

def ball01(e):                                                   # Einschliessung von [0,e]
    h = up(e)/2; return h+arb(0, h)

def licht(nsteps, inv_e2, prec, P, start, k=3, m=3):
    """start: 'waerme' c_n = exp(-e^2 n^2/2); 'wilson' f = exp(cos(theta)/e^2), c_n = I_n(1/e^2)/I_0(1/e^2)"""
    ctx.prec = prec; t = 1/inv_e2
    if start == "waerme":
        c = [(-t*n*n/2).exp() for n in range(P+1)]; tau = up(2*(-t*(P+1)**2/2).exp()/(1-(-t*(2*P+3)/2).exp()))
    else:                                                        # I_n(x) <= (x/2)^n/n! exp(x^2/(4(n+1))), Quotient unter 1/2 fuer n >= x
        x = inv_e2; I0 = x.bessel_i(arb(0)); P0 = 460; c = [arb(1)]+[x.bessel_i(arb(n))/I0 for n in range(1, P0+1)]
        tau = up(4*(x/2)**(P0+1)/arb(fmpz.fac_ui(P0+1))*(x*x/(4*(P0+2))).exp()/I0)
    out = []
    for n in range(nsteps+1):
        out.append(-2*c[1].log()); Pn = len(c)-1
        if n == nsteps: break
        S = c[0]+2*sum(c[1:], arb(0)); pol = arb_poly([c[abs(j)] for j in range(-Pn, Pn+1)]); q = pol
        for _ in range(k-1): q = q*pol
        mid = k*Pn; e = up(k*tau*(S+tau)**(k-1)); b = ball01(e)   # (S+tau)^k - S^k <= k tau (S+tau)^(k-1)
        a = [q[mid+j]+b for j in range(min(P, Pn)+1)]
        W = up(((S+tau)**k-a[0].lower()-2*sum((x.lower() for x in a[1:]), arb(0)))/a[0])
        if W < 0: W = arb(0)
        tau = up(W*(W/2)**(m-1)); c = [arb(1)]+[(x/a[0])**m for x in a[1:]]
    return out

def haupt_licht(N=272):
    prec = int(N*log2(18))+800; P = int((2*(prec*0.6931)/0.0917)**.5*1.05)+3; ctx.prec = prec; be = arb(137036)/1000/(4*arb.pi())
    for name, x, start, ref, grenze in (("Form c_n = exp(-e^2 n^2/2), gewoehnliches Gitter", be, "waerme", 0, 60), ("dieselbe Form, halbes Gewicht je Dreieck wie auf D4", be/2, "waerme", 0, 28),
                                        ("Form f = exp(cos(theta)/e^2), gewoehnliches Gitter", be, "wilson", 40, 40)):
        t0 = time.time(); d = licht(N, x, prec, P, start); zu = up(abs(d[N]-d[ref]))
        print(f"Licht, {name}: 1/e^2 = {float(be):.4f}, {N} Schritte, {prec} Bit, |n| <= {P}")
        print(f"   Staerke je Flaeche nach 0, 1, 10, 40, {N} Schritten: {', '.join(f'{float(d[i]):.9f}' for i in (0, 1, 10, 40, N))}; Aenderung ab Schritt {ref}: {float(d[N]-d[ref]):.6e} (Fehler hoechstens {float(d[N].rad()):.1e})")
        print((f"==> BEWIESEN: ab Schritt {ref} aendert sich die Staerke bis Schritt {N} um weniger als 10^-{grenze}" if zu < arb(10)**(-grenze) else "NICHT bewiesen")+f" ({time.time()-t0:.0f} s)", flush=True)

def haupt_su3(art, beta, tlimit, k=3, m=3, nmax=120):
    nref = {50: 98, 25: 50}.get(beta, 2*beta+2)                 # so viele Schritte lang wird genau genug gerechnet
    pk = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"beweis_425_{art}_{beta}.pkl"); t00 = time.time(); ctx.prec = 200
    s0 = basin(k, m); L = log10(k*m)
    # |X|^2 = 2 Summe theta_i^2 (Erzeuger mit Spur 1/2), diam^2 = 16 pi^2/3, t0 = g^2 = 6/beta fuer beide Anfangsgewichte
    Omega = up(arb.pi()**2*16/3*beta/12)
    def digits(n): return float(Omega)/2.302585093+12+L*max(0, nref-n)      # verlangtes -log10 sigma nach Schritt n
    def bits(n): return int((digits(n)+18)*3.3219281)+40
    print(f"SU(3), Start {art}, 6/g^2 = {beta}: Einzugsbereich s0 = {s0:.4f}, Omega = {float(Omega):.3f}", flush=True)
    if os.path.exists(pk):
        st = pickle.load(open(pk, "rb")); n, c, B, K3, hist = st["n"], st["c"], st["B"], st["K3"], st["hist"]; eta = arb(st["eta"])
        print(f"weiter ab n={n}")
    else:
        hist = []; n = 1 if art == "wilson" else 0; B = bits(n); ctx.prec = B+90
        K3 = int((digits(n)+18)*2.302585*beta)                   # c' ~ exp(-t K3/6), t = 6/beta
        if art == "wilson": c, K3, eta, info = wilson_first(beta, k, m, B, digits(1), Omega, int(K3*1.35)+60)
        else: c, K3, eta, info = heat_first(arb(6)/beta, B, digits(0), Omega, K3)
        x = arb(fmpz(c[(1, 0)]))/arb(2)**B; sh = sum(dim(p, q)**2*v for (p, q), v in c.items())/2**B-1
        hist.append((n, float(x), float(eta), sh))
        print(f"n={n} P={smax(K3)} Bits={B} c_3={float(x):.15g} s={sh:.6g} eta<={float(eta):.3e} sigma<={float(info['sigma']):.1e} ({time.time()-t00:.1f}s)", flush=True)
    while n < nmax and time.time()-t00 < tlimit:
        t1 = time.time(); B2 = bits(n+1); ctx.prec = max(B, B2)+90
        c, K3, eta, info = step(c, K3, k, m, digits(n+1), Omega, eta, B2); B = B2; n += 1
        x = arb(fmpz(c[(1, 0)]))/arb(2)**B
        S = arb(fmpz(sum(dim(p, q)**2*v for (p, q), v in c.items())))/arb(2)**B
        strue = up(S*eta.exp()-1); hist.append((n, float(x), float(eta), float(strue)))
        print(f"n={n} N={info['N']} P={info['P']}->{smax(K3)} Bits={B} c_3={float(x):.15g} (Fehler<={float(eta.exp()-1):.1e}) s_n<={float(strue):.8g} eta<={float(eta):.3e} sigma<={float(info['sigma']):.1e} Rest<={float(info['tail']):.1e} ({time.time()-t1:.1f}s)", flush=True)
        pickle.dump(dict(n=n, c=c, B=B, K3=K3, eta=float(eta)*1.0000001+1e-300, hist=hist), open(pk, "wb"))
        if float(strue) < s0: print(f"==> BEWIESEN: s_{n} <= {float(strue):.6g} < s0 = {s0:.4f}; von hier an faellt das Gewicht mit jedem Schritt.", flush=True)
        if float(strue) < 1e-4: print(f"==> BEWIESEN: Nach {n} Schritten wiegen alle uebrigen Zustaende zusammen weniger als ein Zehntausendstel des Vakuums."); break
    print(f"Laufzeit {time.time()-t00:.1f}s")

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] == "licht": haupt_licht()
    else: haupt_su3(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else 3000)
