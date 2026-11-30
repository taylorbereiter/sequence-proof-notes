"""Find actual modal plateaus and equal-mode intervals below a fixed cutoff.

The reciprocal sums are bounded between dyadic rationals. The harmonic measure
of a component of real cutoffs [a,b) is log(b/a); those summaries are numerical.
"""
from math import fsum, isqrt, log
import sys


def build_ranks(limit):
    omega = bytearray(limit + 1)
    big_omega = bytearray(limit + 1)
    squarefree = bytearray([1]) * (limit + 1)
    for p in range(2, limit + 1):
        if omega[p]:
            continue
        for i in range(p, limit + 1, p):
            omega[i] += 1
        power = p
        while power <= limit:
            for i in range(power, limit + 1, power):
                big_omega[i] += 1
            power *= p
        if p <= isqrt(limit):
            sq = p*p
            squarefree[sq::sq] = bytes(limit // sq)
    return omega, big_omega, squarefree


def test(ranks, allowed, label):
    scale = 1 << 80
    limit = len(ranks) - 1
    count = [0] * (max(ranks) + 1)
    sums = [0] * len(count)
    exceptions = []
    start = None
    totals = [0, 0, 0]
    harmonic_mode = 0
    count_mode = 0
    for n in range(1, limit + 1):
        if allowed is None or allowed[n]:
            j = ranks[n]
            count[j] += 1
            sums[j] += scale // n
            if count[j] > count[count_mode]:
                count_mode = j
            if sums[j] > sums[harmonic_mode]:
                harmonic_mode = j
        # If the lower bound for number one does not exceed the upper bound
        # for every rival, the finite computation cannot certify uniqueness.
        assert all(i == harmonic_mode or sums[i] + count[i] < sums[harmonic_mode]
                   for i in range(len(sums)))
        top = count[count_mode]
        modes = tuple(i for i, c in enumerate(count) if c == top)
        diffs = tuple(i - harmonic_mode for i in modes)
        assert diffs in ((0,), (1,), (0, 1)), (n, label, diffs)
        outcome = 0 if diffs == (0,) else 1 if diffs == (1,) else 2
        totals[outcome] += 1
        if outcome != 1 and start is None:
            start = n
        if outcome == 1 and start is not None:
            exceptions.append((start, n))
            start = None
    if start is not None:
        exceptions.append((start, limit + 1))
    measure = fsum(log(b/a) for a, b in exceptions)
    print(label, "equal, offset one, tie", *totals)
    print("exceptional components:", len(exceptions), "log measure:", format(measure, ".8f"))
    print("last three exceptional components [a,b):", exceptions[-3:])


if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
    omega, big_omega, squarefree = build_ranks(limit)
    test(omega, None, "omega")
    test(omega, squarefree, "squarefree omega")
    test(big_omega, None, "Omega")
