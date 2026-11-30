"""Finite checks for the joint decimal digit-sum and digit-cube-sum argument."""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, lcm


# The data lines of the original OEIS entries, through the indicated endpoints.
A091366 = (
    11, 101, 113, 131, 139, 151, 193, 199, 223, 227, 241, 263, 269, 281,
    283, 311, 337, 353, 359, 373, 421, 449, 461, 463, 487, 557, 577, 593,
    599, 641, 643, 661, 733, 757, 821, 823, 827, 829, 883,
    887, 919, 953, 991, 997, 1013, 1031, 1039, 1051, 1093, 1103, 1123,
)
A091365 = (
    997, 2797, 3499, 4993, 7297, 7477, 7927, 8089, 8999, 9277, 9349,
    9439, 9907, 11689, 12697, 12967, 14479, 14767, 14929, 14947, 16189, 16477, 16729, 16747,
    16927, 16981, 17449, 17467, 18169, 18691, 19249, 19267, 19429, 19447, 19681, 19861,
)


def by_trial(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % q for q in range(3, isqrt(n) + 1, 2))


def sieve(n):
    a = bytearray([1]) * (n+1)
    a[:2] = bytes(2)
    for q in range(2, isqrt(n)+1):
        if a[q]:
            a[q*q::q] = bytes(len(range(q*q,n+1,q)))
    return a


def check_sequences():
    top = 104729  # The 10,000th prime; verified below.
    flags = sieve(top)
    for j, flag in enumerate(flags):
        assert bool(flag) == by_trial(j)
    cube_primes, composite_sums = [], []
    for p in range(top+1):
        if not flags[p]:
            continue
        digits = [int(c) for c in str(p)]
        s, v = sum(digits), sum(d**3 for d in digits)
        if flags[v]:
            cube_primes.append(p)
            if not flags[s]:
                composite_sums.append(p)
    assert tuple(p for p in cube_primes if p <= A091366[-1]) == A091366
    assert tuple(p for p in composite_sums if p <= A091365[-1]) == A091365
    assert flags[top] and sum(flags) == 10000
    assert (len(cube_primes), len(composite_sums)) == (2327, 358)
    assert len(cube_primes) - len(composite_sums) == 1969
    assert {sum(map(int,str(p))) for p in composite_sums} == {25,35}
    print("First 10,000 primes:", len(cube_primes), "prime cube sums;", len(composite_sums), "composite digit sums; 1969 have both sums prime")
    print("OEIS terms checked:", len(A091366), "of A091366 and", len(A091365), "of A091365")


def hist_values(h):
    return (sum(h), sum(j*count for j,count in enumerate(h)),
            sum(j**3*count for j,count in enumerate(h)))


def check_histograms():
    # One-parameter construction used for the denominator lower bound.
    for k in [0, 5, 300, 1_000_000]:
        for t in range(2025):
            h = [k+2025-t,k+t] + [k]*8
            assert hist_values(h) == (10*k+2025, 45*k+t, 2025*k+t)
    # Check all corners and centers of a box of seven independent histogram
    # parameters and two distinct prime choices at each of the target centers.
    N = 10**10
    center, radius = N//10, isqrt(N)
    starts = (45*center, 2025*center)
    choices = []
    for lo in starts:
        selected = []
        for q in range(lo + (1-lo)%6, lo+radius+1, 6):
            if by_trial(q):
                selected.append(q)
                if len(selected) == 2:
                    break
        assert len(selected) == 2
        choices.append(selected)
    records = set()
    for s,v in product(*choices):
        for free in product((center-radius, center, center+radius), repeat=7):
            h = [0,0,0,*free]
            difference = v-s-sum((j**3-j)*h[j] for j in range(3,10))
            h[2], rem = divmod(difference,6)
            assert rem == 0
            h[1] = s - sum(j*h[j] for j in range(2,10))
            h[0] = N - sum(h)
            assert min(h) >= 0 and hist_values(h) == (N,s,v)
            assert gcd(s,9)==1 and max(abs(c-center) for c in h) <= 1000*radius
            records.add(tuple(h))
    assert len(records) == 4*3**7
    print("Histograms checked:", 4*2025, "one-parameter and", len(records), "two-target")


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def mu(n):
    if any(n%(p*p)==0 for p in range(2,isqrt(n)+1)):
        return 0
    return (-1)**sum(by_trial(d) for d in divisors(n))


def phi(n):
    return sum(gcd(a,n)==1 for a in range(1,n+1))


def check_ramanujan():
    qs = [1,5,7,11,35]
    period = lcm(*qs)
    coeff = {q: [sum(d*mu(q//d) for d in divisors(gcd(q,j))) for j in range(period)]
             for q in qs}
    for q,r in product(qs, repeat=2):
        dot = sum(u*v for u,v in zip(coeff[q],coeff[r]))
        assert dot == (period*phi(q) if q==r else 0)
    G = sum(Fraction(1,phi(q)) for q in qs)
    weights = []
    for j in range(period):
        value = sum(Fraction(mu(q)*coeff[q][j],phi(q)) for q in qs)
        weights.append((value/G)**2)
        if gcd(j,period)==1:
            assert weights[-1] == 1
    assert sum(weights)/period == 1/G
    print("Ramanujan orthogonality:", len(qs)**2, "pairs; exact squared-sieve mean", 1/G)


if __name__ == "__main__":
    check_sequences()
    check_histograms()
    check_ramanujan()
