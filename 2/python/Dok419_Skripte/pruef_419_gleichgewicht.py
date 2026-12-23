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
z=w(F,'weg_epoche'); check("ohne Vorgabe ist der Lichtweg bis dahin, am Massstab dieser Epoche, 1,045 +- 0,025 pi R*: der Halbzyklus auf 3 %; mit Defekt gut eine, glatt knapp zwei Standardabweichungen daneben", abs(z[0]-1.045)<.003 and 1<(z[0]-75/74)/z[1]<1.5 and 1.5<(z[0]-1)/z[1]<2, f"{(z[0]-75/74)/z[1]:+.1f} und {(z[0]-1)/z[1]:+.1f}")
L_=W.M['Lambda'](W.BEST['Lambda']['x']); wl=V.weg_e(L_[0],L_[1]); check("zum Vergleich im Lambda-Modell 1,078 pi R*", abs(wl-1.078)<.001, f"{wl:.4f}")
from scipy.integrate import quad as qd; Wg=lambda x_,r_=1.17e-4:qd(lambda s:2/s/math.sqrt((1+s**4)/2+x_*(1-s*s)**2/(s*s)+r_*(1-s**4)/s**4),0,1,limit=400)[0]/math.pi
check("Kontrolle in der Form des Verlaufs: Weg in Einheiten von pi R* = Integral dy/(y sqrt(rechte Seite)), am Massstab der Epoche; bei x = 0,290 ist er 1,045, fuer 75/74 braucht es x = 0,324", abs(Wg(.29)-1.0446)<5e-4 and abs(V.brentq(lambda x_:Wg(x_)-75/74,.2,.5)-.3242)<5e-4, f"{Wg(.29):.4f}")
check("Probe: fuer heute verlangt, passen die drei Bedingungen mit Defekt nicht zu den Messungen", chi('heute, alle drei, mit Defekt')-chi(F)>20, f"chi^2 {chi('heute, alle drei, mit Defekt'):.1f}")

print("--- 2 Das Gleichgewicht")
q,rho,Lam,R=sp.symbols('w rho Lambda R',positive=True); s=sp.solve([rho+Lam/3-1/R**2,-(1+3*q)*rho/2+Lam/3],[rho,Lam],dict=True)[0]; k=sp.simplify(s[Lam]*R**2)      # rho steht fuer 8 pi G rho/3
check("Einsteins statische Loesung: Lambda R^2 = (1 + 3w)/(1 + w), Staub 1, Licht 3/2", sp.simplify(k-(1+3*q)/(1+q))==0 and k.subs(q,0)==1 and k.subs(q,sp.Rational(1,3))==sp.Rational(3,2))
y,x,r,g=sp.symbols('y x r g',positive=True); H2=x*(1/y**3+1/y)+sp.Rational(1,2)+g/y**2+r/y**4; H2=H2.subs(g,sp.solve(H2.subs(y,1)-1,g)[0]); U=(1+y**2)/2+x*(1-y)**2/y+r*(1-y**2)/y**2
check("Verlauf: zwei Paare, Faktor 3/2, Materie und Spiegelbild gleich gross bei y = 1 und dort H = c/R* geben die angegebene Form", sp.simplify(y**2*H2-U)==0)
Mt=x*(1-y)**2/y; check("der Beitrag der Materie verschwindet bei y = 1 samt Ableitung und bleibt beim Tausch von y und 1/y gleich", Mt.subs(y,1)==0 and sp.diff(Mt,y).subs(y,1)==0 and sp.simplify(Mt.subs(y,1/y)-Mt)==0)
print("     ohne Vorgabe: Umkehrpunkt der Materie durch m* %.2f +- %.2f, Faktor %.2f +- %.2f"%(*w(F,'umkehr'),*w(F,'kappa_stern')))
check("beide sind schon ohne Vorgabe vertraeglich mit 1 und 3/2", abs(w(F,'umkehr')[0]-1)<w(F,'umkehr')[1] and abs(w(F,'kappa_stern')[0]-1.5)<w(F,'kappa_stern')[1])
P=V.M[G](B[G]['x']); a=V.epoche(P[0],P[1]); X=w(G,'materie')[0]; r0=W.OLh2/V.HX**2/a**4; f=lambda t:X*(1-t)**2/t**3+(1+t*t)/(2*t*t)+r0*(1-t*t)/t**4
check("die Form mit x = 0,288 und dem Licht von heute gibt den angepassten Verlauf auf 0,3 % wieder (Rest: Masse der Neutrinos)", max(abs(P[0](t*a)**2*(P[1]/V.HX)**2/f(t)-1) for t in(.05,.2,.5,.9,1.,1.4))<4e-3 and abs(X-.288)<.0015, f"x = {X:.4f}, r = {r0:.1e}")
z=w(G,'weg_epoche'); check("im Gleichgewicht ist der Lichtweg 1,049 +- 0,003 pi R*, 3,5 % ueber dem Halbzyklus mit Defekt", abs(z[0]-1.0488)<.0005 and (z[0]-75/74)/z[1]>10, f"{z[0]:.4f} +- {z[1]:.4f}")
GH='Gleichgewicht und Halbzyklus'; xh=w(GH,'materie')[0]; check("verlangt man beides genau, muss x auf 0,326 steigen, und die Messungen schliessen das aus", abs(xh-.326)<.001 and chi(GH)>200, f"x = {xh:.4f}, chi^2 {chi(GH):.1f}")

print("--- 3 Vergleich mit den Messungen")
for n,b in B.items(): print(f"     {n:<42s} {len(b['x'])} Zahlen, chi^2 "+" ".join("%5.1f"%q for q in b['chi'])+f"  Summe {chi(n):5.1f}  H0 {w(n,'H0')[0]:.2f} +- {w(n,'H0')[1]:.2f}")
LA=44.3
if W.camb:
    c=W.rechne(*P,voll=True)['chi']; check("chi^2 des Gleichgewichts neu gerechnet", abs(sum(c)-chi(G))<.05, f"{sum(c):.2f}"); L=sum(W.rechne(*W.M['Lambda'](W.BEST['Lambda']['x']),voll=True)['chi']); check("Lambda-Modell neu gerechnet: 44,3", abs(L-LA)<.05, f"{L:.2f}"); LA=L
check("das Gleichgewicht passt um 10,7 besser als das Lambda-Modell, bei gleich vielen freien Zahlen", 10.5<LA-chi(G)<11 and len(B[G]['x'])==5, f"{LA-chi(G):.1f}")
check("seine Bedingungen kosten gegenueber dem freien Verlauf 0,1", 0<chi(G)-chi(F)<.3, f"{chi(G)-chi(F):.2f}")
h1,h2,h3=chi('R* fest, Halbzyklus mit Defekt'),chi('R* fest, Faktor 3/2, Halbzyklus mit Defekt'),chi('Gleichgewicht und Halbzyklus, Faktor frei'); check("der Halbzyklus allein passt um 6 bis 7 besser als das Lambda-Modell; mit dem Gleichgewicht zusammen braucht er Umkehrpunkt 1,13 oder Faktor 1,35, chi^2 37,9 und 35,8", 6<LA-h2<LA-h1<7.2 and abs(h2-37.9)<.1 and abs(h3-35.8)<.1 and abs(w('R* fest, Faktor 3/2, Halbzyklus mit Defekt','umkehr')[0]-1.134)<.005 and abs(w('Gleichgewicht und Halbzyklus, Faktor frei','kappa_stern')[0]-1.348)<.005, f"{h1:.1f}, {h2:.1f}, {h3:.1f}")
z2,z3=w('Gleichgewicht, Faktor frei','kappa_stern'),w('R* fest, Faktor 3/2, ohne Halbzyklus','umkehr'); b=B['Gleichgewicht, R* frei']; i=b['namen'].index('hR'); hr,eh=100*b['x'][i],100*math.sqrt(b['C'][i][i]); print("     gelten die anderen: Faktor %.3f +- %.3f, Umkehrpunkt %.3f +- %.3f, c/R* %.2f +- %.2f"%(*z2,*z3,hr,eh))
check("jede Bedingung des Gleichgewichts trifft, wenn die anderen gelten; c/R* wie aus xi, 66,82", abs(z2[0]-1.5)<z2[1] and abs(z3[0]-1)<z3[1] and abs(hr-66.82)<eh)
check("der Wert fuer Staub, 1, scheidet im Gleichgewicht aus", (z2[0]-1)/z2[1]>5, f"{(z2[0]-1)/z2[1]:.1f} Standardabweichungen")
from scipy.optimize import least_squares
def cpl(E,h):                                            # w0 und wa, die eine uebliche Auswertung faende, wie in Dok. 417
    Or=W.OLh2/h**2; mock=lambda F:np.array([c for z in W.zb for c in(W.weg(F,z),1/F(1/(1+z)))]+[W.weg(F)]); Wc=np.zeros((13,13)); Wc[:12,:12]=W.Wb[:12,:12]; Wc[12,12]=1/(3e-4*W.weg(E)*30); m0=mock(E)*30.
    def c(p): om,w0,wa,f=p; F=lambda a:math.sqrt(om/a**3+Or/a**4+(1-om-Or)*a**(-3*(1+w0+wa))*math.exp(-3*wa*(1-a))); return Wc@(mock(F)*30.*f-m0)
    return least_squares(c,[.31,-.9,-.3,1.]).x[1:3]
w0,wa=cpl(P[0],P[1]); check("in der ueblichen Beschreibung w0 = -0,86 und wa = -0,28; gemessen -0,84 +- 0,06 und -0,62 (+0,22 -0,19)", abs(w0+.86)<.01 and abs(wa+.28)<.01, f"{w0:.3f}, {wa:.3f}")

print("--- 4 Schwache Linsen (gespeichert)")
Bl=lade("linsen_419.json"); Sm,eS=Bl["mittel"]; v=Bl["verlaeufe"]
o={n:d["verbund"] for n,d in v.items()}; su=lambda n:o[n]["ohne"]+o[n]["dchi2"]
for n,d in o.items(): print("     %-42s S8 gelesen %.3f +- %.3f, %.1f Standardabweichungen, chi^2 %.1f -> %.1f"%(n,d["S8"],d["fehler"],d["abstand"],d["ohne"],su(n)))
check("Mittel der drei Durchmusterungen 0,803 +- 0,010", abs(Sm-.8025)<.001 and abs(eS-.0100)<.0003)
check("Gegenprobe: aus den Bildern des Lambda-Modells wird sein eigenes S8 gelesen, auf 1 %", abs(v["Lambda"]["gelesen"]/v["Lambda"]["nenn"]-1)<.01)
check("die Linsen sehen weniger Struktur als der Verlauf, um 2,0 Standardabweichungen; der Vorsprung vor dem Lambda-Modell schrumpft auf 7,4", abs(o[G]["abstand"]-2.0)<.05 and abs(su("Lambda")-su(G)-7.4)<.1, f"{o[G]['abstand']:.2f}; {su('Lambda'):.1f} gegen {su(G):.1f}")
z={d["frei"]["groesse"]:(d["frei"]["mit"],d["frei"]["soll"],su(n)) for n,d in o.items() if "frei" in d}; print("     je eine Bedingung frei, mit Linsen: "+", ".join("%s %.4g +- %.2g statt %.5g (chi^2 %.1f)"%(k,*m,q,c) for k,(m,q,c) in z.items()))
a_=[o[n]["abstand"] for n in('Gleichgewicht, Faktor frei','Gleichgewicht, R* frei','R* fest, Faktor 3/2, ohne Halbzyklus','zwei Paare, alles frei')]; check("an den Bedingungen des Gleichgewichts liegt es nicht: eine frei oder gar nichts vorgegeben, der Abstand bleibt bei 1,9", all(1.8<q<1.97 for q in a_), ", ".join("%.2f"%q for q in a_))
check("Probe: dass die Bedingungen schon heute gelten, ist widerlegt", su("zwei Paare, alle drei")-su("zwei Paare, alles frei")>20 and su("heute, alle drei, mit Defekt")-su("zwei Paare, alles frei")>20, f"{su('zwei Paare, alle drei'):.1f} und {su('heute, alle drei, mit Defekt'):.1f}")
e1=[(o[G]["S8"]-q[0])/math.hypot(o[G]["fehler"],q[1]) for q in Bl["messung"].values()]; check("einzeln: KiDS 0,8, DES 1,9, HSC 1,6 Standardabweichungen", np.allclose(e1,[.84,1.90,1.63],atol=.03), ", ".join("%.2f"%q for q in e1))

print("--- 5 Der geschlossene Raum: Summe ueber die passenden Wellen")
J=lade("winkel_419.json"); S,Q=J["spektrum"],J["suche"]
if W.camb:
    q,T,Pk,DM,L,Dl=A.modell(); Ci=A.C_unendlich(q,T,Pk); Cg=A.C_geschlossen(q,T,Pk,L); D2=A.D(Cg)[:29]; print("     L = %.0f Mpc, Durchmesser der Streuwand %.0f Mpc, Verhaeltnis %.4f"%(L,2*DM,L/2/DM)); f=Cg/Ci
    check("die Summe geht fuer einen grossen Raum in das Integral ueber", np.all(abs(A.C_geschlossen(q,T,Pk,3*L)/Ci-1)[:29]<.003))
    check("im geschlossenen Raum sinkt der Quadrupol um 14 %, l = 3 steigt um 3 %, ab l = 4 aendert sich hoechstens 1,5 %", abs(f[0]-.859)<.003 and abs(f[1]-1.030)<.004 and np.all(abs(f[2:29]-1)<.016), "l = 2: %.3f"%f[0])
    check("gespeicherte Werte stimmen mit der neuen Rechnung", np.allclose(D2,S["wuerfel"],rtol=1e-3) and np.allclose(A.D(Ci)[:29],S["unendlich"],rtol=1e-3))
    qg,Tg,Pg,DMg,Lg,_=A.modell(F); f2=(A.C_geschlossen(qg,Tg,Pg,Lg)/A.C_unendlich(qg,Tg,Pg))[0]; check("im freien Verlauf (nichts vorgegeben) ist es ebenso", abs(f2-f[0])<.02, "l = 2: %.3f, Verhaeltnis der Laengen %.4f"%(f2,Lg/2/DMg))
    ql,Tl,Pl,DMl,_,_=A.modell('Lambda'); CL=A.C_unendlich(ql,Tl,Pl); k=[A.KL(*(lambda C,e:(C,CL[e-2]))(*A.kovarianz(ql,Tl,Pl,2*DMl*x_,30)))[0] for x_ in(1.05,1.1)]; check("Gegenprobe: erwarteter Unterschied bei L = 1,05 Durchmessern 4,9; veroeffentlicht 5,0 (arXiv:2602.15527)", abs(k[0]-5.0)<.3, "1,05: %.2f, 1,10: %.2f"%tuple(k))
    C,e=A.kovarianz(q,T,Pk,L,30); k=A.KL(C,Ci[e-2]); check("bei L = 2 pi R* sind es 19 am ganzen Himmel: der Vergleich lohnt sich", 18<k[0]<20.5, "%.1f und %.1f"%k)
    Cp,e=A.kovarianz_phase(q,T,Pk,L,30); kp=A.KL(Cp,Ci[e-2]); check("Nichtschliessung nur als feste Phase 1/75 je Umlauf: am Himmel kaum anders als genaue Schliessung", abs(kp[0]/k[0]-1)<.03 and abs(math.cos(2*math.pi/75)-.9965)<1e-4, "%.1f statt %.1f, Bilder zu %.4f gleich"%(kp[0],k[0],math.cos(2*math.pi/75)))
    check("Fall B: derselbe Ort kehrt erst nach 75 Umlaeufen wieder (74 und 75 teilerfremd), das sind 74 Durchmesser", math.gcd(74,75)==1 and 73<75*L/2/DM<75, "%.1f"%(75*L/2/DM))
else: f=np.array(S["wuerfel"])/np.array(S["unendlich"]); print("     ohne camb: gespeicherte Werte")
# Massstab im geschlossenen Raum: Umlaeufe g(x) = l x + a muessen vertauschen
z_=np.random.default_rng(1); a1=z_.normal(size=3); l1=1+1/75; g=lambda l,a,x:l*x+a; x_=z_.normal(size=3)
ab=lambda l2,a2: np.abs(g(l1,a1,g(l2,a2,x_))-g(l2,a2,g(l1,a1,x_))).max()
fest=a1/(1-l1); check("Massstabssprung je Umlauf: vertauschbar nur mit gemeinsamem Festpunkt, also keine drei unabhaengigen Richtungen", all(ab(l2,(1-l2)*fest)<1e-10 for l2 in(1.,l1,1/l1,2.)) and min(ab(l2,(1-l2)*fest+np.cross(a1,x_)) for l2 in(1.,l1,2.))>1e-3)
check("ein ebenes Gitter laesst nur Drehungen der Ordnung 1, 2, 3, 4, 6 zu, keine um 1/75", [n for n in range(1,2000) if abs(2*math.cos(2*math.pi/n)-round(2*math.cos(2*math.pi/n)))<1e-9]==[1,2,3,4,6])
H_,O_,r_=67.96,.3076,9.1e-5; aa=np.linspace(1e-6,1/1.18,400001); it=1/(aa*np.sqrt(O_/aa**3+r_/aa**4+1-O_-r_)); t18=((it[1:]+it[:-1])/2*np.diff(aa)).sum()*299792.458/H_/1000; v_=math.log(l1)*t18*1.18/27.3*299792.458
check("glatter Verlauf des Massstabs ueber den Raum: Stroemung rund 600 km/s bei z = 0,18, gemessen unter 254 (arXiv:1303.5090)", 580<v_<630, "%.0f km/s"%v_)
check("auf ein Sechstel sinkt der Quadrupol nicht einmal bei 0,6-facher Laenge", S["faktor2"]["0.60"]>.4 and f[0]>.8, "bei 0,6: %.2f"%S["faktor2"]["0.60"])
check("gemessen ist gut ein Fuenftel des erwarteten Quadrupols", .2<A.DMESS[0]/S["Lambda"][0]<.25, "%.3f"%(A.DMESS[0]/S["Lambda"][0]))
z=np.random.default_rng(3); x=z.normal(size=(400,3)); x/=np.linalg.norm(x,axis=1)[:,None]; R=A.drehung(z); Y1,Y0=A.S_lm(x@R.T,12),A.S_lm(x,12); check("Kugelfunktionen und ihre Drehung", max(np.abs(Y1[:,l*l:(l+1)**2]-Y0[:,l*l:(l+1)**2]@D.T).max() for l,D in zip(range(2,13),A.D_matrizen(R,12)))<1e-12)
Vk,Wk,m,fe=A.karten(); w6=A.Winkel60(m,fe,8); s=float(w6.karte(Wk[w6.p])[0]); check("Zusammenhang jenseits von 60 Grad, selbst aus der WMAP-Karte: 1474, mit abgezogenem Vordergrund 1242; Planck 1142 bis 1209", abs(s-S["S60"]["W"])<2 and abs(S["S60"]["mit_vorlagen"]-1242)<3, "%.0f"%s)
a=[S["S60"][n]["bis_planck"] for n in("Lambda","unendlich","geschlossen")]; check("so wenig Zusammenhang ist in allen drei Faellen selten, rund einer von tausend Himmeln", max(a)<.002 and min(a)>3e-4, "Lambda %.2f %%, unendlich %.2f %%, geschlossen %.2f %%"%tuple(100*x for x in a))

print("--- 6 Die Suche am Himmel (gespeichert)")
K,U,Gs=[{k:np.array(v) for k,v in Q[n].items()} for n in("Karte","unendlich","geschlossen")]; k40=K["l40n"][0]; pu,pg=(U["l40n"]>=k40).mean(),(Gs["l40n"]<=k40).mean(); print("     Karte %.2f; %d Himmel ohne Abschluss %.1f +- %.1f, %d mit Abschluss %.1f +- %.1f"%(k40,len(U["l40n"]),U["l40n"].mean(),U["l40n"].std(),len(Gs["l40n"]),Gs["l40n"].mean(),Gs["l40n"].std()))
check("die Karte spricht dagegen: 85 % der Himmel ohne Abschluss kommen so weit, und nur 1,4 % der geschlossenen bleiben darunter", abs(pu-.854)<.03 and pg<.03, "%.3f, %.3f"%(pu,pg))
p20,p30=[(Gs[k]<=K[k][0]).mean() for k in("l20","l30")]; check("bis l = 20 ist es unentschieden: 21 % der geschlossenen Himmel bleiben so tief wie die Karte, bei l = 30 nur noch 7 %", abs(p20-.205)<.04 and abs(p30-.068)<.03, "l20 %.3f, l30 %.3f"%(p20,p30))
dk,du,dg=K["l40n"][0]-K["l20"][0],U["l40n"].mean()-U["l20"].mean(),Gs["l40n"].mean()-Gs["l20"].mean(); check("der Unterschied entsteht zwischen l = 20 und 40: die Karte faellt um 5,8, Himmel ohne Abschluss um 1,0, geschlossene steigen um 4,9", abs(dk+5.84)<.1 and abs(du+0.97)<.3 and abs(dg-4.88)<.5, "Karte %.2f, unendlich %+.2f, geschlossen %+.2f"%(dk,du,dg))
D=J.get("defekt")
if D:
    kd=D["Karte"]["l40n"][0]; ud,gd=np.array(D["unendlich"]["l40n"]),np.array(D["geschlossen"]["l40n"]); pud,pgd=(ud>=kd).mean(),(gd<=kd).mean()
    print("     mit Defekt in der Umlauflaenge (L/D %.4f): Karte %.2f; %d ohne Abschluss %.1f +- %.1f, %d mit Abschluss %.1f +- %.1f"%(D["groesse"],kd,len(ud),ud.mean(),ud.std(),len(gd),gd.mean(),gd.std()))
    check("mit Defekt ist die Karte ein gewoehnlicher Himmel ohne Abschluss (24 %) und bleibt unter 10 % der geschlossenen", abs(pud-.24)<.05 and abs(pgd-.10)<.04, "%.3f, %.3f"%(pud,pgd))
HZ=J["halbzyklus"]; kh=HZ["Karte"]["l40n"][0]; uh,gh=np.array(HZ["unendlich"]["l40n"]),np.array(HZ["geschlossen"]["l40n"]); check("Raumkreis gleich dem doppelten Lichtweg des Halbzyklus, 1,031 Durchmesser: die Karte liegt mitten unter den geschlossenen Himmeln (32 von 60 darunter), 11 von 60 ohne Abschluss kommen so weit", abs(HZ["groesse"]-1.0306)<1e-3 and (gh<=kh).sum()==32 and (uh>=kh).sum()==11, "Karte %.1f, mit Abschluss %.1f +- %.1f, ohne %.1f +- %.1f"%(kh,gh.mean(),gh.std(),uh.mean(),uh.std()))
def weg_(O,a=1.): x=np.geomspace(1e-9,a,400001); e=np.sqrt(O/x**3+9.1e-5/x**4+1-O-9.1e-5); y=1/(x*e); return ((y[1:]+y[:-1])/2*np.diff(np.log(x))).sum()*math.sqrt(O/a**3+9.1e-5/a**4+1-O-9.1e-5)*a/math.pi
w_=[weg_(O) for O in(.2975,.3076,.334)]; check("Lichtweg heute in Einheiten von pi c/H, ohne den Zahlenwert von H0: DESI 1,036, zusammen 1,022, Supernovae 0,989", np.allclose(w_,[1.0355,1.0219,.9891],atol=1e-3), ", ".join("%.4f"%q for q in w_))
check("haengen alle Laengen an H0, misst der Raumkreis bei 70 rund 1,01 und bei 73 rund 1,06 Durchmesser", abs(.98266*70/67.96-1.012)<2e-3 and abs(.98266*73/67.96-1.056)<2e-3)
g=[v["mittel"] for v in J["groessen"].values()]; check("kleinere Raeume passen schlechter; bei L = 2 pi R* noch etwas, erst oberhalb des Durchmessers der Streuwand kein Unterschied mehr", g[0]<-2 and g[-1]>0 and all(x<0 for x in g[:-1]), ", ".join("%.2f: %.1f"%(v["groesse"],v["mittel"]) for v in J["groessen"].values()))
print("--- 7 Dieselbe Form in anderer Groesse: Welle im Abstand des Faktors e (gespeichert, wellen_419.py)")
V=lade("wellen_419.json"); A_=math.hypot(V["C"],V["S"]); print("     Staerke %.4f, Fehler %.4f und %.4f, Grenze 95 %% %.4f; chi^2 %.1f -> %.1f bei %d Zahlen; andere Faktoren: "%(A_,*V["fehler"],V["grenze95"],V["chi2_ohne"],V["chi2_mit"],V["zahl"])+", ".join("%s: %.4f (%.1f)"%(k,*q) for k,q in V["andere"].items()))
check("keine Welle im Abstand e: Staerke 0,3 +- 0,3 %, unter 0,9 % (95 %)", abs(A_-.0030)<.0004 and max(V["fehler"])<.0030 and V["grenze95"]<.009 and V["chi2_ohne"]-V["chi2_mit"]<2, "chi^2 sinkt um %.1f bei zwei freien Zahlen"%(V["chi2_ohne"]-V["chi2_mit"]))
check("Gegenprobe: eine eingesetzte Welle von 5 % wird gefunden", abs(V["probe"]-.05)<.001, "%.4f"%V["probe"])
print(f"\n{n_ok}/{n_all} bestanden"); sys.exit(n_ok!=n_all)
