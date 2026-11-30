"""Rigorous decimal enclosures of the three Balazard transition constants.

Usage: python check_balazard_transition_constants.py [upper prime cutoff]
Only the Python standard library is used.
"""
from decimal import Context, Decimal, ROUND_FLOOR, ROUND_CEILING
from math import isqrt
import sys

D = Decimal
lo = Context(prec=32, rounding=ROUND_FLOOR)
hi = Context(prec=32, rounding=ROUND_CEILING)


def ln_bounds(n):
    # Decimal.ln is correctly rounded to nearest, as specified in the library.
    approx = lo.ln(D(n))
    return lo.next_minus(approx), hi.next_plus(approx)


def primes_to(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            first = p * p
            sieve[first::p] = bytes((limit - first) // p + 1)
    return (i for i, flag in enumerate(sieve) if flag)


def constants(limit):
    assert limit >= 100
    harmonic_cut = 200_000
    lower_h, upper_h = D(0), D(0)
    for i in range(1, harmonic_cut + 1):
        lower_h = lo.add(lower_h, lo.divide(D(1), D(i)))
        upper_h = hi.add(upper_h, hi.divide(D(1), D(i)))
    # H_m - log(m+1) < gamma < H_m - log(m).
    lower_gamma = lo.subtract(lower_h, ln_bounds(harmonic_cut + 1)[1])
    upper_gamma = hi.subtract(upper_h, ln_bounds(harmonic_cut)[0])

    bounds = [[D(0), D(0)] for _ in range(3)]
    for p in primes_to(limit):
        loglo, loghi = ln_bounds(p)
        ratios = [(1, p*(p-1)),
                  (3*p+1, (p-1)*(p+1)**2),
                  (1, (p-1)**2)]
        for (a, b), interval in zip(ratios, bounds):
            interval[0] = lo.add(interval[0], lo.divide(lo.multiply(D(a), loglo), D(b)))
            interval[1] = hi.add(interval[1], hi.divide(hi.multiply(D(a), loghi), D(b)))

    # For n>L>=100, each positive summand is <= 4 log(n)/n^2.
    # The decreasing all-integer tail is bounded by its integral from L.
    tail = hi.divide(hi.multiply(D(4), hi.add(ln_bounds(limit)[1], D(1))), D(limit))
    labels = ["unrestricted omega", "squarefree omega", "Omega with multiplicity"]
    for i, (lower, upper) in enumerate(bounds):
        upper = hi.add(upper, tail)
        if i == 2:
            lower, upper = upper.copy_negate(), lower.copy_negate()
        lower = lo.add(lo.add(D(1), lower_gamma), lower)
        upper = hi.add(hi.add(D(1), upper_gamma), upper)
        assert 0 < lower < upper
        print(labels[i], lo.quantize(lower, D(".000001")), hi.quantize(upper, D(".000001")))


if __name__ == "__main__":
    constants(int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000)
