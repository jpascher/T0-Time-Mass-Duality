#!/usr/bin/env python3
"""Pruefskript zu Dok. 420: Gas und Galaxien (Gas im Bullet Cluster, eine Regel fuer Scheibengalaxien). Messwerte dienen nur dem Vergleich.
Quellen: Lage von Gas und Galaxien nach Clowe et al. 2006 (astro-ph/0608407, Tab. 2), Stossfront und Temperatur nach Markevitch et al. 2002, 2005 (astro-ph/0110468, astro-ph/0511345), Massen
nach Cho et al. 2025 (arXiv:2512.03150), Gasanteile nach Rihtarsic et al. 2026 (arXiv:2601.22245), Hoefe sternbildender Galaxien nach Zhang et al. 2022 (arXiv:2112.04777, Tab. 1), Drehkurven aus
SPARC (../Dok416_Skripte/sparc_153.json).
Der Durchflug mit Gas steht in gas_420.py mit gas_420.c (je Lauf 20 Minuten); hier wird sein gespeichertes Ergebnis gelesen (gas_420.json). Alles andere wird neu gerechnet. numpy, scipy; unter einer Minute."""
import json, math, os, sys
import numpy as np
HIER=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HIER); lade=lambda n:json.load(open(os.path.join(HIER,n))); n_ok=n_all=0
import galaxien_420 as E
W=E.W
def check(name, ok, info=""):
    global n_ok,n_all
    n_all+=1; n_ok+=bool(ok); print(("OK   " if ok else "FEHL ")+name+(f"   [{info}]" if info else ""),flush=True)

print("--- 1 Das Gas im Bullet Cluster (gespeicherte Laeufe)")
J=lade("gas_420.json"); G,L1,L=J["G1"],J["L1"],J["L2"]; B=J["beobachtet"]; P=J["probe"]
for n,r in(("wie Dok. 418",G),("Linsen, Kern 50 kpc",L1),("Linsen, Kern 25 kpc",L)): s=r["stoss"]; print(f"     {n:<20s} {r['seit']:.0f} Mio. Jahre nach dem Durchgang; Gas der Kugel {-r['gas_klein'][0]:.0f} kpc zurueck, grosses {math.hypot(*r['gas_gross']):.0f} kpc neben der Galaxie; Anteile "+" ".join("%.2f"%q for q in r["anteil"])+f"; Kerne {r['m150'][0]:.2f} {r['m150'][1]:.2f}; Mach {s['mach']:.1f}, {s['tempo']:.0f} km/s; {r['T']:.1f} keV, Kugel {r['T_kugel']:.1f}")
q=np.array(P["sph"])/np.array(P["schalen"]); check("Probe: Waerme einer zusammenfallenden Gaskugel auf 20 % wie in einer unabhaengigen Rechnung", q.min()>.79 and q.max()<1.12, f"{q.min():.2f} bis {q.max():.2f}")
check("Anteil des Gases: mittlerer Anteil der gewoehnlichen Materie ohne 1,5 % Sterne, rund 14 %; je 115000 Teilchen", abs(G["FG"]-(1-W.fc-.015))<.0015 and abs(G["FG"]-.143)<.0005 and G["N"]+G["N2"]==G["Ng"]+G["Ng2"]==114861)
ok_,og=-B["gas_klein"][0],math.hypot(*B["gas_gross"]); check("das Gas bleibt zurueck: mit der Masse aus Dok. 418 beide Gipfel auf rund 35 kpc wie beobachtet", abs(-G["gas_klein"][0]-ok_)<40 and abs(math.hypot(*G["gas_gross"])-og)<40, f"Kugel {-G['gas_klein'][0]:.0f} statt {ok_:.0f}, gross {math.hypot(*G['gas_gross']):.0f} statt {og:.0f}")
check("Gasanteile an allen fuenf Orten auf 0,04", max(abs(a-b) for a,b in zip(G["anteil"],W.MESS["gas"]))<.0405, ", ".join("%+.3f"%(a-b) for a,b in zip(G["anteil"],W.MESS["gas"])))
check("beide Kerne im Rahmen der Messfehler", all(abs(a-m)<e for a,(m,e) in zip(G["m150"],B["m150"])))
s=G["stoss"]; check("Machzahl der Stossfront im Rahmen des Fehlers, ihre Geschwindigkeit zwei Standardabweichungen zu klein", abs(s["mach"]-B["Mach"][0])<=B["Mach"][1]+.02 and 1.8<(B["tempo"][0]-s["tempo"])/B["tempo"][2]<2.4, f"{s['mach']:.2f}; {s['tempo']:.0f} km/s")
check("die Front trifft auf Gas, das ihr entgegenstroemt", s["v_vor"]<-700, f"{s['v_vor']:.0f} km/s")
check("das Gas ist um ein Drittel zu kalt, das der Kugel um mehr als die Haelfte", .65<G["T"]/14.5<.75 and G["T_kugel"]/6.5<.5, f"{G['T']:.1f} und {G['T_kugel']:.1f} keV")
check("mit der Masse aus den Linsen ist es waermer, der Kern aber drei Standardabweichungen zu schwer", all(r["T"]>1.13*G["T"] and 2.7<(r["m150"][0]-1.37)/.12<3.4 for r in(L1,L)), f"{L1['T']:.1f} und {L['T']:.1f} keV, {L1['m150'][0]:.2f} und {L['m150'][0]:.2f}")
check("mit der Masse aus den Linsen liegt das grosse Gas rund 100 kpc zu nah an seiner Galaxie, und die Machzahl ist zwei Standardabweichungen zu klein", 90<og-math.hypot(*L["gas_gross"])<106 and abs((B["Mach"][0]-L["stoss"]["mach"])/B["Mach"][1]-2)<.25, f"{math.hypot(*L['gas_gross']):.0f} statt {og:.0f} kpc; Mach {L['stoss']['mach']:.2f}")
check("dichteres Gas im Kern der Kugel bleibt weniger zurueck", -L1["gas_klein"][0]>330 and abs(-L["gas_klein"][0]-ok_)<30, f"{-L1['gas_klein'][0]:.0f} und {-L['gas_klein'][0]:.0f} kpc")
def gesamt(rt,hart=False):                               # ganze Masse beider Haufen aus der sichtbaren Materie, wenn das grosse Gas bis rt reicht (Form wie in Dok. 417)
    r=W.rr; b=(1+r**2/200.**2)**(-1.05)*(np.where(r<rt,1,0) if hart else np.exp(-(r**2/rt**2)**2)); f=[W.feld(W.proj(b),W.O[1]),W.feld(W.proj(W.beta(60.,.7,300.)),W.O[3])]; return (W.lg(f,W.Mg)[0]*np.trapezoid(4*np.pi*r**2*b,r)+sum(W.tot[1:]))*(1+W.V_)
M=1e15
for _ in range(40): M=gesamt((3*M/(4*math.pi*200*W.rhoz))**(1/3),True)
m0=gesamt(1200.)-1.5e14; check("grosser Haufen aus der sichtbaren Materie: 10e14 mit Gas bis 1,2 Mpc, 25e14 mit Gas bis zum Rand; aus den Linsen 15,1e14", abs(m0/1e14-10)<.3 and abs((M-1.5e14)/1e14-25.3)<.6, f"{m0/1e14:.1f} und {(M-1.5e14)/1e14:.1f}")

print("--- 2 Eine Regel fuer alle Scheibengalaxien")
GJ=lade("galaxien_420.json"); a,b,e,chi,y=E.gerade(E.BEGLEITER); H=lambda Ms:10**(a+b*(math.log10(Ms)-10.5)); o=E.kurven(H); k=np.array(E.treffer(o[0],o[1],o[3])); r=GJ["regeln"]["Begleiter"]; v2=GJ["vergleich"]; print("     Hof = 10^%.2f (Sterne/10^10,5)^%.2f; gemessen/gerechnet: "%(a,b)+", ".join("%.2f (%.2f)"%tuple(x) for x in k))
check("gespeicherte Werte stimmen mit der neuen Rechnung", np.allclose(k,r["kurven"],rtol=1e-4) and np.allclose(y,r["hof200c"],atol=1e-6))
d=np.array([q[1] for q in E.BEGLEITER])-np.array(y); check("Umrechnung der Hoefe auf die 200-fache kritische Dichte: 10 bis 60 % kleiner", np.all((d>.05)&(d<.2)))
check("bei 10^11 Sonnenmassen an Sternen 0,9e12, nach der Zaehlung aller Galaxien 11e12", abs(H(1e11)/1e12-.9)<.05 and 10<W.Mhof(1e11)/1e12<12, "%.2e, %.2e"%(H(1e11),W.Mhof(1e11)))
check("eine Regel trifft die Kurven ab 3e8 Sonnenmassen auf 5 bis 12 %, mit hoechstens 0,16 dex Streuung", all(1.05<a_<1.125 and b_<.165 for a_,b_ in k[2:]))
check("zum Vergleich: die Zaehlung aller Galaxien und der mittlere Anteil treffen je nur einen Teil", v2["Zahl der Sterne"][4][0]<.7 and v2["mittlerer Anteil"][2][0]>1.5)
kl=np.array(GJ["regeln"]["Linsen"]["kurven"]); check("allein aus den Linsen: 4 bis 11 %", all(1.035<a_<1.115 for a_ in kl[2:,0]))
check("Ausbeute: 10 % der gewoehnlichen Materie bei 10^9, rund 70 % bei 10^11 Sonnenmassen", abs(r["ausbeute"]["9.0"]-.10)<.01 and abs(r["ausbeute"]["11.0"]-.72)<.03, "%.2f, %.2f"%(r["ausbeute"]["9.0"],r["ausbeute"]["11.0"]))
ein=1e6/3.0857e19; a1=E.a0(o[1],o[2],ein); a2=GJ["regeln"]["Linsen"]["a0"]; am=E.a0(o[0],o[2],ein); check("das Gesetz der zwei Seiten folgt aus der einen Regel: a0 = 0,87 bis 0,97e-10 m/s^2 bei 0,06 dex Streuung; gemessen 1,15", abs(a1[0]-.87e-10)<.01e-10 and abs(a2[0]-.97e-10)<.01e-10 and max(a1[1],a2[1])<.065 and abs(am[0]-1.15e-10)<.01e-10, "%.2e, %.2e; %.2e"%(a1[0],a2[0],am[0]))
print(f"\n{n_ok}/{n_all} bestanden"); sys.exit(n_ok!=n_all)
