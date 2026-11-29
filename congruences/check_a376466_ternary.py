"""Exact ternary tests using the original binomial definition of OEIS A376466."""

from functools import cache
from math import comb


@cache
def sequence(n):
    if n == 0:
        return 1
    base_row = [comb(n - 1, i) ** 2 for i in range(n)]
    shifted_row = [comb(n - 1 + i, i) for i in range(n + 1)]
    total = 0
    for k in range(n + 1):
        row = sum(base_row[i] * shifted_row[k - i] for i in range(min(n - 1, k) + 1))
        total += (-1) ** (n + k) * comb(n, k) * comb(n + k, k) ** 2 * row
    return total


def ternary_valuation(n):
    assert n != 0
    e = 0
    while n % 3 == 0:
        e += 1
        n //= 3
    return e


assert [sequence(i) for i in range(5)] == [1, 3, 127, 9435, 866751]
assert sequence(3) - sequence(1) == 3**2 * 1048
for n in range(3, 244, 3):
    delta = sequence(n) - sequence(n // 3)
    assert delta % 3 ** (3 * ternary_valuation(n) - 1) == 0, n
print("Passed all 81 positive multiples of 3 through 243.")
pure = [ternary_valuation(sequence(3**e) - sequence(3**(e - 1))) for e in range(1, 6)]
assert pure == [2, 5, 8, 11, 14]
print(f"Actual valuations at 3, 9, 27, 81, 243: {pure}")
