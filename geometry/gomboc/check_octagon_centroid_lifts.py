"""Outer bounds on the homogeneous projected centroid of every convex lift of a polygon."""
from fractions import Fraction as F
from itertools import combinations,product
from functools import lru_cache
from math import gcd

P=[(24,27),(-7,55),(-71,47),(-69,-2),(-44,-34),(-13,-43),(12,-34),(24,-17)]
def dot(a,b):return sum(u*v for u,v in zip(a,b))
def sub(a,b):return tuple(i-j for i,j in zip(a,b))
def area(a,b,c):
    x,y=sub(b,a);u,v=sub(c,a)
    return x*v-y*u
def quality(p):
    return min(F(area(a,b,p),max(area(a,b,v) for v in P)) for a,b in zip(P,P[1:]+P[:1]))

def region(rows,polygon=None):
    v=P[:] if polygon is None else polygon[:]
    for a,b,h in rows:
        if not v:break
        w=[];q=v[-1];sq=h-a*q[0]-b*q[1]
        for t in v:
            st=h-a*t[0]-b*t[1]
            if (st<0)!=(sq<0):
                r=F(sq,sq-st);w.append(tuple(x+r*(y-x) for x,y in zip(q,t)))
            if st>=0:w.append(t)
            q=t;sq=st
        v=w
    return v

def chamber(face,root):
    n=len(P);ids=[(face+1+j)%n for j in range(n)];i=ids.index(root);rows=[]
    for j,v in enumerate(ids):
        if j==i:continue
        other=ids[j+(1 if j<i else -1)];d=sub(P[other],P[v]);rows.append((*d,dot(d,P[v])))
    a=P[face];b=P[(face+1)%n];e=sub(b,a)
    rows.extend([(*e,dot(e,b)),(-e[0],-e[1],-dot(e,a))])
    return rows

@lru_cache(None)
def fan_data(apex):
    a=P[apex];weights=[];total=0
    for b,c in zip(P,P[1:]+P[:1]):
        ar=area(a,b,c)
        if not ar:continue
        assert ar>0
        q=tuple(F(x+y+z,3) for x,y,z in zip(a,b,c))
        weights.append((b,c,ar*quality(q)));total+=ar
    return weights,total

def centroid_upper(d):
    m=max(dot(d,p) for p in P);lowest=min(dot(d,p) for p in P);best=None
    for j,a in enumerate(P):
        if dot(d,a)!=lowest:continue
        weights,A=fan_data(j)
        correction=sum(w*(m-max(dot(d,b),dot(d,c))) for b,c,w in weights)
        upper=F(dot(d,a)+3*m,4)-correction/(4*A)
        best=upper if best is None else min(best,upper)
    return best

if __name__=='__main__':
    dirs=[(0,1),(0,-1),(1,0)]
    hull=region([(*d,centroid_upper(d)) for d in dirs])
    print('rightmost',centroid_upper((1,0)),float(centroid_upper((1,0))))
    ch=region(chamber(7,2));print('required xmin',min(x for x,y in ch))
    surviving=[];original=[]
    for f in range(8):
        for u in range(8):
            if region(chamber(f,u)):original.append((f,u))
            if region(chamber(f,u),hull):surviving.append((f,u))
    print('initial',original,'after centroid',surviving)
    assert original==[(1,5),(1,6),(5,2),(6,2),(7,2)] and not surviving
    for (f,u),d in zip(original,[(0,1),(0,1),(0,-1),(1,0),(1,0)]):
        required=min(dot(d,p) for p in region(chamber(f,u)));upper=centroid_upper(d)
        assert upper<required
        print('separating direction',f,u,d,'centroid upper',upper,'chamber lower',required)
