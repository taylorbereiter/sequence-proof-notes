"""Check both matrix identities with exact rational arithmetic on convex solids."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import sys


def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return tuple(a[(k+1)%3]*b[(k+2)%3]-a[(k+2)%3]*b[(k+1)%3] for k in range(3))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))


def hull2(ids,x,n):
    omit=max(range(3),key=lambda k:abs(n[k]));a,b=[k for k in range(3) if k!=omit]
    seq=sorted(ids,key=lambda j:(x[j][a],x[j][b]))
    def half(order):
        ring=[]
        for k in order:
            while len(ring)>1:
                i,j=ring[-2:]
                if (x[j][a]-x[i][a])*(x[k][b]-x[i][b])>(x[j][b]-x[i][b])*(x[k][a]-x[i][a]):break
                ring.pop()
            ring.append(k)
        return ring[:-1]
    return half(seq)+half(reversed(seq))


def verify_matrix(W,s,X):
    n=len(X)
    assert sum(s)==3 and all(sum(t*x[k] for t,x in zip(s,X))==0 for k in range(3))
    for i,row in enumerate(W):
        assert min(row)>=0 and sum(row)==3 and row[i]==0
        assert all(dot(row,[x[k] for x in X])==-X[i][k] for k in range(3))
        for j in range(n):
            assert row[j]+sum(row[k]*W[k][j] for k in range(n))==4*s[j]
    assert sum(W[i][j]*W[j][i] for i,j in combinations(range(n),2))==6


def verify_lifted_bounds(vertices, facets, tris, masses, polar, face_centers, weights):
    volume = sum(masses)
    cov = [[F(0) for _ in range(3)] for _ in range(3)]
    for mass, (_, a, b, c) in zip(masses, tris):
        points = [vertices[k] for k in (a, b, c)]
        total = tuple(map(sum, zip(*points)))
        for r in range(3):
            for k in range(3):
                moment = total[r]*total[k] + sum(p[r]*p[k] for p in points)
                cov[r][k] += mass*moment/(20*volume)
    def cov_product(u, v):
        return sum(u[i]*dot(row, v) for i, row in enumerate(cov))
    for i, q in enumerate(polar):
        variance = cov_product(q, q)
        assert variance <= F(3, 5)
        assert (variance == F(3, 5)) == (len(vertices)-len(facets[i]) == 1)
        for j, x in enumerate(polar):
            side = (1+cov_product(q,x))*weights[j]*(1-dot(q,face_centers[j]))
            assert side <= F(4, 5)
            assert (side == F(4, 5)) == (i != j and len(vertices)-len(facets[j]) == 1)
    points = [tuple(-v/3 for v in q) for q in polar] + [(F(0),)*3]
    points.extend(tuple((a+b)/2 for a,b in zip(p,q)) for p,q in combinations(polar,2))
    for q in points:
        for j, x in enumerate(polar):
            assert (1+cov_product(q,x))*weights[j]*(1-dot(q,face_centers[j])) <= F(4,5)


def check(planes):
    vertices=set()
    for a,b,c in combinations(planes,3):
        bc,ca,ab=cross(b,c),cross(c,a),cross(a,b);det=dot(a[:3],bc)
        if not det:continue
        p=tuple(F(a[3]*bc[k]+b[3]*ca[k]+c[3]*ab[k],det) for k in range(3))
        if all(dot(row[:3],p)<=row[3] for row in planes):vertices.add(p)
    x=sorted(vertices);assert len(x)>=4
    refs=[sum(p[k] for p in x)/len(x) for k in range(3)]
    facets=[];tris=[]
    for i,row in enumerate(planes):
        face=hull2([j for j,p in enumerate(x) if dot(p,row[:3])==row[3]],x,row[:3]);assert len(face)>=3
        facets.append(set(face))
        for a,b in zip(face[1:],face[2:]):tris.append((i,face[0],a,b))
    def masses(apex):
        return [abs(dot(minus(x[a],apex),cross(minus(x[b],apex),minus(x[c],apex)))) for _,a,b,c in tris]
    mt=masses(refs);v=sum(mt);nv=len(x);nf=len(planes)
    ctr=[sum(m*(refs[k]+x[a][k]+x[b][k]+x[c][k]) for m,(_,a,b,c) in zip(mt,tris))/(4*v) for k in range(3)]
    X=[minus(p,ctr) for p in x]
    def wr(apex):
        w=[F(0)]*nv
        for m,(_,a,b,c) in zip(masses(apex),tris):
            for j in (a,b,c):w[j]+=m/v
        return w
    W=[wr(p) for p in x];verify_matrix(W,wr(ctr),X);assert max(map(max,W))<=1
    mc=masses(ctr);s=[];C=[];P=[]
    for i,row in enumerate(planes):
        total=sum(m for m,tr in zip(mc,tris) if tr[0]==i)
        s.append(3*total/v)
        C.append([sum(m*(X[a][k]+X[b][k]+X[c][k]) for m,(f,a,b,c) in zip(mc,tris) if f==i)/(3*total) for k in range(3)])
        H=row[3]-dot(row[:3],ctr);P.append(tuple(a/H for a in row[:3]))
    W=[[s[j]*(1-dot(P[i],C[j])) for j in range(nf)] for i in range(nf)]
    verify_matrix(W,s,P);assert max(s)<=F(3,4)
    for i,row in enumerate(W):
        for j,w in enumerate(row):
            assert w<=4*s[j]
            if facets[i]&facets[j]:assert 3*w<=8*s[j]
    verify_lifted_bounds(X,facets,tris,mc,P,C,s)
    print(nv,'vertices and',nf,'facets: both matrix identities and lifted weight bounds passed.')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    if len(sys.argv)>1:
        for file in sys.argv[1:]:check(json.loads(Path(file).read_bytes())['planes'])
    else:
        check([[-1,0,0,0],[0,-1,0,0],[0,0,-1,0],[1,1,1,3]])
        check([[1,0,1,3],[-1,0,1,3],[0,1,1,3],[0,-1,1,3],[0,0,-1,0],[0,0,1,2]])
