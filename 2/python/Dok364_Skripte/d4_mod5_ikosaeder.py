"""Dok. 364, Abschnitt "Reduktion modulo 5": D4 (Hurwitz-Quaternionen) modulo 5 und das Ikosaeder.
Exakt, nur Ganzzahlen und Brueche. Gleitkomma steht nur in der Ausgabezeile am Ende.
Aufruf: python3 d4_mod5_ikosaeder.py   (n/n, Assertion am Schluss)
"""
from itertools import product
from fractions import Fraction as F
ok=0; n=0
def P(t,b):
    global ok,n; n+=1; ok+=bool(b); print('OK  ' if b else 'FEHL',t)
# --- Hurwitz-Quaternionen: doppelte Koordinaten (a,b,c,d), alle gleich gerade/ungerade
def mul(x,y):
    a,b,c,d=x; e,f,g,h=y
    r=(a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e); assert all(v%2==0 for v in r); return tuple(v//2 for v in r)
U=[tuple(2*s if i==k else 0 for i in range(4)) for k in range(4) for s in(1,-1)]+list(product((1,-1),repeat=4))
P('24 Hurwitz-Einheiten = 24 kuerzeste D4-Vektoren',len(set(U))==24)
P('sie bilden eine Gruppe (2T)',all(mul(x,y) in set(U) for x in U for y in U))
def red(p):  # Isomorphismus H/pH -> M2(F_p): i,j mit i^2=j^2=-1, ij=-ji
    s=next((a,b) for a in range(p) for b in range(p) if (a*a+b*b+1)%p==0); a,b=s; h=pow(2,-1,p)
    I=((a,b),(b,-a)); J=((0,-1),(1,0)); 
    mm=lambda A,B:tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%p for j in range(2)) for i in range(2))
    K=mm(I,J); E=((1,0),(0,1))
    f=lambda x:tuple(tuple(h*sum(x[m]*M[i][j] for m,M in enumerate((E,I,J,K)))%p for j in range(2)) for i in range(2))
    return f,mm
det=lambda A,p:(A[0][0]*A[1][1]-A[0][1]*A[1][0])%p
def SL(p): return [((a,b),(c,d)) for a,b,c,d in product(range(p),repeat=4) if (a*d-b*c)%p==1]
f,mm=red(5)
Z=[tuple(2*v for v in q) for q in product(range(5),repeat=4)]
P('D4 modulo 5 hat 5^4 = 625 Punkte = alle 2x2-Matrizen ueber F5',len({f(q) for q in Z})==625)
P('Abbildung ist multiplikativ (auf den 24 Einheiten)',all(f(mul(x,y))==mm(f(x),f(y)) for x in U for y in U))
S5=set(SL(5)); B={f(u) for u in U}
P('|SL(2,5)| = 120 = binaeres Ikosaeder',len(S5)==120)
P('24 D4-Einheiten liegen verschieden darin, Index 5',len(B)==24 and B<=S5 and 120//24==5)
# --- echtes Ikosaeder: Ikosianen ueber Z[phi], phi -> 3 mod sqrt5
def par(p): return sum(1 for i in range(4) for j in range(i) if p[j]>p[i])%2==0
from itertools import permutations
# Eintraege als (x,y) fuer (x+y*phi)/2
ic=[tuple((u[i],0) for i in range(4)) for u in U]
base=[(0,0),(1,0),(0,1),(-1,1)]   # 0, 1, phi, 1/phi=phi-1
for p in permutations(range(4)):
    if not par(p): continue
    for s in product((1,-1),repeat=3):
        v=[(0,0)]+[(s[k]*base[k+1][0],s[k]*base[k+1][1]) for k in range(3)]; ic.append(tuple(v[p[i]] for i in range(4)))
ic=list(set(ic)); P('120 Ikosianen',len(ic)==120)
P('phi -> 3 loest x^2=x+1 mod 5, und zwar doppelt (beide Wurzeln gleich)',[x for x in range(5) if (x*x-x-1)%5==0]==[3] and (2*3-1)%5==0)
R={f(tuple((x+3*y) for x,y in q)) for q in ic}
P('Ikosaeder (120) modulo sqrt5 = SL(2,5), eins zu eins',R==S5)
P('D4-Einheiten sind Teil des Ikosaeders',set(tuple((u[i],0) for i in range(4)) for u in U)<=set(ic))
# --- Spur-null-Teil: 5^3 Punkte, A5 wirkt durch Konjugation
sl=[A for A in product(range(5),repeat=3)]; mat=lambda v:((v[0],v[1]),(v[2],(-v[0])%5)); P('Spur null: 5^3 = 125 Punkte',len(sl)==125)
inv=lambda A:((A[1][1],(-A[0][1])%5),((-A[1][0])%5,A[0][0]))
def act(g): 
    gi=inv(g); r=[]
    for e in((1,0,0),(0,1,0),(0,0,1)): M=mm(mm(g,mat(e)),gi); r.append((M[0][0],M[0][1],M[1][0]))
    return tuple(r)
A5={act(g) for g in S5}; P('wirkende Gruppe hat 60 Elemente (A5)',len(A5)==60)
P('60*5^3 = 12*5^4 = 7500 = 1/xi = (3/4)*10^4',60*125==12*625==7500==F(3,4)*10**4)
# irreduzibel: keine invarianten Teilraeume (Bahnen der 124 Vektoren spannen alles auf)
ap=lambda M,v:tuple(sum(M[i][k]*v[i] for i in range(3))%5 for k in range(3))
def rang(vs):
    vs=[list(v) for v in vs]; r=0
    for c in range(3):
        p=next((i for i in range(r,len(vs)) if vs[i][c]%5),None)
        if p is None: continue
        vs[r],vs[p]=vs[p],vs[r]; iv=pow(vs[r][c],-1,5); vs[r]=[x*iv%5 for x in vs[r]]
        for i in range(len(vs)):
            if i!=r: vs[i]=[(x-vs[i][c]*y)%5 for x,y in zip(vs[i],vs[r])]
        r+=1
    return r
P('der 5^3-Raum ist unteilbar unter A5',all(rang([ap(M,v) for M in A5])==3 for v in sl if any(v)))
# --- warum gerade 5: Ordnung p(p^2-1) gegen endliche Drehgruppen
def invol(p): return sum(1 for A in SL(p) if mm_(A,A,p)==((1,0),(0,1)) and A!=((1,0),(0,1)))
mm_=lambda A,B,p:tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%p for j in range(2)) for i in range(2))
f3,_=red(3); P('p=3: die 24 D4-Einheiten sind schon ganz SL(2,3), Index 1',{f3(u) for u in U}==set(SL(3)))
P('p=2: SL(2,2) hat 3 Involutionen, keine Quaternionengruppe',invol(2)==3)
P('p=7,11,13: Ordnung 336,1320,2184 > 120, vollkommen -> keine Drehgruppe [Klassifikation, E]',all(p*(p*p-1)>120 for p in(7,11,13)))
# --- Z3 der Familien: Ebene 5^2, Ordnung 75, Index 100
z3=[M for M in A5 if M!=((1,0,0),(0,1,0),(0,0,1)) and all(ap(M,ap(M,ap(M,v)))==v for v in((1,0,0),(0,1,0),(0,0,1)))]
P('20 Dreierdrehungen = 10 Achsen',len(z3)==20)
M=z3[0]; fix=[v for v in sl if ap(M,v)==v]; bew={tuple((a-b)%5 for a,b in zip(ap(M,v),v)) for v in sl}
P('Z3 laesst eine Achse (5 Punkte) fest und dreht eine Ebene (25 Punkte)',len(fix)==5 and len(bew)==25 and set(fix)&bew=={(0,0,0)})
P('5^2*3 = 75 und 7500/75 = 100: K_frak = 74/75 = 1-100 xi',7500//75==100 and 1-100*F(1,7500)==F(74,75))
# --- Leptonleiter nur aus 12 und 5
P('r_mu/r_e = 12/5',F(16,5)/F(4,3)==F(12,5)); P('r_tau/r_mu = 5^3/12^2',F(25,9)/F(16,5)==F(125,144))
P('(m_mu/m_e)^2 = 12^3*5^2 = 43200',F(12,5)**2*7500==12**3*25==43200)
P('(m_tau/m_mu)^3 = 5^13/12^5',F(125,144)**3*7500==F(5**13,12**5))
# --- Fuenf und Drei tauschen ihre Rolle: bei 5 ist die Fuenferdrehung unipotent, die Dreierdrehung eine Phase
ordn=lambda A,m=1,B=None:next(k for k in range(1,99) if pot(A,k)==((1,0),(0,1)))
def pot(A,k):
    R_=((1,0),(0,1))
    for _ in range(k): R_=mm(R_,A)
    return R_
P('Ordnung 5 in SL(2,5): Spur 2, also (x-1)^2, keine Phase',all((A[0][0]+A[1][1])%5==2 for A in S5 if ordn(A)==5))
P('Ordnung 3 in SL(2,5): x^2+x+1 ohne Nullstelle in F5, Phase in GF(25)',all((A[0][0]+A[1][1])%5==4 for A in S5 if ordn(A)==3) and not[x for x in range(5) if (x*x+x+1)%5==0] and 24%3==0)
# --- Gewichte aus Dok. 293 an der Stelle sqrt5 (phi -> 3)
q=lambda z,k:z*pow(k,-1,5)%5
P('(5-3phi)/9 und (2+3phi)/9 fallen zusammen, 2/9 ist rational',(q(2,9),q(5-9,9),q(2+9,9))==(3,4,4))
print(f'{ok}/{n}'); assert ok==n
print('m_mu/m_e',(12**3*25)**.5,' m_tau/m_mu',(5**13/12**5)**(1/3))
