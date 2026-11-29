"""Independent defining-recurrence checks for the two OEIS corollaries."""
from math import comb, factorial


def power_at(f, exponent, n):
    out = [1]
    for j in range(1, n+1):
        num = sum(((exponent+1)*i-j)*f[i]*out[j-i] for i in range(1,min(j,len(f)-1)+1))
        q, r = divmod(num, j)
        assert r == 0
        out.append(q)
    return out[-1]


def diff_power(f, R, S, p, m, k):
    n = m*p**k
    return power_at(f, S*n, R*n) - power_at(f, S*(n//p), R*(n//p))


def make_exponential(b):
    cc = [1]
    for j in range(1,len(b)):
        c, r = divmod(sum(b[i]*cc[j-i] for i in range(1,j+1)),j)
        assert not r
        cc.append(c)
    return cc


def make_root(a, constant):
    ff = [1]
    for n in range(1,len(a)):
        y, r = divmod(a[n]-power_at(ff, constant*n, n),constant*n)
        assert not r
        ff.append(y)
    return ff


deg = 150
assertions = 0
for m in (1,2,3,4,5,6,7,10):
    b = [0]+[factorial(m*n)//(factorial(n)**m*factorial(m)) for n in range(1,deg+1)]
    f = make_exponential(b)
    if m == 3:
        assert f[:7] == [1,1,8,101,1569,27445,518407]
    for p,t,k in ((5,1,1),(5,2,1),(5,1,2),(5,1,3),(7,1,1),(7,1,2),(11,1,2)):
        for R,S in ((1,1),(2,-1),(3,0),(5,-5),(7,2),(5,25)):
            if R*t*p**k > deg or (m==1 and (R,S)!=(1,1)):
                continue
            assert diff_power(f,R,S,p,t,k) % p**(3*k)==0
            assertions += 1

aa = [comb(6*n, 3*n)*comb(3*n,n) for n in range(deg+1)]
ff = make_root(aa,60)
assert ff[:7] == [1,1,56,7355,1290319,264117464,59508459679]
for p,t,k in ((7,1,1),(7,2,1),(7,1,2),(7,2,2),(11,1,2),(13,1,1),(19,2,1),(23,1,1)):
    for s in (1,7,11,53,59,60,61,67,109):
        assert diff_power(ff,1,s,p,t,k) % p**(3*k) == 0
        assertions += 1
print(f"{assertions} exact corollary checks passed; direct coefficients through {deg}.")
