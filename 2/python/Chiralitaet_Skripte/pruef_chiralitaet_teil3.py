#!/usr/bin/env python3
"""
pruef_chiralitaet_teil3.py
Drei Rechnungen zur offenen Chiralitaetsfrage (Dok. 349, 355), aufbauend auf Z3Chiralitaet.lean:
 T1 alle Lift-Phasen w^a und inneren Z3-Wirkungen w^(c.n): welche Spinoren bleiben invariant?
 T2 Fixpunktformel (Atiyah-Bott) fuer den Dirac-Index auf T^4/Z3, orbifold-Euler-Zahl, Aufloesung (K3)
 T3 Kommutant des isoklinen Z3 in so(4); SO(10)-Spinor aus 5 Witt-Paaren mit Y = 2 T3R + (B-L)
Benoetigt: numpy.
"""
import itertools, numpy as np
from fractions import Fraction as F
out=[]
def check(n,c): out.append(("PASS " if c else "FAIL ")+n); return c
# ---------- Teil 1: alle Lift-Phasen a und inneren Z3-Wirkungen c=(c1,c2,c3) ----------
# Spinor unter Lift w^a S: links (Faktor trivial) Phasen (a,a), rechts Phasen (a+1, a+2)  [aus Z3Chiralitaet: q hat Eigenwerte w, w^2]
L=lambda a:[a%3,a%3]; R=lambda a:[(a+1)%3,(a+2)%3]
states=list(itertools.product([0,1],repeat=3))
res1=[]
for a in range(3):
    for c in itertools.product(range(3),repeat=3):
        kinds=[]
        for n in states:
            t=sum(ci*ni for ci,ni in zip(c,n))%3
            kl=sum((x+t)%3==0 for x in L(a)); kr=sum((x+t)%3==0 for x in R(a))
            kinds.append((kl,kr))
        res1.append((a,c,kinds))
check("T1a: fuer jede Lift-Phase und jede innere Z3-Wirkung bleibt je Zustand entweder ein voller linker Spinor (2,0) oder genau eine rechte Komponente (0,1)",
      all(k in [(2,0),(0,1)] for _,_,ks in res1 for k in ks))
check("T1b: ein voller rechter Spinor (0,2) tritt nie auf", all(k!=(0,2) for _,_,ks in res1 for k in ks))
compl=[(a,c) for a,c,ks in res1 if all(k==(2,0) for k in ks)]
check("T1c: vollstaendig Lorentz-intakt (alle Zustaende voller Spinor) nur, wenn die innere Phase die Lift-Phase ueberall aufhebt: c=(0,0,0), a=0",
      compl==[(0,(0,0,0))])
# ---------- Teil 2: Fixpunktformel und Euler-Zahl ----------
w=np.exp(2j*np.pi/3)
detA=abs(1-w)**4
check("T2a: det(1-A) = |1-w|^4 = 9", np.isclose(detA,9))
chiL,chiR=2,(w+w**2)              # Spuren von S auf linkem/rechtem Faktor
beitrag=(chiL-chiR)/9             # Atiyah-Bott-Beitrag je Fixpunkt (isolierte Fixpunkte)
ind_g=9*beitrag
check("T2b: Fixpunktbeitrag (2-(-1))/9 = 1/3, neun Fixpunkte: 3 (fuer g und g^2)", np.isclose(beitrag,1/3) and np.isclose(ind_g,3))
ind_inv=(0+ind_g+ind_g.conjugate())/3
check("T2c: Index des Z3-invarianten Dirac-Operators = (0+3+3)/3 = 2: genau ein Weyl-Spinor einer Chiralitaet", np.isclose(ind_inv,2))
chi_orb=F(1,3)*(0+8*9)
check("T2d: orbifold-Euler-Zahl (1/3)(chi(T4) + 8 Paare x 9 Fixpunkte) = 24 (= K3)", chi_orb==24)
chi_res=F(0-9,3)+9*3
check("T2e: Aufloesung der 9 C^2/Z3-Punkte (je 2 Ausnahmekurven): chi = -3 + 27 = 24, 18 Ausnahmekurven", chi_res==24)
# ---------- Teil 3a: Kommutant des isoklinen Z3 in so(4) = su(2)+su(2) ----------
A=np.array([[-1,1,1,1],[-1,-1,-1,1],[-1,1,-1,-1],[-1,-1,1,-1]])/2
basis=[]
for i in range(4):
    for j in range(i+1,4):
        E=np.zeros((4,4)); E[i,j]=1; E[j,i]=-1; basis.append(E)
Mcomm=np.array([(A@E-E@A).ravel() for E in basis]).T
dimc=6-np.linalg.matrix_rank(Mcomm)
check("T3a: Kommutant von A in so(4) hat Dimension 4 = su(2) + u(1): SU(2)xSU(2) -> SU(2)xU(1)", dimc==4)
# ---------- Teil 3b: SO(10)-Spinor aus 5 Witt-Paaren (3 Farbe + 2 schwach), alle linkshaendig ----------
rows=[]
for n in itertools.product([0,1],repeat=5):
    if sum(n)%2: continue                          # eine Weyl-Haelfte (16)
    s=[F(x)-F(1,2) for x in n]
    Nc=sum(n[:3]); T3L=(s[3]-s[4])/2; T3R=(s[3]+s[4])/2
    BL=F(2,3)*Nc-1 if True else 0
    BL=-F(2,3)*sum(s[:3])                          # B-L = -(2/3) sum s_colour
    Y=2*T3R+BL                                     # Konvention Q = T3L + Y/2
    rows.append((n,Nc,T3L,T3R,BL,Y,T3L+Y/2))
from collections import Counter
cnt=Counter((r[1],r[5]) for r in rows)
print("   (N_Farbe, Y) -> Anzahl:", dict(sorted(cnt.items())))
# Erwartung aus Dok. 400 (alles linkshaendig): q: Y=1/3 (6), u^c: -4/3 (3), d^c: 2/3 (3), l: -1 (2), e^c: 2 (1), nu^c: 0 (1)
erw=Counter({F(1,3):6,F(-4,3):3,F(2,3):3,F(-1):2,F(2):1,F(0):1})
Ycnt=Counter(r[5] for r in rows)
check("T3b: 16 Zustaende; Hyperladungen = Dok. 400 (q 1/3 x6, u^c -4/3 x3, d^c 2/3 x3, l -1 x2, e^c 2, nu^c 0)", len(rows)==16 and Ycnt==erw)
dubl=Counter((r[1],r[5]) for r in rows if r[2]!=0)
check("T3c: SU(2)_L-Dubletts (T3L != 0) genau q und l", set(y for (_,y) in dubl)=={F(1,3),F(-1)})
check("T3d: alle Ladungen in Dritteln, nu^c neutral", all((3*r[6]).denominator==1 for r in rows) and any(r[5]==0 and r[6]==0 for r in rows))
# Z3 isoklin auf SU(2)_R: Phase w^(2 T3R) auf die rechten Dubletts
proj=Counter()
for r in rows:
    ph=int(2*r[3])%3
    proj[(r[5], ph==0)]+=1
kept={y for (y,k),v in proj.items() if k}
check("T3e: ohne Zusatzphase projiziert dasselbe Z3 auf SU(2)_R e^c, nu^c, u^c, d^c weg (T3R != 0) und laesst nur q, l", kept=={F(1,3),F(-1)})
print("\n".join(out)); print(f"{sum(o.startswith('PASS') for o in out)}/{len(out)}")
assert all(o.startswith('PASS') for o in out)
