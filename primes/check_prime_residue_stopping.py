"""Check disjoint A282100 blocks and the exact law under residue-word equidistribution."""

from fractions import Fraction
from math import gcd, isqrt


UNITS = tuple(r for r in range(1, 100) if gcd(r, 100) == 1)


def word_probabilities():
    counts = [[1] + [0]*99]
    for _ in range(99):
        old = counts[-1]
        counts.append([sum(old[s-u] for u in UNITS if u <= s) for s in range(100)])
    tails = [Fraction(sum(row), 40**j) for j, row in enumerate(counts)] + [Fraction(0)]
    return [tails[j-1] - tails[j] for j in range(1, 101)]


def threshold_recurrence():
    # Start from a fresh residue draw with the given positive amount still needed.
    expected = [Fraction(0)]
    for t in range(1, 101):
        expected.append(1 + sum((expected[t-u] for u in UNITS if u<t), Fraction(0))/40)
    return expected[100]


if __name__ == "__main__":
    source = [9,4,3,2,2,2,2,3,6,3,2,2,2,2,2,5,3,2,2,2,2,6,3,2,2,2,3,4,3,2,2,2,2,6,2,2,2,2,7,3]
    length = total = 0
    observed = []
    for n in range(2, 2000):
        if all(n % d for d in range(2, isqrt(n)+1)):
            length += 1
            total += n % 100
            if total >= 100:
                observed.append(length)
                length = total = 0
    assert observed[:len(source)] == source
    for initial in range(100):
        state = initial
        for u in (99, 1, 1, 99):
            state = state+u if state+u < 100 else 0
        assert state == 0
    probabilities = word_probabilities()
    assert sum(probabilities) == 1 and probabilities[0] == 0
    assert all(p > 0 for p in probabilities[1:])
    mean = sum(k*p for k, p in enumerate(probabilities, 1))
    assert mean == threshold_recurrence()
    assert Fraction(270431709511976, 10**14) < mean < Fraction(270431709511977, 10**14)
    assert sorted({(99+u)//u for u in UNITS}) == [2,3,4,5,6,8,10,12,15,34,100]
    print("First 40 disjoint blocks match the source. Every state resets on 99,1,1,99.")
    print(f"Conditional mean = {mean}")
