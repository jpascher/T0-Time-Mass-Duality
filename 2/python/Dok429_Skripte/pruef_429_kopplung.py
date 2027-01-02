# pruef_429_kopplung.py -- Dok. 429: die Massenformel der Leptonen als drei reihum gekoppelte Schwingkreise.
# Was an der Phase zaehlt, welche Kopplung noetig ist, das Bild der Drehung um die Raumdiagonale und verworfene Wege
# zum Winkel 2/9. numpy; Laufzeit Sekunden.
import numpy as np
from math import *
ok=n_=0
def p(t,b):
    global ok,n_; n_+=1; ok+=bool(b); print('ok  ' if b else 'FEHL',t)
T=2/9; EXP=206.7682827; r=np.random.default_rng(1)
def K(ph,g=2**-.5):                    # ph: Phasen der drei Schritte 0->p, p->-p, -p->0
    A=np.zeros((3,3),complex)
    for j in range(3): A[(j+1)%3,j]=g*np.exp(1j*ph[j])
    return np.eye(3)+A+A.conj().T
def v(ph): e=np.sort(np.linalg.eigvalsh(K(ph))**2); return e[1]/e[0],e[2]/e[0]
q=lambda t:v([t]*3)
F=np.sort([(1+sqrt(2)*cos(T+2*pi*k/3))**2 for k in range(3)])
p(f'Eigenwerte = Massenformel: {q(T)[0]:.4f}, {q(T)[1]:.2f}',np.allclose(q(T),(F[1]/F[0],F[2]/F[0])))
a=r.normal(size=(50,2)); p('nur die Summe der drei Phasen zaehlt',all(np.allclose(v([x,y,3*T-x-y]),q(T),rtol=1e-9) for x,y in a))
p('gewoehnliche Kopplung (Phase 0 oder 180 Grad): zwei Werte gleich',abs(q(0)[0]-1)<1e-9 and abs(q(pi)[1]/q(pi)[0]-1)<1e-9)
E=r.normal(size=(50,3)); p('Energieunterschiede dreier Zustaende heben sich auf: Winkel 0',all(np.allclose(v([e[1]-e[0],e[2]-e[1],e[0]-e[2]]),q(0),rtol=1e-9) for e in E))
lo,hi=.2215,.2235
for _ in range(80): mi=(lo+hi)/2; lo,hi=(mi,hi) if q(mi)[0]<EXP else (lo,mi)
p(f'aus m_mu/m_e mit Wurzel 2: theta = {lo:.9f}, neben 2/9 um {lo/T-1:.1e}',abs(lo/T-1)<1e-6)
p(f'Dauer zufaellig (exponentiell) verteilt: atan(2/9), {q(atan(T))[0]:.1f}',abs(q(atan(T))[0]-170.66)<.01)
p(f'Hauptschwingung mitgezaehlt: 1 + 2/9, {q(11/9)[0]:.1f}',abs(q(11/9)[0]-14.27)<.01)
# Bild: Pfeil der Massenwurzeln
n=np.ones(3)/sqrt(3); N=np.array([[0,-n[2],n[1]],[n[2],0,-n[0]],[-n[1],n[0],0]]); R=lambda t:np.eye(3)+sin(t)*N+(1-cos(t))*N@N
u=np.array([1+sqrt(2)*cos(2*pi*k/3) for k in range(3)]); w=R(T)@u
p('Pfeil steht 45 Grad zur Raumdiagonale, vor und nach der Drehung',all(abs(degrees(acos(x@n/np.linalg.norm(x)))-45)<1e-9 for x in(u,w)))
p('Drehung um 2/9 gibt die Massenformel',np.allclose(np.sort(w**2),F))
x,y=r.normal(size=(2,3)); p('gerichteter Anteil = (1,1,1).(u x du/dt), wie bei der Corioliskraft',abs(sum(x[j]*y[(j+1)%3]-x[(j+1)%3]*y[j] for j in range(3))-np.cross(x,y).sum())<1e-12)
# Wege, die das Vorzeichen haetten, aber nicht den Wert
k=np.arange(0,8000); J=.5*(np.exp(-.005*(k+1/3)).sum()-np.exp(-.005*(k+2/3)).sum())
p(f'Drehimpuls der verdrehten Saite um die Diagonale je Laufrichtung {J:.5f} = 1/6: {q(1/6)[0]:.1f}',abs(J-1/6)<1e-4 and abs(q(1/6)[0]-25.84)<.01)
p(f'Impuls laengs der Saite je Laufrichtung 1/9: {q(1/9)[0]:.1f}',abs(q(1/9)[0]-7.19)<.01)
p(f'Schraube, 120 Grad je Umlauf, also 1/3 je Bogenmass: {q(1/3)[0]:.0f}',abs(q(1/3)[0]-112.99)<.01)
# Laufzeit d zwischen den Kreisen
def leitung(d,k,Y=.3):                 # Kreise mit L = C = 1, verlustfreie Leitungen, Umlaufform k: Nullstellen
    w=np.linspace(.05,3,60001); f=(w-1/w)*np.sin(w*d)-2*Y*np.cos(w*d)+2*Y*cos(2*pi*k/3); i=np.where(f[1:]*f[:-1]<0)[0]; return w[i]-f[i]*(w[1]-w[0])/(f[i+1]-f[i])
p('Leitungen mit Laufzeit: Umlaufformen 1 und 2 gleich hoch, also zwei gleiche Werte',all(np.allclose(leitung(d,1),leitung(d,2)) for d in(.3,1.,2.5)))
def eigen(e):                          # Phase (2/9) lam^e: gemeinsame Laufzeit, Frequenz der Generation wie Wurzel (1) oder Masse (2)
    x=np.linspace(-.3,2.5,28001); L=[]
    for k in range(3): f=x-1-sqrt(2)*np.cos(T*np.abs(x)**e+2*pi*k/3); i=np.where(f[1:]*f[:-1]<0)[0]; L+=list(x[i]-f[i]*(x[1]-x[0])/(f[i+1]-f[i]))
    m=np.sort(np.square(L)); return len(m)==3,m[1]/m[0]
p(f'eigene Frequenz bei gemeinsamer Laufzeit: {eigen(1)[1]:.2f} und {eigen(2)[1]:.2f}, hoechstens 3,1',all(eigen(e)[0] and eigen(e)[1]<3.1 for e in(1,2)))
hq,c0=1.054571817e-34,299792458.; p('mit T m = 1 kuerzt sich die Masse: 2/9 fuer Elektron, Myon und Tau',all(abs(2/9*m*c0**2*(hq/(m*c0**2))/hq-T)<1e-12 for m in(9.109e-31,1.8835e-28,3.1675e-27)))
# Der Schritt zurueck als Umkehrung
tau=np.roll(np.eye(3),1,0); U=np.exp(1j*T)*tau; Ui=np.linalg.inv(U)
ew=lambda A: np.linalg.eigvals(np.eye(3)+A/sqrt(2)); s=np.sort(ew(U+Ui).real**2); g=ew(U+np.exp(1j*T)*tau.T)
p('Umkehrung von U ist Ruecktausch mit -T; 1+(U+U^-1)/sqrt2 gibt 206,77',np.allclose(Ui,np.exp(-1j*T)*tau.T) and abs(s[1]/s[0]-206.7703)<1e-3)
p(f'beide Schritte vorwaerts in der Zeit: nicht reell (Imaginaerteil {abs(g.imag).max():.2f})',abs(g.imag).max()>.3)
# Rotierender Ring: Umlaufzeiten fuer eine Uhr auf dem Ring, T0 = 1
be=np.array([.1,.2,.5,.8]); ga=1/np.sqrt(1-be**2); tp,tm=1/(1-be)/ga,1/(1+be)/ga
p('Sagnac: Produkt der Umlaufzeiten bleibt 1, halbe Differenz = gamma beta = J/hbar',np.allclose(tp*tm,1) and np.allclose((tp-tm)/2,ga*be))
def v(t): m=np.sort([(1+sqrt(2)*cos(t+2*pi*k/3))**2 for k in range(3)]); return m[1]/m[0]
gb=1/(3*pi); p('ganzer Ring: J = 1/9, 2/9, 1/3 gibt 406, 26, 14; 1/2 zwei gleiche Massen; noetig 1/(3 pi), 0,106 c',
  [round(v(2*pi*J/3)) for J in(1/9,2/9,1/3)]==[406,26,14] and abs(1+sqrt(2)*cos(pi/3)-(1+sqrt(2)*cos(pi/3+4*pi/3)))<1e-12 and abs(2*pi/3*gb-T)<1e-12 and abs(gb/sqrt(1+gb*gb)-.1055)<1e-4)
l=sorted((1+sqrt(2)*cos(E+2*pi*k/3))**2 for k,E in((0,2/9),(1,5/9),(2,5/9))); p(f'Zuschlaege 2/9, 5/9, 5/9 statt dreimal 2/9: {l[1]/l[0]:.1f}',abs(l[1]/l[0]-17.95)<.01)
w=lambda x: np.mean(x)**2/np.mean(x*x); x=np.array([1+sqrt(2)*cos(T+2*pi*k/3) for k in range(3)])
p(f'Gewicht ohne Vertauschung: {w(x):.3f}, bei den Kehrwerten {w(1/x):.3f}',abs(w(x)-.5)<1e-12 and abs(w(1/x)-.3915)<1e-4)
p('Gewicht des Paars = (d/c)^2/2: gleich gross bei sqrt2, doppelt (jede Vertauschung einzeln gezaehlt) bei 2',all(abs(1/w(np.array([1+d*cos(T+2*pi*k/3) for k in range(3)]))-1-g)<1e-12 for d,g in((sqrt(2),1),(2,2))))
# Verschiebung um p = (1/3,1/3,1/3; halber Umlauf = 1) gegen Weiterruecken um einen Strang; Kette aus 3 x N Perlen
N=60; n=3*N; Kt=lambda m: 2*np.eye(m)-np.roll(np.eye(m),1,0)-np.roll(np.eye(m),-1,0); E0=lambda A: np.sqrt(np.abs(np.linalg.eigvalsh(A))).sum()/2
pv=np.array([1/3,1/3,1/3,1]); t4=np.eye(4)[[1,2,0,3]]; gi=lambda v: np.allclose(v,np.round(v)) and round(v.sum())%2==0
p('p ist fest unter tau, 3p ist Gittervektor; gemeinsame Verschiebung kostet die Kette nichts, Zuschlag 2/9, naechste Stufe 1/3 hoeher',
  np.allclose(t4@pv,pv) and gi(3*pv) and not gi(pv) and np.allclose(Kt(n)@np.ones(n),0) and abs((E0(Kt(n))-3*E0(Kt(N)))*N/(2*pi)-T)<1e-4 and abs(np.sqrt(np.sort(np.linalg.eigvalsh(Kt(n)))[1])*N/(2*pi)-1/3)<1e-3)
# Ikosaeder (Dok. 367) gegen Straenge
phi=(1+sqrt(5))/2; F=np.exp(2j*pi/3*np.outer(range(3),range(3)))/sqrt(3); fz=[]
def dr(a,wi): a=np.array(a)/np.linalg.norm(a); Nn=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]); return np.eye(3)+sin(wi)*Nn+(1-cos(wi))*Nn@Nn
for s_ in(1,-1):
    for a in((0,1,s_*phi),(1,s_*phi,0),(phi,0,s_)):
        for m in range(1,5): W=abs(F.conj().T@dr(a,2*pi*m/5)@F)**2; fz.append((round(9*W[0,1],6),round(9*W[0,0],6)))
p('24 Fuenferdrehungen: zwoelfmal 2/9 mit Rest 5/9, zwoelfmal 4/9 mit Rest 1/9; Straenge 2/9 mit 5/9 und 4/9 mit 7/9',sorted(fz)==[(2.,5.)]*12+[(4.,1.)]*12)
R5=dr((0,1,phi),2*pi/5); u=np.ones(3); z1=np.exp(2j*pi/3*np.arange(3)); p('ohne Normierung ist der Zaehler wurzel 2, die Mitte aber wurzel 5 (gedreht) oder 3 (ungedreht)',np.allclose([abs(u@R5@z1),u@R5@u,u@u],[sqrt(2),sqrt(5),3]))
# Dasselbe Drittel: Quadrat des Phasenunterschieds, einmal (Gluon) und ueber alle Umlaeufe (Strang)
um=np.arange(1,400001); ph=lambda n:.5*sum(4*np.sin(pi*k*um/n)**2 for k in range(n)); rest=lambda n:(n-1)/um[-1]/(2*pi**2)      # Rest der abgebrochenen Summe
p('D_n(u) = n, und 0, wenn n die Zahl u teilt (n = 2 bis 7)',all(np.allclose(ph(n)[:210],np.where(um[:210]%n==0,0,n)) for n in range(2,8)))
p('Summe ueber die Umlaeufe = (n^2-1)/(12n) = C_A/12 (1-1/n^2) = C_F/6, bei drei 2/9',all(abs((ph(n)/um**2).sum()/(2*pi**2)+rest(n)-(n*n-1)/(12*n))<1e-9 and abs(n/12*(1-1/n**2)-(n*n-1)/(2*n)/6)<1e-15 for n in range(2,8)))
# Spiegelung des Raums, Reihenfolge x4, x1, x2, x3
Sp=np.diag([1,-1,-1,-1]); A2=np.array([[-1,1,1,1],[-1,-1,-1,1],[-1,1,-1,-1],[-1,-1,1,-1]]); B2=Sp@A2@Sp; t2=A2@B2//4; q=np.array([1,-1/3,-1/3,-1/3]); Xs=np.eye(3)[[0,2,1]]
def spiegelbar(t): U=np.exp(1j*t)*tau; M=(U+U.conj().T)/sqrt(2); return any(np.allclose(Xs@M@Xs,np.diag(d)@M@np.diag(np.conj(d))) for a_ in range(3) for b_ in range(3) for d in [np.exp(2j*pi/3*np.array([0,a_,b_]))])
p('Spiegelung: A wird B, tau = AB bleibt, p wird -p; die Massenformel bleibt dabei nur bei 0 und 60 Grad',not np.array_equal(A2,B2) and np.array_equal(t2,np.array([[1,0,0,0],[0,0,1,0],[0,0,0,1],[0,1,0,0]])) and np.array_equal(Sp@t2@Sp,t2) and gi(Sp@q+q) and [g_ for g_ in range(0,61) if spiegelbar(radians(g_))]==[0,60] and not spiegelbar(T))
p('der Platz schliesst sich im Raum: 3 (1/3,1/3,-2/3,0) ist Gittervektor; 2/9 von einem Umlauf gibt 14; dreimal 120 Grad geht auf, dreimal 2/9 nicht',gi(np.array([1,1,-2,0])) and round(v(4*pi/9))==14 and abs(np.exp(2j*pi)-1)<1e-12 and abs(np.exp(3j*T)-1)>.1)
print(f'{ok}/{n_}')
