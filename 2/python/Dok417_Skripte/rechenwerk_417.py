"""Rechenwerk zu Dok. 417, auch von Dok. 418 bis 420 benutzt: Verlauf, Entfernungen, Hintergrundstrahlung (camb), Wachstum, Linsen, Messwerte, Hoefe,
sichtbare Materie im Bullet Cluster. Gerechnet wird mit dem Verlauf im Gleichgewicht (Dok. 419). Quellen der Messwerte stehen in pruef_417_ladung.py. Hat ein Verlauf E das Merkmal E.k, so ist der Raum gekruemmt
(E.k = (R_H/R)^2) und die Entfernungen sind R sin(chi/R); ohne das Merkmal ist er flach."""
import json, math, os
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, least_squares
try: import camb; from camb import model as cm
except ImportError: camb=None
HIER=os.path.dirname(os.path.abspath(__file__)); hier=lambda *p:os.path.join(HIER,*p)

# ---------------------------------------------------------------- Rechenwerk
c0=299792458.; OLh2=4.15e-5; HX=.6682                      # Licht und Neutrinos; c/R* aus xi in 100 km/s/Mpc (Dok. 309); so gross ist H in genau einer Epoche, nicht heute (Dok. 408)
r1=2.473e-5*.2271*1.0147; yn=.000644/r1; NU=r1*(math.sqrt(1+yn*yn)-1)      # eine Neutrinosorte mit 0,06 eV: frueh wie Licht, spaet wie Materie, zieht sich nicht zusammen
def Ev(m,k1,k2,h,L=None):                                 # Verlauf E = H/H0; m: gewoehnliche Materie und Ladung, k1: Spiegelbild, k2: Integrationskonstante g, L: konstantes Glied
    r=OLh2/h**2; q=r1/h**2; L=1-m-k1-k2-r-NU/h**2 if L is None else L; return lambda a:math.sqrt(max(m/a**3+k1/a+k2/a**2+(r+q*(math.sqrt(1+(a*yn)**2)-1))/a**4+L,1e-9))
def Ew(om,w0,wa,h):                                       # veraenderliche Dunkle Energie w0 + wa (1 - a), zum Vergleich
    r=OLh2/h**2; q=r1/h**2; L=1-om-r-NU/h**2; return lambda a:math.sqrt(om/a**3+(r+q*(math.sqrt(1+(a*yn)**2)-1))/a**4+L*a**(-3*(1+w0+wa))*math.exp(-3*wa*(1-a)))
phase=lambda E:2*quad(lambda v:1/(v**3*E(v*v)),1e-6,1,limit=400)[0]/math.pi      # Lichtweg seit dem Anfang in pi R_H
weg=lambda E,z=1090.:2*quad(lambda v:1/(v**3*E(v*v)),math.sqrt(1/(1+z)),1,limit=600)[0]
def koeff415(A,g,h): OL=OLh2/h**2; n=(A+1/A+g)/(1-OL*(1+A**-4)-NU/h**2); return A/n,1/(A*n),g/n        # Dok. 415: ein Umkehrpunkt; m, k1, g
A415=lambda g,h:brentq(lambda A:phase(Ev(*koeff415(A,g,h),h))-1,.35,1.2,xtol=1e-9)
rest=lambda om,k1,h,L=1/3:1-om-k1-(OLh2+NU)/h**2-L                                     # g aus der Summe eins
halbk1=lambda om,h:brentq(lambda k1:phase(Ev(om,k1,rest(om,k1,h),h))-1,-1.2,2.5,xtol=1e-7)
def gleichgewicht(om,h):                                 # Spiegelbild und g im Gleichgewicht, wenn heute H0 = 100 h und die Materie om ist (Dok. 419): Faktor 3/2 und Umkehrpunkt der Materie in der Epoche H = c/R*
    import sys; sys.path.insert(0,hier("..","Dok419_Skripte")); import verlauf_419 as V; k1=om/V.a_gleich(om,h,1.5)**2; return om,k1,V.rest(om,k1,h,V.stern(h,1.5))
D_=[(.510,13.588,.167,21.863,.425,-.459),(.706,17.351,.177,19.455,.330,-.404),(.934,21.576,.152,17.641,.193,-.416),(1.321,27.601,.318,14.176,.221,-.434),(1.484,30.512,.760,12.817,.516,-.500),(2.330,38.988,.531,8.632,.101,-.431)]
Cb=np.zeros((13,13)); dv=[]
for i,(_,a_,sa,b_,sb,r_) in enumerate(D_): Cb[2*i,2*i]=sa**2; Cb[2*i+1,2*i+1]=sb**2; Cb[2*i,2*i+1]=Cb[2*i+1,2*i]=r_*sa*sb; dv+=[a_,b_]
Cb[12,12]=.075**2; dv=np.array(dv+[7.942]); Wb=np.linalg.cholesky(np.linalg.inv(Cb)).T; zb=np.array([d[0] for d in D_])
S_=json.load(open(hier("..","Dok415_Skripte","sn_pantheonplus_komprimiert.json"))); zn,mn,Fs=np.array(S_['z']),np.array(S_['m']),np.array(S_['F']); one=np.ones(len(zn)); Ws=np.linalg.cholesky(Fs).T; zg=np.linspace(0,2.4,1201)
def kruemm(q,E):                                         # Winkelentfernung zum Weg q (in R_H)
    k=getattr(E,'k',0.); return np.sin(q*math.sqrt(k))/math.sqrt(k) if k>1e-9 else (np.sinh(q*math.sqrt(-k))/math.sqrt(-k) if k<-1e-9 else q)
def spaet(E,h,rd):                                       # DESI DR2 und Pantheon+
    f=1/np.array([E(1/(1+z)) for z in zg]); M=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(zg))]); dh=c0/1e3/(100*h)/rd; m=np.empty(13); m[:12:2]=kruemm(np.interp(zb,zg,M),E)*dh; m[1:12:2]=dh/np.array([E(1/(1+z)) for z in zb]); q_=kruemm(np.interp(.295,zg,M),E); m[12]=(.295*q_*q_/E(1/1.295))**(1/3)*dh
    r=mn-5*np.log10((1+zn)*kruemm(np.interp(zn,zg,M),E)); r=r-(r@Fs@one)/(one@Fs@one); return Wb@(dv-m),Ws@r
def himmel(wb,wc,wrest,DMs,As,ns,lmax=2000):             # Spektrum bei gegebener Entfernung DMs; wrest treibt den Verlauf, zieht sich aber nicht zusammen; Neutrinomasse, k1 und g sind vor der Entkopplung vernachlaessigbar (unter 0,02 %)
    DMc=lambda h:c0/1e5/h*2*quad(lambda v:1/(v*math.sqrt((wb+wc+wrest)/h**2/v**2+OLh2/h**2/v**4+(1-(wb+wc+wrest)/h**2-OLh2/h**2)*v**4)),math.sqrt(1/1091),1,limit=400)[0]
    h=brentq(lambda h:DMc(h)-DMs,.3,1.6,xtol=1e-8); p=camb.CAMBparams(); p.set_cosmology(H0=100*h,ombh2=wb,omch2=wc,mnu=0,nnu=3.044,omk=0,tau=.054)
    if wrest>1e-6: a=np.geomspace(1e-7,1,800); OX=1-(wb+wc)/h**2-OLh2/h**2; rx=wrest/h**2; p.set_dark_energy_w_a(a,np.clip(-1+rx*a**-3/(rx*a**-3+OX-rx),-.99999,.99999),dark_energy_model='fluid')
    p.InitPower.set_params(As=As,ns=ns); p.set_for_lmax(lmax,lens_potential_accuracy=0); p.set_matter_power(redshifts=[20.],kmax=3.); p.NonLinear=cm.NonLinear_none
    r=camb.get_results(p); D=r.get_cmb_power_spectra(p,CMB_unit='muK',spectra=['total'])['total'][:,0]; T=r.get_matter_transfer_data().transfer_data; k=T[0,:,0]*h; i=int(np.argmin(np.abs(np.array(p.Transfer.PK_redshifts[:p.Transfer.PK_num_redshifts])-20.)))
    return D,r.get_derived_params()['rdrag'],(k,(wb*T[cm.Transfer_b-1,:,i]+wc*T[cm.Transfer_cdm-1,:,i])/(wb+wc)*k**2,As*(k/.05)**(ns-1))
LLn=np.array([60,100,150,200,300,400]); an=np.linspace(math.log(1/21),0,241); zn_=np.concatenate([1/np.exp(an)[::-1]-1,np.geomspace(20.5,1090,120)]); kug=lambda x:3*(np.sin(x)-x*np.cos(x))/x**3
def wachstum(E,om):                                      # ab z = 20 wachsen alle Wellen gleich; dort ist das Licht nicht mehr wichtig
    d=an[1]-an[0]; a0=math.exp(an[0]); y=np.array([1.,(-1+math.sqrt(1+24*om*a0**-3/E(a0)**2))/4]); G=[y]
    def f(l,y): a=math.exp(l); e=1e-3; return np.array([y[1],-(2+(math.log(E(a*(1+e)))-math.log(E(a*(1-e))))/(2*e))*y[1]+1.5*om*a**-3/E(a)**2*y[0]])
    for l in an[:-1]: k1=f(l,y); k2=f(l+d/2,y+d/2*k1); k3=f(l+d/2,y+d/2*k2); k4=f(l+d,y+d*k3); y=y+d/6*(k1+2*k2+2*k3+k4); G.append(y)
    return np.array(G).T
def linse(E,h,om,tr,G):
    k,dm,P=tr; z=zn_; a=1/(1+z); g=np.where(z<=20,np.interp(np.log(a),an,G[0]),a*21); H=100*h/299792.458; Ez=np.array([E(x) for x in a]); chi=np.concatenate([[0],np.cumsum((1/Ez[1:]+1/Ez[:-1])/2*np.diff(z))])/H; cs=chi[-1]; K=lambda q:kruemm(q*H,E)/H; o=[]; lk=np.log(k); s=np.log(2*math.pi**2/k**3*P*dm**2)
    for L in LLn: Pk=np.exp(np.interp(np.log((L+.5)/np.maximum(K(chi[1:]),1e-6)),lk,s,left=-700,right=-700)); o.append(np.trapezoid((1.5*om*H*H/a[1:]*K(cs-chi[1:])/K(cs))**2*Pk*g[1:]**2,chi[1:]))
    return np.array(o)
AL,eAL=1.013,math.hypot(.023,.014)                       # ACT DR6; dazu die Unsicherheit der Amplitude aus der optischen Tiefe
fs8=[(.15,.53,.16),(.38,.497,.045),(.51,.459,.038),(.70,.473,.041),(.85,.315,.095),(1.48,.462,.045)]
ll=np.arange(30,2001); DN=ll*(ll+1)*(33*math.pi/10800)**2*np.exp(ll*(ll+1)*(7.*math.pi/10800)**2/(8*math.log(2)))/(2*math.pi)
if camb:                                                 # Bezug: Planck-Parameter, mit derselben Neutrinomasse
    _o=(.022383+.12011)/.6732**2; _E=Ev(_o,0,0,.6732); Ref=himmel(.022383,.12011,0.,c0/1e5/.6732*weg(_E),2.1005e-9,.96605)[0]; RefL=linse(_E,.6732,_o,himmel(.022383,.12011,0.,c0/1e5/.6732*weg(_E),2.1005e-9,.96605)[2],wachstum(_E,_o)); w_=np.sqrt(.57*(2*ll+1)/2)/(Ref[30:2001]+DN)
def rechne(E,h,wb,wc,wr,lA,ns,voll=False):
    D,rd,tr=himmel(wb,wc,max(wr,0.),c0/1e5/h*float(kruemm(weg(E),E)),math.exp(lA)*1e-10,ns); b,s=spaet(E,h,rd); om=(wb+wc)/h**2; G=wachstum(E,om); AA=float(np.mean(linse(E,h,om,tr,G)/RefL)); R=np.concatenate([w_*(D[30:2001]-Ref[30:2001]),b,s,[(AA-AL)/eAL]])
    if not voll: return R
    s8=math.sqrt(np.trapezoid(tr[2]*(tr[1]*kug(tr[0]*8/h))**2,np.log(tr[0]))); fs=[float(s8*np.interp(-math.log(1+z),an,G[1])) for z,_,_ in fs8]
    return dict(D=[round(float(x),1) for x in D[:2001]],rd=rd,A=AA,chi=[float(np.sum(R[:1971]**2)),float(b@b),float(s@s),float(R[-1]**2)],s8=float(s8*G[0,-1]),fs8=fs,phase=phase(E))
M={ # Verlauf: Funktion der freien Zahlen
 'Lambda':lambda p:(Ev(p[0],0,0,p[1]),p[1],p[2],p[0]*p[1]**2-p[2],0.,p[3],p[4]),
 'w0 und wa frei':lambda p:(Ew(*p[:4]),p[3],p[4],p[0]*p[3]**2-p[4],0.,p[5],p[6]),
 'nur gewoehnliche Materie':lambda p:(lambda q:(Ev(*q,p[1]),p[1],p[2],1e-6,q[0]*p[1]**2-p[2],p[3],p[4]))(koeff415(A415(p[0],p[1]),p[0],p[1])),
 'ein gemeinsamer Umkehrpunkt':lambda p:(lambda q:(Ev(*q,p[1]),p[1],p[2],p[3]*p[1]**2,(q[0]-p[3])*p[1]**2-p[2],p[4],p[5]))(koeff415(A415(p[0],p[1]),p[0],p[1])),
 'zwei Paare, alles frei':lambda p:(Ev(p[0],p[1],p[2],p[3]),p[3],p[4],p[0]*p[3]**2-p[4],0.,p[5],p[6]),
 'Gleichgewicht':lambda p:(Ev(p[0],p[1],p[2],p[3]),p[3],p[4],p[0]*p[3]**2-p[4],0.,p[5],p[6]),      # hier ausgeschrieben; frei sind Om, h, wb, lnA und ns, Spiegelbild und g folgen daraus (gleichgewicht)
 'Gleichgewicht, Anteil frei':lambda p:(lambda q:(Ev(*q,p[1]),p[1],p[3],p[2]*p[1]**2-p[3],(p[0]-p[2])*p[1]**2,p[4],p[5]))(gleichgewicht(p[0],p[1])),      # was sich zusammenzieht (p[2]) unabhaengig von dem, was den Verlauf treibt
 'zwei Paare, alle drei':lambda p:(lambda k1:(Ev(p[0],k1,rest(p[0],k1,HX),HX),HX,p[1],p[0]*HX**2-p[1],0.,p[2],p[3]))(halbk1(p[0],HX))}      # fuer Dok. 419: Halbzyklus ohne Defekt, Faktor 1 und H = c/R* fuer heute verlangt
FREI={'Gleichgewicht':5}                                 # Anzahl freier Zahlen, wo sie nicht die Laenge von x ist
BEST=json.load(open(hier("anpassung_417.json")))          # beste Werte, Fehler und Kovarianz aller Anpassungen (--gross rechnet sie nach; Gleichgewicht aus verlauf_419.py)

def abl(n,f):                                             # abgeleitete Groesse mit Fehler
    x,C=np.array(BEST[n]["x"]),np.array(BEST[n]["C"]); e=np.sqrt(np.diag(C)); G=np.array([(f(x+d)-f(x-d))/(2*np.max(d)) for d in np.eye(len(x))*e*.3]); return f(x),math.sqrt(G@C@G)

# ---------------------------------------------------------------- Zahlen aus dem Verlauf im Gleichgewicht
MX='Gleichgewicht'; MA='zwei Paare, alle drei'
Om,k1,g,H0,wb0,lA0,ns0=BEST[MX]["x"]; Lk=1.5*(HX/H0)**2/3; ob=wb0/H0**2; Or=OLh2/H0**2; V_=(Om-ob)/ob; fc=V_/(1+V_); EX=Ev(Om,k1,g,H0)      # V_: Ladung je gewoehnlicher Materie, fc: Anteil der Ladung an der ganzen Masse
Gk=4.30091e-6; rhoc=277.5*H0*H0; ein=1e6/3.0856776e19     # kpc, km/s, Sonnenmassen; kritische Dichte heute je kpc^3; (km/s)^2/kpc in m/s^2
mu=lambda x:np.log(1+x)-x/(1+x)
def c200(M,z=0): return 10**(.520+.385*math.exp(-.617*z**1.21)+(-.101+.026*z)*math.log10(M*H0/1e12))      # Schaerfe der Hoefe, Dutton & Maccio 2014

# ---------------------------------------------------------------- Bullet Cluster (z = 0,296), Ursprung in der noerdlichen Hauptgalaxie, x nach Westen, kpc
Sc=3.0e9; zc=.296; E2=EX(1/(1+zc))**2; rhoz=rhoc*E2
sk=4.41; cd=math.cos(math.radians(55.945)); O=[((35.3-u_)*15*cd*sk,(w_1+56.3)*sk) for u_,w_1 in((35.3,-56.3),(30.2,-35.9),(16.0,-35.1),(21.2,-30.0))]   # Hauptgalaxie Nord, grosses Gas, kleine Galaxien, kleines Gas (Clowe et al. 2006, Tab. 2)
SUED=(-109.,-130.)                                        # suedliche Hauptgalaxie: 170 kpc entfernt, Achse 50 Grad gegen Ost-West (Cho et al. 2025)
Mg,Mst=np.array([5.5,6.6,2.7,5.8])*1e12,np.array([.54,.23,.58,.12])*1e12; rr=np.geomspace(.5,4000,1500); RR=np.geomspace(1,3000,400); tt=np.linspace(0,1,1500)**2*4000
proj=lambda rho:np.array([2*np.trapezoid(np.interp(np.sqrt(R*R+tt*tt),rr,rho,right=0),tt) for R in RR]); beta=lambda rc,b,rt:(1+rr**2/rc**2)**(-1.5*b)*np.exp(-(rr**2/rt**2)**2)
bx=np.arange(-700,1300,5.); by=np.arange(-700,800,5.); BX,BY=np.meshgrid(bx,by,indexing='ij'); dist=lambda o:np.hypot(BX-o[0],BY-o[1]); feld=lambda S,o:np.interp(dist(o),RR,S)
def masse(S,o,R=100.): m=np.any([dist(q)<=R for q in(o if isinstance(o,list) else [o])],axis=0); return float(S[m].sum()*25)      # S in Sonnenmassen je kpc^2; Kreis um o oder Vereinigung mehrerer Kreise
TB=[(200.,.7,1200.,1),(60.,.7,300.,3),(120.,.8,900.,0),(80.,.8,500.,2)]; FF=[feld(proj(beta(*q[:3])),O[q[3]]) for q in TB]; lg=lambda f,b:np.linalg.lstsq(np.array([[masse(q,o) for q in f] for o in O]),b,rcond=None)[0]; ww=[*lg(FF[:2],Mg),*lg(FF[2:],Mst)]
tot=[w_1*np.trapezoid(4*np.pi*rr**2*beta(*q[:3]),rr) for w_1,q in zip(ww,TB)]; gas=sum(w_1*f for w_1,f in zip(ww[:2],FF[:2])); sicht=gas+sum(w_1*f for w_1,f in zip(ww[2:],FF[2:]))     # Gas gross, Gas klein, Sterne gross, Sterne klein
def hof(M,c): r2=(3*M/(4*math.pi*200*rhoz))**(1/3); rs=r2/c; return np.where(rr<r2,M/(4*math.pi*mu(c)*rs**3)/((rr/rs)*(1+rr/rs)**2),0)      # ruhender Hof
def ruhend(Mk,oh=None):                                   # Flaechendichte mit ruhenden Hoefen; Mk: ganze Masse des kleinen Haufens, None: nur aus seinem Rest an sichtbarer Materie
    m2=V_*(tot[1]+tot[3]) if Mk is None else Mk*fc; m1=V_*sum(tot)-m2; return sicht+feld(proj(hof(m1,c200(m1/fc,zc))),oh or O[0])+feld(proj(hof(m2,c200(m2/fc,zc))),O[2]),m1,m2
MESS=dict(m250=((1.59,.14),(1.67,.14),(.87,.13)),m150=((1.37,.12),(.58,.07)),gas=(.12,.10,.10,.16,.15))      # 1e14 Sonnenmassen in 250 kpc um Nord, Sued, klein (Cha et al. 2025); in 150 kpc: beide Kreise des Hauptteils, klein (Cho et al. 2025); Gasanteil in 250 kpc um Nord, Sued, klein, grosses und kleines Gas (Rihtarsic et al. 2026)
def werte(S): return dict(m250=[masse(S,o,250.)/1e14 for o in(O[0],SUED,O[2])],m150=[masse(S,[O[0],SUED],150.)/1e14,masse(S,O[2],150.)/1e14],gas=[masse(gas,o,250.)/masse(S,o,250.) for o in(O[0],SUED,O[2],O[1],O[3])])

# ---------------------------------------------------------------- Galaxien
A0=1.033e-10/ein
def Mhof(Mst):                                            # Masse des Hofs aus der Zahl der Galaxien (Moster et al. 2013, Gl. 2)
    f=lambda M_:2*.0351*M_/((M_/10**11.59)**-1.376+(M_/10**11.59)**.608); lo,hi=1e8,1e16
    for _ in range(80): m=math.sqrt(lo*hi); lo,hi=(m,hi) if f(m)<Mst else (lo,m)
    return m
def ladung(M_,r,f=1.): c=f*c200(M_); r2=(3*M_/(4*math.pi*200*rhoc))**(1/3); return fc*M_*mu(r*c/r2)/mu(c)      # Ladung innerhalb r, f: Faktor auf die Schaerfe
def umkehr(m,r,f=1.):
    lo,hi=1e6,1e16
    for _ in range(80): M_=math.sqrt(lo*hi); lo,hi=(M_,hi) if ladung(M_,r,f)<m else (lo,M_)
    return M_
def sparc():                                              # je Punkt: gemessene Beschleunigung, die der sichtbaren Materie, mit Ladung nach Sternen, nach mittlerem Anteil, sichtbare Masse, Radius, Hofmassen
    zeilen=[]; gal=[]
    for q in json.load(open(hier("..","Dok416_Skripte","sparc_153.json"))).values():
        R,Vo,eV,Vg,Vd,Vb,Sd=np.array(q['d']).T; VN=Vg*abs(Vg)+.6*Vd**2+.84*Vb**2; i=len(R)-1; Ms=max((.6*Vd[i]**2+.84*Vb[i]**2)*R[i]/Gk,1e5); Mb=max(VN[i],1e-9)*R[i]/Gk; Mh=Mhof(Ms); need=Vo[i]**2*R[i]/Gk-Mb; gal.append((Mb,umkehr(need,R[i]) if need>0 else 0.))
        for r,v,e,n in zip(R,Vo,eV,VN):
            if e/v<.1 and n>0: aN=n/r; zeilen.append((v*v/r,aN,aN+Gk*float(ladung(Mh,r))/r**2,aN+Gk*float(ladung((1+V_)*Mb,r))/r**2,Mb,r,Mh,(1+V_)*Mb))
    return np.array(zeilen).T,np.array(gal)
