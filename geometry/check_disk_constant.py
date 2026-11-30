"""Independent interval check of the equal-disk factor in adjacent-edge coordinates."""
from fractions import Fraction as F
from math import isqrt


def arctangent_bounds(reciprocal):
    """For odd number of positive-negative pairs, consecutive partial sums enclose atan."""
    x = F(1,reciprocal)
    even = sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(32))
    return even, even+x**65/65


def pi_bounds():
    a,b = arctangent_bounds(5)
    c,d = arctangent_bounds(239)
    # Machin's identity pi/4 = 4 atan(1/5)-atan(1/239).
    return 16*a-4*d, 16*b-4*c


def disk_interval(steps=16384, precision=100000):
    """Enclose J=integral_0^1 max(sqrt(1-t²)-t,0)^3 dt."""
    lower,upper = 0,0
    for k in range(steps+1):
        root = isqrt((steps**2-k**2)*precision**2)
        low = max(0,root-k*precision)**3
        high = max(0,root+1-k*precision)**3
        if k:
            lower += low
        if k < steps:
            upper += high
    denominator = steps**4*precision**3
    return F(lower,denominator),F(upper,denominator)


if __name__ == "__main__":
    pi_lo,pi_hi = pi_bounds()
    lo,hi = disk_interval()
    assert lo < 3*(pi_lo-2)/16 < 3*(pi_hi-2)/16 < hi
    assert hi-lo < F(1,16000)
    # Radius-one disk. Fix the orientation and use the sector 0<=y<=x.
    # The allowed circumradii have 0<=r<=sqrt(1-y²)-x. Integration in r
    # and x with the 2r lattice density gives S=(4pi/3) J. T=4S is the
    # ordered adjacent-edge integral, so T/area² = 16J/(3pi).
    mass_lo,mass_hi = 16*lo/(3*pi_hi),16*hi/(3*pi_lo)
    assert mass_lo < 1-2/pi_lo <= 1-2/pi_hi < mass_hi
    assert mass_lo > F(3633,10000) and mass_hi < F(3635,10000)
    print("Rational disk integration brackets the oriented coefficient between 0.3633 and 0.3635.")
