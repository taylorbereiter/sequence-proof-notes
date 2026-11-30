"""Verify the exact binary valuation of A362676 with integer arithmetic."""

from math import comb


def v2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def from_definition(n):
    return sum(4**(n-k) * comb(n, k) * comb(n-1, k) * comb(2*k, k)
               for k in range(n + 1))


def koe_recurrence(limit):
    """Kotesovec's recurrence and the first three entries on OEIS A362676."""
    values = [1, 4, 32]
    for n in range(3, limit + 1):
        left = (n-1) * n**2 * (3*n**2 - 9*n + 7)
        previous = 4 * (n-1) * (15*n**4 - 60*n**3 + 80*n**2 - 40*n + 8)
        earlier = 4 * (n-2) * (4*n-7) * (4*n-5) * (3*n**2 - 3*n + 1)
        new, rem = divmod(previous * values[-1] - earlier * values[-2], left)
        assert rem == 0
        values.append(new)
    return values


def inverse_binomial_sanity():
    """Sum the first 100 terms of G(4) exactly modulo 2^120."""
    modulus = 2**120
    answer = 0
    for k in range(1, 101):
        denominator = k**2 * comb(2*k, k)
        shift = v2(denominator)
        unit = denominator >> shift
        answer += 2**(2*k-shift) * pow(unit, -1, modulus)
    assert answer % modulus == 0


def main():
    values = koe_recurrence(8192)
    for n in range(1, 121):
        assert values[n] == from_definition(n), n
    for n in range(1, len(values)):
        assert v2(values[n]) == 3*v2(n) + n.bit_count() + 1, n
    for n in range(1, len(values)//2 + 1):
        assert v2(values[2*n] - values[n]) == 3*v2(n) + n.bit_count() + 1, n
    inverse_binomial_sanity()
    print("Original binomial sum and recurrence agree at n=1,...,120.")
    print("Exact valuation verified for n=1,...,8192 and adjacent differences at n=1,...,4096.")
    print("The first 100 inverse-binomial terms sum to 0 modulo 2^120.")


if __name__ == "__main__":
    main()
