"""Neutrinotest, Dok. 340, 372, 411 und 412. Python 3 mit NumPy.
Alle Massen in Einheiten von m0. Normale Ordnung, festgelegte Vorzeichen.
Beccaria et al. 2612.18488 Tab. I, NuFIT 7.0 2612.27390 Tab. 2 ATM-tables.
"""
import numpy as np
from math import sqrt, acos, degrees, cos, sin
from cmath import exp

def check(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=2e-11)

def perm(f,n):
    return np.eye(n)[:,[f(j)%n for j in range(n)]]

def pmns(t,x,y,d):
    a,b,c = map(sqrt,(t,x,y))
    A,B,C = map(sqrt,(1-t,1-x,1-y))
    z=exp(1j*d)
    return np.array([[A*B,a*B,b/z],[-a*C-A*c*b*z,A*C-a*c*b*z,c*B],
                     [a*c-A*C*b*z,-A*c-a*C*b*z,C*B]])

def run():
    # k in Z13 including zero. Multiplication by 3 commutes with negation.
    T=perm(lambda j:3*j,13)
    R=perm(lambda j:-j,13)
    check(T@R,R@T)
    Q=np.eye(13)[:,[1,3,9]]
    check(Q.T@R@Q,np.zeros((3,3)))
    check(R@Q,np.eye(13)[:,[12,10,4]])
    C=Q.T@T@Q
    P=perm(lambda j:-j,3)
    check(P@C@P,C.T)
    check([pow(j,-1,13) for j in [1,3,9]],[1,9,3])
    F=np.array([[exp(2j*np.pi*k*r/3) for r in (0,1,-1)] for k in range(3)])/sqrt(3)
    H=1j*(C-C.T)/sqrt(3)
    Z=np.diag([0,1,-1])
    check(F.conj().T@H@F,Z)
    check(P@H@P,-H)
    m=np.array([-1.,-sqrt(14/3),11.])
    h=-m[1]-1
    # General real symmetric copy matrix. Odd term keeps links but increases trace of square.
    rng=np.random.default_rng(411)
    for _ in range(100):
        a=rng.standard_normal((3,3))
        a=a+a.T
        v=rng.normal()
        M=F.conj().T@(a+v*H)@F
        check(abs(M[0,1]),abs(M[0,2]))
        check(np.trace(M@M),np.trace(a@a)+2*v*v)
    # Envelope across both individual 3 sigma ranges for x.
    print("Sonderfall t:",[12*x/(h*(1-x)) for x in (.02046,.02398)])
    for name,t,x in [('Beccaria',.3033,.02212),('NuFIT',.3038,.02237)]:
        r=h*sqrt(t*(1-t))/(sqrt(x)*(12+h*t))
        for y in (4/9,1/2,5/9):
            c=-(1/r-r)*(1-2*y)/(4*sqrt(y*(1-y)))
            d=2*np.pi-acos(c)
            for phase in (d,-d):
                U=pmns(t,x,y,phase)
                check(U.conj().T@U,np.eye(3))
                M=(U*m)@U.conj().T
                check(np.linalg.eigvalsh(M),np.sort(m))
                check(abs(M[0,1]),abs(M[0,2]))
                D=(M[1,1]-M[2,2]).real
                D1=abs(U[1,0])**2-abs(U[2,0])**2
                check((M[0,0]-m[0])*D+(m[0]-m[1])*(m[0]-m[2])*D1,0)
                check(D,(m[2]-m[1])*(1-x)*(2*y-1)*(m[2]-m[0])/(m[2]-M[0,0]))
                # Rephase to make M_e,mu and M_e,tau real. Extract the unique diagonal difference.
                L=np.diag(np.exp(-1j*np.angle(M[0,:]))*[np.sign(M[0,0].real),1,1])
                B=L.conj().T@M@L
                check((F@(B-D/2*Z)@F.conj().T).imag,np.zeros((3,3)))
            print(f"{name:10s} y={y:.6f}  delta={degrees(d):.5f}  D1={D1:+.7f}  eta/m0={D/2:+.7f}")
    print("Alle Prüfungen bestanden.")

if __name__=="__main__":
    run()
