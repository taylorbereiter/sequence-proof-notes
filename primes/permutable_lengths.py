"""Count forced prime divisors of a hypothetical non-repunit digit length."""

from hashlib import sha256
from math import isqrt, log10


def collect(lower, upper):
    # Index i stands for 2*i+1.  The last candidate p is 2*upper+1.
    odd_prime = bytearray(b"\x01") * (upper + 1)
    odd_prime[0] = 0
    for step in range(3, isqrt(2 * upper + 1) + 1, 2):
        if odd_prime[step // 2]:
            start = step * step // 2
            count = 1 + (upper - start) // step
            odd_prime[start::step] = bytes(count)
    digest = sha256()
    factors = []
    for q in range((lower + 1) | 1, upper, 2):
        if odd_prime[q // 2] and odd_prime[q]:
            p = 2 * q + 1
            if pow(10, q, p) == p - 1:
                factors.append(q)
                digest.update(q.to_bytes(4, "little"))
    return factors, digest.hexdigest()


def product_tree(values):
    """Multiply in balanced pairs so intermediate products have similar sizes."""
    while len(values) > 1:
        paired = [a * b for a, b in zip(values[::2], values[1::2])]
        if len(values) % 2:
            paired.append(values[-1])
        values = paired
    return values[0]


if __name__ == "__main__":
    factors, digest = collect(10_000_000, 100_000_000)
    certificate = product_tree(factors)
    exponent = int(sum(log10(q) for q in factors))
    # The proposed exponent is accepted only after two exact integer comparisons.
    decimal_power = 10**exponent
    assert decimal_power < certificate < 10 * decimal_power
    print(f"prime pairs = {len(factors)}, floor(log10(product)) = {exponent}")
    print(f"SHA-256 of the increasing q values (uint32 little-endian) = {digest}")
