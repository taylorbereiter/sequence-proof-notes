"""Exact elementary estimates used in the 17-edge radius-ratio argument."""
from fractions import Fraction as Q
from math import factorial


def cos_bounds(x):
    # For 0 <= x <= 2 the alternating tail has decreasing magnitudes.
    assert 0 <= x <= 2
    upper = sum((-1)**j * x**(2*j) / factorial(2*j) for j in range(9))
    lower = upper - x**18 / factorial(18)
    return lower, upper


def sec_power_exceeds(angle, segments, threshold):
    lower, upper = cos_bounds(angle / segments)
    return lower > 0 and threshold * upper**segments < 1


def check():
    a = Q('1.4274')
    assert cos_bounds(a)[0] > Q(1, 7)               # acos(1/7) > a
    assert cos_bounds(Q('1.90'))[0] > -Q(1, 3)     # acos(-1/3) > 1.90
    assert cos_bounds(Q('1.231'))[1] < Q(1, 3)     # acos(1/3) < 1.231
    for steps, bound in [(19, '3.084'), (16, '2.829'), (17, '2.916')]:
        assert sec_power_exceeds(Q(bound), steps, Q(9, 7))
    assert Q('3.084') < Q('1.90') + a
    assert Q('2.829') < 2 * a
    assert Q('2.916') - a < Q('1.489')
    # The classical Archimedean lower bound 223/71 < pi suffices.
    assert Q(223, 71) - Q('1.489') - Q('1.231') > Q('.420')
    assert sec_power_exceeds(2 * a, 17, Q('1.2723'))
    assert (1 - Q('1.2723') * Q(7, 9)) / Q('.420') < Q('.025')
    assert sec_power_exceeds(2 * a - Q('.050'), 15, Q('1.3'))
    assert Q('1.3') > Q(9, 7)
    print('Verified all rational estimates for R/r < 21 when E = 17.')


if __name__ == '__main__':
    check()
