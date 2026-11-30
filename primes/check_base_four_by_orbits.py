"""Check all quaternary prime orbits through width 12, including leading-zero permutations."""

from collections import Counter
from itertools import permutations
from math import factorial, isqrt, prod


def odd_prime_sieve(bound):
    # Index i denotes 2*i+1; bound is even and excluded.
    flags = bytearray(b"\x01") * (bound // 2)
    flags[0] = 0
    for p in range(3, isqrt(bound - 1) + 1, 2):
        if flags[p // 2]:
            start = p*p // 2
            flags[start::p] = bytes(1 + (len(flags) - 1 - start) // p)
    return flags


def chunk_key(n):
    # Three five-bit fields count the digits 1, 2 and 3. Zeroes are implicit.
    key = 0
    for _ in range(6):
        digit = n & 3
        if digit:
            key += 1 << (5*(digit-1))
        n >>= 2
    return key


def sorted_word(key, length):
    counts = [(key >> (5*i)) & 31 for i in range(3)]
    return (0,)*(length - sum(counts)) + tuple(
        digit for digit, count in enumerate(counts, 1) for _ in range(count)
    )


def from_digits(word):
    n = 0
    for d in word:
        n = 4*n + d
    return n


def verify():
    flags = odd_prime_sieve(4**12)
    lookup = [chunk_key(n) for n in range(4**6)]
    below = Counter()
    found = set()
    for width in range(1, 13):
        lo, hi = 4**(width-1), 4**width
        current = Counter()
        if lo <= 2 < hi:
            current[lookup[2]] += 1
        i = flags.find(1, lo // 2, hi // 2)
        while i >= 0:
            n = 2*i + 1
            current[lookup[n >> 12] + lookup[n & 4095]] += 1
            i = flags.find(1, i + 1, hi // 2)
        below.update(current)
        for key in current:
            word = sorted_word(key, width)
            arrangements = factorial(width) // prod(factorial(word.count(d)) for d in range(4))
            if below[key] == arrangements:
                for perm in set(permutations(word)):
                    n = from_digits(perm)
                    if n >= lo:
                        found.add(n)
    assert found == {2, 3, 5, 7, 13, 23, 29, 53}
    print("Permutable primes through 12 base-four digits (decimal):", sorted(found))


if __name__ == "__main__":
    verify()
