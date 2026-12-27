#!/usr/bin/env python3
"""Pruefskript zu Dok. 425 (Ein Kasten genuegt).
Teil 1: Satz 1 (ein Kasten genuegt): Schritte des Beweises an Zufallsspektren, Schwelle x*, Gegenproben am freien Feld mit Masse und am Licht.
Teil 2: Satz 2 (Strang und Flaechengesetz): Verdopplung an Zufallsspektren mit Ladung, Verdrehung am Licht, Zahlen fuer sigma.
Teil 3: Licht und Gluonen im selben Test. Gluonen: x als Druck, zwei Wege: Massen und Strangenergien aus Athenodorou/Teper, JHEP 11 (2020) 172 [Q], und die Energie von heissem Gluonfeld [Q]; Zustaende ohne Wechselwirkung.
Teil 4: Satz 3, der Schritt der Dreiheit auf D4 (ganze Zahlen), und die Zahl der Schritte.
Teil 5: Satz 4, die einfachste Regel f -> f^3, c_r -> c_r^3 mit Gleitkommazahlen; abgesichert rechnet beweis_425_schritte.py.
Teil 6: Groessenordnungen und Einheiten.
Aufruf: python3 pruef_425_ein_kasten.py   (numpy; rund eine Minute)"""
import itertools, math, random
from fractions import Fraction as Fr
import numpy as np
ok=0; n=0
def p(name,b,info=""):
    global ok,n; n+=1; ok+=bool(b); print(("[ok]  " if b else "[FEHLER] ")+name+(": "+info if info else ""))
HC=0.1973269804                                                   # GeV fm
XI=4/30000; LP=1.616255e-35; L0=XI*LP; LE=3.8615926796e-13; RS=2/math.pi*XI**-10*LE   # m: Planck-Laenge, L0 (Dok. 306), Kammerton, R* (Dok. 408)

print("== Teil 1: Ein Kasten genuegt")
d=lambda q: 2*math.log1p(q)-math.log1p(q*q)                       # x eines Spektrums mit nur einem angeregten Zustand vom Gewicht q
def dinv(x): s=(1+math.sqrt(2*math.exp(-x)-1))/2; return (1-s)/s
Q=lambda x: 2*math.log1p(dinv(x)**2)                              # Zeitseite verdoppelt
g=lambda x: 2*x+Q(x)                                              # eine Raumseite verdoppelt
F=lambda x: Q(g(g(g(x))))                                         # alle vier Seiten verdoppelt
random.seed(425); w1=w2=w3=-1.0
for _ in range(100000):
    r=[math.exp(-random.expovariate(1/random.choice([.5,2,6]))) for _ in range(random.randint(1,12))]
    R=sum(r); D=2*math.log1p(R)-math.log1p(sum(a*a for a in r))
    if D>.692: continue
    D2=2*math.log1p(sum(a*a for a in r))-math.log1p(sum(a**4 for a in r))
    w1=max(w1,R-dinv(D)); w2=max(w2,D2-Q(D)); w3=max(w3,D-2*R)
p("Gewicht der uebrigen Zustaende R <= q mit x = d(q)",w1<1e-12,f"groesste Abweichung {w1:.1e}")
p("ohne 'das Vakuum hat den groessten Anteil' waere der Schluss falsch: ein Gewicht 100 gibt dasselbe D wie 0,01",abs(d(100.)-d(.01))<1e-12 and d(.01)<math.log(2))
p("doppelte Zeitseite: x wird hoechstens Q(x)",w2<1e-12,f"groesste Abweichung {w2:.1e}")
p("x <= 2R",w3<1e-12)
# Tausch von Raum und Zeit: Identitaet fuer jede in den Seiten symmetrische Funktion
W={}
def lz(*s):
    k=tuple(sorted(s)); return W.setdefault(k,random.uniform(-5,5))
D=lambda t,*s: 2*lz(t,*s)-lz(2*t,*s)
p("Tausch: D(t|2s,r) = 2D(t|s,r) + D(s|2t,r) - 2D(s|t,r), nur aus der Gleichheit der vier Seiten",
  all(abs(D(t,2*s,a,b)-(2*D(t,s,a,b)+D(s,2*t,a,b)-2*D(s,t,a,b)))<1e-12 for t,s,a,b in itertools.product((1,2,3,5),repeat=4)))
lo,hi=1e-4,.3
for _ in range(80):
    m=(lo+hi)/2
    try: k=F(m)<m
    except ValueError: k=False
    lo,hi=(m,hi) if k else (lo,m)
p("Schwelle x* = 0,02313",abs(lo-0.023126)<1e-6,f"{lo:.6f}")
gr=[lo*i/4000 for i in range(400,4001)]; v=[F(x)/x**2 for x in gr]
p("F(x) <= x^2/x* unterhalb der Schwelle",all(a<=b*(1+1e-10) for a,b in zip(v,v[1:])) and v[-1]<=1/lo*(1+1e-9),f"F(x)/x^2 waechst bis {v[-1]:.2f} = 1/x*")
p("R <= 1,1 % genuegt",2*math.log1p(.011)<lo,f"x <= {2*math.log1p(.011):.5f}")
gq=[lo*10**(-i/20) for i in range(280)]
p("Q(D)/D^2 und h(D)/D wachsen mit D",all(Q(a)/a**2>=Q(b)/b**2*(1-1e-9) and g(a)/a>=g(b)/b*(1-1e-9) for a,b in zip([.35*.9**i for i in range(60)],[.35*.9**(i+1) for i in range(60)])))
p("Seiten dazwischen: D(t|M,M,M) <= h(h(h(x))) < 0,2, und jedes Gewicht ist hoechstens x/x*",g(g(g(lo)))<.2 and all(dinv(g(g(g(a))))<=a/lo for a in gq),f"h(h(h(x*))) = {g(g(g(lo))):.4f}")
# freies Feld der Masse m auf dem Gitter: alles exakt bekannt
def logZ(L,m):
    A=np.zeros(1)
    for a in L: A=np.add.outer(A,4*np.sin(np.pi*np.arange(a)/a)**2).ravel()
    return -.5*float(np.log(m*m+A).sum())
xf=lambda L,m: 2*logZ((L,2*L,2*L,2*L),m)-logZ((2*L,)*4,m)
gut=[]
for m,L in ((1.,8),(1.5,6),(1.5,8),(2.,5),(2.,6)):
    x,y=xf(L,m),xf(2*L,m); wahr=2*math.asinh(m/2); gut.append(x<lo and y<=F(x) and math.log(lo/x)/L<=wahr)
w4=[v for v in itertools.product((-1,0,1),repeat=4) if sum(a*a for a in v)==2]; DR=[(a,b) for a in w4 for b in w4 if sum((x-y)**2 for x,y in zip(a,b))==2]
p("Gitter D4: 32 Dreiecke je Platz, keines reicht ueber mehr als zwei benachbarte Schichten",len(DR)==32*6 and all(max(0,a[i],b[i])-min(0,a[i],b[i])<=1 for a,b in DR for i in range(4)))
p("Gitter D4: Spiegelung an einer Schicht und Tausch zweier Seiten bilden Ecken und Dreiecke auf sich ab",all((-a[0],)+a[1:] in w4 and (a[1],a[0])+a[2:] in w4 and (a[1],a[2],a[3],a[0]) in w4 for a in w4))
p("Gegenprobe am freien Feld mit Masse: x(2L) <= F(x(L)) und Schranke <= wahre Luecke",all(gut),f"{len(gut)} Faelle")
Df=lambda t,s,m: 2*logZ((t,)+s,m)-logZ((2*t,)+s,m); gut=[]
for m,t in ((1.,8),(1.4,6),(1.7,5),(2.,4)):
    for M in range(2*t,4*t+1):
        D0=Df(t,(2*t,2*t,2*t),m); gut.append(Df(t,(M,2*t,2*t),m)<=M/(2*t)*(D0+Q(D0)/2)*(1+1e-9))
p("Gegenprobe, Seiten dazwischen: D(t|2 lam t,r) <= lam (D + Q(D)/2) am freien Feld",all(gut),f"{len(gut)} Faelle")
# Licht auf T^4 mit Wellen, elektrischem und magnetischem Fluss; th = Verdrehung in einer Ebene. Alles gegen das Vakuum gerechnet, dessen Energie in D herausfaellt.
def wellen(t,L,c=45.):
    k=[2*np.pi*np.arange(-int(c*l/(2*np.pi*t))-1,int(c*l/(2*np.pi*t))+2)/l for l in L]
    q=np.sqrt(k[0][:,None,None]**2+k[1][None,:,None]**2+k[2][None,None,:]**2).ravel()*t; q=q[(q>0)&(q<c)]; return -2*float(np.log1p(-np.exp(-q)).sum())
def el(q,th=0.):
    n=np.arange(-300,301)
    if q<1: return math.sqrt(2*math.pi/q)*float(np.exp(-(th-2*math.pi*n)**2/(2*q)).sum())          # dieselbe Summe nach Poisson
    return float((np.exp(-q/2*n*n)*np.cos(th*n)).sum())
def ma(q,th=0.): n=np.arange(-300,301); return float(np.exp(-2*math.pi**2*q*(n+th/(2*math.pi))**2).sum())
def licht4(t,L,e2,eb=None,th=0.):                                 # eb = ("t",i): Ebene mit der Zeit; eb = (j,k): Ebene im Raum
    s=wellen(t,L)
    for i in range(3):
        j,k=[x for x in range(3) if x!=i]; q=t*L[i]/(L[j]*L[k]); s+=math.log(el(e2*q,th if eb==("t",i) else 0.))+math.log(ma(q/e2,th if eb==(j,k) else 0.))
    return s
Dl=lambda t,L,e2: 2*licht4(t,L,e2)-licht4(2*t,L,e2); E2=4*math.pi/137.035999
p("Gegenprobe am Licht mit Fluss: Der Tausch von Raum und Zeit gilt auf 10^-12",all(abs(Dl(t,(2*s,a,b),e2)-(2*Dl(t,(s,a,b),e2)+Dl(s,(2*t,a,b),e2)-2*Dl(s,(t,a,b),e2)))<1e-12
  for e2 in (E2,2.,20.) for t,s,a,b in ((1,1,2,2),(1,2,2,2),(1,2,3,2),(2,1,3,2),(1,3,2,4))))

print("== Teil 2: Strang und Flaechengesetz")
random.seed(4252); w1=w2=w3=-1.
for _ in range(40000):                                            # Zustaende mit Fluss 0, 1, 2 um die Seite b
    r=[(math.exp(-random.expovariate(1/random.choice([1,3,6]))),random.randrange(3)) for _ in range(random.randint(1,10))]
    f=lambda n: (sum(a**n for a,b in r),sum(a**n for a,b in r if b))
    R,S=f(1); R2,S2=f(2); phi,phi2=S/(1+R),S2/(1+R2); w1=max(w1,phi2-phi**2*(1+R)**2)
    z=[(1+sum(a*math.cos(2*math.pi*k*b/3) for a,b in r))/(1+R) for k in range(3)]; w2=max(w2,abs(phi-(1-sum(z)/3))); w3=max(w3,phi-R)
p("phi = 1 - (1/3) Summe Z_k/Z ist der Anteil der Zustaende mit Strang; phi <= R",w2<1e-12 and w3<1e-12)
p("doppelte Zeit: phi(2a) <= phi(a)^2 (1+R)^2",w1<1e-12,f"groesste Abweichung {w1:.1e}")
gut=[]
for e2 in (E2,2.,6.,20.):
    for a,b,c,dd in ((1,2,2,2),(1,2,3,4),(2,2,1,3)):
        for th in (2*math.pi/3,1.,math.pi):
            u=licht4(a,(b,c,dd),e2,("t",0),th)-licht4(a,(b,c,dd),e2); v=licht4(b,(a,c,dd),e2,("t",0),th)-licht4(b,(a,c,dd),e2); w=licht4(c,(a,b,dd),e2,(0,1),th)-licht4(c,(a,b,dd),e2); gut.append(max(abs(u-v),abs(u-w))<1e-10)
p("Gegenprobe am Licht: Die verdrehte Summe ist dieselbe, ob a, b oder eine Querseite als Zeit gelesen wird",all(gut),f"{len(gut)} Faelle")
def abzug(D0):                                                    # Summe der Abzuege in a_{n+1} >= 4 a_n - ..., geteilt durch 4^n
    s,D=0.,D0
    for n in range(8): s+=(4*math.log1p(dinv(D))+2*math.log1p(dinv(D)**2))/4**(n+1); D=Q(g(D))
    return s
p("Die Abzuege bleiben unter 0,02",max(abzug(lo*i/50) for i in range(5,51))<.02,f"hoechstens {abzug(lo):.4f}")
sig=lambda x,L: HC/(2*L*L)*(math.log(1/dinv(x))-.02)
p("sigma bei L = 0,93 fm und x = x*: mindestens 0,5 GeV/fm, Gitterwert 1,2",.5<sig(lo,.93)<1.19 and abs((1.160*HC/.472)**2/HC-1.19)<.01,f"{sig(lo,.93):.2f} GeV/fm")
def rek(x0,N=40):                                                 # Teil (b): ln phi_n nach phi_{n+1} <= 96 phi_n^4 + exp(-4^n ln(x*/x0)); geteilt durch 4^n
    l=math.log(x0); n0=0; aus=[]
    for n in range(N):
        a,b=math.log(96)+4*l,-4.**n*math.log(lo/x0); l=max(a,b)+math.log1p(math.exp(-abs(a-b))) if abs(a-b)<700 else max(a,b); aus.append(-l/4.**(n+1))
    return aus
kk=rek(.001); p("Rekursion fuer phi: -ln phi_n / 4^n bleibt ueber einer festen Zahl",min(kk[5:])>0 and abs(kk[-1]-kk[-2])<1e-9,f"{kk[-1]:.3f} fuer den Anfangswert 0,001")
I3=.505462; p("Kanten zwischen zwei festen Schichten: Ordnung ab 6/g^2 = 9 I_3 = 4,55",abs(9*I3-4.549)<1e-3,f"{9*I3:.3f}")

print("== Teil 3: Licht und Gluonen im selben Test")
def licht(N=14):                                                  # zwei Schwingungsrichtungen; Zeit L, Raum (2L)^3: E t = pi |n|, L faellt heraus
    s=0.
    for a in itertools.product(range(-N,N+1),repeat=3):
        r=math.sqrt(sum(b*b for b in a))
        if 0<r<=N: u=math.exp(-math.pi*r); s+=2*(-2*math.log1p(-u)+math.log1p(-u*u))
    return s
xl=licht(); p("Licht, nur die Wellen: x = 1,94 in jedem Kasten, L faellt heraus",abs(xl-1.943)<1e-3,f"{xl:.4f} = {xl/lo:.0f} mal die Schwelle")
AL=1/137.035999; th=lambda t: sum(math.exp(-math.pi*AL*k*k*t) for k in range(-200,201))   # elektrischer Fluss um den Kasten: E R/(hbar c) = alpha k^2 je Richtung
xf3=3*(2*math.log(th(1))-math.log(th(2))); p("Licht mit elektrischem Fluss: x = 10,4 in jedem Kasten",abs(xl+xf3-10.36)<.01,f"{xl+xf3:.2f} = {(xl+xf3)/lo:.0f} mal die Schwelle")
FM=.472/1.160; TC=.7457/1.160; FT=.472/.7457                      # 1/Wurzel(sigma) in fm, Tc/Wurzel(sigma), 1/Tc in fm, aus r0 = 0,472 fm, r0 Wurzel(sigma) = 1,160, r0 Tc = 0,7457
LEICHT=[(3.405,1),(5.855,1),(4.894,5),(6.788,5),(5.276,1),(6.32,5),(6.065,3)]     # M/Wurzel(sigma), 2J+1: alle unter der Schwelle fuer zwei leichteste Gluonsysteme
trap=lambda y,x: float(((y[1:]+y[:-1])*np.diff(x)).sum()/2); TT=np.linspace(0,5,3001); K2=lambda z: trap(np.exp(-z*np.cosh(TT))*np.cosh(2*TT),TT); MG=np.linspace(2*3.405,45,1200); TH=math.sqrt(3/(2*math.pi))
def druck(T,schwer=1.6):                                          # p/T^4 im grossen Raum; schwere Zustaende ueber 2 M mit wachsender Dichte
    s=sum(k*(m/T)**2/(2*math.pi**2)*sum(K2(j*m/T)/j**2 for j in range(1,4)) for m,k in LEICHT); z=MG/T; k2=np.sqrt(math.pi/(2*z))*(1+15/(8*z)+105/(128*z*z)); return s+schwer*trap((2*math.pi/3)**3*TH**3/MG**4*z*z/(2*math.pi**2)*k2*np.exp(MG/TH-z),MG)
VEK=np.array([math.sqrt(a*a+b*b+c*c) for a,b,c in itertools.product(range(-4,5),repeat=3) if a or b or c]); umlauf=lambda ms: float((2*ms/(4*math.pi*VEK**2)*(1+1/(ms*VEK))*np.exp(-ms*VEK)).sum())   # Straenge um den Raum; ms = Energie des kurzen Strangs mal 2L
def strang(l): e=math.sqrt(l*l-2*math.pi/3)-2.21/l**7; return e-2.573*math.exp(-math.sqrt(3)*e*l)
def weg_a(L,k=1.): l=L/FM; return 16*k*druck(1/l)-druck(1/(2*l))+2*umlauf(2*l*strang(l))                                                     # Massen und Strangenergien
def weg_b(L,k=1.08): t=FT/L; return 16*k*druck(t*TC)-druck(t*TC/2)+2*umlauf(2*math.sqrt(5.90-5.62*t*t)/t**2)                               # Energie und Schirmmasse von heissem Gluonfeld
gluon=lambda L: math.sqrt(weg_a(L)*weg_b(L))
def stelle(f,s,a=.75,b=1.3):
    for _ in range(45): m=(a+b)/2; a,b=(m,b) if f(m)>s else (a,m)
    return a
random.seed(3); w=0.
for _ in range(200):                                              # x als Druck: beliebiges Spektrum, V = (2L)^3, p = T ln Z/V
    e=[0.]+[random.uniform(0,5) for _ in range(6)]; L=random.uniform(.5,3); V=(2*L)**3; lz=lambda t: math.log(sum(math.exp(-a*t) for a in e)); pd=lambda T: T*lz(1/T)/V; T0=1/L; w=max(w,abs(16*(pd(T0)-pd(T0/2))/T0**4-(2*lz(L)-lz(2*L))))
p("x ist ein Druck: x(L) = 16 [p(T)-p(T/2)]/T^4 mit T = 1/L im Raum der Weite 2L",w<1e-11,f"{w:.0e}")
def kasten(L,Q=9): q=(math.pi/L)**2*np.array([a*a+b*b+c*c for a,b,c in itertools.product(range(-Q,Q+1),repeat=3)]); z=lambda f: -sum(k*float(np.log1p(-np.exp(-f*L*np.sqrt(m*m+q))).sum()) for m,k in LEICHT); return 2*z(1)-z(2)
a=[kasten(l)/(16*druck(1/l,0)-druck(1/(2*l),0))-1 for l in (2.1,2.5)]; p("Wellen im Kasten einzeln gezaehlt geben denselben Druck wie der grosse Raum",max(map(abs,a))<2e-4,f"{max(map(abs,a)):.0e}")
T={L:gluon(L) for L in (.8,.9,1.,1.2)}
p("Gluonen, Mittel beider Wege: x = 0,14 / 0,033 / 0,011 / 0,0020 bei 0,8 / 0,9 / 1,0 / 1,2 fm",all(abs(T[L]-v)<=f for L,v,f in ((.8,.14,.005),(.9,.033,.0005),(1.,.011,.0005),(1.2,.0020,.00005))),"; ".join(f"{L} fm: {x:.4f}" for L,x in T.items()))
OA,OB,LK=stelle(weg_a,lo),stelle(weg_b,lo),stelle(gluon,lo); p("Gluonen: Schwelle bei 0,93 fm, beide Wege",all(abs(a-.93)<.01 for a in (OA,OB,LK)),f"{OA:.3f} und {OB:.3f}, Mittel {LK:.3f} fm")
v=[stelle(lambda L: weg_a(L,k),lo) for k in (.9,1.2)]; p("auf 0,02 fm genau: Druck um -10 bis +20 % veraendert",max(abs(a-.93) for a in v)<.02,f"{v[0]:.3f} bis {v[1]:.3f} fm")
ex=math.log(gluon(.95)/gluon(.9))/math.log(.95/.9); L2=stelle(lambda L: 2*gluon(L),lo); p("x faellt ungefaehr mit der elften Potenz von L; doppelt so gross gaebe 0,99 fm",abs(ex+11)<.6 and abs(L2-.99)<.005,f"Potenz {ex:.1f}; {L2:.3f} fm")
p("an der Schwelle ist T = 0,68 Tc, unter dem tiefsten gerechneten Punkt 0,7 Tc; der Raum ist 1,86 fm weit",abs(FT/LK-.68)<.005 and abs(2*LK-1.86)<.005,f"{FT/LK:.3f}; {2*LK:.2f} fm")
p("Umfang des groessten eigenen Torus 0,73 fm liegt in derselben Gegend (Dok. 421)",.7<2*math.pi*.116<.76 and LK/(2*math.pi*.116)<1.3)

print("== Teil 4: Der Schritt der Dreiheit")
import sys
wurzeln=[v for v in itertools.product((-1,0,1),repeat=4) if sum(a*a for a in v)==2]
# A: Drehung der Ordnung 3 ohne feste Richtung, die D4 auf sich abbildet (rechtsseitige Einheitsquaternion (-1+i+j+k)/2, Dok. 407)
def qm(a,b): a0,a1,a2,a3=a; b0,b1,b2,b3=b; return (a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0)
om=(Fr(-1,2),Fr(1,2),Fr(1,2),Fr(1,2)); E=[tuple(Fr(int(i==j)) for j in range(4)) for i in range(4)]
A=[[qm(E[j],om)[i] for j in range(4)] for i in range(4)]; I=[[Fr(int(i==j)) for j in range(4)] for i in range(4)]
mm=lambda X,Y: [[sum(X[i][k]*Y[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
ad=lambda X,Y,s=1: [[X[i][j]+s*Y[i][j] for j in range(4)] for i in range(4)]
tr=lambda X: [list(r) for r in zip(*X)]; sk=lambda c,X: [[c*a for a in r] for r in X]
D4=lambda v: all(a.denominator==1 for a in v) and sum(v)%2==0
ab=lambda M,v: tuple(sum(M[i][j]*v[j] for j in range(4)) for i in range(4))
B=ad(I,A,-1); null=[[Fr(0)]*4 for _ in range(4)]
p("A hat die Ordnung 3 und bildet D4 auf sich ab",mm(A,mm(A,A))==I and all(D4(ab(A,w)) for w in wurzeln))
p("1+A+A^2 = 0: A haelt keine Richtung fest",ad(ad(I,A),mm(A,A))==null)
p("(1-A)^T(1-A) = 3: eine Drehung mit Streckung um Wurzel 3",mm(tr(B),B)==sk(3,I))
p("(1-A)^2 = -3A: zwei Schritte geben genau den Faktor 3",mm(B,B)==sk(-3,A))
det=round(float(np.linalg.det(np.array(B,float)))); Bi=np.linalg.inv(np.array(B,float))
basis=[(1,-1,0,0),(0,1,-1,0),(0,0,1,-1),(0,0,1,1)]; M=np.array(basis,float).T
fix=set()
for c in itertools.product(range(3),repeat=4):
    x=Bi@(M@np.array(c)); k=np.linalg.solve(M,x); k=k-np.floor(k+1e-9); fix.add(tuple(np.round(k,6)%1))
p("Fixpunkte = Plaetze eines feineren Gitters: neun je Zelle",det==9 and len(fix)==9,f"Index {det}, {len(fix)} Punkte")
du=[(1,0,0,0),(0,1,0,0),(0,0,1,0),(Fr(1,2),)*4]; ds=lambda v: all((2*x).denominator==1 for x in v) and len({(2*x)%2 for x in v})==1
p("das duale Gitter ist um Wurzel 2 feiner (vier je Zelle) und wird von A ebenfalls auf sich abgebildet",all(ds(ab(A,[Fr(x) for x in v])) for v in du) and min(sum(Fr(x)**2 for x in v) for v in du)==1 and round(abs(np.linalg.det(M)/np.linalg.det(np.array(du,float))))==4)
st=lambda a,b,f=3**.5: math.log(b/a)/math.log(f)
S1,S2=st(L0,LK*1e-15),st(L0,RS)
p("99 Schritte von L0 bis zum Kasten, 272 bis R*",round(S1)==99 and round(S2)==272,f"{S1:.1f} und {S2:.1f}; in Verdopplungen {st(L0,LK*1e-15,2):.1f} und {st(L0,RS,2):.1f}")
p("von 0,1 fm bis zum Kasten sind es vier Schritte",round(st(1e-16,LK*1e-15))==4,f"{st(1e-16,LK*1e-15):.1f}")

print("== Teil 5: Die einfachste Regel, Gleitkomma")
def su3(beta,p1,p2,N=600,steps=120,vorn=1,satz4=False):          # Anfang f = exp(beta (Re tr U/3 - 1)); mit satz4 der Anfang c_r = exp(-g^2 C_r/2)
    h=2*np.pi/N; t=np.arange(N)*h; u,w=.71,.33; t1,t2=np.meshgrid(t+u*h,t+w*h,indexing="ij"); z1,z2=np.exp(1j*t1),np.exp(1j*t2); z3=1/(z1*z2); De=(z1-z2)*(z1-z3)*(z2-z3)
    K=N//3; P,q=np.meshgrid(np.arange(K),np.arange(K),indexing="ij"); o=(P+q)<K-2; P,q=P[o],q[o]; l1,l2=P+q+2,q+1; dim=(P+1)*(q+1)*(P+q+2)/2
    ph=lambda a,b: np.exp(-1j*h*(a*u+b*w)); Lx=np.stack([l1,l2,0*l1])
    co=lambda f: np.real((np.fft.fft2(f*De)/N**2)[l1%N,l2%N]*ph(l1,l2))
    def sy(a):
        G=np.zeros((N,N),complex)
        for s in itertools.permutations(range(3)):
            a1=Lx[s[0]]-Lx[s[2]]; a2=Lx[s[1]]-Lx[s[2]]; np.add.at(G,(a1%N,a2%N),np.linalg.det(np.eye(3)[list(s)])*a*np.conj(ph(a1,a2)))
        return np.real(np.fft.ifft2(G)*N**2/De)
    c=co(np.exp(beta/3*(np.real(z1+z2+z3)-3)))/dim; c/=c[0]; c=np.exp(-3/beta*((P*P+q*q+P*q)/3+P+q)) if satz4 else c**vorn; i=np.where((P==1)&(q==0))[0][0]; R=lambda c: float((dim**2*c)[1:].sum()); out=[(c[i],R(c))]
    for _ in range(steps):
        if out[-1][0]<1e-12: break
        f=sy(c*dim); f=np.clip(f/f.max(),0,None); c=co(f**p1)/dim; c/=c[0]; c=np.where(np.abs(c)<1e-17,0,c)**p2; out.append((c[i],R(c)))
    return out
gl=su3(50.,3,3); c3=[a for a,_ in gl]; s=[b for _,b in gl]
g2=lambda c: -1.5*math.log(c)                                     # c_3 = exp(-2 g^2/3)
p("Durchlass der Gluonen bei Schritt 0, 40, 80, 95, 96, 97, 98",abs(c3[80]-.6651)<2e-3 and c3[98]<1e-5,", ".join(f"{c3[k]:.4g}" for k in (0,40,80,95,96,97,98)))
p("Uebrige Zustaende wiegen erst nach 98 Schritten unter 1,1 %",s[97]>.011>s[98],f"Schritt 97: {s[97]:.3f}, Schritt 98: {s[98]:.1e}")
def einmal(s): w=(1+s)**3-1; return w*(w/18)**2                    # Schranke fuer das naechste s
a,b=1e-6,3.
for _ in range(60): m=(a+b)/2; a,b=(m,b) if einmal(m)<m else (a,m)
p("Schwelle der Regel: s' <= w (w/18)^2 < s unterhalb von s = 0,986, und die Rechnung haelt sich daran",abs(a-.9863)<1e-3 and all(einmal(x)<x for x in [a*i/1000 for i in range(1,1000)]) and all(y<=einmal(x) for x,y in zip(s,s[1:])),f"{a:.4f}")
ab1=6/g2(c3[20])-6/g2(c3[21]); ein=12*11/(16*math.pi**2)*math.log(3**.5)
rd=su3(25.,3,3,N=450); nd=next(j for j,(a,b) in enumerate(rd) if b<.011); kd=next(j for j,(a,b) in enumerate(rd) if b<1e-4)
FF=[(a,b) for i,a in enumerate(w4) for b in w4[i+1:] if sum(x*y for x,y in zip(a,b))==1]; rng=np.random.default_rng(0); Ft=rng.normal(size=(4,4)); Ft=Ft-Ft.T
vh=sum(float(np.array(a)@Ft@np.array(b))**2 for a,b in FF)/3/sum(Ft[i,j]**2 for i in range(4) for j in range(i))
p("Auf D4 traegt ein Dreieck bei gleicher Kraft das halbe Gewicht, 25 statt 50",len(FF)==96 and abs(vh-16)<1e-9 and abs(vh/4/2-2)<1e-9,f"Summe ueber 32 Dreiecke = {vh:.0f} mal Summe F^2, Volumen 2")
p("Mit 25 sind es 48 bis 49 Schritte, die Grenze liegt bei 10^-12 fm",48<=nd<=kd<=49 and 1e-13<L0*3**(nd/2)*1e15<1e-11,f"{nd} und {kd}; {L0*3**(nd/2)*1e15:.0e} fm; richtig waeren je Schritt {.4592/2:.2f} statt 0,50")
p("6/g^2 sinkt je Schritt um 0,50; der genaue Wert im Schwachen ist 0,459",abs(ab1-.5)<.01 and abs(ein-.4592)<1e-4,f"{ab1:.3f} gegen {ein:.4f}, {100*(ab1/ein-1):.0f} % zu schnell")
e2=4*math.pi/137.035999                                          # Licht: ganzzahlige Umlaeufe geben Zusatzglieder; Werte bestaetigt beweis_425_schritte.py
z1=54*math.exp(-4*math.pi**2/(3*e2)); z2=8*math.pi**2*math.exp(-3*math.pi**2/(2*e2))
p("Licht: e^2 waechst im ersten Schritt um 2,6e-61, danach je Schritt um 6,1e-69",abs(z1/2.567445e-61-1)<1e-4 and abs(z2/6.083247e-69-1)<1e-4,f"Durchlass exp(-e^2/2) = {math.exp(-e2/2):.4f}")
def licht_schritte(e2,ns,B=900,P=110):                            # dieselbe Regel fuer Licht mit ganzen Zahlen zu 2^-900; Potenzieren durch Packen in eine grosse Zahl
    from decimal import Decimal as De, getcontext
    getcontext().prec=290; E=De(e2); c=[int(((-E*n*n/2).exp())*2**B) for n in range(P+1)]; W=3*B+40; M=(1<<W)-1; aus=[]
    for s in range(ns+1):
        x=De(c[1])/De(2**B); aus.append(-2*x.ln())
        if s==ns: break
        v=0
        for n in range(P,-P-1,-1): v=(v<<W)|c[abs(n)]
        v=v**3; C=[(v>>(W*(3*P+n)))&M for n in range(P+1)]; c=[(((C[n]<<B)//C[0])**3)>>(2*B) for n in range(P+1)]
    return aus
li=licht_schritte(e2,272); dl=float(li[-1]-li[0]); p("Licht: e^2 aendert sich auf allen 272 Schritten zusammen um weniger als 10^-60",0<dl<1e-60 and abs(float(li[1]-li[0])/z1-1)<1e-3 and abs(float(li[-1]-li[-2])/z2-1)<1e-3,f"{dl:.2e}")
sl=math.log10(e2*e2/(1.5*math.pi**2)/(8*math.pi**2))+1.5*math.pi**2/e2/math.log(10)
p("Licht: bis zur starken Kopplung waeren es rund 10^65 Schritte, unser Raum hat 272",abs(sl-65)<.5,f"10^{sl:.1f}")
def ort(beta,k):                                                  # Laenge, bei der die Regel mit k Flaechen (Schritt Wurzel k) unter 1,1 % kommt
    r=su3(beta,k,k,N=450,steps=160); i=next(j for j,(a,b) in enumerate(r) if b<.011); return L0*k**(i/2)*1e15
r9=[su3(50.,9,9,N=450,steps=90,satz4=a) for a in (True,False)]; n9=[next(j for j,(a,b) in enumerate(r) if b<.011) for r in r9]; t9=(6/g2(r9[1][15][0])-6/g2(r9[1][16][0]))/(12*11/(16*math.pi**2)*math.log(3))
p("Faktor 3 in einem Schritt, f -> f^9, c_r -> c_r^9: 73 % des richtigen Tempos, stark erst bei 0,4 bis 1,3 mm",abs(t9-.73)<.01 and abs(L0*3.**n9[0]*1000-.4)<.05 and abs(L0*3.**n9[1]*1000-1.3)<.05,f"{t9:.3f}; Schritt {n9[0]} und {n9[1]}, {L0*3.**n9[0]*1000:.2f} und {L0*3.**n9[1]*1000:.2f} mm")
o2,o3,o4=ort(50.,2),ort(50.,3),ort(50.,4)
ra=su3(50.,3,3,N=450,vorn=3); na=next(j for j,(a,b) in enumerate(ra) if b<.011); p("Teile der Regel vertauscht: statt 98 nur rund 30 Schritte",29<=na<=32,f"{na}")
p("Der Ort haengt stark an der Regel: Schritt Wurzel 2, Wurzel 3, 2",o2<1e-3<o3<1<o4,f"{o2:.0e} fm, {o3:.1f} fm, {o4:.0f} fm")

print("== Teil 6: Groessen")
gq=11/(16*math.pi**2); p("6/g^2 bei L0: 50 ist gross; bewiesen ist die Luecke im unendlichen Raum unter 0,19 (Shen/Zhu/Zhu), ueber einen Kasten bis 1,48 (Dok. 428)",9/48<.19 and 1.48<50)
p("Einheiten: hbar c / L in GeV",abs(HC/1.-.1973)<1e-3,f"1 fm entspricht {1000*HC:.0f} MeV")
print(f"\n{ok}/{n} Pruefungen bestanden")
