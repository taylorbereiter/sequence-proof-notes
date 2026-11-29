"""Direct checks using OEIS's closed sequence formula, then direct series reversion."""
from math import comb


def power(f,r,n):
    h=[1]
    for j in range(1,n+1):
        value=sum(((r+1)*i-j)*f[i]*h[j-i] for i in range(1,j+1))
        q,rem=divmod(value,j)
        assert not rem
        h.append(q)
    return h[n]


degree=130
a=[(2*4**n*comb(2*n,n)-comb(4*n+1,2*n))//(n+1) for n in range(degree+1)]
b=[1]
for n in range(1,degree+1):
    q,rem=divmod(power(a,-n-1,n),n+1)
    assert not rem
    b.append(q)

count=0
for p,n,k in ((5,5,1),(5,10,1),(5,25,2),(5,125,3),(7,7,1),(7,49,2),(11,11,1)):
    for s in (1,2,3,5):
        if s*n>degree: continue
        for r in (-2*s,-s,0,s,2*s,25-2*s,s-25,1,6,13,-14):
            for f in (a,b):
                delta=power(f,r*n,s*n)-power(f,r*(n//p),s*(n//p))
                assert delta%p**(3*k)==0
                count+=1
print("Direct A079489 and reverted-companion checks passed:",count)
