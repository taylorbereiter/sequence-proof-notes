from fractions import Fraction
import itertools
from functools import lru_cache


def depth_bounds(par):
    depth=[0]
    for p in par:
        depth.append(1+depth[p])
    bounds=[0,0,1000,2000,2776,3375,3856,4248,4576]
    for d in set(depth)-{0,1,2,3,5}:
        x=Fraction(333,106*(d+1))
        assert (1-x*x/2+x**4/24)**(d+1) < Fraction(bounds[d],8000)
    return tuple(bounds[d] for d in depth[1:])


@lru_cache(None)
def cutcorners(bounds,lo,hi,D):
    n=len(lo)
    result=set()
    for i in range(n):
        fixed=[j for j in range(n) if j!=i]
        for end in itertools.product(*[(lo[j],hi[j]) for j in fixed]):
            w=[0]*n
            for j,x in zip(fixed,end):w[j]=x
            w[i]=3*D-sum(end)
            if lo[i]<=w[i]<=hi[i] and sum(a*b for a,b in zip(bounds,w))>=D*8000:
                result.add(tuple(w))
    for i,j in itertools.combinations(range(n),2):
        if bounds[i]==bounds[j]:continue
        fixed=[k for k in range(n) if k!=i and k!=j]
        for end in itertools.product(*[(lo[k],hi[k]) for k in fixed]):
            residual=3*D-sum(end)
            if not lo[i]+lo[j]<=residual<=hi[i]+hi[j]:continue
            value=D*8000-sum(bounds[k]*x for k,x in zip(fixed,end))
            a=Fraction(value-bounds[j]*residual,bounds[i]-bounds[j])
            b=residual-a
            if not lo[i]<=a<=hi[i] or not lo[j]<=b<=hi[j]:continue
            w=[0]*n
            for k,x in zip(fixed,end):w[k]=x
            w[i],w[j]=a,b
            result.add(tuple(w))
    return tuple(sorted(result))
