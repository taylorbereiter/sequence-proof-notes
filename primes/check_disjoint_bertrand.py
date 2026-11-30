"""Check the finite prime-window comparison used in the proof for A380277."""

from itertools import accumulate
from math import isqrt


def verify():
    threshold = 2**15
    limit = 2 * threshold
    prime = bytearray([1]) * (limit + 1)
    prime[:2] = bytes(2)
    for d in range(2, isqrt(limit) + 1):
        if prime[d]:
            count = (limit - d*d) // d + 1
            prime[d*d::d] = bytes(count)

    pi = list(accumulate(prime))
    window = [pi[m] - pi[m // 2] for m in range(limit + 1)]
    future_min = window.copy()
    for m in reversed(range(limit)):
        future_min[m] = min(window[m], future_min[m+1])

    maximum = max(window[1:threshold+1])
    exceptions = [p for p in range(2, threshold)
                  if prime[p] and future_min[2*p] < window[p]]
    assert maximum == 1615
    assert exceptions == [3, 5]
    print(f"Maximum through {threshold}: {maximum}")
    print(f"Primes failing the finite comparison: {exceptions}")


if __name__ == "__main__":
    verify()
