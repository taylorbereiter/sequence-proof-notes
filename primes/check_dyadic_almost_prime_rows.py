"""Enumerate odd factorizations to check rows 1–8 of OEIS A096352."""

from math import isqrt


def odd_primes(limit):
    return [
        n for n in range(3, limit + 1, 2)
        if all(n % d for d in range(3, isqrt(n) + 1, 2))
    ]


def odd_products(low, high, count, primes, first=0):
    """Count sorted prime multisets of this size with product in [low, high)."""
    if count == 0:
        return int(low <= 1 < high)
    total = 0
    for index in range(first, len(primes)):
        p = primes[index]
        if p**count >= high:
            break
        total += odd_products((low + p - 1) // p, (high + p - 1) // p,
                              count - 1, primes, index)
    return total


def row(x):
    counts = []
    total = 0
    # Every odd factor in the first block is below 2^(x+2).
    # The factor bound decreases in subsequent layers by a ratio 2/3.
    primes = odd_primes(2**(x + 2))
    r = 1
    while 3**r < 2**(x + r + 1):
        lower = 2**(x + r)
        addition = odd_products(lower, 2 * lower, r, primes)
        assert addition > 0
        total += addition
        counts.append(total)
        r += 1
    return counts


published = [
    2, 4, 5, 2, 4, 6, 7, 8, 5, 12, 17, 20, 21, 22, 7, 20, 30, 37, 41,
    44, 46, 47, 13, 40, 65, 81, 91, 96, 99, 101, 102, 103, 23, 75, 131,
    173, 199, 215, 224, 229, 232, 233, 234, 43, 147, 257, 344, 403, 439,
    461, 473, 482, 487, 490, 492, 493,
]

if __name__ == "__main__":
    rows = [row(x) for x in range(1, 9)]
    assert sum(rows[:7], []) == published
    for x, values in enumerate(rows, 1):
        predicted = 2 + (x + isqrt(5 * x*x)) // 2
        assert (predicted == len(values)) == (x < 8)
        print(f"Row {x}: length {len(values)}, Wythoff prediction {predicted}")
    print("Row 8:", *rows[7])
