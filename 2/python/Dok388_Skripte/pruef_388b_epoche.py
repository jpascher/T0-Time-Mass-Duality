#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pruef_388b_epoche.py — Zu welcher Epoche gehört T_CMB^4 = 16 H_0 m_e^3 ?  (Dok. 388, 419)

H_0 = (pi/2) xi^10 m_e ist die feste Rate c/R*. Geprüft werden die drei Lesarten der Beziehung:
alles heute, alles in der Epoche H = c/R*, Temperatur von heute mit der festen Länge R*.
Verlauf der Massen nach Dok. 419, Gl. (verlauf); y = m/m*, Rate in Atomuhren H = u'/y."""
import math

HBAR, KB = 1.054571817e-34, 1.380649e-23
ME = 8.1871057880e-14                      # Ruheenergie des Elektrons in J
MPC, MRD = 3.0856775814913673e22, 3.15576e16   # m, s je Milliarde Jahre
XI, T0, ST = 4/30000, 2.72548, 0.00057     # FIRAS (Fixsen 2009)
H_HEUTE, S_HEUTE, X = 67.96, 0.06, 0.288   # Dok. 419
n = 0

def pruef(bedingung, text):
    global n
    assert bedingung, text
    n += 1
    print(f"  [{n:2d}] {text}")

si = lambda h: h*1e3/MPC                   # km/s/Mpc -> 1/s
t_aus = lambda h: (16*HBAR*si(h)*ME**3)**0.25/KB
h_stern = math.pi/2*XI**10*ME/HBAR*MPC/1e3
h_aus_t = (KB*T0)**4/(16*ME**3)/HBAR*MPC/1e3
s_h = 4*ST/T0*h_aus_t

print("Feste Rate c/R*")
pruef(abs(h_stern-66.82) < 0.005, f"c/R* = (pi/2) xi^10 m_e = {h_stern:.2f} km/s/Mpc")
pruef(abs(h_aus_t-66.81) < 0.01 and abs(s_h-0.06) < 0.01, f"aus T_CMB und m_e: {h_aus_t:.2f} +- {s_h:.2f}")

def verlauf(y, r):
    return (1+y*y)/2 + X*(1-y)**2/y + r*(1-y*y)/y**2

def rate(y, r):
    return math.sqrt(verlauf(y, r))/y*h_stern

licht_heute = 2.4728e-5/(H_HEUTE/100)**2*(1+0.2271*3.044)
r = 0.0
for _ in range(50):
    a, b = 0.90, 0.9999
    for _ in range(80):
        m = (a+b)/2
        if rate(m, r) > H_HEUTE: a = m
        else: b = m
    y0 = (a+b)/2
    r = licht_heute*(H_HEUTE/h_stern)**2*y0**4
schritte = 20000
zeit = sum(1/(y*si(rate(y, r))) for y in (y0+(1-y0)*(k+.5)/schritte for k in range(schritte)))*(1-y0)/schritte/MRD

print("Epoche mit H = c/R*")
pruef(abs(rate(y0, r)-H_HEUTE) < 1e-6, f"heutige Rate {H_HEUTE} bei y = {y0:.4f}")
pruef(abs(zeit-0.48) < 0.01, f"Abstand zur Epoche {zeit:.2f} Mrd. Jahre (Dok. 419: 0,48)")
pruef(0.030 < 1/y0-1 < 0.037, f"Massen dort um {100*(1/y0-1):.1f} % größer")

print("Drei Lesarten von T^4 = 16 H_0 m_e^3")
heute = (T0/t_aus(H_HEUTE))**4
epoche = (T0*y0/t_aus(h_stern))**4
fest = (T0/t_aus(h_stern))**4
pruef((H_HEUTE-h_aus_t)/math.hypot(S_HEUTE, s_h) > 10, f"alles heute: Verhältnis {heute:.4f}, ausgeschlossen")
pruef(abs(1-epoche-0.12) < 0.01, f"alles in der Epoche: Verhältnis {epoche:.4f}, 12 % zu klein, ausgeschlossen")
pruef(abs(t_aus(h_stern)-T0)/ST < 0.2, f"T heute mit R*: Verhältnis {fest:.4f}, {abs(t_aus(h_stern)-T0)/ST:.2f} sigma")

fenster = ST/T0/si(H_HEUTE)/MRD*1e3
print("Zeitfenster")
pruef(abs(fenster-3) < 0.1, f"T_CMB/m_e ändert sich um die Messunsicherheit in {fenster:.1f} Mio. Jahren")
pruef(abs(66.6-h_aus_t)/0.9 < 1, "c/R* aus dem Verlauf (Dok. 419: 66,6 +- 0,9) ist verträglich")
print(f"\n{n}/10 bestanden.")
assert n == 10
