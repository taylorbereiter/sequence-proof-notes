"""Exact arithmetic checks for the optimal three-dimensional opposition cap."""
from fractions import Fraction as F
from math import comb


def peak(a):
    return 3*(3*a*a+2*a+1)/((a*a+a+1)*(a*a+2*a+3))


def critical(a):
    return 6*a**5+15*a**4+16*a**3+6*a**2-6*a-1


def check_needles():
    # These are the coefficients of 720 [I(1)I(1-t) - I(t)I_r(1-t)/r]
    # at L^(4-k) M^k, expressed in the cubic Bernstein basis for r.
    bern = [[0,60,120,180],[120,80,120,240],[240,110,F(140,3),140],
            [140,80,F(20,3),40],[20,20,0,5]]
    assert min(min(row) for row in bern) == 0
    # Degree (4,3) after setting L=1 makes this grid an exact identity test.
    for M in range(5):
        co = (1,2*M,M*M)
        whole = sum(F(c,k+1) for k,c in enumerate(co))
        first = sum(F(c,k+2) for k,c in enumerate(co))
        for r in (F(0),F(1,3),F(2,3),F(1)):
            partial = sum(c*r**k*(F(1,k+1)-r/F(k+2)) for k,c in enumerate(co))
            true = 720*(whole*(whole-first)-first*partial)
            listed = sum(M**k*sum(q*comb(3,j)*r**j*(1-r)**(3-j) for j,q in enumerate(row))
                         for k,row in enumerate(bern))
            assert listed == true
    # Recover the decreasing-needle boundary value and its derivative.
    # Rational identities below have cleared polynomials of degree at most 15.
    for a in (F(j,20) for j in range(17)):
        co = (1,2*(a-1),(a-1)**2)
        whole = sum(F(c,k+1) for k,c in enumerate(co))
        first = sum(F(c,k+2) for k,c in enumerate(co))
        assert first/(whole*(whole-first)) == peak(a)
        num = 3*(3*a*a+2*a+1)
        den = (a*a+a+1)*(a*a+2*a+3)
        den1 = (2*a+1)*(a*a+2*a+3)+(a*a+a+1)*(2*a+2)
        assert 3*(6*a+2)*den-num*den1 == -3*critical(a)
        m = 3*(1-a**4)/(4*(1-a**3))
        assert (1-m)*(3+m/(m-a)) == peak(a)
    lo,hi = F(46797333595,10**11),F(46797333597,10**11)
    assert critical(lo)<0<critical(hi)
    # Both positive factors of the denominator and the numerator increase.
    den = lambda a:(a*a+a+1)*(a*a+2*a+3)
    num = lambda a:3*(3*a*a+2*a+1)
    assert F(1109790576,10**9) < num(lo)/den(hi)
    assert num(hi)/den(lo) < F(1109790578,10**9)
    assert peak(F(1,2)) == F(132,119)


def check_farthest():
    a = [F(1,3),F(1,3),F(2,3)]
    k = a[0]*a[1]*a[2]
    z = [(1-k*j)/(4*(1-k)) for j in a]
    S = sum(z)
    B = sum(v/j for v,j in zip(z,a))
    top = [1/(1-S)]*3
    bottom = [-1/(j*(B-1)) for j in a]
    sides = [[-1/z[i] if j==i else F(0) for j in range(3)] for i in range(3)]
    dot = lambda p,q:sum(v*w for v,w in zip(p,q))
    d = (-1,-1,1)
    norm = lambda r:dot(r,r)+100*dot(r,d)**2
    assert norm(bottom) > max(map(norm,[top,*sides]))
    assert all(dot(z,p)==-1 for p in sides)
    assert (3-dot(z,bottom))/(1+dot(z,top)) == F(1053,965)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    check_needles()
    check_farthest()
    print("PASS. Sharp cap lies between 1.109790576 and 1.109790578.")
    print("An admissible farthest vertex can force a coefficient of 1053/965.")
