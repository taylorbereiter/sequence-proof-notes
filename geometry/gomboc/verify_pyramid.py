"""Exact equilibrium test for an integer pyramid with a counterclockwise planar base.

Run with an instance JSON path, or no argument to use mono15.json. Only integer
operations are needed, including every support query at the true solid centroid.
"""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def check(dat):
    vertices=dat['vertices'];B=dat['base'];A=dat['apex']
    assert sorted(B+[A])==list(range(len(vertices))) and len(B)>=3
    assert all(isinstance(x,int) for v in vertices for x in v) and all(len(v)==3 for v in vertices)
    assert all(vertices[i][2]==0 for i in B) and vertices[A][2]>0
    edges=list(zip(B,B[1:]+B[:1]))
    wedges=[cross(vertices[i],vertices[j])[2] for i,j in edges];area2=sum(wedges);assert area2>0
    for i,j in edges:
        e=sub(vertices[j],vertices[i])
        assert all(cross(e,sub(vertices[k],vertices[i]))[2]>0 for k in B if k not in (i,j))
    den=12*area2
    Cnum=[sum(3*w*(vertices[i][k]+vertices[j][k]) for (i,j),w in zip(edges,wedges))+3*area2*vertices[A][k] for k in range(3)]
    dc=[tuple(den*v[k]-Cnum[k] for k in range(3)) for v in vertices]
    U=[];S=[];E=[]
    for i,vi in enumerate(vertices):
        pr=[dot(dc[i],sub(v,vi)) for j,v in enumerate(vertices) if j!=i]
        if max(pr)<=0:
            assert max(pr)<0
            U.append(i)
    facets=[list(reversed(B))]+[[i,j,A] for i,j in edges]
    for f in facets:
        n=cross(sub(vertices[f[1]],vertices[f[0]]),sub(vertices[f[2]],vertices[f[0]]))
        eg=list(zip(f,f[1:]+f[:1]))
        assert all(dot(n,sub(v,vertices[f[0]]))==0 for i,v in enumerate(vertices) if i in f)
        assert all(dot(n,sub(v,vertices[f[0]]))<0 for i,v in enumerate(vertices) if i not in f)
        # Positive inward edge distance places the centroid foot inside the facet.
        gaps=[-dot(cross(n,sub(vertices[j],vertices[i])),dc[i]) for i,j in eg]
        if min(gaps)>=0:
            assert min(gaps)>0
            S.append(f)
    for i,j in edges+[(i,A) for i in B]:
        vi=vertices[i];v=sub(vertices[j],vi);vv=dot(v,v);tn=-dot(dc[i],v)
        if not 0<tn<den*vv: continue
        # Radial vector from C to its projection on the open edge, times den*vv.
        rad=tuple(vv*q+tn*t for q,t in zip(dc[i],v))
        gap=[dot(rad,sub(vk,vi)) for k,vk in enumerate(vertices) if k not in (i,j)]
        if max(gap)<=0:
            assert max(gap)<0
            E.append([i,j])
    assert len(S)-len(E)+len(U)==2
    return {'vertices':len(vertices),'edges':len(edges)*2,'faces':len(facets),'centroid':[str(F(k,den)) for k in Cnum],
            'stable_facets':S,'unstable_vertices':U,'saddle_edges':E,'signature':[len(S),len(E),len(U)]}
if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('mono15.json')
    print(json.dumps(check(json.loads(path.read_text())),indent=2))
