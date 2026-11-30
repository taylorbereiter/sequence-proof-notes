"""Second check of all weak disk choices, by moving along bisector segments."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from math import lcm, comb


def cut(a,b,c):
    candidates=set()
    for nx,ny,h in [(1,-1,0),(0,1,0),(2,0,1)]:
        det=a*ny-b*nx
        if not det:continue
        x,y=F(c*ny-b*h,det),F(a*h-c*nx,det)
        if 0<=y<=x<=F(1,2):candidates.add((x,y))
    return sorted(candidates)


def run():
    points=[(x,y) for x in range(-16,17) for y in range(-16,17) if x*x+y*y<=225]
    ring=[(x,y) for x,y in points if x*x+y*y>=100]
    triangles={(F(0),F(0)),(F(1,2),F(0)),(F(1,2),F(1,2))}
    hits=set()
    counts={}
    def look(c):
        if c in hits:return
        hits.add(c)
        x,y=c
        den=lcm(x.denominator,y.denominator)
        a,b=int(x*den),int(y*den)
        rr=[(u*den-a)**2+(v*den-b)**2 for u,v in points]
        r=sorted(rr)[451]
        ts=[p for p,t in zip(points,rr) if t==r]
        if len(ts)<3:return
        inner={p for p,t in zip(points,rr) if t<r}
        larger=inner|set(ts)
        sizes={p:1<<i for i,p in enumerate(ts)}
        needed=Counter()
        for p in larger:
            x,y=p
            for q in larger:
                if p>=q:continue
                u,v=q
                w=(x+y-v,y+u-x)
                z=(u+y-v,v+u-x)
                if p<w and p<z and w in larger and z in larger:
                    flags=sizes.get(p,0)|sizes.get(q,0)|sizes.get(w,0)|sizes.get(z,0)
                    needed[flags]+=1
        k=452-len(inner)
        best=0
        for chosen in combinations(range(len(ts)),k):
            mask=sum(1<<j for j in chosen)
            best=max(best,sum(v for s,v in needed.items() if s&~mask==0))
        counts[c]=(best,comb(len(ts),k))
    for c in triangles:
        look(c)
    for p,q in combinations(ring,2):
        px,py=p
        qx,qy=q
        norm=px*px+py*py
        aa,bb,hh=2*(qx-px),2*(qy-py),qx*qx+qy*qy-norm
        if hh*2>max(0,aa,aa+bb) or hh*2<min(0,aa,aa+bb):continue
        seg=cut(aa,bb,hh)
        for c in seg:
            look(c)
        if len(seg)!=2:continue
        (x0,y0),(x1,y1)=seg
        d0=lcm(x0.denominator,y0.denominator)
        d1=lcm(x1.denominator,y1.denominator)
        s0,t0,s1,t1=int(2*d0*x0),int(2*d0*y0),int(2*d1*x1),int(2*d1*y1)
        for u,v in ring:
            d=u*u+v*v-norm
            lo=d*d0-s0*(u-px)-t0*(v-py)
            hi=d*d1-s1*(u-px)-t1*(v-py)
            if lo*hi>=0:continue
            t=F(lo*d1,lo*d1-hi*d0)
            look((x0+t*(x1-x0),y0+t*(y1-y0)))
    result=len(counts),sum(t[1] for t in counts.values()),max(t[0] for t in counts.values())
    print("Independent bisector-edge counts (circles, subsets, weak maximum):",result)
    assert result==(281,5584,18453)


if __name__=="__main__":
    run()
