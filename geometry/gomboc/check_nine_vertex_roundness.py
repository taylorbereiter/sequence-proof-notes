"""Rational enclosures for the nine-vertex centered radius-ratio lower bound."""
from fractions import Fraction as Q
from check_angle_21 import cos_bounds, sec_power_exceeds


def atan_bounds(x):
    upper = sum((-1)**i * x**(2*i+1)/(2*i+1) for i in range(9))
    return upper-x**19/19, upper


def check():
    a, b = atan_bounds(Q(1,5))
    c, d = atan_bounds(Q(1,239))
    lo, hi = 16*a-4*d, 16*b-4*c  # Machin's identity for pi.
    low_ratio, high_ratio = Q('2.075'), Q('2.076')
    assert low_ratio * cos_bounds(lo/7)[1]**7 < 1
    assert high_ratio * cos_bounds(hi/7)[0]**7 > 1
    max_cos_sq = 1-1/high_ratio**2
    # f(pi/2)>1.804 and f(pi/4)>1.24, whenever sin(beta)>=1/high_ratio.
    assert cos_bounds(Q('1.804')/2)[0]**2 > max_cos_sq/2
    assert cos_bounds(Q('1.24')/2)[0]**2 > max_cos_sq*cos_bounds(lo/8)[1]**2
    assert sec_power_exceeds(lo/2+Q('1.804'), 8, high_ratio)
    assert sec_power_exceeds(2*Q('1.804'), 9, high_ratio)
    assert sec_power_exceeds(lo/2+2*Q('1.24'), 9, high_ratio)
    print('Verified 2.075 < sec(pi/7)^7 < 2.076 and all three angular contradictions.')
    # The sphere radius and horizontal centroid of the quartic are given in quartic.tex.
    squared_radius = 11+Q(1,196)
    lower, upper = Q('3.3173938'), Q('3.317394')
    assert lower**2 < squared_radius < upper**2
    atan_lower = lo/2 - atan_bounds(1/lower)[1]
    delta_upper = 1-3*((1+1/squared_radius)*atan_lower/upper-1/squared_radius)
    assert delta_upper < Q(1,80)
    shift = (1+Q(1,80))/14
    limit = Q('1.0446')
    assert (lower+shift)/(lower-shift) < limit
    assert sec_power_exceeds(lo, 113, limit)
    print('Verified the 226-edge obstruction to sufficiently close approximation of the quartic.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    check()
