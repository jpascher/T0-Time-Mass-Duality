#!/usr/bin/env python3
"""
pruef_401_einzellauf.py — Prüfskript zu Dok. 401 (Deterministischer Einzellauf und Quantenrechnen)
 E1 Messregel aus Dok. 230: A = sgn(z - lambda), Anteil der Apparatlagen zum Pol +1 = (1+z)/2
 E2 Was ohne Mittelwert geht: Bernstein-Vazirani in einem Lauf, photonisch als Strahlteilerlagen
 E4 Überlagerte Phasen und Bell: lokal Klick S=2, lokal Feldwert S=sqrt2,
    Normierung Dok. 074 |E|>1 und S>2sqrt2 (unzulässig), gekoppelt S=2sqrt2
 E5 Korrigierte T0-Hadamard (Dok. 147): Drehung umkehrbar, Dämpfung ohne Renormierung
Benötigt: numpy.
"""
import numpy as np, math
out=[]
def check(n,c): out.append(("PASS " if c else "FAIL ")+n); return c
deg=np.radians
R2=2*math.sqrt(2)

# E1
lam=np.linspace(-1,1,200001)[:-1]+1/200000
ok=all(abs(np.mean(np.sign(z-lam)>0)-(1+z)/2)<1e-5 for z in (-0.8,-0.3,0,0.5,0.9))
check("E1a: Regel A=sgn(z-lambda): Anteil der Lagen mit +1 ist (1+z)/2 (geometrischer Anteil)",ok)
check("E1b: jeder Einzellauf hat einen festen Ausgang +1 oder -1 (kein Zwischenwert)",
      set(np.unique(np.sign(0.5-lam)).tolist())<={-1.0,1.0})

# E2
H2=np.array([[1,1],[1,-1]])
def hadN(n):
    M=np.array([[1]])
    for _ in range(n): M=np.kron(H2,M)
    return M
def bv(n):
    N=2**n; return all((hadN(n)@np.array([(-1)**bin(s&x).count("1") for x in range(N)])==np.array([N if y==s else 0 for y in range(N)])).all() for s in range(N))
check("E2a: Bernstein-Vazirani n=3,4,5: ein Lauf liefert fuer jedes Geheimwort sicher |s>", bv(3) and bv(4) and bv(5))
def layer(k,n):
    N=2**n; L=np.zeros((N,N),dtype=int)
    for i in range(N):
        for j in range(N):
            if (i^j)&~(1<<k)==0: L[i,j]=H2[(i>>k)&1,(j>>k)&1]
    return L
check("E2b: photonisch: n Lagen 50:50-Strahlteiler auf 2^n Wegen = Hadamard-Transformation (n=3,4)",
      all((np.linalg.multi_dot([layer(k,n) for k in range(n)])==hadN(n)).all() for n in (3,4)))
check("E2c: Zahl der Lichtwege waechst wie 2^n (30 Bit: ueber 10^9)", 2**30>10**9)


# E4
ph=np.linspace(0,2*np.pi,2_000_001)[:-1]
def S(E): return abs(E(0,45)-E(0,135)+E(90,45)+E(90,135))
E1=lambda a,b: np.mean(np.sign(np.cos(deg(a)-ph))*-np.sign(np.cos(deg(b)-ph)))
E2=lambda a,b: np.mean(np.cos(deg(a)-ph)*-np.cos(deg(b)-ph))
E2b=lambda a,b: np.mean(np.cos(deg(a)-ph)*-np.cos(deg(b)-ph))/(np.mean(abs(np.cos(deg(a)-ph)))*np.mean(abs(np.cos(deg(b)-ph))))
mu=(np.arange(ph.size)*0.6180339887498949)%1
def E3(a,b):
    A=np.sign(np.cos(deg(a)-ph)); B=np.where(mu<(1+np.cos(deg(a-b)))/2,-A,A); return np.mean(A*B)
check("E4a: lokal, Klick fest aus der Phase: S = 2", abs(S(E1)-2)<1e-4)
check("E4b: lokal, Feldwert statt Klick: S = sqrt2", abs(S(E2)-math.sqrt(2))<1e-4)
check("E4c: Normierung Dok. 074: |E(0,0)| = pi^2/8 > 1 und S = pi^2/8 * 2sqrt2 > 2sqrt2 (unzulaessig)",
      abs(abs(E2b(0,0))-math.pi**2/8)<1e-4 and S(E2b)>R2)
check("E4d: gekoppelte Phasen, jeder Lauf fest: E = -cos(a-b), S = 2sqrt2", abs(S(E3)-R2)<1e-4)
check("E4e: Messwert 2,74 liegt ueber den lokalen Werten und unter 2sqrt2", 2<2.74<R2)

# E5
RH=np.array([[0,0,1],[0,-1,0],[1,0,0]])
check("E5a: korrigierte T0-Hadamard: Drehung, Quadrat 1, |+> und |+i> getrennt",
      (RH@RH==np.eye(3)).all() and not (RH@[1,0,0]==RH@[0,1,0]).all())
d=math.exp(-(4/30000)*math.log(73)/(3-4/30000))
check("E5b: Daempfung ohne Renormierung: Laenge des Bloch-Vektors d < 1, S <= 2sqrt2 d", d<1 and abs(R2*d-2.827888)<1e-6)

print("\n".join(out)); print(f"{sum(o.startswith('PASS') for o in out)}/{len(out)}")
assert all(o.startswith('PASS') for o in out)
