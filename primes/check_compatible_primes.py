"""Exact compatibility counts. A rearrangement with leading zeroes is allowed."""

from collections import Counter
from itertools import permutations
from math import isqrt


def prime_table(limit):
    table = bytearray(b"\x01") * limit
    table[:2] = bytes(2)
    for p in range(2, isqrt(limit - 1) + 1):
        if table[p]:
            n = (limit - 1 - p*p) // p + 1
            table[p*p::p] = bytes(n)
    return table


def orbit_signature(p):
    return "".join(sorted(c for c in str(p) if c != "0"))


def width_counts(width, prime):
    counts, at_width = Counter(), Counter()
    for p in range(2, 10**width):
        if prime[p]:
            key = orbit_signature(p)
            counts[key] += 1
            if p >= 10**(width-1):
                at_width[key] += 1
    histogram = Counter()
    for key, present in at_width.items():
        histogram[counts[key]] += present
    return sum(histogram.values()), histogram[1], max(histogram)


def check_example(prime, digits):
    values = {int("".join(word)) for word in permutations(digits)}
    return sorted(value for value in values if prime[value])


if __name__ == "__main__":
    sieve = prime_table(10**7)
    assert check_example(sieve, "013") == [13, 31, 103]
    for width in range(1, 8):
        total, singletons, maximum = width_counts(width, sieve)
        print(width, total, singletons, f"{100*singletons/total:.9f}%", maximum)
        if width >= 5:
            assert 100 * singletons <= total
