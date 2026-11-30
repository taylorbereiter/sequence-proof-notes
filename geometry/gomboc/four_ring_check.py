"""Rational verification of the axial profile bounds for four vertex orbits.

Use only Python standard-library integer and rational arithmetic.  The Cosine
Taylor polynomial error uses |cos^(18)|<=1 and the elementary bounds
333/106 < pi < 355/113.  All returned trig bounds are outward-rounded.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial

N=1024
D=10**7
PI_MIN=F(333,106)
PI_MAX=F(355,113)


@lru_cache(maxsize=None)
def cosine(u):
    """Bound cos(pi*u) where u is a fixed rational in [0,1]."""
    assert 0<=u<=1
    x=u*PI_MAX
    est=sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(9))
    err=x**18/factorial(18)+u*(PI_MAX-PI_MIN)
    return max(F(-1),F((D*(est-err))//1,D)),min(F(1),F(-((-D*(est+err))//1),D))


def mult(a,b):
    p=[x*y for x in a for y in b]
    return min(p),max(p)


def cosine_arc(lo,hi):
    return cosine(hi)[0],cosine(lo)[1]


def sine_arc(lo,hi):
    a,b=lo-F(1,2),hi-F(1,2)
    return cosine_arc(F(0) if a<=0<=b else min(abs(a),abs(b)),max(abs(a),abs(b)))


def verify():
    # Five ascent steps; the largest possible antipodal cap depth is
    # cos(pi/5)^5, by Jensen and the endpoint radius product.
    assert cosine(F(1,5))[1]**5 < F(7,20)
    counts=[]
    for i in range(1,5):
        j=5-i
        accepted=0
        for k in range(N):
            lo,hi=F(k,N),F(k+1,N)
            if lo/i>=F(1,2) or (1-hi)/j>=F(1,2):
                continue
            before=cosine(lo/i)[1]**i
            after=cosine((1-hi)/j)[1]**j
            if before*after<F(1,3):
                continue
            rho=(F(1,3)/after,before)
            z=mult(rho,cosine_arc(lo,hi))
            h=mult(rho,sine_arc(lo,hi))
            assert h[1]-z[0] < F(7,10),(i,k,'slope')
            assert h[1] < F(7,10),(i,k,'width')
            if i<=3:
                assert z[0] > -F(1,3),(i,k,'height')
            if i==1:
                assert h[0]+z[0]/5 >= F(1,2)
                assert h[0] >= F(4,5)*(1-z[0])
            elif i==2:
                assert 0<z[0]<=z[1]<F(1,2)
                assert h[0]+z[0]/5 >= F(1,2)
                assert h[0]-z[1]/5 >= F(2,5)
            elif i==3:
                assert z[1]<0
                assert h[0]-z[1]/5 >= F(2,5)
            accepted+=1
        assert accepted>0
        counts.append(accepted)
    # Positive integral of z*(2/5)^2 through height 1/2, and then
    # z*(4/5)^2*(1-z)^2 through the apex. Negative integral uses the
    # upper radius 7/10+z from z=-7/20 to 0.
    a=F(1,2);b=F(7,20);s=F(7,10)
    prim=lambda z:z**2/2-2*z**3/3+z**4/4
    positive=F(4,25)*a*a/2+F(16,25)*(prim(F(1))-prim(a))
    negative=s*s*b*b/2-2*s*b**3/3+b**4/4
    diff=F(2,5)*positive-negative
    assert positive==F(11,300) and negative==F(26411,1920000)
    assert diff==F(583,640000)>0
    print('feasible angle cells',counts,'of',N,'per ring')
    print('net positive axial first-moment bound in units of pi',diff)
    # For k nonaxial orbits, each antipodal ascent has <=k+1 steps.
    # To certify k>=m, it suffices to exclude all ascents with <=m steps.
    for n,m in [(9,7),(10,8),(11,10),(12,11),(13,13),(14,14),(16,17),(20,24)]:
        bmax=cosine(F(1,m))[1]**m
        arg=2*PI_MAX/n
        # At orders in the table arg<1. The odd sine series alternates,
        # and this upper polynomial for 1-sin(arg)/arg increases on [0,1].
        delta_max=arg**2/6-arg**4/120+arg**6/5040
        g=(1-bmax)**2*(1+3*bmax)/(3*(1+bmax)*(2-bmax**2))
        assert g>delta_max,(n,m,g,delta_max)
        print('rotation order',n,'edge bound',2*n*m)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Use standard Python execution with assertions enabled.')
    verify()
