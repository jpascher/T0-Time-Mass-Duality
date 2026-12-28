#!/usr/bin/env python3
"""Zweites Pruefskript zu Dok. 427, dazu die neuen Stellen in Dok. 402, 410, 411.
1 Verbindungen der Moden, B-L und Teilchenzahl (Satz 7), Verbindung D (Satz 8)   2 Lauf der Kopplungen mit M_R = xi^2 E_P und M_U = 2 pi xi E_P
3 Zaehlung: wie viele Skalen derselben Bauart ebenso gut treffen   4 Masse des Higgs-Teilchens bei dieser Schwelle
5 Spiegelung und Ort 0 bei den Neutrinos (Dok. 411)   6 Helizitaet des Kraftfelds (Dok. 410), Koide (Dok. 402)   7 h, c und die Feldkonstanten
Einheiten: hbar = c = 1, Energien in GeV; Teil 7 in SI. 1/alpha_1 in der Norm mit 5/3. Lauf mit zwei Schleifen (Machacek/Vaughn), Startwerte
bei m_t nach arXiv:1307.3536. Messwerte: PDG 2024, CODATA 2022. numpy, scipy, sympy. Laufzeit rund zwei Minuten.
Gegenprobe: 'python3 pruef_427_skalen_und_verbindung.py falsch' rechnet mit absichtlich falschen Eingaben und muss [FEHLER] melden."""
import itertools, sys, time, warnings
from fractions import Fraction as F
from math import exp, log, pi, sqrt, asin, degrees
from multiprocessing import Pool
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, fsolve
warnings.filterwarnings('ignore'); T0 = time.time(); n_ok = n_all = 0; FALSCH = 'falsch' in sys.argv[1:]
def check(name, ok, info=''):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok); print(('[ok]     ' if ok else '[FEHLER] ')+name+(f'   [{info}]' if info else ''), flush=True)
xi = 4/30000 if not FALSCH else 4/20000; EP = 1.220890e19; MT = 172.57; MH = 125.20; k1 = 1/(16*pi**2)

def sm(t, x):                                                                    # Standardmodell, zwei Schleifen: g1 (5/3), g2, g3, y_t, lambda; V = lambda |H|^4
    a, b, c, y, l = x; A, B, C, Y = a*a, b*b, c*c, y*y; k2 = k1*k1
    return [a*A*(k1*41/10+k2*(199/50*A+27/10*B+44/5*C-17/10*Y)), b*B*(-k1*19/6+k2*(9/10*A+35/6*B+12*C-3/2*Y)), c*C*(-7*k1+k2*(11/10*A+9/2*B-26*C-2*Y)),
        y*(k1*(4.5*Y-17/20*A-9/4*B-8*C)+k2*(-12*Y*Y+6*l*l-12*l*Y+Y*(393/80*A+225/16*B+36*C)+1187/600*A*A-9/20*A*B+19/15*A*C-23/4*B*B+9*B*C-108*C*C)),
        k1*(24*l*l+12*l*Y-6*Y*Y-9*l*B-9/5*l*A+27/200*A*A+9/20*A*B+9/8*B*B)+k2*(-312*l**3-144*l*l*Y-3*l*Y*Y+30*Y**3+80*l*Y*C+45/2*l*Y*B+17/2*l*Y*A-32*Y*Y*C-8/5*Y*Y*A
        -9/4*Y*B*B+63/10*Y*A*B-171/100*Y*A*A+36*l*l*(3*B+3/5*A)-73/8*l*B*B+117/20*l*A*B+1887/200*l*A*A+305/16*B**3-289/80*A*B*B-1677/400*A*A*B-3411/2000*A**3)]
def start(mh=MH, as_=.1180):
    d, h, s = MT-173.34, mh-125.15, (as_-.1184)/.0007
    return [sqrt(5/3)*(.35830+.00011*d), .64779+.00004*d, 1.1666+.00314*s-.00046*d, .93690+.00556*d-.00042*s, .12604+.00206*h-.00004*d]
def lauf(x, E): return solve_ivp(sm, (log(MT), log(E)), x, rtol=1e-8, atol=1e-11, method='DOP853').y[:, -1]
def koeff(sk):                                                                   # Farbe, links, rechts, B-L (Norm 3/8); Felder (Farbe, links, rechts, B-L)
    FE = [(3, 2, 1, 1/3), (3, 1, 2, -1/3), (1, 2, 1, -1), (1, 1, 2, 1)]*3; G = np.array([3, 2, 2, 0.]); b = -11/3*G; M = np.diag(-34/3*G**2)
    C = lambda f: np.array([4/3 if f[0] == 3 else 0, (f[1]**2-1)/4, (f[2]**2-1)/4, 3/8*f[3]**2]); T = lambda f: C(f)*f[0]*f[1]*f[2]/np.array([8, 3, 3, 1])
    for f in FE: b = b+2/3*T(f); M = M+np.outer(T(f), 2*C(f))+np.diag(10/3*G*T(f))
    for f in sk: b = b+1/3*T(f); M = M+np.outer(T(f), 4*C(f))+np.diag(2/3*G*T(f))
    return b, M
PAAR = (1, 2, 2, 0); SK = {'zwei Paare': [PAAR], 'je ein eigenes Feld': [(1, 2, 1, 1), (1, 1, 2, 1)]}
def oben(u, MR, MU, sk):
    b, M = koeff(SK[sk]); return solve_ivp(lambda t, u: -(b/(2*pi)+(M@(1/u))/(8*pi*pi)), (log(MR), log(MU)), u, rtol=1e-8, atol=1e-8).y[:, -1]
ai = lambda g: 4*pi/g**2; REF = (ai(start()[0]), ai(start()[1]))
def abstand(MR, MU, as_=.1191, sk='zwei Paare'):                                 # Farbe Eingabe, alle vier gleich bei M_U: g1 und g2 bei m_t folgen
    s = start(as_=as_)
    def f(z):
        a1, a2, a3 = map(ai, lauf([z[0], z[1]]+s[2:], MR)[:3]); u = oben([a3, a2, z[2], (a1-.6*z[2])/.4], MR, MU, sk); return u[[0, 2, 3]]-u[1]
    z, _, ok, _ = fsolve(f, [s[0], s[1], 42.], full_output=True, xtol=1e-7); a1, a2 = ai(z[0]), ai(z[1]); em = lambda a, b: 5/3*a+b; s2 = lambda a, b: b/em(a, b)
    return dict(d1=a1-REF[0], d2=a2-REF[1], p1=100*(a1/REF[0]-1), p2=100*(a2/REF[1]-1), s2=100*(s2(a1, a2)/s2(*REF)-1), em=100*(em(a1, a2)/em(*REF)-1), aR=z[2], ok=ok == 1)
def job(j):
    try: return abstand(*j)
    except Exception: return dict(d1=99, d2=99, ok=False)
KL = {'1': 1, '2pi': 2*pi}; GR = {'1': 1, '2': 2, '1/2': .5, 'pi': pi, '1/pi': 1/pi, '2pi': 2*pi, '1/2pi': 1/(2*pi), 'pi^2': pi**2, '10': 10, '4pi': 4*pi, 'pi/2': pi/2}
ROT = 1/sqrt(8*pi)                                                               # reduzierte Planck-Energie
skal = lambda cs, ps, Es: [c*xi**p*e*EP for c in cs.values() for p in ps for e in Es]

def main():
    print('--- 1 Verbindungen der Moden')
    h, d = F(1, 2), F(1, 3)                                                      # (Farbe, B-L, T3R, T3L)
    M = {'uL': (1, d, 0, h), 'dL': (1, d, 0, -h), 'uR': (1, d, h, 0), 'dR': (1, d, -h, 0), 'nL': (0, -1, 0, h), 'eL': (0, -1, 0, -h), 'nR': (0, -1, h, 0), 'eR': (0, -1, -h, 0)}
    O = [(n, s) for n in M for s in (1, -1)]; tot = aus = 0; neutral = {}
    for k in range(1, 9):
        for c in itertools.combinations_with_replacement(O, k):
            if sum(M[n][0]*s for n, s in c) % 3: continue
            bl = sum(M[n][1]*s for n, s in c); tot += 1; aus += bl.denominator != 1 or (k-int(bl)) % 2
            if k % 2 == 0 and bl < 0 and 2*sum(M[n][2]*s for n, s in c)+bl == 0 and sum(M[n][3]*s for n, s in c) == 0: neutral.setdefault((k, int(bl)), []).append(c)
    check('Satz 7: Teilchenzahl und B-L sind bei jeder farblosen Verbindung zugleich gerade, alle Verbindungen bis acht Moden', aus == 0 and tot == 245922, f'{tot} Verbindungen')
    durch3 = sorted((k, b) for k, b in neutral if b % (3 if not FALSCH else 4) == 0)
    check('gerade Teilchenzahl, Y = 0, T3L = 0, B-L durch drei teilbar: kleinster Betrag 6, bei sechs Moden nur sechsmal das rechte Neutrino',
          durch3[0] == (6, -6) and neutral.get((6, -6)) == [(('nR', 1),)*6], str(durch3))
    check('Paare von Quarks und Leptonen haben |B-L| = 0, 2/3, 4/3 oder 2, nie 3', {abs(M[a][1]*s+M[b][1]*t) for a, s in O for b, t in O} == {0, 2*d, 4*d, 2})
    g = sp.Matrix(2, 2, sp.symbols('a b c d')); H = sp.Matrix(3, 3, sp.symbols('h0:9'))
    check('Satz 8: D bekommt den Faktor det(g)^3 det(h)^2, also 1 bei Drehungen von Raum und Zeit und der Generationen', sp.expand(sp.kronecker_product(g, H).det()-g.det()**3*H.det()**2) == 0)
    check('Satz 8: B-L = -2G, T3R = G, Y = 0; durch drei teilbar nur bei G = 3, 6, ...', [G for G in range(1, 8) if (-2*G) % 3 == 0] == [3, 6])
    b7 = koeff([PAAR, (1, 1, 7, 6)])[0]; b0 = koeff([PAAR])[0]
    check('eigenes Siebenerfeld: Beiwerte rechts 19/3, B-L 71/2 statt -3 und 4; 3/5 b_R + 2/5 b_BL = 18 liegt ueber 4,1 im Standardmodell, kein Treffpunkt',
          np.allclose(b0, [-7, -3, -3, 4]) and np.allclose(b7, [-7, -3, 19/3, 71/2]) and np.isclose(.6*b7[2]+.4*b7[3], 18))
    def rho(j, gr=.55, gb=.7):
        m = np.arange(j, -j-1, -1); J = np.diag([sqrt(j*(j+1)-x*(x+1)) for x in m[1:]], 1); v = np.zeros(len(m)); v[0] = 1
        T = [gr*(J+J.T)/2, gr*(J-J.T)/2j, gr*np.diag(m), -gb*j*np.eye(len(m))]; MM = np.array([[2*np.real(np.vdot(a@v, b@v)) for b in T] for a in T])
        return MM[0, 0]/(np.linalg.eigvalsh(MM[2:, 2:])[-1]*gr**2/(gr**2+gb**2))
    check('eigenes Feld mit rechtem Spin j: M_WR^2/(M_Z\'^2 cos^2) = 1/(2j)', all(np.isclose(rho(j), 1/(2*j)) for j in (.5, 1, 3)))

    print('--- 2 Lauf der Kopplungen')
    MR, MU = xi**2*EP, 2*pi*xi*EP
    check('Energie je Platz 3,86 TeV; Skalen 1,63e15, 2,17e11 und 3859 GeV; das letzte ist 5 pi v auf 0,23 %', abs(xi**4*EP/3858.6-1) < 1e-3 and abs(xi*EP/1.628e15-1) < 1e-3 and abs(MR/2.170e11-1) < 1e-3
          and abs(xi**4*EP/(5*pi)/246.21965-.9977) < 1e-4)
    r = abstand(MR, MU); check('M_R = xi^2 E_P, M_U = 2 pi xi E_P, zwei Paare: 1/alpha_1 -0,5 %, 1/alpha_2 -1,5 %, sin^2 -0,75 %, 1/alpha_em -0,7 %',
          np.allclose([r[k] for k in ('p1', 'p2', 's2', 'em')], [-.49, -1.46, -.75, -.72], atol=.02), ' '.join('%.2f' % r[k] for k in ('p1', 'p2', 's2', 'em')))
    check('die rechte Kraft ist bei M_R schwach: 1/alpha_R rund 40', abs(r['aR']-40) < .5, '%.1f' % r['aR'])
    e = abstand(MR, MU, sk='je ein eigenes Feld'); check('mit je einem eigenen Feld links und rechts (Satz 6): 1/alpha_2 -2,5 %, sin^2 -1,75 %', np.allclose([e['p2'], e['s2']], [-2.46, -1.75], atol=.03), '%.2f %.2f' % (e['p2'], e['s2']))
    best = {sk: np.exp(fsolve(lambda z: [abstand(exp(z[0]), exp(z[1]), sk=sk)[k] for k in ('d1', 'd2')], [log(8e10), log(2e16)], xtol=1e-5)) for sk in SK}
    check('genau getroffen wuerden die Messwerte bei M_R = 1,2e11, M_U = 2,0e16 (zwei Paare) und 3,6e10, 3,4e16 (je ein eigenes Feld)',
          np.allclose(best['zwei Paare'], [1.17e11, 1.96e16], rtol=.03) and np.allclose(best['je ein eigenes Feld'], [3.57e10, 3.37e16], rtol=.03), str({k: ['%.2e' % x for x in v] for k, v in best.items()}))
    o = abstand(MR, xi*EP); z = abstand(2*pi*MR, MU); check('ohne 2 pi an beiden Stellen -3,9 % und -5,4 %, mit 2 pi an beiden +1,7 % und -1,6 %', np.allclose([o['p1'], o['p2'], z['p1'], z['p2']], [-3.91, -5.44, 1.65, -1.63], atol=.03))
    v = abstand(MR/2, 4*pi*xi*EP); w = abstand(MR, 10*xi*EP); check('1/2 xi^2 E_P mit 4 pi xi E_P trifft auf 0,1 %, xi^2 E_P mit 10 xi E_P auf 0,5 %', max(abs(v['p1']), abs(v['p2'])) < .12 and max(abs(w['p1']), abs(w['p2'])) < .5)

    print('--- 3 Zaehlung')
    s = .2; f = lambda a, b: np.array([abstand(MR*exp(a), MU*exp(b))[k] for k in ('d1', 'd2')]); J = np.array([(f(s, 0)-f(-s, 0))/(2*s), (f(0, s)-f(0, -s))/(2*s)]).T
    rng = np.random.default_rng(427); u = rng.uniform(log(1e14), log(1.2e19), 200000); t = rng.uniform(log(1e3), log(1.2e19), 200000); Z = np.c_[t, u][t < u]
    for name, cR, pR, cU, pU, Es, soll in (('Vorfaktor 1 oder 2 pi', KL, (2, 3, 4), KL, (1,), (1,), (12, 1, 4)), ('dazu reduzierte Planck-Energie', KL, (2, 3, 4), KL, (1,), (1, ROT), (44, 1, 9)),
            ('elf Vorfaktoren', GR, (1, 2, 3, 4), GR, (1, 2), (1,), (407, 6, 31)), ('elf Vorfaktoren, halbe Potenzen, beide Planck-Energien', GR, (1, 1.5, 2, 2.5, 3, 4), GR, (.5, 1), (1, ROT), (5211, 22, 83))):
        P = [(a, b) for a in skal(cR, pR, Es) for b in skal(cU, pU, Es) if 1e3 < a < b and 1e14 < b < 1.3e19]
        with Pool() as p: X = p.map(job, P, chunksize=4)
        gut = sum(x['ok'] and abs(x['d1']) <= abs(r['d1'])+1e-6 and abs(x['d2']) <= abs(r['d2'])+1e-6 for x in X); hit = np.zeros(len(Z), bool)
        for a, b in P: q = (Z-[log(a), log(b)])@J.T; hit |= (abs(q[:, 0]) < abs(r['d1'])) & (abs(q[:, 1]) < abs(r['d2']))
        c = 100*hit.mean(); check(f'{name}: {soll[0]} Paare, {soll[1]} so gut, Zufall rund {soll[2]} %', len(P) == soll[0] and gut == soll[1] and abs(c-soll[2]) < 1.5, f'{len(P)}, {gut}, {c:.1f} %')

    print('--- 4 Masse des Higgs-Teilchens')
    mh = lambda E, a: brentq(lambda m: lauf(start(m, a), E)[4], 105, 150)
    m = [mh(MR, a) for a in (.1180, .1191)]; check('lambda = 0 bei xi^2 E_P: 126,1 und 125,4 GeV (alpha_s 0,1180 und 0,1191)', np.allclose(m, [126.12, 125.39], atol=.03), '%.2f %.2f' % tuple(m))
    hh = [mh(xi**p*EP, .1180) for p in (1.5, 2.5)]; check('halbe Potenzen: 127,6 (xi^1,5) und 123,6 GeV (xi^2,5)', np.allclose(hh, [127.57, 123.60], atol=.05), '%.2f %.2f' % tuple(hh))
    E = [brentq(lambda l: mh(exp(l), .1191)-x, log(1e8), log(1e15)) for x in (MH-.9, MH+.9)]; anteil = (E[1]-E[0])/-log(xi)
    check('Fenster +-0,9 GeV um den Messwert: eine ganze Potenz von xi faellt mit rund der Haelfte hinein', .43 < anteil < .53, f'M_R {exp(E[0]):.1e} bis {exp(E[1]):.1e}, {100*anteil:.0f} %')

    print('--- 5 Spiegelung und Ort 0 (Dok. 411)')
    w3 = np.exp(2j*pi/3); W = np.array([[1, 1, 1], [1, w3, w3**2], [1, w3**2, w3]])/sqrt(3); n1, n2, n3 = np.array([0, 1, 1])/sqrt(2), np.array([1, 0, 0]), np.array([0, 1, -1])/sqrt(2)
    Pm = np.eye(3)[[0, 2, 1]]; R0 = np.diag([-1, 1, 1]); rg = np.random.default_rng(3); a = rg.normal(size=(3, 3))+1j*rg.normal(size=(3, 3)); H0 = a+a.conj().T
    fest = lambda H, n: np.allclose(H@n, np.vdot(n, H@n)*n); pr = lambda G, H: (H+G@H@G)/2
    faelle = {nm: [fest(X, n) for n in (n1, n2, n3)] for nm, X in (('P', pr(Pm, H0)), ('R0', pr(R0, H0)), ('PR0', pr(Pm@R0, H0)), ('beide', pr(Pm, pr(R0, H0))))}
    check('nur P haelt nu3, nur R0 haelt nu2, nur P R0 haelt nu1, beide halten alle drei', faelle == {'P': [False, False, True], 'R0': [False, True, False], 'PR0': [True, False, False], 'beide': [True]*3})
    def winkel(phi, s13=.0223):                                                  # nu2, nu3 um theta gedreht, Phase phi der Verbindung 0 -- (p,-p) ungerade
        th = asin(sqrt(3*s13)); N3 = np.cos(th)*n3+np.exp(1j*phi)*np.sin(th)*n2; N2 = np.cos(th)*n2-np.exp(-1j*phi)*np.sin(th)*n3
        U = W.conj()@np.array([n1, N2, N3]).T; q13 = abs(U[0, 2])**2; q12 = abs(U[0, 1])**2/(1-q13); q23 = abs(U[1, 2])**2/(1-q13)
        Jc = np.imag(U[0, 0]*U[1, 1]*np.conj(U[0, 1]*U[1, 0])); return q12, q23, q13, Jc/(sqrt(q12*(1-q12)*q23*(1-q23)*q13)*(1-q13))
    re, im, im2 = winkel(0 if not FALSCH else .5), winkel(pi/2), winkel(-pi/2)
    check('reelle Staerke: sin^2 theta_23 = 1/2 und |sin delta| = 1; rein imaginaer: sin delta = 0 und sin^2 theta_23 = 0,29 oder 0,71', np.allclose([re[1], abs(re[3])], [.5, 1]) and
          np.allclose([im[3], im2[3]], 0, atol=1e-9) and np.allclose(sorted([im[1], im2[1]]), [.292, .708], atol=.002), f'{re[1]:.3f} {abs(re[3]):.3f} | {im[1]:.3f} {im2[1]:.3f}')
    check('in allen Faellen sin^2 theta_12 = 1-2/(3 cos^2 theta_13) = 0,318', all(np.isclose(x[0], 1-2/(3*(1-.0223))) for x in (re, im, im2)))

    print('--- 6 Helizitaet (Dok. 410), Koide (Dok. 402)')
    kv = sp.Matrix([1, 0, 0, 1]); eta = sp.diag(1, -1, -1, -1); e = sp.Matrix(sp.symbols('e0:4')); th = sp.symbols('theta', real=True)
    gl = (kv.T*eta*kv)[0]*e-kv*(kv.T*eta*e)[0]; lo = sp.solve(list(gl), e[0], dict=True)[0]; rest = sp.simplify(e.subs(lo)-e[3]*kv)
    Rz = sp.Matrix([[1, 0, 0, 0], [0, sp.cos(th), -sp.sin(th), 0], [0, sp.sin(th), sp.cos(th), 0], [0, 0, 0, 1]])
    check('masseloses Kraftfeld: Feldgleichung und Umeichung lassen zwei Richtungen quer zur Bewegung, sie drehen sich mit e^{-+i theta}', rest == sp.Matrix([0, e[1], e[2], 0]) and
          all(sp.simplify((Rz*sp.Matrix([0, 1, s_*sp.I, 0])-sp.exp(-s_*sp.I*th)*sp.Matrix([0, 1, s_*sp.I, 0])).applyfunc(lambda x: x.rewrite(sp.exp).expand())) == sp.zeros(4, 1) for s_ in (1, -1)))
    c, dd, t_, a_, b_, et = sp.symbols('c d theta a b eta', real=True); wu = [c+dd*sp.cos(t_+2*sp.pi*k/3) for k in range(3)]
    A_ = sp.simplify(sum(wu)**2/3); B_ = sp.simplify(sp.expand(sum(x**2 for x in wu)-sum(wu)**2/3)); check('Gewichte a = 3c^2 und b = 3d^2/2; a = b ist d/c = sqrt 2', sp.simplify(A_-3*c**2) == 0 and sp.simplify(sp.expand_trig(B_)-sp.Rational(3, 2)*dd**2) == 0)
    S_ = sp.symbols('S', positive=True); V = et*a_*(S_-a_); check('eta a b bei festem a+b: stationaer bei a = b, Minimum fuer eta < 0', sp.solve(sp.diff(V, a_), a_) == [S_/2] and sp.diff(V, a_, 2) == -2*et)

    print('--- 7 h, c und die Feldkonstanten')
    hP, el, c0, e0, mu0, G = 6.62607015e-34, 1.602176634e-19, 299792458., 8.8541878188e-12, 1.25663706127e-6, 6.67430e-11; hb = hP/(2*pi); Z0 = sqrt(mu0/e0)
    check('1/alpha = 4 pi eps0 hbar c/e^2 = 2h/(Z0 e^2) = 137,036; c = 1/sqrt(eps0 mu0)', abs(4*pi*e0*hb*c0/el**2-137.035999) < 1e-5 and abs(2*hP/(Z0*el**2)-137.035999) < 1e-5 and abs(1/sqrt(e0*mu0)/c0-1) < 1e-9)
    lP = sqrt(hb*G/c0**3); LT = lP/xi; check('h c/L_T = 2 pi xi E_P mit E_P = sqrt(hbar c^5/G) = 1,2209e19 GeV', abs(hP*c0/LT/el/1e9/(2*pi*xi*EP)-1) < 1e-5 and abs(sqrt(hb*c0**5/G)/el/1e9/EP-1) < 1e-5, '%.3e GeV' % (hP*c0/LT/el/1e9))
    print(f'\n{n_ok}/{n_all} Pruefungen bestanden, Laufzeit {time.time()-T0:.0f} s'); return n_ok == n_all
if __name__ == '__main__': sys.exit(0 if main() else 1)
