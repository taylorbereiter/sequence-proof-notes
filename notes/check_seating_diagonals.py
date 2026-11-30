"""Certify circular-seating diagonal polynomials using exact integer arithmetic."""
from fractions import Fraction as F
from itertools import permutations
from math import comb, factorial


def containing(N, j):
    """Sum over choices of N-j fixed original edges of #containing cycles."""
    if j == 0:
        return 1
    if j == N:
        return factorial(N-1)//2
    result = 0
    for r in range(1, min(j, N-j)+1):
        marked = N * comb(j-1, r-1) * comb(N-j-1, r-1)
        words, remainder = divmod(marked, r)
        assert remainder == 0
        result += words * 2**(r-1) * factorial(j-1)
    return result


def diagonal(N, d):
    return sum((-1)**(d-j) * comb(N-j, d-j) * containing(N, j)
               for j in range(d+1))


def enumerate_row(N):
    row = [0]*(N+1)
    for body in permutations(range(1,N)):
        if body[0] > body[-1]:
            continue
        cycle = (0,) + body + (0,)
        kept = sum(abs(a-b) in (1,N-1) for a,b in zip(cycle,cycle[1:]))
        row[N-kept] += 1
    return row


# The common denominator and descending numerator coefficients of P_d(k).
polynomials = {
    2: (2, [1,1,-2]),
    3: (3, [2,3,-8,3]),
    4: (24, [25,46,-169,170,-72]),
    5: (30, [52,125,-415,1105,-897,390]),
    6: (240, [707,2037,-6195,33495,-44432,44868,-13680]),
}


def evaluate(coefficients,k):
    result = 0
    for c in coefficients:
        result = result*k+c
    return result


def coeffs_times_linear(coeffs,a,b):
    return [u+v for u,v in zip([a*c for c in coeffs]+[0],
                               [0]+[b*c for c in coeffs])]


def main():
    for n in range(3,11):
        row = [diagonal(n,d) for d in range(n+1)]
        assert row == enumerate_row(n)
        assert sum(row) == factorial(n-1)//2
        assert sum((n-d)*x for d,x in enumerate(row)) * (n-1) == 2*n*sum(row)
    for d,(den,coeffs) in polynomials.items():
        for k in range(1, d+2):
            assert diagonal(k+d,d)*den == evaluate(coeffs,k), (d,k)
        signed = coeffs_times_linear(coeffs,2,2*d)
        print(d, "P_d(k) =", [str(F(c,den)) for c in coeffs],
              " 2(k+d)P_d(k) =", [str(F(c,den)) for c in signed])
    print("Exact diagonal polynomials certified. Independent enumeration passed through 10 guests.")
    for d in (16, 32, 64):
        for n in (d*d, 4*d*d):
            ratio = F(diagonal(n,d), comb(n,d) * 2**(d-1) * factorial(d-1))
            print(f"N={n}, d={d}, normalized count {float(ratio):.12f}")


if __name__ == "__main__":
    main()
