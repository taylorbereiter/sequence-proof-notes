"""Finite arithmetic checks for simultaneous prime decimal digit statistics.

Source terms: https://oeis.org/A176179 and https://oeis.org/A176196.
Run with Python 3.8 or later; no external libraries or data files are needed.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import isqrt

A176179 = (11, 101, 113, 131, 199, 223, 311, 337, 353, 373, 449, 461, 463,
           641, 643, 661, 733, 829, 883, 919, 991, 1013, 1031, 1103, 1301,
           1439, 1451, 1471, 1493, 1499, 1697, 1741, 1949, 2089, 2111, 2203,
           2333, 2441, 2557, 3011, 3037, 3307, 3323, 3347, 3491, 3583, 3637,
           3659, 3673, 3853, 4049, 4111, 4139, 4241, 4337, 4373, 4391, 4409)
A176196 = (11, 101, 113, 131, 223, 311, 353, 461, 641, 661, 883, 1013, 1031,
           1103, 1301, 1439, 1451, 1471, 1493, 1697, 1741, 2111, 2203, 3011,
           3347, 3491, 3659, 4139, 4337, 4373, 4391, 4733, 4931, 5303, 5639,
           5693, 6197, 6359, 6719, 6791, 6917, 6971, 7411, 7433)


def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((limit-p*p)//p + 1)
    return [p for p, active in enumerate(flags) if active]


def check_primes():
    primes = sieve(104729)
    assert len(primes) == 10000
    powers = [[d**k for d in range(10)] for k in range(1, 10)]

    @lru_cache(maxsize=None)
    def prime(n):
        if n < 2:
            return False
        assert isqrt(n) < primes[-1]
        for p in primes:
            if p*p > n:
                return True
            if n % p == 0:
                return False
        raise AssertionError("insufficient trial primes")

    prefix_counts = [0] * 9
    sequences = {3: [], 4: []}
    sum_count = cube_count = joint_count = all_hist_prime = 0
    square_count = fourth_count = fourth_and_first = 0
    for p in primes:
        digits = [int(d) for d in str(p)]
        sums = [sum(row[d] for d in digits) for row in powers]
        hist = [0] * 10
        q = p
        while q:
            q, d = divmod(q, 10)
            hist[d] += 1
        assert sums == [sum(c * d**k for d, c in enumerate(hist))
                        for k in range(1, 10)]
        passes = [prime(value) for value in sums]
        square_count += passes[1]
        fourth_count += passes[3]
        fourth_and_first += passes[0] and passes[3]
        sum_count += passes[0]
        cube_count += passes[2]
        joint_count += passes[0] and passes[2]
        all_hist_prime += all(prime(h) for h in hist[1:])
        for r in range(1, 10):
            if not passes[r-1]:
                break
            prefix_counts[r-1] += 1
            if (r == 3 and p <= 4409) or (r == 4 and p <= 7443):
                sequences[r].append(p)
    assert tuple(sequences[3]) == A176179 and tuple(sequences[4]) == A176196
    assert prefix_counts == [4086, 1558, 683, 166, 55, 33, 3, 3, 3]
    assert (sum_count, cube_count, joint_count) == (4086, 2327, 1969)
    assert (square_count, fourth_count, fourth_and_first) == (1918, 760, 654)
    print("Published lists:", len(sequences[3]), "through 4409;", len(sequences[4]), "through 7443")
    print("First 10000 primes; initial power ranks 1..9:", prefix_counts)
    print("Digit sum, cube sum, both:", sum_count, cube_count, joint_count)
    print("Square sum, fourth-power sum, fourth and first:", square_count, fourth_count, fourth_and_first)
    print("All nine nonzero-digit counts prime in this finite sample:", all_hist_prime)


DIGITS = tuple(range(1, 10))
ROWS = [tuple(d**k for d in DIGITS) for k in range(1, 10)]
IDENTITY = [tuple(int(i == j) for j in DIGITS) for i in DIGITS]


def rank_mod(rows, p):
    echelon = {}
    for row in rows:
        v = [a % p for a in row]
        for col in range(9):
            if v[col] == 0:
                continue
            if col not in echelon:
                inv = pow(v[col], -1, p)
                echelon[col] = [b * inv % p for b in v]
                break
            factor = v[col]
            v = [(a - factor*b) % p for a,b in zip(v, echelon[col])]
    return len(echelon)


def local_factor(forms, p):
    # Inclusion-exclusion for nonzero values of forms on F_p^9.
    # At 3, the input prime already forces the ordinary digit sum nonzero.
    constraints = list(forms)
    if p == 3:
        constraints.append(ROWS[0])
    count = 0
    for k in range(len(constraints) + 1):
        for zero_forms in combinations(constraints, k):
            count += (-1)**k * p**(9-rank_mod(zero_forms, p))
    sample = p**9 if p != 3 else 2*p**8
    return Fraction(count, sample) / Fraction(p-1, p)**len(forms)


def check_local_factors():
    # For power rows 1..r, the determinant of the first r columns is
    # (1*...*r) times the Vandermonde determinant on 1,...,r. Its prime
    # factors are <= r. The 2 by 2 minor of rows 1 and 3 on 1,2 is 6.
    # Thus primes larger than 7 other than the checked generic sample
    # have unit factors for r<=9. Identity rows are independent at every p.
    bad = [2, 3, 5, 7]
    for r in range(1, 10):
        calculated = Fraction(1)
        for p in bad:
            calculated *= local_factor(ROWS[:r], p)
        expected = Fraction(3, 2)
        for p in bad:
            if p <= r:
                expected *= Fraction(p, p-1)**(r-p+1)
        assert calculated == expected and local_factor(ROWS[:r], 11) == 1
        if r in (3, 4):
            assert calculated == {3: 9, 4: 27}[r]
        print("Power ranks", r, "K =", calculated)
    pair = [ROWS[0], ROWS[2]]
    assert local_factor(pair, 2)*local_factor(pair, 3) == Fraction(9, 2)
    assert all(local_factor(pair, p) == 1 for p in (5,7,11))
    # An independent direct enumeration conditional on h_d != 0 mod 3.
    nonzero = sum(sum(d*h for d,h in zip(DIGITS, values)) % 3 != 0
                  for values in product((1,2), repeat=9))
    histogram_factor = Fraction(nonzero, 2**9) / Fraction(2,3)
    assert nonzero == 336 and histogram_factor == Fraction(63,64)
    assert histogram_factor == local_factor(IDENTITY, 3)
    assert all(local_factor(IDENTITY, p) == 1 for p in (2,5,7,11))
    print("Digit sum and cube sum K = 9/2; nine independent histogram counts K = 63/64")


if __name__ == "__main__":
    check_primes()
    check_local_factors()
