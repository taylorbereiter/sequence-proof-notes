"""Exact finite checks for the three Sun A237720 claims. Standard Python only."""
from array import array
from itertools import accumulate
from math import isqrt

BOUND = 600**2 - 1
SIEVE_BOUND = 1_001_000
prime = bytearray(b'\x01') * (SIEVE_BOUND + 1)
prime[:2] = b'\x00\x00'
for p in range(2, isqrt(SIEVE_BOUND) + 1):
    if prime[p]:
        j = p*p
        prime[j::p] = bytes((SIEVE_BOUND-j)//p+1)
primes = [v for v in range(2, SIEVE_BOUND+1) if prime[v]]

max_gap = max(b-a for a,b in zip(primes,primes[1:]) if a<=1_000_000)
assert primes[-1]>1_000_128 and max_gap<=128

delta_minus = array('i',[0]) * (BOUND+2)
delta_plus = array('i',[0]) * (BOUND+2)
for q in primes:
    if q*q > 2*BOUND: break
    l, h = q*q, q*q+2*q
    for p in primes:
        if p >= BOUND: break
        # n-p ∈ [l,h] and 2p ≤ n+1
        lo,hi = max(p+l,2*p-1),min(p+h,BOUND)
        if lo<=hi:
            delta_minus[lo]+=1
            delta_minus[hi+1]-=1
        # n+p ∈ [l,h] and p < n
        lo,hi = max(l-p,p+1),min(h-p,BOUND)
        if lo<=hi:
            delta_plus[lo]+=1
            delta_plus[hi+1]-=1
minus = list(accumulate(delta_minus))[:BOUND+1]
plus = list(accumulate(delta_plus))[:BOUND+1]

zero_minus = [i for i,x in enumerate(minus) if x==0]
one_minus = [i for i,x in enumerate(minus) if x==1]
missing_plus = [i for i in range(3,BOUND+1) if plus[i]==0]
assert zero_minus==[0,1,2,3,4,5]
assert one_minus==[6,23,24,*range(111,121)]
assert missing_plus==[]
print('Inclusive N bound:',BOUND)
print('Largest consecutive prime gap with lower endpoint <=1000000:',max_gap)
print('n with a(n)=0:',zero_minus,'n with a(n)=1:',one_minus)
print('n>=3 with no plus witness:',missing_plus)

# Direct, independent interpretation of the original definitions on a shorter prefix.
for n in range(1500):
    assert minus[n] == sum(prime[p] and prime[isqrt(n-p)] for p in range(1,(n+1)//2+1))
    assert plus[n] == sum(prime[p] and prime[isqrt(n+p)] for p in range(1,n))
print('Direct count comparison passed for every 0<=n<1500.')
