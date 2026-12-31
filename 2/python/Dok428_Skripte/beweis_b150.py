# Dok. 428, Satz 3, Schritt 13: von 6/g^2 = 1,48 bis 1,50. Rechnet mit Bruechen, ausser wo auf beweis_fv.c und beweis_ecken.py verwiesen ist.
# Aufruf: python3 beweis_b150.py   (rund 30 Sekunden, braucht numpy und gcc; nicht mit -O starten)
import json, os, subprocess, sys, tempfile
from fractions import Fraction as Q
from math import factorial
if not __debug__: raise SystemExit("ohne -O starten")
HIER=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HIER)
beta=Q("1.5"); F,V4,V3=Q(".163"),Q("8.95"),Q("4.2"); m=1+8*F
def exp_auf(x,n=26): assert 0<=x<=2; return sum(x**j/factorial(j) for j in range(n))+x**n/factorial(n)/(1-x/(n+1))
def ln1_auf(x): assert 0<=x<1; return x-x*x/2+x**3/3                      # ln(1+x), nach positivem Glied abgebrochen
# (a) F und V bei 1,50 und fuer drei Flaechen bei 1,125
with tempfile.TemporaryDirectory() as t:
    for k in ("26","36","44"): subprocess.run([sys.executable,os.path.join(HIER,"beweis_koeff.py"),k,f"k{k}.txt"],cwd=t,check=True,stdout=subprocess.DEVNULL)
    subprocess.run(["gcc","-O3","-march=native","-ffp-contract=off","-o","fv",os.path.join(HIER,"beweis_fv.c"),"-lm"],cwd=t,check=True)
    for a in (("1.50","0.163","8.95"),("1.125","0.11","4.2")):
        r=subprocess.run(["./fv",*a],cwd=t,capture_output=True,text=True).stdout.strip().split("\n")[-1]; assert r.startswith("BEWIESEN"),r; print(r.split(",")[0])
# (b) Rand einer Flaeche: a_r und t_r sind die Koeffizienten von f und chi_8 f; Tensorprodukte mit 3+3quer
def koeff(start,N=32):
    v={start:1}; aus={}; s=Q(1)
    for k in range(N):
        n={}
        for (p,q),c in v.items():
            aus[p,q]=aus.get((p,q),0)+s*c
            for z in ((p+1,q),(p-1,q+1),(p,q-1),(p,q+1),(p+1,q-1),(p-1,q)):
                if min(z)>=0: n[z]=n.get(z,0)+c
        s*=beta/(6*(k+1)); v=n
    return aus,8*beta**N/factorial(N)/(1-beta/(N+1))
a,eps=koeff((0,0)); t,_=koeff((1,1)); c=Q(".29"); g=Q(".020")
assert t[0,0]+eps<Q(".0777") and a[0,0]>=1
for p,q,d,s in ((1,0,3,2),(2,0,6,2),(1,1,8,1)): assert max(t[p,q]+eps,c*(a[p,q]+eps))/(s*d*d)<g
assert 8*exp_auf(beta)<36 and max(Q(36,2*10**3),Q(36,27**3))<g              # alle uebrigen: Dimension >= 10 (Paare) oder >= 27
rand=Q(".0777")-c+(V3-1)**2*g; assert rand<0; print("(b) Rand einer Flaeche: hoechstens",float(1+c),"; Abstand",float(rand))
# (c) Uebertragung der Zaehlung bei 1,48
d=json.load(open(os.path.join(HIER,"beweis_b148.json")),parse_float=Q); u0,u=d["e_oben"],Q(".0934423"); alt=d["w"][3:]; neu=[Q(x) for x in ("2.739","14.383","63.506","408.67")]; rho,om=Q(".0074"),Q("8.01")
from beweis_ecken import ecken
e=ecken(beta,8*F/9,V4)                                                      # dort steht m = 1 + 9F; 8F/9 gibt m = 1 + 8F
assert Q(e["u_oben"])<=u and all(Q(float(x))<=y for x,y in zip(e["w"][3:],neu)) and Q(float(e["rho"]))<=rho and Q(float(e["om"][4,2]))<=om and abs(e["m"]-m)<1e-14
g0,ku,ko,k5=d["alle_auf"]-1,d["kreise_ab"]-1,d["kreise_auf"]-1,d["kreise_h_auf"]-1; h=d["h"]; tau=u/u0
assert 1<tau<1+h and all((w/v)**2*tau**(n-2)<=1 for n,w,v in zip(range(3,7),neu,alt))
lo=ku*tau**4; hi=ko+(k5-ko)*(tau-1)/h; X=(k5-lo)/(64*((1+h)/tau-1))
S1=384*u**4*(1+c)+2*(1+8*F*F)*(hi-192*u**4)+rho*hi; S2=m*tau**64*(g0-ku); S3=32*om*m*m*X*X; T=exp_auf(S1+S2+S3)-1
print("(c) S <= %.6f + %.6f + %.6f, Spur A <= %.6f, x(2) <= %.6f"%(S1,S2,S3,T,2*ln1_auf(T*T))); assert 2*ln1_auf(T*T)<Q(".0213")
# (d) Dreiheit: 27 Bloecke, 96 gerade Linien in sechs davon
W=96*u**4*(1+8*F*F); assert S1>=W; R=(T-W+W/6)**2+5*(W/6)**2; x=2*ln1_auf(R)
print("(d) W = %.6f, R(2) <= %.6f, x(2) <= %.6f"%(W,R,x)); assert R<Q(".00922") and x<Q(".0184") and beta*u<1 and x*exp_auf(Q(".226"))<Q(".0231")
print("BEWIESEN: x(2) < 0,0184 < 0,0231 fuer 0 <= 6/g^2 <= 1,50; Luecke mindestens 0,113 hbar c je Gitterabstand")
