"""Check the wall-slack bounds on rational solids and equality limits."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from random import Random
from check_simple_corner_centroid import cross, determinant, dot, geometry, minus


def support_planes(points, center):
    planes={}
    for a,b,c in combinations(points,3):
        n=cross(minus(b,a),minus(c,a))
        if not any(n):
            continue
        d=dot(n,minus(a,center))
        if not d:
            continue
        q=tuple(F(v,d) for v in n)
        slacks=tuple(1-dot(q,minus(p,center)) for p in points)
        if min(slacks)==0:
            planes[q]=slacks
    return planes


def check(points):
    edges,mass,center=geometry(points)  # mass is six times the volume
    planes=support_planes(points,center)
    for triple in combinations(planes,3):
        assert mass*abs(determinant(*triple))<=64
    values={}
    for i,v in enumerate(points):
        neighbors=set(j for e in edges if i in e for j in e if j!=i)
        if len(neighbors)!=3:
            continue
        s=[next(row[j] for j in neighbors if row[j]) for row in planes.values() if row[i]==0]
        assert len(s)==3 and min(s)>0 and max(s)<=4
        mu=abs(determinant(*(minus(points[j],v) for j in neighbors)))/mass
        assert prod(s)<=64*mu and sum(s)<=8+4*mu
        values[i]=s,mu
    count=0
    for k in range(2,len(values)+1):
        for group in combinations(sorted(values),k):
            if any(pair in edges for pair in combinations(group,2)):
                continue
            assert sum(values[i][1] for i in group)<=1
            assert sum(prod(values[i][0]) for i in group)<=64
            assert sum(sum(values[i][0]) for i in group)<=8*k+4
            count+=1
    return len(values),count,len(list(combinations(planes,3)))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    base=[(0,0),(5,0),(7,3),(3,7),(0,4)]
    top=[(0,0),(5,0),(8,4),(3,7),(0,4)]
    prism=[(x,y,0) for x,y in base]+[(x,y,5) for x,y in top]
    cases=[prism,[(0,0,0),(1,0,0),(0,1,0),(0,0,1)]]
    rng=Random(1103)
    for _ in range(36):
        points={(0,0,0),(5,0,0),(0,5,0),(0,0,5)}
        points.update(tuple(rng.randint(1,20) for _ in range(3)) for _ in range(5))
        cases.append(sorted(points))
    counts=[check(case) for case in cases]
    print('Corner masses, independent groups, polar determinants:',*[sum(c) for c in zip(*counts)])
    for L in [F(11,10),F(3,2),F(2),F(7)]:
        gaps=[]
        for den in (10,100,1000):
            w=(1/F(den),1/F(den),L-2/F(den))
            points=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),w]
            _,mass,c=geometry(points)
            assert mass==L
            assert c==tuple((1+(1-1/L)*x)/4 for x in w)
            gaps.append(8+4/L-sum(1/x for x in c))
        assert 0<gaps[-1]<gaps[1]<gaps[0]
    print('Sharpness family checked at four fixed mass fractions.')
