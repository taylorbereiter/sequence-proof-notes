"""Rational enclosure for the singular series of ten prime digit-power sums."""
from fractions import Fraction
from math import isqrt, prod


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def prime_divisors(n):
    factors = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.add(d)
            n //= d
        d += 1
    if n > 1:
        factors.add(n)
    return factors


# Coefficients in ascending order for x*(x-1)*...*(x-9).
poly = [0, 1]
for digit in range(1, 10):
    following = [0] * (len(poly) + 1)
    for degree, value in enumerate(poly):
        following[degree] -= digit * value
        following[degree + 1] += value
    poly = following
coefficients = poly[1:]
assert all(sum(c*d**k for k, c in enumerate(poly)) == 0 for d in range(10))
exceptional = {p for c in coefficients for p in prime_divisors(abs(c)) if p > 7}
assert exceptional == {19, 23, 29, 131, 1303, 4523, 7129}


def large_prime_factor(p):
    support = sum(c % p != 0 for c in coefficients)
    return 1 + Fraction((-1)**support, (p - 1)**(support - 1))


# Independently count the solutions with all the active coordinates nonzero
# by convolution in F_p. Inactive coordinates drop out of the local factor.
for p in [11, 13, 19, 23, 29, 131]:
    ways = [1] + [0] * (p - 1)
    for c in coefficients:
        if c % p:
            ways = [sum(ways[(b-c*a) % p] for a in range(1, p)) for b in range(p)]
    assert Fraction(p * ways[0], sum(ways)) == large_prime_factor(p)

cutoff = 2000
known = {p for p in range(11, cutoff + 1) if is_prime(p)} | exceptional
small_product = prod(Fraction(p, p - 1)**(11-p) for p in (2, 3, 5, 7))
lower = Fraction(3, 2) * small_product * prod(map(large_prime_factor, known))
# Every omitted prime has a factor 1+1/(p-1)^9. Sum over all larger
# integers and majorize the decreasing series by an integral.
tail_bound = Fraction(1, 8 * (cutoff - 1)**8)
upper = lower / (1 - tail_bound)
scale = 10**18
prefix = lower * scale // 1
assert prefix == upper * scale // 1
print("K_10 lies in the interval of width 1e-18 starting at",
      f"{prefix // scale}.{prefix % scale:018d}")
