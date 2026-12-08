#!/usr/bin/env python3
"""
pruef_chiralitaet_windung.py
Prueft, ob sich die Z2xZ2-Windungsklassen des T^4 (Dok. 265: raeumliche Windungsparitaet,
zeitliche Windungsrichtung) mit der Gradinvolution in Cl(6) (Dok. 349) verbinden lassen.
Modell: Cl(4,0) fuer die vier Torusrichtungen e1..e4 (e4 = kompakte Zeitrichtung T~),
Cl(6,0) fuer den inneren Sektor f1..f6 (drei Witt-Paare, Dok. 341/344), zusammen Cl(10,0)
in der Jordan-Wigner-Darstellung (32x32).
Benoetigt: numpy.
"""
import numpy as np
from functools import reduce
X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]).astype(complex); I2=np.eye(2)
def kron(*a): return reduce(np.kron,a)
n=5  # fuenf Witt-Paare: zwei fuer T^4, drei fuer Cl(6)
def gam(k,typ):  # Jordan-Wigner: hermitesch, Quadrat +1
    ops=[Z]*k+[X if typ==0 else Y]+[I2]*(n-k-1); return kron(*ops)
G=[gam(k,t) for k in range(n) for t in (0,1)]   # G[0..9]
e=G[0:4]; f=G[4:10]
D=32; Id=np.eye(D)
ok=0; tot=0
def check(name,c):
    global ok,tot; tot+=1; ok+=bool(c); print(("PASS " if c else "FAIL ")+name)
ac=lambda A,B: np.allclose(A@B+B@A,0); cm=lambda A,B: np.allclose(A@B,B@A)
check("Cl(10,0): alle Erzeuger quadrieren zu +1 und antikommutieren paarweise",
      all(np.allclose(g@g,Id) for g in G) and all(ac(G[i],G[j]) for i in range(10) for j in range(i)))
G4=e[0]@e[1]@e[2]@e[3]                 # 4D-Chiralitaet
F6=reduce(np.matmul,f); G6=1j*F6       # innere Gradinvolution (Dok. 349: gamma5 von Cl(6))
check("Dok. 349: (f1...f6)^2 = -1 in Cl(6,0)", np.allclose(F6@F6,-Id))
check("Gamma4^2 = +1, Gamma6^2 = +1", np.allclose(G4@G4,Id) and np.allclose(G6@G6,Id))
check("Dok. 349: Gradinvolution f_k Gamma6 = -Gamma6 f_k (ungerade Grade wechseln das Vorzeichen)", all(ac(G6,fk) for fk in f))
# A: Unabhaengigkeit
check("A1: Gamma4 vertauscht mit allen f_k (4D-Chiralitaet unabhaengig vom inneren Sektor)", all(cm(G4,fk) for fk in f))
check("A2: Gamma6 vertauscht mit allen e_i", all(cm(G6,ei) for ei in e))
# B: Windungsorientierung = Reflexion einer Torusrichtung
R=lambda v: (lambda A: v@A@v)        # Reflexion an der Ebene senkrecht zu v (v^-1 = v)
check("B1: raeumliche Windungsparitaet (Reflexion e1) kehrt Gamma4 um", np.allclose(R(e[0])(G4),-G4))
check("B2: zeitliche Windungsrichtung (Reflexion e4 = T~) kehrt Gamma4 um", np.allclose(R(e[3])(G4),-G4))
check("B3: beide zusammen (Drehung um pi in der (e1,e4)-Ebene) erhalten Gamma4", np.allclose(R(e[3])(R(e[0])(G4)),G4))
th=0.7; Rot=np.cos(th/2)*Id+np.sin(th/2)*e[0]@e[1]
check("B4: stetige Drehungen erhalten Gamma4 (Chiralitaet ist Orientierung, keine Lage)", np.allclose(Rot@G4@np.linalg.inv(Rot),G4))
check("B5: Reflexionen der Torusrichtungen lassen Gamma6 unveraendert", all(np.allclose(R(ei)(G6),G6) for ei in e))
# Spin 1/2: Drehung um 2pi gibt -1
Rot2pi=np.cos(np.pi)*Id+np.sin(np.pi)*e[0]@e[1]
check("B6: Drehung um 360 Grad = -1, um 720 Grad = +1 (halbe Windung, Dok. 050/189)", np.allclose(Rot2pi,-Id) and np.allclose(Rot2pi@Rot2pi,Id))
# C: innere Zahlparitaet
Nint=sum((Id - 1j*f[2*k]@f[2*k+1])/2 for k in range(3))   # Besetzungszahl der drei inneren Witt-Paare
ev=np.round(np.linalg.eigvalsh(Nint).real).astype(int)
check("C1: N_int hat Eigenwerte 0..3 mit Vielfachheiten 4,12,12,4 (je 4 Spinkomponenten aus T^4)",
      [list(ev).count(k) for k in range(4)]==[4,12,12,4])
Par=np.diag(np.exp(1j*np.pi*np.diag(Nint))) if np.allclose(Nint,np.diag(np.diag(Nint))) else None
check("C2: N_int ist in dieser Darstellung diagonal", Par is not None)
check("C3: Gamma6 = -(-1)^N_int (innere Gradinvolution = Zahlparitaet)", np.allclose(G6,-Par) )
# D: Weyl-Bedingung auf dem ganzen Traeger
G10=G4@G6
check("D1: Gamma10 = Gamma4*Gamma6, Gamma10^2 = 1", np.allclose(G10@G10,Id))
P=(Id+G10)/2
check("D2: Weyl-Unterraum Gamma10=+1 hat Dimension 16", round(np.trace(P).real)==16)
check("D3: auf Gamma10=+1 gilt Gamma4 = Gamma6, also Chiralitaet = -(-1)^N_int", np.allclose(P@G4@P,P@G6@P))
# Zaehlung: links mit N gerade, rechts mit N ungerade (oder umgekehrt)
PL=(Id-G4)/2; PR=(Id+G4)/2
cnt={(c,k): round(np.trace(P@Pc@np.diag((np.round(np.diag(Nint).real)==k).astype(float))).real)
     for c,Pc in (('L',PL),('R',PR)) for k in range(4)}
check("D4: im Weyl-Raum traegt jeder innere Zustand genau eine Chiralitaet (je 2 Spinkomponenten)",
      all(cnt[('L',k)]+cnt[('R',k)]==2*[1,3,3,1][k] and min(cnt[('L',k)],cnt[('R',k)])==0 for k in range(4)))
print("   Zaehlung (Chiralitaet, N_int): ", {k:v for k,v in cnt.items() if v})
# E: Teilchen/Antiteilchen
# innere Teilchen-Loch-Abbildung N -> 3-N: Konjugation mit dem Produkt der 'Y-artigen' f's
Hph=f[1]@f[3]@f[5]
Nph=Hph@Nint@np.linalg.inv(Hph)
check("E1: Teilchen-Loch-Abbildung H bildet N_int auf 3 - N_int ab", np.allclose(Nph,3*Id-Nint))
check("E2: H kehrt Gamma6 um (3 ist ungerade)", np.allclose(Hph@G6@np.linalg.inv(Hph),-G6))
T=e[3]
check("E3: zeitliche Windungsumkehr T zusammen mit H erhaelt den Weyl-Raum (Gamma10)",
      np.allclose((T@Hph)@G10@np.linalg.inv(T@Hph),G10))
check("E4: ... und bildet linkshaendig N auf rechtshaendig 3-N ab (Antiteilchen eines linkshaendigen Zustands ist rechtshaendig)",
      np.allclose((T@Hph)@G4@np.linalg.inv(T@Hph),-G4))
print(f"\n{ok}/{tot} Assertionen bestanden")
assert ok==tot
