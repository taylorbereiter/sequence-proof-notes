"""Exact endpoint and decimal checks for the four Kimberling prime arrays."""

from fractions import Fraction
from functools import cache


BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
FIRST_12_BASE_PSEUDOPRIME = 318_665_857_834_031_151_167_461
X_THEOREM = 684_943_746_324_434

# Each prefix is the conjectured limit multiplied by 10^6 and truncated.
ARRAYS = (
    ("A229607", 2, -1, 52, [303976, 4249137, 6857407, 12235210]),
    ("A229608", 2, +1, 52, [1569985, 2677285, 8230592, 10709142]),
    ("A229609", 3, -1, 34, [431270, 636059, 3229697, 5015914]),
    ("A229610", 3, +1, 34, [928655, 1447047, 2038260, 4753271]),
)


@cache
def is_prime(n):
    # Sorenson and Webster (2017) prove this test is exact below the threshold.
    assert n < FIRST_12_BASE_PSEUDOPRIME
    if n < 2:
        return False
    for base in BASES:
        if n % base == 0:
            return n == base
    odd = n - 1
    exponent = 0
    while odd % 2 == 0:
        exponent += 1
        odd //= 2
    for base in BASES:
        residue = pow(base, odd, n)
        if residue in (1, n - 1):
            continue
        for _ in range(exponent - 1):
            residue = residue * residue % n
            if residue == n - 1:
                break
        else:
            return False
    return True


def step(p, multiplier, direction):
    q = multiplier * p + direction
    while not is_prime(q):
        q += direction
    return q


def next_seed(seeds, multiplier, direction):
    # A previous row is strictly increasing, so its initial segment completely
    # decides whether a proposed prime q occurs in it.
    q = 2
    heads = list(seeds)
    while True:
        for i, value in enumerate(heads):
            while value < q:
                value = step(value, multiplier, direction)
            heads[i] = value
        if q not in heads:
            return q
        q = step(q, 1, 1)


def verify():
    c = Fraction(46**2, 1_597_530_000_000 - 1)
    tail = c * (Fraction(1, 34**2) + Fraction(5, 68))
    assert c < Fraction(2, 10**9) and tail < Fraction(15, 10**11)
    for label, multiplier, direction, n, expected in ARRAYS:
        seeds = []
        for row, prefix in enumerate(expected, 1):
            seed = next_seed(seeds, multiplier, direction)
            seeds.append(seed)
            t = seed
            for _ in range(n - 1):
                t = step(t, multiplier, direction)
            assert t > X_THEOREM and Fraction(11, 4)**34 < t
            normalized = Fraction(t, multiplier**n)
            if direction < 0:
                lo, hi = normalized * (1 - tail), normalized
            else:
                lo, hi = normalized, normalized / (1 - tail)
            assert Fraction(prefix, 10**6) < lo <= hi < Fraction(prefix + 1, 10**6)
            print(f"{label} row {row}: seed={seed}, t({n})={t}, floor(10^6 L)={prefix}")


if __name__ == "__main__":
    verify()
