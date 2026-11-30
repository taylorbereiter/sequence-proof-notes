"""Certify modal ranks for both versions of Balazard's comparison at finite cutoffs."""
from collections import Counter
from math import isqrt

LIMIT = 1_000_000
SCALE = 1 << 80


def prime_factors(limit):
    omega = bytearray(limit + 1)
    squarefree = bytearray([1]) * (limit + 1)
    for p in range(2, limit + 1):
        if omega[p]:
            continue
        for n in range(p, limit + 1, p):
            omega[n] += 1
        if p <= isqrt(limit):
            step = p * p
            squarefree[step::step] = bytes(limit // step)
    return omega, squarefree


def check(omega, squarefree):
    ranks = max(omega) + 1
    counts = [0] * ranks
    harmonic_lo = [0] * ranks
    offsets = Counter()
    offset_one_only = 0
    cutoff = len(omega) - 1
    for n in range(1, cutoff + 1):
        if squarefree is None or squarefree[n]:
            k = omega[n]
            counts[k] += 1
            harmonic_lo[k] += SCALE // n
        peak = max(harmonic_lo)
        b = harmonic_lo.index(peak)
        # SCALE*B_j lies in [harmonic_lo[j], harmonic_lo[j]+counts[j]].
        # Strict separation certifies the exact harmonic mode.
        assert all(j == b or harmonic_lo[j] + counts[j] < peak for j in range(ranks))
        largest = max(counts)
        a_modes = [j for j in range(ranks) if counts[j] == largest]
        ds = tuple(j - b for j in a_modes)
        offsets[ds] += 1
        offset_one_only += ds == (1,)
    print(f"Through {cutoff:,}: exact mode-difference frequencies {dict(sorted(offsets.items()))}")
    print(f"Unique one-step shift at {offset_one_only:,} integer cutoffs.")


if __name__ == "__main__":
    omega, squarefree = prime_factors(LIMIT)
    print("All positive integers")
    check(omega, None)
    print("Squarefree positive integers")
    check(omega, squarefree)
