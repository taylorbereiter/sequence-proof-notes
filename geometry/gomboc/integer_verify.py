"""Independent exact certificate for simple three-dimensional half-space polytopes.

Input normals and offsets are dyadic rationals, as in Schettini Gherardini's
NPZ format. Qhull only proposes triples. All acceptance tests from that point
are integer predicates, including solid-centroid enclosures and equilibrium
signs. The published accompanying paper gives the boundary-check argument.
"""
import argparse
from collections import defaultdict
from functools import reduce
import hashlib
import json
from math import gcd
from pathlib import Path
from time import monotonic

import numpy as np
from scipy.spatial import ConvexHull


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def primitive(row):
    divisor=reduce(gcd,row)
    if not divisor:
        raise ValueError("All-zero homogeneous row")
    return tuple(x//divisor for x in row)


def integral_plane(row):
    pairs=[float(x).as_integer_ratio() for x in row]
    den=max(d for _,d in pairs)
    return primitive([v*(den//d) for v,d in pairs])


def cut_vertex(a,b,c):
    bc,ca,ab=cross(b,c),cross(c,a),cross(a,b)
    det=dot(a,bc)
    if not det:
        raise ValueError("Singular proposed vertex")
    sign=1 if det>0 else -1
    coords=[sign*(a[3]*bc[k]+b[3]*ca[k]+c[3]*ab[k]) for k in range(3)]
    return primitive((*coords,abs(det))), sign


def certified_boundary(planes, proposals):
    triangles,vertices,uses=[],[],defaultdict(list)
    corners=defaultdict(list)
    for number,(i,j,k) in enumerate(proposals):
        i,j,k=int(i),int(j),int(k)
        vertex,sign=cut_vertex(planes[i],planes[j],planes[k])
        if sign<0:
            j,k=k,j
        tri=(i,j,k)
        triangles.append(tri)
        vertices.append(vertex)
        for a,b,opposite in ((i,j,k),(j,k,i),(k,i,j)):
            uses[min(a,b),max(a,b)].append((a,b,opposite,number))
            corners[a].append(number)
    if len(corners)!=len(planes):
        raise ValueError("Redundant or unused input planes")
    if len(planes)-len(uses)+len(triangles)!=2:
        raise ValueError("Euler characteristic incorrect")
    links=[{} for _ in planes]
    edges=[]
    for key,sides in uses.items():
        if len(sides)!=2:
            raise ValueError("Non-manifold edge")
        (i,j,_,t),(k,l,o,u)=sides
        if i!=l or j!=k:
            raise ValueError("Inconsistent triangle orientations")
        v=vertices[t]
        if dot(planes[o],v)>=planes[o][3]*v[3]:
            raise ValueError("Non-strict local convexity")
        links[i][t]=u
        links[j][u]=t
        edges.append((i,j,t,u))
    cycles=[]
    for i,link in enumerate(links):
        first=corners[i][0]
        cycle=[first]
        nxt=link[first]
        while nxt!=first and len(cycle)<=len(link):
            cycle.append(nxt)
            nxt=link[nxt]
        if nxt!=first or len(cycle)!=len(corners[i]) or len(set(cycle))!=len(cycle):
            raise ValueError("Invalid vertex link")
        cycles.append(cycle)

    # A regular test direction has exactly one preimage under radial projection.
    # A nonzero quadratic has at most two roots. Exclude all edge planes.
    normals=[cross(planes[i],planes[j]) for i,j,_,_ in edges]
    k=1
    while True:
        ray=(1,k,k*k)
        if all(dot(w,ray)!=0 for w in normals):
            break
        k+=1
    degree=sum(all(dot(cross(planes[a],planes[b]),ray)>0
                   for a,b in ((i,j),(j,l),(l,i))) for i,j,l in triangles)
    if degree!=1:
        raise ValueError(f"Radial degree {degree}")
    return vertices,cycles,edges


def ceil_ratio(v,d):
    return -((-v)//d)


def centroid_box(vertices,cycles,bits):
    scale=1<<bits
    vol_lo=vol_hi=0
    mom_lo,mom_hi=[0]*3,[0]*3
    for cycle in cycles:
        a=vertices[cycle[0]]
        for i in range(1,len(cycle)-1):
            b,c=vertices[cycle[i]],vertices[cycle[i+1]]
            numerator=abs(dot(a,cross(b,c)))
            if not numerator:
                raise ValueError("Degenerate tetrahedron in facet triangulation")
            denominator=a[3]*b[3]*c[3]
            vol_lo+=(scale*numerator)//denominator
            vol_hi+=ceil_ratio(scale*numerator,denominator)
            for axis in range(3):
                total=(a[axis]*b[3]*c[3]+b[axis]*a[3]*c[3]+c[axis]*a[3]*b[3])
                num=scale*numerator*total
                den=denominator**2
                mom_lo[axis]+=num//den
                mom_hi[axis]+=ceil_ratio(num,den)
    if vol_lo<=0:
        raise ValueError("Unresolved positive volume")
    lows,highs=[],[]
    for lo,hi in zip(mom_lo,mom_hi):
        lows.append((scale*lo)//(4*(vol_hi if lo>=0 else vol_lo)))
        highs.append(ceil_ratio(scale*hi,4*(vol_lo if hi>=0 else vol_hi)))
    return tuple(lows),tuple(highs),scale


def affine_sign(b,v,box):
    low,high,scale=box
    lo=hi=b*scale
    for k,x in enumerate(v):
        lo+=x*(low[k] if x>=0 else high[k])
        hi+=x*(high[k] if x>=0 else low[k])
    if lo>0:
        return 1
    if hi<0:
        return -1
    raise ValueError("Unresolved sign. Increase --bits or test degeneracy.")


def face_slack(a,b,box):
    aa,ab=dot(a,a),dot(a,b)
    return affine_sign(aa*b[3]-ab*a[3],tuple(ab*a[k]-aa*b[k] for k in range(3)),box)


def edge_descent(v,w,box):
    step=tuple(w[k]*v[3]-v[k]*w[3] for k in range(3))
    return affine_sign(-dot(v,step),tuple(v[3]*x for x in step),box)


def verify(path,bits=152):
    with np.load(path,allow_pickle=False) as arrays:
        normals=np.ascontiguousarray(arrays["normals"],dtype="<f8")
        offsets=np.ascontiguousarray(arrays["offs"],dtype="<f8")
    if len(offsets)<4 or normals.shape!=(len(offsets),3) or not np.all(offsets>0):
        raise ValueError("Expected three-dimensional, origin-interior half-spaces")
    planes=[integral_plane(row) for row in np.column_stack((normals,offsets))]
    hull=ConvexHull(normals/offsets[:,None])
    vs,cycles,edges=certified_boundary(planes,hull.simplices)
    box=centroid_box(vs,cycles,bits)
    stable=[True]*len(planes)
    unstable=[True]*len(vs)
    saddles=[]
    for i,j,t,u in edges:
        si=face_slack(planes[i],planes[j],box)
        sj=face_slack(planes[j],planes[i],box)
        ut=edge_descent(vs[t],vs[u],box)
        uu=edge_descent(vs[u],vs[t],box)
        stable[i] &= si>0
        stable[j] &= sj>0
        unstable[t] &= ut>0
        unstable[u] &= uu>0
        if min(si,sj,ut,uu)>0:
            saddles.append((i,j))
    s,h,u=sum(stable),len(saddles),sum(unstable)
    if s-h+u!=2:
        raise ValueError("Equilibrium index mismatch")
    return dict(counts=dict(F=len(planes),E=len(edges),V=len(vs),S=s,H=h,U=u),
                bits=bits,centroid_low=box[0],centroid_high=box[1],
                stable_facets=[i for i,ok in enumerate(stable) if ok],
                unstable_vertex_planes=[sorted(map(int,hull.simplices[i]))
                                        for i,ok in enumerate(unstable) if ok],
                saddle_plane_pairs=saddles,
                input_sha256=hashlib.sha256(normals.tobytes()+offsets.tobytes()).hexdigest())


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("npz",type=Path)
    p.add_argument("--bits",type=int,default=152)
    p.add_argument("--json",type=Path)
    opts=p.parse_args()
    start=monotonic()
    result=verify(opts.npz,opts.bits)
    if opts.json:
        opts.json.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(result["counts"],result["input_sha256"],f"{monotonic()-start:.1f} seconds")
