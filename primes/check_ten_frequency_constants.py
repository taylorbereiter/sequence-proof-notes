"""Check the local factors and their mean for ten prime decimal frequencies."""

from fractions import Fraction
from itertools import product
from math import isqrt, prod


def primes_through(bound):
    return [n for n in range(2, bound + 1)
            if all(n % k for k in range(2, isqrt(n) + 1))]


def sign_table():
    table = [[0] * 3 for _ in range(3)]
    for counts in product((-1, 1), repeat=10):
        width = sum(counts) % 3
        digit_sum = sum(d * n for d, n in enumerate(counts)) % 3
        table[width][digit_sum] += 1
    return table


def count_unit_compositions(p):
    """Number of ten ordered nonzero summands with each prescribed total."""
    counts = [1] + [0] * (p-1)
    for _ in range(10):
        counts = [sum(counts[(n-j) % p] for j in range(1, p)) for n in range(p)]
    return counts


def local_factor(p, width):
    if p == 3:
        return Fraction(513, 512) if width % 3 == 0 else Fraction(999, 1024)
    ramanujan = p-1 if width % p == 0 else -1
    return 1 + Fraction(ramanujan, (p-1)**10)


def certify(width, bound, places):
    """Rational enclosure by a uniform tail bound for the infinite product."""
    partial = prod(local_factor(p, width) for p in primes_through(bound))
    # Sum_{p>bound} |factor-1| <= sum_{k>=bound} k^-9.
    tail = Fraction(1, bound**9) + Fraction(1, 8*bound**8)
    assert 0 < tail < Fraction(1, 2)
    # prod(1-a_i)>=1-sum(a_i) and prod(1+a_i)<=exp(sum a_i)<=1/(1-sum a_i).
    lower, upper = partial*(1-tail), partial/(1-tail)
    assert (lower*10**places).__floor__() == (upper*10**places).__floor__()
    fixed = (lower*10**places).__floor__()
    return f"{fixed//10**places}.{fixed%10**places:0{places}d}"


def main():
    table = sign_table()
    assert table == [[114, 114, 114], [119, 111, 111], [119, 111, 111]]
    print("Modulo 3, rows width and columns ordinary digit sum:", table)
    for n, row in enumerate(table):
        assert Fraction(9*(row[1]+row[2]), 2**11) == local_factor(3, n)
    for p in primes_through(61):
        counts = count_unit_compositions(p)
        for n, count in enumerate(counts):
            c = p-1 if n == 0 else -1
            assert p*count == (p-1)**10+c
            if p != 3:
                ratio = Fraction(p*count, (p-1)**10)
                assert ratio == local_factor(p, n)
        if p != 3:
            assert sum(local_factor(p, n) for n in range(p))/p == 1
    print("Unit-composition local formula verified at all primes through 61.")

    sample_primes = [2, 3, 5, 7, 11]
    period = prod(sample_primes)
    series = [prod(local_factor(p, n) for p in sample_primes) for n in range(period)]
    assert all(series[n] == 0 for n in range(1, period, 2))
    assert sum(series)/period == Fraction(63, 64)
    assert sum(series[::2])/(period//2) == Fraction(63, 32)
    assert sum(series)/(9*period) == Fraction(7, 64)
    print("Period 2310: mean all widths = 63/64; mean even widths = 63/32.")
    for n in (60, 62, 64, 66, 68, 70, 90, 210):
        print(f"N={n:3d}    K(N)={certify(n, 1000, 20)}...  (certified prefix)")


if __name__ == "__main__":
    main()
