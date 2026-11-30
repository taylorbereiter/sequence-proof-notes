"""Check the finite exceptions in A113599 by two independent permutation counts."""

from collections import Counter, defaultdict
from math import factorial, prod


def sparse_count(value, width, limit):
    """Place nonzero digits in slots, using a residue lookup for the last digit."""
    digits = sorted(d for c in str(value) if (d := int(c)) != 0)
    powers = [pow(10, i, width) for i in range(width)]
    available = defaultdict(list)
    for i, p in enumerate(powers):
        available[digits[-1] * p % width].append(i)
    used = set()

    def visit(k, total, previous):
        digit = digits[k]
        low = previous + 1 if k and digits[k-1] == digit else 0
        if k + 1 == len(digits):
            return sum(i >= low and i not in used for i in available[-total % width])
        count = 0
        for i in range(low, width):
            if i in used:
                continue
            used.add(i)
            count += visit(k+1, total + digit * powers[i], i)
            used.remove(i)
            if count >= limit:
                break
        return count

    return min(limit, visit(0, 0, -1))


def subset_count(value, width):
    """Assign labeled nonzero digits one decimal slot at a time, then unlabel."""
    digits = [int(c) for c in str(value) if c != "0"]
    states = [Counter() for _ in range(1 << len(digits))]
    states[0][0] = 1
    power = 1
    for _ in range(width):
        for mask in range(len(states)-2, -1, -1):
            for k, digit in enumerate(digits):
                if mask & (1 << k):
                    continue
                target = states[mask | (1 << k)]
                for residue, ways in states[mask].items():
                    target[(residue + power * digit) % width] += ways
        power = 10 * power % width
    multiplicity = prod(factorial(m) for m in Counter(digits).values())
    quotient, remainder = divmod(states[-1][0], multiplicity)
    assert remainder == 0
    return quotient


def check(last=100):
    exceptions = {}
    for n in range(1, last+1):
        lo = 10**(n-1)
        first = lo + (-lo % n)
        predicted = n * (lo // n + 1)
        for candidate in range(first, 10*lo, n):
            count = sparse_count(candidate, n, n)
            if n <= 100 or candidate != predicted:
                assert count == min(n, subset_count(candidate, n)), (n, candidate)
            if count == n:
                break
        else:
            raise AssertionError(f"No qualifying multiple at width {n}")
        if candidate != predicted:
            exceptions[n] = candidate
    print(f"Checked all widths 1 through {last}. Exceptions:", exceptions)
    expected = {n: a for n, a in [(1, 1), (2, 20), (7, 1000013)] if n <= last}
    assert exceptions == expected
    return exceptions


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--last", type=int, default=100)
    check(parser.parse_args().last)
