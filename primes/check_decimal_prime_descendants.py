"""Check the decimal descendant definitions and the first two levels exactly."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import isqrt


DIGITS = (1, 3, 7, 9)


@lru_cache(None)
def is_prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


@lru_cache(None)
def descendants(n):
    candidates = (2, 3, 5, 7) if n == 0 else [10*n + d for d in DIGITS]
    return sum(1 + descendants(p) for p in candidates if is_prime(p))


def true_primes_to(end):
    prime = bytearray([1]) * (end + 1)
    prime[:2] = bytes(2)
    for p in range(2, isqrt(end) + 1):
        if prime[p]:
            prime[p*p::p] = bytes((end - p*p)//p + 1)
    return prime


def two_level_counts(limit):
    prime = true_primes_to(100 * limit + 99)
    positive = one = incidences = two_patterns = 0
    for root in range(1, limit + 1):
        children = [10*root + d for d in DIGITS if prime[10*root + d]]
        grandchild_count = sum(prime[10*p + d] for p in children for d in DIGITS)
        positive += bool(children)
        one += len(children) == 1 and not grandchild_count
        incidences += len(children)
        two_patterns += len(children)*(len(children) - 1)//2 + grandchild_count
    assert incidences == sum(prime[10:10*limit+10])
    assert incidences - positive <= 3*(positive - one)
    assert positive - one <= two_patterns
    print(f"X={limit}: total children {incidences}, positive roots {positive}, "
          f"exactly one descendant {one}, at least two {positive - one}")


def check_two_vertex_patterns():
    # Ratios of local factors at odd primes other than 5.
    # Only 3 and 7 can divide a sibling difference or final grandchild digit.
    def adjustment(determinant):
        answer = Fraction(1)
        for p in (3, 7):
            if determinant % p == 0:
                answer *= Fraction(p-1, p-2)
        return answer

    siblings = sum(adjustment(b-a) for a,b in combinations(DIGITS, 2))
    chains = sum(adjustment(b) for a in DIGITS for b in DIGITS)
    # The common singular series is (20/3) times the twin prime constant.
    assert siblings == 8 and chains == Fraction(124, 5)
    assert (siblings + chains)*Fraction(20, 3) == Fraction(656, 3)


if __name__ == "__main__":
    first_terms = [83,63,23,22,23,11,29,23,3,4,54,1,9,14,6,7,3,4,7,40,0]
    assert [descendants(n) for n in range(len(first_terms))] == first_terms
    check_two_vertex_patterns()
    two_level_counts(100_000)
