"""Verify Sun's minus-sign prime-count-index claims with finite witness offsets."""
import argparse
from math import isqrt
import numpy as np


def prime_mask(begin, end, trial_primes):
    """Return the primality bits on [begin,end), including possible negatives."""
    mask = np.ones(end - begin, dtype=np.bool_)
    if begin < 2:
        mask[:max(0, min(end, 2) - begin)] = False
    for p in trial_primes:
        p = int(p)
        if p * p >= end:
            break
        first = max(p * p, ((begin + p - 1) // p) * p) - begin
        mask[first::p] = False
    return mask


def small_primes(limit):
    mask = np.ones(limit + 1, dtype=np.bool_)
    mask[:2] = False
    for p in range(2, isqrt(limit) + 1):
        if mask[p]:
            mask[p*p::p] = False
    return mask


def plateaus(maximum):
    primes = small_primes(maximum)
    pi = np.cumsum(primes)
    triangle = np.zeros(maximum + 1, dtype=np.bool_)
    squares = np.zeros(maximum + 1, dtype=np.bool_)
    for m in range(isqrt(2 * maximum) + 1):
        if m*(m+1)//2 <= maximum:
            triangle[m*(m+1)//2] = True
        if m*m <= maximum:
            squares[m*m] = True
    families = []
    for allowed in (primes[pi], squares[pi], triangle[pi]):
        allowed = allowed.copy()
        allowed[0] = False  # t=n-p must be positive
        changes = np.flatnonzero(np.diff(np.r_[False,allowed,False]))
        runs = list(zip(changes[::2].tolist(), (changes[1::2]-1).tolist()))
        families.append(sorted(runs,key=lambda ab: ab[0]-ab[1]))
    return families


def low_counts(prefix, begin, end, base, intervals, target):
    unresolved = np.arange(begin, end, dtype=np.int64)
    counts = np.zeros(end-begin, dtype=np.uint32)
    for a,b in intervals:
        if unresolved.size == 0:
            break
        counts += prefix[unresolved-a-base+1] - prefix[unresolved-b-base]
        keep = counts < target
        unresolved, counts = unresolved[keep], counts[keep]
    return list(zip(unresolved.tolist(),counts.tolist()))


def run(bound, step, offsets):
    families = plateaus(offsets)
    trials = np.flatnonzero(small_primes(isqrt(bound)+1))
    failures = [[],[],[]]
    for begin in range(1,bound+1,step):
        end = min(begin+step,bound+1)
        base=begin-offsets
        primes=prime_mask(base,end,trials)
        prefix=np.empty(len(primes)+1,dtype=np.uint32)
        prefix[0]=0
        np.cumsum(primes,dtype=np.uint32,out=prefix[1:])
        for i, (fam,target) in enumerate(zip(families,(2,2,1))):
            failures[i].extend(low_counts(prefix,begin,end,base,fam,target))
        if begin == 1 or (begin-1) % (50*step) == 0:
            print("checked through",end-1,"remaining failures",list(map(len,failures)),flush=True)

    expected=[
       [(i,0) for i in range(1,5)]+[(i,1) for i in (5,12,26,27,32,68)],
       [(i,0) for i in (1,2)]+[(i,1) for i in (3,5,6,7,8,16,17,22,23,148,149)],
       [(1,0),(2,0)]]
    assert failures == [[p for p in f if p[0] <= bound] for f in expected], failures
    assert offsets>=149  # complete unrestricted counts on all exceptional inputs
    print("SUCCESS to",bound, "; prime/square/triangular residual lists:", failures, flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("bound",type=int)
    parser.add_argument("--step",type=int,default=1_000_000)
    parser.add_argument("--offsets",type=int,default=32768)
    args=parser.parse_args()
    run(args.bound,args.step,args.offsets)
