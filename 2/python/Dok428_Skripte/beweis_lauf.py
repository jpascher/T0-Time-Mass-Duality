# Dok. 428, Satz 3, Schritt 11: Zaehlung mit gerichteter Rundung. Alle Zwischengroessen sind Summen und Produkte nicht negativer Zahlen, also gibt
# Aufrunden in jedem Schritt eine obere und Abrunden eine untere Schranke. Rund 20 Minuten, 700 MB.
# Aufruf: python3 beweis_lauf.py beweis_b148.json 0.0920717 0.0920716 0.05 2.819 15.27 67.64 432.5
import ctypes, sys, json, time
import numpy as np
import beweis_zaehl as Z
libm=ctypes.CDLL("libm.so.6"); AUF,AB,NAH=0x800,0x400,0
def lauf(e,w,mode,kl):
    libm.fesetround(mode)
    try: return Z.summe(e,w,kl)
    finally: libm.fesetround(NAH)
if __name__=="__main__":
    aus=sys.argv[1]; eo,eu,h=map(float,sys.argv[2:5]); w=[1.,0.,1.]+[float(x) for x in sys.argv[5:9]]; was=sys.argv[9:] or ["alle_auf","kreise_ab","kreise_auf","kreise_h_auf"]
    w0=[1.,0.,1.,0.,0.,0.,0.]; kl=Z.klassen()
    try: d=json.load(open(aus))
    except OSError: d={}
    d.update(e_oben=eo,e_unten=eu,h=h,w=w)
    libm.fesetround(AUF); eh=eo*(1+h); libm.fesetround(NAH)
    for k in was:
        t=time.time(); e,g,m={"alle_auf":(eo,w,AUF),"kreise_ab":(eu,w0,AB),"kreise_auf":(eo,w0,AUF),"kreise_h_auf":(eh,w0,AUF)}[k]; z,teile=lauf(e,g,m,kl)
        d[k]=z; d[k+"_teile"]=[t_[2] for t_ in teile]; json.dump(d,open(aus,"w")); print(k,"%.15f"%z,round(time.time()-t),"s",flush=True)
