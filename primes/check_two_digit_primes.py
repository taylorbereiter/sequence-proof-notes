"""Exact finite and all-width certificates for primes with two nonzero digits."""
from collections import defaultdict
from fractions import Fraction
from math import ceil, gcd, isqrt

LIMIT = 2_000_000
PAIR_ROWS = {(1, 3): 15, (1, 7): 40, (1, 9): 25, (3, 7): 15, (7, 9): 40}
DIVISOR_LIMIT = 2000


def prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % k for k in range(3, isqrt(n) + 1, 2))


def forbidden(a, b):
    """A row (r,h,p) certifies p divides a*10^j+b when j = r mod h."""
    rows = []
    for p in range(3, DIVISOR_LIMIT, 2):
        if not prime(p) or (10 * a * b) % p == 0:
            continue
        phase, residue, period = 1, None, 0
        while True:
            if (a * phase + b) % p == 0:
                residue = period
            phase = 10 * phase % p
            period += 1
            if phase == 1:
                break
        if residue is not None:
            rows.append((residue, period, p))
    kept = []
    for r, h, p in sorted(rows, key=lambda row: row[1]):
        if not any(h % k == 0 and (r - t) % k == 0 for t, k, _ in kept):
            kept.append((r, h, p))
    return kept


def intersect(left, right):
    r, h = left
    s, k = right
    g = gcd(h, k)
    if (s - r) % g:
        return None
    m = k // g
    t = ((s - r) // g) * pow(h // g, -1, m) % m
    return (r + h * t, h * m)


def bonferroni(rows):
    """Combine compatible intersections through degree four, including the empty intersection."""
    terms = [defaultdict(int) for _ in range(5)]
    terms[0][(0, 1)] = 1
    for r, h, _ in rows:
        for k in range(4, 0, -1):
            for old, multiplicity in terms[k - 1].items():
                combined = intersect(old, (r, h))
                if combined is not None:
                    terms[k][combined] += multiplicity
    weights = defaultdict(int)
    for k, intersections in enumerate(terms):
        for congruence, multiplicity in intersections.items():
            weights[congruence] += (-1)**k * multiplicity
    density = sum(Fraction(weight, modulus) for (_, modulus), weight in weights.items())
    error = sum(abs(weight) for weight in weights.values())
    return density, error


def short_widths(a, b, rows):
    """Sieve both exponent directions; each value at j>=4 exceeds every sieve prime."""
    flags = [bytearray([1]) * LIMIT for _ in range(2)]
    for r, h, _ in rows:
        for vector, residue in zip(flags, (r, -r)):
            start = 4 + (residue - 4) % h
            vector[start::h] = bytes(len(range(start, LIMIT, h)))
    for v, (u, w) in zip(flags, [(a,b), (b,a)]):
        for j in range(1,4):
            v[j] = prime(u * 10**j + w)
    candidates, survivors = [], 0
    for width in range(2, LIMIT + 1):
        survivors += flags[0][width - 1] + flags[1][width - 1]
        if survivors >= width:
            candidates.append(width)
    return candidates


def classify():
    all_primes = []
    for (a, b), cutoff in PAIR_ROWS.items():
        rows = forbidden(a, b)
        density, error = bonferroni(rows[:cutoff])
        assert density < Fraction(49, 100) and error < 16000
        assert 2 * density * (LIMIT - 1) + 2 * error + 6 < LIMIT
        candidates = short_widths(a, b, rows)
        assert max(candidates) <= 15
        eligible, members = [], []
        arrangements = []
        for j in range(1, max(candidates)):
            new = [v for v in (a * 10**j + b, b * 10**j + a) if prime(v)]
            arrangements.extend(new)
            width = j+1
            if width in candidates and len(arrangements) >= width:
                eligible.append(width)
                members.extend(new)
        print((a,b), "density ceiling / 1e6", ceil(density * 10**6),
              "error", error, "widths", eligible, "prime members", members)
        all_primes.extend(members)
    assert len(all_primes) == 33 and max(all_primes) == 7000000001
    print("Total", len(all_primes), "largest", max(all_primes))


if __name__ == "__main__":
    classify()
