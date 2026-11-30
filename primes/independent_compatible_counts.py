"""Cross-check the decimal boundary cases using SymPy and numerical digit keys."""

from collections import Counter

from sympy import sieve


def key(n):
    # Each base-16 place counts one digit. Zeroes can be inferred at fixed width.
    result = 0
    while n:
        n, digit = divmod(n, 10)
        if digit:
            result += 1 << (4 * (digit - 1))
    return result


if __name__ == "__main__":
    sieve.extend(10**7)
    earlier = Counter()
    target = [(4, 1), (13, 2), (34, 4), (45, 11),
              (68, 39), (67, 160), (47, 738)]
    for width, (singletons, maximum) in enumerate(target, 1):
        current = Counter(key(p) for p in sieve.primerange(10**(width-1), 10**width))
        earlier.update(current)
        assert sum(n for s, n in current.items() if earlier[s] == 1) == singletons
        assert max(earlier[s] for s in current) == maximum
        print(width, sum(current.values()), singletons, maximum)
