# Dok. 428, Satz 3, Gegenprobe: die ganze Schlusskette (Schritt 1 bis 10) genau an der kleinsten nichtabelschen Gruppe, den sechs Vertauschungen
# dreier Dinge, auf kleinen Graphen: Zahl der Zustaende, R(t) <= (Spur A)^t, Spur A <= e^S - 1 mit m_r aus dem unguenstigsten Nachbarn.
import itertools, numpy as np, math
G=list(itertools.permutations(range(3))); ix={g:i for i,g in enumerate(G)}
mul=np.array([[ix[tuple(a[b[k]] for k in range(3))] for b in G] for a in G]); inv=np.array([ix[tuple(sorted(range(3),key=lambda k:g[k]))] for g in G])
P=np.array([[[1. if g[j]==i else 0 for j in range(3)] for i in range(3)] for g in G]); B=np.array([[1,-1,0],[1,1,-2]])/np.sqrt([[2],[6]]); std=np.einsum('ai,gij,bj->gab',B,P,B)
sgn=np.array([round(np.linalg.det(p)) for p in P])[:,None,None].astype(float); one=np.ones((6,1,1)); IR=[one,sgn,std]; d=np.array([1,1,2]); chi=np.array([np.trace(r,axis1=1,axis2=2) for r in IR])
Nf=lambda *r: int(round(np.prod([chi[k] for k in r],axis=0).mean()))
def gewicht(c1,c2): c=np.array([1.,c1,c2]); return c,(d*c)@chi                      # f = Summe d c chi, a0=1
def pfad(U,w): 
    g=0*U[0]+ix[(0,1,2)]
    for e,s in w: g=mul[g,U[e] if s>0 else inv[U[e]]]
    return g
def alles(nV,E,flaechen,c1,c2,b1,b2,mitspektrum=False):
    """E: Kanten (x,y); flaechen: Wege; f Zeitgewicht (c1,c2), Raumgewicht (b1,b2). Liefert Spur A exakt, Zustandszahl, Schranken"""
    c,f=gewicht(c1,c2); _,h=gewicht(b1,b2); nE=len(E)
    # Baum eichen
    baum=[]; seen={0}
    while len(seen)<nV:
        for k,(x,y) in enumerate(E):
            if (x in seen)!=(y in seen): baum.append(k); seen|={x,y}
    frei=[k for k in range(nE) if k not in baum]; X=np.array(list(itertools.product(range(6),repeat=len(frei)))); U=[np.zeros(len(X),int)+ix[(0,1,2)] for _ in E]
    for i,k in enumerate(frei): U[k]=X[:,i]
    M=np.prod([h[pfad(U,w)] for w in flaechen],axis=0) if flaechen else np.ones(len(X)); M=M/M.mean()
    V=np.array(list(itertools.product(range(6),repeat=nV))); K=np.zeros(len(X))
    for j in range(len(X)):
        q=np.ones(len(V))
        for k,(x,y) in enumerate(E): q=q*f[mul[mul[U[k][j],V[:,y]],mul[inv[U[k][j]],inv[V[:,x]]]]]
        K[j]=q.mean()
    spurA=float((K*M).mean()-1)
    # schlimmster Nachbar: m_r = d_r * groesster Eigenwert von E vec(D) vec(D)^+
    nf=[sum(any(e==k for e,_ in w) for w in flaechen) for k in range(nE)]; m=np.ones((nE,3))
    for k in range(nE):
        for A in itertools.product(range(6),repeat=nf[k]):
            r=np.prod([h[mul[np.arange(6),a]] for a in A],axis=0) if A else np.ones(6); r=r/r.sum()
            for t in (1,2): v=IR[t].reshape(6,-1); m[k,t]=max(m[k,t],d[t]*np.linalg.eigvalsh(np.einsum('g,ga,gb->ab',r,v,v))[-1])
    # Summe ueber alle Belegungen: Vielfachheit prod N_v, Schranke mit dem besten Baum je Graph
    zahl=0; S={}; ohneB=0.; mitB=0.
    for J in itertools.product(range(3),repeat=nE):
        n=1
        for v in range(nV): n*=Nf(*([J[k] for k,(x,y) in enumerate(E) if x==v]+[J[k] for k,(x,y) in enumerate(E) if y==v]+[0]))
        if n==0: continue
        zahl+=n; C=[k for k in range(nE) if J[k]]
        if not C: continue
        ka=n*np.prod([c[J[k]] for k in C]); mitB+=ka
        def komp(ks):
            p={}; 
            def fi(x):
                while p.setdefault(x,x)!=x: x=p[x]
                return x
            z=0; bew=1.
            for k in sorted(ks,key=lambda k:-m[k,J[k]]):                       # Kruskal: teure Kanten zuerst in den Baum
                a,b_=fi(E[k][0]),fi(E[k][1])
                if a!=b_: p[a]=b_
                else: bew*=m[k,J[k]]
            return len({fi(x) for k in ks for x in E[k]}),bew
        z,bew=komp(C)
        bruecke=any(komp([q for q in C if q!=k])[0]+len({x for x in E[k] if not any(x in E[q] for q in C if q!=k)})>z for k in C)
        if not bruecke: ohneB+=ka
        if z==1: S[J]=ka*bew
    s=sum(S.values()); out=dict(spurA=spurA,Zustaende=zahl,S=s,schranke=math.expm1(s),frei_mit=mitB,frei_ohne=ohneB)
    if mitspektrum:
        W=np.array(list(itertools.product(range(6),repeat=nE))); n=len(W); MM=np.prod([h[pfad(list(W.T),w)] for w in flaechen],axis=0) if flaechen else np.ones(n); MM=MM/MM.mean(); KK=np.zeros((n,n))
        for v in V: 
            UU=[mul[mul[inv[v[x]],W[:,k]],v[y]] for k,(x,y) in enumerate(E)]; q=np.ones((n,n))
            for k in range(nE): q=q*f[mul[W[:,k][:,None],inv[UU[k]][None,:]]]
            KK+=q/len(V)
        T=np.sqrt(MM)[:,None]*KK*np.sqrt(MM)[None]/n; e=np.sort(np.linalg.eigvalsh(T))[::-1]; ek=np.linalg.eigvalsh(KK/n); out["Rang"]=int((ek>1e-10).sum()); out["R"]=[float(((e[1:]/e[0])**t).sum()) for t in (1,2,3)]
    return out
THETA=(2,[(0,1),(0,1),(0,1)],[[(0,1),(1,-1)],[(1,1),(2,-1)]])
HANTEL=(2,[(0,0),(0,1),(1,1)],[[(0,1)],[(2,1)]])
LEITER=(6,[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)],[[(0,1),(5,1),(2,-1),(4,-1)],[(1,1),(6,1),(3,-1),(5,-1)]])
if __name__=="__main__":
    for name,g in (("Theta",THETA),("Hantel (Bruecke)",HANTEL)):
        for c1,c2,b1,b2 in ((.05,.2,.05,.2),(.1,.35,.3,.5)): print(name,{k:(np.round(v,6).tolist() if not isinstance(v,int) else v) for k,v in alles(*g,c1,c2,b1,b2,True).items()})
    print("Hantel ohne Raumgewicht",alles(*HANTEL[:2],[],.05,.2,0,0,True))
    for c1,c2,b1,b2 in ((.05,.2,.05,.2),(.02,.12,.1,.4)): print("zwei Flaechen",alles(*LEITER,c1,c2,b1,b2))
