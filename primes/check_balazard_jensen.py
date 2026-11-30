"""Exact finite checks for the two prime-factor counting functions."""

from fractions import Fraction
from math import comb, factorial


def classify(limit):
    omega = bytearray(limit + 1)
    squarefree = bytearray([1]) * (limit + 1)
    for p in range(2, limit + 1):
        if omega[p]:
            continue
        for n in range(p, limit + 1, p):
            omega[n] += 1
        for n in range(p*p, limit + 1, p*p):
            squarefree[n] = 0
    return omega, squarefree


def trim(coeffs):
    while coeffs and not coeffs[-1]:
        coeffs.pop()
    return coeffs


def neg_remainder(a, b):
    rem = a[:]
    while len(rem) >= len(b):
        shift = len(rem) - len(b)
        scale = rem[-1] / b[-1]
        for i, v in enumerate(b):
            rem[i + shift] -= scale * v
        trim(rem)
    return [-v for v in rem]


def simple_negative_roots(coeffs):
    poly = list(map(Fraction, coeffs))
    row = [i*v for i, v in enumerate(poly)][1:]
    sturm = [poly, row]
    while sturm[-1]:
        sturm.append(neg_remainder(sturm[-2], sturm[-1]))
    sturm.pop()
    if len(sturm[-1]) != 1:
        return False
    signs = [r[-1] * (-1)**(len(r)-1) > 0 for r in sturm]
    at_infty = sum(a != b for a, b in zip(signs, signs[1:]))
    signs = [r[0] > 0 for r in sturm if r[0]]
    at_zero = sum(a != b for a, b in zip(signs, signs[1:]))
    return at_infty - at_zero == len(poly) - 1


def check(limit):
    omega, sq = classify(limit)
    ranks = max(omega)
    counts = [[0]*(ranks+2) for _ in range(2)]
    snapshots = {1000, 10000, 100000, 1000000}
    for n in range(1, limit + 1):
        k = omega[n]
        for curr, increment in zip(counts, (1, sq[n])):
            curr[k] += increment
            # A single update changes only three possible central ranks.
            for i in range(max(2, k-1), min(ranks, k+1)+1):
                if curr[i+1]:
                    assert (i-1)*curr[i]**2 > i*curr[i-1]*curr[i+1], (n, i)
        if n not in snapshots:
            continue
        for label, curr in zip(("all", "squarefree"), counts):
            top = max(k for k, a in enumerate(curr) if a)
            cases = []
            for degree in range(2, min(top-1, 5)+1):
                for j in range(top-degree):
                    poly = [comb(degree, i)*factorial(j+i)*curr[j+i+1]
                            for i in range(degree+1)]
                    assert simple_negative_roots(poly), (n, label, j, degree, poly)
                    cases.append((j, degree))
            print(n, label, "rank counts", curr[:top+1], "Jensen polynomials", len(cases))


if __name__ == "__main__":
    check(1000000)
