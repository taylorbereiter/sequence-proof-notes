"""Exact deletion tests for small rational polyhedra, plus sharpness examples."""
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import json
import sys

from check_opposition_matrix import cross,dot,hull2,minus


def extent(t):
    return 4*(t*t+t+1)/((t-1)*(3*t*t+2*t+1))


def mass_bound(t):
    return (3*t*t+2*t+1)/(4*(t*t+t+1)**2)


def recession(planes):
    for a,b in combinations(planes,2):
        v=cross(a,b)
        if any(v) and (all(dot(r[:3],v)<=0 for r in planes) or
                       all(dot(r[:3],v)>=0 for r in planes)):return True
    return False


def body(planes):
    points=set()
    for a,b,c in combinations(planes,3):
        ab,bc,ca=cross(a,b),cross(b,c),cross(c,a)
        det=dot(a[:3],bc)
        if not det:continue
        p=tuple(F(a[3]*bc[k]+b[3]*ca[k]+c[3]*ab[k],det) for k in range(3))
        if all(dot(r[:3],p)<=r[3] for r in planes):points.add(p)
    pts=sorted(points)
    ref=tuple(sum(x[k] for x in pts)/len(pts) for k in range(3))
    fans=[]
    for f,r in enumerate(planes):
        ring=hull2([j for j,x in enumerate(pts) if dot(r[:3],x)==r[3]],pts,r[:3])
        assert len(ring)>=3
        for i,j in zip(ring[1:],ring[2:]):fans.append((f,pts[ring[0]],pts[i],pts[j]))
    def six_volume(apex,a,b,c):
        return abs(dot(minus(a,apex),cross(minus(b,apex),minus(c,apex))))
    weights=[six_volume(ref,*abc) for f,*abc in fans];mass=sum(weights)
    center=tuple(sum(w*(ref[k]+a[k]+b[k]+c[k]) for w,(_,a,b,c) in zip(weights,fans))/(4*mass) for k in range(3))
    pyramid=[F(0)]*len(planes)
    for f,a,b,c in fans:pyramid[f]+=six_volume(center,a,b,c)/mass
    assert sum(pyramid)==1
    return pts,center,mass,pyramid


def run(planes,fixture=None):
    assert not recession(planes)
    pts,C,v,bs=body(planes);bounded=0
    for i,face in enumerate(planes):
        rest=planes[:i]+planes[i+1:];b=bs[i]
        if recession(rest):
            assert b>=F(1,6)
            if fixture=='prism' and i==0:assert b==F(1,6)
            continue
        bounded+=1
        added,center,v_new,_=body(rest);m=v_new/v-1
        normal=face[:3];g=face[3]-dot(normal,C)
        s=(max(dot(normal,p) for p in added)-face[3])/g
        assert 0<b*s<=m<=b*((1+s)**3-1)
        for t in {F(a,d) for d in range(1,10) for a in range(d+1,10*d+1)}:
            if s>=extent(t):assert b>=mass_bound(t)
        if i==0 and isinstance(fixture,F):
            assert (s,b,m)==(extent(fixture),mass_bound(fixture),b*s)
    if len(planes)>=7 and len(pts)<2*len(planes)-5:assert bounded>=len(planes)-3
    if fixture=='17-edge sharp':
        assert (len(pts),len(planes),bounded)==(10,9,6)
        assert [i for i in range(9) if recession(planes[:i]+planes[i+1:])]==[0,1,2]
        source={(0,3,0)}
        for corner in ((2,2,4),(3,2,1)):
            source.update(tuple(b*y for b,y in zip(mask,corner)) for mask in product((0,1),repeat=3))
        assert set(pts)<=source and all(dot(r[:3],p)<=r[3] for p in source for r in planes)
        def strict_peaks(points):
            return sum(all(i==j or dot(x,minus(y,x))<0 for j,y in enumerate(points)) for i,x in enumerate(points))
        Q=[tuple(F(z)/(r[3]-dot(r[:3],C)) for z in r[:3]) for r in planes]
        assert (strict_peaks(Q),strict_peaks([minus(p,C) for p in pts]))==(6,8)
    print(len(pts),'vertices,',len(planes),'faces,',bounded,'bounded deletions; all exact tests passed.')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    if len(sys.argv)>1:
        for name in sys.argv[1:]:run(json.loads(Path(name).read_bytes())['planes'])
    else:
        run([[0,0,1,1],[0,0,-1,1],[1,0,-1,1],[-1,0,1,1],[0,1,2,1],[0,-1,-2,1]],'prism')
        for t in (F(5,4),F(2),F(7,3)):
            # The square slices of the cone grow in width with depth from apex z=0.
            run([[0,0,1,-1],[0,0,-t.denominator,t.numerator],
                 [1,0,1,0],[-1,0,1,0],[0,1,1,0],[0,-1,1,0]],t)
        run([[0,0,1,-1],[0,0,-1,3],[1,0,1,0],[-1,0,1,0],
             [0,1,1,0],[0,-1,1,0],[4,3,-1,13]])
        run([[-1,0,0,0],[0,-1,0,0],[0,0,-1,0],[0,0,1,4],[0,4,1,12],
             [1,0,0,3],[1,3,0,9],[3,0,1,10],[3,10,1,30]],'17-edge sharp')
