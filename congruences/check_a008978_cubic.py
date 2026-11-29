"""Compute E,F directly from their defining equations and test cubic congruences."""
from math import comb

degree = 150
aa = [1]
for n in range(1, degree+1):
    aa.append(comb(2*n,n)*comb(3*n,n)*comb(4*n,n)*comb(5*n,n))
ee, ff = [1], [1]


def power_at(f, exponent, n):
    out = [1]
    for j in range(1, n+1):
        num = sum(((exponent+1)*i-j)*f[i]*out[j-i] for i in range(1,min(j,len(f)-1)+1))
        q, r = divmod(num, j)
        assert not r
        out.append(q)
    return out[-1]


for n in range(1, degree+1):
    e, rem = divmod(sum(aa[i]*ee[n-i] for i in range(1,n+1)), 120*n)
    assert not rem
    ee.append(e)
    f, rem = divmod(aa[n]-power_at(ff,120*n,n),120*n)
    assert not rem
    ff.append(f)
assert ee[:5] == [1,1,473,467606,637121154]
assert ff[:5] == [1,1,353,318986,408941594]


def valuation(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


pairs = [(5,5),(5,10),(5,25),(5,50),(5,125),(7,7),(7,14),(7,49),(7,98),
         (11,11),(11,121),(13,13),(17,34),(19,38),(23,23)]
checked = 0
for p,n in pairs:
    for r in (1,5,25,119,120,121,125,145,169,245):
        for f in (ee,ff):
            diff = power_at(f,r*n,n)-power_at(f,r*(n//p),n//p)
            assert diff % p**(3*valuation(n,p)+valuation(r,p)) == 0
            checked += 1
    for s in (-125,-120,-25,-5,-1,7,49):
        diff = power_at(ee,s*n,n)-power_at(ee,s*(n//p),n//p)
        assert diff % p**(3*valuation(n,p)+valuation(s,p)) == 0
        checked += 1
print(f"Direct E,F recurrence coefficients through n={degree}, {checked} congruence tests passed.")
