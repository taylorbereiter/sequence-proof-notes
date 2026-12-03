"""Rational bounds for the 5+2 shadow coefficient, using the published sharp formula."""
from fractions import Fraction as Q
from math import factorial


def arctan_bounds(x):
    partial = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(10))
    return partial, partial+x**21/21


def cos_bounds(x):
    assert 0<=x<=Q(3,2)
    low=sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(8))
    return low,low+x**16/factorial(16)


def main():
    t,T=arctan_bounds(Q(1,5));s,S=arctan_bounds(Q(1,239))
    pi_min,pi_max=16*t-4*S,16*T-4*s
    lo,hi=Q(59240,100000),Q(59243,100000)
    def arms(beta):
        a=(cos_bounds((pi_max+beta)/6)[0]**6,cos_bounds((pi_min+beta)/6)[1]**6)
        b=(cos_bounds((pi_max-beta)/3)[0]**3,cos_bounds((pi_min-beta)/3)[1]**3)
        return a,b
    low_a,low_b=arms(lo);high_a,high_b=arms(hi)
    assert low_a[0]>low_b[1] and high_a[1]<high_b[0]
    assert 0<lo<hi<pi_min/5
    lower=high_a[0]/cos_bounds(lo)[1]
    upper=low_a[1]/cos_bounds(hi)[0]
    assert Q(34683,100000)<lower<upper<Q(34686,100000)
    # The rational 2.883 threshold is slightly below the true reciprocal.
    assert Q(2883,1000)*upper<1
    assert Q(1000,3883)==1/(1+Q(2883,1000))
    print('PASS: 0.34683 < C(5,2) < 0.34686; C(5,2) < 1000/2883.')
    print('Centroid threshold for a depth-six top support: 1000/3883.')


if __name__=='__main__':
    assert __debug__
    main()
