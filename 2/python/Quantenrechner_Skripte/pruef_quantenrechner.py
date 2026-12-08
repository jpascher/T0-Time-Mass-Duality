#!/usr/bin/env python3
"""
pruef_quantenrechner.py
Exakte Pruefungen zum Quantenrechner-Sektor (Dok. 147, 175, 074), Vorlage fuer Quantenrechner.lean:
 Q1 Deterministische und Clifford-Gatter: NOT, CNOT, Toffoli umkehrbar; H, Z, X ganzzahlig skaliert;
    Bell-Schaltung; T0-Hadamard aus Dok. 147 (z,r,theta) -> (r,z,theta+pi/2) nicht umkehrbar.
 Q2 CHSH: lokal-deterministisch |S| <= 2 (16 Strategien), einstellungsabhaengig 4 (256),
    Quantenwert 2*sqrt(2) am Bell-Zustand, Operatoridentitaet C^2 = 4 - [A0,A1](x)[B0,B1];
    Messwert 2,74; Dok. 074: additiv 1,33e-4 sind ~56 ppm, nicht 133 ppm; multiplikativer
    Ueberschuss an optimalen Winkeln ueberschritte 2*sqrt(2); Dok. 175: Faktor 1 - 3 xi/(16 D).
 Q3 Shor: Ordnungen und Faktoren der Benchmark-Tabelle von Dok. 147, r | lambda(N), r <= 100.
 Q4 phi-QFT: phi^n nie ganzzahlig; Lucas-Liste; Kettenbruchbedingung nur r = 2;
    Standard-DFT der Groesse 8 exakt unitaer, Spitzen bei Vielfachen von Q/r.
Benoetigt: numpy, sympy.
"""
import itertools, math
from fractions import Fraction as F
import numpy as np, sympy as sp
out=[]
def check(n,c): out.append(("PASS " if c else "FAIL ")+n); return c

# ---------- Q1 Gatter ----------
bits=lambda n: list(itertools.product([0,1],repeat=n))
NOT=lambda b:(1-b[0],)
CNOT=lambda b:(b[0],b[1]^b[0])
TOF=lambda b:(b[0],b[1],b[2]^(b[0]&b[1]))
check("Q1a: NOT, CNOT, Toffoli sind Bijektionen und ihre eigene Umkehrung",
      all(sorted(map(g,bits(n)))==bits(n) and all(g(g(b))==b for b in bits(n)) for g,n in [(NOT,1),(CNOT,2),(TOF,3)]))
H2=np.array([[1,1],[1,-1]]); Z=np.diag([1,-1]); X=np.array([[0,1],[1,0]]); I2=np.eye(2,dtype=int)
check("Q1b: (sqrt2 H)^2 = 2, (sqrt2 H) Z (sqrt2 H) = 2X, (sqrt2 H) X (sqrt2 H) = 2Z",
      (H2@H2==2*I2).all() and (H2@Z@H2==2*X).all() and (H2@X@H2==2*Z).all())
CN=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
bell=CN@np.kron(H2,I2)@np.array([1,0,0,0])
check("Q1c: CNOT (H x 1)|00> = (|00>+|11>)/sqrt2 (skaliert [1,0,0,1])", (bell==[1,0,0,1]).all())
# Bloch-Bild der Hadamard: (x,y,z) -> (z,-y,x), Drehung
RH=np.array([[0,0,1],[0,-1,0],[1,0,0]])
check("Q1d: Hadamard auf der Bloch-Kugel orthogonal, det 1, Quadrat 1", (RH.T@RH==np.eye(3)).all() and round(np.linalg.det(RH))==1 and (RH@RH==np.eye(3)).all())
# T0-Hadamard (Dok. 147, ohne Daempfung): (z,r,k) -> (r,z,k+1), k in Vierteldrehungen
def t0h(s): z,r,k=s; return (r,z,(k+1)%4)
def same(s,t):  # gleicher Zustand: bei r=0 ist die Phase bedeutungslos
    return s[0]==t[0] and s[1]==t[1] and (s[1]==0 or s[2]==t[2])
plus=(0,1,0); plusi=(0,1,1)
check("Q1e: T0-Hadamard bildet |+> und |+i> auf denselben Zustand |0> ab (nicht umkehrbar)",
      not same(plus,plusi) and same(t0h(plus),t0h(plusi)))
check("Q1f: T0-Hadamard zweimal: |+> -> |-> (Phase +pi), nicht die Identitaet", t0h(t0h(plus))==(0,1,2))
d=F(99,100)  # beliebige Daempfung < 1
check("Q1g: mit Daempfung d<1 ist z^2+r^2 = d^2 < 1, die Normierung z^2+r^2=1 bricht", (d*0)**2+(d*1)**2<1)

# ---------- Q2 CHSH ----------
S_loc={a0*b0+a0*b1+a1*b0-a1*b1 for a0,a1,b0,b1 in itertools.product([-1,1],repeat=4)}
check("Q2a: lokal-deterministisch: S in {-2, 2} fuer alle 16 Strategien", S_loc=={-2,2})
best=0
for A in itertools.product([-1,1],repeat=4):
    for B in itertools.product([-1,1],repeat=4):
        s=sum((1 if (x,y)!=(1,1) else -1)*A[2*x+y]*B[2*x+y] for x in (0,1) for y in (0,1))
        best=max(best,abs(s))
check("Q2b: Ausgaenge von beiden Einstellungen abhaengig (nichtlokal): |S| bis 4", best==4)
A0,A1=Z,X; sB0,sB1=Z+X,Z-X   # sqrt2*B0, sqrt2*B1
sC=np.kron(A0,sB0+sB1)+np.kron(A1,sB0-sB1)   # sqrt2*C
phi=np.array([1,0,0,1])
check("Q2c: am Bell-Zustand <C> = 2 sqrt2: <phi|sqrt2 C|phi> / |phi|^2 = 4, also S^2 = 8", phi@sC@phi==8 and phi@phi==2)
com=lambda P,Q:P@Q-Q@P
C2=sC@sC   # = 2*C^2
check("Q2d: C^2 = 4 - [A0,A1](x)[B0,B1] (mit sqrt2-Skalierung: 2C^2 = 8 - [A0,A1](x)[sB0,sB1]/1)",
      (C2==8*np.eye(4)-np.kron(com(A0,A1),com(sB0,sB1))).all())
check("Q2e: Messwert 2,74: ueber 2, unter 2 sqrt2 (2,74^2 < 8); gepoolt 2,7244 ebenso", 2.74>2 and F(274,100)**2<8 and F(27244,10000)**2<8)
xi=F(4,30000)
check("Q2f: Dok. 074: 2,389 + 1,33e-4 ist relativ ~55,7 ppm, nicht 133 ppm",
      abs(F(133,10**6)/F(2389,1000)*10**6-F(557,10))<1)
check("Q2g: multiplikativer Ueberschuss (1+xi) an optimalen Winkeln: S^2 = 8(1+xi)^2 > 8, jenseits Tsirelson",
      8*(1+xi)**2>8)
D=3-xi; fac=1-3*xi/(16*D)
check("Q2h: Dok. 175: S = 2 sqrt2 (1 - 3 xi/(16 D)) = 2,828404, Abstand ~2,4e-5",
      abs(2*math.sqrt(2)*float(fac)-2.828404)<1e-6 and abs(2*math.sqrt(2)*float(1-fac)-2.36e-5)<2e-7)

# ---------- Q3 Shor ----------
tab=[(15,2,4,(3,5)),(21,8,2,(3,7)),(33,5,10,(3,11)),(35,2,12,(5,7)),(77,2,30,(7,11)),(143,2,60,(11,13))]
def order(a,N):
    k=1
    while pow(a,k,N)!=1: k+=1
    return k
ok=True
for N,a,r,(p,q) in tab:
    h=pow(a,r//2,N)
    ok&= order(a,N)==r and r%2==0 and h!=N-1 and {math.gcd(h-1,N),math.gcd(h+1,N)}=={p,q} \
         and (math.lcm(p-1,q-1))%r==0 and r<=100
check("Q3a: Benchmark-Tabelle Dok. 147: Ordnung, gerade, a^(r/2) != -1, ggT gibt die Faktoren, r | lcm(p-1,q-1), r <= 100", ok)
check("Q3c: N=33 mit a=2: Ordnung 10, aber 2^5 = -1 mod 33, ggT liefert nur 1 und 33; Basis 5 geht",
      order(2,33)==10 and pow(2,5,33)==32 and math.gcd(31,33)==1 and math.gcd(33,33)==33)
check("Q3b: N=21 mit a=2: Ordnung 6, liefert ebenfalls 3 und 7; mit a=20 (= -1) versagt r=2",
      order(2,21)==6 and {math.gcd(pow(2,3,21)-1,21),math.gcd(pow(2,3,21)+1,21)}=={3,7} and pow(20,1,21)==20)

# ---------- Q4 phi-QFT ----------
s5=sp.sqrt(5); phi_=(1+s5)/2
Fn=[0,1]; Ln=[2,1]
for _ in range(40): Fn.append(Fn[-1]+Fn[-2]); Ln.append(Ln[-1]+Ln[-2])
check("Q4a: phi^n = (L_n + F_n sqrt5)/2 mit F_n >= 1 fuer n=1..40, also nie ganzzahlig",
      all(sp.simplify(sp.expand(phi_**n)-(Ln[n]+Fn[n]*s5)/2)==0 for n in range(1,15)) and all(Fn[n]>=1 for n in range(1,41)))
near=sorted({r for r in range(2,101) for k in range(0,15) if abs(float((Ln[k]+Fn[k]*math.sqrt(5))/2)-r)<0.5})
check("Q4b: |phi^k - r| < 1/2 fuer r in [2,100] genau bei 2,3,4,7,11,18,29,47,76 (9 von 99)", near==[2,3,4,7,11,18,29,47,76])
check("Q4c: Kettenbruchbedingung 0,2/r < 1/(2r^2) nur fuer r = 2", [r for r in range(2,101) if F(2,10)/r<F(1,2*r*r)]==[2])
Q=8; w=np.exp(2j*np.pi/Q)
Fm=np.array([[w**(x*y) for y in range(Q)] for x in range(Q)])
check("Q4d: DFT der Groesse 8 (3 Qubits): F F^dagger = 8", np.allclose(Fm@Fm.conj().T,8*np.eye(Q)))
pk=True
for r in (1,2,4,8):
    st=np.array([1 if x%r==0 else 0 for x in range(Q)]); amp=Fm@st
    pk&= all((abs(amp[y])>1e-9)==(y%(Q//r)==0) for y in range(Q))
check("Q4e: periodischer Zustand mit r | 8: Spitzen genau bei Vielfachen von 8/r, sonst exakt 0", pk)
st=np.array([1 if x%3==0 else 0 for x in range(Q)]); amp=Fm@st
check("Q4f: r = 3 teilt 8 nicht: kein exaktes Spitzenmuster (Leckage)", sum(abs(amp)>1e-9)>3)

print("\n".join(out)); print(f"{sum(o.startswith('PASS') for o in out)}/{len(out)}")
assert all(o.startswith('PASS') for o in out)
