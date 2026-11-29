"""Exact tests of the quadratic descent using the OEIS sum for A108625."""

from functools import cache
from math import comb


@cache
def kernel(n, k):
    if k >= n:
        return 0
    row = sum(comb(n - 1, i) ** 2 * comb(n - 1 + k - i, k - i)
              for i in range(min(k, n - 1) + 1))
    return (-1) ** (n + k - 1) * comb(n - 1, k) * comb(n + k, k) ** 2 * row


for p, top in [(3, 150), (5, 150), (7, 140), (11, 110), (13, 130), (17, 85), (19, 95)]:
    checks = 0
    for n in range(p, top + 1, p):
        reduced = n
        power = 1
        while reduced % p == 0:
            reduced //= p
            power *= p
        for k in range(n + 3):
            diff = kernel(n, k) - kernel(n // p, k // p)
            assert diff % (power * power) == 0, (p, n, k)
            checks += 1
    print(f"p={p}, N <= {top}: {checks} exact values passed")
