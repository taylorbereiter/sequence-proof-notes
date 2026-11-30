"""Independent exact matrix replay for weight boxes with a path-depth cut."""
from depthcut import cutcorners,depth_bounds
from verify import positive_definite, integer_matrix, canonical_form
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import itertools
import json
import sys


def check_tree(p, bounds, lo, hi, node, D, tally):
    if len(node)==4 and type(node[0]) is int:
        k,mid,l,r=node
        if not 0<=k<len(p) or not lo[k]<mid<hi[k]:
            raise ValueError("bad cut")
        check_tree(p,bounds,lo,(*hi[:k],mid,*hi[k+1:]),l,D,tally)
        check_tree(p,bounds,(*lo[:k],mid,*lo[k+1:]),hi,r,D,tally)
        return
    points=cutcorners(bounds,lo,hi,D)
    if not points and not node:return
    if len(node)==4 and node[0] in ('dual','cap111','direction'):
        _,h,g,certs=node
        n=len(p)+1
        if not 0<h<n or len(g)!=n-1 or any(type(v)!=int for v in g):
            raise ValueError("bad dual apex")
        others=[i for i in range(n) if i!=h]
        if node[0]=='direction':
            atoms=[tuple((v,1) for v in (h,)+other) for other in itertools.combinations(others,3)]
        else:
            H,M,L = (5,6,3) if node[0]=='dual' else (100,111,78)
            atoms=[((h,H),(i,M),(j,M),(small,L)) for small in others
                   for i,j in itertools.combinations([u for u in others if u!=small],2)]
        if len(certs)!=len(atoms):
            raise ValueError("incomplete dual alternatives")
        for a,c in zip(atoms,certs):
            if len(c)!=n or any(type(v)!=int or v<0 for v in c):
                raise ValueError("bad multiplier")
            for w in points:
                denom=lcm(*(F(t).denominator for t in w))
                num=[int(t*denom) for t in w]
                B=integer_matrix(p,c[:-1],num,D*denom)
                coeff=dict(a)
                q=[D*denom*coeff.get(j+1,0)-num[j]*coeff.get(0,0) for j in range(n-1)]
                for i in range(n-1):
                    for j in range(n-1):
                        B[i][j]+=c[-1]*(g[i]*q[j]+q[i]*g[j])
                if not positive_definite(B):
                    raise ValueError("invalid dual projection certificate")
            tally[1]+=len(points)
        tally[0]+=1
        return
    if len(node)!=1 or len(node[0])!=len(p) or any(type(z)!=int or z<0 for z in node[0]):
        raise ValueError("bad leaf")
    for w in points:
        denom=lcm(*(F(t).denominator for t in w))
        num=[int(t*denom) for t in w]
        if not positive_definite(integer_matrix(p,node[0],num,D*denom)):
            raise ValueError("invalid corner")
    tally[0]+=1
    tally[1]+=len(points)


if __name__=='__main__':
    file,n,D=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
    if sys.argv[4:]==['dual']:hi=D*6//5
    elif sys.argv[4:]==['cap111']:hi=D*111//100
    else:hi=D
    data=json.loads(Path(file).read_text())
    nroot=sum(1 for _ in {canonical_form(t) for t in itertools.product(*(range(i) for i in range(1,n)))})
    seen=set()
    tally=[0,0]
    for k,node in data.items():
        p=tuple(map(int,k.split(',')))
        if canonical_form(p) in seen or len(p)!=n-1:raise ValueError("duplicate or wrong size")
        seen.add(canonical_form(p))
        check_tree(p,depth_bounds(p),(0,)*(n-1),(hi,)*(n-1),node,D,tally)
    print(f"PASS: {len(seen)}/{nroot} distinct rooted shapes, {tally[0]} nonempty certified cells, {tally[1]} exact positive-definite matrices.")
