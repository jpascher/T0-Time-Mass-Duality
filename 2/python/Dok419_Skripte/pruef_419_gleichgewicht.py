#!/usr/bin/env python3
"""Pruefskript zu Dok. 419: Der Massenlauf im Gleichgewicht. Die Bedingungen des Verlaufs in der Epoche H = c/R* (Dok. 408), schwache Linsen, geschlossener Raum. Messwerte dienen nur dem Vergleich.
Quellen: Hintergrundstrahlung, DESI DR2, Pantheon+ und Linsenstaerke wie in Dok. 417 (../Dok417_Skripte/rechenwerk_417.py); S8 nach KiDS-Legacy (arXiv:2503.19441), DES 6 Jahre (arXiv:2602.10065)
und HSC 3 Jahre (arXiv:2304.00701); D_l und S_1/2 nach Planck 2018 V und VII (arXiv:1907.12875, 1906.02552, Tab. 11); Karte WMAP 7 Jahre (arXiv:1001.4744; Baender V und W auf Nside 32 aus dem
Paket healpy, hier wmap7_nside32.npz).
Die langen Rechnungen stehen in verlauf_419.py (Anpassungen, rund eine halbe Stunde), linsen_419.py (eine halbe Stunde) und winkel_419.py (Suche am Himmel, rund eine Stunde); von ihnen wird hier das
gespeicherte Ergebnis gelesen (anpassung_419.json, linsen_419.json, winkel_419.json). Alles andere wird neu gerechnet. Braucht numpy, scipy, sympy und fuer einen Teil camb; ohne camb nimmt es die
gespeicherten Werte. Rund zwei Minuten."""
import json, math, os, sys
import numpy as np, sympy as sp
HIER=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HIER); lade=lambda n:json.load(open(os.path.join(HIER,n))); n_ok=n_all=0
import verlauf_419 as V, winkel_419 as A
W=V.W
def check(name, ok, info=""):
    global n_ok,n_all
    n_all+=1; n_ok+=bool(ok); print(("OK   " if ok else "FEHL ")+name+(f"   [{info}]" if info else ""),flush=True)
B=V.BEST; chi=lambda n:sum(B[n]['chi']); w=lambda n,k:B[n]['werte'][k]; F='nichts vorgegeben'; G='Gleichgewicht'

print("--- 1 Drei Bedingungen, eine Epoche")
print(f"     ohne Vorgabe: H = c/R* in {w(F,'zeit_epoche')[0]:.2f} +- {w(F,'zeit_epoche')[1]:.2f} Mrd. Jahren, Lichtweg bis dahin {w(F,'weg_epoche')[0]:.4f} +- {w(F,'weg_epoche')[1]:.4f} pi R*")
E=W.M['zwei Paare, alles frei'](B[F]['x']); a=V.epoche(E[0],E[1]); check("H faellt monoton, also gibt es genau eine Epoche mit H = c/R*", np.all(np.diff([E[0](q) for q in np.geomspace(1e-3,50,400)])<0) and abs(E[1]*E[0](a)/V.HX-1)<1e-8, f"Groesse {a:.3f}")
z=w(F,'weg_epoche'); check("ohne Vorgabe ist der Lichtweg in dieser Epoche der Halbzyklus mit Defekt, 75/74; ohne Defekt fehlen mehr als zwei Standardabweichungen", abs(z[0]-75/74)<.3*z[1] and (z[0]-1)/z[1]>2.2, f"{(z[0]-75/74)/z[1]:+.1f} und {(z[0]-1)/z[1]:+.1f}")
check("fuer heute verlangt, gehen die drei Bedingungen auch mit Defekt nicht auf", chi('heute, alle drei, mit Defekt')-chi(F)>20, f"chi^2 {chi('heute, alle drei, mit Defekt'):.1f}")

print("--- 2 Das Gleichgewicht")
q,rho,Lam,R=sp.symbols('w rho Lambda R',positive=True); s=sp.solve([rho+Lam/3-1/R**2,-(1+3*q)*rho/2+Lam/3],[rho,Lam],dict=True)[0]; k=sp.simplify(s[Lam]*R**2)      # rho steht fuer 8 pi G rho/3
check("Einsteins statische Loesung: Lambda R^2 = (1 + 3w)/(1 + w), Staub 1, Licht 3/2", sp.simplify(k-(1+3*q)/(1+q))==0 and k.subs(q,0)==1 and k.subs(q,sp.Rational(1,3))==sp.Rational(3,2))
y,x,r,g=sp.symbols('y x r g',positive=True); H2=x*(1/y**3+1/y)+sp.Rational(1,2)+g/y**2+r/y**4; H2=H2.subs(g,sp.solve(H2.subs(y,1)-1,g)[0]); U=(1+y**2)/2+x*(1-y)**2/y+r*(1-y**2)/y**2
check("Verlauf: zwei Paare, Faktor 3/2, Materie und Spiegelbild gleich gross bei y = 1 und dort H = c/R* geben die angegebene Form", sp.simplify(y**2*H2-U)==0)
Mt=x*(1-y)**2/y; check("der Beitrag der Materie verschwindet bei y = 1 samt Ableitung und bleibt beim Tausch von y und 1/y gleich", Mt.subs(y,1)==0 and sp.diff(Mt,y).subs(y,1)==0 and sp.simplify(Mt.subs(y,1/y)-Mt)==0)
print("     ohne Vorgabe: Umkehrpunkt der Materie durch m* %.2f +- %.2f, Faktor %.2f +- %.2f"%(*w(F,'umkehr'),*w(F,'kappa_stern')))
check("beide sind schon ohne Vorgabe vertraeglich mit 1 und 3/2", abs(w(F,'umkehr')[0]-1)<w(F,'umkehr')[1] and abs(w(F,'kappa_stern')[0]-1.5)<w(F,'kappa_stern')[1])
P=V.M[G](B[G]['x']); a=V.epoche(P[0],P[1]); X=w(G,'materie')[0]; r0=W.OLh2/V.HX**2/a**4; f=lambda t:X*(1-t)**2/t**3+(1+t*t)/(2*t*t)+r0*(1-t*t)/t**4
check("die Form mit x = 0,290 und dem Licht von heute gibt den angepassten Verlauf auf 0,3 % wieder (Rest: Masse der Neutrinos)", max(abs(P[0](t*a)**2*(P[1]/V.HX)**2/f(t)-1) for t in(.05,.2,.5,.9,1.,1.4))<4e-3 and abs(X-.290)<.0015, f"x = {X:.4f}, r = {r0:.1e}")
o=V.loese(lambda o:V.weg_gleich(o,P[1],1.5)-1/V.K,.27,.36,5); check("die Menge der Materie folgt aus dem Halbzyklus", abs(o-(P[2]+P[3])/P[1]**2)<1e-6, f"heute {o:.4f}")

print("--- 3 Vergleich mit den Messungen")
for n,b in B.items(): print(f"     {n:<42s} {len(b['x'])} Zahlen, chi^2 "+" ".join("%5.1f"%q for q in b['chi'])+f"  Summe {chi(n):5.1f}  H0 {w(n,'H0')[0]:.2f} +- {w(n,'H0')[1]:.2f}")
LA=44.3
if W.camb:
    c=W.rechne(*P,voll=True)['chi']; check("chi^2 des Gleichgewichts neu gerechnet", abs(sum(c)-chi(G))<.05, f"{sum(c):.2f}"); L=sum(W.rechne(*W.M['Lambda'](W.BEST['Lambda']['x']),voll=True)['chi']); check("Lambda-Modell neu gerechnet: 44,3", abs(L-LA)<.05, f"{L:.2f}"); LA=L
check("das Gleichgewicht passt um 10 besser als das Lambda-Modell, mit vier statt fuenf freien Zahlen", 9.8<LA-chi(G)<10.6 and len(B[G]['x'])==4, f"{LA-chi(G):.1f}")
check("seine drei Bedingungen kosten gegenueber dem freien Verlauf weniger als 1", 0<chi(G)-chi(F)<1, f"{chi(G)-chi(F):.2f}")
z1,z2,z3=w('Gleichgewicht, Lichtweg frei','weg_epoche'),w('Gleichgewicht, Faktor frei','kappa_stern'),w('R* fest, Faktor 3/2, Halbzyklus mit Defekt','umkehr'); print("     gelten die beiden anderen: Lichtweg %.4f +- %.4f, Faktor %.3f +- %.3f, Umkehrpunkt %.3f +- %.3f"%(*z1,*z2,*z3))
check("jede Bedingung trifft, wenn die beiden anderen gelten", abs(z1[0]-75/74)<1.2*z1[1] and abs(z2[0]-1.5)<1.2*z2[1] and abs(z3[0]-1)<1.2*z3[1])
check("Faktor 1 und Halbzyklus ohne Defekt scheiden im Gleichgewicht aus", (z2[0]-1)/z2[1]>5 and (z1[0]-1)/z1[1]>5, f"{(z2[0]-1)/z2[1]:.0f} und {(z1[0]-1)/z1[1]:.0f} Standardabweichungen")
b=B['Gleichgewicht, R* frei']; i=b['namen'].index('hR'); hr,eh=100*b['x'][i],100*math.sqrt(b['C'][i][i]); check("mit freier Laenge verlangen die Messungen c/R* wie aus xi, 66,82", abs(hr-66.82)<1.2*eh and eh<.4, f"{hr:.2f} +- {eh:.2f}")
from scipy.optimize import least_squares
def cpl(E,h):                                            # w0 und wa, die eine uebliche Auswertung faende, wie in Dok. 417
    Or=W.OLh2/h**2; mock=lambda F:np.array([c for z in W.zb for c in(W.weg(F,z),1/F(1/(1+z)))]+[W.weg(F)]); Wc=np.zeros((13,13)); Wc[:12,:12]=W.Wb[:12,:12]; Wc[12,12]=1/(3e-4*W.weg(E)*30); m0=mock(E)*30.
    def c(p): om,w0,wa,f=p; F=lambda a:math.sqrt(om/a**3+Or/a**4+(1-om-Or)*a**(-3*(1+w0+wa))*math.exp(-3*wa*(1-a))); return Wc@(mock(F)*30.*f-m0)
    return least_squares(c,[.31,-.9,-.3,1.]).x[1:3]
w0,wa=cpl(P[0],P[1]); check("in der ueblichen Beschreibung w0 = -0,86 und wa = -0,30; gemessen -0,84 +- 0,06 und -0,62 (+0,22 -0,19)", abs(w0+.86)<.01 and abs(wa+.30)<.01, f"{w0:.3f}, {wa:.3f}")

print("--- 4 Schwache Linsen (gespeichert)")
Bl=lade("linsen_419.json"); Sm,eS=Bl["mittel"]; v=Bl["verlaeufe"]
o={n:d["verbund"] for n,d in v.items()}; su=lambda n:o[n]["ohne"]+o[n]["dchi2"]
for n,d in o.items(): print("     %-42s S8 gelesen %.3f +- %.3f, %.1f Standardabweichungen, chi^2 %.1f -> %.1f"%(n,d["S8"],d["fehler"],d["abstand"],d["ohne"],su(n)))
check("Mittel der drei Durchmusterungen 0,803 +- 0,010", abs(Sm-.8025)<.001 and abs(eS-.0100)<.0003)
check("Gegenprobe: aus den Bildern des Lambda-Modells wird sein eigenes S8 gelesen, auf 1 %", abs(v["Lambda"]["gelesen"]/v["Lambda"]["nenn"]-1)<.01)
check("die Linsen sehen weniger Struktur als das Gleichgewicht, um 2,8 Standardabweichungen; der Vorsprung vor dem Lambda-Modell schrumpft auf 2,7", abs(o[G]["abstand"]-2.85)<.05 and abs(su("Lambda")-su(G)-2.7)<.1, f"{o[G]['abstand']:.2f}; {su('Lambda'):.1f} gegen {su(G):.1f}")
z={d["frei"]["groesse"]:(d["frei"]["mit"],d["frei"]["soll"],su(n)) for n,d in o.items() if "frei" in d}; print("     je eine Bedingung frei, mit Linsen: "+", ".join("%s %.4g +- %.2g statt %.5g (chi^2 %.1f)"%(k,*m,q,c) for k,(m,q,c) in z.items()))
check("jede der vier Bedingungen rueckt mit den Linsen um gut zwei Standardabweichungen von ihrem Wert ab, chi^2 bleibt bei gut 37", len(z)==4 and all(1.9<abs(m[0]-q)/m[1]<2.4 and 37<c<37.7 for m,q,c in z.values()), ", ".join("%.1f"%(abs(m[0]-q)/m[1]) for m,q,c in z.values()))
check("alle drei Bedingungen fuer heute verlangt sind widerlegt", su("zwei Paare, alle drei")-su("zwei Paare, alles frei")>20 and su("heute, alle drei, mit Defekt")-su("zwei Paare, alles frei")>20, f"{su('zwei Paare, alle drei'):.1f} und {su('heute, alle drei, mit Defekt'):.1f}")
e1=[(o[G]["S8"]-q[0])/math.hypot(o[G]["fehler"],q[1]) for q in Bl["messung"].values()]; check("einzeln: KiDS 1,3, DES 2,5, HSC 1,9 Standardabweichungen", np.allclose(e1,[1.27,2.51,1.87],atol=.03), ", ".join("%.2f"%q for q in e1))

print("--- 5 Der geschlossene Raum: Summe ueber die passenden Wellen")
J=lade("winkel_419.json"); S,Q=J["spektrum"],J["suche"]
if W.camb:
    q,T,Pk,DM,L,Dl=A.modell(); Ci=A.C_unendlich(q,T,Pk); Cg=A.C_geschlossen(q,T,Pk,L); D2=A.D(Cg)[:29]; print("     L = %.0f Mpc, Durchmesser der Streuwand %.0f Mpc, Verhaeltnis %.4f"%(L,2*DM,L/2/DM)); f=Cg/Ci
    check("die Summe geht fuer einen grossen Raum in das Integral ueber", np.all(abs(A.C_geschlossen(q,T,Pk,3*L)/Ci-1)[:29]<.003))
    check("im geschlossenen Raum sinkt der Quadrupol um 11 %, l = 3 steigt um 2 %, ab l = 4 aendert sich weniger als 1 %", abs(f[0]-.886)<.003 and abs(f[1]-1.018)<.004 and np.all(abs(f[2:29]-1)<.01), "l = 2: %.3f"%f[0])
    check("gespeicherte Werte stimmen mit der neuen Rechnung", np.allclose(D2,S["wuerfel"],rtol=1e-3) and np.allclose(A.D(Ci)[:29],S["unendlich"],rtol=1e-3))
    qg,Tg,Pg,DMg,Lg,_=A.modell(G); f2=(A.C_geschlossen(qg,Tg,Pg,Lg)/A.C_unendlich(qg,Tg,Pg))[0]; check("im Gleichgewicht ist es ebenso", abs(f2-f[0])<.02, "l = 2: %.3f, Verhaeltnis der Laengen %.4f"%(f2,Lg/2/DMg))
    ql,Tl,Pl,DMl,_,_=A.modell('Lambda'); CL=A.C_unendlich(ql,Tl,Pl); k=[A.KL(*(lambda C,e:(C,CL[e-2]))(*A.kovarianz(ql,Tl,Pl,2*DMl*x_,30)))[0] for x_ in(1.05,1.1)]; check("Gegenprobe: erwarteter Unterschied bei L = 1,05 Durchmessern 4,9; veroeffentlicht 5,0 (arXiv:2602.15527)", abs(k[0]-5.0)<.3, "1,05: %.2f, 1,10: %.2f"%tuple(k))
    C,e=A.kovarianz(q,T,Pk,L,30); k=A.KL(C,Ci[e-2]); check("bei L = 2 pi R* sind es 16 am ganzen Himmel: der Vergleich lohnt sich", 15<k[0]<18, "%.1f und %.1f"%k)
else: f=np.array(S["wuerfel"])/np.array(S["unendlich"]); print("     ohne camb: gespeicherte Werte")
check("erwartet hatte Dok. 313 ein Sechstel; so klein wird der Quadrupol nicht einmal bei 0,6-facher Laenge", S["faktor2"]["0.60"]>.4 and f[0]>.8, "bei 0,6: %.2f"%S["faktor2"]["0.60"])
check("gemessen ist gut ein Fuenftel des erwarteten Quadrupols", .2<A.DMESS[0]/S["Lambda"][0]<.25, "%.3f"%(A.DMESS[0]/S["Lambda"][0]))
z=np.random.default_rng(3); x=z.normal(size=(400,3)); x/=np.linalg.norm(x,axis=1)[:,None]; R=A.drehung(z); Y1,Y0=A.S_lm(x@R.T,12),A.S_lm(x,12); check("Kugelfunktionen und ihre Drehung", max(np.abs(Y1[:,l*l:(l+1)**2]-Y0[:,l*l:(l+1)**2]@D.T).max() for l,D in zip(range(2,13),A.D_matrizen(R,12)))<1e-12)
Vk,Wk,m,fe=A.karten(); w6=A.Winkel60(m,fe,8); s=float(w6.karte(Wk[w6.p])[0]); check("Zusammenhang jenseits von 60 Grad, selbst aus der WMAP-Karte: 1474, mit abgezogenem Vordergrund 1242; Planck 1142 bis 1209", abs(s-S["S60"]["W"])<2 and abs(S["S60"]["mit_vorlagen"]-1242)<3, "%.0f"%s)
a=[S["S60"][n]["bis_planck"] for n in("Lambda","unendlich","geschlossen")]; check("so wenig Zusammenhang ist in allen drei Faellen selten, rund einer von tausend Himmeln", max(a)<.002 and min(a)>3e-4, "Lambda %.2f %%, unendlich %.2f %%, geschlossen %.2f %%"%tuple(100*x for x in a))

print("--- 6 Die Suche am Himmel (gespeichert)")
K,U,Gs=[{k:np.array(v) for k,v in Q[n].items()} for n in("Karte","unendlich","geschlossen")]; k40=K["l40n"][0]; pu,pg=(U["l40n"]>=k40).mean(),(Gs["l40n"]<=k40).mean(); print("     Karte %.2f; %d Himmel ohne Abschluss %.1f +- %.1f, %d mit Abschluss %.1f +- %.1f"%(k40,len(U["l40n"]),U["l40n"].mean(),U["l40n"].std(),len(Gs["l40n"]),Gs["l40n"].mean(),Gs["l40n"].std()))
check("unentschieden: 25 % der Himmel ohne Abschluss kommen so weit, 16 % der geschlossenen bleiben darunter", abs(pu-.25)<.02 and abs(pg-.16)<.02, "%.3f, %.3f"%(pu,pg))
p30=(U["l30"]>=K["l30"][0]).mean(); check("bis l = 30 sah es nach einem Fund aus: nur 3 % ohne Abschluss", .02<p30<.05, "%.3f"%p30)
gef=np.array(Q["daneben"])<3; zu=(Gs["l40"]-Gs["l30"])[gef]; check("die naechsten zehn Stufen bestaetigen ihn nicht: die Karte verliert 3,6, geschlossene Himmel gewinnen an der richtigen Lage 1,1", abs(K["l40"][0]-K["l30"][0]+3.58)<.05 and abs(zu.mean()-1.1)<.1, "%.2f; %.2f +- %.2f, richtig gefunden in %.0f %%"%(K["l40"][0]-K["l30"][0],zu.mean(),zu.std(),100*gef.mean()))
g=[v["mittel"] for v in J["groessen"].values()]; check("kleinere Raeume passen schlechter; ab L = 2 pi R* kein Unterschied mehr", g[0]<-2 and g[-1]>0 and g[-2]>0 and all(x<0 for x in g[:-2]), ", ".join("%.2f: %.1f"%(v["groesse"],v["mittel"]) for v in J["groessen"].values()))
print(f"\n{n_ok}/{n_all} bestanden"); sys.exit(n_ok!=n_all)
