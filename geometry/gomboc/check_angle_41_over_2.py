"""Rational estimates for the geometric-mean support argument."""
from fractions import Fraction as Q
from check_angle_21 import cos_bounds, sec_power_exceeds


def check():
    cap = Q(54, 41)
    assert cos_bounds(Q('1.423'))[0] > Q(6, 41)
    assert cos_bounds(Q('1.90'))[0] > -Q(1, 3)
    assert sec_power_exceeds(Q('3.228'), 19, cap)
    assert Q('1.423') + Q('1.90') > Q('3.228')
    assert sec_power_exceeds(Q('1.423'), 9, Q('1.119'))
    theta = Q('1.439')
    assert cos_bounds(theta)[0] > Q(6, 41) / Q('1.119')
    for vertices, target in [(9, Q('1.160')), (10, Q('1.138'))]:
        assert sec_power_exceeds(theta, vertices - 2, target)
        assert sec_power_exceeds(Q('1.545'), vertices - 1, target)
    assert cos_bounds(Q('1.19'))[1] < Q('1.119') / 3
    eps = Q('.405')
    assert Q(223, 71) - Q('1.545') - Q('1.19') > eps
    # tan(x) >= x + x^3/3 by (tan x)' = 1 + tan(x)^2.
    # sin(x) <= x bounds tan(x) from above using the cosine enclosure.
    turn = theta / 7
    assert eps + eps**3/3 > 2 * turn / cos_bounds(turn)[0]
    assert Q('1.160') * Q('1.138') > cap
    print('Verified rational estimates for the 41/2 radius ratio.')


if __name__ == '__main__':
    check()
