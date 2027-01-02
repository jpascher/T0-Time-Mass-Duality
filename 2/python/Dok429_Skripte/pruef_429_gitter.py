# pruef_429_gitter.py -- Dok. 429: der Zuschlag (n^2-1)/(12n) gegen veroeffentlichte Gitterrechnungen geschlossener
# Gluonenstraenge. Ein Strang der Laenge nL gegen n Straenge der Laenge L. Laufzeit wenige Sekunden.
# Daten: Athenodorou, Bringoltz, Teper, arXiv:1103.5854 (Tabelle 7, SU(6), beta = 171, zwei Raumdimensionen) und
# Athenodorou, Dubovsky, Luo, Teper, arXiv:2411.03435 (Tabelle 9, drei Raumdimensionen); Laengen und Energien in Gitterabstaenden.
import numpy as np
from math import *
from scipy.optimize import curve_fit
ok=n_=0
def p(t,b):
    global ok,n_; n_+=1; ok+=bool(b); print('ok  ' if b else 'FEHL',t)
S=lambda n:(n*n-1)/(12*n)
E6={14:(.0519,.0004),16:(.0777,.0003),20:(.1176,.0005),24:(.1528,.0009),28:(.1842,.0008),32:(.2177,.0010),36:(.2490,.0012),40:(.2817,.0014),44:(.3113,.0014),48:(.3425,.0013),52:(.3723,.0010),56:(.4056,.0009),60:(.4340,.0011),64:(.4637,.0017)}
E3={10:(.2440,.0013),12:(.3544,.0017),14:(.4489,.0018),16:(.5388,.0018),18:(.6219,.0023),20:(.7036,.0039),22:(.7850,.0036),24:(.8734,.0048),26:(.9460,.0073),28:(1.0228,.0082),30:(1.1075,.0096),32:(1.1927,.0098),36:(1.3567,.0131)}
W3={'SU(3), 6,0625':(.037995,E3),'SU(5), 17,63':(.03872,{10:(.2527,.0018),12:(.3637,.0021),14:(.4563,.0027),16:(.5519,.0037),18:(.6387,.0045),20:(.7256,.0047),22:(.8050,.0076),24:(.8777,.0092)}),
    'SU(6), 25,55':(.04055,{10:(.2718,.0020),12:(.3853,.0028),14:(.4859,.0023),16:(.5765,.0034),18:(.6724,.0032),20:(.7571,.0060),22:(.8427,.0080),24:(.9305,.0116)}),
    'SU(3), 6,338':(.016659,{14:(.1298,.0015),16:(.1845,.0013),18:(.2324,.0011),20:(.2753,.0016),22:(.3187,.0019),24:(.3550,.0016),26:(.3893,.0018),28:(.4284,.0031),30:(.4603,.0033),32:(.4976,.0040),34:(.5382,.0031),36:(.5650,.0038),38:(.5968,.0068),40:(.6328,.0148)}),
    'SU(5), 18,375':(.017040,{20:(.2838,.0023),22:(.3246,.0024),24:(.3614,.0026),26:(.3990,.0034),28:(.4396,.0029)})}
# volle Saite (Nambu-Goto) mit q = D-2 Richtungen quer zum Strang und der Spannung s aus derselben Arbeit
NG=lambda l,s,q:s*l*sqrt(1-pi*q/(3*s*l*l))
def probe(E,a,q):
    r={}
    for l in E:
        for n in(2,3,4):
            if n*l in E:
                f=l/(2*pi); r[l,n]=(f*(E[n*l][0]-n*E[l][0]),f*hypot(E[n*l][1],n*E[l][1]),q*S(n),f*(NG(n*l,a*a,q)-n*NG(l,a*a,q)))
    return r
g6=probe(E6,.08582,1); g3=probe(E3,sqrt(.037995),2)
for nm,g in(('SU(6), zwei Raumdimensionen',g6),('SU(3), drei Raumdimensionen',g3)):
    print(nm)
    for (l,n),(d,e,s,v) in g.items(): print(f'     L={l:2d} n={n}: Gitter {d:.3f} +- {e:.3f}, Formel {s:.3f}, volle Saite {v:.3f}')
p('Grenzfall: die volle Saite gibt fuer lange Straenge den Zuschlag (n^2-1)/(12n)',all(abs(1e4/(2*pi)*(NG(n*1e4,1,1)-n*NG(1e4,1,1))-S(n))<1e-5 for n in(2,3,4)))
p('L=16: Gitter 0,159 0,279 0,389; volle Saite 0,157 0,272 0,379',[round(g6[16,n][0],3) for n in(2,3,4)]==[.159,.279,.389] and [round(g6[16,n][3],3) for n in(2,3,4)]==[.157,.272,.379])
p('Abweichung von der Formel bei n=2 sinkt: 43, 27, 18, 13 Prozent fuer L = 14, 16, 20, 24',[round(100*(g6[l,2][0]/S(2)-1)) for l in(14,16,20,24)]==[43,27,18,13])
p('volle Saite: bis L = 24 und n = 2, 3 hoechstens zwei Standardabweichungen; L = 28 liegt vier darueber',all(abs(g6[k][0]-g6[k][3])<2*g6[k][1] for k in g6 if k[0]<=24 and k[1]<4) and 3.5<(g6[28,2][0]-g6[28,2][3])/g6[28,2][1]<4.5)
z=[(10,2),(10,3),(12,2),(12,3),(16,2)]; p('drei Raumdimensionen: Gitter 0,343 0,598 0,314 0,561 0,293; volle Saite 0,313 0,542 0,288 0,504 0,269',[round(g3[k][0],3) for k in z]==[.343,.598,.314,.561,.293] and [round(g3[k][3],3) for k in z]==[.313,.542,.288,.504,.269])
v=g3[12,3][0]/g3[12,2][0]; dv=v*hypot(g3[12,3][1]/g3[12,3][0],g3[12,2][1]/g3[12,2][0]); p(f'drei Raumdimensionen, L = 12: Verhaeltnis drei zu zwei {v:.2f} +- {dv:.2f}',round(v,2)==1.78 and round(dv,2)==.11)
f5=[round(12/(2*pi)*(W3[k][1][24][0]-2*W3[k][1][12][0]),3) for k in('SU(3), 6,0625','SU(5), 17,63','SU(6), 25,55')]; p(f'drei, fuenf, sechs Farben bei L = 12, n = 2: {f5}',f5==[.314,.287,.305])
def q_frei(s0,E,lm):                     # Zahl der Querrichtungen q und Spannung s aus der vollen Saitenformel, kleinste Quadrate
    l=np.array([x for x in E if x*sqrt(s0)>=lm]); y=np.array([E[x][0] for x in l]); e=np.array([E[x][1] for x in l])
    w,c=curve_fit(lambda x,s,q:s*x*np.sqrt(1-pi*q/(3*s*x*x)),l,y,p0=(s0,2),sigma=e,absolute_sigma=True); return w[1],sqrt(c[1,1])
Q=[q_frei(s0,E,2.6) for s0,E in W3.values()]; w=[1/e**2 for _,e in Q]; m=sum(a*b for (a,_),b in zip(Q,w))/sum(w); p('Querrichtungen frei, L*wurzel(Spannung) ab 2,6: '+', '.join(f'{a:.2f}({e:.2f})' for a,e in Q)+f'; Mittel {m:.2f} +- {sum(w)**-.5:.2f}',round(m,2)==2.05 and 1.75<min(a for a,_ in Q) and max(a for a,_ in Q)<2.25)
# Satz 4: drei Straenge mit zwei Querrichtungen gegen die Farbdrehung A
A=np.array([[-1,1,1,1],[-1,-1,-1,1],[-1,1,-1,-1],[-1,-1,1,-1]])/2; P=np.array([[0,0,1],[1,0,0],[0,1,0]]); PP=np.kron(np.eye(2),P); DA=np.eye(6); DA[2:,2:]=A
M=np.array([[1,1,1,0,0,0],[0,0,0,1,1,1],[-1,0,1,-1,0,1],[-1,1,0,0,1,-1],[0,0,0,-1,1,0],[0,1,-1,0,0,0]])
zu=lambda D: sum(x*(1-x)/2 for x in (np.angle(np.linalg.eigvals(D))/(2*pi))%1); p('Satz 4: M (P+P) = (1+A) M mit umkehrbarem M; Zuschlag 2/9 je gedrehter Ebene: P 2/9, P+P 4/9, A 4/9',np.allclose(M@PP,DA@M) and abs(np.linalg.det(M))>1 and np.allclose([zu(P),zu(PP),zu(A)],[2/9,4/9,4/9]))
v=g6[16,3][0]/g6[16,2][0]; dv=v*hypot(g6[16,3][1]/g6[16,3][0],g6[16,2][1]/g6[16,2][0]); p(f'Verhaeltnis drei zu zwei: {v:.2f} +- {dv:.2f}; n-1/n gibt 1,78, n-1 gibt 2, n^2-1 gibt 2,67',abs(v-16/9)<dv and 2-v>5*dv)
p('Verbinden kostet immer: S(a+b)-S(a)-S(b) = (1/a+1/b-1/(a+b))/12 > 0',all(abs(S(a+b)-S(a)-S(b)-(1/a+1/b-1/(a+b))/12)<1e-12 and S(a+b)>S(a)+S(b) for a in range(1,60) for b in range(1,60)))
print(f'{ok}/{n_}')
