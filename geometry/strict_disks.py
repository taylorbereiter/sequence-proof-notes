"""All strict full-disk maxima through N, using integer and rational arithmetic.

Adapted from the round-12 enumerate_full_disks.py ordered-bisector sweep of
@taylorbereiter with OpenAI Codex. The starting center and lattice arithmetic are exact at
arbitrarily large inputs. Results identify the maximum at each positive size.
"""
from fractions import Fraction
from math import isqrt
from sys import argv


def norm(z):
    return z[0]*z[0]+z[1]*z[1]


def degree(P, x):
    """Use the counterclockwise next vertex to specify a square at x."""
    a,b=x
    return sum((a-v+b,b+u-a) in P and (u-v+b,v+u-a) in P
               for u,v in P if (u,v)!=x)


def square_count(P):
    return sum(degree(P,x) for x in P)//4


def sites(N):
    # The centered box of side 2k+1 includes at least N (or N+1) points
    # within sqrt(2)(k+1/2) of every center in the fundamental triangle.
    k=(isqrt(N)+1)//2
    while (2*k+1)**2 <= N:
        k+=1
    cap=2*(2*k+1)**2    # 4 times squared outer radius
    b=isqrt(cap)//2+2
    return [(x,y) for x in range(-b,b+1) for y in range(-b,b+1)
            if max(0, 2*abs(x)-1)**2+max(0,2*abs(y)-1)**2 <= cap]


def line_segment(dx,dy,h):
    """Restrict 2 dx u+2 dy v=h to 0<=v<=u<=1/2."""
    ends=set()
    if dx:
        t=Fraction(h,2*dx)
        if 0<=t<=Fraction(1,2):
            ends.add((t,Fraction(0)))
    if dx+dy:
        t=Fraction(h,2*(dx+dy))
        if 0<=t<=Fraction(1,2):
            ends.add((t,t))
    if dy:
        t=Fraction(h-dx,2*dy)
        if 0<=t<=Fraction(1,2):
            ends.add((Fraction(1,2),t))
    if len(ends)==2:
        return sorted(ends)


def enum(N, report=False):
    if N < 1:
        raise ValueError("N must be positive")
    points=sites(N)
    xy=[(x,y,x*x+y*y) for x,y in points]
    ids={z:i for i,z in enumerate(points)}
    seen=set()
    best=[-1]*(N+1)
    witnesses=[set() for _ in range(N+1)]

    def record(mask):
        n=mask.bit_count()
        if n>N or mask in seen:
            return
        seen.add(mask)

    # An order-n cell occupying the entire fundamental triangle could have no
    # interior edges. Include an interior center with distinct distances.
    # All squared distances to (1/D,1/D²) are distinct. A tie would give
    # h D²=2 dx D+2 dy, with the right side strictly smaller than D² in
    # absolute value. Hence h=0, then |dy|<D forces dx=dy=0.
    bound=max(max(abs(x),abs(y)) for x,y in points)
    D=4*bound+4
    keys=[k*D*D-2*D*x-2*y for x,y,k in xy]
    assert len(set(keys))==len(keys)
    mask=0
    for kp,i in sorted((t,i) for i,t in enumerate(keys))[:N]:
        mask|=1<<i
        record(mask)
    for j,(pj,qj,kj) in enumerate(xy):
        for i in range(j):
            pi,qi,ki=xy[i]
            dx,dy=pj-pi,qj-qi
            seg=line_segment(dx,dy,kj-ki)
            if not seg:
                continue
            (ax,ay),(bx,by)=seg
            da=ax.denominator*ay.denominator
            db=bx.denominator*by.denominator
            xa,ya=int(2*ax*da),int(2*ay*da)
            xb,yb=int(2*bx*db),int(2*by*db)
            events={}
            mask=0
            for l,(px,py,kl) in enumerate(xy):
                if l in (i,j):
                    continue
                u=(kl-ki)*da-xa*(px-pi)-ya*(py-qi)
                v=(kl-ki)*db-xb*(px-pi)-yb*(py-qi)
                if u<0 or (u==0 and v<0):
                    mask|=1<<l
                if u*v<0:
                    t=Fraction(u*db, u*db-v*da)
                    events[t]=events.get(t,0) | (1<<l)
            record(mask|1<<i)
            record(mask|1<<j)
            for t,flips in sorted(events.items()):
                mask^=flips
                record(mask|1<<i)
                record(mask|1<<j)
    values={0:0}
    completers=[]
    for x in points:
        out=[]
        for y in points:
            if y==x:
                continue
            tx,ty=x[1]-y[1],y[0]-x[0]
            z=(x[0]+tx,x[1]+ty)
            w=(y[0]+tx,y[1]+ty)
            if z in ids and w in ids:
                out.append((1<<ids[y])|(1<<ids[w])|(1<<ids[z]))
        completers.append(out)
    far=sorted(range(len(points)),key=lambda i: -norm(points[i]))
    for mask in sorted(seen,key=int.bit_count):
        n=mask.bit_count()
        for i in far:
            b=1<<i
            if mask&b and mask^b in values:
                v=values[mask^b]+sum(mask&r==r for r in completers[i])
                break
        else:
            raise AssertionError("Missing nearest neighbor prefix")
        values[mask]=v
        if v>best[n]:
            best[n]=v
            witnesses[n]={mask}
        elif v==best[n]:
            witnesses[n].add(mask)
    if report:
        print(f"{N=} {len(points)=} {len(seen)=}",flush=True)
    return points,best,witnesses


if __name__=="__main__":
    N=int(argv[1]) if len(argv)>1 else 100
    points,best,wit=enum(N,True)
    print(best[1:],flush=True)
    if len(argv)>2:
        import json
        with open(argv[2],"w",encoding="utf-8") as f:
            # Hexadecimal avoids Python's decimal digit-conversion limit on
            # legitimate long masks. Bit i selects points[i].
            json.dump(dict(points=points, maximum=best,
                           witness_encoding='hexadecimal bit masks indexing points',
                           witnesses=[[hex(mask) for mask in sorted(s)] for s in wit]),f)
