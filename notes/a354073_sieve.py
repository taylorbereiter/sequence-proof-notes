"""Exact congruence sieve for inverse-sigma candidates at Mersenne exponent 756839."""

from argparse import ArgumentParser
from array import array
from itertools import chain
from math import isqrt
from time import perf_counter


P = 756839
EXPONENTS = (2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279,
             2203, 2281, 3217, 4253, 4423, 9689, 9941, 11213, 19937, 21701,
             23209, 44497, 86243, 110503, 132049, 216091)


def subset_intervals():
    runs = [(0, 0)]
    for s in EXPONENTS:
        merged = []
        for a, b in sorted(chain(runs, ((a+s, b+s) for a, b in runs))):
            if merged and a <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], max(merged[-1][1], b))
            else:
                merged.append((a, b))
        runs = merged
    return runs


def least_prime_factors(limit):
    spf = array('I', range(limit+1))
    for d in range(2, isqrt(limit)+1):
        if spf[d] == d:
            for n in range(d*d, limit+1, d):
                if spf[n] == n:
                    spf[n] = d
    return spf


def order_two(q, spf):
    order = n = q-1
    while n > 1:
        d = spf[n]
        while n % d == 0:
            n //= d
        while order % d == 0 and pow(2, order//d, q) == 1:
            order //= d
    return order


def divisor_class(q, spf):
    order = order_two(q, spf)
    target = (pow(2, P % order, q) - 1) % q
    if target == 0 or pow(target, order, q) != 1:
        return None
    step = isqrt(order) + 1
    baby, power = {}, 1
    for i in range(step):
        if power not in baby:
            baby[power] = i
        power = 2*power % q
    inv_giant = pow(pow(2, step, q), -1, q)
    for i in range(step+1):
        if target in baby:
            first = (-i*step-baby[target]) % order
            assert pow(2, first, q) * (pow(2, P, q)-1) % q == 1
            return first, order
        target = target * inv_giant % q
    raise AssertionError('subgroup element missing')


def verify(limit):
    flags = bytearray(P)
    intervals = subset_intervals()
    for a, b in intervals:
        flags[P-1-b:P-a] = b'\1' * (b-a+1)
    print('subset sums:', len(intervals), 'intervals,', flags.count(1), 'indices;',
          'largest run', max(intervals, key=lambda u: u[1]-u[0]), flush=True)
    assert flags.count(1) == 704049 and flags[1::2].count(1) == 352023
    checkpoints = {3: 352023, 100: 70896, 1000: 56987, 10000: 44274,
                   100000: 35529, 1000000: 29708, 5000000: 26688}
    milestones = [n for n in checkpoints if n < limit] + [limit]
    spf = least_prime_factors(limit)
    started = perf_counter()
    low = 3
    for high in milestones:
        for q in range(low | 1, high+1, 2):
            if spf[q] != q:
                continue
            result = divisor_class(q, spf)
            if result is not None:
                first, period = result
                size = (P-1-first)//period + 1 if first < P else 0
                flags[first::period] = bytes(size)
        count = flags.count(1)
        if high in checkpoints:
            assert count == checkpoints[high]
        print('primes through', high, ':', count, 'survivors;',
              'elapsed %.1fs' % (perf_counter()-started), flush=True)
        low = high+1
    print('first and last surviving exponents:', flags.find(1), flags.rfind(1), flush=True)
    # Independent direct modular check for the first five surviving exponents.
    checked = 0
    for j, active in enumerate(flags):
        if active:
            assert all(pow(2, j, q)*(pow(2, P, q)-1) % q != 1
                       for q in range(3, limit+1, 2) if spf[q] == q)
            checked += 1
            if checked == 5:
                break


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=5000000)
    options = parser.parse_args()
    assert options.limit >= 3
    verify(options.limit)
