"""Exclude two composite prime powers at distance 2 up to a decimal bound."""
from functools import lru_cache
from math import isqrt
from hashlib import sha256
from struct import pack
from sys import argv
from time import monotonic

def floorroot(n, k):
    if k == 2:
        return isqrt(n)
    x = 1 << ((n.bit_length() + k - 1) // k)
    while True:
        y = ((k - 1) * x + n // x**(k - 1)) // k
        if y >= x:
            return x
        x = y

def primes_through(limit):
    sieve = bytearray(b'\x01') * ((limit + 1) // 2)
    sieve[0] = 0
    for p in range(3, isqrt(limit)+1, 2):
        if sieve[p//2]:
            start = p*p//2
            sieve[start::p] = bytes(1 + (len(sieve)-1-start)//p)
    yield 2
    for i, flag in enumerate(sieve):
        if flag:
            yield 2*i+1

@lru_cache(maxsize=None)
def residue_mask(e, k):
    # Negatives and positives on neighboring candidates tracked separately.
    modulus = {2: 16*3*5*7*11, 3: 7*9*13*19}.get(k, 63*11)
    residues = {pow(v, k, modulus) for v in range(modulus)}
    flags = bytes((int((pow(v,e,modulus)-2)%modulus in residues)
                   + 2*int((pow(v,e,modulus)+2)%modulus in residues))
                  for v in range(modulus))
    return modulus, flags

def main(d):
    t0 = monotonic()
    limit = 10**d
    prime_exp = list(primes_through((limit+2).bit_length()))
    cnt = {}
    pairs = set()
    sifted = {}
    powers_digest = sha256()
    for p in primes_through(floorroot(limit+2,5)):
        if p==2: continue
        v = p**5
        for e in range(5, (limit+2).bit_length()+1, 2):
            if v > limit+2: break
            cnt[e] = cnt.get(e,0)+1
            powers_digest.update(pack('<QB',p,e))
            for k in prime_exp:
                if k>e: break
                if e%k==0: continue  # two distinct k-th powers >1 have gap >2
                modulus, mask = residue_mask(e,k)
                flag = mask[p%modulus]
                if not flag: continue
                for bit,off in ((1,-2),(2,2)):
                    if flag & bit:
                        w = v+off
                        if min(v,w)>limit: continue
                        sifted[k] = sifted.get(k,0)+1
                        r=floorroot(w,k)
                        if r**k==w:
                            pairs.add((min(v,w),max(v,w)))
            v *= p*p
    print('bound',limit,'scanned',sum(cnt.values()),cnt)
    print('exact roots after modular filtering',sifted)
    print('extra hits',sorted(pairs),'sha256 of sorted (base,exponent) records',powers_digest.hexdigest(),'seconds',round(monotonic()-t0,2))

if __name__=='__main__':
    main(int(argv[1]))
