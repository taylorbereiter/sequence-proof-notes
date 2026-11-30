"""Certify an explicit prime for the first ten decimal digit-power tests."""
from math import isqrt

EXAMPLE = 666622228229
POWER_SUMS = (
    53, 313, 2153, 15937, 123113,
    980593, 8000633, 66543937, 561952073, 4802397073,
)


def certify_prime(n):
    if n < 2:
        raise ValueError(f"{n} is smaller than two")
    if n == 2:
        return
    if n % 2 == 0:
        raise ValueError(f"{n} is even")
    for d in range(3, isqrt(n) + 1, 2):
        if n % d == 0:
            raise ValueError(f"{d} divides {n}")


def main():
    digits = tuple(map(int, str(EXAMPLE)))
    assert max(digits) >= 2
    values = tuple(sum(d**k for d in digits) for k in range(1, 11))
    assert values == POWER_SUMS
    assert len(set(values)) == len(values)
    for n in (EXAMPLE,) + values:
        certify_prime(n)
    print(f"{EXAMPLE} is prime. Its first ten digit-power sums are distinct primes:")
    print(*values, sep=", ")


if __name__ == "__main__":
    main()
