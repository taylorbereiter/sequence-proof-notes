"""Exact adjacency eigenvalue counts on triangular grids, using integer traces."""
from collections import Counter
from functools import reduce
from math import gcd


def primitive(poly):
    i=0
    while i<len(poly) and poly[i]==0:
        i+=1
    if i==len(poly):
        return []
    poly=poly[i:]
    scale=reduce(gcd,poly)
    if poly[0]<0:
        scale=-scale
    return [c//scale for c in poly]


def polynomial_gcd(a,b):
    # Primitive pseudo-remainders, descending powers, over Q[x].
    while b:
        while a and len(a)>=len(b):
            x,y=b[0],a[0]
            r=[x*c for c in a]
            for i,c in enumerate(b):
                r[i]-=y*c
            a=primitive(r)
        a,b=b,a
    return primitive(a)


def characteristic(side):
    verts=[(a,b,side-a-b) for a in range(side+1) for b in range(side+1-a)]
    n=len(verts)
    idx={v:i for i,v in enumerate(verts)}
    neighbors=[]
    for v in verts:
        near=[]
        for i in range(3):
            for j in range(3):
                if i==j or v[j]==0: continue
                u=list(v)
                u[i]+=1
                u[j]-=1
                near.append(idx[tuple(u)])
        neighbors.append(near)
    # Coordinate permutations preserve every edge. All vertices in one
    # such orbit have the same count of rooted closed walks of each length.
    orbits=Counter(tuple(sorted(v)) for v in verts)
    traces=[0]*(n+1)
    for representative,multiplicity in orbits.items():
        root=idx[representative]
        walks=[0]*n
        walks[root]=1
        for k in range(1,n+1):
            walks=[sum(walks[j] for j in near) for near in neighbors]
            traces[k]+=multiplicity*walks[root]
    poly=[1]
    for k in range(1,n+1):
        ck,rem=divmod(-sum(poly[k-j]*traces[j] for j in range(1,k+1)),k)
        assert rem==0
        poly.append(ck)
    return poly


def degree_squarefree(poly):
    n=len(poly)-1
    derivative=[a*(n-j) for j,a in enumerate(poly[:-1])]
    common=polynomial_gcd(poly,derivative)
    return n-(len(common)-1)


def automaton_total(t):
    row=[1]
    background=0
    count=1
    for _ in range(t):
        padded=[background,background,*row,background,background]
        row=[(155>>(4*a+2*b+c))&1 for a,b,c in zip(padded,padded[1:],padded[2:])]
        background=(155>>(7*background))&1
        count+=sum(row)
    return count


def main():
    for side in range(3,18,2):
        poly=characteristic(side)
        eigen=degree_squarefree(poly)
        target=automaton_total((side+1)//2)
        print(f'T_{side}: {len(poly)-1} vertices, {eigen} distinct eigenvalues, automaton count {target}')
        assert (eigen==target) == (side<17)
        if side==17: assert (eigen,target)==(85,87)


if __name__=='__main__':
    main()
