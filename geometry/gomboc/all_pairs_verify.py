"""Enumerate ridges by exact clipping of all pairs of input planes in three dimensions.

This verifier does not use hull proposals, topology from another program, or
approximate centroid sums. It checks the defining supporting-plane criterion
directly at the orthogonal foot for every feature that can be an equilibrium.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import reduce
from math import gcd
from pathlib import Path
import hashlib
import itertools
import json
import sys
from time import monotonic
import numpy as np


def dot(a,b):return sum(x*y for x,y in zip(a[:3],b[:3]))


def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def plane(row):
    parts=[float(x).as_integer_ratio() for x in row];scale=max(d for _,d in parts)
    a=[x*(scale//d) for x,d in parts];g=reduce(gcd,a)
    if g==0 or a[3]<=0:raise ValueError('Expected strict origin containment')
    return tuple(v//g for v in a)


def point(p,d,t,den):
    a,b=t;v=[p[i]*b+d[i]*a for i in range(3)]+[den*b]
    g=reduce(gcd,v);return tuple(w//g for w in v)


def ridges(planes):
    edges={};faces=[defaultdict(set) for _ in planes]
    for i,j in itertools.combinations(range(len(planes)),2):
        a,b=planes[i],planes[j];d=cross(a,b);k=max(range(3),key=lambda k:abs(d[k]))
        den=d[k]
        if not den:continue
        l,m=(k+1)%3,(k+2)%3;p=[0]*3
        p[l]=a[3]*b[m]-b[3]*a[m];p[m]=a[l]*b[3]-b[l]*a[3]
        if den<0:den=-den;p=[-v for v in p]
        lo=hi=None
        for n in planes:
            slope=dot(n,d);gap=n[3]*den-dot(n,p)
            if slope>0 and (hi is None or gap*hi[1]<hi[0]*slope):hi=(gap,slope)
            elif slope<0 and (lo is None or -gap*lo[1]>lo[0]*(-slope)):lo=(-gap,-slope)
            elif slope==0 and gap<0:break
            if lo and hi and lo[0]*hi[1]>=hi[0]*lo[1]:break
        else:
            if lo is None or hi is None:raise ValueError('Unbounded feasible line')
            v,w=point(p,d,lo,den),point(p,d,hi,den)
            key=tuple(sorted((v,w)))
            if key in edges:raise ValueError('Repeated ridge, redundant constraint')
            edges[key]=(i,j)
            for f in (i,j):faces[f][v].add(w);faces[f][w].add(v)
    cycles=[]
    for ring in faces:
        if len(ring)<3 or any(len(nb)!=2 for nb in ring.values()):raise ValueError('Invalid facet')
        start=min(ring);cycle=[start];old=None;cur=start
        while True:
            nxt=next(v for v in sorted(ring[cur]) if v!=old)
            if nxt==start:break
            if nxt in cycle:raise ValueError('Malformed facet cycle')
            cycle.append(nxt);old,cur=cur,nxt
        if len(cycle)!=len(ring):raise ValueError('Disconnected facet')
        cycles.append(cycle)
    verts=sorted({p for e in edges for p in e})
    if len(verts)-len(edges)+len(planes)!=2:raise ValueError('Euler condition failed')
    return verts,edges,cycles


def total(items):
    while len(items)>1:items=[a+b for a,b in zip(items[::2],items[1::2])]+(items[-1:] if len(items)%2 else [])
    return items[0]


def centroid(cycles):
    mass=[];moments=[[],[],[]]
    for cy in cycles:
        a=cy[0]
        for b,c in zip(cy[1:-1],cy[2:]):
            v=F(abs(dot(a,cross(b,c))),a[3]*b[3]*c[3])
            if v==0:raise ValueError('Zero tetrahedron')
            mass.append(v)
            for k in range(3):
                moments[k].append(v*sum(F(q[k],q[3]) for q in (a,b,c)))
    vol=total(mass)
    return [total(ls)/(4*vol) for ls in moments]


def certificate(path):
    if Path(path).suffix=='.json':
        planes=json.loads(Path(path).read_text())['planes']
        if len(planes)<4 or any(len(p)!=4 or any(type(x)!=int for x in p) or p[-1]<=0 for p in planes):
            raise ValueError('Expected exact integer planes with positive offsets')
        canonical=bytearray()
        for row in planes:canonical.extend(('%d %d %d %d\n'%tuple(row)).encode('ascii'))
        digest=hashlib.sha256(canonical).hexdigest()
    else:
        with np.load(path,allow_pickle=False) as data:
            n=np.ascontiguousarray(data['normals'],dtype='<f8');h=np.ascontiguousarray(data['offs'],dtype='<f8')
        planes=[plane(row) for row in np.column_stack((n,h))]
        digest=hashlib.sha256(n.tobytes()+h.tobytes()).hexdigest()
    verts,edges,cycles=ridges(planes)
    center=centroid(cycles)
    scale=2**160
    low=[z.numerator*scale//z.denominator for z in center]
    def sign(a,t):
        mid=a*scale+dot(t,low)
        upper=mid+sum(max(x,0) for x in t);lower=mid+sum(min(x,0) for x in t)
        if lower>0:return 1
        if upper<0:return -1
        v=a+sum(x*r for x,r in zip(t,center))
        return (v>0)-(v<0)
    def is_support(comparisons):
        zero=False
        for s in comparisons:
            if s>0:return False
            if s==0:zero=True
        if zero:raise ValueError('Degenerate supporting contact')
        return True
    S=[];U=[];H=[]
    for i,a in enumerate(planes):
        aa=dot(a,a)
        def signs():
            for j,b in enumerate(planes):
                if i==j:continue
                ab=dot(a,b)
                yield sign(a[3]*ab-b[3]*aa,[aa*b[k]-ab*a[k] for k in range(3)])
        if is_support(signs()):S.append(i)
    def delta(v,w):return [w[k]*v[3]-v[k]*w[3] for k in range(3)]
    def projection(v,d):return sign(dot(v,d),[-v[3]*z for z in d])
    for i,v in enumerate(verts):
        if is_support(projection(v,delta(v,w)) for w in verts if w!=v):U.append(i)
    for (v,w),(i,j) in edges.items():
        d=delta(v,w);length=dot(d,d)
        first=projection(v,d);second=projection(w,d)
        if first>0 or second<0:continue
        def supports():
            for z in verts:
                if z==v or z==w:continue
                vdir=delta(v,z);along=dot(vdir,d)
                yield projection(v,[length*y-along*x for x,y in zip(d,vdir)])
        if is_support(supports()):
            if first==0 or second==0:raise ValueError('Edge equilibrium at endpoint')
            H.append((i,j))
    if len(S)-len(H)+len(U)!=2:raise ValueError('Equilibrium index mismatch')
    return dict(counts=dict(F=len(planes),E=len(edges),V=len(verts),S=len(S),H=len(H),U=len(U)),
                stable_facets=S,saddle_pairs=H,unstable_vertex_planes=[[j for j,a in enumerate(planes) if dot(a,verts[i])==a[3]*verts[i][3]] for i in U],
                centroid_floor_times_2_to_160=low,input_sha256=digest)


if __name__=='__main__':
    start=monotonic();result=certificate(sys.argv[1])
    if len(sys.argv)>2:Path(sys.argv[2]).write_text(json.dumps(result,indent=2)+'\n')
    print(result['counts'],result['input_sha256'],round(monotonic()-start,2),'seconds')
