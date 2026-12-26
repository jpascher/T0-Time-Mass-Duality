"""A265: Rotverschiebung durch wachsende Massen, Achromatizitaet, SI-Anker."""
import json, math, os
xi=4/30000; hbar=1.054571817e-34; k_B=1.380649e-23; m_e=9.1093837e-31; c=299792458.; eV=1.602176634e-19; Mpc=3.0856775814913673e22
n=0
def check(name, ok, info=""):
    global n; assert ok, name; n+=1; print("OK  "+name+(f"  [{info}]" if info else ""))

print("=== A265: Rotverschiebung durch wachsende Massen ===")
# Linien des Wasserstoffs mit der Masse des Elektrons: E = alpha^2 m c^2/2 (1/n1^2-1/n2^2); 21 cm: ~ alpha^4 m_e^2/m_p, m_e/m_p fest
alpha=1/137.035999
for z in (0.5, 1.0, 9.0):
    f=1/(1+z)                                             # Masse damals / heute, fuer alle Teilchen gleich
    linie=lambda g,a,b: .5*alpha**2*(m_e*g)*c**2*(1/a**2-1/b**2)/(2*math.pi*hbar)
    hfs=lambda g: alpha**4*(m_e*g)**2/(1836.15267*m_e*g)
    v=[linie(1,1,2)/linie(f,1,2), linie(1,2,3)/linie(f,2,3), hfs(1)/hfs(f)]
    check(f"z = {z}: Lyman-alpha, H-alpha und 21 cm im selben Verhaeltnis verschoben", all(abs(q-(1+z))<1e-12 for q in v))
    G_beta=lambda g:(g*m_e)                              # Rate eines Vorgangs mit fester Kopplung ist proportional zur Masse
    check(f"z = {z}: ein Vorgang dauert 1+z mal so lang, b = 1", abs(math.log(G_beta(1)/G_beta(f))/math.log(1+z)-1)<1e-12)
E_H=math.pi/2*xi**10*m_e*c**2; H=E_H/hbar*Mpc/1000
check("E_H = 1,425e-33 eV, c/R* = 66,82 km/s/Mpc", abs(E_H/eV-1.425e-33)<1e-36 and abs(H-66.82)<.01, f"{E_H/eV:.4e} eV, {H:.2f}")
T=(8*math.pi)**.25*xi**2.5*m_e*c**2/k_B
check("T_CMB aus derselben Potenz von xi: 2,7255 K", abs(T-2.72548)<.00057, f"{T:.5f} K")
check("m_e c^2/(k_B T_CMB) = 2,176e9", abs(m_e*c**2/(k_B*2.72548)/2.176e9-1)<5e-4 and abs(xi**-2.5/(8*math.pi)**.25/2.176e9-1)<5e-4)
E_P=math.sqrt(hbar*c**5/6.6743e-11)
check("Planck-Anker: E_H = (2/15) xi^(31/2) E_P, 1,3 % kleiner", abs(2/15*xi**15.5*E_P/E_H-0.987)<.001, f"{2/15*xi**15.5*E_P/eV:.3e} eV")
hier=os.path.dirname(os.path.abspath(__file__)); t=os.path.join(hier,"..","..","..","2","python","Dok280_Skripte","verlauf_419_tafel.json")
if os.path.exists(t):
    d=json.load(open(t)); halb=math.pi*c/1000/H*Mpc/(c*365.25*86400)/1e9
    check("Verlauf aus Dok. 419: Uhren 13,7 Mrd. Jahre, Lichtweg 46,2 Mrd. Lichtjahre, pi R* = 46,0", abs(d["uhren_anfang"]-13.7)<.05 and abs(d["weg_anfang"]-46.2)<.05 and abs(halb-46.0)<.05, f"{d['uhren_anfang']:.2f}, {d['weg_anfang']:.2f}, {halb:.2f}")
else: print("--  Tafel zu Dok. 419 nicht gefunden, Zeit und Lichtweg nicht geprueft")
print(f"\n{n}/{n} bestanden")
