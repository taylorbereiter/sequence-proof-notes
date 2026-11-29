from functools import cache
from math import comb


@cache
def value(n, modulus):
    """Binomial transform of the inner row, updated by adjacent addition."""
    if n == 0:
        return 1
    row = [1]
    left = right = 1
    for j in range(1, n):
        left = left * (n-j) // j
        right = right * (n+j-1) // j
        row.append((left * right) % modulus)
    row.append(0)
    total = 0
    left = right = 1
    for k in range(n+1):
        signed = -1 if (n+k)%2 else 1
        total = (total + signed * (left % modulus) * pow(right, 2, modulus) * row[0]) % modulus
        left = left*(n-k)//(k+1)
        right = right*(n+k+1)//(k+1)
        row = [(a+b)%modulus for a,b in zip(row,row[1:])]
    return total


def literal(n):
    return sum((-1)**(n+k) * comb(n,k) * comb(n+k,k)**2 *
               sum(comb(n-1,j) * comb(n-1+j,j) * comb(k,j) for j in range(min(n-1,k)+1))
               for k in range(n+1))


if __name__ == "__main__":
    assert [value(n, 10**21) for n in range(8)] == [1,3,127,9435,866751,89591753,9988439203,1173951006987]
    assert all(literal(n)%(17**9)==value(n,17**9) for n in range(1,32))
    for p,level,m in [(5,5,1),(7,4,1),(11,3,1),(13,3,1),(5,4,2),(7,3,2)]:
        n=m*p**level
        mod=p**(3*level)
        residue=value(n,mod)
        assert residue == value(n//p,mod)
        print(p,level,m,n,mod,residue)
    print("Shifted comparison, indices 9 and 1, modulo 5:",value(9,5),value(1,5))
