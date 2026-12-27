# Dok. 428, Satz 3, Schritt 11: Zaehlung auf dem Torus 4x4x4 (192 Kanten)
#  Z(e;w) = Summe ueber alle Kantenmengen C von e^|C| prod_v w[Grad v]
#  Schicht 4x4 = Wuerfelgraph Q4 mit 384 Symmetrien; 65536 Schichtzustaende fallen in 402 Klassen. M reell symmetrisch, Z = Summe_Klassen |Klasse| * |M (M e_s)|^2.
#  M wird nicht aufgestellt, sondern als Ring aus vier Reihen angewandt (Reihenpaare als 256x256x256-Feld), keine Impulszerlegung.
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np, itertools, time, sys, json
BIT=np.array([[(h>>x)&1 for x in range(4)] for h in range(16)])
def reihe(e,w):
    W=np.zeros(16); W[:len(w)]=w
    hd=BIT+np.roll(BIT,1,axis=1)                               # Grad durch die Kanten in x-Richtung (h_x verbindet x und x+1)
    pc=BIT.sum(1); K=np.array(list(itertools.product(range(3),repeat=4)))   # Zahl der senkrechten Kanten je Platz
    po=np.multiply.accumulate(np.array([1.,e,e,e,e])); ep=po[pc]; R=np.zeros((81,16,16))
    for i,k in enumerate(K):
        deg=k[None,None,None,:]+BIT[:,None,None,:]+BIT[None,:,None,:]+hd[None,None,:,:]
        R[i]=(W[deg].prod(-1)*ep[None,None,:]).sum(-1)*ep[None,:]   # [c_ein,c_aus], c_aus traegt sein Gewicht
    ix=np.array([[int(sum((BIT[a][x]+BIT[b][x])*3**(3-x) for x in range(4))) for b in range(16)] for a in range(16)])
    r=np.sqrt(np.float64(e)); g=np.multiply.accumulate(np.array([1.,r,r,r,r]))[pc]
    return R[ix]*(g[:,None]*g[None,:])[:,:,None,None]          # T[s,s',c_ein,c_aus]
def paar(T):                                                   # P[(s0 s1),(c0,c2),(s0' s1')]
    P=np.einsum('abij,cdjk->acikbd',T,T,optimize=True); return P.reshape(256,256,256)
def klassen():
    V=[(x,y) for y in range(4) for x in range(4)]; nr={v:i for i,v in enumerate(V)}     # Platz (x,y): Bit x der Reihe y, Reihe 0 = hoechste Stelle
    adj=[[nr[((x+1)%4,y)],nr[((x-1)%4,y)],nr[(x,(y+1)%4)],nr[(x,(y-1)%4)]] for (x,y) in V]
    # alle Automorphismen des Graphen: durch Rueckverfolgung
    order=[0]; 
    while len(order)<16:
        for v in list(order):
            for u in adj[v]:
                if u not in order: order.append(u)
    auts=[]
    def rec(k,m,used):
        if k==16: auts.append(dict(m)); return
        v=order[k]
        for c in range(16):
            if c in used: continue
            if all((m[u] in adj[c])==(u in adj[v]) for u in m):
                m[v]=c; used.add(c); rec(k+1,m,used); used.discard(c); del m[v]
    rec(0,{},set())
    pos={i:(3-V[i][1])*4+V[i][0] for i in range(16)}            # Bitstelle im 16-Bit-Zustand (Reihe 0 oben)
    S=np.arange(65536); mn=S.copy()
    for a in auts:
        t=np.zeros(65536,dtype=np.int64)
        for v,c in a.items(): t|=((S>>pos[v])&1)<<pos[c]
        mn=np.minimum(mn,t)
    r,n=np.unique(mn,return_counts=True); return len(auts),r,n
def summe(e,w,kl=None,dt=np.float64,batch=8,verb=False):
    na,rep,anz=kl or klassen(); T=reihe(e,w); P=paar(T).astype(dt)
    PL=P.transpose(2,1,0).reshape(65536,256)                   # [(S01',c0c2),S01]
    PR=P.reshape(256,16,16,256).transpose(0,2,1,3).reshape(65536,256)   # [(S23,c0c2),S23'], zweite Haelfte laeuft c2->c0
    ges=0.; t0=time.time(); teile=[]
    for i,(s,n) in enumerate(zip(rep,anz)):
        a,b=s>>8,s&255
        v=(P[a].T@(P.reshape(256,16,16,256)[b].transpose(1,0,2).reshape(256,256)))        # M e_s = Summe_{c0c2} P[a,cc,:] P~[b,cc,:]
        X=(PL@v).reshape(256,256,256)                          # [S01',cc,S23]
        out=X.transpose(0,2,1).reshape(256,65536)@PR           # Summe ueber (S23,cc)
        q=float((out.astype(np.float64)**2).sum()); ges=ges+float(n)*q; teile.append((int(s),int(n),q))
        if verb and i%50==0: print(i,round(time.time()-t0,1),flush=True)
    return ges,teile
if __name__=="__main__":
    kl=klassen(); print("Automorphismen",kl[0],"Klassen",len(kl[1]),"Zustaende",kl[2].sum())
    t=time.time(); z,_=summe(.05,[1,0,1,0,0,0,0],kl); u=.05
    print("nur Kreise, e=0,05: Z-1=%.15g; 240e^4+2560e^6+39840e^8+23880 e^8=%.15g; Unterschied/e^10=%.6g (%.0f s)"%(z-1,240*u**4+2560*u**6+(39840+23880)*u**8,(z-1-240*u**4-2560*u**6-63720*u**8)/u**10,time.time()-t))
