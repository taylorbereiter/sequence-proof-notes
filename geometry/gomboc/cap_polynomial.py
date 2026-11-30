"""Exact proof of the 111/100 bound on every three-dimensional localization needle."""
from fractions import Fraction as F
from math import comb


# 144 times (111 I(1) I(1-t) - 100 I(t) I_r(1-t)/r), in b and r,
# where the affine needle width is 1-b+(2b-1)t. Row i is the polynomial
# multiplying b**i and its entries are in increasing powers of r.
poly = [
    [132, 1800, -1200, 300],
    [-708, -4800, 4000, -1200],
    [396, 6600, -5600, 1800],
    [2136, -9600, 8000, -2400],
    [-1512, 6000, -6400, 2400],
]


def direct(b,r):
    a=1-b
    delta=2*b-1
    l2=[a*a,2*a*delta,delta*delta]
    one=sum(c/F(k+1) for k,c in enumerate(l2))
    t=sum(c/F(k+2) for k,c in enumerate(l2))
    truncated=sum(c*r**k*(F(1,k+1)-r/F(k+2)) for k,c in enumerate(l2))
    return 144*(111*one*(one-t)-100*t*truncated)


def bernstein(box):
    a,b,c,d=box
    # Transform x=a+(b-a)s and y=c+(d-c)t to the unit square.
    mono=[[F(0)]*4 for _ in range(5)]
    for i,row in enumerate(poly):
        for j,coef in enumerate(row):
            for u in range(i+1):
                X=comb(i,u)*a**(i-u)*(b-a)**u
                for v in range(j+1):
                    mono[u][v]+=coef*X*comb(j,v)*c**(j-v)*(d-c)**v
    return [sum(mono[u][v]*F(comb(k,u),comb(4,u))*F(comb(l,v),comb(3,v))
                for u in range(k+1) for v in range(l+1))
            for k in range(5) for l in range(4)]


def certify(box):
    B=bernstein(box)
    if min(B)>0:
        return 1,min(B)
    a,b,c,d=box
    if b-a>=d-c:
        m=(a+b)/2
        boxes=[(a,m,c,d),(m,b,c,d)]
    else:
        m=(c+d)/2
        boxes=[(a,b,c,m),(a,b,m,d)]
    certs=[certify(x) for x in boxes]
    return sum(x[0] for x in certs),min(x[1] for x in certs)


if __name__=='__main__':
    # Bidegree at most (4,3): identity on a 5 by 4 grid proves identity.
    for i in range(5):
        for j in range(4):
            b,r=F(i,4),F(j,3)
            assert direct(b,r)==sum(c*b**k*r**l for k,row in enumerate(poly) for l,c in enumerate(row))
    count,minval=certify((F(0),F(1),F(0),F(1)))
    print(f"PASS: polynomial identity and {count} Bernstein rectangles, all coefficients >= {minval}.")
