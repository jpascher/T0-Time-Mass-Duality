# pruef_429_gitter.py -- Dok. 429: der Zuschlag (n^2-1)/(12n) gegen veroeffentlichte Gitterrechnungen geschlossener
# Gluonenstraenge. Ein Strang der Laenge nL gegen n Straenge der Laenge L. Nur math; Laufzeit unter einer Sekunde.
# Daten: Athenodorou, Bringoltz, Teper, arXiv:1103.5854 (Tabelle 7, SU(6), beta = 171, zwei Raumdimensionen) und
# arXiv:1007.4720 (Tabelle 9, SU(3), beta = 6,0625, drei Raumdimensionen); Laengen und Energien in Gitterabstaenden.
from math import *
ok=n_=0
def p(t,b):
    global ok,n_; n_+=1; ok+=bool(b); print('ok  ' if b else 'FEHL',t)
S=lambda n:(n*n-1)/(12*n)
E6={14:(.0519,.0004),16:(.0777,.0003),20:(.1176,.0005),24:(.1528,.0009),28:(.1842,.0008),32:(.2177,.0010),36:(.2490,.0012),40:(.2817,.0014),44:(.3113,.0014),48:(.3425,.0013),52:(.3723,.0010),56:(.4056,.0009),60:(.4340,.0011),64:(.4637,.0017)}
E3={10:(.2448,.0027),12:(.3491,.0032),16:(.5393,.0038),20:(.7037,.0077),24:(.8734,.0048),32:(1.165,.019)}
# volle Saite (Nambu-Goto) mit q = D-2 Richtungen quer zum Strang und der Spannung s aus derselben Arbeit
NG=lambda l,s,q:s*l*sqrt(1-pi*q/(3*s*l*l))
def probe(E,a,q):
    r={}
    for l in E:
        for n in(2,3,4):
            if n*l in E:
                f=l/(2*pi); r[l,n]=(f*(E[n*l][0]-n*E[l][0]),f*hypot(E[n*l][1],n*E[l][1]),q*S(n),f*(NG(n*l,a*a,q)-n*NG(l,a*a,q)))
    return r
g6=probe(E6,.08582,1); g3=probe(E3,.19526,2)
for nm,g in(('SU(6), zwei Raumdimensionen',g6),('SU(3), drei Raumdimensionen',g3)):
    print(nm)
    for (l,n),(d,e,s,v) in g.items(): print(f'     L={l:2d} n={n}: Gitter {d:.3f} +- {e:.3f}, Formel {s:.3f}, volle Saite {v:.3f}')
p('Grenzfall: die volle Saite gibt fuer lange Straenge den Zuschlag (n^2-1)/(12n)',all(abs(1e4/(2*pi)*(NG(n*1e4,1,1)-n*NG(1e4,1,1))-S(n))<1e-5 for n in(2,3,4)))
p('L=16: Gitter 0,159 0,279 0,389; volle Saite 0,157 0,272 0,379',[round(g6[16,n][0],3) for n in(2,3,4)]==[.159,.279,.389] and [round(g6[16,n][3],3) for n in(2,3,4)]==[.157,.272,.379])
p('Abweichung von der Formel bei n=2 sinkt: 43, 27, 18, 13 Prozent fuer L = 14, 16, 20, 24',[round(100*(g6[l,2][0]/S(2)-1)) for l in(14,16,20,24)]==[43,27,18,13])
p('volle Saite: bis L = 24 und n = 2, 3 hoechstens zwei Standardabweichungen; L = 28 liegt vier darueber',all(abs(g6[k][0]-g6[k][3])<2*g6[k][1] for k in g6 if k[0]<=24 and k[1]<4) and 3.5<(g6[28,2][0]-g6[28,2][3])/g6[28,2][1]<4.5)
p('drei Raumdimensionen, n = 2: Gitter 0,341 0,335 0,220; Formel 0,25; volle Saite 0,312 0,288 0,269',[round(g3[l,2][0],3) for l in(10,12,16)]==[.341,.335,.22] and [round(g3[l,2][3],3) for l in(10,12,16)]==[.312,.288,.269])
v=g6[16,3][0]/g6[16,2][0]; dv=v*hypot(g6[16,3][1]/g6[16,3][0],g6[16,2][1]/g6[16,2][0]); p(f'Verhaeltnis drei zu zwei: {v:.2f} +- {dv:.2f}; n-1/n gibt 1,78, n-1 gibt 2, n^2-1 gibt 2,67',abs(v-16/9)<dv and 2-v>5*dv)
p('Verbinden kostet immer: S(a+b)-S(a)-S(b) = (1/a+1/b-1/(a+b))/12 > 0',all(abs(S(a+b)-S(a)-S(b)-(1/a+1/b-1/(a+b))/12)<1e-12 and S(a+b)>S(a)+S(b) for a in range(1,60) for b in range(1,60)))
print(f'{ok}/{n_}')
