"""Exact enclosure of the centroid shift and a uniform curvature bound."""
from fractions import Fraction as F
from math import isqrt


def sqrt_upper(x):
    scale = 10**8
    m = isqrt((x.numerator*scale**2)//x.denominator)
    v = F(m+1,scale)
    assert v*v > x
    return v


def curvature(k, a, beta, corrected):
    pi_upper = F(22,7)
    C = a/2 if corrected else F(0)
    worst = 0
    for j in range(128):
        lo,hi = F(j,128),F(j+1,128)
        eta1 = 3*pi_upper/2*(1-lo**2)
        D = eta1*(1+k*a)
        E = 3*pi_upper*hi*(1+k*a) + a*k*k*eta1**2*min(F(1),k*3*pi_upper*hi/2)
        h = sqrt_upper(1-lo**2)
        A = h*sqrt_upper(D**4+E**2)
        euclidean = (A+sqrt_upper(A**2+4*D**2))/2
        spherical = euclidean+h*(1+C+hi*D)
        worst = max(worst,spherical)
    margin = 1-4*beta*(1+C)-beta*worst
    return worst,margin


def run():
    a,beta = F(234433,10**6),F(23149,10**6)
    jlo = a/2-a**3/16
    jhi = jlo + a**5/384
    # On q>=9/10, |(q^(3/4))''| <1/4. The spherical mean of (q-1)^2 is 16 beta^2/3.
    assert 1-4*beta > F(9,10)
    assert F(3,16)*F(10,9)**2 < F(1,4)
    xlo,xhi = beta*jlo, beta*jhi/(1-2*beta**2/3)
    assert F(269,100000) < xlo < xhi < F(271,100000)
    print('Axial centroid magnitude for the unmodified decimal Phase-1 lies in (0.00269, 0.00271).')
    bmax = F(23149,10**6)
    assert 1-4*bmax>F(9,10) and 1+4*bmax<F(11,10)
    assert bmax*F(5,36)<F(1,100)
    assert F(5,36)*F(11,10)/(F(9,10)-F(1,100))<1
    for k,upper_a,upper_beta,corrected in [
            (1,F(1,4),F(23149,10**6),True),
            (2,F(1,20),F(1,40),False),
            (3,F(1,40),F(1,40),False)]:
        bound,margin = curvature(k,upper_a,upper_beta,corrected)
        assert margin > 0, (k,float(bound),float(margin))
        print('Curvature certificate',k,upper_a,upper_beta, 'Hessian <',
              (bound.numerator*1000//bound.denominator+1)/1000,
              'positivity margin >', (margin.numerator*100000//margin.denominator)/100000)
    assert 1-F(174,256)>0
    print('PASS. All rational inequalities verified.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    run()
