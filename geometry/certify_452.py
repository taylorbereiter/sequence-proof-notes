"""Independently certify the best full or partial-boundary lattice disk at n=452."""
from collections import Counter
from functools import cmp_to_key
from itertools import combinations
from math import gcd, isqrt, comb


def sq(z):
    return z[0]*z[0]+z[1]*z[1]


def norm2(x,y):
    return x*x+y*y


def centers(annulus):
    found=set()
    for j,b in enumerate(annulus):
        bx,by=b
        nb=sq(b)
        lines=[]
        for a in annulus[:j]:
            ax,ay=a
            dx,dy=ax-bx,ay-by
            hh=sq(a)-nb
            if min(0,dx,dx+dy)<=hh<=max(0,dx,dx+dy):
                lines.append((dx,dy,hh))
        for u,v in combinations(lines,2):
            ax,ay,ah=u
            cx,cy,ch=v
            d=2*(ax*cy-ay*cx)
            if not d: continue
            x,y=ah*cy-ch*ay,ax*ch-cx*ah
            if d<0: x,y,d=-x,-y,-d
            if not (0<=2*y<=2*x<=d):
                continue
            g=gcd(d,gcd(x,y))
            found.add((x//g,y//g,d//g))
    return sorted(found)


def core_square_types(I,T):
    """Enumerate by diagonals and use only the lexicographically earlier diagonal."""
    S=sorted(I|set(T))
    index={z:(1<<k) for k,z in enumerate(T)}
    ranks={z:k for k,z in enumerate(S)}
    types=Counter()
    for j,b in enumerate(S):
        bx,by=b
        for a in S[:j]:
            ax,ay=a
            v,w=bx-ax,by-ay
            sx,sy=bx+ax,by+ay
            if (sx-w)%2 or (sy+v)%2: continue
            c=((sx-w)//2,(sy+v)//2)
            d=((sx+w)//2,(sy-v)//2)
            if c not in ranks or d not in ranks or min(c,d)<=a: continue
            types[index.get(a,0)|index.get(b,0)|index.get(c,0)|index.get(d,0)]+=1
    return types


def side_count(points):
    """Independent directed-side count, each square counted four times."""
    ordered=0
    for x,y in points:
        for u,v in points:
            if (x,y)==(u,v):
                continue
            dx,dy=u-x,v-y
            if (x-dy,y+dx) in points and (u-dy,v+dx) in points:
                ordered+=1
    assert ordered%4==0
    return ordered//4


def witness():
    disk={(x,y) for x in range(-15,16) for y in range(-15,16)
          if (16*x-5)**2+(16*y-6)**2<=36637}
    assert (-5,11) in disk and (12,3) not in disk
    assert len(disk)==452 and side_count(disk)==18453
    reduced=disk-{(-5,11)}
    better=reduced|{(12,3)}
    before,minus,after=map(side_count,(disk,reduced,better))
    assert len(better)==452 and after==18454
    assert core_square_types(better,[])=={0:after}
    print(f"Full disk {before}; delete (-5,11): {minus}; add (12,3): {after}.",flush=True)


def circle_cmp(u,v):
    def upper(z):
        return z[1]>0 or (z[1]==0 and z[0]>=0)
    return ((-1 if upper(u) else 1) if upper(u)!=upper(v)
            else (v[0]*u[1]>u[0]*v[1])-(v[0]*u[1]<u[0]*v[1]))


def certify(n=452):
    # d_0, d_c = n-th ordered distance from origin and c, differ by <=|c|.
    # |c|<=sqrt(1/2) in our fundamental triangle. Consequently all perimeter
    # sites have |p| within sqrt(2) of d_0. Use integer outward bounds.
    box=isqrt(n)+5
    larger=[(x,y) for x in range(-box,box+1) for y in range(-box,box+1)]
    t0=sorted(sq(p) for p in larger)[n-1]
    assert box>isqrt(t0)+4
    lo=max(0,isqrt(t0)-2)
    hi=isqrt(t0)+3
    pts=[p for p in larger if sq(p)<=hi**2]
    ann=[p for p in pts if sq(p)>=lo**2]
    cs=centers(ann)
    best_full=best_weak=0
    records=[]
    tested_circles=choices=0
    for xa,ya,d in cs:
        ds=[norm2(d*x-xa,d*y-ya) for x,y in pts]
        threshold=sorted(ds)[n-1]
        if ds.count(threshold)<3:continue
        I={p for p,t in zip(pts,ds) if t<threshold}
        T=[p for p,t in zip(pts,ds) if t==threshold]
        indices=sorted(range(len(T)),key=cmp_to_key(lambda i,j:circle_cmp(
            (d*T[i][0]-xa,d*T[i][1]-ya),(d*T[j][0]-xa,d*T[j][1]-ya))))
        k=n-len(I)
        types=core_square_types(I,T)
        full={sum(1<<indices[(a+j)%len(T)] for j in range(k)) for a in range(len(T))}
        top_full=top_weak=0
        for subset in combinations(range(len(T)),k):
            mask=sum(1<<a for a in subset)
            count=sum(v for u,v in types.items() if (mask&u)==u)
            top_weak=max(top_weak,count)
            if mask in full:top_full=max(top_full,count)
        best_full=max(best_full,top_full)
        best_weak=max(best_weak,top_weak)
        records.append((top_full,top_weak,xa,ya,d,threshold,k,len(T)))
        choices+=comb(len(T),k)
        tested_circles+=1
    print(f"n={n}, {t0=}, {len(ann)=}, {len(cs)=}, {tested_circles=}, {choices=}, {best_full=}, {best_weak=}",flush=True)
    print("Best centers:",sorted(records,reverse=True)[:3],flush=True)
    return best_full,best_weak


if __name__=="__main__":
    import sys
    n=int(sys.argv[1]) if len(sys.argv)>1 else 452
    if n==452:witness()
    bound=certify(n)
    if n==452:assert bound==(18453,18453)
