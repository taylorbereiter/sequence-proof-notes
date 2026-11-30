"""Construct and verify consecutive blocks of positive even Antihydra inputs."""
from math import comb


def run(a, limit):
    b = 0
    for t in range(1, limit + 1):
        if a % 2:
            if b == 0:
                return t, a, b
            b -= 1
        else:
            b += 2
        a = (3*a)//2
    return None, a, b


def construct(offsets):
    t, depth = 0, 1
    for offset in offsets:
        assert offset >= 0 and offset % 2 == 0
        halt, value, counter = run(t + offset, depth)
        if halt is not None:
            continue
        bits = counter + 1
        modulus = 1 << bits
        inverse = pow(pow(3, depth, modulus), -1, modulus)
        t += ((1-value)*inverse % modulus) << depth
        depth += bits
    return t, depth


def verify_blocks():
    for m in range(1, 17):
        offsets = tuple(2*i for i in range(1, m+1))
        t, depth = construct(offsets)
        assert depth <= (3**(m+1)-1)//2
        for shift in (0, 1, 2):
            start = t + (shift << depth)
            times = [run(start + offset, depth)[0] for offset in offsets]
            assert all(isinstance(time, int) for time in times)
        if m in (4, 8, 12, 16):
            print(f"{m} consecutive even inputs: shift has {t.bit_length()} bits, guaranteed halt by step {depth}.")


def verify_residue_counts():
    for k in range(1, 17):
        expected = sum(comb(3*u,u) // (2*u+1) * (1 << (k-3*u-1))
                       for u in range((k-1)//3 + 1))
        actual = sum(run(n, k)[0] is not None for n in range(1 << k))
        assert actual == expected
    print("Verified the source's finite-residue counts at every depth 1..16.")


if __name__ == "__main__":
    verify_blocks()
    verify_residue_counts()
