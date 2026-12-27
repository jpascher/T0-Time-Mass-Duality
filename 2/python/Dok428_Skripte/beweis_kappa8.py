# Dok. 428, Satz 3, Schritt 5: viertes Moment der Ladung 8.  E4(N) = Integral (tr N D^8(U))^4 genau, ueber die Invarianten in 8^4;
# Kreuzungszahlen q der Kopplungen f und d; Aufstieg von vielen Anfaengen zum groessten Wert bei |N|^2 = 8 (reelles N)
import os; os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np
l=np.zeros((8,3,3),complex); l[0][0,1]=l[0][1,0]=1; l[1][0,1]=-1j; l[1][1,0]=1j; l[2][0,0]=1; l[2][1,1]=-1; l[3][0,2]=l[3][2,0]=1; l[4][0,2]=-1j; l[4][2,0]=1j; l[5][1,2]=l[5][2,1]=1; l[6][1,2]=-1j; l[6][2,1]=1j; l[7]=np.diag([1,1,-2])/3**.5
T=l/2; f=np.real(-2j*(np.einsum('aij,bjk,cki->abc',T,T,T)-np.einsum('bij,ajk,cki->abc',T,T,T))); d=np.real(2*(np.einsum('aij,bjk,cki->abc',T,T,T)+np.einsum('bij,ajk,cki->abc',T,T,T)))
e=np.eye(8); L=[np.einsum('ab,cd->abcd',e,e),np.einsum('ac,bd->abcd',e,e),np.einsum('ad,bc->abcd',e,e)]
for x in (d,f):
    for y in (d,f): L+= [np.einsum('abe,cde->abcd',x,y),np.einsum('ace,bde->abcd',x,y),np.einsum('ade,bce->abcd',x,y)]
A=np.array([x.ravel() for x in L]); u,s,vt=np.linalg.svd(A,full_matrices=False); r=(s>1e-9*s[0]).sum(); v=vt[:r].reshape(r,8,8,8,8); (print if __name__=="__main__" else (lambda *x: None))("Zahl der Invarianten in 8^4:",r)
def E4(N,grad=False):
    x=v
    for ax in (1,2,3): x=np.moveaxis(np.tensordot(x,N,axes=([ax+1],[1])),-1,ax+1)      # N auf Indizes 2,3,4
    y=np.tensordot(x,v,axes=([0,2,3,4],[0,2,3,4]))                                      # y[b,a]: noch N_ab offen
    val=float((y.T*N).sum()); return (val,4*y.T) if grad else val
rng=np.random.default_rng(3); best=[]; LANG=__name__=="__main__"; pr=print if LANG else (lambda *x: None)
pr("N=1:",E4(np.eye(8)))
for k in range(60 if LANG else 15):
    N=rng.normal(size=(8,8)) if k%3 else np.outer(rng.normal(size=8),rng.normal(size=8))+.3*rng.normal(size=(8,8)); N*=8**.5/np.linalg.norm(N); al=.05; w,g=E4(N,True)
    for it in range(400):
        P=g*8**.5/np.linalg.norm(g); P=P if k%2 else N+al*g; P*=8**.5/np.linalg.norm(P); w2,g2=E4(P,True)
        if w2>w: N,w,g=P,w2,g2
        else: 
            al/=2
            if k%2 or al<1e-6: break
    best.append(w)
pr("Aufstieg von 60 Anfaengen: groesste Werte",np.round(sorted(best)[-6:],6)," kleinste",np.round(sorted(best)[:3],4))
# Kreuzungszahlen: Phi_A(P)=Summe F_c^T P F_c, Phi_S(P)=Summe D_c P D_c auf 1, 8, 27
Fh=f/3**.5; Dh=d*(3/5)**.5; PA=lambda P: np.einsum('abc,ae,efc->bf',Fh,P,Fh); PS=lambda P: np.einsum('abc,ae,efc->bf',Dh,P,Dh)
X=rng.normal(size=(8,8)); X=X+X.T; X-=np.trace(X)/8*e
for c in range(8): X-=(X*Dh[:,:,c]).sum()*Dh[:,:,c]
q=[((Y*PA(Y)).sum()/(Y*Y).sum(),(Y*PS(Y)).sum()/(Y*Y).sum()) for Y in (e,d[:,:,3],X)]; pr("Kreuzungszahlen (A,S) auf 1, 8, 27:",np.round(q,6))
a=lambda i: 3/20*q[i][0]+(1/4-1/27)*q[i][1]
pr("Schranke: 26/27+8*%.6f+14/5+4/3 = %.9f; Steigung 8: %.5f, 27: %.5f"%(a(0),26/27+8*a(0)+14/5+4/3,a(1)-1/20+1/54,a(2)-1/20+1/54))
# Zufallsprobe der Ungleichung E4 <= 8 - .0204 pi8 - .0389 pi27
m=-9
for _ in range(300 if LANG else 60):
    N=rng.normal(size=(8,8)); N=N@np.diag(rng.random(8)**rng.integers(0,6)); N*=8**.5/np.linalg.norm(N); P=N.T@N; p8=sum((P*Dh[:,:,c]).sum()**2 for c in range(8)); p27=(P*P).sum()-8-p8; m=max(m,E4(N)-(8+(a(1)-1/20+1/54)*p8+(a(2)-1/20+1/54)*p27))
pr("Zufallsprobe: groesste Differenz %.3f"%m)
