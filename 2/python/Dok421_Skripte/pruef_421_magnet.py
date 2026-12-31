# pruef_421_magnet.py -- Dok. 421: zwei Farbpole in einem Raum, der ihr Feld verdraengt (Supraleiter mit vertauschten Rollen von E und B).
# Achsensymmetrisch, gestrecktes Gitter; Ladung aus alpha_s = 3 xi^(1/4), Strangspannung 0,18 GeV^2. Laengen in Eindringtiefen, Energien in v^2/m.
# numpy, scipy; Laufzeit rund eine Minute.
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import splu
from math import pi, sqrt
def strecke(a,h,R,q=1.06):   # Kanten: bis a gleichmaessig mit h, dann wachsend bis R
    e=list(np.linspace(0,a,max(1,round(a/h))+1)); s=e[1]-e[0]
    while e[-1]<R: s=min(s*q,3.); e.append(e[-1]+s)
    return np.array(e)
def loes(d,k2=1.,h=.08,R=60.,it=80):
    n=max(6,round(d/2/h)); hz=d/2/n; er=strecke(3.,min(h,hz*1.0) if d<1 else h,R)
    ez=np.concatenate([np.linspace(0,d/2,n+1),d/2+strecke(2.,hz,R)[1:]]); ez=np.concatenate([-ez[::-1],ez[1:]])
    r=(er[1:]+er[:-1])/2; dr=np.diff(er); z=(ez[1:]+ez[:-1])/2; dz=np.diff(ez); nr,nz=len(r),len(z); N=nr*nz; idx=np.arange(N).reshape(nr,nz)
    r_,z_=np.meshgrid(r,z,indexing='ij'); V=(dr[:,None]*dz[None,:]).ravel(); a,b=z_+d/2,z_-d/2
    c1,c2=np.abs(a)/np.hypot(r_,a),np.abs(b)/np.hypot(r_,b); inn=np.abs(z_)<d/2
    Pc=np.where(inn,1-(c1+c2)/2,np.where(z_>0,(c2-c1)/2,(c1-c2)/2)); C0=(Pc-inn).ravel()
    def lap(g,innen):   # Summe g(r)|grad u|^2 dr dz; Rand aussen 0, r=0: Wert 0 falls innen
        D=np.zeros((nr,nz)); Ri=[];Co=[];W_=[]
        W=(g(er[1:-1])/np.diff(r))[:,None]*dz[None,:]; D[1:]+=W; D[:-1]+=W; Ri+=[idx[1:].ravel(),idx[:-1].ravel()]; Co+=[idx[:-1].ravel(),idx[1:].ravel()]; W_+=[-W.ravel()]*2
        W=(g(r)*dr)[:,None]/np.diff(z)[None,:]; D[:,1:]+=W; D[:,:-1]+=W; Ri+=[idx[:,1:].ravel(),idx[:,:-1].ravel()]; Co+=[idx[:,:-1].ravel(),idx[:,1:].ravel()]; W_+=[-W.ravel()]*2
        if innen: D[0]+=2/r[0]**2*dz          # u ~ c r^2 nahe der Achse: Integral 0..r0 von (2cr)^2/r = 2 u0^2/r0^2
        D[-1]+=g(er[-1])/(er[-1]-r[-1])*dz; D[:,0]+=g(r)*dr/(z[0]-ez[0]); D[:,-1]+=g(r)*dr/(ez[-1]-z[-1])
        return sp.csc_matrix((np.concatenate(W_+[D.ravel()]),(np.concatenate(Ri+[idx.ravel()]),np.concatenate(Co+[idx.ravel()]))),shape=(N,N))
    Lu=lap(lambda x:1/x,1); Lf=lap(lambda x:x,0); rr=r_.ravel(); u=np.zeros(N); g=np.full(N,-.1); uo=u+1
    for k in range(it):
        f=1+g; u=splu((Lu+sp.diags(V*f*f/rr)).tocsc()).solve(-V*f*f*C0/rr); Q=(C0+u)**2/rr**2
        for _ in range(3):
            f=1+g; G=Lf@g+V*rr*(f*Q+k2/2*f*(f*f-1)); H=Lf+sp.diags(V*rr*(Q+k2/2*(3*f*f-1)).clip(1e-3)); s=splu(H.tocsc()).solve(-G); g=np.clip(g+s,-1,0)
        if abs(s).max()<1e-8 and abs(u-uo).max()<1e-8: break
        uo=u.copy()
    f=1+g; E=2*pi*(u@(Lu@u)+g@(Lf@g)+(V*rr*(f*f*(C0+u)**2/rr**2+k2/4*(f*f-1)**2)).sum()); P=Pc.ravel()+u
    P=P.reshape(nr,nz); p=(P[:,nz//2-1]+P[:,nz//2])/2
    return E-2*pi/d,np.interp(.5,p,r),P,f.reshape(nr,nz),r,z
ok = n_ = 0
def chk(name, cond, info=""):
    global ok, n_
    n_ += 1; ok += bool(cond); print(("  ok   " if cond else "  FEHLER ")+name+(f"   [{info}]" if len(str(info)) else ""), flush=True)
hc, al, sig = .197327, 3*(4/3e4)**.25, .18
Q = sqrt(4/3*4*pi*al)                                     # Farbladung des Quarks, Q^2 = (4/3) 4 pi alpha_s
def raum(k2):
    s = (loes(18., k2)[0]-loes(14., k2)[0])/4/2/pi; v = sqrt(sig/(2*pi*s)); return s, v, hc/(sqrt(2)*2*pi/Q*v)
def kraft(df, k2, v, L):                                  # GeV/fm, Anteil des Magnetgesetzes, Halbmesser des halben Flusses in fm
    d = df/L; F = (loes(1.02*d, k2)[0]-loes(.98*d, k2)[0])/(.04*d); return F*v*v/hc, 2*pi/d**2/F, loes(d, k2)[1]*L
s, v, L = raum(1.); chk("A  Grenzfall: Strangspannung 2 pi v^2, exakt bekannt", abs(s-1) < .005, round(s, 4))
soll = {.05: (98, .04), .1: (92, .08), .2: (73, .16), .3: (54, .22), .5: (29, .31), .84: (12, .41), 2.: (2, .53)}
ist = {d: kraft(d, 1., v, L) for d in soll}
chk("B  Tabelle: Anteil der Magnetkraft und Halbmesser", all(abs(100*ist[d][1]-a) < 1 and abs(ist[d][2]-b) < .008 for d, (a, b) in soll.items()), {d: (round(100*x[1]), round(x[2], 2)) for d, x in ist.items()})
def r0wurzel(k2):                                          # Abstand r0 mit Kraft mal r0^2 = 1,65 (Festlegung), ausgegeben als r0 mal Wurzel sigma
    t = raum(k2); x = 1.16
    for _ in range(4):
        q = kraft(x/sqrt(sig)*hc, k2, t[1], t[2])[0]*(x/sqrt(sig)*hc)**2/hc; x *= (1.65/q)**.7
    return x
W = {k: r0wurzel(k) for k in (.063, .5, 1., 2.)}; summe = sqrt(1.65-4/3*al)
chk("C1 r0 Wurzel sigma: 1,160 im Grenzfall (Gitter 1,160(6)), sonst 1,05 bis 1,18; blosse Summe 1,10", abs(W[1.]-1.160) < .006 and 1.04 < min(W.values()) and max(W.values()) < 1.19 and abs(summe-1.105) < .01, ({k: round(float(x), 3) for k, x in W.items()}, round(summe, 3)))
chk("C2 Eindringtiefe 0,31 fm; mit der Art aus der Gittermessung 0,23 fm (gemessen 0,175)", abs(L-.305) < .005 and abs(raum(.063)[2]-.234) < .005, round(L, 3))
g = {l: sqrt(1+(l/L)**2) for l in (.05, .1, .3, .84)}
chk("D  E/pc im verdraengenden Raum: +1, +5, +40 %, dreifach", all(abs(g[l]-x) < .02 for l, x in zip(g, (1.01, 1.05, 1.40, 2.93))), {l: round(x, 2) for l, x in g.items()})
X = np.roll(np.eye(3), 1, 0); om = np.exp(2j*pi/3); Z = np.diag([1, om, om**2])
chk("E  ZX = omega XZ, |[Z,X]|^2 = 9", np.allclose(Z@X, om*X@Z) and abs(np.linalg.norm(Z@X-X@Z)**2-9) < 1e-12)
print(f"\nErgebnis: {ok}/{n_}")
