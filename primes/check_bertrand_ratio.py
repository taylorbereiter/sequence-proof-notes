"""Certify the finite part of the A055496 / A006992 limit bound."""

from fractions import Fraction
from functools import cache
from itertools import count
from math import gcd, isqrt


def split_composite(n):
    """Find a proper factor. Every returned division is verified."""
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        if n % p == 0:
            return p
    for c in count(1):
        slow = fast = 2
        for _ in range(100_000):
            slow = (slow * slow + c) % n
            fast = (fast * fast + c) % n
            fast = (fast * fast + c) % n
            divisor = gcd(abs(slow - fast), n)
            if divisor == n:
                break
            if divisor > 1:
                assert divisor < n and n % divisor == 0
                return divisor


@cache
def factors(n):
    if n == 1:
        return ()
    if prime(n):
        return (n,)
    d = split_composite(n)
    return factors(d) + factors(n // d)


@cache
def prime(n):
    if n < 10_000:
        return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))
    # A failed Fermat test proves compositeness. Passing it never proves primality.
    for a in (2, 3, 5, 7, 11, 13, 17):
        if pow(a, n - 1, n) != 1:
            return False
    divisors = factors(n - 1)
    product = 1
    for q in divisors:
        assert prime(q)
        product *= q
    assert product == n - 1
    # Lucas's criterion. These tests certify order exactly n-1 modulo n.
    for a in range(2, n):
        if pow(a, n - 1, n) == 1 and all(
            pow(a, (n - 1) // q, n) != 1 for q in set(divisors)
        ):
            return True
    return False


def consecutive_prime(x, direction):
    candidate = x + direction
    while not prime(candidate):
        candidate += direction
    return candidate


def main():
    upper = lower = 2
    for _ in range(51):
        upper = consecutive_prime(2 * upper, 1)
        lower = consecutive_prime(2 * lower, -1)
    assert (upper, lower) == (7_070_586_497_075_177, 1_368_988_217_600_167)
    assert lower > 684_943_746_324_434
    # log(lower) > 34 follows from e < 11/4 and (11/4)^34 < lower.
    assert Fraction(11, 4) ** 34 < lower
    assert Fraction(46**2, 1_597_530_000_000 - 1) < Fraction(2, 10**9)
    assert Fraction(1, 34**2) + Fraction(5, 2 * 34) < Fraction(3, 40)
    ratio = Fraction(upper, lower)
    error = Fraction(3, 10**10)
    assert Fraction(51648264069, 10**10) < ratio
    assert ratio / (1 - error) < Fraction(51648264086, 10**10)
    step_error = error / 2
    upper_normalized = Fraction(upper, 2**52)
    lower_normalized = Fraction(lower, 2**52)
    assert Fraction(15699855853, 10**10) < upper_normalized
    assert upper_normalized / (1 - step_error) < Fraction(15699855856, 10**10)
    assert Fraction(30397644787, 10**11) < lower_normalized * (1 - step_error)
    assert lower_normalized < Fraction(30397644793, 10**11)
    print(f"Index 52: upper={upper}, lower={lower}")
    print("Certified limiting ratio: 5.1648264069 < L < 5.1648264086")


if __name__ == "__main__":
    main()
