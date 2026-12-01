"""Rational enclosures for the sharp one-edge cap increment on the unit sphere."""
from fractions import Fraction as Q
from math import isqrt


def sqrt_bounds(x):
    assert x >= 0
    scale = 1 << 90
    lower = isqrt((x.numerator * scale * scale) // x.denominator)
    return Q(lower, scale), Q(lower + 1, scale)


def at_small(x):
    assert 0 <= x <= Q(1, 2)
    power = x
    partial = Q(0)
    for k in range(34):
        partial += power / (2*k + 1) if k % 2 == 0 else -power / (2*k + 1)
        power *= x*x
    return partial, partial + power / 69


p5, q5 = at_small(Q(1, 5))
p239, q239 = at_small(Q(1, 239))
PILO, PIHI = 16*p5-4*q239, 16*q5-4*p239


def acos_upper(x_lower):
    assert 0 < x_lower < 1
    # Two half-angle identities put the arctangent argument below one half.
    _, y = sqrt_bounds((1-x_lower)/(1+x_lower))
    d, _ = sqrt_bounds(1+y*y)
    return 4*at_small(y/(1+d))[1]


def increment_upper(k):
    c = 1/k
    lo, hi = c, Q(1)
    for _ in range(45):
        mid = (lo+hi)/2
        t2 = mid*mid
        left = 4*c*c*(1-t2)
        right = t2*(t2-c*c)
        if left > PIHI*PIHI*right:
            lo = mid
        elif left < PILO*PILO*right:
            hi = mid
        else:
            break
    assert hi-lo < Q(1, 10**11)
    # Gamma decreases and eta increases with t.
    gcos = sqrt_bounds((lo*lo-c*c)/(1-c*c))[0]
    ecos = sqrt_bounds(c*c*(1-hi*hi)/(hi*hi*(1-c*c)))[0]
    return (2*c*acos_upper(gcos) + 2*acos_upper(ecos) - PILO*lo)/(2*PILO)


def main():
    for k, n, target in [(Q(3), 9, Q(1977, 1000)), (Q(5223, 5000), 251, Q(1994, 1000))]:
        increment = increment_upper(k)
        covered = 1-1/k + (n-1)*increment
        assert covered < target < 2
        print(f'K={k}, V={n}, cap union / (2*pi) < {target}.')


if __name__ == '__main__':
    main()
