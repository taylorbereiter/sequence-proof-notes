"""Verify two-block divisor-sum witnesses for Flammenkamp's 5880 proper rows.

Pass mpn.gz as the sole argument. The program needs only the Python standard library.
The primality of original large source factors is a separate input certificate.
"""

import gzip
import hashlib
import re
import sys
from bisect import bisect_right
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path


SHA256 = 'acd1e1e65ff070ef74c5a4ca1ee261c00eb9dc90e614ff1f25943f6e5a47bc4f'


def replacements():
    bound = 300_000
    prime = bytearray([1]) * (bound + 1)
    prime[:2] = bytes(2)
    for i in range(2, isqrt(bound) + 1):
        if prime[i]:
            prime[i*i::i] = bytes((bound - i*i)//i + 1)
    primes = [i for i in range(2, bound+1) if prime[i]]
    inverse = defaultdict(list)
    inverse[1].append((1, ()))
    for i, p in enumerate(primes):
        inverse[p+1].append((p, (p,)))
        if p*p <= bound:
            for q in primes[i+1:bisect_right(primes, bound//p)]:
                inverse[(p+1)*(q+1)].append((p*q, (p, q)))
    inverse[40].append((27, (3,)))
    for p, q in [(59, 27961), (271, 101058053), (37, 150151), (5, 87121)]:
        inverse[(p+1)*(q+1)].append((p*q, (p, q)))
    return inverse


@cache
def is_prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def checked_sigma(y, bases):
    remaining, result = y, 1
    assert len(bases) <= 2 and len(bases) == len(set(bases))
    for p in bases:
        assert is_prime(p) and remaining % p == 0
        power, geometric = 1, 1
        while remaining % p == 0:
            remaining //= p
            power *= p
            geometric += power
        result *= geometric
    assert remaining == 1
    return result


def find_witness(k, blocks, m, inverse, biggest):
    small = [block for block in blocks if block[1] <= k * biggest]
    for size in (1, 2):
        for subset in combinations(small, size):
            sigma_d = prod(b[1] for b in subset)
            if sigma_d % k:
                continue
            quotient = sigma_d // k
            for y, bases in inverse.get(quotient, ()):
                d = prod(b[0] for b in subset)
                u = m // d
                if gcd(y, u) == 1:
                    assert gcd(d, u) == 1 and d*u == m
                    sigma_u = prod(s for block,s in blocks if block not in {z[0] for z in subset})
                    assert sigma_u * checked_sigma(y,bases) == m
                    return size,y
    raise AssertionError('No witness for row')


def verify(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SHA256
    inverse = replacements()
    biggest = max(inverse)
    orders, sizes, targets, highest = Counter(), Counter(), set(), 0
    with gzip.open(path, 'rt', encoding='latin-1') as file:
        for raw in file:
            row = raw.rstrip('\n').split('|')
            k = ord(row[0]) - ord('a') + 1
            if k < 3:
                continue
            blocks, primes = [], set()
            for field in row[6].split('.'):
                match = re.fullmatch(r'(\d+)(?:\^(\d+))?', field)
                p, e = int(match[1]), int(match[2] or 1)
                assert p >= 2 and e > 0 and p not in primes
                primes.add(p)
                blocks.append((p**e, sum(p**i for i in range(e+1))))
            m = prod(b[0] for b in blocks)
            assert m not in targets and k*m == prod(b[1] for b in blocks)
            targets.add(m)
            size,y = find_witness(k, blocks, m, inverse, biggest)
            highest = max(highest,y)
            orders[k] += 1
            sizes[size] += 1
    assert len(targets) == 5880
    print('Abundancy counts:', sorted(orders.items()))
    print('Witness block counts:', sorted(sizes.items()), 'maximum replacement:',highest)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python check_a354073_two_blocks.py mpn.gz')
    verify(Path(sys.argv[1]))
