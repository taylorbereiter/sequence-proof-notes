"""Locate and certify the first failure of Balzarotti's bounds. Python standard library."""

from fractions import Fraction
from functools import cache
from itertools import accumulate
from math import isqrt


COUNTEREXAMPLE = 382_416
NEXT_PRIME = 382_427


def nearest_distance_sums(limit):
    prime = bytearray([1]) * (limit + 1)
    prime[:2] = bytes(2)
    for d in range(2, isqrt(limit) + 1):
        if prime[d]:
            prime[d*d::d] = bytes((limit-d*d)//d + 1)
    assert prime[limit]
    distances = [limit] * (limit+1)
    last = -limit
    for n in range(1, limit+1):
        if prime[n]:
            last = n
        distances[n] = n-last
    following = limit
    for n in range(limit, 0, -1):
        if prime[n]:
            following = n
        distances[n] = min(distances[n], following-n)
    distances[0] = 0  # S starts at 1.
    return list(accumulate(distances))


def trial_primes(limit):
    primes = [2]
    for n in range(3, limit+1, 2):
        for p in primes:
            if p*p > n:
                primes.append(n)
                break
            if n % p == 0:
                break
    return primes


def log_ratio_bounds(z):
    # log((1+z)/(1-z)) = 2 sum z^(2j+1)/(2j+1), with a geometric tail bound.
    terms = 12
    square = z*z
    power = z
    lower = Fraction(0)
    for j in range(terms):
        lower += 2*power/(2*j+1)
        power *= square
    upper = lower + 2*power/((2*terms+1)*(1-square))
    return lower, upper


LOG_TWO = log_ratio_bounds(Fraction(1, 3))


@cache
def log_bounds(n):
    k = n.bit_length()-1
    base = 1 << k
    lo, hi = log_ratio_bounds(Fraction(n-base, n+base))
    return k*LOG_TWO[0]+lo, k*LOG_TWO[1]+hi


def check_interval(sums, left, right):
    # Both S(n) and n*log(n) increase. Prove both strict bounds throughout
    # the interval from its endpoints when possible; otherwise bisect.
    lower_ok = right*log_bounds(right)[1] < 4*sums[left]
    upper_ok = 8*sums[right] < 3*left*log_bounds(left)[0]
    if lower_ok and upper_ok:
        return 1
    assert left < right, f"failed to certify n={left}"
    mid = (left+right)//2
    return check_interval(sums, left, mid) + check_interval(sums, mid+1, right)


def main():
    sums = nearest_distance_sums(NEXT_PRIME)
    blocks = check_interval(sums, 131, COUNTEREXAMPLE-1)
    n = COUNTEREXAMPLE
    assert sums[n-1:n+1] == [1_843_373, 1_843_384]
    lo, hi = log_bounds(n)
    assert 1_843_378 < Fraction(3*n, 8)*lo <= Fraction(3*n, 8)*hi < 1_843_379
    primes = trial_primes(NEXT_PRIME)
    p, q = primes[-2:]
    assert (p, q) == (382_391, 382_427)
    endpoint_sum = 1
    for left, right in zip(primes, primes[1:]):
        # The sole odd gap, 2 to 3, contributes zero.
        endpoint_sum += ((right-left)//2)**2
        assert endpoint_sum == sums[right]
    distance_to_right = q-n
    assert endpoint_sum - distance_to_right*(distance_to_right-1)//2 == sums[n]
    print(f"Both strict bounds hold on [131, {n-1}] in {blocks} certified intervals.")
    print(f"S({n})={sums[n]} and 1843378 < (3/8)*{n}*log({n}) < 1843379.")
    print(f"Adjacent primes: {p}, {q}; independently checked {len(primes)} primes.")


if __name__ == "__main__":
    main()
