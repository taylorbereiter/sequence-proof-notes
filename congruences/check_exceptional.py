"""Exact independent evidence for exceptional primes and the A365029 family."""
from fractions import Fraction
from math import comb


def transform(seed,n,mult=1,deg=None):
    deg = n if deg is None else deg
    cf = [Fraction(1)]
    for j in range(1,deg+1):
        cf.append(mult*n*sum(seed[i]*cf[j-i] for i in range(1,j+1))/j)
    return cf[-1]


degree = 130
fact3 = [comb(3*n,n)*comb(2*n,n) for n in range(degree+1)]
ap1 = [sum(comb(n,i)**2*comb(n+i,i) for i in range(n+1)) for n in range(degree+1)]
ap2 = [sum(comb(n,i)**2*comb(n+i,i)**2 for i in range(n+1)) for n in range(degree+1)]
fr = [sum(comb(n,i)**3 for i in range(n+1)) for n in range(degree+1)]
bin25 = [Fraction(comb(5*n,2*n),5) for n in range(8)]
duchon = [1]+[transform(bin25,1,deg=j) for j in range(1,8)]
assert duchon == [1,2,23,377,7229,151491,3361598,77635093]
assert transform(duchon,7) == Fraction(4425312797,20)
assert ((transform(duchon,7)-transform(duchon,1)).numerator % 7) != 0

count = 0
for seed,p,exp,pure_bonus in [
    (fact3,3,3,0), (ap1,3,2,0), (ap2,3,2,0), (fr,2,2,0), (fr,3,2,0),
    ([2*v*(i%2) for i,v in enumerate(ap1)],5,2,1),
    ([2*v*(i%2) for i,v in enumerate(ap2)],5,2,1)]:
    for k in range(1,8):
        for m in (1,2,4):
            n=m*p**k
            if n>degree:
                continue
            for it in ((1,2,3,9) if seed is fact3 else (1,)):
                diff=(transform(seed,n,it)-transform(seed,n//p,it))/it
                assert diff.denominator == 1
                want=exp*k+(pure_bonus if m==1 else 0)
                assert diff.numerator % p**want == 0
                count += 1
print("Exceptional-prime and odd-support checks:",count,"; Duchon counterexample verified.")


def direct_family(n,A,B):
    return (-1)**(n*B) + sum(comb(n+j-1,j)**A * comb(2*j-1,n)**B for j in range(1,n+1))


count = 0
for p in (5,7,11,13):
    for m in (1,2,3):
        for k in range(1,5):
            n=m*p**k
            if n>650:
                continue
            for A,B in ((2,1),(2,2),(2,3),(3,1),(4,2)):
                diff=direct_family(n,A,B)-direct_family(n//p,A,B)
                assert diff % p**(3*k) == 0
                count += 1
print("Independent exact mixed-binomial tower checks:",count)
