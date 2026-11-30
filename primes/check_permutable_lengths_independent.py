"""Count q and 2q+1 prime in (10^7, 10^8), with (10 | 2q+1) = -1.

This segmented sieve marks the two linear forms on the same block of odd q.
Quadratic reciprocity gives (10|p)=(2|p)(p|5) for odd primes p other than 5.
The selected p exceed 11, so for a safe prime p=2q+1 the nonresidue 10
has full order: the only alternative even order is 2, which would give p|99.
"""

from hashlib import sha256
from math import isqrt, prod
from struct import pack


def small_odd_primes(limit):
    return [n for n in range(3, limit + 1, 2)
            if all(n % d for d in range(3, isqrt(n) + 1, 2))]


def cross_out(block, lower_index, residue, p):
    """Remove all local indices >= lower_index congruent to residue mod p."""
    first = lower_index + (residue - lower_index) % p
    if first < len(block):
        count = (len(block) - 1 - first) // p + 1
        block[first::p] = bytes(count)


def run(lower, upper, block_size=1 << 17):
    """Use strict endpoints. Only odd q >= 3 participate."""
    if not (2 <= lower < upper <= 2**32):
        raise ValueError("require 2 <= lower < upper <= 2**32")
    odd_primes = small_odd_primes(isqrt(2 * upper + 1))
    count, digest = 0, sha256()
    block_products = []
    residues = {r for r in range(1, 40, 2) if r % 5 and
                ((r % 8 in (1, 7)) != (r % 5 in (1, 4)))}
    begin = (lower + 1) | 1
    while begin < upper:
        size = min(block_size, (upper - begin + 1) // 2)
        flags = bytearray([1]) * size
        last_q = begin + 2 * (size - 1)
        for p in odd_primes:
            if p * p > 2 * last_q + 1:
                break
            inv2 = (p + 1) // 2
            # q = begin + 2i. Start only when q >= p^2.
            if p * p <= last_q:
                imin = max(0, (p * p - begin + 1) // 2)
                cross_out(flags, imin, -begin * inv2, p)
            # 2q+1 = 2*begin+1 + 4i. Start only when 2q+1 >= p^2.
            imin = max(0, (p * p - (2 * begin + 1) + 3) // 4)
            cross_out(flags, imin, -(2 * begin + 1) * inv2**2, p)
        i = flags.find(1)
        block_factors = []
        while i >= 0:
            q = begin + 2 * i
            if (2 * q + 1) % 40 in residues:
                digest.update(pack("<I", q))
                count += 1
                block_factors.append(q)
            i = flags.find(1, i + 1)
        block_products.append(prod(block_factors))
        begin += 2 * size
    while len(block_products) > 1:
        block_products = [prod(block_products[i:i + 2])
                          for i in range(0, len(block_products), 2)]
    value = block_products[0] if block_products else 1
    # The estimate only selects a starting power. Comparisons are exact.
    exponent = (value.bit_length() - 1) * 30103 // 100000
    power = 10 ** exponent
    while power > value:
        power //= 10
        exponent -= 1
    while 10 * power <= value:
        power *= 10
        exponent += 1
    return count, exponent, digest.hexdigest()


if __name__ == "__main__":
    count, exponent, digest = run(10_000_000, 100_000_000)
    print(f"qualifying prime pairs {count}, floor(log10(product)) {exponent}")
    print(f"SHA-256 of ascending little-endian 32-bit q: {digest}")
