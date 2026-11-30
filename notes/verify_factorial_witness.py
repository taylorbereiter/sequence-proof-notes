"""Verify one odd squarefree divisor-sum preimage for every n! from 3! to a bound.

Usage: python verify_factorial_witness.py 100000
Requires python-flint. No data files or network requests are needed.
"""
import argparse
import hashlib
import heapq
from itertools import combinations
from math import prod

from flint import fmpz


def transitions(bound):
    """Generate distinct factors c=q+1. The initial factorial 3! equals 6."""
    factors = [6]
    active = {6}
    yield 3, (), 6
    for n in range(4,bound+1):
        if n not in active and fmpz(n-1).is_prime():
            active.add(n)
            heapq.heappush(factors,n)
            yield n, (), n
            continue
        skipped = []
        while factors:
            c = heapq.heappop(factors)
            new = n*c
            if new not in active and fmpz(new-1).is_prime():
                active.remove(c)
                active.add(new)
                heapq.heappush(factors,new)
                for previous in skipped:
                    heapq.heappush(factors,previous)
                yield n, (c,), new
                break
            skipped.append(c)
        else:
            for c, d in combinations(skipped,2):
                new = n*c*d
                if new not in active and fmpz(new-1).is_prime():
                    active.difference_update((c,d))
                    active.add(new)
                    factors = list(active)
                    heapq.heapify(factors)
                    yield n, (c,d), new
                    break
            else:
                raise RuntimeError(f'No certified transition found at n={n}')


def verify(bound):
    if bound < 3:
        raise ValueError('The initial construction begins at 3!')
    factors = set()
    digest = hashlib.sha256()
    largest_prime = 0
    for expected, (n, old, new) in enumerate(transitions(bound),3):
        if expected != n or len(old) != len(set(old)) or not set(old) <= factors:
            raise ValueError(f'Invalid index or removed factor at {n}')
        if n == 3:
            valid_product = (old == () and new == 6)
        else:
            valid_product = (new == n*prod(old))
        if not valid_product or new % 2 or new in factors or not fmpz(new-1).is_prime():
            raise ValueError(f'Invalid replacement at {n}')
        factors.difference_update(old)
        factors.add(new)
        largest_prime = max(largest_prime,new-1)
        digest.update(f'{n} {",".join(map(str,old))} {new}\n'.encode('ascii'))
    if expected != bound:
        raise ValueError('Incomplete certificate chain')
    print('Verified n=3 through', bound, 'final number of primes', len(factors))
    print('Largest prime bit length', largest_prime.bit_length())
    print('Transition SHA-256', digest.hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bound',type=int)
    verify(parser.parse_args().bound)
