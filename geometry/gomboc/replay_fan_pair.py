"""Independent exact replay of the two-vertex volume exclusion."""
from fractions import Fraction as F
from itertools import permutations,product
from math import lcm
from pathlib import Path
import json


def key(p,s,t):
    def at(i):
        return (1 if i==s else 2 if i==t else 0,tuple(sorted(
            at(j) for j in range(1,5) if p[j-1]==i)))
    return at(0)


def audit(p,s,t,lo,hi,D,m):
    assert all(type(x) is int and x>=0 for x in m) and len(m)==101
    C=[[0]*5 for _ in range(5)]
    def add(vec,coef):
        if not coef:return
        for i,x in enumerate(vec):
            if x:
                for j in range(i,5):
                    if vec[j]:C[i][j]+=coef*x*vec[j]
    E=[tuple(int(k==i) for k in range(5)) for i in range(5)]
    alpha=(lo+hi)/2
    z=[(1-D)*(alpha if i==s else 1-alpha if i==t else 1) for i in range(5)]
    z[0]+=D
    add(z,m[0]);add(E[0],-m[0]*(3*D+(1-D)*(hi-lo))**2)
    for i in range(1,5):
        add(E[i],m[i]);add(E[0],-m[i])
    q=(1-D)*lo/((1-D)*lo+D)
    n=5
    for i,j in enumerate(p,1):
        for h in (1,2,3,4,6,8):
            v=tuple(F((8-h)*a+h*b,8) for a,b in zip(E[i],E[j]))
            for tau in (F(1,40),F(1,12),F(1,4),F(3,4)):
                add(E[i],m[n]*q*q);add(v,-m[n]*(1+tau))
                add(E[0],-m[n]*(1+1/tau)*(1-q)**2);n+=1
    scale=lcm(*(x.denominator for row in C for x in row))
    A=[[int(scale*C[min(i,j)][max(i,j)]) for j in range(5)] for i in range(5)]
    # Small matrices allow a direct signed-permutation determinant.
    for n in range(1,6):
        det=0
        for perm in permutations(range(n)):
            val=1
            for i in range(n):val*=A[i][perm[i]]
            if sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))%2:val=-val
            det+=val
        assert det>0


def main():
    assert __debug__
    D=F(1,2048)
    low=1-F(15,16)/(1-D)
    cuts=[low]+[F(k,16) for k in range(1,9) if F(k,16)>low]
    cases=json.loads(Path(__file__).with_name('fanpair-2048-8.json').read_bytes())
    seen=set()
    for label,m in cases.items():
        a,b,c,e,s,t,k=map(int,label.split(','))
        p=(a,b,c,e)
        assert all(0<=j<i for i,j in enumerate(p,1)) and 1<=s<=4 and 1<=t<=4 and s!=t
        assert 0<=k<len(cuts)-1
        case=(key(p,s,t),k)
        assert case not in seen
        seen.add(case)
        audit(p,s,t,cuts[k],cuts[k+1],D,m)
    required={(key(p,s,t),k) for p in product(range(1),range(2),range(3),range(4))
              for s,t in permutations(range(1,5),2) for k in range(len(cuts)-1)}
    assert seen==required
    print('PASS:',len(seen),'five-vertex cases,',5*len(seen),'positive principal minors')


if __name__=='__main__':main()
