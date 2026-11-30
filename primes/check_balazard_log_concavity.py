"""Classify the finite interval in the proof for counts by total prime factors."""

from itertools import groupby


def omega_sieve(limit):
    """Each power p**a dividing an integer contributes one to its rank."""
    omega = [0] * (limit + 1)
    for p in range(2, limit + 1):
        if omega[p] != 0:
            continue
        power = p
        while power <= limit:
            for multiple in range(power, limit + 1, power):
                omega[multiple] += 1
            power *= p
    return omega


def consecutive_intervals(values):
    intervals = []
    for _, group in groupby(enumerate(values), key=lambda item: item[1] - item[0]):
        points = [value for _, value in group]
        intervals.append((points[0], points[-1]))
    return intervals


def verify():
    limit = 8191
    omega = omega_sieve(limit)
    counts = [0] * (limit.bit_length() + 1)
    passing = []
    witnesses = {9: 0, 10: 0, 11: 0}
    for x in range(1, limit + 1):
        counts[omega[x]] += 1
        violations = [k for k in range(1, x.bit_length() - 1)
                      if counts[k] ** 2 < counts[k - 1] * counts[k + 1]]
        if not violations:
            passing.append(x)
        if x >= 4096:
            first = next(k for k in witnesses if k in violations)
            witnesses[first] += 1
        if x == 16:
            assert counts[:5] == [1, 6, 6, 2, 1]
    expected = [(1, 15), (18, 24), (27, 31), (36, 39), (42, 47), (54, 59),
                (63, 63), (72, 74), (84, 95), (112, 119), (176, 179),
                (184, 185), (189, 191), (224, 224)]
    assert consecutive_intervals(passing) == expected and len(passing) == 77
    assert witnesses == {9: 1200, 10: 1920, 11: 976}
    print("Log-concave cutoffs:", expected)
    print("Number of cutoffs:", len(passing))
    print("First violating center among ranks 9, 10, 11:", witnesses)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    verify()
