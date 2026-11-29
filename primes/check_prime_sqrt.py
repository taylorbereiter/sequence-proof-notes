"""Independent prime-square verification by queries on the prime-counting function."""
from bisect import bisect_left, bisect_right
from itertools import accumulate
from math import isqrt

limit = 359999
sieve_end = 1002000
sieve = bytearray(b"\x01") * (sieve_end + 1)
sieve[:2] = b"\x00\x00"
for q in range(2, isqrt(sieve_end) + 1):
    if sieve[q]:
        start = q * q
        sieve[start::q] = bytes((sieve_end - start) // q + 1)
primes = [n for n, flag in enumerate(sieve) if flag]
pc = list(accumulate(sieve[:limit + 1]))


def prime_count(lo, hi):
    lo = max(lo, 2)
    return pc[hi] - pc[lo - 1] if lo <= hi else 0


def minus(n):
    u = (n + 1) // 2
    i = bisect_right(primes, isqrt(n)) - 1
    available = 0
    while i >= 0 and available < 2:
        q = primes[i]
        if q*q + 2*q < n - u:
            break
        available += prime_count(n - q*q - 2*q, min(n-q*q, u))
        i -= 1
    return min(2, available)


def plus(n):
    start = isqrt(n + 2)
    i = bisect_left(primes, start)
    while primes[i] ** 2 < 2*n:
        q = primes[i]
        if prime_count(q*q - n, min(n-1, q*q+2*q-n)):
            return True
        i += 1
    return False


without, unique, plus_exc = [], [], []
for n in range(limit + 1):
    found = minus(n)
    if found == 0:
        without.append(n)
    if found == 1:
        unique.append(n)
    if n >= 3 and not plus(n):
        plus_exc.append(n)
max_gap = max(q - p for p, q in zip(primes, primes[1:]) if p <= 1000000)
assert without == list(range(6))
assert unique == [6, 23, 24, *range(111, 121)]
assert not plus_exc
assert max_gap == 114
print("Verified:", without, unique, plus_exc, max_gap)
