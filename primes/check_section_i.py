"""Reproduce Noe's dyadic Section I counts and verify the height identities."""
from array import array
from collections import Counter


def check(limit_power=18):
    bound = 2 ** (limit_power + 1)
    phi = array("I", range(bound))
    least = array("I", [0]) * bound
    for p in range(2, bound):
        if phi[p] == p:
            for m in range(p, bound, p):
                phi[m] -= phi[m] // p
                if not least[m]:
                    least[m] = p
    height = bytearray(bound)
    weight = bytearray(bound)
    counts = Counter()
    excluded = []
    for n in range(2, bound):
        if n > 2:
            height[n] = 1 + height[phi[n]]
        p = least[n]
        if p == n:
            weight[n] = 1 if p == 2 else weight[n - 1]
        else:
            weight[n] = weight[p] + weight[n // p]
        assert weight[n] == height[n] + (n % 2 == 0)
        assert 2 ** weight[n] <= n
        if p != n or n == 2:
            continue
        k = n.bit_length() - 1
        if height[n] == k:
            counts[k] += 1
            m = n - 1
            while m > 1:
                q = least[m]
                assert q == 2 or height[q] == q.bit_length() - 1
                m //= q
        else:
            excluded.append(n)
    expected = [1,2,2,4,5,7,9,13,18,21,28,43,56,62,72,94,133,142]
    assert [counts[i] for i in range(1, len(expected)+1)] == expected
    assert excluded[0] == 19
    print(f"Checked heights to {bound-1}, first omitted prime {excluded[0]}.")
    print("A135833 rows 1–18:", expected)


if __name__ == "__main__":
    check()
