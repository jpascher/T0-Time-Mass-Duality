#!/usr/bin/env python3
"""
pruef_z3_chiralitaet.py
Waehlt die Z3-Wirkung von T^4/Z3 (Element A der Ordnung 3 in Aut(D4), Dok. 314) eine Chiralitaet?
Und: erzeugt die Z3-Projektion zusammen mit der inneren Z3-Ladung N mod 3 (Dok. 336) die
Weyl-Bedingung Gamma10 = +1 aus pruef_chiralitaet_windung.py?
Benoetigt: numpy, scipy.
"""
import numpy as np
from functools import reduce
from scipy.linalg import logm, expm
ok=0; tot=0
def check(name,c):
    global ok,tot; tot+=1; ok+=bool(c); print(("PASS " if c else "FAIL ")+name)
A=np.array([[-1,1,1,1],[-1,-1,-1,1],[-1,1,-1,-1],[-1,-1,1,-1]])/2.0   # Dok. 314, 2A ganzzahlig
check("A orthogonal, det A = +1, A^3 = 1, Spur A = -2", np.allclose(A@A.T,np.eye(4)) and np.isclose(np.linalg.det(A),1)
      and np.allclose(np.linalg.matrix_power(A,3),np.eye(4)) and np.isclose(np.trace(A),-2))
ev=np.linalg.eigvals(A)
check("Eigenwerte {w, w*, w, w*}: Drehung um 120 Grad in zwei Ebenen", np.allclose(sorted(np.angle(ev)),sorted([2*np.pi/3,-2*np.pi/3]*2)))
check("|det(1-A)| = 9 Fixpunkte (Dok. 314)", np.isclose(abs(np.linalg.det(np.eye(4)-A)),9))
# Isoklinie: A ist links- oder rechtsisoklin  <=>  A vertauscht mit der Hodge-Dualitaet-Zerlegung
# Selbstduale/antiselbstduale Zerlegung von so(4)
B=np.real(logm(A)); B=(B-B.T)/2
def hodge(M):
    import itertools
    S=np.zeros((4,4))
    eps=np.zeros((4,4,4,4))
    for p in itertools.permutations(range(4)):
        eps[p]=np.linalg.det(np.eye(4)[list(p)])
    return 0.5*np.einsum('ijkl,kl->ij',eps,M)
Bp=(B+hodge(B))/2; Bm=(B-hodge(B))/2
iso = 'selbstdual' if np.allclose(Bm,0) else ('antiselbstdual' if np.allclose(Bp,0) else 'gemischt')
print("   Generator von A ist", iso)
check("A ist isoklin (Generator rein selbstdual oder rein antiselbstdual)", iso!='gemischt')
# Spinor-Lift in Cl(4,0): S = exp(1/4 sum B_ij e_i e_j)
X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]).astype(complex); I2=np.eye(2)
kron=lambda *a: reduce(np.kron,a)
e=[kron(X,I2),kron(Y,I2),kron(Z,X),kron(Z,Y)]
G4=e[0]@e[1]@e[2]@e[3]
Sgen=sum(B[i,j]*e[i]@e[j] for i in range(4) for j in range(4))/4
S=expm(Sgen)
# Konvention pruefen: S e_k S^-1 = sum_j A_jk e_j  (oder Transponierte)
lhs=[S@e[k]@np.linalg.inv(S) for k in range(4)]
okA=all(np.allclose(lhs[k],sum(A[j,k]*e[j] for j in range(4))) for k in range(4))
okAT=all(np.allclose(lhs[k],sum(A[k,j]*e[j] for j in range(4))) for k in range(4))
check("Spinor-Lift S erzeugt A (in einer der beiden Konventionen)", okA or okAT)
S3=np.linalg.matrix_power(S,3)
if np.allclose(S3,-np.eye(4)): S=-S; S3=np.linalg.matrix_power(S,3)
check("Lift der Ordnung 3 waehlbar: S^3 = 1", np.allclose(S3,np.eye(4)))
check("S vertauscht mit Gamma4 (Drehung erhaelt Chiralitaet)", np.allclose(S@G4,G4@S))
PL=(np.eye(4)-G4)/2; PR=(np.eye(4)+G4)/2
def inv_dim(P):  # Dimension des Z3-invarianten Unterraums in Bild(P)
    Pz=(np.eye(4)+S+S@S)/3
    return round(np.trace(Pz@P).real)
dL,dR=inv_dim(PL),inv_dim(PR)
print(f"   Z3-invariante Spinoren: links {dL}, rechts {dR}")
check("B1: S wirkt auf genau einer Chiralitaet trivial (dort 2 invariante Komponenten), auf der anderen ohne Fixvektor",
      sorted([dL,dR])==[0,2])
# Gegenrichtung: gespiegeltes Z3 (Orientierung umgekehrt) waehlt die andere Chiralitaet
Rm=np.diag([1,1,1,-1]); Am=Rm@A@Rm
Bm2=np.real(logm(Am)); Bm2=(Bm2-Bm2.T)/2
S2=expm(sum(Bm2[i,j]*e[i]@e[j] for i in range(4) for j in range(4))/4)
if np.allclose(np.linalg.matrix_power(S2,3),-np.eye(4)): S2=-S2
Pz2=(np.eye(4)+S2+S2@S2)/3
d2=(round(np.trace(Pz2@PL).real),round(np.trace(Pz2@PR).real))
print(f"   gespiegeltes Z3: links {d2[0]}, rechts {d2[1]}")
check("B2: Umkehr der Orientierung von T^4 vertauscht die gewaehlte Chiralitaet", d2==(dR,dL))
# C: mit innerer Z3-Ladung omega^N (N = 0..3, Fock-Raum von drei Witt-Paaren, Vielfachheiten 1,3,3,1)
w=np.exp(2j*np.pi/3)
evS,vecS=np.linalg.eig(S)
res={}
for N,mult in zip(range(4),[1,3,3,1]):
    for chi,P in (('L',PL),('R',PR)):
        # invariante Zustaende: S-Phase * w^N = 1
        Pz=(np.eye(4)+ (w**N)*S + (w**(2*N))*S@S)/3
        d=round(np.trace(Pz@P).real)*mult
        if d: res[(chi,N)]=d
print("   invariant unter Z3 (Spinor x innere Ladung w^N):", res)
chis={N:{c for (c,n) in res if n==N} for N in range(4)}
check("C1: jede innere Klasse N erscheint nur mit einer Chiralitaet", all(len(chis[N])<=1 for N in range(4)))
par=all((chis[N]=={'L'}) == (N%2==0) for N in range(4)) or all((chis[N]=={'L'}) == (N%2==1) for N in range(4))
check("C2: die Kopplung folgt NICHT der Zahlparitaet (Weyl-Bedingung Gamma10 wird nicht erzeugt)", not par)
mod3 = all((chis[N]==chis[0]) == (N%3==0) for N in range(4))
check("C3: sie folgt N mod 3: N=0,3 eine Chiralitaet, N=1,2 die andere", mod3)
spin_split = all(res.get((c,N),0)==[1,3,3,1][N] for N in (1,2) for c in chis[N])
check("C4: fuer N=1,2 bleibt je nur eine der zwei Spinkomponenten invariant", spin_split)
print(f"\n{ok}/{tot} Assertionen bestanden")
assert ok==tot
