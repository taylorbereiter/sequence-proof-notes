"""Check the small part of Sun's OEIS A237721 and the prime-gap bound used."""
from itertools import accumulate
from math import isqrt

cut = 12**4+2*12**2+4
sieve_max = 396738+129
prime = bytearray(b'\x01') * (sieve_max+1)
prime[:2] = bytes(2)
for k in range(2,isqrt(sieve_max)+1):
    if prime[k]:
        prime[k*k::k] = bytes((sieve_max-k*k)//k+1)
primes = [k for k,v in enumerate(prime) if v]
gap = max(b-a for a,b in zip(primes,primes[1:]) if a<=396738)
assert primes[-1]>396738 and gap<=128

delta = [0]*(cut+1)
for p in primes:
    if p>=cut: break
    for m in range(isqrt(isqrt(cut-1-p))+1):
        low = p+m**4
        high = min(cut-1,low+2*m*m)
        delta[low] += 1
        delta[high+1] -= 1
counts = list(accumulate(delta))[:cut]
zeros = [n for n,c in enumerate(counts) if c==0]
ones = [n for n,c in enumerate(counts) if c==1]
assert zeros==[0,1]
assert ones==[2,9,10,11,12,15,16,17]
for n in range(1000):
    assert counts[n]==sum(isqrt(isqrt(n-p))**2==isqrt(n-p) for p in primes if p<=n)
print('Checked every n from 0 through',cut-1)
print('Zero-count inputs:',zeros)
print('One-count inputs:',ones)
print('Maximum consecutive prime gap starting at or below 396738:',gap)
print('Independent direct count checked through 999.')
