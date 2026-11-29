"""Independent modular sweep of A365029, retaining numerator/denominator valuations."""
from functools import cache
from math import comb

PARAMETERS=((2,1),(2,2),(2,3),(3,1),(4,2))


def sums(n,p,k):
    mod=p**(3*k)

    @cache
    def split(a):
        e=0
        while a%p==0:
            a//=p
            e+=1
        return e,a%mod

    def step(value,num,den):
        e,u=value
        a,x=split(num)
        b,y=split(den)
        return e+a-b,(u*x*pow(y,-1,mod))%mod

    def residue(value):
        e,u=value
        assert e>=0
        return 0 if e>=3*k else u*p**e%mod

    # All positive-index terms before j vanish. At the first nonzero
    # position evaluate both binomials directly to start an exact recurrence.
    j0=(n+2)//2
    q=split(comb(n+j0-1,j0))
    h=split(comb(2*j0-1,n))
    ans=[(-1)**(n*B) for A,B in PARAMETERS]
    for j in range(j0,n+1):
        qj,hj=residue(q),residue(h)
        for i,(A,B) in enumerate(PARAMETERS):
            ans[i]=(ans[i]+pow(qj,A,mod)*pow(hj,B,mod))%mod
        if j<n:
            q=step(q,n+j,j+1)
            h=step(step(h,2*j,2*j-n),2*j+1,2*j+1-n)
    split.cache_clear()
    return ans


def main():
    # First compare the modular recurrence against literal full sums.
    for n in range(1,27):
        vals=sums(n,5,2)
        for i,(A,B) in enumerate(PARAMETERS):
            actual=(-1)**(n*B)+sum(comb(n+j-1,j)**A*comb(2*j-1,n)**B
                                    for j in range(1,n+1))
            assert vals[i]==actual%5**6
    for p,k,m in ((5,7,1),(7,6,1),(11,5,1),(13,4,2),(5,6,3)):
        n=m*p**k
        assert sums(n,p,k)==sums(n//p,p,k)
        print('Five parameter pairs passed at p, k, m =',p,k,m,flush=True)


if __name__=='__main__':
    main()
