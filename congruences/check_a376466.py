"""Exact checks for the ordinary A376466 proof. Requires Python 3.9+."""

from functools import lru_cache
from math import comb


def signed(value, parity):
    return -value if parity % 2 else value


@lru_cache(maxsize=None)
def outer_summands(n):
    """Compute T(n-1,k) successively from its second-order recurrence."""
    row = [1]
    row_sum = 1
    for k in range(1, n + 1):
        # The generating series (1-x)^(-n) sum_i C(n-1,i)^2 x^i
        # satisfies k^2(T_k-T_(k-1)) = n(n-1) sum_(i<k) T_i.
        numerator = n * (n - 1) * row_sum
        increment, remainder = divmod(numerator, k * k)
        assert remainder == 0
        row.append(row[-1] + increment)
        row_sum += row[-1]
    return tuple(
        signed(comb(n, k) * comb(n + k, k) ** 2 * row[k], n + k)
        for k in range(n + 1)
    )


def check_definition(n):
    """Compare every summand with the positive-convolution OEIS formula."""
    for k, actual in enumerate(outer_summands(n)):
        original_row = sum(
            comb(n - 1, i) ** 2 * comb(n - 1 + k - i, k - i)
            for i in range(min(n - 1, k) + 1)
        )
        expected = signed(comb(n, k) * comb(n + k, k) ** 2 * original_row, n + k)
        assert actual == expected, (n, k)


def convolution_data(n, modulus):
    outer = [signed(comb(n, k) * comb(n + k, k) ** 2, n + k) % modulus
             for k in range(n + 1)]
    square = [comb(n + j - 1, j) ** 2 % modulus for j in range(n + 1)]
    shifted = [signed(comb(n - 1, t), t) % modulus for t in range(n + 1)]
    return outer, square, shifted


def check_proof_sums(p, n):
    m = n // p
    e = 0
    remaining = n
    while remaining % p == 0:
        remaining //= p
        e += 1
    modulus = p ** (3 * e)
    high = outer_summands(n)
    low = outer_summands(m)
    assert (sum(high) - sum(low)) % modulus == 0, ("tower", n, p)
    assert sum(high[k] for k in range(1, n + 1) if k % p) % modulus == 0
    outer, square, shifted = convolution_data(n, modulus)
    low_outer, low_square, low_shifted = convolution_data(m, modulus)
    fixed_j = [0] * (n + 1)
    for k in range(1, n + 1):
        fixed_k = 0
        reconstructed = 0
        for j in range(k + 1):
            value = outer[k] * square[j] * shifted[k - j] % modulus
            reconstructed += value
            if k % p:
                if j % p:
                    assert value == 0, ("both unit", p, n, k, j)
                else:
                    fixed_j[j] += value
            elif j % p:
                fixed_k += value
            else:
                a, b = k // p, j // p
                previous = low_outer[a] * low_square[b] * low_shifted[a - b]
                assert (value - previous) % modulus == 0, ("both scaled", p, n, k, j)
        assert (reconstructed - high[k]) % modulus == 0, ("row", p, n, k)
        if k % p == 0:
            assert fixed_k % modulus == 0, ("unit inner indices", p, n, k)
            assert (high[k] - low[k // p]) % modulus == 0, ("scaled row", p, n, k)
    assert all(x % modulus == 0 for x in fixed_j), ("unit outer indices", p, n)


def main():
    sample = (3, 127, 9435, 866751, 89591753, 9988439203)
    assert tuple(sum(outer_summands(n)) for n in range(1, 7)) == sample
    for n in range(1, 33):
        check_definition(n)
    cases = [(p, multiplier * p ** level)
             for p in (5, 7, 11, 13, 17, 19)
             for multiplier in (1, 2, 3, 5)
             for level in (1, 2, 3, 4)
             if multiplier * p ** level <= 625]
    for p, n in sorted(set(cases)):
        check_proof_sums(p, n)
    assert (sum(outer_summands(9)) - sum(outer_summands(1))) % 5 == 3
    assert outer_summands(5)[1] == 3780
    assert outer_summands(25)[5] == 6684709926354005081816280
    assert (outer_summands(25)[5] - 3780) % 5**7 == 5**6
    print("Exact checks passed.")
    print("OEIS summands compared directly for N = 1,...,32.")
    print(f"{len(set(cases))} distinct (p,N) pairs checked, N <= 625.")
    print("Checked each double-index divisibility or fixed-index cancellation,")
    print("every scaled row, the complete tower, and the earlier shifted counterexample.")


if __name__ == "__main__":
    main()
