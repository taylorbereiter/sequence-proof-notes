"""Exact small-index checks for the consecutive factorial prime-count ratios."""

from fractions import Fraction
from functools import cache
from math import factorial, isqrt


def check_sieve():
    cutoff = factorial(10)
    prime = bytearray([1]) * (cutoff + 1)
    prime[:2] = bytes(2)
    for p in range(2, isqrt(cutoff) + 1):
        if prime[p]:
            prime[p * p :: p] = bytes((cutoff - p * p) // p + 1)
    a = [sum(prime[factorial(n) + 1 : factorial(n + 1) + 1]) for n in range(10)]
    assert a == [0, 1, 2, 6, 21, 98, 547, 3556, 26738, 227720]
    for n in range(4, 10):
        assert (n - 1) * a[n - 1] < a[n] < n * a[n - 1]
    print("Sieve through 10!: strict inequalities hold for n = 4,...,9.")


def log_unit_bounds(value):
    """Enclose log(value) for rational 1 <= value <= 2."""
    assert 1 <= value <= 2
    z = (value - 1) / (value + 1)
    terms = 8
    lower = 2 * sum(z ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return lower, lower + tail


@cache
def pi_bounds(x):
    """Apply Dusart (6.6), using rational outward enclosures of logarithms."""
    assert x > 60184
    k = x.bit_length() - 1
    log2_lower, log2_upper = log_unit_bounds(Fraction(2))
    unit_lower, unit_upper = log_unit_bounds(Fraction(x, 2**k))
    log_lower = k * log2_lower + unit_lower
    log_upper = k * log2_upper + unit_upper
    assert log_lower > Fraction(11, 10)
    return x / (log_upper - 1), x / (log_lower - Fraction(11, 10))


def check_dusart():
    for n in range(10, 22):
        t = factorial(n)
        prev_lower, prev_upper = pi_bounds(t // n)
        curr_lower, curr_upper = pi_bounds(t)
        next_lower, next_upper = pi_bounds((n + 1) * t)
        lower_gap = next_lower - n * curr_upper + (n - 1) * prev_lower
        upper_gap = next_upper - (n + 1) * curr_lower + n * prev_upper
        assert lower_gap > 0 and upper_gap < 0, n
    print("Rational Dusart bounds: strict inequalities hold for n = 10,...,21.")


if __name__ == "__main__":
    check_sieve()
    check_dusart()
