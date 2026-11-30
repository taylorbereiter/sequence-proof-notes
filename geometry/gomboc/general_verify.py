"""Exact verifier for both simple and nonsimple, fully active half-space solids.

Each proposed triple intersection is tested against EVERY input half-space.
Its tight faces build a candidate hull. Every listed polygon is a supporting
facet of that hull. Once every listed edge has both its incident facets, the
connectedness of the facet-adjacency graph proves completeness and equality
with the input half-space intersection. Qhull only supplies suggestions.
"""
from collections import defaultdict
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from time import monotonic
import numpy as np
from scipy.spatial import ConvexHull
from integer_verify import integral_plane,cut_vertex,dot,centroid_box,face_slack,edge_descent


def polygon(indices,vs,n):
    drop=max(range(3),key=lambda k:abs(n[k]))
    x,y=[k for k in range(3) if k!=drop]
    indices=sorted(indices,key=lambda i:(Fraction(vs[i][x],vs[i][3]),Fraction(vs[i][y],vs[i][3])))
    def turn(a,b,c):
        u,v,w=vs[a],vs[b],vs[c]
        dx1=v[x]*u[3]-u[x]*v[3];dy1=v[y]*u[3]-u[y]*v[3]
        dx2=w[x]*u[3]-u[x]*w[3];dy2=w[y]*u[3]-u[y]*w[3]
        return dx1*dy2-dx2*dy1
    def half(order):
        chain=[]
        for i in order:
            while len(chain)>1 and turn(*chain[-2:],i)<=0:chain.pop()
            chain.append(i)
        return chain
    cycle=half(indices)[:-1]+half(reversed(indices))[:-1]
    if len(cycle)<3 or len(set(cycle))!=len(cycle) or set(cycle)!=set(indices):
        raise ValueError('Face has insufficient vertices or a nonextreme tight point')
    return cycle


def boundary(planes,triples):
    proposed=set()
    for i,j,k in triples:
        try:v,_=cut_vertex(planes[i],planes[j],planes[k])
        except ValueError:continue
        proposed.add(v)
    vs=[];active=[];facet_points=[[] for _ in planes]
    for v in sorted(proposed):
        hits=[]
        for j,n in enumerate(planes):
            slack=n[3]*v[3]-dot(n,v)
            if slack<0:break
            if not slack:hits.append(j)
        else:
            if len(hits)<3:raise ValueError('Vertex lacks three tight half-spaces')
            for j in hits:facet_points[j].append(len(vs))
            vs.append(v);active.append(hits)
    cycles=[polygon(ids,vs,n) for n,ids in zip(planes,facet_points)]
    if any(len(c)==len(vs) for c in cycles):raise ValueError('Hull lacks full dimension')
    if len({frozenset(c) for c in cycles})!=len(cycles):raise ValueError('Duplicate facet')
    uses=defaultdict(list)
    for i,cycle in enumerate(cycles):
        for a,b in zip(cycle,cycle[1:]+cycle[:1]):uses[tuple(sorted((a,b)))].append(i)
    if any(len(z)!=2 or z[0]==z[1] for z in uses.values()):raise ValueError('Boundary incomplete')
    if len(vs)-len(uses)+len(cycles)!=2:raise ValueError('Euler characteristic mismatch')
    return vs,active,cycles,uses


def verify(path,bits=152):
    if Path(path).suffix=='.json':
        planes=json.loads(Path(path).read_text())['planes']
        if len(planes)<4 or any(len(p)!=4 or any(type(v)!=int for v in p) or p[3]<=0 for p in planes):
            raise ValueError('Invalid integer half-spaces')
        polar=np.array([[v/p[3] for v in p[:3]] for p in planes])
        digest=hashlib.sha256(''.join(' '.join(map(str,p))+'\n' for p in planes).encode('ascii')).hexdigest()
    else:
        with np.load(path,allow_pickle=False) as d:
            n=np.ascontiguousarray(d['normals'],dtype='<f8');h=np.ascontiguousarray(d['offs'],dtype='<f8')
        if n.shape!=(len(h),3) or len(h)<4 or not np.all(np.isfinite(n)) or not np.all(h>0):
            raise ValueError('Invalid origin-interior half-spaces')
        planes=[integral_plane(p) for p in np.column_stack([n,h])]
        polar=n/h[:,None];digest=hashlib.sha256(n.tobytes()+h.tobytes()).hexdigest()
    vs,act,cycles,edges=boundary(planes,ConvexHull(polar).simplices)
    box=centroid_box(vs,cycles,bits)
    S=[True]*len(planes);U=[True]*len(vs);H=[]
    for (a,b),(i,j) in edges.items():
        si=face_slack(planes[i],planes[j],box);sj=face_slack(planes[j],planes[i],box)
        ua=edge_descent(vs[a],vs[b],box);ub=edge_descent(vs[b],vs[a],box)
        S[i]&=si>0;S[j]&=sj>0;U[a]&=ua>0;U[b]&=ub>0
        if min(si,sj,ua,ub)>0:H.append(sorted((i,j)))
    if sum(S)+sum(U)-len(H)!=2:raise ValueError('Equilibrium index mismatch')
    return dict(counts=dict(F=len(planes),E=len(edges),V=len(vs),S=sum(S),H=len(H),U=sum(U)),
                bits=bits,centroid_low=box[0],centroid_high=box[1],stable_facets=[i for i,v in enumerate(S) if v],
                unstable_vertices=[act[i] for i,v in enumerate(U) if v],saddle_plane_pairs=H,
                maximum_vertex_degree=max(map(len,act)),input_sha256=digest)


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--json',type=Path)
    a=p.parse_args();start=monotonic();report=verify(a.file)
    if a.json:a.json.write_text(json.dumps(report,indent=2)+'\n')
    print(report['counts'],'max incidence',report['maximum_vertex_degree'],round(monotonic()-start,2),'s')
