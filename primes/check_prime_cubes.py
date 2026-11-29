"""Check all finite cases for the consecutive-cube prime bounds."""
from math import isqrt

def finite_check():
    limit = 100 ** 3
    prime = bytearray([1]) * (limit + 1)
    prime[0:2] = bytes(2)
    for divisor in range(2, isqrt(limit) + 1):
        if prime[divisor]:
            first = divisor * divisor
            prime[first::divisor] = bytes((limit - first) // divisor + 1)

    counts = {
        n: sum(prime[n ** 3 + 1 : (n + 1) ** 3]) for n in range(1, 100)
    }
    assert (counts[1], counts[2]) == (4, 5)
    assert min(counts.values()) == 4
    slack = {n: count - (2 * n + 1) for n, count in counts.items()}
    assert min(slack.values()) == 0
    assert [n for n, margin in slack.items() if margin == 0] == [2]
    print(f"{len(counts)} positive n checked; minimum count = {min(counts.values())}")
    print("Minimum margin above 2n+1 = 0, exactly at n=2.")

if __name__ == "__main__":
    finite_check()
