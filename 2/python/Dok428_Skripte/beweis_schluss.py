# Dok. 428, Satz 3, Schritt 10 bis 12: aus den Zaehlungen (beweis_b148.json) und den Eckengewichten die Schranken S, Spur A und x(2).
# Aufruf: python3 beweis_schluss.py   (rund 5 Sekunden)
import json, math, os
from fractions import Fraction as Fr
def S2(uo,uu,F,m,rho,om42,g,k_ab,k_auf,kh,h):
    """S = Kreise + verzweigte Graphen + Kreispaare; u zwischen uu und uo, g = alle Graphen, k = Kreismengen, kh = Kreismengen bei (1+h)u; dazu Spur A <= e^S - 1, x(2)"""
    S1=384*uo**4*(1+8*F)+2*(1+8*F*F)*(k_auf-192*uu**4)+rho*k_auf; Sg=m*(g-k_ab); X=(kh-k_ab)/(64*h); S3=32*om42*m*m*X*X
    S=(S1+Sg+S3)*(1+1e-12); T=math.expm1(S); return S1,Sg,S3,T,2*math.log1p(T*T)
def Q(x): s=(1+math.sqrt(2*math.exp(-x)-1))/2; q=(1-s)/s; return 2*math.log1p(q*q)
def schwelle():
    """x* aus Dok. 425, Satz 1"""
    h=lambda x: 2*x+Q(x); lo,hi=1e-4,.2
    for _ in range(80):
        a=(lo+hi)/2
        try: ok=Q(h(h(h(a))))<a
        except ValueError: ok=False
        lo,hi=(a,hi) if ok else (lo,a)
    return lo
def ergebnis(d,e):
    """d: Zaehlungen aus beweis_b148.json, e: Eckengewichte aus beweis_ecken.py. Prueft, dass beide zusammenpassen."""
    passt=e["u_oben"]<=d["e_oben"] and d["e_unten"]<=e["u_unten"] and all(x<=y for x,y in zip(e["w"],d["w"])) and e["m"]<=2.467*(1+1e-15) and e["om"][(4,2)]<=8.009
    return passt,S2(d["e_oben"],d["e_unten"],.163,2.467,e["rho"],8.009,d["alle_auf"]-1,d["kreise_ab"]-1,d["kreise_auf"]-1,d["kreise_h_auf"]-1,d["h"])
if __name__=="__main__":
    from beweis_ecken import ecken
    d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"beweis_b148.json"))); e=ecken(Fr(148,100),Fr(163,1000),Fr(89,10)); passt,s=ergebnis(d,e); xs=schwelle()
    print(f"6/g^2 = 1,48: u <= {e['u_oben']:.7f}, w_3..w_6 <= "+", ".join(f"{x:.3f}" for x in e["w"][3:]))
    print(f"S <= {s[0]:.5f} + {s[1]:.5f} + {s[2]:.5f}, Spur A <= {s[3]:.5f} (erlaubt {math.sqrt(math.expm1(xs/2)):.5f}), x(2) <= {s[4]:.5f} (Schwelle {xs:.5f})")
    print("BEWIESEN: x(2) < 0,0231 fuer 0 <= 6/g^2 <= 1,48" if passt and s[4]<xs else "NICHT BEWIESEN")
