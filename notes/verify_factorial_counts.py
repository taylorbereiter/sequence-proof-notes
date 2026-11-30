"""Count solutions of sigma(x)=n! for all n up to 30 or 32.

Usage: python verify_factorial_counts.py 30 --cross-check
Dependencies: NumPy and python-flint. No source downloads or local cache required.
"""
import argparse
from itertools import product
from math import factorial, isqrt, prod

from flint import fmpz
import numpy as np


def primes_through(limit):
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[:2] = b'\x00\x00'
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit - p*p)//p + 1)
    return [p for p in range(2, limit + 1) if sieve[p]]


def valuations(value, primes):
    result = []
    for p in primes:
        e = 0
        while value % p == 0:
            value //= p
            e += 1
        result.append(e)
    if value != 1:
        raise ValueError('Integer has prime factors outside the divisor grid')
    return tuple(result)


def prime_power_options(n, primes):
    """List, for each prime q, every sigma(q^a) that divides n!."""
    target = factorial(n)
    powers = [[p**i for i in range(e+1)] for p, e in zip(primes, valuations(target, primes))]
    options = {}

    def record(q, divisor_sum):
        options.setdefault(q, []).append(divisor_sum)

    for factors in product(*powers):
        d = prod(factors)
        if d >= 3 and fmpz(d-1).is_prime():
            record(d-1, d)
        if d < 5:
            continue
        # For odd q, sigma(q^a) and a+1 have the same parity.
        for a in ((3,) if d % 2 == 0 else (2, 4)):
            q = isqrt(d) if a == 2 else int(fmpz(d).root(a))
            if q >= 3 and q % 2 and (q**(a+1)-1)//(q-1) == d and fmpz(q).is_prime():
                record(q, d)

    # For a>=5 the base is smaller than the fifth root of the target.
    # Cover the omitted q=2 cases of exponents 2,3,4 here too.
    for q in primes_through(int(fmpz(target).root(5))):
        a = 2 if q == 2 else 5
        power = q**a
        while power < target:
            d = (q*power-1)//(q-1)
            if target % d == 0:
                record(q, d)
            power *= q
    return options


def divisor_grid(target, primes, groups):
    """Multiply the prime-choice factors using the exponent vectors of divisors."""
    shape = tuple(e+1 for e in valuations(target, primes))
    values = np.zeros(shape, dtype=np.uint64)
    values.flat[0] = 1
    for choices in groups:
        if not choices:
            continue
        # All nonconstant terms of one factor must read its input polynomial.
        previous = values.copy() if len(choices) > 1 else values
        for d in choices:
            exps = valuations(d, primes)
            dst = values[tuple(slice(e, None) for e in exps)]
            src = previous[tuple(slice(0, size-e) for size, e in zip(shape, exps))]
            updated = dst + src
            if np.any(updated < dst):
                raise OverflowError('An unsigned 64-bit coefficient overflowed')
            dst[:] = updated
    return values


def distinguished_counts(n, distinguished, primes, options):
    """Condition on the unique choice whose divisor sum contains distinguished."""
    basis = [p for p in primes if p != distinguished]
    groups = []
    marked_groups = []
    for q in sorted(options, reverse=True):
        ordinary = [d for d in options[q] if d % distinguished]
        marked = [d for d in options[q] if d % distinguished == 0]
        groups.append(ordinary)
        if marked:
            marked_groups.append((ordinary, marked))
    values = divisor_grid(factorial(n)//distinguished, basis, groups)
    result = [0] * (n+1)
    for k in range(1, distinguished):
        result[k] = int(values[valuations(factorial(k), basis)])
    for ordinary, marked in marked_groups:
        # The coefficient of F divided by the group with choices `ordinary`.
        cache = {}
        def excluding_group(t):
            if ordinary and t in cache:
                return cache[t]
            total = int(values[valuations(t, basis)])
            for d in ordinary:
                if t % d == 0:
                    total -= excluding_group(t//d)
            if ordinary:
                cache[t] = total
            return total

        for k in range(distinguished, n+1):
            target = factorial(k)
            for d in marked:
                if target % d == 0:
                    result[k] += excluding_group(target//d)
    return result[1:]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int, choices=(30, 32))
    parser.add_argument('--cross-check', action='store_true', help='also compute the complete grid')
    parser.add_argument('--second-prime-check', action='store_true',
                        help='for 32!, separately condition on 29 and 31')
    args = parser.parse_args()
    if args.second_prime_check and args.n != 32:
        parser.error('--second-prime-check requires 32')
    primes = primes_through(args.n)
    options = prime_power_options(args.n, primes)
    print('Prime groups:', len(options), 'prime powers:', sum(map(len, options.values())), flush=True)
    counts = distinguished_counts(args.n, primes[-1], primes, options)
    if args.second_prime_check:
        secondary = distinguished_counts(args.n, 29, primes, options)
        if secondary != counts:
            raise ValueError('The two distinguished-prime computations differ')
    if args.cross_check:
        basis = primes[::-1]
        values = divisor_grid(factorial(args.n), basis, (options[q] for q in sorted(options)))
        direct = [int(values[valuations(factorial(k), basis)]) for k in range(1,args.n+1)]
        if direct != counts:
            raise ValueError('The direct and distinguished counts differ')
    for k, count in enumerate(counts, 1):
        print(k, count)


if __name__ == '__main__':
    main()
