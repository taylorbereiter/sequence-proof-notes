"""Verify inverse divisor-sum witnesses in Flammenkamp's 2022 MPN archive.

Run with python check_multiperfect_preimages.py path/to/mpn.gz
Pass --witnesses FILE to write all row identifiers and replacement factors.
"""

import argparse
import csv
import gzip
import hashlib
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import factorial, gcd, prod
from pathlib import Path


ARCHIVE_SHA256 = "acd1e1e65ff070ef74c5a4ca1ee261c00eb9dc90e614ff1f25943f6e5a47bc4f"
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


@cache
def small_prime(n):
    """Twelve-base strong test, restricted to its proven deterministic range."""
    if n >= 2**64:
        raise ValueError("small-prime input out of range")
    if n < 2 or any(n % p == 0 for p in BASES):
        return n in BASES
    d = n - 1
    shifts = 0
    while d % 2 == 0:
        d //= 2
        shifts += 1
    for base in BASES:
        residue = pow(base, d, n)
        if residue in (1, n - 1):
            continue
        for _ in range(shifts - 1):
            residue = residue**2 % n
            if residue == n - 1:
                break
        else:
            return False
    return True


def norm_one_power(pair, power, disc, modulus):
    """Exponentiation in (Z/modulus)[sqrt(disc)]."""
    x, y = 1, 0
    a, b = pair
    while power:
        if power % 2:
            x, y = (x*a + disc*y*b) % modulus, (x*b + y*a) % modulus
        a, b = (a*a + disc*b*b) % modulus, 2*a*b % modulus
        power //= 2
    return x, y


def prove_large_prime(n, available, certified):
    """Prove n prime using order n+1 modulo each prime divisor of n."""
    residual = n+1
    divisors = []
    for p in available:
        if p*p > residual:
            break
        if residual % p == 0:
            assert p in certified
            divisors.append(p)
            while residual % p == 0:
                residual //= p
    if residual > 1:
        assert residual in certified or small_prime(residual)
        divisors.append(residual)

    disc = next(d for d in range(2, 1000) if pow(d, (n-1)//2, n) == n-1)
    assert gcd(disc, n) == 1
    missing = set(divisors)
    for a in range(1, 1000):
        denominator = a*a - disc
        if gcd(denominator, n) != 1:
            continue
        inverse = pow(denominator, -1, n)
        z = ((a*a + disc)*inverse % n, 2*a*inverse % n)
        assert (z[0]**2 - disc*z[1]**2) % n == 1
        assert norm_one_power(z, n+1, disc, n) == (1, 0)
        for p in tuple(missing):
            x, y = norm_one_power(z, (n+1)//p, disc, n)
            if gcd(x-1, y, n) == 1:
                missing.remove(p)
        if not missing:
            return
    raise ValueError(f"No complete order certificate for {n}")


def load_rows(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == ARCHIVE_SHA256
    rows = []
    with gzip.open(path, "rt", encoding="latin1") as archive:
        for line in archive:
            letter, label, _, _, _, _, factor_text, *_ = line.rstrip().split("|")
            k = ord(letter) - ord("a") + 1
            if k < 3:
                continue
            factors = {}
            for term in factor_text.split("."):
                prime, _, exponent = term.partition("^")
                p, e = int(prime), int(exponent or 1)
                assert p not in factors and e > 0
                factors[p] = e
            rows.append((k, label, factors))
    return rows


def sigma_factor(p, e):
    return (p**(e+1) - 1) // (p-1)


def witness(k, factors):
    """Replace one or two complete prime powers by 1, a prime, or 27."""
    options = sorted(
        ((p, sigma_factor(p, a)) for p, a in factors.items() if p < 2**64),
        key=lambda item: item[1],
    )
    for count in (1, 2):
        for chosen in combinations(options, count):
            target, rem = divmod(prod(v for p, v in chosen), k)
            if rem:
                continue
            removed = tuple(p for p, v in chosen)
            if target == 1:
                return removed, 1
            q = target - 1
            if q < 2**64 and small_prime(q) and (q not in factors or q in removed):
                return removed, q
    # The remaining archive row contains 5 and 19 to exponent one. Their
    # product has divisor sum 120, and sigma(27) = 40.
    if k == 3 and factors.get(5) == factors.get(19) == 1 and 3 not in factors:
        return (5, 19), 27
    raise ValueError("No witness in the search range")


def check_initial_interval(numbers):
    # Flammenkamp's exhaustive enumeration reports 730 MPNs below exp(350).
    # Exhibit that many below the slightly smaller cutoff 10^152.
    cutoff = 10**152
    assert sum(Fraction(1, factorial(i)) for i in range(11))**350 > cutoff
    small = {n for n in numbers if n < cutoff}
    assert len(small) == 717
    small.add(1)  # sigma(1) = 1
    exponents = [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127]
    for p in exponents:
        mersenne = 2**p - 1
        # Lucas-Lehmer, with M_2 handled separately.
        assert small_prime(p)
        if p > 2:
            residue = 4
            for _ in range(p-2):
                residue = (residue**2 - 2) % mersenne
            assert residue == 0
        n = 2**(p-1) * mersenne
        assert n < cutoff and n not in small
        small.add(n)
        if p in (2, 5):
            # sigma(5)=6 and sigma(7*61)=496.
            factors = {5: 1} if p == 2 else {7: 1, 61: 1}
        elif p == 7:
            # Any preimage x of 8128 must have x < 8128.
            sigma = [0] * 8128
            for d in range(1, 8128):
                for x in range(d, 8128, d):
                    sigma[x] += d
            assert 8128 not in sigma
            continue
        else:
            # If sum(D)=p-1 then sigma(2^(p-1) prod_{d in D} M_d)=n.
            subsets = {0: ()}
            for d in exponents:
                if d >= p:
                    break
                subsets.update({s+d: terms+(d,) for s, terms in list(subsets.items())
                                if s+d <= p-1})
            factors = {2: p-1, **{2**d-1: 1 for d in subsets[p-1]}}
        assert prod(sigma_factor(q, a) for q, a in factors.items()) == n
    assert len(small) == 730
    print("Below exp(350): 730 distinct MPNs accounted for; sole nonimage 8128")


def verify(path, witness_path):
    rows = load_rows(path)
    primes = sorted({p for _, _, factors in rows for p in factors})
    certified = set()
    for p in primes:
        if p < 2**64:
            assert small_prime(p)
        else:
            prove_large_prime(p, primes, certified)
        certified.add(p)

    sizes, orders, numbers = Counter(), Counter(), set()
    outputs = []
    for k, label, factors in rows:
        n = prod(p**a for p, a in factors.items())
        assert n not in numbers
        numbers.add(n)
        assert prod(sigma_factor(p, a) for p, a in factors.items()) == k*n
        removed, q = witness(k, factors)
        inverse = factors.copy()
        for p in removed:
            del inverse[p]
        if q == 27:
            assert 3 not in inverse
            inverse[3] = 3
        elif q != 1:
            assert small_prime(q) and q not in inverse
            inverse[q] = 1
        assert prod(sigma_factor(p, a) for p, a in inverse.items()) == n
        sizes[len(removed)] += 1
        orders[k] += 1
        outputs.append((k, label, ",".join(map(str, removed)), q))
    assert len(numbers) == 5880
    print(f"{len(primes)} distinct input primes verified; largest has {max(primes).bit_length()} bits")
    print(f"{len(numbers)} distinct multiperfect numbers and preimages verified")
    print("By abundancy:", dict(sorted(orders.items())))
    print("By number of removed factors:", dict(sorted(sizes.items())))
    check_initial_interval(numbers)
    if witness_path:
        with witness_path.open("w", newline="", encoding="utf-8") as output:
            table = csv.writer(output, delimiter="\t", lineterminator="\n")
            table.writerow(("abundancy", "archive_label", "removed_prime_bases", "replacement"))
            table.writerows(outputs)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--witnesses", type=Path)
    args = parser.parse_args()
    verify(args.archive, args.witnesses)
