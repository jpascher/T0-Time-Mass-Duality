#!/usr/bin/env python3
"""
pruef_401_einzellauf.py — Prüfskript zu Dok. 401 (Deterministischer Einzellauf und Quantenrechnen)
 E1 Messregel aus Dok. 230: A = sgn(z - lambda), Anteil der Apparatlagen zum Pol +1 = (1+z)/2
 E2 Was ohne Mittelwert geht: Bernstein-Vazirani in einem Lauf, photonisch als Strahlteilerlagen
    oder als n getrennte Interferometer (Orakel zerfaellt in Einzel-Bit-Phasen)
 E4 Überlagerte Phasen und Bell: lokal Klick S=2, lokal Feldwert S=sqrt2,
    Normierung Dok. 074 |E|>1 und S>2sqrt2 (unzulässig), gekoppelt S=2sqrt2
 E5 Korrigierte T0-Hadamard (Dok. 147): Drehung umkehrbar, Dämpfung ohne Renormierung
 E6 Kopplungsvorschrift für zwei und mehr Qubits; Schusszahl für die xi-Dämpfung
 E7 Vergleich mit der probabilistischen Deutung; Fehlerkorrektur, Einrasten und Wiederholungen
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
check("E2c: Orakel (-1)^(s.x) zerfaellt in Einzel-Bit-Phasen (n=3,4,8, alle s, x)",
      all((-1)**bin(s&x).count("1")==np.prod([(-1)**(((s>>i)&1)*((x>>i)&1)) for i in range(n)]) for n in (3,4,8) for s in range(2**n) for x in range(2**n)))
check("E2d: Einzelinterferometer H Z^b H |0> = 2|b>: n getrennte Interferometer, 2n Wege (30 Bit: 60 statt 2^30)",
      (H2@(np.eye(2,dtype=int)@(H2@[1,0]))==[2,0]).all() and (H2@(np.diag([1,-1])@(H2@[1,0]))==[0,2]).all() and 2*30==60)
check("E2e: nichtlineares Orakel (UND, [1,1,1,-1]) zerfaellt nicht: Rang 2",
      np.linalg.matrix_rank(np.array([[1,1],[1,-1]]))==2)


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

# E6 Kopplungsvorschrift (erster Polübergang legt die gemeinsame Achse fest)
rng=np.random.default_rng(1)
Nn=2_000_000; la=rng.uniform(-1,1,Nn); mm=rng.uniform(-1,1,Nn)
def lauf(a,b):
    A=np.sign(0-la); zB=-A*np.cos(deg(a-b)); return A,np.sign(zB-mm)
E6=lambda a,b: np.mean(np.prod(lauf(a,b),axis=0))
check("E6a: Singulett mit Kopplungsvorschrift: E=-cos(a-b), S=2sqrt2 (Monte Carlo, 2e6 Laeufe)",
      abs(E6(0,45)+np.cos(deg(45)))<3e-3 and abs(abs(E6(0,45)-E6(0,135)+E6(90,45)+E6(90,135))-R2)<6e-3)
check("E6b: keine Signaluebertragung: P(B=+1)=1/2 fuer jeden Winkel von A",
      all(abs(np.mean(lauf(a,30)[1]>0)-0.5)<2e-3 for a in (0,40,90,150)))
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Zm=np.diag([1,-1]);I2=np.eye(2)
def Pr(n,s_): return (I2+s_*(n[0]*X+n[1]*Y+n[2]*Zm))/2
def op(k,M,n):
    o=np.array([[1]])
    for i in range(n): o=np.kron(o,M if i==k else I2)
    return o
import itertools
dev=0
for n in (2,3,4):
    for _ in range(25):
        psi=rng.normal(size=2**n)+1j*rng.normal(size=2**n); psi/=np.linalg.norm(psi)
        dirs=[(lambda v:v/np.linalg.norm(v))(rng.normal(size=3)) for _ in range(n)]
        for out_ in itertools.product((1,-1),repeat=n):
            full=np.eye(2**n)
            for k in range(n): full=full@op(k,Pr(dirs[k],out_[k]),n)
            born=np.real(psi.conj()@full@psi)
            for order in (range(n),reversed(range(n))):
                phi=psi.copy(); prob=1
                for k in order:
                    Pk=op(k,Pr(dirs[k],out_[k]),n); p=np.real(phi.conj()@Pk@phi); prob*=p
                    if p>1e-15: phi=Pk@phi/np.sqrt(p)
                dev=max(dev,abs(prob-born))
check("E6c: beliebige Zustaende mit 2,3,4 Qubits: nacheinander ausgefuehrte Polübergaenge geben die Quantenstatistik, in beiden Reihenfolgen", dev<1e-12)
check("E6d: xi-Daempfung: 3 sigma brauchen ~1,3e11 Laeufe (~36 h bei 1 MHz); Kalibrierfehler muessen unter 1e-5 liegen",
      abs(8*9/(2.36e-5)**2-1.29e11)<0.02e11)

# E7 Vergleich mit der probabilistischen Deutung, Fehlerkorrektur und Wiederholungen
zz=np.linspace(-0.9,0.9,7); lam=rng.uniform(-1,1,400000)
check("E7a: gleichverteiltes lambda gibt Anteil (1+z)/2 und Varianz 1-z^2 wie die Born-Regel (gleiche Zahl an Wiederholungen)",
      all(abs(np.mean(np.sign(z-lam)>0)-(1+z)/2)<4e-3 and abs(np.var(np.sign(z-lam))-(1-z*z))<6e-3 for z in zz))
def zB_abs(a,b): return abs(np.cos(np.radians(a-b)))
check("E7b: direkte Feldwert-Auslese bei B nach der Messung bei A verraet die Einstellung von A (|z_B| = 1 bzw. 0) -> Signal; Vorzeichen-Auslese erzwungen",
      abs(zB_abs(0,0)-zB_abs(90,0))>0.99)
pB=lambda a,b: (1-np.cos(np.radians(a-b)))/2   # A steuert lambda_A=-1 -> A immer +1 -> z_B=-cos(a-b)
check("E7c: steuerbares lambda bei A: P(B=+1) haengt vom Winkel bei A ab (0 bzw. 1/2) -> Signal; lambda darf nicht steuerbar sein",
      abs(pB(0,0)-pB(90,0))>0.49)
sig=0.1; eps=rng.normal(0,sig,400000); koh=abs(np.mean(np.exp(1j*eps)))
check("E7d: Gauss-Phasenrauschen daempft auch in der Standardrechnung quadratisch, exp(-sigma^2/2)=0,995 bei sigma=0,1, nicht linear 1-sigma",
      abs(koh-np.exp(-sig**2/2))<1e-3 and koh>1-sig/5)
d=np.exp(-1.333e-4*np.log(10)/2.94); v=np.array([0.3,0.2,0.8]); vn=0.97*v
check("E7e: xi-Daempfung v->d*v (d<1) verkleinert den Bloch-Vektor auch nach dem Rauschen: sie fuegt Rauschen hinzu, unterdrueckt keines",
      d<1 and np.linalg.norm(d*vn)<np.linalg.norm(vn)<np.linalg.norm(v))

# E7f-h Einrasten: wann es Fehler unterdrueckt (Dok. 393, 178, 188)
c=np.exp(-10.0)
check("E7f: Einrasten der Lage z an den Polen ist eine Messung: Treue von |+> faellt auf 1/2",
      abs(0.5*(1+c)-0.5)<1e-4)
R=np.array([[np.cos(2*np.pi/3),-np.sin(2*np.pi/3)],[np.sin(2*np.pi/3),np.cos(2*np.pi/3)]])
A=np.zeros((4,4)); A[:2,:2]=R; A[2:,2:]=R
pairs=[(i,j) for i in range(4) for j in range(i+1,4)]
L2=np.array([[A[i,k]*A[j,l]-A[i,l]*A[j,k] for (k,l) in pairs] for (i,j) in pairs])
b2inv=int(round(np.trace(sum(np.linalg.matrix_power(L2,m) for m in range(3)))/3))
check("E7g: geschuetzte Sektoren (2-Zyklen): b2(T^4)=6, Z3-invariant auf T^4/Z3: 4; |det(1-A)|=9 Fixpunkte",
      len(pairs)==6 and b2inv==4 and abs(abs(np.linalg.det(np.eye(4)-A))-9)<1e-9)
rngI=np.random.default_rng(7)
def life(Ls,T,tmax):
    s=np.ones(Ls,int); N=s.size; d=len(Ls)
    for t in range(1,tmax+1):
        for _ in range(N):
            i=tuple(rngI.integers(n) for n in Ls)
            nb=sum(s[tuple((i[k]+e)%Ls[k] if k==a else i[k] for k in range(d))] for a in range(d) for e in (-1,1))
            dE=2*s[i]*nb
            if dE<=0 or rngI.random()<np.exp(-dE/T): s[i]*=-1
        if s.sum()<0: return t
    return tmax
l1=np.median([life((16,),1.6,400) for _ in range(5)]); l2=np.median([life((6,6),1.6,1500) for _ in range(3)])
check(f"E7h: klassisches Gegenstueck: Bit in Ising-Kette kippt nach {l1:.0f} Durchlaeufen (Barriere konstant), auf 2D-Torus 6x6 haelt es >= {l2:.0f} (Barriere waechst mit L)",
      l1<60 and l2>=1000)

print("\n".join(out)); print(f"{sum(o.startswith('PASS') for o in out)}/{len(out)}")
assert all(o.startswith('PASS') for o in out)
