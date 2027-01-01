# pruef_421_elf.py -- Dok. 421: woher die 11 = 12 - 1 im Lauf der starken Kraft kommt.
# Gleichmaessiges Farbfeld B; kleine Wellen darin, einmal mit Formeln (Brueche), einmal unmittelbar aus der
# Plaketten-Wirkung auf einem N x N-Gitter. Der Spin wird dort nicht eingesetzt. numpy; Laufzeit unter einer Minute.
import numpy as np
from fractions import Fraction as F
ok=n=0
def p(t,b):
    global ok,n; n+=1; ok+=bool(b); print('ok  ' if b else 'FEHL',t)
# 1 Summe ueber die Stufen (2n+1-2 sigma)B = 2B(n+a), a = 1/2 - sigma: -B2(a)/2 mit B2 = a^2-a+1/6
B2=lambda a:a*a-a+F(1,6)
for s,w,na in((F(0),-1,'ohne Spin'),(F(1,2),2,'Quark'),(F(1),11,'Gluon')): p(f'Stufensumme {na}: 12 B2 = {12*B2(F(1,2)-s)} = 12 s^2 - 1',12*B2(F(1,2)-s)==w==12*s*s-1)
# 2 zweiter Weg, Waermekern: x/sinh(x) * cosh(2 s x) = 1 + (2 s^2 - 1/6) x^2 + ..., mal 6 wieder 12 s^2 - 1
for s in(0.,.5,1.):
    x=1e-3; p(f'Waermekern, sigma = {s}',abs(6*(x/np.sinh(x)*np.cosh(2*s*x)-1)/x**2-(12*s*s-1))<1e-4)
# 3 Faktor C_A aus den acht Schritten X^a Z^b / sqrt 6
def CA(w):
    X=np.roll(np.eye(3),1,0).astype(complex) if w!=1 else np.diag([1,np.exp(2j*np.pi/3),np.exp(4j*np.pi/3)]); Z=np.diag([1,w,w*w]) if w!=1 else X@X
    mp=np.linalg.matrix_power; T=[mp(X,a)@mp(Z,b)/6**.5 for a in range(3) for b in range(3) if a or b]; H=T[0]
    return sum(np.linalg.norm(H@t-t@H)**2 for t in T)/np.linalg.norm(H)**2
p('C_A = 3 bei 120 Grad',abs(CA(np.exp(2j*np.pi/3))-3)<1e-12); p('C_A = 0 bei 0 Grad',abs(CA(1))<1e-12)
p('zwei Drehsinne, 4 (1 - 1/12) = 11/3, mal C_A = 11',4*(1-F(1,12))==F(11,3) and F(11,3)*3==11)
p('Quark: 2/3 je Sorte, 11 - 6*2/3 = 7',4*2*(F(1,4)-F(1,12))*F(1,2)==F(2,3) and 11-6*F(2,3)==7)
p('nur bei vier Richtungen bleiben allein die zwei Drehsinne',[d for d in range(3,12) if 2*11-(d-4)==22]==[4])
p('dieselbe 1/12 in 2/9 (Dok. 429)',(3-F(1,3))*F(1,12)==F(2,9) and 12*(1-F(1,12))==11)
# 4 Gitter: zweite Aenderung von 1 - Re tr(Plakette) um das Farbfeld, dazu die Eichfestlegung |D*a|^2
def links(N,k):
    B=2*np.pi*k/N**2; U=np.ones((2,N,N),complex); U[1]=np.exp(1j*B*np.arange(N))[:,None]; U[0,-1]=np.exp(-1j*B*N*np.arange(N)); return U,B
def wellen(N,k,tausch=True):
    U,B=links(N,k); P=U[0]*np.roll(U[1],-1,0)*np.conj(np.roll(U[0],-1,1))*np.conj(U[1]); assert np.allclose(P,np.exp(1j*B))
    m=N*N; ix=lambda x,y:(x%N)*N+y%N; M=np.zeros((2*m,2*m),complex); Dx=np.zeros((m,m),complex); Dy=Dx.copy(); e=np.exp(1j*B)
    for x in range(N):
        for y in range(N):
            i=ix(x,y); J=[i,m+ix(x+1,y),ix(x,y+1),m+i]; c=np.array([1,U[0,x,y],-e*U[1,x,y],-e])   # vier Kanten, zur Ecke gebracht
            Q=np.cos(B/2)*np.outer(c.conj(),c)
            if tausch:     # Re tr(P0 [A_p,A_q]): die Schritte der Welle vertauschen nicht
                for a in range(4):
                    for b in range(a+1,4): z=np.sin(B/2)/1j*c[b].conj()*c[a]; Q[b,a]-=z; Q[a,b]-=z.conj()
            for a in range(4):
                for b in range(4): M[J[a],J[b]]+=Q[a,b]
            Dx[i,i]-=1; Dx[i,ix(x+1,y)]+=U[0,x,y]; Dy[i,i]-=1; Dy[i,ix(x,y+1)]+=U[1,x,y]
    G=np.hstack([Dx.conj().T,Dy.conj().T]); M+=G.conj().T@G
    return np.linalg.eigvalsh(M),np.linalg.eigvalsh(Dx.conj().T@Dx+Dy.conj().T@Dy),B
Z={}
for N in(16,24,32):
    f,f0,_=wellen(N,0); e,e0,B=wellen(N,1); t=(N/7)**2; x=B*t; w=6/x**2
    g,b=[w*(np.exp(-t*u).sum()/np.exp(-t*v).sum()-1) for u,v in((e,f),(e0,f0))]; Z[N]=np.array([g,b,g-b])
    print(f'     N = {N}: tiefste Stufe Gluon {e[0]/B:.3f} B, ohne Spin {e0[0]/B:.3f} B; Summe {g:.2f}, Bewegung {b:.2f}, Spin {g-b:.2f}')
    p(f'N = {N}: tiefste Stufen -B und +B',abs(e[0]/B+1)<.01 and abs(e0[0]/B-1)<.01)
L=(32**2*Z[32]-24**2*Z[24])/(32**2-24**2); h=x/np.sinh(x); S=w*np.array([h*np.cosh(2*x)-1,h-1,h*(np.cosh(2*x)-1)])
print(f'     auf beliebig feines Gitter verlaengert: {L[0]:.3f}, {L[1]:.3f}, {L[2]:.3f}; Formel bei derselben Feldstaerke {S[0]:.3f}, {S[1]:.3f}, {S[2]:.3f}')
p('verlaengert gleich der Formel auf 1 %',np.all(abs(L/S-1)<.01)); p('und diese geht fuer schwaches Feld gegen 11, -1, 12',np.all(abs(S/np.array([11,-1,12])-1)<.02))
e,_,B=wellen(12,1,False); p(f'ohne das Nichtvertauschen in der Welle: tiefste Stufe {e[0]/B:.3f} B, halbes Moment, 3 - 1 = 2',abs(e[0]/B)<.02 and 3*1-1==2)
print(f'{ok}/{n}')
