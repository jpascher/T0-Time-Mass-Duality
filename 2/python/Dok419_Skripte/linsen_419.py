#!/usr/bin/env python3
"""Rechenwerk zu Dok. 419, Teil 3: schwache Linsen. Wie stark verzerrt die Materie in den Verlaeufen aus Dok. 417 und 419 die Bilder ferner Galaxien, und welchen Wert
S8 = sigma8 (Om/0,3)^0,5 wuerde eine Durchmusterung daraus ablesen, die mit dem Lambda-Modell auswertet?
Die nichtlineare Dichte kommt aus HMcode2020 (camb): fuer jedes z ein Lambda-Verlauf mit denselben Mengen (wb, wc, ns) und einer Anfangsstaerke, die bei diesem z
dieselbe lineare Dichte ergibt wie der Verlauf. So wird fuer beide dasselbe Rezept benutzt."""
import sys, os, math, json
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import RectBivariateSpline
HIER=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HIER,os.path.join(HIER,"..","Dok417_Skripte")]
import rechenwerk_417 as W
camb=W.camb; C100=2997.92458
# Quellen: mittlere Rotverschiebung der Klassen (KiDS-Legacy, arXiv:2503.19441, Tab. 1; DES, 6 Jahre, arXiv:2602.10065, Tab. I) und gemessenes S8
KLASSEN={"KiDS-Legacy":[.335,.477,.587,.789,.940,1.224],"DES, 6 Jahre":[.41,.54,.85,1.16]}
S8MESS={"KiDS-Legacy":(.815,.016,.021),"DES, 6 Jahre":(.798,.014,.015),"HSC, 3 Jahre":(.776,.032,.033)}      # HSC: arXiv:2304.00701
ZG=np.array([0,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.6,.7,.8,.9,1.,1.15,1.3,1.5,1.75,2.,2.5,3.]); KG=np.geomspace(1e-3,20,220)      # k in 1/Mpc
def nl(h,wb,wc,ns,As,z,feedback=None):                   # nichtlineare Dichte bei einem z, k in 1/Mpc, P in Mpc^3
    p=camb.CAMBparams(); p.set_cosmology(H0=100*h,ombh2=wb,omch2=wc,mnu=0,nnu=3.044,omk=0,tau=.054); p.InitPower.set_params(As=As,ns=ns); p.set_matter_power(redshifts=[float(z)],kmax=30.)
    p.NonLinear=camb.model.NonLinear_both; p.NonLinearModel.set_params(halofit_version='mead2020_feedback' if feedback else 'mead2020',**({'HMCode_logT_AGN':feedback} if feedback else {}))
    r=camb.get_results(p); k,zz,P=r.get_nonlinear_matter_power_spectrum(hubble_units=False,k_hunit=False); i=int(np.argmin(abs(np.array(zz)-z))); return np.exp(np.interp(np.log(KG),np.log(k),np.log(P[i])))
def tafel(E,h,wb,wc,ns,As,hr=.68,feedback=None):         # P(k,z) im Verlauf E ueber gleichwertige Lambda-Verlaeufe
    om=(wb+wc)/h**2; omr=(wb+wc)/hr**2; a=np.exp(W.an); G=W.wachstum(E,om)[0]; Gr=W.wachstum(W.Ev(omr,0,0,hr),omr)[0]; q=np.interp(np.log(1/(1+ZG)),W.an,G/Gr); return np.array([nl(hr,wb,wc,ns,As*f*f,z,feedback) for z,f in zip(ZG,q)])
def verteilung(zm,z,b=.09):                              # Quellen einer Klasse: Glocke um zm mit Breite b(1+zm)
    n=np.exp(-.5*((z-zm)/(b*(1+zm)))**2)*(z>0); return n/np.trapezoid(n,z)
ELL=np.geomspace(100,1500,14)
def schub(E,h,om,P,klassen):                             # Spektren der Verzerrung fuer alle Paare von Klassen, flacher Raum
    z=np.linspace(1e-3,3.,601); f=1/np.array([E(1/(1+x)) for x in z]); chi=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(z))])*C100/h+z[0]*C100/h; S=RectBivariateSpline(ZG,np.log(KG),np.log(P),kx=3,ky=3); H=100*h/299792.458; g=[]
    for zm in klassen:
        n=verteilung(zm,z); c1=np.cumsum((n*1.)[::-1])[::-1]*(z[1]-z[0]); c2=np.cumsum((n/chi)[::-1])[::-1]*(z[1]-z[0]); g.append(1.5*om*H*H*(1+z)*chi*(c1-chi*c2))
    g=np.array(g); o=[]
    for L in ELL: k=(L+.5)/chi; Pk=np.exp(S.ev(z,np.log(np.clip(k,KG[0],KG[-1]))))*(k<KG[-1]); o.append([np.trapezoid(g[i]*g[j]/chi**2*Pk*f*C100/h,z) for i in range(len(g)) for j in range(i+1)])
    return np.array(o)                                   # (l, Paar)
def sigma8(E,h,om,tr): G=W.wachstum(E,om)[0,-1]; return float(G*math.sqrt(np.trapezoid(tr[2]*(tr[1]*W.kug(tr[0]*8/h))**2,np.log(tr[0]))))
def lambda_schub(Om,S8,klassen,h=.68,wb=.0224,ns=.967,feedback=None,_c={}):      # dasselbe fuer das Lambda-Modell mit vorgegebenem S8
    E=W.Ev(Om,0,0,h); wc=Om*h*h-wb; kn=(Om,h,wb,ns)
    if kn not in _c: _c[kn]=sigma8(E,h,Om,W.himmel(wb,wc,0.,C100/h*W.weg(E),2.1e-9,ns,300)[2])
    As=2.1e-9*(S8/math.sqrt(Om/.3)/_c[kn])**2; return schub(E,h,Om,tafel(E,h,wb,wc,ns,As,h,feedback),klassen)
def gelesen(C,ref,Om,paare):                             # S8, das eine Auswertung mit dem Lambda-Modell bei festem Om liest
    p=np.log(ref[Om,.85][:,paare]/ref[Om,.80][:,paare])/math.log(.85/.80); S=.80*np.exp(np.log(C[:,paare]/ref[Om,.80][:,paare])/p); return float(S.mean()),float(S.std())
def mittel(): g=np.array([1/q[1]**2 for q in S8MESS.values()]); m=float(sum(q[0]*w for q,w in zip(S8MESS.values(),g))/g.sum()); return m,float(g.sum()**-.5)      # die Verlaeufe liegen alle darueber, also zaehlt der Fehler nach oben
ALT=['Lambda','zwei Paare, alle drei','zwei Paare, alles frei','w0 und wa frei']; NEU=['Gleichgewicht','R* fest, Faktor 3/2, ohne Halbzyklus','Gleichgewicht, R* frei','Gleichgewicht, Faktor frei','R* fest, Faktor 3/2, Halbzyklus mit Defekt','R* fest, Halbzyklus mit Defekt','Gleichgewicht und Halbzyklus, Faktor frei','heute, alle drei, mit Defekt']
def alle_verlaeufe():                                    # Name -> (Funktion der freien Zahlen, Anpassung): Auswahl aus Dok. 417 und die neuen aus verlauf_419.py
    import verlauf_419 as V
    return {**{n:(W.M[n],W.BEST[n]) for n in ALT},**{n:(V.M[n],V.BEST[n]) for n in NEU if n in V.BEST}}
ACT,TAU=.023,.014                                        # Fehler der Linsenstaerke am Himmel (ACT) und der Anfangsstaerke aus der optischen Tiefe; in der Anpassung sind beide zu eAL zusammengefasst
FREI={'Lichtweg':('Gleichgewicht',75/74),'Faktor':('Gleichgewicht, Faktor frei',1.5),'Umkehrpunkt':('R* fest, Faktor 3/2, ohne Halbzyklus',1.),'c/R*':('Gleichgewicht, R* frei',100*W.HX)}      # je eine Bedingung des Gleichgewichts ist frei; der Lichtweg ist es immer; geforderter Wert
def groesse(k,b,fkt,p):
    import verlauf_419 as V
    if k=='c/R*': return 100*p[b["namen"].index('hR')]
    E,h=fkt(p)[:2]; a=V.epoche(E,h); L,s,_,m=V.glieder(E); return V.weg_e(E,h) if k=='Lichtweg' else (3*L*(h/V.HX)**2 if k=='Faktor' else math.sqrt((m-W.r1*W.yn/h**2)/s)/a)
def verbund(n,b,fkt,d,Sm,eS):                            # alle Messungen aus Dok. 417 und die schwachen Linsen zusammen, linear um den besten Wert. Die Anfangsstaerke darf sich im Rahmen der optischen Tiefe verschieben (delta);
    x,C=np.array(b["x"]),np.array(b["C"]); m=len(x); e=np.sqrt(np.diag(C)); D=np.eye(m)*e*.3; f=d["gelesen"]/d["nenn"]      # sie aendert Linsenstaerke und S8 zugleich
    def beides(p): M=fkt(p); om=(M[2]+M[3])/M[1]**2; tr=W.himmel(M[2],M[3],max(M[4],0.),C100/M[1]*W.weg(M[0]),math.exp(M[5])*1e-10,M[6],300)[2]; return np.array([f*sigma8(M[0],M[1],om,tr)*math.sqrt(om/.3),float(np.mean(W.linse(M[0],M[1],om,tr,W.wachstum(M[0],om))/W.RefL))])
    S0,A0=beides(x); J=np.array([(beides(x+u)-beides(x-u))/(2*u.max()) for u in D]); gS,gA=J[:,0],J[:,1]; r=A0-W.AL; H=np.zeros((m+1,m+1)); H[:m,:m]=np.linalg.inv(C)+np.outer(gA,gA)*(1/ACT**2-1/W.eAL**2); H[:m,m]=H[m,:m]=gA/ACT**2; H[m,m]=1/ACT**2+1/TAU**2; q=np.r_[r*gA*(1/ACT**2-1/W.eAL**2),r/ACT**2]
    h=np.r_[gS,S0/2]; z0=-np.linalg.solve(H,q); H1=H+np.outer(h,h)/eS**2; q1=q+h*(S0-Sm)/eS**2; z1=-np.linalg.solve(H1,q1); dchi=float((S0-Sm)**2/eS**2+q1@z1-q@z0); o=dict(S8=float(S0+h@z0),fehler=float(math.sqrt(h@np.linalg.inv(H)@h)),dchi2=dchi,abstand=math.sqrt(max(dchi,0)),ohne=float(sum(b["chi"] if "chi" in b else json.load(open(os.path.join(HIER,"..","Dok417_Skripte","werte_417.json")))[n]["chi"])))
    for k,(name,soll) in FREI.items():
        if name==n: g=np.r_[[(groesse(k,b,fkt,x+u)-groesse(k,b,fkt,x-u))/(2*u.max()) for u in D],0.]; w=groesse(k,b,fkt,x); o["frei"]=dict(groesse=k,soll=soll,ohne=[float(w+g@z0),float(math.sqrt(g@np.linalg.inv(H)@g))],mit=[float(w+g@z1),float(math.sqrt(g@np.linalg.inv(H1)@g))])
    return o
if __name__=="__main__":                                 # python3 linsen_419.py [--neu] : S8 je Verlauf, schreibt linsen_419.json, schon gerechnete bleiben stehen (eine Minute je Verlauf); danach python3 linsen_419.py --verbund : zusammen mit allen anderen Messungen
    F=os.path.join(HIER,"linsen_419.json")
    if "--verbund" in sys.argv:
        aus=json.load(open(F)); aus.pop("bedingungen",None)
        for n,(fkt,b) in alle_verlaeufe().items(): d=aus["verlaeufe"][n]; d["verbund"]=o=verbund(n,b,fkt,d,*aus["mittel"]); print(f"{n:<44s} S8 {o['S8']:.4f} +- {o['fehler']:.4f}, mit den Linsen chi^2 +{o['dchi2']:.2f} ({o['abstand']:.2f} Standardabweichungen)",o.get("frei",""),flush=True); json.dump(aus,open(F,"w"))
        sys.exit(0)
    kl,kd=KLASSEN["KiDS-Legacy"],KLASSEN["DES, 6 Jahre"]; alle=kl+kd; pa=[(i,j) for i in range(len(alle)) for j in range(i+1)]; gk=np.array([i<6 for i,j in pa]); gd=np.array([i>=6 and j>=6 for i,j in pa]); ref={(Om,S):lambda_schub(Om,S,alle) for Om in(.30,.33) for S in(.80,.85)}
    Sm,eS=mittel(); aus=json.load(open(F)) if os.path.exists(F) and "--neu" not in sys.argv else dict(verlaeufe={}); aus.update(messung=S8MESS,mittel=[Sm,eS],empfindlichkeit=float(np.log(ref[.30,.85]/ref[.30,.80]).mean()/math.log(.85/.80)))
    for name,(fkt,b) in alle_verlaeufe().items():
        if name in aus["verlaeufe"]: continue
        x,Cx=np.array(b["x"]),np.array(b["C"]); tr=lambda M:W.himmel(M[2],M[3],max(M[4],0.),C100/M[1]*W.weg(M[0]),math.exp(M[5])*1e-10,M[6],300)[2]
        def nenn(x): M=fkt(x); om=(M[2]+M[3])/M[1]**2; return sigma8(M[0],M[1],om,tr(M))*math.sqrt(om/.3)
        M=fkt(x); om=(M[2]+M[3])/M[1]**2; s0=nenn(x); C=schub(M[0],M[1],om,tafel(M[0],M[1],M[2],M[3],M[6],math.exp(M[5])*1e-10),alle); L=[gelesen(C,ref,Om,g) for Om in(.30,.33) for g in(gk,gd)]; s=float(np.mean([q[0] for q in L])); e=np.sqrt(np.diag(Cx)); G=np.array([(nenn(x+d)-nenn(x-d))/(2*d.max()) for d in np.eye(len(x))*e*.3])*s/s0; es=float(math.sqrt(G@Cx@G)); d=s-Sm; v=es*es+eS*eS
        aus["verlaeufe"][name]=dict(Om=om,h=M[1],nenn=s0,gelesen=s,spanne=[min(q[0] for q in L),max(q[0] for q in L)],streuung=max(q[1] for q in L),fehler=es,sigma=d/math.sqrt(v),dchi2=d*d/v,einzeln={n:(s-q[0])/math.hypot(es,q[1] if s>q[0] else q[2]) for n,q in S8MESS.items()},weg=W.phase(M[0])); print(name,{k:(round(v_,4) if isinstance(v_,float) else v_) for k,v_ in aus["verlaeufe"][name].items() if k in('nenn','gelesen','fehler','sigma','dchi2')},flush=True)
        json.dump(aus,open(F,"w"))
