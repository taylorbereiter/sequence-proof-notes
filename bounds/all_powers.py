"""Independent bounded gap-two check for arbitrary integer perfect powers.

The two square branches use the published Lebesgue–Nagell results.
The remaining cases use finite residue wheels, exact integer arithmetic,
and GMP's perfect-power predicate. The full domain is odd positive bases.
"""
from math import isqrt
from time import monotonic
import ctypes
from ctypes.util import find_library
from pathlib import Path
import sys

class MpZ(ctypes.Structure):
    _fields_ = [('alloc', ctypes.c_int), ('size', ctypes.c_int), ('limbs', ctypes.c_void_p)]

library = find_library('gmp')
if not library:
    bundled = Path(r'C:\Program Files\Git\mingw64\bin\libgmp-10.dll')
    if not bundled.is_file():
        raise RuntimeError('Install GMP or use the GMP library bundled with Git for Windows.')
    library = str(bundled)
g = ctypes.CDLL(library)
z = MpZ()
g.__gmpz_init(ctypes.byref(z))

def perfect_power(n):
    assert g.__gmpz_set_str(ctypes.byref(z),str(n).encode(),10)==0
    return bool(g.__gmpz_perfect_power_p(ctypes.byref(z)))

def floorroot(n,e):
    lo=0
    hi=1
    while hi**e<=n: hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if mid**e<=n: lo=mid
        else: hi=mid
    return lo

def cubic_residue_filter(m,offset):
    cubes={x**3 %m for x in range(m)}
    return bytes((pow(b,5,m)+offset)%m in cubes for b in range(m))

def main(d):
    t0=monotonic()
    bound=10**d
    assert bound+2 < 10**1000  # cited exclusion of upper squares applies
    hits=[]
    high=0
    for e in range(7,(bound+2).bit_length()+1,2):
        if any(e%t==0 for t in range(3,isqrt(e)+1,2)): continue
        for b in range(3,floorroot(bound+2,e)+1,2):
            v=b**e
            high+=1
            for delta in [-2,2]:
                if min(v,v+delta)<=bound and perfect_power(v+delta):
                    hits.append((v,v+delta,e,b))
    print('All odd prime exponents >=7, bases unrestricted:',high,'complete; hits=',hits,flush=True)
    n=floorroot(bound+2,5)
    exact=0
    for delta in [-2,2]:
        m=2*7*9*13*19
        first=cubic_residue_filter(m, delta)
        m2=31*37*43
        second=cubic_residue_filter(m2,delta)
        m3=61*67
        third=cubic_residue_filter(m3,delta)
        for first_b in range(1,m,2):
            if not first[first_b]: continue
            for b in range(first_b,n+1,m):
                if b<3 or not second[b%m2] or not third[b%m3]: continue
                v=b**5
                if min(v,v+delta)>bound: continue
                exact+=1
                if not perfect_power(v+delta): continue
                root=floorroot(v+delta,3)
                if root**3==v+delta: hits.append((v,v+delta,5,b))
    print('Fifth vs cube candidates after wheel:',exact,'complete; hits=',hits,'elapsed=',monotonic()-t0,flush=True)

if __name__=='__main__': main(int(sys.argv[1]))
