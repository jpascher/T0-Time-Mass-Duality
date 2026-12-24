#!/usr/bin/env python3
"""Dok. 280: Umrechnung der Rotverschiebung z in Zeit. Zeichnet 280_z_time_ffgft.png (En) und 280_z_time_ffgft_De.png (De).
FFGFT: Der Raum bleibt, die Massen wachsen, 1+z = m_heute/m_damals. Verlauf aus Dok. 419 (Gleichgewicht), als Tafel in verlauf_419_tafel.json:
  weg   = Lichtweg in Milliarden Lichtjahren, mit heutigen Massstaeben gemessen;  uhren = Zeit, mitgezaehlt von Uhren, die mit den Massen laufen.
Lambda-Modell zum Vergleich: Rueckblickzeit mit H0 = 67,4 und Omega_m = 0,315. Braucht numpy und matplotlib."""
import json, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HIER=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(os.path.join(HIER,"verlauf_419_tafel.json"))); z=np.array(T["z"][1:]); weg=np.array(T["weg"][1:]); uhr=np.array(T["uhren"][1:])
Om,OL,tH=0.315,0.685,977.8/67.4; alter=lambda z:(2/3)/np.sqrt(OL)*tH*np.arcsinh(np.sqrt(OL/Om)*(1+z)**-1.5); t0=alter(0.); lam=t0-alter(z)
TX={"De":dict(x="Rotverschiebung $z$",y="Milliarden Jahre bzw. Lichtjahre",w="Lichtweg, mit heutigen Maßstäben gemessen",u="Uhren, die mit den Massen laufen",l="$\\Lambda$-Modell, Rückblickzeit",a="ganzer Weg {:.1f}",b="ganze Zeit {:.1f}",k=","),
    "En":dict(x="redshift $z$",y="billion years or light years",w="light path, measured with today's rulers",u="clocks that run with the masses",l="$\\Lambda$ model, look-back time",a="whole path {:.1f}",b="whole time {:.1f}",k=".")}
for l,t in TX.items():
    k=lambda s,v:s.format(v).replace(".",t["k"])
    plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False}); f,ax=plt.subplots(figsize=(6.4,3.9),dpi=300)
    ax.plot(z,weg,"-",color="#1f5fa8",lw=2.2); ax.plot(z,uhr,"-",color="#b5541c",lw=2.2); ax.plot(z,lam,":",color="k",lw=1.6)
    ax.axhline(T["weg_anfang"],color="#1f5fa8",lw=.7,ls=(0,(5,4))); ax.text(.011,T["weg_anfang"]+.6,k(t["a"],T["weg_anfang"]),color="#1f5fa8",fontsize=9)
    ax.axhline(T["uhren_anfang"],color="#b5541c",lw=.7,ls=(0,(5,4))); ax.text(.011,T["uhren_anfang"]+.6,k(t["b"],T["uhren_anfang"]),color="#b5541c",fontsize=9)
    ax.text(13,27.5,t["w"].replace(", ",",\n"),color="#1f5fa8",fontsize=9.5); ax.text(4.2,uhr[np.argmin(abs(z-4))]-3.1,t["u"],color="#b5541c",fontsize=9.5); ax.text(4.2,uhr[np.argmin(abs(z-4))]-5.6,t["l"]+" (·····)",color="k",fontsize=9.5)
    ax.set_xscale("log"); ax.set_xlim(.01,1300); ax.set_ylim(0,50); ax.set_xticks([.01,.1,1,10,100,1000]); ax.set_xticklabels(["0"+t["k"]+"01","0"+t["k"]+"1","1","10","100","1000"]); ax.set_xlabel(t["x"]); ax.set_ylabel(t["y"]); ax.grid(alpha=.2)
    f.tight_layout(); n="280_z_time_ffgft"+("_De" if l=="De" else "")+".png"; f.savefig(os.path.join(HIER,"..","..","Sources","fig",n)); plt.close(f); print(n)
q=lambda y,x:np.interp(np.log(1+x),np.log(1+z),y)
print("z = 1,9: Weg %.1f, Uhren %.1f, Lambda %.1f"%(q(weg,1.9),q(uhr,1.9),t0-alter(1.9))); print("Anfang: Weg %.1f, Uhren %.1f, Lambda %.1f; pi R* = %.1f"%(T["weg_anfang"],T["uhren_anfang"],t0,np.pi*977.8/66.82))
assert abs(T["weg_anfang"]-46.2)<.05 and abs(T["uhren_anfang"]-13.7)<.05 and abs(q(weg,1.9)-16.7)<.05 and abs(q(uhr,1.9)-10.2)<.06
