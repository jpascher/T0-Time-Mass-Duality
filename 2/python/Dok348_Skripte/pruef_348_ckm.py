"""pruef_348_ckm.py — Spur-Bilinearform auf GF(27), Orbit-Struktur, Kopplungsmatrix"""

def mul27(u,v):
    a1,b1,c1=u; a2,b2,c2=v
    p=[0]*5
    for i,ci in enumerate([a1,b1,c1]):
        for j,cj in enumerate([a2,b2,c2]):
            p[i+j]=(p[i+j]+ci*cj)%3
    while len(p)>3:
        if len(p)==5: c=p.pop(); p[1]=(p[1]+2*c)%3; p[2]=(p[2]+c)%3
        elif len(p)==4: c=p.pop(); p[0]=(p[0]+2*c)%3; p[1]=(p[1]+c)%3
    return tuple(p+[0]*(3-len(p)))

def frob3(u): return mul27(mul27(u,u),u)
def trace(u):
    u3=frob3(u); u9=frob3(frob3(u))
    return (u[0]+u3[0]+u9[0])%3
def bilin(u,v): return trace(mul27(u,v))

one27=(1,0,0); g27=(0,1,0)
pows=[one27]
cur=one27
for _ in range(25): cur=mul27(cur,g27); pows.append(cur)

print("Satz A: Nullstellen-Orbits (korrekte Frobenius-Struktur)")
poly_roots={"f1":[1,3,9],"f2":[17,23,25],"f3":[5,15,19],"f4":[7,11,21]}
for f,roots in poly_roots.items():
    frob_check=[(roots[i]*3)%26 for i in range(3)]
    cyc=[frob_check[0],frob_check[1],frob_check[2]]
    assert sorted(cyc)==sorted(roots), f"{f}: Frobenius-Fehler"
    print(f"  {f}: {roots} → Frobenius: {cyc[0]}→{cyc[1]}→{cyc[2]} ✓")
print("  [B]")

print("\nSatz B: Kopplungsmatrix f3×f4 (Down-Quarks × geladene Leptonen)")
f3=[5,15,19]; f4=[7,11,21]
M=[]
for k1 in f3:
    row=[]
    for k2 in f4:
        b=bilin(pows[k1],pows[k2])
        row.append(0 if b==0 else (1 if b==1 else -1))
    M.append(row)
import numpy as np
M_arr=np.array(M,dtype=float)
assert np.all(np.abs(M_arr).sum(axis=1)==1), "Nicht Permutationsmatrix"
print(f"  Matrix:\n  {M_arr}")
print("  → Permutationsmatrix: jede Generation koppelt genau einmal [B]")

print("\nSatz C, Rechnung mit f3: Kopplungsmatrix f1×f3")
f1=[1,3,9]
M2=[]
for k1 in f1:
    row=[]
    for k2 in f3:
        b=bilin(pows[k1],pows[k2])
        row.append(0 if b==0 else (1 if b==1 else -1))
    M2.append(row)
M2_arr=np.array(M2,dtype=float)
norms=[np.linalg.norm(M2_arr[i]) for i in range(3)]
print(f"  Matrix:\n  {M2_arr}")
print(f"  Zeilennormen: {[round(n,4) for n in norms]}")
print(f"  Normiert: |Mij|=1/√2 für alle Nicht-Null-Einträge")
val=1/np.sqrt(2)
print(f"  1/√2 = {val:.4f}")
print("  → Struktur: 2 Kopplungen pro Generation, je 1/√2 normiert [B]")

print("\nSatz C: Kopplungsmatrix f1×f4 (Neutrinos × geladene Leptonen), Frobenius-Reihenfolge")
f4F=[7,21,11]
M4_arr=np.array([[{0:0,1:1,2:-1}[bilin(pows[k1],pows[k2])] for k2 in f4F] for k1 in f1],dtype=float)
print(f"  Matrix:\n  {M4_arr}")
assert np.array_equal(M4_arr,np.array([[1,0,-1],[-1,1,0],[0,-1,1]],dtype=float)), "M14 weicht ab"
assert np.array_equal(M4_arr,-M2_arr), "M14 ist nicht -M13"
assert sorted((-k)%26 for k in f3)==sorted(f4), "f3 und f4 sind nicht Kehrwerte voneinander"
assert sorted(k%13 for k in f3)==[2,5,6] and sorted(k%13 for k in f4)==[7,8,11], "Klassen modulo 13"
M34=np.array([[{0:0,1:1,2:-1}[bilin(pows[k1],pows[k2])] for k2 in f4F] for k1 in f3],dtype=float)
assert np.array_equal(M34,-np.eye(3)) and np.array_equal(M34,M34.T), "M34 ist nicht -I"
print("  → M14 = -M13 und M34 = -I: Die Beträge hängen nicht davon ab, ob f3 oder f4 die Leptonen trägt [B]")

print("\nSatz B: Kopplungsmatrix f2×f3 (Up- × Down-Quarks), Frobenius-Reihenfolge")
f2F=[17,25,23]
M23=np.array([[{0:0,1:1,2:-1}[bilin(pows[k1],pows[k2])] for k2 in f3] for k1 in f2F],dtype=float)
print(f"  Matrix:\n  {M23}")
S=np.roll(np.eye(3),1,axis=0); w=np.exp(2j*np.pi/3)
U=np.array([[w**(i*j) for j in range(3)] for i in range(3)])/np.sqrt(3)      # Wellen ueber die drei Elemente
D=U.conj().T@M23@U
assert np.array_equal(M23,np.eye(3)-np.ones((3,3))) and np.array_equal(M23@S,S@M23), "M23 ist nicht I-J"
assert np.allclose(D,np.diag([-2,1,1])), "M23 ist zwischen Wellen nicht diagonal"
print("  → M23 = I - J, vertauscht mit dem Dreierzyklus, zwischen Wellen diag(-2, 1, 1): Grundform ohne Mischung [B]")

print("\nZaehlweise aus Dok. 423: f3 und f4 beginnen ein Element spaeter (15, 19, 5 und 21, 11, 7)")
f3v,f4v=[15,19,5],[21,11,7]
Kopp=lambda a,b: np.array([[{0:0,1:1,2:-1}[bilin(pows[k1],pows[k2])] for k2 in b] for k1 in a],dtype=float)
V23=Kopp(f2F,f3v); D2=U.conj().T@V23@U
assert np.array_equal(Kopp(f3v,f4v),-np.eye(3)), "M34 bleibt nicht -I"
assert np.array_equal(Kopp(f1,f4v),np.roll(M4_arr,-1,axis=1)) and np.array_equal(V23,np.roll(M23,-1,axis=1)), "Spalten ruecken nicht reihum weiter"
assert not np.array_equal(V23,M23) and np.array_equal(V23@S,S@V23) and np.allclose(D2,np.diag(np.diag(D2))) and np.allclose(sorted(abs(np.diag(D2))),[1,1,2]), "Grundform mischt"
print("  → M34 = -I, Spalten von M14 und M23 reihum weiter, zwischen Wellen weiter diagonal: ohne Mischung [B]")

print("\nAlle Assertions bestanden. [B]")
