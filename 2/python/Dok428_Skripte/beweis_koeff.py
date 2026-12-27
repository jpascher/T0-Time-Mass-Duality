# Dok. 428, Satz 3, Schritt 4: Koeffizienten der Einkanten-Summe fuer beweis_fv.c.  Aufruf: python3 beweis_koeff.py Gesamtgrad Zieldatei
# z(A,B)=Int exp(tr(AU)+tr(BU^+)) dU = Summe_nu>=0 (det A)^nu S_nu(AB) + Summe_nu>0 (det B)^nu S_nu(AB);
# S_nu = Summe_mu 2 D(l)/(prod l_i! (l_i+nu)!) s_mu , l=(mu1+2,mu2+1,mu3).  Ausgabe: alle Monome.
import sys
from fractions import Fraction as Fr
from math import factorial as f
from collections import defaultdict
G=int(sys.argv[1])                                   # Gesamtgrad 2n+3nu <= G
def kostka(mu):
    W=defaultdict(int)
    for x in range(mu[1],mu[0]+1):
        for y in range(mu[2],mu[1]+1):
            for z in range(y,x+1): W[(z,x+y-z,sum(mu)-x-y)]+=1
    return W
par=[(a,b,c) for n in range(G//2+1) for a in range(n+1) for b in range(min(a,n-a)+1) for c in [n-a-b] if c<=b]
KO={mu:kostka(mu) for mu in par}
out=[]
for nu in range(G//3+1):
    T=defaultdict(Fr)
    for mu in par:
        if 2*sum(mu)+3*nu>G: continue
        l=(mu[0]+2,mu[1]+1,mu[2]); D=(l[0]-l[1])*(l[0]-l[2])*(l[1]-l[2])
        w=Fr(2*D,f(l[0])*f(l[1])*f(l[2])*f(l[0]+nu)*f(l[1]+nu)*f(l[2]+nu))
        for e,k in KO[mu].items(): T[e]+=w*k
    for e in sorted(T): out.append((nu,)+e+(float(T[e]),))
with open(sys.argv[2],"w") as g:
    g.write(f"{len(out)}\n"); 
    for o in out: g.write("%d %d %d %d %.17g\n"%o)
print(len(out))
