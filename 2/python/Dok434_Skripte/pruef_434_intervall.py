"""Dok. 434, Satz 21: Wie ungleich muss N_Q sein?
Python 3 und mpmath (python -m pip install mpmath). Ohne -O ausführen.

Eingaben wie bei Satz 20. Die CKM-Eingaben sind drei Beträge und die Phase
in Radiant. Alle Massen stehen in GeV. Die SVD sortiert absteigend.
Konvention X e_i = e_(i+1), K = I + u X + u* X^T.
Die Normierung min(Q_ii) = 1 fixiert die gemeinsame Skalierungsfreiheit.

Für die festen Dezimalwerte wird die Untergrenze mit ganzzahligen
Intervallen und die Existenz der Lösungen mit Intervallrechnung geprüft.
Die Änderung der drei leichten Massen ist eine separate Sensitivitätsprobe.
Das Programm schätzt keine experimentellen Konfidenzintervalle.
"""
from math import isqrt
from itertools import permutations
S = 10 ** 18
hh = (1541246579051312, 2988000984977145, 1373335069303958)
gg = 117532540256
tol = 100
import mpmath as mp
mp.mp.dps = 55
a, b, z, t = map(mp.mpf, ('.22501', '.04183', '.003732', '1.147'))
e = mp.sqrt(1 - z * z)
a, b = (a / e, b / e)
c, f = (mp.sqrt(1 - a * a), mp.sqrt(1 - b * b))
p = mp.exp(1j * t)
V = mp.matrix([[c * e, a * e, z / p], [-a * f - c * b * z * p, c * f - a * b * z * p, b * e], [a * b - c * f * z * p, -c * b - a * f * z * p, f * e]])
U = mp.diag(list(map(mp.mpf, ('.00125', '.62', '168'))))
D = mp.diag(list(map(mp.mpf, ('.00266', '.0535', '2.85'))))
W, s, _ = mp.svd(U ** (-1) * V * D)
C = U * W
n = [mp.norm(C[:, i]) for i in range(3)]
B = C * mp.diag([1 / i for i in n])
G = B.H * B
h = [1 - abs(G[(i + 1) % 3, (i + 2) % 3]) ** 2 for i in range(3)]
g = mp.re(mp.det(G))

def check(a, b, r, order):
    X = [a ** 2, mp.mpf(1), b ** 2]
    P = [r * sum(X) + (1 - r) * x for x in X]
    det = mp.sqrt(g * mp.fprod(P) / mp.fprod(X))
    return [P[i] * ((1 - r) ** 2 * mp.fsum((X[j] * X[j - 1] for j in range(3))) - det * X[i] * (sum(X) - X[i])) / mp.fprod(P) - h[order[i]] for i in range(3)]

def verify_inputs():
    # Spektralprojektoren von Y Y^dagger liefern h,g ohne SVD-Vektoren.
    I=mp.iv
    I.dps=95
    a,b,z,t=map(I.mpf,('.22501','.04183','.003732','1.147'))
    e=I.sqrt(1-z*z)
    a,b=a/e,b/e
    c,f=I.sqrt(1-a*a),I.sqrt(1-b*b)
    p=I.mpc(I.cos(t),I.sin(t))
    rows=[[c*e,a*e,z/p],[-a*f-c*b*z*p,c*f-a*b*z*p,b*e],
          [a*b-c*f*z*p,-c*b-a*f*z*p,f*e]]
    up=list(map(I.mpf,('.00125','.62','168')))
    down=list(map(I.mpf,('.00266','.0535','2.85')))
    Y=[[(I.mpc(0)+rows[i][j])*down[j]/up[i] for j in range(3)] for i in range(3)]
    def conj(x):
        return I.mpc(x.real,-x.imag)
    def sq(x):
        return x.real*x.real+x.imag*x.imag
    M=[[sum(Y[i][k]*conj(Y[j][k]) for k in range(3)) for j in range(3)] for i in range(3)]
    def det(t):
        a,b,c=[M[i][i].real-t for i in range(3)]
        return (a*b*c-a*sq(M[1][2])-b*sq(M[2][0])-c*sq(M[0][1])
                +2*(M[0][1]*M[1][2]*M[2][0]).real)
    roots=[]
    for val in s:
        x=I.mpf(mp.nstr(val**2,52))
        y=I.mpf('1e-42')
        assert det(x-y)*det(x+y)<0
        roots.append(x+I.mpf([-1,1])*y)
    assert roots[0]>roots[1] and roots[1]>roots[2]>0
    lengths=[]
    inverse=[]
    for i,r in enumerate(roots):
        j,k=roots[i-2],roots[i-1]
        w=[]
        for a in range(3):
            m=M[a][a].real
            n=sum(sq(M[a][l]) for l in range(3) if l!=a)
            w.append(((m-j)*(m-k)+n)/((r-j)*(r-k)))
        lengths.append(sum(v*m*m for v,m in zip(w,up)))
        inverse.append(sum(v/(m*m) for v,m in zip(w,up)))
    G0=(up[0]*up[1]*up[2])**2/(lengths[0]*lengths[1]*lengths[2])
    assert abs(G0*S-gg)<tol
    for i in range(3):
        assert abs(G0*lengths[i]*inverse[i]*S-hh[i])<tol
    print('Eingangsintervalle bestätigt')
    return G0,[G0*lengths[i]*inverse[i] for i in range(3)]

def verify_root(params, G0, H0):
    # Einschluss einer echten Nullstelle durch den Banachschen Fixpunktsatz.
    I=mp.iv
    rad=I.mpf('1e-9')
    center=[I.mpf(mp.nstr(v,50)) for v in params]
    box=[v+rad*I.mpf([-1,1]) for v in center]
    def data(vals):
        a,b,r=vals
        X=[a*a,I.mpf(1),b*b]
        total=sum(X)
        P=[r*total+(1-r)*x for x in X]
        Q=P[0]*P[1]*P[2]
        D=I.sqrt(G0*Q/(X[0]*X[2]))
        e=X[0]+X[2]+X[0]*X[2]
        Y=[x*(total-x) for x in X]
        Z=[(1-r)**2*e-D*y for y in Y]
        F=[P[i]*Z[i]/Q-H0[i] for i in range(3)]
        J=I.matrix(3,3)
        for j in range(3):
            dx=[2*a*(j==0),I.mpf(0),2*b*(j==1)]
            dr=int(j==2)
            dp=[r*sum(dx)+(1-r)*dx[i]+dr*(total-X[i]) for i in range(3)]
            dq=sum(dp[i]/P[i] for i in range(3))
            dd=D*(dq-dx[0]/X[0]-dx[2]/X[2])/2
            de=dx[0]*(1+X[2])+dx[2]*(1+X[0])
            for i in range(3):
                dy=dx[i]*(total-2*X[i])+X[i]*sum(dx)
                dz=(1-r)**2*de-2*dr*(1-r)*e-dd*Y[i]-D*dy
                J[i,j]=(dp[i]*Z[i]+P[i]*(dz-dq*Z[i]))/Q
        assert D>0 and abs((D+3*r-1)/(2*r*I.sqrt(r)))<1
        return I.matrix(F),J
    F,J=data(center)
    R=I.matrix([[I.mpf(mp.nstr(v,50)) for v in row] for row in
                (mp.matrix([[mp.mpf(J[i,j].mid) for j in range(3)] for i in range(3)])**-1).tolist()])
    E=I.eye(3)-R*data(box)[1]
    err=R*F
    for i in range(3):
        assert abs(err[i])+rad*sum(abs(E[i,j]) for j in range(3))<rad
    print("Nullstelle im Intervall +/- 1e-9 bestätigt.")

# Intervalltest für alle möglichen Zuordnungen der drei Spalten.
# Größen in possible skalieren mit ganzzahligen Potenzen von S.
# Die Endpunkte von x,y,r tragen S, die von p_i, A, det K und b tragen S².
# x_i = q_i² sind absteigend auf (1,x,y) normiert. r = |u|².
# p_i = x_i + r (x_j+x_k), A=(1-r)², b=A-det K.
# g = (det K)² x y / (p1 p2 p3) liefert beide möglichen Vorzeichen.
# h_i p_j p_k = A x_j x_k + b x_i (x_j+x_k), h_i meint h_jk.
# Auch die Differenzen der h_i werden über ihre exakte Faktorisierung
# eingeschlossen, um die Intervallsuche zu beschleunigen.
# Für r >= 25 gilt b >= (16/25) r² und p_i <= (51/25) r.
# Also h_1 >= 2 min(x_i) 400/2601. Die Abfrage in exclude prüft dies.
# Bei positivem K folgen r < 1 aus einem Hauptminor und det K > 0.
def possible(lo, hi, positive):
    x, y, r = lo
    X, Y, R = hi
    p = (S * S + r * (x + y), x * S + r * (S + y), y * S + r * (S + x))
    P = (S * S + R * (X + Y), X * S + R * (S + Y), Y * S + R * (S + X))
    l = p[0] * p[1] * p[2]
    u = P[0] * P[1] * P[2]
    dl = isqrt((gg - tol) * l // (X * Y * S))
    dh = isqrt((gg + tol) * u // (x * y * S)) + 1
    A = max(0, r - S, S - R) ** 2
    B = max(R - S, S - r) ** 2
    al = (x * y, y * S, x * S)
    au = (X * Y, Y * S, X * S)
    bl = (S * (x + y), x * (S + y), y * (S + x))
    bu = (S * (X + Y), X * (S + Y), Y * (S + X))
    for d, D in ((dl, dh),) if positive else ((dl, dh), (-dh, -dl)):
        b = max(0, A - D)
        bb = B - d
        if bb < 0:
            continue
        lower = [p[i] * (A * al[i] + b * bl[i]) * S // u - tol for i in range(3)]
        upper = [P[i] * (B * au[i] + bb * bu[i]) * S // l + tol + 1 for i in range(3)]
        H = [h for h in permutations(hh) if all((lower[i] <= h[i] <= upper[i] for i in range(3)))]
        if not H:
            continue
        a = b * sum(al)
        aa = bb * sum(au)
        low = (S - R) * (a if S >= R else aa)
        high = (S - r) * (aa if S >= r else a)
        for i, j, z, Z, m, M in ((0, 1, y, Y, S - X, S - x), (0, 2, x, X, S - Y, S - y), (1, 2, S, S, max(0, x - Y), X - y)):
            c = r * (S + x + y) * z
            C = R * (S + X + Y) * Z
            L = low - D * (C if D > 0 else c)
            U = high - d * (c if d > 0 else C)
            a1 = L * S * (m if L >= 0 else M) // (u if L >= 0 else l) - 2 * tol
            a2 = U * S * (M if U >= 0 else m) // (l if U >= 0 else u) + 2 * tol + 1
            H = [h for h in H if a1 <= h[i] - h[j] <= a2]
            if not H:
                break
        if H:
            return True
    return False

def exclude(t, positive):
    m = S * 10 ** 10 // t ** 2
    assert positive or 2 * m * 400 > 2601 * (max(hh) + tol)
    stack = [((m, m, 0), (S, S, S if positive else 25 * S), 0)]
    count = 0
    while stack:
        lo, hi, i = stack.pop()
        count += 1
        if lo[1] > hi[0] or not possible(lo, hi, positive):
            continue
        j = i % 3
        mid = (lo[j] + hi[j]) // 2
        if mid == lo[j]:
            raise RuntimeError('unresolved')
        L = list(lo)
        U = list(hi)
        L[j] = U[j] = mid
        stack.extend([(lo, U, i + 1), (L, hi, i + 1)])
    print('Ausgeschlossen bis', t / 100000.0, 'Intervallboxen', count)

def inputs(ratio):
    # Gleiche relative Änderung aller drei leichten Massen
    AA=mp.diag([U[0,0]*ratio,U[1,1],U[2,2]])
    BB=mp.diag([D[0,0]*ratio,D[1,1]*ratio,D[2,2]])
    W0,s0,_=mp.svd(AA**-1*V*BB)
    C0=AA*W0
    n0=[mp.norm(C0[:,i]) for i in range(3)]
    Y0=C0*mp.diag([1/i for i in n0])
    G0=Y0.H*Y0
    h0=[1-abs(G0[(i+1)%3,(i+2)%3])**2 for i in range(3)]
    return h0,mp.re(mp.det(G0)),G0,n0,s0,AA,BB

def quartet(v):
    return v[0,1]*v[1,2]*v[0,2].conjugate()*v[1,1].conjugate()

def show(ratio,starts,certify=False):
    global h,g
    h,g,G,n,s0,A0,B0=inputs(ratio)
    print("Massenfaktor",mp.nstr(ratio,16))
    print("u, d, s in MeV",mp.nstr([1000*A0[0,0],1000*B0[0,0],1000*B0[1,1]],12))
    print("h23, h31, h12 und det G",mp.nstr(h+[g],16))
    for start in starts:
        a,b,r=mp.findroot(lambda x,y,z:check(x,y,z,[0,1,2]),start)
        if certify:
            verify_root((a,b,r),G0,H0)
        else:
            assert abs(a-b)<mp.mpf("1e-40")
        X=[a**2,mp.mpf(1),b**2]
        P=[r*sum(X)+(1-r)*x for x in X]
        det=mp.sqrt(g*mp.fprod(P)/mp.fprod(X))
        t=mp.acos((det+3*r-1)/(2*r**mp.mpf('1.5')))/3
        m=mp.sqrt(r)*mp.exp(1j*t)
        for v in [m,m.conjugate()]:
            K=mp.matrix([[1,v.conjugate(),v],[v,1,v.conjugate()],[v.conjugate(),v,1]])
            H=K.H*mp.diag(X)*K
            if mp.im(H[0,1]*H[1,2]*H[2,0])*mp.im(G[0,1]*G[1,2]*G[2,0])>0:
                break
        nu=[n[i]/mp.sqrt(P[i]) for i in range(3)]
        nd=[x*y for x,y in zip(nu,s0)]
        Q=mp.diag([a,1,b])
        L=[]
        for nr,target in [(nu,A0),(nd,B0)]:
            W1,m1,_=mp.svd(Q*K*mp.diag(nr))
            L.append(W1[:,::-1])
            assert max(abs(m1[2-i]/target[i,i]-1) for i in range(3))<mp.mpf('1e-40')
        V0=L[0].H*L[1]
        err=max(abs(abs(x)-abs(y)) for x,y in zip(V0,V))
        assert err<mp.mpf('1e-40') and abs(quartet(V0)-quartet(V))<mp.mpf('1e-40')
        print("N_Q",mp.nstr([a,1,b],14),"u",mp.nstr(v,14))
        print("Kopienwerte",mp.nstr(list(mp.eighe(K,eigvals_only=True)),14))
        print("N_u",mp.nstr(nu,14),"N_d",mp.nstr(nd,14))
        print("J",mp.nstr(mp.im(quartet(V0)),13),"max. Fehler CKM-Beträge",mp.nstr(err,4))

def diff(ratio):
    hj=inputs(ratio)[0]
    return hj[0]-hj[2]

if __name__=="__main__":
    G0,H0=verify_inputs()
    show(1,[(4.81,9.86,1.148),(16.83,5.2076,.825)],True)
    ratio=mp.findroot(diff, (1,mp.mpf("1.10")))
    show(ratio,[(6.2,6.2,1.12),(6.8,6.8,.89)])
    exclude(986250,False)
    exclude(1683589,True)
