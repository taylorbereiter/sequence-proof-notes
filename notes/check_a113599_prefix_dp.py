"""Check the first 99 A113599 values by allocating nonzero digits to positions."""

from collections import Counter
from math import prod


def count_up_to_n(width, original):
    counts = Counter(d for d in str(original) if d != "0")
    sizes = [c + 1 for c in counts.values()]
    strides = [prod(sizes[:i]) for i in range(len(sizes))]
    moves = [(int(d), s, m) for d, s, m in zip(counts, strides, sizes)]
    total = prod(sizes)
    dp = [[0] * width for _ in range(total)]
    dp[0][0] = 1
    phase = 1
    for _ in range(width):
        # A transition always increases the state. Descending traversal keeps
        # the original counts for this position. Leaving a state unchanged
        # puts a zero in the current position.
        for state in reversed(range(total)):
            for digit, step, radix in moves:
                if state // step % radix == radix - 1:
                    continue
                dst = dp[state + step]
                shift = digit * phase % width
                for residue, ways in enumerate(dp[state]):
                    j = (residue + shift) % width
                    dst[j] = min(width, dst[j] + ways)
        phase = phase * 10 % width
    return dp[-1][0]


if __name__ == "__main__":
    exceptions = []
    for n in range(1, 100):
        start = 10 ** (n - 1)
        candidate = start + (-start) % n
        while count_up_to_n(n, candidate) < n:
            candidate += n
        assert candidate < 10 ** n
        if candidate != n * (1 + start // n):
            exceptions.append((n, candidate))
    assert exceptions == [(1, 1), (2, 20), (7, 1000013)]
    print("Exceptions to the formula for n=1..99:", exceptions)
